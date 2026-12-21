'''YouTube chapters + English subtitles (SRT) from the final timeline.   python wtv/gen_meta.py OUT_DIR'''
import json, os, re, sys, textwrap
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
tl = json.load(open(f'{HERE}/build/tl.json'))
def ts(t): return '%d:%02d:%02d' % (t // 3600, t % 3600 // 60, t % 60) if t >= 3600 else '%d:%02d' % (t // 60, t % 60)
chap = ['0:00 Introduction and syllabus map']; LAST = [0]
for pg in tl['pages']:
    if pg['kind'] == 'chapter': chap.append(f"{ts(int(pg['t0']))} Ch {pg['num']}: {pg['title']}"); LAST[0] = pg['t0']
    NUM = {'Anatomy of a URL: Numerical': 'URL anatomy numerical', 'HTTP Versions, HTTPS & Page-Load: Numerical': 'HTTP versions + page-load numerical', 'Tables: rowspan & colspan Numerical': 'rowspan/colspan numerical', 'URL Encoding: Numerical': 'URL-encoding numerical', 'Colours, Backgrounds & Fonts': 'Colours: hex to RGB numerical', 'Specificity Numerical: Which Colour Wins?': 'CSS specificity numerical', 'The Box Model Numerical': 'Box model numerical', 'CSS Units Numerical: px, em, rem, %, vw': 'CSS units numerical (em, rem, vw)', 'Flexbox Numerical: flex-grow & flex-shrink': 'Flexbox grow/shrink numerical', 'CSS Grid & the fr Unit Numerical': 'CSS Grid fr numerical', 'Bootstrap & the 12-Column Grid Numerical': 'Bootstrap 12-column numerical', 'Type Coercion Numerical: Predict the Output': 'JavaScript type coercion numerical', 'The Event Loop Numerical: Predict the Order': 'Event loop numerical', 'XPath Numerical': 'XPath numerical', 'SAX Parser & the Event Count Numerical': 'SAX event-count numerical', 'SOAP vs REST & XML vs JSON Numerical': 'XML vs JSON size numerical', 'SQL Injection: A Live Demo': 'SQL injection live demo', 'JDBC Steps & a Real Bug We Hit': 'JDBC steps (real bug story)'}
    if pg['kind'] == 'page' and pg['title'] in NUM and pg['t0'] - LAST[0] >= 12:      # YouTube rejects < and > in descriptions, so no '->' here
        chap.append(f"{ts(int(pg['t0']))}   • {NUM[pg['title']]}"); LAST[0] = pg['t0']
open(f'{OUT}/chapters.txt', 'w').write('\n'.join(chap) + '\n')
def srt_t(t): ms = int(round(t * 1000)); return '%02d:%02d:%02d,%03d' % (ms // 3600000, ms % 3600000 // 60000, ms % 60000 // 1000, ms % 1000)
subs = []
for pg in tl['pages']:
    for b in pg['beats']:
        sents = [s.strip() for s in re.split(r'(?<=[.!?])\s+', b['say']) if s.strip()]
        tot = sum(len(s) for s in sents); t = b['t0']
        for s in sents:
            d = b['d'] * len(s) / tot
            chunks = textwrap.wrap(s, 84) or [s]; per = d / len(chunks)
            for c in chunks:
                subs.append((t, t + per, '\n'.join(textwrap.wrap(c, 42)))); t += per
with open(f'{OUT}/CUET_PG_Computer_Science_English.srt', 'w') as f:
    for i, (a, b, s) in enumerate(subs, 1): f.write(f'{i}\n{srt_t(a)} --> {srt_t(b)}\n{s}\n\n')
print('\n'.join(chap)); print('subtitles', len(subs))
