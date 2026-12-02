# ===================================================================================== CH 20: ASSIGNMENT + QAP
p = chapter(20, 'Unit four. Chapter twenty. Assignment problems, and the quadratic assignment problem.')

p = page('Assignment Problem: Formulation', 20)
beat(p, '''The assignment problem. We have n workers and n jobs. Worker i doing job j costs c i j. Each worker must get exactly one job, and each job must get exactly one worker.
Find the assignment with the minimum total cost.''',
     T(0, 'n workers, n jobs, cost cᵢⱼ. Each worker gets [h:one job], each job gets [h:one worker]. Minimise total cost.', size=32, color='black'))
beat(p, '''Here's the formulation as an equation. The variable x i j is one if worker i does job j, and zero otherwise.
Minimise the sum of c i j times x i j over all i and j. Subject to: each row of x adds up to one, so every worker does one job. Each column adds up to one, so every job is done once. And every x i j is zero or one.''',
     T(2, 'xᵢⱼ = 1 if worker i does job j, else 0', size=34, color='red'),
     T(3, 'Minimise   Z = Σᵢ Σⱼ cᵢⱼ xᵢⱼ', x=260, size=40, color='black'),
     T(4, 'subject to   Σⱼ xᵢⱼ = 1  for every worker i     (one job each)', x=260, size=34),
     T(5, 'Σᵢ xᵢⱼ = 1  for every job j        (one worker each)', x=478, size=34),
     T(6, 'xᵢⱼ ∈ {0, 1}', x=478, size=34),
     Stamp(1550, L(4), 'FORMULATION', rot=-6))
beat(p, '''Trying every assignment means n factorial possibilities: twenty-four for four workers, but over three million for ten. The Hungarian method solves it in big O of n cubed time.
It can also be solved by branch and bound, using row minimums as the lower bound. We'll use the Hungarian method, because it's the one asked most in exams.''',
     T(8, 'brute force: n! assignments (4! = 24, 10! = 36,28,800)', size=33, color='red'),
     T(9, '[h:Hungarian method]: O(n³)   ·   also solvable by branch and bound', size=34, color='black'))

p = page('The Hungarian Method: Steps', 20)
beat(p, '''The Hungarian method works on one simple fact: if we subtract the same number from a whole row or a whole column, the best assignment doesn't change. Only the total shifts by that number.
So we create zeros, and then try to assign workers to zero cost cells.''',
     T(0, 'Key fact: subtracting a number from a [h:whole row or column] does not change the best assignment', size=32, color='black'))
beat(p, '''Step one: subtract each row's minimum from that row. Step two: subtract each column's minimum from that column. Step three: cover all the zeros with the minimum number of horizontal and vertical lines.
Step four: if the number of lines equals n, an optimal assignment exists among the zeros. Go to step six.''',
     *[T(2 + i, s, x=200, size=33, color='blue') for i, s in enumerate([
         '1. Row reduction: subtract each row\'s minimum', '2. Column reduction: subtract each column\'s minimum',
         '3. Cover all zeros with the [h:minimum number of lines]', '4. If lines = n -> optimal; go to step 6'])])
beat(p, '''Step five: if there are fewer lines than n, find the smallest uncovered number, k. Subtract k from every uncovered cell, and add k to every cell where two lines cross. Then go back to step three.
Step six: make the assignment. Pick a row or column with exactly one zero, assign it, cross out that zero's row and column, and repeat.''',
     T(6, '5. If lines < n: k = smallest [h:uncovered] value; subtract k from uncovered cells,', x=200, size=33, color='blue'),
     T(7, 'add k at line [h:intersections]; go back to step 3', x=245, size=33, color='blue'),
     T(8, '6. Assign: take a row (or column) with a [h:single zero], cross its row + column, repeat', x=200, size=33, color='blue'),
     Stamp(1500, L(11), '10 MARKS', rot=-6))

p = page('Hungarian Method: Example 1', 20)
rm, R1, cm, R2 = hungarian_steps(AS_C)
assign1, cost1 = assignment_brute(AS_C)
H = ['', 'J1', 'J2', 'J3', 'J4']
def hmat(x, y, M, extra=None, fills=None, color='blue', cw=88):
    rows = [H + ([extra[0]] if extra else [])] + [[f'W{i + 1}'] + [str(v) for v in M[i]] + ([str(extra[1][i])] if extra else []) for i in range(4)]
    return Tab(x, y, [90] + [cw] * 4 + ([110] if extra else []), 52, rows, color=color, size=30, fills=fills)
beat(p, '''Example: four workers and four jobs, with this cost matrix. Row one's minimum is two, row two's is three, row three's is one, and row four's is four. Subtract them.''',
     hmat(180, 250, AS_C, ('min', rm), fills={(r + 1, 5): 'yellow' for r in range(4)}),
     T(0, 'cost matrix', x=180, y=236, size=26, color='grey'))
beat(p, '''After the row reduction, look at the columns. Column one's minimum is three. The other columns already have a zero. Subtract three from column one.''',
     hmat(820, 250, R1, fills={(0, 1): 'yellow'}),
     T(0, 'after row reduction (column mins: 3, 0, 0, 0)', x=820, y=236, size=26, color='grey'))
z = {(i + 1, assign1[i] + 1): 'green' for i in range(4)}
beat(p, '''Here's the reduced matrix. We need four lines to cover all its zeros, which equals n, so an optimal assignment is ready.
Row three has a single zero, in J3: assign W3 to J3. Row one has a single zero, in J2: W1 to J2. Row two's zeros are in J1 and J3, and J3 is taken, so W2 to J1. Row four: W4 to J4.''',
     hmat(180, 590, R2, fills=z, color='green'),
     T(0, 'reduced matrix: needs 4 lines = n -> optimal', x=180, y=576, size=26, color='grey'),
     T(0, 'W3 -> J3 (single zero)', x=820, y=L(7), size=32), T(0, 'W1 -> J2 (single zero)', x=820, y=L(8), size=32),
     T(0, 'W2 -> J1 (J3 already taken)', x=820, y=L(9), size=32), T(0, 'W4 -> J4', x=820, y=L(10), size=32))
beat(p, f'''Take the costs from the original matrix: two plus six plus one plus four, thirteen. Thirteen is also the sum of all the reductions: two plus three plus one plus four, plus three. That's a nice check.''',
     T(12, f'Cost = c₁₂ + c₂₁ + c₃₃ + c₄₄ = 2 + 6 + 1 + 4 = [h:{cost1}]', x=820, size=34, font='bold', color='black'),
     T(13, 'check: reductions 2 + 3 + 1 + 4 + 3 = 13', x=820, size=30, color='green'))

p = page('Hungarian Method: Fewer Lines', 20)
hist, assign2, cost2 = hungarian_full(AS2_C)
red2 = hist[0][1]; aft = [h for h in hist if h[0] == 'after'][0][1]
beat(p, '''Example two shows step five. Cost matrix: three, nine, two, five; nine, three, two, four; six, two, nine, two; one, four, eight, nine.
The row minimums are two, two, two and one. After subtracting, every column already has a zero, so the column step changes nothing.''',
     hmat(180, 250, AS2_C, ('min', [2, 2, 2, 1]), fills={(r + 1, 5): 'yellow' for r in range(4)}),
     T(0, 'cost matrix', x=180, y=236, size=26, color='grey'),
     hmat(820, 250, red2), T(0, 'after row + column reduction', x=820, y=236, size=26, color='grey'))
beat(p, '''Now cover the zeros. A line through row three, a line through row four, and a line down column J3. Only three lines, but n is four. So we can't assign yet.
The uncovered cells are in rows one and two, columns J1, J2 and J4. The smallest of them is one.''',
     Ln([(820, 250 + 52 * 3 + 26), (820 + 90 + 88 * 4, 250 + 52 * 3 + 26)], 'red', 5), Ln([(820, 250 + 52 * 4 + 26), (820 + 90 + 88 * 4, 250 + 52 * 4 + 26)], 'red', 5),
     Ln([(820 + 90 + 88 * 2 + 44, 250), (820 + 90 + 88 * 3 + 44 - 88, 250 + 52 * 5)], 'red', 5),
     T(0, '3 lines < 4  ->  step 5', x=1340, y=L(2), size=32, color='red'),
     T(0, 'smallest uncovered k = [h:1]', x=1340, y=L(3), size=32, color='black'))
z2 = {(i + 1, assign2[i] + 1): 'green' for i in range(4)}
beat(p, '''Subtract one from every uncovered cell, and add one where the lines cross: row three, column J3, and row four, column J3. Covered cells that are not crossings stay the same.
Now we need four lines, so assign. Row four has a single zero: W4 to J1. Then W1 to J3, W2 to J2, and W3 to J4.''',
     hmat(180, 590, aft, fills=z2, color='green'), T(0, 'after: uncovered - 1, intersections + 1', x=180, y=576, size=26, color='grey'),
     T(0, 'W4 -> J1,  W1 -> J3,  W2 -> J2,  W3 -> J4', x=820, y=L(8), size=32))
beat(p, f'''The cost from the original matrix: two plus three plus two plus one, which is eight. We also checked all twenty-four assignments by computer, and eight is the minimum.''',
     T(10, f'Cost = 2 + 3 + 2 + 1 = [h:{cost2}]   (minimum of all 24, checked)', x=820, size=34, font='bold', color='black'))

p = page('Quadratic Assignment Problem', 20)
qap = sorted(qap_brute(QAP_F, QAP_D))
beat(p, '''Now the quadratic assignment problem, or Q A P. We have n facilities and n locations. Between facilities i and j there is a flow f i j, for example, how many trips people make between two hospital departments.
Between locations k and l there is a distance d k l. Place each facility at a different location, so that the total of flow times distance is minimum.''',
     T(0, 'n facilities, n locations. [h:fᵢⱼ] = flow between facilities i, j.  [h:dₖₗ] = distance between locations k, l', size=31, color='black'),
     T(1, 'Place each facility at a different location to minimise  Σ flow × distance', size=33))
beat(p, '''The formulation. x i k is one if facility i goes to location k. The cost is the sum, over all i, j, k and l, of f i j times d k l times x i k times x j l.
It's called quadratic because two x variables are multiplied together: the cost of placing one facility depends on where the others are placed. The constraints are the same as the assignment problem.''',
     T(3, 'xᵢₖ = 1 if facility i is at location k', size=33, color='red'),
     T(4, 'Minimise   Σᵢ Σⱼ Σₖ Σₗ  fᵢⱼ · dₖₗ · [h:xᵢₖ · xⱼₗ]', x=260, size=38, color='black'),
     T(5, 'subject to  Σₖ xᵢₖ = 1 (each facility one place),  Σᵢ xᵢₖ = 1 (each place one facility),  xᵢₖ ∈ {0, 1}', x=260, size=29),
     T(6, '"Quadratic": the product xᵢₖ · xⱼₗ (cost depends on [h:pairs] of placements)', x=260, size=31, color='green'))
beat(p, '''Example: three facilities. Flows: F1 and F2 have five, F1 and F3 two, F2 and F3 three. Distances: L1 to L2 is eight, L1 to L3 is fifteen, L2 to L3 is thirteen.
Placing F1, F2, F3 at L1, L2, L3 costs five times eight, plus two times fifteen, plus three times thirteen: one hundred and nine. Checking all six placements, this is the minimum.
It makes sense: the biggest flow, five, gets the shortest distance, eight.''',
     Tab(180, L(8) - 10, [130, 90, 90, 90], 48, [['flow', 'F1', 'F2', 'F3'], ['F1', '0', '5', '2'], ['F2', '5', '0', '3'], ['F3', '2', '3', '0']], color='blue', size=28),
     Tab(640, L(8) - 10, [130, 90, 90, 90], 48, [['dist', 'L1', 'L2', 'L3'], ['L1', '0', '8', '15'], ['L2', '8', '0', '13'], ['L3', '15', '13', '0']], color='blue', size=28),
     Tab(1120, L(8) - 10, [330, 180], 48, [['F1, F2, F3 at', 'cost']] + [[f'L{p_[0] + 1}, L{p_[1] + 1}, L{p_[2] + 1}', str(c // 2)] for c, p_ in qap], color='blue', size=28,
         fills={(1, 0): 'green', (1, 1): 'green'}),
     T(14, '109 = 5·8 + 2·15 + 3·13  (biggest flow on the shortest distance)', x=180, size=30, color='black'))
beat(p, '''The assignment problem is solved in polynomial time. But Q A P is N P hard, and one of the hardest in practice: even thirty facilities can be very difficult. It's used for hospital and factory layouts, keyboard design, and placing parts on computer chips.''',
     T(0, 'Assignment: O(n³)    QAP: [r:NP-hard]', x=640, y=L(13) - 6, size=30, color='black'))

# ===================================================================================== CH 21: RANDOMIZED ALGORITHMS
p = chapter(21)

p = page('Randomized Algorithms', 21)
beat(p, '''A randomized algorithm uses random numbers to make some of its choices. So, on the same input, two runs can behave differently.
Why use randomness? It makes algorithms simpler and faster, and it removes bad inputs: no single input can always make it slow.''',
     T(0, 'Randomized algorithm: uses [h:random choices]; two runs on the same input can differ', size=34, color='black'),
     T(1, 'Why? simpler, often faster, and [h:no fixed bad input]', size=34))
beat(p, '''There are two types. A Las Vegas algorithm always gives the correct answer, but its running time is random. We talk about its expected time. Randomized quick sort is Las Vegas.
A Monte Carlo algorithm always finishes in a fixed time, but its answer may be wrong, with a small probability. We reduce the error by repeating it. Karger's min cut and the primality tests are Monte Carlo.''',
     Tab(180, L(3) - 10, [380, 560, 560], 62, [['', 'Las Vegas', 'Monte Carlo'], ['Answer', 'always correct', 'may be wrong (small probability)'],
                                             ['Running time', 'random (expected time)', 'fixed / bounded'], ['Gamble with', 'time', 'correctness'],
                                             ['Examples', 'randomized quick sort', 'Karger min-cut, Freivalds, primality']], color='blue', size=30,
         fills={(3, 1): 'yellow', (3, 2): 'yellow'}))
beat(p, '''An easy way to remember: in Las Vegas, you never lose the right answer; you only gamble with time. In Monte Carlo, the time is fixed; you gamble with the answer.''',
     T(12, 'Las Vegas: always right, time is the gamble.  Monte Carlo: time fixed, answer is the gamble.', size=32, color='green'),
     Stamp(1500, L(10), 'MOST ASKED', rot=-6))

p = page('Las Vegas: Randomized Quick Sort', 21)
beat(p, '''Randomized quick sort is the classic Las Vegas algorithm. Before partitioning, pick a random index between low and high, and swap that element to the front. Then partition as usual.''',
     Card(L(0) - 10, ['Algorithm RQuickSort(low, high)', '{ if (low < high) then', '  { i := Random(low, high);  swap A[low] and A[i];',
                      '    j := Partition(A, low, high);', '    RQuickSort(low, j - 1); RQuickSort(j + 1, high); } }'], w=1200, label='LAS VEGAS'))
beat(p, '''The output is always correctly sorted. Only the time changes from run to run. The expected number of comparisons is about two n times the natural log of n, which is about one point three nine n log two n. So the expected time is n log n, for every input, even a sorted one.''',
     T(7, 'always sorted correctly; expected comparisons ≈ 2n ln n ≈ [h:1.39 n log₂ n]', size=34, color='black'),
     T(8, 'expected time [h:O(n log n) for every input]; worst case n² is possible, but very unlikely', size=32))

p = page("Monte Carlo: Freivalds' Check", 21)
beat(p, '''Here's a beautiful Monte Carlo example, Freivalds' algorithm. Someone gives you three n by n matrices, A, B and C, and claims A times B equals C. Multiplying to check takes n cubed time.
Instead, pick a random vector r of zeros and ones, and check whether A times B r equals C r. That's just three matrix-vector products: n squared time.''',
     T(0, 'Claim: A × B = C?  Checking by multiplying: O(n³)', size=34, color='black'),
     T(1, 'Freivalds: random r ∈ {0, 1}ⁿ; check [h:A(Br) = Cr]  ->  O(n²)', size=36, color='black'))
beat(p, '''If A B really equals C, the check always passes. If not, the check fails, catching the error, with probability at least one half. Repeat with k random vectors, and the chance of missing the error is at most one over two to the k.''',
     T(3, 'AB = C -> always passes.   AB ≠ C -> caught with probability ≥ 1/2', size=33, color='blue'),
     T(4, 'k rounds: error ≤ [h:(1/2)ᵏ]   (k = 20: less than 1 in a million)', size=33, color='black'))
beat(p, '''Example. A is one, two, three, four. B is five, six, seven, eight. The true product is nineteen, twenty-two, forty-three, fifty. But C says fifty-one in the corner: wrong.
With r equal to one, zero: B r is five, seven, A of that is nineteen, forty-three, and C r is nineteen, forty-three. Same! The error is missed.
With r equal to one, one: B r is eleven, fifteen. A of that is forty-one, ninety-three. C r is forty-one, ninety-four. Different: caught.''',
     T(6, 'A = [1 2; 3 4],  B = [5 6; 7 8],  C = [19 22; 43 [r:51]]   (true AB has 50)', size=33, color='black'),
     T(7, 'r = (1, 0): Br = (5, 7), A(Br) = (19, 43), Cr = (19, 43)  ->  equal, [r:missed]', x=220, size=31),
     T(8, 'r = (1, 1): Br = (11, 15), A(Br) = (41, 93), Cr = (41, 94)  ->  [g:caught!]', x=220, size=31))

p = page("Karger's Randomized Min-Cut", 21)
KP = {'A': (280, 620), 'B': (520, 620), 'C': (520, 860), 'D': (280, 860)}
KE = [('A', 'B'), ('B', 'C'), ('C', 'D'), ('D', 'A'), ('A', 'C')]
beat(p, '''A cut of a graph is a set of edges whose removal splits the graph into two parts. The min cut is the cut with the fewest edges.
Karger's algorithm is very simple. While there are more than two vertices: pick a random edge, and contract it, which means merge its two ends into one vertex. Keep the parallel edges, but delete self loops.
When two vertices remain, the edges between them are the cut.''',
     T(0, 'Min cut: fewest edges whose removal [h:disconnects] the graph', size=34, color='black'),
     Card(L(1), ['while (more than 2 vertices) do', '{ pick a random edge (u, v);', '  contract it: merge u and v (keep parallel edges, drop self-loops); }',
                 'return the edges between the last 2 vertices;'], w=1300, label='KARGER (MONTE CARLO)'))
beat(p, '''Example: a square A B C D with one diagonal, A C. The min cut is two: for example, the two edges around B.
A lucky run: contract A C, then contract with D. B is left alone, and the cut has two edges. Correct.
An unlucky run: contract A B, then C D. The two groups, A B and C D, are joined by three edges. That's a cut, but not the minimum.''',
     *[x for a, b in KE for x in WEdge(KP[a], KP[b], None, 'black', width=4)], *[Node(KP[k], k, 'blue') for k in KP],
     T(0, 'min cut = 2  (edges AB, BC around B)', x=700, y=L(7), size=30, color='black'),
     T(0, 'Lucky: contract AC -> then ACD  ->  {ACD} | {B}: cut = 2  [g:correct]', x=700, y=L(8), size=30),
     T(0, 'Unlucky: contract AB -> then CD  ->  {AB} | {CD}: cut = 3  [r:not min]', x=700, y=L(9), size=30))
beat(p, '''How often does it work? Karger proved that one run finds a minimum cut with probability at least two over n into n minus one. For five vertices, that's one in ten.
So we repeat it many times and keep the smallest cut. With n choose two, times the natural log of one over delta, runs, the chance of failure is at most delta. For five vertices and one percent failure: ten times four point six, about forty-seven runs.''',
     T(11, 'P(one run finds the min cut) ≥ [h:2 / (n(n - 1))]    n = 5: ≥ 1/10', x=700, size=32, color='black'),
     T(12, 'runs = C(n, 2) · ln(1/δ):  n = 5, δ = 1%  ->  10 × 4.6  ≈  47 runs', x=700, size=30),
     T(13, 'n = 10: 208 runs   ·   each run O(n²)', x=700, size=30, color='green'))

p = page('Randomized 2-SAT', 21)
beat(p, '''Two SAT: a Boolean formula in conjunctive normal form, an and of clauses, where every clause has exactly two literals. Find an assignment of true and false that makes the formula true.
Two SAT can be solved in polynomial time; three SAT is N P complete. Here's a simple randomized algorithm, a random walk.''',
     T(0, '2-SAT: AND of clauses, each with [h:exactly 2 literals]   e.g. (x₁ ∨ x₂) ∧ (¬x₁ ∨ x₃)', size=33, color='black'),
     Card(L(1) + 10, ['start with any assignment (e.g. all false);', 'repeat up to 2n^2 times:',
                      '{ if all clauses are true then return the assignment;', '  pick any false clause; pick one of its 2 variables at random; flip it; }',
                      'return "probably unsatisfiable";'], w=1300, label='RANDOM WALK (MONTE CARLO)'))
beat(p, '''Example: x1 or x2, and not x1 or x3, and not x2 or not x3, and x1 or not x3. Start with all false. Clause one, x1 or x2, is false. Flip one of its variables at random: say x1. Now x1 is true.
Now clause two, not x1 or x3, is false. Flip x3: true. Check all four clauses: all true. Done: x1 true, x2 false, x3 true.''',
     T(9, 'φ = (x₁ ∨ x₂) ∧ (¬x₁ ∨ x₃) ∧ (¬x₂ ∨ ¬x₃) ∧ (x₁ ∨ ¬x₃)', size=34, color='black'),
     T(10, 'FFF: clause 1 false -> flip x₁ -> TFF: clause 2 false -> flip x₃ -> [h:TFT: all true]', size=32))
beat(p, '''Why does it work? Fix a satisfying assignment S. Every false clause has at least one variable that differs from S, so each flip moves us one step closer to S with probability at least a half.
This is like a random walk on a line from zero to n, and it reaches n in about n squared steps on average. After two n squared steps, the chance of failure is at most a half. Repeat m times to make it one over two to the m.''',
     T(12, 'each flip moves closer to a solution with probability ≥ 1/2  ->  expected [h:≤ n²] flips', size=31, color='black'),
     T(13, '2n² steps: P(fail) ≤ 1/2  ·  repeat m times: ≤ (1/2)ᵐ   (one-sided error: Monte Carlo)', size=31, color='green'))

# ===================================================================================== CH 22: FLOW & SCHEDULING PROBLEMS
p = chapter(22, 'Chapter twenty-two. Three famous problems: multicommodity flow, flow shop scheduling, and network capacity assignment.')

p = page('Multicommodity Flow', 22)
MP = {'s1': (260, 560), 's2': (260, 820), 'a': (560, 690), 'b': (860, 690), 't1': (1160, 560), 't2': (1160, 820)}
def darr(a, b, lab, color='black', side=-1):
    (x1, y1), (x2, y2) = MP[a], MP[b]; d = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / d, (y2 - y1) / d
    return Arr(x1 + ux * 34, y1 + uy * 34, x2 - ux * 34, y2 - uy * 34, color, lab, lx=0, ly=-14 * side, size=28, lc='red')
beat(p, '''In the normal max flow problem, one commodity flows from one source to one sink. In multicommodity flow, many different commodities share the same network. Think of trucks from different companies sharing the same roads, or many people's internet data sharing the same cables.''',
     T(0, 'Many commodities share one network (e.g. different companies\' trucks on the same roads)', size=33, color='black'))
beat(p, '''The definition. Given: a network with a capacity c of u v on every edge, and k commodities. Commodity i has a source s i, a sink t i, and a demand d i.
Find a flow f i for each commodity, such that: one, on every edge, the total of all commodities' flows is at most the capacity. Two, each commodity's flow is conserved at every other vertex: flow in equals flow out. Three, each commodity delivers its demand d i from s i to t i.''',
     T(2, 'Given: graph G, capacity c(u, v); k commodities Kᵢ = (sᵢ, tᵢ, dᵢ)', size=32, color='red'),
     T(3, '1. capacity: [h:Σᵢ fᵢ(u, v) ≤ c(u, v)] on every edge (shared!)', x=220, size=32),
     T(4, '2. conservation: for each commodity, flow in = flow out at every other vertex', x=220, size=32),
     T(5, '3. demand: commodity i sends dᵢ units from sᵢ to tᵢ', x=220, size=32))
beat(p, '''A small example. Commodity one needs six units from s1 to t1. Commodity two needs five from s2 to t2. The middle link from a to b has capacity ten, so six plus five won't fit.
But commodity two also has a direct link of capacity three. Send three directly and two through the middle: the middle carries eight, within ten. Feasible.''',
     *[Node(MP[k], k, 'blue', r=34, size=24) for k in MP],
     darr('s1', 'a', '8'), darr('s2', 'a', '8', side=1), darr('a', 'b', '10'), darr('b', 't1', '8'), darr('b', 't2', '8', side=1), darr('s2', 't2', '3', side=1),
     T(0, 'K1: s1 -> t1, d = 6', x=1300, y=600, size=30, color='green'), T(0, 'K2: s2 -> t2, d = 5', x=1300, y=650, size=30, color='blue'),
     T(0, 'K2: 3 direct + 2 via a-b', x=1300, y=720, size=28), T(0, 'a-b carries 6 + 2 = 8 ≤ 10', x=1300, y=770, size=28, color='black'))
beat(p, '''Variants: the feasibility version asks if all demands can be met, the min cost version also minimises cost, and maximum concurrent flow finds the largest fraction of all demands that can be met together.
With fractional flows, it's a linear program, solvable in polynomial time. With integer flows, it's N P complete, even with only two commodities.''',
     T(14, 'fractional: linear programming, polynomial  ·  integer: [r:NP-complete] (even for 2 commodities)', size=29, color='black'))

p = page('Flow Shop Scheduling', 22)
seq, mk, sched = johnson(JOHN)
beat(p, '''Flow shop scheduling. We have n jobs and m machines. Every job must go through the machines in the same order: first machine one, then machine two, and so on. Job i takes time p i j on machine j.
A machine does one job at a time, and a job is on one machine at a time. Find the order of jobs that minimises the makespan, the time when the last job finishes.''',
     T(0, 'n jobs, m machines; every job visits [h:M1 -> M2 -> ... -> Mm] in the same order; time pᵢⱼ', size=32, color='black'),
     T(1, 'Goal: the job order with minimum [h:makespan Cmax] (finish time of the last job)', size=32, color='black'),
     T(2, 'm = 2: Johnson\'s rule, optimal, O(n log n)    ·    m ≥ 3: [r:NP-hard]', size=32, color='green'))
beat(p, '''For two machines, Johnson's rule gives the optimal order. Find the smallest time in the whole table. If it's on machine one, put that job as early as possible. If it's on machine two, put it as late as possible. Remove the job and repeat.
Example: five jobs. The smallest time is two, J2 on machine two: J2 goes last. Next, three: J1 on machine one goes first, and J4 on machine two goes just before J2. Next, four: J3 on machine one goes second, and J5 on machine two goes fourth.''',
     Tab(180, L(4) - 10, [140, 110, 110, 110, 110, 110], 50, [['Job'] + [j for j, _, _ in JOHN], ['M1'] + [str(a) for _, a, _ in JOHN], ['M2'] + [str(b) for _, _, b in JOHN]],
         color='blue', size=30, fills={(2, 2): 'yellow', (1, 1): 'green', (2, 4): 'pink', (1, 3): 'green', (2, 5): 'pink'}),
     T(0, 'Johnson\'s rule: smallest time on M1 -> as [h:early] as possible;', x=1000, y=L(4) + 14, size=28, color='black'),
     T(0, 'smallest on M2 -> as [h:late] as possible; remove, repeat', x=1000, y=L(5) + 14, size=28, color='black'),
     T(0, f'order: {", ".join(seq)}', x=1000, y=L(6) + 14, size=34, font='bold', color='red'))
beat(p, f'''The order is J1, J3, J5, J4, J2. Here's the Gantt chart. Machine one runs without a gap, finishing at twenty-six. Machine two starts at three, waits once from twenty-three to twenty-six, and finishes J2 at twenty-eight.
So the makespan is twenty-eight. And it's optimal: machine one alone needs twenty-six units, and the last job still needs at least two on machine two.''',
     T(0, 'M1', x=180, y=L(9) + 14, size=30, font='bold', color='black'), T(0, 'M2', x=180, y=L(11) + 14, size=30, font='bold', color='black'),
     Gantt(260, L(9) - 22, 50, 52, [(j, a, b) for j, a, b, _, _ in sched], 'blue', 28),
     Gantt(260, L(11) - 22, 50, 52, [(j, c, d) for j, _, _, c, d in sched[:4]] + [('idle', 23, 26)] + [(sched[4][0], sched[4][3], sched[4][4])], 'green', 28),
     T(14, f'Makespan = [h:{mk}]  (lower bound: 26 on M1 + 2 on M2 = 28, so optimal)', size=32, color='black'))

p = page('Network Capacity Assignment', 22)
beat(p, '''Network capacity assignment. We're designing a computer network. The topology is fixed: which nodes connect to which. The traffic is known: after routing, link i carries an average flow f i, in bits per second.
We must choose the capacity C i of every link. More capacity means less delay, but it costs money. The total budget is D, and link i costs d i per unit of capacity.''',
     T(0, 'Given: topology, traffic -> flow fᵢ on each link, cost dᵢ per unit capacity, budget D', size=32, color='black'),
     T(1, 'Choose: capacity [h:Cᵢ] of every link  (Cᵢ > fᵢ)', size=34, color='black'))
beat(p, '''The goal: minimise the average delay of a message, T equals one over gamma, times the sum of f i over C i minus f i. Here gamma is the total traffic entering the network.
Subject to the budget: the sum of d i C i is at most D. A link whose capacity is just a little above its flow gets very slow, like a road at full capacity.''',
     T(3, 'Minimise   T = (1/γ) · Σᵢ fᵢ / (Cᵢ - fᵢ)        (γ = total traffic entering)', x=220, size=34, color='black'),
     T(4, 'subject to   Σᵢ dᵢ Cᵢ ≤ D,   Cᵢ > fᵢ', x=220, size=34, color='black'))
beat(p, '''Kleinrock solved this for linear costs: the square root capacity assignment. With equal costs, give every link its own flow first, then share the spare capacity in proportion to the square root of each link's flow.
Example: two links with flows four and sixteen, and thirty units of capacity in total. The spare is ten. Square roots: two and four, so the shares are ten times two by six, three point three three, and ten times four by six, six point six seven.
Capacities seven point three three and twenty-two point six seven. The delay sum is one point two plus two point four, three point six. An equal split of the spare would give four. Square root wins.''',
     T(6, '[h:Square-root rule] (Kleinrock, equal costs): Cᵢ = fᵢ + spare × √fᵢ / Σⱼ √fⱼ', size=33, color='black'),
     T(7, 'f = (4, 16), total 30 -> spare 10;  √f = (2, 4)', x=220, size=32),
     T(8, 'C₁ = 4 + 10·2/6 = 7.33,   C₂ = 16 + 10·4/6 = 22.67', x=220, size=32),
     T(9, 'Σ f/(C - f) = 4/3.33 + 16/6.67 = 1.2 + 2.4 = [h:3.6]   (equal split: 0.8 + 3.2 = 4.0)', x=220, size=32))
beat(p, '''When routing is also chosen, it's called the capacity and flow assignment problem. And when capacities come only in fixed sizes, like ten or a hundred megabits, the problem becomes N P hard.''',
     T(11, 'routing also chosen -> CFA problem  ·  only fixed link sizes -> [r:NP-hard]', size=32, color='green'),
     Stamp(1500, L(12), 'DEFINITION', rot=-6))
