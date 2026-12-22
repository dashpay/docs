# Proof of Service

```{eval-rst}
.. meta::
  :title: Dash Proof of Service
  :description: The Proof of Service (PoSe) scoring system motivates masternodes to deliver network services, penalizing non-participation by increasing PoSe scores and eventually disqualifying them from payment eligibility.
```

The Proof of Service (PoSe) scoring system helps incentivize [masternodes](../resources/glossary.md#masternode) to provide [network](../resources/glossary.md#network) services. Masternodes that neglect to participate receive an increased PoSe score which eventually results in them being excluded from masternode payment eligibility.

## Distributed Key Generation Participation Requirements

The following table lists the aspects of the DKG process a masternode must comply with to avoid receiving a PoSe score increase:

| Protocol Version | Proof of Service<br>Requirement |
| :-: | - |
| 70213+ | Exchange required messages (quorum contributions and quorum justifications) with other quorum members during the [LLMQ DKG process](../guide/dash-features-masternode-quorums.md#llmq-creation-dkg) (Dash Core 0.13.0+) |
| 70218+ | Have an open P2P port ([Dash Core 0.16.0+](https://github.com/dashpay/dash/pull/3390)). _Enforcement of this requirement is dependent on Spork 23 being enabled_ |
| 70218+ | Have a protocol version => [`MIN_MASTERNODE_PROTO_VERSION`](https://github.com/dashpay/dash/blob/v24.0.1/src/version.h#L23) ([Dash Core 0.16.0+](https://github.com/dashpay/dash/pull/3390)). Quorum members with a lower protocol version are voted as having a bad connection as soon as the minimum version is raised; there is no network upgrade percentage threshold. _Enforcement of this requirement is dependent on Spork 23 being enabled_ |

Quorum members also vote a member as having a bad connection if its masternode connections advertise that it does not relay transactions or does not serve compact block filters. As with the other connection requirements, enforcement depends on Spork 23 being enabled. Masternodes also refuse to start with `-blocksonly=1` or `-peerblockfilters=0`.

A quorum member is also voted as having a bad connection if it is an [EvoNode](../resources/glossary.md#evolution-masternode-evonode) that Dash Platform has PoSe banned (see the [`platformban` message](../reference/p2p-network-masternode-messages.md#platformban)), or if outbound connection attempts to it have failed too many times (more than 5).

As of Dash Core 24.1.0, quorum members also vote a member as having a bad connection if it repeatedly does not sign final commitments. This applies to a masternode that was a valid member in at least 6 mined commitments for quorums from the last 4032 blocks (about a week) but signed no more than a quarter of them. Commitments in which it was voted bad do not count, so it can keep being voted bad in new quorums until it is PoSe banned, even after the cause is fixed. To clear this history, fix the cause and then send a [ProUpServTx](../reference/transactions-special-transactions.md#proupservtx) to revive the masternode. These votes are not cast if they would leave too few members to form the quorum, and they also depend on Spork 23 being enabled.

## Proof of Service Score Weighting

The current PoSe scoring system is based only on participation in the [LLMQ](../resources/glossary.md#long-living-masternode-quorum) DKG process. This scoring system will expand over time to incorporate additional service requirements in support of the future Dash functionality.

| Service | Percent of Score | Requirement |
| ----------- | :----: | ------------------- |
| LLMQ DKG    | 100% | Participate in the DKG process used to establish LLMQs. Requires exchanging messages with other quorum members |

## **PoSe Score Calculation**

As shown in the following table, the PoSe Score always decreases by 1 per [block](../resources/glossary.md#block) as long as a masternode has not been banned. Once banned, the masternode can only be restored by sending a Provider Update Service ([ProUpServTx](../reference/transactions-special-transactions.md#proupservtx)) special transaction.

| PoSe Parameter | Value | Example Value |
| --- | --- | --- |
| Maximum PoSe Score | Number of registered masternodes | 5000 |
| PoSe Score Increases | Maximum PoSe Score * 66% | 3300 |
| PoSe Score Decreases | 1 (per block) | Always `1` |

The current PoSe scoring algorithm increases the PoSe score by 66% of the maximum score for each failed DKG session. Depending on timing, this allows for no more than 2 failures for a masternode within a payment cycle (i.e a number of blocks equal to the number of registered masternodes).

For example, using the values from above with 5000 masternodes:

* In the first 5000 block cycle, two DKG failures occur without the PoSe score exceeding the maximum. This happens since a sufficient number of blocks are mined prior to the second failure to drop the PoSe score below the threshold (`< 5000 - 3300`) that would result in banning.

* In the second 5000 block cycle, the fourth DKG failure (the second failure of the cycle) occurs too close to the previous failure and results in the PoSe score exceeding the maximum limit. This results in the masternode receiving a PoSe Ban.

| Payment Cycle | Block Number | Event | Score Change | PoSe Score | MN Status |
| :---: | :--- | --- | :---: | :---: | :---: |
| 1 | 1 | DKG Failure (1) | +3300 | 3300 | Valid |
| 1 | 1734 | 1733 Blocks Mined | -1733 | 1567 | Valid |
| 1 | 1734 | DKG Failure (2) | +3300 | 4867 | Valid |
| 1 | 5000 | 3266 Blocks Mined | -3266 | 1601 | Valid |
| | | End of Payment Cycle 1| | | |
| 2 | 5500 | 500 Blocks Mined | -500 | 1101 | Valid |
| 2 | 5500 | DKG Failure (3) | +3300 | 4401 | Valid |
| 2 | 7000 | 1500 Blocks Mined | -1500 | 2901 | Valid |
| 2 | 7000 | DKG Failure (4) | +3300 | 6201 | PoSe Banned |
| 2 | 10000 | End of Payment Cycle 2 | - | 6201 | PoSe Banned |

```{note}
The `6201` PoSe scores shown for DKG Failure (4) and at the end of Payment Cycle 2 are raw arithmetic values, used here to illustrate that the increase pushes the score past the maximum. On-chain, the stored penalty is capped at the maximum PoSe score (5000 in this example): once it reaches that limit, the masternode is banned and the penalty is not increased further.
```
