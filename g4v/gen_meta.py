'''YouTube chapters, Hinglish subtitles (SRT) and the YouTube text for Day 3, from the final timeline.   python g4v/gen_meta.py OUT_DIR'''
import json, os, re, sys, textwrap
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
tl = json.load(open(f'{HERE}/build/tl.json'))
def ts(t): t = int(t); return '%d:%02d:%02d' % (t // 3600, t % 3600 // 60, t % 60) if t >= 3600 else '%d:%02d' % (t // 60, t % 60)
chap = ['0:00 Day 3 intro: why this topic matters in GATE']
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
sys.path.insert(0, HERE); from content import SPEAK
SAY = {v: k for k, v in sorted(SPEAK.items(), key=lambda kv: -len(kv[1]))}   # Devanagari spellings back to the written form
subs = []
for pg in tl['pages']:
    for b in pg['beats']:
        s0 = b['say']
        for a_, b_ in SAY.items(): s0 = s0.replace(a_, b_)
        sents = [s.strip() for s in re.split(r'(?<=[.!?।])\s+', s0) if s.strip()]
        tot = sum(len(s) for s in sents); t = b['t0']
        for s in sents:
            d = b['d'] * len(s) / tot
            chunks = textwrap.wrap(s, 84) or [s]; per = d / len(chunks)
            for c in chunks:
                subs.append((t, t + per, '\n'.join(textwrap.wrap(c, 42)))); t += per
with open(f'{OUT}/GATE_CSE_40_Days_Day_03_Groups_Combinatorics_Hinglish.srt', 'w') as f:
    for i, (a, b, s) in enumerate(subs, 1): f.write(f'{i}\n{srt_t(a)} --> {srt_t(b)}\n{s}\n\n')
mins = round(tl['T'] / 60)
TITLES = ['Day 3: Groups, Counting, Recurrences & Generating Functions | All 27 GATE PYQs | Hindi | GATE CSE',
          'GATE CSE 2027 Day 3 in Hindi: Groups & Combinatorics | 27 PYQs (42 Marks) Solved',
          "Groups, Lagrange, Counting, Recurrences for GATE CSE (Hinglish) | Every PYQ 2016–2026 | Day 3/40"]
assert all(len(t) <= 100 for t in TITLES), [len(t) for t in TITLES]
txt = f'''YOUTUBE TITLE (pick one)
------------------------
1) {TITLES[0]}
2) {TITLES[1]}
3) {TITLES[2]}


YOUTUBE DESCRIPTION
-------------------
Day 3 of GATE CSE in 40 Days: Discrete Mathematics, Groups & Combinatorics (counting, recurrences, generating functions). This video is in Hinglish (Hindi + English): explained in Hindi, with every technical term in English, and the notes on screen in English.

In this {mins}-minute video:
• Groups: semigroup, monoid, group, abelian group; symmetric difference; Zₙ, order of an element, self-inverse elements; abelian shortcuts; Lagrange's theorem, cyclic groups, Cauchy
• Powers mod n: remainders repeat in a cycle, Fermat's little theorem, the (−1) shortcut
• Counting: sum and product rules, permutations and combinations, balls into bins (stars and bars, partitions), count the opposite, inclusion–exclusion, onto functions, derangements
• Recurrences: build one from the last step, Fibonacci shape, unrolling, characteristic equation, binary trick, mathematical induction
• Generating functions: the 4 series to know, shifting, pulling out a coefficient, the fastest MCQ trick
• ALL 27 PYQs on these topics from GATE CS 2016–2026, shown exactly as asked and solved step by step (official answers)
• A one-page revision sheet at the end

These topics appeared in 15 of the last 17 GATE CS papers: 27 questions, 42 marks in total. That is the most marks of any part of Discrete Maths.

▶ Practise on CrackGATE CSE: all 1,105 GATE CSE PYQs (2016–2026), subject-wise, with official answers and a simple explanation for every option. 3 free questions in every subject; unlock a subject for ₹10 for 4 days (any UPI app). Latest 5 Years Papers (2022–2026): GATE 2026 CS1 is free.
https://crackgate-cse.vercel.app

Homework: re-solve all 27 PYQs of today without looking at the solutions.

▶ Missed Days 1–2? Logic (17 PYQs) and Sets, Relations, Functions & Lattices (16 PYQs) are on the channel.
▶ Tomorrow, Day 4 (31 Dec): Graph Theory, the last part of Discrete Maths.
▶ Full 40-day plan: see the series trailer on the channel.

Chapters
{chr(10).join(chap)}

Subscribe and turn on the bell so you don't miss a day: https://youtube.com/@techvibe24
Share it with your GATE group.

Made by P Om Shiva, M.Tech CSE (2nd year), Pondicherry University. Voiceover is AI-generated.
Questions are from the official GATE CS papers (2016–2026); answers follow the official answer keys.

#GATE2027 #GATECSE #DiscreteMathematics #GroupTheory #Combinatorics #RecurrenceRelations #GeneratingFunctions #GATEPYQ #GATEHindi #TechVibe24


YOUTUBE TAGS (paste into the tags box)
--------------------------------------
gate cse 2027, gate 2027, gate cse hindi, group theory gate, lagrange theorem gate, combinatorics gate, permutation and combination gate, recurrence relation gate, generating functions gate, inclusion exclusion, derangements, discrete mathematics gate in hindi, gate discrete maths pyq, gate 40 days, gate cse day 3, crackgate cse, techvibe24


PINNED COMMENT
--------------
Day 3 done ✅ Which of today's 27 PYQs was the hardest for you? Comment the PYQ number 👇
Practise all 83 Discrete Maths PYQs here: https://crackgate-cse.vercel.app
Day 4 (Graph Theory) drops tomorrow.
'''
open(f'{OUT}/YouTube_Text_GATE_40_Days_Day_03.txt', 'w').write(txt)
print('\n'.join(chap)); print('subtitles', len(subs))
