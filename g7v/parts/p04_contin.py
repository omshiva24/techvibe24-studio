# ===================================================================================== PART 4: CONTINUOUS DISTRIBUTIONS
chapter(4, 'Part four: continuous random variables. PDF, uniform, exponential, और normal distribution. सात PYQs.')

p = page('Continuous Random Variable: the PDF', 4)
beat(p, '''अब X कोई भी real value ले सकता है, जैसे किसी bulb की lifetime. यहाँ हर exact value की probability zero होती है। इसलिए probability density function, PDF, use करते हैं। Rule: f of x कभी negative नहीं, और curve के नीचे का total area 1.''',
     *Plot(1250, L(0) - 30, 520, 330, (0, 4.2), (0, 0.8), [(lambda x: 0.75 * x * math.exp(-0.9 * x) * 2.2 if x >= 0 else None, 'blue', (0, 4.1))],
           notes=[(1.2, 0.08, 'area = P(a ≤ X ≤ b)', 'red')]),
     Ln([(1250 + 520 * 0.8 / 4.2, L(6) - 30), (1250 + 520 * 0.8 / 4.2, L(0) + 60)], 'red', 3),
     Ln([(1250 + 520 * 1.8 / 4.2, L(6) - 30), (1250 + 520 * 1.8 / 4.2, L(0) + 60)], 'red', 3),
     T(0, 'continuous X: any real value;   P(X = exact c) = 0', size=31, color='blue'),
     T(1, 'PDF f(x):   f(x) ≥ 0   and   total area = ∫ f(x) dx = 1', size=32, font='bold', color='black'))
beat(p, '''Probability बराबर area. X, a और b के बीच हो, इसकी probability बराबर a से b तक f का integral.''',
     T(3, '[h:P(a ≤ X ≤ b) = ∫ₐᵇ f(x) dx]   (area)', size=32, color='black'))
beat(p, '''CDF, यानी capital F of x, बराबर P of X less than or equal to x. Median वह point है जहाँ CDF half हो जाए: आधा area बाईं तरफ, आधा दाईं तरफ। और mean बराबर x into f of x का integral.''',
     T(5, 'CDF:  F(x) = P(X ≤ x)', size=31, color='blue'),
     T(6, 'median m:  F(m) = 1/2   (half the area on each side)', size=31, color='blue'),
     T(7, 'mean:  E[X] = ∫ x f(x) dx', size=31, color='blue'),
     Stamp(1500, 120, 'AREA = P', rot=-6))

# ---------------------------------------------------------------- PYQ 27
p, n = qinline(27, 'GATE 2016 Set 1, Q14 · 1 mark', 'CS-2016-S1-Q14.png', '''GATE 2016 set 1. Interval a से 1 पर PDF 1 by x square, बाहर zero. a की value? Pause कीजिए।''')
beat(p, '''Total area 1 होना चाहिए। 1 by x square का integral minus 1 by x है। a से 1 तक: minus 1 plus 1 by a.''',
     T(n, 'total area = 1:    ∫ₐ¹ 1/x² dx = [−1/x]ₐ¹ = −1 + 1/a', size=33, color='blue'))
beat(p, '''यह 1 के बराबर: 1 by a बराबर 2, तो a बराबर half. Answer zero point five.''',
     T(n + 2, '−1 + 1/a = 1   →   1/a = 2   →   a = 0.5', size=34, font='bold', color='black'),
     *Ans(n + 4, 'Answer: a = 0.5'),
     Stamp(1500, 120, 'NAT', rot=-6))

# ---------------------------------------------------------------- PYQ 28
p, n = qinline(28, 'GATE 2025 Set 1, Q58 · 2 marks', 'CS-2025-S1-Q58.png', '''GATE 2025 set 1, दो marks. PDF C x square, 1 से 4 के बीच. x, 2 और 3 के बीच हो, इसकी probability? Pause कीजिए।''')
beat(p, '''पहले C निकालो: total area 1. x square का integral x cube by 3. 1 से 4 तक: 64 minus 1, 63, by 3, यानी 21. तो 21 C बराबर 1, C बराबर 1 by 21.''',
     T(n, 'C ∫₁⁴ x² dx = C (64 − 1)/3 = 21C = 1   →   C = 1/21', size=33, color='blue'))
beat(p, '''अब 2 से 3 तक area: 27 minus 8, 19, by 3, into 1 by 21. यानी 19 by 63, zero point three zero two.''',
     T(n + 2, 'P(2 ≤ x ≤ 3) = (1/21) · (27 − 8)/3 = 19/63 = 0.3016…', size=33, font='bold', color='black'),
     *Ans(n + 4, 'Answer: 0.302'),
     Stamp(1500, 120, 'NAT', rot=-6))

p = page('Uniform Distribution', 4)
beat(p, '''Uniform distribution a से b: हर जगह same height, 1 by b minus a. Graph एक flat rectangle, जिसका area 1.''',
     *Plot(1240, L(0) - 20, 520, 300, (0, 7), (0, 0.4), [(lambda x: 0.25 if 1.5 <= x <= 5.5 else None, 'blue', (1.5, 5.5))],
           notes=[(1.3, -0.06, 'a', 'black'), (5.35, -0.06, 'b', 'black'), (2.1, 0.29, 'height 1/(b − a)', 'blue')]),
     Ln([(1240 + 520 * 1.5 / 7, L(0) - 20 + 300), (1240 + 520 * 1.5 / 7, L(0) - 20 + 300 - 300 * 0.25 / 0.4)], 'blue', 5),
     Ln([(1240 + 520 * 5.5 / 7, L(0) - 20 + 300), (1240 + 520 * 5.5 / 7, L(0) - 20 + 300 - 300 * 0.25 / 0.4)], 'blue', 5),
     T(0, 'Uniform(a, b):   f(x) = 1/(b − a)   on (a, b)', size=33, font='bold', color='black'))
beat(p, '''इसलिए probability बस length का ratio है: interval की length, divided by b minus a. Mean बीच का point, a plus b by 2, और variance b minus a का square by 12.''',
     T(2, '[h:P(X in an interval) = its length / (b − a)]', size=32, color='black'),
     T(3, 'mean = (a + b)/2,    Var = (b − a)²/12', size=32, color='blue'))
beat(p, '''Uniform questions में trick यही है: condition को x की एक range में बदलो, फिर length नापो।''',
     T(5, 'method:  turn the condition into a range of x, then measure its length', size=31, color='red'),
     Stamp(900, 120, 'FLAT', rot=-6))

# ---------------------------------------------------------------- PYQ 29
p, n = qinline(29, 'GATE 2019, Q57 · 2 marks', 'CS-2019-Q57.png', '''GATE 2019, दो marks. Y uniform है 1 से 6 के open interval में। Polynomial 3 x square plus 6 x Y plus 3 Y plus 6 के सिर्फ real roots हों, इसकी probability? Pause कीजिए।''')
beat(p, '''Real roots के लिए discriminant, b square minus 4 a c, zero या ज़्यादा. यहाँ a 3, b 6 Y, c 3 Y plus 6. तो 36 Y square minus 12 into 3 Y plus 6. 36 से divide करो: Y square minus Y minus 2, zero या ज़्यादा।''',
     T(n, 'real roots:  b² − 4ac ≥ 0:    (6Y)² − 4·3·(3Y + 6) = 36Y² − 36Y − 72 ≥ 0', size=31, color='blue'),
     T(n + 1, '÷ 36:   Y² − Y − 2 = (Y − 2)(Y + 1) ≥ 0   →   Y ≥ 2  or  Y ≤ −1', size=31, color='blue'))
beat(p, '''Y तो 1 से 6 में है, तो condition: Y कम से कम 2. Length 2 से 6, चार. Total length पाँच. Probability 4 by 5, zero point eight.''',
     T(n + 3, 'Y in (1, 6):  need Y ≥ 2   →   P = length(2, 6) / length(1, 6) = 4/5', size=32, font='bold', color='black'),
     *Ans(n + 5, 'Answer: 0.8'),
     Stamp(1500, 120, 'UNIFORM', rot=-6))

# ---------------------------------------------------------------- PYQ 30
p, n = qinline(30, 'GATE 2025 Set 2, Q65 · 2 marks', 'CS-2025-S2-Q65.png', '''GATE 2025 set 2, दो marks. Zero से 1 के interval को एक uniform random point पर दो हिस्सों में काटा। जिस हिस्से में zero point four है, उसकी expected length? Pause कीजिए।''')
beat(p, '''Cut point U. U zero point four से पहले हो, तो zero point four दाईं piece में, length 1 minus U. U zero point four के बाद हो, तो बाईं piece में, length U.''',
     T(n, 'cut at U:    U < 0.4  →  piece (U, 1) has 0.4, length 1 − U;      U > 0.4  →  piece (0, U), length U', size=28, color='blue'))
beat(p, '''Expected length: zero से zero point four तक 1 minus u का integral, plus zero point four से 1 तक u का integral. पहला zero point four minus zero point zero eight, zero point three two. दूसरा 1 minus zero point one six, by 2, zero point four two. Total zero point seven four.''',
     T(n + 2, 'E = ∫ (1 − u) du  [0 to 0.4]  +  ∫ u du  [0.4 to 1]  =  (0.4 − 0.08) + (1 − 0.16)/2 = 0.32 + 0.42', size=30, color='blue'),
     *Ans(n + 4, 'Answer: 0.74'))
beat(p, '''Half से ज़्यादा क्यों? क्योंकि लंबी piece में किसी fixed point के होने का chance ज़्यादा होता है।''',
     T(n + 6, 'more than 1/2: a longer piece is more likely to contain the point', size=29, color='grey'),
     Stamp(1500, 120, 'NAT', rot=-6))

p = page('Exponential & Normal Distributions', 4)
beat(p, '''Exponential: lifetimes और waiting times के लिए. PDF lambda e to the minus lambda x, x zero या ज़्यादा. Mean 1 by lambda. और सबसे useful: X, t से ज़्यादा हो, इसकी probability e to the minus lambda t.''',
     T(0, 'Exponential(λ):  f(x) = λe⁻λˣ,  x ≥ 0;     mean = 1/λ,   Var = 1/λ²', size=32, font='bold', color='black'),
     T(1, '[h:P(X > t) = e⁻λᵗ]      (lifetimes, waiting times;  memoryless)', size=31, color='black'))
beat(p, '''Normal, यानी Gaussian: bell curve. Formula: 1 by sigma root 2 pi, into e to the minus, x minus mu का square, by 2 sigma square. Mean mu, variance sigma square.''',
     T(3, 'Normal N(μ, σ²):   f(x) = 1/(σ√(2π)) · e^(−(x − μ)²/(2σ²))', size=32, font='bold', color='black'),
     T(4, 'mean μ,   variance σ²;    μ = 0, σ = 1: standard normal', size=31, color='blue'))
beat(p, '''Bell curve mu के चारों तरफ symmetric है। तो mean, median और mode तीनों mu. आधा area mu के बाईं तरफ: P of X less than or equal to mu, half.''',
     *Plot(1180, L(7) - 20, 330, 220, (0, 4), (0, 2.2), [(lambda x: 2 * math.exp(-2 * x), 'blue', (0, 3.9))], notes=[(1.2, 1.4, 'exponential', 'blue')]),
     *Plot(1540, L(7) - 20, 330, 220, (-3.2, 3.2), (0, 0.5), [(lambda x: 0.4 * math.exp(-x * x / 2), 'red', (-3.1, 3.1))], notes=[(0.6, 0.42, 'normal', 'red')]),
     T(7, 'symmetric about μ:', size=31, color='blue'),
     T(8, 'mean = median = mode = μ', size=31, color='blue'),
     T(9, 'P(X ≤ μ) = 1/2', size=34, font='bold', color='red'),
     Stamp(1500, 120, 'BELL', rot=-6))

# ---------------------------------------------------------------- PYQ 31
p, n = qinline(31, 'GATE 2021 Set 1, Q28 · 1 mark', 'CS-2021-S1-Q28.png', '''GATE 2021 set 1. Component की lifetime exponential है, parameter 2. Lifetime expected lifetime से ज़्यादा हो, इसकी probability? Pause कीजिए।''')
beat(p, '''Lambda 2, तो mean 1 by 2. P of X greater than half: e to the minus 2 into half, यानी e to the minus 1.''',
     T(n, 'λ = 2:   mean = 1/2;      P(X > 1/2) = e^(−2 · 1/2) = e⁻¹', size=33, color='blue'))
beat(p, '''e to the minus 1, 1 by 2 point 7 1 8, यानी zero point three seven. Bonus: lambda कुछ भी हो, mean से ज़्यादा होने का chance हमेशा e to the minus 1.''',
     T(n + 2, 'e⁻¹ = 1/2.718 = 0.3679…', size=34, font='bold', color='black'),
     T(n + 3, 'bonus: for ANY λ,  P(X > mean) = e^(−λ · 1/λ) = e⁻¹', size=30, color='grey'),
     *Ans(n + 5, 'Answer: 0.37'),
     Stamp(1500, 120, 'NAT', rot=-6))

# ---------------------------------------------------------------- PYQ 32
qpage(32, 'GATE 2026 Set 2, Q14 · 1 mark', 'CS-2026-S2-Q14c.png', '''GATE 2026 set 2. PDF: 1 by 3 root 2 pi, into e to the minus x square by 18, पूरी real line पर. X के बारे में कौन सा statement सही है? Pause कीजिए।''', 4, maxh=720)
p = page('PYQ 32 · Solution', 4)
beat(p, '''Normal के formula से मिलाओ। आगे 1 by sigma root 2 pi, यहाँ 1 by 3 root 2 pi, तो sigma 3. Power में x minus mu square by 2 sigma square: x square by 18, यानी mu zero और 2 sigma square 18, sigma square 9. Match!''',
     T(0, 'compare with  1/(σ√(2π)) · e^(−(x − μ)²/(2σ²)):', size=32, color='black'),
     T(1, '1/(3√(2π))  →  σ = 3;        x²/18 = (x − 0)²/(2 · 9)  →  μ = 0,  σ² = 9', size=32, color='blue'))
beat(p, '''तो X normal है, mean zero, variance 9. बाकी: exponential सिर्फ positive x पर होता है, Poisson discrete है, और uniform flat होता है। Answer B.''',
     T(3, 'X ~ N(0, 9)', size=36, font='bold', color='green'),
     T(4, 'exponential: only x ≥ 0;    Poisson: whole numbers only;    uniform: flat', size=31, color='red'),
     *Ans(6, 'Answer (B): X is a normal random variable'),
     Stamp(1500, 120, '1 MARK', rot=-6))

# ---------------------------------------------------------------- PYQ 33
p, n = qinline(33, 'GATE 2017 Set 1, Q29 · 1 mark', 'CS-2017-S1-Q29.png', '''आखिरी PYQ, GATE 2017 set 1. X Gaussian, mean zero, variance sigma square. Y बराबर max of X और zero. Y का median? Pause कीजिए।''')
beat(p, '''Normal symmetric है, mean zero: तो X के zero या कम होने का chance half. जब भी X zero या कम, Y बराबर zero. तो P of Y बराबर zero, half.''',
     T(n, 'symmetric about 0:   P(X ≤ 0) = 1/2', size=32, color='blue'),
     T(n + 1, 'X ≤ 0  →  Y = max(X, 0) = 0      so   P(Y = 0) = P(Y ≤ 0) = 1/2', size=32, color='blue'))
beat(p, '''Median वह सबसे छोटा m जहाँ P of Y less than or equal to m, कम से कम half हो। m बराबर zero पर ही half हो जाता है। तो median zero. Answer zero.''',
     T(n + 3, 'median = smallest m with P(Y ≤ m) ≥ 1/2   →   m = 0', size=33, font='bold', color='black'),
     *Ans(n + 5, 'Answer: 0'),
     Stamp(1500, 120, 'LAST ONE', rot=-6))
