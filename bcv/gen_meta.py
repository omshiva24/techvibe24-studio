'''YouTube chapters + English subtitles (SRT) from the final timeline.   python bcv/gen_meta.py OUT_DIR'''
import json, os, re, sys, textwrap
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
tl = json.load(open(f'{HERE}/build/tl.json'))
def ts(t): return '%d:%02d:%02d' % (t // 3600, t % 3600 // 60, t % 60) if t >= 3600 else '%d:%02d' % (t // 60, t % 60)
chap = ['0:00 Introduction and syllabus map']; LAST = [0]
for pg in tl['pages']:
    if pg['kind'] == 'chapter': chap.append(f"{ts(int(pg['t0']))} Ch {pg['num']}: {pg['title']}"); LAST[0] = pg['t0']
    NUM = {'The Double-Spending Problem': 'Double-spending problem', 'Structure of a Block': 'Block structure (80-byte header)', 'Centralized vs Decentralized vs Distributed': 'Centralized vs decentralized vs distributed', 'Types of Blockchain': 'Public vs private vs consortium', 'The CAP Theorem and Blockchain': 'CAP theorem', 'Blockchain vs Traditional Database': 'Blockchain vs database', 'SHA-256 & the Avalanche Effect: Numerical': 'SHA-256 avalanche numerical', 'Build a Merkle Tree: Numerical': 'Merkle tree numerical', 'Merkle Proof: Numerical': 'Merkle proof and SPV numerical', 'RSA: Numerical': 'RSA numerical', 'Digital Signatures': 'Digital signatures', 'Point Doubling & Addition: Numerical': 'ECC point doubling numerical', 'ECDSA Signing: Numerical': 'ECDSA sign and verify numerical', 'A Real Ethereum Address: Numerical': 'Ethereum address numerical', 'Zero-Knowledge Proofs': 'Zero-knowledge proofs', 'Inputs, Outputs and Change: Numerical': 'UTXO change and fee numerical', 'Bitcoin Script: Locking and Unlocking': 'Bitcoin Script (P2PKH)', 'Proof of Work: Numerical': 'Proof of work nonce numerical', 'Difficulty Adjustment & Halving: Numerical': 'Difficulty and halving numerical', 'Forks: Temporary, Soft and Hard': 'Soft fork vs hard fork', 'Double Spend & the 51% Attack: Numerical': '51% attack probability numerical', 'Seed Phrases & HD Wallets: Numerical': 'Seed phrase and HD wallet numerical', 'The Byzantine Generals Problem: Numerical': 'Byzantine generals numerical', 'Proof of Stake: Numerical': 'Proof of stake numerical', 'PBFT: Three Phases': 'PBFT three phases', 'Raft Consensus': 'Raft consensus', 'Consensus Comparison': 'PoW vs PoS vs PBFT vs Raft', 'The EVM, Transactions & Calldata: Numerical': 'EVM and calldata numerical', 'Bitcoin vs Ethereum': 'Bitcoin vs Ethereum', 'EIP-1559 Transaction Fee: Numerical': 'Gas fee (EIP-1559) numerical', 'DAOs: Decentralized Autonomous Organizations': 'DAOs', 'DeFi & the AMM Formula: Numerical': 'DeFi AMM numerical', 'NFTs: Non-Fungible Tokens': 'NFTs', 'Execute, Order, Validate': 'Fabric transaction flow', 'Endorsement Policies & MVCC: Numerical': 'Endorsement policy and MVCC numerical', 'Fabric vs Ethereum': 'Fabric vs Ethereum', 'Do You Need a Blockchain? (Decision Chart)': 'Do you need a blockchain?', 'The Trilemma & TPS: Numerical': 'Trilemma and TPS numerical', 'Layer 1 vs Layer 2 Solutions': 'Optimistic vs ZK rollups', 'Lightning Network: Numerical': 'Lightning Network numerical', 'Smart Contract Vulnerabilities': 'Smart contract vulnerabilities', 'Regulation, Law & the Quantum Threat': 'Regulation (India + world), quantum threat', 'Python 5: Run It & Try to Cheat': 'Run it and try to cheat', 'Remix Step by Step': 'Remix step by step', 'Code: Bank.sol (Payable & Safe Withdraw)': 'Bank contract, safe withdraw', 'Testing with Foundry': 'Testing with Foundry', 'Hack Lab: Recreating The DAO Attack': 'Reentrancy hack lab', 'Deploy & Use Your Token': 'Deploy and use your token', 'Metadata, IPFS & Issuing a Certificate': 'IPFS metadata, issuing', 'Run the DApp: Step by Step': 'Run the DApp', 'Resume Project Ideas': 'Resume project ideas', 'Formula Sheet (1): Crypto & Bitcoin': 'Formula sheet', 'Key Numbers to Remember': 'Key numbers', 'All Comparisons at a Glance': 'All comparisons', 'Most Asked: Short Answers (2 marks)': 'Most asked 2-mark questions', 'Most Asked: Long Answers (10-16 marks)': 'Most asked long questions'}
    if pg['kind'] == 'page' and pg['title'] in NUM and pg['t0'] - LAST[0] >= 12:      # YouTube rejects < and > in descriptions, so no '->' here
        chap.append(f"{ts(int(pg['t0']))}   • {NUM[pg['title']]}"); LAST[0] = pg['t0']
open(f'{OUT}/chapters.txt', 'w').write('\n'.join(chap) + '\n')
def srt_t(t): ms = int(round(t * 1000)); return '%02d:%02d:%02d,%03d' % (ms // 3600000, ms % 3600000 // 60000, ms % 60000 // 1000, ms % 1000)
subs = []
for pg in tl['pages']:
    for b in pg['beats']:
        sents = [s.strip() for s in re.split(r'(?<=[.!?])\s+', b['say']) if s.strip()]
        tot = sum(len(s) for s in sents); t = b['t0']
        for s in sents:
            d = b['d'] * len(s) / tot
            chunks = textwrap.wrap(s, 84) or [s]; per = d / len(chunks)
            for c in chunks:
                subs.append((t, t + per, '\n'.join(textwrap.wrap(c, 42)))); t += per
with open(f'{OUT}/Blockchain_Technology_English.srt', 'w') as f:
    for i, (a, b, s) in enumerate(subs, 1): f.write(f'{i}\n{srt_t(a)} --> {srt_t(b)}\n{s}\n\n')
print('\n'.join(chap)); print('subtitles', len(subs))
