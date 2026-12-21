# ===================================================================================== TOPIC 8: TREES, GRAPHS, HASHING
chapter(8, 'Topic eight. Trees, heaps, graphs and hashing. Seven of the thirteen data structure questions in 2025, and the 2026 papers repeated traversals and hashing. This is the most important part of data structures.')

p = page('Trees: BST, AVL, B-Trees and Heaps', 8)
beat(p, '''A tree is a hierarchy with one root at the top. Nodes with no children are leaves, and the height is the longest path from the root to a leaf. In a binary tree, each node has at most two children. In a binary search tree, or B S T, smaller keys go left and bigger keys go right, so an inorder traversal gives sorted order.''',
     *Bul(0, 'Tree: one root; leaves have no children; height = longest root-to-leaf path'),
     *Bul(1, 'Binary tree: at most 2 children per node'),
     *Bul(2, 'BST: left < root < right;  inorder traversal gives SORTED order'),
     T(3, 'search / insert / delete = O(h):  O(log n) balanced,  [r:O(n) skewed]', x=234, size=32, color='green'))
beat(p, '''An A V L tree is a B S T that keeps itself balanced. Every node's balance factor, left height minus right height, must be minus one, zero, or plus one. Rotations fix it after an insert or delete. B trees, B plus trees and B star trees are short, wide trees for disks and databases. A B plus tree keeps all data in the leaves and links the leaves, so range searches are fast. A B star tree keeps nodes at least two thirds full.''',
     *Bul(5, 'AVL: balance factor (left height − right height) ∈ {−1, 0, +1}; rotations LL, RR, LR, RL'),
     *Bul(6, 'B-tree: wide nodes, all leaves at the same level (for disks and databases)'),
     *Bul(7, 'B+ tree: data only in leaves, leaves linked (fast range search)   B* tree: ≥ 2/3 full'))
beat(p, '''A heap is a complete binary tree stored in an array. In a max heap, every parent is at least as big as its children, so the largest item is at the root. With one-based indexing, the parent of i is floor of i by two, the left child is two i, and the right child is two i plus one. Building a heap takes order n, and insert or delete takes log n.''',
     *Bul(9, 'Max-heap: parent ≥ children; largest at the root.  Build O(n), insert/delete O(log n)'),
     Box(180, L(10) - 40, 1500, 70, None, 'blue', fill='sky'),
     T(10, 'Array (1-indexed):  Parent(i) = ⌊i/2⌋    Left(i) = 2i    Right(i) = 2i + 1', x=210, size=33, font='bold', color='black'))
beat(p, '''And the tree formulas. A binary tree of height h, counting the root at height zero, has at most two to the h plus one, minus one nodes. Level l has at most two to the l nodes. And in any binary tree, leaves equal the nodes with two children, plus one.''',
     T(12, 'max nodes (height h) = 2ʰ⁺¹ − 1      max on level l = 2ˡ      leaves = (nodes with 2 children) + 1', size=31, color='red'),
     Stamp(1500, 120, 'TREES', rot=-6))

p = page('Graphs and Hashing: The Idea', 8)
beat(p, '''A graph is a set of vertices joined by edges. You can store it as an adjacency matrix, which takes V squared space and checks an edge in order one. Or as an adjacency list, which takes V plus E space, and is better for sparse graphs with few edges.''',
     Tab(180, L(0) - 10, [360, 560, 560], 52, [['', 'Adjacency matrix', 'Adjacency list'], ['Space', 'O(V²)', 'O(V + E)'], ['Is (u, v) an edge?', 'O(1)', 'O(degree of u)'],
                                             ['Best for', 'dense graphs', 'sparse graphs']], color='blue', size=30, fills={(0, c): 'sky' for c in range(3)}))
beat(p, '''B F S, breadth-first search, uses a queue and explores level by level, so it finds shortest paths in unweighted graphs. D F S, depth-first search, uses a stack or recursion and goes deep first. It's used for topological sort, cycle detection, strongly connected components, and mazes. Both take V plus E time with adjacency lists.''',
     Tab(180, L(5), [220, 360, 940], 52, [['', 'Uses', 'Good for'], ['BFS', 'queue', 'shortest path in UNWEIGHTED graphs, level order'],
                                        ['DFS', 'stack / recursion', 'topological sort, cycles, SCCs, mazes']], color='blue', size=30,
         fills={(0, c): 'sky' for c in range(3)}, colors={(1, 2): 'red'}),
     T(9, 'Both O(V + E) with lists.   MST: Prim, Kruskal (disjoint sets).   Dijkstra: no negative weights.', size=30, color='green'))
beat(p, '''Hashing turns a key into a slot number with a hash function. Two keys in the same slot is a collision. Chaining keeps a linked list in each slot. Open addressing finds another empty slot instead: linear probing tries the next slots one by one, and quadratic probing jumps by one, four, nine and so on. The load factor, alpha, is keys divided by slots.''',
     *Bul(11, 'Collision: two keys, same slot.   Chaining: a linked list in each slot'),
     *Bul(12, 'Open addressing: linear probing h+1, h+2, …;  quadratic h+1, h+4, h+9, …'),
     *Bul(13, 'Load factor α = n keys ÷ m slots'), Stamp(1500, 120, 'BFS vs DFS', rot=-6))

TR = {'A': (1400, 300), 'B': (1220, 450), 'C': (1580, 450), 'D': (1120, 600), 'E': (1320, 600), 'F': (1680, 600)}
p = page('PYQ 2026: Tree Traversals', 8)
beat(p, '''A 2026 question asked you to match inorder, preorder and postorder with their visit orders. Let's take this tree. A is the root. B is A's left child, with children D and E. C is A's right child, with one right child, F.''',
     *Q(0, '[2026, the idea tested]', 'Match inorder, preorder and postorder with their visit orders.')[0],
     *WEdge(TR['A'], TR['B']), *WEdge(TR['A'], TR['C']), *WEdge(TR['B'], TR['D']), *WEdge(TR['B'], TR['E']), *WEdge(TR['C'], TR['F']),
     *[Node(v, k, 'blue', r=34, size=30) for k, v in TR.items()])
beat(p, '''Preorder is root, left, right: A, then B's subtree, B D E, then C's subtree, C F. So A B D E C F. Inorder is left, root, right: D B E, then A, then C F. So D B E A C F. Postorder is left, right, root: D E B, then F C, then A last. So D E B F C A.''',
     T(4, 'Preorder (root, L, R):   A B D E C F', size=34, color='black'),
     T(5, 'Inorder (L, root, R):    D B E A C F', size=34, color='black'),
     T(6, 'Postorder (L, R, root):  D E B F C A', size=34, color='black'))
beat(p, '''A shortcut to check: preorder always starts with the root, postorder always ends with the root, and in inorder, the root sits between its left and right subtrees. And for a B S T, inorder is always sorted.''',
     T(8, 'Preorder STARTS with the root · Postorder ENDS with the root', size=32, color='red'),
     T(9, 'Inorder: root in the middle (and sorted for a BST)', size=32, color='red'), Stamp(1500, 120, 'MATCH IT', rot=-6))

p = page('PYQ 2026: Hashing with Chaining', 8)
beat(p, '''Another 2026 question. Keys are inserted into a nine-slot hash table, with h of k equals k mod nine, using chaining. What is the length of the longest chain?''',
     *Q(0, '[2026]', 'Keys are inserted into a 9-slot table with h(k) = k mod 9, using chaining. Length of the longest chain?')[0])
beat(p, '''Work out k mod nine for every key, and count how many keys land in each slot. Here, twenty-eight is three nines plus one. Nineteen is two nines plus one. And ten is one nine plus one. All three give remainder one, so slot one holds a chain of three, more than any other slot.''',
     *[x for k in range(9) for x in (Box(300, L(3) + 50 * k - 30, 90, 50, str(k), 'black', size=26, fill='sky' if k == 1 else None),)],
     Arr(390, L(4) - 5, 470, L(4) - 5, 'black'),
     *[x for i, v in enumerate(['28', '19', '10']) for x in (Box(470 + 170 * i, L(4) - 30, 110, 50, v, 'red', size=28),) +
       ((Arr(580 + 170 * i, L(4) - 5, 640 + 170 * i, L(4) - 5, 'red'),) if i < 2 else ())],
     T(4, '28 = 3×9 + 1      19 = 2×9 + 1      10 = 9 + 1', x=1060, size=30, color='blue'),
     T(5, 'all → slot 1', x=1060, size=30, color='blue'))
beat(p, '''So the answer is three. In chaining questions, don't draw the whole table. Just compute the remainders, and count the most common one.''',
     *Ans(9, 'Answer: 3', x=700),
     T(10, 'Tip: compute k mod m for each key;', x=700, size=32, color='green'),
     T(11, 'count the most common remainder.', x=700, size=32, color='green'),
     Stamp(1500, 120, 'MOD 9', rot=-6))

p = page('PYQs 2025 Q52, Q50 and Q57', 8)
beat(p, '''2025, question fifty-two: what's the worst-case time to insert into or delete from a B S T with n nodes? Order n. If the keys arrive in sorted order, one, two, three, every node goes to the right, and the tree becomes a straight line of height n minus one.''',
     T(0, '[2025 Q52]  Worst-case time to insert into / delete from a BST with n nodes?', size=31, font='bold', color='red'),
     *[Node((1450 + 70 * k, 290 + 60 * k), str(k + 1), 'blue', r=26, size=24) for k in range(4)],
     *[x for k in range(3) for x in WEdge((1450 + 70 * k, 290 + 60 * k), (1520 + 70 * k, 350 + 60 * k), r=26, width=3)],
     T(1, 'sorted input → a straight "line" tree, height n − 1', size=32, color='blue'),
     *Ans(2, 'Answer: O(n)'))
beat(p, '''Question fifty: which is not an application of D F S? Topological sort, strongly connected components, shortest distance in an unweighted graph, or maze solving? Shortest distance in an unweighted graph. That needs B F S, which reaches every vertex by the fewest edges first.''',
     T(6, '[2025 Q50]  NOT an application of DFS?  (topological sort, SCCs, shortest unweighted distance, maze)', size=30, font='bold', color='red'),
     *Ans(7, 'Answer: shortest distance in an unweighted graph (that is BFS)', w=1120))
beat(p, '''And question fifty-seven confirmed the same fact from the other side: B F S gives shortest paths in an unweighted graph. D F S may reach a vertex through a long path first.''',
     T(9, '[2025 Q57]  Which search gives shortest paths in an unweighted graph?', size=31, font='bold', color='red'),
     *Ans(10, 'Answer: BFS'), Stamp(1500, 120, 'BFS!', rot=-6))

p = page('PYQs 2025 Q55, Q58, Q59 and Q62', 8)
beat(p, '''Four more from 2025. Question fifty-five compared adjacency lists and matrices. A matrix always takes V squared space, and checks one edge in order one. A list takes V plus E space, and needs time proportional to the degree to check an edge.''',
     T(0, '[2025 Q55]  Adjacency list vs matrix: which statements are true?', size=31, font='bold', color='red'),
     T(1, 'Matrix: O(V²) space, edge check O(1).   List: O(V + E) space, edge check O(degree).', size=32, color='blue'))
beat(p, '''Question fifty-eight: which B S T procedure has a different running time? Tree successor, tree maximum, inorder tree walk, or tree minimum? The inorder walk visits every node, so it's order n. The other three just follow one path down the tree, so they're order h.''',
     T(3, '[2025 Q58]  Different running time?  (TREE-SUCCESSOR, TREE-MAXIMUM, INORDER-TREE-WALK, TREE-MINIMUM)', size=29, font='bold', color='red'),
     T(4, 'Inorder walk visits all n nodes: Θ(n). The others follow one path: O(h).', size=32, color='blue'),
     *Ans(5, 'Answer: INORDER-TREE-WALK'))
beat(p, '''Question fifty-nine: in which method are keys that hash to the same slot kept in a linked list? Chaining.''',
     T(7, '[2025 Q59]  Same-slot keys kept in a linked list?  (universal hashing, linear probing, quadratic probing, chaining)', size=29, font='bold', color='red'),
     *Ans(8, 'Answer: chaining'))
beat(p, '''And question sixty-two: for a heap stored in an array, which can't be computed from an index i? Parent of i, the heap size, left of i, or right of i? The heap size. Parent, left and right are formulas on i, but the heap size is stored separately.''',
     T(10, '[2025 Q62]  For a heap in an array, what can NOT be computed from index i?  (Parent, heap size, Left, Right)', size=29, font='bold', color='red'),
     T(11, 'Parent = ⌊i/2⌋, Left = 2i, Right = 2i + 1 are formulas; heap size is stored separately.', size=32, color='blue'),
     *Ans(12, 'Answer: heap size'), Stamp(1500, 120, '4 IN 1', rot=-6))

p = page('Practice: Linear Probing', 8)
beat(p, '''A practice question. Insert fifty, seven hundred, seventy-six, eighty-five, ninety-two, seventy-three and one oh one, into a seven-slot table, with h of k equals k mod seven, and linear probing.''',
     T(0, '[Practice]  Insert 50, 700, 76, 85, 92, 73, 101;  7 slots;  h(k) = k mod 7;  linear probing', size=32, font='bold', color='black'))
beat(p, '''Fifty mod seven is one. Seven hundred mod seven is zero. Seventy-six mod seven is six. Eighty-five also gives one, but slot one is taken, so it moves to two. Ninety-two gives one: one and two are taken, so it goes to three. Seventy-three gives three, which is taken, so four. And one oh one gives three: three and four are taken, so five.''',
     T(2, '50 → 1    700 → 0    76 → 6', size=32, color='blue'),
     T(3, '85 → 1 taken → 2         92 → 1, 2 taken → 3', size=32, color='blue'),
     T(4, '73 → 3 taken → 4         101 → 3, 4 taken → 5', size=32, color='blue'),
     Tab(180, L(6), [200] * 7, 60, [[str(k) for k in range(7)], ['700', '50', '85', '92', '73', '101', '76']], color='blue', size=32,
         fills={(0, c): 'sky' for c in range(7)}, colors={(1, 2): 'red', (1, 3): 'red', (1, 4): 'red', (1, 5): 'red'}))
beat(p, '''The red ones moved because of collisions. Notice how the keys that collided pile up in the slots right after their home slot. That's called primary clustering, and it's the main weakness of linear probing. Quadratic probing reduces it.''',
     T(10, 'Colliding keys pile up right after their home slot: [r:primary clustering]', size=32, color='black'),
     Stamp(1500, 120, 'PROBING', rot=-6))
