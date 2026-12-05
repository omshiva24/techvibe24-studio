'''Every number shown in the Bioinformatics one-shot is computed here (run this file to print them all).
Substitution matrices are NCBI's (copied from Biopython's data folder into data/).'''
import math, itertools, os
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
INF = float('inf')

def load_matrix(name):
    rows = [l.split() for l in open(f'{HERE}/data/{name}') if l.strip() and not l.startswith('#')]
    cols = rows[0]; M = {}
    for r in rows[1:]:
        for c, v in zip(cols, r[1:]): M[(r[0], c)] = int(float(v))
    return M
B62 = load_matrix('BLOSUM62'); B50 = load_matrix('BLOSUM50'); PAM250 = load_matrix('PAM250')

# ------------------------------------------------------------------ unit 2: basics of biology
COMP = {'A': 'T', 'T': 'A', 'G': 'C', 'C': 'G'}
def revcomp(s): return ''.join(COMP[c] for c in reversed(s))
def gc(s): return (s.count('G') + s.count('C')) / len(s)
B3 = 'TCAG'; AA = 'FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG'
CODON = {a + b + c: AA[16 * i + 4 * j + k] for i, a in enumerate(B3) for j, b in enumerate(B3) for k, c in enumerate(B3)}
def translate(s): return ''.join(CODON[s[i:i + 3]] for i in range(0, len(s) - 2, 3))
THREE = dict(A='Ala', R='Arg', N='Asn', D='Asp', C='Cys', Q='Gln', E='Glu', G='Gly', H='His', I='Ile', L='Leu', K='Lys', M='Met', F='Phe', P='Pro', S='Ser', T='Thr', W='Trp', Y='Tyr', V='Val')
GENE = 'ATGGCTAAAGGTTGCTAA'          # Met Ala Lys Gly Cys stop
def frames(s):
    rc = revcomp(s)
    return [('+%d' % (f + 1), translate(s[f:])) for f in range(3)] + [('-%d' % (f + 1), translate(rc[f:])) for f in range(3)]
FRAME_SEQ = 'ATGCCATGAACG'

# ------------------------------------------------------------------ unit 3: sequences
def n_alignments(n): return math.comb(2 * n, n)

def edit_table(x, y):
    D = [[0] * (len(y) + 1) for _ in range(len(x) + 1)]
    for i in range(len(x) + 1): D[i][0] = i
    for j in range(len(y) + 1): D[0][j] = j
    for i in range(1, len(x) + 1):
        for j in range(1, len(y) + 1):
            D[i][j] = min(D[i - 1][j] + 1, D[i][j - 1] + 1, D[i - 1][j - 1] + (x[i - 1] != y[j - 1]))
    # traceback (prefer diagonal)
    i, j, a, b, path = len(x), len(y), '', '', [(len(x), len(y))]
    while i or j:
        if i and j and D[i][j] == D[i - 1][j - 1] + (x[i - 1] != y[j - 1]): a, b, i, j = x[i - 1] + a, y[j - 1] + b, i - 1, j - 1
        elif i and D[i][j] == D[i - 1][j] + 1: a, b, i = x[i - 1] + a, '-' + b, i - 1
        else: a, b, j = '-' + a, y[j - 1] + b, j - 1
        path.append((i, j))
    return D, a, b, path[::-1]
ED_X, ED_Y = 'AGTCGA', 'ATCGTA'

def lcs_table(x, y):
    S = [[0] * (len(y) + 1) for _ in range(len(x) + 1)]
    for i in range(1, len(x) + 1):
        for j in range(1, len(y) + 1):
            S[i][j] = max(S[i - 1][j], S[i][j - 1], S[i - 1][j - 1] + 1 if x[i - 1] == y[j - 1] else -1)
    return S

def nw(x, y, s, d):
    '''global alignment, linear gap d; s(a, b) -> score. returns F, aligned strings, path'''
    F = [[0] * (len(y) + 1) for _ in range(len(x) + 1)]
    for i in range(len(x) + 1): F[i][0] = -d * i
    for j in range(len(y) + 1): F[0][j] = -d * j
    for i in range(1, len(x) + 1):
        for j in range(1, len(y) + 1):
            F[i][j] = max(F[i - 1][j - 1] + s(x[i - 1], y[j - 1]), F[i - 1][j] - d, F[i][j - 1] - d)
    i, j, a, b, path = len(x), len(y), '', '', [(len(x), len(y))]
    while i or j:
        if i and j and F[i][j] == F[i - 1][j - 1] + s(x[i - 1], y[j - 1]): a, b, i, j = x[i - 1] + a, y[j - 1] + b, i - 1, j - 1
        elif i and F[i][j] == F[i - 1][j] - d: a, b, i = x[i - 1] + a, '-' + b, i - 1
        else: a, b, j = '-' + a, y[j - 1] + b, j - 1
        path.append((i, j))
    return F, a, b, path[::-1]
NW_X, NW_Y = 'GCATGCU', 'GATTACA'
def s_simple(a, b): return 1 if a == b else -1

def sw(x, y, s, d):
    F = [[0] * (len(y) + 1) for _ in range(len(x) + 1)]
    for i in range(1, len(x) + 1):
        for j in range(1, len(y) + 1):
            F[i][j] = max(0, F[i - 1][j - 1] + s(x[i - 1], y[j - 1]), F[i - 1][j] - d, F[i][j - 1] - d)
    best = max((F[i][j], i, j) for i in range(len(x) + 1) for j in range(len(y) + 1))
    _, i, j = best; a = b = ''; path = [(i, j)]
    while F[i][j] > 0:
        if F[i][j] == F[i - 1][j - 1] + s(x[i - 1], y[j - 1]): a, b, i, j = x[i - 1] + a, y[j - 1] + b, i - 1, j - 1
        elif F[i][j] == F[i - 1][j] - d: a, b, i = x[i - 1] + a, '-' + b, i - 1
        else: a, b, j = '-' + a, y[j - 1] + b, j - 1
        path.append((i, j))
    return F, a, b, best, path[::-1]
DUR_X, DUR_Y = 'HEAGAWGHEE', 'PAWHEAE'      # Durbin et al., chapter 2 (BLOSUM50, d = 8)
def s50(a, b): return B50[(a, b)]
def s62(a, b): return B62[(a, b)]

def affine_cost(g, d, e): return d + (g - 1) * e
def gotoh(x, y, s, d, e):
    '''global alignment with affine gaps (three matrices). returns best score'''
    n, m = len(x), len(y); M = [[-INF] * (m + 1) for _ in range(n + 1)]; X = [r[:] for r in M]; Y = [r[:] for r in M]
    M[0][0] = 0
    for i in range(1, n + 1): X[i][0] = -d - (i - 1) * e
    for j in range(1, m + 1): Y[0][j] = -d - (j - 1) * e
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            M[i][j] = s(x[i - 1], y[j - 1]) + max(M[i - 1][j - 1], X[i - 1][j - 1], Y[i - 1][j - 1])
            X[i][j] = max(M[i - 1][j] - d, X[i - 1][j] - e)
            Y[i][j] = max(M[i][j - 1] - d, Y[i][j - 1] - e)
    return max(M[n][m], X[n][m], Y[n][m])

# toy BLOSUM: a block of aligned sequences without gaps
BLOCK = ['TTASA', 'TSAST', 'TAASS', 'TSASA']
def blosum_from_block(block):
    cols = list(zip(*block)); pair = {}; tot = 0
    for c in cols:
        for a, b in itertools.combinations(c, 2):
            k = tuple(sorted((a, b))); pair[k] = pair.get(k, 0) + 1; tot += 1
    q = {k: v / tot for k, v in pair.items()}
    letters = sorted(set(''.join(block)))
    p = {a: q.get((a, a), 0) + sum(v for k, v in q.items() if a in k and k[0] != k[1]) / 2 for a in letters}
    e = {}; sc = {}
    for a, b in itertools.combinations_with_replacement(letters, 2):
        e[(a, b)] = p[a] * p[b] * (1 if a == b else 2)
        qq = q.get((a, b), 0)
        sc[(a, b)] = 2 * math.log2(qq / e[(a, b)]) if qq else -INF
    return pair, tot, q, p, e, sc

def pam_identity(k, mu=0.01):
    '''DNA toy (Jukes-Cantor-like PAM1: 1% change). probability a site is still the same after k PAMs'''
    return .25 + .75 * (1 - 4 * mu / 3) ** k

# ------------------------------------------------------------------ HMM: the occasionally dishonest casino
CAS = dict(start={'F': .5, 'L': .5}, a={('F', 'F'): .95, ('F', 'L'): .05, ('L', 'L'): .9, ('L', 'F'): .1},
           e={'F': {r: Fraction(1, 6) for r in '123456'}, 'L': {**{r: .1 for r in '12345'}, '6': .5}})
ROLLS = '626'
def viterbi(obs, P=CAS):
    st = ['F', 'L']; V = [{k: P['start'][k] * float(P['e'][k][obs[0]]) for k in st}]; ptr = [{}]
    for o in obs[1:]:
        row, pr = {}, {}
        for k in st:
            best = max(st, key=lambda j: V[-1][j] * P['a'][(j, k)])
            row[k] = float(P['e'][k][o]) * V[-1][best] * P['a'][(best, k)]; pr[k] = best
        V.append(row); ptr.append(pr)
    last = max(st, key=lambda k: V[-1][k]); path = [last]
    for pr in ptr[:0:-1]: path.append(pr[path[-1]])
    return V, ''.join(path[::-1])
def forward(obs, P=CAS):
    st = ['F', 'L']; Fw = [{k: P['start'][k] * float(P['e'][k][obs[0]]) for k in st}]
    for o in obs[1:]:
        Fw.append({k: float(P['e'][k][o]) * sum(Fw[-1][j] * P['a'][(j, k)] for j in st) for k in st})
    return Fw, sum(Fw[-1].values())
def backward(obs, P=CAS):
    st = ['F', 'L']; Bw = [{k: 1.0 for k in st}]
    for o in obs[:0:-1]:
        Bw.insert(0, {k: sum(P['a'][(k, j)] * float(P['e'][j][o]) * Bw[0][j] for j in st) for k in st})
    return Bw

# ------------------------------------------------------------------ pair HMM -> score parameters (Durbin ch. 4)
PH = dict(delta=.05, eps=.5, tau=.01, eta=.01)
def pairhmm_scores(delta, eps, tau, eta):
    add = math.log2((1 - 2 * delta - tau) / (1 - eta) ** 2)
    d = -math.log2(delta * (1 - eps - tau) / ((1 - eta) * (1 - 2 * delta - tau)))
    e = -math.log2(eps / (1 - eta))
    return add, d, e
PH_PATH = dict(pAA=.15, qG=.25)        # probability of the path  A G / A -   through M then X

# ------------------------------------------------------------------ spliced alignment: exon chaining
EXONS = [(1, 5, 5), (2, 3, 3), (4, 8, 6), (6, 10, 4), (7, 9, 3), (9, 12, 7), (11, 15, 3), (13, 16, 4)]
def exon_chain(ex):
    '''weighted interval scheduling over the line of positions (DP over sorted end points)'''
    ex = sorted(ex, key=lambda t: t[1]); best = []
    for k, (l, r, w) in enumerate(ex):
        prev = [best[j][0] for j in range(k) if ex[j][1] < l]
        take = w + (max(prev) if prev else 0)
        best.append((take, w))
    # reconstruct the best chain
    total = max(b[0] for b in best); chain = []; need = total; lim = INF
    for k in range(len(ex) - 1, -1, -1):
        if best[k][0] == need and ex[k][1] < lim: chain.append(ex[k]); need -= ex[k][2]; lim = ex[k][0]
    return ex, [b[0] for b in best], total, chain[::-1]

# ------------------------------------------------------------------ Hirschberg middle point (LCS score)
HB_X, HB_Y = 'ATCTGAT', 'TGCATA'
def lcs_last_col(x, y):
    prev = [0] * (len(y) + 1)
    for i in range(1, len(x) + 1):
        cur = [0] * (len(y) + 1)
        for j in range(1, len(y) + 1): cur[j] = max(prev[j], cur[j - 1], prev[j - 1] + 1 if x[i - 1] == y[j - 1] else -1)
        prev = cur
    return prev
def hirschberg_mid(x, y):
    mid = len(x) // 2
    fwd = lcs_last_col(x[:mid], y)
    bwd = lcs_last_col(x[mid:][::-1], y[::-1])[::-1]
    tot = [f + b for f, b in zip(fwd, bwd)]
    return mid, fwd, bwd, tot

# ------------------------------------------------------------------ multiple alignment
MSA3 = ['AT-CG', 'ATTCG', 'A-TCA']
def sp_score(msa, m=1, mm=-1, g=-2):
    cols = []; tot = 0
    for c in zip(*msa):
        sc = 0
        for a, b in itertools.combinations(c, 2):
            if a == '-' and b == '-': continue
            sc += g if '-' in (a, b) else (m if a == b else mm)
        cols.append(sc); tot += sc
    return cols, tot
CS_SEQS = ['ATTGCCATT', 'ATGGCCATT', 'ATCCAATTTT', 'ATCTTCTT', 'ACTGACC']
def center_star(seqs):
    k = len(seqs); D = [[edit_table(a, b)[0][-1][-1] for b in seqs] for a in seqs]
    sums = [sum(r) for r in D]; c = min(range(k), key=lambda i: sums[i])
    return D, sums, c
def msa_cells(n, k): return n ** k, (2 ** k - 1) * n ** k

# ------------------------------------------------------------------ BLAST
def neighborhood(word, T, M=B62):
    aas = 'ARNDCQEGHILKMFPSTWYV'; out = []
    for w in itertools.product(aas, repeat=len(word)):
        sc = sum(M[(a, b)] for a, b in zip(word, w))
        if sc >= T: out.append((''.join(w), sc))
    return sorted(out, key=lambda t: (-t[1], t[0]))
BL = dict(lam=0.267, K=0.041, m=250, n=1e8, S=100)
def bitscore(S, lam, K): return (lam * S - math.log(K)) / math.log(2)
def evalue(S, lam, K, m, n): return K * m * n * math.exp(-lam * S)
FA_Q, FA_D = 'GCATCGGC', 'CCATCGCCATCG'
def fasta_diagonals(q, d, k=2):
    idx = {}
    for i in range(len(q) - k + 1): idx.setdefault(q[i:i + k], []).append(i + 1)
    hits = []
    for j in range(len(d) - k + 1):
        for i in idx.get(d[j:j + k], []): hits.append((d[j:j + k], i, j + 1, j + 1 - i))
    count = {}
    for h in hits: count[h[3]] = count.get(h[3], 0) + 1
    return idx, hits, count

# ------------------------------------------------------------------ sequencing by hybridization
SBH = ['ATG', 'TGG', 'TGC', 'GTG', 'GGC', 'GCA', 'GCG', 'CGT']
def spectrum(s, l): return sorted({s[i:i + l] for i in range(len(s) - l + 1)})
def eulerian_reconstructions(spec):
    edges = [(w[:-1], w[1:]) for w in spec]; nodes = {a for a, b in edges} | {b for a, b in edges}
    outd = {n: sum(1 for a, b in edges if a == n) for n in nodes}; ind = {n: sum(1 for a, b in edges if b == n) for n in nodes}
    start = [n for n in nodes if outd[n] - ind[n] == 1][0]; res = set()
    def go(node, used, path):
        if len(used) == len(edges): res.add(path); return
        for k, (a, b) in enumerate(edges):
            if k not in used and a == node: go(b, used | {k}, path + b[-1])
    go(start, frozenset(), start)
    return edges, outd, ind, start, sorted(res)

# ------------------------------------------------------------------ profile HMM from an alignment
PROF = ['AC--GT', 'A---GT', 'AG--CT', 'ACTTGA', 'TC--GT']
def profile(msa, pseudo=1):
    cols = list(zip(*msa)); n = len(msa)
    match = [sum(c == '-' for c in col) < n / 2 for col in cols]
    em = []
    for col, mt in zip(cols, match):
        if not mt: continue
        cnt = {a: col.count(a) for a in 'ACGT'}; tot = sum(cnt.values()) + 4 * pseudo
        em.append({a: (cnt[a] + pseudo) / tot for a in 'ACGT'})
    return match, em
def profile_logodds(seq, em, q=.25): return sum(math.log2(e[c] / q) for c, e in zip(seq, em))

# ------------------------------------------------------------------ unit 4: structures
import numpy as np
STRUCT_A = np.array([[0., 0, 0], [1.5, 0, 0], [1.5, 1.5, 0], [0, 1.5, 0]])
STRUCT_B = np.array([[0.2, 0.1, 0], [1.6, -0.1, 0.1], [1.4, 1.7, 0], [-0.2, 1.4, -0.1]])
def rmsd(A, B): return float(np.sqrt(((A - B) ** 2).sum(1).mean()))
def kabsch_rmsd(A, B):
    a, b = A - A.mean(0), B - B.mean(0); U, S, Vt = np.linalg.svd(a.T @ b)
    dd = np.sign(np.linalg.det(Vt.T @ U.T)); Dm = np.diag([1, 1, dd]); R = Vt.T @ Dm @ U.T
    return float(np.sqrt((((R @ a.T).T - b) ** 2).sum(1).mean()))
def tm_d0(L): return 1.24 * (L - 15) ** (1 / 3) - 1.8
def tm_score(ds, L): d0 = tm_d0(L); return sum(1 / (1 + (d / d0) ** 2) for d in ds) / L
CF_A = dict(A=1.42, R=.98, N=.67, D=1.01, C=.70, Q=1.11, E=1.51, G=.57, H=1.00, I=1.08, L=1.21, K=1.16, M=1.45, F=1.13, P=.57, S=.77, T=.83, W=1.08, Y=.69, V=1.06)
CF_B = dict(A=.83, R=.93, N=.89, D=.54, C=1.19, Q=1.10, E=.37, G=.75, H=.87, I=1.60, L=1.30, K=.74, M=1.05, F=1.38, P=.55, S=.75, T=1.19, W=1.37, Y=1.47, V=1.70)
CF_SEQ = 'MEELLKKS'
CF_SEQ2 = 'KIIFVVGG'
def cf_window(w): return sum(CF_A[c] for c in w) / len(w), sum(CF_B[c] for c in w) / len(w)
def levinthal(n=100, k=3, rate=1e13): conf = k ** n; sec = conf / rate; return conf, sec, sec / (3600 * 24 * 365.25)

# ------------------------------------------------------------------ unit 5: phylogeny
def dfact(n): return 1 if n <= 1 else n * dfact(n - 2)
def n_unrooted(n): return dfact(2 * n - 5)
def n_rooted(n): return dfact(2 * n - 3)
UPG_T = ['A', 'B', 'C', 'D', 'E']
UPG_D = {('A', 'B'): 2, ('A', 'C'): 4, ('A', 'D'): 6, ('A', 'E'): 6, ('B', 'C'): 4, ('B', 'D'): 6, ('B', 'E'): 6, ('C', 'D'): 6, ('C', 'E'): 6, ('D', 'E'): 4}
def dget(D, a, b): return 0 if a == b else D.get((a, b), D.get((b, a)))
def upgma(taxa, D):
    D = dict(D); size = {t: 1 for t in taxa}; height = {t: 0 for t in taxa}; cl = list(taxa); steps = []
    while len(cl) > 1:
        a, b = min(itertools.combinations(cl, 2), key=lambda p: (dget(D, *p), p))
        dab = dget(D, a, b); new = f'({a},{b})'; h = dab / 2
        steps.append((a, b, dab, h, {c: (size[a] * dget(D, a, c) + size[b] * dget(D, b, c)) / (size[a] + size[b]) for c in cl if c not in (a, b)}))
        for c in cl:
            if c not in (a, b): D[(new, c)] = steps[-1][4][c]
        size[new] = size[a] + size[b]; height[new] = h; cl = [c for c in cl if c not in (a, b)] + [new]
    return steps
NJ_T = ['a', 'b', 'c', 'd', 'e']
NJ_D = {('a', 'b'): 5, ('a', 'c'): 9, ('a', 'd'): 9, ('a', 'e'): 8, ('b', 'c'): 10, ('b', 'd'): 10, ('b', 'e'): 9, ('c', 'd'): 8, ('c', 'e'): 7, ('d', 'e'): 3}
def nj_first_step(taxa, D):
    n = len(taxa); R = {i: sum(dget(D, i, k) for k in taxa) for i in taxa}
    Q = {(i, j): (n - 2) * dget(D, i, j) - R[i] - R[j] for i, j in itertools.combinations(taxa, 2)}
    i, j = min(Q, key=Q.get); dij = dget(D, i, j)
    bi = dij / 2 + (R[i] - R[j]) / (2 * (n - 2)); bj = dij - bi
    newd = {k: (dget(D, i, k) + dget(D, j, k) - dij) / 2 for k in taxa if k not in (i, j)}
    return R, Q, (i, j), bi, bj, newd

# Fitch on a rooted binary tree: tree as nested tuples of leaf states
FITCH_TREE = (('A', 'C'), ('C', ('G', 'C')))
def fitch(t):
    if isinstance(t, str): return {t}, 0, [(t, {t})]
    (s1, c1, l1), (s2, c2, l2) = fitch(t[0]), fitch(t[1])
    inter = s1 & s2
    s = inter if inter else s1 | s2
    return s, c1 + c2 + (0 if inter else 1), l1 + l2 + [(None, s)]
SANK_COST = {(a, b): (0 if a == b else (1 if {a, b} in ({'A', 'G'}, {'C', 'T'}) else 2)) for a in 'ACGT' for b in 'ACGT'}
SANK_TREE = (('A', 'G'), ('A', 'C'))
def sankoff(t, cost=SANK_COST):
    if isinstance(t, str): return {a: (0 if a == t else INF) for a in 'ACGT'}, []
    (v1, n1), (v2, n2) = sankoff(t[0], cost), sankoff(t[1], cost)
    v = {a: min(v1[b] + cost[(a, b)] for b in 'ACGT') + min(v2[b] + cost[(a, b)] for b in 'ACGT') for a in 'ACGT'}
    return v, n1 + n2 + [v]
LP_SEQ = {'1': 'AAGAT', '2': 'AAGCT', '3': 'GTACT', '4': 'GTCCT'}
def large_parsimony_4():
    tops = {'(1,2 | 3,4)': (('1', '2'), ('3', '4')), '(1,3 | 2,4)': (('1', '3'), ('2', '4')), '(1,4 | 2,3)': (('1', '4'), ('2', '3'))}
    res = {}
    for name, ((a, b), (c, d)) in tops.items():
        per = [fitch(((LP_SEQ[a][k], LP_SEQ[b][k]), (LP_SEQ[c][k], LP_SEQ[d][k])))[1] for k in range(len(LP_SEQ['1']))]
        res[name] = (per, sum(per))
    return res
def nni_neighbours(n): return 2 * (n - 3)
def jc_distance(p): return -.75 * math.log(1 - 4 * p / 3)
def k2p_distance(P, Q): return -.5 * math.log(1 - 2 * P - Q) - .25 * math.log(1 - 2 * Q)
def jc_p(t, same): return .25 + .75 * math.exp(-4 * t / 3) if same else .25 - .25 * math.exp(-4 * t / 3)
PRUNE = dict(t1=.1, t2=.1, t3=.2, tu=.1, leaves=('A', 'A', 'G'))
def pruning(P=PRUNE):
    x1, x2, x3 = P['leaves']
    Lu = {a: jc_p(P['t1'], a == x1) * jc_p(P['t2'], a == x2) for a in 'ACGT'}
    Lr = {a: sum(jc_p(P['tu'], a == b) * Lu[b] for b in 'ACGT') * jc_p(P['t3'], a == x3) for a in 'ACGT'}
    return Lu, Lr, sum(.25 * v for v in Lr.values())

# ------------------------------------------------------------------ grammars: Nussinov + a toy SCFG
NUS = 'GGGAAAUCC'
PAIRS = {('A', 'U'), ('U', 'A'), ('G', 'C'), ('C', 'G'), ('G', 'U'), ('U', 'G')}
MINLOOP = 3
def nussinov(s, minloop=MINLOOP):
    '''max base pairs; a hairpin loop needs at least minloop unpaired bases'''
    n = len(s); g = [[0] * n for _ in range(n)]
    for L in range(minloop + 2, n + 1):
        for i in range(n - L + 1):
            j = i + L - 1
            best = max(g[i + 1][j], g[i][j - 1], (g[i + 1][j - 1] + 1) if (s[i], s[j]) in PAIRS and j - i > minloop else -1)
            for k in range(i + 1, j): best = max(best, g[i][k] + g[k + 1][j])
            g[i][j] = best
    pairs = []
    def tb(i, j):
        if j - i <= minloop: return
        if g[i][j] == g[i + 1][j]: return tb(i + 1, j)
        if g[i][j] == g[i][j - 1]: return tb(i, j - 1)
        if (s[i], s[j]) in PAIRS and j - i > minloop and g[i][j] == g[i + 1][j - 1] + 1: pairs.append((i + 1, j + 1)); return tb(i + 1, j - 1)
        for k in range(i + 1, j):
            if g[i][j] == g[i][k] + g[k + 1][j]: tb(i, k); tb(k + 1, j); return
    tb(0, n - 1)
    db = ['.'] * n
    for a, b in pairs: db[a - 1], db[b - 1] = '(', ')'
    return g, sorted(pairs), ''.join(db)
SCFG = {'aSu': .25, 'cSg': .25, 'gSc': .2, 'uSa': .2, 'e': .1}

# ------------------------------------------------------------------ unit 6: networks, microarrays, images
NET = {'A': 'BCD', 'B': 'ACD', 'C': 'ABDE', 'D': 'ABC', 'E': 'CF', 'F': 'E'}
def clustering(G, v):
    nb = G[v]; k = len(nb)
    if k < 2: return 0, k, 0
    e = sum(1 for a, b in itertools.combinations(nb, 2) if b in G[a])
    return 2 * e / (k * (k - 1)), k, e
def bfs(G, s):
    dist = {s: 0}; q = [s]
    for u in q:
        for w in G[u]:
            if w not in dist: dist[w] = dist[u] + 1; q.append(w)
    return dist
def boolean_step(s):
    A, B, C = s
    return (1 - C, A, B)        # A' = NOT C,  B' = A,  C' = B   (the repressilator)
def boolean_cycles():
    seen = {}; cycles = []
    for st in itertools.product((0, 1), repeat=3):
        path = [st]
        while True:
            nx = boolean_step(path[-1])
            if nx in path:
                cyc = path[path.index(nx):]
                if set(cyc) not in [set(c) for c in cycles]: cycles.append(cyc)
                break
            path.append(nx)
    return cycles
MA_SPOTS = [('gene1', 1200, 300), ('gene2', 250, 1000), ('gene3', 800, 820), ('gene4', 3000, 375)]
TT_C = [5.1, 5.3, 4.9]; TT_T = [6.8, 7.1, 7.0]
def welch(a, b):
    import statistics as st
    ma, mb = st.mean(a), st.mean(b); va, vb = st.variance(a), st.variance(b)
    se = math.sqrt(va / len(a) + vb / len(b)); t = (mb - ma) / se
    df = (va / len(a) + vb / len(b)) ** 2 / ((va / len(a)) ** 2 / (len(a) - 1) + (vb / len(b)) ** 2 / (len(b) - 1))
    from scipy import stats
    return ma, mb, va, vb, se, t, df, 2 * stats.t.sf(abs(t), df)
def student(a, b):
    from scipy import stats
    r = stats.ttest_ind(b, a, equal_var=True); return r.statistic, r.pvalue
BH_P = [0.001, 0.008, 0.039, 0.041, 0.042, 0.06, 0.074, 0.205]
def bh(ps, alpha=.05):
    m = len(ps); order = sorted(range(m), key=lambda i: ps[i]); rows = []
    kmax = 0
    for r, i in enumerate(order, 1):
        thr = r / m * alpha; rows.append((r, ps[i], thr, ps[i] <= thr))
        if ps[i] <= thr: kmax = r
    return rows, kmax, alpha / m
PC_X = [2, 4, 6, 8, 10]; PC_Y = [1, 3, 7, 7, 12]
def pearson(x, y):
    n = len(x); mx, my = sum(x) / n, sum(y) / n
    sxy = sum((a - mx) * (b - my) for a, b in zip(x, y)); sxx = sum((a - mx) ** 2 for a in x); syy = sum((b - my) ** 2 for b in y)
    return mx, my, sxy, sxx, syy, sxy / math.sqrt(sxx * syy)
KM_X = [1, 2, 3, 8, 9, 12]; KM_C = [1, 2]
def kmeans_1d(xs, cs, iters=4):
    hist = []
    for _ in range(iters):
        groups = [[x for x in xs if min(range(len(cs)), key=lambda k: (abs(x - cs[k]), k)) == g] for g in range(len(cs))]
        new = [sum(g) / len(g) for g in groups]; hist.append((cs, groups, new))
        if new == cs: break
        cs = new
    return hist
def image_size(w=512, h=512, bits=16, slices=300): per = w * h * bits / 8; return per, per * slices
PATCH = [[10, 10, 10, 10, 10], [10, 10, 10, 10, 10], [10, 10, 90, 90, 90], [10, 10, 90, 90, 90], [10, 10, 90, 90, 90]]
def mean3(P, i, j): return sum(P[i + a][j + b] for a in (-1, 0, 1) for b in (-1, 0, 1)) / 9
SOBEL_X = [[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]]
def sobel(P, i, j): return sum(SOBEL_X[a + 1][b + 1] * P[i + a][j + b] for a in (-1, 0, 1) for b in (-1, 0, 1))
SEG = dict(pred=80, truth=100, overlap=70, total=1000)
def seg_metrics(pred, truth, overlap, total):
    tp = overlap; fp = pred - overlap; fn = truth - overlap; tn = total - tp - fp - fn
    return dict(tp=tp, fp=fp, fn=fn, tn=tn, dice=2 * tp / (pred + truth), iou=tp / (pred + truth - tp), sens=tp / (tp + fn), spec=tn / (tn + fp), prec=tp / (tp + fp))
OTSU_H = {1: 4, 2: 6, 3: 2, 6: 2, 7: 5, 8: 3}
def otsu(hist):
    tot = sum(hist.values()); out = []
    for t in range(1, 9):
        a = {k: v for k, v in hist.items() if k <= t}; b = {k: v for k, v in hist.items() if k > t}
        if not a or not b: continue
        wa, wb = sum(a.values()) / tot, sum(b.values()) / tot
        ma = sum(k * v for k, v in a.items()) / sum(a.values()); mb = sum(k * v for k, v in b.items()) / sum(b.values())
        out.append((t, wa, wb, ma, mb, wa * wb * (ma - mb) ** 2))
    return out

if __name__ == '__main__':
    print('revcomp', GENE, revcomp(GENE), 'GC', round(gc(GENE), 3), 'protein', translate(GENE))
    for f, p in frames(FRAME_SEQ): print(' frame', f, p)
    print('alignments n=10', n_alignments(10), 'n=100 %.3g' % n_alignments(100))
    D, a, b, path = edit_table(ED_X, ED_Y); print('edit distance', D[-1][-1], a, b)
    for r in D: print('  ', r)
    S = lcs_table('ATCTGAT', 'TGCATA'); print('LCS', S[-1][-1])
    F, a, b, path = nw(NW_X, NW_Y, s_simple, 1); print('NW', F[-1][-1], a, b)
    for r in F: print('  ', r)
    F, a, b, best, path = sw('TGTTACGG', 'GGTTGACTA', lambda p, q: 3 if p == q else -3, 2); print('SW wiki', best, a, b)
    F, a, b, path = nw(DUR_X, DUR_Y, s50, 8); print('Durbin global', F[-1][-1], a, b)
    F, a, b, best, path = sw(DUR_X, DUR_Y, s50, 8); print('Durbin local', best, a, b)
    for r in F: print('  ', r)
    print('affine 3-gap d11 e1', affine_cost(3, 11, 1), 'three 1-gaps', 3 * affine_cost(1, 11, 1), 'linear d8 len3', 24)
    print('gotoh Durbin d12 e2', gotoh(DUR_X, DUR_Y, s50, 12, 2))
    pair, tot, q, p, e, sc = blosum_from_block(BLOCK)
    print('block pairs', pair, tot); print(' q', {k: round(v, 3) for k, v in q.items()}); print(' p', {k: round(v, 3) for k, v in p.items()})
    print(' e', {k: round(v, 3) for k, v in e.items()}); print(' s', {k: round(v, 2) for k, v in sc.items()})
    print('PAM identity', [(k, round(pam_identity(k), 3)) for k in (1, 50, 100, 250, 500)])
    print('B62 PQG', B62[('P', 'P')], B62[('Q', 'Q')], B62[('G', 'G')], 'W', B62[('W', 'W')], 'C', B62[('C', 'C')], 'LI', B62[('L', 'I')])
    V, path = viterbi(ROLLS); print('viterbi', [{k: round(v, 5) for k, v in r.items()} for r in V], path)
    Fw, Px = forward(ROLLS); print('forward', [{k: round(v, 5) for k, v in r.items()} for r in Fw], round(Px, 6))
    Bw = backward(ROLLS); print('posterior', [{k: round(Fw[i][k] * Bw[i][k] / Px, 3) for k in 'FL'} for i in range(len(ROLLS))])
    for r in ('6626', '1236', '666612', '62666'): print('  viterbi', r, viterbi(r)[1])
    print('pairhmm add d e (bits)', [round(v, 3) for v in pairhmm_scores(**PH)])
    d, eps, tau = PH['delta'], PH['eps'], PH['tau']; print(' path prob', (1 - 2 * d - tau) * PH_PATH['pAA'] * d * PH_PATH['qG'] * tau)
    print('exons', exon_chain(EXONS))
    print('hirschberg', hirschberg_mid(HB_X, HB_Y))
    print('SP', sp_score(MSA3))
    print('center star', center_star(CS_SEQS))
    print('msa cells', msa_cells(100, 3), '%.3g' % msa_cells(100, 10)[1])
    nb = neighborhood('PQG', 13); print('neighbourhood PQG T=13', len(nb), nb)
    print('PQG T=11 count', len(neighborhood('PQG', 11)))
    S = BL['S']; bs = bitscore(S, BL['lam'], BL['K']); print('bit', round(bs, 2), 'E', evalue(S, BL['lam'], BL['K'], BL['m'], BL['n']), 'E via bits', BL['m'] * BL['n'] * 2 ** -bs)
    print('fasta', fasta_diagonals(FA_Q, FA_D))
    print('SBH', eulerian_reconstructions(SBH))
    for s in eulerian_reconstructions(SBH)[-1]: print('  check', s, spectrum(s, 3) == sorted(SBH))
    match, em = profile(PROF); print('profile match cols', match); [print('  ', {k: round(v, 3) for k, v in e.items()}) for e in em]
    print(' log-odds ACGT', round(profile_logodds('ACGT', em), 3), 'TGCA', round(profile_logodds('TGCA', em), 3))
    print('rmsd', round(rmsd(STRUCT_A, STRUCT_B), 4), 'kabsch', round(kabsch_rmsd(STRUCT_A, STRUCT_B), 4), 'd0(100)', round(tm_d0(100), 3))
    print('TM toy', round(tm_score([1.0] * 80 + [5.0] * 20, 100), 3))
    print('CF', CF_SEQ, [round(v, 3) for v in cf_window(CF_SEQ[:6])], CF_SEQ2, [round(v, 3) for v in cf_window(CF_SEQ2[:6])])
    print('levinthal %.3g %.3g %.3g' % levinthal())
    print('trees', [(n, n_unrooted(n), n_rooted(n)) for n in (3, 4, 5, 6, 10, 20)])
    print('upgma', upgma(UPG_T, UPG_D))
    print('nj', nj_first_step(NJ_T, NJ_D))
    print('fitch', fitch(FITCH_TREE))
    v, nodes = sankoff(SANK_TREE); print('sankoff', nodes, v, min(v.values()))
    print('large parsimony', large_parsimony_4())
    print('nni n=10', nni_neighbours(10))
    print('JC', [(p, round(jc_distance(p), 4)) for p in (.1, .2, .3, .5, .7)], 'K2P', round(k2p_distance(.15, .05), 4), 'JC .2', round(jc_distance(.2), 4))
    Lu, Lr, Lt = pruning(); print('pruning', {k: round(v, 5) for k, v in Lu.items()}, {k: round(v, 6) for k, v in Lr.items()}, '%.4g' % Lt, round(jc_p(.1, True), 4), round(jc_p(.1, False), 4), round(jc_p(.2, True), 4), round(jc_p(.2, False), 4))
    g, pairs, db = nussinov(NUS); print('nussinov', g[0][-1], pairs, db); [print('  ', r) for r in g]
    print('scfg acgu', SCFG['aSu'] * SCFG['cSg'] * SCFG['e'])
    print('clustering', {v: clustering(NET, v) for v in NET}, 'avg', round(sum(clustering(NET, v)[0] for v in NET) / len(NET), 3), 'bfs A', bfs(NET, 'A'))
    print('boolean', boolean_cycles())
    print('microarray', [(g, r, gr, r / gr, round(math.log2(r / gr), 3)) for g, r, gr in MA_SPOTS])
    print('welch', [round(v, 5) if isinstance(v, float) else v for v in welch(TT_C, TT_T)], 'student', student(TT_C, TT_T))
    print('BH', bh(BH_P))
    print('pearson', pearson(PC_X, PC_Y))
    print('kmeans', kmeans_1d(KM_X, KM_C))
    print('image size', image_size())
    print('mean3 at (2,2)', mean3(PATCH, 2, 2), '(1,1)', mean3(PATCH, 1, 1), 'sobel (2,2)', sobel(PATCH, 2, 2), '(3,1)', sobel(PATCH, 3, 1))
    print('seg', seg_metrics(**SEG))
    print('otsu', [(t, round(wa, 3), round(wb, 3), round(ma, 3), round(mb, 3), round(v, 3)) for t, wa, wb, ma, mb, v in otsu(OTSU_H)])
