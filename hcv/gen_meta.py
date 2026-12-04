'''YouTube chapters + English subtitles (SRT) from the final timeline.   python hcv/gen_meta.py OUT_DIR'''
import json, os, re, sys, textwrap
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
tl = json.load(open(f'{HERE}/build/tl.json'))
def ts(t): return '%d:%02d:%02d' % (t // 3600, t % 3600 // 60, t % 60) if t >= 3600 else '%d:%02d' % (t // 60, t % 60)
chap = ['0:00 Introduction and syllabus map']; LAST = [0]
for pg in tl['pages']:
    if pg['kind'] == 'chapter': chap.append(f"{ts(int(pg['t0']))} Ch {pg['num']}: {pg['title']}"); LAST[0] = pg['t0']
    NUM = {'Raster vs Random Scan': 'Raster vs random scan (table)', 'Frame Buffer Numericals': 'Frame buffer numericals', 'DDA: Worked Example': 'DDA worked example', 'Bresenham: Worked Example': 'Bresenham worked example', 'Midpoint Circle: Worked Example': 'Midpoint circle example (r = 10)', 'Midpoint Ellipse: Worked Example': 'Midpoint ellipse example', 'Inside-Outside Tests': 'Odd-even vs winding number', 'Rotation about a Pivot Point': 'Rotation about a pivot point', 'Window-to-Viewport Mapping': 'Window to viewport numerical', 'Cohen-Sutherland: Worked Example': 'Cohen-Sutherland example', 'Liang-Barsky: Worked Example': 'Liang-Barsky example', 'Sutherland-Hodgman: Worked Example': 'Sutherland-Hodgman example', 'Polygon Tables': 'Polygon tables', 'Bezier: Worked Example': 'Bezier curve example', 'Bezier vs B-Spline': 'Bezier vs B-spline', 'Rotation about an Arbitrary Axis': 'Rotation about an arbitrary axis', 'Perspective Projection': 'Perspective projection', 'Illumination: Worked Example': 'Illumination numerical', 'The Chromaticity Diagram': 'Chromaticity diagram', 'HSV Model': 'HSV and HLS models', 'Morphing': 'Morphing', 'The Koch Curve and Snowflake': 'Koch curve and snowflake', 'Ray-Sphere Intersection: Worked Example': 'Ray-sphere numerical', 'Most Asked Exam Questions': 'Most asked exam questions'}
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
with open(f'{OUT}/Human_Computer_Interaction_English.srt', 'w') as f:
    for i, (a, b, s) in enumerate(subs, 1): f.write(f'{i}\n{srt_t(a)} --> {srt_t(b)}\n{s}\n\n')
print('\n'.join(chap)); print('subtitles', len(subs))
