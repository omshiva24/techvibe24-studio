'''Every worked example in the Analysis of Algorithms one-shot, computed (not typed by hand).
Run: python3 aa_numericals.py  -> prints all traces and answers, and asserts known textbook results.'''
import itertools, math, random

# ---------------------------------------------------------------- Unit 1
def binary_search(a, key):
    lo, hi, steps = 0, len(a) - 1, []
    while lo <= hi:
        mid = (lo + hi) // 2; steps.append((lo, hi, mid, a[mid]))
        if a[mid] == key: return mid, steps
        if key < a[mid]: hi = mid - 1
        else: lo = mid + 1
    return -1, steps

def merge_sort_levels(a):
    '''returns split levels (top-down) and merge levels (bottom-up)'''
    splits = [[a]]
    while any(len(x) > 1 for x in splits[-1]):
        nxt = []
        for x in splits[-1]:
            if len(x) > 1: m = (len(x) + 1) // 2; nxt += [x[:m], x[m:]]
            else: nxt.append(x)
        splits.append(nxt)
    def ms(x):
        if len(x) <= 1: return x, 0
        m = (len(x) + 1) // 2; l, c1 = ms(x[:m]); r, c2 = ms(x[m:]); out = []; i = j = c = 0
        while i < len(l) and j < len(r):
            c += 1
            if l[i] <= r[j]: out.append(l[i]); i += 1
            else: out.append(r[j]); j += 1
        return out + l[i:] + r[j:], c1 + c2 + c
    srt, comps = ms(a)
    return splits, srt, comps

def quick_partition_trace(a):
    '''Horowitz-Sahni style: pivot = first element; i moves right over <= pivot, j moves left over > pivot'''
    a = a[:]; p = a[0]; i, j = 0, len(a); steps = []
    while True:
        i += 1
        while i < len(a) and a[i] <= p: i += 1
        j -= 1
        while a[j] > p: j -= 1
        if i < j: a[i], a[j] = a[j], a[i]; steps.append(('swap', i, j, a[:]))
        else: break
    a[0], a[j] = a[j], a[0]; steps.append(('pivot', 0, j, a[:]))
    return a, j, steps

def strassen2(A, B):
    (a, b), (c, d) = A; (e, f), (g, h) = B
    P = {'M1': (a + d) * (e + h), 'M2': (c + d) * e, 'M3': a * (f - h), 'M4': d * (g - e),
         'M5': (a + b) * h, 'M6': (c - a) * (e + f), 'M7': (b - d) * (g + h)}
    C = [[P['M1'] + P['M4'] - P['M5'] + P['M7'], P['M3'] + P['M5']], [P['M2'] + P['M4'], P['M1'] - P['M2'] + P['M3'] + P['M6']]]
    return P, C

# ---------------------------------------------------------------- Unit 2
def fractional_knapsack(p, w, m):
    order = sorted(range(len(p)), key=lambda i: -p[i] / w[i]); x = [0.0] * len(p); cap = m; rows = []
    for i in order:
        take = min(1.0, cap / w[i]); x[i] = take; cap -= take * w[i]; rows.append((i + 1, p[i], w[i], p[i] / w[i], take))
        if cap <= 0: break
    return x, sum(p[i] * x[i] for i in range(len(p))), rows

def job_sequencing(p, d):
    order = sorted(range(len(p)), key=lambda i: -p[i]); slots = [None] * (max(d) + 1); steps = []
    for i in order:
        for t in range(d[i], 0, -1):
            if slots[t] is None: slots[t] = i + 1; steps.append((i + 1, p[i], d[i], t)); break
        else: steps.append((i + 1, p[i], d[i], None))
    jobs = [s for s in slots[1:] if s]
    return jobs, sum(p[j - 1] for j in jobs), steps

def optimal_merge(sizes):
    import heapq
    h = list(sizes); heapq.heapify(h); steps = []; cost = 0
    while len(h) > 1:
        a = heapq.heappop(h); b = heapq.heappop(h); cost += a + b; steps.append((a, b, a + b)); heapq.heappush(h, a + b)
    return cost, steps

def kruskal(n, edges):
    par = list(range(n))
    def f(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    steps = []; tot = 0
    for w, u, v in sorted(edges):
        ru, rv = f(u), f(v)
        if ru != rv: par[ru] = rv; steps.append((u, v, w, True)); tot += w
        else: steps.append((u, v, w, False))
    return tot, steps

def prim(n, edges, s=0):
    adj = {i: [] for i in range(n)}
    for w, u, v in edges: adj[u].append((w, v)); adj[v].append((w, u))
    inT = {s}; steps = []; tot = 0
    while len(inT) < n:
        w, u, v = min((w, u, v) for u in inT for w, v in adj[u] if v not in inT)
        inT.add(v); steps.append((u, v, w)); tot += w
    return tot, steps

def matrix_chain(p):
    n = len(p) - 1; m = [[0] * (n + 1) for _ in range(n + 1)]; s = [[0] * (n + 1) for _ in range(n + 1)]
    for L in range(2, n + 1):
        for i in range(1, n - L + 2):
            j = i + L - 1; m[i][j] = math.inf
            for k in range(i, j):
                q = m[i][k] + m[k + 1][j] + p[i - 1] * p[k] * p[j]
                if q < m[i][j]: m[i][j] = q; s[i][j] = k
    def paren(i, j): return f'A{i}' if i == j else f'({paren(i, s[i][j])}{paren(s[i][j] + 1, j)})'
    return m, s, paren(1, n)

def lcs(X, Y):
    c = [[0] * (len(Y) + 1) for _ in range(len(X) + 1)]
    for i in range(1, len(X) + 1):
        for j in range(1, len(Y) + 1):
            c[i][j] = c[i - 1][j - 1] + 1 if X[i - 1] == Y[j - 1] else max(c[i - 1][j], c[i][j - 1])
    i, j, out, path = len(X), len(Y), [], []
    while i and j:
        path.append((i, j))
        if X[i - 1] == Y[j - 1]: out.append(X[i - 1]); i -= 1; j -= 1
        elif c[i - 1][j] >= c[i][j - 1]: i -= 1
        else: j -= 1
    return c, ''.join(reversed(out)), path

def knapsack01(w, v, W):
    n = len(w); K = [[0] * (W + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for c in range(W + 1):
            K[i][c] = K[i - 1][c]
            if w[i - 1] <= c: K[i][c] = max(K[i][c], K[i - 1][c - w[i - 1]] + v[i - 1])
    c, pick = W, []
    for i in range(n, 0, -1):
        if K[i][c] != K[i - 1][c]: pick.append(i); c -= w[i - 1]
    return K, K[n][W], sorted(pick)

# ---------------------------------------------------------------- Unit 3
INF = math.inf
def reduce_matrix(M):
    M = [r[:] for r in M]; cost = 0; rr = []; cr = []
    for r in M:
        mn = min(r)
        if mn not in (0, INF): cost += mn; rr.append(mn); r[:] = [x - mn if x != INF else INF for x in r]
        else: rr.append(0)
    for j in range(len(M)):
        mn = min(M[i][j] for i in range(len(M)))
        if mn not in (0, INF):
            cost += mn; cr.append(mn)
            for i in range(len(M)):
                if M[i][j] != INF: M[i][j] -= mn
        else: cr.append(0)
    return M, cost, rr, cr

def tsp_branch_bound(C):
    '''LC branch and bound with reduced cost matrices (Horowitz-Sahni). Returns explored nodes and best tour.'''
    n = len(C); R0, c0, rr, cr = reduce_matrix(C)
    import heapq
    nodes = [dict(path=[0], cost=c0, M=R0)]; heap = [(c0, 0)]; best = (INF, None); order = []
    while heap:
        cst, k = heapq.heappop(heap); nd = nodes[k]
        if cst >= best[0]: continue
        order.append((nd['path'], cst))
        i = nd['path'][-1]
        if len(nd['path']) == n:
            tot = cst  # all reduced; closing edge cost is 0 after reductions in this classic setup
            if tot < best[0]: best = (tot, nd['path'] + [0])
            continue
        for j in range(n):
            if j in nd['path']: continue
            M = [r[:] for r in nd['M']]; e = M[i][j]
            for t in range(n): M[i][t] = INF; M[t][j] = INF
            M[j][0] = INF
            M2, r, _, _ = reduce_matrix(M); c = cst + e + r
            nodes.append(dict(path=nd['path'] + [j], cost=c, M=M2)); heapq.heappush(heap, (c, len(nodes) - 1))
    return c0, rr, cr, R0, nodes, order, best

def tour_cost(C, t): return sum(C[a][b] for a, b in zip(t, t[1:]))

def n_queens(n):
    sols = []; trace = []
    def ok(row, col, q): return all(c != col and abs(c - col) != row - r for r, c in enumerate(q))
    def go(q):
        if len(q) == n: sols.append(tuple(c + 1 for c in q)); return
        for c in range(n):
            if ok(len(q), c, q): trace.append(('place', len(q) + 1, c + 1)); go(q + [c])
            else: trace.append(('fail', len(q) + 1, c + 1))
        trace.append(('back', len(q)))
    go([]); return sols, trace

def naive_match(T, P):
    hits = []; comps = 0
    for s in range(len(T) - len(P) + 1):
        k = 0
        while k < len(P):
            comps += 1
            if T[s + k] != P[k]: break
            k += 1
        if k == len(P): hits.append(s)
    return hits, comps

def rabin_karp(T, P, d=10, q=13):
    m = len(P); h = pow(d, m - 1, q); p = t = 0
    for i in range(m): p = (d * p + int(P[i])) % q; t = (d * t + int(T[i])) % q
    rows = []
    for s in range(len(T) - m + 1):
        if p == t: rows.append((s, T[s:s + m], t, T[s:s + m] == P))
        if s < len(T) - m: t = (d * (t - int(T[s]) * h) + int(T[s + m])) % q
    return p, rows

def kmp_prefix(P):
    pi = [0] * len(P); k = 0
    for q in range(1, len(P)):
        while k and P[k] != P[q]: k = pi[k - 1]
        if P[k] == P[q]: k += 1
        pi[q] = k
    return pi

def kmp_match(T, P):
    pi = kmp_prefix(P); q = 0; hits = []; comps = 0
    for i, ch in enumerate(T):
        while q and P[q] != ch: comps += 1; q = pi[q - 1]
        comps += 1
        if P[q] == ch: q += 1
        if q == len(P): hits.append(i - len(P) + 1); q = pi[q - 1]
    return hits, comps, pi

def bm_bad_char(T, P):
    last = {c: i for i, c in enumerate(P)}; s = 0; steps = []
    while s <= len(T) - len(P):
        j = len(P) - 1
        while j >= 0 and P[j] == T[s + j]: j -= 1
        if j < 0: steps.append((s, None, None, 'match')); s += 1 if s + len(P) >= len(T) else len(P) - last.get(T[s + len(P)], -1); continue
        bc = T[s + j]; shift = max(1, j - last.get(bc, -1)); steps.append((s, j, bc, shift)); s += shift
    return last, steps

# ---------------------------------------------------------------- Unit 4
def assignment_brute(C):
    n = len(C); best = min(itertools.permutations(range(n)), key=lambda p: sum(C[i][p[i]] for i in range(n)))
    return best, sum(C[i][best[i]] for i in range(n))

def hungarian_steps(C):
    n = len(C); R = [[x - min(r) for x in r] for r in C]
    rowmins = [min(r) for r in C]
    colmins = [min(R[i][j] for i in range(n)) for j in range(n)]
    R2 = [[R[i][j] - colmins[j] for j in range(n)] for i in range(n)]
    return rowmins, R, colmins, R2

def min_lines_cover(M):
    '''minimum number of lines covering all zeros = max matching on zeros (Konig)'''
    n = len(M); match = [-1] * n
    def aug(i, seen):
        for j in range(n):
            if M[i][j] == 0 and not seen[j]:
                seen[j] = True
                if match[j] < 0 or aug(match[j], seen): match[j] = i; return True
        return False
    return sum(aug(i, [False] * n) for i in range(n)), match

def qap_brute(F, D):
    n = len(F); res = []
    for p in itertools.permutations(range(n)):
        res.append((sum(F[i][j] * D[p[i]][p[j]] for i in range(n) for j in range(n)), p))
    return sorted(res)

def karger_success_bound(n): return 2 / (n * (n - 1))

def johnson(times):
    '''times: list of (job, a, b) for 2-machine flow shop'''
    first = sorted([t for t in times if t[1] <= t[2]], key=lambda t: t[1])
    last = sorted([t for t in times if t[1] > t[2]], key=lambda t: -t[2])
    seq = first + last; m1 = m2 = 0; rows = []
    for j, a, b in seq:
        s1 = m1; m1 += a; s2 = max(m1, m2); m2 = s2 + b; rows.append((j, s1, m1, s2, m2))
    return [t[0] for t in seq], m2, rows

def makespan(seq_times):
    m1 = m2 = 0
    for a, b in seq_times: m1 += a; m2 = max(m1, m2) + b
    return m2

def two_sat_walk(clauses, n, seed=3, maxsteps=100):
    rnd = random.Random(seed); x = {i: rnd.random() < .5 for i in range(1, n + 1)}; trace = [dict(x)]
    def val(l): return x[abs(l)] if l > 0 else not x[abs(l)]
    for step in range(maxsteps):
        bad = [c for c in clauses if not (val(c[0]) or val(c[1]))]
        if not bad: return x, trace, step
        c = rnd.choice(bad); l = rnd.choice(c); x[abs(l)] = not x[abs(l)]; trace.append((c, abs(l), dict(x)))
    return None, trace, maxsteps

# ---------------------------------------------------------------- Unit 5
def vc_approx(edges):
    E = list(edges); C = []; picked = []
    while E:
        u, v = E[0]; picked.append((u, v)); C += [u, v]; E = [e for e in E if u not in e and v not in e]
    return C, picked

def vc_exact(nodes, edges):
    for k in range(len(nodes) + 1):
        for S in itertools.combinations(nodes, k):
            if all(u in S or v in S for u, v in edges): return list(S)

def set_cover_greedy(U, sets):
    U = set(U); chosen = []; covered = set()
    while covered != U:
        name = max(sets, key=lambda k: (len(sets[k] - covered), -ord(k[-1])))
        new = sets[name] - covered; chosen.append((name, sorted(new))); covered |= new
    return chosen

def set_cover_exact(U, sets):
    for k in range(1, len(sets) + 1):
        for comb in itertools.combinations(sorted(sets), k):
            if set().union(*(sets[c] for c in comb)) == set(U): return list(comb)

# ================================================================ the examples used in the video
BS_A = [3, 8, 12, 17, 23, 31, 42, 56, 64, 78]
MS_A = [38, 27, 43, 3, 9, 82, 10]
QS_A = [65, 70, 75, 80, 85, 60, 55, 50, 45]
ST_A, ST_B = [[1, 3], [7, 5]], [[6, 8], [4, 2]]
FK = dict(p=[25, 24, 15], w=[18, 15, 10], m=20)
JS = dict(p=[100, 10, 15, 27], d=[2, 1, 2, 1])
JS2 = dict(p=[20, 15, 10, 5, 1], d=[2, 2, 1, 3, 3])
OMP = [20, 30, 10, 5, 30]
G_N = 6; G_NAMES = 'ABCDEF'
G_E = [(4, 0, 1), (2, 0, 2), (5, 1, 2), (10, 1, 3), (3, 2, 4), (4, 4, 3), (11, 3, 5), (8, 4, 5), (6, 2, 3)]
MCM_P = [5, 4, 6, 2, 7]
LCS_X, LCS_Y = 'ABCBDAB', 'BDCABA'
K01 = dict(w=[2, 3, 4, 5], v=[3, 4, 5, 6], W=5)
TSP_C = [[INF, 20, 30, 10, 11], [15, INF, 16, 4, 2], [3, 5, INF, 2, 4], [19, 6, 18, INF, 3], [16, 4, 7, 16, INF]]
PM_T, PM_P = 'ABABDABACDABABCABAB', 'ABABCABAB'
RK_T, RK_P = '2359023141526739921', '31415'
BM_T, BM_P = 'HERE IS A SIMPLE EXAMPLE', 'EXAMPLE'
AS_C = [[9, 2, 7, 8], [6, 4, 3, 7], [5, 8, 1, 8], [7, 6, 9, 4]]
QAP_F = [[0, 5, 2], [5, 0, 3], [2, 3, 0]]; QAP_D = [[0, 8, 15], [8, 0, 13], [15, 13, 0]]
JOHN = [('J1', 3, 6), ('J2', 7, 2), ('J3', 4, 7), ('J4', 5, 3), ('J5', 7, 4)]
SAT2 = [(1, 2), (-1, 3), (-2, -3), (1, -3)]
VC_N = [1, 2, 3, 4, 5, 6, 7]; VC_E = [(1, 2), (2, 3), (3, 4), (3, 5), (4, 5), (4, 6), (5, 6), (6, 7)]
SC_U = range(1, 11)
SC_S = {'S1': {1, 2, 3, 4, 5, 6}, 'S2': {5, 6, 8, 9}, 'S3': {1, 4, 7, 10}, 'S4': {2, 5, 7, 8, 11 - 1}, 'S5': {3, 6, 9}}

if __name__ == '__main__':
    print('binary search 56:', binary_search(BS_A, 56)); print('binary search 20:', binary_search(BS_A, 20))
    sp, srt, cmp_ = merge_sort_levels(MS_A); print('merge levels', sp, srt, 'comparisons', cmp_)
    print('quick partition', quick_partition_trace(QS_A))
    P, C = strassen2(ST_A, ST_B); print('strassen', P, C); assert C == [[18, 14], [62, 66]]
    x, prof, rows = fractional_knapsack(**FK); print('frac knapsack', x, prof, rows); assert abs(prof - 31.5) < 1e-9
    print('job seq', job_sequencing(**JS)); print('job seq 2', job_sequencing(**JS2))
    print('OMP', optimal_merge(OMP)); assert optimal_merge(OMP)[0] == 205
    print('kruskal', kruskal(G_N, G_E)); print('prim', prim(G_N, G_E))
    m, s, par = matrix_chain(MCM_P); print('MCM', m[1][4], par); [print(r[1:]) for r in m[1:]]
    c, l, path = lcs(LCS_X, LCS_Y); print('LCS', l, c[-1][-1]); assert c[-1][-1] == 4
    K, best, pick = knapsack01(**K01); print('0/1 knapsack', best, pick); [print(r) for r in K]
    c0, rr, cr, R0, nodes, order, bst = tsp_branch_bound(TSP_C); print('TSP root', c0, rr, cr, 'best', bst, tour_cost(TSP_C, bst[1]))
    print('explored', [([q + 1 for q in p], c) for p, c in order])
    print('children of root', [([q + 1 for q in nd['path']], nd['cost']) for nd in nodes[1:5]])
    sols, tr = n_queens(4); print('4 queens', sols, 'steps', len(tr)); print('8 queens', len(n_queens(8)[0]))
    print('naive', naive_match(PM_T, PM_P)); print('kmp', kmp_match(PM_T, PM_P))
    print('RK', rabin_karp(RK_T, RK_P)); print('BM', bm_bad_char(BM_T, BM_P))
    print('assign', assignment_brute(AS_C)); rm, R, cm, R2 = hungarian_steps(AS_C); print('hung', rm, R, cm, R2, min_lines_cover(R2))
    print('QAP', qap_brute(QAP_F, QAP_D))
    print('karger n=5', karger_success_bound(5))
    print('johnson', johnson(JOHN))
    print('2-SAT', two_sat_walk(SAT2, 3))
    print('VC approx', vc_approx(VC_E), 'exact', vc_exact(VC_N, VC_E))
    print('set cover greedy', set_cover_greedy(SC_U, SC_S), 'exact', set_cover_exact(SC_U, SC_S))

# ---------------------------------------------------------------- Hungarian with the line-cover / adjust step
def konig_cover(M):
    '''minimum set of rows/cols covering all zeros (Konig's theorem from a maximum matching)'''
    n = len(M); cnt, match = min_lines_cover(M)   # match[j] = row matched to col j
    rowm = [-1] * n
    for j, i in enumerate(match):
        if i >= 0: rowm[i] = j
    # alternating BFS from unmatched rows
    visR, visC = set(), set(); stack = [i for i in range(n) if rowm[i] < 0]; visR |= set(stack)
    while stack:
        i = stack.pop()
        for j in range(n):
            if M[i][j] == 0 and j not in visC:
                visC.add(j); r = match[j]
                if r >= 0 and r not in visR: visR.add(r); stack.append(r)
    rows = [i for i in range(n) if i not in visR]; cols = sorted(visC)
    return rows, cols

def hungarian_full(C):
    n = len(C); M = [[x - min(r) for x in r] for r in C]
    cm = [min(M[i][j] for i in range(n)) for j in range(n)]; M = [[M[i][j] - cm[j] for j in range(n)] for i in range(n)]
    hist = [('reduced', [r[:] for r in M])]
    while True:
        rows, cols = konig_cover(M)
        if len(rows) + len(cols) == n: hist.append(('cover', rows, cols, [r[:] for r in M])); break
        k = min(M[i][j] for i in range(n) for j in range(n) if i not in rows and j not in cols)
        hist.append(('adjust', rows, cols, k, [r[:] for r in M]))
        M = [[M[i][j] - k if (i not in rows and j not in cols) else M[i][j] + k if (i in rows and j in cols) else M[i][j] for j in range(n)] for i in range(n)]
        hist.append(('after', [r[:] for r in M]))
    _, match = min_lines_cover(M); assign = {match[j]: j for j in range(n)}
    return hist, assign, sum(C[i][assign[i]] for i in range(n))

AS2_C = [[3, 9, 2, 5], [9, 3, 2, 4], [6, 2, 9, 2], [1, 4, 8, 9]]     # needs one "adjust" step
SC2_U = range(1, 7); SC2_S = {'S1': {1, 2, 3}, 'S2': {4, 5, 6}, 'S3': {1, 2, 4, 5}}   # greedy picks 3, optimum is 2
if __name__ == '__main__':
    hist, assign, cost = hungarian_full(AS2_C); print('hungarian 2', hist, assign, cost, 'brute', assignment_brute(AS2_C))
    assert cost == assignment_brute(AS2_C)[1] == 8
    print('set cover 2 greedy', set_cover_greedy(SC2_U, SC2_S), 'exact', set_cover_exact(SC2_U, SC2_S))
