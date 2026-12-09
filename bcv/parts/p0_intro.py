# ===================================================================================== INTRO
p = page('Blockchain Technology', 0, kind='cover')
beat(p, '''Blockchain technology. The complete university syllabus, and real hands-on skills, in one video. This is two courses in one. For your semester exam, every unit is explained in simple words, with diagrams, comparisons, and full numericals: hashing, Merkle trees, R S A, elliptic curves, mining, the fifty-one percent attack, gas fees and more.''')
beat(p, '''And for your skills, you'll build a blockchain from scratch in Python, write smart contracts in Solidity, create your own token and N F T, and connect a web page to the blockchain with MetaMask. All the code was tested, and the link is in the description, along with a free P D F of these handwritten notes. Let's start.''')

p = page('The Syllabus Map', 0)
beat(p, '''Here's the plan. Unit one: what blockchain is, its structure, types, and the CAP theorem. Unit two: the cryptography behind it: hash functions, Merkle trees, R S A, elliptic curves, digital signatures and zero-knowledge proofs. Unit three: Bitcoin and consensus: transactions, mining, forks, attacks, wallets, and consensus algorithms like proof of stake, P B F T and Raft.''',
     Tab(180, 236, [190, 1370], 60, [
         ['Unit', 'Topics (chapter numbers)'],
         ['1', 'Introduction: why blockchain, block structure, types, features, CAP theorem (1-4)'],
         ['2', 'Cryptography: hashing, Merkle trees, RSA, ECC, ECDSA and addresses, zero-knowledge proofs (5-10)'],
         ['3', 'Bitcoin and consensus: UTXO, Script, mining, forks, attacks, wallets, BFT, PoS, PBFT, Raft (11-17)'],
         ['4', 'Ethereum and smart contracts: EVM, gas, smart contracts, DApps, DAOs, tokens, DeFi, NFTs (18-21)'],
         ['5', 'Permissioned blockchains: Hyperledger Fabric, transaction flow, Corda, Besu (22-24)'],
         ['6', 'Applications, scalability, Layer 2, security, privacy, regulation (25-27)'],
         ['Skills', 'Python blockchain · Solidity · ERC-20 token · NFT · Web3 DApp · roadmap (28-34)']],
         color='blue', size=27, fills={(7, 0): 'green', (7, 1): 'green'}))
beat(p, '''Unit four: Ethereum and smart contracts: accounts, the E V M, gas, DApps, DAOs, tokens, DeFi and NFTs. Unit five: permissioned blockchains, mainly Hyperledger Fabric. Unit six: applications, scalability, security and regulation. Then the skills block, chapters twenty-eight to thirty-four, where we code. And chapter thirty-five is a full revision for the exam.''',
     HL(184, 236 + 60 * 4 + 6, 182, 170, 'yellow'),
     T(13, 'Ch 35 = revision: all formulas + comparisons + most asked questions', size=32, color='black'),
     T(14, 'Tip: pause at each numerical and solve it first.  For skills, code along with us.', size=31, color='green'),
     Stamp(1550, L(13) - 10, 'EXAM + SKILLS', rot=-6))
