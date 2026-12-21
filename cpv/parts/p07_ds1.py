# ===================================================================================== TOPIC 7: STACKS, LISTS, SORTING
chapter(7, 'Topic seven. Arrays, stacks, queues, linked lists, recursion, sorting and searching. Almost every question here tests time complexity, so the sorting table in this topic is gold.')

p = page('Big-O and the Sorting Table', 7)
beat(p, '''Time complexity, or Big O, tells how the running time grows as the input size n grows. From fastest to slowest: order one, log n, n, n log n, n squared, and two to the n.''',
     T(0, 'O(1)  <  O(log n)  <  O(n)  <  O(n log n)  <  O(n²)  <  O(2ⁿ)', size=40, font='bold', color='blue'),
     T(1, 'fastest  ──────────────────────────────────────────►  slowest', size=28, color='grey'))
beat(p, '''Now the sorting table. Bubble sort: best case n, when you stop early because nothing was swapped, but n squared on average and worst. Selection sort is n squared always. Insertion sort is n on an already sorted array, n squared otherwise. Merge sort is n log n in every case, but needs n extra memory. Quick sort is n log n on average, but n squared in the worst case. Heap sort is n log n always, and in place.''',
     Tab(180, L(2) + 20, [260, 230, 260, 260, 180, 260], 54, [
         ['Sort', 'Best', 'Average', 'Worst', 'Stable?', 'Extra memory'],
         ['Bubble', 'O(n)', 'O(n²)', 'O(n²)', 'yes', 'O(1)'], ['Selection', 'O(n²)', 'O(n²)', 'O(n²)', 'no', 'O(1)'],
         ['Insertion', 'O(n)', 'O(n²)', 'O(n²)', 'yes', 'O(1)'], ['Merge', 'O(n log n)', 'O(n log n)', 'O(n log n)', 'yes', 'O(n)'],
         ['Quick', 'O(n log n)', 'O(n log n)', 'O(n²)', 'no', 'O(log n)'], ['Heap', 'O(n log n)', 'O(n log n)', 'O(n log n)', 'no', 'O(1)']],
         color='blue', size=28, colors={(5, 3): 'red', (4, 5): 'red'}, fills={(0, c): 'sky' for c in range(6)}))
beat(p, '''Three facts they love to ask. Quick sort hits n squared when the pivot is always the smallest or largest item, like a sorted array with the first element as pivot. Selection sort makes the fewest swaps, at most n minus one. And stable means equal items keep their original order.''',
     *Bul(10, 'Quick sort worst O(n²): pivot always smallest/largest (e.g. sorted input, first-element pivot)'),
     *Bul(11, 'Selection sort: fewest swaps (at most n − 1)'),
     *Bul(12, 'Stable = equal keys keep their original order'),
     Stamp(1500, 120, 'GOLD', rot=-6))

p = page('Stacks, Queues, Linked Lists and Recursion', 7)
beat(p, '''A stack is last in, first out, like a pile of plates. Push and pop are both order one. Stacks are used for function calls, recursion, undo, matching brackets, and converting infix to postfix. A queue is first in, first out, like a ticket line: insert at the rear, remove from the front.''',
     *[Box(240, L(1) + 64 * k - 30, 220, 60, v, 'blue', size=30, fill='sky' if k == 0 else None) for k, v in enumerate(['30  ← top', '20', '10'])],
     T(0, 'Stack (LIFO)', x=240, size=32, font='bold', color='black'), T(6, 'push / pop: O(1)', x=240, size=28, color='green'),
     Cells(700, L(1) - 30, ['10', '20', '30', '40'], cw=110, h=60, size=30),
     T(0, 'Queue (FIFO)', x=700, size=32, font='bold', color='black'),
     T(3, 'front ↑ remove            rear ↑ insert', x=700, size=28, color='red'),
     T(5, 'circular queue · deque (both ends) · priority queue', x=700, size=28, color='green'))
beat(p, '''A linked list is a chain of nodes, each with data and a pointer to the next. Inserting or deleting at the head is order one, but searching is order n, because you can't jump to the middle. An array is the opposite: reading any index is order one, but inserting in the middle is order n, because items have to shift.''',
     *[x for k, v in enumerate(['10', '20', '30']) for x in (Box(240 + 300 * k, L(8) - 30, 130, 64, v, 'blue', size=30), Box(370 + 300 * k, L(8) - 30, 60, 64, None, 'blue', fill='grey'),
                                                             Arr(400 + 300 * k, L(8) + 2, 540 + 300 * k, L(8) + 2, 'black'))],
     T(0, 'NULL', x=1140, y=L(8) + 12, size=30, color='red'), T(7, 'head', x=240, y=L(7) - 6, size=28, color='red'),
     T(10, 'Linked list: insert/delete at head O(1), search O(n)        Array: index O(1), insert in middle O(n)', size=30, color='black'))
beat(p, '''Recursion is a function that calls itself on a smaller input. It needs a base case to stop, and the system uses a stack to remember each call. Two numbers to remember: tower of Hanoi with n discs needs two to the n minus one moves, and binary search on n items needs at most floor of log n, plus one, comparisons.''',
     *Bul(12, 'Recursion needs a base case; uses the call stack.   Tower of Hanoi: 2ⁿ − 1 moves'),
     *Bul(13, 'Binary search (sorted array): O(log n); at most ⌊log₂ n⌋ + 1 comparisons'),
     Stamp(1500, 120, 'LIFO FIFO', rot=-6))

p = page('PYQs 2025 Q54 and Q56: Complexity', 7)
beat(p, '''2025, question fifty-four. Order these by worst-case time, smallest first: bubble sort, deleting the head of a singly linked list, binary search, and merge sort.''',
     *Q(0, '[2025 Q54]', 'Order by worst-case time, smallest first: bubble sort, deleting the head of a singly linked list, binary search, merge sort.')[0])
beat(p, '''Deleting the head just moves the head pointer to the second node: order one. Binary search is log n. Merge sort is n log n. And bubble sort, worst case, is n squared. So: delete head, binary search, merge sort, bubble sort.''',
     Tab(180, L(4) - 10, [600, 300], 50, [['Operation', 'Worst case'], ['delete head of a singly linked list', 'O(1)'], ['binary search', 'O(log n)'],
                                         ['merge sort', 'O(n log n)'], ['bubble sort', 'O(n²)']], color='blue', size=30, fills={(0, 0): 'sky', (0, 1): 'sky'}),
     *Ans(10, 'Answer: delete head < binary search < merge sort < bubble sort', w=1100))
beat(p, '''Question fifty-six: in which method is the search time independent of n? Binary search, hashing, linear search, or jump search? Hashing. The hash function computes the slot directly, so the average time is order one. Binary search is log n, jump search root n, and linear search n.''',
     T(11, '[2025 Q56]  Search time independent of n?  (binary search, hashing, linear search, jump search)', size=30, font='bold', color='red'),
     T(12, 'Hashing O(1) avg · binary O(log n) · jump O(√n) · linear O(n)', size=32, color='blue'),
     *Ans(13, 'Answer: (2) hashing'))

p = page('PYQs 2025 Q60 and Q61', 7)
beat(p, '''Question sixty: how does randomized quick sort differ from ordinary quick sort? Pivot selection, worst case, best case, or final output? Pivot selection. Randomized quick sort picks the pivot at random. The worst case is still n squared, but it becomes very unlikely, and the sorted output is the same.''',
     T(0, '[2025 Q60]  Randomized quick sort differs from quick sort in: pivot selection, worst case, best case, output?', size=30, font='bold', color='red'),
     T(1, 'Random pivot. Worst case still O(n²) but very unlikely; same sorted output.', size=32, color='blue'),
     *Ans(2, 'Answer: (1) pivot selection'))
beat(p, '''Question sixty-one asked you to put the steps of a linked-list search in order. Start at the head. While the current node is not null: if its data equals the key, return it. Otherwise, move to the next node. And after the loop, return null: not found. The null check must come before reading the data.''',
     T(4, '[2025 Q61, the idea tested]  Order the steps of searching a singly linked list for key k', size=30, font='bold', color='red'),
     *Code(L(5) + 10, ['current = head', 'while current != NULL:', '    if current.data == k: return current', '    current = current.next', 'return NULL      // not found'],
           'linked list search', w=900, size=28, gap=46),
     T(12, 'Check NULL first, then read current.data!', size=32, color='red'), Stamp(1500, 120, 'ORDER', rot=-6))

p = page('Practice: Postfix and Array Addresses', 7)
beat(p, '''Three practice questions. First: convert A plus B star C minus D to postfix. Star has higher priority than plus and minus, so B times C is grouped first: B C star. Then A plus that: A B C star plus. Then minus D: A B C star plus D minus.''',
     T(0, '[Practice]  Infix → postfix:  A + B * C − D', size=34, font='bold', color='green'),
     T(1, 'B * C first → B C *;   then A + (…) → A B C * +;   then − D', size=32, color='blue'),
     *Ans(2, 'Answer: A B C * + D −'))
beat(p, '''Second: evaluate the postfix expression five, three, plus, eight, two, minus, star. Use a stack. Push five and three. Plus pops them and pushes eight. Push eight and two. Minus pops them and pushes six. Star pops eight and six and pushes forty-eight.''',
     T(4, '[Practice]  Evaluate postfix:  5 3 + 8 2 − *', size=34, font='bold', color='green'),
     Tab(180, L(5) - 10, [220, 180, 180, 180, 180, 180, 180, 180], 50, [['read', '5', '3', '+', '8', '2', '−', '*'], ['stack', '5', '5 3', '8', '8 8', '8 8 2', '8 6', '48']],
         color='blue', size=28, hdr=False, fills={(0, 0): 'sky', (1, 0): 'sky'}, colors={(1, 7): 'red'}),
     *Ans(8, 'Answer: 48'))
beat(p, '''Third: an array A of ten by twenty is stored row-major from address one thousand, with four bytes per item, and indices starting at zero. Find the address of A five, eight. Row-major means whole rows first. So skip five full rows of twenty, plus eight: one hundred and eight items. Times four bytes is four thirty-two, plus one thousand: fourteen thirty-two.''',
     T(10, '[Practice]  A[10][20], row-major, base 1000, 4 bytes, index from 0.  Address of A[5][8]?', size=32, font='bold', color='green'),
     T(11, 'Base + ((i × columns) + j) × size = 1000 + (5 × 20 + 8) × 4 = 1000 + 432', size=32, color='blue'),
     *Ans(12, 'Answer: 1432'), Stamp(1500, 120, 'STACK', rot=-6))
