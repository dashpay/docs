# Step 3: Update

Apply the verified findings to the docs with the smallest changes that resolve them. Read [README.md](README.md) first.

## Don't

* Don't rewrite a section unless a finding requires it, and don't improve wording beyond the finding.
* Don't fix other problems you notice. Note them under "Seen outside this area" in the summary.
* Don't look for new findings. That is the next audit's job.
* Don't move or restructure content unless a finding requires it.

## What to apply

Read `findings.md` and `verdicts.md` together.

| Verdict | Status | Action |
|---|---|---|
| `verified` | `open` | Apply |
| `corrected` | `open` | Apply with the verdict's correction in place of the finding's own text |
| `rejected` or `unverified` | any | Skip |
| any | `wont fix` | Skip |
| no verdict | any | Skip, and report that the finding was not verified |

If the Findings checkpoint is on, don't start until the user has seen the summary and given any rulings.

Within a page, fix wrong statements first, then broken examples, then missing content, then version markers and links.

## Rules for the text

* **Smallest change.** Replace a value, extend a sentence or add a row before you rewrite. Keep the surrounding text word for word.
* **Every fact comes from the source.** Before you write a name, value, limit, default, error text, version or line number, read it at the tag yourself. Keep a list of each one and the file and line it came from; it goes under "Applied" in the summary.
  * If two code paths disagree and reading can't settle which applies, skip the finding with the reason "ambiguous at source".
  * Don't turn one case into a general statement ("all X do Y") without reading every case.
  * Use names exactly as the source spells them. Don't invent any.
  * If a value isn't in Core's repository, describe the rule in words and leave the number out.
* **Match the page.** Read the two paragraphs around your change first, and write like them: the same sentence length, terms and formatting. If the page is inconsistent, follow the section you are in.
* **Plain words.** One idea per sentence. No framing sentences such as "It is important to note that". No new terms, and nothing in quotation marks as if it were an established name. After drafting, cut what adds no fact.
* **Fit the page's type.** On a guide or explanation page, write at concept level and link to the reference page for field names and constants. On a reference page, be exact.
* **Keep markup.** Inside links, inline code, roles and directives, change only what the finding needs. Never turn a link into plain text unless the finding says to remove it.
* **Version markers.** Add "Added in Dash Core X.Y.Z" or a `versionadded` or `versionchanged` box only when the finding established the version from Core's history, and only where the page already uses such markers. X.Y.Z is the release without a candidate's suffix.
* **Never remove what still exists.** If a finding asks you to remove something that is still in the source at the tag, skip it with the reason "exists in source".
* **Source links.** When you add or change a link with a line anchor, work the lines out at the ref the link uses and confirm they show what the page cites. Leave links to default branches alone.
* **Translations.** `docs/user/` is translated. Changing a sentence there invalidates its translations, so change only the sentences a finding requires.

If the user redirects an edit, apply their direction and record it.

## Check your work

1. Read each paragraph you wrote once more against its source, as if someone else had written it. This catches wrong bounds, invented names and statements that are too broad.
2. Do the checks that `AGENTS.md` requires before finishing a change, including the clean rebuild with no new warnings.
3. Run the area's own checks from [areas.md](areas.md), if it has any.

## Review

An agent that didn't write the edits reviews the diff with `findings.md` and `verdicts.md`. It answers only these questions:

1. Does every change belong to a finding that was to be applied, and was every such finding applied or skipped with a reason?
2. Does every name, value, limit, default, version and line number in the new text match the source at the tag?
3. Does the new text say anything the finding and its source don't support?

The reviewer doesn't suggest more content or better wording. Fix what it finds before going on.

## Record and hand over

1. In `findings.md`, set each finding you handled to `done` with the commit or `skipped` with the reason. Change nothing else there.
2. Fill in "Applied" in `summary.md`: findings done and skipped, every change that differs from its finding's fix and why, the source of each fact you wrote, and the check results. Record the tokens the step used.
3. Commit on your branch, following the commit rules in `AGENTS.md`.
4. One pull request per area, on the base branch from README, "Before you start". If the Pull request checkpoint is on, show the user the diff summary and wait before you push or open it.
5. Keep the description brief. It says which Core tag the change was checked against and names any change to the files in this folder. Don't refer to the records in `local/`: reviewers can't open them.
