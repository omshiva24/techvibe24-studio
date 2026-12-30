# ===================================================================================== PART 3: GRAPH COLOURING
chapter(3, 'Part three: graph colouring. सात PYQs, graph theory का सबसे बड़ा part.')

p = page('Graph Colouring and the Chromatic Number', 3)
TRI = {'a': (1350, 300), 'b': (1250, 470), 'c': (1450, 470)}
beat(p, '''Proper colouring: हर vertex को colour दो, ऐसे कि कोई भी दो neighbours same colour न हों। कम से कम जितने colours लगें, उसे chromatic number कहते हैं, chi of G.''',
     T(0, 'Proper colouring:  neighbours never share a colour', size=34, font='bold', color='black'),
     T(1, 'Chromatic number χ(G) = the fewest colours that work', size=33, color='blue'))
beat(p, '''Chi निकालने के दो steps. Lower bound: अगर graph में k vertices का clique है, यानी k vertices जो सब आपस में जुड़े हैं, तो कम से कम k colours. Triangle है, तो कम से कम 3. Upper bound: कोई actual colouring बनाकर दिखाओ। दोनों मिल जाएं, तो answer पक्का।''',
     *gdraw(TRI, [('a', 'b'), ('b', 'c'), ('a', 'c')], color='red', fills={'a': 'pink', 'b': 'sky', 'c': 'green'}),
     T(3, 'Lower bound:  a clique of k vertices  ⇒  χ ≥ k   (triangle ⇒ ≥ 3)', size=31, color='red'),
     T(4, 'Upper bound:  actually colour it with that many', size=31, color='green'),
     T(5, 'both meet  ⇒  done', size=31, font='bold', color='black'))
beat(p, '''याद रखने वाली values: K n के n. Even cycle के 2, odd cycle के 3. दो या ज़्यादा vertices वाले tree के 2. और कोई भी planar graph, 4 colours में हो जाता है: यह four colour theorem है।''',
     Tab(180, L(7) - 30, [420, 240, 420, 240], 54, [['Kₙ', 'n', 'even cycle', '2'], ['odd cycle', '3', 'tree (n ≥ 2)', '2'], ['any planar graph', '≤ 4', 'bipartite (with an edge)', '2']],
         color='blue', size=30, hdr=False, colors={(r, c): 'red' for r in range(3) for c in (1, 3)}),
     T(11, 'Four colour theorem:  every planar graph needs at most 4 colours  (K₄ needs all 4)', size=30, font='bold', color='green'),
     Stamp(1500, 120, 'COLOURS', rot=-6))

# ---------------------------------------------------------------- PYQ 10
p, n = qinline(10, 'GATE 2016 Set 2, Q13 · 1 mark', 'CS-2016-S2-Q13.png', '''GATE 2016 set 2. किसी भी planar graph को vertex colour करने के लिए minimum कितने colours हमेशा काफी हैं? Pause कीजिए।''', 3, maxh=110)
beat(p, '''Four colour theorem: हर planar graph 4 colours में. और 4 सच में चाहिए भी, क्योंकि K 4 planar है और उसे 4 colours लगते हैं। Answer 4.''',
     T(n, 'Four colour theorem:  4 always suffice', size=34, color='blue'),
     T(n + 1, 'K₄ is planar and needs 4   →   3 is not enough', size=34, color='blue'),
     *Ans(n + 3, 'Answer: 4'),
     Stamp(1500, 120, 'NAT', rot=-6))

# ---------------------------------------------------------------- PYQ 11
p, n = qinline(11, 'GATE 2018, Q28 · 1 mark', 'CS-2018-Q28.png', '''GATE 2018. इस graph का chromatic number? Pause कीजिए।''', 3, maxh=420)
beat(p, '''Lower bound: a, b, c एक triangle है, तो कम से कम 3. Upper bound: a को 1, b को 2, c को 3. d, b और c के पास है, तो 1. e, a और c के पास, तो 2. f, b, d और e के पास, यानी 2, 1, 2, तो 3. कोई clash नहीं। Answer 3.''',
     T(n, 'triangle a, b, c   ⇒   χ ≥ 3', size=33, color='red'),
     T(n + 1, 'a = 1,  b = 2,  c = 3,  d = 1,  e = 2,  f = 3   (no clash)   ⇒   χ ≤ 3', size=31, color='green'),
     *Ans(n + 3, 'Answer: 3'),
     Stamp(1500, 120, 'NAT', rot=-6))

p = page('Bipartite = 2-Colourable = No Odd Cycle', 3)
beat(p, '''तीन बातें एक ही हैं: graph bipartite है, graph 2 colours में हो जाता है, और graph में कोई odd length cycle नहीं। क्यों? Cycle पर चलते हुए colours alternate होते हैं: 0, 1, 0, 1. Odd cycle में वापस आते समय clash होगा।''',
     Box(180, L(1) - 46, 1540, 76, None, 'red', fill='pink'),
     T(1, 'Bipartite   ⟺   2-colourable   ⟺   NO odd cycle', x=210, size=38, font='bold', color='red'),
     T(3, 'walk round a cycle: colours alternate 0, 1, 0, 1, ...  an ODD cycle comes back with a clash', size=30, color='blue'),
     T(4, 'even cycles are fine:  e.g. a square (C₄) is bipartite', size=30, color='blue'))
beat(p, '''Test कैसे करें? BFS चलाओ, और levels को alternately colour करो। अगर कोई edge same colour वाले दो vertices को जोड़े, तो bipartite नहीं। Adjacency list पर यह order V plus E time लेता है, जो optimal है।''',
     T(6, 'Test:  BFS, colour the levels alternately;  an edge inside one colour  →  not bipartite', size=30, color='blue'),
     T(7, 'time  Θ(|V| + |E|)  with an adjacency list   (optimal: you must read the graph once)', size=30, font='bold', color='green'),
     Stamp(1500, 120, 'BIPARTITE', rot=-6))

# ---------------------------------------------------------------- PYQ 12
qpage(12, 'GATE 2024 Set 2, Q60 · 2 marks', 'CS-2024-S2-Q60.png', '''GATE 2024 set 2, दो marks. इस 8 vertices वाले graph का chromatic number? Pause कीजिए।''', 3, maxh=640)
p = page('PYQ 12 · Solution', 3)
O8 = {'TL': (1330, 290), 'TR': (1530, 290), 'RU': (1640, 400), 'RL': (1640, 560), 'BR': (1530, 670), 'BL': (1330, 670), 'LL': (1220, 560), 'LU': (1220, 400)}
E8 = [('TL', 'TR'), ('TL', 'LU'), ('TR', 'RU'), ('LU', 'RU'), ('LL', 'RL'), ('BL', 'BR'), ('LU', 'LL'), ('RU', 'RL'),
      ('LL', 'BL'), ('RL', 'BR'), ('TL', 'BL'), ('TR', 'BR'), ('TL', 'RL'), ('TR', 'LL'), ('LU', 'BR'), ('RU', 'BL')]
CA = {k: 'pink' for k in ['TL', 'RU', 'BR', 'LL']}; CA.update({k: 'sky' for k in ['TR', 'LU', 'RL', 'BL']})
beat(p, '''Edges हैं, तो कम से कम 2 colours. अब 2 try करो: ऊपर-left vertex को pink, उसके सारे neighbours को blue, उनके neighbours को pink, ऐसे। कोई clash नहीं आता। दोनों groups में चार-चार vertices हैं।''',
     *gdraw(O8, E8, color='black', r=20, fills=CA, width=2, labels=False),
     T(0, 'has edges  ⇒  χ ≥ 2', size=33, color='blue'),
     T(1, 'colour like BFS:  pink, then all neighbours blue, ...', size=31, color='blue'),
     T(2, 'no edge inside a colour  ✓', size=31, color='green'))
beat(p, '''असल में हर pink vertex, हर blue vertex से जुड़ा है: 4 into 4, सोलह edges. यह K 4 4 है, एक complete bipartite graph. Answer 2.''',
     T(4, '16 edges, every pink joined to every blue', size=31, color='blue'),
     T(5, '→  it is K₄,₄   (complete bipartite)', size=33, font='bold', color='green'),
     *Ans(7, 'Answer: 2'),
     Stamp(860, 120, '2 MARKS', rot=-6))

# ---------------------------------------------------------------- PYQ 13
qpage(13, 'GATE 2026 Set 1, Q55 · 2 marks', 'CS-2026-S1-Q55.png', '''GATE 2026 set 1, दो marks. 2-colorable graphs के बारे में कौन से statements सही हैं? Odd cycles हो सकते हैं? Even cycles हो सकते हैं? Testing का optimal time, V plus E, या E log V? Pause कीजिए।''', 3, maxh=720, x=180)
p = page('PYQ 13 · Solution', 3)
beat(p, '''2-colorable मतलब bipartite, मतलब कोई odd cycle नहीं। तो A गलत। Even cycle हो सकता है, जैसे square. B सही। BFS से test, order V plus E: C सही, और D गलत, क्योंकि E log V optimal नहीं। Answer: B और C.''',
     T(0, '(A) ✗   2-colourable  ⇒  NO odd cycle', size=33, color='red'),
     T(1, '(B) ✓   even cycles are fine  (a square)', size=33, color='green'),
     T(2, '(C) ✓   BFS test:  Θ(|V| + |E|)', size=33, color='green'),
     T(3, '(D) ✗   Θ(|E| log |V|) is slower than optimal', size=33, color='red'),
     *Ans(5, 'Answer: (B), (C)'),
     Stamp(1500, 120, 'MSQ', rot=-6))

p = page('More Colouring Facts', 3)
C5b = {str(i + 1): (1450 + 150 * math.sin(2 * math.pi * i / 5), 640 - 150 * math.cos(2 * math.pi * i / 5)) for i in range(5)}
beat(p, '''Colouring में एक colour वाले vertices आपस में जुड़े नहीं होते, यानी हर colour class एक independent set है। k colours में n vertices बँटे हैं, तो सबसे बड़ी class में कम से कम n by k vertices.''',
     T(0, 'each colour class is an INDEPENDENT set (no edge inside)', size=32, font='bold', color='black'),
     T(1, 'n vertices in k classes   ⇒   the biggest class has ≥ n/k', size=32, color='blue'))
beat(p, '''अगर chi बराबर k, तो हर दो colour classes के बीच कम से कम एक edge होगी। नहीं तो उन दोनों को merge करके k minus 1 colours में हो जाता। तो edges कम से कम k into k minus 1 by 2.''',
     T(3, 'χ = k   ⇒   an edge between EVERY two classes (else merge them)', size=32, color='blue'),
     T(4, '⇒   at least  k(k − 1)/2  edges', size=32, font='bold', color='blue'))
beat(p, '''Trap: chi बराबर k का मतलब यह नहीं कि K k अंदर है। 5 का cycle: chi 3, लेकिन कोई triangle नहीं।''',
     *gdraw(C5b, [(str(i + 1), str((i + 1) % 5 + 1)) for i in range(5)], color='red', fills={'1': 'pink', '2': 'sky', '3': 'pink', '4': 'sky', '5': 'green'}),
     T(6, 'Trap:  χ = k does NOT mean Kₖ is inside', size=32, font='bold', color='red'),
     T(7, 'C₅:  χ = 3,  but no triangle', size=32, color='red'))
beat(p, '''Greedy colouring: vertices एक order में लो, और हर एक को सबसे छोटा colour दो जो उसके neighbours ने नहीं लिया। यह हमेशा proper है, और Delta plus 1 से ज़्यादा colours नहीं लेता, क्योंकि neighbours ज़्यादा से ज़्यादा Delta हैं। लेकिन order खराब हो, तो chi से ज़्यादा colours ले सकता है।''',
     T(9, 'Greedy: each vertex takes the smallest colour its neighbours have not used', size=30, color='blue'),
     T(10, 'always proper;   uses ≤ Δ + 1 colours   (≤ Δ neighbours block colours)', size=30, color='green'),
     T(11, 'but a bad order can use MORE than χ', size=30, color='red'),
     Stamp(860, 120, 'FACTS', rot=-6))

# ---------------------------------------------------------------- PYQ 14
qpage(14, 'GATE 2024 Set 1, Q51 · 2 marks', 'CS-2024-S1-Q51.png', '''GATE 2024 set 1, दो marks. G में n vertices, और chromatic number k. कौन से statements हमेशा सच हैं? Pause कीजिए।''', 3, maxh=680)
p = page('PYQ 14 · Solution', 3)
beat(p, '''A गलत: 5 का cycle, chi 3, लेकिन triangle नहीं। B सही: सबसे बड़ी colour class, कम से कम n by k. C सही: हर दो classes के बीच edge, तो k into k minus 1 by 2 edges. D गलत: K k में chi k है, लेकिन हर degree सिर्फ k minus 1. Answer: B और C.''',
     T(0, '(A) ✗   C₅: χ = 3, no triangle', size=32, color='red'),
     T(1, '(B) ✓   biggest colour class ≥ n/k is an independent set', size=32, color='green'),
     T(2, '(C) ✓   an edge between every two classes  ⇒  ≥ k(k − 1)/2', size=32, color='green'),
     T(3, '(D) ✗   Kₖ:  χ = k,  but every degree is k − 1', size=32, color='red'),
     *Ans(5, 'Answer: (B), (C)'),
     Stamp(1500, 120, 'MSQ', rot=-6))

# ---------------------------------------------------------------- PYQ 15
qpage(15, 'GATE 2023, Q55 · 2 marks', 'CS-2023-Q55.png', '''GATE 2023, दो marks. Greedy colouring: हर vertex को सबसे छोटा colour जो उसके किसी neighbour का नहीं है। कौन से statements सही हैं? Pause कीजिए।''', 3, maxh=720, x=180)
p = page('PYQ 15 · Solution', 3)
beat(p, '''A सही, greedy हमेशा proper. B सही, Delta plus 1 से ज़्यादा नहीं. C गलत: K n में Delta बराबर n minus 1, लेकिन n colours लगते हैं। D गलत: order खराब हो तो greedy, chi से ज़्यादा colours ले सकता है। Answer: A और B.''',
     T(0, '(A) ✓   no neighbour ever shares a colour  →  proper', size=32, color='green'),
     T(1, '(B) ✓   at most Δ neighbours block colours  →  ≤ Δ + 1', size=32, color='green'),
     T(2, '(C) ✗   Kₙ:  Δ = n − 1,  but n colours are needed', size=32, color='red'),
     T(3, '(D) ✗   a bad vertex order can use more than χ(G)', size=32, color='red'),
     *Ans(5, 'Answer: (A), (B)'),
     Stamp(1500, 120, 'MSQ', rot=-6))

p = page('Edge Colouring', 3)
beat(p, '''Edge colouring: अब edges को colour करो, ऐसे कि एक vertex पर मिलने वाली कोई दो edges same colour न हों। सबसे ज़्यादा degree वाले vertex की सारी edges अलग colours माँगती हैं, तो कम से कम Delta colours.''',
     T(0, 'Edge colouring:  edges that meet at a vertex get different colours', size=33, font='bold', color='black'),
     T(1, 'the busiest vertex needs Δ different colours   ⇒   at least Δ', size=32, color='blue'))
beat(p, '''Vizing का theorem: हमेशा Delta या Delta plus 1 colours काफी हैं। और bipartite graph में exactly Delta. तो answer निकालने का तरीका: Delta लिखो, और Delta colours की एक actual colouring बनाकर दिखाओ।''',
     T(3, 'Vizing:  Δ or Δ + 1 colours always enough', size=32, color='blue'),
     T(4, 'bipartite graphs:  exactly Δ', size=32, color='green'),
     T(6, 'Method:  write Δ, then show a colouring with Δ colours', size=32, font='bold', color='red'),
     Stamp(1500, 120, 'EDGES', rot=-6))

# ---------------------------------------------------------------- PYQ 16
p, n = qinline(16, 'GATE 2020, Q62 · 2 marks', 'CS-2020-Q62.png', '''GATE 2020, दो marks. K 3 4 में एक नया vertex s जोड़ो, जो सारे 7 vertices से जुड़ा है। Edge colouring के लिए minimum colours? Pause कीजिए।''', 3, maxh=190)
beat(p, '''s की degree 7 है, तो कम से कम 7 colours. बाकी degrees: 3 वाले side के vertices की 5, और 4 वाले side की 4.''',
     T(n, 'deg(s) = 3 + 4 = 7   ⇒   at least 7 colours', size=33, color='blue'))
beat(p, '''7 काफी हैं? K 3 4 bipartite है, उसे 4 colours में ऐसे colour कर सकते हैं कि 4 वाले side का हर vertex एक अलग colour miss करे। s से उन चार vertices की edges को वही missing colours दो, और 3 वाले side की edges को 5, 6, 7. Total 7. Answer 7.''',
     T(n + 1, 'K₃,₄ (bipartite): 4 colours, and the 4 vertices of size-4 side each MISS a different colour', size=29, color='blue'),
     T(n + 2, 's → those 4 vertices: their missing colours;    s → the 3 others: colours 5, 6, 7', size=29, color='green'),
     *Ans(n + 4, 'Answer: 7'),
     Stamp(1500, 120, '2 MARKS', rot=-6))
