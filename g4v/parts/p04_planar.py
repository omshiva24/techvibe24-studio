# ===================================================================================== PART 4: PLANAR, HAMILTONIAN & COVERS
chapter(4, 'Part four: planar graphs, Hamiltonian cycles, vertex covers, और famous Petersen graph. चार PYQs.')

p = page("Planar Graphs and Euler's Formula", 4)
beat(p, '''Planar graph: ऐसा graph जिसे paper पर बिना किसी edge crossing के draw कर सकें। ऐसी drawing paper को regions में बाँटती है, जिन्हें faces कहते हैं। बाहर वाला बड़ा region भी एक face गिना जाता है।''',
     T(0, 'Planar:  can be drawn with NO crossing edges', size=34, font='bold', color='black'),
     T(1, 'Faces = the regions it cuts the paper into  (the outside counts too)', size=31, color='blue'))
beat(p, '''Connected planar graph के लिए Euler का formula: V minus E plus F बराबर 2. जैसे triangle: 3 vertices, 3 edges, 2 faces, अंदर और बाहर. 3 minus 3 plus 2, बराबर 2.''',
     Box(180, L(3) - 46, 1540, 140, None, 'red', fill='pink'),
     T(3, "Euler:   V − E + F = 2      (connected planar graph)", x=210, size=40, font='bold', color='red'),
     T(4, 'triangle:  3 − 3 + 2 = 2   (inside face + outside face)', x=210, size=31, color='black'))
beat(p, '''इससे bounds निकलते हैं: V कम से कम 3 हो, तो E ज़्यादा से ज़्यादा 3V minus 6. Triangle न हो, तो 2V minus 4. इसीलिए K 5 और K 3 3 planar नहीं हैं।''',
     T(6, 'V ≥ 3:   E ≤ 3V − 6          no triangles:   E ≤ 2V − 4', size=32, color='blue'),
     T(7, 'K₅ (10 > 9)  and  K₃,₃ (9 > 8)  are NOT planar', size=32, color='red'),
     Stamp(1500, 120, 'EULER', rot=-6))

# ---------------------------------------------------------------- PYQ 17
p, n = qinline(17, 'GATE 2021 Set 1, Q26 · 1 mark', 'CS-2021-S1-Q26.png', '''GATE 2021 set 1. Connected planar graph में 8 vertices और 5 faces. Edges कितनी? Pause कीजिए।''', 4, maxh=150)
beat(p, '''Euler: 8 minus E plus 5, बराबर 2. तो E बराबर 8 plus 5 minus 2, ग्यारह।''',
     T(n, '8 − E + 5 = 2   ⇒   E = 8 + 5 − 2 = 11', size=38, font='bold', color='blue'),
     *Ans(n + 2, 'Answer: 11'),
     Stamp(1500, 120, 'NAT', rot=-6))

p = page('Euler Circuits and Hamiltonian Cycles', 4)
beat(p, '''दो नाम, जो अक्सर confuse होते हैं। Euler circuit: हर EDGE को exactly एक बार use करके वापस आना। यह तभी possible है जब graph connected हो और हर degree even हो। Euler path के लिए 0 या 2 odd degree vertices.''',
     T(0, 'Euler circuit:  every EDGE exactly once, back to the start', size=33, font='bold', color='black'),
     T(1, '⟺  connected and every degree even      (Euler path: 0 or 2 odd vertices)', size=31, color='blue'))
beat(p, '''Hamiltonian cycle: हर VERTEX को exactly एक बार visit करके वापस आना। इसका कोई आसान test नहीं है। Hamiltonian path में वापस नहीं आना होता।''',
     T(3, 'Hamiltonian cycle:  every VERTEX exactly once, back to the start', size=33, font='bold', color='black'),
     T(4, 'no easy test        (Hamiltonian path: no need to come back)', size=31, color='blue'))
beat(p, '''K n में, labelled vertices के साथ, कितनी Hamiltonian cycles? n vertices को circle में लगाओ: rotation same है, तो एक vertex fix, n minus 1 factorial. Clockwise और anticlockwise same cycle, तो 2 से divide: n minus 1 factorial by 2.''',
     T(6, 'Hamiltonian cycles in Kₙ (labelled):', size=33, color='blue'),
     T(7, 'fix one vertex: (n − 1)!     same cycle both directions: ÷ 2     →   (n − 1)! / 2', size=32, font='bold', color='green'),
     Stamp(1500, 120, 'EDGE vs VERTEX', rot=-6))

# ---------------------------------------------------------------- PYQ 18
p, n = qinline(18, 'GATE 2019, Q22 · 1 mark', 'CS-2019-Q22.png', '''GATE 2019. Complete graph, n vertices, n दो से बड़ा। अलग-अलग Hamiltonian cycles कितनी? Pause कीजिए।''', 4, maxh=190)
beat(p, '''Labelled vertices: n minus 1 factorial by 2, option D. लेकिन अगर vertices पर labels न हों, तो सारी Hamiltonian cycles एक जैसी दिखती हैं, यानी सिर्फ 1. इसलिए official key ने C और D, दोनों accept किए।''',
     T(n, 'labelled vertices:   (n − 1)! / 2    →   (D)', size=33, color='blue'),
     T(n + 1, 'unlabelled (only the shape counts):   1    →   (C)', size=33, color='blue'),
     *Ans(n + 3, 'Answer: official key accepts (C) and (D)'),
     Stamp(1500, 120, '1 MARK', rot=-6))

p = page('Vertex Cover, Independent Set, Clique', 4)
beat(p, '''Vertex cover: vertices का ऐसा set, जो हर edge को छूता हो, यानी हर edge का कम से कम एक सिरा set में. Independent set: ऐसे vertices जिनमें कोई दो आपस में जुड़े न हों। Clique: ऐसे vertices जिनमें हर दो जुड़े हों।''',
     T(0, 'Vertex cover:  touches every edge  (each edge has an end inside)', size=32, color='blue'),
     T(1, 'Independent set:  no two of them joined', size=32, color='blue'),
     T(2, 'Clique:  every two of them joined', size=32, color='blue'))
beat(p, '''Connection: vertex cover के बाहर बचे vertices, हमेशा independent set होते हैं। क्योंकि अगर दो बाहर वाले जुड़े होते, तो वो edge cover नहीं होती। इसलिए minimum cover plus maximum independent set, बराबर n.''',
     T(4, 'outside a vertex cover  =  an independent set', size=33, font='bold', color='black'),
     T(5, 'min vertex cover  +  max independent set  =  n', size=33, color='green'))
beat(p, '''एक key trick: अगर कोई vertex v cover में नहीं है, तो उसकी हर edge का दूसरा सिरा cover में होना चाहिए, यानी v के सारे neighbours cover में।''',
     Box(180, L(7) - 46, 1540, 76, None, 'red', fill='pink'),
     T(7, 'Key trick:  v NOT in the cover   ⇒   ALL neighbours of v are in the cover', x=210, size=32, font='bold', color='red'),
     Stamp(1500, 120, 'COVERS', rot=-6))

# ---------------------------------------------------------------- PYQ 19
qpage(19, 'GATE 2026 Set 1, Q47 · 2 marks', 'CS-2026-S1-Q47.png', '''GATE 2026 set 1, दो marks. Smallest vertex cover का size k है, और S, size k का कोई vertex cover. Vertex v पर कौन सी condition, हमेशा पक्का करती है कि v, S में है? Pause कीजिए।''', 4, maxh=700, x=180)
p = page('PYQ 19 · Solution', 4)
beat(p, '''A: v की degree कम से कम k plus 1. मान लो v, S में नहीं। Key trick से, v के सारे neighbours S में, यानी कम से कम k plus 1 vertices. लेकिन S में सिर्फ k हैं। Contradiction! तो v, S में होगा। A सही।''',
     T(0, '(A)  suppose v ∉ S   ⇒   all ≥ k + 1 neighbours of v are in S', size=32, color='blue'),
     T(1, 'but |S| = k   →   contradiction   ⇒   v ∈ S   ✓', size=32, color='green'))
beat(p, '''बाकी के counterexamples. C: triangle में k बराबर 2, हर vertex length 3 के cycle पर है, फिर भी एक vertex S से बाहर. B: लंबे path में, end वाले vertices भी लंबे paths पर हैं, पर cover में ज़रूरी नहीं। D: single edge में k बराबर 1, दोनों vertices size 1 के clique में, पर सिर्फ एक S में। Answer सिर्फ A.''',
     T(3, '(C) ✗   triangle: k = 2, every vertex is on a 3-cycle, one vertex stays out', size=30, color='red'),
     T(4, '(B) ✗   long path: an end vertex lies on long paths but need not be in S', size=30, color='red'),
     T(5, '(D) ✗   one edge: k = 1, both ends form a clique of size 1, only one is in S', size=30, color='red'),
     *Ans(7, 'Answer: (A) only'),
     Stamp(1500, 120, 'MSQ', rot=-6))

p = page('The Petersen Graph', 4)
PO = {f'o{i}': (1450 + 230 * math.sin(2 * math.pi * i / 5), 570 - 230 * math.cos(2 * math.pi * i / 5)) for i in range(5)}
PI = {f'i{i}': (1450 + 110 * math.sin(2 * math.pi * i / 5), 570 - 110 * math.cos(2 * math.pi * i / 5)) for i in range(5)}
PE = [(f'o{i}', f'o{(i + 1) % 5}') for i in range(5)] + [(f'o{i}', f'i{i}') for i in range(5)] + [(f'i{i}', f'i{(i + 2) % 5}') for i in range(5)]
beat(p, '''GATE का favourite graph: Petersen graph. 10 vertices, 15 edges, और हर vertex की degree 3. बाहर एक pentagon, अंदर एक star, और दोनों को जोड़ने वाली 5 spokes.''',
     *gdraw({**PO, **PI}, PE, color='blue', r=16, width=3, labels=False),
     T(0, '10 vertices,  15 edges,  every degree 3', size=33, font='bold', color='black'),
     T(1, 'outer pentagon + inner star + 5 spokes', size=31, color='blue'))
beat(p, '''Facts याद रखिए। कोई triangle नहीं, कोई 4-cycle नहीं, सबसे छोटा cycle 5 का। इसमें 5-cycle है, यानी odd cycle, तो chi कम से कम 3, और 3 काफी है। Chromatic number 3.''',
     T(3, 'no triangle, no 4-cycle:  shortest cycle = 5', size=31, color='blue'),
     T(4, 'has odd cycles  ⇒  χ ≥ 3;  3 colours work  ⇒  χ = 3', size=31, color='green'))
beat(p, '''Hamiltonian path है, लेकिन Hamiltonian cycle नहीं। Largest independent set 4. और यह planar नहीं है।''',
     T(6, 'Hamiltonian PATH: yes      Hamiltonian CYCLE: no', size=31, font='bold', color='red'),
     T(7, 'largest independent set = 4', size=31, color='blue'),
     T(8, 'not planar', size=31, color='blue'),
     Stamp(860, 120, 'PETERSEN', rot=-6))

# ---------------------------------------------------------------- PYQ 20
qpage(20, 'GATE 2022, Q50 · 2 marks', 'CS-2022-Q50a.png', '''GATE 2022, दो marks. Petersen graph के बारे में कौन से statements सही हैं? A: chromatic number 3. B: Hamiltonian path है।''', 4, maxh=700)
p = page('PYQ 20 · options (C) and (D)', 4)
img, n = QImg('CS-2022-Q50b.png', maxh=640)
beat(p, '''C: यह दूसरी drawing, Petersen graph के isomorphic है। D: largest independent set का size 3 है। Pause कीजिए।''', img, T(14, 'Pause the video and try it first!', x=1300, size=30, font='bold', color='red'))
p = page('PYQ 20 · Solution', 4)
beat(p, '''A सही, chi 3. B सही, Hamiltonian path है। C सही: दूसरी drawing में भी 10 vertices, हर degree 3, और सबसे छोटा cycle 5 का। ऐसा graph सिर्फ एक है, Petersen graph. D गलत: largest independent set 4 है, 3 नहीं। Answer: A, B, C.''',
     T(0, '(A) ✓   χ = 3', size=33, color='green'),
     T(1, '(B) ✓   it has a Hamiltonian path (but no Hamiltonian cycle)', size=33, color='green'),
     T(2, '(C) ✓   10 vertices, all degree 3, shortest cycle 5  →  only Petersen is like that', size=31, color='green'),
     T(3, '(D) ✗   the largest independent set has 4 vertices, not 3', size=33, color='red'),
     *Ans(5, 'Answer: (A), (B), (C)'),
     Stamp(1500, 120, 'MSQ', rot=-6))
