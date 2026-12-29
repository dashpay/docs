#!/usr/bin/env python3
"""Dump the RPC help, list what changed, and check the RPC pages against it.

  rpc-docs.py dump BIN_DIR              Save the help of a Dash Core build
  rpc-docs.py changes NEW [--old OLD] [--notes FILE...]
                                        Print the tracking tables for an update
  rpc-docs.py check NEW --base REF [--old OLD] [--older]

NEW and OLD are files made by `dump`. OLD defaults to the newest committed one
(for `check`, the newest in REF), which is the version the pages were last
brought up to date with. README.md in this folder describes the whole update.
"""
import argparse
import json
import os
import re
import signal
import socket
import subprocess
import sys
import tempfile
import time
from collections import Counter
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent.parent
API = "docs/core/api"
QUICK_REFERENCE = f"{API}/remote-procedure-call-quick-reference.md"
REMOVED = f"{API}/remote-procedure-calls-removed.md"


def normalize(text):
    """Letters and digits only, so markup, case and spacing don't matter."""
    return re.sub(r"[^a-z0-9]", "", text.lower())


def squeeze(text):
    return " ".join(text.split())


def long_words(text):
    """Words of four or more characters. A hyphenated word is one word."""
    return {word for word in re.findall(r"[a-z0-9]+(?:[-_][a-z0-9]+)*", text.lower()) if len(word) > 3}


def sentences(text):
    parts = re.split(r"(?<=[.:!?])\s+(?=[A-Z`(])", " ".join(text.split()))
    return [part for part in parts if normalize(part)]


# --- The RPC help -----------------------------------------------------------

# The type in parentheses, whatever it is, so that a type the help never used before is not missed.
TYPE = r"\((?P<type>[^()]+(?:\([^()]*\)[^()]*)*)\)"
POSITIONAL = re.compile(r"\s*\d+\.\s+\"?(?P<name>[\w.\-]+)\"?\s+" + TYPE + r"\s?(?P<text>.*)$")
KEYED = re.compile(r"\s*\"(?P<name>[^\"]+)\"\s*:.*?\s" + TYPE + r"\s?(?P<text>.*)$")
# Without a number or quotes, only "required" or "optional" tells an argument from ordinary text.
NAMED = re.compile(r"(?P<name>[A-Za-z][\w.\-]*)\s+(?=\([^()]*\b(?:required|optional)\b)" + TYPE + r"\s?(?P<text>.*)$")
# Names the help uses for "any key", which the pages describe in their own way.
PLACEHOLDERS = re.compile(r"<.*>|str|hex|n|x+|\.\.\.|transactionid|rulename|SPORK_NAME|protx|quorumName")


def load(text):
    records = [json.loads(line) for line in text.splitlines()]
    return records[0]["metadata"]["version"], {r["qualified"]: r for r in records[1:]}


def above_examples(help_text):
    return [line for line in re.split(r"^Examples?:", help_text, flags=re.M)[0].splitlines() if line.strip()]


def parse(help_text):
    """Return (description, items, others) of the help above its examples.

    Items are the named arguments and result fields. Others are the lines that
    are neither, such as an unnamed result or "Result (for verbose = false):".
    """
    lines = re.split(r"^Examples?:", help_text, flags=re.M)[0].splitlines()
    part, description, items, others, current = "description", [], [], [], None
    for line in lines[1:]:
        if re.match(r"(Named )?Arguments:", line):
            part, current = "argument", None
        elif re.match(r"Result\b.*:$", line):
            part, current = "result", None
            others.append(line)
        elif part == "description":
            description.append(line)
        elif not line.strip():
            current = None
        else:
            in_arguments = part == "argument"
            match = (in_arguments and POSITIONAL.match(line)) or KEYED.match(line) or (in_arguments and NAMED.match(line))
            if match:
                current = {"part": part, "name": match["name"], "type": match["type"].strip(),
                           "text": match["text"].strip()}
                items.append(current)
            elif current and not re.match(r"\s*([\[\]{}\"]|\.\.\.|n,)", line):
                current["text"] += " " + line.strip()
            else:
                others.append(" ".join(line.split()))
    return " ".join(" ".join(description).split()), items, [o for o in others if re.search(r"[a-z]{2}", o)]


def changes(old_help, new_help):
    """List each change outside the examples, as a dict.

    `notable` is True if the arguments or output certainly changed. Otherwise
    only a person can tell whether the RPC changed or just its help.
    """
    old_description, old_items, old_others = parse(old_help)
    description, items, others = parse(new_help)
    found = []

    def add(kind, item=None, text="", was="", notable=False):
        if re.search(r"\bdeprecated\b", text, re.I) and not re.search(r"\bdeprecated\b", was, re.I):
            kind, notable = "deprecated", True
        found.append({"kind": kind, "item": item, "text": text, "was": was, "notable": notable})

    for kind, before, after in (("description", sentences(old_description), sentences(description)),
                                ("result layout", old_others, others)):
        new_text = " ".join(t for t in after if t not in before)
        old_text = " ".join(t for t in before if t not in after)
        if new_text or old_text:
            add(kind, text=new_text, was=old_text)

    def exact(item):
        return item["part"], item["name"], squeeze(item["type"]), squeeze(item["text"])

    def full(item):
        return f"({item['type']}) {item['text']}"

    same = Counter(map(exact, items)) & Counter(map(exact, old_items))
    left = {"old": [], "new": []}
    for side, side_items in (("old", old_items), ("new", items)):
        seen = Counter()
        for item in side_items:
            seen[exact(item)] += 1
            if seen[exact(item)] > same[exact(item)]:
                left[side].append(item)
    for item in left["new"]:
        # The old item with the same name, preferring one with the same type.
        twins = [o for o in left["old"] if (o["part"], o["name"]) == (item["part"], item["name"])]
        twin = next((o for o in twins if o["type"] == item["type"]), twins[0] if twins else None)
        if twin is None:
            add("added", item, full(item), notable=True)
        else:
            left["old"].remove(twin)
            same_type = twin["type"] == item["type"]
            add("wording" if same_type else "type or default", item, full(item), full(twin))
    for item in left["old"]:
        add("removed", item, was=full(item), notable=True)
    if not found:
        # Anything else, such as the signature or a field that moved to another object.
        old_lines, lines = ([re.match(r"\s*", line)[0] + squeeze(line) for line in above_examples(text)]
                            for text in (old_help, new_help))
        if old_lines != lines:
            new_text = " / ".join(squeeze(line) for line in lines if line not in old_lines)
            add("signature" if old_lines[1:] == lines[1:] else "other", text=new_text or "same lines in another order",
                was=" / ".join(squeeze(line) for line in old_lines if line not in lines))
    return found


def all_changes(old, new):
    """Changed RPCs with their changes; None instead of a list means a new RPC."""
    result = {}
    for rpc, record in new.items():
        found = changes(old[rpc]["help_raw"], record["help_raw"]) if rpc in old else None
        if found != []:
            result[rpc] = found
    return result


# --- The pages --------------------------------------------------------------

def git(*args):
    return subprocess.run(["git", "-C", ROOT, *args], capture_output=True, text=True, check=True).stdout


def read(path, ref=None):
    """Return a file's text from the working tree, or from a git revision."""
    return git("show", f"{ref}:{path}") if ref else (ROOT / path).read_text()


def pages(ref=None):
    """Return {path: text} of all pages in scope, except the list of removed RPCs."""
    names = git("ls-tree", "-r", "--name-only", ref or "HEAD", API + "/").split()
    if not ref:
        names = [f"{API}/{p.name}" for p in sorted((ROOT / API).glob("*.md"))]
    return {n: read(n, ref) for n in names if "/remote-procedure-call" in n and n != REMOVED}


def split_sections(text):
    """Yield (heading, [(line number, line)]) for each heading of level 1 to 3."""
    heading, body, code = None, [], False
    for number, line in enumerate(text.splitlines(), 1):
        if re.match(r"\s*```", line):
            code = not code
        if not code and re.match(r"#{1,3} ", line):
            if heading:
                yield heading, body
            heading, body = line.strip("# "), []
        else:
            body.append((number, line))
    if heading:
        yield heading, body


def plain(text):
    """Drop link targets, markup and "Added in" style markers."""
    text = re.sub(r"\]\([^)]*\)", "]", text)
    text = re.sub(r"[*_]+(Added|New|Updated|Deprecated|Removed) in [^*_]*[*_]+:?", " ", text)
    return re.sub(r"<br>", " ", text)


def rows(body):
    """Yield (line number, name, presence, description) of the parameter and result tables."""
    for number, line in body:
        cells = [c.strip() for c in re.split(r"(?<!\\)\|", line.strip().strip("|"))]
        if len(cells) >= 4 and cells[0] != "Name" and not re.match(r"[-: ]+$", cells[0]):
            name = re.search(r"`([^`]+)`", cells[0])
            name = name[1] if name else re.sub(r"→|<br>", "", cells[0]).strip()
            yield number, name, cells[2], " ".join(cells[3:])


def marker(release):
    """The markers of a release, such as "Added in Dash Core 24.1.0" or "{versionadded} 24.1.0"."""
    return re.compile(r"(?:(?:new|added|updated|deprecated|removed) in dash core|\{(?:version\w+|deprecated)\}) "
                      + re.escape(release) + r"(?![\w-]|\.\d)", re.I)


def marked_rows(body, release):
    """Names of the table rows that have a marker of the release, or are nested in a row that has one."""
    names, marked_depth = set(), None
    for number, line in body:
        for _, name, _, description in rows([(number, line)]):
            depth = line.split("`")[0].count("→")
            if marked_depth is not None and depth <= marked_depth:
                marked_depth = None
            if marked_depth is None and marker(release).search(description):
                marked_depth = depth
            if marked_depth is not None:
                names.add(name)
    return names


def prose(body):
    """Yield (line number, sentence) outside code, "See also" lists and headings of tables and examples."""
    in_table = {number: text for number, _, _, text in rows(body)}
    code = skip = False
    for number, line in body:
        if re.match(r"\s*```", line):
            code = not code
        elif code or re.match(r"(:::|%|\s*\|?[-:| ]+$|\|? *Name *\|)", line):
            continue
        elif re.match(r"[*_](Example|See also|Parameter|Result)", line):
            skip = "See also" in line
        elif not skip:
            text = re.sub(r"<br>", "\n", in_table.get(number, line))
            for piece in text.split("\n"):
                yield from ((number, s) for s in sentences(plain(piece)))


# --- Commands ---------------------------------------------------------------

def dump(args):
    """Run the build's own node on regtest in an empty home, and save its help."""
    folder = Path(args.bin_dir).resolve()
    builds = sorted(d.parent for d in folder.rglob("dashd") if d.is_file() and (d.parent / "dash-cli").is_file())
    if not builds:
        sys.exit(f"No folder with both dashd and dash-cli under {folder}")
    if len(builds) > 1:
        sys.exit("\n  ".join(["Found more than one build. Give the folder of the one you want:", *map(str, builds)]))
    found = {name: builds[0] / name for name in ("dashd", "dash-cli")}
    with tempfile.TemporaryDirectory() as home:
        with socket.socket() as sock:
            sock.bind(("127.0.0.1", 0))
            port = sock.getsockname()[1]
        env = {"HOME": home, "PATH": os.environ["PATH"]}  # never read or write the real ~/.dashcore
        options = ["-regtest", f"-datadir={home}", f"-rpcport={port}"]

        def cli(*words):
            run = subprocess.run([found["dash-cli"], *options, *words], env=env, capture_output=True, text=True)
            if run.returncode:
                sys.exit(f"dash-cli {' '.join(words)} failed: {run.stderr.strip()}")
            return run.stdout.replace("\r", "").strip()

        version = re.search(r"v(\d\S*)", cli("-version"))[1]
        subprocess.run([found["dashd"], *options, "-listen=0", "-daemonwait"], env=env, check=True,
                       stdout=subprocess.DEVNULL)
        try:
            names, categories = [], {}
            for title, command in re.findall(r"^== (.+) ==$|^([a-z]\w*)", cli("help"), re.M):
                if title:
                    category = title
                    continue
                names.append(command)
                categories[command] = category
                block = re.search(r"^Available commands:\n(.*?)(?:\n\n|\Z)", cli("help", command), re.M | re.S)
                names += [f"{command} {sub}" for sub in re.findall(r"^\s+([\w-]+)\s+-\s", block[1] if block else "", re.M)]
            # `help` leaves out hidden RPCs, so also ask for each RPC that has a section on the pages.
            known = {normalize(n) for n in names}
            headings = [h for text in pages().values() for h, _ in split_sections(text)]
            names += [h.lower() for h in headings if normalize(h) not in known and re.fullmatch(r"\w+( \w+)?", h)]
            help_texts = {name: cli("help", *name.split()) for name in names}
        finally:
            subprocess.run([found["dash-cli"], *options, "stop"], env=env, stdout=subprocess.DEVNULL)
            pid_file = Path(home, "regtest", "dashd.pid")
            for _ in range(600):  # the node still writes to its folder while it stops
                if not pid_file.exists():
                    break
                time.sleep(0.1)
            else:
                os.kill(int(pid_file.read_text()), signal.SIGKILL)
                time.sleep(1)
    # Unknown names get an error text that doesn't start with the RPC's name.
    help_texts = {n: h for n, h in help_texts.items() if h.startswith(n)}
    out = Path(args.output or ROOT / "local" / f"dash-cli-help-{version}.jsonl")
    out.parent.mkdir(exist_ok=True)
    lines = [{"metadata": {"version": version}}]
    lines += [{"qualified": name, "category": categories.get(name.split()[0], "hidden"), "help_raw": text}
              for name, text in sorted(help_texts.items())]
    out.write_text("".join(json.dumps(line, ensure_ascii=False) + "\n" for line in lines))
    print(f"Saved the help of {len(help_texts)} RPCs from {version} to {out}")


def print_changes(args):
    old_file = Path(args.old) if args.old else max(TOOLS.glob("dash-cli-help-*.jsonl"), key=version_key)
    (old_version, old), (new_version, new) = load(old_file.read_text()), load(Path(args.new).read_text())
    changed, removed = all_changes(old, new), sorted(set(old) - set(new))
    print(f"# RPC help changes from {old_version} to {new_version}\n")
    print("| RPC | Change | Marker | Page done | Quick reference done | Question |\n|---|---|---|---|---|---|")
    for rpc, found in sorted(changed.items()):
        if found is None:
            kinds, marker = f"new ({new[rpc]['category']})", "New in"
        else:
            kinds = ", ".join(dict.fromkeys(change["kind"] for change in found))
            marker = "Updated in" if any(change["notable"] for change in found) else "check"
        print(f"| `{rpc}` | {kinds} | {marker} | | | |")
    for rpc in removed:
        print(f"| `{rpc}` | removed | Removed in | | | |")
    for rpc, found in sorted(changed.items()):
        print(f"\n## {rpc}\n")
        if found is None:
            print(f"```text\n{new[rpc]['help_raw']}\n```")
        for change in found or []:
            item = change["item"]
            print(f"* {change['kind']}{': ' + item['part'] + ' `' + item['name'] + '`' if item else ''}")
            for label in ("was", "text"):
                if change[label]:
                    print(f"  * {'old' if label == 'was' else 'new'}: {change[label]}")
    if args.notes:
        print_notes(args.notes, {**old, **new})


def print_notes(files, rpcs):
    """List the release notes that name an RPC or say "RPC"."""
    names = set(rpcs) | {rpc.split()[0] for rpc in rpcs}
    print("\n# Release notes that concern RPCs\n\n| Note | Result |\n|---|---|")
    for file in files:
        for note in re.split(r"\n\s*\n|\n(?=\s*[-*] )", Path(file).read_text()):
            note = squeeze(note)
            if note.startswith("#") or re.fullmatch(r"[-*] \[[^]]*\]\(#[^)]*\)", note):
                continue  # a heading or a line of the table of contents
            if re.search(r"\bRPCs?\b", note) or names & set(re.findall(r"`([^`]+)`", note)):
                print("|", re.sub(r"^[-*] ", "", note).replace("|", "\\|"), "| |")


def version_key(path):
    return [int(n) for n in re.findall(r"\d+", Path(path).name)]


def rpc_sections(ref, names):
    """Return {rpc: [(line number, line)]} for the RPCs that have a section of their own.

    A subsection that isn't an RPC, such as "Debug logging categories", belongs to the RPC above it.
    A subcommand without one, such as `coinjoin start`, gets its family's section if that names it.
    """
    found = {}
    for path, text in pages(ref).items():
        if path != QUICK_REFERENCE:
            lines, rpc = set(text.splitlines()), None
            for heading, body in split_sections(text):
                rpc = names.get(normalize(heading)) or (rpc if f"### {heading}" in lines else None)
                if rpc:
                    found.setdefault(rpc, []).extend(body)
    for rpc in names.values():
        family, _, subcommand = rpc.partition(" ")
        if rpc not in found and subcommand and family in found:
            if any(re.search(rf"\b{re.escape(subcommand)}\b", line) for _, line in found[family]):
                found[rpc] = found[family]
    return found


def quick_lines(rpc, ref=None):
    """The RPC's quick reference lines: its own, or the one of its family, such as `protx`."""
    anchors = {f"#{rpc.replace(' ', '-')})", f"#{rpc.split()[0]})"}
    return [line for line in read(QUICK_REFERENCE, ref).splitlines() if any(a in line.lower() for a in anchors)]


def gaps(help_records, ref=None):
    """Everything in the help that the pages of a revision lack."""
    found = rpc_sections(ref, {normalize(rpc): rpc for rpc in help_records})
    result = []
    for rpc, record in help_records.items():
        if not quick_lines(rpc, ref):
            result.append(f"{rpc}: not in the quick reference")
        if rpc not in found:
            result.append(f"{rpc}: no section")
            continue
        body = found[rpc]
        named = {name.lower() for _, name, *_ in rows(body)}
        named |= {name.lower() for name in re.findall(r"`([^`\s]+)`", "\n".join(s for _, s in body))}
        for item in parse(record["help_raw"])[1]:
            if not (PLACEHOLDERS.fullmatch(item["name"]) or item["name"].lower() in named):
                result.append(f"{rpc}: {item['part']} `{item['name']}` is not on the page")
    return list(dict.fromkeys(result))


def check(args):
    if args.old:
        old_text = Path(args.old).read_text()
    else:
        folder = "scripts/core-rpc-tools/"
        files = [f for f in git("ls-tree", "--name-only", args.base, folder).split() if f.endswith(".jsonl")]
        old_text = read(max(files, key=version_key), args.base)
    (old_version, old), (new_version, new) = load(old_text), load(Path(args.new).read_text())
    release = new_version.split("-")[0]
    changed = all_changes(old, new)
    names = {normalize(rpc): rpc for rpc in {**old, **new}}
    found, old_found = rpc_sections(None, names), rpc_sections(args.base, names)
    older = gaps(old, args.base)
    missing = [gap for gap in gaps(new) if gap not in older]
    older = [gap for gap in gaps(new) if gap in older]
    wording = []

    for rpc, delta in changed.items():
        if rpc not in found:
            continue
        body = found[rpc]
        if delta is not None:
            changed_text = " ".join(c["text"] for c in delta if c["kind"] not in ("signature", "result layout"))
            known = old[rpc]["help_raw"] + " " + " ".join(line for _, line in body)
            absent = long_words(changed_text) - long_words(known) - long_words(re.sub("[-_]", " ", known))
            absent -= {"boolean", "numeric"}  # the pages have their own names for the types
            if absent:
                missing.append(f"{rpc}: new words in the help that are not on the page: {', '.join(sorted(absent))}")
        marked = marked_rows(body, release)
        tables, text = list(rows(body)), normalize(plain("\n".join(line for _, line in body)))
        outside_code = re.sub(r"^\s*```.*?^\s*```", "", "\n".join(line for _, line in body), flags=re.M | re.S)
        if delta is None:
            description, items, _ = parse(new[rpc]["help_raw"])
            delta = [{"item": None, "text": description, "kind": "added", "notable": True}]
            delta += [{"item": i, "text": f"({i['type']}) {i['text']}", "kind": "added", "notable": True} for i in items]
        for change in delta:
            item = change["item"]
            if item:
                same = [(n, presence, cell) for n, name, presence, cell in tables if name == item["name"]]
                in_help = [i for i in parse(new[rpc]["help_raw"])[1] if i["name"] == item["name"]]
                if change["kind"] == "added" and rpc in old_found and same and item["name"] not in marked:
                    missing.append(f"{rpc}: `{item['name']}` is new, but its row has no marker")
                if change["kind"] == "removed" and len(in_help) < sum("Removed in" not in cell for *_, cell in same):
                    missing.append(f"{rpc}: `{item['name']}` was removed from the help")
                optional = "optional" in item["type"]
                if change["text"] and same and all(p.startswith("Required" if optional else "Optional") for _, p, _ in same):
                    missing.append(f"{rpc}: `{item['name']}` is {'optional' if optional else 'always there'} in the help")
            if change["kind"] == "signature":  # the pages don't show it
                continue
            for sentence in sentences(item["text"] if item and change["text"] else change["text"]):
                if normalize(sentence) not in text:
                    wording.append(f"{rpc}{': `' + item['name'] + '`' if item else ''}: {sentence}")
        if any(change["notable"] for change in delta):
            if not any(marker(release).search(line) for line in outside_code.splitlines() if not re.match(r"[*_]Example|%", line)):
                missing.append(f"{rpc}: no {release} marker in its section")
            if not any(marker(release).search(line) for line in quick_lines(rpc)):
                missing.append(f"{rpc}: no {release} marker in the quick reference")
    removed_page, removed_lines = normalize(read(REMOVED)), normalize(read(QUICK_REFERENCE).split("[Removed RPCs]")[-1])
    for rpc in sorted(set(old) - set(new)):
        if rpc in found:
            missing.append(f"{rpc}: removed from the help, but still has a section")
        if normalize(rpc) not in removed_page:
            missing.append(f"{rpc}: removed from the help, but not on the page of removed RPCs")
        if normalize(rpc) not in removed_lines:
            missing.append(f"{rpc}: removed from the help, but not under \"Removed RPCs\" in the quick reference")

    extra, old_sections = [], {}
    for path, page in pages(args.base).items():
        for heading, body in split_sections(page):
            old_sections.setdefault(normalize(heading), []).extend(body)
    for path, page in pages().items():
        for heading, body in split_sections(page):
            before = {normalize(s) for _, s in prose(old_sections.get(normalize(heading), []))}
            record = new.get(names.get(normalize(heading)))
            help_text = normalize(record["help_raw"]) if record else ""
            for number, sentence in prose(body):
                words = re.sub(r"^The `?[a-z_]+( [\w-]+)?`? RPC ", "", re.sub(r"[\[\]]", "", sentence))
                if normalize(sentence) not in before and normalize(words) not in help_text:
                    extra.append(f"{path}:{number}: {heading}: {sentence}")

    # A section may change if its RPC or one of its subcommands did.
    may_change = {normalize(name) for rpc in [*changed, *(set(old) - set(new))] for name in (rpc, rpc.split()[0])}
    sections = {}
    for path, page in pages().items():
        for heading, body in split_sections(page):
            sections.setdefault(normalize(heading), []).extend(body)

    # "See also" links to an added or removed RPC may change anywhere.
    moved = {rpc for rpc in names.values() if (rpc in old_found) != (rpc in found)}
    link = re.compile(r"\* .*#(%s)\)" % "|".join(rpc.replace(" ", "-") for rpc in moved or ["-"]))

    def text_lines(body):
        return [line.strip() for _, line in body if line.strip() and not link.match(line)]

    unexpected = [names[key] for key, body in old_sections.items()
                  if key in names and key not in may_change and text_lines(body) != text_lines(sections.get(key, []))]

    def report(title, lines):
        print(f"\n## {title}: {len(lines)}\n")
        print("\n".join(f"* {line}" for line in dict.fromkeys(lines)))

    print(f"# RPC pages against the {new_version} help (changes since {old_version}, page text since {args.base})")
    report("Must fix", missing)
    report("Changed help text that is not on the page word for word", wording)
    report("New page text that is not in the help word for word", extra)
    report("Sections that were edited although their help did not change", unexpected)
    if args.older:
        report("Gaps that the pages already had, or names that differ from the help", older)
    else:
        print(f"\nGaps that the pages already had, or names that differ from the help: {len(older)} (list them with --older)")
    sys.exit(bool(missing))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(required=True)
    sub = commands.add_parser("dump")
    sub.add_argument("bin_dir", help="folder with dashd and dash-cli: a local build or an unpacked release")
    sub.add_argument("-o", "--output", help="default: local/dash-cli-help-VERSION.jsonl, which git ignores")
    sub.set_defaults(run=dump)
    for name, run in (("changes", print_changes), ("check", check)):
        sub = commands.add_parser(name)
        sub.add_argument("new")
        sub.add_argument("--old")
        sub.set_defaults(run=run)
        if name == "changes":
            sub.add_argument("--notes", nargs="+", help="release notes to list the RPC changes of")
    sub.add_argument("--base", required=True, help="revision the update branch started from")
    sub.add_argument("--older", action="store_true", help="also list gaps that this update didn't cause")
    args = parser.parse_args()
    args.run(args)


if __name__ == "__main__":
    main()
