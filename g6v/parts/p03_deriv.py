# ===================================================================================== PART 3: DERIVATIVES, MAXIMA & MINIMA
chapter(3, 'Part three: derivatives, maxima minima, और mean value theorem. पाँच PYQs.')

p = page('Derivatives: Increasing or Decreasing?', 3)
beat(p, '''Derivative, यानी slope. पहले basic derivatives: x to the n का n x to the n minus 1. e to the x का e to the x, और e to the minus x का minus e to the minus x. sin का cos, cos का minus sin, और ln x का 1 by x.''',
     Tab(180, 208, [380, 380, 380, 380], 54, [['f(x)', 'f′(x)', 'f(x)', 'f′(x)'],
         ['xⁿ', 'n xⁿ⁻¹', 'sin x', 'cos x'], ['eˣ', 'eˣ', 'cos x', '−sin x'], ['e⁻ˣ', '−e⁻ˣ', 'ln x', '1/x']],
         color='blue', size=30, fills={(0, 0): 'sky', (0, 1): 'sky', (0, 2): 'sky', (0, 3): 'sky'}))
beat(p, '''Chain rule: function के अंदर function हो, तो बाहर का derivative, into अंदर का derivative. जैसे root of u का derivative, u dash by 2 root u.''',
     T(6, 'chain rule:  (f(g(x)))′ = f′(g(x)) · g′(x);     e.g.  (√u)′ = u′ / (2√u)', size=31, color='blue'))
beat(p, '''अब सबसे useful use: f dash positive, तो function बढ़ रहा है, increasing. f dash negative, तो घट रहा है, decreasing. पूरे interval में increasing कहने के लिए, interval के हर point पर f dash zero या ज़्यादा होना चाहिए। एक point पर भी negative, तो नहीं।''',
     T(8, "f′ > 0  →  increasing;      f′ < 0  →  decreasing", size=34, font='bold', color='black'),
     T(9, 'increasing on the WHOLE interval:  f′ ≥ 0 at every point (never negative)', size=31, color='red'),
     Stamp(1500, 120, 'SLOPE', rot=-6))

# ---------------------------------------------------------------- PYQ 10
qpage(10, 'GATE 2020, Q11 · 1 mark', 'CS-2020-Q11.png', '''GATE 2020. तीन functions: e to the minus x, x square minus sin x, और root of x cube plus 1. इनमें से कौन zero से 1 के interval में हर जगह increasing है? Pause कीजिए।''', 3, maxh=640)
p = page('PYQ 10 · Solution', 3); n = 0
beat(p, '''Derivatives लो। पहला, e to the minus x: derivative minus e to the minus x, हमेशा negative, तो decreasing. दूसरा: 2x minus cos x. x बराबर zero पर यह minus 1 है, negative. तो zero के पास घट रहा है, पूरे interval में increasing नहीं।''',
     T(n, 'I:   (e⁻ˣ)′ = −e⁻ˣ < 0   →  decreasing', size=31, color='red'),
     T(n + 1, 'II:  (x² − sin x)′ = 2x − cos x = −1 at x = 0   →  not increasing near 0', size=31, color='red'))
beat(p, '''तीसरा: chain rule से 3x square by 2 root of x cube plus 1. यह कभी negative नहीं, zero सिर्फ x बराबर zero पर। तो increasing. सिर्फ three. Answer A.''',
     T(n + 2, 'III: (√(x³ + 1))′ = 3x² / (2√(x³ + 1)) ≥ 0   →  increasing', size=31, color='green'),
     *Ans(n + 4, 'Answer (A): III only'),
     Stamp(1500, 120, '1 MARK', rot=-6))

p = page('Local Maxima & Minima', 3)
beat(p, '''Local maximum: पहाड़ की चोटी, आस-पास के सारे points उससे नीचे। Local minimum: घाटी का तल। Smooth function में इन points पर slope zero होता है: f dash बराबर zero. इन्हें critical points कहते हैं।''',
     *Plot(1160, L(0) - 20, 560, 380, (-2.6, 2.6), (-3, 3),
           [(lambda x: x ** 3 - 3 * x, 'blue', (-2.2, 2.2))],
           dots=[(-1, 2, 'red', 'local max', -150, -14), (1, -2, 'green', 'local min', 22, 40)]),
     T(0, 'local max = a peak,   local min = a valley', size=33, font='bold', color='black'),
     T(1, "smooth f:  f′(a) = 0 there   (critical points)", size=31, color='blue'))
beat(p, '''कौन सा max है और कौन सा min? Second derivative test. f double dash negative, तो curve नीचे मुड़ रही है: maximum. f double dash positive, तो ऊपर मुड़ रही है: minimum. Zero हो, तो दोनों तरफ f dash का sign check करो।''',
     T(3, "second derivative test at a critical point:", size=31, font='bold', color='black'),
     T(4, "f″ < 0  →  local MAX        f″ > 0  →  local MIN", size=32, color='red'),
     T(5, "f″ = 0  →  check the sign of f′ on both sides", size=31, color='blue'))
beat(p, '''एक और बात: corner point पर भी max या min हो सकता है, जहाँ derivative exist ही नहीं करता। जैसे minus mod x का zero पर maximum है।''',
     T(8, 'a corner can also be a max or min  (e.g.  −|x|  has a max at 0)', size=31, color='blue'),
     T(13, 'graph:  x³ − 3x   (max at −1, min at 1)', x=1160, size=26, color='grey'),
     Stamp(900, 120, 'PEAKS', rot=-6))

# ---------------------------------------------------------------- PYQ 11
qpage(11, 'GATE 2023, Q28 · 1 mark', 'CS-2023-Q28.png', '''GATE 2023, MSQ. f of x बराबर x cube plus 15 x square minus 33x minus 36. Local maximum और local minimum के बारे में कौन से statements सही हैं? Pause कीजिए।''', 3, maxh=680)
p = page('PYQ 11 · Solution', 3)
beat(p, '''f dash: 3x square plus 30x minus 33, यानी 3 into x square plus 10x minus 11, यानी 3 into x plus 11, into x minus 1. Critical points: minus 11 और 1.''',
     T(0, "f′(x) = 3x² + 30x − 33 = 3(x² + 10x − 11) = 3(x + 11)(x − 1)", size=32, color='blue'),
     T(1, 'critical points:  x = −11  and  x = 1', size=32, color='blue'))
beat(p, '''f double dash: 6x plus 30. x बराबर minus 11 पर, minus 66 plus 30, minus 36, negative: local maximum. x बराबर 1 पर, 36, positive: local minimum. तो दोनों हैं। Answer: B और D.''',
     T(3, "f″(x) = 6x + 30", size=32, color='blue'),
     T(4, 'x = −11:  f″ = −36 < 0   →  local MAX        x = 1:  f″ = 36 > 0   →  local MIN', size=31, color='green'),
     *Ans(6, 'Answer: (B), (D)'),
     Stamp(1500, 120, 'MSQ', rot=-6))

# ---------------------------------------------------------------- PYQ 12
qpage(12, 'GATE 2026 Set 1, Q46 · 2 marks', 'CS-2026-S1-Q46c.png', '''GATE 2026 set 1, दो marks, MSQ. f of x बराबर mod x by 2 minus x, into x minus mod x by 2. कौन से statements सही हैं? Local maximum, local minimum, f dash continuous, या f dash differentiable नहीं? Pause कीजिए।''', 3, maxh=600)
p = page('PYQ 12 · Solution', 3)
beat(p, '''Trick: दोनों brackets एक दूसरे के negative हैं। तो f of x बराबर minus, x minus mod x by 2, का square. Square कभी negative नहीं, तो f हमेशा zero या उससे कम, और f of zero बराबर zero.''',
     T(0, 'the two brackets are negatives:   f(x) = −(x − |x|/2)²  ≤ 0,   f(0) = 0', size=32, color='blue'),
     T(1, 'x ≥ 0:  f = −x²/4          x < 0:  f = −(3x/2)² = −9x²/4', size=32, color='blue'),
     *Plot(1280, L(3) - 20, 420, 280, (-1.6, 1.6), (-2.4, 0.5),
           [(lambda x: -x * x / 4 if x >= 0 else -9 * x * x / 4, 'red', (-1, 1.6))], dots=[(0, 0, 'blue', 'max')]))
beat(p, '''तो zero पर सबसे ऊँचा point: local maximum, A सही। दोनों तरफ function नीचे जाता रहता है, कोई local minimum नहीं, B गलत।''',
     T(3, '(A) ✓  0 is the highest point:  local max', size=32, color='green'),
     T(4, '(B) ✗  f keeps falling on both sides:  no local min', size=32, color='red'))
beat(p, '''f dash: right side minus x by 2, left side minus 9x by 2. Zero पर दोनों zero, तो f dash continuous है, C सही। लेकिन f dash के slopes: minus half और minus 9 by 2, अलग. तो f dash zero पर differentiable नहीं, D सही। Answer: A, C, D.''',
     T(6, "f′ = −x/2 (x > 0),   −9x/2 (x < 0);   both 0 at x = 0", size=31, color='blue'),
     T(7, "(C) ✓  f′ is continuous", size=32, color='green'),
     T(8, "(D) ✓  slopes of f′:  −1/2  vs  −9/2   →  f′ not differentiable at 0", size=31, color='green'),
     *Ans(10, 'Answer: (A), (C), (D)'),
     Stamp(1500, 120, 'MSQ', rot=-6))

p = page('Mean Value Theorem', 3)
beat(p, '''Mean Value Theorem: f, a से b तक continuous हो, और बीच में differentiable. तो बीच में कोई point c ज़रूर है, जहाँ slope, बराबर f of b minus f of a, by b minus a. यानी tangent, chord के parallel.''',
     T(0, 'f continuous on [a, b], differentiable on (a, b)   ⇒   some c in (a, b) with', size=31, color='black'),
     Box(180, L(1) + 4, 900, 80, None, 'red', fill='yellow'),
     T(2, "f′(c) = (f(b) − f(a)) / (b − a)", x=220, size=38, font='bold', color='red'),
     *Plot(1200, L(1), 500, 330, (0, 4), (0, 4),
           [(lambda x: 0.6 + 1.6 * x - 0.3 * x * x, 'blue', (0.3, 3.7)),
            (lambda x: 1.053 + 0.4 * (x - 0.3), 'green', (0.3, 3.7)),
            (lambda x: 2.6 + 0.4 * (x - 2), 'red', (1.0, 3.0))],
           dots=[(0.3, 1.053, 'green', 'a'), (3.7, 2.413, 'green', 'b'), (2, 2.6, 'red', 'c')]))
beat(p, '''Simple words में: अगर आपकी average speed 60 है, तो कभी न कभी speedometer ठीक 60 दिखाएगा। GATE में use: slope पर limit दी हो, तो f of b की limit निकल जाती है।''',
     T(5, 'average speed 60  ⇒  at some moment the speedometer shows exactly 60', size=31, color='blue'),
     T(6, "use:  a bound on f′  gives a bound on  f(b) − f(a)", size=31, font='bold', color='black'),
     T(9, 'green = chord,  red = tangent at c  (parallel)', x=1200, size=26, color='grey'),
     Stamp(900, 120, 'MVT', rot=-6))

# ---------------------------------------------------------------- PYQ 13
p, n = qinline(13, 'GATE 2021 Set 2, Q35 · 1 mark', 'CS-2021-S2-Q35.png', '''GATE 2021 set 2. f, minus 3 से 3 तक continuous और differentiable, और हर x पर f dash 2 या उससे कम. f of minus 3 बराबर 7. f of 3 ज़्यादा से ज़्यादा कितना? Pause कीजिए।''', 3, maxh=200)
beat(p, '''Mean value theorem: f of 3 minus f of minus 3, बराबर f dash of c, into 3 minus minus 3, यानी 6. f dash of c, 2 से ज़्यादा नहीं। तो f of 3 minus 7, 12 से ज़्यादा नहीं। f of 3, 19 से ज़्यादा नहीं।''',
     T(n, 'MVT:   f(3) − f(−3) = f′(c) · (3 − (−3)) = 6 f′(c)', size=33, color='blue'),
     T(n + 1, 'f′(c) ≤ 2   ⇒   f(3) − 7 ≤ 12   ⇒   f(3) ≤ 19', size=35, font='bold', color='green'),
     T(n + 2, 'common mistake: interval length is 6, not 3', size=30, color='red'),
     *Ans(n + 4, 'Answer: 19'),
     Stamp(1500, 120, 'NAT', rot=-6))

p = page('Even & Odd Functions', 3)
beat(p, '''Even function: f of minus x बराबर f of x, graph y-axis पर mirror, जैसे x square, cos x. Odd function: f of minus x बराबर minus f of x, जैसे x cube, sin x. Polynomial में even powers, even part हैं, और odd powers, odd part.''',
     T(0, 'even:  f(−x) = f(x)    e.g. x², x⁴, cos x', size=32, color='blue'),
     T(1, 'odd:   f(−x) = −f(x)   e.g. x, x³, sin x', size=32, color='blue'),
     T(2, 'polynomial:  even powers = even part,   odd powers = odd part', size=32, color='blue'))
beat(p, '''दो useful facts. f of x plus f of minus x में odd powers cancel, सिर्फ even powers बचती हैं, double होकर। f of x minus f of minus x में even powers cancel, odd बचती हैं। और derivative लेने पर power एक कम होती है: even power, odd बन जाती है।''',
     T(4, 'f(x) + f(−x) = 2 × (even powers only)', size=33, font='bold', color='black'),
     T(5, 'f(x) − f(−x) = 2 × (odd powers only)', size=33, font='bold', color='black'),
     T(6, 'differentiate:  x^(2k) → 2k x^(2k−1)   (even power becomes odd)', size=31, color='red'),
     Stamp(1500, 120, 'SYMMETRY', rot=-6))

# ---------------------------------------------------------------- PYQ 14
p, n = qinline(14, 'GATE 2016 Set 2, Q12 · 1 mark', 'CS-2016-S2-Q12.png', '''GATE 2016 set 2. f एक polynomial, g उसका derivative. f of x plus f of minus x की degree 10 है। g of x minus g of minus x की degree? Pause कीजिए।''', 3, maxh=100)
beat(p, '''f of x plus f of minus x में सिर्फ even powers बचती हैं। Degree 10, तो f की सबसे बड़ी even power, x to the 10. g of x minus g of minus x में, g की सिर्फ odd powers बचती हैं।''',
     T(n, 'f(x) + f(−x) keeps even powers of f:  degree 10  ⇒  highest even power in f is x¹⁰', size=30, color='blue'),
     T(n + 1, 'g(x) − g(−x) keeps the odd powers of g = f′', size=31, color='blue'))
beat(p, '''g की odd powers, f की even powers से आती हैं: x to the 10 का derivative 10 x to the 9. f में कोई x to the 11 भी हो, तो वो g में x to the 10 बनेगा, even, जो cancel हो जाएगा। तो answer 9.''',
     T(n + 3, 'odd powers of g come from EVEN powers of f:   x¹⁰ → 10x⁹', size=31, color='blue'),
     T(n + 4, 'an x¹¹ in f gives 11x¹⁰ in g: even, it cancels', size=31, color='blue'),
     T(n + 5, 'degree = 9', size=38, font='bold', color='green'),
     *Ans(n + 7, 'Answer: 9'),
     Stamp(1500, 120, 'NAT', rot=-6))
