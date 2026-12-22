.. meta::
   :description: Maintaining a Dash masternode involves staying up to date with the latest version, voting and handling payments
   :keywords: dash, cryptocurrency, masternode, maintenance, maintain, payments, withdrawal, voting, monitoring, dip3, upgrade, deterministic

.. _masternode-maintenance:

===========
Maintenance
===========

Masternodes require regular maintenance to ensure you do not drop off
the payment queue. This includes promptly installing updates to Dash, as
well as maintaining the security and performance of the server. In
addition, masternodes should vote on proposals and perform other tasks
in the interest of the network and the value of the Dash they hold.


.. _masternode-update:

Masternode Software Update
==========================

The Dash Core software requires regular updates in order to remain
consistent with the current network consensus. Follow the procedure
described below to manually update your masternode. If you are still
using the legacy dashman installer, see the legacy update documentation
`here <https://docs.dash.org/en/0.15.0/masternodes/maintenance.html#masternode-software-update>`__.

Manual update
-------------

Major releases can be mandatory and can change configuration requirements,
so read the `release notes <https://github.com/dashpay/dash/releases/latest>`__
before upgrading.

To update Dash manually, log in to your server using ssh or PuTTY. If
your crontab contains an entry to automatically restart dashd, invoke
``crontab -e`` and comment out the appropriate line by adding the ``#``
character. It should look something like this::

  # * * * * * pidof dashd || ~/.dashcore/dashd

Then stop Dash running::

  ~/.dashcore/dash-cli stop

Visit the `GitHub releases page
<https://github.com/dashpay/dash/releases/latest>`_ and copy the link to the
latest `x86_64-linux-gnu` version. Go back to your terminal window and
enter the following command, pasting in the address to the latest
version of Dash Core by right clicking or pressing **Ctrl + V**::

  cd /tmp
  wget https://github.com/dashpay/dash/releases/download/v24.0.7/dashcore-24.0.7-x86_64-linux-gnu.tar.gz

Verify the authenticity of your download by checking its detached
signature against the public key published by the Dash Core development
team. All releases of Dash since 0.16.0 are signed using GPG with the
following key:

- Pasta (pasta) with the key ``5252 7BED ABE8 7984``, `verifiable on Keybase
  <https://keybase.io/pasta>`__ (`download <https://keybase.io/pasta/pgp_keys.asc>`__)

::

  curl https://keybase.io/pasta/pgp_keys.asc | gpg --import
  wget https://github.com/dashpay/dash/releases/download/v24.0.7/dashcore-24.0.7-x86_64-linux-gnu.tar.gz.asc
  gpg --verify dashcore-24.0.7-x86_64-linux-gnu.tar.gz.asc dashcore-24.0.7-x86_64-linux-gnu.tar.gz

Extract the compressed archive and copy the new files to the directory::

  tar xfv dashcore-24.0.7-x86_64-linux-gnu.tar.gz
  cp -f dashcore-24.0.7/bin/dashd ~/.dashcore/
  cp -f dashcore-24.0.7/bin/dash-cli ~/.dashcore/

Restart Dash::

  ~/.dashcore/dashd

You will see a message reading "Dash Core server starting".
The Dash software on the masternode is now updated.


.. _update-dip3-config:

Updating Masternode Information
===============================

Periodically, it may be necessary to update masternode information if
any information relating to the owner or operator changes. Examples may
include a change in IP address, change in owner/operator payout address
or changes to the nominated voting/operator keys. It is also possible to
revoke a masternode's registered status (in the event of a security
breach, for example) to force both owner and operator to update their
details.

Changing the BLS operator key or creating a new ProTx based on the same
collateral transaction will reset your position in the payment queue.
Changing your IP address or making changes to the voting or various
payout addresses will not reset your position in the payment queue.

.. _dashcore-mn-maintenance:

Using the Dash Core wallet
--------------------------

Starting with Dash Core v24.0.0, the transactions described below can also be
created from the **Masternodes** tab of the Dash Core wallet. Right-click a
masternode in the list to open the context menu and select one of the following
actions. Check **Owned** to show only the masternodes this wallet has keys for.

.. figure:: img/dashcore-mn-context-menu.png
   :width: 400px

   Masternode list context menu in Dash Core

- **Update Service…**: Creates a :ref:`ProUpServTx <dip3-update-service>`. Every
  current value is prefilled, so only change the fields you want to update, such
  as the **Service addresses** or, for evonodes, the Platform fields. Enter the
  operator BLS secret key in the **Operator key** field. If the masternode has a
  non-zero operator reward, the **Operator payout address** can also be set. A
  successful update also revives a PoSe-banned masternode.
- **Update Registrar…**: Creates a :ref:`ProUpRegTx <dip3-update-registrar>` to
  change the **Operator public key**, **Voting address** or **Payout address**.
  The owner key must be present in this wallet. Changing the operator key
  immediately PoSe-bans the masternode, and the new operator must then send an
  Update Service transaction to revive it.
- **Revoke…**: Creates a :ref:`ProUpRevTx <dip3-revoke>`. Select a **Reason**
  (**Not specified**, **Termination of service**, **Compromised keys** or
  **Change of keys**) and enter the operator BLS secret key in the **Operator
  key** field. Revoking clears the service address and PoSe-bans the masternode
  until its owner changes the operator key. The collateral is not affected.

Each dialog also has a **Fee source** field. For **Update Service…** and
**Revoke…**, **Automatic (recommended)** pays the fee from the current operator
payout address, then the masternode payout address. For **Update Registrar…**,
it uses the masternode's current payout address. Select an address only to
override that choice. For shared masternodes, select an address of your wallet
instead. Click **Send Update** (or
**Revoke**) to sign and broadcast the transaction. If your wallet is encrypted,
you will be asked to unlock it. The transaction ID is shown once the
transaction has been sent.

.. note::

  The operator key is entered manually and is not stored in the wallet, unless
  you generated it with ``getnewoperatorkey``. In that case, unlock the wallet and
  use ``getoperatorkey <index>`` to display it. If you restored the wallet from
  its recovery phrase and the key is not found, enter ``getnewoperatorkey`` once
  without using the key it returns, run ``rescanblockchain`` and try again.

  The wallet sending the transaction only needs to be able to sign transactions
  to pay the fee, except for **Update Registrar…**, which also requires the owner
  key. The payout address of a masternode with multiple payouts cannot be
  changed from this dialog. Use the ``protx update_registrar`` command instead.

.. _shared-masternode-maintenance:

Shared masternodes
^^^^^^^^^^^^^^^^^^

:ref:`Shared masternodes <shared-masternode-setup>` appear in the list with the
type **Shared (you hold k of n)**. The context menu of a shared masternode
offers the following actions instead of **Update Registrar…**. They require one
of the masternode's share owner keys in this wallet. For **Change Reward
Address…** and **Rotate Keys…**, the fee is paid from an address of your wallet
that you select in **Fee source**. Dissolution fees are deducted from a
participant's refunded principal.

- **Change Reward Address…**: Changes where your share of the masternode's
  rewards is paid. Enter the **New reward address**, or click **Use new
  address** or **Use refund address**, then click **Send Update**. Only your
  share is affected. The amount and refund address of a share never change.
- **Rotate Keys…**: Changes the operator key and/or voting address. Every share
  owner must approve the change. One person enters the **New operator key**
  and/or **New voting address** and clicks **Prepare Request**, then sends the
  same request to every share owner. The others paste the request, click
  **Approve and Copy Reply** and send back their reply. When all approvals are
  in, the person who prepared the request clicks **Send Rotation**. The
  masternode is PoSe-banned as soon as the operator key changes, until the new
  operator sends an Update Service transaction.
- **Dissolve…**: Ends the masternode and returns every participant's principal
  to their refund address. This cannot be undone. Select **Dissolve Now** to
  dissolve on your own. During the early period, you pay the early-exit
  penalty and must confirm this before continuing. Select **Dissolve Together**
  to dissolve for free at any time with the approval of every share owner,
  using the same prepare and approve steps as **Rotate Keys…**, then click
  **Send Dissolution**.
- **Create Standby Dissolution…**: Creates a signed dissolution file that you
  keep offline and only broadcast if you need it. It never expires and recovers
  your principal even if your wallet is lost. The file holds two transactions:
  one that returns your full principal once the early period has ended, and one
  that is valid immediately but pays the early-exit penalty. Store the file
  with your refund address backup, separately from your wallet.

The dissolution actions are available once the registration has at least one
confirmation.

To continue a request you received from another share owner, open the **Shared
Masternode…** wizard and paste the message on the landing page. Dash Core opens
the matching dialog. If you paste a standby dissolution, Dash Core asks whether
to broadcast it.

.. _dip3-update-service:

ProUpServTx
-----------

The Provider Update Service Transaction (ProUpServTx) is used to update
information relating to the operator. An operator can update the IP
address and port fields of a masternode entry. For evonodes, they can
also update the Platform-related P2P and HTTP ports. If a non-zero
``operatorReward`` was set in the initial ProRegTx, the operator may
also set the ``operatorPayoutAddress`` field in the ProUpServTx. If
``operatorPayoutAddress`` is not set and ``operatorReward`` is non-zero,
the owner gets the full masternode reward.

Regular masternodes
^^^^^^^^^^^^^^^^^^^

A masternode ProUpServTx can be created from DMT by clicking the **Update service**
button, or from Dash Core using the following syntax::

  protx update_service proTxHash coreP2PAddrs operatorKey (operatorPayoutAddress feeSourceAddress)

Where:

- ``proTxHash``: The transaction id of the initial ProRegTx
- ``coreP2PAddrs``: Array of masternode address(es), in the format
  ``x.x.x.x:yyyy``. A single address string is also accepted. On mainnet,
  the first address must be an IPv4 address using port 9999. Private
  (RFC 1918) addresses are rejected.
- ``operatorKey``: The operator BLS private key associated with the
  registered operator public key
- ``operatorPayoutAddress`` (optional): The address used for operator 
  reward payments. Only allowed when the ProRegTx had a non-zero 
  ``operatorReward`` value. Enter ``""`` to use the
  last on-chain operator payout address, or as a placeholder when 
  specifying a ``feeSourceAddress``.
- ``feeSourceAddress`` (optional): An address used to fund ProTx fee. 
  ``operatorPayoutAddress`` will be used if not specified.

Example::

  protx update_service d6ec9a03e1251ac8c34178f47b6d763dc4ea6d96fd6eddb3c7aae2359e0f474a '["140.82.59.51:10002"]' 4308daa8de099d3d5f81694f6b618381e04311b9e0345b4f8b025392c33b0696 yf6Cj6VcCfDxU5yweAT3NKKvm278rVbkhu

::

  # Transaction ID returned
  fad61c5f21cf3c0832f782c1444d3d2e2a8dbff39c5925c38033730e64ecc598

The masternode is now removed from the PoSe-banned list, and the IP:port
and operator reward addresses are updated.

.. _dip3-update-service-evonode:

Evonodes
^^^^^^^^

An evonode ProUpServTx can be created from DMT by clicking the **Update service**
button, or from Dash Core using the following syntax::

  protx update_service_evo proTxHash coreP2PAddrs operatorKey platformNodeId platformP2PAddrs platformHTTPSAddrs (operatorPayoutAddress feeSourceAddress)

Where:

- ``proTxHash``: The transaction id of the initial ProRegTx
- ``coreP2PAddrs``: Array of masternode address(es), in the format
  ``x.x.x.x:yyyy``. A single address string is also accepted. On mainnet,
  the first address must be an IPv4 address using port 9999. Private
  (RFC 1918) addresses are rejected.
- ``operatorKey``: The operator BLS private key associated with the
  registered operator public key
- ``platformNodeId``: The Platform node ID derived from Platform P2P public key.
- ``platformP2PAddrs``: Array of addresses in the form "ADDR:PORT", or a bare port number such as
  ``26656``, used by Platform for peer-to-peer connection. On mainnet, the first entry must use
  port 26656 and the same IPv4 address as the first ``coreP2PAddrs`` entry. Must be unique on the
  network.
- ``platformHTTPSAddrs``: Array of addresses in the form "ADDR:PORT", or a bare port number such as
  ``443``, used by Platform for their HTTPS API. On mainnet, the first entry must use port 443 and
  the same IPv4 address as the first ``coreP2PAddrs`` entry. Must be unique on the network.
- ``operatorPayoutAddress`` (optional): The address used for operator 
  reward payments. Only allowed when the ProRegTx had a non-zero 
  ``operatorReward`` value. Enter ``""`` to use the
  last on-chain operator payout address, or as a placeholder when 
  specifying a ``feeSourceAddress``.
- ``feeSourceAddress`` (optional): An address used to fund ProTx fee. 
  ``operatorPayoutAddress`` will be used if not specified.

Example::

  protx update_service_evo d6ec9a03e1251ac8c34178f47b6d763dc4ea6d96fd6eddb3c7aae2359e0f474a '["140.82.59.51:10002"]' 4308daa8de099d3d5f81694f6b618381e04311b9e0345b4f8b025392c33b0696 972a33056d57359de8acfa4fb8b29dc1c14f76b8 26656 443 yf6Cj6VcCfDxU5yweAT3NKKvm278rVbkhu

::

  # Transaction ID returned
  fad61c5f21cf3c0832f782c1444d3d2e2a8dbff39c5925c38033730e64ecc598

The evonode is now removed from the PoSe-banned list. The IP:port,
Platform HTTP and P2P port and operator reward addresses are updated.

.. _dip3-update-registrar:

ProUpRegTx
----------

A Provider Update Registrar Transaction (ProUpRegTx) is used to update
information relating to the owner. An owner can update the operator's
BLS public key (e.g. to nominate a new operator), the voting address and
their own payout address. A ProUpRegTx can be created from DMT by
clicking the **Update operator key**, **Update voting key** or **Update
payout addr.** buttons, or from Dash Core using the following syntax::

  protx update_registrar proTxHash operatorKeyAddr votingKeyAddr payoutAddress (feeSourceAddress)

.. warning::
   
   Previously, ``protx update_registrar_legacy`` could be used to register a masternode with
   a legacy scheme BLS key. The legacy commands were deprecated as of Dash Core v23.0, so it
   is now recommended to generate a new basic scheme BLS key instead. This can be done by
   following the :ref:`Generate a BLS key pair <bls-generation>` instructions.

Where:

- ``proTxHash``: The transaction id of the initial ProRegTx
- ``operatorKeyAddr``: An updated BLS public key, or ``""`` to use the last on-chain operator key
- ``votingKeyAddr``: An updated voting key address, or ``""`` to use the last on-chain voting key
- ``payoutAddress``: An updated Dash address for owner payments, or ``""`` to use the currently
  active payout address
- ``feeSourceAddress`` (optional): An address used to fund ProTx fee. ``payoutAddress`` will be used
  if not specified.

Example to update payout address::

  protx update_registrar cedce432ebabc9366f5eb1e3abc219558de9fbd2530a13589b698e4bf917b8ae "" "" yi5kVoPQQ8xaVoriytJFzpvKomAQxg6zea

.. _dip3-revoke:

ProUpRevTx
----------

A Provider Update Revocation Transaction (ProUpRevTx) is used by the
operator to terminate service or signal the owner that a new BLS key is
required. It will immediately put the masternode in the PoSe-banned
state. The owner must then issue a ProUpRegTx to set a new operator key.
After the ProUpRegTx is mined to a block, the new operator must issue a
ProUpServTx to update the service-related metadata and clear the PoSe-
banned state (revive the masternode). A ProUpRevTx can be created from
DMT by clicking the **Revoke operator** button, or from Dash Core using
the following syntax::

  protx revoke proTxHash operatorKey reason (feeSourceAddress)

Where:

- ``proTxHash``: The transaction id of the initial ProRegTx
- ``operatorKey``: The operator BLS private key associated with the
  registered operator public key
- ``reason``: Integer value indicating the revocation `reason <https://github.com/dashpay/dips/blob/master/dip-0003.md#appendix-a-reasons-for-self-revocation-of-operators>`__
- ``feeSourceAddress`` (optional): An address used to fund ProTx fee. If not specified, ``operatorPayoutAddress`` will be used.

Example::

  protx revoke 9f5ec7540baeefc4b7581d88d236792851f26b4b754684a31ee35d09bdfb7fb6 565950700d7bdc6a9dbc9963920bc756551b02de6e4711eff9ba6d4af59c0101 0

Dashmate troubleshooting
========================

If you have trouble with a dashmate-based masternode, use the ``dashmate doctor`` command to collect
debug information for troubleshooting. See the :ref:`dashmate page <dashmate-doctor>` for details.

Proof of Service Bans
=====================

If your masternode fails to provide service to the network in accordance
with the current consensus rules, it will receive a :ref:`Proof of Service Ban <proof-of-service>`.
If your masternode is in the ``POSE_BANNED`` status, you should check
the following settings are configured correctly:

- Ensure you are running the :ref:`latest version of Dash <masternode-update>`.
  During DKG, quorum members vote against a masternode that runs an outdated
  protocol version.
- Ensure your masternode relays transactions (``blocksonly`` is not enabled)
  and serves compact block filters to other masternodes. See the
  :ref:`masternode requirements <masternode-config-requirements>`.
- Ensure your masternode stays online and connected. Starting with Dash Core
  24.1.0, quorum members also vote against a masternode that rarely signs the
  final commitments of its quorums.
- Ensure the masternode's :ref:`system clock is synchronized
  <server-system-clock>`.
- Ensure your masternode has sufficient memory, swap, processing power 
  and hard drive space
- Ensure you are fully synced to the `correct blockheight <https://insight.dash.org/insight/>`__, 
  and that you are on the correct chain and not forked off
- Ensure that a BLS private key is specified using the 
  ``masternodeblsprivkey`` option in the masternode's ``dash.conf`` file
- Ensure that the BLS private key on the masternode is unique on the 
  network and not shared with any other masternodes
- Ensure that the BLS private key on the masternode corresponds to the 
  BLS public key registered on the blockchain in the ``ProRegTx`` or 
  ``ProUpRegTx``
- Ensure that the ``externalip`` (and ``port`` if using testnet) are 
  specified correctly and not blocked by a firewall or port forwarding 
  service

Once you are certain these settings are correct, you can update your
service status on the network and return to the valid set of masternodes
by creating a :ref:`ProUpServTx <dip3-update-service>`. Monitor your
masternode closely using ``masternode status`` and/or the ``debug.log``
file after restoring service. This information can help you pinpoint the
specific misconfiguration that is causing the masternode to be banned.
The masternode will be banned again if it continues to fail to provide
service.


DashCentral voting, verification and monitoring
===============================================

DashCentral is a community-supported website managed by community member
Rango. It has become a *de facto* site for discussion of budget
proposals and to facilitate voting from a graphical user interface, but
also offers functions to monitor masternodes.

Adding your masternode to DashCentral
-------------------------------------

`Dashcentral <https://www.dashcentral.org/>`_ allows you to vote on
proposals from the comfort of your browser. After completing
`registration <https://www.dashcentral.org/register>`_, go to the
`masternodes <https://www.dashcentral.org/masternodes>`_ page and click
the **Add masternode now** button. Enter your collateral address on the
following screen:

.. figure:: img/maintenance-dc-add-masternode.png
   :width: 400px

   Adding a masternode to DashCentral

Click **Add masternode**. Your masternode has now been added to
DashCentral.

Enabling voting from DashCentral
--------------------------------

Click **Edit** under **Voting privkeys** to enter your masternode
private key to enable voting through the DashCentral web interface.
Enter a voting passphrase (not the same as your login password, but
equally important to remember!) and enter the private key (the same key
you used in the dash.conf file on your masternode) on the following
screen:

.. figure:: img/maintenance-dc-add-privkey.png
   :width: 400px

   Adding voting privkeys to DashCentral

It is important to note that the private key to start your masternode is
unrelated to the private keys to the collateral address storing your
1000 DASH. These keys can be used to issue commands on behalf of the
masternode, such as voting, but cannot be used to access the collateral.
The keys are encrypted on your device and never stored as plain text on
DashCentral servers. Once you have entered the key, click **Store
encrypted voting privkeys on server**. You can now vote on proposals
from the DashCentral web interface.

Verifying ownership
-------------------

You can also issue a message from your address to verify ownership of
your masternode to DashCentral. Click **Unverified** under **Ownership**
and the following screen will appear:

.. figure:: img/maintenance-dc-verify.png
   :width: 400px

   Verifying ownership of your masternode to DashCentral

Instructions on how to sign your collateral address using a software
wallet appear. If you are using a hardware wallet other than Trezor, you
will need to use the DMT app to sign the address. If you are using the
Trezor hardware wallet, go to your `Trezor wallet
<https://wallet.trezor.io/>`_, copy the collateral address and click
**Sign & Verify**. The following screen will appear, where you can enter
the message provided by DashCentral and the address you wish to sign:

.. figure:: img/maintenance-dc-sign.png
   :width: 400px

   Signing a message from the Trezor Wallet

Click **Sign**, confirm on your Trezor device and enter your PIN to sign
the message. A message signature will appear in the **Signature** box.
Copy this signature and paste it into the box on DashCentral and click
**Verify ownership**. Verification is now complete.

.. figure:: img/maintenance-dc-verified.png
   :width: 400px

   Masternode ownership has been successfully verified

Installing the DashCentral monitoring script
--------------------------------------------

DashCentral offers a service to monitor your masternode, automatically
restart dashd in the event of a crash and send email in the event of an
error. Go to the `Account settings
<https://www.dashcentral.org/account/edit>`_ page and generate a new API
key, adding a PIN to your account if necessary. Scroll to the following
screen:

.. figure:: img/maintenance-dc-monitoring.png
   :width: 400px

   Setting up the DashCentral monitoring script

Copy the link to the current version of the dashcentral script by right-
click and selecting **Copy link address**. Open PuTTY and connect to
your masternode, then type::

  wget https://www.dashcentral.org/downloads/dashcentral-updater-v6.tgz

Replace the link with the current version of dashcentral-updater as
necessary. Decompress the archive using the following command::

  tar xvzf dashcentral-updater-v6.tgz

View your masternode configuration details by typing::

  cat .dashcore/dash.conf

Copy the values for ``rpcuser`` and ``rpcpassword``. Then edit the
dashcentral configuration by typing::

  nano dashcentral-updater/dashcentral.conf

Replace the values for ``api_key``, your masternode collateral address,
``rpc_user``, ``rpc_password``, ``daemon_binary`` and ``daemon_datadir``
according to your system. A common configuration, where ``lwhite`` is
the name of the Linux user, may look like this:

.. figure:: img/maintenance-dc-update-config.png
   :width: 400px

   DashCentral updater configuration file

::

  ################
  # dashcentral-updater configuration
  ################

  our %settings = (
      # Enter your DashCentral api key here
      'api_key' => 'api_key_from_dashcentral'
  );

  our %masternodes = (
      'masternode_collateral_address' => {
          'rpc_host'           => 'localhost',
          'rpc_port'           => 9998,
          'rpc_user'           => 'rpc_user_from_dash.conf',
          'rpc_password'       => 'rpc_password_from_dash.conf',
          'daemon_autorestart' => 'enabled',
          'daemon_binary'      => '/home/<username>/.dashcore/dashd',
          'daemon_datadir'     => '/home/<username>/.dashcore'
      }
  );

Press **Ctrl + X** to exit, confirm you want save with **Y** and press
**Enter**. Test your configuration by running the dashcentral script,
then check the website. If it was successful, you will see that an
update has been sent::

  dashcentral-updater/dcupdater

.. figure:: img/maintenance-dc-update.png
   :width: 400px

   Manually testing the DashCentral updater

.. figure:: img/maintenance-dc-success.png
   :width: 400px

   DashCentral updater has successfully sent data to the DashCentral
   site

Once you have verified your configuration is working, we can edit the
crontab on your system to schedule the dcupdater script to run every 2
minutes. This allows the system to give you early warning in the event
of a fault and will even restart the dashd daemon if it hangs or
crashes. This is an effective way to make sure you do not drop off the
payment queue. Type the following command::

  crontab -e

Select an editor if necessary and add the following line at the end of
your crontab, replacing lwhite with your username on your
system::

  */2 * * * * /home/lwhite/dashcentral-updater/dcupdater

.. figure:: img/maintenance-dc-crontab.png
   :width: 400px

   Editing crontab to run the DashCentral updater automatically

Press **Ctrl + X** to exit, confirm you want save with **Y** and press
**Enter**. The dcupdater script will now run every two minutes, restart
dashd whenever necessary and email you in the event of an error.

Masternode monitoring tools
===========================

Several sites operated by community members are available to monitor key
information and statistics relating to the masternode network.

Block Explorers
---------------

Since Dash is a public blockchain, it is possible to use block explorers
to view the balances of any Dash public address, as well as examine the
transactions entered in any given block. Each unique transaction is also
searchable by its txid. A number of block explorers are available for
the Dash network.

- `Blockchair <https://blockchair.com/dash>`__ offers a block explorer
  with detailed visualizations to analyse the Dash blockchain.
- `CryptoID <https://chainz.cryptoid.info/>`__ offers a `Dash blockchain
  explorer <https://chainz.cryptoid.info/dash/>`__ and a `function
  <https://chainz.cryptoid.info/dash/masternodes.dws>`__ to view and map
  Dash masternodes.
- `BitInfoCharts <https://bitinfocharts.com>`_ offers a `page
  <https://bitinfocharts.com/dash/>`_ of price statistics and
  information and a `blockchain explorer
  <https://bitinfocharts.com/dash/explorer/>`__.
- `CoinCheckup <https://coincheckup.com/coins/dash/charts>`__ offers a
  range of statistics and data on most blockchains, including Dash.
- `Dash.org <https://www.dash.org/>`__ includes a blockchain explorer
  at `explorer.dash.org <https://explorer.dash.org/insight/>`__ and
  `insight.dash.org <https://insight.dash.org/insight/>`__.

Dash Masternode Tool
--------------------

https://github.com/Bertrand256/dash-masternode-tool

Written and maintained by community member Bertrand256, Dash Masternode
Tool (DMT) allows you to start a masternode from all major hardware
wallets such as Trezor, Ledger and KeepKey. It also supports functions
to vote on proposals and withdraw masternode payments without affecting
the collateral transaction.

DashHQ Radar
------------

https://radar.dashhq.org

DashHQ Radar is a free, `open-source
<https://github.com/PastaPastaPasta/dash-nodes>`__ monitor of the Dash
network. It has a page for each masternode, checks whether masternodes
can be reached, and tracks the adoption of Dash Core versions and user
agents. It also breaks the network down by hosting provider and country
and shows the masternodes on a map.

DashCentral
-----------

https://www.dashcentral.org

DashCentral, operated by forum member rango, offers an advanced service
to monitor masternodes and vote on budget proposals through an advanced
web interface.

Dash Masternode Information
---------------------------

http://178.254.23.111/~pub/Dash/Dash_Info.html

This site, operated by forum member and Dash Core developer crowning,
offers a visual representation of many key statistics of the Dash
masternode network, including graphs of the total masternode count over
time, price information and network distribution.
