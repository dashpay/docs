# Docs areas

Each area is audited, verified and updated separately and gets its own pull request. The areas cover every folder under `docs/core/` and `docs/user/` except `docs/core/dips/`, which is generated. `docs/core/index.md` belongs to `guide`.

"Last completed" is the last final Core release the area was completely updated to. A change-driven round compares from it. It is set as part of the final-release tasks, never for a release candidate.

| Area | Pages | Last completed |
|---|---|---|
| `rpc` | `docs/core/api/remote-procedure-calls-*.md` and `remote-procedure-call-quick-reference.md` | 24.0.0 |
| `api` | The rest of `docs/core/api/`, including the RPC overview page `remote-procedure-calls.md` | 24.0.0 |
| `programs` | `docs/core/dashcore/` | 24.0.0 |
| `p2p` | `docs/core/reference/p2p-network*.md` | 24.0.0 |
| `reference` | The rest of `docs/core/reference/` | 24.0.0 |
| `guide` | `docs/core/guide/` | 24.0.0 |
| `examples` | `docs/core/examples/` | 24.0.0 |
| `glossary` | `docs/core/resources/` | 24.0.0 |
| `wallets` | `docs/user/wallets/` | 24.0.0 |
| `masternodes` | `docs/user/masternodes/` | 24.0.0 |
| `governance` | `docs/user/governance/` | 24.0.0 |
| `user-other` | The rest of `docs/user/` | 24.0.0 |

## Area notes

Notes say what is particular to an area: the Core source paths behind its pages, its tools and checks, and its page types. Write or correct an area's notes when you work on it, in the same pull request. An area without notes hasn't been through this process yet: work the source paths out from what its pages describe, and add them.

Unless the notes say otherwise, pages under `docs/core/reference/` and `docs/core/api/` are reference pages, pages under `docs/core/guide/` are explanation pages, pages under `docs/core/examples/` are tutorials, and pages under `docs/user/` are guides for users and operators.

### rpc

This area has its own workflow: `scripts/core-rpc-tools/README.md`. Follow it in place of the three steps here. Its rule that the RPC help supplies the content replaces "Core's source is the only authority" for these pages. From this process, the base branch, the Pull request and Judgment calls checkpoints and the token record still apply. The workflow's report (its step 6) takes the place of the Findings checkpoint, and its table and report are the area's record.

### api

* Example output on `http-rest-requests.md` comes from `scripts/core-regtest-examples/capture-rest-examples.sh`. Change the script and regenerate; don't edit the output by hand.

### programs

* The `dashd`, `dash-qt` and `dash-cli` pages are generated from the programs' help with `scripts/core-help-parsing.sh`. Regenerate them from the release's build in the update step instead of auditing them line by line. The review of the edits covers the diff.
* The `dash-tx`, `dash-wallet` and configuration file pages are audited in the normal way.

### examples

* `scripts/core-regtest-examples/run-transaction-tutorials.sh` runs the transaction tutorials on regtest. Run it against the release's build as part of verify.

### wallets

* The pages driven by Core releases are mainly under `docs/user/wallets/dashcore/`. Pages for other wallets change with those wallets, not with Core.
* Screenshots of Dash Core follow `scripts/dash-qt-screenshots/README.md`.
* The multisig example in `dashcore/advanced.rst` comes from `scripts/core-regtest-examples/capture-multisig-example.sh`.
* `scripts/core-regtest-examples/run-wallet-recovery-checks.sh` checks the backup, restore and recovery commands. A failure means a documented command changed.
