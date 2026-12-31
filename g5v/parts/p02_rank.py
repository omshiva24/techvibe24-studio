# ===================================================================================== PART 2: RANK & LINEAR EQUATIONS
chapter(2, 'Part two: rank और linear equations. यह सबसे बड़ा part है, ग्यारह PYQs.')

p = page('Rank of a Matrix', 2)
beat(p, '''Rank: matrix में कितनी rows सच में अलग information देती हैं, यानी linearly independent rows की संख्या। जो row बाकी rows का combination हो, वो कुछ नया नहीं जोड़ती।''',
     T(0, 'rank(A) = number of linearly independent rows (= columns)', size=33, font='bold', color='black'),
     T(1, 'a row that is a combination of other rows adds nothing new', size=31, color='blue'))
beat(p, '''Rank निकालने का तरीका: row operations से echelon form बनाओ, और non-zero rows गिनो। Example: तीसरी row, पहली दो का sum है, तो वो zero बन जाती है, और rank 2.''',
     *Mat(220, L(3) - 36, [['1', '2', '3'], ['2', '4', '7'], ['3', '6', '10']], cw=90),
     Arr(520, L(4) - 10, 660, L(4) - 10, 'black', label='R3 − R1 − R2'),
     *Mat(700, L(3) - 36, [['1', '2', '3'], ['2', '4', '7'], ['0', '0', '0']], cw=90, colors={(2, 0): 'red', (2, 1): 'red', (2, 2): 'red'}),
     T(4, 'rank = 2', x=1040, size=38, font='bold', color='green'))
beat(p, '''याद रखने वाले rules: m by n matrix की rank, m और n में से छोटे से ज़्यादा नहीं। rank of AB, दोनों ranks में से छोटी से ज़्यादा नहीं। और rank of A plus B, दोनों ranks के sum से ज़्यादा नहीं। एक ध्यान देने वाली बात: rank of AB, rank A into rank B नहीं होता।''',
     T(7, 'rank(A) ≤ min(m, n)         rank(AB) ≤ min(rank A, rank B)', size=32, color='blue'),
     T(8, 'rank(A + B) ≤ rank A + rank B', size=32, color='blue'),
     T(9, 'NOT a rule:  rank(AB) = rank A · rank B', size=32, font='bold', color='red'),
     Stamp(1500, 120, 'RANK', rot=-6))

# ---------------------------------------------------------------- PYQ 8
p, n = qinline(8, 'GATE 2017 Set 2, Q32 · 1 mark', 'CS-2017-S2-Q32.png', '''GATE 2017 set 2. P और Q दो 3 by 3 matrices हैं। P plus Q की rank? Pause कीजिए।''', 2, maxh=250)
beat(p, '''पहले add करो। P plus Q की rows: 0, minus 1, minus 2. फिर 8, 9, 10. फिर 8, 8, 8. अब देखो: दूसरी row minus तीसरी row, बराबर 0, 1, 2, यानी पहली row का minus. तीन rows में से एक dependent. Rank 2.''',
     *Mat(220, L(n) - 36, [['0', '−1', '−2'], ['8', '9', '10'], ['8', '8', '8']], cw=100, colors={(0, 0): 'red', (0, 1): 'red', (0, 2): 'red'}),
     T(n + 0, 'P + Q', x=560, size=32, font='bold', color='black'),
     T(n + 1, 'R2 − R3 = (0, 1, 2) = −R1', x=560, size=34, color='blue'),
     T(n + 2, '→ only 2 independent rows', x=560, size=34, color='blue'),
     *Ans(n + 4, 'Answer: 2'),
     Stamp(1500, 120, 'NAT', rot=-6))

# ---------------------------------------------------------------- PYQ 9
qpage(9, 'GATE 2020, Q37 · 2 marks', 'CS-2020-Q37.png', '''GATE 2020, दो marks. A और B, n by n matrices. चार statements: rank AB बराबर rank A into rank B. det AB बराबर det A into det B. rank A plus B, rank के sum से कम या बराबर. और det A plus B, det के sum से कम या बराबर. कौन सच? Pause कीजिए।''', 2, maxh=680)
p = page('PYQ 9 · Solution', 2)
beat(p, '''Statement one गलत: A और B दोनों identity लो, n by n. Rank AB बराबर n, लेकिन rank A into rank B, n square. Statement two सही, यह product rule है। Statement three सही, यह rank का rule है।''',
     T(0, 'I ✗   A = B = I:  rank(AB) = n,  but rank A · rank B = n²', size=32, color='red'),
     T(1, 'II ✓   det(AB) = det A · det B   (product rule)', size=32, color='green'),
     T(2, 'III ✓   rank(A + B) ≤ rank A + rank B', size=32, color='green'))
beat(p, '''Statement four गलत: A और B, दोनों 2 by 2 identity. A plus B बराबर 2I, जिसका det 4. लेकिन det A plus det B, सिर्फ 2. चार, दो से छोटा नहीं। तो सिर्फ two और three सही। Answer C.''',
     T(4, 'IV ✗   A = B = I₂:  det(2I) = 4,  but det A + det B = 2', size=32, color='red'),
     *Ans(6, 'Answer (C): II and III only'),
     Stamp(1500, 120, '2 MARKS', rot=-6))

p = page('Null Space & Rank–Nullity', 2)
beat(p, '''Null space: वो सारे vectors x, जिनके लिए A x बराबर zero. Zero vector हमेशा इसमें होता है। Null space की dimension को nullity कहते हैं।''',
     T(0, 'Null space of A = all x with Ax = 0      (x = 0 is always there)', size=32, font='bold', color='black'),
     T(1, 'nullity(A) = dimension of the null space', size=32, color='blue'))
beat(p, '''अब सबसे useful theorem, rank-nullity: rank plus nullity, बराबर columns की संख्या। Columns यानी unknowns. Rank बताती है कितने unknowns fix हैं, और nullity बताती है कितने free हैं।''',
     Box(180, L(3) - 50, 1100, 80, None, 'red', fill='yellow'),
     T(3, 'rank(A) + nullity(A) = n  (number of columns)', x=220, size=38, font='bold', color='red'),
     T(5, 'rank = how many unknowns are fixed,   nullity = how many are free', size=31, color='blue'))
beat(p, '''दो बातें और: अगर null space में एक non-zero vector v है, तो 2v, 3v, सब इसमें हैं, यानी infinitely many. और square matrix के लिए non-zero null vector का मतलब: det zero, matrix singular.''',
     T(7, 'v in null space  ⇒  2v, 3v, ... too   (infinitely many vectors)', size=31, color='blue'),
     T(8, 'square A with a non-zero null vector  ⇒  det A = 0  (singular)', size=31, font='bold', color='black'),
     Stamp(1500, 120, 'THEOREM', rot=-6))

# ---------------------------------------------------------------- PYQ 10
p, n = qinline(10, 'GATE 2021 Set 2, Q34 · 1 mark', 'CS-2021-S2-Q34.png', '''GATE 2021 set 2. P एक 4 by 5 matrix है, और P x बराबर zero का हर solution, 2 5 4 3 1 का multiple है। P की rank? Pause कीजिए।''', 2, maxh=160)
beat(p, '''हर solution एक ही vector का multiple है, मतलब null space one-dimensional, nullity 1. Columns पाँच। Rank-nullity: rank बराबर 5 minus 1, चार।''',
     T(n, 'every solution = multiple of ONE vector   ⇒   nullity = 1', size=34, color='blue'),
     T(n + 1, 'rank = columns − nullity = 5 − 1 = 4', size=36, font='bold', color='green'),
     *Ans(n + 3, 'Answer: 4'),
     Stamp(1500, 120, 'NAT', rot=-6))

# ---------------------------------------------------------------- PYQ 11
qpage(11, 'GATE 2026 Set 1, Q20 · 1 mark', 'CS-2026-S1-Q20.png', '''GATE 2026 set 1, MSQ. M एक n by n matrix है, और vector 0, 1, 0, ..., 0, M के null space में है। कौन से options हमेशा सही हैं? Pause कीजिए।''', 2, maxh=680)
p = page('PYQ 11 · Solution', 2)
beat(p, '''Null space में non-zero vector है, तो M singular है: det zero. Option B सही, और A गलत। Option D: यह vector v, और 2v, दोनों non-zero, दोनों null space में। तो कम से कम दो non-zero vectors. D सही।''',
     T(0, 'non-zero vector e₂ with Me₂ = 0   ⇒   M is singular', size=33, color='blue'),
     T(1, '(B) ✓  det M = 0          (A) ✗', size=33, color='green'),
     T(2, '(D) ✓  e₂ and 2e₂ are both non-zero and in the null space', size=33, color='green'))
beat(p, '''Option C, rank 1, ज़रूरी नहीं। Nullity कम से कम 1 है, तो rank, n minus 1 तक हो सकती है। जैसे n बराबर 3, M में बस दूसरा column zero, बाकी identity जैसा: rank 2. Answer: B और D.''',
     T(4, '(C) ✗  rank can be up to n − 1   (e.g. I with column 2 set to 0:  rank n − 1)', size=31, color='red'),
     *Ans(6, 'Answer: (B), (D)'),
     Stamp(1500, 120, 'MSQ', rot=-6))

# ---------------------------------------------------------------- PYQ 12
qpage(12, 'GATE 2024 Set 1, Q49 · 2 marks', 'CS-2024-S1-Q49.png', '''GATE 2024 set 1, दो marks. A एक n by m matrix है, जहाँ m बड़ा है n से। A x बराबर zero के बारे में कौन से statements सही हैं? ध्यान दीजिए, x में m unknowns हैं। Pause कीजिए।''', 2, maxh=680)
p = page('PYQ 12 · Solution', 2)
beat(p, '''Unknowns m हैं, और rank, n से ज़्यादा नहीं। तो nullity बराबर m minus rank, जो कम से कम m minus n है। इसलिए कम से कम m minus n independent solutions हमेशा मिलेंगे। Option A सही।''',
     T(0, 'unknowns = m,   rank ≤ n   ⇒   nullity = m − rank ≥ m − n', size=33, color='blue'),
     T(1, '(A) ✓  at least m − n independent solutions', size=33, color='green'))
beat(p, '''B गलत: nullity, m minus n से ज़्यादा भी हो सकती है, जैसे A zero matrix हो तो nullity m. तब m minus n vectors से सारे solutions नहीं बनेंगे। C गलत: A बराबर 1 1, n बराबर 1, m बराबर 2. Solutions t, minus t. कोई non-zero solution ऐसा नहीं जिसमें एक zero हो।''',
     T(3, '(B) ✗  A = 0:  nullity = m > m − n, so m − n vectors are not enough', size=31, color='red'),
     T(4, '(C) ✗  A = [1 1] (n = 1, m = 2):  solutions (t, −t) — no zero entry', size=31, color='red'))
beat(p, '''D गलत: A की rows 1 0 0 और 0 1 0. Solutions सिर्फ 0, 0, t. एक ही non-zero variable, n यानी दो नहीं। Answer: सिर्फ A.''',
     T(6, '(D) ✗  A = [1 0 0; 0 1 0]:  solutions (0, 0, t) — only 1 non-zero, not n = 2', size=31, color='red'),
     *Ans(8, 'Answer: (A) only'),
     Stamp(1500, 120, 'MSQ', rot=-6))

p = page('When Does Ax = b Have a Solution?', 2)
beat(p, '''अब Ax बराबर b. Augmented matrix बनाओ: A के साथ b का column जोड़ दो। अगर rank of A, augmented की rank से छोटी, तो कोई solution नहीं, system inconsistent.''',
     Tab(180, 208, [560, 980], 58, [['Condition  (n unknowns)', 'Solutions'],
         ['rank A < rank [A | b]', 'NO solution  (inconsistent)'],
         ['rank A = rank [A | b] = n', 'exactly ONE solution'],
         ['rank A = rank [A | b] < n', 'INFINITELY many  (n − rank free variables)']],
         color='blue', size=30, fills={(0, 0): 'sky', (0, 1): 'sky'}, colors={(1, 1): 'red', (2, 1): 'green', (3, 1): 'blue'}))
beat(p, '''अगर दोनों ranks बराबर हैं, और rank बराबर unknowns, तो एक ही solution. Rank, unknowns से कम हो, तो infinitely many. Linear system के solutions या zero होंगे, या एक, या infinite. Finitely many, जैसे दो या तीन, कभी नहीं।''',
     T(6, 'A linear system has 0, 1 or ∞ solutions — never exactly 2 or 3', size=33, font='bold', color='red'))
beat(p, '''Square system के लिए shortcut: det zero नहीं, तो unique solution. Det zero हो, तो या कोई solution नहीं, या infinite. और homogeneous system, A x बराबर zero, का x बराबर zero solution हमेशा होता है, वो कभी inconsistent नहीं होता।''',
     T(8, 'square A:  det A ≠ 0  ⇒  unique;    det A = 0  ⇒  none or infinitely many', size=31, color='blue'),
     T(9, 'Ax = 0 always has x = 0   →   never inconsistent', size=31, color='blue'),
     Stamp(1500, 120, 'MEMORISE', rot=-6))

# ---------------------------------------------------------------- PYQ 13
qpage(13, 'GATE 2016 Set 2, Q14 · 1 mark', 'CS-2016-S2-Q14.png', '''GATE 2016 set 2. m equations, n variables. तीन statements: m छोटा n से, तो हर system का solution है। m बड़ा n से, तो किसी का solution नहीं। और m बराबर n, तो कोई system है जिसका solution है। Pause कीजिए।''', 2, maxh=600)
p = page('PYQ 13 · Solution', 2)
beat(p, '''Statement one गलत: x plus y plus z बराबर 1, और x plus y plus z बराबर 2. दो equations, तीन variables, फिर भी कोई solution नहीं। Statement two गलत: homogeneous system, सब equations बराबर zero, का solution zero हमेशा है, चाहे equations कितनी भी हों।''',
     T(0, 'I ✗   x + y + z = 1  and  x + y + z = 2:  m = 2 < n = 3, no solution', size=31, color='red'),
     T(1, 'II ✗  any homogeneous system (all = 0) has x = 0, even if m > n', size=31, color='red'))
beat(p, '''Statement three सही: m बराबर n, कम से कम एक system तो है जिसका solution है, जैसे homogeneous system. तो सिर्फ three सही। Answer C.''',
     T(3, 'III ✓  e.g. Ax = 0 with square A  has x = 0', size=31, color='green'),
     *Ans(5, 'Answer (C): only III'),
     Stamp(1500, 120, '1 MARK', rot=-6))

# ---------------------------------------------------------------- PYQ 14
qpage(14, 'GATE 2017 Set 1, Q13 · 1 mark', 'CS-2017-S1-Q13.png', '''GATE 2017 set 1. c 1 से c n, सब zero नहीं, और sum c i a i बराबर zero, जहाँ a i, A के columns हैं। और b, सारे columns का sum है। Ax बराबर b के कितने solutions? Pause कीजिए।''', 2, maxh=640)
p = page('PYQ 14 · Solution', 2)
beat(p, '''दो observations. पहला: columns का एक non-trivial combination zero है, यानी columns dependent, A singular, rank n से कम। दूसरा: b बराबर सारे columns का sum, यानी x बराबर all-ones vector, एक solution है। System consistent है।''',
     T(0, '1)  Σ cᵢaᵢ = 0 with some cᵢ ≠ 0   ⇒   columns dependent,  rank A < n', size=32, color='blue'),
     T(1, '2)  b = a₁ + ... + aₙ   ⇒   x = (1, 1, ..., 1) is a solution', size=32, color='blue'))
beat(p, '''Consistent भी, और rank, n से कम: तो infinitely many solutions. असल में, all-ones vector plus t times c, हर t के लिए solution है। Answer C. और D, finitely many, linear system में कभी नहीं।''',
     T(3, 'consistent + rank < n   ⇒   infinitely many:   x = J + t·c  for every t', size=32, font='bold', color='green'),
     *Ans(5, 'Answer (C): infinitely many'),
     Stamp(1500, 120, '1 MARK', rot=-6))

# ---------------------------------------------------------------- PYQ 15
qpage(15, 'GATE 2025 Set 1, Q23 · 1 mark', 'CS-2025-S1-Q23.png', '''GATE 2025 set 1, MSQ. x plus k y बराबर 1, और k x plus y बराबर minus 1. k की values के हिसाब से कौन से options सही हैं? Pause कीजिए।''', 2, maxh=700, x=180)
p = page('PYQ 15 · Solution', 2)
beat(p, '''Determinant: 1 into 1 minus k into k, यानी 1 minus k square. k plus minus 1 को छोड़कर हर k पर unique solution. तो unique solution वाली values infinite हैं, C गलत।''',
     T(0, 'det [1 k; k 1] = 1 − k²   ⇒   unique solution for every k ≠ ±1', size=33, color='blue'),
     T(1, '(C) ✗  infinitely many k give exactly one solution', size=32, color='red'))
beat(p, '''अब बचे दो cases. k बराबर 1: x plus y बराबर 1, और x plus y बराबर minus 1. Contradiction, कोई solution नहीं। k बराबर minus 1: x minus y बराबर 1, और minus x plus y बराबर minus 1, यह वही equation है। Infinite solutions.''',
     T(3, 'k = 1:     x + y = 1,   x + y = −1         →  no solution', size=32, color='blue'),
     T(4, 'k = −1:   x − y = 1,   −x + y = −1       →  same line, infinitely many', size=32, color='blue'))
beat(p, '''तो no solution के लिए exactly एक value, k बराबर 1: A सही, B गलत। Infinite solutions के लिए exactly एक value, k बराबर minus 1: D सही। Answer: A और D.''',
     T(6, '(A) ✓  only k = 1        (B) ✗        (D) ✓  only k = −1', size=33, color='green'),
     *Ans(8, 'Answer: (A), (D)'),
     Stamp(1500, 120, 'MSQ', rot=-6))

# ---------------------------------------------------------------- PYQ 16
p, n = qinline(16, 'GATE 2026 Set 2, Q31 · 1 mark', 'CS-2026-S2-Q31.png', '''GATE 2026 set 2. a x plus y बराबर b, और 16 x plus a y बराबर 24. Multiple solutions हैं। a into b? Pause कीजिए।''', 2, maxh=330)
beat(p, '''दो lines के infinitely many solutions तभी, जब दोनों same line हों: coefficients और constants, सब same ratio में। a by 16, बराबर 1 by a, बराबर b by 24. पहले से a square बराबर 16, a plus minus 4. फिर b बराबर 24 by a. तो a into b, हमेशा 24.''',
     T(n, 'two lines, infinitely many solutions  ⇔  same line:   a/16 = 1/a = b/24', size=32, color='blue'),
     T(n + 1, 'a² = 16  ⇒  a = ±4;     b = 24/a   ⇒   ab = 24', size=34, font='bold', color='green'),
     T(n + 2, '(a = 4, b = 6)  or  (a = −4, b = −6):   both give 24', size=31, color='blue'),
     *Ans(n + 4, 'Answer: 24'),
     Stamp(1500, 120, 'NAT', rot=-6))

p = page('Vectors, Dot Product, Orthogonality', 2)
beat(p, '''Vectors की बात। Dot product: matching entries का product, फिर sum. Norm यानी length: खुद के साथ dot product का square root. और dot product, length into length into cos theta भी है।''',
     T(0, 'u · v = u₁v₁ + u₂v₂ + ... + uₙvₙ        ‖u‖ = √(u · u)', size=32, font='bold', color='black'),
     T(1, 'u · v = ‖u‖ ‖v‖ cos θ', size=32, color='blue'))
beat(p, '''Dot product zero, तो vectors orthogonal, यानी perpendicular. और key fact: mutually orthogonal non-zero vectors हमेशा linearly independent होते हैं। इसलिए n dimensions में ऐसे ज़्यादा से ज़्यादा n vectors.''',
     T(3, 'u · v = 0   ⇔   orthogonal (perpendicular)', size=32, color='blue'),
     T(4, 'mutually orthogonal non-zero vectors are independent  ⇒  at most n in Rⁿ', size=32, font='bold', color='red'))
beat(p, '''आखिरी trick: दो vectors के बीच का angle bisector. दोनों को unit vector बनाओ, यानी अपनी length से divide करो, और जोड़ दो। Rhombus का diagonal, angle को बराबर बाँटता है।''',
     T(6, 'angle bisector of u and v:   u/‖u‖ + v/‖v‖', size=32, font='bold', color='black'),
     T(7, '(two equal-length arrows → rhombus → the diagonal splits the angle equally)', size=29, color='blue'),
     Arr(1300, 900, 1550, 900, 'blue', label='u/‖u‖', ly=34), Arr(1300, 900, 1450, 700, 'green', label='v/‖v‖', lx=-70),
     Arr(1300, 900, 1700, 700, 'red', label='bisector', lx=50, ly=-20),
     Ln([(1550, 900), (1700, 700)], 'grey', 2), Ln([(1450, 700), (1700, 700)], 'grey', 2),
     Stamp(1500, 120, 'VECTORS', rot=-6))

# ---------------------------------------------------------------- PYQ 17
qpage(17, 'GATE 2021 Set 2, Q47 · 2 marks', 'CS-2021-S2-Q47.png', '''GATE 2021 set 2, दो marks. s of P, Q, यानी dot product. L, ten-dimensional non-zero vectors का set है, जिसमें हर distinct pair का dot product zero है। L का maximum size? Pause कीजिए।''', 2, maxh=700, x=180)
p = page('PYQ 17 · Solution', 2)
beat(p, '''s of P, Q असल में dot product है। तो L के vectors mutually orthogonal, और non-zero. ऐसे vectors independent होते हैं, और ten dimensions में 10 से ज़्यादा independent vectors नहीं हो सकते।''',
     T(0, 's(P, Q) = dot product   ⇒   L = mutually orthogonal non-zero vectors', size=32, color='blue'),
     T(1, '⇒ linearly independent   ⇒   at most 10 in R¹⁰', size=32, color='blue'))
beat(p, '''और 10 मिल भी जाते हैं: standard basis vectors e 1 से e 10. Answer: दस, option B. 11 या 100, impossible.''',
     T(3, '10 is reached:  e₁, e₂, ..., e₁₀', size=34, font='bold', color='green'),
     *Ans(5, 'Answer (B): 10'),
     Stamp(1500, 120, '2 MARKS', rot=-6))

# ---------------------------------------------------------------- PYQ 18
p, n = qinline(18, 'GATE 2017 Set 1, Q40 · 2 marks', 'CS-2017-S1-Q40.png', '''GATE 2017 set 1, दो marks. u और v, R 2 में vectors, और u की length, v की length की दोगुनी। alpha क्या हो कि w बराबर u plus alpha v, u और v के बीच का angle bisect करे? Pause कीजिए।''', 2, maxh=280)
beat(p, '''Bisector, u by length of u, plus v by length of v. Length of u बराबर 2 times length of v. तो यह u by 2 length v, plus v by length v. पूरे को 2 length v से multiply करो: u plus 2v. तो alpha बराबर 2. Answer A.''',
     T(n, 'bisector ∝ u/‖u‖ + v/‖v‖ = u/(2‖v‖) + v/‖v‖', size=33, color='blue'),
     T(n + 1, '× 2‖v‖   ⇒   u + 2v      ⇒   α = 2', size=36, font='bold', color='green'),
     *Ans(n + 3, 'Answer (A): α = 2'),
     Stamp(1500, 120, '2 MARKS', rot=-6))
