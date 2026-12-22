```{eval-rst}
.. meta::
  :title: Transaction Fees and Change
  :description: Transaction fees in Dash depend on transaction size and surplus from UTXOs is returned to the spender as a change output.
```

# Transaction Fees and Change

Transactions pay fees based on the total byte size of the signed transaction. Fees per byte are calculated based on current demand for space in mined blocks with fees rising as demand increases.  The [transaction fee](../resources/glossary.md#transaction-fee) is split between the miner (25%) and masternode (75%), as explained in the [block reward allocation section](../../user/introduction/features.rst). It is ultimately up to each [miner](../resources/glossary.md#miner) to choose the minimum transaction fee they will accept.

All transactions are prioritized based on their fee per byte, with higher-paying transactions being added in sequence until all of the available space is filled.

As of Dash Core 0.12.2.x, a [minimum relay fee](../resources/glossary.md#minimum-relay-fee) (1,000 [duffs](../resources/glossary.md#duffs)/KB following [DIP1](https://github.com/dashpay/dips/blob/master/dip-0001.md) activation) is required to broadcast a transaction across the [network](../resources/glossary.md#network). Any transaction paying only the minimum fee should be prepared to wait a long time before there's enough spare space in a block to include it. Dash Core 24.1.0 includes a higher default that takes effect once [masternodes](../resources/glossary.md#masternode) signal for it, as described in [Minimum relay fee increase](#minimum-relay-fee-increase).

Since each transaction spends Unspent Transaction Outputs (UTXOs) and because a UTXO can only be spent once, the full value of the included UTXOs must be spent or given to a miner as a [transaction fee](../resources/glossary.md#transaction-fee).  Few people will have UTXOs that exactly match the amount they want to pay, so most transactions include a change output.

A [change output](../resources/glossary.md#change-output) is a regular output which spends the surplus duffs from the UTXOs back to the spender. Change outputs can reuse the same P2PKH pubkey hash or P2SH script hash as was used in the UTXO, but for the reasons described in the [next subsection](../guide/transactions-avoiding-key-reuse.md), it is highly recommended that change outputs be sent to a new [P2PKH](../resources/glossary.md#pay-to-pubkey-hash) or [P2SH](../resources/glossary.md#pay-to-script-hash) [address](../resources/glossary.md#address).

## Minimum relay fee increase

*Added in Dash Core 24.1.0*

The default minimum relay fee (`-minrelaytxfee`) of Dash Core 24.1.0 and later rises from 1 to 100 duffs per byte (from 0.00001 to 0.001 DASH/kB) once a masternode quorum has signaled the change on chain. Until then, the default stays at 1 duff per byte. All nodes that have this rule and use the default switch at the block containing the [masternode hard fork signal](../reference/transactions-special-transactions.md#mnhftx) for the `relay_fee` deployment (version bit 15). On mainnet, masternodes can sign it from December 15, 2026. The change only affects which transactions are relayed and accepted into the mempool, not which blocks are valid, and the later activation of the deployment by miners changes nothing further.

To see which rate a node uses, check `minrelaytxfee` in the [`getmempoolinfo` RPC](../api/remote-procedure-calls-blockchain.md#getmempoolinfo) or `relayfee` in the [`getnetworkinfo` RPC](../api/remote-procedure-calls-network.md#getnetworkinfo). Once the signal is mined, the [`getdeploymentinfo` RPC](../api/remote-procedure-calls-blockchain.md#getdeploymentinfo) reports its height as `ehf_height` for `relay_fee`.

:::{attention}
Software that pays a fixed fee of 1 duff per byte should be updated to pay 100 duffs per byte. After the signal, transactions paying 1 duff per byte, including [asset locks](../reference/transactions-special-transactions.md#assetlocktx), are only relayed if the coins they spend are old enough to earn the discount described below. The discount is meant to keep wallets that have not been updated working and may be removed in a future release.
:::

### Coin age discount

When the minimum relay fee is above `-agedcoinrelayfee` (default: 1 duff per byte), the age of the coins a transaction spends lowers the fee it must pay, but never below `-agedcoinrelayfee`. Each confirmed input earns a credit of 0.0225% of its value per day (576 blocks), so 1 DASH earns 22,500 duffs per day. Unconfirmed inputs earn nothing. With the default rates, and all values in duffs, the minimum fee is:

``` text
credit      = sum over inputs of (value * confirmations / 2560000)
eligible    = size - sum over outputs of (output size * max(0, 100000 - value) / 100000)
minimum fee = 100 * size - min(credit, 99 * eligible)
```

The credit of each input is rounded down to a whole duff. The bytes excluded for small outputs are added up and then rounded up to a whole byte.

`size` is the serialized size of the transaction in bytes, or 20 bytes per signature operation if that is more. For example, a transaction with one P2PKH input and two P2PKH outputs worth at least 0.001 DASH each is 226 bytes, so it needs 22,600 duffs without credit and 226 duffs with a credit of at least 22,374 duffs:

| Value of coin spent | Minimum fee without credit | Lowest fee (226 duffs) after
| ---: | ---: | ---:
| 10 DASH | 22,600 duffs | 2.4 hours
| 1 DASH | 22,600 duffs | 1 day
| 0.1 DASH | 22,600 duffs | 10 days
| 0.01 DASH | 22,600 duffs | 100 days

In between, the fee falls by the credit earned so far. A 0.1 DASH coin spent after 7 days has earned 15,750 duffs, so the transaction needs 6,850 duffs. [Change outputs](../resources/glossary.md#change-output) are new coins that start without credit, so a wallet holding 1 DASH in a single coin can make about one payment per day at the lowest fee.

Outputs worth less than 0.001 DASH are excluded from the discount in proportion to their value. Creating a P2PKH output this small costs up to 3,400 duffs (34 bytes at 100 duffs per byte), regardless of the coins spent. Larger outputs cost more: a null data output with 80 bytes of data costs 9,200 duffs.

Asset unlock transactions and [CoinJoin](../guide/dash-features-coinjoin.md) collateral transactions are always relayed at `-agedcoinrelayfee`.

### Related settings

* A node that sets `-minrelaytxfee` uses that value both before and after the signal. If the value is above `-agedcoinrelayfee`, the coin age discount applies immediately. To require a flat fee without the discount, set both options to the same value. Raising `-incrementalrelayfee` above the value of either option also raises that option if it is not set. Outside regtest, masternodes refuse to start if any of these three options is above 1 duff per byte.
* The [dust](../guide/transactions-non-standard-transactions.md) threshold (`-dustrelayfee`) and the minimum fee rate for including transactions in mined blocks (`-blockmintxfee`, 1 duff per byte) do not change, so miners using the default settings still include discounted transactions.
* The lowest fee rate at which masternodes lock transactions with [InstantSend](../guide/dash-features-instantsend.md) is based on `-agedcoinrelayfee`, so it also does not change.
* After the signal, the Dash Core wallet pays at least the full minimum relay fee and does not use the discount.
* A node that loads a wallet at startup does not start if `-paytxfee` is below the minimum relay fee. If it is set to less than 0.001 DASH/kB, raise or remove it before the signal, or the node will fail the next time it restarts after the signal.
