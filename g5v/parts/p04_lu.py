# ===================================================================================== PART 4: LU DECOMPOSITION
chapter(4, 'Part four: LU decomposition. छोटा part, दो PYQs, लेकिन marks पक्के।')

p = page('LU Decomposition', 4)
beat(p, '''LU decomposition: matrix A को दो triangular matrices के product में तोड़ना। L, lower triangular, और U, upper triangular. Doolittle method में L की diagonal पर 1 होते हैं।''',
     T(0, 'A = L U      L = lower triangular,   U = upper triangular', size=34, font='bold', color='black'),
     T(1, 'Doolittle:  L has 1s on its diagonal', size=31, color='blue'))
beat(p, '''U कैसे मिलता है? Gaussian elimination करो: जो echelon form बनता है, वही U है। और elimination में जो multipliers use हुए, जैसे R2 minus 2 R1 में 2, वही L में अपनी जगह पर जाते हैं।''',
     *Bul(3, 'U = the echelon form you get from Gaussian elimination', size=31),
     *Bul(4, 'L = the multipliers:  Rᵢ − m·Rⱼ  puts m at position (i, j) of L', size=31))
beat(p, '''Ax बराबर b solve करना: L U x बराबर b. पहले L y बराबर b, forward substitution से, ऊपर से नीचे। फिर U x बराबर y, back substitution से, नीचे से ऊपर। और det A, बराबर det L into det U, यानी U की diagonal का product.''',
     Box(180, L(6) - 50, 1260, 140, None, 'green', fill='green'),
     T(6, 'Solve Ax = b:   LY = b  (forward),   then  UX = Y  (back)', x=210, size=33, font='bold', color='black'),
     T(7, 'det A = det L · det U = product of U’s diagonal', x=210, size=33, font='bold', color='black'),
     Stamp(1500, 120, 'METHOD', rot=-6))

# ---------------------------------------------------------------- PYQ 32
qpage(32, 'GATE 2022, Q45 · 2 marks', 'CS-2022-Q45c.png', '''GATE 2022, दो marks. तीन equations, LU decomposition से solve करनी हैं। L 3 2, U 3 3, और x 1 की सही combination? Pause कीजिए।''', 4, maxh=740, x=180)
p = page('PYQ 32 · Solution', 4)
beat(p, '''Elimination. पहला step: R2 minus 1 times R1, तो दूसरी row 0, 2, 1. R3 minus 2 times R1, तो तीसरी row 0, minus 1, minus 1. Multipliers: L 2 1 बराबर 1, L 3 1 बराबर 2.''',
     *Mat(200, L(0) - 36, [['1', '1', '−2'], ['1', '3', '−1'], ['2', '1', '−5']], cw=90),
     Arr(500, L(1) - 10, 600, L(1) - 10, 'black'),
     *Mat(630, L(0) - 36, [['1', '1', '−2'], ['0', '2', '1'], ['0', '−1', '−1']], cw=90),
     T(0, 'R2 − 1·R1,   R3 − 2·R1', x=960, size=30, color='blue'),
     T(1, 'L₂₁ = 1,   L₃₁ = 2', x=960, size=30, color='blue'))
beat(p, '''दूसरा step: तीसरी row में minus 1 को zero करना है, pivot 2 है। Multiplier minus 1 by 2. R3 minus, minus half R2, यानी R3 plus half R2: minus 1 plus half, minus half. तो L 3 2 बराबर minus half, और U 3 3 बराबर minus half.''',
     T(4, 'R3 − (−½)·R2:   (0, −1, −1) + ½(0, 2, 1) = (0, 0, −½)', size=32, color='blue'),
     T(5, 'L₃₂ = −½,     U₃₃ = −½', size=36, font='bold', color='green'))
beat(p, '''x 1 के लिए: U से back substitution, या सीधे check करो x बराबर 0, 2, minus 1: 0 plus 2 plus 2 बराबर 4, सही। तो x 1 बराबर zero. Answer D. Shortcut: det A बराबर minus 1, और U 1 1 into U 2 2 बराबर 2, तो U 3 3 बराबर minus half.''',
     T(7, 'x = (0, 2, −1):   0 + 2 + 2 = 4 ✓,   0 + 6 + 1 = 7 ✓,   0 + 2 + 5 = 7 ✓   ⇒   x₁ = 0', size=30, color='blue'),
     T(8, 'shortcut:  det A = −1 = U₁₁·U₂₂·U₃₃ = 1·2·U₃₃   ⇒   U₃₃ = −½', size=30, color='red'),
     *Ans(10, 'Answer (D)'),
     Stamp(1500, 120, '2 MARKS', rot=-6))

# ---------------------------------------------------------------- PYQ 33
qpage(33, 'GATE 2025 Set 2, Q44 · 2 marks', 'CS-2025-S2-Q44.png', '''आज का last PYQ, GATE 2025 set 2, दो marks, MSQ. P X बराबर Q, और P बराबर L U, जहाँ L की diagonal 1. कौन से statements सही हैं? Pause कीजिए।''', 4, maxh=740, x=180)
p = page('PYQ 33 · Solution', 4)
beat(p, '''A सही: यही standard method है, पहले L Y बराबर Q, फिर U X बराबर Y. B सही: det P बराबर det L into det U, और det L बराबर 1. P invertible, तो det U भी non-zero, दोनों invertible.''',
     T(0, '(A) ✓  LY = Q (forward), then UX = Y (back)', size=33, color='green'),
     T(1, '(B) ✓  det P = det L · det U = 1 · det U ≠ 0   ⇒   L, U invertible', size=33, color='green'))
beat(p, '''C सही: P singular, तो det U बराबर zero, और det U, diagonal का product है. तो कोई diagonal entry zero होगी। D गलत: triangular matrix symmetric तभी, जब वो diagonal हो। Answer: A, B और C.''',
     T(3, '(C) ✓  det U = u₁₁u₂₂u₃₃ = 0   ⇒   some uᵢᵢ = 0', size=33, color='green'),
     T(4, '(D) ✗  a triangular matrix is symmetric only if it is diagonal', size=33, color='red'),
     *Ans(6, 'Answer: (A), (B), (C)'),
     Stamp(1500, 120, 'MSQ', rot=-6))
