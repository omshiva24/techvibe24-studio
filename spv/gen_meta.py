'''YouTube chapters + English subtitles (SRT) from the final timeline.   python wtv/gen_meta.py OUT_DIR'''
import json, os, re, sys, textwrap
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
tl = json.load(open(f'{HERE}/build/tl.json'))
def ts(t): return '%d:%02d:%02d' % (t // 3600, t % 3600 // 60, t % 60) if t >= 3600 else '%d:%02d' % (t // 60, t % 60)
chap = ['0:00 What we are building']
for pg in tl['pages']:
    if pg['kind'] == 'chapter': chap.append(f"{ts(int(pg['t0']))} Step {pg['num']}: {pg['title']}")
    if pg['kind'] == 'page' and pg['title'] == 'Make It Your Own': chap.append(f"{ts(int(pg['t0']))} Ideas to upgrade it")
open(f'{OUT}/chapters.txt', 'w').write('\n'.join(chap) + '\n')
def srt_t(t): ms = int(round(t * 1000)); return '%02d:%02d:%02d,%03d' % (ms // 3600000, ms % 3600000 // 60000, ms % 60000 // 1000, ms % 1000)
import ast
_src = open(f'{HERE}/content.py').read(); _i = _src.index('SPEAK = {'); _j = _src.index('}', _i)
SPEAK = ast.literal_eval(_src[_i + 8:_j + 1])
REV = {v: k for k, v in SPEAK.items() if k not in ('mm', 'px', 'pt', 'id', 'ids')}
CAPTION_FIX = [('seating dot test dot js', 'seating.test.js'), ('index dot html', 'index.html'), ('style dot css', 'style.css'), ('tests slash seating.test.js', 'tests/seating.test.js'), ('seating dot js', 'seating.js'), ('index dot HTML', 'index.html'), ('style dot CSS', 'style.css'),
               ('app dot js', 'app.js'), ('main dot JSX', 'main.jsx'), ('package dot json', 'package.json'), ('JSON dot stringify', 'JSON.stringify'),
               ('JSON dot parse', 'JSON.parse'), ('document dot get element by ID', 'document.getElementById'), ('window dot print', 'window.print'),
               ('dataset dot i', 'dataset.i'), ('found dot roll', 'found.roll'), ('github dot com slash new', 'github.com/new'), ('git add dot', 'git add .'),
               ('base dot slash', "base './'"), ('dot gitignore', '.gitignore'), ('dash dash c', '--c'), ('data dash k', 'data-k'), ('data roll', 'data-roll'),
               ('make rolls', 'makeRolls'), ('plan seating takes', 'planSeating takes'), ('call plan seating', 'call planSeating'), ('calls plan seating', 'calls planSeating'),
               ('find seat', 'findSeat'), ('door notice in', 'doorNotice in'), ('render inputs', 'renderInputs'), ('render result', 'renderResult'),
               ('show branch count', 'showBranchCount'), ('hall card', 'hallCard'), ('notice line', 'noticeLine'), ('to C S V', 'toCSV'), ('to CSV makes', 'toCSV makes'),
               ('create object URL', 'createObjectURL'), ('prevent default', 'preventDefault'), ('filter Boolean', 'filter(Boolean)'), ('run plan', 'runPlan'),
               ('load saved', 'loadSaved'), ('set state', 'setState'), ('array from', 'Array.from'), ('left of q', 'left(q)'), ('clash of i', 'clash(i)'),
               ('beside me', 'besideMe'), ('in front is', 'inFront is'), ('next plus plus', 'next++'), ('the react source folder', 'the react/src folder'),
               ('veet', 'Vite'), ('TechVibe twenty-four', 'TechVibe24'), ('vite config', 'vite.config'), ('N P M', 'npm')]
def unspeak(t):
    for v in sorted(REV, key=len, reverse=True): t = re.sub(r'\b' + re.escape(v) + r'\b', REV[v], t)
    for a, b in CAPTION_FIX: t = t.replace(a, b)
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
with open(f'{OUT}/Web_Dev_Project_Exam_Seating_Planner_English.srt', 'w') as f:
    for i, (a, b, s) in enumerate(subs, 1): f.write(f'{i}\n{srt_t(a)} --> {srt_t(b)}\n{s}\n\n')
print('\n'.join(chap)); print('subtitles', len(subs))
