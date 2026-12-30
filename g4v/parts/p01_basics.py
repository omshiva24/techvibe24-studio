# ===================================================================================== PART 1: BASICS & DEGREES
chapter(1, 'Part one: graph basics और degrees. पाँच PYQs, और लगभग सब एक ही formula से।')

p = page('Graph Basics', 1)
K4 = {'1': (1300, 290), '2': (1500, 290), '3': (1300, 470), '4': (1500, 470)}
K23 = {'a': (1350, 650), 'b': (1550, 650), 'x': (1250, 810), 'y': (1450, 810), 'z': (1650, 810)}
beat(p, '''Graph G में vertices होते हैं, और edges, जो दो vertices को जोड़ती हैं। Simple graph में कोई loop नहीं, और एक pair के बीच दो edges नहीं। Vertex की degree, यानी उस पर कितनी edges हैं।''',
     T(0, 'Graph G = (V, E):  vertices + edges', size=34, font='bold', color='black'),
     T(1, 'Simple graph:  no loops,  no double edges', size=31, color='blue'),
     T(2, 'degree of v = number of edges at v', size=31, color='blue'))
beat(p, '''Complete graph K n: हर pair जुड़ा हुआ। Edges: n into n minus 1 by 2, और हर vertex की degree n minus 1. जैसे K 4 में छह edges.''',
     *gdraw(K4, [('1', '2'), ('1', '3'), ('1', '4'), ('2', '3'), ('2', '4'), ('3', '4')]),
     T(6, 'K₄: 6 edges', x=1330, size=29, color='grey'),
     T(4, 'Complete graph Kₙ:  every pair joined', size=33, font='bold', color='black'),
     T(5, 'edges = n(n − 1)/2,   every degree = n − 1', size=31, color='blue'))
beat(p, '''Bipartite graph: vertices दो groups में, और edges सिर्फ एक group से दूसरे group में जाती हैं। Group के अंदर कोई edge नहीं। Complete bipartite K m n में, cross वाली सारी m into n edges होती हैं।''',
     *gdraw(K23, [(u, v) for u in 'ab' for v in 'xyz'], color='green'),
     T(12, 'K₂,₃: 2·3 = 6 edges', x=1300, size=29, color='grey'),
     T(7, 'Bipartite:  two groups,  edges only ACROSS', size=33, font='bold', color='black'),
     T(8, 'Complete bipartite Kₘ,ₙ:  all m·n cross edges', size=31, color='green'),
     Stamp(1500, 120, 'BASICS', rot=-6))

p = page('The Handshake Lemma', 1)
beat(p, '''Graph theory का सबसे useful formula: handshake lemma. हर edge के दो सिरे हैं, तो हर edge total degree में 2 जोड़ती है। इसलिए सारी degrees का sum, बराबर 2 into edges. K 4 में: 4 into 3, बारह, यानी 2 into 6.''',
     Box(180, L(1) - 46, 1540, 140, None, 'red', fill='pink'),
     T(1, 'Σ deg(v)  =  2 · |E|', x=210, size=42, font='bold', color='red'),
     T(2, 'each edge has 2 ends        e.g. K₄:  4 · 3 = 12 = 2 · 6', x=210, size=31, color='black'))
beat(p, '''इसका मतलब, degrees का sum हमेशा even होता है। तो odd degree वाले vertices हमेशा even number में होते हैं।''',
     T(4, 'the sum is always EVEN   ⇒   the number of odd-degree vertices is EVEN', size=32, font='bold', color='blue'))
beat(p, '''Bound वाली trick: अगर हर vertex की degree कम से कम delta है, तो delta into n, 2E से छोटा या बराबर। यानी n, 2E by delta से ज़्यादा नहीं हो सकता।''',
     T(6, 'every degree ≥ δ   ⇒   δ · n ≤ 2|E|   ⇒   n ≤ 2|E| / δ', size=33, color='blue'),
     T(7, 'every degree ≤ Δ   ⇒   2|E| ≤ Δ · n', size=33, color='blue'))
beat(p, '''और एक fact जो Part 2 में detail से आएगा: n vertices वाले tree में हमेशा n minus 1 edges होती हैं।''',
     T(9, 'Coming up:  a tree with n vertices has n − 1 edges', size=32, color='green'),
     Stamp(1500, 120, 'HANDSHAKE', rot=-6))

# ---------------------------------------------------------------- PYQ 1
p, n = qinline(1, 'GATE 2017 Set 1, Q30 · 1 mark', 'CS-2017-S1-Q30.png', '''पहला PYQ, GATE 2017 set 1. T एक tree है, 10 vertices के साथ। सारी degrees का sum? Pause कीजिए।''', 1, maxh=80)
beat(p, '''Tree में edges, n minus 1, यानी 9. Handshake: degrees का sum, 2 into 9, अठारह।''',
     T(n, 'tree:  10 − 1 = 9 edges', size=34, color='blue'),
     T(n + 1, 'Σ deg = 2 · 9 = 18', size=38, font='bold', color='blue'),
     *Ans(n + 3, 'Answer: 18'),
     Stamp(1500, 120, 'NAT', rot=-6))

# ---------------------------------------------------------------- PYQ 2
p, n = qinline(2, 'GATE 2017 Set 2, Q33 · 1 mark', 'CS-2017-S2-Q33.png', '''GATE 2017 set 2. Graph में n vertices और 25 edges, और हर vertex की degree कम से कम 3. n की maximum value? Pause कीजिए।''', 1, maxh=130)
beat(p, '''Degrees का sum, 2 into 25, पचास। हर degree कम से कम 3, तो 3n, पचास से कम या बराबर। n, 16 point 6 7 से ज़्यादा नहीं, तो n ज़्यादा से ज़्यादा 16.''',
     T(n, 'Σ deg = 2 · 25 = 50,   each ≥ 3   ⇒   3n ≤ 50   ⇒   n ≤ 16.67', size=33, color='blue'))
beat(p, '''क्या 16 possible है? 14 vertices को degree 3, और 2 को degree 4: 42 plus 8, पचास। हाँ। Answer 16.''',
     T(n + 1, 'n = 16 works:  14 vertices of degree 3 + 2 of degree 4  →  42 + 8 = 50  ✓', size=32, color='green'),
     *Ans(n + 3, 'Answer: 16'),
     Stamp(1500, 120, 'NAT', rot=-6))

# ---------------------------------------------------------------- PYQ 3
qpage(3, 'GATE 2016 Set 2, Q38 · 2 marks', 'CS-2016-S2-Q38.png', '''GATE 2016 set 2, दो marks. Lab में 23 compounds. उनमें से 9 का set S, और S का हर compound exactly 3 compounds से react करता है। कौन सा statement हमेशा सच है? Pause कीजिए।''', 1, maxh=640)
p = page('PYQ 3 · Solution', 1)
beat(p, '''इसे graph बनाओ: compound एक vertex, और react करना एक edge, जो दोनों तरफ होता है। S के 9 vertices, हर एक degree 3: total 27, जो odd है।''',
     T(0, 'compound = vertex,   "reacts with" = edge', size=33, color='blue'),
     T(1, 'S:  9 vertices of degree 3   →   9 · 3 = 27   (odd)', size=33, color='blue'))
beat(p, '''पूरे graph का degree sum even होना चाहिए। तो बाकी 14 compounds का sum भी odd होगा। Odd sum, तभी जब कम से कम एक degree odd हो। तो II हमेशा सच। I और III ज़रूरी नहीं। Answer B.''',
     T(3, 'total must be even   ⇒   the other 14 must add up to an ODD number', size=32, color='blue'),
     T(4, '⇒   at least one of them has odd degree:   II always true', size=32, color='green'),
     T(5, 'I and III depend on the graph   →   not always', size=32, color='red'),
     *Ans(7, 'Answer (B): only II'),
     Stamp(1500, 120, '2 MARKS', rot=-6))

p = page('Connected Graphs and Components', 1)
beat(p, '''Connected graph: हर दो vertices के बीच कोई path हो। अगर नहीं, तो graph टुकड़ों में बँटा है, और हर टुकड़ा एक connected component है। n vertices को connected रखने के लिए कम से कम n minus 1 edges चाहिए।''',
     T(0, 'Connected:  a path between every two vertices', size=33, font='bold', color='black'),
     T(1, 'Component:  one connected piece        connected needs ≥ n − 1 edges', size=31, color='blue'))
beat(p, '''अब उल्टा: disconnected graph में ज़्यादा से ज़्यादा कितनी edges? Trick: एक group जितना बड़ा हो सके उतना बड़ा बनाओ, और उसे पूरा complete बना दो। n minus 1 vertices का complete graph, और एक vertex अकेला: n minus 1 into n minus 2 by 2.''',
     Box(180, L(3) - 46, 1540, 140, None, 'red', fill='pink'),
     T(3, 'Most edges while DISCONNECTED:   Kₙ₋₁ + one lonely vertex', x=210, size=34, font='bold', color='red'),
     T(4, '=  (n − 1)(n − 2) / 2        (uneven groups give more edges)', x=210, size=31, color='black'))
beat(p, '''Generally, k components के साथ maximum edges: n minus k plus 1 choose 2. एक बड़ा complete group, और बाकी सब अकेले vertices.''',
     T(6, 'with k components:   C(n − k + 1, 2)   (one big complete piece, the rest single vertices)', size=30, color='blue'),
     Stamp(1500, 120, 'COMPONENTS', rot=-6))

# ---------------------------------------------------------------- PYQ 4
p, n = qinline(4, 'GATE 2022, Q30 · 1 mark', 'CS-2022-Q30.png', '''GATE 2022. 10 vertices का simple graph, जो disconnected है। Maximum कितनी edges हो सकती हैं? Pause कीजिए।''', 1, maxh=130)
beat(p, '''9 vertices का complete graph, और एक vertex अकेला। 9 into 8 by 2, छत्तीस। Answer 36.''',
     T(n, 'K₉ + 1 isolated vertex:   9 · 8 / 2 = 36', size=36, font='bold', color='blue'),
     *Ans(n + 2, 'Answer: 36'),
     Stamp(1500, 120, 'NAT', rot=-6))

# ---------------------------------------------------------------- PYQ 5
p, n = qinline(5, 'GATE 2018, Q53 · 2 marks', 'CS-2018-Q53.png', '''GATE 2018, दो marks. Graph के 100 factorial vertices, हर एक 1 से 100 की एक permutation. Edge तब, जब दो adjacent numbers swap करके एक से दूसरी permutation बने। y, एक vertex की degree, और z, components की संख्या। y plus 10 z? Pause कीजिए।''', 1, maxh=220)
beat(p, '''Degree: 100 positions में adjacent pairs हैं, position 1 2, 2 3, ऐसे 99 तक। हर swap एक अलग neighbour देता है, तो y बराबर 99.''',
     T(n, 'swap positions (1,2), (2,3), ..., (99,100)   →   99 different neighbours   →   y = 99', size=31, color='blue'))
beat(p, '''Components: adjacent swaps से कोई भी permutation sorted order में ला सकते हैं, यही तो bubble sort है। तो हर vertex, sorted permutation से जुड़ा है, पूरा graph connected, z बराबर 1. Answer: 99 plus 10, 109.''',
     T(n + 1, 'adjacent swaps can sort ANY permutation (bubble sort)   →   connected   →   z = 1', size=31, color='blue'),
     *Ans(n + 3, 'Answer: 99 + 10 · 1 = 109'),
     Stamp(1500, 120, '2 MARKS', rot=-6))
