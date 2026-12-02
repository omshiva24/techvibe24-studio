'''Analysis of Algorithms one-shot: narration beats + handwritten note elements.
Syllabus (5 units) as shared by a viewer. Every number in a worked example comes from aa_numericals.py.
Chapters live in parts/*.py (run in this namespace, in order).
Markup inside text: [r:red] [g:green] [k:black] [h:yellow highlight] [p:pink highlight]'''
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from aa_numericals import *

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

CHAPTERS = [
 (1, 'Algorithms: The Basics', ['What an algorithm is', 'Properties & pseudocode', 'Best, worst, average case'], 4),
 (2, 'Asymptotic Notations', ['Big O, Omega, Theta', 'Little o, little omega', 'Proofs with c and n₀'], 5),
 (3, 'Calculating Complexity', ['Loops step by step', 'Recurrences', 'Master theorem'], 5),
 (4, 'Divide & Conquer', ['The 3-step recipe', 'Binary search trace', 'O(log n) proof'], 4),
 (5, 'Merge Sort', ['Split and merge', 'Full trace', 'O(n log n) always'], 5),
 (6, 'Quick Sort', ['Partition step by step', 'Best vs worst case', 'Random pivot'], 5),
 (7, "Strassen's Method", ['8 vs 7 multiplications', 'M1 to M7 worked out', 'O(n^2.81)'], 4),
 (8, 'Greedy & Knapsack', ['The greedy choice', 'Fractional knapsack', 'Why greedy fails for 0/1'], 5),
 (9, 'Job Sequencing', ['Profit-first rule', 'Slot filling trace', 'Complexity'], 4),
 (10, 'Optimal Merge Patterns', ['Two smallest first', 'Merge tree', 'Total cost'], 3),
 (11, 'Minimum Spanning Trees', ["Kruskal's algorithm", "Prim's algorithm", 'Compare both'], 5),
 (12, 'DP & Matrix Chain', ['Overlapping subproblems', 'Matrix chain table', 'Best brackets'], 5),
 (13, 'Longest Common Subsequence', ['Fill the LCS table', 'Trace back', 'O(mn)'], 5),
 (14, '0/1 Knapsack (DP)', ['DP table', 'Which items?', 'Greedy vs DP'], 5),
 (15, 'Branch & Bound: TSP', ['Reduced cost matrix', 'State space tree', 'Optimal tour'], 5),
 (16, 'Lower Bound Theory', ['Decision trees', 'Sorting needs n log n', 'Searching & max-min'], 3),
 (17, 'Backtracking: N-Queens', ['State space tree', '4-queens trace', 'Backtracking vs B&B'], 4),
 (18, 'Naive & Rabin-Karp', ['Naive string matching', 'Rolling hash', 'Spurious hits'], 4),
 (19, 'KMP & Boyer-Moore', ['Prefix function', 'KMP trace', 'Bad character rule'], 5),
 (20, 'Assignment Problems', ['Formulation', 'Hungarian method', 'Quadratic assignment'], 4),
 (21, 'Randomized Algorithms', ['Las Vegas vs Monte Carlo', "Karger's min-cut", 'Randomized 2-SAT'], 4),
 (22, 'Flow & Scheduling Problems', ['Multicommodity flow', 'Flow shop scheduling', 'Network capacity assignment'], 3),
 (23, 'P, NP & NP-Complete', ['Decision problems', 'P, NP, NP-hard, NP-complete', "Cook's theorem"], 5),
 (24, 'Proving NP-Completeness', ['Reductions', 'SAT and 3-SAT', 'Vertex cover proof'], 5),
 (25, 'Approximation Algorithms', ['Vertex cover: 2-approx', 'Set cover: greedy', 'Approximation ratio'], 4),
 (26, 'Revision & Exam Questions', ['All complexities', 'Most asked questions', 'Exam tips'], 5),
]
def chapter(i, say=None):
    n, t, subs, stars = CHAPTERS[i - 1]
    p = page(t, n, kind='chapter', num=n, subs=subs, stars=stars)
    beat(p, say or f'Chapter {n}. ' + t.replace('&', 'and'))
    return p

for part in sorted(os.listdir(f'{HERE}/parts')):
    if part.endswith('.py'): exec(open(f'{HERE}/parts/{part}').read())

if __name__ == '__main__':
    json.dump({'pages': PAGES, 'chapters': CHAPTERS}, open(f'{HERE}/aa_script.json', 'w'), indent=1, ensure_ascii=False)
    nb = sum(len(p['beats']) for p in PAGES); nw = sum(len(b['say'].split()) for p in PAGES for b in p['beats'])
    print('pages', len(PAGES), 'beats', nb, 'words', nw, 'est minutes', round(nw / 150, 1))
