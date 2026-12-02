# ===================================================================================== CH 15: BRANCH & BOUND TSP
p = chapter(15, 'Unit three. Chapter fifteen. Branch and bound, and the travelling salesperson problem.')

p = page('Branch & Bound: The Idea', 15)
beat(p, '''Branch and bound is used for optimisation problems, where we want the minimum cost or the maximum profit. It explores a state space tree: every node is a partial solution.
Branch means: create the children of a node. Bound means: for every node, compute a lower bound, the least possible cost of any full solution below that node.''',
     T(0, '[h:Branch]: create the children of a node (extend the partial solution)', size=34, color='black'),
     T(1, '[h:Bound]: for each node, a lower bound on the cost of any solution below it', size=34, color='black'))
beat(p, '''Then two smart rules. First, always expand the live node with the smallest bound. This is called least cost, or L C, search. Second, if a node's bound is already worse than the best full solution found so far, kill it.
We never explore below it, and that's what saves time.''',
     *Bul(3, '[h:LC search]: expand the live node with the [h:smallest] bound', size=34),
     *Bul(4, '[h:Prune]: if bound ≥ best answer found so far, kill the node', size=34))
beat(p, '''Other orders exist too: FIFO branch and bound uses a queue, like breadth first search, and LIFO uses a stack. L C is usually the fastest to reach the optimum.''',
     Tab(180, L(6) - 10, [380, 500, 560], 56, [['Type', 'Next node to expand', 'Uses'], ['FIFO B&B', 'oldest live node', 'queue (BFS-like)'],
                                             ['LIFO B&B', 'newest live node', 'stack (DFS-like)'], ['LC B&B', 'smallest bound', 'priority queue (min-heap)']],
         color='blue', size=31, fills={(3, 0): 'yellow', (3, 1): 'yellow', (3, 2): 'yellow'}))

p = page('TSP: The Problem', 15)
c0, rr, cr, R0, tnodes, torder, tbest = tsp_branch_bound(TSP_C)
CM = [[fmt(v) for v in r] for r in TSP_C]
beat(p, '''The travelling salesperson problem, or T S P. A salesperson must visit every city exactly once and return to the starting city. Find the tour with the minimum total cost.
Here are five cities. The cost matrix gives the cost from city i to city j. The diagonal is infinity, because you can't travel from a city to itself.''',
     T(0, 'TSP: visit every city [h:exactly once], return to the start, [h:minimum total cost]', size=34, color='black'),
     T(2, 'cost matrix C (from row i to column j)', size=30, color='grey'),
     Tab(180, L(2) + 20, [90] + [110] * 5, 54, [['', '1', '2', '3', '4', '5']] + [[str(i + 1)] + CM[i] for i in range(5)], color='blue', size=31))
beat(p, '''Brute force checks all tours: with n cities, that's n minus one factorial tours, which explodes very quickly. Branch and bound cuts most of them away.
The bound we use is the reduced cost matrix. Let's see how it works.''',
     T(0, 'brute force: (n - 1)! tours', x=1000, y=L(4), size=34, color='red'),
     T(0, 'n = 5: 24 tours,  n = 20: 1.2 × 10¹⁷', x=1000, y=L(5), size=30),
     T(0, 'B&B bound = [h:reduced cost matrix]', x=1000, y=L(7), size=34, color='black'))

p = page('TSP: Reducing the Matrix', 15)
RM = [[str(i + 1)] + [fmt(v) for v in TSP_C[i]] + [str(rr[i])] for i in range(5)]
beat(p, f'''Every tour leaves every city exactly once. So from each row, the tour pays at least the smallest value in that row. Subtract each row's minimum from that row.
The row minimums are ten, two, two, three and four. Their sum is twenty-one.''',
     Tab(180, 236, [90] + [100] * 5 + [140], 54, [['', '1', '2', '3', '4', '5', 'row min']] + RM, color='blue', size=31,
         fills={(r + 1, 6): 'yellow' for r in range(5)}),
     T(0, f'row reduction = {" + ".join(map(str, rr))} = {sum(rr)}', x=1000, y=L(1), size=34, color='black'))
beat(p, f'''Every tour also enters every city exactly once. So after the row reduction, subtract each column's minimum. The column minimums are one, zero, three, zero, zero, which add up to four.''',
     T(0, f'column minimums = {", ".join(map(str, cr))}  ->  {sum(cr)}', x=1000, y=L(3), size=34, color='black'))
beat(p, f'''This gives the reduced matrix, where every row and every column has a zero. The total reduction, twenty-one plus four, which is twenty-five, is a lower bound: no tour can cost less than twenty-five.
So the root of our tree, city one, gets cost twenty-five.''',
     Tab(180, L(7), [90] + [100] * 5, 54, [['R', '1', '2', '3', '4', '5']] + [[str(i + 1)] + [fmt(v) for v in R0[i]] for i in range(5)], color='green', size=31),
     T(0, f'lower bound = {sum(rr)} + {sum(cr)} = [h:{c0}]', x=1000, y=L(9), size=40, font='bold', color='black'),
     T(0, 'root node (city 1): cost 25', x=1000, y=L(10), size=34, color='red'))

p = page('TSP: Cost of a Child Node', 15)
beat(p, '''Now branch. From city one, we can go to city two, three, four or five. For the edge from i to j: in the parent's reduced matrix, set row i and column j to infinity, because we've left i and entered j.
Also set the entry from j back to city one to infinity, so we don't close the tour too early. Then reduce this matrix again, and call the total reduction r.''',
     T(0, 'Child for edge i -> j (in the parent\'s reduced matrix R):', size=34, color='black'),
     *Bul(1, 'set row i and column j to ∞;  set R(j, 1) = ∞', size=32),
     *Bul(2, 'reduce the matrix again: total reduction = r', size=32),
     T(3, '[h:cost(child) = cost(parent) + R(i, j) + r]', x=220, size=40, color='black'))
beat(p, '''Let's do all four children of the root. Edge one to two: R one two is ten, and nothing more to reduce, so the cost is twenty-five plus ten plus zero, thirty-five.
Edge one to three: R is seventeen, and the new matrix reduces by eleven. Twenty-five plus seventeen plus eleven is fifty-three.
Edge one to four: R is zero, and no reduction: cost twenty-five. Edge one to five: R is one, reduction five: cost thirty-one.''',
     Tab(180, L(5), [200, 200, 200, 460], 56, [['Edge', 'R(1, j)', 'r', 'cost'], ['1 -> 2', '10', '0', '25 + 10 + 0 = 35'], ['1 -> 3', '17', '11', '25 + 17 + 11 = 53'],
                                             ['1 -> 4', '0', '0', '25 + 0 + 0 = 25'], ['1 -> 5', '1', '5', '25 + 1 + 5 = 31']], color='blue', size=31,
         fills={(3, 0): 'green', (3, 3): 'green'}))
beat(p, '''The smallest cost is twenty-five, for the edge one to four. So L C search expands that node next. The others stay alive, in case they're needed later.''',
     T(12, 'least cost = 25  ->  expand node [h:1 -> 4] next', size=38, color='black'))

p = page('TSP: State Space Tree', 15)
TPOS = {(1,): (1000, 260), (1, 2): (640, 390), (1, 3): (840, 390), (1, 4): (1100, 390), (1, 5): (1360, 390),
        (1, 4, 2): (940, 520), (1, 4, 3): (1100, 520), (1, 4, 5): (1260, 520),
        (1, 4, 2, 3): (840, 650), (1, 4, 2, 5): (1040, 650), (1, 4, 2, 5, 3): (1040, 780)}
TCOST = {tuple(q + 1 for q in nd['path']): nd['cost'] for nd in tnodes}
def tsp_node(k, col='blue', fill=None):
    x, y = TPOS[k]; return [Node((x, y), k[-1], col, r=30, size=28, fill=fill), T(0, str(TCOST[k]), x=x + 36, y=y - 18, size=26, color='red')]
def tsp_edge(a, b): (x1, y1), (x2, y2) = TPOS[a], TPOS[b]; return Ln([(x1, y1 + 30), (x2, y2 - 30)], 'black', 3)
beat(p, '''Here's the tree so far. Each circle is a city, and the red number is its cost. Root twenty-five. Children: thirty-five, fifty-three, twenty-five and thirty-one. We expand city four.''',
     *[tsp_edge((1,), k) for k in [(1, 2), (1, 3), (1, 4), (1, 5)]], *tsp_node((1,)),
     *[x for k in [(1, 2), (1, 3), (1, 5)] for x in tsp_node(k)], *tsp_node((1, 4), 'green', 'green'))
beat(p, '''From one, four, we can go to two, three or five, using the matrix of node one-four. Going to two costs twenty-eight. To three, fifty. To five, thirty-six.
The smallest live node in the whole tree is now twenty-eight: the path one, four, two.''',
     *[tsp_edge((1, 4), k) for k in [(1, 4, 2), (1, 4, 3), (1, 4, 5)]],
     *[x for k in [(1, 4, 3), (1, 4, 5)] for x in tsp_node(k)], *tsp_node((1, 4, 2), 'green', 'green'))
beat(p, '''From one, four, two: going to three costs fifty-two, and going to five costs twenty-eight. Expand twenty-eight. From one, four, two, five, only city three is left: cost twenty-eight.
That completes the tour: one, four, two, five, three, and back to one.''',
     *[tsp_edge((1, 4, 2), k) for k in [(1, 4, 2, 3), (1, 4, 2, 5)]], tsp_edge((1, 4, 2, 5), (1, 4, 2, 5, 3)),
     *tsp_node((1, 4, 2, 3)), *tsp_node((1, 4, 2, 5), 'green', 'green'), *tsp_node((1, 4, 2, 5, 3), 'green', 'green'))
beat(p, f'''Now check: every other live node costs thirty-one or more, which is more than twenty-eight, so they're all killed without exploring. The optimal tour is one, four, two, five, three, one.
Its cost from the original matrix: ten plus six plus two plus seven plus three, which is twenty-eight. It matches the bound.''',
     T(12, 'Tour: [h:1 -> 4 -> 2 -> 5 -> 3 -> 1]', size=38, font='bold', color='black'),
     T(13, f'cost = 10 + 6 + 2 + 7 + 3 = [h:{tour_cost(TSP_C, tbest[1])}]   all other live nodes (31, 35, 36, 50, 52, 53) > 28 -> killed', size=30, color='black'))

# ===================================================================================== CH 16: LOWER BOUND THEORY
p = chapter(16)

p = page('Lower Bound Theory', 16)
beat(p, '''Lower bound theory answers a different question. Not "how fast is my algorithm?", but "how fast can any algorithm ever be, for this problem?"
A lower bound L of n means every algorithm for the problem needs at least L of n steps in the worst case. If our algorithm takes exactly that much, it's optimal, and we can stop searching for a better one.''',
     T(0, 'Upper bound: what [h:my algorithm] needs.  Lower bound: what [h:every algorithm] must need.', size=33, color='black'),
     T(1, 'If algorithm time = lower bound  ->  the algorithm is [h:optimal]', size=34, color='black'))
beat(p, '''The simplest lower bounds are trivial: any algorithm must at least read its input. Finding the maximum of n numbers needs n minus one comparisons, because every number except the winner must lose at least once.''',
     T(3, 'Trivial bound: must read the input -> Ω(n).   Max of n numbers: [h:n - 1] comparisons', size=32, color='blue'))
beat(p, '''The main tools are comparison trees, also called decision trees, and adversary arguments. Let's see comparison trees first.''',
     T(5, 'Techniques: [h:comparison (decision) trees] · adversary (oracle) arguments · reductions', size=33, color='black'))

p = page('Comparison Trees: Sorting', 16)
DT = {'ab': (620, 270), 'bc': (380, 380), 'ac1': (860, 380), 'L1': (230, 500), 'ac2': (520, 500), 'L3': (720, 500), 'bc2': (1000, 500),
      'L2a': (420, 620), 'L2b': (620, 620), 'L4': (900, 620), 'L5': (1100, 620)}
def dnode(k, s, leaf=False):
    x, y = DT[k]
    return Box(x - 75, y - 28, 150, 56, s, 'green' if leaf else 'blue', size=28, fill='green' if leaf else None)
def dedge(a, b, lab):
    (x1, y1), (x2, y2) = DT[a], DT[b]
    return [Ln([(x1, y1 + 28), (x2, y2 - 28)], 'black', 3), T(0, lab, x=(x1 + x2) / 2 + (-34 if x2 < x1 else 8), y=(y1 + y2) / 2 + 6, size=24, color='red')]
beat(p, '''A comparison tree shows how an algorithm compares elements. Each inner node is one comparison, and each leaf is one final answer. To sort three elements a, b and c, here's a tree.
Compare a and b. If a is smaller, compare b and c, and so on. Every root to leaf path is one run of the algorithm.''',
     *dedge('ab', 'bc', '<'), *dedge('ab', 'ac1', '>'), *dedge('bc', 'L1', '<'), *dedge('bc', 'ac2', '>'), *dedge('ac1', 'L3', '<'), *dedge('ac1', 'bc2', '>'),
     *dedge('ac2', 'L2a', '<'), *dedge('ac2', 'L2b', '>'), *dedge('bc2', 'L4', '<'), *dedge('bc2', 'L5', '>'),
     dnode('ab', 'a : b'), dnode('bc', 'b : c'), dnode('ac1', 'a : c'), dnode('ac2', 'a : c'), dnode('bc2', 'b : c'),
     dnode('L1', 'a<b<c', True), dnode('L2a', 'a<c<b', True), dnode('L2b', 'c<a<b', True), dnode('L3', 'b<a<c', True), dnode('L4', 'b<c<a', True), dnode('L5', 'c<b<a', True))
beat(p, '''There are three factorial, which is six, possible orders, so the tree needs at least six leaves. A binary tree of height h has at most two to the h leaves.
So two to the h must be at least six, and h is at least three. The worst case needs at least three comparisons.''',
     T(0, '3! = 6 orders -> ≥ 6 leaves', x=1300, y=L(1), size=32, color='black'), T(0, 'height h: 2ʰ ≥ 6', x=1300, y=L(2), size=32, color='black'),
     T(0, '-> h ≥ log₂ 6 -> [h:h ≥ 3]', x=1300, y=L(3), size=32, color='black'))
beat(p, '''For n elements, there are n factorial leaves. So h is at least log two of n factorial, which is about n log n. That's why every comparison sort needs Omega of n log n comparisons.
Merge sort and heap sort take n log n, so they are optimal comparison sorts.''',
     T(10, 'n elements: h ≥ log₂(n!) ≈ n log₂ n - 1.44n   ->   sorting = [h:Ω(n log n)]', size=34, color='black'),
     T(11, 'merge sort, heap sort are O(n log n)  ->  [h:optimal] comparison sorts', size=34, color='green'),
     Stamp(1500, L(12), 'MOST ASKED', rot=-6))

p = page('Lower Bounds: Search & Max-Min', 16)
beat(p, '''Searching for a key in a sorted array of n elements. The comparison tree must have at least n inner nodes, one for each place where the key could be found.
A binary tree with n inner nodes has height at least log two of n plus one, rounded up. Binary search uses exactly that many comparisons, so binary search is optimal.''',
     T(0, 'Search in sorted array: tree needs ≥ n inner nodes  ->  height ≥ [h:ceil(log₂(n + 1))]', size=33, color='black'),
     T(1, 'binary search achieves it  ->  binary search is [h:optimal]', size=33, color='green'))
beat(p, '''Finding both the maximum and the minimum. The simple way scans the array twice: n minus one comparisons for the max, and n minus one for the min. Two n minus two in total.
The smart way: compare the elements in pairs, which is n by two comparisons. The bigger of each pair competes for the max, the smaller for the min. Each group needs n by two minus one more.
Total: three n by two minus two. And an adversary argument proves that no algorithm can do better.''',
     T(3, 'Max and min of n numbers:', size=34, color='red'),
     T(4, 'simple: (n - 1) + (n - 1) = 2n - 2 comparisons', x=220, size=33),
     T(5, 'pairs: n/2 pair comparisons + (n/2 - 1) for max + (n/2 - 1) for min', x=220, size=33),
     T(6, '= [h:3n/2 - 2] comparisons   (proved optimal by an adversary argument)', x=220, size=33, color='black'),
     T(7, 'e.g. n = 8:  simple 2·8 - 2 = 14,  pairs 3·8/2 - 2 = [h:10]', x=220, size=33, color='green'))
beat(p, '''What's an adversary argument? Imagine an opponent who answers each comparison in the way that forces the algorithm to do the most work, while staying consistent. If even the smartest algorithm needs k comparisons against this opponent, k is a lower bound.
One more: merging two sorted lists of size n each needs two n minus one comparisons in the worst case. The normal merge does exactly that, so it's optimal.''',
     T(9, '[h:Adversary]: an opponent answers each comparison to force the most work', size=33, color='black'),
     Tab(180, L(10) - 10, [560, 420, 460], 46, [['Problem', 'Lower bound', 'Optimal algorithm'], ['Comparison sorting', 'Ω(n log n)', 'merge sort, heap sort'],
                                              ['Search (sorted)', 'ceil(log₂(n+1))', 'binary search'], ['Max and min', '3n/2 - 2', 'pairing method'],
                                              ['Merge two lists of size n', '2n - 1', 'normal merge']], color='blue', size=28))

# ===================================================================================== CH 17: BACKTRACKING N-QUEENS
p = chapter(17)

p = page('Backtracking: The Idea', 17)
beat(p, '''Backtracking builds the solution one piece at a time. After adding each piece, it checks: can this partial solution still lead to a valid answer? If yes, go deeper. If no, undo the last piece, and try the next option. That undo step is called backtracking.''',
     T(0, 'Build the solution [h:one piece at a time]; if a piece breaks a rule, [h:undo it] and try the next', size=33, color='black'))
beat(p, '''The rules are of two kinds. Explicit constraints limit the values each piece can take, for example, each queen's column is from one to n. Implicit constraints are the relations between pieces, for example, no two queens may attack each other.''',
     *Bul(2, '[h:Explicit] constraints: allowed values of each xᵢ (e.g. column 1..n)', size=33),
     *Bul(3, '[h:Implicit] constraints: relations between the xᵢ (e.g. no two queens attack)', size=33))
beat(p, '''All the choices form a state space tree, which backtracking explores depth first. A node being expanded is called the E node. A live node can still be expanded. A dead node is one we've rejected with the bounding function, so we never go below it.''',
     *Bul(5, 'State space tree, explored [h:depth first (DFS)]', size=33),
     *Bul(6, 'live node: can still grow · E-node: being expanded now · dead node: rejected', size=33),
     *Bul(7, '[h:bounding function]: kills nodes that cannot lead to a solution', size=33))

p = page('The N-Queens Problem', 17)
beat(p, '''The N queens problem: place n queens on an n by n chessboard so that no two queens attack each other. A queen attacks along its row, its column, and both diagonals.
Since each row can have only one queen, we put queen i in row i, and only choose its column x i.''',
     T(0, 'Place n queens on an n × n board: no two in the same [h:row, column or diagonal]', size=33, color='black'),
     T(1, 'queen i goes in row i;  we choose its column xᵢ', size=33),
     *board(1300, 300, [2, 4, 1, 3]))
beat(p, '''Two queens at row j, column x j, and row k, column i, are on the same diagonal exactly when the absolute difference of the columns equals the absolute difference of the rows.
This gives the function Place k i: can queen k go in column i?''',
     T(3, 'same diagonal  ⟺  |xⱼ - i| = |j - k|', size=36, color='red'),
     Card(L(4), ['Algorithm Place(k, i)   // can queen k go in column i?', '{ for j := 1 to k - 1 do', '    if (x[j] = i) or (abs(x[j] - i) = abs(j - k))',
                 '      then return false;', '  return true; }'], w=1050, label='PSEUDOCODE'))
beat(p, '''And the backtracking algorithm: for queen k, try every column i. If Place says yes, put it there. If k is n, we have a full solution; print it. Otherwise, call N Queens for queen k plus one.
When the loop ends, the function returns, and that return is the backtrack.''',
     Card(L(10), ['Algorithm NQueens(k, n)', '{ for i := 1 to n do', '    if Place(k, i) then { x[k] := i;',
                  '      if (k = n) then write(x[1..n]);', '      else NQueens(k + 1, n); } }'], w=1050, label='PSEUDOCODE'))

p = page('4-Queens: Step by Step', 17)
BX = [180, 560, 940, 1320]
beat(p, '''Let's solve four queens. Queen one in column one. Queen two: columns one and two are attacked, so column three. Now queen three: every column is attacked. Dead end.
So backtrack: move queen two to column four.''',
     *board(BX[0], 300, [1, 3], cs=70), T(0, 'Q1 = 1, Q2 = 3', x=BX[0], y=630, size=28, color='black'), T(0, 'row 3: all attacked', x=BX[0], y=670, size=28, color='red'))
beat(p, '''With queen two in column four, queen three can go in column two. But now queen four has no safe column. Dead end again. Queen three has nothing else to try, queen two has nothing else, so we backtrack all the way to queen one.''',
     *board(BX[1], 300, [1, 4, 2], cs=70), T(0, 'Q2 = 4, Q3 = 2', x=BX[1], y=630, size=28, color='black'), T(0, 'row 4: all attacked', x=BX[1], y=670, size=28, color='red'),
     T(0, 'backtrack to Q1', x=BX[1], y=710, size=28, color='red'))
beat(p, '''Queen one moves to column two. Queen two: column four. Queen three: column one. Queen four: column three. All four are placed: a solution, two, four, one, three.''',
     *board(BX[2], 300, [2, 4, 1, 3], cs=70), T(0, 'x = (2, 4, 1, 3)', x=BX[2], y=630, size=30, font='bold', color='green'), T(0, 'solution 1', x=BX[2], y=670, size=28, color='green'))
sols4 = n_queens(4)[0]
beat(p, f'''If we continue, we find one more: three, one, four, two, the mirror image. So four queens has exactly two solutions. Eight queens has ninety-two.
In the worst case, backtracking can try up to n factorial placements, but the bounding function cuts most of the tree.''',
     *board(BX[3], 300, [3, 1, 4, 2], cs=70), T(0, 'x = (3, 1, 4, 2)', x=BX[3], y=630, size=30, font='bold', color='green'), T(0, 'solution 2 (mirror)', x=BX[3], y=670, size=28, color='green'),
     T(12, f'4-queens: {len(sols4)} solutions    8-queens: {len(n_queens(8)[0])} solutions    worst case: O(n!)', size=34, color='black'))

p = page('Backtracking vs Branch & Bound', 17)
beat(p, '''Students often mix up backtracking and branch and bound. Both search a state space tree, and both kill useless nodes. But they differ in four ways.''',
     Tab(180, 236, [380, 600, 600], 64, [['', 'Backtracking', 'Branch & bound'], ['Problem type', 'decision: find any / all solutions', 'optimisation: min or max'],
                                         ['Search order', 'depth first (DFS)', 'BFS, or least cost (LC)'], ['Kills a node when', 'it breaks a constraint', 'its bound is worse than the best'],
                                         ['Examples', 'n-queens, sum of subsets', 'TSP, 0/1 knapsack, assignment']], color='blue', size=30))
beat(p, '''Remember it like this: backtracking asks "is this still valid?" Branch and bound asks "can this still beat the best answer?"''',
     T(8, 'Backtracking: "is it still [h:valid]?"      Branch & bound: "can it still [h:beat the best]?"', size=34, color='black'),
     Stamp(1500, L(10), '5 MARKS', rot=-6))

# ===================================================================================== CH 18: NAIVE + RABIN-KARP
p = chapter(18)

p = page('String Matching: Naive Method', 18)
beat(p, '''String matching: find every place where a pattern P, of length m, occurs in a text T, of length n. We say shift s is valid if P matches T starting right after position s.
The naive algorithm tries every shift from zero to n minus m, and compares the pattern character by character.''',
     T(0, 'Text T[1..n], pattern P[1..m]. Shift s is [h:valid] if P = T[s+1 .. s+m]', size=34, color='black'),
     Card(L(1) + 10, ['Algorithm NaiveMatch(T, P)', '{ for s := 0 to n - m do', '    if P[1..m] = T[s+1 .. s+m] then print "found at shift", s; }'],
          w=1150, label='PSEUDOCODE'))
NT, NP_ = 'AABAACAADAABAABA', 'AABA'
nh, nc = naive_match(NT, NP_)
beat(p, f'''Example: text A A B A A C A A D A A B A A B A, and pattern A A B A. Slide the pattern one step at a time. It matches at shifts zero, nine and twelve.''',
     M(220, L(6), NT, size=34), *[M(220 + 20.4 * s, L(7 + k), NP_, size=34, color='green') for k, s in enumerate(nh)],
     *[T(0, f'shift {s}', x=620, y=L(7 + k), size=30, color='green') for k, s in enumerate(nh)],
     T(0, 'T =', x=150, y=L(6), size=30, color='grey'))
beat(p, '''The worst case: for text A A A A and so on, and pattern A A A B, every shift compares almost all m characters. So the naive method takes big O of n minus m plus one, times m. Roughly n times m.
It needs no preprocessing, and it's fine for short patterns.''',
     T(11, 'worst case: T = AAAA...A, P = AAAB  ->  [h:O((n - m + 1) · m)]', size=34, color='black'),
     T(12, 'no preprocessing; fine for short patterns', size=32, color='green'))

p = page('Rabin-Karp: Hashing Idea', 18)
beat(p, '''Rabin Karp uses a clever trick. Treat the pattern as a number. For a pattern of digits like three, one, four, one, five, it's the number thirty-one thousand four hundred and fifteen.
Comparing two numbers takes one step, not m steps. To keep numbers small, we work modulo a prime q, say thirteen.''',
     T(0, 'Treat P as a number:  31415.  Keep it small: p = P mod q   (q = prime, here 13)', size=34, color='black'),
     T(1, '31415 mod 13 = [h:7]', x=220, size=36, color='black'))
beat(p, '''We compute the same value, t s, for every window of m characters in the text. If t s is not equal to p, the window surely doesn't match. If t s equals p, it might match, so we check the characters to be sure.''',
     *Bul(3, 'tₛ ≠ p  ->  surely [r:no match] (skip)', size=33), *Bul(4, 'tₛ = p  ->  [h:maybe] a match -> check the characters', size=33))
beat(p, '''The key is the rolling hash. We get the next window's value from the current one in constant time: remove the leading digit, shift left by multiplying by ten, and add the new digit, all mod q.
Here h is ten to the power m minus one, mod q.''',
     T(6, 'Rolling hash:  [h:tₛ₊₁ = ( d · (tₛ - T[s+1] · h) + T[s+m+1] ) mod q],   h = dᵐ⁻¹ mod q', size=31, color='black'),
     T(7, 'd = 10 (digits), m = 5, q = 13  ->  h = 10⁴ mod 13 = 3', x=220, size=32),
     T(8, 'e.g. 23590 mod 13 = 8  ->  next window 35902:', x=220, size=32),
     T(9, '(10 · (8 - 2 · 3) + 2) mod 13 = 22 mod 13 = [h:9]   (check: 35902 mod 13 = 9)', x=220, size=32, color='black'))

p = page('Rabin-Karp: Worked Example', 18)
_, rkrows = rabin_karp(RK_T, RK_P)
win = [(s, RK_T[s:s + 5], int(RK_T[s:s + 5]) % 13) for s in range(len(RK_T) - 4)]
beat(p, '''Text: two, three, five, nine, zero, two, three, one, four, one, five, two, six, seven, three, nine, nine, two, one. Pattern: three, one, four, one, five, with p equal to seven.
Here are all fifteen windows and their values mod thirteen.''',
     T(0, f'T = {RK_T}      P = {RK_P},  p = 7', size=36, color='black'),
     Tab(180, L(1) + 10, [110] + [96] * 15, 52, [['s'] + [str(s) for s, _, _ in win], ['tₛ'] + [str(v) for _, _, v in win]], color='blue', size=28,
         fills={(1, 7): 'yellow', (1, 13): 'yellow'}))
beat(p, '''Two windows give seven. At shift six, the window is three, one, four, one, five. Check the characters: it really matches. A valid hit.
At shift twelve, the window is six, seven, three, nine, nine. Its value is also seven, but the characters are different. This is called a spurious hit, a false alarm. The character check catches it.''',
     T(6, 's = 6:  window 31415, value 7  ->  characters match  ->  [g:valid hit]', size=34, color='black'),
     T(7, 's = 12: window 67399, value 7  ->  characters differ  ->  [r:spurious hit]', size=34, color='black'))
beat(p, '''Complexity. Preprocessing takes big O of m. The expected matching time is big O of n plus m, because spurious hits are rare with a good prime. In the worst case, if every window is a hit, it's big O of n minus m plus one, times m, like the naive method.''',
     T(9, 'Preprocessing O(m) · expected [h:O(n + m)] · worst O((n - m + 1) m)', size=34, color='green'),
     T(10, 'Use a large prime q -> fewer spurious hits', size=32))

# ===================================================================================== CH 19: KMP + BOYER-MOORE
p = chapter(19)

p = page('KMP: The Prefix Function', 19)
pi = kmp_prefix(PM_P)
beat(p, '''The naive method wastes work: after a mismatch, it moves the pattern by one and forgets everything it has already matched. Knuth, Morris and Pratt fixed this. The text pointer never moves back.
After a mismatch, KMP uses a table, the prefix function pi, to know how far the pattern can safely jump.''',
     T(0, 'KMP idea: never move back in the text; on a mismatch, use the [h:prefix function π]', size=34, color='black'))
beat(p, '''Pi of q is the length of the longest proper prefix of the first q pattern characters, which is also a suffix of them. Proper means not the whole string.
For pattern A B A B C A B A B: pi of one is zero. A B: zero. A B A: the prefix A equals the suffix A, so one. A B A B: A B equals A B, so two.''',
     T(2, 'π[q] = length of the longest [h:proper prefix] of P[1..q] that is also a [h:suffix] of it', size=33, color='black'),
     Tab(180, L(4) - 10, [120] + [100] * 9, 56, [['q'] + [str(i) for i in range(1, 10)], ['P[q]'] + list(PM_P), ['π[q]'] + [str(v) for v in pi]],
         color='blue', size=31, fills={(2, 4): 'yellow'}))
beat(p, '''A B A B C: C breaks it, so zero. Then A gives one, A B two, A B A three, and A B A B four. Pi of nine is four, because A B A B is both a prefix and a suffix of the whole pattern.
Practice: the pi table for A A B A A C A A B A A is zero, one, zero, one, two, zero, one, two, three, four, five.''',
     Tab(180, L(4) - 10, [120] + [100] * 9, 56, [['q'] + [str(i) for i in range(1, 10)], ['P[q]'] + list(PM_P), ['π[q]'] + [str(v) for v in pi]],
         color='blue', size=31, fills={(2, 9): 'yellow'}),
     T(9, 'π[9] = 4:  [h:ABAB]CABAB ... ABABC[h:ABAB]', size=34, color='black'),
     T(11, 'Practice: P = AABAACAABAA  ->  π = 0, 1, 0, 1, 2, 0, 1, 2, 3, 4, 5', size=32, color='red'))

p = page('KMP Matching: Trace', 19)
kh, kc, _ = kmp_match(PM_T, PM_P); nh2, nc2 = naive_match(PM_T, PM_P)
beat(p, '''The rule: q is how many pattern characters match so far. If the next text character matches P of q plus one, increase q. If it doesn't, set q to pi of q and try again, without moving in the text.
When q reaches m, we've found a match.''',
     Card(L(0) - 10, ['q := 0;', 'for i := 1 to n do', '{ while (q > 0) and (P[q+1] != T[i]) do q := pi[q];   // jump, text stays',
                      '  if P[q+1] = T[i] then q := q + 1;', '  if q = m then { print "found at shift", i - m; q := pi[q]; } }'], w=1400, label='KMP-MATCHER'))
beat(p, '''Let's run it. Text A B A B D A B A C D A B A B C A B A B. The first four characters match, so q is four. Then D doesn't match C. Set q to pi of four, which is two: we keep A B, no need to check it again.
D doesn't match A either, so q becomes pi of two, zero. Move on.''',
     M(220, L(6), PM_T, size=34), M(220, L(7), PM_P, size=34, color='blue'),
     T(0, 'T[5] = D ≠ C, q = 4 -> q = π[4] = 2 -> D ≠ A -> q = π[2] = 0', x=220, y=L(8), size=30, color='red'))
beat(p, '''Later, at position nine, C breaks a match of three characters: q goes to pi of three, one, then to zero. Finally, starting at position eleven, all nine characters match. The pattern is found at shift ten.''',
     M(220 + 20.4 * 5, L(9), PM_P, size=34, color='blue'),
     T(0, 'T[9] = C, q = 3 -> q = π[3] = 1 -> q = π[1] = 0', x=220, y=L(10), size=30, color='red'),
     M(220 + 20.4 * 10, L(11), PM_P, size=34, color='green'), T(0, f'match at shift {kh[0]}', x=880, y=L(11), size=32, color='green'))
beat(p, f'''On this text, KMP used {kc} character comparisons, and the naive method used {nc2}. The prefix function takes big O of m, and matching takes big O of n. So KMP is big O of n plus m, even in the worst case.''',
     T(13, f'comparisons: KMP {kc} vs naive {nc2}    ·    KMP time: [h:O(n + m)] always', size=34, color='black'))

p = page('Boyer-Moore: Bad Character Rule', 19)
last, bms = bm_bad_char(BM_T, BM_P)
BT = BM_T.replace(' ', '_')
beat(p, '''Boyer Moore compares the pattern from right to left. On a mismatch, it looks at the bad character, the text character that didn't match, and slides the pattern so that the last occurrence of that character in the pattern lines up with it.
If the bad character isn't in the pattern at all, the pattern jumps completely past it.''',
     T(0, 'Compare [h:right to left]. On a mismatch at pattern index j with text char c:', size=33, color='black'),
     T(1, '[h:shift = max(1, j - last(c))]     (last(c) = -1 if c is not in P)', x=220, size=34, color='black'),
     Tab(1180, L(2) + 10, [140] * 4, 50, [['char', 'E', 'X', 'A'], ['last', '6', '1', '2']] , color='blue', size=28),
     Tab(1180, L(5) - 10, [140] * 4, 50, [['char', 'M', 'P', 'L'], ['last', '3', '4', '5']], color='blue', size=28))
beat(p, '''Text: here is a simple example. Pattern: example, indexes zero to six. At shift zero, the last pattern letter E meets S. S is not in the pattern, so jump seven.
At shift seven, E meets P. The last P in the pattern is at index four, so shift six minus four, two.''',
     M(200, L(4), BT, size=34), T(0, '(_ = space)', x=720, y=L(4), size=26, color='grey'),
     M(200, L(5), BM_P, size=34, color='blue'), T(0, 's=0: S not in P -> shift 7', x=720, y=L(5), size=28, color='red'),
     M(200 + 20.4 * 7, L(6), BM_P, size=34, color='blue'), T(0, 's=7: P, last = 4 -> shift 2', x=720, y=L(6), size=28, color='red'))
beat(p, '''At shift nine, E, L, P and M all match, but at index two, A meets I. I is not in the pattern: shift two minus minus one, three. At shift twelve, E meets X. Last X is at one, so shift five.
At shift seventeen, the whole pattern matches. Found, with only five alignments, instead of eighteen.''',
     M(200 + 20.4 * 9, L(7), BM_P, size=34, color='blue'), T(0, 's=9: I not in P -> shift 3', x=720, y=L(7), size=28, color='red'),
     M(200 + 20.4 * 12, L(8), BM_P, size=34, color='blue'), T(0, 's=12: X, last = 1 -> shift 5', x=720, y=L(8), size=28, color='red'),
     M(200 + 20.4 * 17, L(9), BM_P, size=34, color='green'), T(0, 's=17: match!', x=720, y=L(9), size=28, color='green'))
beat(p, '''The full Boyer Moore also uses a second rule, the good suffix rule, and takes the bigger of the two shifts. At shift nine, it would jump six instead of three.
Boyer Moore can be sublinear, about n by m in the best case, which makes it the fastest in practice for long patterns, like the find command in text editors. Its worst case is big O of n m.''',
     T(11, 'Full BM = max(bad character shift, [h:good suffix] shift)   (at s = 9: 6 instead of 3)', size=31, color='black'),
     T(12, 'best ≈ O(n / m) (sublinear)  ·  worst O(nm)  ·  used in text editors (Find)', size=31, color='green'))

p = page('String Matching: Summary', 19)
beat(p, '''Here's the summary table for all four string matching algorithms. This table alone can answer a five mark question.''',
     Tab(180, 236, [380, 400, 460, 420], 64, [['Algorithm', 'Preprocessing', 'Matching (worst)', 'Key idea'], ['Naive', 'none', 'O((n - m + 1) m)', 'try every shift'],
                                             ['Rabin-Karp', 'O(m)', 'O((n - m + 1) m), expected O(n)', 'rolling hash mod q'],
                                             ['KMP', 'O(m)', 'O(n)', 'prefix function π'], ['Boyer-Moore', 'O(m + |Σ|)', 'O(nm), best O(n/m)', 'right to left, bad character']],
         color='blue', size=28, fills={(3, 2): 'green'}),
     Stamp(1500, L(9), '5 MARKS', rot=-6))
beat(p, '''Which one to use? Naive for tiny inputs. Rabin Karp for searching many patterns at once, like plagiarism checks. KMP when you need a guaranteed linear time. And Boyer Moore for fast practical search in normal text.''',
     *Bul(9, 'Rabin-Karp: many patterns at once (plagiarism detection)', size=32),
     *Bul(10, 'KMP: guaranteed linear time, never moves back in the text', size=32),
     *Bul(11, 'Boyer-Moore: fastest in practice for normal text', size=32))
