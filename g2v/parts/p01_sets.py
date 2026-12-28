# ===================================================================================== PART 1: SETS
chapter(1, 'Part one: sets. सबसे basic topic, लेकिन relations और functions इसी पर बनते हैं।')

p = page('Sets: The Basics', 1)
beat(p, '''Set, distinct objects का एक well-defined collection है। Order matter नहीं करता, और repetition count नहीं होता। जैसे one, two, three, और three, two, one, one, दोनों एक ही set हैं। Set में कितने elements हैं, उसे cardinality कहते हैं, और लिखते हैं mod A.''',
     T(0, 'Set = a well-defined collection of DISTINCT objects', size=36, font='bold', color='black'),
     T(1, '{1, 2, 3}  =  {3, 2, 1, 1}       (order and repeats do not matter)', size=33, color='blue'),
     T(2, '|A| = number of elements  (cardinality)', size=33, color='blue'))
beat(p, '''A, B का subset है, अगर A का हर element B में भी हो। Empty set हर set का subset होता है, और हर set खुद अपना subset होता है। और A के सारे subsets का set, A का power set कहलाता है।''',
     T(4, 'A ⊆ B :  every element of A is also in B', size=34, font='bold', color='black'),
     T(5, '∅ ⊆ A   and   A ⊆ A      (always)', size=33, color='blue'),
     T(6, 'Power set  P(A) = the set of ALL subsets of A', size=34, font='bold', color='black'))
beat(p, '''अगर A में n elements हैं, तो power set में 2 to the power n elements होते हैं, क्योंकि हर element के पास दो choices हैं: subset में है, या नहीं है। जैसे one, two का power set: empty, one, two, और one two. चार, यानी 2 square.''',
     T(8, '|A| = n   ⇒   |P(A)| = 2ⁿ        (each element: IN or OUT)', size=36, font='bold', color='red'),
     T(9, 'e.g.  A = {1, 2}:   P(A) = { ∅, {1}, {2}, {1, 2} }   →  4 = 2²', size=33, color='green'),
     Stamp(1500, 120, 'BASICS', rot=-6))

p = page('Set Operations', 1)
beat(p, '''अब operations. A union B: जो A में हो, या B में, या दोनों में। A intersection B: जो दोनों में हो। A minus B: जो A में है, लेकिन B में नहीं। और complement: universal set में जो A में नहीं है।''',
     Tab(180, 208, [380, 260, 640], 56, [['Operation', 'Symbol', 'Meaning'], ['Union', 'A ∪ B', 'in A or B (or both)'], ['Intersection', 'A ∩ B', 'in both'],
                                         ['Difference', 'A − B', 'in A, but not in B'], ['Complement', "A′", 'in U, but not in A']],
         color='blue', size=31, fills={(0, c): 'sky' for c in range(3)}))
beat(p, '''Symmetric difference, A delta B, मतलब जो exactly एक set में हो, दोनों में नहीं। और De Morgan के laws sets पर भी वैसे ही चलते हैं जैसे logic में: union का complement, complements का intersection होता है।''',
     Tab(180, 208 + 56 * 5, [380, 260, 640], 56, [['Symmetric difference', 'A Δ B', 'in EXACTLY one of them']], color='blue', size=31, hdr=False),
     T(7, "(A ∪ B)′ = A′ ∩ B′          (A ∩ B)′ = A′ ∪ B′          (De Morgan)", size=33, color='black'))
beat(p, '''दो counting formulas याद रखिए। Cartesian product A cross B, यानी सारे ordered pairs, उसका size mod A गुणा mod B. और union के लिए: mod A plus mod B minus intersection, ताकि common elements दो बार count न हों।''',
     T(9, '|A × B| = |A| · |B|          (A × B = all ordered pairs (a, b))', size=34, color='blue'),
     T(10, '|A ∪ B| = |A| + |B| − |A ∩ B|', size=34, font='bold', color='blue'),
     Stamp(1500, 120, 'OPERATIONS', rot=-6))

p = page('The 3-Choices Trick', 1)
beat(p, '''GATE में एक trick बार बार आती है। मान लीजिए हमें subsets के pairs A, B गिनने हैं, जहाँ A, B के अंदर है। हर element को अलग से देखिए। वह या तो दोनों में है, या सिर्फ B में, या किसी में नहीं। सिर्फ A में नहीं हो सकता, क्योंकि A, B के अंदर है। तो हर element के तीन choices.''',
     T(0, 'Count pairs (A, B) with  A ⊆ B ⊆ S,   |S| = n', size=36, font='bold', color='black'),
     T(1, 'Look at ONE element of S. It can be:', size=33, color='blue'),
     *Bul(2, 'in A (and so in B)', size=33), *Bul(3, 'in B only', size=33), *Bul(4, 'in neither', size=33),
     T(5, '("in A only" is impossible, because A ⊆ B)', size=29, color='grey'))
beat(p, '''इसलिए total pairs होंगे 3 to the power n. यही idea हर जगह काम आता है: element by element सोचिए, हर element के choices गिनिए, और multiply कर दीजिए।''',
     *Ans(7, 'Answer:  3ⁿ'),
     T(9, 'Think element by element  →  count its choices  →  multiply', size=34, font='bold', color='green'),
     Stamp(1500, 120, 'TRICK', rot=-6))

p = page('Countable and Uncountable Sets', 1)
beat(p, '''Set countable होता है, अगर उसके elements को first, second, third, ऐसे list कर सकें। Finite sets countable हैं। Natural numbers, integers और rational numbers भी countable हैं, भले ही infinite हैं।''',
     T(0, 'Countable = can be listed as 1st, 2nd, 3rd, ...   (finite, or the size of ℕ)', size=33, font='bold', color='black'),
     *Bul(1, 'ℕ,  ℤ,  ℚ (rationals)   →  countable', size=32),
     *Bul(2, 'finite subsets of ℕ,  finite strings   →  countable', size=32),
     *Bul(3, 'ℕ × ℕ,  functions {0, 1} → ℕ  (= pairs of numbers)   →  countable', size=32))
beat(p, '''Rationals को list कैसे करें? हर fraction p by q को, p plus q के हिसाब से line में लगाइए: पहले sum दो वाले, फिर तीन वाले, ऐसे आगे। हर rational कभी न कभी list में आ जाएगा।''',
     T(5, 'ℚ: list the fractions p/q by  p + q = 2, 3, 4, ...   → every rational appears', size=32, color='blue'))
beat(p, '''लेकिन कुछ sets uncountable होते हैं: real numbers, natural numbers का power set, और N से zero one तक के सारे functions. Cantor का diagonal argument साबित करता है कि इनकी पूरी list कभी नहीं बन सकती।''',
     T(7, 'Uncountable:   ℝ,    P(ℕ),    all functions ℕ → {0, 1}  (infinite 0/1 strings)', size=33, font='bold', color='red'),
     T(8, "Cantor's diagonal: every list misses at least one  →  never complete", size=32, color='red'))
beat(p, '''Shortcut याद रखिए: finite चीज़ों का collection, जैसे finite subsets या finite strings, countable होता है। Infinite zero one sequences uncountable होते हैं।''',
     Box(180, L(10) - 46, 1540, 140, None, 'blue', fill='sky'),
     T(10, 'Finite objects (finite subsets, finite strings)  →  countable', x=210, size=34, font='bold', color='black'),
     T(11, 'Infinite 0/1 sequences  →  uncountable', x=210, size=34, font='bold', color='black'),
     Stamp(1500, 120, 'CANTOR', rot=-6))

# ---------------------------------------------------------------- PYQ 1
p = page('PYQ 1 · GATE 2021 Set 2, Q60 · 2 marks', 1, pyq='GATE 2021 Set 2, Q60')
img, n = QImg('CS-2021-S2-Q60.png', maxh=200)
beat(p, '''पहला PYQ, GATE 2021 set 2, दो marks. S में दस elements हैं। ऐसे कितने pairs A, B हैं, जहाँ A और B, S के subsets हैं, और A, B के अंदर है? Pause करके try कीजिए।''', img)
beat(p, '''यह बिल्कुल वही 3-choices trick है। हर element या तो A में है, या सिर्फ B में, या किसी में नहीं। दस elements, हर एक के तीन choices: 3 to the power 10, यानी 59049.''',
     T(n, 'each of the 10 elements:  in A,  in B only,  or in neither   →  3 choices', size=33, color='blue'),
     T(n + 1, '3¹⁰  =  59049', size=40, font='bold', color='blue'),
     *Ans(n + 3, 'Answer: 59049'),
     Stamp(1500, 120, '2 MARKS', rot=-6))

# ---------------------------------------------------------------- PYQ 2
p = page('PYQ 2 · GATE 2019, Q15 · 1 mark', 1, pyq='GATE 2019, Q15')
img, n = QImg('CS-2019-Q15.png', maxh=330)
beat(p, '''GATE 2019. U में one से n तक numbers हैं। A उन सारे pairs x, X का set है, जहाँ X, U का subset है और x, X का एक element है। Statement one: mod A बराबर n into 2 to the power n minus one. Statement two: mod A बराबर summation k into n choose k. Paper में equals की जगह minus छप गया है। कौन सा सही है? Pause कीजिए।''', img)
beat(p, '''दो तरीकों से गिनिए। पहला तरीका: पहले element x चुनो, n तरीके। फिर बाकी n minus one elements, हर एक X में हो या न हो: 2 to the power n minus one. Total n into 2 to the power n minus one. Statement one सही।''',
     T(n, 'Way 1: pick x first (n ways); every other element: in X or not  →  2ⁿ⁻¹', size=31, color='blue'),
     T(n + 1, '|A| = n · 2ⁿ⁻¹      ✓ I', size=33, font='bold', color='green'))
beat(p, '''दूसरा तरीका: पहले subset X चुनो। k size के subsets, n choose k हैं, और हर एक में x के k choices. सब k पर जोड़ो: summation k into n choose k. Statement two भी सही। दोनों एक ही चीज़ गिनते हैं, तो answer C: both.''',
     T(n + 2, 'Way 2: pick X of size k  (C(n, k) ways),  then x inside it  (k ways)  →  Σ k · C(n, k)   ✓ II', size=29, color='blue'),
     *Ans(n + 4, 'Answer (C): both I and II'),
     T(n + 5, '(II has a print error: "|A| − Σ" should read "|A| = Σ")', size=26, color='grey'),
     Stamp(1500, 120, 'COUNT TWICE', rot=-6))

# ---------------------------------------------------------------- PYQ 3
p = page('PYQ 3 · GATE 2018, Q37 · 2 marks', 1, pyq='GATE 2018, Q37')
img, n = QImg('CS-2018-Q37.png', maxh=380)
beat(p, '''GATE 2018, दो marks. चार sets: P, rational numbers. Q, zero one से N तक के functions. R, N से zero one तक के functions. और S, N के finite subsets. कौन से countable हैं? Pause कीजिए।''', img)
beat(p, '''P, rationals: countable, जैसा अभी देखा। Q: zero one से N का function, बस दो numbers का pair है, f of zero और f of one. यानी N cross N, जो countable है।''',
     T(n, 'P = ℚ :  countable  ✓', size=33, color='green'),
     T(n + 1, 'Q :  f is just the pair (f(0), f(1))  →  ℕ × ℕ  →  countable  ✓', size=33, color='green'))
beat(p, '''R: N से zero one तक का function, यानी एक infinite zero one sequence. यह uncountable है, Cantor diagonal. और S, finite subsets: हर finite subset को एक binary number की तरह लिख सकते हैं, तो countable. Answer D: P, Q और S.''',
     T(n + 2, 'R :  infinite 0/1 sequences  →  UNCOUNTABLE  ✗   (Cantor)', size=33, color='red'),
     T(n + 3, 'S :  finite subset  →  a finite binary number  →  countable  ✓', size=33, color='green'),
     *Ans(n + 5, 'Answer (D): P, Q and S'),
     Stamp(1500, 120, '2 MARKS', rot=-6))
