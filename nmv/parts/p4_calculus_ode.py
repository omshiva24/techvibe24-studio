# ===================================================================================== chapters 16-21 (differentiation, integration, ODEs)
chapter(16, 'Chapter sixteen. Numerical differentiation: finding derivatives from a table.')

NDt, ND1, ND2 = nd_at_12()
p = page('Numerical Differentiation', 16)
beat(p, '''If y is given only as a table, we can still find dy by dx. Differentiate Newton's forward formula and put p equals zero. That gives the derivative at the first point of the table.''',
     Stamp(1650, 140, 'MOST ASKED'),
     T(0, '[h:dy/dx at x₀ = (1/h) [ Δy₀ - Δ²y₀/2 + Δ³y₀/3 - Δ⁴y₀/4 + ... ]]', size=32, color='black'),
     T(1, '[h:d²y/dx² at x₀ = (1/h²) [ Δ²y₀ - Δ³y₀ + (11/12)Δ⁴y₀ - ... ]]', size=32, color='black'),
     T(2, 'at the end of the table use ∇:  dy/dx = (1/h)[∇yₙ + ∇²yₙ/2 + ∇³yₙ/3 + ...]', size=28, color='green'))
beat(p, '''Example: this table gives y for x from 1.0 to 2.0 in steps of 0.2. Find the first and second derivatives at x equals 1.2. Since 1.2 is near the start, take x 0 equals 1.2 and use forward differences:
0.7351, 0.1627, 0.0361, and 0.0080.''',
     Stamp(1650, 520, 'NUMERICAL'),
     Tab(180, 380, [120, 160, 160, 160, 160, 160], 46, [['x', 'y', 'Δy', 'Δ²y', 'Δ³y', 'Δ⁴y']] +
         [[f'{ND_X[i + 1]:.1f}', f4(ND_Y[i + 1])] + [f4(NDt[k][i]) if i < len(NDt[k]) else '' for k in range(1, 5)] for i in range(5)], size=28,
         fills={(1, c): 'yellow' for c in range(2, 6)}))
beat(p, f'''First derivative: 1 over 0.2, times 0.7351 minus 0.0814 plus 0.0120 minus 0.0020, which is 3.3189. Second derivative: 1 over 0.04, times 0.1627 minus 0.0361 plus 0.0073, which is 3.3483.
The data is actually e to the x, so both true answers are 3.3201. The first derivative is very close. Second derivatives from tables are always less accurate.''',
     T(11, f"y'(1.2) = (1/0.2)[0.7351 - 0.1627/2 + 0.0361/3 - 0.0080/4] = [h:{ND1:.4f}]", size=30),
     T(12, f"y''(1.2) = (1/0.04)[0.1627 - 0.0361 + (11/12)(0.0080)] = [h:{ND2:.4f}]", size=30),
     T(13, f'true value (y = eˣ): e^1.2 = {math.exp(1.2):.4f}   (2nd derivatives are less accurate)', size=28, color='green'))

# ===================================================================================== CH 17 integration
chapter(17, 'Chapter seventeen. Numerical integration: trapezoidal, Simpson and Weddle rules. A guaranteed question in most exams.')

TR, S1, S3, WD = trap(IY), simp13(IY), simp38(IY), weddle(IY)
p = page('Numerical Integration: Trapezoidal Rule', 17)
beat(p, '''To find a definite integral from a to b numerically, divide the interval into n equal strips of width h, which is b minus a over n. Find y at every point: y 0, y 1, up to y n.
Every rule is just a different way of adding these values.''',
     T(0, 'h = (b - a)/n;   y₀ = f(a), y₁, ..., yₙ = f(b)', size=34, color='black'))
beat(p, '''The trapezoidal rule joins the points with straight lines, so each strip is a trapezium. The formula: h by 2, times the first plus the last value, plus 2 times the sum of all the middle values.''',
     Stamp(1650, 140, 'MOST ASKED'),
     T(2, '[h:∫ ≈ (h/2) [ (y₀ + yₙ) + 2(y₁ + y₂ + ... + yₙ₋₁) ]]', size=36, color='red'), T(3, 'works for any n', size=30, color='green'))
beat(p, f'''The most famous exam example: integrate 1 over 1 plus x squared, from 0 to 6, with h equals 1. The y values are 1, 0.5, 0.2, 0.1, 0.0588, 0.0385 and 0.0270.
Trapezoidal: half of 1.027 plus 2 times 0.8973, which gives 1.4108. The exact answer is tan inverse of 6, which is 1.4056.''',
     Stamp(1650, 520, 'NUMERICAL'),
     T(5, '∫₀⁶ dx/(1 + x²),   h = 1', size=34, color='black'),
     Tab(180, 600, [120] + [150] * 7, 48, [['x', *map(str, range(7))], ['y', *[f4(v) for v in IY]]], size=28),
     T(10, f'(1/2)[(1 + 0.0270) + 2(0.5 + 0.2 + 0.1 + 0.0588 + 0.0385)] = [h:{TR:.4f}]', size=32),
     T(11, f'exact: tan⁻¹6 = {ITRUE:.4f}', size=30, color='green'))

p = page("Simpson's 1/3 & 3/8 Rules", 17)
beat(p, f'''Simpson's one third rule fits parabolas through the points, three at a time, so n must be even. The formula: h by 3, times first plus last, plus 4 times the odd numbered values,
plus 2 times the even numbered values. For our integral, that's 1.3662.''',
     Stamp(1650, 140, 'MOST ASKED'),
     T(0, "[k:Simpson's 1/3] (n even):", size=34, color='red'),
     T(1, '[h:∫ ≈ (h/3) [ (y₀ + yₙ) + 4(y₁ + y₃ + y₅ + ...) + 2(y₂ + y₄ + ...) ]]', size=32, color='black'),
     T(2, f'= (1/3)[1.0270 + 4(0.5 + 0.1 + 0.0385) + 2(0.2 + 0.0588)] = [h:{S1:.4f}]', size=30))
beat(p, f'''Simpson's three eighths rule fits cubics through four points at a time, so n must be a multiple of 3. The formula: 3 h by 8, times first plus last,
plus 3 times all values except every third one, plus 2 times every third value. That gives 1.3571.''',
     T(4, "[k:Simpson's 3/8] (n multiple of 3):", size=34, color='red'),
     T(5, '[h:∫ ≈ (3h/8) [ (y₀ + yₙ) + 3(y₁ + y₂ + y₄ + y₅ + ...) + 2(y₃ + y₆ + ...) ]]', size=32, color='black'),
     T(6, f'= (3/8)[1.0270 + 3(0.5 + 0.2 + 0.0588 + 0.0385) + 2(0.1)] = [h:{S3:.4f}]', size=30))
beat(p, '''Exam tip: check n first. If n is even, Simpson's one third is allowed. If n is a multiple of 3, three eighths is allowed. If n is 6, all rules work, including Weddle's rule.''',
     Tab(180, 640, [420, 420, 420], 50, [['Rule', 'n must be', 'error order'], ['Trapezoidal', 'any', 'O(h²)'], ["Simpson's 1/3", 'even', 'O(h⁴)'], ["Simpson's 3/8", 'multiple of 3', 'O(h⁴)'],
         ["Weddle's", 'multiple of 6', 'O(h⁶)']], size=29, colors={(r, 1): 'red' for r in range(1, 5)}))

W2 = [1 / (1 + i / 6) for i in range(7)]; T2, S12, S32, WD2 = trap(W2, 1 / 6), simp13(W2, 1 / 6), simp38(W2, 1 / 6), weddle(W2, 1 / 6)
p = page("Weddle's Rule & Which Rule Is Best?", 17)
beat(p, f'''Weddle's rule needs n to be a multiple of 6. The formula: 3 h by 10, times y 0 plus 5 y 1 plus y 2 plus 6 y 3 plus y 4 plus 5 y 5 plus y 6. For our integral, it gives 1.3735.''',
     T(0, "[k:Weddle's] (n multiple of 6):", size=34, color='red'),
     T(1, '[h:∫ ≈ (3h/10) [ y₀ + 5y₁ + y₂ + 6y₃ + y₄ + 5y₅ + y₆ ]]', size=34, color='black'),
     T(2, f'= (3/10)[1 + 2.5 + 0.2 + 0.6 + 0.0588 + 0.1923 + 0.0270] = [h:{WD:.4f}]', size=30))
beat(p, f'''Now a surprise that most videos never mention. For this famous example, the trapezoidal rule is actually closest to the exact answer! That's because h equals 1 is a big step,
and this curve is almost flat at both ends. It does not mean trapezoidal is the best rule.''',
     Stamp(1650, 140, 'TRUTH'),
     Tab(180, 380, [380, 220, 220], 46, [['∫₀⁶ dx/(1+x²), h = 1', 'value', 'error'], ['Trapezoidal', f4(TR), f4(abs(TR - ITRUE))], ["Simpson's 1/3", f4(S1), f4(abs(S1 - ITRUE))],
         ["Simpson's 3/8", f4(S3), f4(abs(S3 - ITRUE))], ["Weddle's", f4(WD), f4(abs(WD - ITRUE))]], size=27, fills={(1, 2): 'yellow'}),
     T(0, f'exact 1.4056', x=1060, y=440, size=30, color='green'), T(0, 'big h = 1, flat ends', x=1060, y=500, size=30, color='red'), T(0, '-> trapezoidal got lucky', x=1060, y=560, size=30, color='red'))
beat(p, f'''With a normal function, the usual order appears. For the integral of 1 over 1 plus x, from 0 to 1, with h equals one sixth, the exact answer is log 2, which is 0.693147.
Trapezoidal has the biggest error, Simpson's rules are much better, and Weddle is the most accurate. So in general: more points per formula, and smaller h, give better accuracy.''',
     Tab(180, 700, [380, 220, 220], 46, [['∫₀¹ dx/(1+x), h = 1/6', 'value', 'error'], ['Trapezoidal', f6(T2), f6(abs(T2 - math.log(2)))], ["Simpson's 1/3", f6(S12), f6(abs(S12 - math.log(2)))],
         ["Simpson's 3/8", f6(S32), f6(abs(S32 - math.log(2)))], ["Weddle's", f6(WD2), f6(abs(WD2 - math.log(2)))]], size=27, fills={(4, 2): 'yellow'}),
     T(0, 'exact ln 2 = 0.693147', x=1060, y=760, size=30, color='green'), T(0, 'usual order: Weddle best,', x=1060, y=820, size=30, color='black'), T(0, 'trapezoidal worst', x=1060, y=870, size=30, color='black'))

PRC = practice()

p = page('Practice: Differentiation & Integration', 17)
beat(p, "Practice time. First, Simpson's one third rule for the integral of 1 over 1 plus x squared, from 0 to 1, with h equals a quarter. That integral equals pi by 4. Second, Simpson's three eighths rule for 1 over 1 plus x, from 0 to 1, with h equals one sixth.",
     Stamp(1650, 140, 'PRACTICE'),
     T(0, "Q1. Simpson's 1/3: ∫₀¹ dx/(1 + x²), h = 0.25   (exact π/4 = 0.785398)", size=31, color='black'),
     T(2, "Q2. Simpson's 3/8: ∫₀¹ dx/(1 + x), h = 1/6   (exact ln 2 = 0.693147)", size=31, color='black'))
beat(p, 'Answers: 0.785392, which gives pi as 3.14157, and 0.693195. Both are very close to the exact values.',
     T(1, 'Answer: ' + f'{PRC["s13pi"]:.6f}  (so π ≈ {4 * PRC["s13pi"]:.5f})', x=240, size=30, color='green'),
     T(3, 'Answer: ' + f'{PRC["s38ln"]:.6f}', x=240, size=30, color='green'))

# ===================================================================================== CH 18 Picard & Taylor
chapter(18, "Chapter eighteen. Differential equations. Picard's method and Taylor's series method.")

PI1, PI2 = picard(.1), picard(.2)
p = page("Picard's Method", 18)
beat(p, '''Now we solve differential equations: dy by dx equals f of x and y, with a starting value y at x 0. Every method from here gives y at the next points, step by step.
We'll use one example for all methods: dy by dx equals x plus y, with y of 0 equals 1. Its exact solution is 2 e to the x minus x minus 1, so we can check every answer.''',
     Stamp(1650, 140),
     T(0, 'dy/dx = f(x, y),  y(x₀) = y₀', size=34, color='black'),
     T(1, '[h:Example for every method]:  dy/dx = x + y,  y(0) = 1;   exact y = 2eˣ - x - 1', size=32))
beat(p, '''Picard's method improves a whole formula each time. Put the previous approximation inside the integral: y n of x equals y 0 plus the integral from x 0 to x of f of t and y n minus 1.
Start with y 0 equals 1. Then y 1 is 1 plus the integral of t plus 1, which is 1 plus x plus x squared by 2.''',
     T(3, '[h:yₙ(x) = y₀ + ∫ f(t, yₙ₋₁(t)) dt]  (from x₀ to x)', size=34, color='red'),
     T(4, 'y₁ = 1 + ∫(t + 1)dt = 1 + x + x²/2', size=32))
beat(p, f'''Repeat with y 1 inside: y 2 is 1 plus x plus x squared plus x cubed by 6. Once more: y 3 is 1 plus x plus x squared plus x cubed by 3 plus x to the 4 by 24.
At x equals 0.1, y 3 gives 1.110338. The exact value is 1.110342. Very close after just three rounds.''',
     Stamp(1650, 520, 'NUMERICAL'),
     T(5, 'y₂ = 1 + ∫(t + 1 + t + t²/2)dt = 1 + x + x² + x³/6', size=32), T(6, 'y₃ = 1 + x + x² + x³/3 + x⁴/24', size=32, color='black'),
     Tab(180, 640, [220, 260, 260, 260, 260], 48, [['x', 'y₁', 'y₂', 'y₃', 'exact'], ['0.1', f6(PI1[0]), f6(PI1[1]), f6(PI1[2]), f6(exact(.1))], ['0.2', f6(PI2[0]), f6(PI2[1]), f6(PI2[2]), f6(exact(.2))]],
         size=28, fills={(1, 3): 'yellow', (2, 3): 'yellow'}))

p = page("Taylor's Series Method", 18)
beat(p, '''Taylor's series method expands y around x 0: y equals y 0 plus h y dash 0, plus h squared by 2 factorial y double dash 0, plus h cubed by 3 factorial y triple dash 0, and so on.
We just need the derivatives at the starting point.''',
     Stamp(1650, 140, 'MOST ASKED'),
     T(0, "[h:y(x₀ + h) = y₀ + h y'₀ + h²/2! y''₀ + h³/3! y'''₀ + h⁴/4! y''''₀ + ...]", size=32, color='black'))
beat(p, '''Differentiate the equation again and again. y dash is x plus y, so at 0 it's 1. y double dash is 1 plus y dash, which is 2. y triple dash equals y double dash, which is 2, and the fourth derivative is also 2.''',
     T(2, "y' = x + y          ->  y'₀ = 0 + 1 = 1", size=32), T(3, "y'' = 1 + y'        ->  y''₀ = 2", size=32), T(4, "y''' = y''          ->  y'''₀ = 2", size=32),
     T(5, "y'''' = y'''        ->  y''''₀ = 2", size=32))
beat(p, f'''So y at 0.1 is 1 plus 0.1 plus 0.01 plus 0.000333 plus 0.0000083, which is 1.110342. That matches the exact answer to six decimals. And y at 0.2 is 1.2428.''',
     Stamp(1650, 520, 'NUMERICAL'),
     T(7, 'y(0.1) = 1 + 0.1 + (0.01)(2)/2 + (0.001)(2)/6 + (0.0001)(2)/24', size=32),
     T(8, f'       = [h:{taylor(.1):.6f}]   (exact {exact(.1):.6f})', size=34, color='black'),
     T(9, f'y(0.2) = 1 + 0.2 + 0.04 + 0.002667 + 0.000133 = [h:{taylor(.2):.4f}]', size=32))

# ===================================================================================== CH 19 Euler
chapter(19, "Chapter nineteen. Euler's method and modified Euler's method.")

EU = euler(.1, 2); ME = mod_euler()
p = page("Euler's Method", 19)
beat(p, '''Euler's method is the simplest. From the current point, walk along the tangent line for one step h. The slope is f of x n and y n, so y n plus 1 equals y n plus h times f of x n and y n.''',
     Stamp(1650, 140, 'MOST ASKED'),
     T(0, '[h:yₙ₊₁ = yₙ + h · f(xₙ, yₙ)]', size=40, color='red'))
beat(p, f'''For dy by dx equals x plus y with h equals 0.1: y 1 equals 1 plus 0.1 times 0 plus 1, which is 1.1. Then y 2 equals 1.1 plus 0.1 times 0.1 plus 1.1, which is 1.22.''',
     Stamp(1650, 520, 'NUMERICAL'),
     T(2, 'y₁ = 1 + 0.1(0 + 1) = 1.1', size=34), T(3, 'y₂ = 1.1 + 0.1(0.1 + 1.1) = 1.22', size=34),
     Tab(180, 470, [200, 240, 240, 240], 48, [['x', "Euler", 'exact', 'error'], *[[f'{x:.1f}', f4(y), f6(exact(x)), f4(abs(y - exact(x)))] for x, y in EU]], size=28,
         colors={(1, 3): 'red', (2, 3): 'red'}))
beat(p, '''But look at the error: 0.0228 at x equals 0.2. Euler's method is order 1, because it uses only the slope at the start of each step. Use it only with a very small h.''',
     T(10, "Euler = order 1: simple but [r:inaccurate] -> needs very small h", size=32, color='black'))

p = page("Modified Euler's Method", 19)
beat(p, '''Modified Euler fixes this by using the average of two slopes: the slope at the start, and the slope at the end of the step. First predict y with Euler. Then correct it with the average slope.
Keep correcting until two values agree.''',
     Stamp(1650, 140, 'MOST ASKED'),
     T(0, '[k:Predict]:  y* = yₙ + h f(xₙ, yₙ)', size=34),
     T(1, '[k:Correct]:  [h:yₙ₊₁ = yₙ + (h/2) [ f(xₙ, yₙ) + f(xₙ₊₁, y*) ]]   (repeat until values agree)', size=32, color='black'))
beat(p, f'''At x equals 0.1: predict 1.1. Correct: 1 plus 0.05 times 1 plus 1.2, which is 1.11. Correct again with 1.11: 1.1105. Again: 1.110525, then 1.110526. They agree, so y at 0.1 is 1.1105.''',
     Stamp(1650, 520, 'NUMERICAL'),
     T(3, 'x = 0.1:  y* = 1.1', size=32, color='black'),
     T(4, 'y⁽¹⁾ = 1 + 0.05[(0 + 1) + (0.1 + 1.1)] = 1.11', size=32), T(5, 'y⁽²⁾ = 1 + 0.05[1 + (0.1 + 1.11)] = 1.1105', size=32),
     T(6, '  ->  ' + ' -> '.join(f'{v:.6f}' for v in ME[0][1][3:]) + f'   so  [h:y(0.1) = {ME[0][1][-1]:.4f}]', size=30))
beat(p, f'''Repeat from x equals 0.1 to 0.2, and y at 0.2 is 1.2432. The exact value is 1.2428, so the error has dropped from 0.0228 to just 0.0004.''',
     T(8, 'x = 0.2:  ' + ' -> '.join(f'{v:.4f}' for v in ME[1][1]), size=30),
     T(9, f'y(0.2) = [h:{ME[1][1][-1]:.4f}]   exact {exact(.2):.4f}   error {abs(ME[1][1][-1] - exact(.2)):.4f}  (Euler: 0.0228)', size=30, color='black'))

# ===================================================================================== CH 20 RK
chapter(20, 'Chapter twenty. Runge Kutta methods. The most important method for differential equations.')

R2 = rk2(); R4 = rk4()
p = page('Runge-Kutta Methods', 20)
beat(p, '''Runge Kutta methods take several slope samples inside each step, and combine them cleverly. They give Taylor series accuracy without any derivatives.
The second order method, R K 2: k 1 is h f of x n, y n. k 2 is h f of x n plus h, y n plus k 1. And y n plus 1 is y n plus half of k 1 plus k 2.''',
     Stamp(1650, 140, 'MOST ASKED'),
     T(0, '[k:RK2]:  k₁ = h f(xₙ, yₙ),   k₂ = h f(xₙ + h, yₙ + k₁),   [h:yₙ₊₁ = yₙ + (k₁ + k₂)/2]', size=31),
     T(1, f'x = 0.1: k₁ = 0.1, k₂ = 0.12 -> y = 1.11;    x = 0.2: y = {R2[1][3]:.5f}', size=30, color='black'))
beat(p, '''The fourth order method, R K 4, is the one examiners love. k 1 is the slope at the start. k 2 and k 3 are slopes at the middle of the step. k 4 is the slope at the end.
Then y n plus 1 is y n plus one sixth of k 1 plus 2 k 2 plus 2 k 3 plus k 4.''',
     T(3, '[k:RK4]:', size=36, color='red'),
     T(4, 'k₁ = h f(xₙ, yₙ)', size=32), T(5, 'k₂ = h f(xₙ + h/2, yₙ + k₁/2)', size=32), T(6, 'k₃ = h f(xₙ + h/2, yₙ + k₂/2)', size=32), T(7, 'k₄ = h f(xₙ + h, yₙ + k₃)', size=32),
     T(8, '[h:yₙ₊₁ = yₙ + (k₁ + 2k₂ + 2k₃ + k₄)/6]', size=38, color='black'))
beat(p, '''Notice the weights: 1, 2, 2, 1, divided by 6. The middle slopes count double, just like in Simpson's rule. That's why R K 4 is so accurate.''',
     T(10, 'weights 1 : 2 : 2 : 1  (÷ 6), like Simpson\'s rule  ->  order 4', size=32, color='green'))

p = page('RK4: Solved Example', 20)
r1, r2_ = R4[0], R4[1]
beat(p, f'''dy by dx equals x plus y, y of 0 equals 1, h equals 0.1. Step one: k 1 is 0.1 times 0 plus 1, which is 0.1. k 2 is 0.1 times 0.05 plus 1.05, which is 0.11.
k 3 is 0.1 times 0.05 plus 1.055, which is 0.1105. And k 4 is 0.1 times 0.1 plus 1.1105, which is 0.12105.''',
     Stamp(1650, 140, 'NUMERICAL'),
     T(0, 'dy/dx = x + y,  y(0) = 1,  h = 0.1', size=34, color='black'),
     T(1, 'k₁ = 0.1(0 + 1) = 0.1', size=31), T(2, 'k₂ = 0.1(0.05 + 1.05) = 0.11', size=31), T(3, 'k₃ = 0.1(0.05 + 1.055) = 0.1105', size=31), T(4, 'k₄ = 0.1(0.1 + 1.1105) = 0.12105', size=31))
beat(p, f'''So y at 0.1 is 1 plus one sixth of 0.1 plus 0.22 plus 0.221 plus 0.12105, which is 1.110342. Exactly the true value to six decimals. Step two, the same way, gives y at 0.2 equals 1.242805.''',
     T(6, f'y(0.1) = 1 + (0.1 + 2(0.11) + 2(0.1105) + 0.12105)/6 = [h:{r1[5]:.6f}]', size=32, color='black'),
     T(7, f'step 2: k₁ = {r2_[1]:.6f}, k₂ = {r2_[2]:.6f}, k₃ = {r2_[3]:.6f}, k₄ = {r2_[4]:.6f}', size=28),
     T(8, f'y(0.2) = [h:{r2_[5]:.6f}]   (exact {exact(.2):.6f})', size=32, color='black'))
beat(p, '''Here's the final comparison at x equals 0.2. Euler is far off, modified Euler and R K 2 are better, and Taylor and R K 4 are almost perfect. That's why R K 4 is the standard method in real software.''',
     Tab(180, 700, [400, 260, 260], 44, [['Method (h = 0.1)', 'y(0.2)', 'error'], ['Euler', f6(EU[1][1]), f6(abs(EU[1][1] - exact(.2)))], ['Modified Euler', f6(ME[1][1][-1]), f6(abs(ME[1][1][-1] - exact(.2)))],
         ['RK2', f6(R2[1][3]), f6(abs(R2[1][3] - exact(.2)))], ['Taylor (4 terms)', f6(taylor(.2)), f6(abs(taylor(.2) - exact(.2)))], ['RK4', f6(r2_[5]), f6(abs(r2_[5] - exact(.2)))]], size=26,
         fills={(5, 2): 'yellow'}, colors={(1, 2): 'red'}),
     T(0, f'exact y(0.2) = {exact(.2):.6f}', x=1160, y=780, size=30, color='green'))


RX = rk4_general(lambda x, y: (y - x) / (y + x), 0, 1, 0.2, 1)[0]
p = page('RK4: Second Example', 20)
beat(p, '''A second R K 4 example, the type exams love: dy by dx equals y minus x, over y plus x, with y of 0 equals 1. Find y at 0.2, taking h equals 0.2, so just one step.''',
     Stamp(1650, 140, 'NUMERICAL'),
     T(0, 'dy/dx = (y - x)/(y + x),   y(0) = 1,   h = 0.2', size=34, color='black'))
beat(p, f'''k 1 is 0.2 times 1 over 1, which is 0.2. k 2 uses x equals 0.1 and y equals 1.1: 0.2 times 1 over 1.2, which is 0.1667. k 3 uses y equals 1.0833: that gives 0.1662.
And k 4 uses x equals 0.2 and y equals 1.1662: that gives 0.1414.''',
     T(2, 'k₁ = 0.2 · (1 - 0)/(1 + 0) = 0.2', size=31), T(3, f'k₂ = 0.2 · f(0.1, 1.1) = 0.2 · (1.0/1.2) = {RX[2]:.4f}', size=31),
     T(4, f'k₃ = 0.2 · f(0.1, 1.0833) = 0.2 · (0.9833/1.1833) = {RX[3]:.4f}', size=31), T(5, f'k₄ = 0.2 · f(0.2, 1.1662) = 0.2 · (0.9662/1.3662) = {RX[4]:.4f}', size=31))
beat(p, f'''So y at 0.2 is 1 plus one sixth of 0.2 plus 2 times 0.1667 plus 2 times 0.1662 plus 0.1414, which is 1.1679. Write every k neatly in a table like this, and you'll get full marks.''',
     T(7, f'y(0.2) = 1 + (0.2 + 2({RX[2]:.4f}) + 2({RX[3]:.4f}) + {RX[4]:.4f})/6 = [h:{RX[5]:.4f}]', size=32, color='black'),
     T(9, 'Tip: make a small table of x, y, k₁, k₂, k₃, k₄ for each step', size=30, color='green'))

# ===================================================================================== CH 21 predictor-corrector
chapter(21, "Chapter twenty one. Predictor corrector methods: Milne's method and the Adams Bashforth Moulton method.")

PCy, PCf, MP, MC, AP, AC = predictor_corrector()
p = page('Predictor-Corrector Methods', 21)
beat(p, '''Predictor corrector methods use several previous points to jump ahead. They need four starting values, y 0 to y 3, usually found with R K 4. Then a predictor formula guesses y 4,
and a corrector formula improves it.''',
     T(0, 'need y₀, y₁, y₂, y₃ first (from RK4 or Taylor)', size=32, color='black'),
     Tab(180, 300, [140, 220, 220, 220, 220], 46, [['x', '0', '0.1', '0.2', '0.3'], ['y', *[f6(v) for v in PCy]], ["f = x + y", *[f6(v) for v in PCf]]], size=27))
beat(p, f'''Milne's predictor: y 4 equals y 0 plus 4 h by 3, times 2 f 1 minus f 2 plus 2 f 3. That gives 1.583642. Then Milne's corrector, which is Simpson's rule:
y 4 equals y 2 plus h by 3, times f 2 plus 4 f 3 plus f 4. That gives 1.583649, the exact value to six decimals.''',
     Stamp(1650, 140, 'MOST ASKED'),
     T(6, "[k:Milne] predictor:  y₄ = y₀ + (4h/3)(2f₁ - f₂ + 2f₃)", size=31), T(7, f'          = [h:{MP:.6f}]', size=31, color='black'),
     T(8, "[k:Milne] corrector:  y₄ = y₂ + (h/3)(f₂ + 4f₃ + f₄)", size=31), T(9, f'          = [h:{MC:.6f}]', size=31, color='black'))
beat(p, f'''The Adams Bashforth predictor is y 3 plus h by 24 times 55 f 3 minus 59 f 2 plus 37 f 1 minus 9 f 0, which gives 1.583640. The Adams Moulton corrector, h by 24 times 9 f 4 plus 19 f 3
minus 5 f 2 plus f 1, gives 1.583649. Both methods hit the exact value, 1.583649.''',
     T(10, "[k:Adams-Bashforth]:  y₄ = y₃ + (h/24)(55f₃ - 59f₂ + 37f₁ - 9f₀) = " + f'{AP:.6f}', size=29),
     T(11, "[k:Adams-Moulton]:  y₄ = y₃ + (h/24)(9f₄ + 19f₃ - 5f₂ + f₁) = " + f'[h:{AC:.6f}]', size=29),
     T(13, f'exact y(0.4) = {exact(.4):.6f}  ✓', size=32, color='green'))

PRC = practice()

p = page('Practice: Differential Equations', 21)
beat(p, "Final practice. First, R K 4 for dy by dx equals y minus x, with y of 0 equals 2, to find y at 0.1. Second, Euler's method for dy by dx equals minus y, y of 0 equals 1, with h equals 0.1, to find y at 0.2.",
     Stamp(1650, 140, 'PRACTICE'),
     T(0, 'Q1. RK4: dy/dx = y - x,  y(0) = 2,  h = 0.1;  find y(0.1)', size=31, color='black'),
     T(2, 'Q2. Euler: dy/dx = -y,  y(0) = 1,  h = 0.1;  find y(0.2)', size=31, color='black'))
beat(p, 'Answers: 2.205171, which is exact to six decimals, and 0.81, while the exact value is 0.8187. Once again, R K 4 wins.',
     T(1, 'Answer: ' + f'{PRC["rk4p"]:.6f}  (exact {PRC["rk4p_exact"]:.6f})', x=240, size=30, color='green'),
     T(3, 'Answer: ' + f'0.81  (exact {PRC["eul2_exact"]:.4f}: Euler is rough!)', x=240, size=30, color='green'))
