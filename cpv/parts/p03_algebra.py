# ===================================================================================== TOPIC 3: ALGEBRA AND COORDINATE GEOMETRY
chapter(3, 'Topic three. Algebra and coordinate geometry. Nine questions in 2025, and almost every one was a single formula. This is the cheapest topic in the paper to score in.')

p = page('Algebra: Progressions, Matrices, Factor Theorem', 3)
beat(p, '''In an A P, arithmetic progression, you add the same number each time: two, five, eight. In a G P, geometric progression, you multiply by the same number: three, six, twelve. And in an H P, harmonic progression, the reciprocals form an A P: one, one half, one third.''',
     T(0, 'AP: add the same d        2, 5, 8 …        aₙ = a + (n − 1)d,   Sₙ = (n/2)[2a + (n − 1)d]', size=32, color='black'),
     T(1, 'GP: multiply by the same r   3, 6, 12 …   aₙ = a rⁿ⁻¹,   Sₙ = a(rⁿ − 1)/(r − 1),   S∞ = a/(1 − r)', size=32, color='black'),
     T(2, 'HP: reciprocals form an AP    1, 1/2, 1/3 …          AM ≥ GM ≥ HM,   GM² = AM × HM', size=32, color='black'))
beat(p, '''A matrix is a table of numbers, and its determinant is one number made from it. For a two by two matrix a b c d, the determinant is a d minus b c. If the determinant is zero, there's no inverse. And remember: the determinant of A B is the determinant of A times that of B, and multiplying an n by n matrix by k multiplies the determinant by k to the n.''',
     T(4, '|a b; c d| = ad − bc        |AB| = |A| |B|        |Aᵀ| = |A|', size=34, color='blue'),
     T(5, '|kA| = kⁿ |A|  (n × n)        A⁻¹ = adj A ÷ |A|   (no inverse if |A| = 0)', size=34, color='blue'))
beat(p, '''And the factor theorem: x minus a divides a polynomial p of x exactly when p of a is zero. So to test a factor, just put the number in.''',
     Box(180, L(7) - 46, 1300, 76, None, 'green', fill='green'),
     T(7, 'Factor theorem: (x − a) is a factor of p(x)  ⟺  p(a) = 0', x=210, size=36, font='bold', color='black'),
     Stamp(1500, 120, 'FORMULAS', rot=-6))

p = page('Coordinate Geometry: Lines and Conics', 3)
beat(p, '''For lines: the slope is the change in y over the change in x. Parallel lines have equal slopes, and perpendicular lines have slopes that multiply to minus one. Three points are on one line, collinear, when the triangle they make has zero area.''',
     T(0, 'slope m = (y₂ − y₁) ÷ (x₂ − x₁)      parallel: m₁ = m₂      perpendicular: m₁ m₂ = −1', size=32, color='black'),
     T(1, 'Area = ½ |x₁(y₂ − y₃) + x₂(y₃ − y₁) + x₃(y₁ − y₂)|      collinear ⟺ area = 0', size=32, color='black'))
beat(p, '''For a circle written as x squared plus y squared plus two g x plus two f y plus c equals zero, the centre is minus g, minus f, and the radius is the square root of g squared plus f squared minus c.''',
     T(3, 'Circle  x² + y² + 2gx + 2fy + c = 0:   centre (−g, −f),   r = √(g² + f² − c)', size=34, font='bold', color='blue'))
beat(p, '''And here are the conics. A parabola y squared equals four a x has focus a comma zero and directrix x equals minus a. An ellipse has c squared equals a squared minus b squared, and eccentricity less than one. A hyperbola has c squared equals a squared plus b squared, and eccentricity more than one.''',
     Tab(180, L(5) - 10, [330, 420, 820], 54, [
         ['Curve', 'Standard form', 'Key facts'],
         ['Parabola', 'y² = 4ax', 'focus (a, 0), directrix x = −a, latus rectum 4a'],
         ['Parabola', 'x² = 4ay', 'focus (0, a), directrix y = −a, latus rectum 4a'],
         ['Ellipse (a > b)', 'x²/a² + y²/b² = 1', 'vertices (±a, 0), c² = a² − b², e = c/a < 1'],
         ['Hyperbola', 'x²/a² − y²/b² = 1', 'vertices (±a, 0), c² = a² + b², e = c/a > 1']],
         color='blue', size=28, fills={(0, c): 'sky' for c in range(3)}),
     T(13, 'Ellipse trick: the BIGGER denominator decides the major axis.', size=32, color='red'))

p = page('PYQs 2025 Q22 and Q23: Progressions and Factors', 3)
beat(p, '''2025, question twenty-two. a, b, c are in G P, and a to the x equals b to the y equals c to the z. Then x, y, z are in which progression? The options include A P and G P.''',
     *Q(0, '[2025 Q22]', 'a, b, c are in GP and aˣ = bʸ = cᶻ. Then x, y, z are in which progression?')[0])
beat(p, '''Set all three equal to k. Then a is k to the one over x, b is k to the one over y, and c is k to the one over z. Since a, b, c are in G P, b squared equals a c. So two over y equals one over x plus one over z. That means one over x, one over y, one over z are in A P. And when the reciprocals are in A P, the numbers are in H P.''',
     T(3, 'Let aˣ = bʸ = cᶻ = k:   a = k^(1/x),  b = k^(1/y),  c = k^(1/z)', size=33, color='blue'),
     T(4, 'GP:  b² = ac   so   2/y = 1/x + 1/z   so   1/x, 1/y, 1/z are in AP', size=33, color='blue'),
     *Ans(5, 'Answer: x, y, z are in HP'))
beat(p, '''Question twenty-three: x minus one is a factor of two x squared minus five x plus k. Find k. Options: two, five, three, four. By the factor theorem, put x equals one: two minus five plus k equals zero. So k is three. Option three.''',
     *Q(7, '[2025 Q23]', '(x − 1) is a factor of 2x² − 5x + k. Find k.', ['2', '5', '3', '4'])[0],
     T(11, 'Put x = 1:   2 − 5 + k = 0   so   k = 3', size=34, color='blue'),
     *Ans(12, 'Answer: (3) 3'))

p = page('PYQs 2025 Q28 and Q29: Lines', 3)
beat(p, '''Question twenty-eight. The line through three comma y and two comma seven is parallel to the line through minus one comma four and zero comma six. Find y. Options: minus seven, nine, seven, two.''',
     *Q(0, '[2025 Q28]', 'The line through (3, y) and (2, 7) is parallel to the line through (−1, 4) and (0, 6). Find y.', ['−7', '9', '7', '2'])[0])
beat(p, '''The second slope is six minus four over zero plus one, which is two. The first slope is y minus seven over three minus two, which is y minus seven. Parallel lines have equal slopes, so y minus seven is two, and y is nine. Option two.''',
     T(4, 'slope 2 = (6 − 4) ÷ (0 + 1) = 2       slope 1 = (y − 7) ÷ (3 − 2) = y − 7', size=33, color='blue'),
     T(5, 'parallel:  y − 7 = 2   so   y = 9', size=33, color='blue'), *Ans(6, 'Answer: (2) 9'))
beat(p, '''Question twenty-nine. For which values of K are the points K comma two minus two K, one minus K comma two K, and minus four minus K comma six minus two K collinear?''',
     *Q(8, '[2025 Q29]', 'For which K are (K, 2 − 2K), (1 − K, 2K) and (−4 − K, 6 − 2K) collinear?')[0])
beat(p, '''Set the area expression to zero. K times four K minus six, plus one minus K times four, plus minus four minus K times two minus four K. Expand it, and you get eight K squared plus four K minus four equals zero. Divide by four: two K squared plus K minus one equals zero, which factors as two K minus one, times K plus one. So K is one half, or minus one.''',
     T(11, 'K(4K − 6) + (1 − K)(4) + (−4 − K)(2 − 4K) = 8K² + 4K − 4 = 0', size=32, color='blue'),
     T(12, '2K² + K − 1 = 0   so   (2K − 1)(K + 1) = 0', size=32, color='blue'),
     *Ans(13, 'Answer: K = 1/2 or K = −1'), Stamp(1500, 120, 'AREA = 0', rot=-6))

p = page('PYQs 2025 Q27 and Q26: Circle and Ellipse', 3)
beat(p, '''Question twenty-seven. Find the centre and radius of x squared plus y squared plus six x minus four y plus four equals zero. Compare with the general form: two g is six, so g is three. Two f is minus four, so f is minus two. And c is four. The centre is minus g, minus f, which is minus three comma two. The radius is the square root of nine plus four minus four: three.''',
     *Q(0, '[2025 Q27]', 'Centre and radius of x² + y² + 6x − 4y + 4 = 0?')[0],
     T(3, 'g = 3,  f = −2,  c = 4', size=33, color='blue'),
     T(4, 'centre (−g, −f) = (−3, 2)      r = √(9 + 4 − 4) = 3', size=33, color='blue'),
     *Ans(5, 'Answer: centre (−3, 2), radius 3'))
beat(p, '''Question twenty-six. Find the major axis and vertices of the ellipse three x squared plus two y squared equals six. Divide by six: x squared over two plus y squared over three equals one. The bigger number, three, is under y squared, so the major axis is vertical, along the y axis.''',
     *Q(7, '[2025 Q26]', 'Major axis and vertices of the ellipse 3x² + 2y² = 6?')[0],
     T(10, '÷ 6:   x²/2 + y²/3 = 1      3 > 2, under y²  so  vertical', size=33, color='blue'),
     Ell(1420, 430, 260, 360, None, 'blue'), Ln([(1550, 400), (1550, 820)], 'grey', 2), Ln([(1390, 610), (1710, 610)], 'grey', 2),
     T(0, '(0, √3)', x=1570, y=420, size=28, color='red'), T(0, '(0, −√3)', x=1570, y=830, size=28, color='red'))
beat(p, '''Half the major axis is root three, so its length is two root three, and the vertices are zero comma plus or minus root three. And c squared is three minus two, one, so the foci are zero comma plus or minus one.''',
     T(11, 'major axis = 2√3,   vertices (0, ±√3),   foci (0, ±1)', size=33, color='blue'),
     *Ans(12, 'Answer: 2√3 along the y-axis; (0, ±√3)', w=760))

p = page('PYQ 2025 Q30: The Parabola', 3)
beat(p, '''Question thirty. For the parabola x squared equals minus sixteen y, which statements about the focus, the directrix and the latus rectum are true?''',
     *Q(0, '[2025 Q30]', 'For x² = −16y, which statements about the focus, directrix and latus rectum are true?')[0])
beat(p, '''Compare with x squared equals minus four a y. Four a is sixteen, so a is four. Because of the minus sign, the parabola opens downwards. So the focus is below the origin, at zero comma minus four, and the directrix is above it, the line y equals four. The latus rectum has length four a, sixteen.''',
     T(3, '4a = 16   so   a = 4.   Minus sign: opens DOWN.', size=34, color='blue'),
     T(4, 'focus (0, −4)      directrix y = 4      latus rectum = 4a = 16', size=34, color='blue'),
     Ln([(1560 + 15 * k, 560 + (15 * k) ** 2 / 320) for k in range(-18, 19)], 'blue', 4),
     Ln([(1260, 560), (1860, 560)], 'grey', 2), Ln([(1560, 440), (1560, 840)], 'grey', 2),
     Ln([(1280, 480), (1840, 480)], 'red', 3), T(0, 'directrix y = 4', x=1290, y=468, size=26, color='red'),
     Ell(1548, 628, 24, 24, None, 'red', fill='pink'), T(0, 'focus (0, −4)', x=1190, y=652, size=26, color='red'))
beat(p, '''And the axis of the parabola is the y axis, x equals zero. Whenever you see x squared, the parabola opens up or down. Whenever you see y squared, it opens left or right.''',
     T(7, 'axis: x = 0 (the y-axis)', size=32, color='blue'),
     T(9, 'x² → opens up / down', size=32, color='green'), T(10, 'y² → opens left / right', size=32, color='green'),
     *Ans(12, 'Focus (0, −4), directrix y = 4, LR = 16', w=720))

p = page('Practice: Inverse of a 2 × 2 Matrix', 3)
beat(p, '''A practice question on matrices. A is the matrix two, three, one, four. Find the determinant and the inverse. The determinant is two times four minus three times one, which is five.''',
     T(0, '[Practice]', size=28, font='bold', color='green'),
     T(1, 'A = [2 3; 1 4]. Find |A| and A⁻¹.', size=36, font='bold', color='black'),
     *Mat(300, L(3) - 30, [['2', '3'], ['1', '4']], cw=90, rh=60, size=34),
     T(4, '|A| = 2 × 4 − 3 × 1 = 5', x=600, size=36, color='blue'))
beat(p, '''For any two by two matrix, the inverse is easy: swap the two numbers on the main diagonal, change the signs of the other two, and divide by the determinant. So the inverse is one fifth times four, minus three, minus one, two.''',
     T(7, 'Swap the diagonal, change the other signs, divide by |A|:', size=34, color='black'),
     T(9, 'A⁻¹ = (1/5) ×', x=180, size=36, color='blue'),
     *Mat(470, L(8) - 10, [['4', '−3'], ['−1', '2']], cw=100, rh=60, size=34, color='red'),
     *Ans(12, 'Answer: |A| = 5,  A⁻¹ = (1/5)[4 −3; −1 2]', w=820))
