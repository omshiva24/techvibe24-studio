'''Vibe Coding one-shot: narration beats + handwritten note elements.
Facts checked on 2 December 2026 (sources in the YouTube description). The demo app is HostelSplit,
built live for this video (screenshots in shots/). The chapters live in parts/*.py (run in this namespace, in order).
Markup inside text: [r:red] [g:green] [k:black] [h:yellow highlight] [p:pink highlight]'''
import json, os
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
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
def HL(x, y, w, h, color='yellow'): return dict(t='hl', x=round(x), y=round(y), w=round(w), h=round(h), color=color)

def Card(top, lines, label=None, x=180, w=1540, size=27, gap=44, fill='sky', color='blue', lab_color='red'):
    '''card with monospace lines: prompts (sky), code and terminal output (grey)'''
    assert all(len(s) <= int(w / (size * .6)) - 2 for s in lines), [s for s in lines if len(s) > int(w / (size * .6)) - 2]
    assert all('₹' not in s for s in lines), 'the mono font has no rupee sign'
    h = 26 + gap * len(lines)
    return ([T(0, label, x=x, y=top - 12, size=26, font='bold', color=lab_color)] if label else []) + \
           [Box(x, top, w, h, None, color, fill=fill), *[M(x + 26, top + gap * (i + 1) - 4, s, size, 'black') for i, s in enumerate(lines)]]
def Prompt(top, lines, label='PROMPT  (copy it from the free PDF)', **kw): return Card(top, lines, label, **kw)
def Code(top, lines, label=None, **kw):
    kw.setdefault('fill', 'grey'); kw.setdefault('color', 'black'); kw.setdefault('lab_color', 'green')
    return Card(top, lines, label, **kw)
def Flow(x, y, labels, w=300, h=70, gap=60, color='blue', size=30, fill=None):
    '''left-to-right boxes joined by arrows'''
    out = []
    for i, lab in enumerate(labels):
        bx = x + i * (w + gap); out.append(Box(bx, y, w, h, lab, color, size=size, fill=fill))
        if i: out.append(Arr(bx - gap + 6, y + h / 2, bx - 6, y + h / 2, 'black'))
    return out
def Bubble(x, y, w, lines, color='blue', fill='sky', size=30, gap=44):
    '''chat bubble with handwritten lines'''
    n = round((y + 42 - 222) / 54); y = 222 + 54 * n - 40; gap = 54          # text sits on the ruled lines
    h = 22 + gap * len(lines)
    return [Box(x, y, w, h, None, color, fill=fill), *[T(0, l, x=x + 24, y=y + 40 + gap * i, size=size, color=color) for i, l in enumerate(lines)]]
def Img(src, x, y, w=None, h=None, frame='phone', rot=0):
    '''app screenshot from shots/; give w or h, the other follows the picture's shape'''
    W0, H0 = Image.open(f'{HERE}/shots/{src}').size
    if w is None: w = round(h * W0 / H0)
    if h is None: h = round(w * H0 / W0)
    return dict(t='img', src=f'shots/{src}', x=round(x), y=round(y), w=round(w), h=round(h), frame=frame, rot=rot)
def Bul(n, s, x=200, size=34, color='blue', dot='black'):
    '''bullet line'''
    return [T(n, '•', x=x, size=size, color=dot), T(n, s, x=x + 34, size=size, color=color)]

CHAPTERS = [
 (1, 'What Is Vibe Coding?', ['Karpathy, February 2025', 'Word of the Year 2025', 'Vibe coding vs agentic engineering'], 4),
 (2, 'How AI Coding Agents Work', ['Model + tools + loop', 'Context window & tokens', 'Why agents make mistakes'], 5),
 (3, 'The Tool Landscape', ['App builders', 'AI code editors', 'Terminal agents', 'Prices checked Dec 2026'], 5),
 (4, 'Setup From Zero', ['VS Code, Node.js, Git', 'Terminal basics', 'Install a coding agent'], 4),
 (5, 'Plan Before You Prompt', ['The one-page PRD', 'Let AI interview you', 'Pick a simple stack'], 5),
 (6, 'AGENTS.md: Rules for Your AI', ['Project memory', 'What to write in it', 'Works across tools'], 5),
 (7, 'Prompting That Works', ['Bad vs good prompt', 'The 5-part formula', 'Patterns to copy'], 5),
 (8, 'The Build Loop & Git', ['Plan, build, test, review, commit', 'Git is your undo button', 'Read the diff'], 5),
 (9, 'Real Build 1: Logic & Tests', ['Money in paise', 'Settle-up algorithm', 'Tests before code'], 5),
 (10, 'Real Build 2: Screens & UPI', ['Expenses, balances, settle up', 'UPI pay links', 'Share with a link'], 5),
 (11, 'Debugging With AI', ['Read, reproduce, fix', 'Our real bug', 'When AI goes in circles'], 5),
 (12, 'Backend Basics', ['Frontend, backend, database', 'Login & Supabase', 'API keys stay secret'], 4),
 (13, 'Security First', ['Real incidents', 'The 45% problem', 'Security checklist'], 5),
 (14, 'Deploy: GitHub to Vercel', ['Push to GitHub', 'Import on Vercel', 'Tests guard every deploy'], 5),
 (15, 'Mobile Apps', ['PWA: install from the browser', 'React Native & Expo', 'Flutter & app stores'], 4),
 (16, 'MCP, Skills & Sub-agents', ['MCP connects tools', 'Skills & commands', 'Context management'], 4),
 (17, 'Costs & the Free Path', ['₹0 student stack', '$20 plans compared', 'Save credits'], 4),
 (18, 'The Honest Truth', ['The METR study', 'Where AI fails', 'Skills you still need'], 5),
 (19, 'Career & Earning', ['Portfolio that gets noticed', 'Freelancing & hackathons', 'Jobs in the AI era'], 4),
 (20, 'Revision: Cheat Sheet', ['10 golden rules', 'Prompt templates', 'Launch checklist'], 5),
]
def chapter(i, say=None):
    n, t, subs, stars = CHAPTERS[i - 1]
    p = page(t, n, kind='chapter', num=n, subs=subs, stars=stars)
    beat(p, say or f'Chapter {n}. {t}')
    return p

for part in sorted(os.listdir(f'{HERE}/parts')):
    if part.endswith('.py'): exec(open(f'{HERE}/parts/{part}').read())

if __name__ == '__main__':
    json.dump({'pages': PAGES, 'chapters': CHAPTERS}, open(f'{HERE}/vc_script.json', 'w'), indent=1, ensure_ascii=False)
    nb = sum(len(p['beats']) for p in PAGES); nw = sum(len(b['say'].split()) for p in PAGES for b in p['beats'])
    print('pages', len(PAGES), 'beats', nb, 'words', nw, 'est minutes', round(nw / 130, 1))
