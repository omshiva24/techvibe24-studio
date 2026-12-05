'''Bioinformatics one-shot: narration beats + handwritten note elements.
Syllabus (6 units) as shared by the channel owner. Every number in a worked example comes from bf_numericals.py.
Chapters live in parts/*.py (run in this namespace, in order).
Markup inside text: [r:red] [g:green] [k:black] [h:yellow highlight] [p:pink highlight]'''
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from bf_numericals import *

PAGES = []
import re
SPEAK = {'HMMs': 'H M Ms', 'HMM': 'H M M', 'mRNA': 'm R N A', 'tRNA': 't R N A', 'rRNA': 'r R N A', 'MSA': 'M S A', 'UPGMA': 'U P G M A', 'SCFGs': 'S C F Gs', 'SCFG': 'S C F G',
         'CYK': 'C Y K', 'RMSD': 'R M S D', 'PDB': 'P D B', 'GDT': 'G D T', 'NNI': 'N N I', 'SPR': 'S P R', 'TBR': 'T B R', 'FDR': 'F D R', 'PPI': 'P P I',
         'ORF': 'O R F', 'ORFs': 'O R Fs', 'HSP': 'H S P', 'HSPs': 'H S Ps', 'CATH': 'cath', 'SCOP': 'scop', 'PSSM': 'P S S M', 'MCMC': 'M C M C', 'cDNA': 'c D N A',
         'MRI': 'M R I', 'CT': 'C T', 'IoU': 'I o U', 'CNN': 'C N N', 'CNNs': 'C N Ns', 'GO': 'G O', 'NCBI': 'N C B I', 'EMBL': 'E M B L', 'DDBJ': 'D D B J',
         'UniProt': 'Uni Prot', 'Pfam': 'P fam', 'HMMER': 'hammer', 'PSI-BLAST': 'P S I BLAST', 'BLASTN': 'BLAST N', 'BLASTP': 'BLAST P', 'BLASTX': 'BLAST X',
         'TBLASTN': 'T BLAST N', 'TBLASTX': 'T BLAST X', 'DALI': 'dali', 'GOR': 'G O R', 'PSIPRED': 'psi pred', 'NP': 'N P', 'JC': 'J C', 'K2P': 'K 2 P', 'SNP': 'S N P', 'SNPs': 'S N Ps',
         'NGS': 'N G S', 'RNA-seq': 'R N A seq', 'KEGG': 'kegg', 'FBA': 'F B A', 'DICOM': 'dye com', 'PET': 'P E T', 'GC': 'G C', 'AU': 'A U', 'GU': 'G U', 'CpG': 'C p G', 'Cy3': 'C y 3', 'Cy5': 'C y 5', 'ENA': 'E N A', 'EBI': 'E B I', 'hmmbuild': 'H M M build', 'hmmsearch': 'H M M search', 'Rfam': 'R fam', 'mfold': 'M fold', 'RNAfold': 'R N A fold', 'CE': 'C E', 'TM-score': 'T M score', 'TM-align': 'T M align', 'SBH': 'S B H', 'MSAs': 'M S As', 'SP': 'S P', 'GTR': 'G T R', 'LCS': 'L C S', 'DP': 'D P', 'NW': 'N W', 'SW': 'S W', 'RAxML': 'R A x M L', 'mRNAs': 'm R N As', 'HKY': 'H K Y'}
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

def DPT(x0, y0, rowseq, colseq, F, cw=70, rh=48, size=26, color='black', fmtf=None, fills=None, hdrfill='grey', order='row'):
    """DP matrix: rowseq labels the rows (going down), colseq the columns (going across); F[i][j] for i in 0..len(rowseq)"""
    fmtf = fmtf or fmt
    rows = [['', '-'] + list(colseq)] + [[('-' if i == 0 else rowseq[i - 1])] + [fmtf(F[i][j]) for j in range(len(colseq) + 1)] for i in range(len(rowseq) + 1)]
    fl = {(r, 0): hdrfill for r in range(1, len(rows))}; fl.update(fills or {})
    return Tab(x0, y0, [cw] * (len(colseq) + 2), rh, rows, color=color, size=size, hdr=True, fills=fl, order=order)
def DPHL(x0, y0, cells, cw=70, rh=48, color='yellow'):
    """highlight DP cells F[i][j] of a DPT drawn at (x0, y0)"""
    return [HL(x0 + (j + 1) * cw + 5, y0 + (i + 1) * rh + 5, cw - 10, rh - 10, color) for i, j in cells]
def Seq(x, y, s, size=34, color='black', gap=None):
    """sequence in monospace with even letter spacing"""
    return M(x, y, s, size, color)
def Tree(edges, labels, color='black', size=30, lc='blue', w=4):
    """edges: list of ((x1, y1), (x2, y2)) drawn as right-angle (rectangular) branches; labels: list of (x, y, text, color)"""
    out = []
    for (x1, y1), (x2, y2) in edges: out.append(Ln([(x1, y1), (x1, y2), (x2, y2)], color, w))
    out += [T(0, s, x=x, y=y, size=size, color=c or lc) for x, y, s, c in labels]
    return out
CHAPTERS = [
 (1, 'What Is Bioinformatics?', ['Definition', 'Why computer science', 'Applications'], 4),
 (2, 'Objective, Scope & Outcome', ['Course objective', 'Scope', 'Learning outcomes'], 3),
 (3, 'Cells, DNA & RNA', ['The cell', 'DNA structure, base pairs', 'Reverse complement numerical'], 4),
 (4, 'The Central Dogma', ['Replication, transcription', 'Genetic code, translation', 'Reading frames numerical'], 5),
 (5, 'Genes, Proteins & Evolution', ['Exons, introns, splicing', 'Protein structure levels', 'Mutations, homology, databases'], 4),
 (6, 'Sequence Comparison: The Problem', ['Why align', 'Similarity vs homology', 'Counting alignments'], 4),
 (7, 'Edit Distance & LCS', ['Edit operations', 'Edit distance numerical', 'Alignment graph, LCS'], 5),
 (8, 'Substitution Matrices', ['Log-odds scores', 'PAM', 'BLOSUM numerical, gaps'], 5),
 (9, 'Global Alignment', ['Needleman-Wunsch', 'Full numerical', 'Traceback'], 5),
 (10, 'Local Alignment', ['Smith-Waterman', 'BLOSUM50 numerical', 'Affine gaps (Gotoh)'], 5),
 (11, 'Hidden Markov Models', ['Markov chains, HMMs', 'Viterbi numerical', 'Forward, posterior, training'], 5),
 (12, 'Pair HMMs', ['States M, X, Y', 'HMM to scores numerical', 'Full probability'], 4),
 (13, 'Spliced Alignment', ['Gene prediction problem', 'Exon chaining numerical', 'Spliced alignment DP'], 4),
 (14, 'Space-Efficient Alignment', ['Linear-space scores', "Hirschberg's middle node", 'Numerical, complexity'], 4),
 (15, 'Multiple Sequence Alignment', ['SP score numerical', 'Center star numerical', 'Progressive, ClustalW'], 5),
 (16, 'Database Searching: FASTA & BLAST', ['FASTA numerical', 'BLAST neighbourhood numerical', 'E-value numerical'], 5),
 (17, 'Sequencing by Hybridization', ['DNA arrays, spectrum', 'Hamiltonian vs Eulerian', 'Reconstruction numerical'], 4),
 (18, 'Profile HMMs', ['Match, insert, delete states', 'Building numerical', 'Pfam, HMMER'], 5),
 (19, 'Protein Structure Basics', ['Backbone, phi and psi', 'Ramachandran plot', 'PDB, SCOP, CATH'], 3),
 (20, 'Protein Structure Alignment', ['Superposition, RMSD numerical', 'Kabsch, DALI, CE', 'TM-score numerical'], 4),
 (21, 'Protein Structure Prediction', ['Chou-Fasman numerical', 'Homology, threading, ab initio', 'AlphaFold, CASP'], 5),
 (22, 'Phylogenetic Tree Basics', ['Terms, rooted vs unrooted', 'Counting trees numerical', 'Methods overview'], 4),
 (23, 'Distance Methods: UPGMA & NJ', ['UPGMA numerical', 'Neighbour-joining numerical', 'Compare'], 4),
 (24, 'Small Parsimony', ['The problem', 'Fitch numerical', 'Sankoff numerical'], 5),
 (25, 'Large Parsimony', ['NP-hard search', '4-taxa numerical', 'NNI, SPR, TBR, branch and bound'], 5),
 (26, 'Probabilistic Approaches', ['Jukes-Cantor numerical', "Felsenstein's pruning numerical", 'ML, bootstrap, Bayesian'], 5),
 (27, 'Grammar-Based Approaches', ['Chomsky hierarchy', 'Nussinov numerical', 'SCFGs, covariance models'], 5),
 (28, 'Pathways & Networks', ['Pathways, KEGG', 'Network measures numerical', 'Boolean network numerical'], 4),
 (29, 'Microarrays', ['How they work', 'Log ratio, t-test, FDR numericals', 'Clustering numericals'], 5),
 (30, 'Biomedical Images', ['Modalities, image basics', 'Filtering, Otsu numericals', 'Dice, IoU numerical'], 4),
 (31, 'Revision & Exam Questions', ['All formulas', 'Complexities', 'Most asked questions'], 5),
]
def chapter(i, say=None):
    n, t, subs, stars = CHAPTERS[i - 1]
    p = page(t, n, kind='chapter', num=n, subs=subs, stars=stars)
    beat(p, say or f'Chapter {n}. ' + t.replace('&', 'and'))
    return p

for part in sorted(os.listdir(f'{HERE}/parts')):
    if part.endswith('.py'): exec(open(f'{HERE}/parts/{part}').read())

if __name__ == '__main__':
    json.dump({'pages': PAGES, 'chapters': CHAPTERS}, open(f'{HERE}/bf_script.json', 'w'), indent=1, ensure_ascii=False)
    nb = sum(len(p['beats']) for p in PAGES); nw = sum(len(b['say'].split()) for p in PAGES for b in p['beats'])
    print('pages', len(PAGES), 'beats', nb, 'words', nw, 'est minutes', round(nw / 150, 1))
