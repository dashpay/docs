```{eval-rst}
.. meta::
  :title: Non-Standard Transactions
  :description: Non-Standard Transactions are those not adhering to specific network rules, hence not accepted by nodes running on default-settings.
```

# Non-Standard Transactions

If you use anything besides a standard [pubkey script](../resources/glossary.md#pubkey-script) in an [output](../resources/glossary.md#output), [peers](../resources/glossary.md#peer) and miners using the default Dash Core settings will neither accept, broadcast, nor mine your [transaction](../resources/glossary.md#transaction). When you try to broadcast your transaction to a peer running the default settings, you will receive an error.

If you create a [redeem script](../resources/glossary.md#redeem-script), hash it, and use the hash in a [P2SH](../resources/glossary.md#pay-to-script-hash) output, the network sees only the hash, so it will accept the output as valid no matter what the redeem script says. This allows payment to non-standard scripts, and as of Bitcoin Core 0.11, almost all valid redeem scripts can be spent. The exception is scripts that use unassigned [NOP opcodes](https://en.bitcoin.it/wiki/Script#Reserved_words); these opcodes are reserved for future soft forks and can only be relayed or mined by nodes that don't follow the standard mempool policy.

:::{note}
Standard transactions are designed to protect and help the network, not prevent you from making mistakes. It's easy to create standard transactions which make the duffs sent to them unspendable.
:::

Standard transactions must also meet the following conditions:

* The transaction must be finalized: either its locktime must be in the past (or less than or equal to the current block height), or all of its sequence numbers must be 0xffffffff.

* The transaction must be smaller than 100,000 bytes. That's around 200 times larger than a typical single-input, single-output P2PKH transaction.

* The transaction must be at least 65 bytes. *Lowered from 83 bytes in Dash Core 24.0.0.*

* Each of the transaction's signature scripts must be smaller than 1,650 bytes. That's large enough to allow 15-of-15 multisig transactions in P2SH using compressed [public keys](../resources/glossary.md#public-key).

* The transaction must not create bare (non-P2SH) multisig outputs, unless the node sets `-permitbaremultisig=1`. Even then, outputs with more than 3 public keys are non-standard. *Bare multisig outputs with up to 3 public keys were standard by default before Dash Core 24.1.0.*

* The transaction must not create [pubkey](../guide/transactions-standard-transactions.md#pubkey) (P2PK) outputs. *Added in Dash Core 24.1.0.*

* The transaction's [signature script](../resources/glossary.md#signature-script) must only push data to the script evaluation stack. It cannot push new opcodes, with the exception of opcodes which solely push data to the stack.

* The transaction must not include any dust [outputs](../resources/glossary.md#output). An output is dust if spending it in a typical [input](../resources/glossary.md#input) would cost more in fees than its value at the dust relay fee (`-dustrelayfee`, default 0.00003 DASH/kB). This is three times a fee rate of 1 duff per byte, so an output is dust if spending it would cost more than 1/3 of its value at that rate. The [minimum relay fee increase](../guide/transactions-transaction-fees-and-change.md#minimum-relay-fee-increase) in Dash Core 24.1.0 does not change the dust threshold. That's currently 546 [duffs](../resources/glossary.md#duffs) for a P2PKH output (540 duffs for a P2SH output) on a Dash Core node with the default settings. **Exception: standard null data outputs must receive zero duffs.**
