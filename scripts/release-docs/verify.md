# Step 2: Verify

Treat every finding as a claim that may be wrong, and check it against the source before anything is written into the docs. The verifier is a different agent from the auditor. Read [README.md](README.md) first.

A finding can be right that the page is wrong and still propose a wrong fix. That is the main way errors reach the docs, so check the fix as carefully as the problem.

## Don't

* Don't change `findings.md`, and don't edit the docs.
* Don't take the auditor's word for anything. Read the source yourself.
* Don't add new findings. Note anything else you see under "Seen outside this area" in the summary.

## Before you start

1. Read the round's `summary.md` for the docs commit and the Core tag. Read the source at that tag.
2. If you are asked to verify against a newer tag than the audit used, record both, and say in the verdict where the answer changed between them.
3. Read the `findings.md` files of earlier rounds for this area and version, only for findings with the status `wont fix`.

## Check each finding

1. **Page side.** Open the page and confirm it still says what the finding quotes. If the page has already been fixed, the verdict is `rejected`.
2. **Source side.** Read the cited lines at the tag. If they moved, find them. Confirm the source says what "Source shows" claims.
3. **Fix side.** Check every name, number, limit, default, error text, version and line number in the fix against the source. Check that the fix suits the page's type and reads like the page around it; if it doesn't, correct it.
4. **Earlier rulings.** If the user ruled out the same finding in an earlier round, the verdict is `rejected`, with a pointer to that finding.

The auditor's rules apply to you too: default-branch links are never findings, something that still exists in the source stays documented, and a version claim needs Core's history behind it. They are in [audit.md](audit.md).

## When reading doesn't settle it

A claim about behavior that two code paths answer differently can't be settled by reading.

* If a regtest run can show it, do the run with a build of the release and record the commands and output. `AGENTS.md` and `scripts/core-regtest-examples/` say how regtest runs are done here.
* If the run shows that Core contradicts its own help, release notes or stated design, the page keeps the intended text. Record a possible Core bug in the summary.
* If it can't be tested, the verdict is `unverified`. Say what would settle it.

Other cases:

* **Source file not found:** look for the symbol elsewhere, since files move. Found: `corrected` with the right location. Not found: `unverified`.
* **A removal:** `verified` only if the item is absent from the whole tree at the tag. Present anywhere, even gated: `rejected`.
* **A value defined outside Core's repository:** `unverified` for that value, even if the rest of the finding holds, so the update step describes the rule instead of giving the number.

Don't reject a finding only because evidence is missing, and don't verify one because the cited file exists. When unsure, the verdict is `unverified`.

## Finish

1. Write `verdicts.md` in the format in [records.md](records.md), one line for every finding.
2. In `summary.md`, add the verdict counts under "Results", fill in "Possible Core bugs" and "Not checked", and add one line for each finding you corrected or rejected. If the audit has a pattern of errors, such as line numbers that are all off, say so.
3. Record the tokens the step used.
4. Stop here if the Findings checkpoint is on. The lead shows the summary to the user.
