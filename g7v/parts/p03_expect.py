# ===================================================================================== PART 3: RANDOM VARIABLES & EXPECTATION
chapter(3, 'Part three: random variables, expectation, variance, और binomial, Poisson distributions. सात PYQs.')

p = page('Random Variable & Expected Value', 3)
beat(p, '''Random variable: हर outcome के साथ जुड़ा एक number. जैसे दो coins में X बराबर heads की संख्या. X zero, 1 या 2 हो सकता है, probabilities one fourth, half, one fourth. इस list को probability mass function, PMF कहते हैं।''',
     Tab(1200, 200, [170, 170, 170, 170], 56, [['x', '0', '1', '2'], ['P(X = x)', '1/4', '1/2', '1/4']], color='blue', size=28,
         fills={(0, 0): 'sky', (1, 0): 'sky'}),
     T(0, 'random variable X = a number for each outcome', size=32, font='bold', color='black'),
     T(1, 'X = heads in 2 tosses:  0, 1, 2', size=31, color='blue'),
     T(2, 'PMF = the list of P(X = x)   (adds up to 1)', size=31, color='blue'))
beat(p, '''Expected value, यानी लंबे समय का average: हर value into उसकी probability, और सबका sum. यहाँ zero into one fourth plus 1 into half plus 2 into one fourth, यानी 1.''',
     T(4, 'E[X] = Σ x · P(X = x)      (weighted average)', size=34, font='bold', color='red'),
     T(5, 'E[X] = 0 · 1/4 + 1 · 1/2 + 2 · 1/4 = 1', size=31, color='blue'))
beat(p, '''Expectation linear है: a X plus b का expectation, a into E of X plus b. और E of X plus Y बराबर E of X plus E of Y, हमेशा, चाहे dependent हों. लेकिन E of X Y बराबर E of X into E of Y, सिर्फ independent होने पर।''',
     T(7, 'linearity:   E[aX + b] = a E[X] + b;      E[X + Y] = E[X] + E[Y]   (ALWAYS)', size=31, color='blue'),
     T(8, 'E[XY] = E[X] · E[Y]   only if X, Y are independent', size=31, color='red'),
     Stamp(1500, 120, 'AVERAGE', rot=-6))

# ---------------------------------------------------------------- PYQ 20
p, n = qinline(20, 'GATE 2026 Set 1, Q58 · 2 marks', 'CS-2026-S1-Q58.png', '''GATE 2026 set 1, दो marks. X की values 1 से 8. 1, 2, 5, 7 की probability one sixth, और 3, 4, 6, 8 की one twelfth. E of X? Pause कीजिए।''')
beat(p, '''पहले check: चार values one sixth की, चार one twelfth की। Four sixths plus four twelfths, two thirds plus one third, 1. ठीक है।''',
     T(n, 'check:  4 × 1/6 + 4 × 1/12 = 2/3 + 1/3 = 1  ✓', size=32, color='grey'))
beat(p, '''Same probability वाली values को group करो। 1 plus 2 plus 5 plus 7, पंद्रह, into one sixth, 2 point 5. 3 plus 4 plus 6 plus 8, इक्कीस, into one twelfth, 1 point 7 5. जोड़ो: 4 point 2 5.''',
     T(n + 2, 'E[X] = (1 + 2 + 5 + 7) · 1/6 + (3 + 4 + 6 + 8) · 1/12 = 15/6 + 21/12 = 2.5 + 1.75', size=31, color='blue'),
     *Ans(n + 4, 'Answer: E[X] = 4.25'),
     Stamp(1500, 120, 'NAT', rot=-6))

# ---------------------------------------------------------------- PYQ 21
qpage(21, 'GATE 2021 Set 2, Q39 · 2 marks', 'CS-2021-S2-Q39s.png', '''GATE 2021 set 2, दो marks. Student दो questions का order चुन सकता है। पहला गलत, तो zero. पहला सही, दूसरा गलत, तो सिर्फ पहले के marks. दोनों सही, तो दोनों के. Question A: zero point eight chance, 10 marks. Question B: zero point five chance, 20 marks. कौन सा order, और expected marks कितने? Pause कीजिए।''', 3, maxh=730)
p = page('PYQ 21 · Solution', 3)
beat(p, '''पहले A: zero point eight chance से A सही, 10 marks, और फिर zero point five chance से B के 20 भी. Expected: zero point eight into, 10 plus zero point five into 20. यानी zero point eight into 20, 16.''',
     T(0, 'A first:   0.8 × (10 + 0.5 × 20) = 0.8 × 20 = 16', size=34, color='green'))
beat(p, '''पहले B: zero point five into, 20 plus zero point eight into 10. यानी zero point five into 28, 14.''',
     T(2, 'B first:   0.5 × (20 + 0.8 × 10) = 0.5 × 28 = 14', size=34, color='red'))
beat(p, '''16 बड़ा है। तो पहले आसान question A, expected 16 marks. Answer D. Option A में order सही है, लेकिन 14 marks गलत।''',
     T(4, 'better:  easy question first  →  QuesA, then QuesB,  16 marks', size=32, font='bold', color='black'),
     *Ans(6, 'Answer (D): QuesA first, 16 marks'),
     Stamp(1500, 120, '2 MARKS', rot=-6))

# ---------------------------------------------------------------- PYQ 22
qpage(22, 'GATE 2024 Set 2, Q44 · 2 marks', 'CS-2024-S2-Q44c.png', '''GATE 2024 set 2, दो marks. x और y zero से 1 के बीच की random variables, independent ज़रूरी नहीं। z बराबर x y. Means x bar, y bar, z bar. कौन सा statement हमेशा सही है? Pause कीजिए।''', 3, maxh=640)
p = page('PYQ 22 · Solution', 3)
beat(p, '''Key: y हमेशा 1 से कम या बराबर, और x zero या ज़्यादा. तो हर outcome में x y, x से छोटा या बराबर. जो हर बार छोटा है, उसका average भी छोटा। तो z bar, x bar से कम या बराबर। Option D.''',
     T(0, '0 ≤ y ≤ 1  and  x ≥ 0   →   z = xy ≤ x   in EVERY outcome', size=32, color='blue'),
     T(1, 'so the averages too:   E[z] ≤ E[x]', size=34, font='bold', color='green'))
beat(p, '''बाकी options? A, E of x y बराबर x bar into y bar, सिर्फ independent होने पर। B और C, दोनों counterexamples से गिरते हैं। x zero या 1, half half. y बराबर x लो: z बराबर x, z bar half, x bar y bar one fourth. तो B गलत। y बराबर 1 minus x लो: z हमेशा zero, z bar zero, तो C गलत।''',
     T(3, '(A) needs independence', size=31, color='red'),
     T(4, 'x = 0 or 1 (1/2 each):   y = x  →  E[z] = 1/2 > E[x]E[y] = 1/4   →  (B) ✗', size=31, color='red'),
     T(5, 'y = 1 − x  →  z = 0 always,  E[z] = 0 < 1/4   →  (C) ✗', size=31, color='red'),
     *Ans(7, 'Answer (D): E[z] ≤ E[x]'),
     Stamp(1500, 120, '2 MARKS', rot=-6))

p = page('Variance & Covariance', 3)
beat(p, '''Variance बताता है कि values average से कितना फैली हुई हैं। Formula: E of X square minus E of X का square. Standard deviation, variance का square root.''',
     T(0, 'Var(X) = E[(X − μ)²] = E[X²] − (E[X])²        SD  σ = √Var(X)', size=33, font='bold', color='black'),
     T(1, 'Var(aX + b) = a² Var(X)      (adding b does not change the spread)', size=31, color='blue'))
beat(p, '''Covariance: दो variables साथ-साथ कैसे चलते हैं। E of X Y minus E of X into E of Y. Positive मतलब साथ बढ़ते हैं, negative मतलब एक बढ़े तो दूसरा घटे. ध्यान रहे, covariance negative भी हो सकता है।''',
     T(3, 'Cov(X, Y) = E[(X − E[X])(Y − E[Y])] = E[XY] − E[X]E[Y]', size=32, color='red'),
     T(4, '> 0: move together;    < 0: opposite;    it CAN be negative', size=31, color='blue'))
beat(p, '''एक inequality जो हमेशा सच है: covariance का square, Var X into Var Y से ज़्यादा कभी नहीं। यह Cauchy Schwarz inequality है। इसीलिए correlation हमेशा minus 1 और 1 के बीच होता है।''',
     T(6, '[h:(Cov(X, Y))² ≤ Var(X) · Var(Y)]      (Cauchy–Schwarz;  correlation in [−1, 1])', size=31, color='black'),
     Stamp(1500, 120, 'SPREAD', rot=-6))

# ---------------------------------------------------------------- PYQ 23
qpage(23, 'GATE 2021 Set 1, Q45 · 2 marks', 'CS-2021-S1-Q45s.png', '''GATE 2021 set 1, दो marks. S1: ऐसे X, Y हैं जिनके लिए covariance का square, Var X into Var Y से ज़्यादा है। S2: हर X, Y के लिए covariance बराबर mod वाला expression. कौन सा सही? Pause कीजिए।''', 3, maxh=710)
p = page('PYQ 23 · Solution', 3)
beat(p, '''S1 का left side बस covariance का square है। Cauchy Schwarz कहता है कि यह हमेशा Var X into Var Y से कम या बराबर। तो ज़्यादा कभी नहीं हो सकता. S1 गलत।''',
     T(0, 'S1:  left side = (Cov(X, Y))²  ≤  Var(X)·Var(Y)  always (Cauchy–Schwarz)   →   S1 false', size=30, color='red'))
beat(p, '''S2 का right side, mod का product, कभी negative नहीं। लेकिन covariance negative हो सकता है। Y बराबर minus X लो: covariance बराबर minus Var X, negative. Right side बराबर Var X, positive. बराबर नहीं. S2 भी गलत। Answer D.''',
     T(2, 'S2:  right side ≥ 0 always,  but Cov can be negative', size=31, color='blue'),
     T(3, 'Y = −X:   Cov = −Var(X) < 0,   right side = E[(X − μ)²] = Var(X) > 0   →   S2 false', size=30, color='red'),
     *Ans(5, 'Answer (D): both S1 and S2 are false'),
     Stamp(1500, 120, 'COV', rot=-6))

p = page('Binomial & Poisson', 3)
beat(p, '''Binomial: n independent trials, हर trial में success का chance p. X बराबर successes की संख्या. P of X बराबर k: n choose k, into p to the k, into 1 minus p to the n minus k. Mean n p, और variance n p into 1 minus p.''',
     T(0, 'Binomial(n, p):  n independent trials, success p each', size=32, font='bold', color='black'),
     T(1, 'P(X = k) = C(n, k) pᵏ (1 − p)ⁿ⁻ᵏ        mean = np,    Var = np(1 − p)', size=32, color='red'))
beat(p, '''Poisson: rare events की counting, जैसे एक घंटे में आने वाले calls. P of X बराबर k: e to the minus lambda, into lambda to the k, by k factorial. Poisson की खास बात: mean और variance दोनों lambda.''',
     T(3, 'Poisson(λ):   P(X = k) = e⁻λ λᵏ / k!        mean = Var = λ', size=32, color='red'),
     T(4, 'useful:   E[X²] = Var(X) + (E[X])²', size=31, color='blue'))
beat(p, '''एक और tool: probability generating function, PGF. g of z बराबर sum of p j into z to the j. इसका derivative, z बराबर 1 पर, expectation देता है। और binomial का PGF होता है: 1 minus p plus p z, to the power n.''',
     T(6, 'PGF:  g(z) = Σ pⱼ zʲ;     g(1) = 1,     g′(1) = E[X]', size=32, color='blue'),
     T(7, 'Binomial(n, p):   g(z) = (1 − p + pz)ⁿ', size=32, color='blue'),
     Stamp(1500, 120, 'FORMULAS', rot=-6))

# ---------------------------------------------------------------- PYQ 24
p, n = qinline(24, 'GATE 2021 Set 2, Q32 · 1 mark', 'CS-2021-S2-Q32.png', '''GATE 2021 set 2. Biased coin, head का chance zero point four. 1000 बार उछाला। X बराबर heads की संख्या. X का standard deviation? Pause कीजिए।''')
beat(p, '''यह binomial है: n बराबर 1000, p बराबर zero point four. Variance: n p into 1 minus p, 1000 into zero point four into zero point six, 240.''',
     T(n, 'X ~ Binomial(n = 1000, p = 0.4)', size=32, color='blue'),
     T(n + 1, 'Var = np(1 − p) = 1000 × 0.4 × 0.6 = 240', size=32, color='blue'))
beat(p, '''Standard deviation: root 240. 15 का square 225, 16 का 256, तो बीच में: 15 point 4 9. Answer 15 point 4 9.''',
     T(n + 3, 'SD = √240 = 15.49…      (15² = 225,  16² = 256)', size=34, font='bold', color='black'),
     *Ans(n + 5, 'Answer: 15.49'),
     Stamp(1500, 120, 'NAT', rot=-6))

# ---------------------------------------------------------------- PYQ 25
p, n = qinline(25, 'GATE 2017 Set 2, Q58 · 2 marks', 'CS-2017-S2-Q58.png', '''GATE 2017 set 2, दो marks. X Poisson है, mean 5. E of X plus 2 का square? Pause कीजिए।''')
beat(p, '''Square खोलो: X square plus 4 X plus 4. Linearity से: E of X square, plus 4 E of X, plus 4.''',
     T(n, 'E[(X + 2)²] = E[X² + 4X + 4] = E[X²] + 4E[X] + 4', size=32, color='blue'))
beat(p, '''Poisson में mean भी 5, variance भी 5. E of X square बराबर variance plus mean का square: 5 plus 25, 30. तो 30 plus 20 plus 4, 54.''',
     T(n + 2, 'Poisson:  E[X] = Var(X) = 5   →   E[X²] = 5 + 5² = 30', size=32, color='blue'),
     T(n + 3, 'E[(X + 2)²] = 30 + 4 × 5 + 4 = 54', size=34, font='bold', color='black'),
     *Ans(n + 5, 'Answer: 54'),
     Stamp(1500, 120, 'POISSON', rot=-6))

# ---------------------------------------------------------------- PYQ 26
qpage(26, 'GATE 2017 Set 2, Q41 · 2 marks', 'CS-2017-S2-Q41c.png', '''GATE 2017 set 2, दो marks. g X of z बराबर sum of p j into z to the j. Random variable Y के लिए g Y of z बराबर 1 minus beta plus beta z, to the power N. E of Y क्या है? Pause कीजिए।''', 3, maxh=680)
p = page('PYQ 26 · Solution', 3)
beat(p, '''यह बिल्कुल binomial का PGF है, p की जगह beta. तो Y binomial N beta है, और उसका mean N beta.''',
     T(0, '(1 − β + βz)ᴺ  =  PGF of Binomial(N, β)   →   E[Y] = Nβ', size=33, color='blue'))
beat(p, '''Formula नहीं याद? Differentiate करो: g dash of z बराबर N into 1 minus beta plus beta z to the N minus 1, into beta. z बराबर 1 रखो: bracket 1 हो जाता है, बचता है N beta. Answer B. Option A, N beta into 1 minus beta, variance है, mean नहीं।''',
     T(2, 'g′(z) = N(1 − β + βz)ᴺ⁻¹ · β;     z = 1:   g′(1) = N · 1 · β = Nβ', size=32, color='blue'),
     T(3, '(A) Nβ(1 − β) is the variance, not the mean', size=31, color='red'),
     *Ans(5, 'Answer (B): Nβ'),
     Stamp(1500, 120, 'PGF', rot=-6))
