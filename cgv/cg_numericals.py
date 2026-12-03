'''Every worked example of the Computer Graphics one-shot, computed and checked here (python3 cg_numericals.py prints them all).'''
import math, colorsys
from fractions import Fraction as Fr

# ------------------------------------------------------------------ UNIT 1: frame buffer
def frame_buffer(w, h, bits):
    b = w * h * bits // 8
    return b, b / 1024 / 1024, 2 ** bits
def pixel_time_ns(w, h, hz): return 1e9 / (w * h * hz)

# ------------------------------------------------------------------ UNIT 2: scan conversion
def dda(x0, y0, x1, y1):
    dx, dy = x1 - x0, y1 - y0; steps = max(abs(dx), abs(dy)); xi, yi = dx / steps, dy / steps
    x, y = float(x0), float(y0); out = [(0, x, y, round(x), round(y))]
    for k in range(1, steps + 1):
        x += xi; y += yi; out.append((k, x, y, int(math.floor(x + .5)), int(math.floor(y + .5))))
    return xi, yi, out
def bresenham(x0, y0, x1, y1):            # 0 < m < 1
    dx, dy = x1 - x0, y1 - y0; p = 2 * dy - dx; x, y = x0, y0; out = [(None, x, y)]
    for k in range(dx):
        pk = p
        if p < 0: p += 2 * dy
        else: y += 1; p += 2 * dy - 2 * dx
        x += 1; out.append((pk, x, y))
    return 2 * dy, 2 * dy - 2 * dx, out
def midpoint_circle(r):
    x, y, p = 0, r, 1 - r; out = []
    while x < y:
        pk = p; x += 1
        if p < 0: p += 2 * x + 1
        else: y -= 1; p += 2 * x + 1 - 2 * y
        out.append((pk, x, y))
    return out
def midpoint_ellipse(rx, ry):
    rx2, ry2 = rx * rx, ry * ry; x, y = 0, ry; p = ry2 - rx2 * ry + rx2 / 4; r1 = []
    while 2 * ry2 * x < 2 * rx2 * y:
        pk = p; x += 1
        if p < 0: p += 2 * ry2 * x + ry2
        else: y -= 1; p += 2 * ry2 * x - 2 * rx2 * y + ry2
        r1.append((pk, x, y, 2 * ry2 * x, 2 * rx2 * y))
    p = ry2 * (x + .5) ** 2 + rx2 * (y - 1) ** 2 - rx2 * ry2; r2 = []
    while y > 0:
        pk = p; y -= 1
        if p > 0: p += rx2 - 2 * rx2 * y
        else: x += 1; p += 2 * ry2 * x - 2 * rx2 * y + rx2
        r2.append((pk, x, y))
    return r1, r2

# ------------------------------------------------------------------ fill: scan-line intersections, odd-even, winding
def scan_intersections(poly, y):
    xs = []
    n = len(poly)
    for i in range(n):
        (x1, y1), (x2, y2) = poly[i], poly[(i + 1) % n]
        if y1 == y2: continue
        if min(y1, y2) <= y < max(y1, y2): xs.append(x1 + (y - y1) * (x2 - x1) / (y2 - y1))
    return sorted(xs)
def odd_even(poly, pt):
    x, y = pt; c = 0; n = len(poly)
    for i in range(n):
        (x1, y1), (x2, y2) = poly[i], poly[(i + 1) % n]
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1): c += 1
    return c
def winding(poly, pt):
    x, y = pt; w = 0; n = len(poly)
    for i in range(n):
        (x1, y1), (x2, y2) = poly[i], poly[(i + 1) % n]
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1): w += 1 if y2 > y1 else -1
    return w
def flood_order(grid, seed, conn=4):
    '''grid: list of strings, '#' boundary, '.' empty. returns fill order of cells (BFS-free recursion order like the classic stack algorithm)'''
    R, C = len(grid), len(grid[0]); seen = set(); order = []; st = [seed]
    nb = [(1, 0), (-1, 0), (0, 1), (0, -1)] + ([(1, 1), (1, -1), (-1, 1), (-1, -1)] if conn == 8 else [])
    while st:
        r, c = st.pop()
        if (r, c) in seen or not (0 <= r < R and 0 <= c < C) or grid[r][c] == '#': continue
        seen.add((r, c)); order.append((r, c))
        for dr, dc in reversed(nb): st.append((r + dr, c + dc))
    return order

# ------------------------------------------------------------------ UNIT 3: 2D transforms (homogeneous)
def mm(A, B): return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
def T2(tx, ty): return [[1, 0, tx], [0, 1, ty], [0, 0, 1]]
def S2(sx, sy): return [[sx, 0, 0], [0, sy, 0], [0, 0, 1]]
def R2(deg):
    c, s = round(math.cos(math.radians(deg)), 10), round(math.sin(math.radians(deg)), 10)
    return [[c, -s, 0], [s, c, 0], [0, 0, 1]]
def apply2(M, pts): return [(round(M[0][0] * x + M[0][1] * y + M[0][2], 4), round(M[1][0] * x + M[1][1] * y + M[1][2], 4)) for x, y in pts]
REFL = {'x-axis': [[1, 0, 0], [0, -1, 0], [0, 0, 1]], 'y-axis': [[-1, 0, 0], [0, 1, 0], [0, 0, 1]], 'origin': [[-1, 0, 0], [0, -1, 0], [0, 0, 1]],
        'y = x': [[0, 1, 0], [1, 0, 0], [0, 0, 1]], 'y = -x': [[0, -1, 0], [-1, 0, 0], [0, 0, 1]]}
def SHX(sh): return [[1, sh, 0], [0, 1, 0], [0, 0, 1]]
def SHY(sh): return [[1, 0, 0], [sh, 1, 0], [0, 0, 1]]
def win2view(xw, yw, W, V):
    (xwmin, ywmin, xwmax, ywmax), (xvmin, yvmin, xvmax, yvmax) = W, V
    sx = (xvmax - xvmin) / (xwmax - xwmin); sy = (yvmax - yvmin) / (ywmax - ywmin)
    return sx, sy, xvmin + (xw - xwmin) * sx, yvmin + (yw - ywmin) * sy

# ------------------------------------------------------------------ clipping
def outcode(x, y, W):
    xmin, ymin, xmax, ymax = W; c = ''
    c += '1' if y > ymax else '0'; c += '1' if y < ymin else '0'; c += '1' if x > xmax else '0'; c += '1' if x < xmin else '0'
    return c          # TBRL (top bottom right left)
def cohen_sutherland(p1, p2, W):
    xmin, ymin, xmax, ymax = W; (x1, y1), (x2, y2) = p1, p2; log = []
    while True:
        c1, c2 = outcode(x1, y1, W), outcode(x2, y2, W)
        if c1 == c2 == '0000': log.append(('accept', (x1, y1), (x2, y2))); return (x1, y1), (x2, y2), log
        if int(c1, 2) & int(c2, 2): log.append(('reject', c1, c2)); return None, None, log
        c = c1 if c1 != '0000' else c2; m = (y2 - y1) / (x2 - x1) if x2 != x1 else None
        if c[0] == '1': y = ymax; x = x1 + (y - y1) / m if m else x1; edge = 'top'
        elif c[1] == '1': y = ymin; x = x1 + (y - y1) / m if m else x1; edge = 'bottom'
        elif c[2] == '1': x = xmax; y = y1 + m * (x - x1); edge = 'right'
        else: x = xmin; y = y1 + m * (x - x1); edge = 'left'
        x, y = round(x, 4), round(y, 4)
        if c == c1: log.append(('clip P1', c1, edge, (x, y))); x1, y1 = x, y
        else: log.append(('clip P2', c2, edge, (x, y))); x2, y2 = x, y
def liang_barsky(p1, p2, W):
    xmin, ymin, xmax, ymax = W; (x1, y1), (x2, y2) = p1, p2; dx, dy = x2 - x1, y2 - y1
    P = [-dx, dx, -dy, dy]; Q = [x1 - xmin, xmax - x1, y1 - ymin, ymax - y1]; u1, u2 = 0, 1; rows = []
    for p, q, nm in zip(P, Q, ['left', 'right', 'bottom', 'top']):
        r = Fr(q, p) if p else None
        rows.append((nm, p, q, r))
        if p == 0:
            if q < 0: return rows, None
        elif p < 0: u1 = max(u1, r)
        else: u2 = min(u2, r)
    if u1 > u2: return rows, None
    return rows, (u1, u2, (x1 + u1 * dx, y1 + u1 * dy), (x1 + u2 * dx, y1 + u2 * dy))
def sutherland_hodgman(poly, W):
    xmin, ymin, xmax, ymax = W
    edges = [('left', lambda p: p[0] >= xmin, lambda a, b: (xmin, a[1] + (b[1] - a[1]) * (xmin - a[0]) / (b[0] - a[0]))),
             ('right', lambda p: p[0] <= xmax, lambda a, b: (xmax, a[1] + (b[1] - a[1]) * (xmax - a[0]) / (b[0] - a[0]))),
             ('bottom', lambda p: p[1] >= ymin, lambda a, b: (a[0] + (b[0] - a[0]) * (ymin - a[1]) / (b[1] - a[1]), ymin)),
             ('top', lambda p: p[1] <= ymax, lambda a, b: (a[0] + (b[0] - a[0]) * (ymax - a[1]) / (b[1] - a[1]), ymax))]
    stages = []; out = poly
    for nm, inside, cut in edges:
        inp, out = out, []
        for i in range(len(inp)):
            s, e = inp[i - 1], inp[i]
            if inside(e):
                if not inside(s): out.append(tuple(round(v, 3) for v in cut(s, e)))
                out.append(e)
            elif inside(s): out.append(tuple(round(v, 3) for v in cut(s, e)))
        stages.append((nm, out))
    return stages

# ------------------------------------------------------------------ UNIT 4: 3D
def plane(p1, p2, p3):
    (x1, y1, z1), (x2, y2, z2), (x3, y3, z3) = p1, p2, p3
    A = y1 * (z2 - z3) + y2 * (z3 - z1) + y3 * (z1 - z2); B = z1 * (x2 - x3) + z2 * (x3 - x1) + z3 * (x1 - x2)
    C = x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2); D = -x1 * (y2 * z3 - y3 * z2) - x2 * (y3 * z1 - y1 * z3) - x3 * (y1 * z2 - y2 * z1)
    return A, B, C, D
def T3(tx, ty, tz): return [[1, 0, 0, tx], [0, 1, 0, ty], [0, 0, 1, tz], [0, 0, 0, 1]]
def S3(sx, sy, sz): return [[sx, 0, 0, 0], [0, sy, 0, 0], [0, 0, sz, 0], [0, 0, 0, 1]]
def R3(axis, deg):
    c, s = round(math.cos(math.radians(deg)), 10), round(math.sin(math.radians(deg)), 10)
    if axis == 'z': return [[c, -s, 0, 0], [s, c, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
    if axis == 'x': return [[1, 0, 0, 0], [0, c, -s, 0], [0, s, c, 0], [0, 0, 0, 1]]
    return [[c, 0, s, 0], [0, 1, 0, 0], [-s, 0, c, 0], [0, 0, 0, 1]]
def apply3(M, p): x, y, z = p; return tuple(round(M[i][0] * x + M[i][1] * y + M[i][2] * z + M[i][3], 4) for i in range(3))
def perspective(p, d): x, y, z = p; return round(x * d / z, 4), round(y * d / z, 4)
def oblique(p, L, phi): x, y, z = p; return round(x + z * L * math.cos(math.radians(phi)), 3), round(y + z * L * math.sin(math.radians(phi)), 3)
def bezier(P, u):
    n = len(P) - 1
    return tuple(round(sum(math.comb(n, k) * u ** k * (1 - u) ** (n - k) * P[k][d] for k in range(n + 1)), 4) for d in range(2))
def casteljau(P, u):
    levels = [P]
    while len(levels[-1]) > 1:
        L = levels[-1]; levels.append([tuple(round((1 - u) * a[d] + u * b[d], 4) for d in range(2)) for a, b in zip(L, L[1:])])
    return levels
def bspline3(P, u):          # uniform cubic B-spline segment from P[0..3]
    b = [(1 - u) ** 3 / 6, (3 * u ** 3 - 6 * u ** 2 + 4) / 6, (-3 * u ** 3 + 3 * u ** 2 + 3 * u + 1) / 6, u ** 3 / 6]
    return tuple(round(sum(b[k] * P[k][d] for k in range(4)), 4) for d in range(2))
def hermite(P0, P1, D0, D1, u):
    h = [2 * u ** 3 - 3 * u ** 2 + 1, -2 * u ** 3 + 3 * u ** 2, u ** 3 - 2 * u ** 2 + u, u ** 3 - u ** 2]
    return tuple(round(h[0] * P0[d] + h[1] * P1[d] + h[2] * D0[d] + h[3] * D1[d], 4) for d in range(2))

# ------------------------------------------------------------------ UNIT 5: illumination, halftone, colour
def phong(ka, Ia, kd, Il, NL_deg, ks, RV_deg, n):
    a = ka * Ia; d = kd * Il * math.cos(math.radians(NL_deg)); s = ks * Il * math.cos(math.radians(RV_deg)) ** n
    return round(a, 4), round(d, 4), round(s, 4), round(a + d + s, 4)
BAYER2 = [[0, 2], [3, 1]]
def bayer(n):
    D = BAYER2
    while len(D) < n:
        m = len(D); D = [[4 * D[i % m][j % m] + [0, 2, 3, 1][(i // m) * 2 + (j // m)] for j in range(2 * m)] for i in range(2 * m)]
    return D
def ordered_dither(I, D):
    n = len(D); return [[1 if I[i][j] > D[i % n][j % n] else 0 for j in range(len(I[0]))] for i in range(len(I))]
def floyd(I):
    I = [[float(v) for v in r] for r in I]; R, C = len(I), len(I[0]); out = [[0] * C for _ in range(R)]; steps = []
    for i in range(R):
        for j in range(C):
            old = I[i][j]; new = 1 if old >= .5 else 0; out[i][j] = new; e = old - new; steps.append((i, j, round(old, 4), new, round(e, 4)))
            for di, dj, w in [(0, 1, 7), (1, -1, 3), (1, 0, 5), (1, 1, 1)]:
                if 0 <= i + di < R and 0 <= j + dj < C: I[i + di][j + dj] += e * w / 16
    return out, steps
def chroma(X, Y, Z): s = X + Y + Z; return round(X / s, 4), round(Y / s, 4), round(Z / s, 4)
def rgb2yiq(r, g, b): return round(.299 * r + .587 * g + .114 * b, 4), round(.596 * r - .275 * g - .321 * b, 4), round(.212 * r - .528 * g + .311 * b, 4)
def rgb2hsv(r, g, b): h, s, v = colorsys.rgb_to_hsv(r, g, b); return round(h * 360, 2), round(s, 4), round(v, 4)
def rgb2hls(r, g, b): h, l, s = colorsys.rgb_to_hls(r, g, b); return round(h * 360, 2), round(l, 4), round(s, 4)
def hsv2rgb(h, s, v): return tuple(round(c, 4) for c in colorsys.hsv_to_rgb(h / 360, s, v))

# ------------------------------------------------------------------ UNIT 6: animation, fractals, ray tracing
def tween(p0, p1, frames):
    return [(f, round(p0[0] + (p1[0] - p0[0]) * f / frames, 3), round(p0[1] + (p1[1] - p0[1]) * f / frames, 3)) for f in range(frames + 1)]
def ease_in_out(n): return [round((1 - math.cos(math.pi * k / (n + 1))) / 2, 4) for k in range(n + 2)]
def morph_edges(Lk, Lk1):
    Lmax, Lmin = max(Lk, Lk1), min(Lk, Lk1); Ne = Lmax % Lmin; Ns = Lmax // Lmin
    return Ne, Ns, Ne * (Ns + 1) + (Lmin - Ne) * Ns
def lsystem(axiom, rules, n):
    s = axiom
    for _ in range(n): s = ''.join(rules.get(ch, ch) for ch in s)
    return s
def turtle(s, angle, start=0, step=1, draw='F'):
    x, y, a = 0.0, 0.0, start; pts = [(x, y)]; st = []
    for ch in s:
        if ch in draw: x += step * math.cos(math.radians(a)); y += step * math.sin(math.radians(a)); pts.append((round(x, 6), round(y, 6)))
        elif ch == '+': a += angle
        elif ch == '-': a -= angle
        elif ch == '[': st.append((x, y, a))
        elif ch == ']': x, y, a = st.pop(); pts.append(None); pts.append((x, y))
    return pts
def frac_dim(N, s): return round(math.log(N) / math.log(1 / s), 4)
def ray_sphere(O, Dv, C, r):
    L = math.sqrt(sum(d * d for d in Dv)); d = [v / L for v in Dv]
    oc = [O[i] - C[i] for i in range(3)]; b = 2 * sum(d[i] * oc[i] for i in range(3)); c = sum(v * v for v in oc) - r * r
    disc = b * b - 4 * c
    if disc < 0: return d, b, c, disc, None
    t1, t2 = (-b - math.sqrt(disc)) / 2, (-b + math.sqrt(disc)) / 2
    P = tuple(round(O[i] + t1 * d[i], 4) for i in range(3)); N = tuple(round((P[i] - C[i]) / r, 4) for i in range(3))
    return d, b, c, disc, (round(t1, 4), round(t2, 4), P, N)

# ------------------------------------------------------------------ the examples used in the video
DDA_L = (2, 3, 9, 8); BRES_L = (20, 10, 30, 18); CIRC_R = 10; ELL = (8, 6)
FILL_POLY = [(2, 2), (10, 2), (10, 8), (6, 5), (2, 8)]; FILL_Y = 6
STAR = [(5, 0), (8, 9), (0, 3), (10, 3), (2, 9)]          # self-intersecting star (pentagram)
TRI = [(2, 2), (6, 2), (4, 5)]
WIN = (20, 40, 80, 80); VIEW = (30, 40, 60, 60); WPT = (30, 80)
CSW = (10, 10, 80, 60); CS_LINES = [((20, 20), (50, 40)), ((0, 70), (30, 90)), ((5, 20), (90, 50)), ((40, 0), (100, 30))]
LBW = (10, 10, 80, 60); LB_LINE = ((0, 20), (90, 50))
SH_POLY = [(20, 20), (90, 30), (60, 80), (0, 60)]; SH_W = (10, 10, 80, 70)
PLANE_PTS = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]; P3 = (2, 3, 4)
BEZ = [(0, 0), (1, 3), (4, 3), (5, 0)]
PHONG = dict(ka=.2, Ia=.5, kd=.6, Il=1, NL_deg=60, ks=.3, RV_deg=30, n=10)
DITHER_I = [[.2, .6, .4, .9], [.7, .1, .5, .3], [.3, .8, .2, .6], [.9, .4, .7, .1]]
FS_I = [[.4, .6], [.7, .2]]
RAY = ((0, 0, 0), (0, 3, 4), (0, 5, 10), 3)

if __name__ == '__main__':
    print('FB 1024x768x24', frame_buffer(1024, 768, 24), 'FB 640x480x8', frame_buffer(640, 480, 8), 'pixel ns', round(pixel_time_ns(1024, 768, 60), 2))
    xi, yi, d = dda(*DDA_L); print('DDA', xi, yi, [(k, round(x, 3), round(y, 3), rx, ry) for k, x, y, rx, ry in d])
    a, b, br = bresenham(*BRES_L); print('BRES', a, b, br)
    print('CIRCLE', midpoint_circle(CIRC_R))
    r1, r2 = midpoint_ellipse(*ELL); print('ELL r1', r1); print('ELL r2', r2)
    print('scan y=6', scan_intersections(FILL_POLY, FILL_Y), 'y=3', scan_intersections(FILL_POLY, 3))
    for pt in [(5, 4), (5, 7), (5, 5)]: print('star', pt, 'odd-even crossings', odd_even(STAR, pt), 'winding', winding(STAR, pt))
    print('scale 2 about A', apply2(mm(T2(2, 2), mm(S2(2, 2), T2(-2, -2))), TRI))
    print('rot 90 origin', apply2(R2(90), TRI), 'rot 90 about A', apply2(mm(T2(2, 2), mm(R2(90), T2(-2, -2))), TRI), 'matrix', mm(T2(2, 2), mm(R2(90), T2(-2, -2))))
    print('translate (3,1)', apply2(T2(3, 1), TRI), 'rot45 of (4,3)', apply2(R2(45), [(4, 3)]))
    for k, M in REFL.items(): print('refl', k, apply2(M, TRI))
    print('shear x 2', apply2(SHX(2), [(0, 0), (1, 0), (1, 1), (0, 1)]), 'shear y 2', apply2(SHY(2), [(0, 0), (1, 0), (1, 1), (0, 1)]))
    print('w2v', win2view(*WPT, WIN, VIEW))
    for L in CS_LINES: print('CS', L, outcode(*L[0], CSW), outcode(*L[1], CSW), cohen_sutherland(*L, CSW))
    print('LB', liang_barsky(*LB_LINE, LBW))
    for nm, out in sutherland_hodgman(SH_POLY, SH_W): print('SH', nm, out)
    print('plane', plane(*PLANE_PTS), 'test (2,3,4):', sum(c * v for c, v in zip(plane(*PLANE_PTS)[:3], P3)) + plane(*PLANE_PTS)[3])
    print('3D T(2,-1,3)', apply3(T3(2, -1, 3), P3), 'S3 2 about origin', apply3(S3(2, 2, 2), P3), 'S about (1,1,1)', apply3(mm(T3(1, 1, 1), mm(S3(2, 2, 2), T3(-1, -1, -1))), P3))
    for ax in 'xyz': print('rot', ax, 90, apply3(R3(ax, 90), P3))
    print('persp d=3 (6,4,12)', perspective((6, 4, 12), 3), 'cavalier', oblique(P3, 1, 45), 'cabinet', oblique(P3, .5, 45))
    print('bez', [bezier(BEZ, u) for u in (0, .25, .5, .75, 1)], 'casteljau .5', casteljau(BEZ, .5))
    print('bspline u0', bspline3(BEZ, 0), 'u1', bspline3(BEZ, 1), 'u.5', bspline3(BEZ, .5))
    print('hermite .5', hermite((0, 0), (4, 0), (4, 4), (4, -4), .5))
    print('phong', phong(**PHONG))
    print('bayer4', bayer(4)); D4 = [[v / 16 for v in r] for r in bayer(4)]
    print('dither', ordered_dither(DITHER_I, D4)); print('floyd', floyd(FS_I))
    print('chroma', chroma(.4, .3, .3), chroma(1, 1, 1))
    print('yiq', rgb2yiq(1, 0, 0), rgb2yiq(1, 1, 1), rgb2yiq(.8, .4, .2)); print('hsv', rgb2hsv(.8, .4, .2), 'hls', rgb2hls(.8, .4, .2), 'hsv2rgb', hsv2rgb(20, .75, .8))
    print('cmy of (1,.5,0)', tuple(1 - v for v in (1, .5, 0)))
    print('tween', tween((0, 0), (100, 50), 4)); print('ease', ease_in_out(3)); print('morph 3->4', morph_edges(3, 4), '5->8', morph_edges(5, 8))
    print('dims koch', frac_dim(4, 1 / 3), 'sierp', frac_dim(3, .5), 'C', frac_dim(2, 1 / math.sqrt(2)))
    print('koch L1', lsystem('F', {'F': 'F+F--F+F'}, 1), 'perimeter', [round(3 * (4 / 3) ** n, 4) for n in range(4)])
    print('dragon', lsystem('FX', {'X': 'X+YF+', 'Y': '-FX-Y'}, 2), 'C', lsystem('F', {'F': '+F--F+'}, 2))
    print('ray', ray_sphere(*RAY))
INF = float('inf')
