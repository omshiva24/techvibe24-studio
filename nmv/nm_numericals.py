'''Every worked example of the Numerical Methods one-shot, computed (not typed by hand).
python3 nm_numericals.py  -> prints all results so they can be checked against true values.'''
import math
from fractions import Fraction as Fr

# ---------------------------------------------------------------- roots of f(x) = x^3 - 2x - 5 (one equation, five methods)
def f(x): return x ** 3 - 2 * x - 5
def df(x): return 3 * x ** 2 - 2
ROOT = 2.0945514815423265

def bisection(a, b, n):
    rows = []
    for i in range(1, n + 1):
        x = (a + b) / 2; fx = f(x); rows.append((i, a, b, x, fx))
        if f(a) * fx < 0: b = x
        else: a = x
    return rows

def regula_falsi(a, b, n):
    rows = []
    for i in range(1, n + 1):
        x = (a * f(b) - b * f(a)) / (f(b) - f(a)); fx = f(x); rows.append((i, a, b, x, fx))
        if f(a) * fx < 0: b = x
        else: a = x
    return rows

def secant(x0, x1, n):
    rows = []
    for i in range(1, n + 1):
        x2 = x1 - f(x1) * (x1 - x0) / (f(x1) - f(x0)); rows.append((i, x0, x1, x2, f(x2))); x0, x1 = x1, x2
    return rows

def newton(x0, n, g=f, dg=df):
    rows = []; x = x0
    for i in range(n):
        x1 = x - g(x) / dg(x); rows.append((i, x, g(x), dg(x), x1)); x = x1
    return rows

def fixed_point(x0, n):
    phi = lambda x: (2 * x + 5) ** (1 / 3); rows = []; x = x0
    for i in range(1, n + 1):
        x = phi(x); rows.append((i, x))
    return rows

def g2(x): return x * math.log10(x) - 1.2
def dg2(x): return math.log10(x) + 1 / math.log(10)
def sqrt_newton(N, x0, n):
    xs = [x0]
    for _ in range(n): xs.append(0.5 * (xs[-1] + N / xs[-1]))
    return xs

# ---------------------------------------------------------------- linear systems (exact fractions)
GE_A = [[2, 1, 1], [3, 2, 3], [1, 4, 9]]; GE_b = [10, 18, 16]          # x = 7, y = -9, z = 5
def gauss_elim(A, b):
    M = [[Fr(v) for v in row] + [Fr(bb)] for row, bb in zip(A, b)]; steps = [[r[:] for r in M]]; n = len(M); ops = []
    for k in range(n - 1):
        for i in range(k + 1, n):
            m = M[i][k] / M[k][k]
            if m: M[i] = [a - m * c for a, c in zip(M[i], M[k])]; ops.append(f'R{i + 1} -> R{i + 1} - ({m})R{k + 1}')
        steps.append([r[:] for r in M])
    x = [Fr(0)] * n
    for i in range(n - 1, -1, -1): x[i] = (M[i][n] - sum(M[i][j] * x[j] for j in range(i + 1, n))) / M[i][i]
    return steps, ops, x

def gauss_jordan(A, B):
    '''B is a list of right-hand columns; returns reduced rows'''
    n = len(A); M = [[Fr(v) for v in A[i]] + [Fr(c[i]) for c in B] for i in range(n)]; steps = [[r[:] for r in M]]
    for k in range(n):
        p = M[k][k]; M[k] = [v / p for v in M[k]]
        for i in range(n):
            if i != k and M[i][k]: m = M[i][k]; M[i] = [a - m * c for a, c in zip(M[i], M[k])]
        steps.append([r[:] for r in M])
    return steps

LU_A = [[1, 1, 1], [4, 3, -1], [3, 5, 3]]; LU_b = [1, 6, 4]              # x = 1, y = 1/2, z = -1/2
def doolittle(A):
    A = [[Fr(v) for v in r] for r in A]; n = len(A); L = [[Fr(int(i == j)) for j in range(n)] for i in range(n)]; U = [[Fr(0)] * n for _ in range(n)]
    for i in range(n):
        for k in range(i, n): U[i][k] = A[i][k] - sum(L[i][j] * U[j][k] for j in range(i))
        for k in range(i + 1, n): L[k][i] = (A[k][i] - sum(L[k][j] * U[j][i] for j in range(i))) / U[i][i]
    return L, U
def crout(A):
    A = [[Fr(v) for v in r] for r in A]; n = len(A); L = [[Fr(0)] * n for _ in range(n)]; U = [[Fr(int(i == j)) for j in range(n)] for i in range(n)]
    for j in range(n):
        for i in range(j, n): L[i][j] = A[i][j] - sum(L[i][k] * U[k][j] for k in range(j))
        for i in range(j + 1, n): U[j][i] = (A[j][i] - sum(L[j][k] * U[k][i] for k in range(j))) / L[j][j]
    return L, U
def fwd(L, b):
    y = []
    for i in range(len(b)): y.append((Fr(b[i]) - sum(L[i][j] * y[j] for j in range(i))) / L[i][i])
    return y
def back(U, y):
    n = len(y); x = [Fr(0)] * n
    for i in range(n - 1, -1, -1): x[i] = (y[i] - sum(U[i][j] * x[j] for j in range(i + 1, n))) / U[i][i]
    return x

IT_A = [[10, 1, 1], [2, 10, 1], [2, 2, 10]]; IT_b = [12, 13, 14]          # x = y = z = 1
def jacobi(n):
    x = [0.0, 0.0, 0.0]; rows = []
    for k in range(1, n + 1):
        x = [(IT_b[i] - sum(IT_A[i][j] * x[j] for j in range(3) if j != i)) / IT_A[i][i] for i in range(3)]; rows.append((k, *x))
    return rows
def seidel(n):
    x = [0.0, 0.0, 0.0]; rows = []
    for k in range(1, n + 1):
        for i in range(3): x[i] = (IT_b[i] - sum(IT_A[i][j] * x[j] for j in range(3) if j != i)) / IT_A[i][i]
        rows.append((k, *x))
    return rows

PW_A = [[25, 1, 2], [1, 3, 0], [2, 0, -4]]
def power(n, x0=(1, 0, 0)):
    x = list(map(float, x0)); rows = []
    for k in range(1, n + 1):
        y = [sum(PW_A[i][j] * x[j] for j in range(3)) for i in range(3)]; lam = max(y, key=abs); x = [v / lam for v in y]; rows.append((k, y, lam, x))
    return rows

# ---------------------------------------------------------------- finite differences & interpolation
def diff_table(ys):
    t = [list(ys)]
    while len(t[-1]) > 1: t.append([b - a for a, b in zip(t[-1], t[-1][1:])])
    return t
def missing_term():                                  # 1, 3, 9, ?, 81 with fourth difference = 0
    return Fr(81 + 6 * 9 - 4 * 3 + 1, 4)            # y4 - 4y3 + 6y2 - 4y1 + y0 = 0

POP_X = [1891, 1901, 1911, 1921, 1931]; POP_Y = [46, 66, 81, 93, 101]
def newton_forward(xs, ys, x):
    h = xs[1] - xs[0]; p = (x - xs[0]) / h; t = diff_table(ys); s = 0; term = 1; parts = []
    for k in range(len(ys)):
        if k: term *= (p - (k - 1)) / k
        parts.append(term * t[k][0]); s += term * t[k][0]
    return p, parts, s
def newton_backward(xs, ys, x):
    h = xs[1] - xs[0]; p = (x - xs[-1]) / h; t = diff_table(ys); s = 0; term = 1; parts = []
    for k in range(len(ys)):
        if k: term *= (p + (k - 1)) / k
        parts.append(term * t[k][-1]); s += term * t[k][-1]
    return p, parts, s

CX = [20, 25, 30, 35, 40, 45]; CY = [round(math.log10(x), 4) for x in CX]   # x0 = 30 is index 2 (y_-2 .. y_3)
def central(x=32):
    h = 5; p = (x - 30) / h; t = diff_table(CY); o = 2                # t[k][i]: Delta^k y at index i (i = o means y_0)
    D = lambda k, i: t[k][o + i]
    gf = D(0, 0) + p * D(1, 0) + p * (p - 1) / 2 * D(2, -1) + (p + 1) * p * (p - 1) / 6 * D(3, -1) + (p + 1) * p * (p - 1) * (p - 2) / 24 * D(4, -2)
    gb = D(0, 0) + p * D(1, -1) + (p + 1) * p / 2 * D(2, -1) + (p + 1) * p * (p - 1) / 6 * D(3, -2) + (p + 2) * (p + 1) * p * (p - 1) / 24 * D(4, -2)
    st = D(0, 0) + p * (D(1, 0) + D(1, -1)) / 2 + p * p / 2 * D(2, -1) + p * (p * p - 1) / 6 * (D(3, -1) + D(3, -2)) / 2 + p * p * (p * p - 1) / 24 * D(4, -2)
    be = (D(0, 0) + D(0, 1)) / 2 + (p - .5) * D(1, 0) + p * (p - 1) / 2 * (D(2, -1) + D(2, 0)) / 2 + (p - .5) * p * (p - 1) / 6 * D(3, -1) \
        + (p + 1) * p * (p - 1) * (p - 2) / 24 * (D(4, -2) + D(4, -1)) / 2
    q = 1 - p
    ev = q * D(0, 0) + q * (q * q - 1) / 6 * D(2, -1) + q * (q * q - 1) * (q * q - 4) / 120 * D(4, -2) + p * D(0, 1) + p * (p * p - 1) / 6 * D(2, 0) + p * (p * p - 1) * (p * p - 4) / 120 * D(4, -1)
    return p, t, dict(gauss_forward=gf, gauss_backward=gb, stirling=st, bessel=be, everett=ev), math.log10(x)

DD_X = [5, 7, 11, 13, 17]; DD_Y = [150, 392, 1452, 2366, 5202]              # f(x) = x^3 + x^2
def divided(xs, ys):
    t = [list(map(Fr, ys))]
    for k in range(1, len(xs)): t.append([(t[k - 1][i + 1] - t[k - 1][i]) / (xs[i + k] - xs[i]) for i in range(len(xs) - k)])
    return t
def newton_dd(xs, ys, x):
    t = divided(xs, ys); s = Fr(0); prod = Fr(1)
    for k in range(len(xs)):
        s += prod * t[k][0]; prod *= (x - xs[k])
    return t, s
LG_X = [0, 1, 2, 5]; LG_Y = [2, 3, 12, 147]                                  # x^3 + x^2 - x + 2
def lagrange(xs, ys, x):
    terms = []
    for i in range(len(xs)):
        L = Fr(1)
        for j in range(len(xs)):
            if j != i: L *= Fr(x - xs[j], xs[i] - xs[j])
        terms.append(L * ys[i])
    return terms, sum(terms)

# ---------------------------------------------------------------- numerical differentiation (data from e^x)
ND_X = [1.0, 1.2, 1.4, 1.6, 1.8, 2.0]; ND_Y = [round(math.exp(x), 4) for x in ND_X]
def nd_at_12():
    ys = ND_Y[1:]; t = diff_table(ys); h = 0.2; d = [t[k][0] for k in range(5)]
    d1 = (d[1] - d[2] / 2 + d[3] / 3 - d[4] / 4) / h
    d2 = (d[2] - d[3] + 11 / 12 * d[4]) / h ** 2
    return t, d1, d2

# ---------------------------------------------------------------- numerical integration of 1/(1+x^2) on [0, 6], h = 1
def F(x): return 1 / (1 + x * x)
IY = [F(x) for x in range(7)]; ITRUE = math.atan(6)
def trap(y, h=1): return h / 2 * (y[0] + y[-1] + 2 * sum(y[1:-1]))
def simp13(y, h=1): return h / 3 * (y[0] + y[-1] + 4 * sum(y[1:-1:2]) + 2 * sum(y[2:-1:2]))
def simp38(y, h=1): return 3 * h / 8 * (y[0] + y[-1] + 3 * sum(v for i, v in enumerate(y[1:-1], 1) if i % 3) + 2 * sum(v for i, v in enumerate(y[1:-1], 1) if i % 3 == 0))
def weddle(y, h=1): return 3 * h / 10 * (y[0] + 5 * y[1] + y[2] + 6 * y[3] + y[4] + 5 * y[5] + y[6])

# ---------------------------------------------------------------- ODE  dy/dx = x + y, y(0) = 1, exact y = 2e^x - x - 1
def fo(x, y): return x + y
def exact(x): return 2 * math.exp(x) - x - 1
def picard(x): return [1 + x + x * x / 2, 1 + x + x * x + x ** 3 / 6, 1 + x + x * x + x ** 3 / 3 + x ** 4 / 24]
def taylor(x): return 1 + x + x * x + x ** 3 / 3 + x ** 4 / 12   # y0=1, y'=1, y''=2, y'''=2, y''''=2
def euler(h, n):
    x, y = 0.0, 1.0; rows = []
    for _ in range(n): y = y + h * fo(x, y); x = round(x + h, 10); rows.append((x, y))
    return rows
def mod_euler(h=0.1, n=2, tol=5e-7):
    x, y = 0.0, 1.0; out = []
    for _ in range(n):
        yp = y + h * fo(x, y); its = [yp]; x1 = round(x + h, 10)
        while True:
            yc = y + h / 2 * (fo(x, y) + fo(x1, its[-1])); its.append(yc)
            if abs(its[-1] - its[-2]) < tol: break
        out.append((x1, its)); x, y = x1, its[-1]
    return out
def rk2(h=0.1, n=2):
    x, y = 0.0, 1.0; rows = []
    for _ in range(n):
        k1 = h * fo(x, y); k2 = h * fo(x + h, y + k1); y = y + (k1 + k2) / 2; x = round(x + h, 10); rows.append((x, k1, k2, y))
    return rows
def rk4(h=0.1, n=4):
    x, y = 0.0, 1.0; rows = []
    for _ in range(n):
        k1 = h * fo(x, y); k2 = h * fo(x + h / 2, y + k1 / 2); k3 = h * fo(x + h / 2, y + k2 / 2); k4 = h * fo(x + h, y + k3)
        y = y + (k1 + 2 * k2 + 2 * k3 + k4) / 6; x = round(x + h, 10); rows.append((x, k1, k2, k3, k4, y))
    return rows
def predictor_corrector(h=0.1):
    ys = [1.0] + [r[-1] for r in rk4(h, 3)]; xs = [0, .1, .2, .3]; fs = [fo(a, b) for a, b in zip(xs, ys)]
    mp = ys[0] + 4 * h / 3 * (2 * fs[1] - fs[2] + 2 * fs[3]); mc = ys[2] + h / 3 * (fs[2] + 4 * fs[3] + fo(.4, mp))
    ap = ys[3] + h / 24 * (55 * fs[3] - 59 * fs[2] + 37 * fs[1] - 9 * fs[0]); ac = ys[3] + h / 24 * (9 * fo(.4, ap) + 19 * fs[3] - 5 * fs[2] + fs[1])
    return ys, fs, mp, mc, ap, ac

# ---------------------------------------------------------------- least squares
LS_X = [1, 2, 3, 4, 5]; LS_Y = [14, 27, 40, 55, 68]
def ls_line(xs, ys):
    n = len(xs); sx = sum(xs); sy = sum(ys); sxy = sum(a * b for a, b in zip(xs, ys)); sxx = sum(a * a for a in xs)
    b = Fr(n * sxy - sx * sy, n * sxx - sx * sx); a = (Fr(sy) - b * sx) / n
    return dict(n=n, sx=sx, sy=sy, sxy=sxy, sxx=sxx), a, b
LP_X = [-2, -1, 0, 1, 2]; LP_Y = [15, 1, 1, 3, 19]
def ls_parabola(xs, ys):
    S = lambda k: sum(x ** k for x in xs); T = lambda k: sum(x ** k * y for x, y in zip(xs, ys))
    M = [[len(xs), S(1), S(2)], [S(1), S(2), S(3)], [S(2), S(3), S(4)]]; r = [T(0), T(1), T(2)]
    steps, ops, sol = gauss_elim(M, r)
    return M, r, sol

if __name__ == '__main__':
    print('root', ROOT, f(ROOT))
    for r in bisection(2, 3, 10): print('bis', r)
    for r in regula_falsi(2, 3, 5): print('rf', r)
    for r in secant(2, 3, 5): print('sec', r)
    for r in newton(2, 3): print('nr', r)
    for r in newton(2.5, 3, g2, dg2): print('nr2', r)
    print('sqrt12', sqrt_newton(12, 3.5, 3), math.sqrt(12))
    for r in fixed_point(2, 6): print('fp', r)
    st, ops, x = gauss_elim(GE_A, GE_b); print('GE', ops, x)
    for m in st: print('  ', [[str(v) for v in r] for r in m])
    gj = gauss_jordan(GE_A, [GE_b]); print('GJ final', [[str(v) for v in r] for r in gj[-1]])
    inv = gauss_jordan(GE_A, [[1, 0, 0], [0, 1, 0], [0, 0, 1]]); print('inverse', [[str(v) for v in r[3:]] for r in inv[-1]])
    L, U = doolittle(LU_A); print('Doolittle L', [[str(v) for v in r] for r in L], 'U', [[str(v) for v in r] for r in U])
    y = fwd(L, LU_b); print('  y', [str(v) for v in y], 'x', [str(v) for v in back(U, y)])
    L, U = crout(LU_A); print('Crout L', [[str(v) for v in r] for r in L], 'U', [[str(v) for v in r] for r in U])
    y = fwd(L, LU_b); print('  y', [str(v) for v in y], 'x', [str(v) for v in back(U, y)])
    for r in jacobi(8): print('jac', [round(v, 4) for v in r])
    for r in seidel(5): print('sei', [round(v, 4) for v in r])
    for r in power(6): print('pow', r[0], [round(v, 4) for v in r[1]], round(r[2], 4), [round(v, 4) for v in r[3]])
    print('diff x^3', diff_table([1, 8, 27, 64, 125]))
    print('missing', missing_term())
    print('NF 1895', newton_forward(POP_X, POP_Y, 1895)); print('NB 1925', newton_backward(POP_X, POP_Y, 1925)); print('pop table', diff_table(POP_Y))
    p, t, res, tv = central(); print('central p', p, 'CY', CY); print('  table', [[round(v, 4) for v in r] for r in t]); print('  ', {k: round(v, 5) for k, v in res.items()}, 'true', round(tv, 5))
    t, s = newton_dd(DD_X, DD_Y, 9); print('DD', [[str(v) for v in r] for r in t], 'f(9)=', s)
    terms, s = lagrange(LG_X, LG_Y, 3); print('Lagrange', [str(v) for v in terms], s)
    t, d1, d2 = nd_at_12(); print('ND y', ND_Y, 'table', [[round(v, 4) for v in r] for r in t], 'd1', d1, 'd2', d2, 'true', math.exp(1.2))
    print('IY', [round(v, 4) for v in IY], 'trap', trap(IY), 's13', simp13(IY), 's38', simp38(IY), 'wed', weddle(IY), 'true', ITRUE)
    print('picard 0.1', picard(.1), 'exact', exact(.1)); print('picard 0.2', picard(.2), 'exact', exact(.2))
    print('taylor', taylor(.1), taylor(.2))
    print('euler', euler(.1, 2), [exact(.1), exact(.2)])
    print('mod euler', mod_euler())
    print('rk2', rk2()); print('rk4', rk4())
    ys, fs, mp, mc, ap, ac = predictor_corrector(); print('PC ys', ys, 'fs', fs, 'milne', mp, mc, 'adams', ap, ac, 'exact', exact(.4))
    print('LS line', ls_line(LS_X, LS_Y)); print('LS parabola', ls_parabola(LP_X, LP_Y))

# ---------------------------------------------------------------- second RK4 example and practice-question answers
def rk4_general(fn, x, y, h, n):
    rows = []
    for _ in range(n):
        k1 = h * fn(x, y); k2 = h * fn(x + h / 2, y + k1 / 2); k3 = h * fn(x + h / 2, y + k2 / 2); k4 = h * fn(x + h, y + k3)
        y = y + (k1 + 2 * k2 + 2 * k3 + k4) / 6; x = round(x + h, 10); rows.append((x, k1, k2, k3, k4, y))
    return rows
def solve_root(g, a, b):
    for _ in range(200):
        m = (a + b) / 2
        if g(a) * g(m) <= 0: b = m
        else: a = m
    return (a + b) / 2
def practice():
    out = {}
    out['bis'] = solve_root(lambda x: x ** 3 - x - 1, 1, 2)
    out['sqrt28'] = sqrt_newton(28, 5, 4)[-1]
    out['xecos'] = solve_root(lambda x: x * math.exp(x) - math.cos(x), 0, 1)
    out['omega'] = solve_root(lambda x: x - math.exp(-x), 0, 1)
    out['ge2'] = gauss_elim([[1, 1, 1], [2, 1, 3], [3, 3, 4]], [6, 13, 20])[2]      # rows reordered so no zero pivot appears
    A = [[27, 6, -1], [6, 15, 2], [1, 1, 54]]; b = [85, 72, 110]; x = [0.0] * 3
    for _ in range(30):
        for i in range(3): x[i] = (b[i] - sum(A[i][j] * x[j] for j in range(3) if j != i)) / A[i][i]
    out['gs2'] = x
    B = [[2, 0, 1], [0, 2, 0], [1, 0, 2]]; v = [1.0, 0.0, 0.0]
    for _ in range(40):
        y = [sum(B[i][j] * v[j] for j in range(3)) for i in range(3)]; lam = max(y, key=abs); v = [t / lam for t in y]
    out['pow2'] = (lam, v)
    out['nf2'] = newton_forward([1, 2, 3, 4, 5], [1, 8, 27, 64, 125], 1.5)[2]
    out['lag2'] = lagrange([1, 3, 4], [1, 27, 64], 2)[1]
    out['miss2'] = Fr(32 + 6 * 7 - 4 * 5 + 2, 4)
    y = [1 / (1 + (i / 4) ** 2) for i in range(5)]; out['s13pi'] = simp13(y, 0.25)
    y = [1 / (1 + i / 6) for i in range(7)]; out['s38ln'] = simp38(y, 1 / 6)
    out['rk4p'] = rk4_general(lambda x, y: y - x, 0, 2, 0.1, 1)[-1][-1]; out['rk4p_exact'] = math.exp(0.1) + 0.1 + 1
    out['eul2'] = 0.81; out['eul2_exact'] = math.exp(-0.2)
    return out
