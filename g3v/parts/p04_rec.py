# ===================================================================================== PART 4: RECURRENCES & INDUCTION
chapter(4, 'Part four: recurrences, और साथ में induction. छह PYQs.')

p = page('Building a Recurrence', 4)
beat(p, '''Recurrence: sequence का हर term, पिछले terms से define होता है, और साथ में starting values. Recurrence बनाने की trick: हमेशा last step को देखो। Last bit, last element, या last move.''',
     T(0, 'Recurrence = aₙ written using earlier terms  +  starting values', size=33, font='bold', color='black'),
     T(1, 'Trick: split by the LAST step  (last bit, last element, last move)', size=33, color='red'))
beat(p, '''Example: n सीढ़ियाँ, एक बार में 1 या 2 step. Last move 1 step था, तो पहले n minus 1 तक पहुँचे: s n minus 1 तरीके। Last move 2 step था, तो n minus 2 तक: s n minus 2 तरीके। तो s n बराबर s n minus 1 plus s n minus 2.''',
     T(3, 'e.g.  n stairs, 1 or 2 steps at a time:', size=33, color='blue'),
     T(4, 'last move 1 step  →  sₙ₋₁ ways        last move 2 steps  →  sₙ₋₂ ways', size=32, color='blue'),
     T(5, 'sₙ = sₙ₋₁ + sₙ₋₂      s₁ = 1,  s₂ = 2', size=36, font='bold', color='green'))
beat(p, '''यह Fibonacci की shape है: हर term, पिछले दो का sum. Values: 1, 1, 2, 3, 5, 8, 13, 21, 34, 55. GATE में यह बार बार आता है, तो इसे पहचानना सीखिए।''',
     T(7, 'Fibonacci shape:  1, 1, 2, 3, 5, 8, 13, 21, 34, 55, ...', size=34, font='bold', color='red'),
     T(8, '"each term = sum of the previous two" shows up again and again', size=31, color='blue'),
     Stamp(1500, 120, 'LAST STEP', rot=-6))

# ---------------------------------------------------------------- PYQ 18
p, n = qinline(18, 'GATE 2016 Set 1, Q12 · 1 mark', 'CS-2016-S1-Q12.png', '''GATE 2016 set 1. a n: n-bit strings जिनमें दो consecutive ones नहीं हैं। Recurrence कौन सा है? Pause कीजिए।''', 4, maxh=330)
beat(p, '''Last bit देखो। Last bit zero है: पहले n minus 1 bits कोई भी valid string, a n minus 1. Last bit one है: तो उससे पहले zero ही होगा, यानी string 0 1 पर खत्म, और पहले n minus 2 bits valid: a n minus 2. Answer B.''',
     T(n, 'ends in 0:   ...0   →   any valid (n−1)-bit string   →   aₙ₋₁', size=32, color='blue'),
     T(n + 1, 'ends in 1:   ...01  →   any valid (n−2)-bit string   →   aₙ₋₂', size=32, color='blue'),
     *Ans(n + 3, 'Answer (B):  aₙ = aₙ₋₁ + aₙ₋₂'),
     Stamp(1500, 120, '1 MARK', rot=-6))

# ---------------------------------------------------------------- PYQ 19
p, n = qinline(19, 'GATE 2026 Set 1, Q57 · 2 marks', 'CS-2026-S1-Q57.png', '''GATE 2026 set 1, दो marks. G, 8 vertices का एक path है। Matchings कितनी हैं? Matching मतलब edges का set जिसमें कोई दो edges common vertex share न करें। Empty set भी matching है। Pause कीजिए।''', 4, maxh=150)
PX = [330 + 160 * i for i in range(8)]; PY = L(n) + 20
beat(p, '''यह graph का question दिखता है, लेकिन असल में recurrence है। M n: n vertices वाले path में matchings. Last vertex देखो: matched नहीं है, तो बाकी n minus 1 का path: M n minus 1. Matched है, तो अपने neighbour के साथ, दोनों हट गए: M n minus 2.''',
     *[Ln([(PX[i] + 22, PY), (PX[i + 1] - 22, PY)], 'blue', 3) for i in range(7)],
     *[Node((x, PY), str(i + 1), 'blue', r=22, size=24) for i, x in enumerate(PX)],
     T(n + 2, 'last vertex unmatched  →  Mₙ₋₁        matched to its neighbour  →  Mₙ₋₂', size=31, color='blue'),
     T(n + 3, 'Mₙ = Mₙ₋₁ + Mₙ₋₂      M₁ = 1 (empty),   M₂ = 2 (empty, or the one edge)', size=31, font='bold', color='black'))
beat(p, '''Fibonacci! 1, 2, 3, 5, 8, 13, 21, 34. आठवाँ term 34. Answer 34.''',
     T(n + 5, 'M₁..M₈:   1, 2, 3, 5, 8, 13, 21, 34', size=36, font='bold', color='green'),
     *Ans(n + 7, 'Answer: 34'),
     Stamp(1500, 120, 'FIBONACCI', rot=-6))

p = page('Solving Recurrences', 4)
beat(p, '''Solve करने के दो तरीके। पहला unrolling: अगर a n बराबर a n minus 1 plus कुछ g of n, तो बस सब जोड़ दो: a n बराबर a 1 plus g 2 से g n तक का sum. ये sum formulas याद रखिए।''',
     T(0, 'Unrolling:   aₙ = aₙ₋₁ + g(n)   ⇒   aₙ = a₁ + g(2) + g(3) + ... + g(n)', size=32, font='bold', color='black'),
     T(1, 'Σk = n(n+1)/2          Σk² = n(n+1)(2n+1)/6          1 + r + ... + rⁿ = (rⁿ⁺¹ − 1)/(r − 1)', size=29, color='blue'))
beat(p, '''दूसरा, linear recurrence के लिए characteristic equation. a n बराबर c1 a n minus 1 plus c2 a n minus 2: r square बराबर c1 r plus c2 solve करो। Roots अलग हों, तो a n बराबर A r1 to the n plus B r2 to the n. Root repeat हो, तो A plus B n, into r to the n. A और B starting values से निकालो।''',
     T(3, 'aₙ = c₁aₙ₋₁ + c₂aₙ₋₂   →   r² = c₁r + c₂', size=33, font='bold', color='black'),
     T(4, 'two roots r₁ ≠ r₂:   aₙ = A·r₁ⁿ + B·r₂ⁿ          repeated root r:   aₙ = (A + Bn)·rⁿ', size=30, color='blue'),
     T(5, 'find A, B from the starting values', size=30, color='blue'))
beat(p, '''Fibonacci type के लिए: r square बराबर r plus 1, roots 1 plus root 5 by 2, और 1 minus root 5 by 2. इनका sum 1 है, और product minus 1. यह दो facts options check करने में बहुत काम आते हैं।''',
     T(7, 'Fibonacci type:   r² = r + 1   →   φ = (1 + √5)/2,   ψ = (1 − √5)/2', size=32, color='blue'),
     T(8, 'φ + ψ = 1        φ · ψ = −1', size=36, font='bold', color='red'))
beat(p, '''और अगर recurrence f of 2n जैसी हो, तो small values निकालो, या number को binary में लिखकर pattern देखो।''',
     T(10, 'f(2n), f(2n+1) type?   compute small values, or think in BINARY', size=32, font='bold', color='green'),
     Stamp(1500, 120, 'SOLVE', rot=-6))

# ---------------------------------------------------------------- PYQ 20
p, n = qinline(20, 'GATE 2016 Set 1, Q37 · 2 marks', 'CS-2016-S1-Q37.png', '''GATE 2016 set 1, दो marks. a 1 बराबर 8, और a n बराबर 6 n square plus 2n plus a n minus 1. a 99 बराबर K into 10 to the 4. K कितना है? Pause कीजिए।''', 4, maxh=110)
beat(p, '''Unroll करो। ध्यान दीजिए, n बराबर 1 पर 6 plus 2, 8 होता है, जो a 1 ही है। तो a n बराबर, 1 से n तक, 6 k square plus 2 k का sum.''',
     T(n, 'n = 1:  6·1² + 2·1 = 8 = a₁   ⇒   aₙ = Σₖ₌₁ⁿ (6k² + 2k)', size=33, color='blue'))
beat(p, '''6 into sum k square, n into n plus 1 into 2n plus 1. 2 into sum k, n into n plus 1. जोड़ो: n into n plus 1, into 2n plus 2, यानी 2n into n plus 1 का square. n बराबर 99: 2 into 99 into 100 square, 19 लाख 80 हज़ार, यानी 198 into 10 to the 4. K बराबर 198.''',
     T(n + 1, '= n(n+1)(2n+1) + n(n+1)  =  n(n+1)(2n+2)  =  2n(n+1)²', size=33, color='blue'),
     T(n + 2, 'a₉₉ = 2 · 99 · 100² = 1,980,000 = 198 × 10⁴', size=34, font='bold', color='green'),
     *Ans(n + 4, 'Answer: K = 198'),
     Stamp(1500, 120, 'UNROLL', rot=-6))

# ---------------------------------------------------------------- PYQ 21
qpage(21, 'GATE 2023, Q15 · 1 mark', 'CS-2023-Q15.png', '''GATE 2023. Lucas sequence: L n बराबर L n minus 1 plus L n minus 2, L 1 बराबर 1, L 2 बराबर 3. कौन सा closed form सही है? Pause कीजिए।''', 4, maxh=760, x=180)
p = page('PYQ 21 · Solution', 4)
beat(p, '''Recurrence Fibonacci type है, तो roots phi और psi, यानी 1 plus root 5 by 2, और 1 minus root 5 by 2. B और C में 1 minus root 5 by 3 है, जो root ही नहीं, तो बाहर।''',
     T(0, 'Same recurrence as Fibonacci   →   Lₙ = A·φⁿ + B·ψⁿ', size=33, color='blue'),
     T(1, '(B), (C) use (1 − √5)/3, which is not a root   ✗', size=33, color='red'))
beat(p, '''A check करो, यानी A और B दोनों 1. L 1 बराबर phi plus psi, यानी 1. सही। L 2 बराबर phi square plus psi square, यानी sum का square minus 2 product: 1 plus 2, बराबर 3. सही। D में L 1 बराबर phi minus psi, यानी root 5, गलत। Answer A.''',
     T(3, '(A):   L₁ = φ + ψ = 1   ✓        L₂ = φ² + ψ² = (φ + ψ)² − 2φψ = 1 + 2 = 3   ✓', size=31, color='green'),
     T(4, '(D):   L₁ = φ − ψ = √5 ≠ 1   ✗', size=31, color='red'),
     *Ans(6, 'Answer: (A)'),
     Stamp(1500, 120, '1 MARK', rot=-6))

# ---------------------------------------------------------------- PYQ 22
qpage(22, 'GATE 2022, Q51 · 2 marks', 'CS-2022-Q51.png', '''GATE 2022, दो marks. f of 1 बराबर 1. f of 2n बराबर 2 f of n minus 1, और f of 2n plus 1 बराबर 2 f of n plus 1. कौन से statements सही हैं? Pause कीजिए।''', 4, maxh=740, x=180)
p = page('PYQ 22 · Solution', 4)
beat(p, '''Binary में सोचो। n को binary में लिखो। Leading 1 से start करो, value 1. हर अगले bit पर: bit 1 हो तो double plus 1, bit 0 हो तो double minus 1.''',
     T(0, 'Write n in binary. Start with 1 for the leading bit; then for each next bit:', size=32, color='blue'),
     T(1, 'bit 1  →  2f + 1          bit 0  →  2f − 1', size=36, font='bold', color='black'))
beat(p, '''A: 2 to the n minus 1, सारे ones: 1, 3, 7, ऐसे, 2 to the n minus 1. सही। B: 2 to the n, एक 1 फिर सारे zeros: 1, 1, 1, हमेशा 1. सही।''',
     T(3, '(A)  2ⁿ − 1 = 111...1:   1 → 3 → 7 → ... → 2ⁿ − 1   ✓', size=32, color='green'),
     T(4, '(B)  2ⁿ = 100...0:   1 → 1 → 1 → ... → 1   ✓', size=32, color='green'))
beat(p, '''C: 5 into 2 to the n, यानी 1 0 1 फिर n zeros. 1 0 1 से 1, 1, 3. फिर हर zero: 3, 5, 9, 17, यानी 2 to the k plus 1. n zeros के बाद 2 to the n plus 1, plus 1. सही। D: 2 to the n plus 1, यानी 1, zeros, फिर 1: 1, 1, फिर 3. Answer 3, जो 2 to the n plus 1 नहीं। गलत। Answer: A, B, C.''',
     T(6, '(C)  5·2ⁿ = 101 then n zeros:   1 → 1 → 3,  then 3 → 5 → 9 → 17 ...  →  2ⁿ⁺¹ + 1   ✓', size=30, color='green'),
     T(7, '(D)  2ⁿ + 1 = 100...01:   1 → 1 → ... → 1 → 3   ≠ 2ⁿ + 1   ✗', size=30, color='red'),
     *Ans(9, 'Answer: (A), (B), (C)'),
     Stamp(1500, 120, 'BINARY', rot=-6))

p = page('Mathematical Induction', 4)
beat(p, '''Induction से prove करते हैं कि P of n, हर n के लिए सच है। दो steps. Base case: P of starting value सच है। Inductive step: अगर P of k सच है, तो P of k plus 1 भी सच है। Dominoes की तरह: पहला गिरा, और हर domino अगले को गिराता है, तो सारे गिरेंगे।''',
     T(0, 'To prove P(n) for all n ≥ n₀:', size=34, font='bold', color='black'),
     *Bul(1, 'Base case:   P(n₀) is true', size=32),
     *Bul(2, 'Step:   P(k)  ⇒  P(k + 1)   for every k ≥ n₀', size=32),
     T(3, 'Dominoes: the first falls, and each one knocks over the next', size=31, color='green'))
beat(p, '''Example: 1 plus 2 plus up to n, बराबर n into n plus 1 by 2. Base: n बराबर 1, दोनों तरफ 1. Step: k तक सच है, तो k plus 1 जोड़ो: k into k plus 1 by 2, plus k plus 1, बराबर k plus 1 into k plus 2 by 2. Done.''',
     T(5, 'e.g.  1 + 2 + ... + n = n(n+1)/2', size=32, color='blue'),
     T(6, 'base n = 1: 1 = 1   ✓      step:  k(k+1)/2 + (k+1) = (k+1)(k+2)/2   ✓', size=31, color='blue'))
beat(p, '''Traps: step ऊपर की तरफ जाना चाहिए, k से k plus 1. नीचे की तरफ जाने वाला step, 0 से शुरू करके, आगे कुछ prove नहीं करता। और base 1000 हो, तो सिर्फ 1000 और उसके बाद के n cover होते हैं।''',
     T(8, 'Traps:  a step that goes DOWN (k → k − 1) from 0 proves nothing about bigger n', size=31, color='red'),
     T(9, 'base at 1000  →  covers only n ≥ 1000', size=31, color='red'),
     Stamp(1500, 120, 'DOMINOES', rot=-6))

# ---------------------------------------------------------------- PYQ 23
qpage(23, 'GATE 2025 Set 2, Q15 · 1 mark', 'CS-2025-S2-Q15.png', '''GATE 2025 set 2. P of x, natural numbers पर कोई भी predicate. कौन सा statement हमेशा सच है? A: P of 0, और P of x से P of x plus 1. B: P of 0, और P of x से P of x minus 1. C: P of 1000, और नीचे की तरफ. D: P of 1000, और ऊपर की तरफ. Pause कीजिए।''', 4, maxh=640)
p = page('PYQ 23 · Solution', 4)
beat(p, '''A बिल्कुल induction है: base 0, step ऊपर की तरफ। तो सारे natural numbers cover. सही।''',
     T(0, '(A)  base P(0),  step x → x + 1   =  induction   ✓', size=33, color='green'))
beat(p, '''बाकी के counterexamples. D: P of x मतलब x कम से कम 1000. P of 1000 सच, step भी सच, लेकिन P of 5 गलत। C: P of x मतलब x ज़्यादा से ज़्यादा 1000: P of 1001 गलत। B: P of x मतलब x बराबर 0: P of 0 सच, step अपने आप सच, लेकिन P of 1 गलत। Answer A.''',
     T(2, '(D)  P(x): "x ≥ 1000"   →  base and step true,  but P(5) false   ✗', size=31, color='red'),
     T(3, '(C)  P(x): "x ≤ 1000"   →  base and step true,  but P(1001) false   ✗', size=31, color='red'),
     T(4, '(B)  P(x): "x = 0"   →  P(0) true, step never breaks,  but P(1) false   ✗', size=31, color='red'),
     *Ans(6, 'Answer: (A)'),
     Stamp(1500, 120, '1 MARK', rot=-6))
