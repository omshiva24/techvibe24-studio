'''YouTube chapters + English subtitles (SRT) from the final timeline.   python wtv/gen_meta.py OUT_DIR'''
import json, os, re, sys, textwrap
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
tl = json.load(open(f'{HERE}/build/tl.json'))
def ts(t): return '%d:%02d:%02d' % (t // 3600, t % 3600 // 60, t % 60) if t >= 3600 else '%d:%02d' % (t // 60, t % 60)
chap = ['0:00 Intro: one video for every university']
EXTRA = {'Unit I: Important Questions': 'Unit I important questions', 'Unit II: Important Questions': 'Unit II important questions',
         'Unit III: Important Questions': 'Unit III important questions', 'Unit IV: Important Questions': 'Unit IV important questions',
         'Unit V: Important Questions': 'Unit V important questions', 'Last-Minute Revision': 'Last-minute revision'}
for pg in tl['pages']:
    if pg['kind'] == 'chapter': chap.append(f"{ts(int(pg['t0']))} Unit {pg.get('unit', '')} · {pg['title']}")
    if pg['kind'] == 'page' and pg['title'] in EXTRA: chap.append(f"{ts(int(pg['t0']))} {EXTRA[pg['title']]}")
open(f'{OUT}/chapters.txt', 'w').write('\n'.join(chap) + '\n')
def srt_t(t): ms = int(round(t * 1000)); return '%02d:%02d:%02d,%03d' % (ms // 3600000, ms % 3600000 // 60000, ms % 60000 // 1000, ms % 1000)
import ast
_src = open(f'{HERE}/content.py').read(); _i = _src.index('SPEAK = {'); _j = _src.index('}', _i)
SPEAK = ast.literal_eval(_src[_i + 8:_j + 1])
REV = {v: k for k, v in SPEAK.items() if k not in ('mm', 'px', 'pt', 'id', 'ids')}
def unspeak(t):
    for v in sorted(REV, key=len, reverse=True): t = re.sub(r'\b' + re.escape(v) + r'\b', REV[v], t)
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
with open(f'{OUT}/Multicore_Architecture_One_Shot_English.srt', 'w') as f:
    for i, (a, b, s) in enumerate(subs, 1): f.write(f'{i}\n{srt_t(a)} --> {srt_t(b)}\n{s}\n\n')
print('\n'.join(chap)); print('subtitles', len(subs))
