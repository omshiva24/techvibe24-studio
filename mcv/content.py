'''Multicore Architecture and Programming one-shot (all universities: Anna University CS6801/CS8083/CP4292, VTU, JNTU and others).
Narration beats + handwritten note elements. Chapters live in parts/*.py (run in this namespace, in order).
Every numerical on the pages is worked out in the narration and checked in mc_check.py.
Markup inside text: [r:red] [g:green] [k:black] [h:yellow highlight] [p:pink highlight]'''
import os, json, math, sys, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from PIL import ImageFont as _IF

PAGES = []
SPEAK = {'OpenMP': 'Open M P', 'MPI': 'M P I', 'SIMD': 'sim-dee', 'MIMD': 'mim-dee', 'SISD': 'sis-dee', 'MISD': 'mis-dee',
         'SMP': 'S M P', 'DSM': 'D S M', 'UMA': 'U M A', 'NUMA': 'new-ma', 'MSI': 'M S I', 'MESI': 'M E S I', 'CPU': 'C P U', 'CPUs': 'C P Us',
         'GPU': 'G P U', 'GPUs': 'G P Us', 'ILP': 'I L P', 'TLP': 'T L P', 'SMT': 'S M T', 'CMP': 'C M P', 'PCAM': 'P C A M', 'TSP': 'T S P',
         'DFS': 'D F S', 'GHz': 'gigahertz', 'Pthreads': 'P threads', 'POSIX': 'posix', 'API': 'A P I', 'APIs': 'A P Is', 'GATE': 'gate',
         'JNTU': 'J N T U', 'VTU': 'V T U', 'NPTEL': 'N P T E L', 'AI': 'A I', 'FIFO': 'fifo', 'SPMD': 'S P M D', 'I/O': 'I O',
         'L1': 'L one', 'L2': 'L two', 'L3': 'L three'}
_FB = {}
def _f(kind, size):
    k = (kind, size)
    if k not in _FB: _FB[k] = _IF.truetype(f'{HERE}/fonts/' + ('Kalam-Bold.ttf' if kind == 'bold' else 'Kalam-Regular.ttf'), size)
    return _FB[k]
def _plain(s): return re.sub(r'\[[rgkhp]:', '', s).replace(']', '')
def wrap(s, size=34, font='body', maxw=1680):
    out, cur = [], ''
    for w in s.split(' '):
        if not w: continue
        t = (cur + ' ' + w).strip(' ')
        if cur and _f(font, size).getlength(_plain(t)) > maxw: out.append(cur); cur = w
        else: cur = t
    if cur: out.append(cur)
    return out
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
INF = float('inf')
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

def CodeFile(top, path, start=1, end=None, label=None, size=24, gap=36, wrap=None, **kw):
    '''show lines start..end (1-based, inclusive) of a real, tested file in code/; wrap=N folds long lines'''
    lines = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'code', path)).read().rstrip('\n').split('\n')
    sel = [l.rstrip() for l in lines[start - 1:end]]
    if wrap:
        import textwrap
        sel = [w for l in sel for w in (textwrap.wrap(l, wrap, subsequent_indent=' ' * (len(l) - len(l.lstrip()) + 6),
                                                     break_on_hyphens=False, drop_whitespace=False) or [''])]
    return Code(top, sel, label or f'{path}  (lines {start}-{end or len(lines)})', size=size, gap=gap, **kw)
def Out(top, lines, label='output', size=24, gap=36, **kw):
    kw.setdefault('fill', 'sky'); kw.setdefault('color', 'blue')
    return Card(top, lines, label, size=size, gap=gap, lab_color='blue', **kw)
def H(s, n=8): return s[:n] + '…'
def Img(x, y, w, h, src, frame='card'): return dict(t='img', x=round(x), y=round(y), w=round(w), h=round(h), src='shots/' + src, frame=frame)
def ImgW(x, y, w, src, frame='card'):
    '''screenshot at width w, height from its own aspect ratio'''
    from PIL import Image as _I
    W, Hh = _I.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'shots', src)).size
    return Img(x, y, w, w * Hh / W, src, frame)
def ImgH(x, y, h, src, frame='card'):
    from PIL import Image as _I
    W, Hh = _I.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'shots', src)).size
    return Img(x, y, h * W / Hh, h, src, frame)
def HLc(top, gap, i0, n, w=1400, color='yellow'): return HL(180, top + gap * i0 + 6, w, gap * n, color)   # highlight code lines i0..i0+n-1 of a Card

def P(n, s, x=180, size=34, color='blue', font='body', maxw=None):
    '''paragraph starting on ruled line n, wrapped to the page; returns (elements, next free line)'''
    lines = wrap(s, size, font, maxw or (1690 - (x - 180)))
    return [T(n + k, ln, x=x, size=size, font=font, color=color) for k, ln in enumerate(lines)], n + len(lines)
def Q(n, tag, q, opts=None, size=34):
    '''previous-year question: red tag on line n, question in black from line n+1, options in blue; returns (elements, next free line)'''
    els = [T(n, tag, size=28, font='bold', color='red')]
    e, m = P(n + 1, q, size=size, color='black', font='bold'); els += e
    if opts:
        e2, m = P(m, ' \u2002\u2002'.join(f'({i + 1}) {o}' for i, o in enumerate(opts)), size=32, color='blue'); els += e2
    return els, m
def Ans(n, s, x=180, w=None, size=36):
    f = _f('bold', size); ww = w or f.getlength(_plain(s)) + 60
    return [HL(x - 10, L(n) - 44, ww, 60, 'green'), T(n, s, x=x + 16, size=size, font='bold', color='green')]
def Steps(n, items, x=200, size=32, color='blue', gap=1):
    '''numbered steps, each wrapped; returns (elements, next free line)'''
    els = []
    for i, s in enumerate(items):
        els.append(T(n, f'{i + 1}.', x=x, size=size, font='bold', color='red'))
        e, n = P(n, s, x=x + 44, size=size, color=color); els += e; n += gap - 1
    return els, n
CHAPTERS = [
 (1, 'From Single Core to Multi-Core', ['Why clock speed stopped rising', 'Power, ILP and memory walls', 'Multi-core vs hyper-threading'], 4, 'I'),
 (2, "Flynn's Taxonomy: SIMD & MIMD", ['SISD, SIMD, MISD, MIMD', 'Vector processors and GPUs', 'Shared vs distributed MIMD'], 5, 'I'),
 (3, 'Interconnection Networks', ['Bus and crossbar', 'Ring, mesh, torus, hypercube', 'Bisection width numericals'], 5, 'I'),
 (4, 'Symmetric vs Distributed Shared Memory', ['SMP and UMA', 'DSM and NUMA', 'Comparison table'], 5, 'I'),
 (5, 'Cache Coherence', ['The coherence problem', 'Snooping and the MSI protocol', 'Directory-based, false sharing'], 5, 'I'),
 (6, 'Performance: Speedup, Amdahl, Gustafson', ['Speedup and efficiency', "Amdahl's law numerical", "Gustafson's law, scalability"], 5, 'I'),
 (7, 'Parallel Program Design', ["Foster's PCAM method", 'Task vs data decomposition', 'Worked example'], 4, 'I'),
 (8, 'Data Races and Critical Sections', ['A race, step by step', 'Critical sections', 'Data sharing rules'], 5, 'II'),
 (9, 'Synchronization Primitives', ['Mutexes and locks', 'Semaphores', 'Barriers'], 5, 'II'),
 (10, 'Deadlocks and Livelocks', ['4 conditions of deadlock', 'Livelock', 'Priority inversion'], 5, 'II'),
 (11, 'Communication Between Threads', ['Condition variables', 'Signals, message queues, pipes', 'POSIX threads basics'], 4, 'II'),
 (12, 'OpenMP: Execution & Memory Model', ['Fork-join model', 'Shared vs private', 'Hello world, compile, run'], 5, 'III'),
 (13, 'OpenMP Directives & Work-Sharing', ['parallel, for, sections, single', 'critical, atomic, barrier', 'Data-sharing clauses'], 5, 'III'),
 (14, 'OpenMP Loops & Performance', ['Loop dependences', 'Scheduling and reduction', 'Library functions, tuning'], 5, 'III'),
 (15, 'MPI: Program Execution', ['Distributed memory, SPMD', 'Init, rank, size, finalize', 'Compile and run'], 5, 'IV'),
 (16, 'MPI Send & Receive', ['Point-to-point arguments', 'Blocking vs non-blocking', 'Trapezoidal rule example'], 5, 'IV'),
 (17, 'MPI Collectives & Derived Types', ['Bcast, Reduce, Scatter, Gather', 'Derived datatypes', 'Performance evaluation'], 5, 'IV'),
 (18, 'Case Study: n-Body Solver', ['Basic vs reduced algorithm', 'OpenMP version', 'MPI version'], 5, 'V'),
 (19, 'Case Study: Tree Search (TSP)', ['Recursive vs iterative DFS', 'Static vs dynamic partitioning', 'OpenMP and MPI versions'], 5, 'V'),
 (20, 'OpenMP vs MPI', ['Side-by-side comparison', 'When to use which', 'Hybrid programs'], 4, 'V'),
]
def chapter(i, say=None):
    n, t, subs, stars, unit = CHAPTERS[i - 1]
    p = page(t, n, kind='chapter', num=n, subs=subs, stars=stars, unit=unit)
    beat(p, say or f'Topic {n}. ' + t)
    return p
def HLx(x, top, gap, i0, n, w, color='yellow'): return HL(x, top + gap * i0 + 6, w, gap * n, color)   # highlight lines of a card at x
def CF(top, path, start, end, **kw):
    '''code card from the real app files'''
    return CodeFile(top, 'attendance-planner/' + path, start, end, label=kw.pop('label', f'{path}  (lines {start}-{end})'), **kw)

for part in sorted(os.listdir(f'{HERE}/parts')):
    if part.endswith('.py'): exec(open(f'{HERE}/parts/{part}').read())

if __name__ == '__main__':
    json.dump({'pages': PAGES, 'chapters': CHAPTERS}, open(f'{HERE}/mc_script.json', 'w'), indent=1, ensure_ascii=False)
    nb = sum(len(p['beats']) for p in PAGES); nw = sum(len(b['say'].split()) for p in PAGES for b in p['beats'])
    print('pages', len(PAGES), 'beats', nb, 'words', nw, 'est minutes', round(nw / 150, 1))
