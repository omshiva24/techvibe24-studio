# ===================================================================================== PART 4: INTEGRATION
chapter(4, 'Part four: integration. छह PYQs, और symmetry की tricks जिनसे कुछ questions बिना calculation के हो जाते हैं।')

p = page('Integration Basics', 4)
beat(p, '''Integration, derivative का उल्टा है, और definite integral, graph के नीचे का area. कुछ basic results: x to the n का integral, x to the n plus 1 by n plus 1. 1 by x का ln x. e to the x का e to the x. sin का minus cos, और cos का sin.''',
     Tab(180, 208, [380, 380, 380, 380], 54, [['f(x)', '∫ f(x) dx', 'f(x)', '∫ f(x) dx'],
         ['xⁿ  (n ≠ −1)', 'xⁿ⁺¹/(n + 1)', 'sin x', '−cos x'], ['1/x', 'ln x', 'cos x', 'sin x'], ['eˣ', 'eˣ', '1/x²', '−1/x']],
         color='blue', size=30, fills={(0, 0): 'sky', (0, 1): 'sky', (0, 2): 'sky', (0, 3): 'sky'}))
beat(p, '''Definite integral: antiderivative F निकालो, फिर upper limit पर value minus lower limit पर value. F of b minus F of a.''',
     T(6, '∫ₐᵇ f(x) dx = F(b) − F(a),   where F′ = f', size=34, font='bold', color='black'))
beat(p, '''दो techniques. Substitution: अंदर की चीज़ को u बना दो, और limits भी बदल दो। By parts: दो functions का product हो, तो integral of u dv, बराबर u v minus integral of v du. u चुनने के लिए ILATE order: inverse, log, algebraic, trig, exponential. Log हो तो उसे ही u बनाओ।''',
     T(8, 'Substitution:  u = g(x),  du = g′(x) dx,  and CHANGE THE LIMITS', size=31, color='blue'),
     T(9, 'By parts:   ∫ u dv = u v − ∫ v du', size=33, font='bold', color='red'),
     T(10, 'pick u by ILATE:  Inverse trig, Log, Algebraic, Trig, Exponential', size=31, color='blue'),
     Stamp(1500, 120, 'BASICS', rot=-6))

# ---------------------------------------------------------------- PYQ 15
qpage(15, 'GATE 2025 Set 2, Q12 · 1 mark', 'CS-2025-S2-Q12c.png', '''GATE 2025 set 2. x बड़ा 1 से, और integral 1 से x तक, t ln t dt, बराबर 1 by 4. x की value? Pause कीजिए।''', 4, maxh=600)
p = page('PYQ 15 · Solution', 4)
beat(p, '''By parts, ILATE से u बराबर ln t, और dv बराबर t dt. तो v बराबर t square by 2. Integral बनता है: t square by 2 ln t, minus integral of t by 2, यानी t square by 2 ln t, minus t square by 4.''',
     T(0, 'by parts:  u = ln t,  dv = t dt   ⇒   v = t²/2', size=32, color='blue'),
     T(1, '∫ t ln t dt = (t²/2) ln t − ∫ (t²/2)(1/t) dt = (t²/2) ln t − t²/4', size=32, color='blue'))
beat(p, '''1 से x तक: x square by 2 ln x, minus x square by 4, plus 1 by 4, क्योंकि t बराबर 1 पर ln 1 zero है। इसे 1 by 4 के बराबर रखो: x square by 2 ln x, बराबर x square by 4. तो ln x बराबर half, x बराबर root e. Answer A.''',
     T(3, 'from 1 to x:   (x²/2) ln x − x²/4 + 1/4   (ln 1 = 0)', size=32, color='blue'),
     T(4, '= 1/4   ⇒   (x²/2) ln x = x²/4   ⇒   ln x = 1/2   ⇒   x = √e', size=33, font='bold', color='green'),
     *Ans(6, 'Answer (A): √e'),
     Stamp(1500, 120, '1 MARK', rot=-6))

# ---------------------------------------------------------------- PYQ 16
p, n = qinline(16, 'GATE 2018, Q26 · 1 mark', 'CS-2018-Q26.png', '''GATE 2018. integral zero से pi by 4 तक, x cos x square dx. Pi बराबर 3.14 लेकर, three decimal places तक. Pause कीजिए।''', 4, maxh=130)
beat(p, '''x square अंदर है, और बाहर x है, जो x square के derivative का आधा है। Substitution: u बराबर x square, du बराबर 2x dx. तो x dx बराबर du by 2. Limits भी बदलो: zero से, pi by 4 का square, यानी 0.785 का square, लगभग 0.616.''',
     T(n, 'u = x²,   du = 2x dx   ⇒   x dx = du/2', size=33, color='blue'),
     T(n + 1, 'limits:  0 → 0,    π/4 = 0.785 → (0.785)² ≈ 0.616', size=33, color='blue'))
beat(p, '''Integral बनता है: half, integral of cos u du, zero से 0.616 तक. यानी half sin of 0.616. Radians में sin 0.616 लगभग 0.578, तो answer लगभग 0.289. Calculator radians mode में रखना।''',
     T(n + 3, '(1/2) ∫ cos u du  (u from 0 to 0.616)  = (1/2) sin(0.616) ≈ (1/2)(0.578) ≈ 0.289', size=33, font='bold', color='green'),
     T(n + 4, 'calculator in RADIANS mode', size=30, color='red'),
     *Ans(n + 6, 'Answer: ≈ 0.289   (key: 0.27 to 0.30)'),
     Stamp(1500, 120, 'NAT', rot=-6))

# ---------------------------------------------------------------- PYQ 17
p, n = qinline(17, 'GATE 2017 Set 2, Q20 · 1 mark', 'CS-2017-S2-Q20.png', '''GATE 2017 set 2. f of x बराबर R sin of pi x by 2, plus S. f dash of half, बराबर root 2, और integral zero से 1 तक f of x dx, बराबर 2R by pi. R और S? Pause कीजिए।''', 4, maxh=340)
beat(p, '''पहली condition: f dash बराबर R pi by 2, cos of pi x by 2. x बराबर half पर cos of pi by 4, यानी 1 by root 2. तो R pi by 2 root 2, बराबर root 2. R बराबर 4 by pi.''',
     T(n, "f′(x) = R(π/2) cos(πx/2);   at x = ½:   R(π/2)(1/√2) = √2   ⇒   R = 4/π", size=31, color='blue'))
beat(p, '''दूसरी condition: R sin of pi x by 2 का integral, zero से 1 तक, R into 2 by pi, into 1 minus cos pi by 2, यानी 2R by pi. S का integral, S. तो total 2R by pi plus S, बराबर 2R by pi. S बराबर zero. Answer C.''',
     T(n + 1, "∫₀¹ R sin(πx/2) dx = R(2/π)(1 − cos(π/2)) = 2R/π;     ∫₀¹ S dx = S", size=31, color='blue'),
     T(n + 2, '2R/π + S = 2R/π   ⇒   S = 0', size=35, font='bold', color='green'),
     *Ans(n + 4, 'Answer (C): 4/π and 0'),
     Stamp(1500, 120, '1 MARK', rot=-6))

p = page('Symmetry Tricks', 4)
beat(p, '''अब symmetry की tricks. Odd function का integral, minus a से a तक, हमेशा zero: left side का area, right side के area को cancel कर देता है। Even function का, दोगुना of zero से a तक।''',
     T(0, 'odd f over [−a, a]:   ∫ f dx = 0', size=34, font='bold', color='red'),
     T(1, 'even f over [−a, a]:   ∫ f dx = 2 ∫₀ᵃ f dx', size=34, font='bold', color='black'),
     *Plot(1250, L(0) - 20, 440, 300, (-1.5, 1.5), (-3, 3), [(lambda x: x ** 3, 'red', (-1.4, 1.4))], notes=[(0.95, 0.5, '+ area', 'green'), (-1.42, -0.5, '− area', 'red')]))
beat(p, '''Multiple integral, यानी dz dy dx, जिसकी सारी limits numbers हों: हर variable अलग अलग integrate करो। और हर variable पर भी यही odd trick लगती है।''',
     T(4, 'triple integral with number limits:  integrate one variable at a time', size=31, color='blue'),
     T(5, 'the odd trick works for each variable separately', size=31, color='blue'))
beat(p, '''आखिरी trick, a plus b minus x: integral a से b तक f of x, बराबर integral a से b तक f of a plus b minus x. दोनों को जोड़ो, तो अक्सर कुछ simple बन जाता है।''',
     Box(180, L(7) + 4, 1300, 80, None, 'green', fill='green'),
     T(8, '∫ₐᵇ f(x) dx = ∫ₐᵇ f(a + b − x) dx', x=220, size=38, font='bold', color='black'),
     T(10, 'add the two forms → often something very simple', size=31, color='blue'),
     Stamp(900, 120, 'NO CALCULATION', rot=-6))

# ---------------------------------------------------------------- PYQ 18
qpage(18, 'GATE 2026 Set 2, Q27 · 1 mark', 'CS-2026-S2-Q27c.png', '''GATE 2026 set 2, MSQ. I of a बराबर integral minus 1 से 1 तक, 3x square minus a x plus 1, dx. कौन से statements सही हैं? Pause कीजिए।''', 4, maxh=620)
p = page('PYQ 18 · Solution', 4)
beat(p, '''Term by term. 3x square का integral, x cube, minus 1 से 1: 1 minus minus 1, दो. 1 का integral, दो. और a x, odd function, symmetric interval पर: zero. a की value कुछ भी हो।''',
     T(0, '∫₋₁¹ 3x² dx = [x³] = 2        ∫₋₁¹ 1 dx = 2', size=33, color='blue'),
     T(1, '∫₋₁¹ a x dx = 0   (odd function, symmetric interval)', size=33, color='red'))
beat(p, '''तो I of a बराबर 4, हमेशा. a पर depend नहीं करता: A सही, B गलत। 4 positive है: C सही। Negative कभी नहीं: D गलत। Answer: A और C.''',
     T(3, 'I(a) = 4  for every a', size=38, font='bold', color='green'),
     T(4, '(A) ✓ independent of a     (B) ✗     (C) ✓ 4 > 0     (D) ✗ never negative', size=31, color='blue'),
     *Ans(6, 'Answer: (A), (C)'),
     Stamp(1500, 120, 'MSQ', rot=-6))

# ---------------------------------------------------------------- PYQ 19
p, n = qinline(19, 'GATE 2023, Q31 · 1 mark', 'CS-2023-Q31.png', '''GATE 2023. Triple integral: x minus 3 से 3, y minus 2 से 2, z minus 1 से 1. Function 4 x square y, minus z cube. Value? Pause कीजिए।''', 4, maxh=290)
beat(p, '''दो हिस्से करो। 4 x square y: y में odd है, और y minus 2 से 2, symmetric. तो यह हिस्सा zero. z cube: z में odd, z minus 1 से 1. यह भी zero. Total zero. एक भी integral calculate नहीं किया।''',
     T(n, '4x²y  is odd in y,  y ∈ [−2, 2]   →   0', size=33, color='blue'),
     T(n + 1, 'z³  is odd in z,  z ∈ [−1, 1]   →   0', size=33, color='blue'),
     T(n + 2, 'total = 0 − 0 = 0   (no integration needed!)', size=36, font='bold', color='green'),
     *Ans(n + 4, 'Answer: 0'),
     Stamp(1500, 120, 'NAT', rot=-6))

# ---------------------------------------------------------------- PYQ 20
p, n = qinline(20, 'GATE 2024 Set 2, Q16 · 1 mark', 'CS-2024-S2-Q16c.png', '''आज का last PYQ, GATE 2024 set 2. f continuous है, और f of x बराबर 1 minus f of 2 minus x. Integral zero से 2 तक f of x dx? Pause कीजिए।''', 4, maxh=380)
beat(p, '''Condition को लिखो: f of x plus f of 2 minus x, बराबर 1. I बराबर integral zero से 2, f of x. a plus b minus x trick: I यह भी है, integral zero से 2, f of 2 minus x.''',
     T(n, 'f(x) + f(2 − x) = 1;     I = ∫₀² f(x) dx = ∫₀² f(2 − x) dx   (a + b − x trick)', size=31, color='blue'))
beat(p, '''दोनों जोड़ो: 2I बराबर integral zero से 2, of 1, यानी 2. तो I बराबर 1. Answer B. Check: f of x बराबर half, हमेशा, condition satisfy करता है, और उसका integral भी 1.''',
     T(n + 1, '2I = ∫₀² [f(x) + f(2 − x)] dx = ∫₀² 1 dx = 2   ⇒   I = 1', size=34, font='bold', color='green'),
     T(n + 2, 'check:  f(x) = ½ satisfies the rule, and ∫₀² ½ dx = 1  ✓', size=31, color='blue'),
     *Ans(n + 4, 'Answer (B): 1'),
     Stamp(1500, 120, '1 MARK', rot=-6))
