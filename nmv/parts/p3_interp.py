# ===================================================================================== chapters 12-15 (finite differences & interpolation)
def dtab_rows(xs, ys, nd=4, fmt=lambda v: f'{v:g}'):
    '''rows: x, y, Δy, Δ²y ... with Δ^k y_i in row i'''
    t = diff_table(ys); rows = []
    for i in range(len(ys)):
        rows.append([fmt(xs[i]) if not isinstance(xs[i], str) else xs[i]] + [fmt(t[k][i]) if i < len(t[k]) else '' for k in range(min(nd + 1, len(t)))])
    return rows

chapter(12, 'Chapter twelve. Finite differences. These are the building blocks of every interpolation formula.')

p = page('Finite Difference Operators', 12)
beat(p, '''Suppose x values are equally spaced, with a gap h, and y values are given. The forward difference, delta y 0, is y 1 minus y 0.
The backward difference, nabla y 1, is also y 1 minus y 0, but named from the right end. And the central difference, small delta y half, is the same number, named from the middle.''',
     Stamp(1650, 140, 'MOST ASKED'),
     T(0, 'x₀, x₀ + h, x₀ + 2h, ...   with   y₀, y₁, y₂, ...', size=32, color='black'),
     T(1, '[k:Forward] Δy₀ = y₁ - y₀      [k:Backward] ∇y₁ = y₁ - y₀      [k:Central] δy₁/₂ = y₁ - y₀', size=31),
     T(2, 'same number, different names: it depends on where you stand', size=28, color='green'))
beat(p, '''The shift operator E moves one step forward: E of y x is y of x plus h. All the other operators can be written using E. Delta is E minus 1. Nabla is 1 minus E inverse.
Small delta is E to the half minus E to the minus half. The averaging operator mu is half of E to the half plus E to the minus half. And E equals e to the h D, where D is the derivative.''',
     Tab(180, 400, [520, 520], 52, [['Operator', 'In terms of E'], ['Shift  E yₓ = yₓ₊ₕ', 'E'], ['Forward  Δ', '[h:Δ = E - 1]'], ['Backward  ∇', '∇ = 1 - E⁻¹'],
         ['Central  δ', 'δ = E^½ - E^-½'], ['Average  μ', 'μ = ½ (E^½ + E^-½)'], ['Derivative  D', 'E = e^(hD)']], size=30, colors={(r, 0): 'red' for r in range(1, 7)}))
beat(p, '''A favourite exam proof: show that delta minus nabla equals delta times nabla, which equals small delta squared. Write all in E. Delta minus nabla is E minus 2 plus E inverse.
Delta nabla is E minus 1 times 1 minus E inverse, which is also E minus 2 plus E inverse. And small delta squared, E to the half minus E to the minus half, squared, gives the same. Proved.''',
     T(0, 'Prove: Δ - ∇ = Δ∇ = δ²', x=1300, y=L(4), size=30, color='black'),
     T(0, 'Δ - ∇ = (E - 1) - (1 - E⁻¹)', x=1300, y=L(5), size=26), T(0, '        = E - 2 + E⁻¹', x=1300, y=L(6), size=26),
     T(0, 'Δ∇ = (E - 1)(1 - E⁻¹)', x=1300, y=L(7), size=26), T(0, '     = E - 2 + E⁻¹', x=1300, y=L(8), size=26),
     T(0, 'δ² = (E^½ - E^-½)² = E - 2 + E⁻¹ ✓', x=1300, y=L(9), size=26, color='green'))

p = page('Difference Tables', 12)
CU = [1, 8, 27, 64, 125]
beat(p, '''A difference table puts the differences in columns. Take y equals x cubed, for x from 1 to 5. The first differences are 7, 19, 37, 61. Take differences again: 12, 18, 24.
Again: 6, 6. And the fourth differences are zero.''',
     Tab(180, 260, [120, 150, 150, 150, 150, 150], 52, [['x', 'y = x³', 'Δy', 'Δ²y', 'Δ³y', 'Δ⁴y']] + dtab_rows([1, 2, 3, 4, 5], CU), size=30,
         fills={(1, 4): 'yellow', (2, 4): 'yellow'}, colors={(1, 5): 'red'}))
beat(p, '''This shows a key rule. For a polynomial of degree n, the n th differences are constant, and all higher differences are zero. For x cubed with h equals 1, the third difference is 3 factorial times h cubed, which is 6.
You can use this rule to check your table, and to find missing values.''',
     Stamp(1650, 140),
     T(8, 'Degree-n polynomial  ->  [h:Δⁿy is constant]  and  Δⁿ⁺¹y = 0', size=34, color='black'),
     T(9, 'Here: Δ³y = 3! · h³ = 6  (for y = x³, h = 1)', size=32), T(10, 'use it to check tables and to find missing terms', size=30, color='green'))

MT = missing_term()
p = page('Finding Missing Terms', 12)
beat(p, '''Example: the values of y at x equals 0, 1, 2, 3, 4 are 1, 3, 9, a missing value, and 81. Find the missing value. We know four values, so we treat y as a polynomial of degree 3.
That means the fourth difference is zero.''',
     Stamp(1650, 140, 'NUMERICAL'),
     Tab(180, 260, [120, 120, 120, 120, 120, 120], 52, [['x', '0', '1', '2', '3', '4'], ['y', '1', '3', '9', '?', '81']], size=30, colors={(1, 4): 'red'}),
     T(5, '4 known values  ->  degree 3  ->  [h:Δ⁴y₀ = 0]', size=34, color='black'))
beat(p, f'''Delta to the 4 is E minus 1 to the power 4. Expand it with the binomial theorem: y 4 minus 4 y 3 plus 6 y 2 minus 4 y 1 plus y 0 equals zero.
Put in the numbers: 81 minus 4 y 3 plus 54 minus 12 plus 1 equals zero. So 4 y 3 equals 124, and the missing value is 31.''',
     T(6, '(E - 1)⁴ y₀ = 0  ->  y₄ - 4y₃ + 6y₂ - 4y₁ + y₀ = 0', size=34),
     T(7, '81 - 4y₃ + 6(9) - 4(3) + 1 = 0  ->  4y₃ = 124', size=34), T(8, f'[h:y₃ = {MT}]', size=40, color='red'))
beat(p, '''Rule to remember: if n values are known, set the n th difference to zero. With two missing values, write two such equations and solve them together.''',
     T(10, 'n values known  ->  Δⁿ = 0;   two missing values  ->  two equations', size=32, color='green'))

# ===================================================================================== CH 13 Newton forward & backward
chapter(13, "Chapter thirteen. Newton's forward and backward interpolation formulas.")

NFp, NFparts, NFv = newton_forward(POP_X, POP_Y, 1895); NBp, NBparts, NBv = newton_backward(POP_X, POP_Y, 1925)
p = page('Newton Forward Interpolation', 13)
beat(p, '''Interpolation means estimating a value between the entries of a table. When the x values are equally spaced and the required x is near the beginning of the table, use Newton's forward formula.
First compute p, which is x minus x 0, divided by h.''',
     Stamp(1650, 140, 'MOST ASKED'),
     T(0, '[k:p = (x - x₀) / h]', size=36, color='red'),
     T(1, '[h:y = y₀ + pΔy₀ + p(p-1)/2! Δ²y₀ + p(p-1)(p-2)/3! Δ³y₀ + p(p-1)(p-2)(p-3)/4! Δ⁴y₀ + ...]', size=30, color='black'))
beat(p, '''Example: the population of a town, in thousands, was 46 in 1891, 66 in 1901, 81 in 1911, 93 in 1921, and 101 in 1931. Make the difference table.
For the forward formula, we use the top diagonal: 46, 20, minus 5, 2, and minus 3.''',
     Tab(180, 340, [150, 120, 120, 120, 120, 120], 52, [['year x', 'y', 'Δy', 'Δ²y', 'Δ³y', 'Δ⁴y']] + dtab_rows(POP_X, POP_Y), size=30,
         fills={(1, c): 'yellow' for c in range(1, 6)}),
     T(0, 'forward formula uses', x=1000, y=420, size=30, color='black'), T(0, 'the [h:top row]: 46, 20, -5, 2, -3', x=1000, y=480, size=30))

p = page('Newton Forward: Solved Example', 13)
beat(p, f'''Find the population in 1895. Here x 0 is 1891 and h is 10, so p is 4 over 10, which is 0.4.''',
     Stamp(1650, 140, 'NUMERICAL'), T(0, f'x = 1895:   p = (1895 - 1891)/10 = [h:{NFp}]', size=36, color='black'))
beat(p, '''Now each term. y 0 is 46. p delta y 0 is 0.4 times 20, which is 8. Next, p times p minus 1 over 2, times minus 5: that's 0.4 times minus 0.6 over 2, times minus 5, which is 0.6.
The third difference term is 0.128, and the fourth difference term is 0.1248.''',
     T(2, 'y = 46 + (0.4)(20) + (0.4)(-0.6)/2 · (-5) + (0.4)(-0.6)(-1.6)/6 · (2)', size=30),
     T(3, '      + (0.4)(-0.6)(-1.6)(-2.6)/24 · (-3)', size=30),
     T(4, '  = ' + ' + '.join(f'{v:.4g}' for v in NFparts), size=32, color='black'))
beat(p, f'''Add them up: the population in 1895 is about 54.85 thousand. Notice that each new term is smaller than the last. That tells you the formula is working well.''',
     T(6, f'y(1895) = [h:{NFv:.4f}] thousand ≈ 54.85 thousand', size=36, color='red'),
     T(8, 'each term smaller than the last -> the formula is converging nicely', size=30, color='green'))

p = page('Newton Backward Interpolation', 13)
beat(p, '''For a value near the end of the table, use Newton's backward formula. Now p is x minus x n, over h, where x n is the last x value. So p is negative.
The formula uses nabla, and the bottom diagonal of the table: 101, 8, minus 4, minus 1, and minus 3.''',
     Stamp(1650, 140, 'MOST ASKED'),
     T(0, '[k:p = (x - xₙ) / h]', size=36, color='red'),
     T(1, '[h:y = yₙ + p∇yₙ + p(p+1)/2! ∇²yₙ + p(p+1)(p+2)/3! ∇³yₙ + p(p+1)(p+2)(p+3)/4! ∇⁴yₙ]', size=30, color='black'),
     Tab(180, 330, [150, 120, 120, 120, 120, 120], 50, [['year x', 'y', '∇y', '∇²y', '∇³y', '∇⁴y']] + dtab_rows(POP_X, POP_Y), size=29,
         fills={(5, 1): 'yellow', (4, 2): 'yellow', (3, 3): 'yellow', (2, 4): 'yellow', (1, 5): 'yellow'}),
     T(0, 'backward uses the', x=1000, y=400, size=30, color='black'), T(0, '[h:bottom diagonal]: 101, 8, -4, -1, -3', x=1000, y=460, size=30))
beat(p, f'''Find the population in 1925. p is 1925 minus 1931, over 10, which is minus 0.6. The terms are 101, minus 4.8, 0.48, 0.056 and 0.1008.
So the population in 1925 is about 96.84 thousand.''',
     Stamp(1650, 520, 'NUMERICAL'),
     T(9, f'x = 1925:  p = (1925 - 1931)/10 = {NBp}', size=34, color='black'),
     T(10, '  y = ' + ' + '.join(f'({v:.4g})' for v in NBparts), size=30),
     T(11, f'y(1925) = [h:{NBv:.4f}] thousand', size=36, color='red'))
beat(p, '''Exam rule: near the start of the table, use forward. Near the end, use backward. Near the middle, use the central difference formulas from the next chapter.''',
     T(13, '[k:start] -> forward     [k:end] -> backward     [k:middle] -> central formulas', size=32, color='green'))

# ===================================================================================== CH 14 central differences
chapter(14, 'Chapter fourteen. Central difference formulas: Gauss, Stirling, Bessel and Everett.')

Cp, Ct, CR, Ctrue = central(32)
SUB = ['₋₂', '₋₁', '₀', '₁', '₂', '₃']
crow = [[f'{CX[i]}', f'y{SUB[i]}'] + [f'{Ct[k][i]:.4f}' if i < len(Ct[k]) else '' for k in range(5)] for i in range(6)]
p = page('Central Difference Table', 14)
beat(p, '''When the required x is near the middle of the table, central formulas are more accurate. Pick x 0 in the middle, and number the points minus 2, minus 1, 0, 1, 2, 3.
Our table is y equals log x, base 10, for x from 20 to 45, with h equals 5. We want y at x equals 32.''',
     T(0, 'x₀ in the middle  ->  points numbered ..., -2, -1, 0, 1, 2, ...', size=32, color='black'),
     T(1, 'y = log₁₀x,  h = 5,  x₀ = 30,  find y(32)', size=32),
     Tab(180, 330, [100, 80, 160, 160, 160, 160, 160], 50, [['x', '', 'y', 'Δy', 'Δ²y', 'Δ³y', 'Δ⁴y']] + crow, size=26, fills={(3, 2): 'yellow'}))
beat(p, f'''Here p is 32 minus 30, over 5, which is 0.4. In this table, row i shows delta to the k of y i. The central formulas use the differences on the rows just above and below x 0.''',
     Stamp(1650, 140),
     T(10, f'[h:p = (32 - 30)/5 = {Cp}]', size=36, color='red'), T(11, 'row i holds Δᵏyᵢ;   central formulas use rows around x₀', size=30))
beat(p, '''Which formula is best? Stirling works best when p is between minus a quarter and a quarter. Bessel and Everett work best when p is between a quarter and three quarters.
Gauss forward suits p between 0 and 1, and Gauss backward suits p between minus 1 and 0. Here p is 0.4, so Bessel or Everett is the best choice.''',
     Tab(1200, 560, [280, 260], 48, [['Formula', 'best for'], ['Stirling', '-1/4 < p < 1/4'], ['Bessel / Everett', '1/4 < p < 3/4'], ['Gauss forward', '0 < p < 1'], ['Gauss backward', '-1 < p < 0']],
         size=27, colors={(2, 0): 'red', (2, 1): 'red'}))

p = page('Gauss Forward & Backward Formulas', 14)
beat(p, f'''Gauss forward formula: y p equals y 0, plus p delta y 0, plus p times p minus 1 over 2 factorial, times delta squared y minus 1, plus p plus 1, p, p minus 1 over 3 factorial, times delta cubed y minus 1,
and so on. With our numbers, it gives 1.50513.''',
     Stamp(1650, 140, 'NUMERICAL'),
     T(0, '[k:Gauss forward]:', size=34, color='red'),
     T(1, 'yₚ = y₀ + pΔy₀ + p(p-1)/2! Δ²y₋₁ + (p+1)p(p-1)/3! Δ³y₋₁ + (p+1)p(p-1)(p-2)/4! Δ⁴y₋₂', size=29),
     T(2, f'   = 1.4771 + 0.4(0.0670) + 0.4(-0.6)/2 (-0.0122) + ...  = [h:{CR["gauss_forward"]:.5f}]', size=30, color='black'))
beat(p, f'''Gauss backward formula uses delta y minus 1 instead of delta y 0, and the factors change to p plus 1. It also gives 1.50513.''',
     T(4, '[k:Gauss backward]:', size=34, color='red'),
     T(5, 'yₚ = y₀ + pΔy₋₁ + (p+1)p/2! Δ²y₋₁ + (p+1)p(p-1)/3! Δ³y₋₂ + (p+2)(p+1)p(p-1)/4! Δ⁴y₋₂', size=29),
     T(6, f'   = 1.4771 + 0.4(0.0792) + 1.4(0.4)/2 (-0.0122) + ...  = [h:{CR["gauss_backward"]:.5f}]', size=30, color='black'))
beat(p, '''A simple memory trick: Gauss forward goes down a zig zag path through the table: delta y 0, then up to delta squared y minus 1, then delta cubed y minus 1.
Gauss backward zig zags the other way: delta y minus 1 first. Both are the parents of the next formulas.''',
     T(8, 'Memory: forward zig-zags Δy₀ -> Δ²y₋₁ -> Δ³y₋₁ -> Δ⁴y₋₂', size=30, color='green'),
     T(9, '        backward zig-zags Δy₋₁ -> Δ²y₋₁ -> Δ³y₋₂ -> Δ⁴y₋₂', size=30, color='green'),
     T(11, 'Stirling = average of the two Gauss formulas', size=32, color='black'))

p = page('Stirling, Bessel & Laplace-Everett', 14)
beat(p, f'''Stirling's formula is the average of Gauss forward and backward. It uses the mean of delta y 0 and delta y minus 1, and p squared terms. It gives 1.50513.''',
     Stamp(1650, 140, 'MOST ASKED'),
     T(0, '[k:Stirling]:  yₚ = y₀ + p (Δy₀ + Δy₋₁)/2 + p²/2! Δ²y₋₁ + p(p²-1)/3! (Δ³y₋₁ + Δ³y₋₂)/2 + p²(p²-1)/4! Δ⁴y₋₂', size=27),
     T(1, f'      = [h:{CR["stirling"]:.5f}]', size=30, color='black'))
beat(p, f'''Bessel's formula starts from the average of y 0 and y 1, and uses p minus a half. It gives 1.50515. Laplace Everett's formula uses only even differences,
with q equals 1 minus p. It also gives 1.50515.''',
     T(3, '[k:Bessel]:  yₚ = (y₀ + y₁)/2 + (p - ½)Δy₀ + p(p-1)/2! (Δ²y₋₁ + Δ²y₀)/2 + (p - ½)p(p-1)/3! Δ³y₋₁ + ...', size=27),
     T(4, f'      = [h:{CR["bessel"]:.5f}]', size=30, color='black'),
     T(6, '[k:Everett]:  q = 1 - p;   yₚ = q y₀ + q(q²-1)/3! Δ²y₋₁ + ... + p y₁ + p(p²-1)/3! Δ²y₀ + ...', size=27),
     T(7, f'      = [h:{CR["everett"]:.5f}]', size=30, color='black'))
beat(p, f'''Compare all five with the true value, log 32, which is 1.50515. All are very close. Bessel and Everett match exactly, just as the rule predicted for p equals 0.4.''',
     Tab(180, 680, [380, 240, 240], 44, [['Formula', 'y(32)', 'error']] + [[k, f'{v:.5f}', f'{abs(v - Ctrue):.5f}'] for k, v in
         [('Gauss forward', CR['gauss_forward']), ('Gauss backward', CR['gauss_backward']), ('Stirling', CR['stirling']), ('Bessel', CR['bessel']), ('Everett', CR['everett'])]], size=26,
         fills={(4, 1): 'yellow', (5, 1): 'yellow'}),
     T(0, f'true: log₁₀32 = {Ctrue:.5f}', x=1080, y=760, size=32, color='green'), T(0, 'p = 0.4 -> Bessel/Everett best ✓', x=1080, y=820, size=30, color='red'))

# ===================================================================================== CH 15 unequal intervals
chapter(15, "Chapter fifteen. Unequal intervals: Newton's divided differences and Lagrange's formula.")

DDt, DDv = newton_dd(DD_X, DD_Y, 9); LGt, LGv = lagrange(LG_X, LG_Y, 3)
ddrows = [[str(DD_X[i]), str(DD_Y[i])] + [str(DDt[k][i]) if i < len(DDt[k]) else '' for k in range(1, 5)] for i in range(5)]
p = page("Newton's Divided Difference Formula", 15)
beat(p, '''When the x values are not equally spaced, the earlier formulas cannot be used. Divided differences fix this. The first divided difference is y 1 minus y 0, divided by x 1 minus x 0.
The second divides the difference of two first divided differences by x 2 minus x 0, and so on.''',
     Stamp(1650, 140, 'MOST ASKED'),
     T(0, '[x₀, x₁] = (y₁ - y₀)/(x₁ - x₀);    [x₀, x₁, x₂] = ([x₁, x₂] - [x₀, x₁]) / (x₂ - x₀)', size=30, color='black'),
     T(1, '[h:f(x) = y₀ + (x - x₀)[x₀,x₁] + (x - x₀)(x - x₁)[x₀,x₁,x₂] + (x - x₀)(x - x₁)(x - x₂)[x₀,...,x₃] + ...]', size=28, color='black'))
beat(p, '''Example: x equals 5, 7, 11, 13, 17 with f equal to 150, 392, 1452, 2366, 5202. The first divided differences are 121, 265, 457, 709. Then 24, 32, 42. Then 1 and 1, and then 0.''',
     Tab(180, 330, [110, 140, 150, 150, 150, 150], 50, [['x', 'f(x)', '1st', '2nd', '3rd', '4th']] + ddrows, size=29, fills={(1, c): 'yellow' for c in range(1, 6)}))
beat(p, f'''Find f of 9. Take the top row: 150 plus 4 times 121, plus 4 times 2 times 24, plus 4 times 2 times minus 2 times 1. That's 150 plus 484 plus 192 minus 16, which is 810.''',
     Stamp(1650, 520, 'NUMERICAL'),
     T(10, 'f(9) = 150 + (4)(121) + (4)(2)(24) + (4)(2)(-2)(1) + 0', size=32),
     T(11, f'     = 150 + 484 + 192 - 16 = [h:{DDv}]', size=36, color='black'), T(12, '(check: the data is f(x) = x³ + x², and 9³ + 9² = 810 ✓)', size=28, color='green'))

p = page("Lagrange's Interpolation Formula", 15)
beat(p, '''Lagrange's formula also works for unequal intervals, and needs no difference table. Each y value is multiplied by a fraction. On top: the product of x minus every other x value.
At the bottom: the same product, but with x replaced by that point's own x value.''',
     Stamp(1650, 140, 'MOST ASKED'),
     T(0, '[h:y = Σ yᵢ · Lᵢ(x)],   Lᵢ(x) = Π (x - xⱼ)/(xᵢ - xⱼ)  over all j ≠ i', size=34, color='black'),
     T(1, 'e.g. L₀(x) = (x - x₁)(x - x₂)(x - x₃) / ((x₀ - x₁)(x₀ - x₂)(x₀ - x₃))', size=30))
beat(p, f'''Example: x equals 0, 1, 2, 5 with y equal to 2, 3, 12, 147. Find y at 3. The four terms are: 2 times 0.4, which is 0.8. 3 times minus 1.5, which is minus 4.5.
12 times 2, which is 24. And 147 times 0.1, which is 14.7.''',
     Stamp(1650, 520, 'NUMERICAL'),
     Tab(180, 340, [120, 120, 120, 120, 120], 50, [['x', '0', '1', '2', '5'], ['y', '2', '3', '12', '147']], size=30),
     T(5, 'y₀L₀ = 2 · (3-1)(3-2)(3-5)/((0-1)(0-2)(0-5)) = 2(0.4) = 0.8', size=29),
     T(6, 'y₁L₁ = 3 · (3-0)(3-2)(3-5)/((1-0)(1-2)(1-5)) = 3(-1.5) = -4.5', size=29),
     T(7, 'y₂L₂ = 12 · (3-0)(3-1)(3-5)/((2-0)(2-1)(2-5)) = 12(2) = 24', size=29),
     T(8, 'y₃L₃ = 147 · (3-0)(3-1)(3-2)/((5-0)(5-1)(5-2)) = 147(0.1) = 14.7', size=29))
beat(p, f'''Add them: 0.8 minus 4.5 plus 24 plus 14.7 equals 35. In fact, the data comes from x cubed plus x squared minus x plus 2, and at 3 that's exactly 35.
Tip: Lagrange can also be used backwards, to find x for a given y. That's called inverse interpolation: just swap the roles of x and y.''',
     T(10, f'y(3) = 0.8 - 4.5 + 24 + 14.7 = [h:{LGv}]', size=36, color='red'), T(11, '(polynomial: x³ + x² - x + 2 -> 27 + 9 - 3 + 2 = 35 ✓)', size=28, color='green'),
     T(13, '[k:Inverse interpolation]: swap x and y in Lagrange to find x for a given y', size=30))

PRC = practice()

p = page('Practice: Interpolation', 15)
beat(p, 'Practice time for interpolation. First, use Newton forward on x equals 1 to 5, with y equal to 1, 8, 27, 64, 125, to find y at 1.5. Second, use Lagrange: f of 0 is 1, f of 1 is 3, f of 3 is 55. Find f of 2. Third, find the missing term: 2, 5, 7, blank, 32.',
     Stamp(1650, 140, 'PRACTICE'),
     T(0, 'Q1. Newton forward: x = 1..5, y = 1, 8, 27, 64, 125;  find y(1.5)', size=31, color='black'),
     T(2, 'Q2. Lagrange: f(0) = 1, f(1) = 3, f(3) = 55;  find f(2)', size=31, color='black'),
     T(4, 'Q3. Missing term: y = 2, 5, 7, ?, 32 at x = 0, 1, 2, 3, 4', size=31, color='black'))
beat(p, 'Answers: 3.375, 21, and 14.',
     T(1, 'Answer: ' + f'{PRC["nf2"]:g}  (the data is x³, and 1.5³ = 3.375)', x=240, size=30, color='green'),
     T(3, 'Answer: 21', x=240, size=30, color='green'),
     T(5, 'Answer: ' + f'{PRC["miss2"]}', x=240, size=30, color='green'))
