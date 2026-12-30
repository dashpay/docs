# Records

Records are working files. They stay in the main checkout's `local/` folder and are never committed.

```text
local/release-docs/<version>/
  status.md                    whole release: areas and the release-note cross-check
  <area>/<tag>-<n>/            one folder per round, e.g. p2p/v24.0.0-1/
    summary.md
    findings.md
    verdicts.md
```

`<area>` is the short name from [areas.md](areas.md). `<n>` counts the rounds for that area and tag, starting at 1. Write prose in the plain style of the docs, with ASCII hyphens.

## findings.md

Written by the audit. One section per finding:

```markdown
## P2P-003: Protocol version 70242 is missing

- Severity: high
- Confidence: high
- Page: docs/core/reference/p2p-network-protocol-versions.md, table under "Dash Protocol Versions"
- Page says: "As of Dash Core 23.1.0, the most recent protocol version is 70240", and the table's newest row is 70240
- Source shows: `PROTOCOL_VERSION` is 70242
- Source: src/version.h:14 at v24.0.0
- Fix: update the sentence and add a row for 70242 with the changes it introduced
- Status: open
```

* **ID:** the area's short name in capitals and a number. IDs never change and are never reused. A fresh pass continues the numbering.
* **Severity:** `critical` (dangerous or makes a task impossible), `high` (wrong or missing in a way that blocks correct use), `medium` (unclear or incomplete, but usable), `low` (minor inconsistency), `info` (worth tracking, not a defect).
* **Confidence:** `high`, `medium` or `low`.
* **Page:** the file and the heading, table or sentence, exact enough that someone who didn't run the audit can find it.
* **Page says:** what the page says now, quoted where it's short. For something missing, say what the page covers and what it leaves out.
* **Source shows:** what the source says, as a fact that can be checked.
* **Source:** the file and the lines you read, at the tag. A source line is a claim that you read those lines and they support the finding. Don't cite a file you only searched for a name. Add the Core pull request number if you know it.
* **Fix:** the direction of the fix in plain words. Give exact replacement text only for a single value or name that you read at the source.
* **Status:** `open`, then one of:
  * `done` with the commit, set by the update step
  * `skipped` with the reason, set by the update step
  * `wont fix` with the user's reason and the date, set when the user rules it out

One finding per separate problem. Never delete a finding: a ruled-out finding is the record of that decision.

## verdicts.md

Written by the verify step. One line per finding, in the same order:

```markdown
- P2P-003: verified - src/version.h:14 at v24.0.0 has `PROTOCOL_VERSION = 70242`
- P2P-004: corrected - the minimum masternode version is 70242, not 70240 as the finding says (src/version.h:23)
- P2P-007: rejected - the page already says this under "Message Headers"
- P2P-009: unverified - needs a regtest run with two nodes; reading the two code paths doesn't settle it
```

* `verified`: the source confirms the problem and the fix.
* `corrected`: the problem is real, but the finding's facts, fix, page location or severity were wrong. Say what is right.
* `rejected`: the source contradicts the finding, the page is already right, or the user ruled it out in an earlier round.
* `unverified`: it can't be confirmed either way. Say what would settle it.

Each line states the fact you saw at the source. "File exists" and "matches" are not evidence.

## summary.md

Started by the audit, added to by the other steps. This is what the user reads, so keep it short and use these headings:

```markdown
# <Area>: Dash Core <tag>, round <n>

## Scope
Docs branch and commit, Core tag and commit, the version compared from, the pages checked, and whether this is a change-driven round or a full audit.

## Results
Findings by severity, and after verify the number verified, corrected, rejected and unverified.

## Changes checked
One line per Core change looked at for this area: what it is, and the finding it led to or "no docs change".

## Not covered by any page
Core changes in this area that no existing page covers. The user decides whether they get new content.

## Possible Core bugs
Where Core's behavior contradicts its help, release notes or stated design.

## Seen outside this area
File, what was seen, and the source. Not findings.

## Not checked
Anything left unverified, and why.

## Applied
Added by the update step: findings done and skipped, changes that differ from a finding's fix, the source of each fact written, and the check results.

## Token use
| Step | Agent and model | Tokens |
|---|---|---|
```

Leave a heading in place with "None" when it has nothing under it.

## status.md

Kept by the lead for a whole-release update:

```markdown
# Dash Core <version> docs status

Newest tag: v24.0.0

## Areas
| Area | Round | State | Pull request |
|---|---|---|---|
| p2p | v24.0.0-1 | findings checkpoint | |

## Release notes
| Item | Covered by |
|---|---|
| <item> | p2p (#615) |
| <item> | no docs change |
| <item> | |
```

State is one of: not started, audit, verify, findings checkpoint, update, pull request open, merged.
