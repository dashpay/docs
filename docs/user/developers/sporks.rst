.. meta::
   :description: Information about sporks
   :keywords: dash, developers, sporks

.. _understanding-sporks:

Sporks
======

A multi-phased fork, colloquially known as a "spork", is a mechanism
unique to Dash used to safely deploy new features to the network through
network-level variables to avoid the risk of unintended network forking
during upgrades. It can also be used to disable certain features if a
security vulnerability is discovered - see the :ref:`features page <sporks>`
for a brief introduction to sporks. 

Enforcement of spork-controlled code can be activated remotely by
members of the core development team signing a network message using
a relevant private key. Should problems arise, the code can
be deactivated in the same manner, without the need for a network-wide
rollback or client update. This documentation describes the meaning
of each spork currently existing on the network, and how to check their
respective statuses.

Spork functions
---------------

Sporks are set using integer values. Many sporks may be set to a
particular epoch datetime (number of seconds that have elapsed since
January 1, 1970) to specify the time at which they will active. Enabled
sporks are set to 0 (seconds until activation). This function is often
used to set a spork enable date so far in the future that it is
effectively disabled until changed. The following sporks currently exist
on the network and serve functions as described below:

.. versionchanged:: v21.0.0

  Mainnet spork values were `hardened <https://github.com/dashpay/dash/pull/6140>`__ by immutably
  setting them. Sporks continue to be valuable for testing on other networks; however, on mainnet,
  the risks of maintaining them now outweigh the benefits of retaining them.

.. versionchanged:: v24.1.0

  Mainnet nodes no longer request, process or relay sporks, and the ``sporkupdate`` command returns
  an error on mainnet. On devnets, all nodes and the spork signer must run Dash Core 24.1.0 or later
  together, because spork signatures are not compatible with earlier versions.

SPORK_2_INSTANTSEND_ENABLED
  Governs the ability of Dash clients to use InstantSend functionality.
  InstantSend is described in `DIP0010 LLMQ-based InstantSend
  <https://github.com/dashpay/dips/blob/master/dip-0010.md>`__.

SPORK_17_QUORUM_DKG_ENABLED 
  Enables the `DKG process to create LLMQ quorums
  <https://github.com/dashpay/dips/blob/master/dip-0006.md>`_.

SPORK_19_CHAINLOCKS_ENABLED
  Enables :ref:`ChainLocks <chainlocks>`, a mechanism of preventing the
  risk to payments introduced by blockchain reorganization events. 
  ChainLocks are described in `DIP0008 ChainLocks <https://github.com/dashpay/dips/blob/master/dip-0008.md>`__.

SPORK_21_QUORUM_ALL_CONNECTED
  Enables connections between all masternodes in a quorum to optimize the
  signature recovery process.

SPORK_23_QUORUM_POSE
  Enforces Proof of Service requirements for masternodes to support a minimum
  protocol version and maintain open ports.

Viewing spork status
--------------------

The ``spork show`` and ``spork active`` commands issued in the debug
window (or from ``dash-cli`` on a masternode) allow you to interact with
sporks. You can open the debug window by selecting **Window > Console**.

.. TODO: Retake dashcore-sporks.png: shows removed SPORK_3/SPORK_9 and the old "Wallet Repair" tab.

.. figure:: img/dashcore-sporks.png
   :width: 300px

   spork show and spork active output in the Dash Core debug console
