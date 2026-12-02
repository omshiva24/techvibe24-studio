# ===================================================================================== chapters 22-23 (curve fitting, revision)
chapter(22, 'Chapter twenty two. Curve fitting by the method of least squares.')

LSs, LSa, LSb = ls_line(LS_X, LS_Y); LPM, LPr, LPsol = ls_parabola(LP_X, LP_Y)
p = page('Least Squares: Straight Line', 22)
beat(p, '''Experimental data never lies exactly on a line. The method of least squares finds the line y equals a plus b x that makes the sum of the squared errors as small as possible.
This gives two normal equations: sum of y equals n a plus b sum of x, and sum of x y equals a sum of x plus b sum of x squared.''',
     Stamp(1650, 140, 'MOST ASKED'),
     T(0, 'best line y = a + bx:  minimise Σ (y - a - bx)²', size=34, color='black'),
     T(1, '[h:Σy = na + bΣx]          [h:Σxy = aΣx + bΣx²]', size=36, color='red'))
beat(p, f'''Example: x equals 1 to 5, with y equal to 14, 27, 40, 55 and 68. Make columns for x squared and x y, and add them. Sum of x is 15, sum of y is 204, sum of x squared is 55, and sum of x y is 748.''',
     Stamp(1650, 520, 'NUMERICAL'),
     Tab(180, 330, [130, 130, 150, 150], 46, [['x', 'y', 'x²', 'xy']] + [[str(x), str(y), str(x * x), str(x * y)] for x, y in zip(LS_X, LS_Y)] +
         [[f'Σ = {LSs["sx"]}', str(LSs['sy']), str(LSs['sxx']), str(LSs['sxy'])]], size=28, fills={(6, c): 'yellow' for c in range(4)}))
beat(p, f'''So the normal equations are 204 equals 5 a plus 15 b, and 748 equals 15 a plus 55 b. Solving them, b is 13.6 and a is 0. The best line is y equals 13.6 x.
To predict y at x equals 6, just put it in: 81.6.''',
     T(0, '204 = 5a + 15b', x=900, y=L(3), size=34), T(0, '748 = 15a + 55b', x=900, y=L(4), size=34),
     T(0, f'=> b = {float(LSb):g},  a = {float(LSa):g}', x=900, y=L(6), size=34, color='black'),
     T(0, f'[h:y = {float(LSb):g}x]', x=900, y=L(7), size=40, color='red'), T(0, f'y(6) = {float(LSb) * 6:g}', x=900, y=L(8), size=32, color='green'))

p = page('Least Squares: Parabola', 22)
beat(p, '''For a curve y equals a plus b x plus c x squared, there are three normal equations. They need sums of x up to the fourth power, and sums of x y and x squared y.''',
     T(0, 'y = a + bx + cx²:', size=34, color='black'),
     T(1, '[h:Σy = na + bΣx + cΣx²]', size=32), T(2, '[h:Σxy = aΣx + bΣx² + cΣx³]', size=32), T(3, '[h:Σx²y = aΣx² + bΣx³ + cΣx⁴]', size=32))
beat(p, f'''Example: x equals minus 2 to 2, with y equal to 15, 1, 1, 3 and 19. Here's a smart trick: because the x values are symmetric around zero, the sums of x and x cubed are zero.
So the equations become 39 equals 5 a plus 10 c, 10 equals 10 b, and 140 equals 10 a plus 34 c.''',
     Stamp(1650, 140, 'NUMERICAL'),
     Tab(180, 470, [100, 100, 100, 100, 100, 120, 130], 44, [['x', 'y', 'x²', 'x³', 'x⁴', 'xy', 'x²y']] + [[str(x), str(y), str(x * x), str(x ** 3), str(x ** 4), str(x * y), str(x * x * y)] for x, y in zip(LP_X, LP_Y)] +
         [['Σ 0', '39', '10', '0', '34', '10', '140']], size=26, fills={(6, c): 'yellow' for c in range(7)}),
     T(0, '39 = 5a + 10c', x=1040, y=L(6), size=32), T(0, '10 = 10b', x=1040, y=L(7), size=32), T(0, '140 = 10a + 34c', x=1040, y=L(8), size=32))
beat(p, f'''So b is 1, c is 31 by 7, about 4.4286, and a is minus 37 by 35, about minus 1.0571. The best parabola is y equals minus 1.0571 plus x plus 4.4286 x squared.
For curves like y equals a times b to the x, take log on both sides to make it a straight line first.''',
     T(0, f'b = 1,  c = 31/7 ≈ {float(LPsol[2]):.4f},  a = -37/35 ≈ {float(LPsol[0]):.4f}', x=1040, y=L(10), size=28, color='black'),
     T(12, f'[h:y = {float(LPsol[0]):.4f} + x + {float(LPsol[2]):.4f}x²]', size=36, color='red'),
     T(13, 'y = abˣ  ->  log y = log a + x log b  (a straight line in log y)', size=30, color='green'))

# ===================================================================================== CH 23 revision
chapter(23, "Chapter twenty three. Exam revision. If you're short on time, revise these pages first.")

p = page('Formula Sheet 1: Roots & Linear Systems', 23)
beat(p, '''Formula sheet, part one. Roots of equations: bisection takes the midpoint. Regula falsi and secant use the chord formula. Newton Raphson uses x minus f over f dash.
And fixed point iteration needs phi dash less than 1.''',
     Stamp(1650, 140, 'MOST ASKED'),
     Tab(180, 240, [360, 1140], 48, [['Method', 'Formula / rule'], ['Bisection', 'x = (a + b)/2;  keep the half with the sign change;  n ≥ log((b-a)/ε)/log 2'],
         ['Regula falsi', 'x = (a f(b) - b f(a)) / (f(b) - f(a));  keep bracket'], ['Secant', 'xₙ₊₁ = xₙ - f(xₙ)(xₙ - xₙ₋₁)/(f(xₙ) - f(xₙ₋₁))'],
         ['Newton-Raphson', "xₙ₊₁ = xₙ - f(xₙ)/f’(xₙ);   √N: xₙ₊₁ = ½(xₙ + N/xₙ)"], ['Fixed point', "x = φ(x),  converges if |φ’(x)| < 1"]], size=27,
         colors={(r, 0): 'red' for r in range(1, 6)}))
beat(p, '''Linear systems: Gauss elimination makes an upper triangular matrix, then back substitutes. Gauss Jordan makes the identity. L U splits A into L times U.
Jacobi and Seidel iterate, and need diagonal dominance. And the power method gives the largest eigenvalue.''',
     Tab(180, 580, [360, 1140], 48, [['Method', 'Key idea'], ['Gauss elimination', 'upper triangular + back substitution;  pivoting: largest |value|'],
         ['Gauss-Jordan', '[A | b] -> [I | x];   [A | I] -> [I | A⁻¹]'], ['LU (Doolittle / Crout)', 'A = LU;  Ly = b, then Ux = y;  1s on diag of L / U'],
         ['Jacobi / Seidel', 'diagonally dominant;  old values / latest values'], ['Power method', 'y = Ax,  λ = largest element,  x = y/λ']], size=27,
         colors={(r, 0): 'red' for r in range(1, 6)}))

p = page('Formula Sheet 2: Interpolation & Integration', 23)
beat(p, '''Part two. Interpolation: p is x minus x 0 over h. Newton forward near the start, backward near the end, Stirling and Bessel near the middle. For unequal gaps, divided differences or Lagrange.''',
     Tab(180, 240, [380, 1120], 46, [['Formula', 'Use / key point'], ['Operators', 'Δ = E - 1,  ∇ = 1 - E⁻¹,  δ = E^½ - E^-½,  E = e^(hD)'],
         ['Newton forward', 'p = (x - x₀)/h;  y₀ + pΔy₀ + p(p-1)/2! Δ²y₀ + ...  (start)'], ['Newton backward', 'p = (x - xₙ)/h;  yₙ + p∇yₙ + p(p+1)/2! ∇²yₙ + ...  (end)'],
         ['Stirling / Bessel', 'middle:  |p| < 1/4  /  1/4 < p < 3/4'], ['Divided diff. / Lagrange', 'unequal intervals;  Lagrange: Σ yᵢ Π (x - xⱼ)/(xᵢ - xⱼ)']], size=26,
         colors={(r, 0): 'red' for r in range(1, 6)}))
beat(p, '''Integration: trapezoidal is h by 2 times first plus last plus 2 times the rest. Simpson's one third needs even n. Three eighths needs a multiple of 3. Weddle needs a multiple of 6.''',
     Tab(180, 580, [380, 1120], 46, [['Rule', 'Formula'], ['Trapezoidal (any n)', '(h/2)[(y₀ + yₙ) + 2(y₁ + ... + yₙ₋₁)]'], ["Simpson 1/3 (n even)", '(h/3)[(y₀ + yₙ) + 4(odd) + 2(even)]'],
         ["Simpson 3/8 (n mult. of 3)", '(3h/8)[(y₀ + yₙ) + 3(others) + 2(multiples of 3)]'], ["Weddle (n mult. of 6)", '(3h/10)[y₀ + 5y₁ + y₂ + 6y₃ + y₄ + 5y₅ + y₆]'],
         ['Derivative at x₀', "y’ = (1/h)[Δy₀ - Δ²y₀/2 + Δ³y₀/3 - ...]"]], size=26, colors={(r, 0): 'red' for r in range(1, 6)}))

p = page('Formula Sheet 3: Differential Equations', 23)
beat(p, '''Part three, differential equations. Euler is y plus h f. Modified Euler averages two slopes. R K 4 uses four slopes with weights 1, 2, 2, 1. And Milne and Adams predict, then correct.''',
     Tab(180, 240, [380, 1120], 50, [['Method', 'Formula'], ["Picard", 'yₙ(x) = y₀ + ∫ f(t, yₙ₋₁) dt'], ["Taylor", "y₁ = y₀ + h y’₀ + h²/2! y’’₀ + h³/3! y’’’₀ + ..."],
         ["Euler", 'yₙ₊₁ = yₙ + h f(xₙ, yₙ)'], ["Modified Euler", 'yₙ₊₁ = yₙ + (h/2)[f(xₙ, yₙ) + f(xₙ₊₁, y*)]'],
         ['RK4', 'k₁..k₄;   yₙ₊₁ = yₙ + (k₁ + 2k₂ + 2k₃ + k₄)/6'], ['Milne', 'P: y₀ + (4h/3)(2f₁ - f₂ + 2f₃)   C: y₂ + (h/3)(f₂ + 4f₃ + f₄)'],
         ['Adams', 'P: y₃ + (h/24)(55f₃ - 59f₂ + 37f₁ - 9f₀)   C: y₃ + (h/24)(9f₄ + 19f₃ - 5f₂ + f₁)'],
         ['Least squares line', 'Σy = na + bΣx,   Σxy = aΣx + bΣx²']], size=26, colors={(r, 0): 'red' for r in range(1, 9)}))
beat(p, '''Pause the video and take a screenshot of these three formula sheets. They're also in the free notes P D F, linked in the description.''',
     T(13, '[h:Screenshot these 3 pages]  ·  full notes PDF -> link in description', size=34, color='black'))

p = page('Which Method When?', 23)
beat(p, '''The question students ask most: which method should I use? If the paper names the method, always use that one. Otherwise, use this table.''',
     Stamp(1650, 140),
     Tab(180, 250, [620, 880], 52, [['Situation', 'Best choice'], ['root, derivative easy', 'Newton-Raphson (fastest)'], ['root, must never fail', 'Bisection'],
         ['small linear system, exact answer', 'Gauss elimination / Gauss-Jordan'], ['diagonally dominant / large system', 'Gauss-Seidel'],
         ['equal gaps, x near start / end', 'Newton forward / backward'], ['equal gaps, x near middle', 'Stirling (|p| < ¼) or Bessel (¼ < p < ¾)'],
         ['unequal gaps', 'Lagrange or divided differences'], ['integral, n even', "Simpson's 1/3"], ['differential equation', 'RK4 (most accurate per step)']], size=28,
         colors={(r, 1): 'blue' for r in range(1, 10)}))
beat(p, '''And for full marks, always show four things: the formula, the values you substitute, a neat table, and the final answer, rounded as the question asks.''',
     T(14, 'Full marks = formula + substitution + neat table + final answer (with rounding)', size=32, color='red'))

p = page('Most Asked Exam Questions', 23)
qs = ['Bisection / regula falsi: root correct to 3 decimals', 'Newton-Raphson: root of x log₁₀x = 1.2, or √N', 'Gauss elimination with partial pivoting',
      'Gauss-Seidel (and compare with Jacobi)', 'LU decomposition (Doolittle / Crout)', 'Power method: largest eigenvalue', 'Prove operator relations;  find a missing term',
      'Newton forward / backward interpolation', 'Lagrange / divided difference interpolation', 'Trapezoidal, Simpson 1/3, 3/8 for the same integral', 'RK4 for two steps;  modified Euler',
      "Milne's predictor-corrector;  least squares line"]
beat(p, '''Here are the most asked questions. From the first half of the syllabus: bisection or regula falsi to three decimals, Newton Raphson for x log x or a square root, Gauss elimination with pivoting,
Gauss Seidel, L U decomposition, and the power method.''', *[T(k, f'{k + 1}. {q}', x=200, size=32) for k, q in enumerate(qs[:6])])
beat(p, '''From the second half: operator proofs and missing terms, Newton's interpolation formulas, Lagrange, the integration rules on the same integral, R K 4 and modified Euler,
and Milne's method with least squares. Practise each of these once, and you're ready.''', *[T(k, f'{k + 1}. {q}', x=200, size=32) for k, q in enumerate(qs) if k >= 6])

p = page('All the Best!', 23, kind='outro')
beat(p, '''That's the complete Numerical Methods subject in one video. If it helped you, share it with your friends who have this exam, and subscribe to TechVibe24 for more one shot videos.
Tell me in the comments which subject you want next. All the best for your exam!''')
