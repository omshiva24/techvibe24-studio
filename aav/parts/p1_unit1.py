# ===================================================================================== CH 1: BASICS
p = chapter(1, 'Unit one. Chapter one. Algorithms: the basics.')

p = page('What Is an Algorithm?', 1)
beat(p, '''An algorithm is a finite sequence of clear steps that solves a problem. It takes some input, and produces the output we want.
For example: given n numbers, find the largest one.''',
     T(0, 'Algorithm = a [h:finite] sequence of [h:clear] steps that solves a problem', size=36, color='black'),
     *Flow(300, 320, ['Input', 'Algorithm', 'Output'], w=330, h=80, gap=110, size=34),
     T(0, 'n numbers', x=380, y=450, size=30, color='grey'), T(0, 'steps', x=830, y=450, size=30, color='grey'), T(0, 'the largest', x=1240, y=450, size=30, color='grey'))
beat(p, '''Every algorithm must have five properties. Input: zero or more values. Output: at least one result. Definiteness: every step is clear, with only one meaning.
Finiteness: it must stop after a finite number of steps. And effectiveness: every step is simple enough to be done exactly, even with pen and paper.''',
     S(6, '5 properties', color='red', size=38),
     *[T(7 + i, f'{i + 1}. {a}: {b}', x=220, size=32) for i, (a, b) in enumerate([
         ('Input', 'zero or more values'), ('Output', 'at least one result'), ('Definiteness', 'every step is clear, one meaning only'),
         ('Finiteness', 'it stops after a finite number of steps'), ('Effectiveness', 'every step is basic enough to do by hand')])],
     Stamp(1550, L(8), 'EXAM: 5 MARKS', rot=-6))
beat(p, '''What's the difference between an algorithm and a program? An algorithm is written in plain steps or pseudocode, independent of any language, and it must always stop.
A program is written in a real language, and it may run forever, like an operating system.''',
     T(13, 'Algorithm: language-independent, must stop  ·  Program: real language, may run forever (an OS)', size=30, color='black'))

p = page('Writing an Algorithm: Pseudocode', 1)
beat(p, '''We write algorithms in pseudocode: simple, structured steps that look like code but ignore language details.
Here's the algorithm to find the maximum of n numbers stored in an array A.''',
     Card(L(0) - 10, ['Algorithm Max(A, n)', '// find the largest of A[1..n]', '{', '    max := A[1];',
                      '    for i := 2 to n do', '        if A[i] > max then max := A[i];', '    return max;', '}'], w=900, label='PSEUDOCODE'))
beat(p, '''How much work does it do? The comparison inside the loop runs once for each i from two to n, so exactly n minus one comparisons.
We will always analyse algorithms like this: count the basic operations as a function of the input size n.''',
     T(0, 'comparisons:', x=1150, y=L(1), size=34, color='black'), T(0, 'i = 2, 3, ..., n', x=1150, y=L(2), size=34),
     T(0, '[h:= n - 1 comparisons]', x=1150, y=L(3), size=36, color='black'),
     T(10, 'Analysis = count the [h:basic operations] as a function of the input size n', size=34, color='black'))

p = page('Time, Space and the Three Cases', 1)
beat(p, '''We measure time as the number of basic steps, not seconds, because seconds depend on the computer. And we measure space as the extra memory used.''',
     T(0, '[h:Time complexity]: number of basic steps as a function of n (not seconds)', size=34, color='black'),
     T(1, '[h:Space complexity]: extra memory used as a function of n', size=34, color='black'))
beat(p, '''The same algorithm can take different time on different inputs of the same size. Take linear search for a key in n items.
Best case: the key is the first item, one comparison. Worst case: it's the last item, or not there, n comparisons.
Average case: if every position is equally likely, about n plus one over two comparisons.''',
     Tab(180, L(3) - 10, [360, 560, 560], 60, [['Case', 'Linear search', 'Comparisons'],
                                             ['Best', 'key is the first item', '1'],
                                             ['Worst', 'key is last, or absent', 'n'],
                                             ['Average', 'every position equally likely', '(n + 1) / 2']], color='blue', size=30))
beat(p, '''In exams and in practice, we usually give the worst case, because it's a guarantee: the algorithm will never be slower than that.''',
     T(10, 'We usually give the [h:worst case]: it is a guarantee', size=36, color='black'),
     Stamp(1500, L(10) - 30, 'REMEMBER', rot=-6))

p = page('Why Growth Rate Matters', 1)
GR = [['n', 'log₂ n', 'n log₂ n', 'n²', '2ⁿ'], ['10', '3.3', '33', '100', '1,024'], ['100', '6.6', '664', '10,000', '1.3 × 10³⁰'], ['1,000', '10', '9,966', '10,00,000', '1.1 × 10³⁰¹']]
beat(p, '''Why do we care about growth? Look at this table. For n equal to one thousand, log n is only ten, and n log n is about ten thousand.
But n squared is ten lakh, and two to the power n has more than three hundred digits. No computer can ever finish that.''',
     Tab(180, 236, [220, 260, 300, 320, 420], 64, GR, color='blue', size=32, fills={(3, 4): 'pink', (3, 1): 'green'}))
beat(p, '''So for large inputs, the growth rate decides everything. A slow computer with an n log n algorithm beats a fast computer with an n squared algorithm.
That's why we describe algorithms by how they grow, using asymptotic notations. That's the next chapter.''',
     T(8, 'For large n, the [h:growth rate] decides everything', size=38, color='black'),
     T(9, 'slow computer + n log n  beats  fast computer + n²', size=34, color='green'))

# ===================================================================================== CH 2: ASYMPTOTIC NOTATIONS
p = chapter(2)

p = page('Big O: The Upper Bound', 2)
beat(p, '''Big O gives an upper bound. We say f of n is big O of g of n, if there are positive constants c and n zero,
such that f of n is less than or equal to c times g of n, for all n greater than or equal to n zero. In words: f grows no faster than g.''',
     T(0, 'f(n) = O(g(n))  if there exist c > 0 and n₀ such that', size=38, color='black'),
     T(1, '[h:f(n) ≤ c · g(n)  for all  n ≥ n₀]', x=300, size=40, color='black'),
     T(2, 'meaning: f grows [r:no faster] than g (upper bound)', size=34))
beat(p, '''Example: prove that three n plus two is big O of n. We need three n plus two less than or equal to c times n. Try c equal to four:
three n plus two is at most four n, whenever two is at most n. So c is four and n zero is two. Check with the table: from n equal to two onwards, it always holds.''',
     T(4, 'Prove: 3n + 2 = O(n)', size=36, color='red'),
     T(5, '3n + 2 ≤ 4n  ⟺  2 ≤ n   ->   c = 4, n₀ = 2', size=36, color='black'),
     Tab(1000, L(4) - 10, [130, 200, 150, 140], 52, [['n', '3n + 2', '4n', 'ok?'], ['1', '5', '4', 'no'], ['2', '8', '8', 'yes'], ['3', '11', '12', 'yes'], ['10', '32', '40', 'yes']],
         color='blue', size=28, colors={(1, 3): 'red', (2, 3): 'green', (3, 3): 'green', (4, 3): 'green'}))
beat(p, '''Note: three n plus two is also big O of n squared, because n squared grows even faster. That's true, but not useful.
Always give the tightest bound: here, big O of n.''',
     T(12, '3n + 2 = O(n²) is also true, but not tight. Always give the [h:tightest] bound.', size=32, color='black'))

p = page('Omega and Theta', 2)
beat(p, '''Big Omega gives a lower bound. f of n is Omega of g of n if f of n is greater than or equal to c times g of n for all n from n zero.
Example: three n plus two is at least three n for every n, so it's Omega of n, with c equal to three and n zero equal to one.''',
     T(0, 'f(n) = Ω(g(n))  if  [h:f(n) ≥ c · g(n)]  for all n ≥ n₀   (lower bound)', size=34, color='black'),
     T(1, '3n + 2 ≥ 3n for all n ≥ 1   ->   3n + 2 = Ω(n), c = 3, n₀ = 1', x=220, size=32))
beat(p, '''Big Theta is the tight bound: f is squeezed between two multiples of g. c one times g is at most f, and f is at most c two times g.
For three n plus two: three n is at most three n plus two, which is at most four n, for n from two. So it's Theta of n.''',
     T(3, 'f(n) = Θ(g(n))  if  [h:c₁·g(n) ≤ f(n) ≤ c₂·g(n)]  for all n ≥ n₀   (tight bound)', size=34, color='black'),
     T(4, '3n ≤ 3n + 2 ≤ 4n for n ≥ 2   ->   3n + 2 = Θ(n), c₁ = 3, c₂ = 4, n₀ = 2', x=220, size=32))
beat(p, '''A harder exam example: show that ten n squared plus four n plus two is Theta of n squared. The lower side is easy: it's at least ten n squared.
For the upper side, four n plus two is at most n squared when n is at least five, because twenty-two is at most twenty-five. So it's at most eleven n squared.
c one is ten, c two is eleven, and n zero is five.''',
     T(7, 'Exam: show 10n² + 4n + 2 = Θ(n²)', size=36, color='red'),
     T(8, 'lower: 10n² + 4n + 2 ≥ 10n²  for all n ≥ 1', x=220, size=32),
     T(9, 'upper: 4n + 2 ≤ n² when n ≥ 5  (22 ≤ 25)  ->  10n² + 4n + 2 ≤ 11n²', x=220, size=32),
     T(10, '[h:c₁ = 10, c₂ = 11, n₀ = 5]', x=220, size=36, color='black'),
     Stamp(1500, L(9), 'MOST ASKED', rot=-6))

p = page('Little o and Little Omega', 2)
beat(p, '''Little o is a strict upper bound. f of n is little o of g of n if, for every positive c, no matter how small, f of n is less than c times g of n for large n.
An easy test: the limit of f over g, as n goes to infinity, is zero. For example, two n is little o of n squared, but two n squared is not little o of n squared.''',
     T(0, 'f(n) = o(g(n)):  f(n) < c·g(n) for [h:every] c > 0 (large n)   ⟺   lim f/g = 0', size=33, color='black'),
     T(1, '2n = o(n²)  (2n/n² -> 0)        2n² ≠ o(n²)  (2n²/n² -> 2)', x=220, size=32))
beat(p, '''Little omega is the strict lower bound: the limit of f over g is infinity. For example, n squared is little omega of n.''',
     T(3, 'f(n) = ω(g(n))   ⟺   lim f/g = ∞        e.g.  n² = ω(n)', size=33, color='black'))
beat(p, '''Here's an easy way to remember all five: they work like comparing numbers. Big O is less than or equal. Omega is greater than or equal.
Theta is equal. Little o is strictly less. And little omega is strictly greater.''',
     Tab(300, L(5) - 10, [260, 380, 520], 62, [['Notation', 'like comparing', 'meaning'], ['O', '≤', 'upper bound'], ['Ω', '≥', 'lower bound'],
                                               ['Θ', '=', 'tight bound'], ['o', '<', 'strict upper'], ['ω', '>', 'strict lower']], color='blue', size=32))

p = page('Properties and the Growth Order', 2)
beat(p, '''Some properties you can use in proofs. Transitivity: if f is O of g and g is O of h, then f is O of h. Reflexivity: f is always Theta of itself.
Symmetry: f is Theta of g exactly when g is Theta of f. And transpose symmetry: f is O of g exactly when g is Omega of f.''',
     *Bul(0, 'Transitive: f = O(g), g = O(h)  ->  f = O(h)  (same for Ω, Θ)', size=32),
     *Bul(1, 'Reflexive: f = Θ(f)', size=32), *Bul(2, 'Symmetric: f = Θ(g)  ⟺  g = Θ(f)', size=32),
     *Bul(3, 'Transpose symmetry: f = O(g)  ⟺  g = Ω(f)', size=32))
beat(p, '''Two quick rules. Drop the constants and the lower order terms: five n squared plus a hundred n is just Theta of n squared.
And the base of a logarithm doesn't matter, because log base two and log base ten differ only by a constant.''',
     *Bul(5, 'drop constants + lower terms: 5n² + 100n = Θ(n²)', size=32, color='green'),
     *Bul(6, 'log base does not matter: log₂ n = 3.32 · log₁₀ n', size=32, color='green'))
beat(p, '''And learn this growth order by heart: constant, log n, square root of n, n, n log n, n squared, n cubed, two to the n, n factorial, and n to the n.''',
     T(9, 'Growth order (learn by heart):', size=36, color='red'),
     T(10, '1 < log n < √n < n < n log n < n² < n³ < 2ⁿ < n! < nⁿ', x=220, size=42, color='black'),
     Stamp(1500, L(12), 'LEARN THIS', rot=-6))

# ===================================================================================== CH 3: CALCULATING COMPLEXITY
p = chapter(3)

p = page('Counting Steps in Loops', 3)
beat(p, '''Now let's calculate complexity. For loops, count how many times the innermost statement runs. A single loop from one to n runs n times: big O of n.
Two nested loops, each from one to n, run n times n: big O of n squared.''',
     Code(L(0) - 10, ['for i := 1 to n do  x := x + 1;                    // n times      -> O(n)',
                      'for i := 1 to n do  for j := 1 to n do  x := x + 1;  // n*n times  -> O(n^2)'], label='LOOPS', size=26))
beat(p, '''When the inner loop depends on i, add it up. If j goes from one to i, the inner statement runs one plus two plus up to n times, which is n into n plus one by two: still big O of n squared.''',
     Code(L(4), ['for i := 1 to n do  for j := 1 to i do  x := x + 1;'], size=26),
     T(6, 'runs 1 + 2 + ... + n = n(n + 1)/2 times   ->   [h:O(n²)]', size=34, color='black'))
beat(p, '''When the loop variable doubles, the loop is logarithmic. If i starts at one and doubles until it reaches n, it runs about log base two of n times.
And a doubling loop inside a normal loop gives n log n.''',
     Code(L(8), ['i := 1; while i < n do i := i * 2;                     // log2(n) times -> O(log n)',
                 'for k := 1 to n do { j := 1; while j < n do j := j*2; }  // n log n',], size=26),
     T(12, 'i = 1, 2, 4, 8, ..., 2ᵏ < n   ->   k ≈ log₂ n steps', size=34, color='green'))

p = page('Recurrences: Back Substitution', 3)
beat(p, '''Recursive algorithms give recurrences. Take T of n equals two T of n by two, plus n, which is merge sort. Let's solve it by back substitution: replace T of n by two again and again.''',
     T(0, 'T(n) = 2T(n/2) + n,   T(1) = 1', size=38, color='red'))
beat(p, '''T of n equals two T of n by two plus n. Substitute once: four T of n by four, plus two n. Again: eight T of n by eight, plus three n.
After k steps: two to the k, times T of n by two to the k, plus k n.''',
     T(1, '= 2[2T(n/4) + n/2] + n = 4T(n/4) + 2n', x=260, size=34),
     T(2, '= 8T(n/8) + 3n', x=260, size=34),
     T(3, '= 2ᵏ T(n/2ᵏ) + k·n   (after k steps)', x=260, size=34, color='black'))
beat(p, '''Stop when n by two to the k is one, which means k is log n. Then T of n equals n times T of one plus n log n. So T of n is Theta of n log n.''',
     T(4, 'stop when n/2ᵏ = 1  ->  k = log₂ n', x=260, size=34),
     T(5, 'T(n) = n·T(1) + n log₂ n = [h:Θ(n log n)]', x=260, size=38, color='black'))
beat(p, '''Two more you must know. T of n equals T of n minus one, plus n, which is the worst case of quick sort, adds up to n into n plus one by two: Theta of n squared.
And T of n equals T of n by two plus one, which is binary search, gives Theta of log n.''',
     T(8, 'T(n) = T(n - 1) + n  ->  n + (n-1) + ... + 1 = n(n+1)/2 = [h:Θ(n²)]   (quick sort worst)', size=31, color='black'),
     T(9, 'T(n) = T(n/2) + 1  ->  1 + 1 + ... (log n times) = [h:Θ(log n)]   (binary search)', size=31, color='black'))

p = page('Recursion Tree Method', 3)
beat(p, '''The recursion tree method draws the work as a tree. For two T of n by two plus n: the root does n work. It has two children of size n by two, each doing n by two, so that level also does n.''',
     Box(860, 230, 200, 60, 'n', 'blue', size=32),
     Box(620, 340, 200, 60, 'n/2', 'blue', size=30), Box(1100, 340, 200, 60, 'n/2', 'blue', size=30),
     Arr(930, 292, 740, 338, 'black'), Arr(990, 292, 1180, 338, 'black'),
     T(0, 'level work = n', x=1450, y=270, size=32, color='green'), T(0, '2 × n/2 = n', x=1450, y=380, size=32, color='green'))
beat(p, '''The next level has four nodes of n by four: again n in total. Every level does n work, and there are log n levels before the size becomes one.
So the total is n times log n.''',
     *[Box(470 + i * 240, 450, 170, 56, 'n/4', 'blue', size=28) for i in range(4)],
     Arr(690, 402, 560, 448, 'black'), Arr(750, 402, 790, 448, 'black'), Arr(1170, 402, 1030, 448, 'black'), Arr(1230, 402, 1270, 448, 'black'),
     T(0, '4 × n/4 = n', x=1450, y=490, size=32, color='green'),
     T(0, '...    log₂ n levels    ...', x=760, y=590, size=32, color='grey'),
     T(9, 'Total = n per level × log n levels = [h:Θ(n log n)]', size=38, color='black'))
beat(p, '''Use the recursion tree when the work per level is easy to see. When the levels grow or shrink, add them like a series.''',
     T(11, 'Tip: if level costs change, add them as a series (e.g. n + n/2 + n/4 + ... = 2n)', size=32, color='blue'))

p = page('Master Theorem', 3)
beat(p, '''The fastest way is the master theorem. It solves recurrences of the form T of n equals a T of n by b, plus f of n, where a is at least one and b is greater than one.
Compare f of n with n to the power log base b of a.''',
     T(0, 'T(n) = a·T(n/b) + f(n),   a ≥ 1, b > 1      compare f(n) with  [h:n^(log_b a)]', size=34, color='black'))
beat(p, '''Case one: if f of n is polynomially smaller, the leaves win, and T of n is Theta of n to the log b a. Case two: if they are equal, every level costs the same, and we multiply by log n.
Case three: if f of n is polynomially larger, and a regularity condition holds, the root wins, and T of n is Theta of f of n.''',
     T(1, 'Case 1: f(n) = O(n^(log_b a - ε))   ->   T(n) = Θ(n^(log_b a))', x=220, size=32, color='blue'),
     T(2, 'Case 2: f(n) = Θ(n^(log_b a))         ->   T(n) = Θ(n^(log_b a) · log n)', x=220, size=32, color='blue'),
     T(3, 'Case 3: f(n) = Ω(n^(log_b a + ε)), and a·f(n/b) ≤ c·f(n), c < 1  ->  T(n) = Θ(f(n))', x=220, size=32, color='blue'))
beat(p, '''Let's practise. Nine T of n by three plus n: n to the log three of nine is n squared, which is bigger than n, so case one: Theta of n squared.
Two T of n by two plus n: equal, case two: n log n. Three T of n by four plus n log n: n to the zero point seven nine is smaller, case three: n log n.
Seven T of n by two plus n squared is Strassen: n to the two point eight one. And four T of n by two plus n squared is case two: n squared log n.''',
     Tab(180, L(5) - 10, [520, 330, 220, 470], 56, [['Recurrence', 'n^(log_b a)', 'Case', 'Answer'],
                                                    ['9T(n/3) + n', 'n²', '1', 'Θ(n²)'], ['2T(n/2) + n', 'n', '2', 'Θ(n log n)'],
                                                    ['3T(n/4) + n log n', 'n^0.79', '3', 'Θ(n log n)'], ['T(2n/3) + 1', 'n⁰ = 1', '2', 'Θ(log n)'],
                                                    ['7T(n/2) + n²', 'n^2.81', '1', 'Θ(n^2.81)'], ['4T(n/2) + n²', 'n²', '2', 'Θ(n² log n)']],
         color='blue', size=29, colors={(r, 3): 'green' for r in range(1, 7)}))
beat(p, '''One warning. The master theorem doesn't work for everything. For two T of n by two plus n log n, f of n is bigger than n, but not by a polynomial factor, so none of the three cases apply.
Use the recursion tree there instead.''',
     T(13, 'Does not apply: 2T(n/2) + n log n (gap not polynomial) -> use the recursion tree', size=31, color='red'))

# ===================================================================================== CH 4: DIVIDE & CONQUER
p = chapter(4)

p = page('The Divide & Conquer Recipe', 4)
beat(p, '''Divide and conquer solves a big problem in three steps. Divide: split it into smaller subproblems of the same kind.
Conquer: solve each subproblem recursively; tiny ones are solved directly. Combine: join the answers into the answer for the big problem.''',
     *Flow(200, 260, ['1. Divide', '2. Conquer', '3. Combine'], w=420, h=90, gap=120, size=38, fill='sky'),
     T(0, 'split into smaller subproblems', x=200, y=410, size=28, color='grey'), T(0, 'solve them recursively', x=740, y=410, size=28, color='grey'),
     T(0, 'join the answers', x=1280, y=410, size=28, color='grey'))
beat(p, '''Its running time is usually T of n equals a T of n by b, plus the time to divide and combine. Then the master theorem gives the answer.''',
     T(7, 'T(n) = a·T(n/b) + [divide + combine time]   ->   use the master theorem', size=34, color='black'))
beat(p, '''In this unit, we'll see four divide and conquer algorithms: binary search, merge sort, quick sort, and Strassen's matrix multiplication.''',
     T(9, 'Examples: binary search · merge sort · quick sort · Strassen', size=36, color='green'))

p = page('Binary Search: Worked Example', 4)
beat(p, f'''Binary search finds a key in a sorted array. Look at the middle element. If it's the key, done. If the key is smaller, search the left half; if larger, search the right half.
Here's a sorted array of ten numbers. Let's search for fifty-six.''',
     Cells(220, 250, BS_A, cw=110, h=60, size=30), *[T(0, str(i + 1), x=262 + 110 * i, y=345, size=26, color='grey') for i in range(10)],
     T(0, 'index', x=1350, y=345, size=26, color='grey'))
_, st56 = binary_search(BS_A, 56); _, st20 = binary_search(BS_A, 20)
beat(p, f'''Low is one, high is ten, so mid is five, and A of five is twenty-three. Fifty-six is bigger, so low becomes six.
Now mid is six plus ten by two, which is eight, and A of eight is fifty-six. Found at position eight, in just two comparisons.''',
     Tab(220, L(3), [200, 200, 200, 240, 460], 54, [['low', 'high', 'mid', 'A[mid]', 'decision']] +
         [[lo + 1, hi + 1, m + 1, v, '56 > 23: go right' if v < 56 else 'found!'] for lo, hi, m, v in st56], color='blue', size=30,
         colors={(2, 4): 'green'}))
beat(p, f'''Now search for twenty, which is not there. Mid five gives twenty-three, so go left: high is four. Mid two gives eight, go right. Mid three gives twelve, go right.
Mid four gives seventeen, go right, and now low is greater than high, so the search fails after four comparisons.''',
     Tab(220, L(7), [200, 200, 200, 240, 460], 54, [['low', 'high', 'mid', 'A[mid]', 'decision']] +
         [[lo + 1, hi + 1, m + 1, v, 'go left' if 20 < v else 'go right'] for lo, hi, m, v in st20], color='blue', size=30),
     T(13, 'then low = 5 > high = 4  ->  [r:not found] (4 comparisons)', x=220, size=32, color='black'))

p = page('Binary Search: Algorithm & Complexity', 4)
beat(p, '''Here's the algorithm. Keep low and high. While low is at most high, find mid, compare, and move low or high.''',
     Card(L(0) - 10, ['Algorithm BinSearch(A, n, x)', '{ low := 1; high := n;', '  while (low <= high) do', '  { mid := (low + high) div 2;',
                      '    if (x < A[mid]) then high := mid - 1;', '    else if (x > A[mid]) then low := mid + 1;', '    else return mid;  }', '  return 0;  // not found', '}'],
          w=980, label='PSEUDOCODE'))
beat(p, '''Each comparison halves the search space, so T of n equals T of n by two plus one, which is Theta of log n. The best case is one comparison, when the key is in the middle.''',
     T(0, 'T(n) = T(n/2) + 1', x=1250, y=L(1), size=34, color='black'), T(0, '= [h:Θ(log n)]', x=1250, y=L(2), size=34, color='black'),
     T(0, 'best: O(1)', x=1250, y=L(4), size=32, color='green'), T(0, 'worst: O(log n)', x=1250, y=L(5), size=32, color='red'),
     T(0, 'average: O(log n)', x=1250, y=L(6), size=32))
beat(p, '''At most floor of log two n, plus one comparisons: for ten elements, that's four, exactly what we saw. Remember: binary search only works on a sorted array.''',
     T(10, 'max comparisons = floor(log₂ n) + 1 = floor(log₂ 10) + 1 = 3 + 1 = 4', size=34, color='black'),
     T(11, 'Condition: the array must be [h:sorted]', size=34, color='red'))

# ===================================================================================== CH 5: MERGE SORT
p = chapter(5)

p = page('Merge Sort: Split, Then Merge', 5)
beat(p, '''Merge sort divides the array into two halves, sorts each half recursively, and then merges the two sorted halves into one sorted array.''',
     *Flow(220, 250, ['Divide into halves', 'Sort each half', 'Merge them'], w=420, h=80, gap=100, size=32, fill='sky'))
beat(p, '''Merging is the key step. Keep a pointer at the start of each sorted half. Compare the two front elements, copy the smaller one to the output, and move that pointer.
When one half is empty, copy the rest of the other half.''',
     Card(L(4), ['Algorithm MergeSort(low, high)', '{ if (low < high) then', '  { mid := (low + high) div 2;',
                 '    MergeSort(low, mid); MergeSort(mid + 1, high);', '    Merge(low, mid, high);   // compare fronts, copy the smaller', '  } }'],
          w=1150, label='PSEUDOCODE'))
beat(p, '''Merging two halves with n elements in total takes at most n minus one comparisons. That's why merge sort is so efficient.''',
     T(12, 'Merging n elements: at most [h:n - 1 comparisons]', size=36, color='black'))

p = page('Merge Sort: Full Trace', 5)
sp, srt, mcmp = merge_sort_levels(MS_A)
def groups_row(gs, y, cw=62, size=28, col='black', fill=None):
    out = []; x = 210
    for g in gs:
        out.append(Cells(x, y, g, cw=cw, h=52, size=size, color=col, fills={i: fill for i in range(len(g))} if fill else None)); x += cw * len(g) + 46
    return out
merged = [[[27, 38], [3, 43], [9, 82], [10]], [[3, 27, 38, 43], [9, 10, 82]], [srt]]
beat(p, f'''Let's sort thirty-eight, twenty-seven, forty-three, three, nine, eighty-two, ten. First we split: into four and three elements, then into pairs, then into single elements.
A single element is already sorted.''',
     T(0, 'Split', x=1500, y=280, size=34, color='red'),
     *[x for k, lv in enumerate(sp) for x in groups_row(lv, 240 + 66 * k)])
beat(p, f'''Now merge back up. Twenty-seven and thirty-eight. Three and forty-three. Nine and eighty-two. Ten stays.
Then merge pairs: three, twenty-seven, thirty-eight, forty-three, and nine, ten, eighty-two. Finally, one sorted array: three, nine, ten, twenty-seven, thirty-eight, forty-three, eighty-two.''',
     T(0, 'Merge', x=1500, y=600, size=34, color='green'),
     *[x for k, lv in enumerate(merged) for x in groups_row(lv, 560 + 66 * k, col='green', fill='green' if k == 2 else None)])
beat(p, f'''In total, the merges used {mcmp} comparisons for seven elements.''',
     T(14, f'Total comparisons in all merges = {mcmp}', size=32, color='black'))

p = page('Merge Sort: Complexity', 5)
beat(p, '''The recurrence is T of n equals two T of n by two plus n: two halves, plus a linear merge. As we solved earlier, that's Theta of n log n.
And it's n log n in the best, average and worst case, because it always splits in the middle, whatever the data.''',
     T(0, 'T(n) = 2T(n/2) + n  ->  [h:Θ(n log n)]  in best, average and worst case', size=36, color='black'))
beat(p, '''Merge sort needs an extra array of size n for merging, so its space is big O of n. It is stable: equal elements keep their order.
It's great for sorting linked lists and huge files on disk, which is called external sorting.''',
     *Bul(2, 'extra space: O(n) for the merge array', size=34), *Bul(3, '[g:stable]: equal elements keep their order', size=34),
     *Bul(4, 'best for linked lists and external (disk) sorting', size=34),
     Stamp(1500, L(3), 'n log n ALWAYS', rot=-6))

# ===================================================================================== CH 6: QUICK SORT
p = chapter(6)

p = page('Quick Sort: The Partition Idea', 6)
beat(p, '''Quick sort picks a pivot, and partitions the array: everything smaller than or equal to the pivot goes to its left, and everything larger goes to its right.
Now the pivot is in its final position, and we quick sort the left part and the right part recursively. No merge step is needed.''',
     *Flow(220, 250, ['Pick a pivot', 'Partition around it', 'Sort both sides'], w=420, h=80, gap=100, size=32, fill='sky'))
beat(p, '''Here's the partition method used in most Indian textbooks. The pivot is the first element. Pointer i moves right while the element is at most the pivot.
Pointer j moves left while the element is greater than the pivot. If i is still left of j, swap them and continue. When they cross, swap the pivot with A of j.''',
     Card(L(4), ['Algorithm Partition(A, low, high)   // pivot = A[low]', '{ v := A[low]; i := low; j := high + 1;', '  repeat',
                 '  { repeat i := i + 1; until (A[i] > v);', '    repeat j := j - 1; until (A[j] <= v);', '    if (i < j) then swap A[i] and A[j];',
                 '  } until (i >= j);', '  swap A[low] and A[j]; return j;  }'], w=1250, label='PSEUDOCODE'))

p = page('Quick Sort: Partition Trace', 6)
fin, piv, qst = quick_partition_trace(QS_A)
rows = [['start'] + QS_A] + [[(f'swap {a + 1},{b + 1}' if k == 'swap' else f'pivot -> {b + 1}')] + arr for k, a, b, arr in qst]
beat(p, '''Let's partition sixty-five, seventy, seventy-five, eighty, eighty-five, sixty, fifty-five, fifty, forty-five. The pivot is sixty-five.
i stops at seventy, which is bigger than sixty-five, at position two. j stops at forty-five, which is not bigger, at position nine. i is left of j, so swap them.''',
     Tab(180, 236, [250] + [120] * 9, 58, [['step'] + [str(i) for i in range(1, 10)]] + rows[:2], color='blue', size=29,
         fills={(1, 2): 'pink', (1, 9): 'pink', (2, 2): 'green', (2, 9): 'green'}))
beat(p, '''Continue the same way. Seventy-five and fifty swap. Eighty and fifty-five swap. Eighty-five and sixty swap.
Now i moves right and stops at eighty-five, in position six. j moves left and stops at sixty, in position five. j is now left of i: they have crossed.
So we stop, and swap the pivot sixty-five with A of j, which is sixty, in position five.''',
     Tab(180, 236, [250] + [120] * 9, 58, [['step'] + [str(i) for i in range(1, 10)]] + rows, color='blue', size=29,
         fills={(6, 1): 'yellow', (6, 5): 'green'}))
beat(p, f'''The result: sixty, forty-five, fifty, fifty-five, then sixty-five in position five, its final place. Everything on its left is smaller, everything on its right is bigger.
Now quick sort the four elements on the left and the four on the right in the same way.''',
     T(10, f'pivot 65 is now at position {piv + 1}, its [h:final place]', size=36, color='black'),
     T(11, 'left: 60 45 50 55 (all < 65)     right: 85 80 75 70 (all > 65)', size=32, color='green'))

p = page('Quick Sort: Complexity', 6)
beat(p, '''In the best case, the pivot splits the array into two equal halves every time: T of n equals two T of n by two plus n, which is n log n.
The average case is also n log n.''',
     T(0, 'Best / average: pivot splits evenly  ->  T(n) = 2T(n/2) + n = [h:Θ(n log n)]', size=34, color='black'))
beat(p, '''The worst case happens when the pivot is always the smallest or the largest element, for example when the array is already sorted and we pick the first element.
Then one side is empty: T of n equals T of n minus one plus n, which is n squared.''',
     T(2, 'Worst: array already sorted, pivot = first  ->  T(n) = T(n - 1) + n = [r:Θ(n²)]', size=34, color='black'))
beat(p, '''The fix is a random pivot. Randomized quick sort picks the pivot at random, so its expected time is n log n for every input. We'll meet it again in the randomized algorithms chapter.''',
     T(4, 'Fix: [h:random pivot]  ->  expected O(n log n) on every input', size=34, color='green'))
beat(p, '''Merge sort versus quick sort: merge sort is n log n always, and stable, but needs extra memory. Quick sort works in place, and is usually faster in practice, but its worst case is n squared, and it's not stable.''',
     Tab(180, L(6), [420, 560, 560], 60, [['', 'Merge sort', 'Quick sort'], ['Best / average', 'n log n', 'n log n'], ['Worst', 'n log n', 'n²'],
                                         ['Extra space', 'O(n)', 'O(log n) stack, in place'], ['Stable?', 'yes', 'no']], color='blue', size=30,
         colors={(2, 2): 'red', (4, 1): 'green'}))

# ===================================================================================== CH 7: STRASSEN
p = chapter(7)

p = page('Normal Matrix Multiplication', 7)
beat(p, '''Multiplying two n by n matrices the normal way needs n cubed multiplications. With divide and conquer, split each matrix into four n by two blocks.
Then each block of C needs two block products, for example C one one equals A one one B one one plus A one two B two one. That's eight block multiplications.''',
     T(0, 'C = A × B   (n × n)  ->  normal method: n³ multiplications', size=36, color='black'),
     T(2, 'C₁₁ = A₁₁B₁₁ + A₁₂B₂₁        C₁₂ = A₁₁B₁₂ + A₁₂B₂₂', x=220, size=34),
     T(3, 'C₂₁ = A₂₁B₁₁ + A₂₂B₂₁        C₂₂ = A₂₁B₁₂ + A₂₂B₂₂', x=220, size=34))
beat(p, '''So T of n equals eight T of n by two plus n squared. By the master theorem, n to the log two of eight is n cubed, so it's still n cubed. Divide and conquer alone doesn't help.''',
     T(5, '8 multiplications:  T(n) = 8T(n/2) + n²  ->  n^(log₂ 8) = [r:n³]   (no gain)', size=34, color='black'))
beat(p, '''In nineteen sixty-nine, Volker Strassen found a way to do it with only seven multiplications, using more additions. Additions are cheap, so this saves a lot for big matrices.''',
     T(7, 'Strassen (1969): only [h:7 multiplications] (+ more additions)', size=38, color='green'))

p = page("Strassen's Seven Products", 7)
beat(p, '''Here are Strassen's seven products. Let A be the two by two matrix a, b, c, d, and B be e, f, g, h. Learn these seven formulas: M one is a plus d, times e plus h.
M two is c plus d, times e. M three is a times f minus h. M four is d times g minus e.''',
     T(0, 'A = [a b; c d]     B = [e f; g h]', size=36, color='black'),
     *[T(1 + i, s, x=220, size=34, color='blue') for i, s in enumerate(['M1 = (a + d)(e + h)', 'M2 = (c + d) e', 'M3 = a (f - h)', 'M4 = d (g - e)'])])
beat(p, '''M five is a plus b, times h. M six is c minus a, times e plus f. And M seven is b minus d, times g plus h.''',
     *[T(5 + i, s, x=220, size=34, color='blue') for i, s in enumerate(['M5 = (a + b) h', 'M6 = (c - a)(e + f)', 'M7 = (b - d)(g + h)'])])
beat(p, '''Then combine. C one one is M one plus M four minus M five plus M seven. C one two is M three plus M five. C two one is M two plus M four.
And C two two is M one minus M two plus M three plus M six.''',
     Box(1060, 270, 700, 260, None, 'green', fill='green'),
     *[T(0, s, x=1090, y=330 + 56 * i, size=34, color='black') for i, s in enumerate(['C11 = M1 + M4 - M5 + M7', 'C12 = M3 + M5', 'C21 = M2 + M4', 'C22 = M1 - M2 + M3 + M6'])],
     Stamp(1500, L(10), 'MEMORISE', rot=-6))

p = page("Strassen: Worked Example", 7)
P7, C7 = strassen2(ST_A, ST_B)
beat(p, f'''Let's multiply A equals one, three, seven, five, by B equals six, eight, four, two. So a is one, b is three, c is seven, d is five, e is six, f is eight, g is four, h is two.''',
     T(0, 'A = [1 3; 7 5]   B = [6 8; 4 2]    a=1, b=3, c=7, d=5, e=6, f=8, g=4, h=2', size=34, color='black'))
beat(p, f'''M one is six times eight, forty-eight. M two is twelve times six, seventy-two. M three is one times six, six. M four is five times minus two, minus ten.
M five is four times two, eight. M six is six times fourteen, eighty-four. M seven is minus two times six, minus twelve.''',
     *[T(1 + i, s, x=220, size=33) for i, s in enumerate([
         f'M1 = (1+5)(6+2) = 6 × 8 = {P7["M1"]}', f'M2 = (7+5)·6 = 12 × 6 = {P7["M2"]}', f'M3 = 1·(8-2) = {P7["M3"]}',
         f'M4 = 5·(4-6) = {P7["M4"]}', f'M5 = (1+3)·2 = {P7["M5"]}', f'M6 = (7-1)(6+8) = 6 × 14 = {P7["M6"]}', f'M7 = (3-5)(4+2) = {P7["M7"]}'])])
beat(p, f'''Now combine. C one one: forty-eight minus ten minus eight minus twelve, eighteen. C one two: six plus eight, fourteen. C two one: seventy-two minus ten, sixty-two.
C two two: forty-eight minus seventy-two plus six plus eighty-four, sixty-six. Check with the normal method: one times six plus three times four is eighteen. Correct.''',
     *[T(1 + i, s, x=1020, size=33, color='green') for i, s in enumerate([
         f'C11 = 48 + (-10) - 8 + (-12) = {C7[0][0]}', f'C12 = 6 + 8 = {C7[0][1]}', f'C21 = 72 + (-10) = {C7[1][0]}', f'C22 = 48 - 72 + 6 + 84 = {C7[1][1]}'])],
     T(6, f'C = [{C7[0][0]} {C7[0][1]}; {C7[1][0]} {C7[1][1]}]', x=1020, size=40, font='bold', color='black'),
     T(7, 'check: 1·6 + 3·4 = 18 (correct)', x=1020, size=32, color='green'))
beat(p, '''The complexity: T of n equals seven T of n by two plus big O of n squared for the additions. n to the log two of seven is about n to the two point eight one, which beats n cubed.''',
     T(11, 'T(n) = 7T(n/2) + O(n²)  ->  [h:Θ(n^log₂7) ≈ Θ(n^2.81)]  <  n³', size=38, color='black'))
