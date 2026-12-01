'''YouTube chapters + English subtitles (SRT) from the final timeline.   python nmv/gen_meta.py OUT_DIR'''
import json, os, re, sys, textwrap
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
tl = json.load(open(f'{HERE}/build/tl.json'))
def ts(t): return '%d:%02d:%02d' % (t // 3600, t % 3600 // 60, t % 60) if t >= 3600 else '%d:%02d' % (t // 60, t % 60)
chap = ['0:00 Introduction & contents']; LAST = [0]
for pg in tl['pages']:
    if pg['kind'] == 'chapter': chap.append(f"{ts(int(pg['t0']))} Ch {pg['num']}: {pg['title']}"); LAST[0] = pg['t0']
    NUM = {'Absolute, Relative & Percentage Error': 'Absolute, relative & percentage error', 'Roots: Where to Start': 'Roots: sign change rule', 'Bisection Method: Solved Example': 'Bisection solved example', 'Newton-Raphson: More Examples': 'Newton-Raphson: x log x = 1.2, square root', 'Compare All 5 Root Methods': 'Compare all 5 root methods', 'Practice: Roots of Equations': 'Practice questions (roots)', 'Back Substitution & Pivoting': 'Back substitution & partial pivoting', 'Inverse of a Matrix by Gauss-Jordan': 'Inverse of a matrix', "LU Decomposition: Crout's Method": "Crout's method", 'Gauss-Seidel Method': 'Gauss-Seidel', 'Practice: Linear Systems': 'Practice questions (linear systems)', 'Difference Tables': 'Difference tables', 'Finding Missing Terms': 'Missing terms', 'Newton Forward: Solved Example': 'Newton forward solved example', 'Newton Backward Interpolation': 'Newton backward interpolation', 'Gauss Forward & Backward Formulas': 'Gauss forward & backward', 'Stirling, Bessel & Laplace-Everett': 'Stirling, Bessel & Everett', "Lagrange's Interpolation Formula": "Lagrange's formula", 'Practice: Interpolation': 'Practice questions (interpolation)', "Simpson's 1/3 & 3/8 Rules": "Simpson's 1/3 & 3/8 rules", "Weddle's Rule & Which Rule Is Best?": "Weddle's rule & which rule is best", 'Practice: Differentiation & Integration': 'Practice questions (integration)', "Taylor's Series Method": "Taylor's series method", "Modified Euler's Method": "Modified Euler's method", 'RK4: Solved Example': 'RK4 solved example', 'RK4: Second Example': 'RK4 second example', 'Practice: Differential Equations': 'Practice questions (ODEs)', 'Least Squares: Parabola': 'Least squares parabola', 'Formula Sheet 1: Roots & Linear Systems': 'Formula sheet', 'Which Method When?': 'Which method when?', 'Most Asked Exam Questions': 'Most asked questions'}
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
with open(f'{OUT}/Numerical_Methods_English.srt', 'w') as f:
    for i, (a, b, s) in enumerate(subs, 1): f.write(f'{i}\n{srt_t(a)} --> {srt_t(b)}\n{s}\n\n')
print('\n'.join(chap)); print('subtitles', len(subs))
