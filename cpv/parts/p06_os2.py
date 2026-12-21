# ===================================================================================== TOPIC 6: MEMORY, PAGING, DISKS
chapter(6, 'Topic six. Memory management, page replacement, disk scheduling and file systems. Five questions in 2025, including the two numericals of the O S section.')

p = page('Memory Management: The Idea', 6)
beat(p, '''A program uses logical, or virtual, addresses. The M M U, the memory management unit, turns them into physical addresses in RAM. Now, two kinds of wasted memory. Internal fragmentation is wasted space inside a block you were given, because the block is bigger than you need. External fragmentation is when there's enough free memory in total, but it's split into small gaps, so a big request can't fit.''',
     *Bul(0, 'Logical (virtual) address → MMU → physical address in RAM'),
     *Bul(1, 'Internal fragmentation: waste INSIDE a block that is too big'),
     *Bul(2, 'External fragmentation: enough free memory in total, but in small gaps'),
     T(3, 'fix external: compaction, or paging', x=234, size=32, color='green'))
beat(p, '''Paging solves external fragmentation. RAM is cut into equal frames, and each process into pages of the same size. A page table maps each page to a frame, so a process can sit in frames scattered anywhere. Segmentation instead splits memory into variable-sized logical parts, like code, data and stack.''',
     *Bul(5, 'Paging: RAM → equal [r:frames], process → [r:pages] of the same size; page table maps them'),
     T(6, 'no external fragmentation (only a little internal, in the last page)', x=234, size=32, color='green'),
     *Bul(7, 'Segmentation: variable-sized logical parts (code, data, stack)'))
beat(p, '''With virtual memory and demand paging, only the pages in use are loaded. A page fault happens when the needed page is not in RAM, so it has to be brought from disk. And thrashing is when the system spends more time swapping pages than running programs.''',
     *Bul(9, 'Demand paging: load a page only when it is needed'),
     *Bul(10, 'Page fault: the page is not in RAM → fetch it from disk'),
     *Bul(11, 'Thrashing: more time swapping pages than doing work'),
     Stamp(1500, 120, 'BASICS', rot=-6))

p = page('Paging: How an Address Is Translated', 6)
beat(p, '''Here's how paging works. The logical address is split into two parts: a page number and an offset. The page number goes into the page table, which gives the frame number. The offset is copied as it is. Frame number plus offset is the physical address.''',
     T(0, 'Logical address', size=30, font='bold', color='black'),
     Box(180, L(1) - 30, 240, 70, 'page p', 'blue', size=30, fill='sky'), Box(420, L(1) - 30, 240, 70, 'offset d', 'blue', size=30),
     Arr(300, L(1) + 40, 300, L(3) + 10, 'blue'),
     Tab(220, L(3) + 10, [160, 160], 50, [['page', 'frame'], ['0', '5'], ['1', '2'], ['p', 'f'], ['3', '7']], color='black', size=28, fills={(3, 0): 'yellow', (3, 1): 'yellow'}),
     T(0, 'page table', x=260, y=L(8) + 30, size=28, color='grey'),
     Arr(540, L(3) + 185, 1000, L(3) + 185, 'red', 'frame f'),
     Box(1000, L(6) - 20, 240, 70, 'frame f', 'red', size=30, fill='pink'), Box(1240, L(6) - 20, 240, 70, 'offset d', 'red', size=30),
     Arr(660, L(1) + 5, 1360, L(6) - 25, 'grey', 'copied as it is', curve=-80),
     T(0, 'Physical address', x=1000, y=L(8), size=30, font='bold', color='black'))
beat(p, '''And the formulas. Number of pages is the logical address space divided by the page size. Number of frames is the physical memory divided by the page size. The offset needs log base two of the page size bits, and the page number gets the rest of the logical address bits.''',
     T(10, 'pages = logical space ÷ page size        frames = physical memory ÷ page size', size=32, color='black'),
     T(11, 'offset bits = log₂(page size)        page-number bits = address bits − offset bits', size=32, color='black'))
beat(p, '''A T L B, translation lookaside buffer, is a small fast cache of page table entries. With hit ratio h, T L B time t and memory time m, the effective access time is h times t plus m, plus one minus h times t plus two m, because a miss needs one extra memory access for the page table.''',
     Box(180, L(13) - 46, 1440, 76, None, 'green', fill='green'),
     T(13, 'EAT = h (t + m) + (1 − h)(t + 2m)       (miss = one extra memory access)', x=210, size=33, font='bold', color='black'),
     Stamp(1500, 120, 'PAGING', rot=-6))

p = page('Page Replacement, Disks and File Systems', 6)
beat(p, '''When RAM is full and a new page is needed, which page do we remove? F I F O removes the oldest page. L R U removes the least recently used page. And optimal removes the page that will be used farthest in the future: it gives the fewest faults, but it can't be built, because we can't see the future. F I F O also suffers from Belady's anomaly: more frames can give more page faults.''',
     Tab(180, L(0) - 10, [300, 760, 460], 52, [['Algorithm', 'Removes', 'Note'], ['FIFO', 'the oldest page', "Belady's anomaly possible"],
                                             ['LRU', 'the least recently used page', 'good; no Belady'], ['Optimal', 'the page used farthest in future', 'fewest faults; not buildable']],
         color='blue', size=28, fills={(0, c): 'sky' for c in range(3)}))
beat(p, '''Disk scheduling orders disk requests to reduce head movement. S S T F serves the closest track first, but far requests can starve. SCAN, the elevator, sweeps to one end and comes back. LOOK is like SCAN, but turns back at the last request instead of the disk edge. Disk access time is seek time plus rotational latency plus transfer time.''',
     *Bul(5, 'SSTF: closest track first (can starve far requests)'),
     *Bul(6, 'SCAN (elevator): sweep to one end, then back.  LOOK: turn at the last request'),
     *Bul(7, 'Access time = seek + rotational latency + transfer;  avg latency = ½ rotation'))
beat(p, '''Files can be stored three ways. Contiguous allocation is fast, but fragments. Linked allocation chains the blocks, so there's no random access. Indexed allocation keeps an index block with all the block numbers, like UNIX inodes. And the systems in the syllabus: MS-DOS is single-user and single-tasking. UNIX is multi-user and multitasking, with a kernel and a shell. Windows is a multitasking G U I system using N T F S.''',
     *Bul(9, 'Files: contiguous (fast, fragments) · linked (no random access) · indexed (UNIX inodes)'),
     *Bul(10, 'MS-DOS: single-user, single-tasking'),
     *Bul(11, 'UNIX: multi-user, multitasking; kernel + shell; devices are files'),
     *Bul(12, 'Windows: multitasking GUI; NTFS file system'))

p = page('PYQ 2025 Q44: The Paging Numerical', 6)
beat(p, '''2025, question forty-four. The logical address space is thirty-two kilobytes, the page size is four kilobytes, and the physical memory is sixty-four kilobytes. How many pages and frames are there? Options: four and sixteen, four and twelve, eight and sixteen, three and sixteen.''',
     *Q(0, '[2025 Q44]', 'Logical address space 32 KB, page size 4 KB, physical memory 64 KB. How many pages and frames?', ['(4, 16)', '(4, 12)', '(8, 16)', '(3, 16)'])[0])
beat(p, '''Pages come from the logical space: thirty-two divided by four is eight pages. Frames come from the physical memory: sixty-four divided by four is sixteen frames. Option three.''',
     T(5, 'pages = 32 KB ÷ 4 KB = 8', size=36, color='blue'), T(6, 'frames = 64 KB ÷ 4 KB = 16', size=36, color='blue'),
     *Ans(8, 'Answer: (3) 8 pages, 16 frames'))
beat(p, '''And if they ask for bits: thirty-two K is two to the fifteen, so the logical address has fifteen bits. Four K is two to the twelve, so the offset is twelve bits, and the page number is three bits. Three bits gives eight pages. It matches.''',
     T(10, 'bits: 32K = 2¹⁵ → 15-bit address;  4K = 2¹² → 12-bit offset;  page number = 3 bits = 8 pages ✓', size=31, color='green'),
     Stamp(1500, 120, 'EASY 4', rot=-6))

p = page('PYQ 2025 Q45: LRU Page Faults', 6)
R = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2]
F = [['7', '', ''], ['7', '0', ''], ['7', '0', '1'], ['2', '0', '1'], ['2', '0', '1'], ['2', '0', '3'], ['2', '0', '3'],
     ['4', '0', '3'], ['4', '0', '2'], ['4', '3', '2'], ['0', '3', '2'], ['0', '3', '2'], ['0', '3', '2']]
FT = ['F', 'F', 'F', 'F', '', 'F', '', 'F', 'F', 'F', 'F', '', '']
def lru_rows(a, b, lab):
    pre = lambda x: [x] if lab else []
    rows = [pre('ref') + [str(r) for r in R[a:b]]]
    rows += [pre('frame ' + str(k + 1)) + [F[i][k] for i in range(a, b)] for k in range(3)]
    rows.append(pre('fault?') + [FT[i] for i in range(a, b)])
    return rows
beat(p, '''Question forty-five, the most important O S numerical. L R U with three frames, and the reference string seven, zero, one, two, zero, three, zero, four, two, three, zero, three, two. How many page faults? Options: ten, eight, nine, eleven.''',
     *Q(0, '[2025 Q45]', 'LRU, 3 frames, reference string 7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2. How many page faults?', ['10', '8', '9', '11'])[0])
beat(p, '''Track the frames. Seven, zero and one fill the empty frames: three faults. Two comes: the least recently used page is seven, so seven goes out. Fault four. Zero is already there: a hit. Three comes: now the least recently used is one, so one goes. Fault five. Zero again: hit.''',
     Tab(180, L(4) - 10, [170] + [100] * 7, 56, lru_rows(0, 7, True), color='blue', size=30, order='col',
         colors={(4, c): 'red' for c in range(1, 8)}, fills={(0, c): 'sky' for c in range(8)}))
beat(p, '''Four comes: of two, zero and three, the least recently used is two. Fault six. Then two comes back, and three is the oldest used: fault seven. Three comes, zero goes: fault eight. Zero comes, four goes: fault nine. Then three and two are both hits.''',
     Tab(1050, L(4) - 10, [100] * 6, 56, lru_rows(7, 13, False), color='blue', size=30, order='col',
         colors={(4, c): 'red' for c in range(6)}, fills={(0, c): 'sky' for c in range(6)}))
beat(p, '''Count the F's: nine page faults and four hits. Option three. And here's the trap: with F I F O, the same string gives ten faults, and ten is option one. So always use the algorithm the question asks for.''',
     *Ans(11, 'Answer: (3) 9 page faults'),
     T(12, '[r:Trap:] FIFO on the same string gives 10 = option (1)', size=32, color='black'),
     Stamp(1500, 120, 'MUST DO', rot=-6))

p = page('PYQs 2025 Q39, Q38 and Q49', 6)
beat(p, '''Question thirty-nine: which disk scheduling algorithm serves the request closest to the current head position? LOOK, S S T F, F C F S, or SCAN? It's S S T F, shortest seek time first.''',
     T(0, '[2025 Q39]  Which algorithm serves the track closest to the head?  (LOOK, SSTF, FCFS, SCAN)', size=31, font='bold', color='red'),
     *Ans(1, 'Answer: SSTF (Shortest Seek Time First)'))
beat(p, '''Question thirty-eight: when does external fragmentation occur? When the total free memory is enough for a request, but it's not in one continuous block. It happens with variable-size allocation and segmentation, not with paging.''',
     T(3, '[2025 Q38]  When does external fragmentation occur?', size=31, font='bold', color='red'),
     T(4, 'Total free memory is enough, but it is not in one continuous block.', size=32, color='blue'),
     T(5, 'Happens with variable partitions and segmentation; NOT with paging.', size=32, color='green'))
beat(p, '''Question forty-nine: order the MS-DOS layers from innermost to outermost. Innermost is the ROM BIOS device drivers. Then MS-DOS device drivers. Then the resident system program. And outermost, the application program. MS-DOS had weak layering: applications could reach the hardware directly, so one bad program could crash the whole system.''',
     T(7, '[2025 Q49]  MS-DOS layers, innermost to outermost:', size=31, font='bold', color='red'),
     *[Box(180 + 60 * k, L(8) + 70 * k - 30, 900 - 120 * k, 66, lab, ['grey', 'blue', 'green', 'red'][k], size=28) for k, lab in enumerate(
         ['application program (outer)', 'resident system program', 'MS-DOS device drivers', 'ROM BIOS (inner)'])],
     T(14, 'Answer: ROM BIOS drivers → MS-DOS drivers → resident program → application', size=31, font='bold', color='green'))

p = page('Practice: Disk Scheduling (FCFS and SSTF)', 6)
TRK = [53, 65, 67, 37, 14, 98, 122, 124, 183]
tx = lambda t: 300 + t * 7.4
beat(p, '''A practice numerical. The disk head is at track fifty-three. The queue is ninety-eight, one eighty-three, thirty-seven, one twenty-two, fourteen, one twenty-four, sixty-five, sixty-seven. Find the total head movement for F C F S and S S T F.''',
     T(0, '[Practice]  Head at 53.  Queue: 98, 183, 37, 122, 14, 124, 65, 67.  Total head movement?', size=31, font='bold', color='black'))
beat(p, '''F C F S just follows the queue: forty-five, eighty-five, one forty-six, eighty-five, one oh eight, one ten, fifty-nine, and two. That adds up to six hundred and forty tracks.''',
     T(1, 'FCFS: 45 + 85 + 146 + 85 + 108 + 110 + 59 + 2 = [r:640 tracks]', size=32, color='blue'))
beat(p, '''S S T F always goes to the nearest request. From fifty-three, the nearest is sixty-five, then sixty-seven. Then thirty-seven is closer than ninety-eight, so it goes down: thirty-seven, then fourteen. Then all the way up: ninety-eight, one twenty-two, one twenty-four, one eighty-three. Total: two thirty-six tracks. Much less than F C F S.''',
     Ln([(tx(0), L(3) - 10), (tx(199), L(3) - 10)], 'grey', 2),
     *[T(0, str(t), x=tx(t) - 14, y=L(3) - 20, size=22, color='grey') for t in [0, 14, 37, 53, 98, 124, 183, 199]],
     Ln([(tx(t), L(3) + 20 + 46 * i) for i, t in enumerate(TRK)], 'red', 4),
     *[Ell(tx(t) - 8, L(3) + 12 + 46 * i, 16, 16, None, 'red', fill='pink') for i, t in enumerate(TRK)],
     T(12, 'SSTF: 53 → 65 → 67 → 37 → 14 → 98 → 122 → 124 → 183', size=32, color='blue'),
     T(13, '12 + 2 + 30 + 23 + 84 + 24 + 2 + 59 = [r:236 tracks]', size=32, color='blue'), Stamp(1500, 120, 'HEAD PATH', rot=-6))

p = page('Practice: Effective Access Time with a TLB', 6)
beat(p, '''One more practice question. The T L B lookup takes twenty nanoseconds, a memory access takes one hundred, and the T L B hit ratio is eighty percent. Find the effective access time.''',
     T(0, '[Practice]  TLB 20 ns, memory 100 ns, hit ratio 80%.  Effective access time?', size=32, font='bold', color='black'))
beat(p, '''On a hit, we pay the T L B plus one memory access: one twenty nanoseconds. On a miss, we pay the T L B, plus one access for the page table, plus one for the data: two twenty. So E A T is point eight times one twenty, plus point two times two twenty. Ninety-six plus forty-four, one forty nanoseconds.''',
     T(2, 'hit:  20 + 100 = 120 ns', size=34, color='blue'), T(3, 'miss: 20 + 100 + 100 = 220 ns', size=34, color='blue'),
     T(5, 'EAT = 0.8 × 120 + 0.2 × 220 = 96 + 44', size=36, color='black'),
     *Ans(7, 'Answer: 140 ns'))
