# ===================================================================================== cover, contents, chapters 1-6 (roots of equations)
p = page('Numerical Methods', 0, kind='cover')
beat(p, '''Numerical Methods. The complete subject in one video, with simple explanations, handwritten notes, and every important method solved step by step.''')
beat(p, '''This one shot follows the common syllabus of B Tech, B Sc, B C A, B B A and B Com, for all universities. Every answer on screen has also been checked by a computer,
so you can trust every number.''')

p = page('Contents', 0)
beat(p, "Here's our plan. Twenty three chapters, in the same order as your syllabus.", T(0, 'What we will cover today', size=40, font='bold', color='black'))
beat(p, '''First, errors, and then five methods to find the root of an equation: bisection, regula falsi, secant, Newton Raphson and fixed point iteration.
Then linear equations: Gauss elimination, Gauss Jordan, L U decomposition, Jacobi, Gauss Seidel, and the power method for eigenvalues.''',
     *[T(1 + k, f'{k + 1}. {CHAPTERS[k][1]}', x=200, size=30) for k in range(11)])
beat(p, '''Then interpolation with all the difference formulas, numerical differentiation and integration, all the methods for differential equations,
curve fitting, and a final formula sheet for revision.''',
     *[T(k - 10, f'{k + 1}. {CHAPTERS[k][1]}', x=1000, size=30) for k in range(11, 23)])

# ===================================================================================== CH 1 errors
chapter(1, 'Chapter one. Errors and basics. This tells you why numerical methods exist, and how we measure how good an answer is.')

p = page('Why Numerical Methods?', 1)
beat(p, '''Many problems in engineering and science cannot be solved exactly with a formula. For example, x times log x equals 1.2 has no algebraic formula for x.
And the integral of e to the minus x squared has no simple answer either.''',
     T(0, 'Some problems have [h:no exact formula]:', size=36, color='black'),
     T(1, 'x log₁₀x = 1.2     ·     x³ - 2x - 5 = 0     ·     ∫ e^(-x²) dx', size=36), T(2, '(the cubic has a formula, but it is long and messy)', size=28, color='grey'))
beat(p, '''Numerical methods solve such problems with simple arithmetic, repeated step by step, until the answer is accurate enough. That's exactly how calculators and computers do it.
The answer is approximate, so we must know how big the error is.''',
     T(4, '[h:Numerical method] = simple arithmetic, repeated step by step -> approximate answer', size=34, color='black'),
     T(5, 'used inside every calculator, computer and simulation', size=32, color='green'))
beat(p, '''There are three types of error. Inherent error is already present in the given data. Round off error comes from cutting digits, like writing one third as 0.3333.
And truncation error comes from stopping an infinite process early, like using only a few terms of a series.''',
     Stamp(1650, 140),
     Tab(180, 560, [380, 680, 420], 54, [['Error', 'Comes from', 'Example'], ['Inherent', 'errors already in the given data', 'measured value 9.8'],
         ['Round-off', 'cutting / rounding digits', '1/3 = 0.3333'], ['Truncation', 'stopping an infinite process early', 'eˣ ≈ 1 + x + x²/2']], size=30,
         colors={(r, 0): 'red' for r in range(1, 4)}))

pi_a = abs(math.pi - 3.14); pi_r = pi_a / math.pi
p = page('Absolute, Relative & Percentage Error', 1)
beat(p, '''Absolute error is the difference between the true value and the approximate value. Relative error divides it by the true value. Percentage error is relative error times one hundred.''',
     Stamp(1650, 140, 'NUMERICAL'),
     T(0, '[k:Absolute error] Eₐ = |true - approx|', size=36), T(1, '[k:Relative error] Eᵣ = Eₐ / |true|', size=36), T(2, '[k:Percentage error] Eₚ = Eᵣ × 100', size=36))
beat(p, f'''Example: pi is 3.14159, and we use 3.14. The absolute error is 0.00159. The relative error is 0.00159 divided by 3.14159, which is about 0.000507.
And the percentage error is about 0.0507 percent.''',
     T(4, 'π = 3.14159265...,  approximate value 3.14', size=34, color='black'),
     T(5, f'Eₐ = 3.14159 - 3.14 = {pi_a:.5f}', size=34), T(6, f'Eᵣ = {pi_a:.5f} / 3.14159 = [h:{pi_r:.6f}]', size=34), T(7, f'Eₚ = {pi_r * 100:.4f} %', size=34))
beat(p, '''Significant figures are the digits that carry meaning. Leading zeros do not count, but zeros between digits and trailing zeros after the decimal point do count.
So 0.004560 has four significant figures. To round 3.14159 to four significant figures, look at the fifth digit. It's five or more, so round up: 3.142.''',
     T(9, '[k:Significant figures]: 0.004560 -> 4 s.f.  (4, 5, 6, 0)', size=34), T(10, '205.3 -> 4 s.f.  ·  leading zeros never count', size=32),
     T(11, 'Round 3.14159 to 4 s.f. -> next digit 5 ≥ 5 -> round up -> [h:3.142]', size=34, color='black'))

p = page('Roots: Where to Start', 1)
beat(p, '''Equations come in two types. Algebraic equations have only powers of x, like x cubed minus 2 x minus 5. Transcendental equations contain functions like sine, log, or e to the x.
A root is a value of x that makes f of x equal to zero.''',
     T(0, '[k:Algebraic]: x³ - 2x - 5 = 0      [k:Transcendental]: x log₁₀x - 1.2 = 0,  cos x = x eˣ', size=32),
     T(1, '[h:root] α:  f(α) = 0', size=36, color='black'))
P, gr = Plot((1080, 380, 620, 420), (0, 3.4), (-8, 18), f)
beat(p, '''Every method starts from one simple fact. If f is continuous, and f of a and f of b have opposite signs, then there is at least one root between a and b.
For our equation, f of 2 is minus 1 and f of 3 is 16. The sign changes, so a root lies between 2 and 3.''',
     Stamp(1650, 140),
     T(3, 'f(a) and f(b) have [h:opposite signs] -> a root lies between a and b', size=32, color='black'),
     Tab(180, 460, [140, 160, 160, 160, 160], 54, [['x', '0', '1', '2', '3'], ['f(x)', '-5', '-6', '-1', '16']], size=30, colors={(1, 3): 'red', (1, 4): 'green'}),
     T(0, 'sign change between 2 and 3', x=180, y=620, size=30, color='red'),
     gr, *Tick(P, 2, '2'), *Tick(P, 3, '3'), Dot(P(ROOT, 0), 'green'), T(0, 'f(x) = x³ - 2x - 5', x=1150, y=400, size=28, color='blue'))
beat(p, '''We'll solve this same equation with five different methods, so you can see which method is fastest. The true root is 2.0945515.
Two more words you'll hear: an iteration is one repeat of the steps, and the order of convergence tells how fast the error shrinks. Order 1 is slow, order 2 is very fast.''',
     T(10, f'Same equation, 5 methods.  True root = [h:{ROOT:.7f}]', size=34, color='black'),
     T(11, 'iteration = one repeat of the steps;   order p: eₙ₊₁ ≈ C · eₙᵖ', size=32), T(12, 'p = 1 (linear, slow)  ·  p = 2 (quadratic, digits double each step)', size=30, color='green'))

# ===================================================================================== CH 2 bisection
chapter(2, 'Chapter two. The bisection method. The simplest method, and it never fails.')

BI = bisection(2, 3, 10)
p = page('Bisection Method: Idea', 2)
P, gr = Plot((1060, 300, 640, 460), (1.6, 3.2), (-6, 22), f)
beat(p, '''Bisection means cutting into two halves. Start with an interval a to b where the sign of f changes. Find the midpoint, x equals a plus b by 2.''',
     T(0, '[h:x = (a + b) / 2]', size=44, color='red'), T(1, 'start: f(a) · f(b) < 0', size=34),
     gr, *Tick(P, 2, 'a = 2'), *Tick(P, 3, 'b = 3'), *Tick(P, 2.5, 'x₁ = 2.5', color='green', below=False), Dot(P(2.5, f(2.5)), 'green'))
beat(p, '''Now check the sign of f at the midpoint. Keep the half where the sign still changes, and throw away the other half. Then repeat.
Every step cuts the interval in half, so the root is trapped in a smaller and smaller box.''',
     T(3, 'Steps:', size=36, font='bold', color='black'), T(4, '1) x = (a + b)/2,  find f(x)', size=32), T(5, '2) if f(a) · f(x) < 0  ->  b = x', size=32),
     T(6, '3) else  ->  a = x', size=32), T(7, '4) repeat until a and b agree', size=32), T(9, 'the root is trapped in a box that halves every step', size=30, color='green'))
beat(p, '''Bisection always converges, because the root can never escape the interval. But it's slow: the error only halves each time, so its order is 1.
To get an accuracy epsilon, you need n steps where 2 to the n is at least b minus a divided by epsilon.''',
     Stamp(1650, 140, 'MOST ASKED'),
     T(11, '[g:always converges]  ·  [r:slow: order 1]  ·  error ≤ (b - a) / 2ⁿ', size=32, color='black'),
     T(12, 'iterations needed:  n ≥ log((b - a)/ε) / log 2', size=34, color='red'))

p = page('Bisection Method: Solved Example', 2)
beat(p, '''Example: find the root of x cubed minus 2 x minus 5 between 2 and 3. The midpoint is 2.5, and f of 2.5 is plus 5.625. f of 2 is negative, so the root is between 2 and 2.5.''',
     Stamp(1650, 140, 'NUMERICAL'), T(0, 'f(x) = x³ - 2x - 5,   a = 2 (f = -1),   b = 3 (f = 16)', size=32, color='black'))
beat(p, '''Keep going. The next midpoint is 2.25, which is positive, so b becomes 2.25. Then 2.125 is positive, and 2.0625 is negative, so a moves up.
Watch how the x column settles near 2.09.''',
     Tab(180, 300, [100, 210, 210, 230, 260, 90], 46, [['n', 'a', 'b', 'x = (a+b)/2', 'f(x)', 'sign']] +
         [[str(i), f'{a:.6g}', f'{b:.6g}', f'{x:.7g}', f4(fx), sgn(fx)] for i, a, b, x, fx in BI], size=27,
         colors={**{(r, 5): ('red' if BI[r - 1][4] < 0 else 'green') for r in range(1, 11)}}))
beat(p, f'''After ten iterations, x is 2.0947, and the true root is 2.0946. And our formula agrees: for an accuracy of 0.001 from an interval of length 1,
2 to the n must be at least 1000, so n is 10.''',
     T(0, 'after 10 steps:', x=1300, y=L(2), size=30, color='black'), T(0, f'x ≈ [h:{BI[-1][3]:.4f}]', x=1300, y=L(3), size=36, color='red'),
     T(0, f'true root {ROOT:.4f}', x=1300, y=L(4), size=30, color='green'),
     T(0, 'ε = 0.001:  2ⁿ ≥ 1/0.001', x=1300, y=L(6), size=30), T(0, '=> n ≥ 9.97 => n = 10', x=1300, y=L(7), size=30, color='red'))

# ===================================================================================== CH 3 regula falsi
chapter(3, 'Chapter three. The regula falsi method, also called the method of false position.')

RF = regula_falsi(2, 3, 8)
p = page('Regula Falsi Method', 3)
P, gr = Plot((1200, 300, 520, 380), (1.8, 3.15), (-4, 18), f)
beat(p, '''Bisection ignores the values of f. Regula falsi uses them. Join the two points a, f of a and b, f of b with a straight line, called a chord.
Where this chord cuts the x axis is our next guess.''',
     T(0, 'join (a, f(a)) and (b, f(b)) with a [h:straight line]', size=32, color='black'),
     T(1, '[h:x = (a·f(b) - b·f(a)) / (f(b) - f(a))]', size=38, color='red'),
     gr, Ln([P(2, f(2)), P(3, f(3))], 'red', 3), Dot(P(2, f(2))), Dot(P(3, f(3))), *Tick(P, RF[0][3], 'x₁', color='green', below=False), Dot(P(RF[0][3], 0), 'green'))
beat(p, f'''Like bisection, we keep the part where the sign changes. For our example, the first guess is 2 times 16, minus 3 times minus 1, over 16 minus minus 1. That's 35 over 17, which is 2.0588.
f of 2.0588 is negative, so a becomes 2.0588.''',
     Stamp(1650, 140, 'NUMERICAL'),
     T(3, f'x₁ = (2·16 - 3·(-1)) / (16 - (-1)) = 35/17 = [h:{RF[0][3]:.4f}]', size=32), T(4, f'f(x₁) = {RF[0][4]:.4f} < 0  ->  a = {RF[0][3]:.4f}', size=30, color='red'))
beat(p, f'''Repeating gives 2.0813, 2.0896, 2.0927, and it slowly climbs to 2.0946. Notice that b stays stuck at 3. That's why regula falsi is also of order 1,
but it's usually faster than bisection.''',
     Tab(180, 560, [90, 220, 140, 230, 230], 44, [['n', 'a', 'b', 'x', 'f(x)']] + [[str(i), f4(a), f'{b:g}', f4(x), f4(fx)] for i, a, b, x, fx in RF], size=26,
         fills={(8, 3): 'yellow'}),
     T(0, 'b stays fixed at 3', x=1200, y=L(11), size=30, color='red'), T(0, '-> order 1 (linear)', x=1200, y=L(12), size=30, color='red'))

# ===================================================================================== CH 4 secant
chapter(4, 'Chapter four. The secant method.')

SC = secant(2, 3, 4)
p = page('Secant Method', 4)
beat(p, '''The secant method uses the same straight line formula, but with one big difference: it does not check signs. It always uses the two latest values, x n minus 1 and x n.
Students often confuse it with regula falsi, so remember this: regula falsi keeps the root bracketed, secant just uses the newest two points.''',
     T(0, '[h:xₙ₊₁ = xₙ - f(xₙ) · (xₙ - xₙ₋₁) / (f(xₙ) - f(xₙ₋₁))]', size=36, color='red'),
     Tab(180, 330, [360, 560, 560], 50, [['', 'Regula falsi', 'Secant'], ['points used', 'two points with opposite signs', 'the two latest points'],
         ['sign check', 'yes, always', 'no'], ['speed', 'order 1', 'order 1.618 (faster)'], ['always converges?', 'yes', 'not always']], size=29,
         colors={(r, 0): 'red' for r in range(1, 5)}))
beat(p, f'''Example: start with x 0 equals 2 and x 1 equals 3. The first new value is 2.0588, the same as regula falsi. But next, we simply use the two latest values, 3 and 2.0588,
without checking any signs. The next values are 2.0813, then 2.0948, and then 2.09455. Only four steps!''',
     Stamp(1650, 140, 'NUMERICAL'),
     Tab(180, 640, [90, 230, 230, 260, 260], 46, [['n', 'xₙ₋₁', 'xₙ', 'xₙ₊₁', 'f(xₙ₊₁)']] + [[str(i), f4(a), f4(b), f6(x), f'{fx:.6f}'] for i, a, b, x, fx in SC], size=27,
         fills={(4, 3): 'yellow'}),
     T(0, f'root ≈ [h:{SC[-1][3]:.5f}]', x=1320, y=760, size=34, color='red'), T(0, 'in only 4 steps', x=1320, y=820, size=30, color='red'))

# ===================================================================================== CH 5 Newton-Raphson
chapter(5, 'Chapter five. The Newton Raphson method. The most asked root finding method in exams.')

NR = newton(2, 3); NR2 = newton(2.5, 3, g2, dg2); SQ = sqrt_newton(12, 3.5, 3)
p = page('Newton-Raphson Method', 5)
P, gr = Plot((1200, 250, 520, 360), (1.8, 2.9), (-3, 14), f)
beat(p, '''Newton Raphson uses the tangent line instead of a chord. Start from one guess x 0. Draw the tangent to the curve at that point. Where the tangent cuts the x axis is the next guess.''',
     gr, Dot(P(2.6, f(2.6))), Ln([P(2.6 - f(2.6) / df(2.6), 0), P(2.85, f(2.6) + df(2.6) * 0.25)], 'red', 3), Dot(P(2.6 - f(2.6) / df(2.6), 0), 'green'),
     T(0, 'tangent at x₀', x=1240, y=300, size=26, color='red'), T(0, 'x₁', x=P(2.6 - f(2.6) / df(2.6), 0)[0] - 14, y=P(0, 0)[1] + 40, size=28, color='green'),
     T(0, '[h:xₙ₊₁ = xₙ - f(xₙ) / f’(xₙ)]', size=44, color='red'))
beat(p, '''Why this formula? Near x n, the curve is almost a straight line: f of x n plus h is about f of x n plus h times f dash of x n. Set it to zero, and h equals minus f over f dash.''',
     T(2, 'f(xₙ + h) ≈ f(xₙ) + h·f’(xₙ) = 0', size=32), T(3, '=> h = -f(xₙ)/f’(xₙ)', size=32, color='black'))
beat(p, f'''Example: x cubed minus 2 x minus 5, so f dash is 3 x squared minus 2. Start at x 0 equals 2. f is minus 1 and f dash is 10, so x 1 is 2 plus 0.1, which is 2.1.
Then 2.094568, then 2.094551. Correct to six decimals in three steps. That's the power of order 2: the number of correct digits roughly doubles every step.''',
     Stamp(1650, 140, 'NUMERICAL'),
     T(6, "f’(x) = 3x² - 2,   x₀ = 2", size=30, color='black'),
     Tab(180, 680, [90, 240, 240, 220, 260], 48, [['n', 'xₙ', 'f(xₙ)', "f’(xₙ)", 'xₙ₊₁']] + [[str(i), f6(x), f'{fx:.6f}', f4(d), f6(x1)] for i, x, fx, d, x1 in NR], size=28,
         fills={(3, 4): 'yellow'}),
     T(0, f'root = [h:{NR[-1][4]:.6f}]', x=1300, y=760, size=34, color='red'), T(0, 'in 3 steps  ·  order 2', x=1300, y=820, size=30, color='red'))

p = page('Newton-Raphson: More Examples', 5)
beat(p, f'''A transcendental example: x log x equals 1.2, with log to base 10. Here f dash is log x plus 0.4343, because the derivative of log base 10 of x is 1 over x times log e.
Starting at 2.5, we get 2.7465, then 2.7406, and the root is 2.7406.''',
     Stamp(1650, 140, 'NUMERICAL'),
     T(0, 'f(x) = x log₁₀x - 1.2,   f’(x) = log₁₀x + 0.4343', size=32, color='black'),
     *[T(1 + i, f'x{"₁₂₃"[i]} = {x:.4f} - ({fx:.4f}) / {d:.4f} = {x1:.4f}', size=30) for i, (_, x, fx, d, x1) in enumerate(NR2)],
     T(4, f'root ≈ [h:{NR2[-1][4]:.4f}]', size=34, color='red'))
beat(p, f'''Newton Raphson also gives famous formulas. For the square root of N, use f of x equals x squared minus N. The formula becomes x n plus 1 equals half of x n plus N over x n.
For the square root of 12, starting at 3.5, we get 3.4643, then 3.4641. Done!''',
     T(6, '[k:Square root of N]:  [h:xₙ₊₁ = ½ (xₙ + N/xₙ)]', size=34), T(7, f'√12:  3.5 -> {SQ[1]:.4f} -> {SQ[2]:.4f}   ✓ (√12 = 3.4641)', size=32),
     T(8, '[k:Reciprocal 1/N]:  xₙ₊₁ = xₙ (2 - N·xₙ)     [k:p-th root]:  xₙ₊₁ = ((p - 1)xₙᵖ + N) / (p·xₙᵖ⁻¹)', size=30))
beat(p, '''Newton Raphson can fail. If f dash is close to zero, the tangent is almost flat and the next guess jumps far away. A bad starting point can also send it the wrong way.
So always pick x 0 close to the root, using the sign change table.''',
     T(10, '[r:Fails] when f’(xₙ) ≈ 0 (flat tangent) or x₀ is far from the root', size=32, color='black'),
     T(11, 'Tip: choose x₀ from the sign-change table; condition |f·f’’| < (f’)²', size=30, color='green'))

# ===================================================================================== CH 6 fixed point
chapter(6, 'Chapter six. Fixed point iteration, also called the iteration method. And then we compare all five methods.')

FP = fixed_point(2, 6)
p = page('Fixed-Point Iteration', 6)
beat(p, '''Rewrite f of x equals zero in the form x equals phi of x. Start with a guess x 0, and keep putting it back: x 1 equals phi of x 0, x 2 equals phi of x 1, and so on.''',
     T(0, 'f(x) = 0   ->   [h:x = φ(x)]   ->   xₙ₊₁ = φ(xₙ)', size=38, color='black'))
beat(p, '''But there are many ways to write x equals phi of x, and not all of them work. The rule: the iteration converges if the absolute value of phi dash of x is less than 1 near the root.
For x cubed minus 2 x minus 5, take x equals cube root of 2 x plus 5. Here phi dash at 2 is about 0.15, which is less than 1. Good.''',
     Stamp(1650, 140, 'MOST ASKED'),
     T(2, 'converges if [h:|φ’(x)| < 1] near the root', size=36, color='red'),
     T(3, 'x³ = 2x + 5  ->  φ(x) = (2x + 5)^(1/3)', size=32), T(4, "φ’(x) = (2/3)(2x + 5)^(-2/3);  |φ’(2)| = 0.154 < 1 ✓", size=32),
     T(5, '[r:bad choice]: x = (x³ - 5)/2  ->  |φ’| = 3x²/2 = 6 > 1  ✗ (diverges)', size=30, color='black'))
beat(p, '''Starting at 2: 2.0801, 2.0924, 2.0942, 2.0945, and it settles at 2.0946. It's order 1, but very easy to compute.''',
     Stamp(1650, 520, 'NUMERICAL'),
     Tab(180, 640, [90, 280], 44, [['n', 'xₙ']] + [[str(i), f6(x)] for i, x in FP], size=27, fills={(6, 1): 'yellow'}),
     T(0, f'-> {ROOT:.4f}', x=600, y=900, size=34, color='red'))

def first_ok(xs):
    for i, x in enumerate(xs, 1):
        if all(round(v, 4) == round(ROOT, 4) for v in xs[i - 1:]): return i
BIn = first_ok([r[3] for r in bisection(2, 3, 30)]); RFn = first_ok([r[3] for r in regula_falsi(2, 3, 30)]); SCn = first_ok([r[3] for r in secant(2, 3, 8)])
NRn = first_ok([r[4] for r in newton(2, 8)]); FPn = first_ok([x for _, x in fixed_point(2, 30)])
p = page('Compare All 5 Root Methods', 6)
beat(p, f'''Now the comparison everyone needs. Same equation, same start. To get 2.0946 correct to four decimals, bisection needed {BIn} steps, regula falsi {RFn},
fixed point iteration {FPn}, secant {SCn}, and Newton Raphson only {NRn}.''',
     Stamp(1650, 140, 'MOST ASKED'),
     Tab(180, 250, [380, 260, 260, 620], 54, [['Method', 'steps (4 d.p.)', 'order', 'needs'], ['Bisection', str(BIn), '1', 'interval with sign change'],
         ['Regula falsi', str(RFn), '1', 'interval with sign change'], ['Fixed point', str(FPn), '1', '|φ’(x)| < 1'], ['Secant', str(SCn), '1.618', 'two starting points'],
         ['Newton-Raphson', str(NRn), '2', "f’(x), one good start"]], size=30, colors={(r, 1): 'red' for r in range(1, 6)}, fills={(5, 1): 'yellow'}),
     *sum([[T(0, nm, x=180, y=L(7) + 34 + 56 * i, size=28, color='black'), Box(520, L(7) + 34 + 56 * i - 32, 60 * k, 40, None, 'green' if k < 3 else 'red', fill='green' if k < 3 else 'pink'),
            T(0, str(k), x=536 + 60 * k, y=L(7) + 34 + 56 * i, size=28, color='red')] for i, (nm, k) in enumerate([('Bisection', BIn), ('Regula falsi', RFn), ('Fixed point', FPn), ('Secant', SCn), ('Newton-Raphson', NRn)])], []))
beat(p, '''So which one should you use? If the paper names a method, use it. If not, Newton Raphson is the fastest when the derivative is easy. Bisection is the safest, because it never fails.''',
     T(13, '[h:Exam tip]: method named? use it.  Not named? Newton-Raphson (fast) or bisection (safe)', size=31, color='black'),
     T(14, 'Always show: f(x), the interval or x₀, the formula, a neat table, and the final root', size=30, color='green'))

PRC = practice()

p = page('Practice: Roots of Equations', 6)
beat(p, 'Practice time. Pause the video and try these four questions. First, bisection for x cubed minus x minus 1 between 1 and 2. Second, Newton Raphson for the square root of 28. Third, regula falsi for x e to the x equals cos x between 0 and 1. Fourth, Newton Raphson for x equals e to the minus x.',
     Stamp(1650, 140, 'PRACTICE'),
     T(0, 'Q1. Bisection: x³ - x - 1 = 0 in (1, 2), correct to 3 decimals', size=31, color='black'),
     T(2, 'Q2. Newton-Raphson: find √28 correct to 4 decimals', size=31, color='black'),
     T(4, 'Q3. Regula falsi: x eˣ = cos x in (0, 1), 4 decimals', size=31, color='black'),
     T(6, 'Q4. Newton-Raphson: x = e⁻ˣ, start x₀ = 0.5', size=31, color='black'))
beat(p, "Here are the answers: 1.325, 5.2915, 0.5178, and 0.5671. If yours match, you've mastered roots of equations.",
     T(1, 'Answer: ' + f'{PRC["bis"]:.3f}', x=240, size=30, color='green'),
     T(3, 'Answer: ' + f'{PRC["sqrt28"]:.4f}', x=240, size=30, color='green'),
     T(5, 'Answer: ' + f'{PRC["xecos"]:.4f}', x=240, size=30, color='green'),
     T(7, 'Answer: ' + f'{PRC["omega"]:.4f}', x=240, size=30, color='green'))
