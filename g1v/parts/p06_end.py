# ===================================================================================== PART 6: REVISION, PRACTICE, OUTRO
chapter(6, 'Part six. Your one-page revision sheet, and how to practise.')

p = page('One-Page Revision Sheet', 6)
beat(p, '''Your one-page revision sheet. Take a screenshot. Implication is false only for true implies false. The contrapositive is equivalent, the converse is not. After 'only if' goes right; after 'if' or 'when' goes left.''',
     T(0, '[r:1.]  p → q is false only for T → F;    p → q ≡ ¬p ∨ q;    ¬(p → q) ≡ p ∧ ¬q', size=31, color='black'),
     T(1, '[r:2.]  contrapositive ≡ original;    converse ≡ inverse  (≢ original)', size=31, color='black'),
     T(2, '[r:3.]  "p only if q" = p → q;    "p if q", "p when q" = q → p;    "p unless q" = p ∨ q', size=31, color='black'))
beat(p, '''Four: to test a tautology, assume it's false. If that leads to a contradiction, it's a tautology. Five: A implies B means you check B only in the rows where A is true. And know De Morgan, absorption and exportation by heart.''',
     T(4, '[r:4.]  Tautology test: assume FALSE;  contradiction  ⇒  tautology', size=31, color='black'),
     T(5, '[r:5.]  A ⇒ B: check B only where A is TRUE.    Laws: De Morgan, absorption, exportation', size=31, color='black'))
beat(p, '''For all goes with implies, there exists with and, and a not flips every quantifier. There exists for all implies for all there exists, not back. And x on the left of an arrow flips the quantifier.''',
     T(7, '[r:6.]  ∀ with →,   ∃ with ∧.    ¬ flips every quantifier it passes', size=31, color='blue'),
     T(8, '[r:7.]  ∃y∀x ⇒ ∀x∃y  (not back).    ∀/∧ and ∃/∨ are ≡;  the other two are one-way', size=31, color='blue'),
     T(9, '[r:8.]  ∀x (P(x) → W)  ≡  ∃x P(x) → W        (x on the left of → flips)', size=31, color='blue'))
beat(p, '''Nine: exactly one means someone has it, and anyone who has it is that same one. And ten: to prove a formula is not valid, one tiny counterexample is enough.''',
     T(11, '[r:9.]  Exactly one:  ∃x ( P(x) ∧ ∀y ( P(y) → y = x ) )', size=31, color='blue'),
     T(12, '[r:10.]  Not valid?  One tiny counterexample (domain {1, 2}) is enough', size=31, color='blue'),
     Stamp(1500, 120, 'SCREENSHOT!', rot=-6))

p = page('Practise on CrackGATE CSE', 6)
beat(p, '''Now practise. Open CrackGATE CSE, link in the description, and go to Discrete Mathematics: all eighty-three PYQs from 2016 to 2026, with official answers and a simple explanation for every option.''',
     ImgH(1340, 200, 760, 'app_dm.png', frame='phone'),
     T(0, 'crackgate-cse.vercel.app', size=40, font='bold', color='blue'),
     *Bul(2, 'Discrete Mathematics: all 83 PYQs (2016–2026)', size=32),
     *Bul(3, 'official answers + a simple explanation for each option', size=32))
beat(p, '''Three questions in every subject are free. To unlock a whole subject, pay ten rupees with any UPI app, and it stays open for four days. There's also a new tab: the latest five years of full papers, and GATE 2026 CS1 is completely free.''',
     *Bul(5, '3 free questions in every subject', size=32),
     *Bul(6, '₹10 unlocks a subject for 4 days (any UPI app)', size=32),
     *Bul(7, 'New: Latest 5 Years Papers (2022–2026), 2026 CS1 free', size=32))
beat(p, '''Your homework for today: solve all seventeen logic questions again, without looking at the solutions. If you get one wrong, rewatch that part of this video. The chapters are in the description.''',
     Box(180, L(10) - 46, 1060, 140, None, 'red', fill='pink'),
     T(10, 'Homework: re-solve all 17 logic PYQs', x=210, size=34, font='bold', color='black'),
     T(11, 'without the solutions. Wrong? Rewatch that part.', x=210, size=31, color='black'),
     Stamp(1100, 120, 'PRACTICE', rot=-6))

p = page('Day 1 Done! See You on Day 2', 6)
beat(p, '''That's day one done. You learned propositional logic, tautologies and inference, and first-order logic. And you solved all seventeen logic questions from the last eleven years of GATE.''',
     T(0, 'Day 1 done  ✓', size=46, font='bold', color='green'),
     T(1, 'propositional logic · tautology & inference · first-order logic · all 17 logic PYQs (2016–2026)', size=29, color='blue'))
beat(p, '''Tomorrow, day two: sets, relations, functions, partial orders and lattices. If this helped, like the video, subscribe to TechVibe24, turn on the bell, and share it with your GATE group. And comment below: which of today's seventeen questions was the hardest for you? See you tomorrow.''',
     Box(180, L(3) - 46, 1540, 76, None, 'blue', fill='sky'),
     T(3, 'Day 2 (29 Dec):  Sets, Relations, Functions, Partial Orders & Lattices', x=210, size=33, font='bold', color='black'),
     T(5, 'Like  ·  Subscribe to @TECHVIBE24  ·  Turn on the bell  ·  Share with your GATE group', size=31, color='blue'),
     T(6, 'Comment: which of the 17 PYQs was the hardest for you?', size=31, color='blue'),
     T(9, 'GATE 2027 starts 6 Feb: 39 more days of the series. Keep going!', size=38, font='bold', color='red'),
     T(14, 'Made by P Om Shiva, M.Tech CSE (2nd year), Pondicherry University  ·  Voiceover is AI-generated', size=24, color='grey'),
     Stamp(1480, 110, 'DAY 1 DONE', rot=-6))

p = page('See you on Day 2', 6, kind='outro')
beat(p, '''See you on day two.''')
