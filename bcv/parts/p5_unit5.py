# ===================================================================================== CH 22: HYPERLEDGER FABRIC ARCHITECTURE
p = chapter(22, 'Unit five: permissioned blockchains. Chapter twenty-two. Hyperledger Fabric architecture.')

p = page('Hyperledger & Fabric: Overview', 22)
beat(p, '''Hyperledger is an open-source umbrella of enterprise blockchain projects, started by the Linux Foundation in December 2015. Since September 2024, it's part of L F Decentralized Trust. Its best-known projects: Fabric, originally from I B M, for permissioned business networks. Besu, an Ethereum client in Java. Indy and Aries for digital identity. Plus Iroha, Sawtooth, and Caliper for benchmarking.''',
     T(0, '[h:Hyperledger]: Linux Foundation (Dec 2015); since Sept 2024 part of [h:LF Decentralized Trust]', size=31, color='black'),
     Tab(180, L(1) + 6, [300, 1240], 50, [['Project', 'What it is'], ['Fabric', 'permissioned blockchain for businesses (originally IBM)  <- this unit'], ['Besu', 'Ethereum client in Java (public or private networks)'],
                                         ['Indy / Aries', 'decentralized digital identity'], ['Iroha, Sawtooth', 'other ledgers (Sawtooth introduced PoET)'], ['Caliper', 'benchmark tool for blockchain performance']],
         color='blue', size=27, fills={(1, 0): 'yellow'}))
beat(p, '''Hyperledger Fabric is the most popular enterprise platform. Its key features: it's permissioned, every member has a certificate. There's no cryptocurrency and no mining. Smart contracts are called chaincode, written in Go, Java, or JavaScript. Channels and private data give privacy between companies. Consensus is pluggable: Raft, or since version three in 2024, Byzantine fault tolerant SmartBFT. And it uses a new design: execute, order, validate.''',
     *[x for i, (a, b) in enumerate([('Permissioned', 'every member has an X.509 certificate (known identities)'), ('No cryptocurrency', 'no mining, no gas, no native coin'),
                                     ('Chaincode', 'smart contracts in Go, Java or JavaScript (Node.js)'), ('Privacy', 'channels + private data collections'),
                                     ('Pluggable consensus', 'Raft (CFT); [h:SmartBFT] (BFT) since v3.0, Sept 2024;  v2.5 = LTS'),
                                     ('Execute-order-validate', 'transactions are simulated before ordering (ch 23)')]) for x in (T(8 + i, f'• {a}', x=200, size=30, font='bold', color='blue'),
                                                                                                                     T(8 + i, b, x=620, size=30, color='black'))],
     Stamp(1550, L(8) - 20, 'MOST ASKED', rot=-6))

p = page('Fabric Components', 22)
beat(p, '''Here's a Fabric network with two organisations. Each organisation runs its own peers and its own certificate authority. Peers hold a copy of the ledger and run chaincode. The ordering service, in the middle, puts transactions in order and cuts them into blocks. A channel is a private sub-network: only its members see its ledger. And client applications connect through the Fabric S D K or Gateway.''',
     Box(180, 250, 460, 300, None, 'blue'), T(0, 'Org1', x=200, y=290, size=30, font='bold', color='blue'),
     Box(210, 320, 400, 90, 'Peer (ledger + chaincode)', 'blue', size=26, fill='sky'), Box(210, 430, 400, 80, 'Fabric CA (certificates)', 'blue', size=26),
     Box(1260, 250, 460, 300, None, 'green'), T(0, 'Org2', x=1280, y=290, size=30, font='bold', color='green'),
     Box(1290, 320, 400, 90, 'Peer (ledger + chaincode)', 'green', size=26, fill='green'), Box(1290, 430, 400, 80, 'Fabric CA (certificates)', 'green', size=26),
     Box(760, 300, 380, 120, 'Ordering service\n(Raft / SmartBFT)', 'red', size=28, fill='pink'),
     Arr(614, 365, 756, 360, 'grey', both=True), Arr(1144, 360, 1286, 365, 'grey', both=True),
     Box(780, 480, 340, 80, 'Client app (SDK)', 'black', size=28), Arr(780, 520, 614, 400, 'grey'), Arr(1120, 520, 1286, 400, 'grey'),
     Ln([(180, 590), (1720, 590)], 'red', 3), T(0, 'channel "trade": Org1 + Org2 share one ledger', x=640, y=625, size=28, color='red'))
COMP = [('Peer', 'holds the ledger, runs chaincode; endorsing peers sign results, committing peers update the ledger'), ('Anchor peer', 'a peer other organisations can discover (gossip)'),
        ('Ordering service', 'orders transactions into blocks; does NOT run chaincode'), ('MSP', 'membership service provider: maps certificates to organisations and roles'),
        ('Fabric CA', 'issues X.509 certificates to members'), ('Channel', 'private sub-network with its own ledger')]
beat(p, '''The components to remember. Peers: endorsing peers simulate transactions and sign the results; committing peers validate and update the ledger. Anchor peers can be discovered by other organisations. The ordering service only orders; it never runs chaincode. The M S P, membership service provider, decides who is who from their certificates. The Fabric C A issues those certificates. And channels keep each group's data separate.''',
     Tab(180, L(8) + 2, [300, 1240], 44, [['Component', 'Role']] + [list(r) for r in COMP], color='blue', size=26),
     Stamp(1560, L(14) - 4, 'DRAW THIS', rot=-6))

p = page('The Fabric Ledger: World State + Blockchain', 22)
beat(p, '''The Fabric ledger has two parts. The world state is a database holding the current value of every key: for example, car one, owned by Alice, colour blue, at version five. It's stored in LevelDB, or CouchDB if you want rich J S O N queries. The blockchain is the history: an append-only log of every transaction that ever changed the world state. You could rebuild the world state by replaying the blockchain.''',
     Box(180, 260, 740, 250, None, 'blue', fill='sky'), T(0, 'World state (current values)', x=210, y=300, size=30, font='bold', color='blue'),
     M(210, 350, 'CAR1 -> {owner: Alice, colour: blue}  v5', 26, 'black'), M(210, 395, 'CAR2 -> {owner: Bob,   colour: red}   v2', 26, 'black'),
     T(0, 'LevelDB (default) or CouchDB (rich JSON queries)', x=210, y=470, size=26, color='blue'),
     Box(1000, 260, 720, 250, None, 'red', fill='pink'), T(0, 'Blockchain (history, append-only)', x=1030, y=300, size=30, font='bold', color='red'),
     *[Box(1030 + 160 * i, 350, 130, 90, f'block {i}', 'red', size=24) for i in range(4)], *[Arr(1162 + 160 * i, 395, 1188 + 160 * i, 395, 'red') for i in range(3)],
     T(0, 'every change ever made', x=1030, y=480, size=26, color='red'))
beat(p, '''For privacy, Fabric gives two tools. Channels: separate ledgers for separate groups; a bank and a supplier can have a channel that other members can't see. Private data collections: within one channel, the actual data is shared only between authorised organisations, while just its hash goes on the shared ledger, so everyone can still check it later.''',
     T(10, 'Ledger = [h:world state] (now) + [h:blockchain] (history);  the state can be rebuilt by replaying the chain', size=30, color='black'),
     T(11, 'Privacy:  [h:channels] = separate ledgers per group;  [h:private data collections] = data shared only with', size=30, color='black'),
     T(12, 'allowed organisations; only its [h:hash] goes on the channel ledger (others can still verify it)', x=300, size=30, color='black'),
     Stamp(1550, L(14) - 6, 'MOST ASKED', rot=-6))

# ===================================================================================== CH 23: FABRIC TRANSACTION FLOW
p = chapter(23, 'Chapter twenty-three. The Fabric transaction flow.')

p = page('Execute, Order, Validate', 23)
beat(p, '''Ethereum uses order then execute: first transactions are ordered into a block, then every node executes every transaction one by one. Fabric flips it: execute, order, validate. Transactions are first executed, simulated, by a few endorsing peers. Then they're ordered. Then every peer validates them. This lets transactions run in parallel, keeps chaincode private to the endorsers, and allows non-deterministic code to be caught.''',
     T(0, 'Ethereum: [h:order -> execute] (every node runs every transaction, one by one)', size=31, color='black'),
     T(1, 'Fabric:     [h:execute -> order -> validate]  (simulate first on a few peers, then order, then validate)', size=31, color='black'),
     T(2, 'Benefits: parallel execution · chaincode runs only on endorsers · non-deterministic results get caught', size=29, color='green'))
beat(p, '''Step by step. One: the client app sends a transaction proposal to the endorsing peers named in the endorsement policy. Two: each endorser simulates the chaincode against its world state. It doesn't change anything; it records a read-write set: which keys it read, at which versions, and what it would write. It signs this result and sends it back.''',
     Box(180, 390, 200, 100, 'Client app', 'black', size=28), Box(800, 390, 280, 100, 'Endorsing peers\n(simulate)', 'blue', size=28, fill='sky'),
     Arr(384, 410, 796, 410, 'black', '1 proposal'), Arr(796, 470, 384, 470, 'blue', '2 endorsement (RW set + signature)', ly=-12, size=24))
beat(p, '''Three: the client checks the endorsements match and satisfy the policy, then sends them, as one transaction, to the ordering service. Four: the orderer puts transactions from everyone into order, cuts blocks, and delivers them to all peers. It never looks inside. Five: every peer validates each transaction: does it satisfy the endorsement policy, and are the versions in its read set still current? Six: valid transactions update the world state, and the app gets an event.''',
     Box(1180, 390, 220, 100, 'Ordering\nservice', 'red', size=28, fill='pink'), Box(1500, 390, 220, 100, 'All peers\n(validate)', 'green', size=28, fill='green'),
     Arr(260, 494, 1290, 494, 'black', '3 send endorsed transaction', curve=70, ly=40), Arr(1404, 440, 1496, 440, 'red', '4 block', ly=-14, size=24),
     Arr(1520, 494, 340, 494, 'green', '6 commit + event to the app', curve=-220, ly=36),
     T(0, '5 validate:', x=1590, y=532, size=24, color='green'), T(0, 'policy + MVCC', x=1590, y=558, size=24, color='green'),
     Stamp(1550, L(14) - 6, 'MOST ASKED', rot=-6))

p = page('Endorsement Policies & MVCC: Numerical', 23)
ORGS = ['Org1', 'Org2', 'Org3']
beat(p, f'''An endorsement policy says whose signatures a transaction needs. For example, out of two, Org one, Org two, Org three means: any two of the three organisations. If Org one and Org three endorsed it, that's two: valid. If only Org two endorsed it, that's one: invalid. Other policies use AND, like Org one AND Org two, or OR, like Org one OR Org two.''',
     T(0, '[h:Endorsement policy] = which organisations must sign (endorse) a transaction', size=33, color='black'),
     M(220, L(1) + 8, "OutOf(2, 'Org1.peer', 'Org2.peer', 'Org3.peer')", 30, 'blue'),
     Tab(180, L(2) + 10, [420, 260, 260], 52, [['Endorsed by', 'Count', 'Valid?'], ['Org1 + Org3', 2, str(outof(2, {'Org1', 'Org3'}, ORGS))], ['Org2 only', 1, str(outof(2, {'Org2'}, ORGS))]],
         color='blue', size=28, colors={(1, 2): 'green', (2, 2): 'red'}),
     T(0, "also: AND('Org1.peer', 'Org2.peer')", x=1160, y=L(3), size=28, color='black'), T(0, "OR('Org1.peer', 'Org2.peer')", x=1160, y=L(4), size=28, color='black'))
beat(p, '''Now M V C C, multi-version concurrency control, which stops double spending in Fabric. Two transactions, T one and T two, both read CAR one at version five, and both try to change the owner. Both get endorsed, because each simulation saw version five. The orderer puts T one first, then T two, in the same block. When peers validate: T one's read version, five, matches the current version, so it's valid, and CAR one becomes version six. T two also read version five, but the current version is now six: a read conflict. T two is marked invalid. It stays in the block for the record, but it doesn't change the world state.''',
     Tab(180, L(7) - 4, [160, 360, 300, 300, 420], 54, [['Order', 'Writes', 'Read version', 'Current version', 'Result'], ['T1', 'CAR1 owner = Bob', 'v5', 'v5', 'valid -> CAR1 becomes v6'],
                                                       ['T2', 'CAR1 owner = Carol', 'v5', 'v6', 'MVCC_READ_CONFLICT -> invalid']], color='blue', size=27,
         colors={(1, 4): 'green', (2, 4): 'red'}, fills={(2, 3): 'yellow'}),
     T(11, 'Invalid transactions [h:stay in the block] (audit trail) but [r:do not change] the world state', size=31, color='black'),
     T(12, 'MVCC = multi-version concurrency control: compares read versions at validation time', size=29, color='green'),
     Stamp(1560, L(5) - 10, 'NUMERICAL', rot=-6))

p = page('Fabric vs Ethereum', 23)
beat(p, '''A favourite exam question: compare Hyperledger Fabric and Ethereum. Ethereum is a public, permissionless blockchain; Fabric is private and permissioned. Ethereum has ether and gas; Fabric has no currency. Ethereum uses proof of stake; Fabric uses Raft or BFT ordering. Ethereum contracts are in Solidity; Fabric chaincode is in Go, Java or JavaScript. All Ethereum data is public; Fabric has channels and private data. And Ethereum is order-execute; Fabric is execute-order-validate.''',
     Tab(180, 236, [360, 590, 590], 58, [['', 'Ethereum', 'Hyperledger Fabric'], ['Type', 'public, permissionless', 'private, permissioned'], ['Identity', 'pseudonymous addresses', 'known members (X.509, MSP)'],
                                         ['Currency', 'ether (ETH), gas fees', 'none'], ['Consensus', 'proof of stake', 'Raft (CFT) or SmartBFT (BFT)'], ['Smart contracts', 'Solidity / Vyper (EVM)', 'chaincode: Go, Java, JavaScript'],
                                         ['Privacy', 'all data public', 'channels, private data'], ['Flow', 'order -> execute', 'execute -> order -> validate'], ['Finality', 'economic, ~13 min', 'immediate (deterministic)'],
                                         ['Best for', 'open apps, DeFi, tokens', 'business networks between companies']], color='blue', size=28),
     Stamp(1550, L(14) - 6, 'MOST ASKED', rot=-6))

# ===================================================================================== CH 24: OTHER PERMISSIONED PLATFORMS
p = chapter(24, 'Chapter twenty-four. Other permissioned platforms.')

p = page('Corda, Besu, Quorum & BaaS', 24)
beat(p, '''Fabric isn't the only enterprise option. R3 Corda is built for finance: there's no global broadcast, so each fact, called a state, is shared only between the parties involved, and notary services prevent double spending. Its apps, called CorDapps, are written in Kotlin or Java. Hyperledger Besu is an Ethereum client that can also run private networks with proof of authority consensus, like I B F T two point oh and Q B F T. And Quorum was J P Morgan's private Ethereum, later taken over by ConsenSys.''',
     Tab(180, 236, [300, 640, 600], 60, [['Platform', 'Key idea', 'Notes'], ['R3 Corda', 'shares facts only with the parties involved', 'notaries stop double spends; Kotlin/Java'],
                                         ['Hyperledger Besu', 'Ethereum client for public or private networks', 'PoA: IBFT 2.0, QBFT; Solidity works'],
                                         ['Quorum', 'private Ethereum with private transactions', 'from JPMorgan, now ConsenSys'], ['Hyperledger Fabric', 'channels, chaincode, execute-order-validate', 'most popular in enterprises']],
         color='blue', size=27))
beat(p, '''Companies that don't want to run their own nodes can use blockchain as a service, B A A S: cloud providers host and manage the nodes, for example Amazon Managed Blockchain, which supports Fabric and Ethereum. And remember the general rule: permissioned platforms trade some decentralisation for speed, privacy and known identities, which is exactly what businesses usually need.''',
     T(7, '[h:BaaS] (blockchain as a service): the cloud runs the nodes for you, e.g. Amazon Managed Blockchain (Fabric, Ethereum)', size=29, color='black'),
     T(8, 'Permissioned = less decentralisation, but [h:speed + privacy + known identities] (what businesses need)', size=30, color='green'),
     Stamp(1550, L(10), 'COMPARE', rot=-6))

p = page('Do You Need a Blockchain? (Decision Chart)', 24)
QQ = [('Do you need to store data (state)?', 'no -> no blockchain'), ('Are there multiple writers?', 'no -> normal database'), ('Is there an always-online trusted third party?', 'yes -> use it (central database)'),
      ('Are all the writers known?', 'no -> public permissionless (Bitcoin, Ethereum)'), ('Are all the writers trusted?', 'yes -> normal database'), ('Is public verifiability needed?', 'yes -> public permissioned;  no -> private permissioned')]
beat(p, '''Before building anything, ask: do you even need a blockchain? This decision chart, from Wüst and Gervais in 2018, is a great exam answer. Do you need to store data? If not, no blockchain. Are there multiple writers? If only one, use a normal database. Is there a trusted third party that's always online? If yes, just let them run a database.''',
     *[x for i, (q, a) in enumerate(QQ[:3]) for x in (Box(180, 250 + 110 * i, 760, 80, q, 'blue', size=28, fill='sky'), Arr(944, 290 + 110 * i, 1036, 290 + 110 * i, 'red'),
                                                     T(0, a, x=1050, y=300 + 110 * i, size=29, color='red'), Arr(560, 334 + 110 * i, 560, 356 + 110 * i, 'green', 'yes' if i < 2 else 'no', lx=34, ly=8))])
beat(p, '''Otherwise, are all writers known? If not, you need a public, permissionless blockchain like Ethereum. If they're known, are they all trusted? If yes, a database is enough. If not, do outsiders need to verify the data publicly? If yes, a public permissioned blockchain; if no, a private permissioned one, like Fabric.''',
     *[x for i, (q, a) in enumerate(QQ[3:]) for x in (Box(180, 580 + 110 * i, 760, 80, q, 'blue', size=28, fill='sky'), Arr(944, 620 + 110 * i, 1036, 620 + 110 * i, 'red'),
                                                     T(0, a, x=1050, y=630 + 110 * i, size=29, color='red' if i != 2 else 'green'),
                                                     *([Arr(560, 664 + 110 * i, 560, 686 + 110 * i, 'green', 'yes' if i == 0 else 'no', lx=34, ly=8)] if i < 2 else []))],
     Stamp(1580, L(1), 'MOST ASKED', rot=-6))
