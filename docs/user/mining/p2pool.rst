.. meta::
   :description: Information on Dash P2Pool, its maintenance status and a maintained reimplementation
   :keywords: dash, mining, X11, p2pool, node, pool, software, ASIC, mining pool

.. _p2pool:

=================
P2Pool Node Setup
=================

.. warning::
   The `dashpay/p2pool-dash
   <https://github.com/dashpay/p2pool-dash>`_ repository is no longer
   maintained. Its last update was in May 2023, during the Dash Core
   v18 release cycle, and its installation procedure depends on Python
   2, which is not available on current Ubuntu and Debian releases.

   The step-by-step setup instructions that previously appeared on this
   page have been removed because they can no longer be completed
   successfully. See :ref:`p2pool-forks` below for a maintained
   reimplementation.

This page describes what P2Pool is and what to consider before running
a node. Unlike centralized mining pools, P2Pool is based on the same
peer-2-peer (P2P) model as Dash, making the pool as a whole highly
resistant to malicious attacks, and preserving and protecting the
decentralized nature of Dash. When you launch a P2Pool node, it seeks
out, connects with, and shares data with a decentralized network of
other P2Pool nodes (also known as peers). P2Pool nodes share a
cryptographic chain of data representing value, similar to Dash's
blockchain. The P2Pool version is called the sharechain. The
decentralized and fair nature of this mining model means mining with
P2Pool is strongly encouraged. P2Pool for Dash was originally
implemented by the p2pool-dash software, a fork of p2pool for Bitcoin;
c2pool, described in :ref:`p2pool-forks` below, is a maintained C++
reimplementation. For more information, see
`here <https://en.bitcoin.it/wiki/P2Pool>`__.

Because of the way P2Pool manages difficulty adjustments on the
sharechain, it is important to maintain low latency between the miners
and the P2Pool node to avoid miners submitting shares too late to enter
the sharechain. When setting up your node, you need to consider its
physical and network location relative to the miners you intend to
connect to the node. If you operate a mining farm, your P2Pool node
should probably be a physical machine on the same local network as your
miners. If you plan to operate a public node, it may be best to set up
your P2Pool node as a virtual machine in a data center with a high speed
connection so geographically close miners can mine to your pool with
relatively low latency.

.. _p2pool-forks:

Maintained reimplementation
===========================

`c2pool <https://github.com/frstrtr/c2pool>`_ is a from-scratch C++
reimplementation of P2Pool that is actively developed and publishes
release packages for Linux, macOS and Windows on its `releases page
<https://github.com/frstrtr/c2pool/releases>`_. Its ``c2pool-dash``
node can run with an embedded Dash node instead of a local Dash Core
daemon, or alongside a synchronized Dash Core node over RPC; its
documentation explains what the embedded mode verifies. In the
embedded mode the pool software needs no Dash Core node and no RPC
credentials, so it holds no RPC access to a Dash Core node or its
wallet. Project documentation, including how to connect miners, is
at `learn.voidbind.com <https://learn.voidbind.com>`_.

This software is not maintained, reviewed or endorsed by the Dash
project, and this documentation does not describe how to install or
operate it. Refer to the project's own documentation for setup
instructions. Evaluate it carefully before running it, as you would
with any other third-party software that handles mining rewards.
