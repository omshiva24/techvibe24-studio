# ===================================================================================== UNIT II: PARALLEL PROGRAM CHALLENGES
# ---------------------------------------------------------------- Topic 8
chapter(8, 'Unit two: parallel program challenges. Topic eight: data races and critical sections.')

p = page('A Data Race, Step by Step', 8)
beat(p, '''When threads share data, things can go wrong. The most famous problem is a data race. Two threads both run count plus plus, on a shared count that starts at zero. We expect two. But count plus plus is not one step. The processor does three steps: load count into a register, add one, and store it back.''',
     S(0, 'Shared: count = 0.  Thread A and Thread B both run  count++', color='black'),
     T(1, 'count++ is really 3 steps:  1. load count   2. add 1   3. store count', size=34, color='blue'))
beat(p, '''Now look at this unlucky order. Thread A loads zero. Then thread B also loads zero. A adds one and stores one. B adds one and stores one. Final answer: one, not two. One update is lost. That's a data race: two threads access the same variable at the same time, at least one of them writes, and nothing controls the order. The result depends on timing, so the bug appears randomly, which makes it very hard to find.''',
     Tab(180, L(2) - 30, [200, 520, 520, 300], 60, [['time', 'Thread A', 'Thread B', 'count'],
                                                   ['1', 'load count (0)', '', '0'], ['2', '', 'load count (0)', '0'],
                                                   ['3', 'add 1, store -> 1', '', '1'], ['4', '', 'add 1, store -> 1', '1 (not 2!)']],
         color='blue', size=28),
     T(8, 'Data race = 2+ threads access the same variable at the same time, at least one writes, no ordering', size=31, font='bold', color='red'),
     T(9, 'Result depends on timing: the bug appears randomly and is hard to find.', size=31, color='black'))
beat(p, '''The fix is a critical section: a piece of code that only one thread may run at a time. We protect count plus plus with a lock, so the three steps happen together, with no other thread in between. Simple rule: every access to shared, writable data must be protected. And keep critical sections short, because while one thread is inside, the others wait.''',
     T(11, 'Fix: a critical section = code only ONE thread may run at a time (protect it with a lock)', size=31, color='green'),
     T(12, 'lock(m);  count++;  unlock(m);     Keep critical sections SHORT: others wait outside.', size=31, font='mono', color='black'),
     Stamp(1500, 110, 'IMP!', rot=-6))

p = page('Synchronization and Data Sharing', 8)
beat(p, '''So, synchronization means controlling the order in which threads run certain steps, so shared data stays correct. Two kinds. Mutual exclusion: only one thread at a time in a critical section. And condition synchronization: a thread waits until some condition is true, like waiting until a queue has data.''',
     S(0, 'Synchronization = controlling the order threads run steps, so shared data stays correct', size=36),
     *Bul(1, 'Mutual exclusion: only one thread at a time inside a critical section'),
     *Bul(2, 'Condition synchronization: wait until a condition is true (e.g. queue not empty)'))
beat(p, '''Good data sharing design avoids sharing where possible. Give each thread its own private copy of the data, and combine at the end. That's how sum, maximum and similar results are best computed: each thread makes a private partial sum, and only the final combine step is synchronized. Less sharing means fewer locks, less waiting and fewer bugs. Also, data structures matter: a shared queue or list must be thread safe, or each thread should have its own.''',
     S(4, 'Best practice: share as little as possible', color='green'),
     T(5, 'private partial sums per thread -> combine once at the end (only this step is synchronized)', size=31, color='blue'),
     T(6, 'fewer shared variables = fewer locks = less waiting = fewer bugs', size=31, color='blue'),
     T(7, 'shared data structures (queues, lists) must be thread-safe, or give each thread its own', size=31, color='blue'),
     Stamp(1500, 110, 'DESIGN', rot=-6))

# ---------------------------------------------------------------- Topic 9
chapter(9, 'Topic nine: synchronization primitives. Mutexes, locks, semaphores and barriers.')

p = page('Mutexes and Locks', 9)
beat(p, '''Synchronization primitives are the basic tools the system gives us. The first is a mutex, short for mutual exclusion. A mutex has two states, locked and unlocked. A thread calls lock before the critical section. If the mutex is free, it gets it. If not, it waits. After the critical section, it calls unlock, and one waiting thread can go in. Only the thread that locked a mutex should unlock it.''',
     *Code(L(0) + 6, ['pthread_mutex_t m = PTHREAD_MUTEX_INITIALIZER;', '', 'pthread_mutex_lock(&m);     // wait until free, then take it',
                      'count++;                    // critical section', 'pthread_mutex_unlock(&m);   // let the next thread in'],
           'mutex (POSIX threads)', w=1250, size=26, gap=42))
beat(p, '''There are a few kinds of locks. A spin lock keeps checking in a loop, burning C P U time, but reacts fastest, so it's good only for very short waits. A blocking mutex puts the waiting thread to sleep, which saves C P U, but waking up costs time. A reader-writer lock allows many readers at the same time, but only one writer. And a recursive, or nestable, lock can be taken again by the same thread without deadlocking itself.''',
     Tab(180, L(6) - 30, [380, 1180], 62, [['Lock type', 'How it waits / when to use'],
                                          ['spin lock', 'keeps checking in a loop: fast, wastes CPU; only for very short waits'],
                                          ['mutex (blocking)', 'waiting thread sleeps: saves CPU, wake-up costs time'],
                                          ['reader-writer lock', 'many readers together, OR one writer alone'],
                                          ['recursive / nestable', 'the same thread may lock it again without deadlock']], color='blue', size=28),
     Stamp(1500, 110, 'LOCKS', rot=-6))

p = page('Semaphores and Barriers', 9)
beat(p, '''A semaphore is a counter with two operations. Wait, also called P or down: if the count is more than zero, decrease it and continue, otherwise block. Signal, also called V or up: increase the count and wake a waiting thread. A binary semaphore has values zero and one, like a mutex. A counting semaphore starts at some number n, and lets up to n threads in at once, for example, five database connections. One difference from a mutex: any thread may signal a semaphore, not only the one that waited.''',
     T(0, 'Semaphore = a counter with two operations:', size=36, font='bold', color='black'),
     T(1, 'wait (P, down): if count > 0 then count--, else block', size=32, font='mono', color='blue'),
     T(2, 'signal (V, up): count++, wake one waiting thread', size=32, font='mono', color='blue'),
     T(3, 'Binary semaphore: 0 or 1 (like a mutex)   ·   Counting semaphore: up to n threads (e.g. 5 DB connections)', size=29, color='black'),
     T(4, 'Unlike a mutex, ANY thread may signal a semaphore.', size=31, color='red'))
beat(p, '''A barrier is a meeting point. Each thread that reaches the barrier waits there, until all threads have arrived. Then all continue together. Barriers are used between phases of a program: for example, every thread must finish computing step one of a simulation before anyone starts step two, because step two needs all of step one's results.''',
     *[e for i in range(4) for e in (T(0, f'T{i}', x=200, y=L(7) + 60 * i, size=30, color='blue'), Ln([(260, L(7) + 60 * i - 10), (300 + 160 * (i + 1), L(7) + 60 * i - 10)], 'blue', 5))],
     Ln([(980, L(6) + 20), (980, L(10) + 10)], 'red', 7),
     T(6, 'barrier', x=1000, size=32, font='bold', color='red'),
     T(8, 'everyone waits here until all arrive,', x=1040, size=30, color='black'), T(9, 'then all continue together', x=1040, size=30, color='black'),
     T(12, 'Use: between phases (finish step 1 everywhere before anyone starts step 2)', size=31, color='green'),
     Stamp(1500, 110, 'IMP!', rot=-6))

# ---------------------------------------------------------------- Topic 10
chapter(10, 'Topic ten: deadlocks and livelocks.')

p = page('Deadlock: Threads Waiting Forever', 10)
beat(p, '''A deadlock is when two or more threads wait for each other forever, so none can continue. Classic example. Thread A locks L one, then wants L two. Thread B locks L two, then wants L one. A holds L one and waits for L two. B holds L two and waits for L one. Neither will ever let go. The program just freezes.''',
     Box(240, L(1) - 30, 260, 80, 'Thread A', 'blue', size=32, fill='sky'), Box(1000, L(1) - 30, 260, 80, 'Thread B', 'blue', size=32, fill='sky'),
     Box(240, L(4) - 30, 260, 80, 'Lock L1', 'green', size=32, fill='green'), Box(1000, L(4) - 30, 260, 80, 'Lock L2', 'green', size=32, fill='green'),
     Arr(370, L(4) - 30, 370, L(1) + 50, 'green', 'holds', lx=-110, ly=0),
     Arr(1130, L(4) - 30, 1130, L(1) + 50, 'green', 'holds', lx=75, ly=0),
     Arr(500, L(1) + 20, 1000, L(4) - 10, 'red'),
     Arr(1000, L(1) + 20, 500, L(4) - 10, 'red'),
     T(6, 'red arrows:  A waits for L2,  B waits for L1', x=480, size=30, color='red'),
     T(1, 'circular wait', x=1350, size=32, font='bold', color='red'), T(2, '= deadlock', x=1350, size=32, font='bold', color='red'))
beat(p, '''A deadlock needs all four Coffman conditions at the same time. Mutual exclusion: a resource can be held by only one thread. Hold and wait: a thread holds one resource while waiting for another. No preemption: a resource can't be taken away by force. And circular wait: a cycle of threads, each waiting for the next. Break any one condition, and deadlock can't happen. The easiest fix in practice: lock ordering. Every thread takes locks in the same fixed order, for example always L one before L two. Then a cycle is impossible.''',
     S(7, '4 conditions (all needed):', color='black'),
     T(8, '1. mutual exclusion   2. hold and wait   3. no preemption   4. circular wait', size=33, color='blue'),
     T(10, 'Break ANY one -> no deadlock.  Easiest: lock ordering (always L1 before L2).', size=33, font='bold', color='green'),
     T(11, 'Other ways: try-lock with back-off, or take all locks at once', size=31, color='blue'),
     Stamp(1500, 110, 'IMP!', rot=-6))

p = page('Livelock and Priority Inversion', 10)
beat(p, '''A livelock is like a deadlock, but the threads are not sleeping: they keep changing state, yet make no progress. Imagine two people in a corridor. Both step left to let the other pass, then both step right, then left again, forever. In code, this happens when threads try to get a lock, fail, release everything, and retry at exactly the same moment. The fix: add a random wait before retrying, so they stop matching each other.''',
     S(0, 'Livelock = threads keep acting, but make NO progress', color='black'),
     T(1, 'Like two people in a corridor: both step left, both step right, forever.', size=32, color='blue'),
     T(2, 'Code: try lock -> fail -> release -> retry, at the same moment, again and again', size=32, color='blue'),
     T(3, 'Fix: wait a RANDOM time before retrying (back-off)', size=34, font='bold', color='green'),
     Tab(180, L(5) - 30, [400, 580, 580], 62, [['', 'Deadlock', 'Livelock'], ['threads are', 'blocked (sleeping)', 'running, changing state'],
                                              ['progress', 'none', 'none'], ['CPU use', 'none', 'high (busy)']], color='blue', size=28))
beat(p, '''One more problem that V T U and some others ask: priority inversion. A low-priority thread holds a lock. A high-priority thread needs that lock, so it waits. Then a medium-priority thread, which doesn't need the lock, keeps the low one from running. So the high-priority thread is effectively stuck behind a medium one. The fix is priority inheritance: while the low thread holds the lock, it temporarily gets the high priority, finishes quickly and releases the lock.''',
     S(10, 'Priority inversion (VTU and others)', color='red'),
     T(11, 'Low holds the lock -> High waits for it -> Medium keeps Low from running -> High is stuck', size=30, color='black'),
     T(12, 'Fix: priority inheritance (Low temporarily gets High priority until it unlocks)', size=31, font='bold', color='green'),
     Stamp(1500, 110, 'COMPARE', rot=-6))

# ---------------------------------------------------------------- Topic 11
chapter(11, 'Topic eleven: communication between threads.')

p = page('Condition Variables', 11)
beat(p, '''Threads often need to tell each other: something is ready. Checking a variable again and again in a loop wastes C P U. A condition variable solves this. A thread that must wait calls wait. It goes to sleep, and the mutex is released while it sleeps. Another thread, when the condition becomes true, calls signal to wake one waiter, or broadcast to wake all of them.''',
     T(0, 'Condition variable: sleep until another thread says "it\'s ready"', size=36, font='bold', color='black'),
     *Code(L(1) + 6, ['// consumer                          // producer',
                      'lock(m);                             lock(m);',
                      'while (queue is empty)               add item to queue;',
                      '    wait(cond, m);   // sleep         signal(cond);   // wake a waiter',
                      'take item;                           unlock(m);',
                      'unlock(m);'], 'producer-consumer with a condition variable', w=1400, size=26, gap=42))
beat(p, '''This is the producer-consumer pattern, a favourite exam example. Two rules to remember. Always use a condition variable together with a mutex. And always check the condition in a while loop, not an if, because a thread can wake up and find the condition false again, which is called a spurious wakeup.''',
     T(9, 'Rule 1: always use it together with a mutex', size=33, color='green'),
     T(10, 'Rule 2: check the condition in a WHILE loop (spurious wake-ups happen)', size=33, color='green'),
     Stamp(1500, 110, 'IMP!', rot=-6))

p = page('Signals, Message Queues and Pipes', 11)
beat(p, '''The syllabus lists three more ways to communicate. Signals: a short notification sent to a process or thread, like SIGINT when you press control C. They carry no data, just the signal number, and run a handler function. Message queues: the sender puts a message into a queue, and the receiver takes messages out, in order, even if they don't run at the same time. And pipes: a one-way byte stream. One end writes, the other end reads, first in first out, like the pipe symbol in a Linux shell.''',
     Tab(180, L(0) - 34, [380, 620, 560], 72, [['Method', 'What it is', 'Example'],
                                              ['Signal', 'a short notification, no data', 'SIGINT when you press Ctrl+C'],
                                              ['Message queue', 'messages stored in order, read later', 'mq_send() / mq_receive()'],
                                              ['Pipe', 'one-way byte stream, FIFO', 'ls | grep txt']], color='blue', size=30))
beat(p, '''Quick summary: shared memory with mutexes and condition variables is fastest for threads in one process. Message queues and pipes are better when you want loose coupling, or communication between processes.''',
     T(6, 'Threads in one process: shared memory + mutex + condition variables (fastest)', size=32, color='black'),
     T(7, 'Loose coupling or between processes: message queues, pipes', size=32, color='black'),
     Stamp(1500, 110, 'LIST', rot=-6))

p = page('POSIX Threads (Pthreads) Basics', 11)
beat(p, '''Many universities also want the basic thread A P I. In POSIX threads, or Pthreads, you create a thread with pthread create, giving it a function to run and an argument. You wait for it to finish with pthread join. Here, four threads each print their number. Compile with the dash l pthread flag. Windows has similar functions, like CreateThread and WaitForSingleObject, and the idea is the same.''',
     *Code(L(0) + 6, ['#include <pthread.h>', '#include <stdio.h>',
                      'void *work(void *arg) { long id = (long) arg; printf("thread %ld\\n", id); return NULL; }',
                      'int main() {', '    pthread_t t[4];',
                      '    for (long i = 0; i < 4; i++) pthread_create(&t[i], NULL, work, (void *) i);',
                      '    for (int i = 0; i < 4; i++)  pthread_join(t[i], NULL);', '    return 0;', '}'],
           'hello.c', w=1480, size=25, gap=40),
     T(9, 'gcc hello.c -o hello -lpthread     ->   the 4 lines may print in any order', size=31, font='mono', color='black'),
     T(10, 'Windows: CreateThread() and WaitForSingleObject() do the same jobs.', size=31, color='blue'))
beat(p, '''Notice the output order changes from run to run. Threads are scheduled by the operating system, so never assume an order unless you synchronize.''',
     T(12, 'Never assume an order between threads unless you synchronize them.', size=34, font='bold', color='red'),
     Stamp(1500, 110, 'CODE', rot=-6))

p = page('Unit II: Important Questions', 0)
beat(p, '''Unit two important questions. Two marks: define a data race. What is a critical section? Differentiate deadlock and livelock. What is a barrier? Differentiate a mutex and a semaphore. What is a condition variable?''',
     S(0, 'Part A (2 marks)', color='red', size=38),
     *Bul(1, 'Define a data race.'), *Bul(2, 'What is a critical section?'), *Bul(3, 'Differentiate deadlock and livelock.'),
     *Bul(4, 'What is a barrier?'), *Bul(5, 'Differentiate a mutex and a semaphore.'), *Bul(6, 'What is a condition variable?'))
beat(p, '''Big questions: define a thread and discuss communication between threads. Explain deadlocks, livelocks and data races with examples. Explain the synchronization primitives used in parallel programming. And discuss how data structures and data sharing affect the performance of parallel programs.''',
     S(8, 'Part B (13 / 16 marks)', color='red', size=38),
     *Bul(9, 'Define a thread. Discuss communication between threads.', color='black'),
     *Bul(10, 'Explain (a) deadlocks (b) livelocks (c) data races, with examples.', color='black'),
     *Bul(11, 'Explain the synchronization primitives: mutex, locks, semaphores, barriers.', color='black'),
     *Bul(12, 'How do data structures and data sharing affect parallel performance?', color='black'),
     Stamp(1500, 110, 'UNIT II', rot=-6))
