'''YouTube chapters + English subtitles (SRT) from the final timeline.   python hcv/gen_meta.py OUT_DIR'''
import json, os, re, sys, textwrap
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
tl = json.load(open(f'{HERE}/build/tl.json'))
def ts(t): return '%d:%02d:%02d' % (t // 3600, t % 3600 // 60, t % 60) if t >= 3600 else '%d:%02d' % (t // 60, t % 60)
chap = ['0:00 Introduction and syllabus map']; LAST = [0]
for pg in tl['pages']:
    if pg['kind'] == 'chapter': chap.append(f"{ts(int(pg['t0']))} Ch {pg['num']}: {pg['title']}"); LAST[0] = pg['t0']
    NUM = {'Measuring Satisfaction: SUS Numerical': 'SUS score numerical', 'Colour Contrast: Numerical': 'Colour contrast numerical', 'Prototyping Techniques': 'Wizard of Oz and paper prototypes', 'GOMS: Goals, Operators, Methods, Selection': 'GOMS explained', 'KLM: Worked Example': 'KLM numerical', 'CMN-GOMS: Worked Example': 'CMN-GOMS numerical', "Fitts' Law: Worked Example": "Fitts' law numerical", 'Hick-Hyman: Worked Examples': 'Hick-Hyman numerical', 'Case Study 2: Project Ernestine': 'Project Ernestine', "Shneiderman's Eight Golden Rules (5-8)": 'Golden rules 5 to 8', "Norman's Seven Stages of Action": "Norman's 7 stages of action", 'The Gulfs of Execution and Evaluation': 'Gulfs of execution and evaluation', "Nielsen's Ten Heuristics (6-10)": 'Heuristics 6 to 10', "Nielsen's Heuristics: Example of Use": 'Heuristics: example of use', 'How Many Evaluators or Users?': 'How many evaluators (numerical)', 'Cognitive Walkthrough: Worked Example': 'Cognitive walkthrough example', 'Hypotheses and Variables': 'Hypotheses and variables', 'Counterbalancing: Latin Squares': 'Latin squares', 'One-Way ANOVA: Numerical': 'One-way ANOVA numerical', 'HTA Example: Withdraw Cash': 'HTA example', 'CTT Example: ATM': 'CTT example', 'FSM: ATM Dialog': 'FSM example', 'State Charts: Concurrency and History': 'Concurrency and history', 'Petri Net Example: Login Form': 'Petri net example', 'MHP Parameters': 'MHP parameters', 'MHP: Worked Numericals': 'MHP numericals', 'OOM Example: Email Client': 'OOM example: email client', 'Most Asked Exam Questions': 'Most asked exam questions'}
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
