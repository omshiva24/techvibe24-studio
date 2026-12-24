# ===================================================================================== UNIT III: SHARED MEMORY PROGRAMMING WITH OpenMP
# ---------------------------------------------------------------- Topic 12
chapter(12, 'Unit three: shared memory programming with Open M P. Topic twelve: the execution and memory model.')

p = page('OpenMP and the Fork-Join Model', 12)
beat(p, '''Open M P is an A P I for shared memory parallel programming in C, C plus plus and Fortran. Instead of creating threads by hand, you add special lines called pragmas, or directives, and the compiler creates the threads for you. Open M P has three parts: compiler directives, library functions, and environment variables.''',
     S(0, 'OpenMP = an API for shared-memory parallel programming (C, C++, Fortran)'),
     T(1, '3 parts:  compiler directives (#pragma omp ...)  +  library functions  +  environment variables', size=31, color='blue'))
beat(p, '''Its execution model is fork-join. The program starts with one thread, the master thread. When it reaches a parallel region, it forks: a team of threads is created, and all of them run the region together. At the end of the region there's an implied barrier: all threads wait, then they join, and only the master continues. A program can fork and join many times.''',
     Ln([(200, L(5)), (520, L(5))], 'blue', 6), T(4, 'master', x=220, size=28, color='blue'),
     *[Ln([(520, L(5)), (600, L(3) + 40 * i)], 'green', 4) for i in range(4)],
     *[Ln([(600, L(3) + 40 * i), (1000, L(3) + 40 * i)], 'green', 5) for i in range(4)],
     *[Ln([(1000, L(3) + 40 * i), (1080, L(5))], 'green', 4) for i in range(4)],
     Ln([(1080, L(5)), (1400, L(5))], 'blue', 6),
     T(2, 'fork', x=500, size=30, font='bold', color='red'), T(2, 'join (implied barrier)', x=960, size=30, font='bold', color='red'),
     T(7, 'parallel region: a team of threads', x=600, size=30, color='green'),
     T(4, 'master again', x=1120, size=28, color='blue'),
     T(9, 'Serial part -> FORK a team -> all run the region -> implied BARRIER -> JOIN -> serial part', size=31, font='bold', color='black'),
     Stamp(1500, 110, 'IMP!', rot=-6))

p = page('OpenMP Memory Model: Shared vs Private', 12)
beat(p, '''Open M P's memory model: all threads share the same memory, but each thread can also have private data. A shared variable has one copy that every thread sees. A private variable gives each thread its own copy. By default, variables declared outside the parallel region are shared, and variables declared inside it, plus loop counters of parallel loops, are private.''',
     Tab(180, L(0) - 34, [320, 620, 620], 70, [['', 'shared', 'private'],
                                              ['copies', 'ONE copy, seen by all threads', 'each thread has its OWN copy'],
                                              ['default for', 'variables declared outside the region', 'variables declared inside + loop counters'],
                                              ['danger', 'data races if written without care', 'value is lost after the region']], color='blue', size=28))
beat(p, '''Each thread may also keep a temporary view of memory, like values in registers. Open M P makes memory consistent at certain points called flushes, which happen automatically at barriers, and at the start and end of critical sections. That's why you shouldn't read a variable another thread is writing without synchronization.''',
     T(6, 'Threads may keep a temporary view (registers). Memory is made consistent at a FLUSH:', size=31, color='black'),
     T(7, 'automatic at barriers, and at the entry and exit of critical / atomic regions', size=31, color='blue'),
     Stamp(1500, 110, 'MODEL', rot=-6))

p = page('Hello World in OpenMP', 12)
beat(p, '''Here's the first program. Include omp dot h. The pragma omp parallel line marks the block below as a parallel region, with four threads. Inside, each thread asks its own number with omp get thread num, and the team size with omp get num threads.''',
     *Code(L(0) + 6, ['#include <stdio.h>', '#include <omp.h>', 'int main() {', '    #pragma omp parallel num_threads(4)', '    {',
                      '        int id = omp_get_thread_num();      // 0, 1, 2 or 3 (private: declared inside)',
                      '        printf("Hello from thread %d of %d\\n", id, omp_get_num_threads());', '    }', '    return 0;', '}'],
           'hello_omp.c', w=1480, size=26, gap=40))
beat(p, '''Compile with gcc dash f openmp, and run. You get four lines, in any order. You can also set the number of threads without changing code, using the environment variable O M P underscore NUM underscore THREADS. Without the dash f openmp flag, the pragmas are ignored and the program simply runs on one thread.''',
     T(9, 'gcc -fopenmp hello_omp.c -o hello      ./hello', size=33, font='mono', color='black'),
     T(10, 'or set threads without changing code:   export OMP_NUM_THREADS=8', size=31, font='mono', color='blue'),
     T(11, 'Without -fopenmp the pragmas are ignored: the program runs on 1 thread.', size=31, color='red'),
     Stamp(1500, 110, 'CODE', rot=-6))

# ---------------------------------------------------------------- Topic 13
chapter(13, 'Topic thirteen: Open M P directives and work-sharing constructs.')

p = page('Work-Sharing Constructs', 13)
beat(p, '''A plain parallel region makes every thread run the same code. To split work between the threads, we use work-sharing constructs. The most used is for: it divides the iterations of a loop among the threads. With a hundred iterations and four threads, each thread gets about twenty-five. This is data parallelism.''',
     *Code(L(0) + 6, ['#pragma omp parallel for', 'for (int i = 0; i < 100; i++)', '    a[i] = b[i] + c[i];     // 4 threads: about 25 iterations each'],
           'data parallelism: for', w=1200, size=26, gap=42))
beat(p, '''Sections is for functional, or task, parallelism: different blocks of code run at the same time, each section on a different thread. Single means only one thread runs the block, any one, and the others wait at the end. Master means only the master thread runs it, and the others don't wait. And since Open M P three, there's task, for irregular work like walking a tree.''',
     *Code(L(4) + 16, ['#pragma omp parallel sections', '{', '    #pragma omp section', '        read_input();', '    #pragma omp section', '        draw_graph();', '}'],
           'functional parallelism: sections', w=760, size=26, gap=40),
     T(4, 'for: split loop iterations', x=1000, size=32, color='black'),
     T(5, 'sections: different code blocks at once', x=1000, size=32, color='black'),
     T(6, 'single: one (any) thread, others wait', x=1000, size=32, color='black'),
     T(7, 'master: master thread only, no wait', x=1000, size=32, color='black'),
     T(8, 'task: irregular work (trees, lists)', x=1000, size=32, color='black'),
     T(10, 'Restriction: a work-sharing construct', x=1000, size=30, color='red'),
     T(11, 'must be met by ALL threads of the team,', x=1000, size=30, color='red'),
     T(12, 'in the same order.', x=1000, size=30, color='red'),
     Stamp(1500, 110, 'IMP!', rot=-6))

p = page('Synchronization Directives and Clauses', 13)
beat(p, '''Open M P has its own synchronization directives. Critical: only one thread at a time runs the block. Atomic: protects one simple update, like x plus equals one, and is faster than critical. Barrier: every thread waits until all arrive. Ordered: runs that part of a loop in the original iteration order. And nowait removes the implied barrier at the end of a work-sharing construct.''',
     Tab(180, L(0) - 34, [360, 1200], 60, [['Directive', 'Meaning'],
                                          ['critical', 'one thread at a time runs the block'],
                                          ['atomic', 'one simple update (x += 1) done safely; faster than critical'],
                                          ['barrier', 'all threads wait here until every thread arrives'],
                                          ['ordered', 'this part of the loop runs in the original order'],
                                          ['nowait', 'clause: remove the implied barrier at the end of a construct']], color='blue', size=28))
beat(p, '''Then the data-sharing clauses, asked in nearly every exam. Shared: one copy for all. Private: a new, uninitialized copy per thread. Firstprivate: a private copy, initialized with the value from before the region. Lastprivate: a private copy, and the value from the last iteration is copied out after the loop. Default none forces you to declare every variable, which catches mistakes. And reduction, which is so important it gets its own page next.''',
     Tab(180, L(7) - 34, [360, 1200], 60, [['Clause', 'Meaning'],
                                          ['shared(x)', 'one copy, seen by all threads'],
                                          ['private(x)', 'a new, UNinitialized copy per thread'],
                                          ['firstprivate(x)', 'private copy, initialized from the value before the region'],
                                          ['lastprivate(x)', "private copy; the last iteration's value is copied out"],
                                          ['default(none)', 'you must declare every variable: catches mistakes']], color='green', size=28),
     Stamp(1500, 110, 'CLAUSES', rot=-6))

# ---------------------------------------------------------------- Topic 14
chapter(14, 'Topic fourteen: handling loops, scheduling, reduction and performance.')

p = page('Loop Dependences and Reduction', 14)
beat(p, '''Not every loop can be parallelized. If an iteration needs the result of an earlier iteration, that's a loop-carried dependence. For example, a of i equals a of i minus one plus b of i. Iteration five needs iteration four. Running them in parallel gives wrong answers. Loops where each iteration is independent, like a of i equals b of i plus c of i, are safe.''',
     T(0, 'SAFE:      a[i] = b[i] + c[i];      every iteration independent', size=33, font='mono', color='green'),
     T(1, 'NOT SAFE:  a[i] = a[i-1] + b[i];    iteration i needs i-1 (loop-carried dependence)', size=31, font='mono', color='red'))
beat(p, '''Now the most common pattern: sum. If all threads do sum plus equals a of i on a shared sum, it's a data race. Putting it in a critical section is correct but slow. The right way is the reduction clause. Each thread gets a private sum starting at zero, adds its own part, and at the end Open M P combines all private sums with plus, safely. Reduction works with plus, times, minus, max, min, and logical and bitwise operators.''',
     *Code(L(3) + 6, ['double sum = 0;', '#pragma omp parallel for reduction(+:sum)', 'for (int i = 0; i < n; i++)', '    sum += a[i];      // each thread: private sum, combined at the end'],
           'reduction', w=1300, size=26, gap=42),
     T(8, 'Wrong: shared sum (data race)   ·   Slow: critical   ·   Right: reduction(+:sum)', size=32, font='bold', color='black'),
     T(9, 'Operators: +  *  -  max  min  &&  ||  &  |  ^', size=31, color='blue'),
     Stamp(1500, 110, 'IMP!', rot=-6))

p = page('Loop Scheduling', 14)
beat(p, '''The schedule clause decides how loop iterations are given to threads. Static: iterations are split into equal chunks in advance, in round-robin order. It has the lowest overhead and is best when every iteration takes the same time. Dynamic: each thread grabs the next chunk when it finishes its current one. It balances uneven work, but has more overhead. Guided: like dynamic, but chunks start big and get smaller. And runtime lets the O M P underscore SCHEDULE environment variable decide.''',
     T(0, '#pragma omp parallel for schedule(kind, chunk)', size=34, font='mono', color='black'),
     Tab(180, L(1) - 20, [300, 760, 500], 62, [['kind', 'How', 'Best when'],
                                              ['static', 'equal chunks decided in advance, round robin', 'iterations take equal time'],
                                              ['dynamic', 'a thread grabs the next chunk when free', 'iterations take uneven time'],
                                              ['guided', 'like dynamic, chunks start big, then shrink', 'uneven, less overhead'],
                                              ['runtime', 'read from OMP_SCHEDULE', 'try options without recompiling']], color='blue', size=28))
beat(p, '''Example: twelve iterations, three threads, schedule static with chunk two. Thread zero gets iterations zero, one, six and seven. Thread one gets two, three, eight and nine. Thread two gets four, five, ten and eleven.''',
     T(9, 'schedule(static, 2), 12 iterations, 3 threads:', size=32, font='bold', color='black'),
     T(10, 'T0: 0 1 6 7     T1: 2 3 8 9     T2: 4 5 10 11', size=34, font='mono', color='green'),
     Stamp(1500, 110, 'NUMERICAL', rot=-6, size=30))

p = page('Library Functions and Performance', 14)
beat(p, '''The library functions you should know. omp get thread num: my thread number. omp get num threads: the team size. omp set num threads: set the team size. omp get wtime: wall-clock time in seconds, for timing. And the lock functions: omp init lock, omp set lock, omp unset lock and omp destroy lock. The environment variables: O M P NUM THREADS, O M P SCHEDULE and O M P DYNAMIC.''',
     Tab(180, L(0) - 34, [560, 1000], 58, [['Function', 'Returns / does'],
                                          ['omp_get_thread_num()', 'my thread number (0 ... n-1)'],
                                          ['omp_get_num_threads()', 'number of threads in the team'],
                                          ['omp_set_num_threads(n)', 'set the team size'],
                                          ['omp_get_wtime()', 'wall-clock time in seconds (for timing)'],
                                          ['omp_init/set/unset/destroy_lock()', 'simple locks']], color='blue', size=28),
     T(7, 'Environment variables: OMP_NUM_THREADS, OMP_SCHEDULE, OMP_DYNAMIC', size=31, font='bold', color='black'))
beat(p, '''Performance tips. Parallelize big loops, not tiny ones, because creating a team has a cost. Prefer reduction and atomic over critical. Avoid false sharing between threads. Pick the right schedule for uneven work. Use nowait to skip barriers you don't need. And always measure with omp get wtime, because a parallel version can sometimes be slower.''',
     S(9, 'Performance considerations', color='green'),
     T(10, '1. parallelize BIG loops (a team has a start-up cost)   2. reduction / atomic over critical', size=30, color='blue'),
     T(11, '3. avoid false sharing   4. right schedule for uneven work   5. nowait to skip extra barriers', size=30, color='blue'),
     T(12, '6. always measure with omp_get_wtime(): a parallel version can be slower!', size=30, color='red'),
     Stamp(1500, 110, 'TUNING', rot=-6))

p = page('Unit III: Important Questions', 0)
beat(p, '''Unit three important questions. Two marks: how are Open M P programs compiled and executed? Write a hello world program in Open M P. List the restrictions of work-sharing constructs. Differentiate shared and private variables. What is the reduction clause? And what is a pragma?''',
     S(0, 'Part A (2 marks)', color='red', size=38),
     *Bul(1, 'How are OpenMP programs compiled and executed?'), *Bul(2, 'Write a hello world program using OpenMP.'),
     *Bul(3, 'List the restrictions on work-sharing constructs.'), *Bul(4, 'Differentiate shared and private variables.'),
     *Bul(5, 'What is the reduction clause?   ·   What is a pragma?'))
beat(p, '''Big questions: explain the Open M P execution model. Explain the Open M P directives. How is data parallelism and functional parallelism handled in Open M P? Explain the ways of handling loops, including scheduling. And explain the trapezoidal rule using Open M P, which uses exactly the reduction we just saw.''',
     S(7, 'Part B (13 / 16 marks)', color='red', size=38),
     *Bul(8, 'Explain the OpenMP execution model (and memory model).', color='black'),
     *Bul(9, 'Explain the OpenMP directives and work-sharing constructs.', color='black'),
     *Bul(10, 'How are data parallelism and functional parallelism handled in OpenMP?', color='black'),
     *Bul(11, 'Explain handling loops: dependences, scheduling, reduction.', color='black'),
     *Bul(12, 'Trapezoidal rule using OpenMP (parallel for + reduction).', color='black'),
     Stamp(1500, 110, 'UNIT III', rot=-6))
