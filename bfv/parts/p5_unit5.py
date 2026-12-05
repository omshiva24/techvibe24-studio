# ===================================================================================== CH 22: PHYLOGENETIC TREE BASICS
p = chapter(22, 'Unit five: phylogenetic trees. Chapter twenty-two. Phylogenetic tree basics.')

p = page('Phylogenetic Trees: Terms', 22)
beat(p, '''A phylogenetic tree shows how species, or genes, are related by evolution. The leaves, also called taxa or O T Us, are the sequences we have today. Internal nodes are their common ancestors, which we can't observe. The root is the most recent common ancestor of all of them. Branch lengths show the amount of change, often in substitutions per site.''',
     *Tree([((400, 560), (520, 420)), ((400, 560), (520, 700)), ((520, 420), (760, 360)), ((520, 420), (760, 480)), ((520, 700), (640, 640)), ((520, 700), (760, 760)),
            ((640, 640), (760, 600)), ((640, 640), (760, 680))],
           [(780, 370, 'Human', None), (780, 490, 'Chimp', None), (780, 610, 'Mouse', None), (780, 690, 'Rat', None), (780, 770, 'Chicken', None)], size=30),
     T(0, 'root', x=300, y=570, size=28, color='red'), T(0, 'internal node = ancestor', x=540, y=412, size=24, color='red'),
     T(0, 'leaves = taxa (OTUs)', x=980, y=L(3), size=31, color='black'), T(0, 'internal nodes = ancestors (HTUs)', x=980, y=L(4), size=31, color='black'),
     T(0, 'branch length = amount of change', x=980, y=L(5), size=31, color='black'), T(0, '[h:clade] = an ancestor + all its descendants', x=980, y=L(6), size=31, color='black'))
beat(p, '''Trees can be rooted, with a direction of time from the root, or unrooted, showing only relationships. Most methods produce unrooted trees; we root them with an outgroup, a species known to be more distant, like chicken here. Trees are written in Newick format: nested brackets, like this, with optional branch lengths after colons.''',
     T(11, '[h:Rooted] (direction of time) vs [h:unrooted] (relationships only).  Root with an [h:outgroup] (e.g. chicken)', size=30, color='black'),
     T(12, 'Newick format:  ((Human,Chimp),((Mouse,Rat),Chicken));     with lengths: (A:0.1,B:0.2);', size=30, color='blue'),
     Stamp(1500, L(9), 'TERMS', rot=-6))

p = page('Counting Trees: Numerical', 22)
beat(p, '''How many different trees are there? For n leaves, the number of unrooted binary trees is the double factorial of two n minus five: that's one times three times five, and so on, up to two n minus five. Rooted trees: two n minus three, double factorial. The reason: each new leaf can be added onto any existing branch.''',
     Box(180, L(0) - 10, 1500, 90, None, 'red', fill='pink'),
     T(0, '[k:unrooted: (2n - 5)!! = 1 · 3 · 5 ··· (2n - 5)]        [k:rooted: (2n - 3)!!]', x=210, y=L(0) + 30, size=34, color='black'),
     T(2, 'why: the k-th leaf can be attached to any of the (2k - 5) branches of the tree so far', size=31))
beat(p, f'''With four leaves: three unrooted trees and fifteen rooted. Five leaves: fifteen and one hundred five. Ten leaves: two million, twenty-seven thousand and twenty-five unrooted trees. And twenty leaves: about two times ten to the twenty. So we can never test every tree for large n; we need smart algorithms and heuristics.''',
     Tab(180, L(3), [200, 560, 560], 58, [['n', 'unrooted (2n-5)!!', 'rooted (2n-3)!!']] + [[n, f'{n_unrooted(n):,}', f'{n_rooted(n):,}'] for n in (3, 4, 5, 6, 10)] + [['20', '≈ 2.2 × 10²⁰', '≈ 8.2 × 10²¹']],
         color='blue', size=31, fills={(5, 1): 'yellow'}),
     T(11, 'n = 4: unrooted = 1·3 = 3;   n = 5: 1·3·5 = 15;   n = 10: 1·3·5···15 = 2,027,025', size=31, color='black'),
     T(12, 'Too many to test all -> [h:smart algorithms + heuristics]', size=32, color='green'),
     Stamp(1500, L(4), 'NUMERICAL', rot=-6))

p = page('Methods Overview', 22)
beat(p, '''There are four families of methods, and the syllabus covers them all. Distance methods first turn the alignment into a matrix of pairwise distances, then build a tree from it: UPGMA and neighbour-joining. Fast, but they throw away information. Character methods use every column of the alignment directly.''',
     Tab(180, 236, [400, 640, 480], 62, [['Family', 'Idea', 'Examples'], ['Distance', 'distance matrix -> tree', 'UPGMA, neighbour-joining'], ['Parsimony', 'fewest mutations', 'Fitch, Sankoff, branch and bound'],
                                         ['Probabilistic', 'most likely tree under a model', 'max. likelihood, Bayesian'], ['Grammar-based', 'grammars + trees for RNA', 'SCFGs, phylo-SCFGs']],
         color='blue', size=30, fills={(2, 0): 'yellow', (3, 0): 'yellow', (4, 0): 'yellow'}))
beat(p, '''Parsimony looks for the tree that needs the fewest mutations. Probabilistic methods find the tree that makes the data most likely under an evolution model. And grammar-based methods model RNA structure with grammars, combined with trees. We'll do each one with numericals.''',
     T(7, 'Parsimony, probabilistic and grammar-based = [h:character] methods (use every column)', size=32, color='black'),
     T(8, 'Distance methods: fast, but lose information when columns become one number', size=31))

# ===================================================================================== CH 23: DISTANCE METHODS
p = chapter(23, 'Chapter twenty-three. Distance methods: U P G M A and neighbour-joining.')

p = page('UPGMA: Numerical', 23)
steps = upgma(UPG_T, UPG_D)
UM = [[''] + UPG_T] + [[a] + [dget(UPG_D, a, b) for b in UPG_T] for a in UPG_T]
beat(p, '''UPGMA, the unweighted pair group method with arithmetic mean, is the simplest. Repeatedly join the two closest clusters. Place their common ancestor at height half their distance. Then the distance from the new cluster to any other cluster is the average of the distances of its members. Here's a distance matrix for five species, A to E.''',
     Tab(180, L(1) - 10, [90] * 6, 52, UM, color='black', size=28, fills={(1, 2): 'yellow', (2, 1): 'yellow'}),
     T(8, 'UPGMA: join the closest pair;  height = d / 2;  new distance = [h:average] over members', size=30, color='black'))
beat(p, f'''Step one: the smallest distance is A B, two. Join them at height one. New distances from A B: to C, the average of four and four, four. To D and E: six. Step two: now the smallest is A B with C, four, tied with D E, four. Join A B with C at height two. Step three: join D with E at height two. Step four: the two groups are six apart; join them at height three. Done.''',
     T(9, 'Step 1: min d(A,B) = 2 -> join at height 1;  d(AB, C) = (4 + 4)/2 = 4,  d(AB, D) = d(AB, E) = 6', size=29, color='black'),
     T(10, 'Step 2: min d(AB, C) = 4 -> join at height 2      Step 3: d(D, E) = 4 -> join at height 2', size=29, color='black'),
     T(11, 'Step 4: d(ABC, DE) = 6 -> join at height 3 (root)', size=29, color='black'))
X_ = lambda h: 1100 + (3 - h) * 180
beat(p, '''Here's the tree. All leaves are the same distance from the root, three. Such a tree is called ultrametric. UPGMA assumes a molecular clock: that all lineages evolve at the same rate. When that's false, UPGMA can give the wrong tree.''',
     *Tree([((X_(3), 452), (X_(2), 375)), ((X_(3), 452), (X_(2), 530)), ((X_(2), 375), (X_(1), 330)), ((X_(2), 375), (X_(0), 420)), ((X_(1), 330), (X_(0), 300)),
            ((X_(1), 330), (X_(0), 360)), ((X_(2), 530), (X_(0), 500)), ((X_(2), 530), (X_(0), 560))],
           [(X_(0) + 20, 310, 'A', None), (X_(0) + 20, 370, 'B', None), (X_(0) + 20, 430, 'C', None), (X_(0) + 20, 510, 'D', None), (X_(0) + 20, 570, 'E', None)], size=30),
     *[T(0, f'h={h}', x=X_(h) - 30, y=610, size=24, color='red') for h in (3, 2, 1, 0)],
     T(13, 'All leaves at the same height -> [h:ultrametric].  Assumes a [h:molecular clock] (equal rates)', size=31, color='black'),
     Stamp(1550, L(14) - 6, 'NUMERICAL', rot=-6))

p = page('Neighbour-Joining: Numerical', 23)
R, Q, (ni, nj), bi, bj, newd = nj_first_step(NJ_T, NJ_D)
NM = [[''] + NJ_T] + [[a] + [dget(NJ_D, a, b) for b in NJ_T] for a in NJ_T]
QM = [[''] + NJ_T] + [[a] + ['' if a == b else Q.get((a, b), Q.get((b, a))) for b in NJ_T] for a in NJ_T]
beat(p, '''Neighbour-joining, by Saitou and Nei in 1987, doesn't assume a clock. Instead of joining the closest pair, it joins the pair that minimises Q of i, j: n minus two times d i j, minus R i, minus R j, where R i is the sum of row i. Subtracting R i corrects for species that are far from everyone, because they evolve fast.''',
     Tab(180, L(1) - 10, [80] * 6 + [100], 50, [r + ([('R' if k == 0 else R[r[0]])]) for k, r in enumerate(NM)], color='black', size=27),
     Box(800, L(1) - 20, 900, 90, None, 'red', fill='pink'),
     T(0, '[k:Q(i, j) = (n - 2)·d(i, j) - Rᵢ - Rⱼ]', x=830, y=L(1) + 20, size=32, color='black'),
     T(0, 'Rᵢ = sum of row i;  n = 5:  Ra = 31, Rb = 34, ...', x=830, y=L(3) + 10, size=28, color='black'))
beat(p, f'''With n equals five: Q of a, b is three times five, minus thirty-one, minus thirty-four: minus fifty. That's the smallest Q, so we join a and b. Notice d of d, e is three, smaller than d of a, b, yet Q of d, e is only minus forty-eight. Neighbour-joining doesn't simply pick the closest pair.''',
     Tab(180, L(7) - 16, [80] * 6, 40, QM, color='blue', size=25, fills={(1, 2): 'yellow', (2, 1): 'yellow'}),
     T(0, 'Q(a, b) = 3 × 5 - 31 - 34 = [h:-50]  (smallest)', x=800, y=L(7) + 10, size=30, color='black'),
     T(0, 'Q(d, e) = 3 × 3 - 30 - 27 = -48', x=800, y=L(8) + 10, size=30, color='black'))
beat(p, f'''Branch lengths: a gets half of d a b, plus R a minus R b over two times n minus two: two point five plus minus three over six: two. b gets five minus two: three. The new node u has distance to each other species equal to half of d a k plus d b k minus d a b: to c, seven; to d, seven; to e, six. Repeating these steps gives the final tree, where every distance in the matrix is exactly the path length in the tree.''',
     T(12, f'branch a = d(a,b)/2 + (Ra - Rb)/(2(n-2)) = 2.5 + (31-34)/6 = [h:{bi:g}];   branch b = 5 - 2 = [h:{bj:g}]', size=29, color='black'),
     T(13, f'd(u, k) = (d(a,k) + d(b,k) - d(a,b)) / 2:   c = {newd["c"]:g},  d = {newd["d"]:g},  e = {newd["e"]:g}', size=29, color='black'),
     T(14, 'Final tree: ((a:2, b:3):3, c:4, (d:2, e:1):2)  — path lengths reproduce every distance (additive)', size=29, color='green'),
     Stamp(1550, L(5), 'NUMERICAL', rot=-6))

p = page('UPGMA vs Neighbour-Joining', 23)
beat(p, '''Let's compare. UPGMA assumes a molecular clock and gives a rooted, ultrametric tree. Neighbour-joining allows different rates and gives an unrooted tree, which is correct whenever the distances are additive, that is, when they fit some tree exactly. Both are fast: order n cubed. Neighbour-joining is the default for quick trees, and for guide trees in ClustalW.''',
     Tab(180, 236, [380, 560, 600], 62, [['', 'UPGMA', 'Neighbour-joining'], ['Assumes', 'molecular clock (equal rates)', 'no clock'], ['Tree', 'rooted, ultrametric', 'unrooted'],
                                         ['Joins', 'closest pair', 'pair with minimum Q'], ['Correct when', 'distances are ultrametric', 'distances are additive'], ['Time', 'O(n³) (O(n²) possible)', 'O(n³)'],
                                         ['Used for', 'teaching, clock-like data', 'quick trees, ClustalW guide trees']], color='blue', size=29),
     Stamp(1500, L(10), 'MOST ASKED', rot=-6))

# ===================================================================================== CH 24: SMALL PARSIMONY
p = chapter(24)

p = page('The Parsimony Principle', 24)
beat(p, '''Parsimony is Occam's razor for evolution: the best tree is the one that explains the data with the fewest mutations. Two problems. In the small parsimony problem, the tree is given, and we must label the ancestors to minimise the number of changes. In the large parsimony problem, we must also find the best tree. Small parsimony is easy, solved in polynomial time. Large parsimony is NP-hard.''',
     T(0, "[h:Parsimony]: the best tree needs the [h:fewest mutations] (Occam's razor)", size=34, color='black'),
     Tab(180, L(1) + 10, [400, 640, 480], 62, [['', 'Given', 'Status'], ['Small parsimony', 'tree topology; find ancestor labels', '[g:polynomial] (Fitch, Sankoff)'],
                                              ['Large parsimony', 'only the sequences; find the tree too', '[r:NP-hard] (heuristics)']], color='blue', size=30))
beat(p, '''Since columns are treated independently, we solve one column, or site, at a time, and add up. The parsimony score of a tree is the sum, over all sites, of the minimum number of changes needed.''',
     T(6, 'Sites are independent -> solve [h:one column at a time] and add:  score(T) = Σ over sites', size=32, color='black'),
     Stamp(1500, L(8), 'DEFINE', rot=-6))

p = page("Fitch's Algorithm: Numerical", 24)
fs, fc, _ = fitch(FITCH_TREE)
LV = {'A': (300, 760), 'C1': (460, 760), 'C2': (700, 760), 'G': (860, 760), 'C3': (1020, 760)}
N1, N3 = (380, 620), (940, 620); N2 = (820, 500); RT = (600, 360)
beat(p, '''Fitch's algorithm, from 1971, solves small parsimony when every change costs one. Here's a tree with five leaves, at one site: A, C, C, G and C. Bottom-up pass: each leaf's set is its own letter. For each internal node, look at the sets of its two children. If they share letters, the node gets their intersection, with no cost. If not, it gets their union, and the score goes up by one.''',
     *[Ln([RT, N1], 'black', 4), Ln([RT, N2], 'black', 4), Ln([N1, LV['A']], 'black', 4), Ln([N1, LV['C1']], 'black', 4), Ln([N2, LV['C2']], 'black', 4), Ln([N2, N3], 'black', 4),
       Ln([N3, LV['G']], 'black', 4), Ln([N3, LV['C3']], 'black', 4)],
     *[T(0, k[0], x=v[0] - 12, y=v[1] + 50, size=40, font='bold', color='blue') for k, v in LV.items()],
     T(0, 'Fitch: children share letters -> [h:intersection] (cost 0);  else [h:union] (cost +1)', size=32, color='black'))
beat(p, f'''Node one has children A and C: no common letter, so it gets the union, A C, and costs one. Node three has children G and C: union, G C, costs one. Node two has children C and G C: they share C, so intersection: just C, no cost. The root has children A C and C: intersection C. The total score is two: at least two mutations are needed at this site.''',
     T(0, '{A,C} +1', x=N1[0] - 160, y=N1[1] - 10, size=30, color='red'), T(0, '{G,C} +1', x=N3[0] + 30, y=N3[1] - 10, size=30, color='red'),
     T(0, '{C}', x=N2[0] + 30, y=N2[1] - 10, size=30, color='red'), T(0, '{C}', x=RT[0] + 20, y=RT[1] - 20, size=34, color='red'),
     T(0, f'Score = [h:{fc}] mutations', x=1200, y=L(4), size=38, color='black'))
beat(p, '''Top-down pass, to choose actual letters: give the root any letter from its set: C. For each child, if the parent's letter is in the child's set, use it; otherwise pick any letter from the child's set. Here, every internal node becomes C. The two changes are on the branches to the A leaf and to the G leaf. Fitch's algorithm takes linear time per site.''',
     T(0, 'Top-down: root = C; child takes parent\'s letter if in its set', x=1100, y=L(6), size=28, color='black'),
     T(0, '-> all ancestors = C;  changes: C->A, C->G', x=1100, y=L(7), size=28, color='black'),
     T(0, 'Time: O(n) per site', x=1100, y=L(8), size=28, color='green'),
     Stamp(1500, L(10), 'NUMERICAL', rot=-6))

p = page("Sankoff's Algorithm: Numerical", 24)
sv, snodes = sankoff(SANK_TREE)
bs = 'ACGT'
beat(p, '''Fitch counts every change as one. But transitions, A to G and C to T, happen more often than transversions. Sankoff's algorithm, from 1975, allows any cost matrix. Here: zero for no change, one for a transition, and two for a transversion. Each node stores a cost for every possible letter: the cheapest cost of its subtree if the node has that letter.''',
     Tab(180, L(1), [90] * 5, 50, [[''] + list(bs)] + [[a] + [SANK_COST[(a, b)] for b in bs] for a in bs], color='black', size=28, fills={(1, 3): 'green', (3, 1): 'green', (2, 4): 'green', (4, 2): 'green'}),
     T(0, 'cost: 0 same, [h:1 transition] (A<->G, C<->T), 2 transversion', x=700, y=L(1) + 20, size=29, color='black'),
     T(0, 'sₖ(a) = min over b ( s_left(b) + c(a, b) ) + min over b ( s_right(b) + c(a, b) )', x=700, y=L(2) + 20, size=27, color='black'),
     T(0, 'leaf: 0 for its own letter, ∞ for the others', x=700, y=L(3) + 20, size=27, color='blue'))
beat(p, f'''The tree has leaves A and G under node one, and A and C under node two. Node one, letter A: from leaf A it costs zero, and from leaf G, the transition costs one: total one. Letter C: two plus two, four. Letter G: one. Letter T: four. Node two, with A and C: A costs zero plus two, two. C costs two plus zero, two. G costs one plus two, three. T costs two plus one, three.''',
     Tab(180, L(7), [260] + [130] * 4, 52, [['node'] + list(bs), ['n1 (A, G)'] + [snodes[0][b] for b in bs], ['n2 (A, C)'] + [snodes[1][b] for b in bs], ['root'] + [snodes[2][b] for b in bs]],
         color='blue', size=29, order='row', fills={(3, 1): 'yellow'}))
beat(p, f'''Root, letter A: the cheapest from node one is A itself, one plus zero; the cheapest from node two is A, two plus zero. Total three. Doing the same for the others gives five for C, four for G, and six for T. The minimum is three, with A at the root. So the weighted parsimony score is three. Sankoff takes time order n times k squared per site, for k letters.''',
     T(12, f'root(A) = min(1+0, 4+2, 1+1, 4+2) + min(2+0, 2+2, 3+1, 3+2) = 1 + 2 = [h:3]', size=30, color='black'),
     T(13, f'Minimum = [h:{min(sv.values())}] with A at the root.   Time O(n · k²) per site', size=32, color='red'),
     Stamp(1500, L(8), 'NUMERICAL', rot=-6))

# ===================================================================================== CH 25: LARGE PARSIMONY
p = chapter(25)

p = page('The Large Parsimony Problem', 25)
beat(p, '''In large parsimony we must find the tree with the smallest parsimony score, among all possible trees. Foulds and Graham proved in 1982 that this is NP-hard. And we saw that the number of trees grows like a double factorial. So exact methods only work for small numbers of species.''',
     T(0, '[h:Large parsimony]: find the tree with minimum parsimony score.  [r:NP-hard] (Foulds & Graham, 1982)', size=31, color='black'))
beat(p, '''The options. Exhaustive search: score every tree, possible up to about ten species. Branch and bound: exact, but skips hopeless trees, up to about twenty-five species. And heuristic search: start from a good tree, for example from neighbour-joining, and keep making small rearrangements while the score improves. That's how real programs work with hundreds of species.''',
     Tab(180, L(2), [420, 640, 460], 60, [['Method', 'Idea', 'Size'], ['Exhaustive', 'score every tree', 'up to ≈ 10 taxa'], ['Branch and bound', 'exact; prune hopeless partial trees', 'up to ≈ 20-25 taxa'],
                                         ['Heuristic search', 'local moves: NNI, SPR, TBR', 'hundreds of taxa']], color='blue', size=30, fills={(3, 0): 'yellow'}),
     Stamp(1500, L(8), 'OPTIONS', rot=-6))

p = page('Large Parsimony: Numerical (4 Taxa)', 25)
lp = large_parsimony_4()
def quartet(x0, y0, l):
    (a, b), (c, d) = l
    return [Ln([(x0, y0), (x0 + 100, y0)], 'black', 4), Ln([(x0, y0), (x0 - 60, y0 - 60)], 'black', 4), Ln([(x0, y0), (x0 - 60, y0 + 60)], 'black', 4),
            Ln([(x0 + 100, y0), (x0 + 160, y0 - 60)], 'black', 4), Ln([(x0 + 100, y0), (x0 + 160, y0 + 60)], 'black', 4),
            T(0, a, x=x0 - 90, y=y0 - 62, size=30, color='blue'), T(0, b, x=x0 - 90, y=y0 + 82, size=30, color='blue'),
            T(0, c, x=x0 + 170, y=y0 - 62, size=30, color='blue'), T(0, d, x=x0 + 170, y=y0 + 82, size=30, color='blue')]
beat(p, '''With four species, there are exactly three unrooted trees: one and two together versus three and four; one and three versus two and four; and one and four versus two and three. Here are five aligned sites for the four species. Let's score each tree with Fitch, site by site.''',
     *[Seq(220, L(1) + 50 * k, f'{t}:  ' + ' '.join(s), 36, 'blue') for k, (t, s) in enumerate(LP_SEQ.items())],
     *quartet(930, 340, (('1', '2'), ('3', '4'))), *quartet(1250, 340, (('1', '3'), ('2', '4'))), *quartet(1570, 340, (('1', '4'), ('2', '3'))))
beat(p, f'''Site one: A, A, G, G. On the tree that groups one with two, a single change on the middle branch explains it: score one. On the other two trees it needs two changes. Site two is similar: one, two, two. Site three: G, G, A, C needs two on every tree. Site four: A, C, C, C needs one on every tree. Site five: all T, zero.
Totals: five for one-two versus three-four, and seven for each of the others. The best tree groups one with two, and three with four.''',
     Tab(180, L(6), [420] + [130] * 5 + [150], 54, [['tree', 's1', 's2', 's3', 's4', 's5', 'total']] + [[k] + v[0] + [v[1]] for k, v in lp.items()], color='blue', size=29,
         fills={(1, 6): 'yellow'}),
     T(11, 'Best tree: [h:(1, 2 | 3, 4)] with score 5', size=34, color='red'))
beat(p, '''Notice: sites three, four and five gave the same score on every tree, so they can't help choose. Only sites where at least two letters each appear at least twice are informative. Here, only sites one and two are informative, and both support the same tree.''',
     T(12, '[h:Informative site]: ≥ 2 letters, each in ≥ 2 taxa (sites 1 and 2).  Others score the same on every tree.', size=29, color='black'),
     Stamp(1500, L(13) + 10, 'NUMERICAL', rot=-6))

p = page('Tree Rearrangements: NNI, SPR, TBR', 25)
beat(p, '''Heuristic search moves from tree to tree by small rearrangements. The smallest is nearest neighbour interchange, NNI. Take one internal branch. It separates four subtrees, A and B on one side, C and D on the other. Swap one subtree from each side, and you get two new trees. So each internal branch gives two neighbours.''',
     *quartet(300, 380, (('A', 'B'), ('C', 'D'))), Arr(560, 380, 720, 380, 'red', 'NNI', ly=-14),
     *quartet(840, 380, (('A', 'C'), ('B', 'D'))), T(0, 'or', x=1110, y=392, size=30, color='black'), *quartet(1260, 380, (('A', 'D'), ('C', 'B'))),
     T(8, '[h:NNI]: each internal branch -> [h:2 neighbours].   Unrooted tree, n leaves: n - 3 internal branches', size=31, color='black'))
beat(p, f'''An unrooted binary tree with n leaves has n minus three internal branches. So every tree has two times n minus three NNI neighbours. For ten species: fourteen neighbours. Bigger moves search more widely. Subtree prune and regraft, SPR: cut off any subtree and reattach it to any other branch. Tree bisection and reconnection, TBR: cut the tree into two, and reconnect them by any pair of branches. TBR includes all SPR moves, which include all NNI moves.''',
     T(9, f'NNI neighbours = 2(n - 3);   n = 10:  2 × 7 = [h:{nni_neighbours(10)}]', size=33, color='black'),
     T(10, '[h:SPR]: prune a subtree, regraft it on any other branch', size=31),
     T(11, '[h:TBR]: cut into two trees, reconnect by any pair of branches        NNI ⊂ SPR ⊂ TBR', size=31),
     Stamp(1500, L(13), 'MOST ASKED', rot=-6))

p = page('Branch and Bound', 25)
beat(p, '''Branch and bound, by Hendy and Penny in 1982, finds the exact best tree without trying all of them. Start with a good upper bound: the score of a quick heuristic tree. Then build trees by adding species one at a time, in all possible places. Adding a species can never lower the parsimony score. So if a partial tree already scores at least as much as the bound, every tree grown from it will too: prune that whole branch of the search.''',
     T(0, '[h:Branch and bound] (Hendy & Penny, 1982): exact, without trying every tree', size=34, color='black'),
     *Bul(1, 'bound = score of a quick heuristic tree (e.g. from NJ)', size=31),
     *Bul(2, 'grow trees by adding taxa one at a time, in every possible position', size=31),
     *Bul(3, 'adding a taxon [h:never lowers] the score -> if partial score ≥ bound: [h:prune] all its descendants', size=31),
     *Bul(4, 'when a complete tree beats the bound, update the bound', size=31))
beat(p, '''For example, if a three-species partial tree already needs nine changes, and we know a full tree with eight, we skip all fifteen trees that grow from it with five species, and many more with ten. Branch and bound is exact and practical up to about twenty to twenty-five species.''',
     T(7, 'e.g. partial tree (3 taxa) score 9 ≥ bound 8  ->  skip all its 5-taxon trees, and so on', size=31, color='black'),
     T(8, 'Exact; practical up to ≈ 20-25 taxa', size=32, color='green'),
     Stamp(1500, L(10), 'EXACT', rot=-6))

# ===================================================================================== CH 26: PROBABILISTIC APPROACHES
p = chapter(26)

p = page('Why Probabilistic Methods?', 26)
beat(p, '''Parsimony has two problems. First, it ignores multiple hits: if a site changed from A to G and back to A, parsimony sees no change. Over long times, the true number of changes is underestimated. Second, long-branch attraction: two fast-evolving lineages pick up the same letters by chance, and parsimony wrongly groups them together. Felsenstein showed in 1978 that parsimony can be inconsistent: more data makes it more sure of the wrong tree.''',
     T(0, 'Problems with parsimony:', size=34, color='black'),
     *Bul(1, '[h:Multiple hits]: A -> G -> A looks like no change -> changes underestimated', size=31),
     *Bul(2, '[h:Long-branch attraction]: two fast lineages share letters by chance -> wrongly grouped', size=31),
     *Bul(3, 'Felsenstein (1978): parsimony can be [r:inconsistent] (more data -> more sure of the wrong tree)', size=31))
beat(p, '''Probabilistic methods fix this by using an explicit model of how sequences change over time. They give each tree and branch length a probability, so multiple hits and different rates are handled naturally.''',
     T(6, 'Fix: an explicit [h:model of substitution] over time -> probabilities for trees and branch lengths', size=32, color='green'))

p = page('Jukes-Cantor Model: Numerical', 26)
beat(p, '''The simplest model is Jukes-Cantor, from 1969: all four bases are equally common, and every change is equally likely, at rate alpha. The probability that a site is the same after time t is a quarter plus three quarters e to the minus four alpha t. As t grows, this falls to a quarter: pure chance.''',
     T(0, '[h:Jukes-Cantor (1969)]: equal base frequencies, every change equally likely', size=34, color='black'),
     T(1, 'P(same after t) = ¼ + ¾ e^(-4αt)        P(a specific different base) = ¼ - ¼ e^(-4αt)', x=220, size=31))
beat(p, '''From this, we can correct an observed proportion of differences p into the true evolutionary distance d, in substitutions per site, accounting for hidden multiple hits: d equals minus three quarters times the natural log of one minus four thirds p.''',
     Box(180, L(3) - 10, 1300, 90, None, 'red', fill='pink'),
     T(3, '[k:d = -¾ · ln(1 - 4p/3)]      (p = observed fraction of different sites)', x=210, y=L(3) + 30, size=34, color='black'))
beat(p, f'''Numerical: if p is zero point one, d is zero point one oh seven, barely more. If p is zero point three: minus three quarters times the log of zero point six, which is zero point three eight three. If p is zero point five: zero point eight two four. At zero point seven, d is two point oh three. And when p reaches zero point seven five, the log of zero is infinite: the sequences are saturated, and no distance can be measured.''',
     Tab(180, L(5), [260] + [170] * 6, 56, [['p'] + ['0.1', '0.2', '0.3', '0.5', '0.7', '0.75'], ['d (JC)'] + [f'{jc_distance(v):.3f}' for v in (.1, .2, .3, .5, .7)] + ['∞']],
         color='blue', size=31, fills={(1, 3): 'yellow'}),
     T(8, 'p = 0.3:  d = -0.75 × ln(1 - 0.4) = -0.75 × ln 0.6 = -0.75 × (-0.511) = [h:0.383]', size=31, color='black'))
beat(p, f'''Kimura's two-parameter model, from 1980, allows transitions and transversions to have different rates. With P the fraction of transitions and Q the fraction of transversions, d equals minus a half log of one minus two P minus Q, minus a quarter log of one minus two Q. For P zero point one five and Q zero point zero five: zero point two four. More general models include HKY eighty-five and the general time-reversible model, GTR.''',
     T(10, "[h:Kimura 2-parameter] (1980): d = -½ ln(1 - 2P - Q) - ¼ ln(1 - 2Q)    (P = transitions, Q = transversions)", size=29, color='black'),
     T(11, f'P = 0.15, Q = 0.05:  d = -½ ln(0.65) - ¼ ln(0.9) = 0.215 + 0.026 = [h:{k2p_distance(.15, .05):.2f}]', x=220, size=30, color='black'),
     T(12, 'More general: F81, HKY85, [h:GTR] (general time-reversible)', size=30, color='green'),
     Stamp(1500, L(6), 'NUMERICAL', rot=-6))

p = page('Maximum Likelihood Trees', 26)
beat(p, '''Maximum likelihood, introduced for DNA by Felsenstein in 1981, chooses the tree, with its branch lengths, that makes the observed alignment most probable under a substitution model. The likelihood of a tree is the probability of the data given the tree. Assuming sites evolve independently, it's the product over all sites of the probability of each site.''',
     T(0, '[h:Maximum likelihood] (Felsenstein, 1981): choose the tree T (and branch lengths) that maximises', size=32, color='black'),
     Box(180, L(1) + 10, 1500, 90, None, 'red', fill='pink'),
     T(1, '[k:L(T) = P(data | T, model) = Π over sites  P(site | T, model)]     (use log L = Σ log)', x=210, y=L(1) + 50, size=31, color='black'))
beat(p, '''For one site, we don't know the letters at the ancestors. So we must sum over every possible assignment of letters to the internal nodes. With n leaves, there are n minus one internal nodes in a rooted tree, so four to the power n minus one assignments. That's too many. Felsenstein's pruning algorithm does the sum efficiently, with dynamic programming.''',
     T(4, 'One site: sum over all letters at the [h:unknown ancestors]: 4^(n-1) combinations for n leaves', size=31, color='black'),
     T(5, "-> Felsenstein's [h:pruning algorithm] (dynamic programming, bottom-up) does it fast", size=31, color='green'),
     Tab(180, L(7), [600, 900], 56, [['Assumptions', 'Meaning'], ['sites independent', 'multiply over sites'], ['Markov process', 'future change depends only on the present letter'],
                                    ['reversible model', 'root position does not change L (unrooted trees)']], color='blue', size=29))

p = page("Felsenstein's Pruning: Numerical", 26)
Lu, Lr, Lt = pruning(); P1s, P1d, P2s, P2d = jc_p(.1, True), jc_p(.1, False), jc_p(.2, True), jc_p(.2, False)
RN, UN = (300, 520), (560, 420)
beat(p, f'''Let's compute the likelihood of one site on a small tree. The root r has two children: an internal node u, with branch length zero point one, and leaf three, with branch length zero point two. Node u has two leaf children, one and two, each with branch length zero point one. The leaves show A, A and G. We use Jukes-Cantor with t in substitutions per site: the probability of no change on a branch of length zero point one is zero point nine oh six four; of a change to one specific other base, zero point zero three one two. For length zero point two: zero point eight two four four and zero point zero five eight five.''',
     *Tree([(RN, UN), (RN, (820, 640)), (UN, (820, 360)), (UN, (820, 480))], [(840, 370, 'leaf 1: A', None), (840, 490, 'leaf 2: A', None), (840, 650, 'leaf 3: G', None)], size=30),
     T(0, 'r', x=270, y=530, size=32, color='red'), T(0, 'u', x=540, y=410, size=32, color='red'),
     T(0, '0.1', x=600, y=350, size=24, color='green'), T(0, '0.1', x=600, y=470, size=24, color='green'), T(0, '0.2', x=520, y=630, size=24, color='green'), T(0, '0.1', x=420, y=410, size=24, color='green'),
     T(0, f'JC: t = 0.1: P(same) = {P1s:.4f},  P(change to one base) = {P1d:.4f}', x=1080, y=L(3), size=27, color='black'),
     T(0, f'      t = 0.2: P(same) = {P2s:.4f},  P(change to one base) = {P2d:.4f}', x=1080, y=L(4), size=27, color='black'))
beat(p, f'''Bottom-up. At node u, for each letter a, multiply the chance of getting A at leaf one and A at leaf two. For a equals A: zero point nine oh six four squared: zero point eight two one five. For C, G or T: zero point zero three one two squared: about zero point zero zero one.
At the root, for each letter a: sum over u's letter b of P of b given a, times L u of b; then multiply by the chance of G at leaf three. For a equals A: about zero point seven four five, times zero point zero five eight five: zero point zero four three six. For a equals G: zero point zero two six six times zero point eight two four four: zero point zero two one nine.''',
     Tab(180, L(9) - 10, [260] + [180] * 4, 52, [['', 'A', 'C', 'G', 'T'], ['L_u(a)'] + [f'{Lu[b]:.5f}' for b in 'ACGT'], ['L_r(a)'] + [f'{Lr[b]:.5f}' for b in 'ACGT']],
         color='blue', size=28, fills={(2, 1): 'yellow', (2, 3): 'yellow'}),
     T(0, 'L_u(a) = P(A|a,0.1) · P(A|a,0.1)', x=1220, y=L(9) + 20, size=26, color='black'),
     T(0, 'L_r(a) = [Σ_b P(b|a,0.1) L_u(b)] · P(G|a,0.2)', x=1220, y=L(10) + 20, size=26, color='black'))
beat(p, f'''Finally, the likelihood is the sum over root letters of a quarter, the base frequency, times L r of a: zero point zero one seven two. Repeat for every site and multiply, or add the logs. Pruning takes time proportional to the number of nodes times sixteen per site, instead of four to the power n.''',
     T(13, f'L = Σₐ ¼ · L_r(a) = ¼ × ({Lr["A"]:.4f} + {Lr["C"]:.4f} + {Lr["G"]:.4f} + {Lr["T"]:.4f}) = [h:{Lt:.4f}]', size=31, color='red'),
     T(14, 'Time per site: O(n · 4²) instead of 4^(n-1)', size=30, color='green'),
     Stamp(1550, L(6), 'NUMERICAL', rot=-6))

p = page('Bootstrap & Bayesian Methods', 26)
beat(p, '''How confident are we in each branch of a tree? The bootstrap, by Felsenstein in 1985: make a new alignment of the same length by sampling columns at random, with replacement. Build a tree from it. Repeat a hundred to a thousand times. The bootstrap support of a branch is the percentage of these trees that contain it. Above about seventy percent is considered good support.''',
     T(0, '[h:Bootstrap] (Felsenstein, 1985): resample columns [h:with replacement] -> rebuild the tree; repeat 100-1000×', size=31, color='black'),
     T(1, 'support of a branch = % of bootstrap trees containing it;  > 70% = good support', x=220, size=31))
beat(p, '''Bayesian methods compute the posterior probability of a tree: proportional to the likelihood times a prior. There are far too many trees to sum over, so we sample trees with Markov chain Monte Carlo, MCMC, which wanders through tree space, spending time in each tree in proportion to its posterior. The fraction of samples containing a branch is its posterior probability. Tools: MrBayes and BEAST.''',
     T(3, '[h:Bayesian]:  P(T | D) ∝ P(D | T) · P(T)    (likelihood × prior)', size=33, color='black'),
     T(4, 'sample trees with [h:MCMC]; % of samples with a branch = its posterior probability', x=220, size=31),
     Tab(180, L(6), [440, 1080], 56, [['Software', 'Method'], ['PHYLIP', 'distance, parsimony, ML (classic package)'], ['MEGA', 'easy GUI: NJ, ML, parsimony'],
                                     ['RAxML, IQ-TREE', 'fast maximum likelihood'], ['MrBayes, BEAST', 'Bayesian (MCMC)']], color='blue', size=29),
     Stamp(1500, L(12), 'SHORT NOTES', rot=-6))

# ===================================================================================== CH 27: GRAMMAR-BASED APPROACHES
p = chapter(27)

p = page('Formal Grammars & the Chomsky Hierarchy', 27)
beat(p, '''A formal grammar generates strings using rewriting rules, called productions. It has nonterminal symbols, like S, which get rewritten; terminal symbols, the actual letters; and a start symbol. For example, S goes to a S u, or S goes to c S g, or S goes to nothing. This grammar generates strings like a c g u, where the first and last letters always pair up.''',
     T(0, 'Grammar = nonterminals (S, W) + terminals (a, c, g, u) + productions + start symbol', size=32, color='black'),
     T(1, 'e.g.  S -> aSu | cSg | ε      S => aSu => acSgu => acgu   (ends pair up!)', x=220, size=31, color='blue'))
beat(p, '''Chomsky arranged grammars in a hierarchy, by how powerful their rules are. Regular grammars, with rules like W goes to a W, can only remember a fixed amount: they're equivalent to HMMs. Context-free grammars, with rules like S goes to a S b, can create nested pairs: perfect for RNA base pairs. Context-sensitive grammars can handle crossing pairs, like pseudoknots, but are much slower. And unrestricted grammars are as powerful as Turing machines.''',
     Tab(180, L(3), [380, 360, 400, 400], 60, [['Grammar', 'Rule form', 'Machine / model', 'Biology'], ['Regular', 'W -> aW', 'finite automaton = [h:HMM]', 'genes, profiles'],
                                              ['Context-free', 'W -> β (any string)', 'pushdown automaton = [h:SCFG]', 'nested RNA pairs'], ['Context-sensitive', 'αWγ -> αβγ', 'linear bounded automaton', 'pseudoknots'],
                                              ['Unrestricted', 'α -> β', 'Turing machine', '-']], color='blue', size=29, fills={(2, 0): 'yellow'}),
     T(10, 'Each level contains the one above it:  regular ⊂ context-free ⊂ context-sensitive ⊂ unrestricted', size=30, color='green'),
     Stamp(1500, L(12), 'MOST ASKED', rot=-6))

p = page('RNA Secondary Structure', 27)
beat(p, '''Why do we need grammars? Because of RNA. A single RNA strand folds back on itself, forming base pairs: G with C, A with U, and also G with U, the wobble pair. These form stems and hairpin loops. The pairs are nested, like brackets: an inner pair sits completely inside an outer pair. That's exactly what context-free grammars can generate, and what HMMs can't, because HMMs can't remember long-range pairs.''',
     T(0, 'RNA pairs: [h:G-C], [h:A-U], and wobble [h:G-U].   Stems + loops.   Pairs are [h:nested] like brackets', size=31, color='black'),
     *[T(0, ch, x=360 + 70 * k, y=600, size=40, font='bold', color='blue') for k, ch in enumerate('GGGAAAUCC')],
     *[Arr(372 + 70 * a, 560, 372 + 70 * b, 560, 'red', head=False, curve=-(b - a) * 32) for a, b in ((0, 8), (1, 7), (2, 6))],
     T(0, 'dot-bracket:  ( ( ( . . . ) ) )', x=360, y=680, size=34, color='black'),
     T(0, 'nested pairs = brackets', x=1100, y=L(5), size=31, color='black'), T(0, '-> context-free grammar', x=1100, y=L(6), size=31, color='red'),
     T(0, 'HMMs cannot remember', x=1100, y=L(7), size=31, color='black'), T(0, 'long-range pairs', x=1100, y=L(8), size=31, color='black'))
beat(p, '''A simple RNA grammar: S goes to a S u, u S a, g S c, c S g, g S u, or u S g, for a pair. S goes to a S, or c S, and so on, for an unpaired base. S goes to S S, for two structures side by side. And S goes to nothing, to stop. Every parse tree of a sequence is one possible structure.''',
     Code(L(11), ['S -> aSu | uSa | gSc | cSg | gSu | uSg      (pairs)', 'S -> aS | cS | gS | uS                       (unpaired base)', 'S -> SS | ε                                  (branch, stop)'],
          label='RNA grammar', w=1200, size=27),
     T(0, 'each parse tree = one structure', x=1420, y=L(12) + 20, size=27, color='green'))

p = page('Nussinov Algorithm: Numerical', 27)
g, npairs, db = nussinov(NUS)
NT = [[''] + list(NUS)] + [[NUS[i]] + [('' if j < i else g[i][j]) for j in range(len(NUS))] for i in range(len(NUS))]
beat(p, '''The Nussinov algorithm, from 1978, finds the structure with the most base pairs, using dynamic programming over intervals. gamma of i, j is the maximum number of pairs in the piece from i to j. Four cases: i is unpaired; j is unpaired; i pairs with j, adding one; or the piece splits into two independent parts at some k. Here we also require a hairpin loop of at least three bases.''',
     Box(180, L(0) - 10, 1520, 200, None, 'red', fill='pink'),
     T(0, 'γ(i, j) = max { γ(i+1, j),   γ(i, j-1),   γ(i+1, j-1) + 1 if i, j can pair,   max_k [ γ(i, k) + γ(k+1, j) ] }', x=210, y=L(0) + 30, size=27, color='black'),
     T(1, 'pairs: GC, AU, GU.   Hairpin loop ≥ 3 bases (γ = 0 when j - i ≤ 3).   Fill by increasing length.', x=210, y=L(1) + 30, size=27, color='black'),
     T(2, 'Time [h:O(L³)], space O(L²)', x=210, y=L(2) + 30, size=28, color='black'))
beat(p, f'''For G G G A A A U C C: the short pieces are all zero, because of the loop rule. G three to U seven can pair, a G U wobble, with three A's in the loop: one. G two to C eight: it pairs, and the inside G three to U seven already has one: two. And G one to C nine: pairs, plus the inside two: three. So the maximum is three pairs.''',
     Tab(180, L(4) + 10, [66] * 10, 50, NT, color='black', size=27, fills={**{(r, 0): 'grey' for r in range(1, 10)}, (1, 9): 'yellow', (2, 8): 'yellow', (3, 7): 'yellow'}),
     T(0, f'γ(1, 9) = [h:{g[0][-1]}] pairs', x=920, y=L(5), size=34, color='red'))
beat(p, f'''Tracing back gives pairs one with nine, two with eight, and three with seven, around a loop of three A's. In dot-bracket notation: three open brackets, three dots, three close brackets. This is a stem of three pairs closing a hairpin loop. Real tools, like Zuker's mfold and RNAfold, minimise free energy instead of just counting pairs, but use the same kind of interval dynamic programming.''',
     T(0, f'pairs: {", ".join(f"({a},{b})" for a, b in npairs)}', x=920, y=L(7), size=31, color='black'),
     Seq(940, L(8) + 10, NUS, 40, 'blue'), Seq(940, L(9) + 14, db, 40, 'red'),
     T(0, 'stem of 3 pairs + hairpin loop (AAA)', x=920, y=L(10) + 20, size=29, color='green'),
     T(0, 'Real tools (mfold, RNAfold): minimise free energy', x=920, y=L(12), size=28, color='black'),
     Stamp(1550, L(13), 'NUMERICAL', rot=-6))

p = page('Stochastic Context-Free Grammars', 27)
pa = SCFG['aSu'] * SCFG['cSg'] * SCFG['e']
beat(p, '''A stochastic context-free grammar, or SCFG, attaches a probability to each rule, so that all the rules for one nonterminal add up to one. The probability of a parse is the product of the probabilities of the rules used. Here's a tiny grammar: S goes to a S u with zero point two five, c S g zero point two five, g S c zero point two, u S a zero point two, and nothing, zero point one.''',
     T(0, '[h:SCFG]: each rule has a probability; rules for one nonterminal sum to 1', size=34, color='black'),
     T(1, 'S -> aSu (0.25) | cSg (0.25) | gSc (0.2) | uSa (0.2) | ε (0.1)      sum = 1', x=220, size=31, color='blue'))
beat(p, f'''The probability of generating a c g u: S goes to a S u, zero point two five. Then that S goes to c S g, zero point two five. Then S goes to nothing, zero point one. Multiply: zero point zero zero six two five.''',
     T(3, 'S => aSu => acSgu => acgu', x=220, size=32, color='black'),
     T(4, f'P(acgu) = 0.25 × 0.25 × 0.1 = [h:{pa:.5f}]', x=220, size=34, color='black'))
beat(p, '''SCFGs have algorithms that mirror HMMs exactly. The inside algorithm is like forward: the total probability. The outside algorithm is like backward. CYK is like Viterbi: the most likely parse, which is the predicted structure. And inside-outside is like Baum-Welch, for training. The cost is higher: order L cubed instead of L, because pairs can span any distance.''',
     Tab(180, L(6), [440, 500, 580], 58, [['Task', 'HMM (regular)', 'SCFG (context-free)'], ['total probability', 'forward', '[h:inside]'], ['best path / parse', 'Viterbi', '[h:CYK]'],
                                         ['training', 'Baum-Welch', 'inside-outside'], ['time', 'O(N² L)', 'O(L³ M³)']], color='blue', size=30),
     T(12, 'L = sequence length, N, M = number of states / nonterminals', size=28, color='grey'),
     Stamp(1500, L(12), 'COMPARE', rot=-6))

p = page('Covariance Models & Phylo-Grammars', 27)
beat(p, '''Just as profile HMMs model protein families, covariance models, by Eddy and Durbin in 1994, are profile SCFGs for RNA families. They model both the sequence and the conserved base pairs. The Rfam database holds thousands of RNA families as covariance models, and the Infernal software searches with them.''',
     T(0, '[h:Covariance models] (Eddy & Durbin, 1994) = profile SCFGs for RNA families.   Rfam + Infernal', size=31, color='black'))
beat(p, '''The key evidence for an RNA structure is covariation, which is where evolution and grammars meet. If position five pairs with position twenty, then when one changes, the other changes too, to keep the pair. A G C pair in one species becomes an A U pair in another. These compensatory mutations show the pair is real.''',
     T(2, '[h:Covariation] / compensatory mutations: when one side of a pair changes, the other follows', size=32, color='black'),
     Seq(260, L(3) + 20, 'species 1:  ..G..........C..', 34, 'blue'), Seq(260, L(4) + 26, 'species 2:  ..A..........U..', 34, 'red'),
     T(0, 'G-C -> A-U: both sides changed -> the pair is real', x=1000, y=L(4), size=30, color='green'))
beat(p, '''Phylogenetic SCFGs combine the two ideas of this unit: a grammar for the structure, and a tree for the evolution. In Pfold, by Knudsen and Hein, each unpaired column of an RNA alignment evolves along the tree with a four-state substitution model, and each paired column evolves with a sixteen-state model of base pairs. The grammar decides which columns pair. EvoFold, used to find new RNA genes in the human genome, works the same way. This is the grammar-based approach to phylogenetic analysis.''',
     T(6, '[h:Phylo-SCFGs] (Pfold: Knudsen & Hein; EvoFold) = grammar for structure + [h:tree] for evolution', size=31, color='black'),
     *Bul(7, 'unpaired column: 4-state substitution model along the tree', size=30), *Bul(8, 'paired columns: 16-state model of base pairs along the tree', size=30),
     *Bul(9, 'the grammar decides which columns pair;  used to find new RNA genes', size=30),
     Stamp(1500, L(11), 'GRAMMAR + TREE', rot=-6))
