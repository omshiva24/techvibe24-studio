# ===================================================================================== CH 34: DEVELOPER ROADMAP
p = chapter(34, 'Chapter thirty-four. Your blockchain developer roadmap.')

p = page('Your Blockchain Developer Roadmap', 34)
RM = [('1. Foundations', 'cryptography, Bitcoin, Ethereum, consensus', 'this video ✓'), ('2. Programming', 'JavaScript / TypeScript, Python, Git + GitHub', 'any good course'),
      ('3. Solidity', 'types, inheritance, events, gas, patterns', 'Solidity docs, CryptoZombies'),
      ('4. Tools', 'Foundry, Hardhat, ethers.js / viem, React + wagmi', 'Foundry book, ethers docs'),
      ('5. Security', 'reentrancy, access control, oracles, MEV', 'Ethernaut, Damn Vulnerable DeFi, Slither'),
      ('6. Specialise', 'DeFi · L2 · ZK (Circom, Noir) · Fabric · smart accounts', 'pick one and go deep')]
beat(p, '''Where do you go from here? Here's a practical roadmap. Stage one, foundations: you've just done it. Stage two: get comfortable with JavaScript or TypeScript, Python, and Git. Stage three: go deep into Solidity with the official docs and Solidity by Example. Stage four: master the tools: Foundry, ethers or viem, and a React front end with wagmi.''',
     Tab(180, 236, [300, 720, 520], 58, [['Stage', 'Learn', 'Where']] + [list(r) for r in RM], color='blue', size=27, fills={(1, 2): 'green'}))
beat(p, '''Stage five is what separates good developers from great ones: security. Play Ethernaut and Damn Vulnerable DeFi, which are hacking games, and learn Slither. Stage six: specialise, in DeFi, layer two, zero-knowledge circuits, enterprise Fabric, or smart accounts. Throughout, build projects, deploy them on Sepolia, verify the code on Etherscan, and keep everything on GitHub with a clear readme.''',
     T(12, 'Always: [h:build -> deploy on Sepolia -> verify on Etherscan -> push to GitHub with a README + screenshots]', size=29, color='black'),
     T(13, 'Roles: smart contract developer · Web3 front-end developer · protocol engineer · security auditor', size=29, color='green'),
     T(14, 'Join hackathons (ETHGlobal, ETHIndia) and audit contests (Code4rena, Sherlock) to get noticed', size=29, color='green'),
     Stamp(1480, 110, 'CAREER', rot=-6))

p = page('Resume Project Ideas', 34)
PRJ = [('Certificate verification portal', 'ERC-721 soulbound + IPFS + DApp', 'ch 32-33', 'easy'), ('Python blockchain network', 'signatures, rewards, Flask API, longest chain', 'ch 28', 'medium'),
       ('Crowdfunding with refunds', 'payable, deadlines, refunds if the goal fails', 'ch 29', 'medium'), ('Multisig wallet', 'm-of-n approvals before sending ETH', 'ch 14, 29', 'medium'),
       ('Supply-chain tracker', 'roles, events, QR code page', 'ch 25, 33', 'medium'), ('Land registry on Fabric', 'chaincode (Go/JS), endorsement policy', 'ch 22-23', 'medium'),
       ('DAO with token voting', 'ERC-20 votes + Governor + timelock', 'ch 20-21', 'hard'), ('Mini DEX (AMM)', 'x · y = k pool, 0.3% fee, liquidity tokens', 'ch 21', 'hard')]
beat(p, '''Here are eight project ideas that look great on a resume, each built on a chapter of this video. Start with the certificate verification portal: you already have the contract and the DApp. Then upgrade the Python blockchain into a network. A crowdfunding contract with refunds, and a multisig wallet, are classic Solidity projects.''',
     Tab(180, 236, [470, 640, 200, 230], 56, [['Project', 'Skills', 'From', 'Level']] + [list(r) for r in PRJ[:4]], color='blue', size=27))
beat(p, '''Then the harder ones: a supply-chain tracker with a Q R code page, a land registry on Hyperledger Fabric for enterprise roles, a DAO with token voting and a timelock using OpenZeppelin's Governor, and finally a mini decentralized exchange using the x times y equals k formula. Two or three finished, tested, documented projects beat ten half-done ones.''',
     Tab(180, 236 + 5 * 56, [470, 640, 200, 230], 56, [list(r) for r in PRJ[4:]], color='blue', size=27, hdr=False),
     T(12, '[h:2-3 finished, tested, documented projects] beat 10 half-done ones', size=31, color='black'),
     Stamp(1480, 110, 'PORTFOLIO', rot=-6))

p = page('Best Free Resources', 34)
RES = [('Bitcoin whitepaper', 'bitcoin.org/bitcoin.pdf (9 pages, read it!)'), ('Ethereum developer docs', 'ethereum.org/developers'), ('Solidity docs', 'docs.soliditylang.org'),
       ('OpenZeppelin docs + Wizard', 'docs.openzeppelin.com'), ('Foundry book', 'getfoundry.sh'), ('Remix IDE', 'remix.ethereum.org'),
       ('Hyperledger Fabric docs', 'hyperledger-fabric.readthedocs.io'), ('Security games', 'ethernaut.openzeppelin.com · damnvulnerabledefi.xyz'),
       ('Free books', 'Mastering Bitcoin, Mastering Ethereum (free on GitHub)'), ('Textbooks for exams', 'Bashir: Mastering Blockchain; Narayanan et al.: Bitcoin and Cryptocurrency Technologies')]
beat(p, '''And the best free resources, all official. Read the Bitcoin whitepaper: it's only nine pages, and you now understand every part of it. The Ethereum developer docs, the Solidity docs, OpenZeppelin's docs and contract wizard, the Foundry book, Remix, and the Hyperledger Fabric docs. For security practice, Ethernaut and Damn Vulnerable DeFi. Mastering Bitcoin and Mastering Ethereum are free on GitHub. And for exams, the standard textbooks are Imran Bashir's Mastering Blockchain, and Bitcoin and Cryptocurrency Technologies from Princeton.''',
     Tab(180, 236, [460, 1080], 54, [['Resource', 'Where']] + [list(r) for r in RES], color='blue', size=27, fills={(1, 1): 'yellow'}),
     Stamp(1480, 110, 'BOOKMARK', rot=-6))

# ===================================================================================== CH 35: REVISION
p = chapter(35, 'Chapter thirty-five. Revision and exam questions. Pause and revise.')

p = page('Formula Sheet (1): Crypto & Bitcoin', 35)
F1 = ['Merkle proof size = ⌈log₂ n⌉ hashes   (n = 10⁶ -> 20 hashes = 640 bytes)', 'Collision search ≈ 2^(bits/2)   (SHA-256 -> 2¹²⁸)',
      'RSA:  n = pq,  φ = (p-1)(q-1),  d = e⁻¹ mod φ,  c = mᵉ mod n,  m = cᵈ mod n', 'EC doubling:  λ = (3x² + a) / 2y;   addition:  λ = (y₂ - y₁) / (x₂ - x₁)',
      'EC point:  x₃ = λ² - x₁ - x₂,   y₃ = λ(x₁ - x₃) - y₁   (all mod p)', 'ECDSA sign:  r = (kG).x mod n,   s = k⁻¹ (z + r·d) mod n',
      'ECDSA verify:  w = s⁻¹,  u₁ = zw,  u₂ = rw,  X = u₁G + u₂Q,  valid if X.x = r', 'PoW: expected tries = 16ᵏ for k leading hex zeros',
      'Difficulty:  new = old × 14 days / actual days   (max ×4 or ÷4)', 'Supply = Σ 210,000 × 50 / 2ⁱ ≈ 21 million BTC;   TPS = (block size / tx size) / block time']
beat(p, '''Revision time. Pause the video on these formula pages, and try to recall where each one came from. Page one: crypto and Bitcoin. The Merkle proof size, collision resistance, R S A, the elliptic curve formulas for doubling and addition, E C D S A signing and verification, proof of work tries, difficulty adjustment, total supply, and transactions per second.''',
     *[T(i, f'{i + 1}. {f}', size=29, color='black' if i % 2 == 0 else 'blue') for i, f in enumerate(F1)],
     Stamp(1480, 110, 'FORMULAS', rot=-6))

p = page('Formula Sheet (2): Consensus, Ethereum & DeFi', 35)
F2 = ['Double spend:  P = 1 - Σₖ₌₀ᶻ (λᵏ e⁻λ / k!) (1 - (q/p)ᶻ⁻ᵏ),   λ = z q / p', 'BFT:  n ≥ 3f + 1,  quorum 2f + 1;     CFT (Raft):  n ≥ 2f + 1,  majority ⌊n/2⌋ + 1',
      'PBFT messages:  (n-1) + (n-1)² + n(n-1)  ->  O(n²)', 'PoS:  P(chosen) = your stake / total stake;   epoch = 32 × 12 s = 6.4 min',
      'Gas fee = gas used × (base fee + tip);   burned = gas used × base fee', 'Next base fee = base × (1 + (used - target) / target / 8)   (±12.5% max)',
      'AMM:  x · y = k;   out = y - k / (x + dx·(1 - fee))', 'Seed phrase:  bits = 11 × words = entropy + entropy / 32',
      'Lightning:  any number of payments -> 2 on-chain transactions (open + close)', 'Token units = amount × 10^decimals  (decimals = 18)']
beat(p, '''Page two: consensus, Ethereum and DeFi. Nakamoto's double spend probability. B F T and C F T quorum rules. P B F T message count. Proof of stake selection and epoch time. The E I P 1559 fee, and the base fee update rule. The A M M formula. Seed phrase bits. Lightning's two on-chain transactions. And token units. If you can do the numericals in this video, you can do any numerical in your exam.''',
     *[T(i, f'{i + 1}. {f}', size=29, color='black' if i % 2 == 0 else 'blue') for i, f in enumerate(F2)],
     Stamp(1480, 110, 'FORMULAS', rot=-6))

p = page('Key Numbers to Remember', 35)
KN = [('Block time', '≈ 10 min', 'Slot / epoch', '12 s / 32 slots (6.4 min)'), ('Block header', '80 bytes', 'Finality', '2 epochs ≈ 12.8 min'),
      ('Difficulty period', '2016 blocks (≈ 2 weeks)', 'Validator stake', '32 ETH (max 2048)'), ('Halving', 'every 210,000 blocks (≈ 4 yr)', '1 ETH', '10¹⁸ wei;  1 gwei = 10⁹ wei'),
      ('Block reward', '3.125 BTC (since Apr 2024)', 'Plain transfer', '21,000 gas'), ('Max supply', '21 million BTC', 'Address', '20 bytes (0x + 40 hex)'),
      ('1 BTC', '10⁸ satoshi', 'Function selector', '4 bytes of Keccak-256'), ('Confirmations', '6 (≈ 1 hour)', 'Chain IDs', '1 mainnet, 11155111 Sepolia'),
      ('Coinbase maturity', '100 blocks', 'Hash / curve', 'Keccak-256 / secp256k1')]
beat(p, '''And the key numbers, Bitcoin on the left, Ethereum on the right. Bitcoin: ten-minute blocks, eighty-byte headers, difficulty every two thousand sixteen blocks, halving every two hundred ten thousand, a reward of three point one two five, twenty-one million maximum, a hundred million satoshis per Bitcoin, six confirmations, and coinbase maturity of a hundred blocks. Ethereum: twelve-second slots, thirty-two slot epochs, finality in about thirteen minutes, thirty-two E T H to stake, ten to the eighteen wei per ether, twenty-one thousand gas per transfer, twenty-byte addresses, four-byte selectors, and Sepolia's chain I D.''',
     Tab(180, 236, [330, 470, 330, 410], 60, [['Bitcoin', '', 'Ethereum', '']] + [list(r) for r in KN], color='blue', size=27,
         fills={(0, 0): 'yellow', (0, 1): 'yellow', (0, 2): 'sky', (0, 3): 'sky'}),
     Stamp(1480, 110, 'MEMORISE', rot=-6))

p = page('All Comparisons at a Glance', 35)
CMP = [('Public vs private vs consortium', '3'), ('Permissionless vs permissioned', '3'), ('Blockchain vs DLT', '3'), ('Blockchain vs database', '4'), ('Symmetric vs asymmetric', '7'),
       ('RSA vs ECC', '8'), ('zk-SNARK vs zk-STARK', '10'), ('UTXO vs account model', '11'), ('Soft fork vs hard fork', '13'), ('Hot vs cold, custodial vs not', '14'),
       ('CFT vs BFT', '15'), ('Probabilistic vs deterministic finality', '15'), ('PoW vs PoS', '16'), ('PoW vs PoS vs PBFT vs Raft', '17'), ('Bitcoin vs Ethereum', '18'),
       ('EOA vs contract account', '18'), ('Normal app vs DApp', '20'), ('ERC-20 vs ERC-721 vs ERC-1155', '21'), ('Fabric vs Ethereum', '23'), ('Optimistic vs ZK rollups', '26')]
beat(p, '''Comparisons are the most common exam questions, so here's every comparison in this video, with its chapter number. Use the chapters in the description to jump straight to any of them. In the exam, always answer a comparison as a table, with at least five rows: it's faster to write, easier to mark, and examiners love it.''',
     Tab(180, 236, [560, 150, 560, 150], 54, [['Comparison', 'Ch', 'Comparison', 'Ch']] + [[*CMP[i], *CMP[i + 10]] for i in range(10)], color='blue', size=26),
     T(14, 'Exam tip: answer every comparison as a [h:table with 5+ rows]', size=31, color='green'),
     Stamp(1480, 110, 'COMPARE', rot=-6))

p = page('Most Asked: Short Answers (2 marks)', 35)
SQ = [('What is a blockchain?', 'a shared, append-only ledger of hash-linked blocks, kept by a P2P network'), ('What is a nonce?', 'number miners change to make the block hash meet the target'),
      ('What is a Merkle root?', 'one hash summarising all transactions of a block'), ('What is a 51% attack?', 'majority hash power rewrites recent history / double spends'),
      ('What is gas?', 'unit of computation in Ethereum; fee = gas × price'), ('What is a smart contract?', 'program on a blockchain that runs automatically'),
      ('What is a DApp?', 'app whose back end is a smart contract'), ('What is a DAO?', 'organisation run by smart contracts + token voting'),
      ('Define double spending', 'spending the same digital coin twice'), ('What is chaincode?', 'a smart contract in Hyperledger Fabric'),
      ('What is an oracle?', 'service that brings outside data on-chain'), ('What is a soft fork?', 'backward-compatible tightening of the rules')]
beat(p, '''Here are the most asked two-mark questions, with model one-line answers. What is a blockchain? What is a nonce? A Merkle root? A fifty-one percent attack? Gas? A smart contract? A DApp? A DAO? Double spending? Chaincode? An oracle? A soft fork? Pause here and say each answer out loud before reading it. That's active recall, and it's the fastest way to remember.''',
     Tab(180, 236, [470, 1070], 56, [['Question', 'Model answer (one line)']] + [list(r) for r in SQ], color='blue', size=26),
     Stamp(1480, 110, 'MOST ASKED', rot=-6))

p = page('Most Asked: Long Answers (10-16 marks)', 35)
LQ = [('Explain the structure of a block and how blocks form an immutable chain', '2'), ('Explain Merkle trees with an example; how does SPV use them?', '6'),
      ('Explain RSA / ECDSA with a numerical example', '7-9'), ('Explain proof of work; difficulty adjustment and halving', '12'),
      ('Explain the Byzantine generals problem; derive n ≥ 3f + 1', '15'), ('Compare PoW, PoS, PBFT and Raft', '16-17'),
      ('Explain Ethereum architecture, the EVM and gas (EIP-1559 numerical)', '18-19'), ('Explain Hyperledger Fabric architecture and transaction flow', '22-23'),
      ('Explain blockchain applications in any two domains', '25'), ('Explain scalability solutions: Lightning, rollups, sharding', '26')]
beat(p, '''And the most asked long questions, each with the chapter to revise. Block structure and immutability. Merkle trees and S P V. R S A and E C D S A numericals. Proof of work. Byzantine generals. Comparing consensus algorithms. Ethereum, the E V M and gas. Fabric architecture and transaction flow. Applications. And scalability.''',
     Tab(180, 236, [1340, 200], 52, [['Question', 'Chapter']] + [list(r) for r in LQ], color='blue', size=26))
beat(p, '''How to write a top-scoring long answer: start with a one-line definition. Draw a neat, labelled diagram, which is worth marks on its own. Explain in numbered points, not a wall of text. Add an example or a numerical. List advantages and limitations. And finish with a one-line conclusion. Follow this and you'll write better answers than most of your class.''',
     Card(L(12) + 4, ['definition -> diagram -> numbered points -> example / numerical -> pros & cons -> conclusion'], 'the 6-step answer format', size=26, gap=46,
          fill='green', color='green', lab_color='green'),
     Stamp(1480, 110, 'MOST ASKED', rot=-6))

p = page('You Did It!', 35)
beat(p, '''And that's the complete course. You've covered the whole blockchain syllabus: cryptography, Bitcoin, consensus, Ethereum and smart contracts, Hyperledger Fabric, applications, scalability and security, with real numericals. And you've built real things: a blockchain in Python, Solidity contracts with tests, a token, an N F T certificate, and a working DApp.''',
     T(0, 'You learned', size=36, font='bold', color='green'),
     T(1, '6 units: cryptography · Bitcoin · consensus · Ethereum · Fabric · applications, scaling, security', x=200, size=30, color='black'),
     T(2, '25+ numericals: hashes, Merkle proofs, RSA, ECC, ECDSA, PoW, 51%, gas, AMM, Lightning, ...', x=200, size=30, color='black'),
     T(4, 'You built', size=36, font='bold', color='green'),
     T(5, 'a Python blockchain · Solidity contracts + 14 tests · an ERC-20 token · a soulbound NFT · a MetaMask DApp', x=200, size=30, color='black'))
beat(p, '''The notes P D F and all the tested code are linked in the description. If this helped, please like, subscribe to TechVibe twenty-four, and share it with your classmates before the exam. Tell me in the comments which project you're going to build, and which subject you want next. All the best for your exams, and keep building.''',
     Box(180, L(8) - 42, 1540, 190, None, 'blue', fill='sky'),
     T(8, '[k:Notes PDF + tested code: links in the description]', x=220, size=32, color='black'),
     T(9, 'Like · Subscribe to @TECHVIBE24 · Share with your classmates', x=220, size=32, color='blue'),
     T(10, 'Comment: which project will you build? Which subject next?', x=220, size=32, color='blue'),
     T(13, 'All the best for your exams, and keep building!', size=36, font='bold', color='red'),
     Stamp(1480, 110, 'THE END', rot=-6))
