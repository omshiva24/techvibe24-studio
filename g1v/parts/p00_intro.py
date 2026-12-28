# ===================================================================================== INTRO
p = page('GATE CSE in 40 Days: Day 1', 0, kind='cover')
beat(p, '''Welcome to day one of GATE CSE in forty days. Today: propositional logic and first-order logic, the first chapter of discrete mathematics. Logic is the language of computer science, and GATE asks it almost every year.''')
beat(p, '''First, I'll explain every concept GATE asks, in simple words. Then we'll solve all seventeen logic questions GATE asked from 2016 to 2026, step by step. By the end, logic will be your easiest marks.''')

p = page('Why Logic Matters in GATE', 0)
beat(p, '''First, why logic? I went through every GATE computer science paper from 2016 to 2026. That's seventeen papers. Logic came up seventeen times, in fourteen of those seventeen papers, worth twenty-three marks in total. So expect one question, sometimes two, in your exam.''',
     Tab(180, 208, [470, 1080], 60, [
         ['What I checked', 'Result'],
         ['GATE CS papers', '2016 to 2026: 17 papers'],
         ['Logic questions', '17, in 14 of the 17 papers'],
         ['Total marks', '23   (11 one-mark + 6 two-mark: MCQ, MSQ, NAT)'],
         ['Syllabus line', 'Discrete Mathematics: propositional and first-order logic']],
         color='blue', size=30, fills={(0, 0): 'sky', (0, 1): 'sky'}, colors={(2, 1): 'red'}))
beat(p, '''And they keep repeating the same few ideas: tautologies and equivalences, English sentences into logic, quantifier rules, and reading what a formula really says. Learn these patterns once, and you can solve every one of them.''',
     T(9, 'What GATE asked:', size=34, font='bold', color='black'),
     T(10, '6  tautology, equivalence, implication        4  English sentence → logic formula', x=200, size=31, color='blue'),
     T(11, '4  quantifier rules and validity               3  reading a formula: induction, primes, models', x=200, size=31, color='blue'),
     Stamp(1500, 120, '17 PYQs', rot=-6))

p = page('How Today\'s Video Works', 0)
beat(p, '''Today's video has six parts: two parts of concepts, then their eight PYQs; then first-order logic, and its nine PYQs; and finally a one-page revision sheet.''',
     Tab(180, 208, [160, 1100], 56, [
         ['Part', 'Topic'],
         ['1', 'Propositional logic: connectives, implication, English to logic'],
         ['2', 'Tautology, equivalence, the laws, rules of inference'],
         ['3', 'PYQs: 8 propositional logic questions (2016–2026)'],
         ['4', 'First-order logic: predicates, ∀, ∃, the quantifier rules'],
         ['5', 'PYQs: 9 first-order logic questions (2016–2026)'],
         ['6', 'One-page revision sheet + practice']],
         color='blue', size=30, fills={(0, 0): 'sky', (0, 1): 'sky'}, colors={(3, 1): 'red', (5, 1): 'red'}))
beat(p, '''Every question is shown exactly as it appeared in the official paper, with a tag like this one. When you see a question, pause the video and try it yourself first. Then watch the solution. That's how it sticks.''',
     Tag(10, 'PYQ 1 · GATE 2024 Set 2, Q12 · 1 mark · MCQ', size=32),
     T(11, 'Pause → try it yourself → then watch the solution', size=36, font='bold', color='green'),
     Stamp(1500, 120, 'DAY 1', rot=-6))
