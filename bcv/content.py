'''Blockchain Technology one-shot: narration beats + handwritten note elements.
Standard university syllabus (6 units) + 4 hands-on skill tracks. Every number comes from bc_numericals.py; all code is in code/ and is tested.
Chapters live in parts/*.py (run in this namespace, in order).
Markup inside text: [r:red] [g:green] [k:black] [h:yellow highlight] [p:pink highlight]'''
import os, json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from bc_numericals import *

PAGES = []
import re
SPEAK = {'SimpleStorage': 'Simple Storage', 'NumberChanged': 'Number Changed', 'CorDapps': 'Cor-dapps', 'CouchDB': 'Couch D B', 'LevelDB': 'Level D B', 'AES': 'A E S', 'SHA-256': 'sha 256', 'SHA256': 'sha 256', 'ECDSA': 'E C D S A', 'ECC': 'E C C', 'RSA': 'R S A', 'UTXOs': 'U T X Os', 'UTXO': 'U T X O', 'PBFT': 'P B F T', 'BFT': 'B F T', 'CFT': 'C F T',
         'EVM': 'E V M', 'EOA': 'E O A', 'EOAs': 'E O As', 'ERC-20': 'E R C 20', 'ERC-721': 'E R C 721', 'ERC-1155': 'E R C 1155', 'ERC-4337': 'E R C 4337', 'EIP-1559': 'E I P 1559',
         'EIP-4844': 'E I P 4844', 'EIP': 'E I P', 'EIPs': 'E I Ps', 'NFT': 'N F T', 'NFTs': 'N F Ts', 'DAO': 'D A O', 'DAOs': 'D A Os', 'DApp': 'dap', 'DApps': 'daps', 'DeFi': 'dee fye', 'MEV': 'M E V',
         'ZKP': 'Z K P', 'zk-SNARK': 'Z K snark', 'zk-SNARKs': 'Z K snarks', 'zk-STARK': 'Z K stark', 'zk-STARKs': 'Z K starks', 'SPV': 'S P V', 'P2P': 'peer to peer', 'P2PKH': 'P 2 P K H',
         'HD': 'H D', 'BIP39': 'B I P 39', 'BIP32': 'B I P 32', 'BIP44': 'B I P 44', 'CBDC': 'C B D C', 'CBDCs': 'C B D Cs', 'TDS': 'T D S', 'KYC': 'K Y C', 'AML': 'A M L', 'IPFS': 'I P F S',
         'ABI': 'A B I', 'MSP': 'M S P', 'MVCC': 'M V C C', 'TPS': 'T P S', 'AMM': 'A M M', 'AMMs': 'A M Ms', 'DEX': 'dex', 'ETH': 'E T H', 'BTC': 'B T C', 'RPC': 'R P C', 'IDE': 'I D E',
         'SSI': 'S S I', 'DIDs': 'D I Ds', 'IoT': 'I o T', 'API': 'A P I', 'TVT': 'T V T', 'TVC': 'T V C', 'FLP': 'F L P', 'SGX': 'S G X', 'PoW': 'proof of work', 'PoS': 'proof of stake',
         'DPoS': 'delegated proof of stake', 'PoA': 'proof of authority', 'PoET': 'proof of elapsed time', 'PoB': 'proof of burn', 'DLT': 'D L T', 'CA': 'C A', 'ID': 'I D', 'RAM': 'ram',
         'ePBS': 'E P B S', 'L2': 'layer 2', 'L1': 'layer 1', 'MPT': 'M P T', 'RIPEMD-160': 'ripe M D 160', 'Base58Check': 'base 58 check', 'secp256k1': 'sec P 256 K 1', 'gwei': 'gway',
         'USDC': 'U S D C', 'USDT': 'U S D T', 'OZ': 'open zeppelin', 'CEI': 'C E I', 'JSON': 'jason', 'URI': 'U R I', 'SBT': 'S B T', 'SBTs': 'S B Ts', 'CLI': 'C L I', 'VM': 'V M',
         'BPO': 'B P O', 'PeerDAS': 'peer das', 'SmartBFT': 'smart B F T', 'IBM': 'I B M', 'RBI': 'R B I', 'NPCI': 'N P C I', 'UPI': 'U P I', 'GPU': 'G P U', 'GPUs': 'G P Us',
         'ASIC': 'ay sick', 'ASICs': 'ay sicks', 'CPU': 'C P U', 'TLS': 'T L S', 'HTTP': 'H T T P', 'HTML': 'H T M L', 'ATM': 'A T M'}
def L(n): return 222 + 54 * n            # baseline of ruled line n (0..14)
def page(title, ch, kind='page', **kw): p = dict(kind=kind, title=title, ch=ch, beats=[], **kw); PAGES.append(p); return p
def beat(p, say, *els):
    flat = []
    for e in els:
        if isinstance(e, list): flat += e
        elif e: flat.append(e)
    for a, b in SPEAK.items(): say = re.sub(r'\b' + re.escape(a) + r'\b', b, say)
    p['beats'].append({'say': ' '.join(say.split()), 'els': flat})
def T(n, s, x=180, size=38, font='body', color='blue', y=None): return dict(t='text', x=int(round(x)), y=int(round(L(n) if y is None else y)), s=s, size=size, font=font, color=color)
def S(n, s, x=180, color='black', size=42, y=None): return T(n, s, x, size, 'bold', color, y)
def Box(x, y, w, h, label=None, color='black', size=32, fill=None, lc=None): return dict(t='rect', x=round(x), y=round(y), w=round(w), h=round(h), label=label, color=color, size=size, fill=fill, lc=lc or color)
def Ell(x, y, w, h, label=None, color='black', size=32, fill=None, lc=None): return dict(t='ellipse', x=round(x), y=round(y), w=round(w), h=round(h), label=label, color=color, size=size, fill=fill, lc=lc or color)
def Arr(x1, y1, x2, y2, color='black', label=None, lx=0, ly=-14, curve=0, head=True, size=28, both=False, lc=None): return dict(t='arrow', p1=(round(x1), round(y1)), p2=(round(x2), round(y2)), color=color, label=label, lx=round(lx), ly=round(ly), curve=curve, head=head, size=size, both=both, lc=lc or color)
def Ln(pts, color='black', w=4): return dict(t='line', pts=[(round(a), round(b)) for a, b in pts], color=color, w=w)
def Tab(x, y, cw, rh, rows, color='black', size=30, hdr=True, order='row', colors=None, fills=None): return dict(t='table', x=x, y=y, cw=cw, rh=rh, rows=[[str(c) for c in r] for r in rows], color=color, size=size, hdr=hdr, order=order, colors={f'{r},{c}': v for (r, c), v in (colors or {}).items()}, fills={f'{r},{c}': v for (r, c), v in (fills or {}).items()})
def Stamp(x, y, text='IMP!', color='red', rot=-8, size=34): return dict(t='stamp', x=x, y=y, text=text, color=color, rot=rot, size=size)
def M(x, y, s, size=30, color='black'): return T(0, s, x=x, y=y, size=size, font='mono', color=color)
def HL(x, y, w, h, color='yellow'): return dict(t='hl', x=round(x), y=round(y), w=round(w), h=round(h), color=color)
def Mat(x, y, rows, cw=110, rh=50, size=28, bar=None, color='black', colors=None, fills=None):
    '''matrix as a table without a header row; bar = column index after which a red | is drawn'''
    out = [Tab(x, y, [cw] * len(rows[0]), rh, rows, color=color, size=size, hdr=False, colors=colors, fills=fills)]
    if bar is not None: out.append(Ln([(x + cw * (bar + 1), y - 6), (x + cw * (bar + 1), y + rh * len(rows) + 6)], 'red', 5))
    return out
def Cells(x, y, vals, cw=64, h=56, size=28, colors=None, fills=None, color='black'):
    return Tab(x, y, [cw] * len(vals), h, [[str(v) for v in vals]], size=size, hdr=False, colors={(0, c): v for c, v in (colors or {}).items()}, fills={(0, c): v for c, v in (fills or {}).items()}, color=color)
def Node(p, name, color='blue', r=32, size=26, fill=None): return Ell(p[0] - r, p[1] - r, 2 * r, 2 * r, str(name), color=color, size=size, fill=fill)
def WEdge(a, b, w=None, color='black', r=32, side=1, size=26, off=22, width=4, at=.5):
    (x1, y1), (x2, y2) = a, b; d = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / d, (y2 - y1) / d; nx, ny = -uy, ux
    if ny > 0 or (abs(ny) < 1e-9 and nx < 0): nx, ny = -nx, -ny
    nx, ny = nx * side, ny * side; mx, my = x1 + (x2 - x1) * at + nx * off, y1 + (y2 - y1) * at + ny * off
    out = [Ln([(x1 + ux * r, y1 + uy * r), (x2 - ux * r, y2 - uy * r)], color, width)]
    if w is not None: out.append(T(0, str(w), x=mx - size * .3 * len(str(w)), y=my + size * .35, size=size, color='red'))
    return out
def board(x, y, sol, n=4, cs=62, marks=None):
    '''n x n chess board; sol = list of columns (1-based) per row, may be partial; marks = {(r, c): 'x'} for failed squares'''
    out = [Box(x + c * cs, y + r * cs, cs, cs, None, 'black', fill=('grey' if (r + c) % 2 else None)) for r in range(n) for c in range(n)]
    out += [T(0, 'Q', x=x + (col - 1) * cs + cs * .29, y=y + r * cs + cs * .74, size=int(cs * .58), font='bold', color='red') for r, col in enumerate(sol)]
    out += [T(0, 'x', x=x + (c - 1) * cs + cs * .34, y=y + (r - 1) * cs + cs * .7, size=int(cs * .5), color='grey') for (r, c) in (marks or {})]
    return out
def Card(top, lines, label=None, x=180, w=1540, size=27, gap=44, fill='sky', color='blue', lab_color='red'):
    '''card with monospace lines (pseudocode)'''
    assert all(len(s) <= int(w / (size * .6)) - 2 for s in lines), [s for s in lines if len(s) > int(w / (size * .6)) - 2]
    h = 26 + gap * len(lines)
    return ([T(0, label, x=x, y=top - 12, size=26, font='bold', color=lab_color)] if label else []) + \
           [Box(x, top, w, h, None, color, fill=fill), *[M(x + 26, top + gap * (i + 1) - 4, s, size, 'black') for i, s in enumerate(lines)]]
def Code(top, lines, label=None, **kw):
    kw.setdefault('fill', 'grey'); kw.setdefault('color', 'black'); kw.setdefault('lab_color', 'green')
    return Card(top, lines, label, **kw)
def Flow(x, y, labels, w=300, h=70, gap=60, color='blue', size=30, fill=None):
    out = []
    for i, lab in enumerate(labels):
        bx = x + i * (w + gap); out.append(Box(bx, y, w, h, lab, color, size=size, fill=fill))
        if i: out.append(Arr(bx - gap + 6, y + h / 2, bx - 6, y + h / 2, 'black'))
    return out
def Gantt(x, y, u, h, segs, color='blue', size=30): return dict(t='gantt', x=x, y=y, u=u, h=h, segs=segs, color=color, size=size)
def Bul(n, s, x=200, size=34, color='blue', dot='black'): return [T(n, '•', x=x, size=size, color=dot), T(n, s, x=x + 34, size=size, color=color)]
def fmt(v):
    if v == INF: return '∞'
    if isinstance(v, float): return f'{v:g}'
    return str(v)

def Poly(pts, color='black', w=4): return Ln(pts, color, w)
def Swatch(x, y, w, h, hexcol, label=None, size=26): return Box(x, y, w, h, label, 'black', size=size, fill=hexcol)
def mapper(ox, oy, sx, sy=None):
    sy = sx if sy is None else sy
    return lambda x, y: (ox + x * sx, oy - y * sy)
def Axes(f, xr, yr, color='grey', ticks=True, size=22, step=1):
    (xa, xb), (ya, yb) = xr, yr
    out = [Arr(*f(xa, 0), *f(xb, 0), color), Arr(*f(0, ya), *f(0, yb), color)]
    if ticks:
        out += [T(0, str(v), x=f(v, 0)[0] - 6, y=f(v, 0)[1] + 26, size=size, color='grey') for v in range(int(xa) + 1, int(xb), step) if v]
        out += [T(0, str(v), x=f(0, v)[0] - 30, y=f(0, v)[1] + 8, size=size, color='grey') for v in range(int(ya) + 1, int(yb), step) if v]
    return out
def PixGrid(x0, y0, cell, xr, yr, pix=(), fill='sky', line=None, num=True, size=22, every=1):
    """pixel grid; integer pixel (x, y) is a cell centred on that coordinate; y grows upwards"""
    (xa, xb), (ya, yb) = xr, yr
    cx = lambda x: x0 + (x - xa) * cell + cell / 2; cy = lambda y: y0 + (yb - y) * cell + cell / 2
    out = [Ln([(x0 + k * cell, y0), (x0 + k * cell, y0 + (yb - ya + 1) * cell)], 'grey', 1) for k in range(xb - xa + 2)]
    out += [Ln([(x0, y0 + k * cell), (x0 + (xb - xa + 1) * cell, y0 + k * cell)], 'grey', 1) for k in range(yb - ya + 2)]
    if num:
        out += [T(0, str(x), x=cx(x) - 7 * len(str(x)), y=y0 + (yb - ya + 1) * cell + 26, size=size, color='grey') for x in range(xa, xb + 1, every)]
        out += [T(0, str(y), x=x0 - 14 - 12 * len(str(y)), y=cy(y) + 8, size=size, color='grey') for y in range(ya, yb + 1, every)]
    out += [HL(cx(x) - cell / 2 + 2, cy(y) - cell / 2 + 2, cell - 4, cell - 4, fill) for x, y in pix]
    if line: out.append(Ln([(cx(line[0]), cy(line[1])), (cx(line[2]), cy(line[3]))], 'red', 3))
    return out, cx, cy

def CodeFile(top, path, start=1, end=None, label=None, size=24, gap=36, **kw):
    '''show lines start..end (1-based, inclusive) of a real, tested file in code/'''
    lines = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'code', path)).read().rstrip('\n').split('\n')
    sel = [l.rstrip() for l in lines[start - 1:end]]
    return Code(top, sel, label or f'{path}  (lines {start}-{end or len(lines)})', size=size, gap=gap, **kw)
def Out(top, lines, label='output', size=24, gap=36, **kw):
    kw.setdefault('fill', 'sky'); kw.setdefault('color', 'blue')
    return Card(top, lines, label, size=size, gap=gap, lab_color='blue', **kw)
def H(s, n=8): return s[:n] + '…'
def HLc(top, gap, i0, n, w=1400, color='yellow'): return HL(180, top + gap * i0 + 6, w, gap * n, color)   # highlight code lines i0..i0+n-1 of a Card
CHAPTERS = [
 (1, 'Why Blockchain?', ['The trust problem', 'Double spending', 'History: DigiCash to Bitcoin'], 4),
 (2, 'Blockchain Basics', ['Structure of a block', 'Chain and immutability', 'Distributed ledger, nodes'], 4),
 (3, 'Types of Blockchain', ['Public, private, consortium, hybrid', 'Permissioned vs permissionless', 'Blockchain 1.0, 2.0, 3.0'], 3),
 (4, 'Features, Limits & CAP Theorem', ['Features and benefits', 'Limitations', 'CAP theorem'], 3),
 (5, 'Hash Functions', ['Properties', 'SHA-256 numerical', 'Avalanche effect numerical'], 4),
 (6, 'Merkle Trees', ['Build a Merkle tree numerical', 'Merkle proof numerical', 'SPV, Patricia tries'], 5),
 (7, 'Public-Key Cryptography & RSA', ['Symmetric vs asymmetric', 'RSA numerical', 'Digital signatures'], 4),
 (8, 'Elliptic Curve Cryptography', ['Elliptic curves', 'Point doubling numerical', 'secp256k1'], 5),
 (9, 'ECDSA, Keys & Addresses', ['ECDSA numerical', 'Bitcoin and Ethereum addresses', 'Real address numerical'], 5),
 (10, 'Zero-Knowledge Proofs', ['The idea', 'zk-SNARKs vs zk-STARKs', 'Uses'], 3),
 (11, 'Bitcoin Transactions & UTXO', ['UTXO numerical', 'Bitcoin Script numerical', 'Transaction life cycle'], 4),
 (12, 'Mining & Proof of Work', ['Nonce numerical', 'Difficulty numerical', 'Halving and 21 million numerical'], 5),
 (13, 'Forks, Double Spending & Attacks', ['Longest chain', 'Soft vs hard forks', '51% attack numerical'], 4),
 (14, 'Wallets', ['Hot vs cold, custodial', 'HD wallets, seed phrase numerical', 'Keeping keys safe'], 3),
 (15, 'Consensus & Byzantine Fault Tolerance', ['Byzantine generals', '3f + 1 numerical', 'Permissioned vs permissionless'], 4),
 (16, 'Proof of Stake & Other Mechanisms', ['Proof of stake numerical', "Ethereum's slots and finality", 'DPoS, PoA, PoET, PoB'], 5),
 (17, 'PBFT & Raft', ['PBFT phases numerical', 'Raft numerical', 'CFT vs BFT'], 4),
 (18, 'Ethereum Architecture', ['Accounts and world state', 'EVM, function selector numerical', 'The Merge and upgrades'], 5),
 (19, 'Gas & Fees', ['Why gas', 'EIP-1559 fee numerical', 'Base fee numerical'], 4),
 (20, 'Smart Contracts, DApps & DAOs', ['Smart contracts', 'Oracles, DApps', 'DAOs, the DAO hack'], 4),
 (21, 'Tokens, DeFi & NFTs', ['ERC standards', 'AMM numerical', 'NFTs, stablecoins'], 4),
 (22, 'Hyperledger Fabric Architecture', ['LF Decentralized Trust', 'Peers, orderers, MSP, channels', 'Ledger, chaincode'], 4),
 (23, 'Fabric Transaction Flow', ['Execute-order-validate', 'Endorsement policy numerical', 'MVCC numerical'], 4),
 (24, 'Other Permissioned Platforms', ['Corda', 'Besu, Quorum', 'IOTA, Hedera, comparison'], 3),
 (25, 'Blockchain Applications', ['Finance, CBDC, e-rupee', 'Supply chain', 'Health, identity, government'], 4),
 (26, 'Scalability & Layer 2', ['Trilemma, TPS numerical', 'Lightning numerical', 'Rollups, sharding'], 4),
 (27, 'Security, Privacy & Regulation', ['Smart contract bugs', 'Privacy', 'Regulation, India'], 4),
 (28, 'Skill 1: Build a Blockchain in Python', ['Hashing and Merkle root', 'Blocks and proof of work', 'Validation and tampering'], 5),
 (29, 'Skill 2: Solidity Basics in Remix', ['Remix setup', 'SimpleStorage', 'Bank: payable, mapping'], 5),
 (30, 'Skill 2: Voting Contract & Testing', ['Voting contract', 'Testing with Foundry', 'Reentrancy attack lab'], 5),
 (31, 'Skill 3: Your Own ERC-20 Token', ['OpenZeppelin', 'Decimals numerical', 'Deploy and add to MetaMask'], 4),
 (32, 'Skill 3: Certificate NFT (ERC-721)', ['ERC-721 code', 'Metadata and IPFS', 'Soulbound tokens'], 4),
 (33, 'Skill 4: Web3 DApp with MetaMask', ['MetaMask and Sepolia', 'ethers.js code', 'Deploy and run'], 5),
 (34, 'Blockchain Developer Roadmap', ['Tools', 'Projects to build', 'Careers'], 3),
 (35, 'Revision & Exam Questions', ['All formulas', 'Comparisons', 'Most asked questions'], 5),
]
def chapter(i, say=None):
    n, t, subs, stars = CHAPTERS[i - 1]
    p = page(t, n, kind='chapter', num=n, subs=subs, stars=stars)
    beat(p, say or f'Chapter {n}. ' + t.replace('&', 'and'))
    return p

for part in sorted(os.listdir(f'{HERE}/parts')):
    if part.endswith('.py'): exec(open(f'{HERE}/parts/{part}').read())

if __name__ == '__main__':
    json.dump({'pages': PAGES, 'chapters': CHAPTERS}, open(f'{HERE}/bc_script.json', 'w'), indent=1, ensure_ascii=False)
    nb = sum(len(p['beats']) for p in PAGES); nw = sum(len(b['say'].split()) for p in PAGES for b in p['beats'])
    print('pages', len(PAGES), 'beats', nb, 'words', nw, 'est minutes', round(nw / 150, 1))
