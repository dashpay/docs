# Updating the RPC docs

This is the workflow for `docs/core/api/remote-procedure-calls*.md` and `remote-procedure-call-quick-reference.md`. Read all of it before you write, review or delegate a change to those pages. Give writers and reviewers the path to this file instead of your own summary of it.

## What goes on the pages

* **The help supplies the content.** The pages give easy access to `help <rpc>`, in its own words. Copy descriptions; change only what Markdown and links need. An RPC's first sentence becomes "The `name` RPC returns ...".
* **Source code verifies.** Compare new and changed help text with the source at the release's tag, but only to find statements that the code contradicts. Report those as possible Dash Core fixes. Until the user answers, leave an existing item as the page has it, and give a new item the help's text.
* **Something the help merely leaves out is not a disagreement.** Error cases, limits, internals and advice that the help doesn't mention go neither on the page nor in the report.
* **The one exception** is a notable change in what an RPC accepts, returns or does that the release notes describe and the help doesn't show. A general change that also reaches some RPCs, such as a relay policy, doesn't count. Propose one sentence for it on the [question list](#6-report). Don't search the source for more of these.
* **Nothing beyond the help goes on a page before the user approves the exact sentence.** An unanswered question is not approval. An approved note on changed behavior goes under the RPC's heading in a `:::{versionchanged} X.Y.Z` box.

The pages also have older text that goes beyond the help. Leave it alone, and don't copy its style. If a changed RPC makes a part of its own section wrong, correct only that part and name it in the report.

For a fix that isn't part of a release update, these rules and steps 4 and 5 apply. Check against the committed help.

## Release update

### 1. Get the help

Document the newest release candidate if the final release isn't out. Use a Dash Core build of that version that you already have, whether built locally or downloaded earlier. If you don't know of one, check your local instructions and `DASH_BIN`, then ask the user if you can. Download the release from <https://github.com/dashpay/dash/releases> only if there is none, and check its digest. Keep one copy per version in a permanent place outside this repository, and tell the user where it is.

```bash
scripts/core-rpc-tools/rpc-docs.py dump <folder with the build>
```

The command prints the version of the build. It starts that build's own node on regtest with an empty home folder, so you don't need a synced node. It saves `local/dash-cli-help-<version>.jsonl`, which git ignores. It includes the hidden RPCs that have a section on the pages.

Use the same build for examples. When you run a Dash Core binary yourself, even for `-version`, set `HOME` to an empty temporary folder and delete that folder afterwards. Otherwise the binary can write to your real Dash Core data folder.

To read the source, use an existing Dash Core checkout if there is one: `git show <tag>:<file>` or `git grep <text> <tag>`. That leaves its working tree alone.

The old version is the newest one committed in this folder. It is the last version that the pages were completely updated to, so don't compare with a later point release instead: changes made in between would be missed.

### 2. List the changes

```bash
git -C <Dash Core checkout> show v<version>:doc/release-notes.md > local/release-notes-<version>.md
scripts/core-rpc-tools/rpc-docs.py changes local/dash-cli-help-<version>.jsonl --notes local/release-notes-<version>.md > local/rpc-<version>.md
```

The file starts with a table that has one row for each new, changed and removed RPC, followed by the exact changes. Fill in its last three columns as you work.

The second table, at the end, has every release note that names an RPC or says "RPC". For each one, write "in the help", "question" or "not a change to an RPC". Every "question" goes on the question list with a proposed sentence.

### 3. Update the pages

**Edit only the RPCs in the table from step 2.** Every other RPC stays exactly as it is, even if you see a mistake there. The only exceptions are "See also" links to an added or removed RPC, and text the user has approved.

In the markers, X.Y.Z is the release you are documenting, without a candidate's suffix: `24.1.0` for 24.1.0-rc.4.

| Row | Page | Quick reference |
|---|---|---|
| **New** | Add a section from the [template](#template-for-a-new-rpc) to the page for the RPC's category, in alphabetical order. You may add a "See also" link to it from an existing RPC | Add a line with the RPC's first sentence and `**New in Dash Core X.Y.Z**` |
| **Changed** | Apply each listed change, wording included. Start the description of a new parameter or field with `**Added in Dash Core X.Y.Z**<br>`, and of one that works differently with `**Updated in Dash Core X.Y.Z**<br>` | If the RPC gets a marker, replace the line's old one with `**Updated in Dash Core X.Y.Z**` |
| **Removed field** | Keep the row and replace its description with `**Removed in Dash Core X.Y.Z**`. For a renamed one, change the name instead | As for a changed RPC |
| **Removed RPC** | Move it to `remote-procedure-calls-removed.md`: an `{attention}` box with the version, one sentence on what it did, and the replacement the help or release notes name. Fix "See also" links to the old section. Any other link to it from an RPC outside the table goes on the question list | Move the line to "Removed RPCs", link it to the new place, and end it with `**was removed in Dash Core X.Y.Z**` |
| **Deprecated** | Keep the section or row where it is and add `**Deprecated in Dash Core X.Y.Z**` with the help's deprecation text. Nothing moves to the page of deprecated wallet RPCs, which stays empty | As for a changed RPC |

* **"New in"** is the first release whose `help` lists the RPC, even if it existed as a hidden RPC before. A hidden RPC that already has a section is a changed one.
* **"Updated in"** is only for a notable change to an RPC's arguments, output or functionality. Changed wording, examples or formatting get no marker. Where the table says `check`, compare the old and new text, and the source of both versions if that doesn't settle it: add the marker only if the RPC changed, not if the help was corrected. A row that only says `signature` needs no edit: the pages don't show the help's first line.
* **Subcommands** such as `protx info` share one quick reference line with their family. A new or removed subcommand, or one that gets a marker, marks that line as updated. A removed one also gets a line under "Removed RPCs".
* **Existing examples** stay as they are unless the change made them wrong. Then make a new one with the release and update the version in its heading. `AGENTS.md` says how to make example output. All new example output comes from one script, `scripts/core-regtest-examples/capture-rpc-examples.sh`: add to it, and create it only if it doesn't exist yet. If an example can't be made, leave the old one and put `% TODO: Refresh this example for Dash Core X.Y.Z. <what changed>` above it.
* **The overview page,** `remote-procedure-calls.md`, describes the RPC interface, which has no help text. Correct what the release made wrong. Put new topics on the question list.

### 4. Check

```bash
scripts/core-rpc-tools/rpc-docs.py check local/dash-cli-help-<version>.jsonl --base <commit your branch started from>
```

It prints four lists:

* **Must fix:** RPCs, parameters, fields and markers that are missing, new words in the help that the RPC's section doesn't have, and removed items that are still there. Get this to zero, or explain each line in the report.
* **Changed help text that is not on the page word for word,** and **new page text that is not in the help word for word:** go through every line. Use the help's wording unless only grammar, Markdown or a link differs. Delete text that has no source in the help, except table labels, captions of examples and approved notes.
* **Sections that were edited although their help did not change:** undo the edit, unless the user approved it. "See also" links to an added or removed RPC aren't listed.

The script can't judge types, nesting, or whether two wordings mean the same, and it can miss one of two rows with the same name. The reviewer checks those. It also counts gaps that the pages already had. Don't fix those as part of an update.

The checks in `AGENTS.md` for every change apply too.

### 5. Review

A fresh agent reviews the diff with this file, the table and the output of `check`. It answers only these questions:

1. Is every row of both tables done, on the page and in the quick reference, and is nothing else changed?
2. Do names, types, presence, defaults, nesting and descriptions match the help?
3. Does every line in the two wording lists only differ in grammar, Markdown or links?
4. Are the markers right, and does the source contradict any new or changed help text?

The reviewer doesn't suggest more text or report what the help leaves out. "The page could also mention ..." is not a finding.

### 6. Report

Finish everything that needs no answer, then ask once, at the end. The report has:

* the number of rows done and not done, and what `check` still lists under "Must fix"
* **one question list,** each item with a recommended answer:
  * possible Dash Core fixes: the help's text, the code that contradicts it, and what the page says now
  * behavior changes from the release notes that the help doesn't show: the RPC, and the one sentence to add
  * anything else that was unclear, with the default you used

### 7. Release candidates and the final release

* **Next release candidate:** dump its help and make a new table with `--old local/dash-cli-help-<previous candidate>.jsonl`. It lists only what changed between the two, so rows that are still open in an earlier table have to be finished too. If the previous dump is gone, make it again from its release. Judge its markers against the last final release: what is new since then keeps "New in" or "Added in", and what only the previous candidate had is deleted without "Removed in". Then run `check` without `--old`, so that it covers the whole update.
* **Final release:** do the same. When every row of every table is done, commit the final release's help next to the older ones, in the same pull request:

  ```bash
  mv local/dash-cli-help-<version>.jsonl scripts/core-rpc-tools/
  git add scripts/core-rpc-tools/dash-cli-help-<version>.jsonl
  ```

  Never commit the help of a release candidate, or of a release with open rows: the next update starts from the newest committed file and would skip them. From then on, give `check` the file's new path.

## Template for a new RPC

Repeat the parameter table for each positional argument. Each level of nesting adds an arrow. Don't pad the last column.

````markdown
## GetExampleInfo

:::{versionadded} X.Y.Z
:::

:::{note}
Requires [wallet](../resources/glossary.md#wallet) support (**unavailable on masternodes**).
:::

The [`getexampleinfo` RPC](../api/remote-procedure-calls-wallet.md#getexampleinfo) returns ... (the description from the help).

*Parameter #1---block hash*

| Name | Type | Presence | Description |
| ---- | ---- | -------- | ----------- |
| `blockhash` | string (hex) | Optional<br>(0 or 1) | The help's description. Default: `tip` |

*Result---example information*

| Name | Type | Presence | Description |
| ---- | ---- | -------- | ----------- |
| `result` | object | Required<br>(exactly 1) | What the object is |
| →<br>`entries` | array | Required<br>(exactly 1) | The help's description |
| → →<br>Entry | object | Optional<br>(0 or more) | What each entry is |
| → → →<br>`txid` | string (hex) | Required<br>(exactly 1) | The help's description |

*Example from Dash Core X.Y.Z*

```bash
dash-cli -regtest getexampleinfo
```

Result:

```json
{
}
```

*See also*

* [GetOtherInfo](../api/remote-procedure-calls-wallet.md#getotherinfo): its line from the quick reference.
````

* Leave out the wallet note for RPCs that don't need a wallet.
* Write `*Parameters: none*` if there are none. If the RPC returns `null`, write `*Result---null on success*`.
* If the result depends on a parameter, use one result table for each case.
* A subcommand gets a `###` heading under its family, such as `### ProTx Info`.
* Example output is real output from the release. `AGENTS.md` says how to make it.
