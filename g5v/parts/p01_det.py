# ===================================================================================== PART 1: MATRICES & DETERMINANTS
chapter(1, 'Part one: matrices और determinants. सात PYQs, और सब कुछ rules से।')

p = page('Matrix Basics', 1)
beat(p, '''Matrix, numbers की rows और columns वाली table है। m rows और n columns हों, तो m by n matrix. Transpose में rows और columns आपस में बदल जाते हैं। अगर transpose बराबर matrix खुद, तो वह symmetric है।''',
     T(0, 'm × n matrix:  m rows,  n columns', size=33, font='bold', color='black'),
     T(1, 'Transpose Aᵀ:  rows ↔ columns        symmetric:  Aᵀ = A', size=31, color='blue'),
     T(2, '(AB)ᵀ = BᵀAᵀ   (order flips)', size=31, color='blue'))
beat(p, '''Trace: diagonal entries का sum. और एक important fact: trace of AB, बराबर trace of BA. यह तब भी सच है जब matrices square न हों, बस दोनों products defined होने चाहिए।''',
     T(4, 'Trace  tr(A) = sum of the diagonal entries', size=33, font='bold', color='black'),
     T(5, 'tr(AB) = tr(BA)    (even for non-square A, B, if both products exist)', size=31, color='red'),
     T(6, 'tr(A + B) = tr(A) + tr(B)', size=31, color='blue'))
beat(p, '''Inverse: A inverse वो matrix है, जिससे A into A inverse बराबर identity. और AB का inverse, B inverse into A inverse, order उल्टा, socks और shoes की तरह।''',
     T(8, 'Inverse:   A A⁻¹ = A⁻¹ A = I', size=33, font='bold', color='black'),
     T(9, '(AB)⁻¹ = B⁻¹A⁻¹        (Aᵀ)⁻¹ = (A⁻¹)ᵀ', size=31, color='blue'),
     Stamp(1500, 120, 'BASICS', rot=-6))

# ---------------------------------------------------------------- PYQ 1
qpage(1, 'GATE 2022, Q20 · 1 mark', 'CS-2022-Q20.png', '''पहला PYQ, GATE 2022. A, m by n, और B, n by m. C और D, n by n. Statement 1: trace AB बराबर trace BA. Statement 2: trace CD बराबर trace DC. कौन सही है? Pause कीजिए।''', 1, maxh=640)
p = page('PYQ 1 · Solution', 1)
beat(p, '''AB, m by m है, और BA, n by n. Size अलग, फिर भी trace same: trace AB, sum over i और j, a i j into b j i. A और B swap करो, वही double sum. तो दोनों statements सही। Answer C.''',
     T(0, 'AB is m × m,  BA is n × n  — different sizes, same trace:', size=32, color='blue'),
     T(1, 'tr(AB) = Σᵢ Σⱼ aᵢⱼ bⱼᵢ  =  tr(BA)', size=36, font='bold', color='blue'),
     T(2, 'square C, D: the same rule   →   both statements correct', size=32, color='green'),
     *Ans(4, 'Answer (C): both correct'),
     Stamp(1500, 120, '1 MARK', rot=-6))

p = page('Determinant Rules', 1)
beat(p, '''Determinant के rules, यही इस part का सबसे important page है। पहला: दो rows swap करो, तो determinant का sign बदल जाता है। दूसरा: एक row को k से multiply करो, तो determinant भी k गुना।''',
     Tab(180, 208, [760, 780], 56, [['Operation on the rows', 'Effect on det'],
         ['swap two rows', 'sign flips:  −det'],
         ['multiply ONE row by k', 'det × k']],
         color='blue', size=30, fills={(0, 0): 'sky', (0, 1): 'sky'}))
beat(p, '''इसलिए पूरी matrix को k से multiply करो, तो हर row k गुना, यानी det of kA, बराबर k to the n into det A, n by n matrix के लिए। तीसरा: किसी row में दूसरी row का multiple जोड़ो, तो कोई फ़र्क नहीं। और अगर rows dependent हों, जैसे दो rows equal, तो determinant zero.''',
     Tab(180, 208 + 56 * 3, [760, 780], 56, [['whole matrix × k  (n × n)', 'det(kA) = kⁿ · det(A)'],
         ['add a multiple of one row to another', 'no change'],
         ['dependent rows (e.g. two equal rows)', 'det = 0']],
         color='blue', size=30, hdr=False, colors={(0, 1): 'red'}))
beat(p, '''Product rules: det of AB, बराबर det A into det B. Transpose का det same. Inverse का det, 1 by det. Triangular matrix का det, diagonal का product. लेकिन ध्यान रहे: det of A plus B, बराबर det A plus det B नहीं होता।''',
     T(9, 'det(AB) = det A · det B      det(Aᵀ) = det A      det(A⁻¹) = 1 / det A', size=31, font='bold', color='black'),
     T(10, 'triangular matrix:  det = product of the diagonal', size=31, color='blue'),
     T(11, 'Trap:  det(A + B) ≠ det A + det B', size=33, font='bold', color='red'),
     Stamp(1500, 120, 'MEMORISE', rot=-6))

# ---------------------------------------------------------------- PYQ 2
qpage(2, 'GATE 2023, Q18 · 1 mark', 'CS-2023-Q18.png', '''GATE 2023. दो 4 by 4 matrices A और B. det A और det B के बारे में कौन सा सच है? Rows को ध्यान से compare कीजिए। Pause कीजिए।''', 1, maxh=760, x=180)
p = page('PYQ 2 · Solution', 1)
beat(p, '''B की rows देखो: पहली row, A की तीसरी row है। दूसरी, A की दूसरी। तीसरी, A की पहली। और चौथी, A की चौथी। मतलब B, A की rows 1 और 3 को swap करके बना है। एक swap, तो sign बदल जाता है। det B बराबर minus det A. Option C गलत, det A असल में minus 160 है। और D में product rule उल्टा लिखा है। Answer B.''',
     T(0, "B's rows = A's row 3, row 2, row 1, row 4", size=33, color='blue'),
     T(1, '→  rows 1 and 3 swapped:  ONE swap', size=33, color='blue'),
     T(2, '⇒   det(B) = −det(A)', size=38, font='bold', color='green'),
     T(3, '(C) ✗  det A = −160 ≠ 0        (D) ✗  det(AB) = det A · det B, not a sum', size=30, color='red'),
     *Ans(5, 'Answer (B)'),
     Stamp(1500, 120, '1 MARK', rot=-6))

# ---------------------------------------------------------------- PYQ 3
qpage(3, 'GATE 2024 Set 2, Q47 · 2 marks', 'CS-2024-S2-Q47.png', '''GATE 2024 set 2, दो marks. B, A की दो rows swap करके बना है। कौन से statements सही हैं? Determinant negative, invertible रहना, symmetric रहना, या trace zero रहना? Pause कीजिए।''', 1, maxh=640)
p = page('PYQ 3 · Solution', 1)
beat(p, '''A सही: swap से sign बदलता है। B सही: A invertible, तो det A zero नहीं, तो det B, यानी minus det A, भी zero नहीं। B भी invertible.''',
     T(0, '(A) ✓   one swap  ⇒  det B = −det A', size=33, color='green'),
     T(1, '(B) ✓   det A ≠ 0  ⇒  det B = −det A ≠ 0  ⇒  B invertible', size=33, color='green'))
beat(p, '''C गलत: 1 2, 2 3 symmetric है, लेकिन rows swap करो तो 2 3, 1 2, जो symmetric नहीं। D गलत: A बराबर 0 1, 1 0, trace zero. Rows swap करो, तो identity बनती है, जिसका trace 2. Answer: A और B.''',
          T(3, '(C) ✗   [1 2; 2 3] is symmetric,  swapped  [2 3; 1 2]  is not', size=30, color='red'),
     T(4, '(D) ✗   A = [0 1; 1 0]:  trace 0,  swap rows  →  I,  trace 2', size=30, color='red'),
     *Ans(6, 'Answer: (A), (B)'),
     Stamp(860, 120, 'MSQ', rot=-6))

# ---------------------------------------------------------------- PYQ 4
p, n = qinline(4, 'GATE 2026 Set 2, Q62 · 2 marks', 'CS-2026-S2-Q62.png', '''GATE 2026 set 2, दो marks. 4 by 4 matrix A का determinant 3 है। 2A का determinant? Pause कीजिए।''', 1, maxh=140)
beat(p, '''2A में हर row 2 से multiply हुई है, और 4 rows हैं। हर row determinant को 2 गुना करती है: 2 to the 4, सोलह। 16 into 3, अड़तालीस। सबसे common गलती: answer 6 लिखना।''',
     T(n, '2A: every one of the 4 rows × 2   ⇒   det(2A) = 2⁴ · det A', size=34, color='blue'),
     T(n + 1, '= 16 × 3 = 48        (common mistake: 2 × 3 = 6)', size=34, font='bold', color='green'),
     *Ans(n + 3, 'Answer: 48'),
     Stamp(1500, 120, 'NAT', rot=-6))

# ---------------------------------------------------------------- PYQ 5
p, n = qinline(5, 'GATE 2016 Set 2, Q16 · 1 mark', 'CS-2016-S2-Q16.png', '''GATE 2016 set 2. A के eigenvalues 1, 2, 4 हैं। A inverse के transpose का determinant? Pause कीजिए।''', 1, maxh=100)
beat(p, '''एक rule Part 3 से पहले ही: eigenvalues का product, determinant होता है। तो det A, 1 into 2 into 4, आठ. Inverse का det, 1 by 8. और transpose से det नहीं बदलता। Answer 1 by 8, zero point one two five.''',
     T(n, 'product of eigenvalues = det   (Part 3)   ⇒   det A = 1·2·4 = 8', size=33, color='blue'),
     T(n + 1, 'det(A⁻¹) = 1/8;   transpose keeps det   ⇒   1/8 = 0.125', size=34, font='bold', color='green'),
     *Ans(n + 3, 'Answer: 0.125'),
     Stamp(1500, 120, 'NAT', rot=-6))

p = page('Invertible  ⟺  det ≠ 0', 1)
beat(p, '''Square matrix A के लिए ये सारी बातें एक साथ सच या एक साथ झूठ होती हैं: A invertible है, det A zero नहीं, rows independent हैं, rank n है, A x बराबर zero का सिर्फ zero solution है, और zero eigenvalue नहीं है।''',
     T(0, 'For an n × n matrix A, these are ALL the same:', size=33, font='bold', color='black'),
     *Bul(1, 'A is invertible', size=31), *Bul(2, 'det A ≠ 0', size=31), *Bul(3, 'rows (columns) are independent;  rank = n', size=31),
     *Bul(4, 'Ax = 0 has only x = 0', size=31), *Bul(5, '0 is not an eigenvalue', size=31))
beat(p, '''Formula भी इसी से आता है: A inverse बराबर adjoint by det. Det zero हो, तो divide नहीं कर सकते।''',
     T(7, 'A⁻¹ = adj(A) / det(A)     (impossible when det A = 0)', size=32, color='blue'))
beat(p, '''एक special determinant: Vandermonde. Rows हों 1, x, x square, x cube, अलग-अलग x के लिए। इसका det, सारे pairs के differences का product: x j minus x i, जहाँ i, j से पहले।''',
     T(9, 'Vandermonde: rows (1, x, x², x³) for x₁, x₂, ...', size=32, font='bold', color='black'),
     T(10, 'det = product of all differences  (xⱼ − xᵢ),  i < j', size=32, color='red'),
     Stamp(1500, 120, 'EQUIVALENT', rot=-6))

# ---------------------------------------------------------------- PYQ 6
p, n = qinline(6, 'GATE 2019, Q19 · 1 mark', 'CS-2019-Q19.png', '''GATE 2019. X square matrix है। Statement I: X invertible है। Statement II: X का determinant non-zero है। कौन सा सच है? Pause कीजिए।''', 1, maxh=330)
beat(p, '''यह वही page है: invertible और det non-zero, दोनों equivalent हैं। एक से दूसरा आता है, और दूसरे से पहला। Answer D.''',
     T(n, 'I ⇒ II:  det X · det X⁻¹ = det I = 1   ⇒   det X ≠ 0', size=32, color='blue'),
     T(n + 1, 'II ⇒ I:  X⁻¹ = adj(X) / det(X) works', size=32, color='blue'),
     *Ans(n + 3, 'Answer (D): equivalent'),
     Stamp(1500, 120, '1 MARK', rot=-6))

# ---------------------------------------------------------------- PYQ 7
p, n = qinline(7, 'GATE 2019, Q54 · 2 marks', 'CS-2019-Q54.png', '''GATE 2019, दो marks. R की rows: 1 2 4 8, 1 3 9 27, 1 4 16 64, 1 5 25 125. Eigenvalues के product का absolute value? Pause कीजिए।''', 1, maxh=280)
beat(p, '''Eigenvalues का product, बराबर det. और R एक Vandermonde matrix है, x बराबर 2, 3, 4, 5. Det: सारे differences का product: 3 minus 2, 4 minus 2, 5 minus 2, 4 minus 3, 5 minus 3, 5 minus 4. यानी 1, 2, 3, 1, 2, 1. Product बारह।''',
     T(n, 'product of eigenvalues = det R;   R = Vandermonde with x = 2, 3, 4, 5', size=32, color='blue'),
     T(n + 1, '(3−2)(4−2)(5−2)(4−3)(5−3)(5−4) = 1·2·3·1·2·1 = 12', size=34, font='bold', color='green'),
     *Ans(n + 3, 'Answer: 12'),
     Stamp(1500, 120, '2 MARKS', rot=-6))
