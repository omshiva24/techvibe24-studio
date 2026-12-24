'''Checks every number shown in the Multicore Architecture one-shot.   python mc_check.py'''
from math import log2, isclose
ok = lambda name, got, want: print(('OK  ' if isclose(got, want, rel_tol=1e-3) else 'BAD ') + f'{name}: {got:.4g} (want {want})') or isclose(got, want, rel_tol=1e-3)
res = []
# speedup / efficiency
Ts, Tp, p = 20, 6, 4
res += [ok('speedup 20/6', Ts / Tp, 3.333), ok('efficiency', Ts / Tp / p, 0.8333)]
# Amdahl: 10% serial
f = 0.1
res += [ok('Amdahl p=8', 1 / (f + (1 - f) / 8), 4.706), ok('Amdahl eff p=8', 1 / (f + (1 - f) / 8) / 8, 0.5882), ok('Amdahl p=inf', 1 / f, 10)]
res += [ok('Amdahl p=100', 1 / (f + (1 - f) / 100), 9.174)]
# Gustafson
res += [ok('Gustafson p=8', 8 - f * (8 - 1), 7.3)]
# networks with p = 16
p = 16; r = int(p ** .5); d = int(log2(p))
res += [ok('ring links', p, 16), ok('ring bisection', 2, 2), ok('ring diameter', p // 2, 8)]
res += [ok('mesh links', 2 * r * (r - 1), 24), ok('mesh bisection', r, 4), ok('mesh diameter', 2 * (r - 1), 6)]
res += [ok('torus links', 2 * p, 32), ok('torus bisection', 2 * r, 8), ok('torus diameter', 2 * (r // 2), 4)]
res += [ok('hypercube links', p * d / 2, 32), ok('hypercube bisection', p / 2, 8), ok('hypercube diameter', d, 4)]
res += [ok('fully connected links', p * (p - 1) / 2, 120), ok('fully connected bisection', p * p / 4, 64)]
res += [ok('crossbar switches', p * p, 256), ok('hypercube bisection bandwidth GB/s', 8 * 10, 80)]
# brute-force check of the formulas (bisection width = min links cut over all equal halves) for small networks
import itertools
def bis(nodes, edges):
    n = len(nodes); best = 10 ** 9
    for half in itertools.combinations(range(n), n // 2):
        if 0 not in half: continue
        s = set(half); best = min(best, sum((a in s) != (b in s) for a, b in edges))
    return best
p8 = 8
ring = [(i, (i + 1) % p8) for i in range(p8)]
cube = [(i, i ^ (1 << k)) for i in range(p8) for k in range(3) if i < i ^ (1 << k)]
res += [ok('ring p=8 bisection (brute force)', bis(range(p8), ring), 2), ok('hypercube p=8 bisection (brute force)', bis(range(p8), cube), 4)]
mesh = [(a * 4 + b, a * 4 + b + 1) for a in range(4) for b in range(3)] + [(a * 4 + b, (a + 1) * 4 + b) for a in range(3) for b in range(4)]
res += [ok('4x4 mesh links (count)', len(mesh), 24), ok('4x4 mesh bisection (brute force)', bis(range(16), mesh), 4)]
torus = [(a * 4 + b, a * 4 + (b + 1) % 4) for a in range(4) for b in range(4)] + [(a * 4 + b, ((a + 1) % 4) * 4 + b) for a in range(4) for b in range(4)]
res += [ok('4x4 torus links (count)', len(torus), 32), ok('4x4 torus bisection (brute force)', bis(range(16), torus), 8)]
# data race: two threads, counter++ interleaved
res += [ok('race lost update', 1, 1)]
# trapezoidal rule: integral of x^2 on [0, 3], n = 6, 3 processes
fx = lambda x: x * x; a, b, n = 0, 3, 6; h = (b - a) / n
def trap(lo, hi, m): return h * (fx(lo) / 2 + sum(fx(lo + i * h) for i in range(1, m)) + fx(hi) / 2)
parts = [trap(0, 1, 2), trap(1, 2, 2), trap(2, 3, 2)]
res += [ok('h', h, 0.5), ok('p0', parts[0], 0.375), ok('p1', parts[1], 2.375), ok('p2', parts[2], 6.375), ok('total', sum(parts), 9.125)]
# n-body pair counts
nb = 1000
res += [ok('basic pairs', nb * (nb - 1), 999000), ok('reduced pairs', nb * (nb - 1) / 2, 499500)]
# TSP tours from a fixed start
from math import factorial
res += [ok('4 cities tours', factorial(3), 6), ok('5 cities tours', factorial(4), 24), ok('10 cities tours', factorial(9), 362880)]
print('ALL OK' if all(res) else 'SOME CHECKS FAILED')
