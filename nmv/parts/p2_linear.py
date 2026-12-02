# ===================================================================================== chapters 7-11 (linear systems & eigenvalues)
def mrows(m): return [[str(v) for v in r] for r in m]

chapter(7, 'Chapter seven. Gauss elimination. Now we solve systems of linear equations.')

GEs, GEops, GEx = gauss_elim(GE_A, GE_b)
p = page('Gauss Elimination Method', 7)
beat(p, '''Gauss elimination solves a system of linear equations in two stages. First, use row operations to make every number below the diagonal zero. This is called upper triangular form.
Second, solve from the bottom equation upwards. That's called back substitution.''',
     Stamp(1650, 140, 'MOST ASKED'),
     T(0, '2x + y + z = 10', size=34, color='black'), T(1, '3x + 2y + 3z = 18', size=34, color='black'), T(2, 'x + 4y + 9z = 16', size=34, color='black'),
     T(0, '[A | b] =', x=820, y=L(1) + 30, size=32, color='black'), Mat(1000, 250, mrows(GEs[0]), bar=2))
beat(p, '''Write the augmented matrix A with b. The first pivot is 2. To make a zero below it, do R 2 minus three halves R 1, and R 3 minus one half R 1.''',
     T(5, 'Step 1:  pivot = 2', size=32, color='red'), T(6, 'R₂ -> R₂ - (3/2) R₁', size=32), T(7, 'R₃ -> R₃ - (1/2) R₁', size=32),
     Arr(700, L(6) - 10, 980, L(6) - 10, 'red'), Mat(1000, L(5) + 10, mrows(GEs[1]), bar=2, colors={(1, 0): 'red', (2, 0): 'red'}))
beat(p, '''Now the second pivot is one half. Do R 3 minus 7 times R 2. The last row becomes 0, 0, minus 2, minus 10. The matrix is now upper triangular.''',
     T(10, 'Step 2:  pivot = 1/2', size=32, color='red'), T(11, 'R₃ -> R₃ - 7 R₂', size=32),
     Arr(700, L(11) - 10, 980, L(11) - 10, 'red'), Mat(1000, L(10) + 10, mrows(GEs[2]), bar=2, colors={(2, 0): 'red', (2, 1): 'red'}),
     T(14, '[h:upper triangular] ✓', x=1000, size=32, color='green'))

p = page('Back Substitution & Pivoting', 7)
beat(p, f'''Now read the equations from the bottom. Minus 2 z equals minus 10, so z equals 5. Then half y plus three halves z equals 3, so y equals minus 9.
Finally 2 x plus y plus z equals 10, so x equals 7.''',
     Stamp(1650, 140, 'NUMERICAL'),
     T(0, '-2z = -10                    ->  [h:z = 5]', size=34), T(1, '(1/2)y + (3/2)z = 3         ->  [h:y = -9]', size=34),
     T(2, '2x + y + z = 10               ->  [h:x = 7]', size=34))
beat(p, '''Always check your answer in an original equation. In the third equation: 7 minus 36 plus 45 equals 16. Correct!''',
     T(4, 'Check (eq. 3):  7 + 4(-9) + 9(5) = 7 - 36 + 45 = 16 ✓', size=32, color='green'))
beat(p, '''Exams also ask Gauss elimination with partial pivoting. Before eliminating each column, swap rows so that the number with the largest absolute value becomes the pivot.
This avoids dividing by zero or by a tiny number, and it reduces round off error. Here, in column one, 3 is the largest, so we would first swap row 1 and row 2.''',
     T(6, '[k:Partial pivoting]: before each column, bring the [h:largest |value|] to the pivot place', size=32),
     T(7, 'why: no division by 0 or tiny numbers -> less round-off error', size=30, color='green'),
     T(9, 'column 1: |2|, |3|, |1| -> largest is 3 -> swap R₁ and R₂', size=32, color='black'),
     Mat(180, L(10), [['3', '2', '3', '18'], ['2', '1', '1', '10'], ['1', '4', '9', '16']], bar=2, colors={(0, 0): 'red'}),
     T(0, 'then eliminate as usual', x=760, y=L(11) + 20, size=30))

# ===================================================================================== CH 8 Gauss-Jordan
chapter(8, 'Chapter eight. The Gauss Jordan method, and finding the inverse of a matrix.')

GJ = gauss_jordan(GE_A, [GE_b]); GJI = gauss_jordan(GE_A, [[1, 0, 0], [0, 1, 0], [0, 0, 1]])
p = page('Gauss-Jordan Method', 8)
beat(p, '''Gauss Jordan goes one step further than Gauss elimination. It makes zeros both below and above each pivot, and makes each pivot equal to 1.
At the end, the left side becomes the identity matrix, and the answer is simply read from the last column. No back substitution needed.''',
     T(0, 'Goal: [A | b]  ->  [h:[ I | x ]]   (zeros above AND below every pivot)', size=34, color='black'),
     T(0, 'start', x=180, y=L(2), size=28, color='grey'), Mat(180, L(2) + 14, mrows(GJ[0]), bar=2))
beat(p, '''Same system. Divide row 1 by 2 to make the pivot 1, then clear column one. Next, use row 2 to clear column two, both above and below.''',
     T(0, 'R₁ ÷ 2, then clear column 1', x=1000, y=L(2), size=28, color='red'), Mat(1000, L(2) + 14, mrows(GJ[1]), bar=2),
     T(0, 'R₂ ÷ (1/2), then clear column 2', x=180, y=L(8), size=28, color='red'), Mat(180, L(8) + 14, mrows(GJ[2]), bar=2))
beat(p, '''Finally divide row 3 by minus 2, and clear column three. The left side is the identity, so x equals 7, y equals minus 9, and z equals 5. The same answer as before.''',
     Stamp(1650, 140, 'NUMERICAL'),
     T(0, 'R₃ ÷ (-2), then clear column 3', x=1000, y=L(8), size=28, color='red'), Mat(1000, L(8) + 14, mrows(GJ[3]), bar=2, fills={(0, 3): 'yellow', (1, 3): 'yellow', (2, 3): 'yellow'}),
     T(14, 'x = 7,  y = -9,  z = 5', x=1000, size=34, color='green'))

p = page('Inverse of a Matrix by Gauss-Jordan', 8)
beat(p, '''Gauss Jordan also finds the inverse of a matrix. Write A next to the identity matrix. Apply the same row operations until the left side becomes the identity.
Then the right side is A inverse.''',
     Stamp(1650, 140, 'MOST ASKED'),
     T(0, '[A | I]  ->  row operations  ->  [h:[ I | A⁻¹ ]]', size=36, color='black'),
     Mat(180, L(2), [[*map(str, GE_A[i]), *('1' if j == i else '0' for j in range(3))] for i in range(3)], cw=100, bar=2))
beat(p, '''For our matrix, after the same steps, the inverse is: minus 3, 5 by 2, minus 1 by 2; then 12, minus 17 by 2, 3 by 2; and minus 5, 7 by 2, minus 1 by 2.
Check: A times A inverse must give the identity. For example, row 1 of A times column 1 of the inverse is 2 times minus 3, plus 12, minus 5, which is 1.''',
     Arr(800, L(3), 940, L(3), 'red'),
     Mat(980, L(2), mrows(GJI[-1]), cw=100, bar=2, fills={(r, c): 'yellow' for r in range(3) for c in range(3, 6)}),
     T(8, 'A⁻¹ =  [ -3   5/2   -1/2 ]   [ 12   -17/2   3/2 ]   [ -5   7/2   -1/2 ]', size=32, color='black'),
     T(9, 'check: row 1 of A × column 1 of A⁻¹ = 2(-3) + 1(12) + 1(-5) = 1 ✓', size=32, color='green'),
     T(11, 'Gauss elimination: ~n³/3 operations  ·  Gauss-Jordan: ~n³/2 (more work, no back substitution)', size=28, color='grey'))

# ===================================================================================== CH 9 LU
chapter(9, 'Chapter nine. L U decomposition: Doolittle and Crout.')

DL, DU = doolittle(LU_A); Dy = fwd(DL, LU_b); Dx = back(DU, Dy); CL, CU = crout(LU_A); Cy = fwd(CL, LU_b); Cx = back(CU, Cy)
p = page("LU Decomposition: Doolittle's Method", 9)
beat(p, '''L U decomposition writes the matrix A as L times U, where L is lower triangular and U is upper triangular. Then A x equals b becomes two easy problems:
first solve L y equals b by forward substitution, then U x equals y by back substitution.''',
     Stamp(1650, 140, 'MOST ASKED'),
     T(0, '[h:A = L·U]  ->  A x = b  ->  (1) L y = b (forward)   (2) U x = y (backward)', size=32, color='black'),
     T(1, 'x + y + z = 1,   4x + 3y - z = 6,   3x + 5y + 3z = 4', size=32))
beat(p, '''In Doolittle's method, L has ones on its diagonal. Compare A with L times U, entry by entry. Row 1 of U is just row 1 of A: 1, 1, 1.
Then l 2 1 is 4, l 3 1 is 3, u 2 2 is 3 minus 4, which is minus 1, u 2 3 is minus 1 minus 4, which is minus 5. Then l 3 2 is 5 minus 3, over minus 1, which is minus 2.
And u 3 3 is 3 minus 3 minus 10, which is minus 10.''',
     T(3, "[k:Doolittle]: diag(L) = 1", size=32, color='red'),
     T(0, 'L =', x=180, y=L(5) + 30, size=32, color='black'), Mat(260, L(4), mrows(DL), cw=90),
     T(0, 'U =', x=620, y=L(5) + 30, size=32, color='black'), Mat(700, L(4), mrows(DU), cw=90),
     T(0, 'u₁ⱼ = a₁ⱼ;   l₂₁ = 4, l₃₁ = 3', x=1060, y=L(4), size=28), T(0, 'u₂₂ = 3 - 4(1) = -1;   u₂₃ = -1 - 4(1) = -5', x=1060, y=L(5), size=28),
     T(0, 'l₃₂ = (5 - 3)/(-1) = -2', x=1060, y=L(6), size=28), T(0, 'u₃₃ = 3 - 3 - (-2)(-5) = -10', x=1060, y=L(7), size=28))
beat(p, f'''Now solve L y equals b: y 1 is 1, then 4 plus y 2 equals 6, so y 2 is 2, and 3 minus 4 plus y 3 equals 4, so y 3 is 5.
Then U x equals y from the bottom: minus 10 z equals 5, so z is minus half. Minus y minus 5 z equals 2, so y is half. And x is 1.''',
     Stamp(1650, 520, 'NUMERICAL'),
     T(10, f'L y = b  ->  y = ({", ".join(map(str, Dy))})', size=32), T(11, f'U x = y  ->  -10z = 5 -> z = -1/2;  -y - 5z = 2 -> y = 1/2;  x = 1', size=30),
     T(12, f'[h:x = {Dx[0]},  y = {Dx[1]},  z = {Dx[2]}]', size=36, color='black'))

p = page("LU Decomposition: Crout's Method", 9)
beat(p, '''Crout's method is the mirror image. This time U has ones on its diagonal, and L carries the other numbers. The first column of L is the first column of A: 1, 4, 3.''',
     T(0, "[k:Crout]: diag(U) = 1   (Doolittle: diag(L) = 1)", size=34, color='red'),
     T(0, 'L =', x=180, y=L(2) + 30, size=32, color='black'), Mat(260, L(1) + 10, mrows(CL), cw=90),
     T(0, 'U =', x=620, y=L(2) + 30, size=32, color='black'), Mat(700, L(1) + 10, mrows(CU), cw=90))
beat(p, '''Working through: u 1 2 and u 1 3 are 1. l 2 2 is 3 minus 4, which is minus 1. l 3 2 is 5 minus 3, which is 2. u 2 3 is minus 1 minus 4, over minus 1, which is 5.
And l 3 3 is 3 minus 3 minus 2 times 5, which is minus 10.''',
     T(0, 'lᵢ₁ = aᵢ₁;   u₁₂ = u₁₃ = 1', x=1060, y=L(1) + 30, size=28), T(0, 'l₂₂ = 3 - 4 = -1;   l₃₂ = 5 - 3 = 2', x=1060, y=L(2) + 30, size=28),
     T(0, 'u₂₃ = (-1 - 4)/(-1) = 5', x=1060, y=L(3) + 30, size=28), T(0, 'l₃₃ = 3 - 3 - 2(5) = -10', x=1060, y=L(4) + 30, size=28))
beat(p, f'''Solving L y equals b gives y equals 1, minus 2, minus half. Then U x equals y gives the same answer: x is 1, y is half, z is minus half. Both methods always agree.''',
     T(8, f'L y = b  ->  y = ({", ".join(map(str, Cy))})', size=32), T(9, f'U x = y  ->  [h:x = {Cx[0]},  y = {Cx[1]},  z = {Cx[2]}]', size=34, color='black'),
     T(11, 'Tip: Doolittle -> 1s on diagonal of L;  Crout -> 1s on diagonal of U (Cholesky: A = LLᵀ for symmetric A)', size=28, color='green'))

# ===================================================================================== CH 10 Jacobi & Seidel
chapter(10, 'Chapter ten. Iterative methods: Gauss Jacobi and Gauss Seidel.')

JA = jacobi(9); GS = seidel(5)
p = page('Gauss-Jacobi Method', 10)
beat(p, '''Iterative methods start with a guess, usually zero, and improve it again and again. They work well for large systems.
But first, the system must be diagonally dominant: in every row, the diagonal number must be bigger than the sum of the other numbers in that row. If not, rearrange the equations.''',
     Stamp(1650, 140, 'MOST ASKED'),
     T(0, '10x + y + z = 12,   2x + 10y + z = 13,   2x + 2y + 10z = 14', size=32, color='black'),
     T(1, '[h:diagonally dominant]: |10| > 1 + 1,  |10| > 2 + 1,  |10| > 2 + 2 ✓', size=32))
beat(p, '''Make each variable the subject: x equals 12 minus y minus z over 10, and so on. In the Jacobi method, every new value uses only the old values from the previous iteration.''',
     T(3, 'x = (12 - y - z)/10     y = (13 - 2x - z)/10     z = (14 - 2x - 2y)/10', size=31),
     T(4, '[k:Jacobi]: all new values use the [h:previous] iteration', size=32, color='red'))
beat(p, '''Start with x, y, z all zero. The first iteration gives 1.2, 1.3 and 1.4. Keep going, and the values swing above and below 1, and settle at 1, 1, 1 after nine iterations.''',
     Stamp(1650, 520, 'NUMERICAL'),
     Tab(180, 500, [110, 210, 210, 210], 44, [['k', 'x', 'y', 'z']] + [[str(k), f4(x), f4(y), f4(z)] for k, x, y, z in JA], size=26, fills={(9, c): 'yellow' for c in range(1, 4)}),
     T(0, 'start: (0, 0, 0)', x=1000, y=560, size=30), T(0, 'answer: [h:x = y = z = 1]', x=1000, y=630, size=34, color='black'), T(0, '9 iterations', x=1000, y=690, size=30, color='red'))

p = page('Gauss-Seidel Method', 10)
beat(p, '''Gauss Seidel makes one smart change: as soon as a new value is found, use it immediately. So y uses the new x, and z uses the new x and the new y.''',
     T(0, '[k:Seidel]: use each new value [h:immediately]', size=34, color='red'),
     T(1, 'x₁ = (12 - 0 - 0)/10 = 1.2', size=32), T(2, 'y₁ = (13 - 2(1.2) - 0)/10 = 1.06', size=32), T(3, 'z₁ = (14 - 2(1.2) - 2(1.06))/10 = 0.948', size=32))
beat(p, '''The table settles at 1, 1, 1 in just four iterations, about twice as fast as Jacobi.''',
     Stamp(1650, 140, 'NUMERICAL'),
     Tab(180, 500, [110, 210, 210, 210], 46, [['k', 'x', 'y', 'z']] + [[str(k), f4(x), f4(y), f4(z)] for k, x, y, z in GS], size=27, fills={(4, c): 'yellow' for c in range(1, 4)}),
     T(0, 'answer in [h:4 iterations]', x=1000, y=560, size=34, color='black'))
beat(p, '''Remember the difference for your exam: Jacobi uses the old values and is slower. Seidel uses the latest values and is usually about twice as fast. Both need diagonal dominance to be sure of converging.''',
     Tab(1000, 640, [300, 380], 50, [['Jacobi', 'Seidel'], ['old values', 'latest values'], ['slower (9 here)', 'faster (4 here)']], size=28, colors={(2, 0): 'red', (2, 1): 'green'}))

# ===================================================================================== CH 11 power method
chapter(11, 'Chapter eleven. The power method, for the largest eigenvalue.')

PW = power(6)
p = page('Power Method', 11)
beat(p, '''The power method finds the largest eigenvalue of a matrix, and its eigenvector. Start with a vector x 0. Multiply by A. Divide the result by its largest element,
which is our current estimate of the eigenvalue. Repeat until the numbers stop changing.''',
     Stamp(1650, 140, 'MOST ASKED'),
     T(0, '[h:yₖ = A xₖ ,   λ ≈ largest element of yₖ ,   xₖ₊₁ = yₖ / λ]', size=34, color='red'),
     T(1, 'A = [ 25  1  2 ;  1  3  0 ;  2  0  -4 ],   x₀ = (1, 0, 0)', size=32, color='black'))
beat(p, '''For this matrix, A times 1, 0, 0 is 25, 1, 2. The largest is 25, so x 1 is 1, 0.04, 0.08. Next, A x 1 gives 25.2, so x 2 is 1, 0.0444, 0.0667. It settles very quickly.''',
     Stamp(1650, 520, 'NUMERICAL'),
     Tab(180, 330, [80, 460, 200, 470], 48, [['k', 'A·xₖ₋₁', 'λ', 'xₖ']] + [[str(k), ', '.join(f'{v:.4f}' for v in y), f4(lam), ', '.join(f'{v:.4f}' for v in x)] for k, y, lam, x in PW],
         size=26, fills={(6, 2): 'yellow'}))
beat(p, f'''After six iterations, the largest eigenvalue is about 25.1822, and the eigenvector is 1, 0.0451, 0.0685. To find the smallest eigenvalue instead, apply the same method to A inverse.''',
     T(11, f'λ (largest) ≈ [h:{PW[-1][2]:.4f}]    eigenvector ≈ ({", ".join(f"{v:.4f}" for v in PW[-1][3])})', size=34, color='black'),
     T(12, 'smallest eigenvalue: apply the power method to A⁻¹ (inverse power method)', size=30, color='green'))

PRC = practice()

p = page('Practice: Linear Systems', 11)
beat(p, 'Practice time for linear systems. First, Gauss elimination for x plus y plus z equals 6, 3 x plus 3 y plus 4 z equals 20, 2 x plus y plus 3 z equals 13. Watch out: you will need a row swap. Second, Gauss Seidel for the system shown. Third, the power method for the matrix 2 0 1, 0 2 0, 1 0 2.',
     Stamp(1650, 140, 'PRACTICE'),
     T(0, 'Q1. Gauss elimination: x + y + z = 6, 3x + 3y + 4z = 20, 2x + y + 3z = 13 (needs a row swap!)', size=31, color='black'),
     T(2, 'Q2. Gauss-Seidel: 27x + 6y - z = 85, 6x + 15y + 2z = 72, x + y + 54z = 110', size=31, color='black'),
     T(4, 'Q3. Power method: A = [2 0 1; 0 2 0; 1 0 2],  x₀ = (1, 0, 0)', size=31, color='black'))
beat(p, 'Answers: 3, 1, 2 for the first. 2.4255, 3.5730 and 1.9260 for the second. And 3 for the largest eigenvalue, with eigenvector 1, 0, 1.',
     T(1, 'Answer: x = 3, y = 1, z = 2', x=240, size=30, color='green'),
     T(3, 'Answer: ' + f'x = {PRC["gs2"][0]:.4f}, y = {PRC["gs2"][1]:.4f}, z = {PRC["gs2"][2]:.4f}', x=240, size=30, color='green'),
     T(5, 'Answer: λ = 3, eigenvector (1, 0, 1)', x=240, size=30, color='green'))
