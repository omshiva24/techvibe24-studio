'''Every number shown in the Blockchain one-shot is computed here (run this file to print them all).
Pure Python: hashlib for SHA-256, plus small from-scratch Keccak-256 and elliptic-curve code.'''
import hashlib, math, itertools
from fractions import Fraction

def sha(s): return hashlib.sha256(s.encode() if isinstance(s, str) else s).hexdigest()
def bits_diff(h1, h2): return bin(int(h1, 16) ^ int(h2, 16)).count('1')

# ------------------------------------------------------------------ hashing
HASH_A, HASH_B = 'TechVibe24', 'TechVibe25'

# ------------------------------------------------------------------ Merkle tree (simplified: SHA-256 of the two child hex strings joined)
TXS = ['Alice->Bob:5', 'Bob->Carol:2', 'Carol->Dan:1', 'Dan->Alice:3']
def merkle_levels(txs):
    lvl = [sha(t) for t in txs]; levels = [lvl]
    while len(lvl) > 1:
        if len(lvl) % 2: lvl = lvl + [lvl[-1]]          # odd count: duplicate the last hash (Bitcoin rule)
        lvl = [sha(lvl[i] + lvl[i + 1]) for i in range(0, len(lvl), 2)]; levels.append(lvl)
    return levels
def merkle_proof(levels, idx):
    proof = []
    for lvl in levels[:-1]:
        if len(lvl) % 2: lvl = lvl + [lvl[-1]]
        sib = idx ^ 1; proof.append(('right' if sib > idx else 'left', lvl[sib])); idx //= 2
    return proof
def verify_proof(tx, proof, root):
    h = sha(tx)
    for side, s in proof: h = sha(h + s) if side == 'right' else sha(s + h)
    return h == root

# ------------------------------------------------------------------ proof of work: find a nonce
POW_DATA = 'block 1 | Alice->Bob:5 | prev=0000'
def find_nonce(data, zeros):
    n = 0
    while True:
        h = sha(f'{data}|{n}')
        if h.startswith('0' * zeros): return n, h
        n += 1

# ------------------------------------------------------------------ RSA (classic textbook numbers)
RSA = dict(p=61, q=53, e=17, m=65)
def rsa():
    p, q, e, m = RSA['p'], RSA['q'], RSA['e'], RSA['m']
    n = p * q; phi = (p - 1) * (q - 1); d = pow(e, -1, phi)
    c = pow(m, e, n); back = pow(c, d, n)
    hm = 123; sig = pow(hm, d, n); ver = pow(sig, e, n)
    return dict(n=n, phi=phi, d=d, c=c, back=back, hm=hm, sig=sig, ver=ver)

# ------------------------------------------------------------------ toy elliptic curve  y² = x³ + 2x + 2  (mod 17), G = (5, 1)
EC = dict(a=2, b=2, p=17, G=(5, 1))
def ec_add(P, Q, a=EC['a'], p=EC['p']):
    if P is None: return Q
    if Q is None: return P
    if P[0] == Q[0] and (P[1] + Q[1]) % p == 0: return None
    if P == Q: lam = (3 * P[0] ** 2 + a) * pow(2 * P[1], -1, p) % p
    else: lam = (Q[1] - P[1]) * pow(Q[0] - P[0], -1, p) % p
    x = (lam ** 2 - P[0] - Q[0]) % p
    return (x, (lam * (P[0] - x) - P[1]) % p)
def ec_mul(k, P, a=EC['a'], p=EC['p']):
    R = None
    for bit in bin(k)[2:]:
        R = ec_add(R, R, a, p)
        if bit == '1': R = ec_add(R, P, a, p)
    return R
def ec_multiples():
    out = []; P = EC['G']; k = 1
    while P is not None: out.append((k, P)); P = ec_add(P, EC['G']); k += 1
    return out                                     # order n = len(out) + 1
def double_steps(P=EC['G']):
    x, y = P; a, p = EC['a'], EC['p']
    num = 3 * x * x + a; den = 2 * y; lam = num * pow(den, -1, p) % p
    x3 = (lam * lam - 2 * x) % p; y3 = (lam * (x - x3) - y) % p
    return num, den, pow(den, -1, p), lam, x3, y3
ECDSA = dict(d=7, z=10, k=3)
def ecdsa_toy():
    n = len(ec_multiples()) + 1; G = EC['G']; d, z, k = ECDSA['d'], ECDSA['z'], ECDSA['k']
    Q = ec_mul(d, G); R = ec_mul(k, G); r = R[0] % n
    kinv = pow(k, -1, n); s = kinv * (z + r * d) % n
    w = pow(s, -1, n); u1 = z * w % n; u2 = r * w % n
    X = ec_add(ec_mul(u1, G), ec_mul(u2, Q))
    return dict(n=n, Q=Q, R=R, r=r, kinv=kinv, s=s, w=w, u1=u1, u2=u2, X=X, ok=X[0] % n == r)

# ------------------------------------------------------------------ Keccak-256 and secp256k1: a real Ethereum address
RC = [0x0000000000000001, 0x0000000000008082, 0x800000000000808A, 0x8000000080008000, 0x000000000000808B, 0x0000000080000001,
      0x8000000080008081, 0x8000000000008009, 0x000000000000008A, 0x0000000000000088, 0x0000000080008009, 0x000000008000000A,
      0x000000008000808B, 0x800000000000008B, 0x8000000000008089, 0x8000000000008003, 0x8000000000008002, 0x8000000000000080,
      0x000000000000800A, 0x800000008000000A, 0x8000000080008081, 0x8000000000008080, 0x0000000080000001, 0x8000000080008008]
ROT = [[0, 36, 3, 41, 18], [1, 44, 10, 45, 2], [62, 6, 43, 15, 61], [28, 55, 25, 21, 56], [27, 20, 39, 8, 14]]
M64 = (1 << 64) - 1
def _rol(v, n): return ((v << n) | (v >> (64 - n))) & M64 if n else v
def _keccak_f(A):
    for rc in RC:
        C = [A[x][0] ^ A[x][1] ^ A[x][2] ^ A[x][3] ^ A[x][4] for x in range(5)]
        D = [C[(x - 1) % 5] ^ _rol(C[(x + 1) % 5], 1) for x in range(5)]
        A = [[A[x][y] ^ D[x] for y in range(5)] for x in range(5)]
        B = [[0] * 5 for _ in range(5)]
        for x in range(5):
            for y in range(5): B[y][(2 * x + 3 * y) % 5] = _rol(A[x][y], ROT[x][y])
        A = [[B[x][y] ^ ((~B[(x + 1) % 5][y]) & B[(x + 2) % 5][y]) for y in range(5)] for x in range(5)]
        A[0][0] ^= rc
    return A
def keccak256(data):
    if isinstance(data, str): data = data.encode()
    rate = 136; msg = bytearray(data) + b'\x01'
    while len(msg) % rate: msg += b'\x00'
    msg[-1] |= 0x80
    A = [[0] * 5 for _ in range(5)]
    for off in range(0, len(msg), rate):
        for i in range(rate // 8): A[i % 5][i // 5] ^= int.from_bytes(msg[off + 8 * i: off + 8 * i + 8], 'little')
        A = _keccak_f(A)
    return b''.join(A[i % 5][i // 5].to_bytes(8, 'little') for i in range(4))
SECP = dict(p=2 ** 256 - 2 ** 32 - 977, a=0, n=0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141,
            G=(0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798, 0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8))
def eth_address(priv):
    P = ec_mul(priv, SECP['G'], SECP['a'], SECP['p'])
    h = keccak256(P[0].to_bytes(32, 'big') + P[1].to_bytes(32, 'big')).hex()
    addr = h[-40:]; ch = keccak256(addr).hex()        # EIP-55 checksum capitals
    return P, h, '0x' + ''.join(c.upper() if c.isalpha() and int(ch[i], 16) >= 8 else c for i, c in enumerate(addr))
def selector(sig): return '0x' + keccak256(sig).hex()[:8]

# ------------------------------------------------------------------ Bitcoin numbers
def btc_supply():
    total = 0; reward = 50 * 10 ** 8; era = 0; rows = []
    while reward > 0:
        total += 210000 * reward
        if era < 6: rows.append((era, reward / 1e8, 210000 * reward / 1e8))
        reward >>= 1; era += 1
    return total / 1e8, era, rows
def difficulty_adjust(days_taken, old=1.0):
    factor = 14 / days_taken; factor = min(4, max(.25, factor)); return old * factor, factor
def nakamoto(q, z):
    p = 1 - q; lam = z * q / p; s = 1.0; poisson = math.exp(-lam)
    for k in range(z + 1):
        if k: poisson *= lam / k                       # Poisson term built step by step (no overflow)
        s -= poisson * (1 - (q / p) ** (z - k))
    return s
def z_needed(q, limit=.001):
    z = 0
    while nakamoto(q, z) >= limit: z += 1
    return z
UTXO = dict(inputs=[0.5, 0.3], pay=0.7, fee=0.005)
def btc_tps(block_bytes=1_000_000, tx_bytes=250, block_time=600): n = block_bytes // tx_bytes; return n, n / block_time
def seed_bits(words): b = words * 11; ent = b * 32 // 33; return b, ent, b - ent
def hd_space(words=12): return 2048 ** words

# ------------------------------------------------------------------ consensus numbers
def bft(n): f = (n - 1) // 3; return f, 2 * f + 1
def raft(n): return n // 2 + 1, (n - 1) // 2
def pbft_messages(n): return n - 1, (n - 1) * (n - 1), n * (n - 1)   # pre-prepare (primary->backups), prepare (backups->all others), commit (all->all others)
POS = dict(mine=32, total=1000)
ETH_SLOT, ETH_EPOCH = 12, 32

# ------------------------------------------------------------------ Ethereum gas (EIP-1559)
GAS = dict(used=21000, base=20, tip=2)                          # gwei
def gas_fee(used, base, tip): total = used * (base + tip); return total, total / 1e9, used * base / 1e9, used * tip / 1e9
def next_base(base, gas_used, target=15_000_000): return base * (1 + (gas_used - target) / target / 8)

# ------------------------------------------------------------------ DeFi: constant-product AMM  x · y = k
AMM = dict(x=100.0, y=200_000.0, dx=10.0, fee=.003)
def amm_swap(x, y, dx, fee=0.0):
    k = x * y; dx_eff = dx * (1 - fee); y_new = k / (x + dx_eff); return k, y - y_new, y / x, (y - y_new) / dx

# ------------------------------------------------------------------ Fabric endorsement policies and MVCC
def outof(k, signed, orgs): return sum(o in signed for o in orgs) >= k

# ------------------------------------------------------------------ scalability, Lightning, Merkle proofs
def merkle_proof_size(n, hash_bytes=32): d = math.ceil(math.log2(n)); return d, d * hash_bytes
LN = dict(open=0.1, pays=[0.02, 0.02, 0.01])
def spv_headers_per_year(): return 80 * 6 * 24 * 365

if __name__ == '__main__':
    ha, hb = sha(HASH_A), sha(HASH_B); print('sha', HASH_A, ha); print('sha', HASH_B, hb, 'bits differ', bits_diff(ha, hb))
    print('sha empty', sha(''))
    L = merkle_levels(TXS)
    for i, l in enumerate(L): print(' level', i, [h[:8] for h in l])
    pr = merkle_proof(L, 2); print(' proof for tx 3', [(s, h[:8]) for s, h in pr], verify_proof(TXS[2], pr, L[-1][0]))
    L2 = merkle_levels(TXS[:3]); print(' odd 3 tx root', L2[-1][0][:8])
    for z in (1, 2, 3, 4): print('pow zeros', z, find_nonce(POW_DATA, z), 'expected', 16 ** z)
    print('rsa', rsa())
    ms = ec_multiples(); print('ec order', len(ms) + 1, ms)
    print('double G steps (num, den, den^-1, lambda, x3, y3)', double_steps())
    print('ecdsa', ecdsa_toy())
    print('keccak empty', keccak256(b'').hex())
    P, h, addr = eth_address(1); print('eth addr priv=1', addr, 'pub x', hex(P[0])[:20])
    print('selector transfer', selector('transfer(address,uint256)'), 'Transfer topic', '0x' + keccak256('Transfer(address,address,uint256)').hex()[:16])
    print('supply', btc_supply())
    print('difficulty 12 days', difficulty_adjust(12), '20 days', difficulty_adjust(20), '2 days', difficulty_adjust(2))
    for q, z in ((.1, 1), (.1, 2), (.1, 5), (.1, 6), (.3, 5), (.3, 10), (.45, 10)): print(' nakamoto', q, z, round(nakamoto(q, z), 7))
    print(' z for P<0.1%', [(q, z_needed(q)) for q in (.1, .15, .2, .25, .3, .35, .4, .45)])
    print('utxo', UTXO, 'change', round(sum(UTXO['inputs']) - UTXO['pay'] - UTXO['fee'], 6))
    print('tps', btc_tps()); print('seed 12', seed_bits(12), 'seed 24', seed_bits(24), 'space %.3g' % hd_space(12), 'log2', math.log2(hd_space(12)))
    print('bft', [(n, bft(n)) for n in (4, 7, 10)], 'raft', [(n, raft(n)) for n in (3, 5, 7)], 'pbft msgs n=4', pbft_messages(4))
    print('pos', POS['mine'] / POS['total'], 'epoch min', ETH_SLOT * ETH_EPOCH / 60, 'finality 2 epochs min', 2 * ETH_SLOT * ETH_EPOCH / 60)
    print('gas', gas_fee(**GAS), 'next base full', next_base(20, 30_000_000), 'empty', next_base(20, 0))
    print('amm no fee', amm_swap(AMM['x'], AMM['y'], AMM['dx'])); print('amm fee', amm_swap(**AMM))
    print('outof', outof(2, {'Org1', 'Org3'}, ['Org1', 'Org2', 'Org3']), outof(2, {'Org2'}, ['Org1', 'Org2', 'Org3']))
    print('merkle proof size 1e6', merkle_proof_size(10 ** 6), 'spv bytes/yr', spv_headers_per_year())
    print('birthday 2^128 = %.3g' % 2 ** 128)

# ------------------------------------------------------------------ measured with Foundry 1.10.1 + solc 0.8.39 (forge test --gas-report, GitHub Actions run 48224456019)
GASREP = dict(deploy=dict(SimpleStorage=135780, Bank=228644, Voting=538740, TechVibeToken=660626, StudentCertificate=1298411),
              calls=dict(set=44948, get=2267, deposit=44934, withdraw=35206, vote_first=71989, vote_again_same=54889, transfer=51603,
                         approve=46378, issue=103487), tests=14)
def deploy_fee(gas, base=20, tip=2): return gas * (base + tip), gas * (base + tip) / 1e9
