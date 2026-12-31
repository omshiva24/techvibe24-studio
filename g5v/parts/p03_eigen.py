# ===================================================================================== PART 3: EIGENVALUES & EIGENVECTORS
chapter(3, 'Part three: eigenvalues और eigenvectors. GATE का सबसे favourite topic, तेरह PYQs.')

p = page('What Is an Eigenvalue?', 3)
beat(p, '''Matrix A किसी vector को multiply करे, तो आमतौर पर उसकी direction बदल जाती है। लेकिन कुछ special vectors की direction नहीं बदलती, वो बस stretch या shrink होते हैं। A v बराबर lambda v. यह v, eigenvector है, और lambda, eigenvalue.''',
     T(0, 'Av = λv,   v ≠ 0', size=40, font='bold', color='black'),
     T(1, 'v = eigenvector (direction does not change),   λ = eigenvalue (the stretch)', size=31, color='blue'))
beat(p, '''Eigenvalue कैसे निकालें? A v बराबर lambda v को लिखो, A minus lambda I, into v, बराबर zero. Non-zero v चाहिए, तो A minus lambda I singular होनी चाहिए: det of A minus lambda I, बराबर zero. इसे characteristic equation कहते हैं।''',
     Box(180, L(3) - 50, 980, 80, None, 'red', fill='yellow'),
     T(3, 'det(A − λI) = 0     (characteristic equation)', x=220, size=38, font='bold', color='red'))
beat(p, '''Example: A बराबर 2 1, 1 2. det: 2 minus lambda का square, minus 1, बराबर zero. तो 2 minus lambda बराबर plus minus 1, lambda बराबर 1 या 3. Lambda 3 का eigenvector 1, 1, और lambda 1 का 1, minus 1.''',
     *Mat(220, L(5) - 36, [['2', '1'], ['1', '2']], cw=80),
     T(6, '(2 − λ)² − 1 = 0   ⇒   λ = 1, 3', x=470, size=33, color='blue'),
     T(7, 'λ = 3:  v = (1, 1)          λ = 1:  v = (1, −1)', x=470, size=33, color='green'),
     Stamp(1500, 120, 'CORE IDEA', rot=-6))

p = page('Eigenvalue Rules (Memorise)', 3)
beat(p, '''अब rules, जो लगभग हर PYQ में काम आते हैं। n by n matrix के, multiplicity गिनकर, exactly n eigenvalues होते हैं। सारे eigenvalues का sum, बराबर trace. और सारे eigenvalues का product, बराबर determinant.''',
     Tab(180, 208, [700, 840], 56, [['Rule', 'Meaning'],
         ['n × n matrix', 'exactly n eigenvalues (with multiplicity)'],
         ['λ₁ + λ₂ + ... + λₙ', '= trace (sum of the diagonal)'],
         ['λ₁ · λ₂ · ... · λₙ', '= det A']],
         color='blue', size=30, fills={(0, 0): 'sky', (0, 1): 'sky'}, colors={(2, 1): 'red', (3, 1): 'red'}))
beat(p, '''इसलिए: zero एक eigenvalue है, तभी जब det zero हो, यानी matrix singular. Real matrix में complex eigenvalues हमेशा pair में आते हैं: 2 plus i है, तो 2 minus i भी। और triangular या diagonal matrix के eigenvalues, सीधे diagonal entries हैं।''',
     Tab(180, 208 + 56 * 4, [700, 840], 56, [['0 is an eigenvalue', '⇔ det A = 0 (singular)'],
         ['real matrix, complex λ', 'comes in pairs:  a + bi  and  a − bi'],
         ['triangular / diagonal', 'eigenvalues = the diagonal entries']],
         color='blue', size=30, hdr=False),
     Stamp(1500, 120, 'MEMORISE', rot=-6))

# ---------------------------------------------------------------- PYQ 19
p, n = qinline(19, 'GATE 2026 Set 1, Q13 · 1 mark', 'CS-2026-S1-Q13c.png', '''GATE 2026 set 1. n बड़ा 1 से। Real entries वाली n by n matrix के किसी eigenvalue की maximum multiplicity? Pause कीजिए।''', 3, maxh=430)
beat(p, '''Characteristic polynomial की degree n है, तो कुल n roots. एक ही root n बार आ सकता है: जैसे identity matrix, उसका eigenvalue 1, n बार। Answer A, n.''',
     T(n, 'degree-n characteristic polynomial → n roots in total', size=32, color='blue'),
     T(n + 1, 'I (n × n):  λ = 1 repeated n times   ⇒   max multiplicity = n', size=32, font='bold', color='green'),
     *Ans(n + 3, 'Answer (A): n'),
     Stamp(1500, 120, '1 MARK', rot=-6))

# ---------------------------------------------------------------- PYQ 20
p, n = qinline(20, 'GATE 2024 Set 1, Q12 · 1 mark', 'CS-2024-S1-Q12c.png', '''GATE 2024 set 1. Matrix 1 2 3, 4 5 6, 7 8 9 के सारे eigenvalues का product? Pause कीजिए।''', 3, maxh=260)
beat(p, '''Product बराबर det. और rows देखो: पहली plus तीसरी, 8, 10, 12, बराबर दूसरी row का दोगुना। Rows dependent, det zero. Answer B, zero. कोई calculation नहीं चाहिए।''',
     T(n, 'product of eigenvalues = det;     R1 + R3 = (8, 10, 12) = 2·R2', size=32, color='blue'),
     T(n + 1, 'dependent rows   ⇒   det = 0', size=34, font='bold', color='green'),
     *Ans(n + 3, 'Answer (B): 0'),
     Stamp(1500, 120, '1 MARK', rot=-6))

# ---------------------------------------------------------------- PYQ 21
qpage(21, 'GATE 2023, Q30 · 1 mark', 'CS-2023-Q30.png', '''GATE 2023. Graph की adjacency matrix A, vertices 1 से 5. Vertex 3 और 4 पर self-loops हैं। A के पाँचों eigenvalues का sum? Pause कीजिए।''', 3, maxh=680)
p = page('PYQ 21 · Solution', 3)
beat(p, '''Eigenvalues का sum बराबर trace, यानी diagonal का sum. Adjacency matrix का diagonal entry, उस vertex पर self-loop बताता है। Loops सिर्फ 3 और 4 पर, तो A 3 3 बराबर 1, A 4 4 बराबर 1, बाकी zero. Trace बराबर 2.''',
     T(0, 'sum of eigenvalues = trace = sum of diagonal entries', size=33, color='blue'),
     T(1, 'diagonal entry Aᵢᵢ = self-loop at vertex i:  loops at 3 and 4', size=33, color='blue'),
     T(2, 'trace = A₃₃ + A₄₄ = 1 + 1 = 2', size=36, font='bold', color='green'))
beat(p, '''कुछ books loop को degree में 2 गिनती हैं, इसलिए official key ने 4 भी accept किया। लेकिन standard convention में answer 2.''',
     *Ans(4, 'Answer: 2   (key also accepted 4)'),
     Stamp(1500, 120, 'NAT', rot=-6))

# ---------------------------------------------------------------- PYQ 22
p, n = qinline(22, 'GATE 2016 Set 1, Q15 · 1 mark', 'CS-2016-S1-Q15.png', '''GATE 2016 set 1. 3 by 3 real matrix P के दो eigenvalues: 2 plus root minus 1, यानी 2 plus i, और 3. P का determinant? Pause कीजिए।''', 3, maxh=100)
beat(p, '''Real matrix, तो complex eigenvalue का pair भी होगा: 2 minus i. तीनों eigenvalues: 2 plus i, 2 minus i, और 3. Product: 2 plus i into 2 minus i बराबर 4 plus 1, पाँच। Into 3, पंद्रह।''',
     T(n, 'real matrix ⇒ 2 + i comes with 2 − i;   eigenvalues: 2 + i, 2 − i, 3', size=32, color='blue'),
     T(n + 1, 'det = (2 + i)(2 − i) · 3 = (4 + 1) · 3 = 15', size=36, font='bold', color='green'),
     *Ans(n + 3, 'Answer: 15'),
     Stamp(1500, 120, 'NAT', rot=-6))

# ---------------------------------------------------------------- PYQ 23
p, n = qinline(23, 'GATE 2017 Set 2, Q62 · 2 marks', 'CS-2017-S2-Q62.png', '''GATE 2017 set 2, दो marks. Characteristic polynomial: lambda cube, minus 4 lambda square, plus a lambda, plus 30. एक eigenvalue 2 है। Eigenvalues के absolute values में सबसे बड़ा? Pause कीजिए।''', 3, maxh=190)
beat(p, '''2 एक root है, तो put करो: 8 minus 16 plus 2a plus 30 बराबर zero, a बराबर minus 11. अब polynomial को lambda minus 2 से divide करो: lambda square minus 2 lambda minus 15, यानी lambda minus 5 into lambda plus 3.''',
     T(n, 'λ = 2:   8 − 16 + 2a + 30 = 0   ⇒   a = −11', size=33, color='blue'),
     T(n + 1, 'λ³ − 4λ² − 11λ + 30 = (λ − 2)(λ² − 2λ − 15) = (λ − 2)(λ − 5)(λ + 3)', size=31, color='blue'))
beat(p, '''Eigenvalues: 2, 5, minus 3. Check: sum 4, जो lambda square के coefficient से match करता है। Absolute values 2, 5, 3. सबसे बड़ा 5.''',
     T(n + 3, 'eigenvalues 2, 5, −3   (check: sum = 4 ✓,  product = −30 ✓)', size=32, color='green'),
     *Ans(n + 5, 'Answer: 5'),
     Stamp(1500, 120, '2 MARKS', rot=-6))

p = page('Eigenvalues of Related Matrices', 3)
beat(p, '''अगर A का eigenvalue lambda है, eigenvector v के साथ, तो related matrices के eigenvalues सीधे मिल जाते हैं, eigenvector वही रहता है। A square का lambda square, A to the k का lambda to the k, A inverse का 1 by lambda.''',
     Tab(180, 208, [520, 520], 56, [['Matrix', 'Eigenvalue'],
         ['Aᵏ', 'λᵏ'], ['A⁻¹', '1 / λ'], ['A + cI', 'λ + c'], ['kA', 'kλ'], ['Aᵀ', 'λ  (same)']],
         color='blue', size=31, fills={(0, 0): 'sky', (0, 1): 'sky'}))
beat(p, '''A plus c I का lambda plus c, k A का k lambda, और transpose के eigenvalues same. Polynomial of A का eigenvalue, उसी polynomial of lambda.''',
     T(9, 'same eigenvector v in every row;   p(A) has eigenvalue p(λ)', size=31, color='blue'))
beat(p, '''एक बहुत काम का trick: Cayley-Hamilton theorem कहता है, हर matrix अपनी characteristic equation satisfy करती है। 2 by 2 में अगर trace zero हो, तो A square बराबर minus det, into I. इससे बड़ी powers एक line में निकल जाती हैं।''',
     T(11, 'Cayley–Hamilton:  A satisfies its own characteristic equation', size=31, font='bold', color='black'),
     T(12, '2 × 2 with trace 0:   A² − 0·A + (det A)·I = 0   ⇒   A² = −det(A) · I', size=31, color='red'),
     Stamp(1500, 120, 'SHORTCUTS', rot=-6))

# ---------------------------------------------------------------- PYQ 24
qpage(24, 'GATE 2025 Set 1, Q41 · 2 marks', 'CS-2025-S1-Q41.png', '''GATE 2025 set 1, दो marks. A बराबर 1 1, 1 minus 1. A to the 13 के eigenvalues? Pause कीजिए।''', 3, maxh=640)
p = page('PYQ 24 · Solution', 3); n = 0
beat(p, '''Trace zero, det minus 1 minus 1, minus 2. Characteristic equation: lambda square minus 2 बराबर zero, lambda बराबर plus minus root 2. A to the 13 के eigenvalues, root 2 to the 13, यानी 2 to the 6.5, चौंसठ root 2. और minus वाले का minus. Answer D.''',
     T(n, 'trace 0, det = −2   ⇒   λ² − 2 = 0   ⇒   λ = ±√2', size=32, color='blue'),
     T(n + 1, '(√2)¹³ = 2⁶·√2 = 64√2     ⇒   eigenvalues of A¹³:  ±64√2', size=33, font='bold', color='green'),
     *Ans(n + 3, 'Answer (D)'),
     Stamp(1500, 120, '2 MARKS', rot=-6))

# ---------------------------------------------------------------- PYQ 25
qpage(25, 'GATE 2025 Set 2, Q11 · 1 mark', 'CS-2025-S2-Q11.png', '''GATE 2025 set 2. A बराबर 1 2, 2 minus 1. A to the 8 क्या है? Options देखिए। Pause कीजिए।''', 3, maxh=680)
p = page('PYQ 25 · Solution', 3)
beat(p, '''Trace zero, det minus 1 minus 4, minus 5. Cayley-Hamilton trick से A square बराबर 5 I. Directly multiply करके भी check कर सकते हो: 1 plus 4, पाँच, और off-diagonal 2 minus 2, zero.''',
     T(0, 'trace 0, det = −1 − 4 = −5   ⇒   A² = 5I', size=34, color='blue'),
     T(1, 'check:  A² = [1·1 + 2·2,  1·2 + 2·(−1);  ...] = [5 0; 0 5]  ✓', size=31, color='blue'))
beat(p, '''अब A to the 8, बराबर A square का power 4, यानी 5 to the 4, into I. छह सौ पच्चीस I. Answer C.''',
     T(3, 'A⁸ = (A²)⁴ = 5⁴ I = 625 I', size=38, font='bold', color='green'),
     *Ans(5, 'Answer (C)'),
     Stamp(1500, 120, '1 MARK', rot=-6))

# ---------------------------------------------------------------- PYQ 26
qpage(26, 'GATE 2025 Set 2, Q14 · 1 mark', 'CS-2025-S2-Q14.png', '''GATE 2025 set 2. L, M, N, order 3 की non-singular matrices. L square बराबर L inverse, M बराबर L to the 8, और N बराबर L square. det of M minus N? Pause कीजिए।''', 3, maxh=680)
p = page('PYQ 26 · Solution', 3)
beat(p, '''L square बराबर L inverse. दोनों तरफ L से multiply करो: L cube बराबर I. अब L to the 8 बराबर L to the 6 into L square, यानी L cube का square, I, into L square. तो M बराबर L square, बराबर N.''',
     T(0, 'L² = L⁻¹   ⇒   L³ = I', size=36, color='blue'),
     T(1, 'M = L⁸ = (L³)² · L² = L² = N', size=36, color='blue'))
beat(p, '''M minus N, zero matrix, और उसका det zero. Answer A.''',
     T(3, 'M − N = 0 matrix   ⇒   det(M − N) = 0', size=36, font='bold', color='green'),
     *Ans(5, 'Answer (A): 0'),
     Stamp(1500, 120, '1 MARK', rot=-6))

p = page('Special Matrices', 3)
beat(p, '''कुछ special matrices के eigenvalues याद रखो। Rank-1 matrix, u into v transpose: n minus 1 eigenvalues zero, और बचा हुआ एक, v transpose u, यानी trace.''',
     T(0, 'rank 1:  A = u vᵀ   →   eigenvalues: 0 (n − 1 times) and vᵀu (= trace)', size=31, font='bold', color='black'))
beat(p, '''All-ones matrix J, n by n: यह भी rank 1 है, तो eigenvalues n, और बाकी zero. J minus I के eigenvalues, हर एक minus 1: n minus 1, और minus 1, n minus 1 बार।''',
     T(2, 'J (all ones, n × n):   n  and  0 (n − 1 times)', size=31, color='blue'),
     T(3, 'J − I:   n − 1  and  −1 (n − 1 times)', size=31, color='blue'))
beat(p, '''Real symmetric matrix: सारे eigenvalues real होते हैं, और सारे entries के squares का sum, बराबर eigenvalues के squares का sum. यह fact GATE में आ चुका है।''',
     T(5, 'real symmetric A:   all eigenvalues real', size=31, color='blue'),
     T(6, 'and   Σᵢ Σⱼ aᵢⱼ²  =  λ₁² + λ₂² + ... + λₙ²', size=33, font='bold', color='red'),
     Stamp(1500, 120, 'SPECIAL', rot=-6))

# ---------------------------------------------------------------- PYQ 27
p, n = qinline(27, 'GATE 2018, Q27 · 1 mark', 'CS-2018-Q27.png', '''GATE 2018. A बराबर u v transpose, u बराबर 1, 2 और v बराबर 1, 1. A का largest eigenvalue? Pause कीजिए।''', 3, maxh=150)
beat(p, '''Rank-1 matrix. Eigenvalues: zero, और v transpose u, यानी 1 plus 2, तीन। या matrix लिखो: 1 1, 2 2. Trace 3, det zero, तो eigenvalues 3 और 0. Largest 3.''',
     *Mat(220, L(n) - 36, [['1', '1'], ['2', '2']], cw=80),
     T(n, 'A = u vᵀ  (rank 1):   eigenvalues 0 and vᵀu = 1 + 2 = 3', x=470, size=32, color='blue'),
     T(n + 1, 'check: trace 3, det 0  ✓', x=470, size=32, color='blue'),
     *Ans(n + 3, 'Answer: 3'),
     Stamp(1500, 120, 'NAT', rot=-6))

# ---------------------------------------------------------------- PYQ 28
p, n = qinline(28, 'GATE 2021 Set 1, Q62 · 2 marks', 'CS-2021-S1-Q62.png', '''GATE 2021 set 1, दो marks. 4 by 4 matrix: diagonal zero, बाकी सब 1. Largest eigenvalue? Pause कीजिए।''', 3, maxh=330)
beat(p, '''यह J minus I है, n बराबर 4. J के eigenvalues 4, 0, 0, 0. हर एक में से 1 घटाओ: 3, minus 1, minus 1, minus 1. Check: sum zero, trace भी zero. Largest 3.''',
     T(n, 'matrix = J − I  (n = 4);   J: 4, 0, 0, 0', size=33, color='blue'),
     T(n + 1, 'J − I:   3, −1, −1, −1     (sum 0 = trace ✓)', size=34, font='bold', color='green'),
     *Ans(n + 3, 'Answer: 3'),
     Stamp(1500, 120, 'NAT', rot=-6))

# ---------------------------------------------------------------- PYQ 29
qpage(29, 'GATE 2017 Set 1, Q41 · 2 marks', 'CS-2017-S1-Q41.png', '''GATE 2017 set 1, दो marks. A, n by n real symmetric, rank 2, और सारे entries के squares का sum 50. Statement I: एक eigenvalue minus 5 से 5 के बीच होगा। Statement II: largest magnitude वाला eigenvalue, 5 से strictly बड़ा होगा। Pause कीजिए।''', 3, maxh=640)
p = page('PYQ 29 · Solution', 3)
beat(p, '''Rank 2, तो exactly दो non-zero eigenvalues, lambda 1 और lambda 2. Symmetric है, तो lambda 1 square plus lambda 2 square, बराबर 50. दोनों की magnitude 5 से ज़्यादा हो, तो sum 50 से ज़्यादा. Impossible. तो एक eigenvalue minus 5 से 5 में होगा। Statement I सही।''',
     T(0, 'rank 2 ⇒ two non-zero eigenvalues λ₁, λ₂;   symmetric ⇒ λ₁² + λ₂² = 50', size=31, color='blue'),
     T(1, 'I ✓   both |λ| > 5  ⇒  sum > 25 + 25 = 50:  impossible', size=32, color='green'))
beat(p, '''Statement II गलत: lambda 1 बराबर lambda 2 बराबर 5 लो. 25 plus 25 बराबर 50. Largest magnitude exactly 5, strictly बड़ा नहीं। Answer B, सिर्फ I.''',
     T(3, 'II ✗   λ₁ = λ₂ = 5:  25 + 25 = 50,  largest magnitude = 5, not > 5', size=32, color='red'),
     *Ans(5, 'Answer (B): I only'),
     Stamp(1500, 120, '2 MARKS', rot=-6))

p = page('Eigenvectors & Diagonalization', 3)
beat(p, '''Eigenvector check करना आसान है: M into v करो, और देखो result, v का multiple है या नहीं। Multiple है, तो v eigenvector, और जो multiple है, वो eigenvalue.''',
     T(0, 'Is v an eigenvector?   compute Mv;   Mv = λv  ⇒  yes, eigenvalue λ', size=32, font='bold', color='black'))
beat(p, '''अलग-अलग eigenvalues के eigenvectors हमेशा independent होते हैं। Matrix diagonalizable है, तभी जब उसके n independent eigenvectors हों। तो n distinct eigenvalues हों, तो matrix ज़रूर diagonalizable है।''',
     T(2, 'distinct eigenvalues  ⇒  independent eigenvectors', size=31, color='blue'),
     T(3, 'diagonalizable  ⇔  n independent eigenvectors', size=31, color='blue'),
     T(4, 'n distinct eigenvalues  ⇒  diagonalizable', size=31, color='blue'))
beat(p, '''Problem तब आती है, जब eigenvalue repeated हो, और eigenvectors कम पड़ जाएँ। जैसे 1 1, 0 1: eigenvalue 1 दो बार, लेकिन eigenvector सिर्फ 1, 0 की direction में। यह matrix diagonalizable नहीं है, फिर भी invertible है, क्योंकि det 1.''',
     *Mat(220, L(6) - 36, [['1', '1'], ['0', '1']], cw=80),
     T(6, 'λ = 1 twice, but only one eigenvector direction (1, 0)', x=470, size=31, color='red'),
     T(7, '→ NOT diagonalizable,  yet invertible (det = 1)', x=470, size=31, color='red'),
     Stamp(1500, 120, 'IMPORTANT', rot=-6))

# ---------------------------------------------------------------- PYQ 30
qpage(30, 'GATE 2022, Q53 · 2 marks', 'CS-2022-Q53c.png', '''GATE 2022, दो marks, MSQ. 4 by 4 matrix दी है। Options में चार vectors. कौन से eigenvectors हैं? Hint: characteristic polynomial मत निकालो, सीधे M into v करो। Pause कीजिए।''', 3, maxh=640)
p = page('PYQ 30 · Solution', 3)
beat(p, '''हर option के लिए M into v. Option A: minus 1, 1, 0, 1. Result वही vector, minus 1, 1, 0, 1. तो eigenvalue 1, A सही। Option B: 1, 0, minus 1, 0. Result minus 7, minus 5, 12, 25. यह B का multiple नहीं, तो B गलत।''',
     Tab(180, 208, [200, 380, 420, 540], 56, [['Option', 'v', 'Mv', 'Verdict'],
         ['(A)', '(−1, 1, 0, 1)', '(−1, 1, 0, 1)', '= 1·v   ✓  λ = 1'],
         ['(B)', '(1, 0, −1, 0)', '(−7, −5, 12, 25)', 'not a multiple  ✗']],
         color='blue', size=30, fills={(0, 0): 'sky', (0, 1): 'sky', (0, 2): 'sky', (0, 3): 'sky'}, colors={(1, 3): 'green', (2, 3): 'red'}))
beat(p, '''Option C: minus 1, 0, 2, 2. Result minus 3, 0, 6, 6, यानी 3 times v. सही, eigenvalue 3. Option D: 0, 1, minus 3, 0. Result 0, 3, minus 9, 0, फिर से 3 times v. सही। Answer: A, C और D.''',
     Tab(180, 208 + 56 * 3, [200, 380, 420, 540], 56, [['(C)', '(−1, 0, 2, 2)', '(−3, 0, 6, 6)', '= 3·v   ✓  λ = 3'],
         ['(D)', '(0, 1, −3, 0)', '(0, 3, −9, 0)', '= 3·v   ✓  λ = 3']],
         color='blue', size=30, hdr=False, colors={(0, 3): 'green', (1, 3): 'green'}),
     *Ans(8, 'Answer: (A), (C), (D)'),
     Stamp(1500, 120, 'MSQ', rot=-6))

# ---------------------------------------------------------------- PYQ 31
qpage(31, 'GATE 2018, Q36 · 2 marks', 'CS-2018-Q36.png', '''GATE 2018, दो marks. Matrix P के सिर्फ eigenvectors, 1, 4 के multiples हैं। तीन statements: P का inverse नहीं, P का repeated eigenvalue है, P diagonalize नहीं हो सकती। Pause कीजिए।''', 3, maxh=560)
p = page('PYQ 31 · Solution', 3)
beat(p, '''P, 2 by 2 है. अगर दो अलग eigenvalues होते, तो दो independent eigenvectors होते। लेकिन eigenvector direction सिर्फ एक है। तो eigenvalue repeated है: II सही। और दो independent eigenvectors नहीं, तो diagonalizable नहीं: III सही।''',
     T(0, '2 × 2, only one eigenvector direction (1, 4)', size=32, color='blue'),
     T(1, 'II ✓   distinct eigenvalues would give 2 independent eigenvectors', size=31, color='green'),
     T(2, 'III ✓  diagonalizable needs 2 independent eigenvectors', size=31, color='green'))
beat(p, '''Statement I ज़रूरी नहीं: अभी देखी matrix जैसा example, eigenvalue 1 repeated, और det 1, invertible. Repeated eigenvalue zero हो, तभी inverse नहीं होता। Answer D, सिर्फ II और III.''',
     T(4, 'I ✗   e.g. repeated eigenvalue 1 (like [1 1; 0 1]) → det = 1, invertible', size=31, color='red'),
     *Ans(6, 'Answer (D): only II and III'),
     Stamp(1500, 120, '2 MARKS', rot=-6))
