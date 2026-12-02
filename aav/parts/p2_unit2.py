# ===================================================================================== CH 8: GREEDY + FRACTIONAL KNAPSACK
p = chapter(8, 'Unit two. Chapter eight. The greedy method, and the knapsack problem.')

p = page('The Greedy Method', 8)
beat(p, '''The greedy method builds a solution step by step. At every step, it takes the choice that looks best right now, and it never goes back to change that choice.
Like a person who always picks the biggest coin first when giving change.''',
     T(0, 'Greedy = at every step, take the choice that looks [h:best right now], and never undo it', size=34, color='black'))
beat(p, '''Here's the general pattern, called the control abstraction. Start with an empty solution. Select the next best input. If adding it keeps the solution feasible, which means it doesn't break any rule, add it.
Repeat until all inputs are considered.''',
     Card(L(2), ['Algorithm Greedy(a, n)', '{ solution := empty;', '  for i := 1 to n do', '  { x := Select(a);           // best-looking choice',
                 '    if Feasible(solution, x) then solution := Union(solution, x);', '  }', '  return solution;', '}'], w=1250, label='CONTROL ABSTRACTION'))
beat(p, '''Two words you must know. A feasible solution satisfies all the constraints. An optimal solution is a feasible solution that gives the best value of the objective function, the maximum profit or the minimum cost.
Greedy is fast, but it does not always give the optimal answer. It works only when the problem has the greedy choice property.''',
     T(11, '[h:Feasible]: satisfies all constraints.   [h:Optimal]: feasible + best objective value', size=33, color='black'),
     T(12, 'Greedy is fast, but optimal only if the problem has the [r:greedy choice property]', size=33, color='blue'))

p = page('Knapsack Problem: Fractional', 8)
beat(p, '''The knapsack problem: we have n objects. Object i has profit p i and weight w i. The knapsack, our bag, can carry total weight m.
In the fractional version, we may take a fraction x i of any object, between zero and one. We want to maximise the total profit, sum of p i x i, keeping the total weight, sum of w i x i, at most m.''',
     T(0, 'maximise  Σ pᵢxᵢ    subject to   Σ wᵢxᵢ ≤ m,   0 ≤ xᵢ ≤ 1', size=38, color='black'),
     T(1, 'xᵢ = fraction of object i taken (fractional knapsack)', size=32))
beat(p, f'''Example: n is three, m is twenty. Profits twenty-five, twenty-four, fifteen. Weights eighteen, fifteen, ten.
Which object should we take first? There are three greedy ideas. Let's try all three.''',
     Tab(180, L(3), [220, 220, 220, 220], 56, [['Object', '1', '2', '3'], ['Profit p', '25', '24', '15'], ['Weight w', '18', '15', '10'], ['p / w', '1.39', '1.6', '1.5']],
         color='blue', size=32, fills={(3, 2): 'yellow'}),
     T(0, 'n = 3,  m = 20', x=1200, y=L(4), size=38, font='bold', color='red'))
beat(p, '''Idea one: biggest profit first. Take object one fully, weight eighteen, then two by fifteen of object two. Profit twenty-eight point two.
Idea two: smallest weight first. Take object three fully, then two-thirds of object two. Profit thirty-one.
Idea three: biggest profit per unit weight first. Take object two fully, then half of object three. Profit thirty-one point five. That's the best.''',
     Tab(180, L(9), [520, 420, 300], 56, [['Greedy idea', 'x = (x1, x2, x3)', 'Profit'], ['max profit first', '(1, 2/15, 0)', '28.2'],
                                         ['min weight first', '(0, 2/3, 1)', '31'], ['max p/w first', '(0, 1, 1/2)', '31.5']],
         color='blue', size=32, fills={(3, 0): 'green', (3, 1): 'green', (3, 2): 'green'}),
     Stamp(1550, L(11), 'p/w WINS', rot=-6))

p = page('Fractional Knapsack: Solution', 8)
x, prof, rows = fractional_knapsack(**FK)
beat(p, f'''So the rule is: sort objects by profit over weight, in decreasing order. Object two has ratio one point six, object three one point five, object one one point three nine.''',
     T(0, 'Rule: sort by pᵢ / wᵢ (largest first), then fill the bag', size=36, color='black'),
     T(1, 'order: object 2 (1.6)  ->  object 3 (1.5)  ->  object 1 (1.39)', size=34))
beat(p, f'''Take object two fully. Used weight fifteen, profit twenty-four, remaining capacity five.
Object three has weight ten, but only five is left, so take five by ten, which is half. Profit adds fifteen times half, seven point five. The bag is full.''',
     Tab(180, L(3), [220, 220, 300, 360, 300], 56, [['Object', 'take', 'weight used', 'profit added', 'capacity left'],
                                                    ['2', '1', '15', '24', '20 - 15 = 5'], ['3', '5/10 = 1/2', '5', '15 × 1/2 = 7.5', '0']],
         color='blue', size=32))
beat(p, f'''The answer: x equals zero, one, half. Maximum profit thirty-one point five. Sorting takes n log n time, and filling takes n, so the whole algorithm is big O of n log n.''',
     T(8, f'x = (0, 1, 1/2),   maximum profit = [h:{prof:g}]', size=40, font='bold', color='black'),
     T(9, 'Time: sorting O(n log n) + filling O(n)  =  [h:O(n log n)]', size=34, color='black'))
beat(p, '''Important: this greedy rule is optimal for the fractional knapsack. But for the zero-one knapsack, where you must take an object fully or not at all, greedy can fail.
Example: capacity fifty, and three items with weight ten, twenty, thirty and value sixty, a hundred, a hundred and twenty. Greedy by ratio takes the first two: value one sixty.
But the best is items two and three: value two twenty. So zero-one knapsack needs dynamic programming, in chapter fourteen.''',
     T(11, '0/1 knapsack: greedy can FAIL.  W = 50, (w, v) = (10, 60), (20, 100), (30, 120)', size=31, color='red'),
     T(12, 'greedy by p/w: items 1 + 2 = 160     best: items 2 + 3 = [h:220]   -> use DP (chapter 14)', size=31, color='black'))

# ===================================================================================== CH 9: JOB SEQUENCING
p = chapter(9)

p = page('Job Sequencing with Deadlines', 9)
beat(p, '''Job sequencing with deadlines. We have n jobs. Each job takes one unit of time on a single machine. Job i has a deadline d i and a profit p i.
We earn the profit only if the job finishes by its deadline. Find the set of jobs, and their order, that gives the maximum total profit.''',
     *Bul(0, 'n jobs, each takes [h:1 unit] of time, one machine', size=34),
     *Bul(1, 'job i: deadline dᵢ, profit pᵢ (earned only if done by dᵢ)', size=34),
     *Bul(2, 'goal: choose jobs + order to get [h:maximum profit]', size=34))
js, jprof, jst = job_sequencing(**JS)
beat(p, '''The greedy rule: consider jobs in decreasing order of profit. Put each job in the latest free time slot on or before its deadline. If there's no free slot, reject the job.
Why the latest slot? It keeps the early slots free for jobs with earlier deadlines.''',
     T(4, 'Greedy: sort by profit (high first); put each job in the [h:latest free slot ≤ its deadline]', size=33, color='black'),
     T(5, 'no free slot -> reject.   (latest slot keeps early slots free for others)', size=32))
beat(p, '''Example: four jobs. Profits one hundred, ten, fifteen, twenty-seven. Deadlines two, one, two, one. The maximum deadline is two, so there are only two time slots.''',
     Tab(180, L(7), [230, 150, 150, 150, 150], 56, [['Job', 'J1', 'J2', 'J3', 'J4'], ['Profit', '100', '10', '15', '27'], ['Deadline', '2', '1', '2', '1']], color='blue', size=32),
     T(0, 'max deadline = 2  ->  2 slots', x=1150, y=L(8), size=34, color='red'))

p = page('Job Sequencing: Solution', 9)
SX, SY = 1100, 300
beat(p, '''Sort by profit: J1 one hundred, J4 twenty-seven, J3 fifteen, J2 ten.
J1 has deadline two: slot two is free, so put J1 in slot two.''',
     T(0, 'sorted: J1 (100, d=2), J4 (27, d=1), J3 (15, d=2), J2 (10, d=1)', size=34, color='black'),
     T(0, 'time slots', x=SX, y=SY - 20, size=30, color='grey'),
     Box(SX, SY, 220, 80, None, 'black'), Box(SX + 220, SY, 220, 80, 'J1', 'black', size=36, fill='green'),
     T(0, '0', x=SX - 8, y=SY + 120, size=28, color='black'), T(0, '1', x=SX + 212, y=SY + 120, size=28, color='black'), T(0, '2', x=SX + 432, y=SY + 120, size=28, color='black'),
     T(2, '1. J1 (d = 2): slot 2 free  ->  J1 in slot 2', size=32))
beat(p, '''J4 has deadline one: slot one is free, so put J4 in slot one. J3 has deadline two: slots two and one are both full, so reject J3. J2, deadline one: slot one is full, reject.''',
     Box(SX, SY, 220, 80, 'J4', 'black', size=36, fill='green'),
     T(3, '2. J4 (d = 1): slot 1 free  ->  J4 in slot 1', size=32),
     T(4, '3. J3 (d = 2): slots 2, 1 full  ->  [r:reject]', size=32),
     T(5, '4. J2 (d = 1): slot 1 full  ->  [r:reject]', size=32))
beat(p, f'''The answer: do J4 first, then J1. Total profit one hundred plus twenty-seven, one hundred and twenty-seven.''',
     T(7, f'Sequence: J4, J1     Profit = 100 + 27 = [h:{jprof}]', size=40, font='bold', color='black'))
js2, jprof2, jst2 = job_sequencing(**JS2)
beat(p, f'''Try this one yourself: five jobs, profits twenty, fifteen, ten, five, one, and deadlines two, two, one, three, three.
J1 goes to slot two, J2 to slot one, J3 is rejected, J4 goes to slot three, and J5 is rejected. Order J2, J1, J4, profit forty.
The simple algorithm is big O of n squared, because each job may scan all slots. With a disjoint set structure, it becomes nearly n log n.''',
     T(9, 'Practice: p = (20, 15, 10, 5, 1), d = (2, 2, 1, 3, 3)', size=33, color='red'),
     T(10, f'J1 -> slot 2, J2 -> slot 1, J3 reject, J4 -> slot 3, J5 reject   =>  J2, J1, J4, profit [h:{jprof2}]', size=31, color='black'),
     T(12, 'Time: O(n²) simple   ·   O(n log n) with sorting + disjoint sets', size=32, color='green'))

# ===================================================================================== CH 10: OPTIMAL MERGE PATTERNS
p = chapter(10)

p = page('Optimal Merge Patterns', 10)
beat(p, '''Merging two sorted files of sizes x and y takes about x plus y record moves. Now, if we have many sorted files, in which order should we merge them, two at a time, to make the total cost smallest?''',
     T(0, 'merge 2 sorted files of sizes x, y  ->  cost x + y', size=36, color='black'),
     T(1, 'n files: which pair to merge first, to make the [h:total cost minimum]?', size=34))
cost, msteps = optimal_merge(OMP)
beat(p, f'''The greedy rule: always merge the two smallest files. Example: five files of sizes twenty, thirty, ten, five, thirty.
The two smallest are five and ten: merge them, cost fifteen. Now we have fifteen, twenty, thirty, thirty. Merge fifteen and twenty: cost thirty-five.
Then thirty and thirty: sixty. Finally thirty-five and sixty: ninety-five.''',
     T(3, 'Greedy: always merge the [h:two smallest]', size=36, color='red'),
     T(4, 'sizes: 20, 30, 10, 5, 30', size=34, color='black'),
     *[T(5 + k, f'{k + 1}.  {a} + {b} = {c}', x=220, size=34) for k, (a, b, c) in enumerate(msteps)])
beat(p, f'''The total cost is the sum of all the merge costs: fifteen plus thirty-five plus sixty plus ninety-five, which is two hundred and five.''',
     T(10, f'Total cost = 15 + 35 + 60 + 95 = [h:{cost}]', size=40, font='bold', color='black'))

p = page('Merge Tree and Cost Check', 10)
def tnode(x, y, v, leaf=False): return Box(x - 42, y - 30, 84, 60, str(v), 'green' if leaf else 'blue', size=30, fill='green' if leaf else None)
TP = {95: (600, 280), 35: (400, 400), 60: (800, 400), 15: (290, 520), 20: (510, 520), '30a': (720, 520), '30b': (880, 520), 5: (220, 640), 10: (360, 640)}
def tline(a, b): (x1, y1), (x2, y2) = TP[a], TP[b]; return Ln([(x1, y1 + 30), (x2, y2 - 30)], 'black', 3)
beat(p, '''We can draw this as a binary merge tree. The files are the leaves, shown in green. Each inner node is a merge, and its value is the merge cost.
The root is ninety-five, the final merge.''',
     *[tline(a, b) for a, b in [(95, 35), (95, 60), (35, 15), (35, 20), (60, '30a'), (60, '30b'), (15, 5), (15, 10)]],
     *[tnode(*TP[k], v) for k, v in [(95, 95), (35, 35), (60, 60), (15, 15)]],
     *[tnode(*TP[k], v, True) for k, v in [(20, 20), ('30a', 30), ('30b', 30), (5, 5), (10, 10)]])
beat(p, '''Here's a quick check. Each file is copied once at every level above it. So the total cost is the sum of each file size times its depth.
Five and ten are at depth three, twenty and the two thirties at depth two. Five times three, plus ten times three, plus twenty times two, plus thirty times two, plus thirty times two: two hundred and five. Same answer.''',
     T(0, 'cost = Σ (size × depth)', x=1060, y=L(1), size=34, color='black'),
     T(0, '= 5·3 + 10·3 + 20·2 + 30·2 + 30·2', x=1060, y=L(2), size=32),
     T(0, '= 15 + 30 + 40 + 60 + 60 = [h:205]', x=1060, y=L(3), size=34, color='black'))
beat(p, '''This is the same idea as Huffman coding, where the smallest frequencies are combined first. Using a min heap, the algorithm runs in big O of n log n time.''',
     T(11, 'Same idea as [h:Huffman coding]   ·   with a min-heap: O(n log n)', size=34, color='green'))

# ===================================================================================== CH 11: MST
p = chapter(11)
GP = {0: (260, 440), 1: (480, 300), 2: (480, 580), 3: (740, 300), 4: (740, 580), 5: (960, 440)}
def gname(i): return G_NAMES[i]
def mst_graph(hi=(), dx=0, dy=0):
    P = {k: (x + dx, y + dy) for k, (x, y) in GP.items()}
    out = [x for w, u, v in G_E for x in WEdge(P[u], P[v], w, 'grey', side=1)]
    out += [x for (u, v) in hi for x in WEdge(P[u], P[v], None, 'green', width=8)]
    out += [Node(P[k], gname(k), 'blue') for k in P]
    return out
def mst_hi(pairs, dx=0):
    P = {k: (x + dx, y) for k, (x, y) in GP.items()}
    return [x for (u, v) in pairs for x in WEdge(P[u], P[v], None, 'green', width=8)]

p = page('Spanning Trees', 11)
beat(p, '''A spanning tree of a connected graph is a subgraph that includes all the vertices, is connected, and has no cycle. With n vertices, it always has exactly n minus one edges.
A minimum spanning tree, or M S T, is the spanning tree with the smallest total edge weight. Think of connecting six villages with roads, using the least total road length.''',
     T(0, 'Spanning tree: all n vertices, connected, [h:no cycle], exactly n - 1 edges', size=34, color='black'),
     T(1, 'MST: spanning tree with [h:minimum total weight]  (e.g. cheapest roads joining villages)', size=34, color='black'))
beat(p, '''Here's our graph: six vertices, A to F, and nine weighted edges. Its spanning tree must have five edges. We'll find the M S T in two ways: Kruskal's algorithm and Prim's algorithm.''',
     *mst_graph(dx=300, dy=110),
     T(13, '6 vertices, 9 edges  ->  MST has 6 - 1 = [h:5 edges]', size=34, color='black'))

p = page("Kruskal's Algorithm", 11)
tot, ks = kruskal(G_N, G_E)
acc = [(u, v) for u, v, w, ok in ks if ok]
rows = [['Edge', 'w', 'Action']]
n_ok = 0
for u, v, w, ok in ks:
    if n_ok == 5: rows.append([gname(u) + gname(v), w, 'not needed']); continue
    rows.append([gname(u) + gname(v), w, 'accept' if ok else 'reject: cycle']); n_ok += ok
beat(p, '''Kruskal's algorithm: sort all edges by weight, smallest first. Take each edge in order. Accept it if it does not make a cycle with the edges already chosen; otherwise reject it.
Stop when you have n minus one edges.''',
     T(0, 'Sort edges by weight; accept an edge if it makes [h:no cycle]; stop at n - 1 edges', size=33, color='black'),
     *mst_graph())
beat(p, '''A C, weight two: accept. C E, three: accept. A B, four: accept. E D, four: accept. B C, five: B and C are already joined through A, so it would make a cycle. Reject.
C D, six: C and D are already joined through E. Reject. E F, eight: accept. Now we have five edges, so we stop.''',
     Tab(1120, L(1) - 10, [150, 90, 330], 50, rows, color='blue', size=30,
         colors={(r, 2): ('green' if rows[r][2] == 'accept' else 'red' if rows[r][2].startswith('reject') else 'grey') for r in range(1, len(rows))}),
     *mst_hi(acc))
beat(p, f'''The M S T has edges A C, C E, A B, E D and E F. Total weight: two plus three plus four plus four plus eight, which is twenty-one.
Kruskal's time is big O of E log E, mostly for sorting the edges. To check for cycles quickly, we use the union-find, or disjoint set, structure.''',
     T(12, f'MST weight = 2 + 3 + 4 + 4 + 8 = [h:{tot}]', size=38, font='bold', color='black'),
     T(13, 'Time: [h:O(E log E)] (sorting) + union-find to detect cycles', size=32, color='green'))

p = page("Prim's Algorithm", 11)
ptot, ps = prim(G_N, G_E)
beat(p, '''Prim's algorithm grows one tree from a starting vertex. At every step, add the cheapest edge that joins a vertex inside the tree to a vertex outside it.
Let's start from A.''',
     T(0, 'Grow one tree: add the [h:cheapest edge] from the tree to a new vertex', size=34, color='black'),
     *mst_graph())
beat(p, '''From A, the edges are A B four and A C two. Pick A C. The tree is A, C. Now the cheapest edge going out is C E, three. Then from A, C, E: the choices are A B four, E D four, B C five, C D six, E F eight.
A B and E D tie at four. Pick A B, then E D. Finally, the cheapest edge to F is E F, eight.''',
     Tab(1100, L(1) - 10, [120, 320, 170], 52, [['Step', 'Tree so far', 'add']] +
         [[str(k + 1), '{' + ', '.join(gname(x) for x in [0] + [b for _, b, _ in ps[:k]]) + '}', gname(a) + gname(b) + f' ({w})'] for k, (a, b, w) in enumerate(ps)],
         color='blue', size=30),
     *mst_hi([(a, b) for a, b, _ in ps]))
beat(p, f'''The same tree, the same total weight, twenty-one. With an adjacency matrix, Prim's algorithm takes big O of V squared time. With a binary heap, it takes big O of E log V.''',
     T(12, f'Same MST, weight = [h:{ptot}]', size=38, font='bold', color='black'),
     T(13, 'Time: O(V²) with a matrix  ·  O(E log V) with a binary heap', size=32, color='green'))

p = page('Kruskal vs Prim', 11)
beat(p, '''Kruskal versus Prim. Kruskal works edge by edge, and the chosen edges may form a forest of separate trees that join up at the end. Prim always keeps one connected tree.
Kruskal is better for sparse graphs with few edges. Prim with a matrix is better for dense graphs.''',
     Tab(180, 236, [420, 600, 600], 62, [['', "Kruskal", "Prim"], ['Works on', 'edges, sorted by weight', 'vertices, grows one tree'],
                                         ['During the run', 'a forest (many trees)', 'always one tree'], ['Cycle check', 'union-find', 'not needed'],
                                         ['Time', 'O(E log E)', 'O(V²) or O(E log V)'], ['Best for', 'sparse graphs', 'dense graphs']], color='blue', size=31))
beat(p, '''Both are greedy, and both always give a minimum spanning tree. If all edge weights are different, the M S T is unique. In our graph there was a tie at four, but the answer was still twenty-one either way.''',
     T(9, 'Both are greedy and [h:always optimal]. Distinct weights  ->  unique MST.', size=34, color='black'),
     Stamp(1500, L(11), '10 MARKS', rot=-6))

# ===================================================================================== CH 12: DP + MATRIX CHAIN
p = chapter(12, 'Chapter twelve. Dynamic programming, and matrix chain multiplication.')

p = page('Dynamic Programming: The Idea', 12)
beat(p, '''Dynamic programming solves a problem by combining the solutions of smaller subproblems, like divide and conquer. But the subproblems overlap: the same small problem appears again and again.
So D P solves each subproblem only once, and stores the answer in a table.''',
     T(0, 'DP = solve each subproblem [h:once], store it in a table, reuse it', size=36, color='black'))
beat(p, '''Example: Fibonacci. F of five needs F of four and F of three. F of four again needs F of three. Plain recursion computes F of three twice, F of two three times, and takes exponential time.
With a table, each value is computed once: linear time.''',
     T(2, 'fib(5) = fib(4) + fib(3);   fib(4) = fib(3) + fib(2)   ->  fib(3) computed twice!', size=32, color='black'),
     T(3, 'plain recursion: [r:O(2ⁿ)]        with a table: [g:O(n)]', size=34))
beat(p, '''A problem can use D P when it has two properties. Optimal substructure: the best solution contains best solutions of its subproblems. This is also called the principle of optimality.
And overlapping subproblems. We can fill the table top-down with memoization, or bottom-up with tabulation.''',
     *Bul(5, '[h:Optimal substructure] (principle of optimality)', size=34), *Bul(6, '[h:Overlapping subproblems]', size=34),
     T(7, 'top-down = memoization  ·  bottom-up = tabulation', size=32, color='green'))
beat(p, '''Compare the three methods. Divide and conquer: subproblems are independent. Greedy: makes one choice and never looks back. Dynamic programming: tries all choices, but reuses stored answers, so it is always optimal.''',
     Tab(180, L(9) - 10, [420, 560, 560], 56, [['', 'Greedy', 'Dynamic programming'], ['Choice', 'one, never undone', 'all choices, best kept'],
                                             ['Optimal?', 'not always', 'always'], ['Speed', 'faster', 'slower, uses a table']], color='blue', size=30))

p = page('Matrix Chain Multiplication', 12)
beat(p, '''Matrix chain multiplication. Multiplying a p by q matrix with a q by r matrix needs p times q times r scalar multiplications.
Matrix multiplication is associative, so for a chain A1 A2 A3, we can bracket it as A1 A2 first, or A2 A3 first. The answer is the same, but the cost can be very different.''',
     T(0, '(p × q) · (q × r)  costs  [h:p · q · r]  multiplications', size=36, color='black'),
     T(1, 'A₁A₂A₃ = (A₁A₂)A₃ = A₁(A₂A₃): same answer, different cost', size=34))
beat(p, '''Our example: four matrices with dimensions p equals five, four, six, two, seven. So A1 is five by four, A2 is four by six, A3 is six by two, and A4 is two by seven.''',
     T(3, 'p = (5, 4, 6, 2, 7):   A₁ 5×4,  A₂ 4×6,  A₃ 6×2,  A₄ 2×7', size=36, color='red'))
beat(p, '''The D P formula. m i j is the minimum cost to multiply A i through A j. If i equals j, it's zero. Otherwise, try every split point k from i to j minus one:
m i k plus m k plus one j plus p i minus one times p k times p j, and take the minimum. We store the best k in a second table, s.''',
     T(5, 'm[i, j] = 0  if i = j', size=36, color='black'),
     T(6, 'm[i, j] = [h:min over i ≤ k < j] { m[i, k] + m[k+1, j] + pᵢ₋₁ · pₖ · pⱼ }', size=36, color='black'),
     T(7, 's[i, j] = the k that gives the minimum (where to split)', size=32))
beat(p, '''We fill the table by chain length. Length two first: m one two is five times four times six, one twenty. m two three is four times six times two, forty-eight. m three four is six times two times seven, eighty-four.''',
     T(9, 'chain length 2:', size=34, color='red'),
     T(10, 'm[1,2] = 5·4·6 = 120     m[2,3] = 4·6·2 = 48     m[3,4] = 6·2·7 = 84', x=220, size=34))

p = page('Matrix Chain: Filling the Table', 12)
m, s_, par = matrix_chain(MCM_P)
beat(p, '''Length three. m one three: split at k one gives zero plus forty-eight plus five times four times two, which is eighty-eight. Split at k two gives one twenty plus zero plus five times six times two, one eighty. Minimum eighty-eight, with k one.
m two four: k two gives zero plus eighty-four plus four times six times seven, two fifty-two. k three gives forty-eight plus zero plus four times two times seven, one hundred and four. Minimum one hundred and four, with k three.''',
     T(0, 'm[1,3]: k=1: 0 + 48 + 5·4·2 = [h:88]    k=2: 120 + 0 + 5·6·2 = 180   -> 88 (k = 1)', size=31, color='black'),
     T(1, 'm[2,4]: k=2: 0 + 84 + 4·6·7 = 252    k=3: 48 + 0 + 4·2·7 = [h:104]   -> 104 (k = 3)', size=31, color='black'))
beat(p, '''Length four, the whole chain. m one four: k one gives zero plus one hundred and four plus five times four times seven, two forty-four. k two gives one twenty plus eighty-four plus two ten, four fourteen.
k three gives eighty-eight plus zero plus five times two times seven, one fifty-eight. The minimum is one hundred and fifty-eight, with k three.''',
     T(3, 'm[1,4]:  k=1: 0 + 104 + 5·4·7 = 244', size=31, color='black'),
     T(4, 'k=2: 120 + 84 + 5·6·7 = 414', x=330, size=31, color='black'),
     T(5, 'k=3: 88 + 0 + 5·2·7 = [h:158]   -> 158 (k = 3)', x=330, size=31, color='black'))
MT = [['m', '1', '2', '3', '4']] + [[str(i)] + [('' if j < i else str(m[i][j])) for j in range(1, 5)] for i in range(1, 5)]
ST = [['s', '2', '3', '4']] + [[str(i)] + [('' if j <= i else str(s_[i][j])) for j in range(2, 5)] for i in range(1, 4)]
beat(p, f'''Here are the full tables. The answer is in the top right corner: one hundred and fifty-eight multiplications.''',
     Tab(180, L(7) - 10, [90, 130, 130, 130, 130], 52, MT, color='blue', size=30, fills={(1, 4): 'yellow'}),
     Tab(900, L(7) - 10, [90, 110, 110, 110], 52, ST, color='blue', size=30, fills={(1, 3): 'yellow'}),
     T(0, 'cost table m', x=330, y=L(7) - 24, size=26, color='grey'), T(0, 'split table s', x=1000, y=L(7) - 24, size=26, color='grey'))
beat(p, f'''To read the brackets, use the s table. s one four is three, so split as A1 to A3, then A4. s one three is one, so A1, then A2 A3. The best order is: A1 times A2 A3, all times A4.
The table has n squared entries, and each needs up to n tries, so matrix chain multiplication takes big O of n cubed time and n squared space.''',
     T(0, 'Best:', x=1400, y=L(8), size=34, color='red'), T(0, par, x=1400, y=L(9), size=38, font='bold', color='black'),
     T(0, 's[1,4] = 3 -> (A₁..A₃)A₄', x=1400, y=L(10), size=28), T(0, 's[1,3] = 1 -> A₁(A₂A₃)', x=1400, y=L(11), size=28),
     T(13, 'Time: [h:O(n³)]    Space: O(n²)', x=1400, size=32, color='green'))

# ===================================================================================== CH 13: LCS
p = chapter(13)

p = page('Longest Common Subsequence', 13)
beat(p, '''A subsequence is what you get by deleting some characters from a string, without changing the order of the rest. For example, B C B is a subsequence of A B C B D A B.
The longest common subsequence, or L C S, of two strings is the longest string that is a subsequence of both.''',
     T(0, 'Subsequence: delete some characters, [h:keep the order]   e.g. BCB is in ABCBDAB', size=34, color='black'),
     T(1, 'LCS(X, Y): the longest string that is a subsequence of [h:both] X and Y', size=34, color='black'))
beat(p, '''The D P formula. c i j is the L C S length of the first i characters of X and the first j characters of Y. If i or j is zero, it's zero.
If the characters x i and y j match, c i j is c i minus one, j minus one, plus one: the diagonal plus one. If they don't match, take the bigger of the cell above and the cell on the left.''',
     T(3, 'c[i, j] = 0                                   if i = 0 or j = 0', size=34, color='black'),
     T(4, 'c[i, j] = c[i-1, j-1] + 1                    if xᵢ = yⱼ   ([g:diagonal + 1])', size=34, color='black'),
     T(5, 'c[i, j] = max( c[i-1, j], c[i, j-1] )        if xᵢ ≠ yⱼ   ([r:max of up, left])', size=34, color='black'))
beat(p, '''Our example: X is A B C B D A B, seven characters. Y is B D C A B A, six characters. Let's fill the table row by row.''',
     T(8, 'X = ABCBDAB  (m = 7)      Y = BDCABA  (n = 6)', size=40, font='bold', color='red'))

p = page('LCS: The Table', 13)
c_, lcs_s, path = lcs(LCS_X, LCS_Y)
LT = [['', 'j', *LCS_Y]] + [['i', '0'] + ['0'] * len(LCS_Y)] + [[LCS_X[i - 1], *[str(c_[i][j]) for j in range(len(LCS_Y) + 1)]] for i in range(1, len(LCS_X) + 1)]
diag = {(i + 1, j + 1): 'green' for (i, j) in path if LCS_X[i - 1] == LCS_Y[j - 1]}
onpath = {(i + 1, j + 1): 'yellow' for (i, j) in path if LCS_X[i - 1] != LCS_Y[j - 1]}
def lcs_tab(fills=None, upto=None):
    rows = [r[:] for r in LT]
    if upto is not None:
        for r in range(2 + upto, len(rows)): rows[r] = [rows[r][0]] + [''] * (len(rows[r]) - 1)
    return Tab(180, 236, [80] * 8, 54, rows, color='blue', size=30, fills=fills)
beat(p, '''Row zero and column zero are all zeros. Row A: A matches Y at position four, so that cell is the diagonal zero plus one, which is one. The cells after it copy the one from the left.
Row B: B matches at position one, giving one, and at position five, giving the diagonal one plus one, two.''',
     lcs_tab(upto=2),
     T(0, 'match  -> diagonal + 1', x=980, y=L(1), size=32, color='green'), T(0, 'no match -> max(up, left)', x=980, y=L(2), size=32, color='red'))
beat(p, '''Continue the same way for every row. The bottom right cell gives the length of the L C S: four.''',
     lcs_tab(fills={(len(LCS_X) + 1, len(LCS_Y) + 1): 'yellow'}),
     T(0, f'LCS length = c[7, 6] = [h:{c_[-1][-1]}]', x=980, y=L(4), size=36, font='bold', color='black'))
beat(p, f'''To find the actual string, trace back from the bottom right. If the characters match, take that character and move diagonally up-left. If not, move to the bigger neighbour, up or left.
The matched cells, in green, spell B C B A from top to bottom. So one L C S is B C B A.''',
     lcs_tab(fills={**onpath, **diag}),
     T(0, 'trace back from c[7, 6]:', x=980, y=L(6), size=32, color='black'),
     T(0, 'match -> take it, go diagonally up-left', x=980, y=L(7), size=32, color='green'), T(0, 'else -> go to the bigger of up / left', x=980, y=L(8), size=32),
     T(0, f'LCS = [h:{lcs_s}]', x=980, y=L(10), size=44, font='bold', color='black'))
beat(p, '''The table has m times n cells, each filled in constant time. So L C S takes big O of m n time and space. By brute force, checking all two to the m subsequences of X, it would be exponential.''',
     T(13, 'Time = Space = [h:O(mn)]    (brute force: O(2ᵐ · n))', x=980, size=32, color='green'))

# ===================================================================================== CH 14: 0/1 KNAPSACK
p = chapter(14, 'Chapter fourteen. The zero-one knapsack, with dynamic programming.')

p = page('0/1 Knapsack with DP', 14)
beat(p, '''Now the zero-one knapsack, where each item is taken fully or not at all. Greedy fails here, so we use dynamic programming.
K i c is the best value using only the first i items, with capacity c.''',
     T(0, '0/1 knapsack: xᵢ ∈ {0, 1}  (take fully or not at all)', size=36, color='black'),
     T(1, 'K[i, c] = best value using items 1..i with capacity c', size=34))
beat(p, '''For item i, we have two choices. Skip it: the value is K i minus one, c. Or, if it fits, take it: v i plus K i minus one, c minus w i. Take the bigger one.''',
     T(3, 'K[i, c] = K[i-1, c]                                  if wᵢ > c   (does not fit)', size=33, color='black'),
     T(4, 'K[i, c] = max( K[i-1, c],  [h:vᵢ + K[i-1, c - wᵢ]] )    otherwise', size=33, color='black'),
     T(5, '                skip item i      take item i', size=28, color='grey'))
beat(p, '''Example: four items with weights two, three, four, five, and values three, four, five, six. The capacity is five.''',
     Tab(180, L(7), [220, 150, 150, 150, 150], 56, [['Item', '1', '2', '3', '4'], ['Weight', '2', '3', '4', '5'], ['Value', '3', '4', '5', '6']], color='blue', size=32),
     T(0, 'W = 5', x=1150, y=L(8), size=40, font='bold', color='red'))

p = page('0/1 Knapsack: The Table', 14)
K, best, pick = knapsack01(**K01)
KT = [['i (w, v)', *[f'c={c}' for c in range(6)]]] + [['0', *map(str, K[0])]] + [[f'{i} ({K01["w"][i - 1]}, {K01["v"][i - 1]})', *map(str, K[i])] for i in range(1, 5)]
beat(p, '''Row zero is all zeros. Row one, item one with weight two and value three: from capacity two onwards, it fits, so the value is three.
Row two, item two, weight three, value four. At capacity three: skip gives three, take gives four plus K one zero, which is four. Four wins. At capacity five: skip gives three; take gives four plus K one two, which is four plus three, seven. Seven wins.''',
     Tab(180, 236, [250] + [140] * 6, 56, KT[:4], color='blue', size=31, fills={(3, 6): 'yellow'}),
     T(0, 'K[2,5] = max(K[1,5], 4 + K[1,2]) = max(3, 4 + 3) = [h:7]', x=180, y=L(7), size=32, color='black'))
beat(p, '''Rows three and four: items three and four are heavier, and they don't beat seven at capacity five. For example, K three five is the max of seven, and five plus K two one which is five. Seven stays.
So the best value is K four five, seven.''',
     Tab(180, 236, [250] + [140] * 6, 56, KT, color='blue', size=31, fills={(5, 6): 'yellow'}),
     T(0, 'K[3,5] = max(K[2,5], 5 + K[2,1]) = max(7, 5) = 7', x=180, y=L(8), size=32, color='black'),
     T(0, f'Best value = K[4, 5] = [h:{best}]', x=180, y=L(9), size=38, font='bold', color='black'))
beat(p, f'''Which items? Trace back. K four five equals K three five, so item four is not taken. K three five equals K two five, item three not taken.
K two five, seven, is not equal to K one five, three, so item two is taken. Capacity left: five minus three, two. K one two is three, not zero, so item one is taken.
Items one and two: weight five, value seven.''',
     T(11, 'K[4,5] = K[3,5] -> skip 4.   K[3,5] = K[2,5] -> skip 3.', size=32, color='black'),
     T(12, 'K[2,5] ≠ K[1,5] -> [g:take 2], c = 5 - 3 = 2.   K[1,2] ≠ K[0,2] -> [g:take 1]', size=32, color='black'),
     T(13, f'Items {{1, 2}}: weight 2 + 3 = 5, value 3 + 4 = [h:{best}]', size=36, font='bold', color='black'))
beat(p, '''The time is big O of n times W, the number of cells. Note: this is called pseudo-polynomial, because W can be a very large number. Zero-one knapsack is actually N P hard, as we'll see in unit five.''',
     T(14, 'Time: [h:O(nW)]  (pseudo-polynomial: W can be huge; 0/1 knapsack is NP-hard)', size=31, color='green'))
