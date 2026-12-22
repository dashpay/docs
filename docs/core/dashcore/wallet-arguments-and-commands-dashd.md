```{eval-rst}
.. _dashcore-arguments-and-commands-dashd:
.. meta::
  :title: dashd Arguments and Commands
  :description: The following section shows all available options for dashd including debug options that are not normally displayed.
```

# dashd

## Usage

**Start Dash Core Daemon**

```bash
dashd [options]
```

:::{attention}
The following sections show all available options including debug options that are not normally displayed. To see only regular options, run `dashd --help`.
:::

### Options

```text

  -?
       Print this help message and exit

  -alertnotify=<cmd>
       Execute command when an alert is raised (%s in cmd is replaced by
       message)

  -allowignoredconf
       For backwards compatibility, treat an unused dash.conf file in the
       datadir as a warning, not an error.

  -assumevalid=<hex>
       If this block is in the chain assume that it and its ancestors are valid
       and potentially skip their script verification (0 to verify all,
       default:
       000000000000000346a1804da4832b0b69dd9a7f96b14c7cb54585a9ac6ae98f,
       testnet:
       000000116cd3c11d44c88cbc0a26804bd277a5d790f684ec3a8aaa820690318c,
       devnet:
       0000000000000000000000000000000000000000000000000000000000000000)

  -blockcompression=<level>
       zstd compression level for newly written block and undo files, 0 to
       store them uncompressed; builds without zstd support accept 0
       only (default: 0)

  -blockfilterindex=<type>
       Maintain an index of compact filters by block (default: 0, values:
       basic). If <type> is not supplied or if <type> = 1, indexes for
       all known types are enabled. Automatically enabled for
       masternodes with value 'basic'.

  -blocknotify=<cmd>
       Execute command when the best block changes (%s in cmd is replaced by
       block hash)

  -blockreconstructionextratxn=<n>
       Extra transactions to keep in memory for compact block reconstructions
       (default: 100)

  -blocksdir=<dir>
       Specify directory to hold blocks subdirectory for *.dat files (default:
       <datadir>)

  -blocksonly
       Whether to reject transactions from network peers. Disables automatic
       broadcast and rebroadcast of transactions, unless the source peer
       has the 'forcerelay' permission. RPC transactions are not
       affected. (default: 0)

  -chainlocknotify=<cmd>
       Execute command when the best chainlock changes (%s in cmd is replaced
       by chainlocked block hash)

  -coinstatsindex
       Maintain coinstats index used by the gettxoutsetinfo RPC (default: 0)

  -conf=<file>
       Specify path to read-only configuration file. Relative paths will be
       prefixed by datadir location (only useable from command line, not
       configuration file) (default: dash.conf)

  -daemon
       Run in the background as a daemon and accept commands (default: 0)

  -daemonwait
       Wait for initialization to be finished before exiting. This implies
       -daemon (default: 0)

  -datadir=<dir>
       Specify data directory

  -dbbatchsize
       Maximum database write batch size in bytes (default: 16777216)

  -dbcache=<n>
       Maximum database cache size <n> MiB (4 to 16384, default: 300). In
       addition, unused mempool memory is shared for this cache (see
       -maxmempool).

  -debuglogfile=<file>
       Specify location of debug log file (default: debug.log). Relative paths
       will be prefixed by a net-specific datadir location. Pass
       -nodebuglogfile to disable writing the log to a file.

  -includeconf=<file>
       Specify additional configuration file, relative to the -datadir path
       (only useable from configuration file, not command line)

  -loadblock=<file>
       Imports blocks from external file on startup

  -maxmempool=<n>
       Keep the transaction memory pool below <n> megabytes, except for
       transactions with an InstantSend lock, which are always kept
       (default: 500)

  -maxorphantxsize=<n>
       Maximum total size of all orphan transactions in megabytes (default: 10)

  -maxrecsigsage=<n>
       Number of seconds to keep LLMQ recovery sigs (default: 604800)

  -mempoolexpiry=<n>
       Do not keep transactions in the mempool longer than <n> hours (default:
       336)

  -minimumchainwork=<hex>
       Minimum work assumed to exist on a valid chain in hex (default:
       00000000000000000000000000000000000000000000c15981a81af44a6abe1a,
       testnet:
       00000000000000000000000000000000000000000000000003ed573a939487fc,
       devnet:
       0000000000000000000000000000000000000000000000000000000000000000)

  -par=<n>
       Set the number of script verification threads (0 = auto, up to 15, <0 =
       leave that many cores free, default: 0)

  -parbls=<n>
       Set the number of BLS verification threads (0 = auto, up to 33, <0 =
       leave that many cores free, default: 0)

  -persistmempool
       Whether to save the mempool on shutdown and load on restart (default: 1)

  -pid=<file>
       Specify pid file. Relative paths will be prefixed by a net-specific
       datadir location. (default: dashd.pid)

  -prune=<n>
       Reduce storage requirements by enabling pruning (deleting) of old
       blocks. This allows the pruneblockchain RPC to be called to
       delete specific blocks, and enables automatic pruning of old
       blocks if a target size in MiB is provided. This mode is
       incompatible with -txindex, -addressindex and -spentindex.
       Warning: Reverting this setting requires re-downloading the
       entire blockchain. (default: 0 = disable pruning blocks, 1 =
       allow manual pruning via RPC, >945 = automatically prune block
       files to stay under the specified target size in MiB)

  -settings=<file>
       Specify path to dynamic settings data file. Can be disabled with
       -nosettings. File is written at runtime and not meant to be
       edited by users (use dash.conf instead for custom settings).
       Relative paths will be prefixed by datadir location. (default:
       settings.json)

  -shutdownnotify=<cmd>
       Execute command immediately before beginning shutdown. The need for
       shutdown may be urgent, so be careful not to delay it long (if
       the command doesn't require interaction with the server, consider
       having it fork into the background).

  -startupnotify=<cmd>
       Execute command on startup.

  -syncmempool
       Sync mempool from other nodes on start (default: 1)

  -version
       Print version and exit

```

### Connection options

```text

  -addnode=<ip>
       Add a node to connect to and attempt to keep the connection open (see
       the addnode RPC help for more info). This option can be specified
       multiple times to add multiple nodes; connections are limited to
       8 at a time and are counted separately from the -maxconnections
       limit.

  -allowprivatenet
       Allow RFC1918 addresses to be relayed and connected to (default: 0)

  -asmap=<file>
       Specify asn mapping used for bucketing of the peers (default:
       ip_asn.map). Relative paths will be prefixed by the net-specific
       datadir location.

  -bantime=<n>
       Default duration (in seconds) of manually configured bans (default:
       86400)

  -bind=<addr>[:<port>][=onion]
       Bind to given address and always listen on it (default: 0.0.0.0). Use
       [host]:port notation for IPv6. Append =onion to tag any incoming
       connections to that address and port as incoming Tor connections
       (default: 127.0.0.1:9996=onion, testnet: 127.0.0.1:19996=onion,
       devnet: 127.0.0.1:19796=onion, regtest: 127.0.0.1:19896=onion).
       Without an =onion bind, the default onion bind is added unless
       -bind is given and -listenonion is disabled; failing to bind it
       stops startup only with an explicit -listenonion=1, and otherwise
       no onion service is created. While -listenonion is enabled, a
       wildcard =onion bind is an error.

  -cjdnsreachable
       If set, then this host is configured for CJDNS (connecting to fc00::/8
       addresses would lead us to the CJDNS network, see doc/cjdns.md)
       (default: 0)

  -connect=<ip>
       Connect only to the specified node; -noconnect disables automatic
       connections (the rules for this peer are the same as for
       -addnode). This option can be specified multiple times to connect
       to multiple nodes.

  -discover
       Discover own IP addresses (default: 1 when listening and no -externalip
       or -proxy)

  -dns
       Allow DNS lookups for -addnode, -seednode and -connect (default: 1)

  -dnsseed
       Query for peer addresses via DNS lookup, if low on addresses (default: 1
       unless -connect used or -maxconnections=0)

  -externalip=<ip>
       Specify your own public address

  -fixedseeds
       Allow fixed seeds if DNS seeds don't provide peers (default: 1)

  -forcednsseed
       Always query for peer addresses via DNS lookup (default: 0)

  -i2pacceptincoming
       Whether to accept inbound I2P connections (default: 1). Ignored if
       -i2psam is not set. Listening for inbound I2P connections is done
       through the SAM proxy, not by binding to a local address and
       port.

  -i2psam=<ip:port>
       I2P SAM proxy to reach I2P peers and accept I2P connections (default:
       none)

  -listen
       Accept connections from outside (default: 1 if no -proxy, -connect or
       -maxconnections=0)

  -listenonion
       Automatically create Tor onion service if Tor is available and the onion
       bind could be bound (see -bind). If set to 1 explicitly, fail to
       start if the onion bind cannot be bound (default: 1)

  -maxconnections=<n>
       Maintain at most <n> automatic connections to peers (temporary service
       connections excluded) (default: 125). This limit does not apply
       to connections manually added via -addnode or the addnode RPC,
       which have a separate limit of 8.

  -maxreceivebuffer=<n>
       Maximum per-connection receive buffer, <n>*1000 bytes (default: 5000)

  -maxsendbuffer=<n>
       Maximum per-connection memory usage for the send buffer, <n>*1000 bytes
       (default: 1000)

  -maxuploadtarget=<n>
       Tries to keep outbound traffic under the given target per 24h. Limit
       does not apply to peers with 'download' permission or blocks
       created within past week. 0 = no limit (default: 0M). Optional
       suffix units [k|K|m|M|g|G|t|T] (default: M). Lowercase is 1000
       base while uppercase is 1024 base

  -natpmp
       Use PCP or NAT-PMP to map the listening port (default: 0)

  -networkactive
       Enable all P2P network activity (default: 1). Can be changed by the
       setnetworkactive RPC command

  -onion=<ip:port|path>
       Use separate SOCKS5 proxy to reach peers via Tor onion services, set
       -noonion to disable (default: -proxy). May be a local file path
       prefixed with 'unix:'.

  -onlynet=<net>
       Make automatic outbound connections only to network <net> (ipv4, ipv6,
       onion, i2p, cjdns). Inbound and manual connections are not
       affected by this option. It can be specified multiple times to
       allow multiple networks.

  -peerblockfilters
       Serve compact block filters to peers per BIP 157 (default: 0,
       automatically enabled for masternodes)

  -peerbloomfilters
       Support filtering of blocks and transaction with bloom filters (default:
       1)

  -peertimeout=<n>
       Specify a p2p connection timeout delay in seconds. After connecting to a
       peer, wait this amount of time before considering disconnection
       based on inactivity (minimum: 1, default: 60)

  -port=<port>
       Listen for connections on <port> (default: 9999, testnet: 19999, devnet:
       19799, regtest: 19899). Not relevant for I2P (see doc/i2p.md).

  -proxy=<ip:port|path>
       Connect through SOCKS5 proxy, set -noproxy to disable (default:
       disabled). May be a local file path prefixed with 'unix:' if the
       proxy supports it.

  -proxyrandomize
       Randomize credentials for every proxy connection. This enables Tor
       stream isolation (default: 1)

  -seednode=<ip>
       Connect to a node to retrieve peer addresses, and disconnect. This
       option can be specified multiple times to connect to multiple
       nodes. During startup, seednodes will be tried before dnsseeds.

  -socketevents=<mode>
       Socket events mode, which must be one of 'select', 'poll', 'epoll' or
       'kqueue', depending on your system (default: Linux - 'epoll',
       FreeBSD/Apple - 'kqueue', Windows - 'select')

  -timeout=<n>
       Specify socket connection timeout in milliseconds. If an initial attempt
       to connect is unsuccessful after this amount of time, drop it
       (minimum: 1, default: 5000)

  -torcontrol=<ip>:<port>
       Tor control host and port to use if onion listening enabled (default:
       127.0.0.1:9051). If no port is specified, the default port of
       9051 will be used.

  -torpassword=<pass>
       Tor control port password (default: empty)

  -txreconciliation
       Enable transaction reconciliations per BIP 330 (default: 0)

  -v2transport
       Support v2 transport (default: 1)

  -whitebind=<[permissions@]addr>
       Bind to the given address and add permission flags to the peers
       connecting to it. Use [host]:port notation for IPv6. Allowed
       permissions: bloomfilter (allow requesting BIP37 filtered blocks
       and transactions), noban (do not ban for misbehavior; implies
       download), forcerelay (relay transactions that are already in the
       mempool; implies relay), relay (relay even in -blocksonly mode),
       mempool (allow requesting BIP35 mempool contents), download
       (allow getheaders during IBD, no disconnect after maxuploadtarget
       limit), addr (responses to GETADDR avoid hitting the cache and
       contain random records with the most up-to-date info). Specify
       multiple permissions separated by commas (default:
       download,noban,mempool,relay). Can be specified multiple times.

  -whitelist=<[permissions@]IP address or network>
       Add permission flags to the peers using the given IP address (e.g.
       1.2.3.4) or CIDR-notated network (e.g. 1.2.3.0/24). Uses the same
       permissions as -whitebind. Additional flags "in" and "out"
       control whether permissions apply to incoming connections and/or
       manual (default: incoming only). Can be specified multiple times.

```

### Indexing options

```text

  -addressindex
       Maintain a full address index, used to query for the balance, txids and
       unspent outputs for addresses (default: 0)

  -reindex
       If enabled, wipe chain state and block index, and rebuild them from
       blk*.dat files on disk. Also wipe and rebuild other optional
       indexes that are active. If an assumeutxo snapshot was loaded,
       its chainstate will be wiped as well. The snapshot can then be
       reloaded via RPC.

  -reindex-chainstate
       If enabled, wipe chain state, and rebuild it from blk*.dat files on
       disk. If an assumeutxo snapshot was loaded, its chainstate will
       be wiped as well. The snapshot can then be reloaded via RPC.

  -spentindex
       Maintain a full spent index, used to query the spending txid and input
       index for an outpoint (default: 0)

  -timestampindex
       Maintain a timestamp index for block hashes, used to query blocks hashes
       by a range of timestamps (default: 0)

  -txindex
       Maintain a full transaction index, used by the getrawtransaction rpc
       call (default: 1)

```

### Masternode options

```text

  -deprecated-platform-user=<user>
       Set the username for the "platform user", a restricted user intended to
       be used by Dash Platform, to the specified username.

  -llmq-data-recovery=<n>
       Enable automated quorum data recovery (default: 1)

  -llmq-qvvec-sync=<quorum_name>:<mode>
       Defines from which LLMQ type the masternode should sync quorum
       verification vectors. Can be used multiple times with different
       LLMQ types. <mode>: 0 (sync always from all quorums of the type
       defined by <quorum_name>), 1 (sync from all quorums of the type
       defined by <quorum_name> if a member of any of the quorums)

  -masternodeblsprivkey=<hex>
       Set the masternode BLS private key and enable the client to act as a
       masternode

```

### Statsd options

```text

  -statsbatchsize=<bytes>
       Specify the size of each batch of stats messages (default: 1024)

  -statsduration=<ms>
       Specify the number of milliseconds between stats messages (default:
       1000)

  -statshost=<ip>
       Specify statsd host (default: )

  -statsperiod=<seconds>
       Specify the number of seconds between periodic measurements (default:
       60)

  -statsprefix=<string>
       Specify an optional string prepended to every stats key (default: )

  -statssuffix=<string>
       Specify an optional string appended to every stats key (default: )

```

### Wallet options

```text

  -avoidpartialspends
       Group outputs by address, selecting many (possibly all) or none, instead
       of selecting on a per-output basis. Privacy is improved as
       addresses are mostly swept with fewer transactions and outputs
       are aggregated in clean change addresses. It may result in higher
       fees due to less optimal coin selection caused by this added
       limitation and possibly a larger-than-necessary number of inputs
       being used. Always enabled for wallets with "avoid_reuse"
       enabled, otherwise default: 0.

  -consolidatefeerate=<amt>
       The maximum feerate (in DASH/kvB) at which transaction building may use
       more inputs than strictly necessary so that the wallet's UTXO
       pool can be reduced (default: 0.00001).

  -createwalletbackups=<n>
       Number of most recent automatic wallet backups to keep, 0 to disable
       (default: 10, max: 20). Older backups are additionally kept at
       exponentially spaced intervals, see doc/managing-wallets.md.

  -disablewallet
       Do not load the wallet and disable wallet RPC calls

  -dustprotectionthreshold=<n>
       Automatically lock UTXOs from incoming external transactions at or below
       <n> duffs to protect against dust attacks. Locked UTXOs persist
       across restarts and are not automatically unlocked when threshold
       changes; use lockunspent RPC to unlock manually (0 = disabled,
       default: 0, max: 1000000)

  -instantsendnotify=<cmd>
       Execute command when a wallet InstantSend transaction is successfully
       locked. %s in cmd is replaced by TxID and %w is replaced by
       wallet name. %w is not currently implemented on Windows. On
       systems where %w is supported, it should NOT be quoted because
       this would break shell escaping used to invoke the command.

  -keypool=<n>
       Set key pool size to <n> (default: 1000). Warning: Smaller sizes may
       increase the risk of losing funds when restoring from an old
       backup, if none of the addresses in the original keypool have
       been used.

  -maxapsfee=<n>
       Spend up to this amount in additional (absolute) fees (in DASH) if it
       allows the use of partial spend avoidance (default: 0.00)

  -maxwalletbackups=<n>
       Maximum total number of automatic wallet backups to keep, 0 to disable
       (default: 30)

  -signer=<cmd>
       External signing tool, see doc/external-signer.md

  -spendzeroconfchange
       Spend unconfirmed change when sending transactions (default: 1)

  -wallet=<path>
       Specify wallet path to load at startup. Can be used multiple times to
       load multiple wallets. Path is to a directory containing wallet
       data and log files. If the path is not absolute, it is
       interpreted relative to <walletdir>. This only loads existing
       wallets and does not create new ones. For backwards compatibility
       this also accepts names of existing top-level data files in
       <walletdir>.

  -walletbackupsdir=<dir>
       Specify full path to directory for automatic wallet backups (must exist)

  -walletbroadcast
       Make the wallet broadcast transactions (default: 1)

  -walletdir=<dir>
       Specify directory to hold wallets (default: <datadir>/wallets if it
       exists, otherwise <datadir>)

  -walletnotify=<cmd>
       Execute command when a wallet transaction changes. %s in cmd is replaced
       by TxID, %w is replaced by wallet name, %b is replaced by the
       hash of the block including the transaction (set to 'unconfirmed'
       if the transaction is not included) and %h is replaced by the
       block height (-1 if not included). %w is not currently
       implemented on windows. On systems where %w is supported, it
       should NOT be quoted because this would break shell escaping used
       to invoke the command.

```

### Wallet fee options

```text

  -discardfee=<amt>
       The fee rate (in DASH/kB) that indicates your tolerance for discarding
       change by adding it to the fee (default: 0.0001). Note: An output
       is discarded if it is dust at this rate, but we will always
       discard up to the dust relay fee and a discard fee above that is
       limited by the fee estimate for the longest target

  -fallbackfee=<amt>
       A fee rate (in DASH/kB) that will be used when fee estimation has
       insufficient data. 0 to entirely disable the fallbackfee feature.
       (default: 0.00001)

  -mintxfee=<amt>
       Fee rates (in DASH/kB) smaller than this are considered zero fee for
       transaction creation (default: 0.00001)

  -paytxfee=<amt>
       Fee rate (in DASH/kB) to add to transactions you send (default: 0.00)

  -txconfirmtarget=<n>
       If paytxfee is not set, include enough fee so transactions begin
       confirmation on average within n blocks (default: 6)

```

### HD wallet options

```text

  -allow-deprecated-long-mnemonics
       Allow creating an HD wallet with a mnemonic passphrase of 249 to 256
       bytes. Seed derivation ignores the bytes past the 248th, so use
       this only to recover a wallet created with such a passphrase by
       Dash Core 19.2.0 or later. It can't recover one created by an
       earlier version (default: 0)

  -hdseed=<hex>
       User defined seed for HD wallet (should be in hex). Only has effect
       during wallet creation/first start (default: randomly generated)

  -mnemonic=<text>
       User defined mnemonic for HD wallet (bip39). Only has effect during
       wallet creation/first start (default: randomly generated)

  -mnemonicbits=<n>
       User defined mnemonic security for HD wallet in bits (BIP39). Only has
       effect during wallet creation/first start (allowed values: 128,
       160, 192, 224, 256; default: 128)

  -mnemonicpassphrase=<text>
       User defined mnemonic passphrase for HD wallet (BIP39). Only has effect
       during wallet creation/first start (default: empty string)

  -usehd
       Use hierarchical deterministic key generation (HD) after BIP39/BIP44.
       Only has effect during wallet creation/first start (default: 1)

```

### CoinJoin options

```text

  -coinjoinamount=<n>
       Target CoinJoin balance (2-21000000, default: 1000)

  -coinjoinautostart
       Start CoinJoin automatically (0-1, default: 0)

  -coinjoindenomsgoal=<n>
       Try to create at least N inputs of each denominated amount (10-100000,
       default: 50)

  -coinjoindenomshardcap=<n>
       Create up to N inputs of each denominated amount (10-100000, default:
       300)

  -coinjoinmultisession
       Enable multiple CoinJoin mixing sessions per block, experimental (0-1,
       default: 0)

  -coinjoinrounds=<n>
       Use N separate masternodes for each denominated input to mix funds
       (2-16, default: 4)

  -coinjoinsessions=<n>
       Use N separate masternodes in parallel to mix funds (1-10, default: 4)

  -enablecoinjoin
       Enable use of CoinJoin for funds stored in this wallet (0-1, default: 0)

```

### Wallet debugging/testing options

```text

  -dblogsize=<n>
       Flush wallet database activity from memory to disk log every <n>
       megabytes (default: 100)

  -flushwallet
       Run a thread to flush wallet periodically (default: 1)

  -privdb
       Sets the DB_PRIVATE flag in the wallet db environment (default: 1)

  -unsafesqlitesync
       Set SQLite synchronous=OFF to disable waiting for the database to sync
       to disk. This is unsafe and can cause data loss and corruption.
       This option is only used by tests to improve their performance
       (default: false)

  -walletcrosschain
       Allow reusing wallet files across chains (default: 0)

  -walletrejectlongchains
       Wallet will not create transactions that violate mempool chain limits
       (default: 1)

```

### ZeroMQ notification options

```text

  -zmqpubhashblock=<address>
       Enable publish hash block in <address>

  -zmqpubhashblockhwm=<n>
       Set publish hash block outbound message high water mark (default: 1000)

  -zmqpubhashchainlock=<address>
       Enable publish hash block (locked via ChainLocks) in <address>

  -zmqpubhashchainlockhwm=<n>
       Set publish hash chain lock outbound message high water mark (default:
       1000)

  -zmqpubhashgovernanceobject=<address>
       Enable publish hash of governance objects (like proposals) in <address>

  -zmqpubhashgovernanceobjecthwm=<n>
       Set publish hash governance object outbound message high water mark
       (default: 1000)

  -zmqpubhashgovernancevote=<address>
       Enable publish hash of governance votes in <address>

  -zmqpubhashgovernancevotehwm=<n>
       Set publish hash governance vote outbound message high water mark
       (default: 1000)

  -zmqpubhashinstantsenddoublespend=<address>
       Enable publish transaction hashes of attempted InstantSend double spend
       in <address>

  -zmqpubhashinstantsenddoublespendhwm=<n>
       Set publish hash InstantSend double spend outbound message high water
       mark (default: 1000)

  -zmqpubhashrecoveredsig=<address>
       Enable publish message hash of recovered signatures (recovered by LLMQs)
       in <address>

  -zmqpubhashrecoveredsighwm=<n>
       Set publish hash recovered signature outbound message high water mark
       (default: 1000)

  -zmqpubhashtx=<address>
       Enable publish hash transaction in <address>

  -zmqpubhashtxhwm=<n>
       Set publish hash transaction outbound message high water mark (default:
       1000)

  -zmqpubhashtxlock=<address>
       Enable publish hash transaction (locked via InstantSend) in <address>

  -zmqpubhashtxlockhwm=<n>
       Set publish hash transaction lock outbound message high water mark
       (default: 1000)

  -zmqpubrawblock=<address>
       Enable publish raw block in <address>

  -zmqpubrawblockhwm=<n>
       Set publish raw block outbound message high water mark (default: 1000)

  -zmqpubrawchainlock=<address>
       Enable publish raw block (locked via ChainLocks) in <address>

  -zmqpubrawchainlockhwm=<n>
       Set publish raw chain lock outbound message high water mark (default:
       1000)

  -zmqpubrawchainlocksig=<address>
       Enable publish raw block (locked via ChainLocks) and CLSIG message in
       <address>

  -zmqpubrawchainlocksighwm=<n>
       Set publish raw chain lock signature outbound message high water mark
       (default: 1000)

  -zmqpubrawgovernanceobject=<address>
       Enable publish raw governance votes in <address>

  -zmqpubrawgovernanceobjecthwm=<n>
       Set publish raw governance object outbound message high water mark
       (default: 1000)

  -zmqpubrawgovernancevote=<address>
       Enable publish raw governance objects (like proposals) in <address>

  -zmqpubrawgovernancevotehwm=<n>
       Set publish raw governance vote outbound message high water mark
       (default: 1000)

  -zmqpubrawinstantsenddoublespend=<address>
       Enable publish raw transactions of attempted InstantSend double spend in
       <address>

  -zmqpubrawinstantsenddoublespendhwm=<n>
       Set publish raw InstantSend double spend outbound message high water
       mark (default: 1000)

  -zmqpubrawrecoveredsig=<address>
       Enable publish raw recovered signatures (recovered by LLMQs) in
       <address>

  -zmqpubrawrecoveredsighwm=<n>
       Set publish raw recovered signature outbound message high water mark
       (default: 1000)

  -zmqpubrawtx=<address>
       Enable publish raw transaction in <address>

  -zmqpubrawtxhwm=<n>
       Set publish raw transaction outbound message high water mark (default:
       1000)

  -zmqpubrawtxlock=<address>
       Enable publish raw transaction (locked via InstantSend) in <address>

  -zmqpubrawtxlockhwm=<n>
       Set publish raw transaction lock outbound message high water mark
       (default: 1000)

  -zmqpubrawtxlocksig=<address>
       Enable publish raw transaction (locked via InstantSend) and ISLOCK in
       <address>

  -zmqpubrawtxlocksighwm=<n>
       Set publish raw transaction lock signature outbound message high water
       mark (default: 1000)

  -zmqpubsequence=<address>
       Enable publish hash block and tx sequence in <address>

  -zmqpubsequencehwm=<n>
       Set publish hash sequence message high water mark (default: 1000)

```

### Debugging/Testing options

```text

  -acceptstalefeeestimates
       Read fee estimates even if they are stale (regtest only; default: 0) fee
       estimates are considered stale if they are 60 hours old

  -capturemessages
       Capture all P2P messages to disk

  -checkaddrman=<n>
       Run addrman consistency checks every <n> operations. Use 0 to disable.
       (default: 0)

  -checkblockindex
       Do a consistency check for the block tree, chainstate, and other
       validation data structures every <n> operations. Use 0 to
       disable. (default: 0, regtest: 1)

  -checkblocks=<n>
       How many blocks to check at startup (default: 6, 0 = all)

  -checklevel=<n>
       How thorough the block verification of -checkblocks is: level 0 reads
       the blocks from disk, level 1 verifies block validity, level 2
       verifies undo data, level 3 checks disconnection of tip blocks,
       level 4 tries to reconnect the blocks, each level includes the
       checks of the previous levels (0-4, default: 3)

  -checkmempool=<n>
       Run mempool consistency checks every <n> transactions. Use 0 to disable.
       (default: 0, regtest: 1)

  -checkpoints
       Enable rejection of any forks from the known historical chain until
       block 2563000 (default: 1)

  -debug=<category>
       Output debug and trace logging (default: -nodebug, supplying <category>
       is optional). If <category> is not supplied or if <category> is 1
       or "all", output all debug logging. If <category> is 0 or "none",
       any other categories are ignored. Other valid values for
       <category> are: addrman, bench, blockstorage, chainlocks,
       cmpctblock, coindb, coinjoin, creditpool, ehf, estimatefee,
       gobject, http, i2p, instantsend, ipc, leveldb, libevent, llmq,
       llmq-dkg, llmq-sigs, mempool, mempoolrej, mnpayments, mnsync,
       net, netconn, privatebroadcast, proxy, prune, qt, rand, reindex,
       rpc, scan, selectcoins, spork, tor, txpackages, txreconciliation,
       validation, walletdb, zmq. This option can be specified multiple
       times to output multiple categories.

  -debugexclude=<category>
       Exclude debug and trace logging for a category. Can be used in
       conjunction with -debug=1 to output debug and trace logging for
       all categories except the specified category. This option can be
       specified multiple times to exclude multiple categories. This
       takes priority over "-debug"

  -deprecatedrpc=<method>
       Allows deprecated RPC method(s) to be used

  -disablegovernance
       Disable governance validation (0-1, default: 0)

  -fastprune
       Use smaller block files and lower minimum prune height for testing
       purposes

  -forceevodbrepair
       Force evodb masternode list diff verification and repair on startup,
       even if already repaired (default: 0)

  -help-debug
       Print help message with debugging options and exit

  -instantsendfeestart=<n>
       Usage in bytes of InstantSend-locked transactions in the mempool from
       which a masternode doubles the feerate it asks to lock a
       transaction (regtest only; default: 24000000)

  -instantsendfeestep=<n>
       Further usage in bytes of InstantSend-locked transactions after which
       that feerate doubles again (regtest only; default: 24000000)

  -limitancestorcount=<n>
       Do not accept transactions if number of in-mempool ancestors is <n> or
       more (default: 25)

  -limitancestorsize=<n>
       Do not accept transactions whose size with all in-mempool ancestors
       exceeds <n> kilobytes (default: 101)

  -limitdescendantcount=<n>
       Do not accept transactions if any ancestor would have <n> or more
       in-mempool descendants (default: 25)

  -limitdescendantsize=<n>
       Do not accept transactions if any ancestor would have more than <n>
       kilobytes of in-mempool descendants (default: 101).

  -logips
       Include IP addresses in debug output (default: 0)

  -loglevel=<level>|<category>:<level>
       Set the global or per-category severity level for logging categories
       enabled with the -debug configuration option or the logging RPC.
       Possible values are info, debug, trace (default=debug). The
       following levels are always logged: error, warning, info. If
       <category>:<level> is supplied, the setting will override the
       global one and may be specified multiple times to set multiple
       category-specific levels. <category> can be: addrman, bench,
       blockstorage, chainlocks, cmpctblock, coindb, coinjoin,
       creditpool, ehf, estimatefee, gobject, http, i2p, instantsend,
       ipc, leveldb, libevent, llmq, llmq-dkg, llmq-sigs, mempool,
       mempoolrej, mnpayments, mnsync, net, netconn, privatebroadcast,
       proxy, prune, qt, rand, reindex, rpc, scan, selectcoins, spork,
       tor, txpackages, txreconciliation, validation, walletdb, zmq.

  -loglevelalways
       Always prepend a category and level (default: 0)

  -logsourcelocations
       Prepend debug output with name of the originating source location
       (source file, line number and function name) (default: 0)

  -logthreadnames
       Prepend debug output with name of the originating thread (only available
       on platforms supporting thread_local) (default: 0)

  -logtimemicros
       Add microsecond precision to debug timestamps (default: 0)

  -logtimestamps
       Prepend debug output with timestamp (default: 1)

  -maxsigcachesize=<n>
       Limit sum of signature cache and script execution cache sizes to <n> MiB
       (default: 32)

  -maxtipage=<n>
       Maximum tip age in seconds to consider node in initial block download
       (default: 21600)

  -maxtxfee=<amt>
       Maximum total fees (in DASH) to use in a single wallet transaction;
       setting this too low may abort large transactions (default: 0.10)

  -mocktime=<n>
       Replace actual time with UNIX epoch time (default: 0)

  -printpriority
       Log transaction fee per kB when mining blocks (default: 0)

  -printtoconsole
       Send trace/debug info to console (default: 1 when no -daemon. To disable
       logging to file, set -nodebuglogfile)

  -pushversion
       Protocol version to report to other nodes

  -shrinkdebugfile
       Shrink debug.log file on client startup (default: 1 when no -debug)

  -sporkaddr=<dashaddress>
       Override spork address. Only useful for regtest and devnet. Using this
       on testnet will ban you. Sporks are not used on mainnet.

  -sporkkey=<privatekey>
       Set the private key to be used for signing spork messages.

  -stopafterblockimport
       Stop running after importing blocks from disk (default: 0)

  -stopatheight
       Stop running after reaching the given height in the main chain (default:
       0)

  -tinyblk
       Use smaller block files for testing purposes

  -uacomment=<cmt>
       Append comment to the user agent string

  -watchquorums=<n>
       Watch and validate quorum communication (default: 0)

```

### Chain selection options

```text

  -assumeutxodata=<height>:<hash_serialized>:<evo_hash>:<nchaintx>:<blockhash>
       Add an exact AssumeUTXO snapshot authorization (regtest-only)

  -budgetparams=<masternode>:<budget>:<superblock>
       Override masternode, budget and superblock start heights (regtest-only)

  -chain=<chain>
       Use the chain <chain> (default: main). Allowed values: main, test,
       devnet, regtest

  -devnet=<name>
       Use devnet chain with provided name

  -dip3params=<activation>:<enforcement>
       Override DIP3 activation and enforcement heights (regtest-only)

  -highsubsidyblocks=<n>
       The number of blocks with a higher than normal subsidy to mine at the
       start of a chain. Block after that height will have fixed subsidy
       base. (default: 0, devnet-only)

  -highsubsidyfactor=<n>
       The factor to multiply the normal block subsidy by while in the
       highsubsidyblocks window of a chain (default: 1, devnet-only)

  -llmqchainlocks=<quorum name>
       Override the default LLMQ type used for ChainLocks. Allows using
       ChainLocks with smaller LLMQs. (default: llmq_devnet,
       devnet-only)

  -llmqdevnetparams=<size>:<threshold>
       Override the default LLMQ size for the LLMQ_DEVNET quorum (devnet-only)

  -llmqinstantsenddip0024=<quorum name>
       Override the default LLMQ type used for InstantSendDIP0024. (default:
       llmq_devnet_dip0024, devnet-only)

  -llmqmnhf=<quorum name>
       Override the default LLMQ type used for EHF. (default: llmq_devnet,
       devnet-only)

  -llmqplatform=<quorum name>
       Override the default LLMQ type used for Platform. (default:
       llmq_devnet_platform, devnet-only)

  -llmqtestdip0024params=<size>:<threshold>
       Override the default LLMQ size for the LLMQ_TEST_DIP0024 quorum and set
       its minSize to <threshold> (default: size 4, threshold 3, minSize
       4, regtest-only; size must be a positive multiple of 4 and
       threshold between 2 and size)

  -llmqtestinstantsenddip0024=<quorum name>
       Override the default LLMQ type used for InstantSendDIP0024. Used mainly
       to test Platform. (default: llmq_test_dip0024, regtest-only)

  -llmqtestinstantsendparams=<size>:<threshold>
       Override the default LLMQ size for the LLMQ_TEST_INSTANTSEND quorums
       (default: 3:2, regtest-only)

  -llmqtestparams=<size>:<threshold>
       Override the default LLMQ size for the LLMQ_TEST quorum (default: 3:2,
       regtest-only)

  -llmqtestplatformparams=<size>:<threshold>
       Override the default LLMQ size for the LLMQ_TEST_PLATFORM quorum
       (default: 3:2, regtest-only)

  -minimumdifficultyblocks=<n>
       The number of blocks that can be mined with the minimum difficulty at
       the start of a chain (default: 0, devnet-only)

  -powtargetspacing=<n>
       Override the default PowTargetSpacing value in seconds (default: 2.5
       minutes, devnet-only)

  -regtest
       Enter regression test mode, which uses a special chain in which blocks
       can be solved instantly. This is intended for regression testing
       tools and app development. Equivalent to -chain=regtest

  -testactivationheight=name@height.
       Set the activation height of 'name' (bip147, bip34, dersig, cltv, csv,
       brr, dip0001, dip0008, dip0024, v19, v20, mn_rr, ipv4_optional,
       v24). (regtest-only)

  -testnet
       Use the test chain. Equivalent to -chain=test

  -vbparams=<deployment>:<start>:<end>(:min_activation_height(:<window>:<threshold/thresholdstart>(:<thresholdmin>:<falloffcoeff>:<mnactivation>)))
       Use given start/end times and min_activation_height for specified
       version bits deployment (regtest-only). Specifying window,
       threshold/thresholdstart, thresholdmin, falloffcoeff and
       mnactivation is optional.

```

### Node relay options

```text

  -acceptnonstdtxn
       Relay and mine "non-standard" transactions (test networks only; default:
       0)

  -agedcoinrelayfee=<amt>
       Lowest fee rate (in DASH/kB) the coin age of a transaction's inputs can
       discount -minrelaytxfee to. Fees smaller than this are never
       relayed (default: 0.00001)

  -bytespersigop
       Equivalent bytes per sigop in transactions for relay and mining
       (default: 20)

  -datacarrier
       Relay and mine data carrier transactions (default: 1)

  -datacarriersize
       Relay and mine transactions whose data-carrying raw scriptPubKey is of
       this size or less (default: 83)

  -dustrelayfee=<amt>
       Fee rate (in DASH/kB) used to define dust, the value of an output such
       that it will cost more than its value in fees at this fee rate to
       spend it. (default: 0.00003)

  -incrementalrelayfee=<amt>
       Fee rate (in DASH/kB) used to define cost of relay, used for mempool
       limiting. (default: 0.00001)

  -minrelaytxfee=<amt>
       Fees (in DASH/kB) smaller than this are considered zero fee for
       transaction creation, and for relaying before the discount a
       transaction's inputs earn from coin age (default: 0.00001, and
       0.001 once masternodes have signalled it on chain, see
       doc/policy/relay-fee.md)

  -permitbaremultisig
       Relay transactions creating non-P2SH multisig outputs (default: 0)

  -whitelistforcerelay
       Add 'forcerelay' permission to whitelisted peers with default
       permissions. This will relay transactions even if the
       transactions were already in the mempool. (default: 0)

  -whitelistrelay
       Add 'relay' permission to whitelisted peers with default permissions.
       This will accept relayed transactions even when not relaying
       transactions (default: 1)

```

### Block creation options

```text

  -blockmaxsize=<n>
       Set maximum block size in bytes (default: 2000000)

  -blockmintxfee=<amt>
       Set lowest fee rate (in DASH/kB) for transactions to be included in
       block creation. (default: 0.00001)

  -blockversion=<n>
       Override block version to test forking scenarios

```

### RPC server options

```text

  -rest
       Accept public REST requests (default: 0)

  -rpcallowip=<ip>
       Allow JSON-RPC connections from specified source. Valid values for <ip>
       are a single IP (e.g. 1.2.3.4), a network/netmask (e.g.
       1.2.3.4/255.255.255.0), a network/CIDR (e.g. 1.2.3.4/24), all
       ipv4 (0.0.0.0/0), or all ipv6 (::/0). This option can be
       specified multiple times

  -rpcauth=<userpw>
       Username and HMAC-SHA-256 hashed password for JSON-RPC connections. The
       field <userpw> comes in the format: <USERNAME>:<SALT>$<HASH>. A
       canonical python script is included in share/rpcuser. The client
       then connects normally using the
       rpcuser=<USERNAME>/rpcpassword=<PASSWORD> pair of arguments. This
       option can be specified multiple times

  -rpcbind=<addr>[:port]
       Bind to given address to listen for JSON-RPC connections. Do not expose
       the RPC server to untrusted networks such as the public internet!
       This option is ignored unless -rpcallowip is also passed. Port is
       optional and overrides -rpcport. Use [host]:port notation for
       IPv6. This option can be specified multiple times (default:
       127.0.0.1 and ::1 i.e., localhost, or if -rpcallowip has been
       specified, 0.0.0.0 and :: i.e., all addresses)

  -rpccookiefile=<loc>
       Location of the auth cookie. Relative paths will be prefixed by a
       net-specific datadir location. (default: data dir)

  -rpccookieperms=<readable-by>
       Set permissions on the RPC auth cookie file so that it is readable by
       [owner|group|all] (default: owner [via umask 0077])

  -rpcdoccheck
       Throw a non-fatal error at runtime if the documentation for an RPC is
       incorrect (default: 0)

  -rpcexternaluser=<users>
       List of comma-separated usernames for JSON-RPC external connections

  -rpcexternalworkqueue=<n>
       Set the depth of the work queue to service external RPC calls (default:
       16)

  -rpcpassword=<pw>
       Password for JSON-RPC connections

  -rpcport=<port>
       Listen for JSON-RPC connections on <port> (default: 9998, testnet:
       19998, devnet: 19798, regtest: 19898)

  -rpcservertimeout=<n>
       Timeout during HTTP requests (default: 30)

  -rpcthreads=<n>
       Set the number of threads to service RPC calls (default: 4)

  -rpcuser=<user>
       Username for JSON-RPC connections

  -rpcwhitelist=<whitelist>
       Set a whitelist to filter incoming RPC calls for a specific user. The
       field <whitelist> comes in the format: <USERNAME>:<rpc 1>,<rpc
       2>,...,<rpc n>. If multiple whitelists are set for a given user,
       they are set-intersected. See -rpcwhitelistdefault documentation
       for information on default whitelist behavior.

  -rpcwhitelistdefault
       Sets default behavior for rpc whitelisting. Unless rpcwhitelistdefault
       is set to 0, if any -rpcwhitelist is set, the rpc server acts as
       if all rpc users are subject to empty-unless-otherwise-specified
       whitelists. If rpcwhitelistdefault is set to 1 and no
       -rpcwhitelist is set, rpc server acts as if all rpc users are
       subject to empty whitelists.

  -rpcworkqueue=<n>
       Set the depth of the work queue to service RPC calls (default: 16)

  -server
       Accept command line and JSON-RPC commands
```
## Network Dependent Options

The following options can only be used for specific network types. These options are provided to support development (devnet) and regression test (regtest) networks.

### Devnet Options

```text
  -highsubsidyblocks=<n>
       The number of blocks with a higher than normal subsidy to mine at the
       start of a chain. Block after that height will have fixed subsidy
       base. (default: 0, devnet-only)

  -highsubsidyfactor=<n>
       The factor to multiply the normal block subsidy by while in the
       highsubsidyblocks window of a chain (default: 1, devnet-only)

  -llmqchainlocks=<quorum name>
       Override the default LLMQ type used for ChainLocks. Allows using
       ChainLocks with smaller LLMQs. (default: llmq_devnet,
       devnet-only)

  -llmqdevnetparams=<size>:<threshold>
       Override the default LLMQ size for the LLMQ_DEVNET quorum (devnet-only)

  -llmqinstantsenddip0024=<quorum name>
       Override the default LLMQ type used for InstantSendDIP0024. (default:
       llmq_devnet_dip0024, devnet-only)

  -llmqmnhf=<quorum name>
       Override the default LLMQ type used for EHF. (default: llmq_devnet,
       devnet-only)

  -llmqplatform=<quorum name>
       Override the default LLMQ type used for Platform. (default:
       llmq_devnet_platform, devnet-only)

  -minimumdifficultyblocks=<n>
       The number of blocks that can be mined with the minimum difficulty at
       the start of a chain (default: 0, devnet-only)

  -powtargetspacing=<n>
       Override the default PowTargetSpacing value in seconds (default: 2.5
       minutes, devnet-only)
```

The quorum names used in these options are:

| LLMQ Type | LLMQ Name             |
| :-------: | --------------------- |
|     1     | llmq_50_60            |
|     2     | llmq_400_60           |
|     3     | llmq_400_85           |
|     4     | llmq_100_67           |
|     5     | llmq_60_75            |
|     6     | llmq_25_67            |
|    100    | llmq_test             |
|    101    | llmq_devnet           |
|    102    | llmq_test_v17         |
|    103    | llmq_test_dip0024     |
|    104    | llmq_test_instantsend |
|    105    | llmq_devnet_dip0024   |
|    106    | llmq_test_platform    |
|    107    | llmq_devnet_platform  |

Refer to [this table in DIP-6 - LLMQs](https://github.com/dashpay/dips/blob/master/dip-0006/llmq-types.md) for details on each quorum type.

### Regtest Options

```text
  -assumeutxodata=<height>:<hash_serialized>:<evo_hash>:<nchaintx>:<blockhash>
       Add an exact AssumeUTXO snapshot authorization (regtest-only)

  -budgetparams=<masternode>:<budget>:<superblock>
       Override masternode, budget and superblock start heights (regtest-only)

  -dip3params=<activation>:<enforcement>
       Override DIP3 activation and enforcement heights (regtest-only)

  -instantsendfeestart=<n>
       Usage in bytes of InstantSend-locked transactions in the mempool from
       which a masternode doubles the feerate it asks to lock a
       transaction (regtest only; default: 24000000)

  -instantsendfeestep=<n>
       Further usage in bytes of InstantSend-locked transactions after which
       that feerate doubles again (regtest only; default: 24000000)

  -llmqtestdip0024params=<size>:<threshold>
       Override the default LLMQ size for the LLMQ_TEST_DIP0024 quorum and set
       its minSize to <threshold> (default: size 4, threshold 3, minSize
       4, regtest-only; size must be a positive multiple of 4 and
       threshold between 2 and size)

  -llmqtestinstantsenddip0024=<quorum name>
       Override the default LLMQ type used for InstantSendDIP0024. Used mainly
       to test Platform. (default: llmq_test_dip0024, regtest-only)

  -llmqtestinstantsendparams=<size>:<threshold>
       Override the default LLMQ size for the LLMQ_TEST_INSTANTSEND quorums
       (default: 3:2, regtest-only)

  -llmqtestparams=<size>:<threshold>
       Override the default LLMQ size for the LLMQ_TEST quorum (default: 3:2,
       regtest-only)

  -llmqtestplatformparams=<size>:<threshold>
       Override the default LLMQ size for the LLMQ_TEST_PLATFORM quorum
       (default: 3:2, regtest-only)

  -testactivationheight=name@height.
       Set the activation height of 'name' (bip147, bip34, dersig, cltv, csv,
       brr, dip0001, dip0008, dip0024, v19, v20, mn_rr, ipv4_optional,
       v24). (regtest-only)

  -vbparams=<deployment>:<start>:<end>(:min_activation_height(:<window>:<threshold/thresholdstart>(:<thresholdmin>:<falloffcoeff>:<mnactivation>)))
       Use given start/end times and min_activation_height for specified
       version bits deployment (regtest-only). Specifying window,
       threshold/thresholdstart, thresholdmin, falloffcoeff and
       mnactivation is optional.
```
