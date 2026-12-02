# ===================================================================================== CH 23: P, NP, NP-HARD, NP-COMPLETE
p = chapter(23, 'Unit five. Chapter twenty-three. P, N P, N P hard, N P complete, and Cook\'s theorem.')

p = page('Easy and Hard Problems', 23)
beat(p, '''So far, most of our algorithms ran in polynomial time: n, n log n, n squared, n cubed. Problems with polynomial time algorithms are called tractable, or easy.
But for some problems, like T S P, zero-one knapsack and satisfiability, the best known algorithms take exponential time, like two to the n or n factorial. These are called intractable.''',
     T(0, 'Polynomial time (n, n log n, n², n³): [g:tractable]    Exponential (2ⁿ, n!): [r:intractable]', size=32, color='black'))
beat(p, '''Here's the strange part. For these hard problems, nobody has found a polynomial algorithm, but nobody has proved that one can't exist either. The theory of N P completeness helps us understand them.''',
     Tab(180, L(2), [600, 500, 460], 58, [['Problem', 'Best known', 'Polynomial algorithm?'], ['Sorting, MST, shortest path', 'O(n log n), O(E log V)', 'yes'],
                                         ['0/1 knapsack, TSP', 'exponential', 'unknown'], ['SAT, vertex cover, clique', 'exponential', 'unknown'],
                                         ['Graph colouring, Hamiltonian cycle', 'exponential', 'unknown']], color='blue', size=30,
         colors={(1, 2): 'green', (2, 2): 'red', (3, 2): 'red', (4, 2): 'red'}))

p = page('Decision vs Optimisation Problems', 23)
beat(p, '''An optimisation problem asks for the best value. For example: what is the cheapest T S P tour? A decision problem has only a yes or no answer. For example: is there a T S P tour of cost at most k?
The theory of P and N P is built on decision problems, because yes or no answers are easy to compare.''',
     T(0, '[h:Optimisation]: find the best value     [h:Decision]: answer only YES or NO', size=34, color='black'),
     Tab(180, L(1) + 10, [380, 560, 600], 58, [['Problem', 'Optimisation version', 'Decision version'], ['TSP', 'cheapest tour?', 'tour of cost ≤ k?'],
                                             ['Vertex cover', 'smallest cover?', 'cover of size ≤ k?'], ['Clique', 'largest clique?', 'clique of size ≥ k?'],
                                             ['0/1 knapsack', 'maximum profit?', 'profit ≥ k within capacity?']], color='blue', size=30))
beat(p, '''The two are closely linked. If we can solve the optimisation version, the decision version is easy: just compare with k. And if we can answer the decision version, we can find the optimum by trying different k values, for example by binary search.
So if the decision problem is hard, the optimisation problem is at least as hard.''',
     T(10, 'optimisation solved -> decision is easy (compare with k)', size=33),
     T(11, 'decision solved -> optimum by trying k (binary search)', size=33),
     T(12, 'So: decision is hard  ->  optimisation is [h:at least as hard]', size=34, color='black'))

p = page('Non-deterministic Algorithms', 23)
beat(p, '''A deterministic algorithm has one fixed next step every time. A non-deterministic algorithm has a special power: a function called Choice of S, which magically picks the right element of the set S, if a right one exists.
It also has two more statements: Success, which ends with yes, and Failure, which ends with no.''',
     T(0, '[h:Choice(S)]: magically picks a right element of S   ·   [h:Success()]: YES   ·   [h:Failure()]: NO', size=32, color='black'))
beat(p, '''Think of it as two stages. Guess: choice makes a guess. Verify: a normal, deterministic check. For example, to search for x in an array: j equals Choice of one to n. If A of j is x, Success, else Failure. That takes constant time.''',
     Card(L(2), ['Algorithm NSearch(A, n, x)', '{ j := Choice(1, n);              // guess', '  if A[j] = x then { write(j); Success(); }   // verify',
                 '  write(0); Failure(); }'], w=1250, label='NON-DETERMINISTIC SEARCH: O(1)'))
beat(p, '''A non-deterministic algorithm says yes if some sequence of choices leads to success. Its time is the time of the shortest successful run. Real computers can't make magic choices, but this model defines the class N P.''',
     T(9, 'answer = YES if [h:some] choices lead to Success; time = shortest successful run', size=33, color='black'),
     T(10, 'Guess + Verify:  NP problems are those where a guess can be [h:verified in polynomial time]', size=33, color='green'))

p = page('The Classes P and NP', 23)
beat(p, '''P is the set of decision problems that can be solved by a deterministic algorithm in polynomial time. For example: is this array sorted? Does this graph have a spanning tree of weight at most k?
N P is the set of decision problems that can be solved by a non-deterministic algorithm in polynomial time. In simple words: if the answer is yes, there is a proof, called a certificate, that we can check in polynomial time.''',
     T(0, '[h:P]: solvable by a deterministic algorithm in polynomial time', size=35, color='black'),
     T(1, '[h:NP]: solvable by a non-deterministic algorithm in polynomial time', size=35, color='black'),
     T(2, '= a YES answer has a [h:certificate] that can be checked in polynomial time', x=260, size=32))
beat(p, '''Example: vertex cover. Finding a small cover seems hard. But if someone hands you a set of k vertices, you can check it quickly: go through every edge, and see if one end is in the set. So vertex cover is in N P.
Every problem in P is also in N P, because if we can solve it quickly, we can check it quickly. So P is a subset of N P.''',
     T(4, 'e.g. vertex cover: given a set S of k vertices, check every edge touches S -> O(V + E)', size=32),
     T(5, 'P ⊆ NP   (solving quickly -> checking quickly)', size=36, color='black'))
beat(p, '''The biggest open question in computer science: is P equal to N P? Can every problem whose answer can be checked quickly also be solved quickly? Most experts believe no, but nobody has proved it. There's a one million dollar prize for the answer.''',
     T(7, 'Open question: [h:P = NP ?]   (most believe P ≠ NP; $1,000,000 Clay prize)', size=35, color='red'))

p = page('NP-Hard and NP-Complete', 23)
beat(p, '''To compare problems, we use reductions. Problem L1 reduces to L2, written L1 is less than or equal to p L2, if there's a polynomial time function f that changes any input x of L1 into an input f of x of L2, such that x is a yes for L1 exactly when f of x is a yes for L2.
So a fast solver for L2 also solves L1. L2 is at least as hard as L1.''',
     T(0, '[h:L₁ ≤ₚ L₂]: a polynomial-time f with  x ∈ L₁ ⟺ f(x) ∈ L₂', size=36, color='black'),
     T(1, 'meaning: L₂ is [h:at least as hard] as L₁ (solve L₂ fast -> solve L₁ fast)', size=33))
beat(p, '''A problem L is N P hard if every problem in N P reduces to it. It's at least as hard as every N P problem. It doesn't even have to be in N P itself.
A problem is N P complete if it's in N P, and it's also N P hard. These are the hardest problems inside N P. If any one N P complete problem gets a polynomial algorithm, then P equals N P.''',
     T(3, '[h:NP-hard]: every NP problem reduces to L (L need not be in NP)', size=34, color='black'),
     T(4, '[h:NP-complete]: L ∈ NP  [r:and]  L is NP-hard', size=34, color='black'),
     T(5, 'one NP-complete problem in P  ->  P = NP', size=32, color='green'))
beat(p, '''Here's the picture everyone draws in exams, assuming P is not equal to N P. P sits inside N P. N P complete is the part of N P that touches N P hard. And N P hard also goes outside N P, with problems like the halting problem.''',
     Ell(260, 640, 760, 330, None, 'blue'), Ell(300, 700, 300, 210, 'P', 'green', size=40),
     Ell(780, 560, 900, 420, None, 'red'), Box(800, 690, 200, 90, 'NP-complete', 'black', size=28, fill='yellow'),
     T(0, 'NP', x=620, y=740, size=40, font='bold', color='blue'), T(0, 'NP-hard', x=1300, y=620, size=40, font='bold', color='red'),
     T(0, 'e.g. halting problem,', x=1220, y=760, size=28, color='red'), T(0, 'TSP optimisation', x=1220, y=800, size=28, color='red'),
     T(0, 'sorting, MST', x=330, y=860, size=26, color='green'), T(6, 'NP-complete examples: SAT, 3-SAT, clique, vertex cover, TSP (decision)', size=30, color='black'),
     T(0, '(if P ≠ NP)', x=180, y=626, size=26, color='grey'))

p = page("Cook's Theorem", 23)
beat(p, '''The satisfiability problem, SAT. Given a Boolean formula, usually in conjunctive normal form, an and of or clauses, is there an assignment of true and false to the variables that makes it true?
For example: x1 or not x2, and not x1 or x3, and x2 or not x3. Setting all three to true works, so the answer is yes.''',
     T(0, '[h:SAT]: is there a true/false assignment that makes a Boolean formula true?', size=34, color='black'),
     T(1, '(x₁ ∨ ¬x₂) ∧ (¬x₁ ∨ x₃) ∧ (x₂ ∨ ¬x₃)   ->   x = (T, T, T) works  ->  YES', x=220, size=33))
beat(p, '''Cook's theorem, proved by Stephen Cook in nineteen seventy-one: satisfiability is N P complete. Another way to say it: SAT is in P if and only if P equals N P.''',
     Box(180, L(3) - 10, 1500, 80, None, 'red', fill='pink'),
     T(3, "Cook's theorem (1971):  [k:SAT is NP-complete]    ⟺    SAT ∈ P  iff  P = NP", x=210, y=L(3) + 32, size=38, font='bold', color='black'))
beat(p, '''The proof idea has two parts. One: SAT is in N P. Guess an assignment, and check every clause in polynomial time.
Two: every N P problem reduces to SAT. Take any N P problem, its non-deterministic polynomial time algorithm A, and an input x. Cook showed how to build, in polynomial time, a Boolean formula that describes a run of A on x.
Its variables record what's in memory at each step. Its clauses force the right start, legal moves at every step, valid choices, and reaching Success. The formula is satisfiable exactly when A can say yes on x.''',
     T(6, 'Proof idea:', size=36, color='red'),
     *Bul(7, '1. SAT ∈ NP: guess an assignment, check all clauses in polynomial time', size=32),
     *Bul(8, '2. any NP problem L ≤ₚ SAT: build a formula Q(A, x) that describes a run of A on x', size=32),
     T(9, 'variables = memory at each step; clauses force: correct start, legal steps, valid choices, Success', x=254, size=29),
     T(10, '[h:Q is satisfiable  ⟺  A says YES on x]   and Q is built in polynomial time', x=254, size=32, color='black'))
beat(p, '''SAT was the first problem proved N P complete. After it, proving others became easy: just reduce SAT, or another known N P complete problem, to the new problem. That's the next chapter.''',
     T(12, 'SAT = the [h:first] NP-complete problem; all others are proved by reduction from it', size=33, color='green'),
     Stamp(1500, L(13), '10 MARKS', rot=-6))

# ===================================================================================== CH 24: PROVING NP-COMPLETENESS
p = chapter(24)

p = page('How to Prove NP-Complete', 24)
beat(p, '''To prove that a new problem L is N P complete, follow four steps. Step one: show L is in N P, by giving a certificate that can be checked in polynomial time.
Step two: pick a known N P complete problem, L dash. Step three: give a polynomial time function that turns any input of L dash into an input of L. Step four: prove the answer is yes for L dash exactly when it is yes for L.''',
     *[T(i, s, x=200, size=34, color='blue') for i, s in enumerate([
         '1. Show [h:L ∈ NP]: a certificate checkable in polynomial time', '2. Pick a known NP-complete problem L\'',
         '3. Reduce: polynomial-time f turning inputs of L\' into inputs of L', '4. Prove: x ∈ L\'  ⟺  f(x) ∈ L  (both directions!)'])])
beat(p, '''The direction matters, and students often get it wrong. We reduce the known hard problem to the new problem, not the other way. That shows the new problem is at least as hard.
Here's the usual chain: SAT reduces to three SAT, three SAT reduces to clique, and clique reduces to vertex cover.''',
     T(6, 'Direction: [r:known NP-complete] ≤ₚ [h:new problem]   (never the reverse!)', size=34, color='black'),
     *Flow(200, 430, ['SAT', '3-SAT', 'Clique', 'Vertex cover'], w=300, h=80, gap=90, size=34, fill='sky'))

p = page('SAT and 3-SAT', 24)
beat(p, '''Three SAT is satisfiability where every clause has exactly three literals. It's in N P: check an assignment. To show it's N P hard, we reduce SAT to three SAT, clause by clause.
A long clause is split with new variables. For example, l1 or l2 or l3 or l4 becomes: l1 or l2 or y, and not y or l3 or l4. The new pair is satisfiable exactly when the old clause is.''',
     T(0, '[h:3-SAT]: every clause has exactly 3 literals', size=36, color='black'),
     T(1, 'long clause: (l₁ ∨ l₂ ∨ l₃ ∨ l₄)  ->  (l₁ ∨ l₂ ∨ y) ∧ (¬y ∨ l₃ ∨ l₄)    (y = new variable)', x=220, size=31),
     T(2, 'short clause: (l₁ ∨ l₂)  ->  (l₁ ∨ l₂ ∨ l₂)        (l₁)  ->  (l₁ ∨ l₁ ∨ l₁)', x=220, size=31))
beat(p, '''Why does splitting work? If the original clause is true, some l is true. If it's l1 or l2, set y to false, and the second clause is true because of not y. If it's l3 or l4, set y to true.
And if all four l's are false, then y must be true for the first clause and false for the second. Impossible. So the answer is the same. The new formula grows only linearly, so three SAT is N P complete.''',
     T(4, 'l₁ or l₂ true -> y = F;   l₃ or l₄ true -> y = T;   all l false -> no y works', x=220, size=32, color='black'),
     T(5, 'same answer, size grows linearly  ->  [h:3-SAT is NP-complete]', size=34, color='black'),
     T(7, 'Note: [g:2-SAT is in P] (unit 4), but 3-SAT is NP-complete', size=33, color='green'))
beat(p, '''A clique is a set of vertices where every pair is joined by an edge. The clique problem asks: does the graph have a clique of size k? Three SAT reduces to clique.
For a formula with k clauses, make one vertex for each literal in each clause. Join two vertices if they're in different clauses and are not opposites, like x and not x. Then the formula is satisfiable exactly when the graph has a clique of size k: pick one true literal from each clause.''',
     T(9, '[h:Clique]: every pair of chosen vertices is joined. Does G have a clique of size k?', size=33, color='black'),
     T(10, '3-SAT ≤ₚ Clique: one vertex per literal per clause; join if [h:different clauses] and [h:not x, ¬x]', size=31),
     T(11, 'φ satisfiable (k clauses)  ⟺  graph has a clique of size k  ->  [h:Clique is NP-complete]', size=31, color='black'))

p = page('Vertex Cover is NP-Complete', 24)
VP = {1: (300, 330), 2: (170, 500), 3: (430, 500), 4: (620, 590), 5: (300, 690)}
GE = [(1, 2), (1, 3), (2, 3), (3, 4), (4, 5)]
CE = [(a, b) for a in range(1, 6) for b in range(a + 1, 6) if (a, b) not in GE]
def vgraph(edges, dx=0, hl=(), col='blue'):
    P = {k: (x + dx, y) for k, (x, y) in VP.items()}
    return [x for a, b in edges for x in WEdge(P[a], P[b], None, 'black', width=4)] + [Node(P[k], k, 'green' if k in hl else col, fill='green' if k in hl else None) for k in P]
beat(p, '''A vertex cover is a set of vertices that touches every edge: every edge has at least one end in the set. The decision problem: is there a vertex cover of size at most k?
Step one: vertex cover is in N P. Given a set of k vertices, check every edge in big O of V plus E time.''',
     T(0, '[h:Vertex cover]: a set S of vertices such that every edge has an end in S. Is there one of size ≤ k?', size=31, color='black'),
     T(1, 'Step 1: VC ∈ NP: given S, check |S| ≤ k and that every edge touches S: O(V + E)', size=32))
beat(p, '''Step two and three: reduce clique to vertex cover. Given a graph G and k, build the complement graph, G bar: it has an edge exactly where G does not. Ask for a vertex cover of size n minus k in G bar.
Example: G has five vertices, and a clique one, two, three of size three. G bar has the five missing edges. The vertex cover of G bar is four, five: size two, which is five minus three. Exactly the vertices outside the clique.''',
     *vgraph(GE, hl=(1, 2, 3)), *vgraph(CE, dx=820, hl=(4, 5), col='blue'),
     T(0, 'G: clique {1, 2, 3}, k = 3', x=180, y=L(10) + 10, size=30, color='green'),
     T(0, 'Ḡ (complement): cover {4, 5}, size 5 - 3 = 2', x=980, y=L(10) + 10, size=30, color='green'))
beat(p, '''Step four, the proof. If K is a clique in G, take any edge u v of G bar. It's not an edge of G, so u and v can't both be in K. So one of them is outside K: the set V minus K covers G bar.
Conversely, if S covers G bar, any two vertices outside S can't have an edge in G bar, so they're joined in G. So V minus S is a clique. Building G bar takes n squared time. So vertex cover is N P complete.''',
     T(12, '[h:G has a clique of size k  ⟺  Ḡ has a vertex cover of size n - k]', size=34, color='black'),
     T(13, 'K clique -> V - K covers Ḡ;   S covers Ḡ -> V - S is a clique in G;   Ḡ built in O(n²)', size=30),
     Stamp(1500, L(11) - 10, 'PROOF', rot=-6))

p = page('3-SAT to Vertex Cover (Direct)', 24)
beat(p, '''Some universities ask the direct reduction from three SAT to vertex cover. Here's the construction. For every variable x, make an edge between two vertices, x and not x.
For every clause, make a triangle of three vertices, one for each of its literals. Then join each triangle corner to the variable vertex with the same literal.''',
     *Bul(0, 'each variable xᵢ: an edge  (xᵢ) ---- (¬xᵢ)', size=33),
     *Bul(1, 'each clause: a [h:triangle], one corner per literal', size=33),
     *Bul(2, 'join each corner to the variable vertex with the same literal', size=33))
beat(p, '''With n variables and m clauses, ask for a vertex cover of size n plus two m. Any cover must take at least one end of each variable edge, that's n, and at least two corners of each triangle, that's two m.
If the formula is satisfiable, take the true literal of each variable, and in each triangle, leave out one corner whose literal is true. Its link edge is already covered from the variable side. And the reverse direction works too. So vertex cover is N P complete.''',
     T(4, 'n variables, m clauses  ->  ask: vertex cover of size [h:k = n + 2m]?', size=34, color='black'),
     T(5, 'variable edges need ≥ n, triangles need ≥ 2m vertices', x=220, size=32),
     T(6, 'satisfiable: take true literals + 2 corners per triangle (skip one true corner)', x=220, size=32),
     T(7, 'φ satisfiable  ⟺  cover of size n + 2m   ->  [h:VC is NP-complete]', x=220, size=33, color='black'))
beat(p, '''Related fact: a set S is an independent set, with no edges inside it, exactly when V minus S is a vertex cover. So independent set, clique and vertex cover are all N P complete, and closely connected.''',
     T(10, 'S independent set  ⟺  V - S is a vertex cover  ⟺  S is a clique in Ḡ', size=34, color='green'))

# ===================================================================================== CH 25: APPROXIMATION
p = chapter(25)

p = page('Approximation Algorithms', 25)
beat(p, '''For N P hard optimisation problems, we probably can't find the exact best answer quickly. An approximation algorithm runs in polynomial time and gives an answer that's provably close to the best.''',
     T(0, 'Approximation algorithm: [h:polynomial time] + answer [h:provably close] to the optimum', size=34, color='black'))
beat(p, '''We measure closeness by the approximation ratio. If C is our cost and C star is the optimal cost, the ratio is the maximum of C over C star, and C star over C. It's at least one, and one means optimal.
A ratio two algorithm, for a minimisation problem, never gives more than twice the optimal cost.''',
     T(2, 'ratio ρ(n):   max( C / C*,  C* / C )  ≤  ρ(n)', x=260, size=40, color='black'),
     T(3, 'C = our cost, C* = optimal cost;  ρ = 1 means optimal', x=260, size=32),
     T(4, 'e.g. ratio 2 (minimisation): C ≤ 2 · C*', x=260, size=32, color='green'))

p = page('Vertex Cover: 2-Approximation', 25)
AP = {1: (250, 690), 2: (430, 690), 3: (610, 690), 4: (790, 600), 5: (790, 810), 6: (970, 700), 7: (1150, 700)}
vca, picked = vc_approx(VC_E); vce = vc_exact(VC_N, VC_E)
def vcg(hl=(), hle=()):
    out = [x for a, b in VC_E for x in WEdge(AP[a], AP[b], None, 'grey', width=4)]
    out += [x for a, b in hle for x in WEdge(AP[a], AP[b], None, 'red', width=8)]
    return out + [Node(AP[k], k, 'green' if k in hl else 'blue', fill='green' if k in hl else None) for k in AP]
beat(p, '''The approximation algorithm for vertex cover is very short. Start with an empty cover. While edges remain: pick any edge u v, add both u and v to the cover, and delete every edge touching u or v.''',
     Card(L(0) - 10, ['C := empty;  E\' := E;', 'while E\' is not empty do', '{ pick any edge (u, v) in E\';  C := C + {u, v};',
                      '  remove every edge touching u or v from E\'; }', 'return C;'], w=1000, label='APPROX-VERTEX-COVER: O(V + E)'))
beat(p, '''Example: seven vertices. Pick edge one two: add one and two, and remove edges one two and two three. Pick edge three four: add three and four, and remove all edges touching them. Pick five six: add five and six. Edge six seven is gone too. Done.''',
     *vcg(hl=vca, hle=picked),
     T(0, f'picked edges: {", ".join(f"({a},{b})" for a, b in picked)}', x=1250, y=L(8), size=30, color='red'),
     T(0, f'C = {{{", ".join(map(str, vca))}}}, size {len(vca)}', x=1250, y=L(9), size=30, color='black'))
beat(p, f'''Our cover has six vertices. The best cover is one, three, four, six: only four vertices. Six is at most two times four, as promised.
Why is it always within two? The picked edges share no vertices. Any cover must take at least one end of each picked edge, so the optimum is at least the number of picked edges. We take both ends: exactly twice that number.''',
     T(13, f'optimal = {{{", ".join(map(str, vce))}}}, size {len(vce)}   ->   {len(vca)} ≤ 2 × {len(vce)}', size=34, color='black'),
     T(14, 'Proof: picked edges A share no vertex -> |C*| ≥ |A|;  |C| = 2|A| ≤ [h:2|C*|]', size=33, color='black'),
     Stamp(1550, L(11), 'RATIO 2', rot=-6))

p = page('Set Cover: Greedy Approximation', 25)
scg = set_cover_greedy(SC2_U, SC2_S); sce = set_cover_exact(SC2_U, SC2_S)
beat(p, '''Set cover. We have a universe U of n elements, and a family of subsets. Choose the fewest subsets whose union is all of U. It's N P hard.
The greedy algorithm: repeatedly pick the subset that covers the most elements not yet covered.''',
     T(0, '[h:Set cover]: universe U, subsets S₁ .. Sₘ; choose the [h:fewest] subsets that cover all of U', size=32, color='black'),
     T(1, 'Greedy: repeatedly pick the subset covering the [h:most uncovered] elements', size=33, color='black'))
beat(p, '''Example: U is one to six. S1 is one, two, three. S2 is four, five, six. S3 is one, two, four, five. Greedy picks S3 first, because it covers four new elements.
Then S1 and S2 each cover only one new element, three and six. Greedy needs both. Three sets in total.''',
     Tab(180, L(3), [160, 420], 56, [['Set', 'Elements']] + [[k, '{' + ', '.join(map(str, sorted(v))) + '}'] for k, v in SC2_S.items()], color='blue', size=31,
         fills={(3, 0): 'yellow', (3, 1): 'yellow'}),
     Tab(900, L(3), [160, 300, 300], 56, [['Pick', 'Set', 'New elements']] + [[str(i + 1), k, '{' + ', '.join(map(str, new)) + '}'] for i, (k, new) in enumerate(scg)],
         color='blue', size=31))
beat(p, f'''But the best answer is just S1 and S2: two sets. So greedy isn't always optimal. It's proven that greedy is within a factor of H of d of the optimum, where d is the largest set size, and H of d is one plus a half plus a third, up to one over d. This is at most the natural log of n, plus one.
Here, d is four, H of four is about two point oh eight, and three is well within two point oh eight times two.''',
     T(9, f'optimal: {", ".join(sce)} = 2 sets   ·   greedy: 3 sets', size=34, color='black'),
     T(10, 'ratio: [h:H(d) = 1 + 1/2 + ... + 1/d  ≤  ln n + 1]   (d = largest set size)', size=33, color='black'),
     T(11, 'd = 4: H(4) ≈ 2.08  ->  3 ≤ 2.08 × 2 = 4.17', size=32, color='green'))

p = page('Approximation: Summary', 25)
beat(p, '''Here's a summary of approximation results worth remembering. Vertex cover: ratio two. Set cover: the natural log of n, plus one, using greedy. T S P with the triangle inequality, where going direct is never longer than going through another city: ratio two, using a minimum spanning tree walk, and Christofides' algorithm gets one point five.
But for general T S P, no constant ratio is possible unless P equals N P.''',
     Tab(180, 236, [520, 470, 560], 62, [['Problem', 'Ratio', 'Method'], ['Vertex cover', '2', 'take both ends of picked edges'],
                                         ['Set cover', 'ln n + 1', 'greedy: most uncovered first'], ['TSP (triangle inequality)', '2  (1.5)', 'MST walk  (Christofides)'],
                                         ['General TSP', 'none possible', 'unless P = NP']], color='blue', size=30, colors={(4, 1): 'red'}))
beat(p, '''So in unit five, the big picture is: P is easy, N P is checkable, N P complete is the hardest part of N P, and for hard problems, approximation gives a guaranteed good answer in polynomial time.''',
     T(9, 'P: easy  ·  NP: checkable  ·  NP-complete: hardest in NP  ·  approximation: guaranteed good answers', size=30, color='green'))

# ===================================================================================== CH 26: REVISION
p = chapter(26, 'Chapter twenty-six. Revision, and the most asked exam questions.')

p = page('All Complexities: Units 1 & 2', 26)
beat(p, '''Here's every complexity from units one and two on one page. Pause the video and take a photo, or use the notes P D F.''',
     Tab(180, 236, [480, 280, 280, 280, 300], 50, [['Algorithm', 'Best', 'Average', 'Worst', 'Space'],
         ['Binary search', 'O(1)', 'O(log n)', 'O(log n)', 'O(1)'], ['Merge sort', 'n log n', 'n log n', 'n log n', 'O(n)'],
         ['Quick sort', 'n log n', 'n log n', 'n²', 'O(log n)'], ['Strassen', 'n^2.81', 'n^2.81', 'n^2.81', 'O(n²)'],
         ['Fractional knapsack (greedy)', 'n log n', 'n log n', 'n log n', 'O(n)'], ['Job sequencing', 'n log n', 'n²', 'n²', 'O(n)'],
         ['Optimal merge pattern', 'n log n', 'n log n', 'n log n', 'O(n)'], ['Kruskal', 'E log E', 'E log E', 'E log E', 'O(V + E)'],
         ['Prim (matrix / heap)', 'V² / E log V', 'V² / E log V', 'V² / E log V', 'O(V²)'], ['Matrix chain (DP)', 'n³', 'n³', 'n³', 'O(n²)'],
         ['LCS (DP)', 'mn', 'mn', 'mn', 'O(mn)'], ['0/1 knapsack (DP)', 'nW', 'nW', 'nW', 'O(nW)']], color='blue', size=27,
         colors={(3, 3): 'red'}))

p = page('All Complexities: Units 3, 4 & 5', 26)
beat(p, '''And here are units three, four and five. Notice which ones are exponential in the worst case: branch and bound, and backtracking. That's why we call them smart searches, not fast algorithms.''',
     Tab(180, 236, [520, 460, 640], 50, [['Algorithm / problem', 'Time', 'Note'],
         ['TSP by LC branch & bound', 'exponential worst', 'bound = reduced cost matrix'], ['N-queens (backtracking)', 'O(n!) worst', 'bounding function prunes'],
         ['Naive string matching', 'O((n - m + 1) m)', 'no preprocessing'], ['Rabin-Karp', 'expected O(n + m)', 'worst O(nm), spurious hits'],
         ['KMP', 'O(n + m)', 'prefix function π'], ['Boyer-Moore', 'O(nm) worst, O(n/m) best', 'right to left'],
         ['Hungarian method', 'O(n³)', 'assignment problem'], ['Johnson (2-machine flow shop)', 'O(n log n)', 'm ≥ 3: NP-hard'],
         ['Karger min-cut (one run)', 'O(n²)', 'success ≥ 2 / n(n-1)'], ['Random walk 2-SAT', 'expected O(n²) flips', 'Monte Carlo'],
         ['Approx vertex cover', 'O(V + E)', 'ratio 2'], ['Greedy set cover', 'polynomial', 'ratio ln n + 1']], color='blue', size=27))

p = page('Most Asked Exam Questions', 26)
QS = [('Unit 1', 'Define O, Ω, Θ with c and n₀ · solve recurrences (master theorem) · quick sort partition trace · Strassen 2×2'),
      ('Unit 2', 'Fractional knapsack · job sequencing · Kruskal and Prim with a graph · matrix chain table · LCS table · 0/1 knapsack table'),
      ('Unit 3', 'TSP by branch and bound (reduced matrix) · 4-queens state space tree · KMP prefix function · Rabin-Karp spurious hit'),
      ('Unit 4', 'Formulate assignment and QAP · Hungarian method · Las Vegas vs Monte Carlo · Karger · define the 3 flow problems'),
      ('Unit 5', 'Define P, NP, NP-hard, NP-complete + diagram · Cook\'s theorem · prove VC NP-complete · 2-approx vertex cover')]
beat(p, '''Now the most asked questions, unit by unit. Unit one: define the notations with c and n zero, solve recurrences with the master theorem, trace the quick sort partition, and Strassen for two by two matrices.
Unit two: fractional knapsack, job sequencing, Kruskal and Prim on a graph, and the three D P tables: matrix chain, L C S, and zero-one knapsack.''',
     *[x for i, (u, q) in enumerate(QS[:2]) for x in (T(2 * i, u, size=34, font='bold', color='red'), T(2 * i + 1, q, x=220, size=29, color='blue'))])
beat(p, '''Unit three: T S P by branch and bound with the reduced matrix, the four queens state space tree, the K M P prefix function, and the Rabin Karp spurious hit.
Unit four: formulate assignment and Q A P, the Hungarian method, Las Vegas versus Monte Carlo, Karger's min cut, and the definitions of the three flow problems.
Unit five: the definitions and the diagram, Cook's theorem, proving vertex cover N P complete, and the two approximation for vertex cover.''',
     *[x for i, (u, q) in enumerate(QS[2:]) for x in (T(4 + 2 * i, u, size=34, font='bold', color='red'), T(5 + 2 * i, q, x=220, size=29, color='blue'))],
     Stamp(1550, L(13), 'REVISE THESE', rot=-6))

p = page('How to Write Answers for Full Marks', 26)
beat(p, '''Finally, how to write answers for full marks. One: start with the definition, in one or two lines. Two: write the formula or the pseudocode. Three: solve the example step by step, with a table or a tree, exactly like in this video.''',
     *[T(i, s, x=200, size=34, color='blue') for i, s in enumerate([
         '1. Start with the [h:definition] (1 to 2 lines)', '2. Write the [h:formula / pseudocode]',
         '3. Solve the example [h:step by step]: table, tree or Gantt chart'])])
beat(p, '''Four: box the final answer. Five: always write the time complexity at the end, even if it isn't asked; examiners love it. And six: draw neat diagrams, like the P N P picture, the state space tree, or the comparison tree.
Practise each numerical from this video once on paper, and you'll be ready.''',
     *[T(3 + i, s, x=200, size=34, color='blue') for i, s in enumerate([
         '4. [h:Box] the final answer', '5. Always end with the [h:time complexity]', '6. Draw neat diagrams (P/NP picture, state space tree)'])],
     T(8, 'Practise every numerical from this video once on paper!', size=36, color='green'),
     Stamp(1500, L(10), 'ALL THE BEST', color='green', rot=-6, size=40))

# ===================================================================================== OUTRO
p = page('All the Best!', 0, kind='outro')
beat(p, '''That's the complete Analysis of Algorithms syllabus, all five units: notations and divide and conquer, greedy and dynamic programming, branch and bound, backtracking and string matching,
assignment and randomized algorithms, and P, N P and approximation.''')
beat(p, '''The handwritten notes from this video are in a free P D F; the link is in the description. If this helped you, share it with friends who have the exam, and subscribe to TechVibe24.
Comment below which subject you want next. All the best for your exams!''')
