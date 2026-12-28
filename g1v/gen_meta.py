'''YouTube chapters, English subtitles (SRT) and the YouTube text for Day 1, from the final timeline.   python g1v/gen_meta.py OUT_DIR'''
import json, os, re, sys, textwrap
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
tl = json.load(open(f'{HERE}/build/tl.json'))
def ts(t): t = int(t); return '%d:%02d:%02d' % (t // 3600, t % 3600 // 60, t % 60) if t >= 3600 else '%d:%02d' % (t // 60, t % 60)
chap = ['0:00 Day 1 intro: why logic matters in GATE']
k = 0; part = None   # a PYQ part's title card is too short for its own chapter: it joins its first PYQ
for pg in tl['pages']:
    if pg['kind'] == 'chapter':
        if 'PYQ' in pg['title']: part = pg
        else: chap.append(f"{ts(pg['t0'])} Part {pg['num']}: {pg['title']}")
    if pg.get('pyq'):
        k += 1; q = pg['pyq'].split(' · ')[0]
        if part: chap.append(f"{ts(part['t0'])} Part {part['num']}: {part['title']} · PYQ {k}: {q}"); part = None
        else: chap.append(f"{ts(pg['t0'])} PYQ {k}: {q}")
open(f'{OUT}/chapters.txt', 'w').write('\n'.join(chap) + '\n')
def srt_t(t): ms = int(round(t * 1000)); return '%02d:%02d:%02d,%03d' % (ms // 3600000, ms % 3600000 // 60000, ms % 60000 // 1000, ms % 1000)
SAY = {'C S E': 'CSE', 'P Y Qs': 'PYQs', 'P Y Q': 'PYQ', 'M S Q': 'MSQ', 'U P I': 'UPI', 'C S 1': 'CS1', 'Crack Gate': 'CrackGATE', 'TechVibe twenty-four': 'TechVibe24', 'X OR': 'XOR'}
subs = []
for pg in tl['pages']:
    for b in pg['beats']:
        s0 = b['say']
        for a_, b_ in SAY.items(): s0 = s0.replace(a_, b_)
        sents = [s.strip() for s in re.split(r'(?<=[.!?])\s+', s0) if s.strip()]
        tot = sum(len(s) for s in sents); t = b['t0']
        for s in sents:
            d = b['d'] * len(s) / tot
            chunks = textwrap.wrap(s, 84) or [s]; per = d / len(chunks)
            for c in chunks:
                subs.append((t, t + per, '\n'.join(textwrap.wrap(c, 42)))); t += per
with open(f'{OUT}/GATE_CSE_40_Days_Day_01_Logic_English.srt', 'w') as f:
    for i, (a, b, s) in enumerate(subs, 1): f.write(f'{i}\n{srt_t(a)} --> {srt_t(b)}\n{s}\n\n')
mins = round(tl['T'] / 60)
txt = f'''YOUTUBE TITLE (pick one)
------------------------
1) Day 1: Propositional & First-Order Logic | All 17 GATE PYQs Solved (2016–2026) | GATE CSE in 40 Days
2) GATE CSE 2027 Day 1: Logic in One Video | Concepts + 17 PYQs | Discrete Maths
3) Propositional and Predicate Logic for GATE CSE | Every PYQ 2016–2026 Solved | Day 1/40


YOUTUBE DESCRIPTION
-------------------
Day 1 of GATE CSE in 40 Days: Discrete Mathematics, Propositional & First-Order Logic.

In this {mins}-minute video:
• Every logic concept GATE asks, in simple words: connectives, the implication "promise rule", converse/inverse/contrapositive, English-to-logic trap words (only if, if, when, unless), tautology, equivalence vs implication, the laws, rules of inference
• First-order logic: predicates, ∀ and ∃, the golden pattern (∀ with →, ∃ with ∧), negating quantifiers, nested quantifiers, one-way rules, the "no x" rules, "exactly one", validity
• ALL 17 logic PYQs from GATE CS 2016–2026, shown exactly as asked and solved step by step (official answers)
• A one-page revision sheet at the end

Logic appeared in 14 of the last 17 GATE CS papers (23 marks in total), so these are marks you can't afford to lose.

▶ Practise on CrackGATE CSE: all 1,105 GATE CSE PYQs (2016–2026), subject-wise, with official answers and a simple explanation for every option. 3 free questions in every subject; unlock a subject for ₹10 for 4 days (any UPI app). New: Latest 5 Years Papers (2022–2026), GATE 2026 CS1 is free.
https://crackgate-cse.vercel.app

Homework: re-solve all 17 logic PYQs without looking at the solutions.

▶ Tomorrow, Day 2 (29 Dec): Sets, Relations, Functions, Partial Orders & Lattices.
▶ Full 40-day plan: see the series trailer on the channel.

Chapters
{chr(10).join(chap)}

Subscribe and turn on the bell so you don't miss a day: https://youtube.com/@techvibe24
Share it with your GATE group.

Made by P Om Shiva, M.Tech CSE (2nd year), Pondicherry University. Voiceover is AI-generated.
Questions are from the official GATE CS papers (2016–2026); answers follow the official answer keys.

#GATE2027 #GATECSE #DiscreteMathematics #PropositionalLogic #PredicateLogic #GATEPYQ #40DaysGATE #TechVibe24


YOUTUBE TAGS (paste into the tags box)
--------------------------------------
gate cse 2027, gate 2027, propositional logic gate, first order logic gate, predicate logic gate, discrete mathematics gate, gate cse pyq, gate logic pyq, mathematical logic gate, gate 40 days, gate cse day 1, tautology, contrapositive, quantifiers, crackgate cse, techvibe24


PINNED COMMENT
--------------
Day 1 done ✅ Which of the 17 logic PYQs was the hardest for you? Comment the PYQ number 👇
Practise all 83 Discrete Maths PYQs here: https://crackgate-cse.vercel.app
Day 2 (Sets, Relations, Functions, Lattices) drops tomorrow.
'''
open(f'{OUT}/YouTube_Text_GATE_40_Days_Day_01.txt', 'w').write(txt)
print('\n'.join(chap)); print('subtitles', len(subs))
