#!/usr/bin/env python3
"""Fail if new text on the RPC pages goes beyond the `help <rpc>` output.

Usage: scripts/check-rpc-help.py [BASE [HEAD]]

Checks sentences that are in HEAD (default: the working tree) but not in BASE
(default: HEAD) against the newest scripts/core-rpc-tools/dash-cli-help-*.jsonl.
Examples and "See also" lists are skipped. Release candidate dumps are ignored by
git; keep them in the main checkout, where all worktrees find them.
"""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOOLS = "scripts/core-rpc-tools"
APPROVED = f"{TOOLS}/rpc-notes-approved.txt"
PAGES = "docs/core/api/remote-procedure-calls-*.md"
# A sentence fails if this many of its words, and this share, are not in the help.
MIN_WORDS, MIN_SHARE = 4, 0.4


def git(*args):
    return subprocess.run(["git", "-C", ROOT, *args], capture_output=True, text=True)


def read(ref, path):
    if ref:
        return git("show", f"{ref}:{path}").stdout
    file = ROOT / path
    return file.read_text() if file.exists() else ""


def version(text):
    return tuple(int(n) for n in re.findall(r"\d+", text)[:3])


def newest_dump():
    """The highest version; a final release beats its release candidates."""
    main_checkout = Path(git("rev-parse", "--path-format=absolute", "--git-common-dir").stdout.strip()).parent
    dumps = [p for root in {ROOT, main_checkout} for p in root.glob(f"{TOOLS}/dash-cli-help-*.jsonl")]

    def rank(path):
        rc = re.search(r"-?rc\.?(\d+)", path.name)
        return version(path.name), int(rc[1]) if rc else float("inf"), path.name

    return max(dumps, key=rank)


def words(text):
    found = re.findall(r"[a-z][a-z_-]{3,}", text.lower())
    return {re.sub(r"(ing|ied|ies|ed|es|s|ion|e)$", "", w) if len(w) > 6 else w for w in found}


def sections(text):
    """Yield (heading, rpc name, [(line number, table field, sentence)]) for each section."""
    heading, rpc, found, skip, code = "Top of page", None, [], False, False
    for number, line in enumerate(text.splitlines(), 1):
        if line.startswith("```"):
            code = not code
        if code or line.startswith(("```", ":::")):
            continue
        if re.match(r"#{1,3} ", line):
            yield heading, rpc, found
            heading, rpc, found, skip = line.strip("# "), None, [], False
            continue
        name = re.match(r"\W*The \[?`([a-z_ ]+)` RPC", line)
        rpc = rpc or (name and name[1])
        skip = skip or bool(re.match(r"[*_](Examples?|See also)\b", line))
        if skip or re.match(r"[*_]\w", line):
            continue
        cells = line.strip().strip("|").split(" | ")
        field = re.search(r"`(\w+)`", cells[0]) if len(cells) > 1 else None
        cell = cells[-1]
        cell = re.sub(r"\]\([^)]*\)|<br>|^\s*[*-] ", " ", cell)
        cell = re.sub(r"\*+(Added|Updated|Deprecated) in[^*]*\*+:?|[\[\]`*→]", "", cell)
        found += [(number, field and field[1], " ".join(s.split())) for s in re.split(r"(?<=[.:!?])\s+(?=[A-Z])", cell)]
    yield heading, rpc, found


def main():
    base = sys.argv[1] if len(sys.argv) > 1 else "HEAD"
    head = sys.argv[2] if len(sys.argv) > 2 else None
    dump = newest_dump()
    records = [json.loads(line) for line in dump.read_text().splitlines()]
    help_text = {r["qualified"]: r["help_raw"] for r in records if "help_raw" in r}
    approved_file = ROOT / APPROVED
    approved = set(approved_file.read_text().splitlines()) if approved_file.exists() else set()

    pages = {path: read(base, path) for path in git("ls-files", PAGES).stdout.split()}
    existing = {s for text in pages.values() for _, _, found in sections(text) for *_, s in found}
    problems = []
    for path, old_text in pages.items():
        new_text = read(head, path)
        if old_text == new_text:
            continue
        added = "\n".join(set(new_text.splitlines()) - set(old_text.splitlines()))
        newest = max(map(version, re.findall(r"Dash Core (\d+\.\d+\.\d+)", added)), default=(0,))
        if newest > version(dump.name):
            message = (f"{path} documents Dash Core {'.'.join(map(str, newest))}, but the newest help dump is "
                       f"{dump.name}.")
            if os.environ.get("CI"):
                print(f"::notice::RPC text not checked: {message} It will be once the release's dump is committed.")
                return
            sys.exit(f"{message}\nDump the help of that version, or its newest release candidate, with "
                     f"{TOOLS}/dump-cli-help.sh (see its README) and save the .jsonl file in {TOOLS}/ of the main "
                     "checkout.")
        old = {h: {s for *_, s in found} for h, _, found in sections(old_text)}
        for heading, rpc, found in sections(new_text):
            before = old.get(heading, set())
            name = rpc or heading.lower()
            rpc_help = help_text.get(name) or help_text.get(name.split()[0], "")
            known = words(rpc_help + " ".join(before) + " dash core node default")
            for number, field, sentence in found:
                if field and rpc_help and field not in rpc_help:
                    continue  # the help leaves this field out, so there is no wording to follow
                used = words(sentence)
                extra = used - known
                if (sentence not in existing and len(extra) >= MIN_WORDS and len(extra) >= MIN_SHARE * len(used)
                        and f"{heading}: {sentence}" not in approved):
                    problems.append(f"{path}:{number}\n    {heading}: {sentence}")

    if problems:
        print("\n".join(problems))
        sys.exit(f"\n{len(problems)} sentence(s) go beyond the `help <rpc>` output in {dump.name}.\n"
                 "Delete each one or replace it with the help's own wording. If readers need it anyway, stop and "
                 f"show it to the user.\nOnly after they approve it, add its \"Heading: sentence\" line to {APPROVED}.")
    print(f"OK: new RPC text follows {dump.name}")


if __name__ == "__main__":
    main()
