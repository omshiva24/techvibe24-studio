'''Numerical Methods one-shot: narration beats + handwritten note elements.
Every number on screen comes from nm_numericals.py.  The chapters live in parts/*.py (run in this namespace, in order).
Markup inside text: [r:red] [g:green] [k:black] [h:yellow highlight] [p:pink highlight]'''
import json, math, os
from fractions import Fraction as Fr
from nm_numericals import *

PAGES = []
def L(n): return 222 + 54 * n            # baseline of ruled line n (0..14)
def page(title, ch, kind='page', **kw): p = dict(kind=kind, title=title, ch=ch, beats=[], **kw); PAGES.append(p); return p
def beat(p, say, *els):
    flat = []
    for e in els:
        if isinstance(e, list): flat += e
        elif e: flat.append(e)
    p['beats'].append({'say': ' '.join(say.split()), 'els': flat})
def T(n, s, x=180, size=38, font='body', color='blue', y=None): return dict(t='text', x=int(round(x)), y=int(round(L(n) if y is None else y)), s=s, size=size, font=font, color=color)
def S(n, s, x=180, color='black', size=42, y=None): return T(n, s, x, size, 'bold', color, y)
def Box(x, y, w, h, label=None, color='black', size=32, fill=None, lc=None): return dict(t='rect', x=round(x), y=round(y), w=round(w), h=round(h), label=label, color=color, size=size, fill=fill, lc=lc or color)
def Ell(x, y, w, h, label=None, color='black', size=32, fill=None, lc=None): return dict(t='ellipse', x=round(x), y=round(y), w=round(w), h=round(h), label=label, color=color, size=size, fill=fill, lc=lc or color)
def Arr(x1, y1, x2, y2, color='black', label=None, lx=0, ly=-14, curve=0, head=True, size=28, both=False, lc=None): return dict(t='arrow', p1=(round(x1), round(y1)), p2=(round(x2), round(y2)), color=color, label=label, lx=round(lx), ly=round(ly), curve=curve, head=head, size=size, both=both, lc=lc or color)
def Ln(pts, color='black', w=4): return dict(t='line', pts=[(round(a), round(b)) for a, b in pts], color=color, w=w)
def Tab(x, y, cw, rh, rows, color='black', size=30, hdr=True, order='row', colors=None, fills=None): return dict(t='table', x=x, y=y, cw=cw, rh=rh, rows=rows, color=color, size=size, hdr=hdr, order=order, colors={f'{r},{c}': v for (r, c), v in (colors or {}).items()}, fills={f'{r},{c}': v for (r, c), v in (fills or {}).items()})
def Stamp(x, y, text='IMP!', color='red', rot=-8, size=34): return dict(t='stamp', x=x, y=y, text=text, color=color, rot=rot, size=size)
def M(x, y, s, size=30, color='black'): return T(0, s, x=x, y=y, size=size, font='mono', color=color)
def Mat(x, y, rows, cw=110, rh=50, size=28, bar=None, color='black', colors=None, fills=None):
    '''matrix drawn as a borderless-looking table; bar = column index after which a | is drawn (augmented)'''
    rows = [[str(v) for v in r] for r in rows]; n = len(rows[0]); out = [Tab(x, y, [cw] * n, rh, rows, color=color, size=size, hdr=False, colors=colors, fills=fills)]
    if bar is not None: out.append(Ln([(x + cw * (bar + 1), y - 6), (x + cw * (bar + 1), y + rh * len(rows) + 6)], 'red', 5))
    return out
def Plot(box, xr, yr, fn, color='blue', n=70, w=4):
    '''hand-drawn graph: returns (P, elements); P maps (x, y) to the screen'''
    X0, Y0, W, H = box; a, b = xr; lo, hi = yr
    P = lambda x, y: (X0 + (x - a) / (b - a) * W, Y0 + H - (y - lo) / (hi - lo) * H)
    pts = [P(a + (b - a) * i / n, fn(a + (b - a) * i / n)) for i in range(n + 1)]
    pts = [(px, py) for px, py in pts if Y0 - 4 <= py <= Y0 + H + 4]
    return P, [Ln([(X0, P(0, 0)[1]), (X0 + W, P(0, 0)[1])], 'black', 3), Ln(pts, color, w)]
def Tick(P, x, label, color='red', below=True, size=26):
    px, py = P(x, 0)
    return [Ln([(px, py - 10), (px, py + 10)], color, 4), T(0, label, x=px - size * .3 * len(label) / 1.1, y=py + (40 if below else -18), size=size, color=color)]
def Dot(p, color='red', r=9): return Ell(p[0] - r, p[1] - r, 2 * r, 2 * r, None, color=color, fill={'red': 'pink', 'green': 'green', 'blue': 'sky'}.get(color))
def f4(v): return f'{v:.4f}'
def f6(v): return f'{v:.6f}'
def sgn(v): return '+' if v > 0 else '-'
def fs(v): return str(v)

CHAPTERS = [
 (1, 'Errors & Basics', ['Why numerical methods?', 'Types of errors', 'Significant figures'], 4),
 (2, 'Bisection Method', ['Sign-change idea', 'Solved example', 'Number of iterations'], 5),
 (3, 'Regula Falsi Method', ['Chord idea', 'Solved example'], 5),
 (4, 'Secant Method', ['Two latest points', 'Solved example'], 4),
 (5, 'Newton-Raphson Method', ['Tangent idea', 'Solved examples', 'Square root formula'], 5),
 (6, 'Fixed-Point Iteration', ['x = phi(x)', 'Convergence condition', 'Compare all 5 methods'], 4),
 (7, 'Gauss Elimination', ['Upper triangular form', 'Back substitution', 'Partial pivoting'], 5),
 (8, 'Gauss-Jordan Method', ['Identity form', 'Inverse of a matrix'], 5),
 (9, 'LU Decomposition', ["Doolittle's method", "Crout's method"], 5),
 (10, 'Gauss-Jacobi & Gauss-Seidel', ['Diagonal dominance', 'Iteration tables', 'Which is faster?'], 5),
 (11, 'Power Method', ['Largest eigenvalue', 'Solved example'], 4),
 (12, 'Finite Differences', ['Operators: shift, forward, backward, central', 'Difference tables', 'Missing terms'], 5),
 (13, 'Newton Forward & Backward', ['Forward formula', 'Backward formula', 'Solved examples'], 5),
 (14, 'Central Difference Formulas', ['Gauss forward & backward', 'Stirling & Bessel', 'Laplace-Everett'], 4),
 (15, 'Unequal Intervals', ["Newton's divided differences", "Lagrange's formula"], 5),
 (16, 'Numerical Differentiation', ['Derivative from tables', 'Solved example'], 4),
 (17, 'Numerical Integration', ['Trapezoidal rule', "Simpson's 1/3 & 3/8", "Weddle's rule"], 5),
 (18, "Picard's & Taylor's Methods", ['Successive approximations', 'Taylor series'], 4),
 (19, "Euler's Methods", ["Euler's method", "Modified Euler's method"], 5),
 (20, 'Runge-Kutta Methods', ['RK2', 'RK4 solved example'], 5),
 (21, 'Predictor-Corrector Methods', ["Milne's method", 'Adams-Bashforth-Moulton'], 4),
 (22, 'Curve Fitting', ['Least squares line', 'Least squares parabola'], 4),
 (23, 'Exam Revision', ['Formula sheet', 'Which method when?', 'Most asked questions'], 5),
]
def chapter(i, say=None):
    n, t, subs, stars = CHAPTERS[i - 1]
    p = page(t, n, kind='chapter', num=n, subs=subs, stars=stars)
    beat(p, say or f'Chapter {n}. {t}.')
    return p

HERE = os.path.dirname(os.path.abspath(__file__))
for part in sorted(os.listdir(f'{HERE}/parts')):
    if part.endswith('.py'): exec(open(f'{HERE}/parts/{part}').read())

if __name__ == '__main__':
    json.dump({'pages': PAGES, 'chapters': CHAPTERS}, open(f'{HERE}/nm_script.json', 'w'), indent=1, ensure_ascii=False)
    nb = sum(len(p['beats']) for p in PAGES); nw = sum(len(b['say'].split()) for p in PAGES for b in p['beats'])
    print('pages', len(PAGES), 'beats', nb, 'words', nw, 'est minutes', round(nw / 150, 1))
