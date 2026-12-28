# ===================================================================================== PART 2: RELATIONS
chapter(2, 'Part two: relations. GATE का favourite topic, यहाँ से पाँच PYQs आए हैं।')

p = page('What Is a Relation?', 2)
beat(p, '''Set A पर relation, बस A cross A का एक subset है, यानी ordered pairs का collection. अगर pair a, b relation में है, तो लिखते हैं a R b. जैसे one, two, three पर less than relation: one two, one three, और two three.''',
     T(0, 'Relation R on A  =  any subset of  A × A', size=38, font='bold', color='black'),
     T(1, '(a, b) ∈ R   is written   a R b', size=34, color='blue'),
     T(2, 'e.g.  "<" on {1, 2, 3}:   R = { (1, 2), (1, 3), (2, 3) }', size=34, color='blue'))
beat(p, '''n elements के set पर कितने relations हो सकते हैं? A cross A में n square pairs हैं, और हर pair relation में हो या न हो, दो choices. तो total relations: 2 to the power n square.''',
     T(4, '|A| = n   ⇒   |A × A| = n²  pairs', size=34, color='blue'),
     T(5, 'each pair: in R or not   ⇒   2^(n²)  relations', size=38, font='bold', color='red'))
beat(p, '''Relation को arrows की तरह देखना सबसे आसान है: हर pair a, b, a से b तक एक arrow. Properties समझने के लिए यही picture use करेंगे।''',
     T(7, 'Picture R as arrows:   a → b   when  a R b', size=34, font='bold', color='green'),
     Node((1250, 740), '1', 'blue'), Node((1450, 600), '2', 'blue'), Node((1650, 740), '3', 'blue'),
     Arr(1276, 722, 1424, 618, 'blue'), Arr(1476, 618, 1624, 722, 'blue'), Arr(1282, 740, 1618, 740, 'blue'),
     T(10, '"<" on {1, 2, 3} as arrows →', x=760, size=30, color='grey'),
     Stamp(1500, 120, 'BASICS', rot=-6))

p = page('The Four Properties', 2)
CW = [330, 560, 620]
beat(p, '''अब चार properties, जो लगभग हर question में आती हैं। Reflexive: हर element अपने आप से related हो, a R a, हर a के लिए। Picture में, हर node पर एक loop.''',
     Tab(180, 208, CW, 62, [['Property', 'Rule', 'In the arrow picture'], ['Reflexive', 'a R a  for EVERY a', 'a loop on every node']],
         color='blue', size=31, fills={(0, c): 'sky' for c in range(3)}))
beat(p, '''Symmetric: अगर a R b है, तो b R a भी होना चाहिए, यानी हर arrow का उल्टा arrow भी हो। Antisymmetric: अगर a R b और b R a दोनों हैं, तो a और b equal होने चाहिए। मतलब दो अलग elements के बीच दोनों तरफ arrows नहीं हो सकते।''',
     Tab(180, 208 + 62 * 2, CW, 62, [['Symmetric', 'a R b  ⇒  b R a', 'every arrow has its reverse'], ['Antisymmetric', 'a R b and b R a  ⇒  a = b', 'no two-way arrows (a ≠ b)']],
         color='blue', size=31, hdr=False))
beat(p, '''Transitive: अगर a R b और b R c, तो a R c भी. यानी दो steps में पहुँच सकते हो, तो एक direct arrow भी होना चाहिए।''',
     Tab(180, 208 + 62 * 4, CW, 62, [['Transitive', 'a R b and b R c  ⇒  a R c', 'every 2-step path has a shortcut']], color='blue', size=31, hdr=False))
beat(p, '''एक बड़ा trap: symmetric और antisymmetric, opposite नहीं हैं। Equality relation दोनों है। और empty relation symmetric भी है, antisymmetric भी, transitive भी, क्योंकि कोई pair ही नहीं जो rule तोड़े। लेकिन non-empty set पर वह reflexive नहीं है।''',
     Box(180, L(8) - 46, 1540, 140, None, 'red', fill='pink'),
     T(8, 'Trap: symmetric and antisymmetric are NOT opposites  ("=" is both)', x=210, size=33, font='bold', color='red'),
     T(9, 'Empty relation ∅: symmetric ✓  antisymmetric ✓  transitive ✓ (nothing breaks them),  NOT reflexive', x=210, size=29, color='red'),
     Stamp(1500, 120, 'MEMORISE', rot=-6))

p = page('Counting Relations', 2)
G = [['', '', '', ''] for _ in range(4)]
beat(p, '''Counting वाले questions के लिए एक grid सोचिए: n by n. Diagonal पर n cells हैं, यानी a a वाले pairs, और बाकी n square minus n cells. Reflexive relation में पूरा diagonal भरा होना चाहिए, बाकी cells free हैं। तो reflexive relations: 2 to the power n square minus n.''',
     Tab(180, 214, [66] * 4, 66, G, color='black', size=26, hdr=False, fills={(i, i): 'green' for i in range(4)}),
     T(0, 'n × n grid:  n diagonal cells (a, a),   n² − n off-diagonal cells', x=520, size=31, font='bold', color='black'),
     T(1, 'Reflexive: diagonal ALL in, the rest free', x=520, size=31, color='blue'),
     T(2, '→  2^(n² − n)', x=520, size=36, font='bold', color='blue'))
beat(p, '''Symmetric में diagonal free है, और off-diagonal cells जोड़ियों में आते हैं: a b और b a, दोनों साथ में हों, या दोनों नहीं। ऐसी n into n minus one by 2 जोड़ियाँ हैं। तो symmetric relations: 2 to the power n, गुणा 2 to the power n into n minus one by 2.''',
     T(3, 'Symmetric: diagonal free (2ⁿ) × each pair {(a,b), (b,a)}: both or none', x=520, size=29, color='blue'),
     T(4, '→  2ⁿ · 2^(n(n−1)/2)  =  2^(n(n+1)/2)', x=520, size=34, font='bold', color='blue'))
beat(p, '''Antisymmetric में हर जोड़ी के तीन options हैं: सिर्फ a b, सिर्फ b a, या कोई नहीं. दोनों नहीं हो सकते। Diagonal free है। तो antisymmetric relations: 2 to the power n, गुणा 3 to the power n into n minus one by 2.''',
     T(6, 'Antisymmetric: diagonal free (2ⁿ) × each pair: only (a, b), only (b, a), or neither  →  3 ways', size=29, color='blue'),
     T(7, '→  2ⁿ · 3^(n(n−1)/2)', size=36, font='bold', color='blue'))
beat(p, '''Formula रटने की ज़रूरत नहीं। हर बार grid बनाइए, देखिए कौन से cells fixed हैं और कौन से free, और 3-choices वाली trick की तरह multiply कर दीजिए।''',
     Box(180, L(9) - 46, 1540, 76, None, 'green', fill='green'),
     T(9, 'Do not memorise: draw the grid, mark fixed vs free cells, multiply the choices.', x=210, size=32, font='bold', color='black'),
     Stamp(1500, 120, 'COUNTING', rot=-6))

p = page('Equivalence Relations', 2)
beat(p, '''जो relation reflexive, symmetric और transitive तीनों हो, वह equivalence relation है। जैसे same remainder when divided by 3, या same birthday month. यह elements को groups में बाँट देता है।''',
     T(0, 'Equivalence relation  =  Reflexive + Symmetric + Transitive', size=38, font='bold', color='black'),
     T(1, 'e.g.   a ~ b   if   a mod 3 = b mod 3          ("same remainder")', size=33, color='blue'))
beat(p, '''हर group को equivalence class कहते हैं। एक class के सारे elements आपस में related होते हैं। ये classes कभी overlap नहीं करतीं, और मिलकर पूरा set cover करती हैं। ऐसे बँटवारे को partition कहते हैं।''',
     Ell(180, L(3) - 10, 440, 92, '[0] = {0, 3, 6, 9, ...}', 'blue', size=30, fill='sky'),
     Ell(690, L(3) - 10, 440, 92, '[1] = {1, 4, 7, 10, ...}', 'green', size=30, fill='green'),
     Ell(1200, L(3) - 10, 440, 92, '[2] = {2, 5, 8, 11, ...}', 'red', size=30, fill='pink'),
     T(6, 'classes never overlap and together cover the whole set  →  a PARTITION', size=33, color='green'))
beat(p, '''उल्टा भी सच है: हर partition से एक equivalence relation बनता है, same block में हो तो related. इसलिए n elements पर equivalence relations की गिनती, partitions की गिनती के बराबर है। इसे Bell number कहते हैं: तीन elements पर पाँच, और चार पर पंद्रह।''',
     T(8, 'Equivalence relations on a set   ⟷   partitions of the set', size=34, font='bold', color='black'),
     T(9, 'how many?  Bell numbers:   B₁ = 1,   B₂ = 2,   B₃ = 5,   B₄ = 15', size=33, color='blue'))
beat(p, '''और ध्यान रहे: reflexive और symmetric से transitive अपने आप नहीं मिलता। हर property अलग से check कीजिए।''',
     T(11, 'Reflexive + symmetric does NOT give transitive: check each one separately.', size=32, font='bold', color='red'),
     Stamp(1500, 120, 'R + S + T', rot=-6))

# ---------------------------------------------------------------- PYQ 4
qpage(4, 'GATE 2026 Set 2, Q26 · 1 mark', 'CS-2026-S2-Q26.png', '''GATE 2026 set 2. One से ten तक के set पर relation R: x और y related हैं, अगर x into y किसी integer का square हो। कौन सी properties हैं: reflexive, symmetric, transitive, या antisymmetric? Pause कीजिए।''', 2)
p = page('PYQ 4 · Solution', 2)
beat(p, '''Reflexive: x into x, यानी x square, हमेशा square है। Reflexive है। Symmetric: x into y और y into x एक ही number हैं। Symmetric भी है।''',
     T(0, 'Reflexive:   x · x = x²  is always a square   ✓', size=34, color='green'),
     T(1, 'Symmetric:   x · y = y · x   ✓', size=34, color='green'))
beat(p, '''Transitive: मान लो x y बराबर a square, और y z बराबर b square. दोनों को multiply करो: x z into y square, बराबर a b का square. तो x z बराबर, a b by y, का square. x z एक integer है जो एक fraction का square है, और ऐसा integer हमेशा perfect square होता है। Transitive भी है।''',
     T(3, 'Transitive:   xy = a²,   yz = b²   ⇒   xz · y² = (ab)²   ⇒   xz = (ab / y)²', size=32, color='blue'),
     T(4, 'an integer that is the square of a fraction is a perfect square   ⇒   ✓', size=32, color='green'))
beat(p, '''Antisymmetric? Two और eight लीजिए: two into eight, सोलह, square है। तो two R eight और eight R two दोनों हैं, लेकिन two और eight अलग हैं। Antisymmetric नहीं। Answer: A, B और C.''',
     T(6, 'Antisymmetric?   2 · 8 = 16 = 4²   ⇒   2 R 8 and 8 R 2,  but 2 ≠ 8    ✗', size=32, color='red'),
     *Ans(8, 'Answer: (A), (B), (C)'),
     Stamp(1500, 120, 'MSQ', rot=-6))

# ---------------------------------------------------------------- PYQ 5
qpage(5, 'GATE 2021 Set 1, Q53 · 2 marks', 'CS-2021-S1-Q53.png', '''GATE 2021 set 1, दो marks. Relation को circular कहते हैं, अगर a R b और b R c से, c R a मिलता हो। कौन सा option सही है? Reflexive और symmetric से equivalence? Circular और symmetric से? Reflexive और circular से? या transitive और circular से? Pause कीजिए।''', 2, maxh=600)
p = page('PYQ 5 · Solution', 2)
beat(p, '''Option C, reflexive और circular. Symmetric दिखाते हैं: a R b दिया है, और reflexive से b R b. अब circular rule में a R b और b R b डालो, तो b R a मिलता है। Symmetric मिल गया।''',
     T(0, '(C)  reflexive + circular:', size=36, font='bold', color='black'),
     T(1, 'symmetric:   a R b  and  b R b (reflexive)   ⇒ circular ⇒   b R a   ✓', size=32, color='blue'))
beat(p, '''Transitive: a R b और b R c दिए हैं। Circular से c R a, और symmetric से a R c. Transitive भी मिल गया। तो C से equivalence relation बनता है।''',
     T(2, 'transitive:   a R b,  b R c   ⇒ circular ⇒   c R a   ⇒ symmetric ⇒   a R c   ✓', size=32, color='blue'),
     T(3, 'reflexive + symmetric + transitive   ⇒   equivalence   ✓', size=34, font='bold', color='green'))
beat(p, '''बाकी options गलत हैं। A के लिए: one, two, three पर सारे loops, और one two, two three दोनों directions में। Reflexive और symmetric है, लेकिन one three नहीं है, तो transitive नहीं। B और D के लिए empty relation: circular, symmetric, transitive सब है, लेकिन reflexive नहीं। Answer सिर्फ C.''',
     T(5, '(A) ✗  loops + {1–2, 2–3} both ways: reflexive, symmetric, but (1, 3) missing  →  not transitive', size=28, color='red'),
     T(6, '(B), (D) ✗  empty relation ∅: circular, symmetric, transitive, but NOT reflexive', size=28, color='red'),
     *Ans(8, 'Answer: (C) only'),
     Stamp(1500, 120, '2 MARKS', rot=-6))

# ---------------------------------------------------------------- PYQ 6
p = page('PYQ 6 · GATE 2020, Q27 · 1 mark', 2, pyq='GATE 2020, Q27')
img, n = QImg('CS-2020-Q27.png', maxh=200)
beat(p, '''GATE 2020. One, two, three पर सारे binary relations में से एक relation random चुना। Probability क्या है कि वह reflexive हो? Pause कीजिए।''', img)
beat(p, '''Total relations: 2 to the power 9, क्योंकि नौ pairs हैं। Reflexive में तीन diagonal pairs fixed हैं, बाकी छह free: 2 to the power 6. Probability: 2 to the 6 by 2 to the 9, यानी one by eight, zero point one two five.''',
     T(n, 'total:  3 × 3 = 9 pairs   →   2⁹ relations', size=34, color='blue'),
     T(n + 1, 'reflexive:  3 diagonal pairs fixed,  6 free   →   2⁶', size=34, color='blue'),
     T(n + 2, 'P  =  2⁶ / 2⁹  =  1/8  =  0.125', size=40, font='bold', color='blue'),
     *Ans(n + 4, 'Answer: 0.125'),
     Stamp(1500, 120, 'NAT', rot=-6))

# ---------------------------------------------------------------- PYQ 7
p = page('PYQ 7 · GATE 2019, Q20 · 1 mark', 2, pyq='GATE 2019, Q20')
img, n = QImg('CS-2019-Q20.png', maxh=345)
beat(p, '''GATE 2019. G एक group है। Group का पूरा concept Day 3 में आएगा, अभी बस इतना काफी है कि group में identity e होती है, और हर element का inverse होता है। R1: a और b related हैं अगर कोई g हो, जिससे a बराबर g inverse b g. R2: a related b, अगर a बराबर b inverse. कौन equivalence relation है? Pause कीजिए।''', img)
beat(p, '''R1, इसे conjugacy कहते हैं। Reflexive: g को identity लो, तो a बराबर e inverse a e. Symmetric: g की जगह g inverse use करो। Transitive: दो conjugations मिलाओ, फिर से एक conjugation बनता है। R1 equivalence है।''',
     T(n, 'R1 (a = g⁻¹bg):   reflexive (g = e) ✓    symmetric (use g⁻¹) ✓    transitive (combine) ✓', size=29, color='green'))
beat(p, '''R2: a बराबर b inverse. Reflexive के लिए हर a को, a inverse के बराबर होना पड़ेगा, जो generally सच नहीं है। जैसे integers under addition में, two का inverse minus two है। तो R2 equivalence नहीं। Answer B: सिर्फ R1.''',
     T(n + 1, 'R2 (a = b⁻¹):  reflexive needs a = a⁻¹ for ALL a   ✗     (in (ℤ, +):  2 ≠ −2)', size=29, color='red'),
     *Ans(n + 3, 'Answer (B): R1 only'),
     Stamp(1500, 120, '1 MARK', rot=-6))

# ---------------------------------------------------------------- PYQ 8
p = page('PYQ 8 · GATE 2016 Set 2, Q36 · 2 marks', 2, pyq='GATE 2016 Set 2, Q36')
img, n = QImg('CS-2016-S2-Q36.png', maxh=410)
beat(p, '''GATE 2016 set 2, दो marks. N cross N पर relation: a, b related c, d, अगर a, c से छोटा या बराबर हो, या b, d से छोटा या बराबर हो। P: R reflexive है। Q: R transitive है। कौन सा सही है? Pause कीजिए।''', img)
beat(p, '''Reflexive: a, b related a, b, क्योंकि a, a से छोटा या बराबर है। P सही। Transitive के लिए counterexample ढूंढिए। Two three, three one से related है, क्योंकि two, three से छोटा है। Three one, one two से related है, क्योंकि one, two से छोटा है।''',
     T(n, 'P:   (a, b) R (a, b)   since a ≤ a    ✓', size=32, color='green'),
     T(n + 1, '(2, 3) R (3, 1)   [2 ≤ 3]          (3, 1) R (1, 2)   [1 ≤ 2]', size=32, color='blue'))
beat(p, '''लेकिन two three, one two से related नहीं: two, one से बड़ा है, और three, two से बड़ा। तो transitive नहीं। Answer B: P सही, Q गलत.''',
     T(n + 2, 'but  (2, 3) R (1, 2)?    2 ≤ 1 ✗,   3 ≤ 2 ✗    ⇒   not transitive', size=32, color='red'),
     *Ans(n + 4, 'Answer (B): P true, Q false'),
     Stamp(1500, 120, 'COUNTEREXAMPLE', rot=-6))
