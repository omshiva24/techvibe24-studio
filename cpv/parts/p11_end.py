# ===================================================================================== END: PLAN, TIPS, OUTRO
p = page('Your Study Plan to March 2027', 10)
beat(p, '''That's all ten topics. Now, how do you prepare in the time left? With the exam expected in March 2027, you have about ten weeks. Spend two weeks on each pair of topics, and keep the last two weeks only for full mock tests.''',
     T(0, 'About 10 weeks left. Two weeks per unit pair, then two weeks of mocks.', size=34, font='bold', color='black'))
beat(p, '''Weeks one and two: operating systems, topics five and six. Solve every numerical type: scheduling, Banker's, paging, L R U, and disk. Weeks three and four: data structures, topics seven and eight. Memorise the sorting table and the tree formulas. Weeks five and six: digital, topics nine and ten. Practise two's complement, I triple E 754, K maps and flip-flops. Weeks seven and eight: maths, topics two, three and four, twenty questions a day.''',
     Tab(180, L(1) + 10, [240, 520, 880], 56, [['Weeks', 'Topics', 'Focus'], ['1-2', '5, 6  Operating systems', 'scheduling, Banker\'s, paging, LRU, disk numericals'],
                                             ['3-4', '7, 8  Data structures', 'sorting table, tree formulas, traversals, hashing'],
                                             ['5-6', '9, 10  Digital', "2's complement, IEEE 754, K-maps, flip-flops"],
                                             ['7-8', '2, 3, 4  Mathematics', '20 questions a day: formulas first, then speed'],
                                             ['9-10', 'Full mocks', 'one 75-question mock in 90 minutes daily + review every mistake'],
                                             ['Daily', '1  Reasoning', '15 questions in 15 minutes']],
         color='blue', size=28, order='row', fills={(0, c): 'sky' for c in range(3)}, colors={(5, 1): 'red', (6, 1): 'green'}))
beat(p, '''Weeks nine and ten: one full seventy-five question mock every day, in ninety minutes, and then review every wrong answer. And every single day from week one, do fifteen reasoning questions in fifteen minutes. That speed buys you time for the numericals in the exam.''',
     T(11, 'Reasoning speed in the exam = extra time for the numericals.', size=32, color='green'),
     Stamp(1500, 120, '10 WEEKS', rot=-6))

p = page('Exam-Day Tips and the Traps', 10)
beat(p, '''A few exam-day tips. You have seventy-two seconds per question on average. Answer all the one-line fact questions first, in two rounds: the easy ones first, then the rest. Skip a question only if you cannot rule out even one option.''',
     *Bul(0, '72 seconds per question on average'), *Bul(1, 'Two rounds: easy one-liners first, then the numericals'),
     *Bul(2, 'Skip only if you cannot rule out even ONE option'))
beat(p, '''And watch for the traps. In the past papers, the wrong options were often partial answers. Thirty-eight right instead of twenty-two wrong. F I F O's ten faults instead of L R U's nine. Fourteen address lines instead of fifteen. The Banker's algorithm offered as a recovery method. So before you click, read the question one more time: what exactly does it ask for?''',
     Box(180, L(4) - 40, 1500, 290, None, 'red', fill='pink'),
     T(4, 'Traps seen in past papers:', x=210, size=34, font='bold', color='black'),
     T(5, '38 (right) instead of 22 (wrong)          FIFO\'s 10 faults instead of LRU\'s 9', x=210, size=32, color='red'),
     T(6, '14 address lines instead of 15             Banker\'s (avoidance) offered as recovery', x=210, size=32, color='red'),
     T(7, 'Before clicking: read the question once more. What EXACTLY does it ask?', x=210, size=32, font='bold', color='black'))
beat(p, '''And one last thing: if the English and Hindi versions differ, the English version is final.''',
     T(10, 'If English and Hindi differ, the English version is final.', size=32, color='blue'),
     Stamp(1500, 120, 'TRAPS', rot=-6))

p = page('You Did It!', 10)
beat(p, '''And that's the complete CUET PG computer science revision. You covered all ten top topics: reasoning, sets and probability, algebra and coordinate geometry, calculus, processes and scheduling, memory and paging, stacks and sorting, trees and hashing, number systems, and circuits. And you solved more than fifty real previous year questions from 2025 and 2026, plus practice numericals.''',
     T(0, 'You covered', size=36, font='bold', color='green'),
     T(1, '10 topics: reasoning · sets & probability · algebra & geometry · calculus · processes · memory', x=200, size=29, color='black'),
     T(2, 'stacks & sorting · trees & hashing · number systems · Boolean algebra & circuits', x=200, size=29, color='black'),
     T(4, 'You solved', size=36, font='bold', color='green'),
     T(5, '50+ real previous year questions from the 2025 and 2026 papers + practice numericals', x=200, size=29, color='black'))
beat(p, '''The full study guide, with every question and solution, is linked in the description. If this helped, please like, subscribe to TechVibe twenty-four, and share it with friends who are writing CUET PG. Comment the topic you find hardest, and I'll make a deeper video on it. All the best for your exam!''',
     Box(180, L(7) - 42, 1540, 190, None, 'blue', fill='sky'),
     T(7, '[k:Study guide with every question + solution: link in the description]', x=220, size=32, color='black'),
     T(8, 'Like · Subscribe to @TECHVIBE24 · Share with friends writing CUET PG', x=220, size=32, color='blue'),
     T(9, 'Comment: which topic is hardest for you?', x=220, size=32, color='blue'),
     T(12, 'All the best for CUET PG 2027!', size=40, font='bold', color='red'),
     T(14, 'Made by P Om Shiva, M.Tech CSE (2nd year), Pondicherry University · Voiceover is AI-generated', size=24, color='grey'),
     Stamp(1480, 110, 'THE END', rot=-6))

p = page('All the best', 10, kind='outro')
beat(p, '''All the best. See you in the next video.''')
