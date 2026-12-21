# ===================================================================================== TOPIC 5: PROCESSES, SCHEDULING, DEADLOCK
chapter(5, 'Topic five. Processes, CPU scheduling, synchronization and deadlock. This half of operating systems gave at least seven of the fourteen O S questions in 2025, and most were one-line definitions.')

p = page('Processes, Threads and Process States', 5)
ST = {'New': (180, L(2) - 50), 'Ready': (560, L(2) - 50), 'Running': (960, L(2) - 50), 'Terminated': (1380, L(2) - 50), 'Waiting': (760, L(6) - 30)}
beat(p, '''A process is a program that is running. It moves through states. It's created as new, then admitted to the ready queue. The scheduler dispatches it to running. When it finishes, it's terminated.''',
     *[Ell(x, y, 290, 84, k, 'blue' if k != 'Waiting' else 'red', size=32) for k, (x, y) in ST.items() if k != 'Waiting'],
     Arr(470, L(2) - 8, 560, L(2) - 8, 'black', 'admit', ly=-56), Arr(850, L(2) - 8, 960, L(2) - 8, 'black', 'dispatch', ly=-56),
     Arr(1250, L(2) - 8, 1380, L(2) - 8, 'black', 'exit', ly=-56))
beat(p, '''While running, if it needs input or output, it goes to waiting. When the input or output is done, it goes back to ready, not straight to running. And if a time slice ends, an interrupt sends it from running back to ready.''',
     Ell(*ST['Waiting'], 290, 84, 'Waiting', 'red', size=32),
     Arr(1060, L(2) + 40, 1000, L(6) - 30, 'red', 'I/O or event wait', lx=150, ly=0),
     Arr(820, L(6) - 20, 720, L(2) + 40, 'green', 'I/O done', lx=-110, ly=0),
     Arr(990, L(2) + 44, 790, L(2) + 44, 'grey', 'interrupt', curve=-60, ly=26))
beat(p, '''The O S keeps a record of each process in a P C B, a process control block: its state, its registers, its program counter, its memory, and its open files. A thread is a lighter unit of work inside a process. Threads share the process's code, data and files, but each thread has its own stack, registers and program counter.''',
     *Bul(9, 'PCB (process control block): state, registers, program counter, memory, open files'),
     *Bul(10, 'Thread: lighter unit inside a process'),
     T(11, 'shares: code, data, files          own: stack, registers, program counter', x=234, size=32, color='green'),
     Stamp(1500, 120, 'STATES', rot=-6))

p = page('Schedulers and CPU Scheduling', 5)
beat(p, '''There are three schedulers. The long-term, or job scheduler, decides which jobs enter memory. The short-term scheduler, also called the C P U scheduler, picks the next ready process to run, many times a second. And the medium-term scheduler swaps processes out of memory and back in.''',
     T(0, 'Long-term = job scheduler: which jobs enter memory', size=32, color='black'),
     T(1, 'Short-term = [r:CPU scheduler]: picks the next ready process to run', size=32, color='black'),
     T(2, 'Medium-term: swaps processes out of memory and back', size=32, color='black'))
beat(p, '''Preemptive means the O S can take the C P U away from a running process. Non-preemptive means the process keeps it until it finishes or waits. Now the algorithms. F C F S is never preemptive, and one long job makes everyone wait: the convoy effect. S J F gives the lowest average waiting time. S R T F is the preemptive version of S J F. Priority scheduling can starve low-priority jobs, and the fix is aging. And round robin gives each process a fixed time quantum in turn.''',
     Tab(180, L(3) + 10, [330, 230, 1040], 54, [
         ['Algorithm', 'Preemptive?', 'Key point'],
         ['FCFS', 'never', 'simple; one long job makes everyone wait (convoy effect)'],
         ['SJF', 'no', 'lowest average waiting time; needs burst times in advance'],
         ['SRTF', 'yes', 'preemptive version of SJF'],
         ['Priority', 'either', 'low priority can starve; fix = aging'],
         ['Round Robin', 'yes', 'fixed time quantum in turn; good for time-sharing']],
         color='blue', size=28, colors={(1, 1): 'red'}, fills={(0, c): 'sky' for c in range(3)}))
beat(p, '''And the two formulas for numericals. Turnaround time is completion time minus arrival time. Waiting time is turnaround time minus burst time.''',
     Box(180, L(12) - 46, 1440, 76, None, 'green', fill='green'),
     T(12, 'Turnaround = Completion − Arrival        Waiting = Turnaround − Burst', x=210, size=34, font='bold', color='black'),
     Stamp(1500, 120, 'FORMULAS', rot=-6))

p = page('Synchronization and Deadlock', 5)
beat(p, '''A race condition happens when two processes change shared data at the same time, and the result depends on who runs first. The code that touches shared data is the critical section. A correct solution needs three things: mutual exclusion, progress, and bounded waiting.''',
     *Bul(0, 'Race condition: shared data changed at once; result depends on order'),
     *Bul(1, 'Critical section needs: mutual exclusion · progress · bounded waiting'))
beat(p, '''A semaphore is an integer used for locking. Wait, also called P, decreases it, and blocks if nothing is available. Signal, also called V, increases it and wakes a waiting process. The classic problems, producer consumer, readers writers, and dining philosophers, are all solved with semaphores.''',
     *Bul(3, 'Semaphore: wait() = P (decrease, may block),  signal() = V (increase, wake)'),
     *Bul(4, 'Classic problems: producer–consumer · readers–writers · dining philosophers'))
beat(p, '''Deadlock is when each process in a group holds a resource, and waits for one held by another, so nobody can move. It needs all four conditions at the same time: mutual exclusion, hold and wait, no preemption, and circular wait. Break any one, and deadlock is impossible.''',
     Box(180, L(6) - 40, 1500, 130, None, 'red', fill='pink'),
     T(6, 'Deadlock needs ALL FOUR at once:', x=210, size=34, font='bold', color='black'),
     T(7, 'mutual exclusion · hold and wait · no preemption · circular wait', x=210, size=34, color='red'))
beat(p, '''And there are four ways to handle it. Prevention breaks one of the conditions. Avoidance, using the Banker's algorithm, keeps the system in a safe state. Detection and recovery finds the deadlock and then kills processes or takes back resources. Or the system just ignores it.''',
     Tab(180, L(9) - 10, [400, 1100], 50, [['Method', 'How'], ['Prevention', 'break one of the four conditions'], ['Avoidance', "Banker's algorithm keeps a safe state"],
                                         ['Detection + recovery', 'find it, then kill processes or take resources back'], ['Ignore', 'the "ostrich" approach']],
         color='blue', size=28, fills={(0, 0): 'sky', (0, 1): 'sky'}))

p = page('PYQs: Scheduling One-Liners', 5)
beat(p, '''Now the previous year questions. From 2026: which scheduling algorithm cannot be preemptive? The answer is first come first served. Once F C F S gives the C P U to a process, it never takes it back. S J F has a preemptive form, S R T F, and priority and round robin can both preempt.''',
     T(0, '[2026]  Which scheduling algorithm cannot be preemptive?', size=32, font='bold', color='red'),
     T(1, 'SJF → SRTF;  Priority and RR can preempt;  FCFS never does.', size=32, color='blue'),
     *Ans(2, 'Answer: First Come First Served'))
beat(p, '''2025, question forty: which algorithm picks the process with the shortest C P U burst? F C F S, S J F, round robin, or priority? Obviously, shortest job first.''',
     T(4, '[2025 Q40]  Which algorithm picks the shortest CPU burst?  (FCFS, SJF, RR, Priority)', size=32, font='bold', color='red'),
     *Ans(5, 'Answer: SJF'))
beat(p, '''Question thirty-six: which scheduler is called the C P U scheduler? Short-term, long-term, medium-term, or asymmetric? It's the short-term scheduler, because it picks the next process for the C P U many times a second. The long-term scheduler is the job scheduler.''',
     T(7, '[2025 Q36]  Which is called the CPU scheduler?  (short-term, long-term, medium-term, asymmetric)', size=31, font='bold', color='red'),
     T(8, 'Short-term picks the next process many times a second. Long-term = job scheduler.', size=32, color='blue'),
     *Ans(9, 'Answer: the short-term scheduler'), Stamp(1500, 120, '3 IN 1', rot=-6))

p = page('PYQs: Deadlock One-Liners', 5)
beat(p, '''Question thirty-seven: processes wait forever for resources held by each other. Is this pooling, deadlock, thrashing, or paging? Deadlock. Thrashing is something else: the system spends more time swapping pages than doing work.''',
     T(0, '[2025 Q37]  Processes wait forever for each other\'s resources: Pooling, Deadlock, Thrashing, Paging?', size=30, font='bold', color='red'),
     T(1, 'Thrashing = more time swapping pages than working.', size=32, color='blue'), *Ans(2, 'Answer: Deadlock'))
beat(p, '''Question forty-one: the dining philosophers problem is solved using semaphores, overlays, mutual exclusion, or bounded waiting? Semaphores. Each chopstick is a semaphore. Mutual exclusion and bounded waiting are requirements, not tools.''',
     T(4, '[2025 Q41]  Dining philosophers is solved using: semaphores, overlays, mutual exclusion, bounded waiting?', size=30, font='bold', color='red'),
     T(5, 'Each chopstick = a semaphore. Mutual exclusion and bounded waiting are requirements.', size=32, color='blue'), *Ans(6, 'Answer: Semaphores'))
beat(p, '''Question forty-two asked about the four conditions. The key fact: deadlock can happen only if all four hold at the same time. Question forty-three: which method recovers from a deadlock that has already happened? Process termination. The Banker's algorithm is avoidance, which works before a deadlock happens, so it's a trap option.''',
     T(8, '[2025 Q42]  The four conditions: deadlock only if ALL FOUR hold at the same time.', size=30, font='bold', color='red'),
     T(10, '[2025 Q43]  Recovery from an existing deadlock?  (termination, non-preemption, Banker\'s, circular wait)', size=30, font='bold', color='red'),
     T(11, "Banker's = avoidance (before deadlock) → trap!", size=32, color='blue'),
     *Ans(12, 'Answer: process termination'), Stamp(1500, 120, 'TRAP!', rot=-6))

p = page('PYQ 2025 Q48: The Critical Section', 5)
beat(p, '''Question forty-eight: put these in order: entry section, critical section, remainder section, exit section.''',
     *Q(0, '[2025 Q48]', 'Put in order: entry section, critical section, remainder section, exit section.')[0])
beat(p, '''Think of a single bathroom. First you ask for the key: that's the entry section. Then you use the shared resource: the critical section. Then you give back the key: the exit section. And then you do your other work: the remainder section.''',
     *Flow(180, L(4), ['Entry', 'Critical', 'Exit', 'Remainder'], w=330, h=84, gap=80, color='blue', size=34, fill='sky'),
     T(7, 'ask for the lock       use shared data       release the lock       other work', x=200, size=30, color='green'),
     *Ans(9, 'Answer: entry → critical → exit → remainder'))
beat(p, '''In code, the entry and exit sections are the wait and signal calls on a semaphore. Wait mutex, then the critical section, then signal mutex, and then the remainder.''',
     *Code(L(10) + 10, ['do {  wait(mutex);    /* entry */', '      critical section', '      signal(mutex);  /* exit */', '      remainder section  } while (true);'], 'with a semaphore', w=900, size=26, gap=40))

p = page('Practice: FCFS, SJF and SRTF with Gantt Charts', 5)
beat(p, '''Now a numerical. Three processes: P1 arrives at zero with burst five. P2 arrives at one with burst three. P3 arrives at two with burst one. Find the average waiting time for F C F S, S J F and S R T F.''',
     T(0, '[Practice]  P1 (arrival 0, burst 5),  P2 (arrival 1, burst 3),  P3 (arrival 2, burst 1)', size=32, font='bold', color='black'))
beat(p, '''F C F S runs them in arrival order: P1 from zero to five, P2 from five to eight, P3 from eight to nine. Waiting times: P1 zero, P2 five minus one, four, P3 eight minus two, six. Average: ten by three, three point three three.''',
     T(2, 'FCFS', size=34, font='bold', color='red'), Gantt(420, L(1) + 30, 110, 60, [('P1', 0, 5), ('P2', 5, 8), ('P3', 8, 9)], 'blue'),
     T(2, 'waits 0, 4, 6 → [r:3.33]', x=1460, size=32, color='black'))
beat(p, '''S J F, non-preemptive: at time zero only P1 is there, so it runs to five. Then the shortest waiting job is P3, from five to six, and then P2, from six to nine. Waits: zero, five, and three. Average eight by three, two point six seven.''',
     T(5, 'SJF', size=34, font='bold', color='red'), Gantt(420, L(4) + 30, 110, 60, [('P1', 0, 5), ('P3', 5, 6), ('P2', 6, 9)], 'blue'),
     T(5, 'waits 0, 5, 3 → [r:2.67]', x=1460, size=32, color='black'))
beat(p, '''S R T F is preemptive. At time one, P2 arrives with burst three, less than P1's remaining four, so P2 takes the C P U. At time two, P3 arrives with burst one, less than P2's remaining two, so P3 runs. Then P2 finishes, and P1 runs last. Waits: four, one and zero. Average five by three, one point six seven. The lowest, as expected.''',
     T(8, 'SRTF', size=34, font='bold', color='red'), Gantt(420, L(7) + 30, 110, 60, [('P1', 0, 1), ('P2', 1, 2), ('P3', 2, 3), ('P2', 3, 5), ('P1', 5, 9)], 'blue'),
     T(8, 'waits 4, 1, 0 → [r:1.67]', x=1460, size=32, color='black'),
     T(11, 'Waiting = Completion − Arrival − Burst.   e.g. SRTF P1: 9 − 0 − 5 = 4', size=32, color='green'),
     Stamp(1500, 120, 'GANTT', rot=-6))

p = page("Practice: Banker's Algorithm", 5)
beat(p, '''And the Banker's algorithm. Five processes, three resource types, and available equals three, three, two. Is the system safe? First, find need: max minus allocation, for every process.''',
     T(0, "[Practice]  Available = (3, 3, 2).  Is the system safe?", size=32, font='bold', color='black'),
     Tab(180, L(1) - 10, [180, 260, 260, 400], 52, [['Process', 'Allocation', 'Max', 'Need = Max − Alloc'], ['P0', '0 1 0', '7 5 3', '7 4 3'], ['P1', '2 0 0', '3 2 2', '1 2 2'],
                                                  ['P2', '3 0 2', '9 0 2', '6 0 0'], ['P3', '2 1 1', '2 2 2', '0 1 1'], ['P4', '0 0 2', '4 3 3', '4 3 1']],
         color='blue', size=30, colors={(r, 3): 'red' for r in range(1, 6)}, fills={(0, c): 'sky' for c in range(4)}))
beat(p, '''Now start with work equal to available, three, three, two. Find any process whose need fits. P1 needs one, two, two: it fits. P1 finishes and returns its allocation, so work becomes five, three, two. Then P3 fits: seven, four, three. Then P4: seven, four, five. Then P0: seven, five, five. And finally P2: ten, five, seven.''',
     T(1, 'Work = (3, 3, 2)', x=1330, size=30, font='bold', color='black'),
     T(2, 'P1 fits → (5, 3, 2)', x=1330, size=30, color='blue'), T(3, 'P3 fits → (7, 4, 3)', x=1330, size=30, color='blue'),
     T(4, 'P4 fits → (7, 4, 5)', x=1330, size=30, color='blue'), T(5, 'P0 fits → (7, 5, 5)', x=1330, size=30, color='blue'),
     T(6, 'P2 fits → (10, 5, 7)', x=1330, size=30, color='blue'))
beat(p, '''Every process finished, so the state is safe, and the safe sequence is P1, P3, P4, P0, P2. Notice: the final work, ten, five, seven, is the total of all resources. That's a quick way to check your arithmetic.''',
     *Ans(9, 'Answer: SAFE.   Sequence  P1 → P3 → P4 → P0 → P2'),
     T(11, 'Check: final Work (10, 5, 7) = total resources in the system', size=32, color='green'),
     Stamp(1500, 120, 'SAFE', rot=-6))
