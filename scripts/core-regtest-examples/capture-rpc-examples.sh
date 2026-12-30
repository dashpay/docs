#!/usr/bin/env bash
#
# capture-rpc-examples.sh
#
# Start fresh, isolated Dash Core regtest nodes, build a small deterministic
# chain, and run RPC examples shown on the
# docs/core/api/remote-procedure-calls-*.md pages.
#
# Output in OUT_DIR:
#   <rpc>.md      The command and its output, formatted the way the pages show
#                 them. It goes below "Example from Dash Core X.Y.Z"
#   version.txt   dashd -version first line
#
# Running the script twice with the same Dash Core build produces identical
# output.
#
# Usage:
#   DASH_BIN=/path/to/dash/bin ./capture-rpc-examples.sh
#
# Overrides (environment variables):
#   DASH_BIN   Directory containing dashd and dash-cli (required)
#   OUT_DIR    Where to write the examples (default: new temp dir)
#   DATADIR    Data directory of the nodes; must be empty or not exist
#              (default: new temp dir, removed on exit)
#   P2P_PORT   P2P port (default: 26711; the nodes run with -listen=0)
#   RPC_PORT   RPC port (default: 26721; the second node uses the next one)
#   KEEP_DATADIR=1  Keep DATADIR after the run (default: remove a temp DATADIR)
#
# Dependencies: bash, python3.
#
set -euo pipefail

# ---- Config ------------------------------------------------------------------
: "${DASH_BIN:?set DASH_BIN to the directory containing dashd and dash-cli}"
DASHD="$DASH_BIN/dashd"
CLI_BIN="$DASH_BIN/dash-cli"
OUT_DIR="${OUT_DIR:-$(mktemp -d -t dash-rpc-examples.XXXXXX)}"
P2P_PORT="${P2P_PORT:-26711}"
RPC_PORT="${RPC_PORT:-26721}"

# Example layout. Changing any of these changes every hash in the output.
MOCKTIME_START=1767225600 # 2026-01-01T00:00:00Z, one spacing before block 1
BLOCK_SPACING=150         # seconds between blocks (regtest target spacing)
TX_FEE=0.00001            # fee of each example transaction
# Public, regtest-only keys: NEVER use these on mainnet or testnet. The miner's
# key is the one in capture-rest-examples.sh. The mnemonic is the BIP39 test
# mnemonic, also used by scripts/dash-qt-screenshots.
MINER_KEY="cMvdAragzPXRBtuZ1bLqYP3gSMmYddKyXPA24hxjRSChpd7hk9JV"
MNEMONIC="abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon about"
# The examples show this in place of the temporary data directory
SHOWN_DATADIR="/path/to/datadir"
# ------------------------------------------------------------------------------

for bin in "$DASHD" "$CLI_BIN"; do
  if [[ ! -x "$bin" ]]; then
    echo "error: not found or not executable: $bin" >&2
    exit 1
  fi
done
command -v python3 >/dev/null || { echo "error: python3 is required" >&2; exit 1; }

TEMP_DATADIR=0
if [[ -z "${DATADIR:-}" ]]; then
  DATADIR="$(mktemp -d -t dash-rpc-datadir.XXXXXX)"
  TEMP_DATADIR=1
elif [[ -e "$DATADIR" && -n "$(ls -A "$DATADIR")" ]]; then
  echo "error: DATADIR must be empty or not exist: $DATADIR" >&2
  exit 1
fi
mkdir -p "$DATADIR/main" "$DATADIR/snapshot" "$OUT_DIR"

NODE=main # the node that cli and example talk to: main or snapshot
cli() {
  local port="$RPC_PORT"
  [[ "$NODE" == main ]] || port=$((RPC_PORT + 1))
  "$CLI_BIN" -regtest -datadir="$DATADIR/$NODE" -rpcport="$port" "$@"
}

# start_node <main|snapshot> [args...] - start a node and make it the current one
STARTED=()
start_node() {
  NODE="$1"
  shift
  local offset=0
  [[ "$NODE" == main ]] || offset=1
  "$DASHD" -regtest -datadir="$DATADIR/$NODE" -daemonwait -mocktime="$MOCKTIME" \
    -port="$((P2P_PORT + offset))" -rpcport="$((RPC_PORT + offset))" \
    -listen=0 -connect=0 "$@" >/dev/null
  STARTED+=("$NODE")
  cli -rpcwait -rpcwaittimeout=60 getblockcount >/dev/null
}

cleanup() {
  local running=0
  for NODE in "${STARTED[@]}"; do
    cli stop >/dev/null 2>&1 || true
    # Wait for dashd to exit so the datadir can be removed safely
    for _ in $(seq 1 60); do
      [[ -f "$DATADIR/$NODE/regtest/dashd.pid" ]] || break
      sleep 0.5
    done
    if [[ -f "$DATADIR/$NODE/regtest/dashd.pid" ]]; then
      echo "warning: dashd did not stop; leaving datadir $DATADIR in place" >&2
      running=1
    fi
  done
  if [[ "$running" == 0 && "$TEMP_DATADIR" == 1 && "${KEEP_DATADIR:-0}" != 1 ]]; then
    rm -rf "$DATADIR"
  fi
}
trap cleanup EXIT

# json_get <python-expression> - evaluate an expression over JSON `d` on stdin
json_get() {
  python3 -c 'import json, sys; d = json.load(sys.stdin, parse_float=str); print(eval(sys.argv[1]))' "$1"
}

# example <rpc> [args...] - run an RPC, write the command and its output to
# <rpc>.md (or $EXAMPLE.md, for another example of the same RPC), and set RESULT
# to the output
example() {
  RESULT="$(cli "$@")"
  python3 - "$OUT_DIR/${EXAMPLE:-$1}.md" "$DATADIR/$NODE" "$SHOWN_DATADIR" "$RESULT" "$@" <<'EOF'
import sys
path, datadir, shown, result, *args = sys.argv[1:]
def quote(arg):
    if arg == "*":
        return '"*"'
    return "'" + arg + "'" if arg[:1] in "[{" else arg
command = " ".join(["dash-cli", "-regtest", *map(quote, args)])
text = f"```bash\n{command}\n```\n\nResult:\n\n```json\n{result}\n```\n"
with open(path, "w") as file:
    file.write(text.replace(datadir, shown))
EOF
}

# mine <count> - mine blocks to the miner address, BLOCK_SPACING seconds apart
mine() {
  for _ in $(seq 1 "$1"); do
    MOCKTIME=$((MOCKTIME + BLOCK_SPACING))
    cli setmocktime "$MOCKTIME"
    cli generatetoaddress 1 "$MINER_ADDR" >/dev/null
  done
}

# mine_to <height> - mine blocks until the chain has that height
mine_to() {
  local height
  height=$(cli getblockcount)
  if ((height > $1)); then
    echo "error: the chain is already at height $height, but an example needs $1" >&2
    exit 1
  fi
  mine $(($1 - height))
}

# require <python-expression> <what> - stop if the expression over the last
# example's JSON `d` is not true, because the example lacks what it should show
require() {
  if [[ "$(json_get "bool($1)" <<< "$RESULT")" != True ]]; then
    echo "error: the example does not show $2" >&2
    exit 1
  fi
}

# subtract <amount>... - the first amount minus the others
subtract() {
  python3 -c 'import sys; from decimal import Decimal as D; v = [D(a) for a in sys.argv[1:]]; print(f"{v[0] - sum(v[1:]):.8f}")' "$@"
}

# miner_output - set TXID, VOUT, VALUE, and SCRIPT to the output that pays the
# miner in the decoded transaction on stdin
miner_output() {
  read -r TXID VOUT VALUE SCRIPT < <(json_get "next(f\"{d['txid']} {o['n']} {o['value']} {o['scriptPubKey']['hex']}\" for o in d['vout'] if o['scriptPubKey'].get('address') == '$MINER_ADDR')")
}

# coinbase <height> - miner_output for that block's coinbase
coinbase() {
  miner_output < <(cli getblock "$(cli getblockhash "$1")" 2 | python3 -c 'import json, sys; json.dump(json.load(sys.stdin)["tx"][0], sys.stdout)')
}

# miner_tx <height> <amount> - set TX to a signed transaction that spends that
# block's coinbase, pays the amount to the wallet, and returns the change to
# the miner. Raw transactions have no random change position or locktime.
miner_tx() {
  coinbase "$1"
  TX=$(cli createrawtransaction "[{\"txid\":\"$TXID\",\"vout\":$VOUT}]" \
    "{\"$WALLET_ADDR\":$2,\"$MINER_ADDR\":$(subtract "$VALUE" "$2" "$TX_FEE")}")
  TX=$(cli signrawtransactionwithkey "$TX" "[\"$MINER_KEY\"]" | json_get 'd["hex"]')
}

# Without -datadir, even -version writes settings.json to the default data directory
"$DASHD" -datadir="$DATADIR/main" -version | head -n 1 > "$OUT_DIR/version.txt"
echo "dashd: $(cat "$OUT_DIR/version.txt")"
echo "datadir: $DATADIR"
echo "output: $OUT_DIR"

# ---- Chain -------------------------------------------------------------------
MOCKTIME=$MOCKTIME_START
start_node main

MINER_DESC="pkh($MINER_KEY)"
MINER_ADDR=$(cli deriveaddresses "$(cli getdescriptorinfo "$MINER_DESC" | json_get 'd["descriptor"]')" | json_get 'd[0]')

cli -named createwallet wallet_name=example blank=true >/dev/null
cli upgradetohd "$MNEMONIC" >/dev/null
WALLET_ADDR=$(cli getnewaddress "Example")

mine 110

# Block 111: the wallet receives 10 DASH
miner_tx 1 10
RECEIVE_TXID=$(cli sendrawtransaction "$TX")
mine 1
RECEIVE_BLOCK=$(cli getbestblockhash)

# Block 112: the wallet pays 1 DASH to the miner
RECEIVE_VOUT=$(cli gettransaction "$RECEIVE_TXID" | json_get 'd["details"][0]["vout"]')
TX=$(cli createrawtransaction "[{\"txid\":\"$RECEIVE_TXID\",\"vout\":$RECEIVE_VOUT}]" \
  "{\"$MINER_ADDR\":1,\"$(cli getrawchangeaddress)\":$(subtract 10 1 "$TX_FEE")}")
cli sendrawtransaction "$(cli signrawtransactionwithwallet "$TX" | json_get 'd["hex"]')" >/dev/null
mine 1

# Block 113: the wallet receives 5 DASH
miner_tx 2 5
cli sendrawtransaction "$TX" >/dev/null
mine 6

# ---- Chain and UTXO set ------------------------------------------------------
example gettxoutsetinfo
example scantxoutset start "[\"addr($WALLET_ADDR)\"]"

# ---- Wallet ------------------------------------------------------------------
example gettransaction "$RECEIVE_TXID"
example listtransactions "*" 1
example listsinceblock "$RECEIVE_BLOCK"
example getwalletinfo
example getnewoperatorkey
example getoperatorkey 0

# ---- Network -----------------------------------------------------------------
example getnetworkinfo
cli addpeeraddress 1.2.3.4 19899 true >/dev/null
for address in 5.6.7.8 9.10.11.12 13.14.15.16; do
  cli addpeeraddress "$address" 19899 >/dev/null
done
example getaddrmaninfo

# ---- Logging -----------------------------------------------------------------
example logging '["llmq", "chainlocks"]'
EXAMPLE=logging-exclude example logging '[]' '["chainlocks"]'

# ---- PSBT --------------------------------------------------------------------
coinbase 3
PSBT=$(cli createpsbt "[{\"txid\":\"$TXID\",\"vout\":$VOUT}]" \
  "{\"$WALLET_ADDR\":$(subtract "$VALUE" "$TX_FEE")}")
example descriptorprocesspsbt "$PSBT" "[\"$MINER_DESC\"]"
require 'd["complete"]' "a complete PSBT"

# ---- Mempool -----------------------------------------------------------------
# A package: a parent, and a child that spends the parent's change
miner_tx 4 5
PARENT="$TX"
miner_output < <(cli decoderawtransaction "$PARENT")
TX=$(cli createrawtransaction "[{\"txid\":\"$TXID\",\"vout\":$VOUT}]" \
  "{\"$MINER_ADDR\":$(subtract "$VALUE" "$TX_FEE")}")
CHILD=$(cli signrawtransactionwithkey "$TX" "[\"$MINER_KEY\"]" \
  "[{\"txid\":\"$TXID\",\"vout\":$VOUT,\"scriptPubKey\":\"$SCRIPT\",\"amount\":$VALUE}]" | json_get 'd["hex"]')
example submitpackage "[\"$PARENT\",\"$CHILD\"]"
cli prioritisetransaction "$TXID" 10000 >/dev/null
example getprioritisedtransactions
example getmempoolinfo
cli savemempool >/dev/null
cp "$DATADIR/main/regtest/mempool.dat" "$DATADIR/main/mempool.dat"
example importmempool "$DATADIR/main/mempool.dat"

# ---- Deployments -------------------------------------------------------------
# At height 150 the testdummy deployment is signalling, so its entry has statistics
mine_to 150
example getdeploymentinfo
require 'any("statistics" in i.get("bip9", {}) for i in d["deployments"].values())' "a deployment that is signalling"

# ---- UTXO snapshot -----------------------------------------------------------
# The snapshot has quorum data only after DIP3 activates (432), and not every
# height after that can be exported. 640 can.
mine_to 640
example dumptxoutset utxo.dat
require 'any("rotation_cycles" in q for q in d["evo"]["quorums"])' "quorum data"
BASE_HEIGHT=$(json_get 'd["base_height"]' <<< "$RESULT")
ASSUMEUTXO=$(json_get '":".join(str(v) for v in (d["base_height"], d["txoutset_hash"], d["evo"]["hash"], d["nchaintx"], d["base_hash"]))' <<< "$RESULT")
mine 10

# A second node that is still syncing: it has every header and the first 50
# blocks, and loads the snapshot. After that it gets the blocks that follow it.
start_node snapshot -assumeutxodata="$ASSUMEUTXO"
block() {
  NODE=main cli getblock "$(NODE=main cli getblockhash "$1")" 0
}
for height in $(seq 1 $((BASE_HEIGHT + 10))); do
  cli submitheader "$(block "$height")" >/dev/null
done
for height in $(seq 1 50); do
  cli submitblock "$(block "$height")" >/dev/null
done
mv "$DATADIR/main/regtest/utxo.dat" "$DATADIR/snapshot/regtest/utxo.dat"
example loadtxoutset utxo.dat
for height in $(seq $((BASE_HEIGHT + 1)) $((BASE_HEIGHT + 10))); do
  cli submitblock "$(block "$height")" >/dev/null
done
example getchainstates

echo "done: examples in $OUT_DIR"
