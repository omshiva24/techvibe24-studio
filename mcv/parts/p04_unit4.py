# ===================================================================================== UNIT IV: DISTRIBUTED MEMORY PROGRAMMING WITH MPI
# ---------------------------------------------------------------- Topic 15
chapter(15, 'Unit four: distributed memory programming with M P I. Topic fifteen: M P I program execution.')

p = page('MPI: Message Passing for Distributed Memory', 15)
beat(p, '''M P I, the Message Passing Interface, is the standard library for programming distributed memory systems, like clusters. Each process has its own private memory. Processes can't see each other's variables, so all sharing happens by sending and receiving messages. M P I is a library, not a language: you call its functions from C, C plus plus or Fortran.''',
     S(0, 'MPI = Message Passing Interface: a standard LIBRARY for distributed memory'),
     T(1, 'each process has private memory -> share data only by sending and receiving messages', size=32, color='blue'),
     T(2, 'called from C, C++, Fortran (libraries: MPICH, Open MPI)', size=32, color='blue'))
beat(p, '''M P I programs follow the S P M D style: single program, multiple data. You write one program, and the same program runs as many processes. Each process gets a unique number called its rank, from zero to p minus one. The program uses the rank to decide what to do, for example, if rank is zero, collect the results, else compute a part. All processes together form a communicator called M P I COMM WORLD.''',
     S(4, 'SPMD = Single Program, Multiple Data', color='black'),
     T(5, 'one program -> runs as p processes -> each has a rank: 0, 1, ..., p-1', size=32, color='blue'),
     T(6, 'if (rank == 0) collect results;  else compute my part;', size=32, font='mono', color='green'),
     T(7, 'Communicator = a group of processes that can talk. All processes: MPI_COMM_WORLD', size=31, color='blue'),
     *[Box(220 + 300 * i, L(9) - 10, 240, 70, f'rank {i}', 'blue', size=30, fill='sky') for i in range(4)],
     Box(200, L(8) - 20, 1220, 200, None, 'red'),
     T(11, 'MPI_COMM_WORLD (p = 4)', x=600, size=30, color='red'),
     Stamp(1500, 110, 'IMP!', rot=-6))

p = page('MPI Hello World: Init, Rank, Size, Finalize', 15)
beat(p, '''Every M P I program has the same skeleton. M P I Init starts M P I, and must come before any other M P I call. M P I Comm size gives the number of processes. M P I Comm rank gives my rank. And M P I Finalize cleans up at the end.''',
     *Code(L(0) + 6, ['#include <mpi.h>', '#include <stdio.h>', 'int main(int argc, char *argv[]) {', '    int rank, size;',
                      '    MPI_Init(&argc, &argv);                  // start MPI',
                      '    MPI_Comm_size(MPI_COMM_WORLD, &size);    // how many processes?',
                      '    MPI_Comm_rank(MPI_COMM_WORLD, &rank);    // which one am I?',
                      '    printf("Hello from process %d of %d\\n", rank, size);',
                      '    MPI_Finalize();                          // clean up', '    return 0;', '}'],
           'hello_mpi.c', w=1480, size=25, gap=38))
beat(p, '''To compile, use mpicc, which is gcc with the M P I libraries added. To run, use mpiexec or mpirun with dash n and the number of processes. Dash n four starts four copies of the same program. Each prints its own rank, in any order. These four processes may run on one machine, or on four different machines in a cluster: the code is the same.''',
     T(10, 'mpicc hello_mpi.c -o hello        mpiexec -n 4 ./hello', size=33, font='mono', color='black'),
     T(11, '-n 4 starts 4 copies; output order varies; same code on 1 machine or a cluster', size=31, color='blue'),
     Stamp(1500, 110, 'CODE', rot=-6))

# ---------------------------------------------------------------- Topic 16
chapter(16, 'Topic sixteen: M P I send and receive, point-to-point communication.')

p = page('MPI_Send and MPI_Recv', 16)
beat(p, '''Point-to-point communication is between exactly two processes: one sends, one receives. M P I Send takes six arguments: the address of the data, how many items, the data type, the destination rank, a tag, and the communicator. M P I Recv takes seven: the buffer, count, type, the source rank, the tag, the communicator, and a status variable.''',
     T(0, 'MPI_Send(buf, count, datatype, dest, tag, comm);', size=34, font='mono', color='black'),
     T(1, 'MPI_Recv(buf, count, datatype, source, tag, comm, &status);', size=34, font='mono', color='black'),
     Tab(180, L(2) - 10, [300, 1260], 56, [['argument', 'meaning'], ['buf', 'address of the data to send / where to put received data'],
                                          ['count, datatype', 'how many items, of which type (MPI_INT, MPI_DOUBLE, MPI_CHAR ...)'],
                                          ['dest / source', 'rank of the receiver / sender (MPI_ANY_SOURCE = from anyone)'],
                                          ['tag', 'a number to label the message (MPI_ANY_TAG = any label)'],
                                          ['comm, status', 'communicator; status tells the real source, tag and size']], color='blue', size=27))
beat(p, '''A message is received only when the communicator matches, the source matches, and the tag matches. Example: process one sends the number forty-two to process zero with tag zero, and process zero receives it. The receive buffer must be big enough, and the types must agree.''',
     *Code(L(9) + 6, ['if (rank == 1) { int x = 42; MPI_Send(&x, 1, MPI_INT, 0, 0, MPI_COMM_WORLD); }',
                      'if (rank == 0) { int y; MPI_Recv(&y, 1, MPI_INT, 1, 0, MPI_COMM_WORLD, MPI_STATUS_IGNORE); }   // y = 42'],
           'match = same communicator + source + tag', w=1540, size=24, gap=40),
     Stamp(1500, 110, 'IMP!', rot=-6))

p = page('Blocking vs Non-Blocking Communication', 16)
beat(p, '''M P I Send and M P I Recv are blocking. Recv waits until the message has arrived. Send returns when the buffer can be reused, which may mean waiting until the receiver takes it. This can cause a deadlock: if two processes both call Send to each other first, and both sends wait for a receive, both wait forever. Fixes: order them, so one sends while the other receives, use M P I Sendrecv, or use non-blocking calls.''',
     S(0, 'MPI_Send / MPI_Recv are BLOCKING', color='black'),
     T(1, 'P0: Send to P1, then Recv      P1: Send to P0, then Recv', size=30, font='mono', color='red'),
     T(2, '-> both sends may wait for a receive forever = deadlock', size=31, font='bold', color='red'),
     T(3, 'Fix: P0 sends first while P1 receives first,  or MPI_Sendrecv,  or non-blocking calls', size=31, color='green'))
beat(p, '''Non-blocking calls, M P I Isend and M P I Irecv, with I for immediate, start the communication and return at once, giving a request handle. The program can do useful work while the message travels, and then calls M P I Wait to make sure it's finished before touching the buffer. This overlaps communication with computation, which improves performance.''',
     Tab(180, L(5) - 10, [340, 610, 610], 64, [['', 'Blocking', 'Non-blocking'], ['calls', 'MPI_Send, MPI_Recv', 'MPI_Isend, MPI_Irecv + MPI_Wait'],
                                              ['returns', 'when the buffer is safe / data arrived', 'immediately (gives a request handle)'],
                                              ['benefit', 'simple to use', 'overlap communication with work'],
                                              ['risk', 'deadlock if badly ordered', 'must Wait before using the buffer']], color='blue', size=28),
     Stamp(1500, 110, 'COMPARE', rot=-6))

p = page('Example: Trapezoidal Rule with MPI', 16)
beat(p, '''The classic M P I example is the trapezoidal rule, to find the area under a curve. Let's find the integral of x squared from zero to three, using six trapezoids and three processes. The width h is three minus zero, divided by six, which is zero point five. Each process takes two trapezoids: process zero does zero to one, process one does one to two, and process two does two to three.''',
     T(0, 'Area under f(x) = x² from 0 to 3, n = 6 trapezoids, p = 3 processes', size=34, font='bold', color='black'),
     T(1, 'h = (3 - 0) / 6 = 0.5   ·   each process: n/p = 2 trapezoids', size=33, color='blue'),
     T(2, 'trapezoid area = h x ( f(left) + f(right) ) / 2', size=33, font='mono', color='black'))
beat(p, '''Process zero: h times f of zero by two, plus f of zero point five, plus f of one by two. That's zero point five times zero point seven five, so zero point three seven five. Process one: zero point five times zero point five plus two point two five plus two, which gives two point three seven five. Process two: zero point five times two plus six point two five plus four point five, which gives six point three seven five.''',
     T(4, 'P0 [0, 1]:  0.5 x (0/2 + 0.25 + 1/2)    = 0.5 x 0.75  = 0.375', size=33, font='mono', color='blue'),
     T(5, 'P1 [1, 2]:  0.5 x (1/2 + 2.25 + 4/2)    = 0.5 x 4.75  = 2.375', size=33, font='mono', color='blue'),
     T(6, 'P2 [2, 3]:  0.5 x (4/2 + 6.25 + 9/2)    = 0.5 x 12.75 = 6.375', size=33, font='mono', color='blue'))
beat(p, '''Processes one and two send their partial areas to process zero, or better, everyone calls M P I Reduce with M P I SUM. Total: zero point three seven five plus two point three seven five plus six point three seven five, which is nine point one two five. The exact answer is nine, so it's very close, and more trapezoids would make it closer.''',
     T(8, 'MPI_Reduce(&local, &total, 1, MPI_DOUBLE, MPI_SUM, 0, MPI_COMM_WORLD);', size=30, font='mono', color='black'),
     T(9, 'total = 0.375 + 2.375 + 6.375 = 9.125      (exact answer = 9)', size=36, font='bold', color='green'),
     Stamp(1500, 110, 'NUMERICAL', rot=-6, size=30))

# ---------------------------------------------------------------- Topic 17
chapter(17, 'Topic seventeen: collective communication, derived datatypes and performance evaluation.')

p = page('Collective Communication', 17)
beat(p, '''Collective communication involves all processes in a communicator at once, and every process must call the same function. They're much faster and simpler than writing many sends and receives. Broadcast: one root process sends the same data to everyone. Reduce: combine values from everyone with an operation like sum or max, and the result goes to the root. All reduce: like reduce, but every process gets the result.''',
     Tab(180, L(0) - 34, [300, 760, 500], 62, [['Function', 'What it does', 'Picture'],
                                              ['MPI_Bcast', 'root sends the SAME data to everyone', '[a] -> [a] [a] [a] [a]'],
                                              ['MPI_Reduce', 'combine all values (sum, max ...) at the root', '1 2 3 4 -> 10 at root'],
                                              ['MPI_Allreduce', 'reduce, and EVERY process gets the result', '1 2 3 4 -> 10 everywhere'],
                                              ['MPI_Scatter', 'root splits an array, one piece to each', '[a b c d] -> a | b | c | d'],
                                              ['MPI_Gather', 'collect one piece from each, at the root', 'a | b | c | d -> [a b c d]'],
                                              ['MPI_Allgather', 'gather, and everyone gets the full array', '-> [a b c d] everywhere'],
                                              ['MPI_Barrier', 'all wait until everyone arrives', '-']], color='blue', size=27))
beat(p, '''Scatter: the root splits an array into equal pieces, and sends one piece to each process. Gather is the opposite: collect one piece from each process into an array at the root. All gather: everyone gets the full array. And barrier: everyone waits until all arrive. A typical program: broadcast the input, scatter the data, compute locally, then reduce or gather the results.''',
     T(10, 'Typical program:  Bcast input -> Scatter data -> compute locally -> Reduce / Gather results', size=32, font='bold', color='green'),
     T(11, 'Point-to-point = 2 processes.  Collective = ALL processes in the communicator must call it.', size=31, color='red'),
     Stamp(1500, 110, 'IMP!', rot=-6))

p = page('MPI Derived Datatypes', 17)
beat(p, '''Sending three separate values, like a, b and n, needs three messages, and each message has a fixed start-up cost. A derived datatype lets us describe a mix of items as one new type, and send everything in a single message. You build it, commit it, use it, and free it.''',
     T(0, 'Problem: send a (double), b (double), n (int) = 3 messages, each with a start-up cost', size=32, color='red'),
     T(1, 'Solution: a derived datatype = describe them as ONE new type -> send ONE message', size=32, font='bold', color='green'),
     *Flow(180, L(2) + 10, ['build', 'MPI_Type_commit', 'use in Send / Bcast', 'MPI_Type_free'], w=340, h=70, gap=60, color='blue', size=28, fill='sky'))
beat(p, '''The builders: M P I Type contiguous, for a block of identical items. M P I Type vector, for equally spaced items, like one column of a matrix. M P I Type indexed, for items at different positions. And M P I Type create struct, for items of different types, given their counts, their byte offsets, called displacements, and their types.''',
     Tab(180, L(5), [560, 1000], 60, [['Builder', 'For'], ['MPI_Type_contiguous', 'a block of identical items'],
                                     ['MPI_Type_vector', 'equally spaced items (e.g. a column of a matrix)'],
                                     ['MPI_Type_indexed', 'items at different positions'],
                                     ['MPI_Type_create_struct', 'items of DIFFERENT types: counts + displacements + types']], color='blue', size=28),
     Stamp(1500, 110, 'DERIVED', rot=-6))

p = page('Performance Evaluation of MPI Programs', 17)
beat(p, '''To evaluate performance, we time the parallel part. Call M P I Barrier first, so all processes start together, then M P I Wtime, which returns wall-clock time in seconds. Do the work, then Wtime again. Each process gets its own elapsed time, and since the program is only finished when the slowest process finishes, we take the maximum, using M P I Reduce with M P I MAX.''',
     *Code(L(0) + 6, ['MPI_Barrier(MPI_COMM_WORLD);            // start together', 'double start = MPI_Wtime();',
                      '/* ... parallel work ... */', 'double local = MPI_Wtime() - start;',
                      'MPI_Reduce(&local, &elapsed, 1, MPI_DOUBLE, MPI_MAX, 0, MPI_COMM_WORLD);   // slowest one'],
           'timing an MPI program', w=1500, size=25, gap=40))
beat(p, '''Then compute speedup and efficiency, exactly as in unit one. Typical results: with small inputs, adding processes doesn't help much, because communication costs more than the work saved. With large inputs, speedup gets close to linear. So, M P I programs are usually more efficient on bigger problems: that's weak scalability in action. Also, run each timing several times and take the minimum, because other programs can disturb the measurement.''',
     T(7, 'Then: speedup = T_serial / T_parallel,  efficiency = speedup / p', size=33, font='bold', color='black'),
     T(8, 'small input: communication cost > work saved -> poor speedup', size=31, color='red'),
     T(9, 'large input: speedup close to linear (weak scalability)', size=31, color='green'),
     T(10, 'Time each run several times; report the MINIMUM.', size=31, color='blue'),
     Stamp(1500, 110, 'TIMING', rot=-6))

p = page('Unit IV: Important Questions', 0)
beat(p, '''Unit four important questions. Two marks: what is M P I? What are M P I Init and M P I Finalize? What is a communicator? Differentiate point-to-point and collective communication. What is a derived datatype? What is M P I Wtime used for?''',
     S(0, 'Part A (2 marks)', color='red', size=38),
     *Bul(1, 'What is MPI?   ·   What do MPI_Init and MPI_Finalize do?'), *Bul(2, 'What is a communicator? What is MPI_COMM_WORLD?'),
     *Bul(3, 'Differentiate point-to-point and collective communication.'), *Bul(4, 'What is a derived datatype?'),
     *Bul(5, 'What is MPI_Wtime used for?'))
beat(p, '''Big questions: explain M P I program execution in detail. Explain M P I Send and M P I Recv. Discuss collective communication with diagrams. Explain derived datatypes. And discuss the performance evaluation of M P I programs. The trapezoidal rule with M P I is also asked very often.''',
     S(7, 'Part B (13 / 16 marks)', color='red', size=38),
     *Bul(8, 'Explain MPI program execution in detail.', color='black'), *Bul(9, 'Explain MPI_Send and MPI_Recv (blocking vs non-blocking).', color='black'),
     *Bul(10, 'Discuss collective communication with diagrams.', color='black'), *Bul(11, 'Explain MPI derived datatypes.', color='black'),
     *Bul(12, 'Discuss performance evaluation.   ·   Trapezoidal rule with MPI.', color='black'),
     Stamp(1500, 110, 'UNIT IV', rot=-6))
