# ===================================================================================== CH 1: WHY BLOCKCHAIN
p = chapter(1, 'Unit one: introduction to blockchain. Chapter one. Why blockchain?')

p = page('The Trust Problem', 1)
beat(p, '''Today, when you send money with a bank or U P I, a trusted middleman keeps the record: the ledger. The bank decides who owns what. This works, but everything depends on trusting that one central party. It can make mistakes, be hacked, freeze accounts, charge fees, or go down. And it's slow and costly across countries.''',
     T(0, 'Today: a [h:trusted middleman] (bank, UPI, government) keeps the ledger', size=34, color='black'),
     Box(780, 320, 340, 100, 'Bank (central ledger)', 'red', size=30, fill='pink'),
     *[x for k, n in enumerate(['Alice', 'Bob', 'Carol', 'Dan']) for x in (Box(260 + 400 * k, 560, 200, 80, n, 'blue', size=30),
                                                                            Ln([(360 + 400 * k, 556), (950, 424)], 'grey', 2))],
     T(13, 'Single point of trust and failure: errors, hacks, frozen accounts, fees, downtime', size=31, color='red'))
beat(p, '''Blockchain asks a bold question: can a group of strangers, who don't trust each other, keep one shared ledger that everyone agrees on, with no middleman at all? The answer is yes, using three ideas: cryptography, a peer-to-peer network, and a consensus rule.''',
     T(10, 'Blockchain: strangers keep [h:one shared ledger] with [h:no middleman]', size=34, color='black'),
     T(11, 'using cryptography + a peer-to-peer network + a consensus rule', size=32, color='green'))

p = page('The Double-Spending Problem', 1)
beat(p, '''Why is digital money hard? Because digital things can be copied. A photo can be sent to a hundred people and everyone has it. If money were just a file, I could send the same coin to Bob and to Carol at the same moment. This is the double-spending problem.''',
     T(0, 'Digital files can be [h:copied].  If money were just a file:', size=34, color='black'),
     Box(300, 340, 220, 90, 'Alice\'s coin', 'blue', size=30, fill='sky'),
     Arr(525, 370, 840, 330, 'black', 'pay Bob'), Arr(525, 400, 840, 470, 'black', 'pay Carol', ly=40),
     Box(850, 290, 200, 80, 'Bob', 'green', size=30), Box(850, 440, 200, 80, 'Carol', 'green', size=30),
     T(0, 'same coin spent twice!', x=1120, y=420, size=34, color='red'))
beat(p, '''Banks solve this by checking their central ledger. Bitcoin solved it without a bank in 2008: every transaction is broadcast to everyone, all transactions are put in one agreed order in a chain of blocks, and once a coin is spent, every node knows it. The second payment is simply rejected as invalid.''',
     T(9, 'Bitcoin\'s fix (2008): broadcast every transaction + [h:one agreed order] of blocks', size=32, color='black'),
     T(10, '-> the first spend is recorded; the second spend of the same coin is [h:rejected] by every node', size=31),
     Stamp(1500, L(12), 'DEFINE', rot=-6))

p = page('History: From DigiCash to Bitcoin', 1)
HIST = [('1982-89', 'David Chaum: blind signatures, DigiCash (private e-cash, but central)'), ('1991', 'Haber & Stornetta: timestamped documents in a hash chain'),
        ('1997', 'Adam Back: Hashcash (proof of work against spam)'), ('1998', 'Wei Dai: b-money;  Nick Szabo: bit gold ("smart contracts" coined in 1994)'),
        ('31 Oct 2008', 'Satoshi Nakamoto: Bitcoin whitepaper'), ('3 Jan 2009', 'Bitcoin genesis block (block 0)'), ('2015', 'Ethereum launches (smart contracts); Hyperledger started'),
        ('2022', 'Ethereum moves to proof of stake ("The Merge")')]
beat(p, '''Blockchain didn't appear from nowhere. In the 1980s, David Chaum invented blind signatures and DigiCash: private digital cash, but still run by one company. In 1991, Haber and Stornetta chained document timestamps together with hashes: the first blockchain idea. In 1997, Adam Back created Hashcash, proof of work to stop spam. In 1998, Wei Dai proposed b-money and Nick Szabo proposed bit gold.''',
     *[x for i, (y, s) in enumerate(HIST[:4]) for x in (T(i, y, size=31, font='bold', color='red'), T(i, s, x=470, size=30, color='black'))])
beat(p, '''Then, on the thirty-first of October 2008, someone using the name Satoshi Nakamoto published the Bitcoin whitepaper, combining all these ideas. The genesis block was mined on the third of January 2009. Ethereum followed in 2015, adding programmable smart contracts, and in 2022 it switched from proof of work to proof of stake.''',
     *[x for i, (y, s) in enumerate(HIST[4:]) for x in (T(4 + i, y, size=31, font='bold', color='red'), T(4 + i, s, x=470, size=30, color='black'))],
     T(10, 'Genesis block message: "The Times 03/Jan/2009 Chancellor on brink of second bailout for banks"', size=28, color='green'),
     Stamp(1500, L(12), 'TIMELINE', rot=-6))

# ===================================================================================== CH 2: BLOCKCHAIN BASICS
p = chapter(2)

p = page('Structure of a Block', 2)
HDR = [('Version', '4 B', 'rules this block follows'), ('Previous block hash', '32 B', 'link to the parent block'), ('Merkle root', '32 B', 'one hash summarising all transactions'),
       ('Timestamp', '4 B', 'when the block was made'), ('Difficulty target (bits)', '4 B', 'how hard the puzzle is'), ('Nonce', '4 B', 'number miners change to solve the puzzle')]
beat(p, '''A blockchain is a list of blocks, where each block points to the one before it, using its hash. Each block has two parts: a header and a body. The body holds the transactions. The header is small, just eighty bytes in Bitcoin, and it has six fields.''',
     T(0, '[h:Blockchain] = a list of [h:blocks], each linked to the previous one by its [h:hash]', size=34, color='black'),
     Box(1280, 300, 440, 420, None, 'black'), Box(1300, 320, 400, 210, 'HEADER (80 bytes)', 'red', size=28, fill='pink'), Box(1300, 550, 400, 150, 'BODY: transactions', 'blue', size=28, fill='sky'))
beat(p, '''The version. The previous block hash, which is the link to the parent. The Merkle root, one hash that summarises every transaction in the body; we'll build one in chapter six. The timestamp. The difficulty target. And the nonce, the number miners keep changing to solve the proof of work puzzle. Four plus thirty-two plus thirty-two plus four plus four plus four: eighty bytes.''',
     Tab(180, L(2) - 10, [420, 120, 560], 54, [['Header field', 'Size', 'Purpose']] + [list(r) for r in HDR], color='blue', size=28, fills={(2, 0): 'yellow', (3, 0): 'yellow'}),
     T(10, '4 + 32 + 32 + 4 + 4 + 4 = [h:80 bytes]  (Bitcoin block header)', size=33, color='black'),
     T(11, 'Block 0 = [h:genesis block]: its previous hash is all zeros', size=32, color='green'),
     Stamp(1500, L(12), 'DRAW THIS', rot=-6))

p = page('The Chain and Immutability', 2)
bx = [260, 760, 1260]
beat(p, '''Each block stores the hash of the previous block. Here, block two stores the hash of block one, and block three stores the hash of block two. Because a hash is a fingerprint of all the data, this creates a chain.''',
     *[x for k, b in enumerate(bx) for x in (Box(b, 320, 380, 230, None, 'blue', fill='sky'), T(0, f'Block {k + 1}', x=b + 20, y=360, size=32, font='bold', color='black'),
                                              T(0, f'prev: {["0000…", "8f2a…", "c41d…"][k]}', x=b + 20, y=420, size=28, color='red'), T(0, 'txs: …', x=b + 20, y=470, size=28, color='black'),
                                              T(0, f'hash: {["8f2a…", "c41d…", "07be…"][k]}', x=b + 20, y=530, size=28, color='green'))],
     Arr(645, 520, 755, 420, 'red'), Arr(1145, 520, 1255, 420, 'red'))
beat(p, '''Now suppose a hacker changes one transaction in block one. Its Merkle root changes, so its hash changes. But block two still stores the old hash. The link breaks, and every node can see it instantly. To hide the change, the hacker would have to redo the proof of work for block one, two, three, and every later block, faster than the whole honest network. That's practically impossible. This is immutability.''',
     Box(270, 595, 360, 60, 'tx changed!', 'red', size=30, fill='pink'),
     T(10, 'Change 1 transaction -> its block hash changes -> the [r:next block\'s link breaks]', size=32, color='black'),
     T(11, 'To hide it: redo proof of work for that block [h:and every later block], faster than everyone else', size=31),
     T(12, '-> practically impossible = [h:immutability] (tamper-evident ledger)', size=33, color='green'),
     Stamp(1500, L(14) - 10, 'KEY IDEA', rot=-6))

p = page('Distributed Ledger, P2P Network & Nodes', 2)
NP = [(400, 360), (700, 300), (1000, 360), (1050, 600), (720, 680), (380, 600)]
beat(p, '''A blockchain is a distributed ledger: a copy of the whole ledger lives on thousands of computers, called nodes, all over the world. They're connected in a peer-to-peer network: there is no central server. Every node talks to a few neighbours, and new transactions and blocks spread through the network like gossip.''',
     *[x for i in range(6) for j in (i + 1, i + 3) if j < 6 for x in [Ln([NP[i], NP[j % 6]], 'grey', 2)]], Ln([NP[5], NP[0]], 'grey', 2),
     *[Node(xy, 'ledger', 'blue', r=48, size=20) for xy in NP],
     T(0, '[h:Distributed ledger]: every node keeps a copy', x=1160, y=L(2), size=31, color='black'),
     T(0, '[h:Peer-to-peer]: no central server', x=1160, y=L(3), size=31, color='black'), T(0, 'news spreads by "gossip"', x=1160, y=L(4), size=31, color='black'))
beat(p, '''There are different kinds of nodes. Full nodes store the entire blockchain and check every rule. Light nodes, also called S P V nodes, store only the block headers and ask full nodes for proofs: that's how phone wallets work. Mining or validator nodes create new blocks. And archive nodes keep every past state, which explorers need.''',
     Tab(180, L(10) - 10, [380, 1140], 52, [['Node', 'What it does'], ['Full node', 'stores the whole chain, checks every rule'], ['Light (SPV) node', 'only block headers + proofs (phone wallets)'],
                                          ['Miner / validator', 'creates new blocks'], ['Archive node', 'keeps every past state (block explorers)']], color='blue', size=28))

p = page('Centralized vs Decentralized vs Distributed', 2)
import math as _m
def _net(cx, cy, kind, col):
    out = []
    if kind == 'c':
        pts = [(cx + 150 * _m.cos(a * _m.pi / 4), cy + 150 * _m.sin(a * _m.pi / 4)) for a in range(8)]
        out += [Ln([(cx, cy), q], 'grey', 2) for q in pts] + [Node(q, '', col, r=14) for q in pts] + [Node((cx, cy), '', 'red', r=24, fill='pink')]
    elif kind == 'd':
        hubs = [(cx - 80, cy - 60), (cx + 90, cy - 40), (cx, cy + 90)]
        out += [Ln([hubs[0], hubs[1]], 'grey', 2), Ln([hubs[1], hubs[2]], 'grey', 2), Ln([hubs[2], hubs[0]], 'grey', 2)]
        for i, h in enumerate(hubs):
            leaves = [(h[0] + 70 * _m.cos(a), h[1] + 70 * _m.sin(a)) for a in [(i * 2.1 + k * 1.3) for k in range(3)]]
            out += [Ln([h, q], 'grey', 2) for q in leaves] + [Node(q, '', col, r=12) for q in leaves] + [Node(h, '', 'red', r=20, fill='pink')]
    else:
        g = [(cx - 150 + 100 * i, cy - 100 + 100 * j) for j in range(3) for i in range(4)]
        out += [Ln([g[k], g[k + 1]], 'grey', 2) for k in range(12) if k % 4 != 3] + [Ln([g[k], g[k + 4]], 'grey', 2) for k in range(8)]
        out += [Node(q, '', col, r=14) for q in g]
    return out
beat(p, '''A classic exam diagram, first drawn by Paul Baran in 1964. A centralized network has one central node that everything depends on: if it fails, everything fails, like a bank's server. A decentralized network has several hubs: no single point of failure, but the hubs still have power. A distributed network has no hubs at all: every node is equal and connected to several others. Bitcoin's peer-to-peer network is distributed, and its control is decentralized.''',
     *_net(400, 440, 'c', 'blue'), *_net(950, 440, 'd', 'blue'), *_net(1500, 440, 'x', 'blue'),
     T(0, 'Centralized', x=310, y=L(9), size=32, font='bold', color='red'), T(0, 'Decentralized', x=850, y=L(9), size=32, font='bold', color='red'),
     T(0, 'Distributed', x=1410, y=L(9), size=32, font='bold', color='red'),
     T(0, 'one centre; it fails -> all fail', x=230, y=L(10), size=26, color='black'), T(0, 'several hubs; no single failure', x=790, y=L(10), size=26, color='black'),
     T(0, 'all nodes equal, many links', x=1350, y=L(10), size=26, color='black'))
beat(p, '''In exam answers, be precise: decentralization is about control, meaning no single owner decides. Distribution is about location, meaning the data and computation are spread across many machines. Google's database is distributed but centrally controlled. A public blockchain is both distributed and decentralized.''',
     T(12, '[h:Decentralized] = about [h:control] (no single owner);   [h:Distributed] = about [h:location] (spread over many machines)', size=29, color='black'),
     T(13, 'Google\'s database: distributed but centrally controlled.   Public blockchain: [h:both]', size=30, color='green'),
     Stamp(1480, 110, 'DRAW THIS', rot=-6))

# ===================================================================================== CH 3: TYPES
p = chapter(3)

p = page('Types of Blockchain', 3)
beat(p, '''There are four types. A public blockchain is open to everyone: anyone can read, send transactions, and help make blocks, like Bitcoin and Ethereum. A private blockchain is run by one organisation, which decides who can join, for example an internal company ledger. A consortium blockchain is run by a group of organisations together, like a group of banks or a supply chain network. And a hybrid blockchain mixes a private part with a public part.''',
     Tab(180, 236, [300, 380, 420, 420], 62, [['', 'Who can join', 'Who makes blocks', 'Examples'], ['Public', 'anyone', 'anyone (miners/validators)', 'Bitcoin, Ethereum'],
                                              ['Private', 'invited by one organisation', 'that organisation', 'internal company ledger'],
                                              ['Consortium', 'members of a group', 'chosen member nodes', 'bank or supply-chain networks'], ['Hybrid', 'private part + public part', 'mixed', 'XDC Network']],
         color='blue', size=28, fills={(1, 0): 'yellow', (3, 0): 'yellow'}))
beat(p, '''Public blockchains are permissionless: no one needs permission to join. Private and consortium blockchains are permissioned: participants are known, identified, and approved. Permissioned chains are faster and more private, but more centralised. Hyperledger Fabric, in unit five, is the classic permissioned platform.''',
     Tab(180, L(7), [380, 560, 600], 54, [['', 'Permissionless', 'Permissioned'], ['Identity', 'anonymous / pseudonymous', 'known and approved'], ['Speed', 'slower (thousands of nodes)', 'faster (few known nodes)'],
                                         ['Consensus', 'PoW, PoS', 'PBFT, Raft (unit 3)'], ['Decentralisation', 'high', 'lower'], ['Example', 'Bitcoin, Ethereum', 'Hyperledger Fabric, Corda']], color='blue', size=28),
     Stamp(1500, L(14) - 10, 'MOST ASKED', rot=-6))

p = page('Blockchain 1.0, 2.0, 3.0 and DLT', 3)
beat(p, '''Blockchain is often described in three generations. Blockchain one point oh is digital currency: Bitcoin. Blockchain two point oh adds smart contracts: programs on the blockchain, led by Ethereum. Blockchain three point oh goes beyond finance: applications in government, health, supply chains and IoT, and enterprise platforms with plug-and-play components, like Hyperledger Fabric.''',
     Tab(180, 236, [300, 560, 680], 62, [['Generation', 'Idea', 'Example'], ['Blockchain 1.0', 'digital currency', 'Bitcoin (2009)'], ['Blockchain 2.0', 'smart contracts, programmable money', 'Ethereum (2015)'],
                                         ['Blockchain 3.0', 'DApps beyond finance, enterprise', 'Hyperledger Fabric, govt, health, IoT']], color='blue', size=29))
beat(p, '''And a common exam question: is blockchain the same as distributed ledger technology, D L T? No. A D L T is any ledger shared across many nodes. A blockchain is one kind of D L T, where data is grouped into blocks linked by hashes. Some D L Ts aren't blockchains at all: IOTA uses a graph called the Tangle, Hedera uses a hashgraph, and Corda shares records only between the parties involved.''',
     Ell(300, 560, 620, 360, None, 'blue'), Ell(380, 650, 280, 170, 'Blockchain', 'red', size=30),
     T(0, 'DLT', x=340, y=600, size=34, font='bold', color='blue'), T(0, 'Tangle, hashgraph', x=680, y=760, size=26, color='blue'),
     T(0, 'Every blockchain is a DLT,', x=1000, y=L(8), size=32, color='black'), T(0, 'but not every DLT is a blockchain', x=1000, y=L(9), size=32, color='black'),
     T(0, '(IOTA Tangle, Hedera hashgraph, Corda)', x=1000, y=L(10), size=29, color='green'))

# ===================================================================================== CH 4: FEATURES, LIMITS, CAP
p = chapter(4, 'Chapter four. Features, limitations, and the CAP theorem.')

p = page('Features and Limitations', 4)
beat(p, '''The key features, which you can list in any answer. Decentralised: no single owner. Transparent: anyone can check a public ledger. Immutable: records can't be changed secretly. Secure: protected by cryptography. Consensus-based: everyone agrees on one history. Traceable: every coin or product can be followed. And programmable, with smart contracts.''',
     T(0, 'Features', size=36, font='bold', color='green'),
     *[T(1 + i, f'{i + 1}. {s}', x=200, size=30, color='black') for i, s in enumerate(['[h:Decentralised]: no single owner', '[h:Transparent]: public ledger anyone can check',
                                                                                    '[h:Immutable]: no secret changes', '[h:Secure]: cryptography', '[h:Consensus]: one agreed history',
                                                                                    '[h:Traceable]: follow every coin / product', '[h:Programmable]: smart contracts'])])
beat(p, '''And the limitations. Scalability: Bitcoin handles only about seven transactions per second. Energy: proof of work uses a lot of electricity. Storage: the chain only grows. Privacy: on public chains, everything is visible. Irreversibility: lose your key, and your money is gone forever; a mistake can't be undone. Plus unclear regulation, and bugs in smart contracts.''',
     T(0, 'Limitations', x=990, size=36, font='bold', color='red'),
     *[T(1 + i, f'{i + 1}. {s}', x=990, size=30, color='black') for i, s in enumerate(['Scalability (Bitcoin ≈ 7 TPS)', 'Energy use (proof of work)', 'Storage keeps growing',
                                                                                    'Privacy on public chains', 'Irreversible: lost key = lost money', 'Unclear regulation', 'Smart contract bugs'])],
     Stamp(1500, L(10), 'LIST THESE', rot=-6))

p = page('The CAP Theorem and Blockchain', 4)
beat(p, '''The CAP theorem, by Eric Brewer in 2000, and proved in 2002, says a distributed system can't guarantee all three of these at once. Consistency: every node sees the same data. Availability: every request gets an answer. Partition tolerance: the system keeps working when the network splits. Since network splits do happen, a real system must choose between consistency and availability during a split.''',
     Ell(420, 250, 300, 190, 'Consistency', 'blue', size=30), Ell(240, 430, 300, 190, 'Availability', 'green', size=30), Ell(600, 430, 300, 190, 'Partition\ntolerance', 'red', size=28),
     T(0, '[h:CAP] (Brewer 2000, proved 2002): pick at most 2 of 3', x=1000, y=L(2), size=31, color='black'),
     T(0, 'networks do split -> choose C or A during a split', x=1000, y=L(3), size=30, color='black'))
beat(p, '''Bitcoin and Ethereum choose availability and partition tolerance. If the network splits, both halves keep making blocks, which can create a temporary fork. When the split heals, the longest, most-work chain wins. So they're eventually consistent: that's why we wait for several confirmations. Permissioned chains with B F T consensus, like Hyperledger Fabric, choose consistency: if too many nodes are unreachable, they stop rather than disagree.''',
     T(9, '[h:Bitcoin / Ethereum: AP] -> keep running during a split, may fork; [h:eventually consistent] (wait for confirmations)', size=29, color='black'),
     T(10, '[h:BFT chains (Fabric with BFT ordering): CP] -> stop if no quorum, never disagree', size=29, color='black'),
     Stamp(1500, L(12), 'MOST ASKED', rot=-6))

p = page('Blockchain vs Traditional Database', 4)
beat(p, '''Another favourite: blockchain versus a traditional database. A database is controlled by one administrator, who can create, read, update and delete anything: crud. A blockchain is shared by many parties, and you can only append: no update, no delete. Databases are fast, thousands of transactions per second, and private. Blockchains are slower, but nobody has to trust a single administrator, and every change is tamper-evident.''',
     Tab(180, 236, [380, 580, 580], 60, [['', 'Traditional database', 'Blockchain'], ['Control', 'one administrator', 'shared by many parties (no single owner)'],
                                         ['Operations', 'create, read, update, delete (CRUD)', 'create + read only ([h:append-only])'], ['Trust', 'trust the administrator', 'trust the protocol + cryptography'],
                                         ['Speed', 'very fast (thousands of TPS)', 'slower (consensus needed)'], ['History', 'can be changed silently', '[h:tamper-evident], full history'],
                                         ['Privacy', 'private by default', 'public, or permissioned'], ['Best for', 'one organisation\'s data', 'many parties who don\'t fully trust each other']],
         color='blue', size=28),
     T(13, 'Rule of thumb: if one trusted party can run it, use a database (see the decision chart in ch 24)', size=29, color='green'),
     Stamp(1480, 110, 'MOST ASKED', rot=-6))
