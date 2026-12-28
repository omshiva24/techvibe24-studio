# ===================================================================================== PART 4: PARTIAL ORDERS & LATTICES
chapter(4, 'Part four: partial orders और lattices. Diagrams वाला topic, देखने में मज़ा आएगा।')

p = page('Partial Orders (Posets)', 4)
beat(p, '''जो relation reflexive, antisymmetric और transitive हो, उसे partial order कहते हैं। Set और उसका partial order मिलाकर poset बनता है। याद कीजिए, equivalence में symmetric था, यहाँ उसकी जगह antisymmetric है।''',
     T(0, 'Partial order  =  Reflexive + ANTIsymmetric + Transitive', size=38, font='bold', color='black'),
     T(1, '(set, partial order)  =  a POSET          compare: equivalence = R + SYMMETRIC + T', size=31, color='blue'))
beat(p, '''Examples: numbers पर less than or equal, sets पर subset, और positive integers पर divides. Divides में, two, six को divide करता है, तो two, six से नीचे है।''',
     *Bul(3, 'numbers with  ≤', size=33), *Bul(4, 'sets with  ⊆   (subset)', size=33), *Bul(5, 'positive integers with  |   (divides:  2 | 6)', size=33))
beat(p, '''दो elements comparable हैं, अगर एक, दूसरे से नीचे हो। Partial इसलिए कहते हैं, क्योंकि हर pair comparable होना ज़रूरी नहीं: divides में two और three incomparable हैं। अगर हर pair comparable हो, तो वह total order, या linear order कहलाता है, जैसे numbers पर less than or equal.''',
     T(7, 'a, b comparable:  a ≤ b  or  b ≤ a', size=33, color='blue'),
     T(8, '"Partial": some pairs are not comparable  (2 and 3 under divides)', size=33, color='red'),
     T(9, 'Total (linear) order: EVERY pair is comparable  (≤ on numbers)', size=33, font='bold', color='green'),
     Stamp(1500, 120, 'R + A + T', rot=-6))

p = page('Hasse Diagrams', 4)
H12 = {'1': (1450, 900), '2': (1320, 770), '3': (1590, 770), '4': (1220, 630), '6': (1460, 630), '12': (1340, 490)}
beat(p, '''Poset को draw करने का तरीका है Hasse diagram. तीन rules: loops मत बनाओ, क्योंकि reflexive तो हमेशा है। Shortcut edges मत बनाओ, क्योंकि transitive से वो अपने आप आते हैं। और बड़ा element ऊपर रखो, तो arrows की ज़रूरत नहीं।''',
     T(0, 'Hasse diagram rules:', size=36, font='bold', color='black'),
     *Bul(1, 'no loops   (reflexive is understood)', size=31),
     *Bul(2, 'no shortcut edges   (transitive is understood)', size=31),
     *Bul(3, 'bigger element drawn HIGHER   (no arrowheads)', size=31),
     T(0, 'divisors of 12, under |', x=1200, y=L(0), size=28, color='grey'),
     *hasse(H12, [('1', '2'), ('1', '3'), ('2', '4'), ('2', '6'), ('3', '6'), ('4', '12'), ('6', '12')]))
beat(p, '''Example: twelve के divisors, divides के साथ। One सबसे नीचे, फिर two और three, फिर four और six, और twelve सबसे ऊपर। One से four तक direct edge नहीं है, क्योंकि वह two से होकर जाता है।''',
     T(5, 'e.g. no edge 1 — 4:  it goes through 2', size=31, color='blue'))
beat(p, '''Minimal element: जिसके नीचे कोई नहीं। Least element: जो सबके नीचे हो। ऐसे ही maximal और greatest. Minimal कई हो सकते हैं, लेकिन least ज़्यादा से ज़्यादा एक होता है। यहाँ one least है, twelve greatest.''',
     T(7, 'minimal: nothing below it      least: below EVERYTHING', size=31, color='blue'),
     T(8, 'maximal: nothing above it      greatest: above EVERYTHING', size=31, color='blue'),
     T(9, 'many minimal possible;  at most ONE least', size=31, font='bold', color='red'),
     T(10, 'here: least = 1,  greatest = 12', size=31, color='green'))
beat(p, '''Trap: set two, three, four, six लीजिए। Two और three दोनों minimal हैं, लेकिन कोई least element नहीं, क्योंकि कोई एक element बाकी सबके नीचे नहीं।''',
     T(12, '{2, 3, 4, 6}:  minimal = 2 and 3,   but NO least element', size=31, font='bold', color='red'),
     Stamp(860, 120, 'DRAW IT', rot=-6))

p = page('LUB, GLB and Lattices', 4)
beat(p, '''दो elements a और b का upper bound: ऐसा element जो दोनों के ऊपर हो। Upper bounds में सबसे छोटा, LUB कहलाता है, यानी least upper bound, या join. ऐसे ही lower bounds में सबसे बड़ा, GLB, यानी greatest lower bound, या meet.''',
     T(0, 'upper bound of a, b:  above BOTH', size=33, color='blue'),
     T(1, 'LUB (join, a ∨ b):  the SMALLEST upper bound', size=34, font='bold', color='black'),
     T(2, 'GLB (meet, a ∧ b):  the LARGEST lower bound', size=34, font='bold', color='black'))
beat(p, '''Divides में LUB होता है LCM, और GLB होता है GCD. जैसे four और six: LUB twelve, GLB two. Subsets में LUB union है, और GLB intersection.''',
     Tab(180, L(3) + 10, [360, 420, 420], 58, [['Poset', 'LUB (join)', 'GLB (meet)'], ['divisors, |', 'lcm   (4, 6 → 12)', 'gcd   (4, 6 → 2)'], ['subsets, ⊆', 'A ∪ B', 'A ∩ B']],
         color='blue', size=30, fills={(0, c): 'sky' for c in range(3)}))
beat(p, '''अब lattice: ऐसा poset, जिसमें हर pair का LUB भी हो और GLB भी. Power set subset के साथ, n के divisors divides के साथ, और हर total order, ये सब lattices हैं।''',
     T(8, 'LATTICE = a poset where EVERY pair has a LUB and a GLB', size=36, font='bold', color='red'),
     T(9, 'e.g.  (P(S), ⊆),   (divisors of n, |),   every total order', size=32, color='green'))
BOW = {'a': (1350, 900), 'b': (1590, 900), 'c': (1350, 740), 'd': (1590, 740)}
beat(p, '''Lattice नहीं होने का classic example: a और b नीचे, c और d ऊपर, और नीचे वाले दोनों, ऊपर वाले दोनों से नीचे। a और b के upper bounds हैं c और d, लेकिन उनमें सबसे छोटा कोई नहीं, क्योंकि c और d comparable नहीं हैं। तो LUB नहीं, lattice नहीं।''',
     *hasse(BOW, [('a', 'c'), ('a', 'd'), ('b', 'c'), ('b', 'd')], color='red'),
     T(11, 'NOT a lattice:  a, b have upper bounds c and d,', size=31, color='red'),
     T(12, 'but no smallest one  (c, d incomparable)  ⇒  no LUB', size=31, color='red'),
     Stamp(1500, 120, 'LATTICE', rot=-6))

p = page('Total Orders That Extend a Poset', 4)
beat(p, '''आखिरी concept: poset के सारे elements को एक line में लगाओ, ऐसे कि हर दिया हुआ order बना रहे। इसे linear extension कहते हैं, और यह बिल्कुल topological sort है, जो आप graphs में पढ़ेंगे।''',
     T(0, 'Linear extension = put ALL elements in one line, keeping every given order', size=33, font='bold', color='black'),
     T(1, '= a topological sort of the Hasse diagram', size=33, color='blue'))
beat(p, '''Count करने का तरीका: हर step पर, कोई minimal element चुनो, यानी जिसके नीचे बचा हुआ कोई न हो, उसे line में लगाओ, और हटा दो। सारे choices के branches गिनो।''',
     T(3, 'Method: at each step pick a MINIMAL element of what is left, write it, remove it.', size=31, color='blue'),
     T(4, 'Count all the branches.', size=31, color='blue'))
beat(p, '''Example: a, b से नीचे और a, c से नीचे। a पहले आना चाहिए, फिर b और c किसी भी order में। तो दो linear extensions: a b c, और a c b.''',
     T(6, 'e.g.  a < b,  a < c:    a b c,   a c b    →   2', size=34, font='bold', color='green'),
     *hasse({'a': (1450, 820), 'b': (1340, 680), 'c': (1560, 680)}, [('a', 'b'), ('a', 'c')], color='green'),
     Stamp(1500, 120, 'TOPO SORT', rot=-6))

# ---------------------------------------------------------------- PYQ 14
p = page('PYQ 14 · GATE 2024 Set 2, Q34 · 1 mark', 4, pyq='GATE 2024 Set 2, Q34')
img, n = QImg('CS-2024-S2-Q34.png', maxh=200)
beat(p, '''GATE 2024 set 2. One से four पर partial order P: one, two से नीचे, three, two से नीचे, और three, four से नीचे। कितने total orders हैं जो P को contain करते हैं? Pause कीजिए।''', img)
H4 = {'1': (1350, 800), '3': (1590, 800), '2': (1350, 650), '4': (1590, 650)}
beat(p, '''Minimal elements one और three हैं। Case one: one से शुरू करो। अब two को three चाहिए, और four को भी three. तो अगला three ही आएगा, फिर two और four किसी भी order में: one three two four, one three four two. दो orders.''',
     *hasse(H4, [('1', '2'), ('3', '2'), ('3', '4')]),
     T(n, 'Start with 1:  next must be 3  →  1 3 2 4,   1 3 4 2        (2)', size=31, color='blue'))
beat(p, '''Case two: three से शुरू करो। बचे one, two, four, और सिर्फ one, two से पहले आना चाहिए। तीन orders: three one two four, three one four two, three four one two. Total दो plus तीन, पाँच।''',
     T(n + 1, 'Start with 3:  1 must come before 2  →  3 1 2 4,   3 1 4 2,   3 4 1 2        (3)', size=31, color='blue'),
     *Ans(n + 3, 'Answer: 2 + 3 = 5'),
     Stamp(1500, 120, 'NAT', rot=-6))

# ---------------------------------------------------------------- PYQ 15
qpage(15, 'GATE 2025 Set 2, Q42 · 2 marks', 'CS-2025-S2-Q42.png', '''GATE 2025 set 2, दो marks. F, one से n तक के set से, zero one तक के सारे functions. f, g से छोटा या बराबर, अगर हर x पर f of x, g of x से छोटा या बराबर हो। यह relation symmetric है? Partial order? Lattice? या equivalence relation? Pause कीजिए।''', 4, maxh=640)
p = page('PYQ 15 · Solution', 4)
beat(p, '''Symmetric नहीं: सब zero वाला function, सब one वाले से नीचे है, लेकिन उल्टा नहीं। तो A गलत, और equivalence भी नहीं, D गलत।''',
     T(0, 'f = all 0s,  g = all 1s:   f ≼ g  but not  g ≼ f   ⇒   not symmetric   (A) ✗  (D) ✗', size=30, color='red'))
beat(p, '''Partial order है: हर function खुद से नीचे, reflexive. f, g से नीचे और g, f से नीचे, तो हर जगह बराबर, यानी antisymmetric. और transitive भी साफ़ है। B सही।''',
     T(2, 'reflexive ✓   antisymmetric (f ≤ g and g ≤ f everywhere ⇒ f = g) ✓   transitive ✓', size=30, color='green'),
     T(3, '⇒  partial order   (B) ✓', size=33, font='bold', color='green'))
beat(p, '''Lattice भी है: LUB है हर x पर दोनों का maximum, यानी bitwise OR, और GLB है minimum, यानी bitwise AND. असल में ये functions, n bits की strings हैं, यानी subsets, और यह order बस subset वाला order है। Power set lattice. Answer: B और C.''',
     T(5, 'LUB = pointwise max (bitwise OR),   GLB = pointwise min (bitwise AND)   (C) ✓', size=30, color='green'),
     T(6, 'a function {1..n} → {0, 1} is an n-bit string = a subset;   ≼ is just ⊆', size=30, color='blue'),
     *Ans(8, 'Answer: (B), (C)'),
     Stamp(1500, 120, '2 MARKS', rot=-6))

# ---------------------------------------------------------------- PYQ 16
qpage(16, 'GATE 2017 Set 2, Q31 · 1 mark', 'CS-2017-S2-Q31.png', '''Last PYQ, GATE 2017 set 2. a, b, c, d, e पर partial order, और उसका Hasse diagram: a नीचे, एक तरफ b फिर c, दूसरी तरफ d, और e सबसे ऊपर। Lattice बनाने के लिए minimum कितने ordered pairs जोड़ने होंगे? Pause कीजिए।''', 4, maxh=700)
p = page('PYQ 16 · Solution', 4)
P5 = {'a': (1450, 900), 'b': (1320, 780), 'c': (1320, 640), 'd': (1590, 710), 'e': (1450, 530)}
beat(p, '''हर pair check कीजिए। Comparable pairs में कोई problem नहीं, बड़ा वाला LUB और छोटा वाला GLB. Incomparable pairs हैं: b, d और c, d.''',
     *hasse(P5, [('a', 'b'), ('b', 'c'), ('c', 'e'), ('a', 'd'), ('d', 'e')]),
     T(0, 'comparable pairs: fine (bigger = LUB, smaller = GLB)', size=31, color='blue'),
     T(1, 'incomparable pairs: only {b, d} and {c, d}', size=31, color='blue'))
beat(p, '''b और d: upper bound सिर्फ e है, तो LUB e. Lower bound सिर्फ a, तो GLB a. c और d: LUB e, GLB a. हर pair का LUB और GLB है, तो यह पहले से lattice है।''',
     T(3, 'b, d:   LUB = e,   GLB = a', size=33, color='green'),
     T(4, 'c, d:   LUB = e,   GLB = a', size=33, color='green'),
     T(5, 'every pair has a LUB and a GLB  ⇒  already a lattice', size=33, font='bold', color='green'))
beat(p, '''तो जोड़ने की ज़रूरत zero. यह shape pentagon lattice कहलाती है। यह lattice है, लेकिन distributive नहीं। तो ऐसी shape देखकर घबराइए मत, LUB और GLB check कीजिए।''',
     *Ans(7, 'Answer: 0'),
     T(9, 'This shape is the "pentagon" lattice N5:', size=30, color='grey'),
     T(10, 'a lattice, but not distributive', size=30, color='grey'),
     Stamp(860, 120, 'TRAP!', rot=-6))
