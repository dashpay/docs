# Step 1: Audit

Find where an area's pages no longer match Dash Core, and write that down so that an agent who didn't run the audit can check and apply it. Read [README.md](README.md) first.

## Don't

* Don't edit the docs, and don't stage or commit anything.
* Don't file findings about style or phrasing unless the wording makes the page wrong or unusable.
* Don't file a finding without evidence from both the page and the source.
* Don't read findings or verdicts from earlier rounds of this area. A fresh look is the point of a later pass. The verify step handles what the user already ruled out.

## Before reading any page

Write the results under "Scope" in the summary.

1. **Docs state:** the branch and commit you are auditing.
2. **Core state:** the tag and its commit. Read the source only at that tag.
3. **Compared from:** the area's "Last completed" version in [areas.md](areas.md), or the previous release candidate if this round only covers the changes since then (see README, "A new release candidate").
4. **Pages:** `git ls-files <the area's paths>`. Audit tracked files only.
5. **The area's notes** in [areas.md](areas.md), and the area's own workflow if it has one. Where that workflow is more specific than this file, it wins.

## Work out what changed

A change-driven round starts from Core, not from the pages.

1. List the commits between the two versions that touch the area's source paths: `git log --oneline <from>..<tag> -- <paths>`. If the area's notes don't list source paths yet, work them out from what the pages describe, and add them to the notes.
2. Read the release notes at the tag (`doc/release-notes.md`) for items in this area. They are pointers: they tell you what to look for in the source, and they are not evidence.
3. For each change, read the diff and decide what a reader of this area's pages would need to know: a new or removed message, field, option, limit, default or rule, or behavior that works differently. Refactoring that changes nothing a page describes is "no docs change".
4. List every change you looked at under "Changes checked" in the summary, with its outcome.

## Compare in both directions

* **From Core to the docs.** For each change that matters, find where the pages cover that topic.
  * A page covers it and is now wrong or incomplete: a finding.
  * No page covers it: list it under "Not covered by any page". Don't file a finding that asks for a new page or section. The user decides that.
* **From the docs to Core.** On each page a change touches, check the statements around it against the source at the tag: names, values, limits, defaults, order of fields, examples and links. A changed function often makes a nearby sentence wrong that no release note mentions.

In a full audit, which happens only when the user asks, check every statement on every page of the area the same way.

Check examples as a reader would use them: required fields present, names spelled as the source spells them, output that the release would really produce.

## Rules that prevent false findings

* **Judge a page by its type.** A reference page needs exact names, values and limits. A guide or explanation page needs correct concepts: a missing field name or constant is not a finding there, and a fix for such a page is worded at concept level with a link to the reference page.
* **Inactive but present.** Don't ask for something to be removed because it is inactive, gated or not yet enabled. If it exists anywhere in the source at the tag, the docs may describe it. File a finding only if it is gone from the whole tree (`git grep` the whole repository), or if the page says it is active when it isn't.
* **Version claims come from Core's history.** Before saying when something was added or changed, find the commit with `git log --reverse -S'<symbol>' -- <path>` and the first release that has it with `git tag --contains <commit>`, leaving out release candidates. Protocol versions, release versions and other version numbers are different things. If you haven't done this, recommend wording without a version.
* **Examples are not lists.** A page that shows some examples isn't incomplete because it leaves others out, unless it claims to list them all.
* **Ambiguity is a finding, not a guess.** If the source can be read two ways, say so and set the confidence to low.

## Source links

Pages link to Core's source on GitHub.

* **Leave links to `master`, `develop` or another default branch alone.** They are unpinned on purpose.
* Ignore links to issues, pull requests and release pages, and links to other repositories.
* For a link pinned to a tag or commit that has a line anchor, read those lines at that ref and confirm they still show what the page cites. A page that loads is not proof.
* If the linked file moved, was renamed or was removed by the tag you are auditing, that is a finding. A pinned link to an old tag whose content hasn't changed is low severity.
* When you recommend a new link, work out its line numbers at the ref the link will use.

## Findings

Write them in the format in [records.md](records.md).

* One finding per separate problem. Merge duplicates. If one problem shows on several pages, file one finding and list the pages.
* No high or critical finding without direct evidence from both the page and the source.
* Write the fix in the plain style of the page: short sentences, common words, and the names the source and the docs already use. Don't invent terms. The update step turns this wording into docs text.

## Large areas

If the area is too large for one agent, split the pages among subagents:

* Give each one its pages, the source paths, the tag, the paths to this file and [records.md](records.md), and its own ID range.
* Each one writes its findings to its own file in the round's folder and replies with only the path, the number of findings by severity, and one line per page that it found correct.
* Join the files with a command, not by retyping them.

Findings sent back as text are paid for twice, so don't do that.

## Finish

1. Write `findings.md` and `summary.md` in the round's folder.
2. Count the findings by severity from the file. Don't type the numbers from memory.
3. Record the tokens the audit used.
4. Hand over to the verify step. Don't start it yourself in the same agent.
