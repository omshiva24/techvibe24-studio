# ===================================================================================== UNIT I: MULTI-CORE PROCESSORS
# ---------------------------------------------------------------- Topic 1
chapter(1, 'Unit one: multi-core processors. Topic one: from single core to multi-core.')

p = page('Why Single Core Hit a Wall', 1)
beat(p, '''For about thirty years, computers became faster in a simple way: every new processor ran at a higher clock speed. More gigahertz meant a faster program, without changing a single line of code. But around the year two thousand and five, this stopped. Clock speeds got stuck at around three to four gigahertz. Why? Because of three walls.''',
     S(0, 'Old way: more GHz = faster program (free speed-up)'),
     T(1, '~2005: clock speed got stuck at about 3 to 4 GHz. Why? Three walls:', size=34, color='red'))
beat(p, '''The first is the power wall. Power and heat grow very fast as the clock speed goes up. A chip running much faster would get as hot as a stove, and no fan can cool that. The second is the I L P wall. I L P means instruction level parallelism: the processor running several instructions of one program at the same time. We had already squeezed most of it out. The third is the memory wall. Processors became much faster than memory, so the processor often just waits for data.''',
     Box(180, L(3) - 40, 500, 90, '1. Power wall', 'red', size=34, fill='pink'),
     Box(720, L(3) - 40, 500, 90, '2. ILP wall', 'red', size=34, fill='pink'),
     Box(1260, L(3) - 40, 480, 90, '3. Memory wall', 'red', size=34, fill='pink'),
     T(5, 'more GHz = much more heat', x=190, size=30, color='black'), T(6, 'a chip as hot as a stove', x=190, size=30, color='black'),
     T(5, 'little parallelism left', x=730, size=30, color='black'), T(6, 'inside one instruction stream', x=730, size=30, color='black'),
     T(5, 'CPU is much faster than RAM', x=1270, size=30, color='black'), T(6, 'so it waits for data', x=1270, size=30, color='black'))
beat(p, '''So chip makers changed the plan. Instead of one very fast core, put two, four, eight or more slower cores on the same chip. Each core is a complete processor. Together they do more work per second, at lower power. That's a multi-core processor. The catch: your program now has to be split into parallel parts. That's what this whole subject is about.''',
     S(8, 'New way: many simpler cores on one chip = a multi-core processor', color='green'),
     T(9, 'Catch: the speed-up is no longer free. The program must be split into parallel parts.', size=32, color='red'),
     Stamp(1500, 110, 'IMP!', rot=-6))

p = page('Single-Core vs Multi-Core, and Hyper-Threading', 1)
beat(p, '''This comparison is a very common exam question. A single-core processor has one core, so it runs one thread at a time, and fakes multitasking by switching between threads quickly. A multi-core processor runs many threads truly at the same time, one on each core. It gives more throughput, better performance per watt, and keeps working even when one program is busy.''',
     Tab(180, L(0) - 34, [420, 560, 580], 66, [['Point', 'Single-core', 'Multi-core'],
                                              ['cores on chip', '1', '2, 4, 8, 64 ...'],
                                              ['threads at once', '1 (others time-share)', 'one per core, truly parallel'],
                                              ['speed comes from', 'higher clock (GHz)', 'more cores working together'],
                                              ['power / heat', 'high at high GHz', 'better performance per watt'],
                                              ['software', 'any program works', 'must be written in parallel']],
         color='blue', size=28))
beat(p, '''Now, don't confuse multi-core with hyper-threading. Hyper-threading, also called simultaneous multithreading or S M T, makes one physical core look like two logical cores. The two threads share the same core's units, so you get maybe twenty to thirty percent extra, not double. A multi-core chip, also called C M P, chip multiprocessor, has really separate cores. Many modern chips use both: for example, eight cores with two threads each, so sixteen logical processors.''',
     T(8, 'Hyper-threading (SMT): 1 physical core -> looks like 2 logical cores, shares one set of units', size=31, color='black'),
     T(9, 'Multi-core (CMP): really separate cores, each with its own units', size=31, color='black'),
     T(10, 'Example: 8 cores x 2 threads each = 16 logical processors', size=32, font='bold', color='green'),
     Stamp(1500, 110, 'COMPARE', rot=-6))

# ---------------------------------------------------------------- Topic 2
chapter(2, "Topic two: Flynn's taxonomy, S I M D and M I M D systems.")

p = page("Flynn's Taxonomy: 4 Classes", 2)
beat(p, '''Flynn's taxonomy classifies computers by two things: how many instruction streams, and how many data streams. An instruction stream is the list of instructions being run. A data stream is the data they work on. That gives four classes.''',
     Tab(180, L(0) - 34, [300, 560, 700], 70, [['', 'Single data', 'Multiple data'],
                                              ['Single instruction', 'SISD: old single-core CPU', 'SIMD: vector units, GPUs'],
                                              ['Multiple instruction', 'MISD: rare (fault-tolerant)', 'MIMD: multi-core CPUs, clusters']],
         color='blue', size=30))
beat(p, '''S I S D, single instruction, single data: the classic one-core processor, one instruction on one piece of data at a time. S I M D, single instruction, multiple data: one instruction works on many data items at once. M I S D, multiple instruction, single data: very rare, used only in some fault-tolerant systems. And M I M D, multiple instruction, multiple data: many independent processors, each running its own instructions on its own data. Every multi-core processor is M I M D.''',
     T(5, 'SISD = 1 instruction on 1 data item at a time', size=32, color='black'),
     T(6, 'SIMD = 1 instruction on many data items at once', size=32, color='black'),
     T(7, 'MISD = rare, only in some fault-tolerant systems', size=32, color='black'),
     T(8, 'MIMD = many cores, each with its own instructions and data', size=32, color='black'),
     T(10, 'Every multi-core processor is MIMD.', size=38, font='bold', color='red'),
     Stamp(1500, 110, 'IMP!', rot=-6))

p = page('SIMD Systems: One Instruction, Many Data', 2)
beat(p, '''Let's see S I M D. Suppose we want to add two arrays, x plus y, element by element. A normal processor does it one element at a time: eight additions take eight steps. A S I M D unit has many arithmetic lanes controlled by one instruction. With eight lanes, all eight additions happen in one step.''',
     S(0, 'for (i = 0; i < 8; i++)  x[i] = x[i] + y[i];', color='black', size=36),
     T(1, 'SISD: 8 steps (one add at a time)', size=32, color='red'),
     *[Box(180 + 150 * i, L(2) - 36, 130, 64, f'x{i}+y{i}', 'green', size=26, fill='green') for i in range(8)],
     T(4, 'SIMD with 8 lanes: all 8 adds in ONE step (one instruction, 8 data items)', size=32, color='green'))
beat(p, '''Two kinds of S I M D appear in exams. Vector processors work on whole vectors with vector registers and vector instructions, like load a vector, add vectors. And graphics processing units, G P Us, which run the same instruction on thousands of pixels or data items. The weakness of S I M D: all lanes must do the same thing. If the data needs different work, like an if-else, some lanes sit idle. So S I M D is great for regular, data-parallel work, and bad for irregular work.''',
     S(6, 'Two kinds:', color='black'),
     *Bul(7, 'Vector processors: vector registers + vector instructions (load, add, store whole vectors)'),
     *Bul(8, 'GPUs: thousands of simple cores running the same instruction on many data items'),
     T(10, 'Weakness: all lanes do the same thing. An if-else makes some lanes sit idle.', size=32, color='red'),
     T(11, 'Good for: regular, data-parallel work (images, matrices). Bad for: irregular work.', size=32, color='green'))

p = page('MIMD Systems: Shared vs Distributed Memory', 2)
beat(p, '''M I M D systems come in two kinds, based on memory. In a shared memory system, all cores are connected to one common memory. Any core can read or write any address, and cores talk to each other just by reading and writing shared variables. A multi-core laptop chip is shared memory.''',
     *[Box(220 + 230 * i, L(0) - 20, 180, 70, f'Core {i}', 'blue', size=28, fill='sky') for i in range(4)],
     *[Ln([(310 + 230 * i, L(0) + 50), (310 + 230 * i, L(2) - 10)], 'black', 4) for i in range(4)],
     Box(220, L(2) - 10, 870, 70, 'Interconnect (bus / crossbar)', 'black', size=28),
     Ln([(655, L(2) + 60), (655, L(3) + 30)], 'black', 4),
     Box(380, L(3) + 30, 550, 70, 'One shared memory', 'green', size=30, fill='green'),
     T(0, 'Shared memory', x=1180, size=36, font='bold', color='black'),
     T(1, 'every core sees all memory', x=1180, size=30, color='blue'), T(2, 'talk = read/write shared vars', x=1180, size=30, color='blue'),
     T(3, 'programmed with: Pthreads, OpenMP', x=1180, size=30, color='green'))
beat(p, '''In a distributed memory system, every core or computer has its own private memory. No one can read another's memory directly. To share data, they must send messages over a network. A cluster of computers is distributed memory. Shared memory is programmed with threads and Open M P. Distributed memory is programmed with message passing, M P I. That's exactly why unit three is Open M P and unit four is M P I.''',
     *[e for i in range(3) for e in (Box(220 + 300 * i, L(6), 240, 64, f'Core {i}', 'blue', size=28, fill='sky'),
                                     Box(220 + 300 * i, L(7) + 30, 240, 64, f'Memory {i}', 'green', size=28, fill='green'),
                                     Ln([(340 + 300 * i, L(6) + 64), (340 + 300 * i, L(7) + 30)], 'black', 4),
                                     Ln([(340 + 300 * i, L(8) + 40), (340 + 300 * i, L(9) + 20)], 'black', 4))],
     Box(220, L(9) + 20, 840, 64, 'Network (messages)', 'red', size=28, fill='pink'),
     T(6, 'Distributed memory', x=1180, size=36, font='bold', color='black'),
     T(7, 'each core has private memory', x=1180, size=30, color='blue'), T(8, 'talk = send/receive messages', x=1180, size=30, color='blue'),
     T(9, 'programmed with: MPI', x=1180, size=30, color='green'),
     Stamp(1500, 110, 'UNIT 3 vs 4', rot=-6, size=30))

# ---------------------------------------------------------------- Topic 3
chapter(3, 'Topic three: interconnection networks.')

p = page('Shared-Memory Interconnects: Bus and Crossbar', 3)
beat(p, '''An interconnection network is the set of wires and switches that connects cores to memory, or cores to each other. Its speed decides how fast data moves, so it matters a lot. For shared memory systems, there are two main types. The first is a bus: one shared set of wires. It's cheap and simple, but only one device can use it at a time. As you add more cores, they wait for the bus. So a bus works only for a small number of cores.''',
     S(0, 'Interconnection network = wires + switches that connect cores and memories'),
     Box(180, L(2) - 20, 700, 60, 'Shared bus', 'black', size=30),
     *[e for i in range(4) for e in (Box(200 + 175 * i, L(4) - 10, 140, 60, f'C{i}', 'blue', size=28, fill='sky'), Ln([(270 + 175 * i, L(4) - 10), (270 + 175 * i, L(2) + 40)], 'black', 4))],
     T(6, 'cheap and simple', x=190, size=30, color='green'), T(7, 'one user at a time: bad for many cores', x=190, size=30, color='red'))
beat(p, '''The second is a crossbar switch. Every core has its own line, every memory module has its own line, and there's a switch at every crossing. So core zero can talk to memory two while core one talks to memory three, at the same time, with no waiting, as long as they want different memories. The cost: for p cores and p memories, you need p squared switches. Sixteen cores need two hundred and fifty-six switches. Fast, but expensive.''',
     *[Ln([(1000, L(2) + 40 * i + 20), (1500, L(2) + 40 * i + 20)], 'blue', 4) for i in range(4)],
     *[Ln([(1080 + 110 * j, L(2) - 20), (1080 + 110 * j, L(2) + 160)], 'green', 4) for j in range(4)],
     *[T(0, f'P{i}', x=940, y=L(2) + 40 * i + 30, size=26, color='blue') for i in range(4)],
     *[T(0, f'M{j}', x=1060 + 110 * j, y=L(2) - 30, size=26, color='green') for j in range(4)],
     *[Ell(1070 + 110 * j, L(2) + 40 * i + 10, 20, 20, None, 'red', fill='pink') for i, j in [(0, 2), (1, 3), (2, 0), (3, 1)]],
     T(6, 'Crossbar: a switch at every crossing', x=940, size=32, font='bold', color='black'),
     T(7, 'many pairs talk at the same time', x=940, size=30, color='green'),
     T(8, 'p cores x p memories = p² switches', x=940, size=30, color='red'),
     T(9, 'p = 16  ->  256 switches: fast but costly', x=940, size=30, color='red'))

p = page('Distributed-Memory Networks', 3)
beat(p, '''For distributed memory, the cores are connected directly to each other. Here are the common shapes, called topologies. In a ring, each node connects to its two neighbours. In a two-D mesh, nodes sit in a grid and connect to up, down, left and right. A toroidal mesh, or torus, is a mesh whose edges wrap around, so the last node in each row also connects to the first. In a hypercube of dimension d, there are two to the power d nodes, and each node connects to d others: the ones whose binary number differs in exactly one bit. And a fully connected network links every node to every other node: the best, but far too costly.''',
     *[Node((260 + 110 * math.cos(2 * math.pi * k / 8), L(3) + 110 * math.sin(2 * math.pi * k / 8)), k, r=24, size=22) for k in range(8)],
     *[e for k in range(8) for e in WEdge((260 + 110 * math.cos(2 * math.pi * k / 8), L(3) + 110 * math.sin(2 * math.pi * k / 8)), (260 + 110 * math.cos(2 * math.pi * (k + 1) / 8), L(3) + 110 * math.sin(2 * math.pi * (k + 1) / 8)), r=24, width=3)],
     T(7, 'Ring', x=225, size=32, font='bold', color='black'),
     *[Node((560 + 90 * c, L(1) + 90 * r), '', r=16) for r in range(4) for c in range(4)],
     *[e for r in range(4) for c in range(3) for e in WEdge((560 + 90 * c, L(1) + 90 * r), (650 + 90 * c, L(1) + 90 * r), r=16, width=3)],
     *[e for r in range(3) for c in range(4) for e in WEdge((560 + 90 * c, L(1) + 90 * r), (560 + 90 * c, L(1) + 90 * r + 90), r=16, width=3)],
     T(7, '2D mesh (4 x 4)', x=560, size=32, font='bold', color='black'),
     *[Node(xy, nm, r=24, size=20, color='green') for xy, nm in [((1000, L(1)), '000'), ((1140, L(1)), '001'), ((1000, L(3) + 10), '010'), ((1140, L(3) + 10), '011'),
                                                             ((1070, L(0) + 20), '100'), ((1210, L(0) + 20), '101'), ((1070, L(2) + 30), '110'), ((1210, L(2) + 30), '111')]],
     *[e for a, b in [((1000, L(1)), (1140, L(1))), ((1000, L(3) + 10), (1140, L(3) + 10)), ((1000, L(1)), (1000, L(3) + 10)), ((1140, L(1)), (1140, L(3) + 10)),
                      ((1070, L(0) + 20), (1210, L(0) + 20)), ((1070, L(2) + 30), (1210, L(2) + 30)), ((1070, L(0) + 20), (1070, L(2) + 30)), ((1210, L(0) + 20), (1210, L(2) + 30)),
                      ((1000, L(1)), (1070, L(0) + 20)), ((1140, L(1)), (1210, L(0) + 20)), ((1000, L(3) + 10), (1070, L(2) + 30)), ((1140, L(3) + 10), (1210, L(2) + 30))]
       for e in WEdge(a, b, r=24, width=3, color='green')],
     T(7, 'Hypercube d = 3 (8 nodes)', x=960, size=32, font='bold', color='black'),
     T(1, 'Torus = mesh + wrap-around', x=1350, size=30, color='blue'), T(2, 'links at the edges', x=1350, size=30, color='blue'),
     T(4, 'Fully connected =', x=1350, size=30, color='blue'), T(5, 'every pair linked', x=1350, size=30, color='blue'))
beat(p, '''Remember the hypercube rule, because exams ask it: node zero zero zero connects to zero zero one, zero one zero and one zero zero. Each link changes exactly one bit.''',
     T(9, 'Hypercube rule: connect nodes whose binary labels differ in exactly ONE bit (000 - 001, 010, 100)', size=31, font='bold', color='red'),
     Stamp(1500, 110, 'DRAW IT', rot=-6))

p = page('Bisection Width: Numericals for p = 16', 3)
beat(p, '''To compare networks, we use bisection width. Cut the network into two equal halves. The bisection width is the minimum number of links you must cut. More links across the middle means more data can flow at once. Bisection bandwidth is bisection width times the bandwidth of one link. And the diameter is the longest shortest path between any two nodes. Now the numericals, for p equal to sixteen nodes.''',
     T(0, 'Bisection width = fewest links cut to split the network into 2 equal halves', size=32, font='bold', color='black'),
     T(1, 'Bisection bandwidth = bisection width x bandwidth of one link   ·   Diameter = longest shortest path', size=29, color='blue'))
beat(p, '''Ring: sixteen links, bisection width two, because any cut of a ring crosses it twice, and diameter eight. Four by four mesh: twenty-four links, bisection width four, which is root p, and diameter six. Torus: thirty-two links, bisection width eight, which is two root p, diameter four. Hypercube with dimension four: p times d by two, so thirty-two links, bisection width p by two, so eight, and diameter four. Fully connected: p into p minus one by two, so one hundred and twenty links, and bisection width p squared by four, so sixty-four.''',
     Tab(180, L(2) - 30, [380, 400, 420, 380], 62, [['Network (p = 16)', 'Links', 'Bisection width', 'Diameter'],
                                                   ['Ring', 'p = 16', '2', 'p/2 = 8'],
                                                   ['2D mesh 4 x 4', '2√p(√p-1) = 24', '√p = 4', '2(√p-1) = 6'],
                                                   ['Torus 4 x 4', '2p = 32', '2√p = 8', '4'],
                                                   ['Hypercube d = 4', 'pd/2 = 32', 'p/2 = 8', 'd = log₂p = 4'],
                                                   ['Fully connected', 'p(p-1)/2 = 120', 'p²/4 = 64', '1']],
         color='blue', size=28))
beat(p, '''And one bandwidth example. If each hypercube link carries ten gigabytes per second, the bisection bandwidth is eight times ten, which is eighty gigabytes per second.''',
     T(10, 'Hypercube, 10 GB/s per link: bisection bandwidth = 8 x 10 = 80 GB/s', size=34, font='bold', color='green'),
     Stamp(1500, 110, 'NUMERICAL', rot=-6, size=30))

# ---------------------------------------------------------------- Topic 4
chapter(4, 'Topic four: symmetric and distributed shared memory architectures.')

p = page('SMP (UMA) vs DSM (NUMA)', 4)
beat(p, '''Two shared memory designs are in every syllabus. Symmetric shared memory, or S M P, symmetric multiprocessor: a few cores share one memory through a bus. Every core takes the same time to reach any memory location. So it's also called U M A, uniform memory access. It's simple, but the single memory and bus become a bottleneck when cores increase, so it's used for small systems, usually up to around eight to thirty-two cores.''',
     *[Box(200 + 200 * i, L(0) - 20, 160, 64, f'Core {i}', 'blue', size=26, fill='sky') for i in range(4)],
     *[Box(200 + 200 * i, L(1) + 30, 160, 50, 'cache', 'black', size=24) for i in range(4)],
     Box(200, L(2) + 50, 760, 56, 'Shared bus', 'black', size=28),
     Box(330, L(4) + 20, 500, 64, 'One main memory', 'green', size=28, fill='green'),
     Ln([(580, L(3) + 52), (580, L(4) + 20)], 'black', 4),
     T(0, 'SMP / UMA', x=1080, size=38, font='bold', color='black'),
     T(1, 'same access time to all memory', x=1080, size=30, color='blue'),
     T(2, 'simple to program', x=1080, size=30, color='green'),
     T(3, 'bus + memory = bottleneck', x=1080, size=30, color='red'),
     T(4, 'small systems (a few cores)', x=1080, size=30, color='blue'))
beat(p, '''Distributed shared memory, D S M: the memory is physically split. Each node has its own local memory, but all memories together form one shared address space, so programs still see shared memory. Reaching local memory is fast, and reaching another node's memory is slower. So it's called N U M A, non-uniform memory access. It scales to many more cores, but programmers must try to keep data close to the core that uses it.''',
     *[e for i in range(3) for e in (Box(200 + 290 * i, L(7), 230, 60, f'Core {i} + cache', 'blue', size=24, fill='sky'),
                                     Box(200 + 290 * i, L(8) + 26, 230, 60, f'Local mem {i}', 'green', size=24, fill='green'),
                                     Ln([(315 + 290 * i, L(7) + 60), (315 + 290 * i, L(8) + 26)], 'black', 4),
                                     Ln([(315 + 290 * i, L(9) + 32), (315 + 290 * i, L(10) + 16)], 'black', 4))],
     Box(200, L(10) + 16, 810, 56, 'Interconnection network', 'red', size=26, fill='pink'),
     T(7, 'DSM / NUMA', x=1080, size=38, font='bold', color='black'),
     T(8, 'local memory fast, remote slow', x=1080, size=30, color='blue'),
     T(9, 'one shared address space', x=1080, size=30, color='blue'),
     T(10, 'scales to many cores', x=1080, size=30, color='green'),
     Stamp(1500, 110, 'IMP!', rot=-6))

p = page('SMP vs DSM: The Exam Table', 4)
beat(p, '''Here's the comparison table to write in the exam. Memory: one central memory versus memory split across nodes. Access time: uniform versus non-uniform. Scalability: limited versus high. Interconnect: usually a bus versus a scalable network. Cache coherence: done by snooping versus a directory, which we'll see next. And cost and complexity: lower versus higher.''',
     Tab(180, L(0) - 34, [380, 580, 600], 68, [['Point', 'Symmetric (SMP / UMA)', 'Distributed (DSM / NUMA)'],
                                              ['memory', 'one central memory', 'split across nodes, one address space'],
                                              ['access time', 'uniform (same for all)', 'non-uniform: local fast, remote slow'],
                                              ['scalability', 'low (a few cores)', 'high (hundreds of cores)'],
                                              ['interconnect', 'shared bus', 'scalable network (mesh, etc.)'],
                                              ['cache coherence', 'snooping protocol', 'directory-based protocol'],
                                              ['cost / complexity', 'lower', 'higher']],
         color='blue', size=28),
     Stamp(1500, 110, 'TABLE', rot=-6))

# ---------------------------------------------------------------- Topic 5
chapter(5, 'Topic five: cache coherence.')

p = page('The Cache Coherence Problem', 5)
beat(p, '''Each core has its own cache, a small fast memory that keeps copies of recently used data. That's great for speed, but it creates a problem. Look at this example. Memory has x equal to five. Core zero reads x, so its cache has five. Core one reads x, so its cache also has five.''',
     Cells(180, L(0) - 30, ['step', 'Core 0 cache', 'Core 1 cache', 'Memory'], cw=380, h=60, size=28),
     Cells(180, L(1) - 6, ['1. C0 reads x', 'x = 5', '-', 'x = 5'], cw=380, h=60, size=28),
     Cells(180, L(2) + 18, ['2. C1 reads x', 'x = 5', 'x = 5', 'x = 5'], cw=380, h=60, size=28))
beat(p, '''Now core zero writes x equal to seven, in its own cache. Core one still has the old value five. If core one reads x now, it gets five: a stale, wrong value. Two caches disagree about the same memory location. That is the cache coherence problem. A system is coherent if every read returns the most recent write to that location.''',
     Cells(180, L(3) + 42, ['3. C0 writes 7', 'x = 7', 'x = 5  (stale!)', 'x = 5'], cw=380, h=60, size=28, colors={2: 'red'}, fills={2: 'pink'}),
     T(6, 'Two caches disagree about the same location = the cache coherence problem', size=34, font='bold', color='red'),
     T(7, 'Coherent = every read returns the most recent write to that location', size=32, color='green'))
beat(p, '''There are two ways to fix it. On a write, either invalidate the other copies, called write invalidate, or send the new value to the other copies, called write update. Write invalidate is the most common, because it sends less traffic. And there are two ways to keep track of who has a copy: snooping and directory-based protocols.''',
     T(9, 'Fix on a write:  write-invalidate (most common)  or  write-update', size=32, color='black'),
     T(10, 'Track the copies:  snooping protocols  or  directory-based protocols', size=32, color='black'),
     Stamp(1500, 110, 'IMP!', rot=-6))

p = page('Snooping and the MSI Protocol', 5)
beat(p, '''In snooping, all caches are on a shared bus, and every cache controller snoops, meaning it watches every transaction on the bus. When core zero writes x, it broadcasts an invalidate message. Core one's cache sees it and marks its copy of x as invalid. Next time core one reads x, it misses, and gets the new value seven. Snooping is simple and fast, but needs a broadcast bus, so it suits small S M P systems.''',
     S(0, 'Snooping: every cache watches (snoops) the shared bus', color='black'),
     T(1, 'C0 writes x -> broadcasts "invalidate x" -> C1 marks its copy invalid -> C1 re-reads and gets 7', size=31, color='blue'),
     T(2, 'Simple and fast, but needs a broadcast bus: suits small SMP systems', size=31, color='green'))
beat(p, '''The basic snooping protocol is M S I, named after three states that every cache block can be in. Modified: this cache has the only valid copy, and it has been changed, so memory is out of date. Shared: one or more caches have a clean copy, the same as memory. Invalid: the copy cannot be used.''',
     Tab(180, L(4) - 30, [300, 1260], 62, [['State', 'Meaning'],
                                          ['M  Modified', 'only this cache has it, changed; memory is out of date'],
                                          ['S  Shared', 'clean copy, may be in several caches, same as memory'],
                                          ['I  Invalid', 'this copy cannot be used']], color='blue', size=28))
beat(p, '''The transitions: a read miss loads the block in shared state. A write moves it to modified and invalidates all other copies. If another core reads a block that's modified here, this cache writes it back and goes to shared. If another core writes it, this copy becomes invalid. Many real chips use M E S I, which adds an exclusive state: clean, and only in this cache, so a later write needs no bus message.''',
     T(9, 'I -> S on a read miss   ·   S or I -> M on a write (invalidate others)', size=31, color='black'),
     T(10, 'M -> S when another core reads (write back first)   ·   M or S -> I when another core writes', size=31, color='black'),
     T(11, 'MESI adds E = Exclusive: clean and only in this cache, so a write needs no bus message', size=31, color='green'),
     Stamp(1500, 110, 'MSI', rot=-6))

p = page('Directory-Based Coherence and False Sharing', 5)
beat(p, '''Snooping needs every cache to hear every message, which doesn't scale to hundreds of cores. So big D S M systems use a directory. The directory is a table, stored with memory, that records for every memory block which caches have a copy, and in what state. On a write, the directory sends invalidate messages only to the caches that actually have a copy, not to everyone. Less traffic, so it scales. The cost: extra memory for the directory, and a little more delay.''',
     Tab(180, L(0) - 34, [240, 420, 320], 62, [['Block', 'Caches with a copy', 'State'], ['x', 'C0, C3', 'Shared'], ['y', 'C1', 'Modified'], ['z', '-', 'Uncached']], color='blue', size=28),
     T(0, 'Directory = a table kept with memory', x=1230, size=30, font='bold', color='black'),
     T(1, 'who has each block?', x=1230, size=28, color='blue'),
     T(2, 'invalidate only those', x=1230, size=28, color='green'),
     T(3, 'scales to many cores', x=1230, size=28, color='green'))
beat(p, '''Now a related performance problem: false sharing. Caches move data in blocks called cache lines, usually sixty-four bytes. Suppose two threads update two different variables, but both variables sit in the same cache line. Each write invalidates the other core's copy of the whole line, so the line keeps bouncing between the caches, even though the threads never share any data. The program becomes very slow. The fix: pad or separate the variables so each lives in its own cache line.''',
     S(6, 'False sharing', color='red'),
     T(7, 'two threads write DIFFERENT variables that sit in the SAME 64-byte cache line', size=32, color='black'),
     T(8, '-> each write invalidates the other core\'s line -> the line bounces -> very slow', size=32, color='black'),
     T(9, 'Fix: pad or separate the variables so each has its own cache line', size=32, font='bold', color='green'),
     Stamp(1500, 110, 'IMP!', rot=-6))

# ---------------------------------------------------------------- Topic 6
chapter(6, "Topic six: performance. Speedup, efficiency, Amdahl's law and Gustafson's law.")

p = page('Speedup and Efficiency', 6)
beat(p, '''How do we measure if a parallel program is good? Two formulas. Speedup S equals the serial time divided by the parallel time. Efficiency E equals speedup divided by the number of cores p. Efficiency tells how well each core is used. The ideal is linear speedup: with p cores, speedup p, and efficiency one, or one hundred percent.''',
     T(0, 'Speedup  S = T_serial / T_parallel', size=38, font='mono', color='black'),
     T(1, 'Efficiency  E = S / p', size=38, font='mono', color='black'),
     T(2, 'Ideal (linear) speedup: S = p, E = 1 (100%)', size=34, color='green'))
beat(p, '''Example. A program takes twenty seconds on one core, and six seconds on four cores. Speedup is twenty by six, which is three point three three. Efficiency is three point three three by four, which is about eighty-three percent. Why not a full four? Because of overhead: time spent creating threads, communicating and synchronizing, which serial programs never pay.''',
     S(4, 'Example: T_serial = 20 s, T_parallel = 6 s on p = 4 cores', color='black'),
     T(5, 'S = 20 / 6 = 3.33', size=36, color='blue'), T(6, 'E = 3.33 / 4 = 0.83 = 83%', size=36, color='blue'),
     T(8, 'Not 4? Overhead: creating threads, communication, synchronization.', size=32, color='red'),
     Stamp(1500, 110, 'NUMERICAL', rot=-6, size=30))

p = page("Amdahl's Law", 6)
beat(p, '''Amdahl's law answers: what's the maximum speedup, if part of the program can't be parallelized? Let f be the serial fraction, the part that must run on one core. The rest, one minus f, is split across p cores. Then speedup equals one divided by f plus one minus f over p.''',
     T(0, 'Speedup = 1 / ( f + (1 - f) / p )      f = serial fraction, p = cores', size=36, font='mono', color='black'))
beat(p, '''Example: ten percent of a program is serial, so f is zero point one. With eight cores: one divided by zero point one plus zero point nine by eight. That's one divided by zero point two one two five, which is about four point seven. So eight cores give only four point seven times speedup, an efficiency of about fifty-nine percent. With a hundred cores: about nine point one seven. And with infinite cores, the second term becomes zero, so the limit is one by f, which is ten.''',
     T(2, 'f = 0.1 (10% serial)', size=34, font='bold', color='black'),
     T(3, 'p = 8:    1 / (0.1 + 0.9/8) = 1 / 0.2125 = 4.71   (efficiency 59%)', size=34, color='blue'),
     T(4, 'p = 100:  1 / (0.1 + 0.9/100) = 9.17', size=34, color='blue'),
     T(5, 'p = ∞:    1 / 0.1 = 10   <- the limit', size=34, font='bold', color='red'))
beat(p, '''The lesson: even a small serial part puts a hard ceiling on speedup. If ten percent is serial, no number of cores can ever give more than ten times. So reduce the serial part first.''',
     T(7, 'Lesson: a small serial part sets a hard ceiling. 10% serial -> never more than 10x.', size=34, font='bold', color='red'),
     Stamp(1500, 110, 'NUMERICAL', rot=-6, size=30))

p = page("Gustafson's Law and Scalability", 6)
beat(p, '''Amdahl assumes the problem size is fixed. But in real life, when we get more cores, we usually solve bigger problems: a finer weather grid, a bigger image. Gustafson's law covers this. If the serial fraction of the parallel run is s, the scaled speedup is p minus s times p minus one.''',
     T(0, 'Gustafson (scaled speedup) = p - s (p - 1)      s = serial fraction', size=36, font='mono', color='black'),
     T(1, 'Idea: with more cores we solve BIGGER problems; the parallel part grows, the serial part does not.', size=30, color='blue'))
beat(p, '''Example: s is zero point one and p is eight. Eight minus zero point one times seven, which is eight minus zero point seven, so seven point three. Compare it with four point seven from Amdahl. The two laws aren't fighting: Amdahl is for a fixed problem size, Gustafson is for a problem that grows with the cores.''',
     T(3, 's = 0.1, p = 8:   8 - 0.1 x 7 = 7.3', size=36, color='blue'),
     T(4, "Amdahl (fixed size) = 4.71   vs   Gustafson (growing size) = 7.3", size=34, font='bold', color='green'))
beat(p, '''This connects to scalability. A program is scalable if it keeps its efficiency as cores increase. Strongly scalable: efficiency stays the same when cores increase but the problem size stays fixed. Weakly scalable: efficiency stays the same when the problem size grows at the same rate as the cores.''',
     S(6, 'Scalability', color='black'),
     *Bul(7, 'Strongly scalable: same efficiency, more cores, SAME problem size (Amdahl view)'),
     *Bul(8, 'Weakly scalable: same efficiency when problem size grows with the cores (Gustafson view)'),
     Stamp(1500, 110, 'IMP!', rot=-6))

# ---------------------------------------------------------------- Topic 7
chapter(7, 'Topic seven: parallel program design.')

p = page("Foster's Method: PCAM", 7)
beat(p, '''How do we turn a serial program into a parallel one? The standard answer is Foster's methodology, four steps, remembered as P C A M. One: partitioning. Split the work and data into many small tasks. Two: communication. Decide what data the tasks must exchange. Three: agglomeration. Group small tasks into bigger ones, to reduce communication overhead. Four: mapping. Assign the grouped tasks to cores, balancing the load, so no core sits idle.''',
     *Flow(180, L(0) - 20, ['Partitioning', 'Communication', 'Agglomeration', 'Mapping'], w=330, h=80, gap=60, color='blue', size=30, fill='sky'),
     T(3, 'P: split work and data into many small tasks', size=32, color='black'),
     T(4, 'C: decide what data the tasks must exchange', size=32, color='black'),
     T(5, 'A: group small tasks into bigger ones (less communication)', size=32, color='black'),
     T(6, 'M: assign task groups to cores, balance the load', size=32, color='black'))
beat(p, '''Example: summing an array of one million numbers on four cores. Partition: each addition is a task. Communication: partial sums must be combined. Agglomerate: group the numbers into four chunks of two hundred and fifty thousand. Map: one chunk per core. Each core sums its chunk, then the four partial sums are added together.''',
     S(8, 'Example: sum 1,000,000 numbers on 4 cores', color='green'),
     T(9, 'P: each addition = a task   ·   C: partial sums must be combined', size=31, color='blue'),
     T(10, 'A: 4 chunks of 250,000   ·   M: one chunk per core, then add the 4 partial sums', size=31, color='blue'),
     Stamp(1500, 110, 'PCAM', rot=-6))

p = page('Task, Data and Data-Flow Decomposition', 7)
beat(p, '''Universities that follow the Intel multicore programming book also ask about three types of decomposition. Task decomposition: split by different jobs. For example, in a word processor, one thread handles typing, one does spell check, one autosaves. Data decomposition: split the data, and every thread does the same job on its own part, like each thread processing one quarter of an image. And data-flow decomposition: split by how data flows from one stage to the next, like a pipeline, where one thread reads, the next processes, and the next writes.''',
     Tab(180, L(0) - 34, [400, 560, 600], 72, [['Type', 'Split by', 'Example'],
                                              ['Task', 'different jobs', 'typing, spell check, autosave'],
                                              ['Data', 'parts of the data', 'each thread: 1/4 of an image'],
                                              ['Data-flow', 'stages the data passes', 'pipeline: read -> process -> write']],
         color='blue', size=30))
beat(p, '''Most real programs mix them. And the matching parallel patterns are: task-level parallelism, divide and conquer, geometric decomposition, pipeline, and wavefront, where work moves diagonally across a grid, like in the error diffusion example.''',
     T(6, 'Patterns: task-level, divide and conquer, geometric decomposition, pipeline, wavefront', size=32, color='black'),
     T(7, '(wavefront = work moves diagonally across a grid, e.g. error diffusion)', size=30, color='blue'),
     Stamp(1500, 110, 'VTU / JNTU', rot=-6, size=30))

p = page('Unit I: Important Questions', 0)
beat(p, '''Unit one important questions. Two-mark questions: what is false sharing? Write the formulas for speedup and efficiency. Define bisection width. What is a vector instruction? Differentiate S M P and D S M. State Amdahl's law.''',
     S(0, 'Part A (2 marks)', color='red', size=38),
     *Bul(1, 'What is false sharing?'), *Bul(2, 'Write the formulas for speedup and efficiency.'),
     *Bul(3, 'Define bisection width / bisection bandwidth.'), *Bul(4, 'What is a vector instruction?'),
     *Bul(5, 'Differentiate symmetric and distributed shared memory.'), *Bul(6, "State Amdahl's law."))
beat(p, '''Big questions: discuss the interconnection networks used in parallel systems. What is cache coherence? Explain snooping and directory-based protocols. Discuss S I M D and M I M D systems. Compare single-core and multi-core processors. Explain symmetric and distributed shared memory architectures. And design a parallel program, explaining each step.''',
     S(8, 'Part B (13 / 16 marks)', color='red', size=38),
     *Bul(9, 'Discuss the interconnection networks used in parallel systems.', color='black'),
     *Bul(10, 'What is cache coherence? Explain snooping and directory-based protocols.', color='black'),
     *Bul(11, 'Discuss SIMD and MIMD systems.   ·   Compare single-core and multi-core.', color='black'),
     *Bul(12, 'Explain symmetric and distributed shared memory architectures.', color='black'),
     *Bul(13, "Design a parallel program (Foster's PCAM).   ·   Amdahl / Gustafson numericals.", color='black'),
     Stamp(1500, 110, 'UNIT I', rot=-6))
