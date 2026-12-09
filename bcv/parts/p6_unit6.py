# ===================================================================================== CH 25: APPLICATIONS
p = chapter(25, 'Unit six: applications, scalability, and security. Chapter twenty-five. Blockchain applications.')

p = page('Applications in Finance', 25)
FIN = [('Cross-border payments', 'days -> seconds, lower fees, 24 × 7', 'stablecoins, Ripple'), ('Tokenization', 'bonds, funds, property as tokens; own a fraction', 'BlackRock BUIDL fund (2024)'),
       ('CBDC', 'central bank digital currency', 'India\'s Digital Rupee (e₹), RBI'), ('Insurance', 'parametric: flight delayed -> automatic payout', 'smart contracts + oracles'),
       ('Trade finance', 'shared documents between banks, shippers, buyers', 'letters of credit'), ('DeFi', 'lending, exchanges without a bank', 'Aave, Uniswap (ch 21)')]
beat(p, '''Applications are a favourite long-answer question. Let's start with finance. Cross-border payments go from days to seconds, any time, with lower fees. Tokenization turns bonds, funds and real estate into tokens, so you can own a small fraction; BlackRock launched a tokenized fund on Ethereum in 2024. Central bank digital currencies, C B D Cs: India's Digital Rupee, from the Reserve Bank of India, started pilots in November 2022 for wholesale and December 2022 for retail.''',
     Tab(180, 236, [380, 680, 480], 56, [['Use', 'How blockchain helps', 'Example']] + [list(r) for r in FIN[:3]], color='blue', size=28),
     T(5, 'India: [h:Digital Rupee (e₹)] by RBI: wholesale pilot Nov 2022, retail pilot Dec 2022', y=L(5) + 16, size=31, color='black'))
beat(p, '''Insurance: parametric insurance pays out automatically, for example when an oracle reports that your flight was delayed. Trade finance: banks, shippers and buyers share one set of documents instead of emailing paper. And DeFi, which we've already seen. A good exam answer gives each application, the problem it solves, and a real example.''',
     Tab(180, L(7) - 10, [380, 680, 480], 56, [list(r) for r in FIN[3:]], color='blue', size=28, hdr=False),
     T(11, 'Exam tip: for each application write [h:problem -> how blockchain helps -> real example]', size=31, color='green'),
     Stamp(1550, L(13), 'LONG ANSWER', rot=-6))

p = page('Supply Chain & Healthcare', 25)
beat(p, '''Supply chains are the classic enterprise use case. Each step, the farm, the processor, the distributor, and the shop, records what happened on a shared ledger. A customer scans a Q R code and sees the full history. In a famous 2018 pilot, Walmart and I B M traced a packet of mangoes back to the farm in two point two seconds instead of seven days. This helps recalls, fights fake products, and proves organic or fair-trade claims.''',
     Flow(180, L(0) + 20, ['farm', 'processor', 'distributor', 'shop', 'customer\nscans QR'], w=250, h=80, gap=72, color='green', size=28),
     T(3, 'Each step writes to a [h:shared ledger] -> full history; recalls, anti-counterfeit, organic proof', size=31, color='black'),
     T(4, 'Walmart + IBM pilot (2018): mango traced to the farm in [h:2.2 seconds] instead of 7 days', size=31, color='black'))
beat(p, '''In healthcare, blockchain can record who may access a patient's records, while the records themselves stay off-chain, with only their hash on the chain. It can track medicines from factory to pharmacy to stop counterfeit drugs, and protect clinical trial data from being changed later. Remember the golden rule for personal data: keep the data off-chain and only the hash on-chain.''',
     *Bul(7, '[h:Patient records]: consent and access log on chain; records off-chain, hash on chain', size=31),
     *Bul(8, '[h:Drug traceability]: factory -> distributor -> pharmacy; stops counterfeit medicines', size=31),
     *Bul(9, '[h:Clinical trials]: timestamp results so they cannot be changed later', size=31),
     Box(180, L(11) - 8, 1540, 64, None, 'red', fill='pink'),
     T(11, '[k:Golden rule: personal data OFF-chain, only its hash ON-chain]  (privacy + right to be forgotten)', x=210, y=L(11) + 30, size=30, color='black'),
     Stamp(1550, L(13) + 20, 'LONG ANSWER', rot=-6))

p = page('Government, Education, IoT & More', 25)
GOV = [('Land records', 'tamper-proof ownership history; fewer disputes'), ('Digital identity', 'self-sovereign identity: you hold your own verifiable credentials'),
       ('Education', 'certificates verified instantly (we build one in ch 32)'), ('Voting', 'transparent counting; but privacy and coercion are hard problems'),
       ('IoT', 'device identity, machine-to-machine payments, tamper-proof sensor logs'), ('Energy', 'peer-to-peer solar trading between neighbours'),
       ('Media & music', 'ownership and automatic royalty payments')]
beat(p, '''Governments use blockchain for land records, to keep a tamper-proof ownership history; for digital identity, where you hold your own verifiable credentials; and for certificates, which anyone can verify instantly. India launched its National Blockchain Framework, with the Vishvasya technology stack, from the Ministry of Electronics and I T on the fourth of September 2024. It offers blockchain as a service for permissioned government applications.''',
     Tab(180, 236, [360, 1180], 52, [['Area', 'Use']] + [list(r) for r in GOV], color='blue', size=28),
     T(9, 'India: [h:National Blockchain Framework] with the [h:Vishvasya] stack (MeitY, 4 Sept 2024): BaaS for government apps', size=29, color='black'))
beat(p, '''Voting is often suggested, but be careful in your answer: blockchain makes counting transparent, but keeping votes secret and stopping coercion are still hard problems. In I o T, devices get identities and can pay each other. In energy, neighbours can trade solar power directly. And in media, artists can track ownership and get royalties automatically.''',
     T(11, 'Be balanced: [r:e-voting] is transparent, but secret ballots and coercion are still hard problems', size=30, color='black'),
     Stamp(1550, L(13), 'LIST THESE', rot=-6))

p = page('When NOT to Use a Blockchain', 25)
beat(p, '''A mature answer also says when blockchain is the wrong choice. If one organisation controls all the data and everyone trusts it, a normal database is faster, cheaper and simpler. If you need to delete or edit data, blockchain fights you. If you need thousands of transactions per second at very low cost, a database wins. If you need to store large files, use normal storage. And blockchain cannot check that real-world data is true: garbage in, garbage out.''',
     Tab(180, 236, [620, 920], 58, [['Situation', 'Better choice / reason'], ['one trusted organisation controls the data', 'normal database: faster, cheaper, simpler'],
                                    ['data must be edited or deleted', 'blockchain is append-only (GDPR right to erasure)'], ['very high speed at very low cost', 'database: thousands of TPS, no fees'],
                                    ['large files (videos, scans)', 'file storage / IPFS; put only the hash on chain'], ['real-world truth needed', 'garbage in, garbage out: the chain cannot check reality']],
         color='blue', size=28),
     T(8, 'Use blockchain when: [h:many parties] who [h:don\'t fully trust each other] need [h:one shared, tamper-evident record]', size=30, color='green'),
     Stamp(1550, L(10), 'MOST ASKED', rot=-6))

# ===================================================================================== CH 26: SCALABILITY & LAYER 2
p = chapter(26, 'Chapter twenty-six. Scalability and layer two.')

p = page('The Trilemma & TPS: Numerical', 26)
ntx, tps = btc_tps()
beat(p, '''Vitalik Buterin described the blockchain trilemma: a blockchain wants to be decentralised, secure, and scalable, but it's very hard to get all three at once. Bitcoin and Ethereum chose decentralisation and security, so their base layers are slow. Many newer chains chose speed by using fewer, more powerful validators.''',
     Ln([(560, 270), (300, 640), (820, 640), (560, 270)], 'blue', 4),
     T(0, 'Decentralisation', x=470, y=258, size=30, font='bold', color='blue'), T(0, 'Security', x=210, y=690, size=30, font='bold', color='blue'),
     T(0, 'Scalability', x=760, y=690, size=30, font='bold', color='blue'),
     T(0, '[h:Blockchain trilemma]', x=1000, y=L(1), size=33, color='black'), T(0, 'hard to get all three at once', x=1000, y=L(2), size=31, color='black'),
     T(0, 'Bitcoin, Ethereum: decentralised + secure', x=1000, y=L(3), size=29, color='black'), T(0, '-> slow base layer', x=1000, y=L(4), size=29, color='black'),
     T(0, 'fast chains: fewer, stronger validators', x=1000, y=L(5), size=29, color='black'))
beat(p, f'''A classic numerical: Bitcoin's throughput. A block is about one megabyte, and an average transaction is about two hundred fifty bytes, so a block holds about one million over two fifty: four thousand transactions. A block comes every six hundred seconds. So the throughput is four thousand over six hundred: about six point seven transactions per second. Compare that with card networks that handle thousands per second. The fix is layer two.''',
     T(10, f'Bitcoin TPS = (block size / tx size) / block time = (1,000,000 / 250) / 600 = {ntx:,} / 600 ≈ [h:{tps:.1f} TPS]', size=30, color='black'),
     T(11, 'Ethereum layer 1: tens of TPS;   card networks: thousands of TPS  ->  need [h:layer 2]', size=31, color='black'),
     Stamp(1550, L(13), 'NUMERICAL', rot=-6))

p = page('Layer 1 vs Layer 2 Solutions', 26)
beat(p, '''There are two ways to scale. Layer one solutions change the base chain itself: bigger blocks, faster consensus, or sharding, which splits the work across groups of nodes. Ethereum's version is data sharding: since 2024, blocks carry blobs, cheap temporary data for rollups, and since the Fusaka upgrade in December 2025, PeerDAS lets nodes check blob data by sampling small pieces instead of downloading everything.''',
     T(0, '[h:Layer 1] = change the base chain: bigger blocks · faster consensus · [h:sharding]', size=32, color='black'),
     T(1, 'Ethereum: blobs (EIP-4844, Mar 2024) + PeerDAS sampling (Fusaka, Dec 2025) = cheap data for rollups', size=30, color='black'))
beat(p, '''Layer two solutions do the work off the main chain and use it only for security. State channels, like Bitcoin's Lightning Network: two parties trade off-chain and settle on-chain later. Sidechains: separate chains with their own consensus, connected by a bridge. And rollups, the main approach today: they execute thousands of transactions off-chain and post compressed data plus a result to layer one.''',
     Tab(180, L(3), [320, 720, 500], 56, [['Layer 2 type', 'Idea', 'Examples'], ['State channels', 'trade off-chain, settle on-chain at the end', 'Lightning Network'],
                                         ['Sidechains', 'separate chain + bridge; own security', 'Polygon PoS, Liquid'], ['Rollups', 'execute off-chain, post data + result to L1', 'Arbitrum, Optimism, Base, zkSync']],
         color='blue', size=28))
beat(p, '''There are two kinds of rollups. Optimistic rollups assume every batch is valid, but anyone can submit a fraud proof during a challenge period of about seven days, so withdrawals are slow. Z K rollups attach a validity proof, a zero-knowledge proof that the batch is correct, so withdrawals are fast, but generating proofs is heavy.''',
     Tab(180, L(8) + 4, [360, 590, 590], 56, [['', 'Optimistic rollup', 'ZK rollup'], ['Assumes', 'valid unless challenged', 'proves every batch'], ['Proof', 'fraud proof (if someone challenges)', 'validity proof (zk-SNARK/STARK)'],
                                             ['Withdraw to L1', 'slow (≈ 7-day challenge window)', 'fast (once the proof is verified)'], ['Examples', 'Arbitrum, Optimism, Base', 'zkSync, Starknet, Scroll, Linea']],
         color='blue', size=28),
     Stamp(1560, L(14) - 4, 'MOST ASKED', rot=-6))

p = page('Lightning Network: Numerical', 26)
o, pays = LN['open'], LN['pays']; a_ = o; b_ = 0.0
beat(p, f'''The Lightning Network is a network of payment channels on top of Bitcoin. Alice opens a channel with Bob by locking zero point one Bitcoin in a two of two multisig: that's one on-chain transaction. Now they update their balances off-chain by signing new commitment transactions, instantly and almost free. Alice pays Bob zero point zero two, then zero point zero two again, then zero point zero one.''',
     T(0, '[h:Lightning Network]: payment channels on Bitcoin; only opening and closing go on-chain', size=33, color='black'),
     Tab(180, L(1) + 6, [460, 300, 300, 300], 52, [['Step', 'Alice', 'Bob', 'On-chain?']] +
         [['open channel (2-of-2 multisig)', f'{o}', '0', 'yes']] +
         [[f'pay {p_}', f'{round(o - sum(pays[:i + 1]), 3)}', f'{round(sum(pays[:i + 1]), 3)}', 'no (off-chain)'] for i, p_ in enumerate(pays)] +
         [['close channel', f'{round(o - sum(pays), 3)}', f'{round(sum(pays), 3)}', 'yes']], color='blue', size=28, fills={(1, 3): 'yellow', (5, 3): 'yellow'}))
beat(p, f'''After three payments, the balances are zero point zero five for Alice and zero point zero five for Bob. When they close the channel, one more on-chain transaction pays each their final share. So three payments needed only two on-chain transactions, and a thousand payments would still need just two. Payments can also hop through other people's channels, using hash time-locked contracts, so you don't need a direct channel with everyone.''',
     T(9, f'3 payments -> only [h:2 on-chain transactions] (open + close).  1,000 payments -> still 2!', size=31, color='black'),
     T(10, 'Final: Alice 0.05, Bob 0.05 (sum always = 0.1 locked).   Routing through others: [h:HTLCs]', size=31, color='black'),
     T(11, 'HTLC = hash time-locked contract: pay if you reveal the secret before the deadline', size=29, color='green'),
     Stamp(1550, L(13), 'NUMERICAL', rot=-6))

p = page('Interoperability & Bridges', 26)
beat(p, '''Blockchains can't talk to each other by default. Bridges move value between chains, usually by locking tokens on chain A and minting wrapped tokens on chain B. Other designs: Cosmos uses the I B C protocol between its chains, and Polkadot connects parachains through a relay chain. Atomic swaps let two people swap coins on different chains with no middleman, using hash time locks.''',
     Box(180, 270, 380, 100, 'Chain A:\nlock 10 ETH', 'blue', size=28, fill='sky'), Box(900, 270, 380, 100, 'Chain B:\nmint 10 wrapped ETH', 'green', size=28, fill='green'),
     Arr(564, 320, 896, 320, 'black', 'bridge'),
     T(4, 'Other designs: [h:Cosmos IBC] · [h:Polkadot] relay chain + parachains · [h:atomic swaps] (hash time locks)', size=30, color='black'))
beat(p, '''But bridges hold huge amounts of locked tokens, which makes them targets. In 2022, the Ronin bridge lost about six hundred twenty-five million dollars after attackers stole validator keys, and the Wormhole bridge lost about three hundred twenty million. So for exam answers: interoperability is important, and bridge security is one of the biggest open problems.''',
     Tab(180, L(6), [380, 260, 900], 56, [['Bridge hack', 'Year', 'What happened'], ['Ronin', '2022', '≈ $625M: attackers controlled enough validator keys'],
                                         ['Wormhole', '2022', '≈ $320M: a signature-verification bug let them mint tokens']], color='red', size=28),
     T(10, 'Bridges hold huge locked value -> [r:prime targets];  bridge security is a big open problem', size=31, color='black'),
     Stamp(1550, L(12), 'EXAMPLES', rot=-6))

# ===================================================================================== CH 27: SECURITY, PRIVACY & REGULATION
p = chapter(27, 'Chapter twenty-seven. Security, privacy and regulation.')

p = page('Smart Contract Vulnerabilities', 27)
VUL = [('Reentrancy', 'sends ETH before updating balance; attacker re-enters', 'checks-effects-interactions, ReentrancyGuard'),
       ('Integer overflow', 'numbers wrap around (pre-0.8)', 'Solidity 0.8+ checks arithmetic automatically'), ('Access control', 'anyone can call an admin function', 'onlyOwner, roles (OpenZeppelin)'),
       ('Front-running / MEV', 'others see your pending tx and jump ahead', 'commit-reveal, slippage limits, private relays'), ('Oracle manipulation', 'attacker moves a price the contract trusts', 'time-averaged prices, many oracles'),
       ('tx.origin auth', 'phishing contract acts as the user', 'use msg.sender'), ('Unchecked call', 'ignoring a failed external call', 'check the returned bool (we do)'),
       ('Bad randomness', 'block values are predictable', 'verifiable randomness (VRF)')]
beat(p, '''The vulnerabilities every developer, and every exam, cares about. Reentrancy: the contract sends money before updating its balance, so the attacker's contract calls back in and withdraws again and again. That's The DAO hack, and we'll reproduce it in chapter thirty. Integer overflow was common before Solidity zero point eight, which now checks arithmetic automatically. Access control: forgetting to restrict an admin function. And front-running: others see your pending transaction in the mempool and jump ahead of it.''',
     Tab(180, 236, [330, 640, 570], 54, [['Bug', 'What goes wrong', 'Fix']] + [list(r) for r in VUL[:4]], color='blue', size=26))
beat(p, '''Oracle manipulation: an attacker moves a price that the contract trusts, often with a flash loan. Using t x dot origin for authentication lets phishing contracts act as you: use message dot sender. Ignoring the result of an external call. And using block values as randomness, which miners and validators can predict. Defences: follow checks-effects-interactions, use audited libraries like OpenZeppelin, test and fuzz with Foundry, run analysers like Slither, and get audits.''',
     Tab(180, 236 + 5 * 54, [330, 640, 570], 54, [list(r) for r in VUL[4:]], color='blue', size=26, hdr=False),
     T(14, 'Defences: [h:checks-effects-interactions] · OpenZeppelin libraries · Foundry tests + fuzzing · Slither · audits', size=29, color='green'),
     Stamp(1550, L(11) + 20, 'MOST ASKED', rot=-6))

p = page('Privacy on Blockchains', 27)
PRIV = [('Pseudonymity', 'addresses are not names, but all activity is linkable', 'Bitcoin, Ethereum'), ('Ring signatures + stealth addresses', 'hide the sender among others; one-time addresses', 'Monero'),
        ('zk-SNARKs', 'prove validity without revealing data', 'Zcash, zk-rollups'), ('Confidential transactions', 'hide amounts, still prove no coins created', 'Liquid, Monero'),
        ('Channels + private data', 'share data only with chosen members', 'Hyperledger Fabric'), ('Trusted execution (TEE)', 'compute inside secure hardware', 'secure enclaves')]
beat(p, '''Is Bitcoin anonymous? No, it's pseudonymous. Your address isn't your name, but every transaction is public forever. Chain analysis companies link addresses together, and once one address is tied to you, for example at an exchange with K Y C, your whole history can be traced. So real privacy needs extra techniques.''',
     T(0, 'Bitcoin is [h:pseudonymous], not anonymous: all transactions are public and linkable forever', size=32, color='black'),
     T(1, 'Chain analysis + one KYC link (exchange) -> your whole history can be traced', size=31, color='red'))
beat(p, '''Monero uses ring signatures, which hide the real sender among decoys, and stealth addresses, one-time addresses for each payment. Zcash uses zk-SNARKs to hide sender, receiver and amount. Confidential transactions hide amounts while still proving no coins were created. In enterprise chains, Fabric uses channels and private data collections. And trusted execution environments compute on secret data inside secure hardware.''',
     Tab(180, L(3) - 4, [440, 680, 420], 56, [['Technique', 'Idea', 'Used in']] + [list(r) for r in PRIV], color='blue', size=27),
     Stamp(1550, L(12), 'COMPARE', rot=-6))

p = page('Regulation, Law & the Quantum Threat', 27)
beat(p, '''Regulation, starting with India. Crypto is not legal tender in India, but it isn't banned either. Since April 2022, gains from virtual digital assets are taxed at a flat thirty percent, and losses can't be set off against other income. Since July 2022, there's a one percent T D S on transfers. Both rules are still in force after Budget 2026. Crypto exchanges must register with the Financial Intelligence Unit under the anti-money-laundering law, since March 2023. And the R B I runs the Digital Rupee.''',
     T(0, 'India', size=34, font='bold', color='red'),
     *Bul(1, '[h:30% tax] on gains from virtual digital assets (since Apr 2022); losses cannot be set off', size=30),
     *Bul(2, '[h:1% TDS] on transfers (since Jul 2022); both still in force after Budget 2026', size=30),
     *Bul(3, 'Exchanges register with [h:FIU-IND] under PMLA (since Mar 2023);  crypto is not legal tender', size=30),
     *Bul(4, 'RBI\'s [h:Digital Rupee (e₹)] is the official digital currency', size=30))
beat(p, '''Around the world: the European Union's MiCA regulation fully applies since the thirtieth of December 2024, licensing crypto companies and stablecoins. The U S approved spot Bitcoin E T Fs in January 2024 and passed a stablecoin law, the GENIUS Act, in July 2025. There's also a legal tension with privacy law: Europe's G D P R gives a right to be forgotten, but a blockchain can't forget. The solution, again: personal data off-chain, only hashes on-chain.''',
     T(6, 'World', size=34, font='bold', color='red'),
     *Bul(7, '[h:EU MiCA]: fully applies from 30 Dec 2024 (licences for crypto firms, stablecoin rules)', size=30),
     *Bul(8, '[h:USA]: spot Bitcoin ETFs (Jan 2024);  GENIUS Act stablecoin law (Jul 2025)', size=30),
     *Bul(9, '[h:GDPR] "right to be forgotten" vs immutability -> personal data off-chain, hash on-chain', size=30))
beat(p, '''And a future threat: quantum computers. Shor's algorithm, on a large enough quantum computer, could break elliptic-curve signatures, and recover private keys from public keys. Hashes are much safer, though Grover's algorithm weakens them a bit. In August 2024, the U S standards agency NIST published its first post-quantum cryptography standards, and blockchains are planning to migrate to them.''',
     T(11, '[h:Quantum threat]: Shor\'s algorithm could break ECDSA (recover private keys); hashes are safer (Grover only halves security)', size=28, color='black'),
     T(12, 'NIST post-quantum standards (FIPS 203, 204, 205; Aug 2024) -> blockchains plan to migrate', size=30, color='black'),
     Stamp(1580, L(5) - 10, 'UPDATED 2026', rot=-6))
