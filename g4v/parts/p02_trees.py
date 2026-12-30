# ===================================================================================== PART 2: TREES & SPANNING TREES
chapter(2, 'Part two: trees और spanning trees. चार PYQs.')

p = page('Trees', 2)
TR = {'1': (1450, 300), '2': (1320, 440), '3': (1580, 440), '4': (1240, 580), '5': (1400, 580), '6': (1580, 580)}
beat(p, '''Tree: connected graph, जिसमें कोई cycle नहीं। n vertices वाले tree में हमेशा n minus 1 edges. और किसी भी दो vertices के बीच exactly एक path.''',
     *gdraw(TR, [('1', '2'), ('1', '3'), ('2', '4'), ('2', '5'), ('3', '6')], color='green'),
     T(0, 'Tree = connected + NO cycle', size=36, font='bold', color='black'),
     T(1, 'n vertices   ⇒   exactly n − 1 edges', size=33, color='blue'),
     T(2, 'exactly ONE path between any two vertices', size=33, color='blue'))
beat(p, '''Tree एकदम balance में होता है। कोई भी नई edge जोड़ो, तो exactly एक cycle बनता है। कोई भी edge हटाओ, तो tree दो टुकड़ों में टूट जाता है। और दो या ज़्यादा vertices हों, तो कम से कम दो leaves, यानी degree 1 वाले vertices.''',
     T(4, 'add any edge  →  exactly one cycle', size=31, color='blue'),
     T(5, 'remove any edge  →  it falls into 2 pieces', size=31, color='blue'),
     T(6, 'n ≥ 2  ⇒  at least 2 leaves (degree 1)', size=31, color='blue'),
     T(8, 'Σ deg = 2(n − 1)', size=34, font='bold', color='red'),
     Stamp(1500, 120, 'TREES', rot=-6))

p = page("Spanning Trees and Cayley's Formula", 2)
beat(p, '''Spanning tree: graph के सारे vertices को जोड़ने वाला एक tree, जो graph की edges से बना हो। इसमें n minus 1 edges होती हैं। हर connected graph का कम से कम एक spanning tree होता है।''',
     T(0, 'Spanning tree of G:  a tree on ALL the vertices, using edges of G', size=33, font='bold', color='black'),
     T(1, 'always n − 1 edges;   every connected graph has one', size=31, color='blue'))
beat(p, '''Complete graph K n के, labelled vertices के साथ, कितने spanning trees? Cayley का formula: n to the power n minus 2. K 3 के 3, K 4 के 16, K 5 के 125.''',
     Box(180, L(3) - 46, 1540, 140, None, 'red', fill='pink'),
     T(3, "Cayley:   Kₙ has  nⁿ⁻²  spanning trees", x=210, size=40, font='bold', color='red'),
     T(4, 'K₃: 3      K₄: 16      K₅: 125', x=210, size=32, color='black'))
beat(p, '''एक useful swap property: अगर दो edges e और f, एक ही cycle पर हैं, तो ऐसा spanning tree है जिसमें e है पर f नहीं। और e को निकालकर f डालो, तो फिर से spanning tree बनता है, क्योंकि cycle connection बनाए रखता है।''',
     T(6, 'Swap:  e, f on a common cycle   →   a spanning tree with e, without f exists,', size=31, color='blue'),
     T(7, 'and  T − e + f  is again a spanning tree', size=31, color='blue'))
beat(p, '''और n कम से कम 4 हो, तो K n में दो ऐसे spanning trees हैं जिनमें एक भी common edge नहीं।''',
     T(9, 'n ≥ 4:  Kₙ has two spanning trees with NO common edge', size=33, font='bold', color='green'),
     Stamp(1500, 120, 'CAYLEY', rot=-6))

# ---------------------------------------------------------------- PYQ 6
p, n = qinline(6, 'GATE 2024 Set 1, Q34 · 1 mark', 'CS-2024-S1-Q34.png', '''GATE 2024 set 1. Complete graph के 4 vertices, A, B, C, D. Spanning trees कितने? Pause कीजिए।''', 2, maxh=100)
beat(p, '''Cayley: 4 to the power 2, सोलह। Check भी कर लो: 4 star shaped trees, हर vertex center बने, और 12 path shaped trees, 4 factorial by 2. 4 plus 12, सोलह।''',
     T(n, 'Cayley:  4⁴⁻² = 16', size=38, font='bold', color='blue'),
     T(n + 1, 'check:  4 stars (one per centre)  +  12 paths (4!/2)  =  16', size=32, color='green'),
     *Ans(n + 3, 'Answer: 16'),
     Stamp(1500, 120, 'NAT', rot=-6))

# ---------------------------------------------------------------- PYQ 7
qpage(7, 'GATE 2026 Set 2, Q36 · 2 marks', 'CS-2026-S2-Q36.png', '''GATE 2026 set 2, दो marks. K n, n चार से बड़ा। हर spanning tree को edges का set मानो। दो sets का Jaccard coefficient: intersection का size, by union का size. दो spanning trees के बीच सबसे कम possible value? Pause कीजिए।''', 2, maxh=740, x=180)
p = page('PYQ 7 · Solution', 2)
C5 = {str(i + 1): (1450 + 190 * math.sin(2 * math.pi * i / 5), 560 - 190 * math.cos(2 * math.pi * i / 5)) for i in range(5)}
T1 = [('1', '2'), ('2', '3'), ('3', '4'), ('4', '5')]; T2 = [('1', '3'), ('1', '4'), ('2', '4'), ('1', '5')]
beat(p, '''Jaccard zero होगा, अगर दो trees में एक भी common edge न हो। तो सवाल: क्या K n में दो edge-disjoint spanning trees हैं? हाँ। पहला tree: path, 1 से 2 से 3, ऐसे n तक।''',
     *gdraw(C5, T1, color='blue', width=5),
     T(0, 'Jaccard = 0   ⟺   the two trees share NO edge', size=33, font='bold', color='black'),
     T(2, 'Tree 1 (blue):  path 1 – 2 – 3 – ... – n', size=31, color='blue'))
beat(p, '''दूसरा tree: 1 से 3, 1 से 4, 2 से 4, और बाकी हर vertex को 1 से जोड़ो। इसमें कोई भी consecutive pair नहीं, तो path से कोई common edge नहीं। दोनों में n minus 1 edges, दोनों connected. तो Jaccard zero. Answer C.''',
     *gdraw(C5, T2, color='red', width=3),
     T(3, 'Tree 2 (red):  1–3,  1–4,  2–4,  and  1–j  for every j ≥ 5', size=31, color='red'),
     T(4, 'no consecutive pair  →  no common edge with the path', size=31, color='red'),
     T(5, '(drawn here for n = 5)', size=28, color='grey'),
     *Ans(7, 'Answer (C): 0'),
     Stamp(860, 120, '2 MARKS', rot=-6))

# ---------------------------------------------------------------- PYQ 8
qpage(8, 'GATE 2024 Set 2, Q51 · 2 marks', 'CS-2024-S2-Q51.png', '''GATE 2024 set 2, दो marks. Connected graph, हर edge का positive integer weight. हर spanning tree का weight even है। हर ऐसे graph के लिए कौन सा statement सच है? Pause कीजिए।''', 2, maxh=660)
p = page('PYQ 8 · Solution', 2)
beat(p, '''Swap property लगाओ। किसी cycle पर दो edges e और f लो। एक spanning tree जिसमें e है, f नहीं। e और f swap करो, फिर से spanning tree. दोनों का weight even, तो e और f का difference even, यानी दोनों की parity same.''',
     T(0, 'e, f on one cycle:   T has e (not f),   T − e + f is also a spanning tree', size=31, color='blue'),
     T(1, 'both weights even   ⇒   w(e) − w(f) even   ⇒   same parity', size=31, color='blue'),
     T(2, '⇒  in every cycle, all edges are even OR all are odd     (D) ✓', size=32, font='bold', color='green'))
beat(p, '''A और C गलत: triangle लो, सारी edges odd. हर spanning tree की 2 edges, odd plus odd, even. B गलत: एक tree लो, जिसकी edges 1, 1 और 2 हों। Spanning tree सिर्फ वही, weight 4, even. लेकिन edges mixed. Answer सिर्फ D.''',
     T(4, '(A), (C) ✗   triangle with all weights odd:  every spanning tree = odd + odd = even', size=30, color='red'),
     T(5, '(B) ✗   a tree with weights 1, 1, 2:  its only spanning tree weighs 4,  edges are mixed', size=30, color='red'),
     *Ans(7, 'Answer: (D) only'),
     Stamp(1500, 120, 'SWAP', rot=-6))

# ---------------------------------------------------------------- PYQ 9
qpage(9, 'GATE 2022, Q58 · 2 marks', 'CS-2022-Q58.png', '''GATE 2022, दो marks. Directed graph, vertices 1 से 5. Edge i से j तक, जब j, i से छोटा या बराबर हो। Vertex 5 पर rooted directed spanning trees कितने? Root से हर vertex तक directed path होना चाहिए। Pause कीजिए।''', 2, maxh=620)
p = page('PYQ 9 · Solution', 2)
beat(p, '''Self loops ignore करो। Edges हमेशा बड़े vertex से छोटे की तरफ जाती हैं। Rooted tree में, root को छोड़कर हर vertex का exactly एक parent होता है, यानी एक incoming edge, और parent उससे बड़ा होना चाहिए।''',
     T(0, 'edges go from a BIGGER vertex to a SMALLER one   (ignore self-loops)', size=31, color='blue'),
     T(1, 'rooted tree:  every vertex except the root picks ONE parent, which must be bigger', size=31, color='blue'))
beat(p, '''4 का parent सिर्फ 5. 3 का, 4 या 5. 2 का, 3, 4 या 5. 1 का, चार choices. बड़े parent चुनने से कभी cycle नहीं बनता, और हर रास्ता 5 तक जाता है। Total: 1 into 2 into 3 into 4, चौबीस।''',
     T(3, 'parent of 4: {5}  (1)      of 3: {4, 5}  (2)      of 2: {3, 4, 5}  (3)      of 1: four  (4)', size=29, color='blue'),
     T(4, 'parents are always bigger  →  no cycle, every chain ends at 5', size=31, color='green'),
     *Ans(6, 'Answer: 1 × 2 × 3 × 4 = 24'),
     Stamp(1500, 120, '2 MARKS', rot=-6))
