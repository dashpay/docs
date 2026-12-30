# Updating the docs for a Dash Core release

This is the process for bringing the docs up to date with a new Dash Core version. Follow it when you are asked to update the docs, or one area of them, for a Core release or release candidate. Read all of this file first, then the file for the step you are doing. Give other agents the paths to these files instead of your own summary of them.

Everything the process needs is in this folder and in `AGENTS.md`. Don't rely on anything that is only in an agent's memory or in a brief.

## The process in short

The docs are split into areas, listed in [areas.md](areas.md). Each area goes through three steps:

1. **Audit** ([audit.md](audit.md)): work out what changed in Core for the area and compare the pages with the source. Write findings. Edit nothing.
2. **Verify** ([verify.md](verify.md)): recheck every finding and its proposed fix against the source.
3. **Update** ([update.md](update.md)): make the smallest edits that resolve the verified findings, have them reviewed, and open one pull request for the area.

The verifier must not be the agent that audited, and the reviewer of the edits must not be the agent that wrote them.

Findings, verdicts and the summary use the formats in [records.md](records.md).

One pass does not find everything. After an area's pull request is merged, a fresh audit by an agent that hasn't seen the earlier work repeats the three steps. The user decides when an area is done. The starting bar is that a fresh audit finds nothing above low severity.

## Rules for every step

* **Core's source at the release tag is the only authority.** Release notes, pull request descriptions and existing docs only point to where to look.
* **Read the source at the tag,** with `git show <tag>:<path>` and `git grep <text> <tag>`, never from a working tree. A working tree can be on another branch.
* **Never guess.** What you can't confirm is reported as unverified and left out of the docs.
* **Docs describe intended behavior.** If Core's behavior contradicts its own help, release notes or stated design, keep the intended text and report a possible Core bug to the user. Don't document a workaround.
* **Stay in your area.** Note what you see elsewhere in the summary and leave it alone.
* **Every round is change-driven** unless the user asks for a full audit of every page.

## Before you start

1. **Version and tag.** Use the final release's tag, or the newest release candidate if the final isn't out. Write down the tag and its commit.
2. **Base branch.** Work for a new Core version is based on `develop` and its pull requests target `develop`. A version is new until the docs' default branch is named for it, even after Core has released it. Updates for the version the default branch is named for use that branch. If the person or tool that started you names a different base for a new version, ask.
3. **Core source and build.** You need a Dash Core git checkout that has the release's tags. For regtest tests you also need a build of the release; step 1 of `scripts/core-rpc-tools/README.md` says how to get one and how to run it safely.
4. **Records folder.** Records go in `local/release-docs/<version>/` in the main checkout, where `<version>` is the release without a candidate's suffix, such as `24.1.0`. The main checkout is the first path that `git worktree list` prints; don't use your worktree's own `local/`. Git ignores `local/`. It is the one place in the main checkout you may write. [records.md](records.md) has the layout.
5. **What is already done.** Read the version's records folder and the open and merged pull requests for the version, so you don't repeat an area that someone has in hand.

## One area or the whole release

* **One area:** run the three steps for it.
* **The whole release:** you are the lead. Start each area in [areas.md](areas.md) through its three steps, with its own branch and pull request. Areas are independent, so they can run one after another or side by side. Keep `local/release-docs/<version>/status.md` up to date as described in [records.md](records.md).

If your instructions tell you to put together a team, use it for the steps: one agent audits, a different one verifies, one writes, and one that didn't write reviews the edits. If your instructions tell you to proceed without approval, the checkpoints below still apply.

The verifier should run on a different model from the auditor when one is available. In the maintainers' setup Claude audits and writes, and Codex verifies.

## Checkpoints

Stop and report to the user at each checkpoint that is switched on:

| Checkpoint | When | On |
|---|---|---|
| Plan | Whole release only: before starting the areas, show the area list and the release-note cross-check | yes |
| Findings | After verify, before any page is edited: show the summary | yes |
| Pull request | Before pushing or opening the pull request | yes |
| Judgment calls | A possible Core bug, a change that no page covers, or anything the rules don't settle | yes |
| Done | The user decides whether another pass is needed | yes |

A checkpoint that is switched off is skipped: carry on and include what you would have shown in your final report. Only the user switches checkpoints off, by changing this table.

At the Findings checkpoint the user may rule findings out. Whoever showed the summary records each ruling and its reason in the findings file, so later passes don't raise it again. A lead running several areas may show their summaries together.

## Release-note cross-check

Each area works out its own changes, so something can fall between areas. For the whole release, list the items of Core's release notes (`doc/release-notes.md` at the tag) in `status.md`, and mark each one with the area that covered it or "no docs change". Items nobody covered are reported at the Done checkpoint.

## A new release candidate

Finish the open pull requests first. Then run another round:

* If the area's last round against the previous candidate was completed, the round covers only what changed between the two candidates.
* Otherwise it covers everything since the area's last completed version.

## The final release

Run a last round against the final tag. The lead then does the one-off tasks, in a pull request of their own:

* Finish the RPC workflow's final-release step (`scripts/core-rpc-tools/README.md`)
* Run `scripts/core-regtest-examples/run-wallet-recovery-checks.sh`
* Fill in the release date where pages give one, and point source links that should be pinned at the final tag
* Update the version settings in `conf.py` and the `AGENTS.md` lines that name the current version
* Retake the screenshots that changed (`scripts/dash-qt-screenshots/README.md`)
* Refresh translations
* Set "Last completed" in [areas.md](areas.md) to the final version for every finished area

Download links are updated by automation; see `AGENTS.md`.

## Token use

Record the tokens each step used in the area's summary, from whatever your tooling reports for the agents that did the step. If it reports nothing, write "not reported".

## Improving this process

If a rule here is wrong, unclear or missing, fix it in the same pull request as the docs change that showed the problem, and say so in the description. The same goes for an area's notes in [areas.md](areas.md). The next release starts from these files.
