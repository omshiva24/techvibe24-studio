# ===================================================================================== INTRO
p = page('Analysis of Algorithms', 0, kind='cover')
beat(p, '''Analysis of Algorithms. The complete syllabus, all five units, in one video. Every topic is explained in simple words,
and every numerical is solved step by step, so that no doubt is left.''')
beat(p, '''This video follows the common university syllabus for B Tech, M Tech, M C A and B Sc computer science.
The handwritten notes from this video are in a free P D F, and the link is in the description. Let's start.''')

p = page('The Syllabus Map', 0)
beat(p, '''Here's the whole syllabus on one page. Unit one: the basics of algorithms, asymptotic notations, calculating complexity,
and divide and conquer: binary search, merge sort, quick sort, and Strassen's matrix multiplication.''',
     Tab(180, 236, [150, 1350], 62, [
         ['Unit', 'Topics (chapter numbers)'],
         ['1', 'Algorithms, notations, complexity (1-3) · Divide & conquer: binary search, merge, quick, Strassen (4-7)'],
         ['2', 'Greedy: knapsack, job sequencing, merge patterns, MST (8-11) · DP: matrix chain, LCS, 0/1 knapsack (12-14)'],
         ['3', 'Branch & bound: TSP, lower bounds (15-16) · Backtracking: n-queens (17) · String matching (18-19)'],
         ['4', 'Assignment & QAP (20) · Randomized: Las Vegas, Monte Carlo, min-cut, 2-SAT (21) · Flow problems (22)'],
         ['5', 'P, NP, NP-hard, NP-complete, Cook\'s theorem (23) · SAT & vertex cover (24) · Approximation (25)']],
         color='blue', size=24, fills={(1, 0): 'sky'}))
beat(p, '''Unit two: the greedy method and dynamic programming. Unit three: branch and bound, lower bound theory, backtracking, and string matching.
Unit four: assignment problems, randomized algorithms, and three famous flow and scheduling problems.
And unit five: P, N P, N P complete, Cook's theorem, and approximation algorithms.''',
     HL(184, 236 + 62 * 2 + 6, 142, 50, 'green'), HL(184, 236 + 62 * 3 + 6, 142, 50, 'pink'),
     HL(184, 236 + 62 * 4 + 6, 142, 50, 'yellow'), HL(184, 236 + 62 * 5 + 6, 142, 50, 'grey'))
beat(p, '''Chapter twenty-six is a full revision, with every complexity in one table and the most asked exam questions.
Use the chapters in the description to jump to any topic, and pause the video to try each numerical yourself before you see the answer.''',
     T(11, 'Ch 26 = revision: every complexity + most asked questions', size=34, color='black'),
     T(12, 'Tip: [h:pause and solve] each numerical first, then check', size=34, color='green'),
     Stamp(1500, L(12) - 30, 'ALL 5 UNITS', rot=-6))
