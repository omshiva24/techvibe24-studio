# ===================================================================================== UNIT V: PARALLEL PROGRAM DEVELOPMENT
# ---------------------------------------------------------------- Topic 18
chapter(18, 'Unit five: parallel program development. Topic eighteen: the n-body solver case study.')

p = page('The n-Body Problem', 18)
beat(p, '''The n-body problem: we have n particles, like stars or planets, each with a mass, a position and a velocity. Every particle pulls every other particle by gravity. We want to find where all particles will be after some time. We can't solve it with one formula, so we move time forward in small steps, delta t, and at every step we compute the forces, then update the velocities and positions.''',
     S(0, 'n particles (stars, planets): mass, position s, velocity v', color='black'),
     T(1, 'Goal: positions and velocities after time T, by small time steps Δt', size=33, color='blue'),
     T(2, 'Force on q from k:  f_qk = - G m_q m_k (s_q - s_k) / |s_q - s_k|³', size=33, font='mono', color='black'),
     T(3, 'Total force on q = sum of f_qk over all k ≠ q', size=33, color='blue'))
beat(p, '''So the serial program has two loops inside each time step. First, compute the total force on every particle. Second, for every particle, acceleration is force divided by mass, then velocity changes by acceleration times delta t, and position changes by velocity times delta t. Computing the forces is the expensive part, so that's what we parallelize.''',
     *Code(L(5) + 6, ['for each time step:', '    for each particle q:  compute total force on q          // expensive part',
                      '    for each particle q:  v[q] += (F[q] / m[q]) * dt;   s[q] += v[q] * dt;'],
           'serial n-body solver', w=1450, size=26, gap=44),
     Stamp(1500, 110, 'CASE STUDY', rot=-6, size=30))

p = page('Basic vs Reduced Algorithm', 18)
beat(p, '''The basic algorithm computes, for every particle q, the force from every other particle k. That's n times n minus one force calculations per step. But Newton's third law says the force of k on q is equal and opposite to the force of q on k. So the reduced algorithm computes each pair only once, adds the force to q, and subtracts it from k. That's n into n minus one by two calculations: half the work.''',
     Tab(180, L(0) - 34, [320, 480, 760], 66, [['', 'Basic algorithm', 'Reduced algorithm'],
                                              ['idea', 'for each q, every k ≠ q', "each pair once: f_kq = -f_qk (Newton's 3rd law)"],
                                              ['forces per step', 'n(n - 1)', 'n(n - 1) / 2'],
                                              ['n = 1000', '999,000', '499,500 (half)'],
                                              ['writes', 'only forces[q]', 'forces[q] AND forces[k]']], color='blue', size=28))
beat(p, '''For a thousand particles: basic needs nine hundred ninety-nine thousand force calculations per step, and reduced needs four hundred ninety-nine thousand five hundred. But notice the last row: the reduced algorithm writes to two particles' forces, q and k. That small detail creates problems when we parallelize it, as we'll see now.''',
     T(7, 'The reduced version writes to forces[k] too -> trouble when parallel (next page)', size=33, font='bold', color='red'),
     Stamp(1500, 110, 'NUMERICAL', rot=-6, size=30))

p = page('Parallel n-Body: OpenMP and MPI', 18)
beat(p, '''With Open M P, the basic algorithm is easy: put parallel for on the loop over q. Each thread writes only its own particles' forces, so there's no race. The reduced algorithm is harder. Two threads may add to the same forces k at the same time: a data race. The fix is to give each thread its own local forces array, then add them together after the loop. Also, in the reduced loop, early values of q have much more work than late ones, so a plain static schedule is unbalanced. A cyclic schedule, static with chunk one, balances it.''',
     S(0, 'OpenMP', color='blue'),
     T(1, 'Basic: #pragma omp parallel for over q -> each thread writes only its own forces: no race', size=31, color='black'),
     T(2, 'Reduced: two threads may add to the same forces[k] -> data race', size=31, color='red'),
     T(3, 'Fix: a local forces array per thread, added together after the loop', size=31, color='green'),
     T(4, 'Uneven work per q -> use a cyclic schedule: schedule(static, 1)', size=31, color='green'))
beat(p, '''With M P I, each process owns a block of n by p particles. To compute forces, a process needs the positions of all particles, so at every time step, everyone calls M P I Allgather to share their positions. Then each process computes forces for its own particles and updates them. The reduced algorithm in M P I passes positions and partial forces around a ring of processes, which saves computation but is more complex.''',
     S(6, 'MPI', color='blue'),
     T(7, 'each process owns n/p particles (block distribution)', size=31, color='black'),
     T(8, 'every step: MPI_Allgather(positions) -> compute own forces -> update own particles', size=31, color='black'),
     T(9, 'Reduced version: pass positions + partial forces around a ring of processes', size=31, color='black'),
     T(11, 'Exam tip: draw both loops, and say WHERE the race is and HOW you fix it.', size=33, font='bold', color='red'),
     Stamp(1500, 110, 'IMP!', rot=-6))

# ---------------------------------------------------------------- Topic 19
chapter(19, 'Topic nineteen: tree search, using the travelling salesperson problem.')

p = page('Tree Search: The Travelling Salesperson Problem', 19)
beat(p, '''The second case study is tree search, using the travelling salesperson problem, T S P. A salesperson must visit every city exactly once, and return home, with the lowest total cost. We can search all tours with a tree: the root is the home city, each level adds one more city, and each leaf is a complete tour. Starting from a fixed city, there are n minus one factorial tours. Four cities: six tours. Ten cities: three hundred sixty-two thousand eight hundred and eighty. The tree grows very fast.''',
     Node((560, L(1)), 0, color='black'),
     *[Node((260 + 300 * i, L(3)), c, color='blue') for i, c in enumerate([1, 2, 3])],
     *[e for i in range(3) for e in WEdge((560, L(1)), (260 + 300 * i, L(3)))],
     *[Node((185 + 300 * i + 150 * j, L(5) + 10), c, color='green', r=26, size=22) for i, pair in enumerate([[2, 3], [1, 3], [1, 2]]) for j, c in enumerate(pair)],
     *[e for i in range(3) for j in range(2) for e in WEdge((260 + 300 * i, L(3)), (185 + 300 * i + 150 * j, L(5) + 10), r=30)],
     T(7, 'root = home city 0;  each level adds a city;  leaves = complete tours', size=30, color='black'),
     T(1, 'TSP: visit every city once, return home,', x=1100, size=30, color='blue'), T(2, 'minimum total cost', x=1100, size=30, color='blue'),
     T(4, 'tours from a fixed start = (n - 1)!', x=1100, size=30, font='bold', color='black'),
     T(5, '4 cities: 3! = 6', x=1100, size=30, color='green'), T(6, '10 cities: 9! = 362,880', x=1100, size=30, color='red'))
beat(p, '''To save time we use pruning, also called branch and bound. Keep the best complete tour found so far. If a partial tour already costs more than the best tour, stop exploring that branch, because it can only get worse. This cuts the tree a lot, but it also means some branches finish quickly, and others take very long. Remember that: it matters for load balancing.''',
     T(9, 'Pruning (branch and bound): if partial cost ≥ best tour so far, cut that branch', size=32, font='bold', color='green'),
     T(10, 'Side effect: some subtrees finish fast, others take long -> uneven work', size=32, color='red'),
     Stamp(1500, 110, 'CASE STUDY', rot=-6, size=30))

p = page('Recursive vs Iterative Depth-First Search', 19)
beat(p, '''The search uses depth-first search. The recursive version is short: if the tour is complete, check if it's the best; otherwise, for each city not yet visited, add it, call the function again, then remove it. But the recursion keeps the unfinished work hidden in the function call stack, so it can't be shared between threads.''',
     *Code(L(0) + 6, ['void dfs(tour) {', '    if (tour has n cities) { if (cost(tour) < best) best = tour; return; }',
                      '    for each city c not in tour:', '        if (cost(tour + c) < best) { add c; dfs(tour); remove c; }', '}'],
           'recursive DFS', w=1450, size=26, gap=42))
beat(p, '''So the iterative version uses our own stack of partial tours. Push the root. Then repeat: pop a partial tour, and if it's complete, check it; otherwise push all its children. Now the unfinished work is a visible list of partial tours on a stack, and we can split that stack between threads or processes. That's why parallel tree search uses the iterative version.''',
     *Code(L(6) + 16, ['push(stack, root);', 'while (stack not empty) {', '    tour = pop(stack);',
                      '    if (complete) check best;  else push every child (if cost < best);', '}'],
           'iterative DFS: our own stack', w=1450, size=26, gap=42),
     T(12, 'Unfinished work = a visible stack of partial tours -> can be SPLIT between threads.', size=32, font='bold', color='green'),
     Stamp(1500, 110, 'IMP!', rot=-6))

p = page('Parallel Tree Search: Static vs Dynamic', 19)
beat(p, '''Static partitioning: one thread does a breadth-first search until there are at least as many partial tours as threads. Each thread takes its share and runs iterative D F S on its own stack. It's simple, but because of pruning, one thread may finish in seconds while another works for minutes. Load imbalance.''',
     S(0, 'Static partitioning', color='black'),
     T(1, 'BFS until #partial tours ≥ #threads -> give each thread its share -> each runs iterative DFS', size=31, color='blue'),
     T(2, 'Simple, but pruning makes the work uneven -> load imbalance', size=31, color='red'))
beat(p, '''Dynamic partitioning fixes this. When a thread runs out of work, it takes part of another thread's stack. Now two new problems appear. Termination detection: a thread can't just quit when its own stack is empty, because someone might give it more work. It must stop only when all stacks are empty. And the best tour is shared, so updating it needs a lock or a critical section.''',
     S(4, 'Dynamic partitioning', color='black'),
     T(5, 'idle thread takes part of a busy thread\'s stack -> balanced load', size=31, color='green'),
     T(6, 'needs termination detection: stop only when ALL stacks are empty', size=31, color='blue'),
     T(7, 'shared best tour: update inside a lock / critical section', size=31, color='blue'))
beat(p, '''In M P I, process zero builds the partial tours and scatters them. When a process finds a better tour, it sends the new best cost to the others, and each process checks for such messages now and then, for example with M P I Iprobe, so it can prune with the latest best. At the end, M P I Allreduce with M P I MINLOC finds the lowest cost and which process has that tour.''',
     S(9, 'MPI version', color='black'),
     T(10, 'process 0 builds partial tours -> MPI_Scatter(v) to all processes', size=31, color='blue'),
     T(11, 'new best cost -> send to others; each checks now and then (MPI_Iprobe)', size=31, color='blue'),
     T(12, 'end: MPI_Allreduce with MPI_MINLOC -> lowest cost + which rank has the tour', size=31, color='blue'),
     Stamp(1500, 110, 'COMPARE', rot=-6))

# ---------------------------------------------------------------- Topic 20
chapter(20, 'Topic twenty: Open M P versus M P I.')

p = page('OpenMP vs MPI: The Final Comparison', 20)
beat(p, '''The syllabus ends by comparing Open M P and M P I implementations. Memory: Open M P is shared memory, M P I is distributed memory. Workers: threads versus processes. Communication: reading shared variables versus explicit messages. Where it runs: one machine with tens of cores, versus clusters with thousands of nodes. Ease: Open M P lets you add pragmas step by step to an existing program, while M P I usually needs a redesign. Typical bugs: data races and false sharing, versus deadlocks and communication overhead.''',
     Tab(180, L(0) - 34, [380, 590, 590], 64, [['Point', 'OpenMP', 'MPI'],
                                              ['memory', 'shared', 'distributed'],
                                              ['workers', 'threads', 'processes'],
                                              ['communication', 'shared variables', 'explicit messages'],
                                              ['runs on', 'one machine (tens of cores)', 'clusters (thousands of nodes)'],
                                              ['ease', 'add pragmas step by step', 'usually a redesign'],
                                              ['typical bugs', 'data races, false sharing', 'deadlock, communication cost'],
                                              ['n-body', 'parallel for, local force arrays', 'Allgather positions each step'],
                                              ['tree search', 'shared stacks, easy work stealing', 'messages for best cost + work']], color='blue', size=27))
beat(p, '''For our case studies: in the n-body solver, Open M P is simpler, and M P I needs an all gather every step but can scale beyond one machine. In tree search, sharing work and the best tour is easier in shared memory. Real supercomputers use both together, called hybrid programming: M P I between the machines, and Open M P inside each machine.''',
     T(11, 'Hybrid programming: MPI between machines + OpenMP inside each machine', size=34, font='bold', color='green'),
     T(12, 'Choose OpenMP for one multi-core machine; MPI when you need many machines.', size=32, color='black'),
     Stamp(1500, 110, 'TABLE', rot=-6))

p = page('Unit V: Important Questions', 0)
beat(p, '''Unit five important questions. Two marks: what is the n-body problem? How does the reduced algorithm save work? What is the travelling salesperson problem? Why is iterative D F S used for parallel tree search? What is termination detection? And what is hybrid programming?''',
     S(0, 'Part A (2 marks)', color='red', size=38),
     *Bul(1, 'What is the n-body problem?   ·   How does the reduced algorithm save work?'),
     *Bul(2, 'What is the travelling salesperson problem (TSP)?'),
     *Bul(3, 'Why is iterative DFS used for parallel tree search?'),
     *Bul(4, 'What is termination detection?   ·   What is hybrid programming?'))
beat(p, '''Big questions: explain n-body solvers in detail, with Open M P and M P I versions. Explain tree search with M P I, using static and dynamic partitioning. Explain recursive and non-recursive depth-first search. And compare the Open M P and M P I implementations.''',
     S(6, 'Part B (13 / 16 marks)', color='red', size=38),
     *Bul(7, 'Explain n-body solvers in detail (basic, reduced, OpenMP and MPI).', color='black'),
     *Bul(8, 'Explain tree search with MPI: static and dynamic partitioning.', color='black'),
     *Bul(9, 'Explain (a) recursive DFS (b) non-recursive (iterative) DFS.', color='black'),
     *Bul(10, 'Compare the OpenMP and MPI implementations.', color='black'),
     Stamp(1500, 110, 'UNIT V', rot=-6))

p = page('Last-Minute Revision', 0)
beat(p, '''Before the exam, revise this page. Speedup is serial time by parallel time. Efficiency is speedup by p. Amdahl: one by f plus one minus f by p, with a limit of one by f. Gustafson: p minus s into p minus one. Hypercube: d links per node, bisection width p by two. Mesh bisection: root p. Torus: two root p. Ring: two.''',
     S(0, 'Formulas', color='red', size=38),
     T(1, 'S = Ts / Tp     E = S / p     Amdahl = 1 / (f + (1-f)/p), limit 1/f', size=30, font='mono', color='black'),
     T(2, 'Gustafson = p - s(p-1)', size=30, font='mono', color='black'),
     T(3, 'Bisection width:  ring 2  ·  mesh √p  ·  torus 2√p  ·  hypercube p/2  ·  fully connected p²/4', size=30, color='blue'))
beat(p, '''And the one-liners. A data race: two threads, same variable, at least one writes, no order. Deadlock: four conditions, break one. Snooping for small systems, directory for big ones. False sharing: different variables, same cache line. Open M P: fork-join, and reduction for sums. M P I: S P M D, ranks, and collectives. n-body: reduced algorithm halves the work. Tree search: iterative D F S with a stack.''',
     S(5, 'One-liners', color='red', size=38),
     *Bul(6, 'Data race: same variable, 2+ threads, at least one writes, no order'),
     *Bul(7, 'Deadlock: 4 Coffman conditions, break one (lock ordering)   ·   Livelock: busy, no progress'),
     *Bul(8, 'Coherence: snooping (small SMP) vs directory (big DSM)   ·   False sharing: same cache line'),
     *Bul(9, 'OpenMP: fork-join, work-sharing, reduction(+:sum), schedule(static/dynamic/guided)'),
     *Bul(10, 'MPI: SPMD, rank, Send/Recv (blocking), Bcast/Reduce/Scatter/Gather, derived types'),
     *Bul(11, 'n-body: reduced = n(n-1)/2   ·   Tree search: iterative DFS + stack, static vs dynamic'),
     Stamp(1500, 110, 'REVISE', rot=-6))
beat(p, '''That's the complete syllabus of Multicore Architecture and Programming, for every university. If this helped you, like the video, share it in your class group, and subscribe to TechVibe twenty-four for more one shots. Comment which subject you want next. All the best for your exams.''',
     T(13, 'Like · Share with your class · Subscribe to @TECHVIBE24 · Comment the next subject!', size=31, font='bold', color='black'),
     T(14, 'Made by P Om Shiva, M.Tech CSE (2nd year), Pondicherry University · Voiceover is AI-generated', size=24, color='grey'))

p = page('All the best!', 0, kind='outro')
beat(p, '''All the best. See you in the next one shot.''')
