# ===================================================================================== PART 3: COUNTING
chapter(3, 'Part three: counting. सात PYQs, और हर एक में trick यही है कि सही तरीके से गिनो।')

p = page('Counting Basics', 3)
beat(p, '''दो basic rules. Sum rule: काम या तो इस तरीके से होगा, या उस तरीके से, overlap नहीं, तो add करो। Product rule: काम steps में होता है, तो हर step के choices multiply करो। तीन shirts और चार pants: बारह outfits.''',
     T(0, 'Sum rule:  either this OR that (no overlap)   →   ADD', size=33, font='bold', color='black'),
     T(1, 'Product rule:  step 1 AND step 2 AND ...   →   MULTIPLY      (3 shirts × 4 pants = 12)', size=31, color='blue'))
beat(p, '''n चीज़ों में से r चुनने के चार cases. Order matter करे और repetition allowed: n to the r. Order matter करे, repetition नहीं: n factorial by n minus r factorial. Order matter न करे, repetition नहीं: n choose r. और order matter न करे, repetition allowed: n plus r minus 1 choose r.''',
     Tab(180, L(3) - 30, [420, 520, 520], 58, [['choose r of n', 'order matters', 'order does not matter'],
         ['repetition allowed', 'nʳ', 'C(n + r − 1, r)'],
         ['no repetition', 'n! / (n − r)!', 'C(n, r)']],
         color='blue', size=31, fills={(0, c): 'sky' for c in range(3)}, colors={(1, 2): 'red'}))
beat(p, '''Repeated letters वाले words: n factorial को, हर repeated letter के count के factorial से divide करो। LILAC में दो L हैं: 5 factorial by 2 factorial, साठ arrangements.''',
     T(8, 'Repeated items:   n! / (p! q! ...)        LILAC:  5! / 2! = 60', size=33, font='bold', color='green'),
     Stamp(1500, 120, 'BASICS', rot=-6))

# ---------------------------------------------------------------- PYQ 11
qpage(11, 'GATE 2026 Set 1, Q12 · 1 mark', 'CS-2026-S1-Q12.png', '''GATE 2026 set 1. 4 by 4 matrices, entries zero या one. कितने matrices में हर row और हर column में even number of ones हैं? Options: 512, 1025, 1023, 255. Pause कीजिए।''', 3, maxh=600)
p = page('PYQ 11 · Solution', 3)
G = [['0/1', '0/1', '0/1', 'fix'], ['0/1', '0/1', '0/1', 'fix'], ['0/1', '0/1', '0/1', 'fix'], ['fix', 'fix', 'fix', 'fix']]
FL = {(i, j): ('green' if i < 3 and j < 3 else 'pink') for i in range(4) for j in range(4)}
beat(p, '''ऊपर-left का 3 by 3 block freely भरो: 9 cells, हर एक के दो choices, 2 to the 9. अब पहली तीन rows का last cell forced है, ताकि row में ones even हों। ऐसे ही bottom row के पहले तीन cells, columns के लिए forced.''',
     Tab(1180, 214, [110] * 4, 76, G, color='black', size=28, hdr=False, fills=FL),
     T(0, 'Top-left 3 × 3 block: free   →   2⁹', size=32, font='bold', color='green'),
     T(1, 'last cell of rows 1–3: forced by the row', size=31, color='red'),
     T(2, 'first 3 cells of row 4: forced by the column', size=31, color='red'))
beat(p, '''Corner cell: row 4 के हिसाब से भी forced, column 4 के हिसाब से भी। दोनों same value माँगते हैं, क्योंकि दोनों पूरे 3 by 3 block के total ones की parity पर depend करते हैं। तो कोई clash नहीं। Answer 2 to the 9, 512, option A.''',
     T(4, 'corner: row 4 and column 4 both ask for the SAME bit', size=31, color='blue'),
     T(5, '(both = parity of the 3 × 3 block)  →  no clash', size=31, color='blue'),
     *Ans(8, 'Answer (A): 2⁹ = 512'),
     Stamp(860, 120, 'FORCED CELLS', rot=-6))

# ---------------------------------------------------------------- PYQ 12
qpage(12, 'GATE 2023, Q48 · 2 marks', 'CS-2023-Q48.png', '''GATE 2023, दो marks. U में 1 से n तक numbers. A और B, दोनों k size के, disjoint. Permutation A को B से separate करता है, अगर A के सारे members, B के किसी भी member से पहले आएं, या उल्टा। ऐसे कितने permutations हैं? Pause कीजिए।''', 3, maxh=760, x=180)
p = page('PYQ 12 · Solution', 3)
beat(p, '''Step by step, product rule. पहले वो 2k positions चुनो जहाँ A और B के elements बैठेंगे: n choose 2k. बाकी n minus 2k elements, बाकी positions में किसी भी order में: n minus 2k factorial.''',
     T(0, 'Step 1:  choose the 2k positions for A ∪ B:   C(n, 2k)', size=32, color='blue'),
     T(1, 'Step 2:  the other n − 2k elements in the other positions:   (n − 2k)!', size=32, color='blue'))
beat(p, '''उन 2k positions में: पहले k में A, बाद के k में B, या उल्टा: 2 तरीके। A के elements आपस में k factorial तरीकों से, और B के भी k factorial. Multiply: 2, into n choose 2k, into n minus 2k factorial, into k factorial का square. Answer D.''',
     T(2, 'Step 3:  A first or B first:   2', size=32, color='blue'),
     T(3, 'Step 4:  order inside A and inside B:   k! · k!', size=32, color='blue'),
     T(5, 'Total  =  2 · C(n, 2k) · (n − 2k)! · (k!)²', size=38, font='bold', color='green'),
     *Ans(7, 'Answer: (D)'),
     Stamp(1500, 120, 'STEPS', rot=-6))

p = page('Balls into Bins', 3)
beat(p, '''Balls into bins, चार cases. Balls और bins दोनों अलग-अलग: हर ball के k choices, k to the n. Identical balls, अलग bins: stars and bars, n plus k minus 1 choose k minus 1.''',
     Tab(180, 208, [420, 420, 700], 56, [['n balls → k bins', 'bins different', 'bins identical'],
         ['balls different', 'kⁿ', '(Stirling numbers, rare in GATE)'],
         ['balls identical', 'C(n + k − 1, k − 1)', 'partitions of n into ≤ k parts: LIST them']],
         color='blue', size=30, fills={(0, c): 'sky' for c in range(3)}, colors={(2, 2): 'red'}))
beat(p, '''Stars and bars: n stars और k minus 1 bars को line में लगाओ। Bars, balls को bins में बाँट देते हैं। जैसे 5 balls, 3 bins: 7 positions में से 2 bars की जगह, 7 choose 2, इक्कीस। हर bin में कम से कम एक चाहिए, तो n minus 1 choose k minus 1.''',
     T(5, 'Stars and bars:   ★★ | ★ | ★★   =  (2, 1, 2)       5 balls, 3 bins:  C(7, 2) = 21', size=31, color='blue'),
     T(6, 'at least one ball in every bin:   C(n − 1, k − 1)', size=31, color='blue'))
beat(p, '''और जब bins भी identical हों, तो सिर्फ pile sizes matter करते हैं। Formula मत ढूंढो, सारे partitions बड़े से छोटे order में list कर दो।''',
     T(8, 'Identical balls AND identical bins: only the pile sizes matter', size=32, font='bold', color='red'),
     T(9, '→  list the partitions, biggest part first', size=32, color='red'),
     Stamp(1500, 120, 'BINS', rot=-6))

# ---------------------------------------------------------------- PYQ 13
p, n = qinline(13, 'GATE 2022, Q32 · 1 mark', 'CS-2022-Q32.png', '''GATE 2022. छह identical balls, तीन identical bins. कितने arrangements? Pause कीजिए।''', 3, maxh=120)
beat(p, '''दोनों identical, तो 6 को ज़्यादा से ज़्यादा तीन parts में लिखो। एक bin: 6. दो bins: 5 1, 4 2, 3 3. तीन bins: 4 1 1, 3 2 1, 2 2 2. Total सात।''',
     T(n, 'one bin used:      6                         (1)', size=33, color='blue'),
     T(n + 1, 'two bins used:     5+1,  4+2,  3+3            (3)', size=33, color='blue'),
     T(n + 2, 'three bins used:   4+1+1,  3+2+1,  2+2+2      (3)', size=33, color='blue'),
     *Ans(n + 4, 'Answer: 1 + 3 + 3 = 7'),
     Stamp(1500, 120, 'NAT', rot=-6))

p = page('Count the Opposite, and Inclusion–Exclusion', 3)
beat(p, '''जब question में at least one लिखा हो, तो अक्सर उल्टा गिनना आसान है: total में से none वाले घटा दो।''',
     Box(180, L(1) - 46, 1540, 76, None, 'green', fill='green'),
     T(1, '"at least one"   =   total  −  "none"', x=210, size=36, font='bold', color='black'))
beat(p, '''Overlap हो तो inclusion-exclusion. दो sets: A plus B minus A intersection B. तीन sets: तीनों जोड़ो, तीनों pairs घटाओ, और तीनों का common फिर से जोड़ो।''',
     T(3, '|A ∪ B| = |A| + |B| − |A ∩ B|', size=33, color='blue'),
     T(4, '|A ∪ B ∪ C| = |A| + |B| + |C|  −  |A∩B| − |A∩C| − |B∩C|  +  |A∩B∩C|', size=32, font='bold', color='blue'),
     T(5, 'add singles,  subtract pairs,  add triples, ...', size=31, color='green'))
beat(p, '''Day 2 का promise: onto functions. m elements से n elements तक onto functions: summation, minus 1 to the k, n choose k, n minus k to the m. मतलब: सारे functions, minus जो एक element miss करें, plus जो दो miss करें, ऐसे। Example: 4 से 3 तक: 81 minus 3 into 16 plus 3 into 1, यानी 36.''',
     T(7, 'Onto functions (m → n):   Σₖ (−1)ᵏ · C(n, k) · (n − k)ᵐ', size=33, font='bold', color='black'),
     T(8, 'm = 4, n = 3:   3⁴ − 3·2⁴ + 3·1⁴ − 0  =  81 − 48 + 3  =  36', size=32, color='green'),
     Stamp(1500, 120, 'OPPOSITE', rot=-6))

# ---------------------------------------------------------------- PYQ 14
p, n = qinline(14, 'GATE 2025 Set 1, Q30 · 1 mark', 'CS-2025-S1-Q30.png', '''GATE 2025 set 1. a, b, c से बने length 5 के strings, जिनमें कम से कम एक बार दो same consecutive symbols हों: aa, bb या cc. कितने? Pause कीजिए।''', 3, maxh=260)
beat(p, '''At least one, तो उल्टा गिनो। Total: 3 to the 5, 243. ऐसे strings जिनमें कोई दो neighbours same नहीं: पहले letter के 3 choices, फिर हर अगले के 2, पिछले वाले को छोड़कर। 3 into 2 to the 4, 48. Answer: 243 minus 48, 195.''',
     T(n, 'total:  3⁵ = 243', size=33, color='blue'),
     T(n + 1, 'no two equal neighbours:  3 · 2 · 2 · 2 · 2 = 48', size=33, color='blue'),
     *Ans(n + 3, 'Answer: 243 − 48 = 195'),
     Stamp(1500, 120, 'OPPOSITE', rot=-6))

# ---------------------------------------------------------------- PYQ 15
p, n = qinline(15, 'GATE 2017 Set 1, Q57 · 2 marks', 'CS-2017-S1-Q57.png', '''GATE 2017 set 1, दो marks. 1 से 500 तक कितने integers 3 या 5 या 7 से divisible हैं? Pause कीजिए।''', 3, maxh=130)
beat(p, '''Singles: 500 by 3, floor 166. 500 by 5, 100. 500 by 7, 71. Total 337. Pairs: 15 से 33, 21 से 23, 35 से 14, total 70. और तीनों, 105 से: 4.''',
     T(n, 'singles:  ⌊500/3⌋ = 166,  ⌊500/5⌋ = 100,  ⌊500/7⌋ = 71      sum 337', size=32, color='blue'),
     T(n + 1, 'pairs:  ⌊500/15⌋ = 33,  ⌊500/21⌋ = 23,  ⌊500/35⌋ = 14      sum 70', size=32, color='blue'),
     T(n + 2, 'triple:  ⌊500/105⌋ = 4', size=32, color='blue'))
beat(p, '''Inclusion-exclusion: 337 minus 70 plus 4, बराबर 271.''',
     *Ans(n + 4, 'Answer: 337 − 70 + 4 = 271'),
     Stamp(1500, 120, '2 MARKS', rot=-6))

# ---------------------------------------------------------------- PYQ 16
p, n = qinline(16, 'GATE 2021 Set 1, Q29 · 1 mark', 'CS-2021-S1-Q29.png', '''GATE 2021 set 1. छह jobs, अलग difficulty, और तीन computers, अलग speed. सबसे fast computer को सबसे tough job, और सबसे slow को सबसे easy job. और हर computer को कम से कम एक job. कितने तरीके? Pause कीजिए।''', 3, maxh=330)
beat(p, '''दो jobs fixed हो गईं, बची चार jobs. हर job के तीन choices, 3 to the 4, 81. Fastest और slowest के पास पहले से एक job है। सिर्फ middle computer खाली रह सकता है।''',
     T(n, 'toughest → fastest,  easiest → slowest   (fixed)', size=32, color='blue'),
     T(n + 1, 'other 4 jobs:  3 choices each   →   3⁴ = 81', size=32, color='blue'))
beat(p, '''तो उल्टा गिनो: middle को कोई job न मिले, यानी चारों jobs बाकी दो में: 2 to the 4, 16. Answer: 81 minus 16, 65.''',
     T(n + 2, 'only the middle computer can end up empty:  2⁴ = 16 ways', size=32, color='red'),
     *Ans(n + 4, 'Answer: 81 − 16 = 65'),
     Stamp(1500, 120, 'NAT', rot=-6))

p = page('Derangements', 3)
beat(p, '''Derangement: ऐसा arrangement जिसमें कोई भी चीज़ अपनी original जगह पर न हो। जैसे पाँच letters, पाँच envelopes, और कोई letter सही envelope में नहीं।''',
     T(0, 'Derangement:  NOTHING stays in its original place', size=36, font='bold', color='black'))
beat(p, '''Formula inclusion-exclusion से आता है: D n बराबर n factorial into, 1 minus 1 by 1 factorial plus 1 by 2 factorial minus, ऐसे। पहली values याद रखिए: 0, 1, 2, 9, 44.''',
     T(2, 'Dₙ = n! (1 − 1/1! + 1/2! − 1/3! + ... ± 1/n!)', size=34, color='blue'),
     Tab(180, L(3) + 10, [200] + [130] * 5, 56, [['n', '1', '2', '3', '4', '5'], ['Dₙ', '0', '1', '2', '9', '44']],
         color='blue', size=31, fills={(0, c): 'sky' for c in range(6)}, colors={(1, c): 'red' for c in range(1, 6)}),
     T(7, 'also:  Dₙ = (n − 1)(Dₙ₋₁ + Dₙ₋₂)', size=31, color='blue'))
beat(p, '''लेकिन जब letters repeat हों, तो formula काम नहीं करता। तब cases में तोड़ो: पहले repeated letters को उनकी allowed जगहों पर बिठाओ, फिर बाकी गिनो।''',
     T(9, 'Repeated letters?  The formula fails.', size=33, font='bold', color='red'),
     T(10, 'Place the repeated letters first (allowed spots only), then count the rest.', size=31, color='red'),
     Stamp(1500, 120, 'DERANGE', rot=-6))

# ---------------------------------------------------------------- PYQ 17
p, n = qinline(17, 'GATE 2020, Q52 · 2 marks', 'CS-2020-Q52.png', '''GATE 2020, दो marks. LILAC के letters के permutations, जिनमें कोई letter अपनी original position पर न हो। दोनों L एक जैसे हैं। Pause कीजिए।''', 3, maxh=120)
beat(p, '''Positions: 1 L, 2 I, 3 L, 4 A, 5 C. दोनों L, positions 1 और 3 पर नहीं जा सकते। तो L सिर्फ 2, 4, 5 में से दो जगह: 3 तरीके।''',
     Tab(180, L(n) - 30, [120] * 5, 54, [['1', '2', '3', '4', '5'], ['L', 'I', 'L', 'A', 'C']], color='blue', size=31, fills={(0, c): 'sky' for c in range(5)}),
     T(n + 3, "The two L's go to 2 of {2, 4, 5}:   3 ways", size=32, color='blue'))
beat(p, '''हर case में बाकी तीन positions पर I, A, C जाते हैं, और सिर्फ एक letter की original position बची होती है, वो वहाँ नहीं जा सकता। जैसे L 2 और 4 पर हों, तो 1, 3, 5 बचे, और C, 5 पर नहीं जा सकता: 3 factorial minus 2 factorial, 4. हर case में 4, तो 3 into 4, 12.''',
     T(n + 4, "e.g. L's at {2, 4}:  I, A, C go to {1, 3, 5};  only C is banned from 5", size=31, color='blue'),
     T(n + 5, '→  3! − 2! = 4 ways.   Same 4 in every case.', size=31, color='blue'),
     *Ans(n + 7, 'Answer: 3 × 4 = 12'),
     Stamp(1500, 120, '2 MARKS', rot=-6))
