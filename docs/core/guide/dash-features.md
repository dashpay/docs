```{eval-rst}
.. meta::
  :title: Dash Features
  :description: Dash offers instant transaction confirmation, double spend protection, privacy, a self-governed model via incentivized full nodes (masternodes), and more. 
```

# Dash Features

## Overview

Dash aims to be the most user-friendly and scalable payments-focused cryptocurrency in the world. The Dash [network](../resources/glossary.md#network) features instant transaction confirmation, double spend protection, anonymity similar to that of physical cash, a self-governing, self-funding model driven by incentivized full [nodes](../resources/glossary.md#node) (masternodes) and a clear [roadmap](https://www.dash.org/roadmap/) for future development.

## Dash Nodes

While Dash is based on Bitcoin and compatible with many key components of the Bitcoin ecosystem, its two-tier network structure offers significant improvements in transaction speed, anonymity and governance. This section of the documentation describes these key features that set Dash apart in the blockchain economy.

### Masternodes

The most important differentiating feature of the Dash payments network is the concept of a masternode. On a traditional p2p network, nodes participate equally in the sharing of data and network resources.

However, the Dash network has a second layer of network participants that provide enhanced functionality in exchange for compensation. This second layer of masternodes enables the industry-leading features described in this section - most notably: [InstantSend](../guide/dash-features-instantsend.md), [ChainLocks](../guide/dash-features-chainlocks.md), [CoinJoin](../guide/dash-features-coinjoin.md), and [Governance](../guide/dash-features-governance.md).

After the v24 hard fork activates, a masternode's collateral can be shared by 2 to 8 participants, and a masternode owner can split their reward across up to 8 payout addresses (see [Masternode Payment](../guide/dash-features-masternode-payment.md)). [Evonodes](#evolution-masternodes) cannot use either feature until the separate `evo_shares` deployment activates.

#### Evolution Masternodes

:::{note}
New in Dash Core v19.0
:::

Evolution Masternodes (evonodes) are a new type of masternode created to host [Dash Platform](inv:platform:std#intro-dash-platform) – a Web3 technology stack for building decentralized applications on the Dash network. The collateral required to own an evonode is 4000 DASH, as opposed to 1000 DASH for regular masternodes.

Evonodes serve Platform along with Core, while regular masternodes only serve Core. The recommended specs for evonodes are higher than those for regular masternodes. Evonodes receive 100% of the fees generated from Platform and 37.5% of the masternode portion of the Core block subsidy. Regular MNs receive the remaining 62.5% of the masternode portion of the Core block subsidy and 0% of Platform fees.

### Full nodes

Full nodes in Dash are equivalent to full nodes in Bitcoin. They download and validate the entire blockchain against the consensus rules. Unlike masternodes, full nodes do not provide additional services and thus are not compensated.

### Disable Governance Mode

Prior to Dash Core v0.16.0, Lite Mode disabled all Dash-specific functionality. Dash Core v0.16.0 introduced Disable Governance Mode to replace Lite Mode. This mode enables access to most Dash features (e.g., InstantSend, ChainLocks, and CoinJoin) while also supporting block pruning.

As with the previous Lite Mode, masternodes **_cannot_** be run in disable governance mode since they are paid to provide governance services that the mode disables.

Disable governance mode is enabled by setting `disablegovernance=1` in the `dash.conf` file or by running Dash Core with the command line parameter `-disablegovernance=1`.

As of Dash Core 24.1.0, full nodes that use block pruning (`-prune`) or disable the transaction index (`-txindex=0`) can also validate governance data, so neither option requires disable governance mode or turns it on. Proposal collateral transactions are looked up in a dedicated governance collateral index (`govcollateralindex` in the [`getindexinfo` RPC](../api/remote-procedure-calls-util.md#getindexinfo)) that is always enabled. Nodes build this index once by reading every block the first time they start after upgrading, and governance sync waits until it is complete. Pruning still turns off the transaction index, and pruning with `-txindex=1` is a startup error.

:::{note}
A node that pruned blocks before upgrading to Dash Core 24.1.0 cannot build the index, so it starts with governance disabled and shows a warning. To enable governance, restart it once with `-reindex`, which downloads the block chain again. Earlier versions of Dash-Qt may also have saved `disablegovernance=1` in [`settings.json`](../dashcore/wallet-configuration-file.md#settingsjson) when pruning was turned on. Remove that setting to enable governance.
:::

```{toctree}
:maxdepth: 3

dash-features-instantsend
dash-features-chainlocks
dash-features-governance
dash-features-coinjoin
dash-features-masternode-quorums
dash-features-proof-of-service
dash-features-masternode-payment
dash-features-masternode-sync
dash-features-historical-reference
```
