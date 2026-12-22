#!/usr/bin/env bash
#
# capture-rpc-examples.sh
#
# Start two fresh, isolated Dash Core regtest nodes and capture the RPC examples
# that need several setup steps: UTXO snapshots (dumptxoutset, loadtxoutset,
# getchainstates), packages (submitpackage), prioritised transactions, mempool
# import, descriptorprocesspsbt, and a few smaller ones. Each command and its
# output go to a numbered file in OUT_DIR.
#
# Usage:
#   DASH_BIN=/path/to/dash/src ./capture-rpc-examples.sh
#
# Overrides (environment variables):
#   DASH_BIN   Directory containing dashd and dash-cli (required)
#   OUT_DIR    Where to write captured output; must be empty or not exist
#              (default: new temp dir)
#   DATADIR    Parent of both nodes' data directories; must be empty or not
#              exist (default: new temp dir, removed on exit)
#   BASE_PORT  First of four consecutive ports (default: 26721)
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
BASE_PORT="${BASE_PORT:-26721}"
DOCS_DATADIR="/home/user/.dashcore" # shown in the output in place of DATADIR

# Chain layout. Changing any of these changes every hash in the output.
MOCKTIME_START=1767225600 # 2026-01-01T00:00:00Z, time of block 1
BLOCK_SPACING=150         # seconds between blocks (regtest target spacing)
SNAPSHOT_HEIGHT=610       # base block of the UTXO snapshot
TIP_HEIGHT=620            # final chain height

# Fixed regtest-only keys (sha256 of a label, same as capture-rest-examples.sh).
# NEVER use these on mainnet or testnet; anyone can spend from them.
MINER_WIF="cMvdAragzPXRBtuZ1bLqYP3gSMmYddKyXPA24hxjRSChpd7hk9JV"
RECIPIENT_WIF="cV9kJvtL6meiN894K6Db7QaQp2q6KUr3UBZkriRVEkXVkautjgfR"
# ------------------------------------------------------------------------------

for bin in "$DASHD" "$CLI_BIN"; do
  [[ -x "$bin" ]] || { echo "error: not found or not executable: $bin" >&2; exit 1; }
done
command -v python3 >/dev/null || { echo "error: python3 is required" >&2; exit 1; }

TEMP_DATADIR=0
if [[ -z "${DATADIR:-}" ]]; then
  DATADIR="$(mktemp -d -t dash-rpc-datadir.XXXXXX)"
  TEMP_DATADIR=1
fi
for dir in "$DATADIR" "$OUT_DIR"; do
  if [[ -e "$dir" && -n "$(ls -A "$dir")" ]]; then
    echo "error: directory must be empty or not exist: $dir" >&2
    exit 1
  fi
done
# "source" builds the chain and writes the snapshot, "target" loads it
mkdir -p "$DATADIR/source" "$DATADIR/target" "$OUT_DIR"

declare -A P2P=([source]=$BASE_PORT [target]=$((BASE_PORT + 2)))
declare -A RPC=([source]=$((BASE_PORT + 1)) [target]=$((BASE_PORT + 3)))

# cli <node> <args>... - run dash-cli against one of the two nodes
cli() {
  local node="$1"; shift
  "$CLI_BIN" -regtest -datadir="$DATADIR/$node" -rpcport="${RPC[$node]}" "$@"
}
src() { cli source "$@"; }
tgt() { cli target "$@"; }

# start <node> <args>...
start() {
  local node="$1"; shift
  "$DASHD" -regtest -datadir="$DATADIR/$node" -daemonwait -port="${P2P[$node]}" \
    -rpcport="${RPC[$node]}" -bind="127.0.0.1:${P2P[$node]}" -listenonion=0 \
    -disablewallet -mocktime="$MOCKTIME_START" -debug=0 "$@" >/dev/null
}

cleanup() {
  local node
  for node in source target; do
    [[ -f "$DATADIR/$node/regtest/dashd.pid" ]] || continue
    cli "$node" stop >/dev/null 2>&1 || true
    for _ in $(seq 1 60); do
      [[ -f "$DATADIR/$node/regtest/dashd.pid" ]] || continue 2
      sleep 0.5
    done
    echo "warning: dashd did not stop; leaving datadir $DATADIR in place" >&2
    return
  done
  if [[ "$TEMP_DATADIR" == 1 && "${KEEP_DATADIR:-0}" != 1 ]]; then
    rm -rf "$DATADIR"
  fi
}
trap cleanup EXIT

# json_get <key-or-index>... - read JSON on stdin and print the selected value
json_get() {
  python3 -c '
import json, sys
d = json.load(sys.stdin)
for k in sys.argv[1:]:
    d = d[int(k)] if isinstance(d, list) else d[k]
print(d)
' "$@"
}

# wait_until <description> <command>... - retry a command for up to 60 seconds
wait_until() {
  local what="$1"; shift
  for _ in $(seq 1 240); do
    "$@" && return 0
    sleep 0.25
  done
  echo "error: timed out waiting for $what" >&2
  exit 1
}

# show_command <args>... - print a command as the docs show it, with -regtest so
# that readers don't take the output for mainnet's; quote only where needed
show_command() {
  local arg
  printf 'dash-cli -regtest'
  for arg in "$@"; do
    if [[ "$arg" =~ ^[A-Za-z0-9_./=:,+-]+$ ]]; then printf ' %s' "$arg"; else printf " '%s'" "$arg"; fi
  done
  echo
}

STEP=0
# capture <name> <node> <ok|fail> <args>... - run an RPC and save it with its
# output. "fail" is for examples of error messages; any other result than the
# expected one stops the script.
capture() {
  local name="$1" node="$2" expect="$3" status=0 file; shift 3
  STEP=$((STEP + 1))
  file="$OUT_DIR/$(printf '%02d' "$STEP")-$name.txt"
  {
    show_command "$@"
    cli "$node" "$@" 2>&1 || status=$?
  } | sed "s#$DATADIR/$node#$DOCS_DATADIR#g" > "$file"
  status="$(grep -c '^error code: ' "$file" || true)"
  if [[ "$expect" == ok && "$status" != 0 ]] || [[ "$expect" == fail && "$status" == 0 ]]; then
    echo "error: unexpected result in $file:" >&2
    cat "$file" >&2
    exit 1
  fi
}

"$DASHD" -version | head -n 1 > "$OUT_DIR/version.txt"
echo "dashd: $(cat "$OUT_DIR/version.txt")"
echo "output: $OUT_DIR"

# ---- Source node: chain and helpers ------------------------------------------
start source -server -txindex -addressindex -blockfilterindex=basic

address_of() { src deriveaddresses "$(src getdescriptorinfo "pkh($1)" | json_get descriptor)" | json_get 0; }
MINER_ADDR="$(address_of "$MINER_WIF")"
RECIPIENT_ADDR="$(address_of "$RECIPIENT_WIF")"
MINER_DESC="pkh($MINER_WIF)"

# mine <height> - mine up to a height, advancing mocktime by BLOCK_SPACING
mine() {
  local height
  for ((height = $(src getblockcount); height < $1; height++)); do
    src setmocktime $((MOCKTIME_START + height * BLOCK_SPACING))
    src generatetoaddress 1 "$MINER_ADDR" >/dev/null
  done
}

coinbase_txid() { src getblock "$(src getblockhash "$1")" 1 | json_get tx 0; }

# sign_spend <txid> <vout> <input_value> <amount> <fee> [prevtx_script] -
# pay the recipient, change to the miner; prints the signed transaction
sign_spend() {
  local change raw prevtxs='[]'
  change="$(python3 -c 'from decimal import Decimal as D; import sys; print(D(sys.argv[1]) - D(sys.argv[2]) - D(sys.argv[3]))' "$3" "$4" "$5")" || return 1
  raw="$(src createrawtransaction "[{\"txid\":\"$1\",\"vout\":$2}]" \
    "{\"$RECIPIENT_ADDR\":$4,\"$MINER_ADDR\":$change}")" || return 1
  [[ -z "${6:-}" ]] || prevtxs="[{\"txid\":\"$1\",\"vout\":$2,\"scriptPubKey\":\"$6\"}]"
  src signrawtransactionwithkey "$raw" "[\"$MINER_WIF\"]" "$prevtxs" | json_get hex
}

echo "mining $SNAPSHOT_HEIGHT blocks..."
mine "$SNAPSHOT_HEIGHT"

# ---- Snapshot ----------------------------------------------------------------
capture dumptxoutset source ok dumptxoutset utxo.dat
capture dumptxoutset-exists source fail dumptxoutset utxo.dat
capture gettxoutsetinfo source ok gettxoutsetinfo
SNAPSHOT="$(sed 1d "$OUT_DIR/01-dumptxoutset.txt")"
snap() { json_get "$@" <<< "$SNAPSHOT"; }
SNAPSHOT_AUTH="$(snap base_height):$(snap txoutset_hash):$(snap evo hash):$(snap nchaintx):$(snap base_hash)"
mine "$TIP_HEIGHT"

# ---- Mempool -----------------------------------------------------------------
value_of() { src gettxout "$1" 0 | json_get value; }
CB1="$(coinbase_txid 1)"; CB2="$(coinbase_txid 2)"; CB3="$(coinbase_txid 3)"; CB4="$(coinbase_txid 4)"
MINER_SCRIPT="$(src validateaddress "$MINER_ADDR" | json_get scriptPubKey)"

# Package: the child spends the parent's change output and pays a higher fee
CB1_VALUE="$(value_of "$CB1")"
PARENT="$(sign_spend "$CB1" 0 "$CB1_VALUE" 5 0.00000300)"
PARENT_JSON="$(src decoderawtransaction "$PARENT")"
CHILD="$(sign_spend "$(json_get txid <<< "$PARENT_JSON")" 1 \
  "$(json_get vout 1 value <<< "$PARENT_JSON")" 1 0.00010000 "$MINER_SCRIPT")"
capture testmempoolaccept-package source ok testmempoolaccept "[\"$PARENT\",\"$CHILD\"]"
capture submitpackage source ok submitpackage "[\"$PARENT\",\"$CHILD\"]"
capture submitpackage-single source fail submitpackage "[\"$PARENT\"]"

# Prioritisation
PRIORITISED="$(src sendrawtransaction "$(sign_spend "$CB2" 0 "$(value_of "$CB2")" 1 0.00001000)")"
capture prioritisetransaction source ok prioritisetransaction "$PRIORITISED" 10000
capture getprioritisedtransactions source ok getprioritisedtransactions

# Burn limit: an OP_RETURN output with a nonzero value
BURN_VALUE="$(value_of "$CB3")"
BURN_CHANGE="$(python3 -c 'from decimal import Decimal as D; import sys; print(D(sys.argv[1]) - D("0.10001"))' "$BURN_VALUE")"
BURN="$(python3 - "$(src createrawtransaction "[{\"txid\":\"$CB3\",\"vout\":0}]" "[{\"$MINER_ADDR\":$BURN_CHANGE},{\"data\":\"64617368\"}]")" <<'PY'
import sys
# createrawtransaction always gives data outputs a zero value; set 0.1 DASH
raw, script = sys.argv[1], "066a0464617368"
assert raw.count("00" * 8 + script) == 1
print(raw.replace("00" * 8 + script, (10000000).to_bytes(8, "little").hex() + script))
PY
)"
BURN="$(src signrawtransactionwithkey "$BURN" "[\"$MINER_WIF\"]" | json_get hex)"
capture sendrawtransaction-burn-refused source fail -named sendrawtransaction hexstring="$BURN"
capture sendrawtransaction-burn-allowed source ok -named sendrawtransaction hexstring="$BURN" maxburnamount=0.1

capture getmempoolinfo source ok getmempoolinfo
capture savemempool source ok savemempool

# ---- PSBT --------------------------------------------------------------------
PSBT="$(src createpsbt "[{\"txid\":\"$CB4\",\"vout\":0}]" "{\"$RECIPIENT_ADDR\":$(python3 -c 'from decimal import Decimal as D; import sys; print(D(sys.argv[1]) - D("0.00001"))' "$(value_of "$CB4")")}")"
capture descriptorprocesspsbt source ok descriptorprocesspsbt "$PSBT" "[\"$MINER_DESC\"]"

# ---- Indexes and address manager ---------------------------------------------
wait_until "indexes to sync" eval '! src getindexinfo | grep -q "\"synced\": false"'
capture getdeploymentinfo source ok getdeploymentinfo
# testdummy (regtest-only) is still signalling at this height
capture getdeploymentinfo-block source ok getdeploymentinfo "$(src getblockhash 200)"
capture getindexinfo source ok getindexinfo
capture scanblocks source ok scanblocks start "[\"addr($RECIPIENT_ADDR)\"]" 1
capture scanblocks-options source ok -named scanblocks action=start "scanobjects=[\"addr($MINER_ADDR)\"]" \
  start_height=$((TIP_HEIGHT - 1)) filter_false_positives=true
src addpeeraddress 1.2.3.4 19999 >/dev/null
src addpeeraddress 5.6.7.8 19999 true >/dev/null
src addpeeraddress 2a01:4f8::1 19999 >/dev/null
capture getaddrmaninfo source ok getaddrmaninfo

# ---- Target node: load the snapshot ------------------------------------------
# A regtest node accepts only the snapshots it is told about, so pass the values
# that dumptxoutset printed. Other networks have them built in.
start target -server -addressindex -assumeutxodata="$SNAPSHOT_AUTH"
tgt setmocktime $((MOCKTIME_START + TIP_HEIGHT * BLOCK_SPACING))
cp "$DATADIR/source/regtest/utxo.dat" "$DATADIR/target/regtest/utxo.dat"
capture loadtxoutset-no-headers target fail loadtxoutset utxo.dat
while read -r header; do
  tgt submitheader "$header"
done < <(src getblockheaders "$(src getblockhash 1)" "$TIP_HEIGHT" false | python3 -c 'import json, sys; print("\n".join(json.load(sys.stdin)))')
capture loadtxoutset target ok loadtxoutset utxo.dat
capture getchainstates-loaded target ok getchainstates
capture getaddressbalance-refused target fail getaddressbalance "{\"addresses\":[\"$MINER_ADDR\"]}"
capture getcreditpoolinfo-refused target fail getcreditpoolinfo "$SNAPSHOT_HEIGHT"
capture dumptxoutset-refused target fail dumptxoutset again.dat
capture loadtxoutset-twice target fail loadtxoutset utxo.dat

# Sync to the tip and let background validation finish
tgt addnode "127.0.0.1:${P2P[source]}" onetry
chainstates_done() { [[ "$(tgt getchainstates | json_get chainstates | grep -c "'validated': False")" == 0 && "$(tgt getblockcount)" == "$TIP_HEIGHT" ]]; }
wait_until "background validation" chainstates_done
capture getchainstates-validated target ok getchainstates
address_index_ready() { tgt getaddressbalance "{\"addresses\":[\"$MINER_ADDR\"]}" >/dev/null 2>&1; }
wait_until "address index" address_index_ready
capture getaddressbalance target ok getaddressbalance "{\"addresses\":[\"$MINER_ADDR\"]}"

# Import the source node's mempool
cp "$DATADIR/source/regtest/mempool.dat" "$DATADIR/target/regtest/mempool-backup.dat"
capture importmempool target ok importmempool "$DATADIR/target/regtest/mempool-backup.dat"
[[ "$(tgt getmempoolinfo | json_get size)" == 4 ]] || { echo "error: mempool import incomplete" >&2; exit 1; }

echo "done: $STEP examples written to $OUT_DIR"
