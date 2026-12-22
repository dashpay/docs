# Dash Core Regtest Example Capture

This directory contains tools that run Dash Core examples from the docs on a real regtest node:

* `capture-rest-examples.sh` regenerates the examples on the [HTTP REST requests](../../docs/core/api/http-rest-requests.md) page.
* `capture-rpc-examples.sh` regenerates the RPC reference examples that need several setup steps, such as UTXO snapshots and packages (see [RPC Examples](#rpc-examples)).
* `run-transaction-tutorials.sh` runs the [transaction tutorials](../../docs/core/examples/transaction-tutorial.md) end to end (see [Transaction Tutorials](#transaction-tutorials)).
* `capture-multisig-example.sh` regenerates the multisig example in the [Dash Core advanced topics](../../docs/user/wallets/dashcore/advanced.rst) page (see [Multisig Example](#multisig-example)).
* `run-wallet-recovery-checks.sh` checks that the wallet backup, restore, and recovery commands in the user docs still work (see [Wallet Recovery Checks](#wallet-recovery-checks)).

## Overview

`capture-rest-examples.sh`:

1. Starts a fresh, isolated regtest node (`-rest -txindex -blockfilterindex=basic -server -listen=0 -disablewallet`)
2. Builds a small, deterministic chain and mempool (see [Chain Contents](#chain-contents))
3. Requests every REST endpoint shown on the page, in every format the page shows, plus several error cases
4. Writes each response to a named file in the output directory
5. Stops the node

Running the script twice with the same Dash Core build produces identical output, so a regenerated example only changes where Dash Core itself changed.

**Rule:** Examples on the REST page come from this script. Do not hand-edit hashes, amounts, or other output in those examples; change the script and regenerate instead. Trimming output (for example, truncating a long list) is fine if the page says so.

## Prerequisites

* **dashd** and **dash-cli** from the Dash Core version being documented
* **curl**
* **Python 3**: For JSON pretty-printing (no extra packages)
* **Bash**

## Usage

```bash
cd scripts/core-regtest-examples

# Required: directory containing dashd and dash-cli
DASH_BIN="$HOME/code/dash/src" ./capture-rest-examples.sh

# Choose the output directory
DASH_BIN="$HOME/dashcore-24.0.0/bin" OUT_DIR=/tmp/rest-24.0.0 ./capture-rest-examples.sh
```

**Configuration via Environment Variables**:

| Variable | Default | Description |
|----------|---------|-------------|
| `DASH_BIN` | (required) | Directory containing `dashd` and `dash-cli` |
| `OUT_DIR` | New temp dir | Where responses are written |
| `DATADIR` | New temp dir | Node data directory. Must be empty or not exist. A temp datadir is removed on exit |
| `KEEP_DATADIR` | `0` | Set to `1` to keep a temp datadir after the run |
| `P2P_PORT` | `26661` | P2P port (the node does not listen, but the port is set explicitly) |
| `RPC_PORT` | `26662` | RPC and REST port |

The default ports differ from the standard regtest ports (19899 P2P, 19898 RPC), so the script can run next to a normal regtest node. The docs show the standard regtest port (`curl http://localhost:19898/rest/...`); `manifest.tsv` lists each request in that form.

## Chain Contents

All coins are mined to and spent from a fixed, hard-coded **regtest-only** key. The keys are SHA-256 hashes of fixed labels and are public; never use them on mainnet or testnet.

| Height | Contents |
|--------|----------|
| 1-605 | Coinbase-only blocks paying the miner address. DIP0003, v20, and MN_RR activate at 432 and withdrawals at 600 (regtest `CRegTestParams` in `src/chainparams.cpp`), so later blocks carry a version 3 CbTx (`cbTx` in the JSON). Since Dash Core 24.1, v24 also activates at 432, so they carry a version 4 CbTx, and every block hash after that differs from the 24.0 output |
| 606 | Coinbase plus one confirmed transaction: spends the block 1 coinbase, pays 10 DASH to the recipient address and the change to the miner address. Used for the Block, Block/NoTxDetails, BlockFilter, BlockFilterHeaders, BlockHashByHeight, Headers, DeploymentInfo, Tx, and GetUtxos examples |
| 607-610 | Coinbase-only blocks (tip is 610, so block 606 has 5 confirmations) |
| Mempool | Parent: spends the block 2 coinbase, pays 5 DASH to the recipient address. Child: spends the parent's change output, pays 1 DASH to the recipient address. The child depends on the parent, so `depends` and `spentby` are populated |

Each example transaction pays a fee of 0.00001 DASH. The GetUtxos example queries the confirmed transaction's output 0 and the mempool parent's output 0 with `checkmempool`, so it shows both a confirmed UTXO and an unconfirmed one (height `2147483647`).

No masternodes or quorums exist, so `chainlock` and `instantlock` are always `false` and the CbTx merkle roots are all zeros.

## Output Files

| File | Endpoint |
|------|----------|
| `block.hex`, `block.json` | `/rest/block/<hash>` |
| `block-notxdetails.hex`, `block-notxdetails.json` | `/rest/block/notxdetails/<hash>` |
| `blockfilter.hex`, `blockfilter.json` | `/rest/blockfilter/basic/<hash>` |
| `blockfilterheaders.hex`, `blockfilterheaders.json` | `/rest/blockfilterheaders/basic/<hash>?count=2` |
| `blockhashbyheight.hex`, `blockhashbyheight.json` | `/rest/blockhashbyheight/<height>` |
| `chaininfo.json` | `/rest/chaininfo` |
| `deploymentinfo.json`, `deploymentinfo-block.json` | `/rest/deploymentinfo` (tip and block 606) |
| `getutxos.hex`, `getutxos.json` | `/rest/getutxos/checkmempool/...` |
| `headers.hex`, `headers.json` | `/rest/headers/<hash>?count=2` |
| `headers-deprecated.hex`, `headers-deprecated.json` | `/rest/headers/2/<hash>` (deprecated path form, still served) |
| `mempool-contents.json`, `mempool-contents-txids.json`, `mempool-contents-txids-sequence.json` | `/rest/mempool/contents` (default, `verbose=false`, and `verbose=false&mempool_sequence=true`) |
| `mempool-info.json` | `/rest/mempool/info` |
| `tx.hex`, `tx.json` | `/rest/tx/<txid>` |
| `error-*.txt` | Error responses for several endpoints (not all are documented on the page) |

Each `.json` response also has a `.pretty.json` copy (2-space indentation, numbers kept exactly as the node wrote them), and each `.hex` response has a `.wrapped.txt` copy (64 characters per line with trailing `\`), matching how the docs show them.

Other files:

* `version.txt` - `dashd -version` first line
* `context.txt` - addresses, block hashes, and TXIDs used in the run
* `manifest.tsv` - each file with its HTTP status and the docs-form URL

## Determinism Notes

* The node starts with `-mocktime`, and each block is mined after `setmocktime` advances the clock by 150 seconds (block 1 is at `1767225600`, 2026-01-01 UTC). Block times, mempool entry times, and hashes are therefore fixed.
* Transactions are built with `createrawtransaction` and signed with `signrawtransactionwithkey`, which uses deterministic (RFC 6979) signatures. No wallet is loaded.
* Two consecutive runs on the same machine produced byte-identical output, including `size_on_disk` (ChainInfo) and `usage` (MemPool/Info).
* `size_on_disk` and `usage` depend on on-disk and in-memory layout, so they may differ between platforms or Dash Core builds even when everything else matches.
* Any change to the chain layout constants at the top of the script (start time, spacing, heights, fee, keys) changes every hash in the output. Change them only on purpose, and then regenerate every example on the page.

## RPC Examples

`capture-rpc-examples.sh` starts two fresh, isolated regtest nodes and captures examples for the [RPC reference](../../docs/core/api/remote-procedure-calls.md) pages. It takes about 10 seconds.

```bash
DASH_BIN="$HOME/code/dash/src" OUT_DIR=/tmp/rpc-examples ./capture-rpc-examples.sh
```

1. The `source` node mines 610 blocks and writes a UTXO snapshot with `dumptxoutset`. It then mines 10 more blocks and captures the package, prioritisation, burn limit, mempool, PSBT, deployment, index, `scanblocks`, and address manager examples.
2. The `target` node gets the block headers, loads the snapshot with `loadtxoutset`, and captures `getchainstates` and the errors of RPCs that are unavailable during background validation.
3. The `target` node connects to the `source` node, finishes validation, and imports the `source` node's mempool.

Each command and its output go to a numbered file (`NN-<name>.txt`) whose first line is the command. It includes `-regtest`; keep that flag in the docs so that readers don't take the output for mainnet's. The script fails if a command returns an error where the example needs a result, or the other way around. It takes the same `DASH_BIN`, `OUT_DIR`, `DATADIR`, and `KEEP_DATADIR` variables as `capture-rest-examples.sh`, but `OUT_DIR` must be empty or not exist. `BASE_PORT` (default `26721`) is the first of the four consecutive ports it uses.

* Regtest nodes only accept the snapshots they are told about, so the script passes the values that `dumptxoutset` printed to the `target` node with `-assumeutxodata`, a regtest-only option.
* The data directory in the output is replaced with `/home/user/.dashcore`.
* The chain uses the same keys, start time, and block spacing as `capture-rest-examples.sh`, and repeated runs with the same Dash Core build produce identical output.

## Transaction Tutorials

`run-transaction-tutorials.sh` starts a fresh, isolated regtest node, creates the legacy wallet from the tutorial setup, and runs the equivalent of the commands on each transaction tutorial page in order: simple spending, simple raw transaction, complex raw transaction, offline signing, and P2SH multisig. Each step's output goes to a numbered file in the output directory, followed by an `exit=<status>` line. The script fails if any step other than offline signing step 5a (which is meant to fail) returns an error.

```bash
DASH_BIN="$HOME/code/dash/src" OUT_DIR=/tmp/tutorials ./run-transaction-tutorials.sh
```

It takes the same `DASH_BIN`, `OUT_DIR`, `DATADIR`, `KEEP_DATADIR`, `P2P_PORT` (default `26671`), and `RPC_PORT` (default `26672`) variables as `capture-rest-examples.sh`. Legacy wallets need Dash Core built with Berkeley DB support, which the release binaries include.

The output is not deterministic: the wallet creates new keys on every run, so addresses, keys, and TXIDs change. When you refresh a tutorial page, paste the output from a single run so that values the text refers to later (TXIDs, addresses, and amounts) stay consistent.

## Multisig Example

`capture-multisig-example.sh` starts a fresh, isolated regtest node, creates descriptor wallets named `seller`, `buyer`, and `arbiter` (and a `miner` wallet that mines the blocks), funds the buyer, and runs the commands from the Multisignature section of the [Dash Core advanced topics](../../docs/user/wallets/dashcore/advanced.rst) page in order: create the three addresses, create the 2-of-3 multisig address, fund it, and spend it with a PSBT that the seller and buyer each sign.

```bash
DASH_BIN="$HOME/code/dash/src" OUT_DIR=/tmp/multisig ./capture-multisig-example.sh
```

It takes the same `DASH_BIN`, `OUT_DIR`, `DATADIR`, `KEEP_DATADIR`, `P2P_PORT` (default `26681`), and `RPC_PORT` (default `26682`) variables as `capture-rest-examples.sh`. `OUT_DIR` must not hold output from an earlier run. The script fails if any command returns an error or the PSBT is not complete after the second signature.

Each command and its output go to a numbered file (`NN-<party>-<rpc>.txt`) whose first line is the command as the page shows it. `multisig-example.rst` has every literal block from the page, in page order, with the `<party>@dash:~$ ./dash-cli` prompts and the same trimming as the page (`vin` and the raw `hex` in the `getrawtransaction` output become `[...]`). Each block starts with an RST comment naming its step, which is not part of the page.

**Rule:** Examples in the Multisignature section come from this script. Do not hand-edit them; change the script and regenerate instead.

Running the script twice with the same Dash Core build produces identical output:

* Each wallet comes from the BIP39 test mnemonic (`abandon abandon ... about`, also used by `scripts/dash-qt-screenshots`) with the wallet's name as the mnemonic passphrase. These keys are public; never use them on mainnet or testnet.
* The node starts with `-mocktime`, and each block is mined after `setmocktime` advances the clock by 150 seconds (block 1 is at `1767225600`, 2026-01-01 UTC). Before step 1 the clock jumps 9 hours ahead.
* The wallet makes two random choices when it sends, and the buyer's `sendtoaddress` in step 3 avoids both. The buyer's only coin is 0.250005 DASH, so the payment leaves no change output to place at a random position. The tip is more than 8 hours old when the buyer sends, so the wallet sets the locktime to 0 instead of the tip height, which it sometimes lowers at random. The script fails if the funding transaction has a change output or a nonzero locktime.
* The setup transaction that pays the buyer's coin is a raw transaction with fixed inputs and outputs, and all signatures are deterministic (RFC 6979).

## Wallet Recovery Checks

`run-wallet-recovery-checks.sh` runs the wallet backup, restore, and recovery commands from the user docs (the Dash Core advanced, backup, and interface pages, and the recovery and paper wallet pages) on a fresh regtest node and checks that they still work the way the pages describe. Run it for each new Dash Core release. A failed check means a documented command changed.

```bash
DASH_BIN="$HOME/code/dash/src" ./run-wallet-recovery-checks.sh
```

`DASH_BIN` must contain `dashd`, `dash-cli`, and `dash-wallet` built with Berkeley DB support, as the release binaries are. The script header describes the optional `OUT_DIR`, `DATADIR`, `P2P_PORT` (default `26701`), and `RPC_PORT` (default `26702`) variables.

The script never deletes anything. Each run creates a new, private temp directory (about 30 MB), and a given `OUT_DIR` or `DATADIR` must not exist. In that directory, `checks.txt` lists each check as `PASS` or `FAIL`, the numbered files hold each command and its output, and `datadir/` keeps the wallets for inspection.
