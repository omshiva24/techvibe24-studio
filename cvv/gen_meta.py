'''YouTube chapters + English subtitles (SRT) from the final timeline.   python wtv/gen_meta.py OUT_DIR'''
import json, os, re, sys, textwrap
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
tl = json.load(open(f'{HERE}/build/tl.json'))
def ts(t): return '%d:%02d:%02d' % (t // 3600, t % 3600 // 60, t % 60) if t >= 3600 else '%d:%02d' % (t // 60, t % 60)
chap = ['0:00 Intro: how to crack your C viva']
EXTRA = {'Must-Know Differences (Part 1)': 'Must-know differences', 'Guess the Output: Tricky Program': 'Guess the output',
         'How to Answer in the Viva': 'How to answer in the viva', 'Last-Minute Revision': 'Last-minute revision'}
for pg in tl['pages']:
    if pg['kind'] == 'chapter': chap.append(f"{ts(int(pg['t0']))} {pg['num']}. {pg['title']}")
    if pg['kind'] == 'page' and pg['title'] in EXTRA: chap.append(f"{ts(int(pg['t0']))} {EXTRA[pg['title']]}")
open(f'{OUT}/chapters.txt', 'w').write('\n'.join(chap) + '\n')
def srt_t(t): ms = int(round(t * 1000)); return '%02d:%02d:%02d,%03d' % (ms // 3600000, ms % 3600000 // 60000, ms % 60000 // 1000, ms % 1000)
import ast
_src = open(f'{HERE}/content.py').read(); _i = _src.index('SPEAK = {'); _j = _src.index('}', _i)
SPEAK = ast.literal_eval(_src[_i + 8:_j + 1])
REV = {v: k for k, v in SPEAK.items() if k not in ('NULL', 'sizeof', 'strlen', 'strcpy', 'strcmp', 'strcat')}
CAPTION_FIX = [('Percent d for int', '%d for int'), ('percent f for float', '%f for float'), ('percent l f for double', '%lf for double'),
               ('percent c for char', '%c for char'), ('percent s for a string', '%s for a string'), ('percent u for', '%u for'), ('percent x for', '%x for'),
               ('percent p for', '%p for'), ('percent percent to print', '%% to print'), ('percent five d', '%5d'), ('percent f printed', '%f printed'),
               ('percent s stops', '%s stops'), ('backslash n is', '\\n is'), ('backslash t is', '\\t is'), ('Backslash zero', '\\0'), ('backslash zero', '\\0'),
               ('C plus plus', 'C++'), ('i equals i plus plus plus plus plus i', 'i = i++ + ++i'), ('Plus plus star p versus star p plus plus', '++*p versus *p++'),
               ('a plus plus', 'a++'), ('plus plus a', '++a'), ('plus plus count', '++count'), ('star star pp', '**pp'),
               ('star p in brackets, dot cgpa', '(*p).cgpa'), ('p arrow cgpa', 'p->cgpa'), ('int star p', 'int *p'), ('star p', '*p'),
               ('double ampersand and double bar', '&& and ||'), ('ampersand a and ampersand b', '&a and &b'), ('equals ampersand x', '= &x'),
               ('Ampersand x', '&x'), ('ampersand age', '&age'), ('Ampersand', '&'), ('ampersand', '&'), ('double equals', '=='),
               ('TechVibe twenty-four', 'TechVibe24')]
def unspeak(t):
    for v in sorted(REV, key=len, reverse=True): t = re.sub(r'\b' + re.escape(v) + r'\b', REV[v], t)
    for a, b in CAPTION_FIX: t = re.sub(r'(?<!\w)' + re.escape(a) + r'(?!\w)', lambda m: b, t)
    return t
subs = []
for pg in tl['pages']:
    for b in pg['beats']:
        sents = [s.strip() for s in re.split(r'(?<=[.!?])\s+', unspeak(b['say'])) if s.strip()]
        tot = sum(len(s) for s in sents); t = b['t0']
        for s in sents:
            d = b['d'] * len(s) / tot
            chunks = textwrap.wrap(s, 84) or [s]; per = d / len(chunks)
            for c in chunks:
                subs.append((t, t + per, '\n'.join(textwrap.wrap(c, 42)))); t += per
with open(f'{OUT}/C_Programming_Viva_One_Shot_English.srt', 'w') as f:
    for i, (a, b, s) in enumerate(subs, 1): f.write(f'{i}\n{srt_t(a)} --> {srt_t(b)}\n{s}\n\n')
print('\n'.join(chap)); print('subtitles', len(subs))
