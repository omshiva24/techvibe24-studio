'''C Programming Viva One Shot: every topic a lab or semester viva asks, in simple words.
Narration beats + handwritten note elements. Chapters live in parts/*.py (run in this namespace, in order).
Every program on screen is a real file in code/, compiled with gcc -Wall and run by run_c.py; output cards are read from code/out.
Markup inside text: [r:red] [g:green] [k:black] [h:yellow highlight] [p:pink highlight]'''
import os, json, math, sys, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from PIL import ImageFont as _IF

PAGES = []
SPEAK = {'printf': 'print f', 'scanf': 'scan f', 'fprintf': 'f print f', 'fscanf': 'f scan f', 'fopen': 'f open', 'fclose': 'f close',
         'fgets': 'f gets', 'fputs': 'f puts', 'fgetc': 'f get c', 'fputc': 'f put c', 'fread': 'f read', 'fwrite': 'f write', 'fseek': 'f seek',
         'ftell': 'f tell', 'feof': 'f E O F', 'getchar': 'get char', 'putchar': 'put char', 'malloc': 'mal-lock', 'calloc': 'cal-lock',
         'realloc': 'ree-al-lock', 'strlen': 'string length', 'strcpy': 'string copy', 'strcat': 'string cat', 'strcmp': 'string compare',
         'strrev': 'string reverse', 'sizeof': 'size of', 'typedef': 'type def', 'enum': 'ee-num', 'argc': 'arg C', 'argv': 'arg V',
         'atoi': 'A to I', 'EOF': 'E O F', 'NULL': 'null', 'ASCII': 'ask-ee', 'ANSI': 'an-see', 'GCC': 'G C C', 'gcc': 'G C C', 'IDE': 'I D E',
         'RAM': 'ram', 'CPU': 'C P U', 'UNIX': 'unix', 'stdio.h': 'standard I O dot h', 'stdlib.h': 'standard lib dot h',
         'string.h': 'string dot h', 'math.h': 'math dot h', 'conio.h': 'con I O dot h', 'getch': 'get C H', 'C89': 'C eighty-nine',
         'C99': 'C ninety-nine', 'C11': 'C eleven', 'C23': 'C twenty-three', 'B.Tech': 'B Tech', 'BCA': 'B C A', 'B.Sc': 'B S C',
         'MCA': 'M C A', 'I/O': 'I O', 'OOP': 'O O P', 'BCPL': 'B C P L', 'size_t': 'size T', 'fmod': 'f mod', 'qsort': 'Q sort',
         'exe': 'E X E', 'a.out': 'A dot out', 'stdin': 'standard in', 'stdout': 'standard out',
         'lvalue': 'L value', 'rvalue': 'R value'}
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
 (1, 'Introduction to C', ['What C is and why it matters', 'Structure of a C program', 'From code to program: compile & link'], 5, 'I'),
 (2, 'Tokens, Variables & Data Types', ['Keywords and identifiers', 'Data types and sizes', 'Constants and format specifiers'], 5, 'I'),
 (3, 'Input and Output', ['printf and scanf', 'Why & in scanf', 'getchar, putchar, gets vs fgets'], 4, 'I'),
 (4, 'Operators & Expressions', ['The / and % traps', 'a++ vs ++a, short-circuit', 'Bitwise, precedence, type casting'], 5, 'I'),
 (5, 'Decision Making', ['if and the else-if ladder', 'switch and break', 'Fall-through, dangling else, goto'], 4, 'II'),
 (6, 'Loops', ['while vs do-while', 'for, break, continue', 'Must-know loop programs'], 5, 'II'),
 (7, 'Arrays', ['1D arrays and indexing', 'Searching and sorting', '2D arrays: matrices'], 5, 'III'),
 (8, 'Strings', ['The null character', 'string.h functions', 'Reverse and palindrome'], 5, 'III'),
 (9, 'Functions & Recursion', ['Declaration, definition, call', 'Call by value vs reference', 'Recursion and the base case'], 5, 'III'),
 (10, 'Storage Classes & Scope', ['auto, register, static, extern', 'Local vs global', 'Scope and lifetime'], 4, 'III'),
 (11, 'Pointers', ['& and *', 'Pointer arithmetic and arrays', 'NULL, wild, dangling, void, function'], 5, 'IV'),
 (12, 'Dynamic Memory Allocation', ['Stack vs heap', 'malloc, calloc, realloc, free', 'Memory leaks'], 5, 'IV'),
 (13, 'Structures, Unions & Enums', ['struct, dot and arrow', 'struct vs union', 'typedef, enum, padding'], 5, 'IV'),
 (14, 'File Handling', ['FILE pointer and fopen modes', 'Write and read a file', 'Text vs binary files'], 4, 'V'),
 (15, 'Preprocessor & Command-Line Arguments', ['#include, #define, macros', 'Macro traps and #ifdef', 'argc and argv'], 4, 'V'),
 (16, 'Rapid-Fire Viva & Tricky Outputs', ['Top viva questions', 'Must-know differences', 'Guess the output'], 5, ''),
]
def chapter(i, say=None):
    n, t, subs, stars, unit = CHAPTERS[i - 1]
    p = page(t, n, kind='chapter', num=n, subs=subs, stars=stars, unit=unit)
    beat(p, say or f'Topic {n}. ' + t)
    return p
def HLx(x, top, gap, i0, n, w, color='yellow'): return HL(x, top + gap * i0 + 6, w, gap * n, color)   # highlight lines of a card at x
TOP = L(0) - 4
class R(list):
    '''elements that also carry layout info: r['cw'], r['obot'] ...'''
    def __init__(self, els, geo): super().__init__(els); self.geo = geo
    def __getitem__(self, k): return self.geo[k] if isinstance(k, str) else list.__getitem__(self, k)
def _lines(path): return open(os.path.join(HERE, path)).read().rstrip('\n').split('\n')
def CO(name, start=1, end=None, top=TOP, size=22, gap=34, osize=None, label=None, olabel='output', out=None):
    '''a real program (code/NAME.c, lines start..end) on the left and its real output (code/out/NAME.txt) on the right.
    returns (elements, geometry) so pages can add highlights (HLx) and notes under the output.'''
    code = [l.rstrip() for l in _lines(f'code/{name}.c')[start - 1:end]]
    outl = out if out is not None else _lines(f'code/out/{name}.txt')
    cw = int((max(len(l) for l in code) + 3) * size * .6) + 30
    ox = 180 + cw + 44; ow = 1880 - ox; os_ = osize or size
    while max(len(l) for l in outl) > int(ow / (os_ * .6)) - 2: os_ -= 1
    els = Code(top, code, label or f'{name}.c', x=180, w=cw, size=size, gap=gap)
    og = int(os_ * 1.55)
    els += Out(top, outl, olabel, x=ox, w=ow, size=os_, gap=og)
    return R(els, dict(cx=180, cw=cw, ox=ox, ow=ow, top=top, gap=gap, obot=top + 26 + og * len(outl), cbot=top + 26 + gap * len(code), n=len(code)))
def Note(g, k, s, size=30, color='blue', font='body'):
    '''k-th note line under the output card'''
    lines = wrap(s, size, font, g['ow'])
    return [T(0, ln, x=g['ox'], y=g['obot'] + 52 + 44 * (k + i), size=size, font=font, color=color) for i, ln in enumerate(lines)]
def Notes(g, items, size=30, start=0, color='blue'):
    els, k = [], start
    for it in items:
        c = color; f = 'body'
        if isinstance(it, tuple): it, c, f = it if len(it) == 3 else (it[0], it[1], 'body')
        lines = wrap(it, size, f, g['ow'])
        for ln in lines: els.append(T(0, ln, x=g['ox'], y=g['obot'] + 52 + 44 * k, size=size, font=f, color=c)); k += 1
    return els
def VQ(n, q, a, size=32):
    '''viva question in black (red Q), answer in blue under it; returns (elements, next free line)'''
    els = [T(n, 'Q.', size=size, font='bold', color='red')]
    e, m = P(n, q, x=232, size=size, color='black', font='bold'); els += e
    els.append(T(m, 'A.', size=size, font='bold', color='green'))
    e2, m2 = P(m, a, x=232, size=size - 2, color='blue'); els += e2
    return els, m2

for part in sorted(os.listdir(f'{HERE}/parts')):
    if part.endswith('.py'): exec(open(f'{HERE}/parts/{part}').read())

if __name__ == '__main__':
    json.dump({'pages': PAGES, 'chapters': CHAPTERS}, open(f'{HERE}/cv_script.json', 'w'), indent=1, ensure_ascii=False)
    nb = sum(len(p['beats']) for p in PAGES); nw = sum(len(b['say'].split()) for p in PAGES for b in p['beats'])
    print('pages', len(PAGES), 'beats', nb, 'words', nw, 'est minutes', round(nw / 150, 1))
