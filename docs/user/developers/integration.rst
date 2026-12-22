.. meta::
   :description: Technical guides for developers integrating Dash.
   :keywords: dash, merchants, API, SDK, instantsend, python, .NET, java, javascript, nodejs, php, objective-c

.. _integration:

====================
Integration Overview
====================

This documentation is also available as a `PDF <https://github.com/dashpay/docs/raw/master/binary/integration/Dash_IntegrationOverview.pdf>`__.

`Dash Core <https://github.com/dashpay/dash/releases/latest>`__ is a fork of `Bitcoin
Core <https://github.com/bitcoin/bitcoin>`__ and shares many common
functionalities. Key differences are found in existing JSON-RPC commands which
have been customized to support unique functionalities such as InstantSend.

The Basics
==========

Dash is a Proof of Work network, and similar to Bitcoin, Dash has a mining
network but uses a different block hashing algorithm. Dash serves as an
improvement of Bitcoin's shortcomings by offering a robust solution for instant
transactions, enhancing user privacy, and offering a self-sustainable
decentralized governance model.

Notably, Dash InstantSend provides a mechanism for zero-confirmation
transactions to be safely accepted and re-spent. InstantSend also provides
enhanced security compared to the conventional practice of waiting for multiple
block confirmations. Therefore, :ref:`implementing InstantSend
<integration-instantsend>` is the recommended best practice for all Dash
integrations.

- Block time: ~2.6 minutes per block
- Github source: https://github.com/dashpay/dash
- Latest release: https://github.com/dashpay/dash/releases/latest

JSON-RPC Interface
------------------

The majority of commands are unchanged from Bitcoin making integration into
existing systems relatively straightforward. For a complete listing of RPC
commands please refer to the :ref:`Dash Developer Guide
<guide-index>`. Major Dash Core releases can change RPC arguments and
results, so review the `release notes
<https://github.com/dashpay/dash/releases>`__ before upgrading.

Note that the following commands have been modified to support InstantSend:

   - :ref:`getrawmempool <api-rpc-blockchain-getrawmempool>`
   - :ref:`getmempoolancestors <api-rpc-blockchain-getmempoolancestors>`
   - :ref:`getmempooldescendants <api-rpc-blockchain-getmempooldescendants>`
   - :ref:`getmempoolentry <api-rpc-blockchain-getmempoolentry>`
   - :ref:`getrawtransaction <api-rpc-raw-transactions-getrawtransaction>`
   - :ref:`gettransaction <api-rpc-wallet-gettransaction>`
   - :ref:`listtransactions <api-rpc-wallet-listtransactions>`
   - :ref:`listsinceblock <api-rpc-wallet-listsinceblock>`

.. versionadded:: v24.1.0

  JSON-RPC 2.0 is supported for requests that include ``"jsonrpc": "2.0"``.
  Responses to these requests contain either ``result`` or ``error``, but not
  both, and errors from RPC commands are returned with HTTP status 200. JSON-RPC
  2.0 requests without an ``id`` are notifications and receive an empty response
  with HTTP status 204.

  Earlier versions ignored the ``jsonrpc`` field, so check integrations that
  already send ``"jsonrpc": "2.0"``. They now receive the new response format and
  HTTP status codes. Requests with any value other than the string ``"1.0"`` or
  ``"2.0"`` are rejected with error code -32600. All other requests keep the
  previous response format, except that the response no longer contains an ``id``
  if the request had none.

.. _integration-fees:

Transaction Fees
----------------

The default minimum relay fee is 1 duff per byte. Dash Core 24.1.0 raises it to
100 duffs per byte once masternodes have signalled the change on the blockchain.
Software that pays a fixed fee of 1 duff per byte should be updated to pay 100
duffs per byte.

After the change takes effect, a transaction that pays less is only relayed if
the coins it spends are old enough to earn a discount. For example, a wallet
that holds 1 DASH in a single coin can make about one payment per day at 1 duff
per byte, because change starts without a discount. Outputs below 0.001 DASH are
not fully discounted, regardless of coin age. The same rules apply to asset lock
transactions. The discount is intended to give wallets time to update and may be
removed in a future release, so do not rely on it.

To use the current fee rate instead of a fixed value, read ``relayfee`` from the
``getnetworkinfo`` RPC, or ``minrelaytxfee`` and ``mempoolminfee`` from the
``getmempoolinfo`` RPC. These fields show the rate before any discount, in DASH
per kB. The ``agedcoinrelayfee`` field shows the lowest discounted rate.

Non-Standard Outputs
--------------------

.. versionchanged:: v24.1.0

  Nodes no longer relay transactions that create pay-to-public-key (P2PK) or
  bare multisig outputs by default.

Use P2PKH or P2SH outputs instead. Submitting a transaction that creates one of
these outputs using ``sendrawtransaction`` fails with error code -26 and the
reason ``p2pk`` or ``bare-multisig``. Masternodes also do not lock these
transactions with InstantSend before they are mined. Nodes that set
``permitbaremultisig=1`` accept bare multisig outputs. There is no option to
accept P2PK outputs on mainnet. Spending existing outputs of either type is not
affected.

Platform Addresses
------------------

`DIP18 <https://github.com/dashpay/dips/blob/master/dip-0018.md>`__ Dash
Platform addresses start with ``dash1`` (``tdash1`` on test networks).
Funds sent to a Platform address are converted to Dash Platform credits
instead of being paid to a regular Dash output. ``validateaddress``
reports a Platform address as valid and adds ``"isplatform": true`` to
its result. Systems that check withdrawal addresses with
``validateaddress`` should check this field and reject Platform
addresses unless they intend to support them.

Paying a Platform address requires a version 2 :ref:`asset lock
transaction <ref-txs-assetlocktx>`. Dash Core currently treats these
transactions as non-standard and does not relay them, so paying a Platform
address from Dash Core fails.

Special Transactions
--------------------

Dash Core v0.13.0 introduced the concept of “Special Transactions” as specified
in `DIP002 <https://github.com/dashpay/dips/blob/master/dip-0002.md>`__. Special
Transactions provide a more native way to implement additional features which do
not fit into the original concept of transactions. Please see the :ref:`Special
Transactions <integration-special-transactions>` section below for more
information.

Block Hashing Algorithm
-----------------------

Dash uses the X11 algorithm in place of SHA256 used in Bitcoin. It’s important
to note, however, that this only affects the hashing of the block itself. All
other internals utilize SHA256 hashes (transactions, merkle root, etc.), which
allows for most existing libraries to work in the Dash ecosystem. 


.. _integration-special-transactions:

Special Transactions
====================

This documentation is also available as a `PDF <https://github.com/dashpay/docs/raw/master/binary/integration/Integration-Resources-Transaction-Types.pdf>`__.

Dash 0.13.0 and higher implement `DIP002 Special Transactions <https://github.com/dashpay/dips/blob/master/dip-0002.md>`__, 
which form a basis for new transaction types that provide on-chain
metadata to assist various consensus mechanisms. The following special
transaction types exist:

+---------+------+----------------+----------------------------------------------------------------------+
| Version | Type | Payload Size   | Transaction Purpose / Example                                        |
+=========+======+================+======================================================================+
| 3       | 0    | n/a            | Standard Transaction                                                 |
+---------+------+----------------+----------------------------------------------------------------------+
| 3       | 1    | variable       | :ref:`Masternode Registration <ref-txs-proregtx>`                    |
+---------+------+----------------+----------------------------------------------------------------------+
| 3       | 2    | variable       | :ref:`Update Masternode Service <ref-txs-proupservtx>`               |
+---------+------+----------------+----------------------------------------------------------------------+
| 3       | 3    | variable       | :ref:`Update Masternode Operator <ref-txs-proupregtx>`               |
+---------+------+----------------+----------------------------------------------------------------------+
| 3       | 4    | variable       | :ref:`Masternode Revocation <ref-txs-prouprevtx>`                    |
+---------+------+----------------+----------------------------------------------------------------------+
| 3       | 5    | variable       | :ref:`Masternode List Merkle Proof <ref-txs-cbtx>`                   |
+---------+------+----------------+----------------------------------------------------------------------+
| 3       | 6    | variable       | :ref:`Quorum Commitment <ref-txs-qctx>`                              |
+---------+------+----------------+----------------------------------------------------------------------+
| 3       | 7    | 130 bytes      | :ref:`Masternode Hard Fork Signal <ref-txs-mnhftx>`                  |
+---------+------+----------------+----------------------------------------------------------------------+
| 3       | 8    | variable       | :ref:`Asset Lock <ref-txs-assetlocktx>`                              |
+---------+------+----------------+----------------------------------------------------------------------+
| 3       | 9    | variable       | :ref:`Asset Unlock <ref-txs-assetunlocktx>`                          |
+---------+------+----------------+----------------------------------------------------------------------+
| 3       | 10   | variable       | :ref:`Shared Masternode Dissolution <ref-txs-prodistx>`              |
+---------+------+----------------+----------------------------------------------------------------------+
| 3       | 11   | variable       | :ref:`Update Shared Masternode Share Reward <ref-txs-proupsharetx>`  |
+---------+------+----------------+----------------------------------------------------------------------+
| 3       | 12   | variable       | :ref:`Update Shared Masternode Registrar <ref-txs-proupsharedregtx>` |
+---------+------+----------------+----------------------------------------------------------------------+

Integration notes:

1. `DIP002 Special Transactions <https://github.com/dashpay/dips/blob/master/dip-0002.md>`__ 
   introduced a new Transaction Version and related “Payload” to the network.

2. Integrated Systems must be able to `serialize and deserialize <https://github.com/dashpay/dips/blob/master/dip-0002.md#serialization-hashing-and-signing>`__ 
   these new Transaction Types to accurately encode and decode
   Raw Transaction data.

3. From a `backwards compatibility <https://github.com/dashpay/dips/blob/master/dip-0002.md#compatibility>`__ 
   perspective, the 4 byte (32-bit) ``version`` field included in Classical
   Transactions was split into two fields: ``version`` and ``type``
   (each consisting of 2 bytes).

4. Refer to the :ref:`Special Transactions <ref-txs-special-txs>` 
   section of the Dash developer reference for additional detail on
   these data types, e.g. <variable int>.

5. :ref:`InstantSend <integration-instantsend>` status and Payload JSON
   (e.g. ``proRegTx``) is included in the JSON-RPC response, please note
   that this data is not part of the calculated hash and is provided for
   convenience.

6. The txid of a version 2 :ref:`Asset Unlock <ref-txs-assetunlocktx>`
   is calculated with its quorum signing fields set to zero, so it
   doesn't match a hash of the raw transaction bytes.

See the `transaction types integration documentation (PDF) <https://github.com/dashpay/docs/raw/master/binary/integration/Integration-Resources-Transaction-Types.pdf>`__
for worked examples of each transaction type.


.. _integration-instantsend:

InstantSend
===========

This documentation is also available as a `PDF <https://github.com/dashpay/docs/raw/master/binary/integration/Dash_v0.14_LLMQ_InstantSend.pdf>`__.

InstantSend is a feature provided by the Dash network that allows for
zero-confirmation transactions to be safely accepted and re-spent. The
network attempts to lock the inputs of every valid transaction when it
is broadcast to the network, except for masternode provider
transactions. Every secured transaction is included in a
following block in accordance with standard blockchain principles.
Transactions are typically locked by InstantSend within 3 seconds of
being propagated to the network.

InstantSend is enabled by the Masternode Network which comprises
several thousand masternode servers. These nodes are differentiated
from standard nodes by having proven ownership of 1,000 Dash, making the
network `highly resistant to Sybil attacks <https://en.wikipedia.org/wiki/Sybil_attack>`__. 
Masternodes form `Long-Living Masternode Quorums (LLMQs) <https://github.com/dashpay/dips/blob/master/dip-0006.md>`__, 
which are responsible for providing near-instant certainty to the transaction
participants that the transaction inputs cannot be re-spent, and that the
transaction will be included in a following block instead of a conflicting
transaction. 

This concept works as an extension to Nakamoto Consensus to provide additional
security. InstantSend enables transacted funds to be immediately and securely
re-spent by the recipient, even before the transaction is included in a block.


Receiving InstantSend Transactions
----------------------------------

.. note::

   An "InstantSend Transaction" is simply a standard transaction
   that has been provided additional assurances by the masternode
   network. As a result, and from an integration perspective, the
   only technical difference is the InstantSend status.

Receiving an InstantSend Transaction introduces two requirements:

1. The ability to determine the “InstantSend Status” of a given 
   transaction.

2. The ability to adjust “Confirmation Status” independently of block 
   confirmation.

InstantSend Status is provided by the dash daemon, typically through a direct
connection (e.g. RPC), :ref:`ZMQ notification
<examples-receiving-zmq-notifications>`, or through the usage of an
external wallet notification script.

Direct Connection
^^^^^^^^^^^^^^^^^

InstantSend Status can be identified through direct connection with the Dash
daemon using JSON-RPC protocol. The ``instantlock`` attribute of the JSON
response reflects the status of the transaction and is included in the following
commands:

- :ref:`getrawmempool <api-rpc-blockchain-getrawmempool>`
- :ref:`getmempoolancestors <api-rpc-blockchain-getmempoolancestors>`
- :ref:`getmempooldescendants <api-rpc-blockchain-getmempooldescendants>`
- :ref:`getmempoolentry <api-rpc-blockchain-getmempoolentry>`
- :ref:`getrawtransaction <api-rpc-raw-transactions-getrawtransaction>`
- :ref:`gettransaction <api-rpc-wallet-gettransaction>`
- :ref:`listtransactions <api-rpc-wallet-listtransactions>`
- :ref:`listsinceblock <api-rpc-wallet-listsinceblock>`

ZMQ Notification
^^^^^^^^^^^^^^^^

Whenever a transaction enters the mempool and whenever a transaction is locked
in the mempool, ZMQ notifications can be broadcast by the node. Refer to `the
list of possible ZMQ notifications
<https://github.com/dashpay/dash/blob/master/doc/zmq.md#usage>`__ for more
details.

The following notifications are relevant for recognizing transactions
and their corresponding instantlocks:

- zmqpubhashtx
- zmqpubhashtxlock
- zmqpubrawtx
- zmqpubrawtxlock

Wallet Notification
^^^^^^^^^^^^^^^^^^^

The Dash Core Daemon can be configured to execute an external script whenever an
InstantSend transaction relating to that wallet is observed. This is configured
by adding the following line to the dash.conf file::

  instantsendnotify=/path/to/concurrent/safe/handler %s

This is typically used with a wallet that has been populated with 
`watch-only <https://docs.dash.org/projects/core/en/stable/docs/resources/glossary.html#watch-only-address>`__ 
addresses.

New wallets are descriptor wallets, which do not support the
``importaddress`` RPC. To add watch-only addresses to a descriptor
wallet, create the wallet with private keys disabled and use
:ref:`importdescriptors <api-rpc-wallet-importdescriptors>` with an
``addr(<address>)`` descriptor (including the checksum returned by
``getdescriptorinfo``).

.. _is-broadcast:

Broadcasting InstantSend Transactions
-------------------------------------

.. tip::
   
   Because transactions on the Dash network are automatically InstantSend,
   no procedural changes are required to broadcast transactions as InstantSend.

Quorums attempt to lock every valid transaction by default without any
additional fee or action by the sending wallet or user. Masternode
provider transactions are the exception: they are never locked, so
wait for a ChainLock or block confirmations before treating one as
final (see :ref:`InstantSend <guide-features-instantsend>`). A transaction is
eligible for InstantSend when each of its inputs is considered
confirmed. This is the case when at least one of the following
circumstances is true: 

- the previous transaction referred to by the input is confirmed with 6 
  blocks
- the previous transaction is confirmed through an older InstantSend 
  lock
- the block containing the previous transaction is `ChainLocked <https://github.com/dashpay/dips/blob/master/dip-0008.md>`__

When checking the previous transaction for an InstantSend lock, it is
important to do this on mempool (non-mined) transactions. This
allows chained InstantSend locking.

Additional Resources
--------------------

The following resources provide additional information about InstantSend
and are intended to help provide a more complete understanding of the
underlying technologies.

- `InstantSend Technical Information <https://github.com/dashpay/dash/blob/master/doc/instantsend.md#zmq>`__
- :ref:`InstantSend Developer Documentation <guide-features-instantsend>`
- :ref:`Receiving ZMQ notifications <examples-receiving-zmq-notifications>`
- `DIP0010: LLMQ InstantSend <https://github.com/dashpay/dips/blob/master/dip-0010.md>`__
- `Product Brief: Dash Core v0.14 Release <https://blog.dash.org/product-brief-dash-core-release-v0-14-0-now-on-testnet-8f5f4ad45c96>`__

.. _integration-chainlocks:

ChainLocks
==========

ChainLocks are a feature provided by the Dash Network which provides certainty
when accepting payments. This technology, particularly when used in parallel
with :ref:`InstantSend <instantsend>`, creates an environment in which payments
can be accepted immediately and without the risk of “Blockchain Reorganization
Events”.

The risk of blockchain reorganization is typically addressed by requiring
multiple :term:`confirmations` before a transaction can be safely accepted as
payment. This type of indirect security is effective, but at a cost of time and
user experience. ChainLocks are a solution for this problem.

Receiving ChainLocks
--------------------

.. note::

   Once a ChainLock is observed for a block, each transaction in that block and
   all previous blocks can be considered irreversibly and fully confirmed.

Receiving a ChainLock introduces two requirements:

1. The ability to determine the “ChainLock Status” of a given block or
   transaction.

2. The ability to adjust “Confirmation Status” independently of block
   confirmation.

ChainLock status is provided by the dash daemon, typically through a direct
connection (e.g. RPC) or by a :ref:`ZMQ notification
<examples-receiving-zmq-notifications>`.

Direct Connection
^^^^^^^^^^^^^^^^^

ChainLock status can be identified through direct connection with the Dash
daemon using JSON-RPC protocol. The boolean ``chainlock`` attribute of the JSON
response reflects the ChainLock status of the block or transaction and is
included in the following commands:

- :ref:`getblock <api-rpc-blockchain-getblock>`
- :ref:`getblockheader <api-rpc-blockchain-getblockheader>`
- :ref:`getblockheaders <api-rpc-blockchain-getblockheaders>`
- :ref:`getrawtransaction <api-rpc-raw-transactions-getrawtransaction>`
- :ref:`gettransaction <api-rpc-wallet-gettransaction>`
- :ref:`listtransactions <api-rpc-wallet-listtransactions>`
- :ref:`listsinceblock <api-rpc-wallet-listsinceblock>`

ZMQ Notification
^^^^^^^^^^^^^^^^

ChainLock signatures are created shortly after the related block has been mined.
As a result it is recommended that integrated clients use :ref:`ZMQ (ZeroMQ)
notifications <examples-receiving-zmq-notifications>` in order to ensure
that this information is received as promptly as possible. Refer to `the
list of possible ZMQ notifications
<https://github.com/dashpay/dash/blob/master/doc/zmq.md#usage>`__ for more
details.

The following notifications are relevant for recognizing blocks and their
corresponding ChainLocks:

- zmqpubhashblock
- zmqpubhashchainlock
- zmqpubrawblock
- zmqpubrawchainlock
- zmqpubrawchainlocksig

This sample code uses the `js-dashd-zmq library
<https://github.com/dashpay/js-dashd-zmq>`__ to listen for ChainLock ZMQ
notifications and return the hash of blocks that receive a ChainLock. 

.. code-block:: javascript
   :caption: Subscribe to ChainLock hash ZMQ notifications

   const { ChainLock } = require('@dashevo/dashcore-lib');
   const ZMQClient = require('@dashevo/dashd-zmq');
   const client = new ZMQClient({
      protocol: 'tcp',
      host: '0.0.0.0',
      port: '20009',
   });

   (async () => {
      await client.connect();
      client.subscribe(ZMQClient.TOPICS.hashchainlock);
      client.on(ZMQClient.TOPICS.hashchainlock, async (hashChainLockMessage) => {
         console.log(`ChainLock received for block ${hashChainLockMessage}`)
      });
   })();

Wallet Notification
^^^^^^^^^^^^^^^^^^^

The Dash Core daemon can be configured to execute an external script whenever a
ChainLock is received. This is configured by adding the following line to the
dash.conf file::

  chainlocknotify=/path/to/concurrent/safe/handler %s

Additional Resources
--------------------

The following resources provide additional information about InstantSend and are
intended to help provide a more complete understanding of the underlying
technologies.

- :ref:`ChainLock Developer Documentation <guide-features-chainlocks>`
- :ref:`Receiving ZMQ notifications <examples-receiving-zmq-notifications>`
- `DIP0008: ChainLocks <https://github.com/dashpay/dips/blob/master/dip-0008.md>`__
- `Product Brief: Dash Core v0.14 Release <https://blog.dash.org/product-brief-dash-core-release-v0-14-0-now-on-testnet-8f5f4ad45c96>`__
