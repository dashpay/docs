.. meta::
   :description: Description of dialogs and interfaces in the Dash Core wallet
   :keywords: dash, core, wallet, interface, dialog, synchronisation, tools options

.. _dashcore-interface:

=========
Interface
=========

The Dash Core Wallet is an application that runs on your computer and
allows you to make transactions on the Dash network. Most transactions
are for sending or receiving Dash, but it is also possible to create
signed messages or control a masternode, for example. The Dash Core Wallet
interface is described in detail in the following sections.

The Main Window
===============

.. figure:: img/window-areas.png
   :width: 100 %

   The Dash Core Wallet

The Dash Core window is broken up into several areas:

-  The menu bar
-  The tab bar
-  The main area
-  The status bar

The Menu Bar
------------

The menu bar provides access to all functions of Dash Core. There are
four menus available:

File
  The File menu is used to manage your wallet and messages.
Settings
  The Settings menu provides access to wallet encryption options, the
  wallet's recovery phrase (**Show Recovery Phrase…**) and general software
  settings.
Window
  The Window menu provides access to your wallet addresses, information on the
  network and other advanced functions. Use **Zoom In** (**Ctrl + +**), **Zoom
  Out** (**Ctrl + -**) and **Reset Zoom** (**Ctrl + 0**) to change the font size
  of the whole application. On macOS, use **Cmd** instead of **Ctrl**. The new
  size is saved as the font scale on the :ref:`Appearance tab
  <dashcore-options-appearance>`. These entries are disabled if the
  ``-font-scale`` option is set.
Help
  The Help menu links to documentation, guides and legal statements
  relating to Dash Core.
   
The Tab Bar
-----------

The tab bar is used to quickly switch between the main areas of the Dash
Core. The content in the main area of Dash Core changes depending on
which tab you have selected. The following tabs are available:

The Overview tab
~~~~~~~~~~~~~~~~

The overview tab offers quick access to your balance and most recent
transactions, as well as the CoinJoin feature.

.. figure:: img/overview.png

   The Overview tab

The left part of the main area is divided into two areas. The upper area
shows your balances, which may be divided into **Spendable** and
**Watch-only** balances if you have loaded watch addresses:

Available
  This shows your current liquid balance. This is the amount of Dash
  you can spend now.

Pending
  This shows funds waiting for a transaction to complete.

Immature
  This shows funds from masternode or mining payments which have not
  yet reached the required number of confirmations.
   
Total
  This is simply your available and pending funds added together.

The lower area shows the CoinJoin status and allows you to process
your funds using CoinJoin on the Dash masternode network.

The right part of the screen shows your recent transactions. Recent
incoming transactions appear green, prefixed by a + sign. Recent
outgoing transactions appear red, prefixed by a - sign. For more details
on your transaction history, see the **Transactions** tab.

**Discreet mode**

.. versionadded:: v20.1.0

  Discreet mode enables hiding value and transaction information on the Overview
  tab.

To toggle discreet mode off and on, click **Settings > Discreet mode**. With
discreet mode enabled, your Overview tab will appear as shown below.

.. figure:: img/overview-discreet.png

   The Overview tab with discreet mode enabled

The Send Tab
~~~~~~~~~~~~

The Send tab allows you to send funds to another address on the Dash
network. It contains fields to enter the recipient’s address, a label
for the address, and the amount of Dash you wish to send. Options
related to the transaction fee are also available. A quick view of your
total balance is also available in the lower right corner.

.. figure:: img/send.png

   The Send tab

The Receive Tab
~~~~~~~~~~~~~~~

The Receive tab allows you to create addresses to receive Dash. You can
create a request for a specific amount of Dash or include a specific
message, and send it to another user as a link or QR code.

.. figure:: img/receive.png

   The Receive tab

The Transactions Tab
~~~~~~~~~~~~~~~~~~~~

The Transactions tab shows the entire transaction history for all
addresses associated with your wallet. This appears as a table showing
the time, type, label and amount of Dash for each transaction. You can
also export the transaction history as a CSV file by clicking the Export
button in the bottom right corner of the window.

The icons in the leftmost column indicate the status of the transaction.
A tick indicates that the recommended number of confirmations has been
passed, while a circular progress indicator indicates the number of
confirmations. A lightning bolt indicates a transaction with an existing
InstantSend lock.

Besides sent, received and mined transactions, the Type column can show the
following types. You can use the type filter above the table to show only one
type of transaction.

Masternode Registration and Masternode Update
  A transaction that registers a masternode or updates a masternode
  registration. The amount is the change in your wallet balance, which is
  normally only the network fee. The **Masternode** filter shows both types.

Asset Lock
  A transaction that locks funds for use on Dash Platform. The amount is the
  change in your wallet balance, including the network fee.

Platform Transfer
  A withdrawal of funds from Dash Platform to your wallet.

Data Transaction
  A transaction output that stores data instead of transferring funds.

Dust Receive
  A very small amount received from another wallet and locked by dust attack
  protection (see the Options dialog's Wallet tab). To unlock it, right-click
  the transaction and select **Unlock dust UTXO**.

.. figure:: img/transactions.png

   The Transactions tab

The CoinJoin Tab
~~~~~~~~~~~~~~~~

The CoinJoin tab allows you to send funds to another address on the
Dash network with enhanced privacy. It contains fields to enter the
recipient’s address, a label for the address, and the amount of Dash you
wish to send. Options related to the transaction fee are also available.
A quick view of your total CoinJoin balance is also available in the
lower right corner.

.. figure:: img/coinjoin.png

   The CoinJoin tab

The Masternodes Tab
~~~~~~~~~~~~~~~~~~~

The Masternodes tab shows an overview of the masternodes currently
registered on the Dash network. You can filter the data by entering a
value in the Filter List field. Check **Owned** to display only
masternodes the loaded wallet has keys for, such as the collateral, owner,
voting or payout keys, or the keys of a share in a shared masternode.
Check **Hide banned** to hide masternodes that are currently PoSe banned.

The type filter can show all masternodes, or only regular masternodes,
evonodes or shared masternodes. Click **Register Masternode…** to register a
new masternode or evonode using the loaded wallet, or click **Shared
Masternode…** to create a masternode whose collateral is pooled by multiple
parties, or to continue a saved session. See :ref:`dashcore-mn-wizard` for
details on registering a masternode from this tab, and
:ref:`masternode-maintenance` for details on maintaining a masternode.

Right-click a masternode to copy its ProTx hash or collateral outpoint, filter
the list by one of its addresses, or maintain a masternode controlled by the
loaded wallet. Maintenance actions include **Update Service…**, **Update
Registrar…** and **Revoke…**. Shared masternodes also offer **Change Reward
Address…**, **Rotate Keys…**, **Dissolve…** and **Create Standby
Dissolution…**. Actions that the loaded wallet cannot perform are disabled,
and their tooltips explain why.

Double-click a masternode to view its details. Use the copy button next to a
field to copy its value, or click **Copy all details** to copy everything.

.. figure:: img/masternodes.png

   The Masternodes tab

The Governance Tab
~~~~~~~~~~~~~~~~~~

The Governance tab shows an overview of the governance proposals currently
active on the Dash network. You can filter the data by entering a
value in the Filter List field.

The tab also shows an estimate of the voting deadline for the current
superblock cycle. When a wallet is loaded, the **My Votes** column summarizes
the current votes on each proposal from masternodes whose voting keys are in the
wallet, or shows **No voting keys**. Select a proposal and click **Votes…** to
view each masternode's current vote and to vote with selected masternodes. See
:ref:`proposal-vote-core-qt` for details.

The **Payments Left** column shows the estimated number of superblocks left in
each proposal's payment window.

.. figure:: img/governance.png

   The Governance tab


The Status Bar
--------------

The status bar shows a synchronization progress bar and a row of status
icons which indicate the status of your connection to the Dash network.

The Synchronization Bar
~~~~~~~~~~~~~~~~~~~~~~~

This bar shows the synchronization status of Dash Core with the Dash
network. Each time you open Dash Core, it will begin downloading the
blocks which have been created on the blockchain in the time since you
last opened the app. These blocks are downloaded from other Dash users
and masternodes. If you have never opened the app before, this could
mean several years’ worth of blocks need downloading. The following
statuses are possible:

No block source available
  This occurs if your internet connection is down, or if the ports
  required by Dash Core are blocked by a firewall.
Synchronizing with network
  Dash Core is downloading blocks from the network.
Synchronizing governance objects
  Dash Core is synchronizing P2P governance data.

Once synchronization is complete, the progress bar will disappear and a
tick will appear on the right of the status bar.

The Status Icons
~~~~~~~~~~~~~~~~

..  image:: img/hd.png
   :scale: 50 %
   :align: left

This icon appears when your wallet is running in hierarchical
deterministic (HD) mode. See :ref:`here <dashcore-hd>` for documentation
on HD mode.

..  image:: img/locks.png
   :scale: 50 %
   :align: left

The lock icons indicate the status of your wallet: either
locked or unlocked. You need to unlock your wallet to send funds or
perform certain other actions.

..  image:: img/network-icons.png
   :scale: 50 %
   :align: left

These icons indicate the quality of your connection to the Dash network.
If you cannot connect because of network problems, you will see only
gray bars. More bars indicate more connections to your peers on the
network.

..  image:: img/sync.png
   :scale: 50 %
   :align: left

These icons show the synchronization status of Dash Core with the
network. Once synchronization is complete, the icon will become a green
tick.


The Options Dialog
==================

This documentation describes the functionality of the Dash Core Options
dialog, available under the **Settings > Options** menu in Dash Core.

Many options, such as pruning, proxy, CoinJoin and dust protection
settings, are saved to the *settings.json* file in the data directory. They
also apply when you run ``dashd`` and take precedence over the same
settings in *dash.conf*. Options set on the command line take precedence
over this dialog and are listed at the bottom of the dialog.

Main tab
--------

The Main tab of the Options dialog contains settings related to startup
and performance of the Dash Core app.

.. figure:: img/options-main.png
   :scale: 50 %

   The Main tab of the Dash Core Options dialog

Start Dash Core on system login
  This option causes Dash Core to start automatically when the current
  user logs in. On most computers there is only one main user account
  which is logged in automatically when the computer turns on, so this
  option is effectively the same as starting Dash Core together with the
  operating system.

Show tray icon
  When this option is enabled, Dash Core will display an icon in the
  system tray. This option must be selected to enable
  **Minimize to the tray instead of the taskbar**.

Minimize to the tray instead of the taskbar
  When this option is enabled and the Dash Core window is minimized, it
  will no longer appear in your taskbar as a running task. Instead, Dash
  Core will keep running in the background and can be re-opened from the
  Dash icon in the system tray (the area next to your system clock). This
  option can only be selected when **Show tray icon** is selected.

Minimize on close
  When this option is enabled, clicking the X button in the top right
  corner of the window will cause Dash Core to minimize rather than close.
  To completely close the app, select **File > Exit**.

Prune block storage to
  This option enables pruning of blocks and specifies the amount of storage to
  use for block storage. Enabling pruning significantly reduces the disk space
  required to store transactions. All blocks are still fully validated.
  Starting with Dash Core 24.1.0, governance remains available when pruning is
  enabled. See :ref:`governance-pruned-nodes` for details.
  Reverting this setting requires re-downloading the entire blockchain.

Size of database cache
  This option specifies the size of the database cache in memory. A higher
  value will result in increased performance when adding new blocks at the
  cost of higher memory usage. The default value is 300MB and it should
  not be set lower than this level.

Number of script verification threads
  This option sets the number of script verification threads, ranging from
  -4 to 16. `Script verification <https://en.bitcoin.it/wiki/Script>`__ is
  the process of following instructions recorded in the blockchain to
  ensure the transactions are valid. 0 means automatic and will allow
  script verification to scale to the number of cores available on your
  processor. Setting a positive number specifies that Dash Core should use
  that number of processor cores, while setting a negative number will
  leave that number of processor cores free.

Enable RPC Server
  This option allows you or a third-party tool to communicate with the node
  through command-line and JSON-RPC commands.

Wallet tab
----------

The Wallet tab of the Options dialog contains settings related to how
addresses are managed in the Dash Core app. The first time you run Dash
Core, it will generate a new wallet containing 1000 unique Dash
addresses. This tab allows you to configure how these addresses are used
as inputs with the Coin Control, CoinJoin and Masternode features.

.. figure:: img/options-wallet.png
   :scale: 50 %

   The Wallet tab of the Dash Core Options dialog

Subtract fee from amount by default
  Whether to set subtract fee from amount as default or not.

Enable coin control features
  Your Dash Core wallet balance is actually the sum total of all
  addresses holding balance that are associated with your wallet. When
  you spend Dash, Dash Core will withdraw from as many inputs as
  necessary to make up the desired amount of Dash to be transferred.
  This behavior may be undesirable if you want to keep a certain balance
  on one address. Enabling this option will add a button labelled
  **Inputs** on the **Send** tab. This provides access to the **Coin
  Selection** dialog, which can be used to lock, unlock and prioritize
  different addresses in your wallet. See :ref:`here <coin-control>` for
  a more detailed explanation of Coin Control.

Enable PSBT controls
  Enabling this option adds a **Create Unsigned** button to the send
  confirmation dialog. This creates a partially signed transaction (PSBT)
  instead of sending the transaction, which you can save or copy and then
  sign with, for example, an offline Dash Core wallet or a PSBT-compatible
  hardware wallet.

Keep custom change address
  Whether to keep the specified custom change address or not.
  
Spend unconfirmed change
  When this option is enabled, the Dash Core wallet permits you to
  immediately spend change from previous transactions that has been
  transferred internally between addresses associated with the same
  wallet. This is possible even if the transaction has not yet been
  confirmed because the wallet knows it will eventually be confirmed since
  it created the internal transaction itself. Leaving this option enabled
  allows you to create new transactions even if previous transactions have
  not yet been confirmed.

Enable CoinJoin features
  Enabling this option displays the CoinJoin tab in the main Dash
  Core window and the Options dialog, and allows you to process and
  spend your balance using CoinJoin.

Enable dust attack protection
  Enabling this option automatically locks very small amounts received
  from other wallets, which may be part of a dust attack intended to
  link your addresses. Locked amounts are not spent together with your
  other funds. Incoming amounts at or below the **Dust threshold** (in
  duffs) are locked, and appear as **Dust Receive** on the
  **Transactions** tab. To unlock an amount, right-click the transaction
  on the **Transactions** tab and select **Unlock dust UTXO**. Locks
  remain in place if you later lower the threshold or disable the
  option, but the transaction then no longer appears as **Dust Receive**.
  To unlock such an amount, use **Unlock unspent** in :ref:`Coin Control
  <coin-control>`. This is the same setting as the
  ``-dustprotectionthreshold`` command-line option.

External signer script path
  This experimental option allows Dash Core to use an external signing
  device, such as a hardware wallet. Enter the full path to a compatible
  signer script. Changing this option requires restarting Dash Core.
  Only use scripts from a trusted source, since malware can steal your
  funds. This option is not available in the Windows version of Dash
  Core.

CoinJoin tab
------------

The CoinJoin tab contains options relating to how CoinJoin
functions in Dash Core.

.. figure:: img/options-coinjoin.png
   :scale: 50 %

   The CoinJoin tab of the Dash Core Options dialog

Enable advanced interface
  Enabling this option changes the interface on the Overview
  tab of the Dash Core wallet to include more information, such as the
  remaining keys (legacy wallets only), percentage completion and current
  operation. See
  :ref:`here <dashcore-coinjoin-instantsend>` for a full explanation
  of how to use CoinJoin.

Show popups for mixing transactions
  Enabling this option will display notifications as the CoinJoin
  transactions are created.

Warn if the wallet is running out of keys
  Enabling this option will cause Dash Core to display a warning when
  the original set of 1000 addresses in a legacy wallet is running out,
  which may affect CoinJoin processing. When 900 addresses are used, a
  legacy wallet must create more addresses. It can only do this if you
  have automatic backups enabled. Descriptor wallets do not need
  automatic backups for CoinJoin and do not show this warning. However,
  if automatic backups are disabled (``-createwalletbackups=0`` or
  ``-maxwalletbackups=0``), Dash Core disables CoinJoin on the Overview tab
  for all wallets.

Enable multi-session
  Normally CoinJoin processing is completed in several consecutive
  rounds, each using a single masternode. Enabling this option allows
  multi-session, which means you can use multiple masternode servers at
  the same time, greatly increasing the speed of the CoinJoin process at
  the cost of creating more addresses and thus requiring more frequent
  backups of legacy wallets.

Mixing rounds
  Use this option to control the number of rounds of CoinJoin to be
  processed for your chosen balance. Each round of processing uses a new
  masternode. The higher the number of rounds, the more difficult it
  becomes to trace the Dash to its original address. This is at the
  expense of more time required for processing and potentially higher
  fees.

Target balance
  This option allows you to specify how much Dash should be kept on
  balance in a ready-to-use processed state, meaning it has already
  passed through the CoinJoin process. The available amount is shown as
  the balance on the CoinJoin tab.

Network tab
-----------

This tab includes options related to your Dash network connection.

.. figure:: img/options-network.png
   :scale: 50 %

   The Network tab of the Dash Core Options dialog

Map port using PCP or NAT-PMP
  This option causes Dash Core to automatically attempt to open and map
  the client port on your router using
  `PCP <https://en.wikipedia.org/wiki/Port_Control_Protocol>`__ (Port Control
  Protocol) or
  `NAT-PMP <https://en.wikipedia.org/wiki/NAT_Port_Mapping_Protocol>`__
  (NAT Port Mapping Protocol). If your router supports one of these protocols,
  other nodes can connect to yours without any special settings on your router.
  Dash Core 24.1.0 removed UPnP support. If you previously enabled **Map port
  using UPnP**, this option is enabled instead when you upgrade, unless you had
  already changed the NAT-PMP option yourself.

Allow incoming connections
  This option causes your client to accept external connections. Since
  Dash is a peer-to-peer network and Dash Core is considered a full client
  because it stores a copy of the blockchain on your device, enabling this
  option helps other clients synchronize the blockchain and network
  through your node.

Connect through SOCKS5 proxy (default proxy)
  These options allow users on an intranet requiring a proxy to reach the
  broader internet to specify the address of their proxy server to relay
  requests to the internet. Contact your system administrator or check out
  the network settings in your web browser if you are unable to connect
  and suspect a proxy may be the source of the problem.

Use separate SOCKS5 proxy to reach peers via Tor hidden services
  These options allow you to specify an additional proxy server designed
  to help you connect to peers on the Tor network. This is an advanced
  option for increased privacy and requires a Tor proxy on your network.
  For more information about Tor, see
  `here <https://www.torproject.org/>`__.

Display tab
-----------

This tab contains options relating to the display of the Dash Core app
window.

.. figure:: img/options-display.png
   :scale: 50 %

   The Display tab of the Dash Core Options dialog

User interface language
  Select your preferred language from this drop-down menu. Changing the
  language requires you to restart the Dash Core app.

Show Masternodes tab
  Enabling this option causes Dash Core to display an additional
  Masternodes tab to the right of the Transactions tab. The Masternodes tab can
  be used to view details of masternodes registered on the Dash blockchain.

Show Governance tab
  Enabling this option causes Dash Core to display an additional Governance tab.
  The Governance tab can be used to view details of governance proposals active
  on the Dash network.

Show governance clock
  Enabling this option shows the governance clock in the status bar. This option
  is only available when the Governance tab is shown.

Unit to show amounts in
  This allows you to change the default unit of currency in Dash Core from
  DASH to mDASH, µDASH or duffs. Each unit shifts the decimal separator
  three places to the right. Duffs are the smallest unit into which Dash
  may be separated.

Decimal digits
  This option allows you to select how many decimal digits will be
  displayed in the user interface. This does not affect internal
  accounting of your inputs and balance.

Third party transaction URLs
  This option allows you to specify and external website to inspect a
  particular address or transaction on the blockchain. Several blockchain
  explorers are available for this. To use this feature, enter the URL of
  your favorite blockchain explorer, replacing the %s with the transaction
  ID. You will then be able to access this blockchain explorer directly
  from Dash Core using the context menu of any given transaction.   

.. _dashcore-options-appearance:

Appearance tab
--------------

This tab contains options relating to the visual appearance of the Dash
Core app window.

.. figure:: img/options-appearance.png
   :scale: 50 %

   The Appearance tab of the Dash Core Options dialog

Theme
  You can use this option to select a different theme governing the
  appearance of the Dash Core window. All functionality is identical under
  the different themes.

Font Family
  This option allows you to select a different font to display text in
  the window.

Font Scale and Weight
  These options control the size and weight of fonts in the window. The font
  scale can be set between -50 and 100.

Font in the Overview tab
  This option allows you to select a different font to display the
  balances on the Overview tab.

The Tools Dialog
================

This documentation describes the functionality of the Dash Core Tools
dialog, available under the **Window** menu in Dash Core.

Information tab
---------------

The buttons at the top of the Information tab switch between three views:
**General**, **Network** and **Governance**.

.. figure:: img/tools-information.png
   :scale: 50 %

   The Information tab of the Dash Core Tools dialog

General
  This section displays information on the name and version of the client
  and database, and the location of the current application data
  directory.

Network
  This section displays information and statistics on the network to which
  you are connected.

Block chain
  This section shows the current status of the blockchain.

Memory pool
  This section shows the status of the memory pool, which contains
  transactions that could not yet be written to a block. This includes
  both transactions created since the last block and transactions which
  could not be entered in the last block because it was full.

To open debug.log from the application data directory, click **File > Open
debug log file**. This file contains output from Dash Core which may help to
diagnose errors.

The **Network** view shows the status of Dash-specific network features.

.. figure:: img/tools-information-network.png
   :scale: 50 %

   The Network view of the Information tab

Credit Pool
  This section shows the funds locked in the Platform credit pool, the change
  in the last block, the number of pending unlocks and the current withdrawal
  limit.

InstantSend
  This section shows the number of verified and unverified InstantSend locks,
  locks still waiting for their transaction, and transactions without an
  InstantSend lock.

Masternodes
  This section shows the total and enabled number of regular masternodes and
  evonodes.

ChainLocks
  This section shows the height, time and hash of the most recent ChainLocked
  block.

Quorums
  This section lists each long-living masternode quorum (LLMQ) type with its
  number of active quorums and their health. Hover over an entry for more
  detail, such as when the last quorum formed.

The **Governance** view summarizes the current governance cycle.

.. figure:: img/tools-information-governance.png
   :scale: 50 %

   The Governance view of the Information tab

General
  This section shows the number of completed voting cycles, the last and next
  superblock heights, and the voting cutoff block for the next superblock.

Participation
  This section shows the highest number of masternodes and evonodes that have
  voted on a single proposal, out of those eligible, and the number of yes
  votes a proposal needs to pass.

Node
  This section shows how many masternodes this wallet controls the voting keys
  for, and how many votes they have.

Proposals
  This section shows the number of proposals, how much of the budget is
  allocated to proposals that will be funded, and how many proposals are
  passing, passing but unfunded because the budget is used up, or failing. The
  chart shows each passing proposal's share of the budget.

Console tab
-----------

The Console tab provides an interface with the Dash Core RPC (remote procedure
call) console. This is equivalent to the ``dash-cli`` command on headless
versions of Dash, such as ``dashd`` running on a masternode. Click the red ``×``
icon to clear the console, and see the detailed :ref:`documentation
<api-rpc>` on RPC commands to learn about the possible commands you can
issue.

.. figure:: img/tools-console.png
   :scale: 50 %

   The Console tab of the Dash Core Tools dialog

Network Traffic tab
-------------------

The Network Traffic tab shows a graph of traffic sent and received to
peers on the network over time. You can adjust the time period using the
slider or **Reset** the graph.

.. figure:: img/tools-network-traffic.png
   :scale: 50 %

   The Network Traffic tab of the Dash Core Tools dialog

Peers tab
---------

The Peers tab shows a list of other full nodes connected to your Dash
Core client. The IP address, version and ping time are visible.
Selecting a peer shows additional information on the data exchanged with
that peer.

.. figure:: img/tools-peers.png
   :scale: 50 %

   The Peers tab of the Dash Core Tools dialog

Repair tab
----------

The Repair tab offers a range of commands to restore a wallet to a
functional state. The rescan commands run without restarting Dash Core and
apply to the wallet shown at the top of the tab. If more than one wallet is
loaded, select the wallet in the **Wallet** dropdown on the Console tab.

.. figure:: img/tools-wallet-repair.png
   :scale: 50 %

   The Repair tab of the Dash Core Tools dialog

Rescan Chain
  Rescans the already downloaded blockchain for any transactions affecting
  accounts contained in the wallet, starting from the wallet creation time.
  This may be necessary if you replace your wallet.dat file with a different
  wallet or a backup - the wallet logic will not know about these
  transactions, so a rescan is necessary to determine balances.

Rescan Chain (full)
  Performs the same operation as *Rescan Chain* but scans from the genesis
  block instead of the wallet creation time.

Rebuild Index
  Restarts Dash Core, discards the current blockchain and chainstate indexes
  (the database of unspent transaction outputs) and rebuilds it from existing
  block files. This can be useful to recover missing or stuck balances.

.. note::
  The wallet salvage option is available in the standalone dash-wallet
  command-line application and only works with legacy wallets. Running
  dash-wallet with the ``salvage`` command assumes the wallet provided by
  the ``-wallet`` parameter is corrupted and cannot be read. It renames
  the wallet file to *wallet.dat.<timestamp>.bak* and scans it to attempt
  to recover any private keys into a new *wallet.dat* file.

  Example: ``dash-wallet -wallet=mywallet salvage``
