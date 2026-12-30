# ===================================================================================== PART 5: ADJACENCY MATRIX
chapter(5, 'Part five: adjacency matrix. चार PYQs, और सबका idea एक ही: matrix की power, walks गिनती है।')

p = page('The Adjacency Matrix', 5)
AM = [['', '1', '2', '3', '4'], ['1', '0', '1', '1', '0'], ['2', '1', '0', '1', '0'], ['3', '1', '1', '0', '1'], ['4', '0', '0', '1', '0']]
G4 = {'1': (1280, 600), '2': (1480, 600), '3': (1380, 760), '4': (1600, 840)}
beat(p, '''Adjacency matrix A: अगर i और j के बीच edge है, तो A i j बराबर 1, नहीं तो 0. Simple undirected graph में A symmetric होता है, और diagonal पूरा zero, क्योंकि loops नहीं।''',
     Tab(1180, 214, [64] * 5, 54, AM, color='blue', size=28, hdr=False, fills={**{(0, c): 'sky' for c in range(5)}, **{(r, 0): 'sky' for r in range(5)}}),
     *gdraw(G4, [('1', '2'), ('1', '3'), ('2', '3'), ('3', '4')]),
     T(0, 'A[i][j] = 1  if  i — j is an edge,  else 0', size=32, font='bold', color='black'),
     T(1, 'simple undirected:  symmetric,  diagonal all 0', size=31, color='blue'))
beat(p, '''Row का sum, उस vertex की degree. यहाँ 2, 2, 3, 1. और पूरी matrix का sum, 2 into edges, handshake lemma फिर से।''',
     T(3, 'row sum = degree:   2, 2, 3, 1', size=31, color='blue'),
     T(4, 'sum of ALL entries = 2|E| = 8', size=31, color='blue'))
beat(p, '''अब सबसे important fact: A to the power k का i j entry, बताता है i से j तक length k के कितने walks हैं। Walk में vertices repeat हो सकते हैं।''',
     Box(180, L(7) - 46, 900, 140, None, 'red', fill='pink'),
     T(7, '(Aᵏ)[i][j] = number of walks', x=210, size=36, font='bold', color='red'),
     T(8, 'of length k from i to j', x=210, size=32, color='black'),
     Stamp(860, 120, 'MATRIX', rot=-6))

p = page('Powers of A: Degrees, Triangles, Walks', 5)
beat(p, '''A square का diagonal: i से i तक length 2 के walks. यानी किसी neighbour पर जाओ और वापस आओ। हर neighbour के लिए एक walk, तो diagonal entry बराबर degree. और i, j अलग हों, तो A square i j, common neighbours की संख्या.''',
     T(0, '(A²)[i][i] = degree of i       (go to a neighbour and come back)', size=32, font='bold', color='black'),
     T(1, '(A²)[i][j] = number of common neighbours of i and j   (i ≠ j)', size=31, color='blue'))
beat(p, '''A cube का diagonal: length 3 के closed walks. Simple graph में ऐसा walk सिर्फ triangle पर घूमकर बनता है। हर triangle 6 बार गिना जाता है: 3 starting vertices, और 2 directions. तो triangles बराबर trace of A cube, by 6.''',
     T(3, '(A³)[i][i]:  closed 3-walks  =  going round a triangle', size=32, color='blue'),
     T(4, 'each triangle counted 3 (start) × 2 (direction) = 6 times', size=32, color='blue'),
     T(5, 'triangles  =  trace(A³) / 6', size=38, font='bold', color='red'))
beat(p, '''Trap: A to the k, exactly k steps के walks गिनता है, up to k नहीं। Bipartite graph में, एक ही side के दो vertices के बीच odd length का walk होता ही नहीं। Connected check के लिए सही चीज़: I plus A, to the power n minus 1, में कोई zero नहीं।''',
     T(7, 'Trap:  Aᵏ counts walks of EXACTLY k steps, not "up to k"', size=31, font='bold', color='red'),
     T(8, '(bipartite: no odd walk between two vertices on the same side)', size=30, color='red'),
     T(9, 'connected  ⟺  (I + A)ⁿ⁻¹ has no zero entry', size=31, color='green'),
     Stamp(1500, 120, 'WALKS', rot=-6))

# ---------------------------------------------------------------- PYQ 21
qpage(21, 'GATE 2022, Q52 · 2 marks', 'CS-2022-Q52.png', '''GATE 2022, दो marks. Simple undirected graph की adjacency matrix A के लिए कौन सी properties सही हैं? Pause कीजिए।''', 5, maxh=700)
p = page('PYQ 21 · Solution', 5)
beat(p, '''A सही, A square का diagonal, degrees. B गलत: path 1, 2, 3 लो। n बराबर 3. A square plus I में, 1 से 2 वाली entry: length 2 का walk 1 से 2 तक नहीं, और I सिर्फ diagonal में 1 जोड़ता है। तो zero.''',
     T(0, '(A) ✓   diagonal of A² = degrees', size=32, color='green'),
     T(1, '(B) ✗   path 1 – 2 – 3,  n = 3:  (A² + I)[1][2] = 0   (no 2-step walk 1 → 2)', size=30, color='red'))
beat(p, '''C गलत: triangle और एक अकेला vertex, n बराबर 4. Matrix का sum 6, जो 2 into 3 से ज़्यादा नहीं, फिर भी cycle है। D गलत: दो अलग edges. हर row में एक 1, लेकिन graph disconnected. Answer सिर्फ A.''',
     T(2, '(C) ✗   triangle + 1 lonely vertex:  sum = 6 ≤ 2(4 − 1),  yet it has a cycle', size=30, color='red'),
     T(3, '(D) ✗   two separate edges:  a 1 in every row,  yet disconnected', size=30, color='red'),
     *Ans(5, 'Answer: (A) only'),
     Stamp(1500, 120, 'MSQ', rot=-6))

# ---------------------------------------------------------------- PYQ 22
qpage(22, 'GATE 2024 Set 2, Q17 · 1 mark', 'CS-2024-S2-Q17.png', '''GATE 2024 set 2. A, simple undirected graph की adjacency matrix है, और A अपना खुद का inverse है। कौन सा statement हमेशा सच है? Pause कीजिए।''', 5, maxh=680)
p = page('PYQ 22 · Solution', 5)
beat(p, '''A अपना inverse है, तो A square बराबर identity. A square का diagonal, degree, तो हर vertex की degree 1. हर vertex का exactly एक partner, यानी edges vertices को pairs में बाँट देती हैं। यही perfect matching है।''',
     T(0, 'A = A⁻¹   ⇒   A² = I', size=34, color='blue'),
     T(1, 'diagonal of A² = degree   ⇒   every degree = 1', size=33, color='blue'),
     T(2, 'every vertex has exactly one partner   ⇒   a perfect matching   (B) ✓', size=32, font='bold', color='green'))
beat(p, '''Cycle में degree 2, complete graph में भी 1 नहीं, तो A और C गलत। और ऐसा graph exist करता है, जैसे एक single edge, तो D भी गलत। Answer B.''',
     T(4, '(A), (C) ✗   degrees would not be 1        (D) ✗   one single edge works', size=31, color='red'),
     *Ans(6, 'Answer: (B)'),
     Stamp(1500, 120, '1 MARK', rot=-6))

# ---------------------------------------------------------------- PYQ 23
qpage(23, 'GATE 2022, Q37 · 2 marks', 'CS-2022-Q37.png', '''GATE 2022, दो marks. कम से कम तीन vertices वाला simple graph. 3-cycles की संख्या, किसके trace के बराबर है? A cube, या A cube by 2, by 3, या by 6? Pause कीजिए।''', 5, maxh=650)
p = page('PYQ 23 · Solution', 5)
T3 = {'a': (1450, 330), 'b': (1340, 520), 'c': (1560, 520)}
beat(p, '''Trace of A cube, सारे closed walks of length 3. हर triangle a, b, c: start a, b या c से, तीन तरीके, और घूमो clockwise या anticlockwise, दो तरीके। 6 walks per triangle. तो triangles बराबर trace of A cube by 6. Answer D.''',
     *gdraw(T3, [('a', 'b'), ('b', 'c'), ('a', 'c')], color='red'),
     T(0, 'trace(A³) = all closed walks of length 3', size=32, color='blue'),
     T(1, 'one triangle:  3 starts × 2 directions = 6 walks', size=32, color='blue'),
     T(2, 'a→b→c→a,  a→c→b→a,  b→..., c→...', size=30, color='grey'),
     *Ans(4, 'Answer (D):  trace(A³) / 6'),
     Stamp(860, 120, '2 MARKS', rot=-6))

# ---------------------------------------------------------------- PYQ 24
qpage(24, 'GATE 2021 Set 1, Q46 · 2 marks', 'CS-2021-S1-Q46.png', '''Last PYQ, GATE 2021 set 1, दो marks. G connected है, M उसकी adjacency matrix. नया graph G2: i, j जुड़े, अगर M i j या M square i j positive हो। G2 का diameter, G के diameter से कैसे related है? Pause कीजिए।''', 5, maxh=740, x=180)
p = page('PYQ 24 · Solution', 5)
beat(p, '''M square i j positive, मतलब length 2 का walk. तो G2 में i और j जुड़े हैं, अगर G में उनकी distance 1 या 2 हो। मतलब G2 का एक step, G के दो steps के बराबर।''',
     T(0, 'N[i][j] = 1   ⟺   distance in G is 1 or 2', size=33, color='blue'),
     T(1, 'one step in G₂  =  up to two steps in G', size=33, color='blue'))
beat(p, '''तो G2 में distance, G की distance का आधा, ऊपर round करके: d को 2 से divide, ceiling. Diameter भी वैसे ही: ceiling of diameter by 2. यह option A की condition पूरी करता है। Answer A.''',
     T(3, 'd₂(u, v) = ⌈ d(u, v) / 2 ⌉     ⇒     diam(G₂) = ⌈ diam(G) / 2 ⌉', size=33, font='bold', color='green'),
     *Ans(5, 'Answer (A):  diam(G₂) ≤ ⌈diam(G)/2⌉'),
     Stamp(1500, 120, '2 MARKS', rot=-6))
