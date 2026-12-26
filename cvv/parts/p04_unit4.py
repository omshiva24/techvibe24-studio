# ===================================================================================== TOPIC 11: POINTERS
chapter(11, 'Topic eleven. Pointers, the most feared topic. Let\'s make it easy.')

p = page('A Pointer Stores an Address', 11)
beat(p, '''Every variable lives in memory at some address, like a house number. A pointer is a variable that stores the address of another variable. Two operators do everything. Ampersand x gives the address of x. And star p gives the value at the address stored in p. Star is called the dereference operator.''',
     S(0, 'Pointer = a variable that stores an ADDRESS', color='black', size=38),
     Box(300, L(2) - 20, 240, 90, 'x = 10', 'blue', size=36), T(0, 'address 1000', x=330, y=L(4) + 10, size=28, color='grey'),
     Box(900, L(2) - 20, 240, 90, 'p = 1000', 'red', size=36), T(0, 'address 2000', x=930, y=L(4) + 10, size=28, color='grey'),
     Arr(900, L(2) + 25, 545, L(2) + 25, 'red', 'p points to x', ly=-24),
     T(6, '&x  =  "address of x"  =  1000', size=34, font='mono', color='black'),
     T(7, '*p  =  "value at address p"  =  10', size=34, font='mono', color='black'))
beat(p, '''Read int star p as: p is a pointer to an int. So int star p equals ampersand x means p now holds the address of x, and we say p points to x. Then star p is ten. The same star symbol has two jobs: in a declaration it means pointer; in an expression it means value at.''',
     T(9, 'int *p = &x;   // p is a pointer to int, holding the address of x', size=31, font='mono', color='green'),
     T(10, '* in a declaration = "pointer"      * in an expression = "value at"', size=32, font='bold', color='red'),
     Stamp(1500, 150, 'EASY!', rot=-6))

p = page('Pointers in Action', 11)
beat(p, '''Here's the proof. x is ten, and star p is also ten, because p points to x. Now we write star p equals twenty five. That changes the value at that address, which is x itself. So x becomes twenty five, without ever writing x on the left side. That's exactly how call by reference worked.''',
     *(g := CO('pointers', size=21, gap=32)),
     HLx(180, TOP, 32, 5, 1, g['cw']), HLx(180, TOP, 32, 9, 2, g['cw'], 'pink'))
beat(p, '''Next, arrays and pointers. The array name a is the address of a of zero. So q equals a works, and star q is ten, star of q plus one is twenty, and q of two is thirty. In fact, a of i is exactly the same as star of a plus i. And q plus one is not one byte ahead; it's four bytes ahead, one whole int. Finally, size of p is eight: every pointer is eight bytes on a sixty four bit system, whatever type it points to.''',
     HLx(180, TOP, 32, 12, 3, g['cw'], 'green'), HLx(180, TOP, 32, 15, 2, g['cw']),
     *Notes(g, [('a[i]  ==  *(a + i)', 'red', 'bold'), 'q + 1 moves by sizeof(int) = 4 bytes', 'every pointer: 8 bytes (64-bit), 4 (32-bit), 2 (Turbo C)'], size=28))

p = page('Pointer Arithmetic and Pointer Types', 11)
beat(p, '''Pointer arithmetic follows the type. For an int pointer, plus one moves four bytes; for a char pointer, one byte; for a double pointer, eight bytes. That's why pointers have types: so C knows how many bytes to read, and how far to move. Allowed: adding or subtracting an integer, subtracting two pointers in the same array, and comparing them. Not allowed: adding two pointers, multiplying or dividing them.''',
     Tab(180, L(0) - 34, [420, 400, 400], 56, [['Pointer', 'p + 1 moves', 'reads'], ['char *p', '1 byte', '1 byte'], ['int *p', '4 bytes', '4 bytes'], ['double *p', '8 bytes', '8 bytes']], color='blue', size=30),
     T(5, 'Allowed:  p + 1,  p - 1,  p2 - p1 (same array),  p1 < p2', size=31, font='mono', color='green'),
     T(6, 'Not allowed:  p1 + p2,  p * 2,  p / 2', size=31, font='mono', color='red'))
beat(p, '''Now the special pointers, all common viva questions. A null pointer points nowhere; always check for null before using it. A wild pointer is one that was never initialized, so it holds a random address. A dangling pointer points to memory that's been freed, or to a local variable whose function has ended. And a void pointer is a generic pointer that can hold any address, but you must cast it before reading through it. malloc returns a void pointer.''',
     Tab(180, L(8) - 30, [330, 650, 540], 56, [['Pointer', 'Meaning', 'Fix'], ['NULL', 'points to nothing (address 0)', 'check  if (p != NULL)'],
         ['Wild', 'never initialized: random address', 'always initialize: = NULL'], ['Dangling', 'points to freed / dead memory', 'after free(p), set p = NULL'],
         ['void *', 'generic: holds any address', 'cast before using *']], color='blue', size=28))

p = page('Pointer to Pointer, const Pointers, Function Pointers', 11)
beat(p, '''A pointer to a pointer stores the address of another pointer, written with two stars. Here p points to x, and pp points to p. So star p is seven, and star star pp is also seven: first go to p, then go to x. Below that, a null pointer check, the safe habit.''',
     *(g := CO('ptr2ptr', size=21, gap=32)),
     HLx(180, TOP, 32, 6, 1, g['cw']), HLx(180, TOP, 32, 10, 3, g['cw'], 'pink'))
beat(p, '''Two confusing declarations. const int star p is a pointer to a constant: you can't change the value through p, but p can point somewhere else. int star const p is a constant pointer: it always points to the same place, but the value can change. Trick: read it from right to left. And a function pointer stores the address of a function, so you can choose which function to call at run time. qsort uses this idea.''',
     *Notes(g, [('const int *p: value fixed', 'black', 'bold'), ('int *const p: address fixed', 'black', 'bold'), 'Read right to left!',
                'int (*f)(int, int) = add; f(3, 4) -> 7'], size=28))

p = page('Viva Questions: Pointers', 11)
e1, m = VQ(0, 'What is a pointer? Why do we use it?', 'A variable that stores an address. Used for call by reference, arrays and strings, dynamic memory, and data structures like linked lists.')
e2, m = VQ(m + 1, 'What is the size of a pointer?', 'The same for every type on a system: 8 bytes on 64-bit, 4 on 32-bit (2 in Turbo C).')
e3, m = VQ(m + 1, 'Difference between NULL and void pointer?', 'NULL is a value: points to nothing. void * is a type: a generic pointer that can hold any address.')
e4, m = VQ(m + 1, 'Is an array the same as a pointer?', 'No. The array name gives the address of a[0], but sizeof(a) is the whole array and the name cannot be reassigned.')
beat(p, '''Viva questions. What is a pointer and why use it? A variable that stores an address, used for call by reference, arrays, dynamic memory and linked lists. Size of a pointer? Same for all types: eight bytes on sixty four bit.''', *e1, *e2)
beat(p, '''Null versus void pointer? Null is a value meaning nowhere. Void star is a type, a generic pointer. And is an array the same as a pointer? No! The array name gives an address, but size of the array is the whole array, and you can't reassign an array name.''', *e3, *e4)

# ===================================================================================== TOPIC 12: DYNAMIC MEMORY
chapter(12, 'Topic twelve. Dynamic memory allocation.')

p = page('Static vs Dynamic Memory, Stack vs Heap', 12)
beat(p, '''With int a of one hundred, the size is fixed when you compile. If you need only five, you waste ninety five. If you need two hundred, it's too small. Dynamic memory allocation solves this: you ask for exactly as much memory as you need, while the program runs, and give it back when you're done.''',
     T(0, 'int a[100];   -> fixed at compile time (waste, or too small)', size=32, font='mono', color='red'),
     T(1, 'int *a = malloc(n * sizeof(int));   -> exactly n, at run time', size=32, font='mono', color='green'))
beat(p, '''A program's memory has four areas. The code area holds the instructions. The data area holds global and static variables. The stack holds local variables and function calls; it's managed automatically, and is small and fast. And the heap is where dynamic memory comes from; it's big, but you must manage it yourself.''',
     *[Box(180, L(3) - 20 + 92 * i, 420, 80, lab, 'blue', size=30, fill=f) for i, (lab, f) in enumerate([('Stack (grows down)', 'yellow'), ('  ...free space...', None), ('Heap (grows up)', 'pink'), ('Data: globals, static', None), ('Code: instructions', 'sky')])],
     Tab(700, L(3) - 20, [300, 420, 420], 58, [['', 'Stack', 'Heap'], ['Holds', 'locals, function calls', 'malloc / calloc memory'],
         ['Managed by', 'automatic', 'you: malloc + free'], ['Size / speed', 'small, fast', 'large, slower'], ['Danger', 'stack overflow', 'memory leak']], color='blue', size=28))

p = page('malloc, calloc, realloc, free', 12)
beat(p, '''Four functions in stdlib dot h. malloc takes the number of bytes, and returns a pointer to one block, with garbage values inside. calloc takes the count and the size of each, and sets every byte to zero. Both return a void pointer, which we cast, and both return null if there's not enough memory. So always check for null.''',
     *(g := CO('dynamic', size=21, gap=32)),
     HLx(180, TOP, 32, 6, 2, g['cw']), HLx(180, TOP, 32, 8, 1, g['cw'], 'pink'))
beat(p, '''realloc changes the size of a block you already have. Here it grows from three ints to five, and the old values ten, twenty, thirty are kept. It may move the block to a new place, so always use the pointer it returns. And free gives the memory back. Every malloc needs a matching free. If you lose the pointer before freeing, that memory is wasted until the program ends: a memory leak.''',
     HLx(180, TOP, 32, 11, 1, g['cw'], 'green'), HLx(180, TOP, 32, 16, 2, g['cw']),
     *Notes(g, ['calloc gave zeros: 0 0 0', 'realloc kept 10 20 30', ('Every malloc needs a free', 'black', 'bold'), ('Lost pointer = memory leak', 'red', 'bold')], size=28))

p = page('malloc vs calloc (Must Know)', 12)
beat(p, '''The classic difference question: malloc versus calloc. malloc takes one argument, the total bytes. calloc takes two: how many, and the size of each. malloc leaves garbage values; calloc fills everything with zero. Because of that, calloc is a tiny bit slower. Both come from stdlib dot h and return a void pointer, or null on failure.''',
     Tab(180, L(0) - 34, [380, 580, 580], 60, [['', 'malloc', 'calloc'], ['Arguments', 'malloc(total_bytes)', 'calloc(count, size_each)'],
         ['Initial values', 'garbage', 'all zero'], ['Speed', 'slightly faster', 'slightly slower (zeroing)'], ['Blocks', 'one block', 'count blocks (contiguous)'],
         ['Returns', 'void *  or NULL', 'void *  or NULL']], color='blue', size=30),
     T(8, 'realloc(p, new_size): resize, keeps old data, may move the block', size=32, font='mono', color='black'),
     T(9, 'free(p); p = NULL;   -> release, then avoid a dangling pointer', size=32, font='mono', color='green'))

p = page('Viva Questions: Dynamic Memory', 12)
e1, m = VQ(0, 'What is a memory leak?', 'Memory allocated with malloc/calloc that is never freed, usually because the pointer was lost.')
e2, m = VQ(m + 1, 'What happens if malloc fails?', 'It returns NULL. Always check: if (p == NULL) before using it.')
e3, m = VQ(m + 1, 'What happens if you use a pointer after free?', 'Undefined behaviour: it is a dangling pointer. Set it to NULL after free.')
e4, m = VQ(m + 1, 'Where does dynamic memory come from?', 'The heap. Local variables use the stack.')
beat(p, '''Viva questions. What is a memory leak? Memory that's allocated but never freed. What if malloc fails? It returns null, so always check.''', *e1, *e2)
beat(p, '''Using a pointer after free? Undefined behaviour: a dangling pointer. Set it to null after free. Where does dynamic memory come from? The heap. Locals use the stack.''', *e3, *e4)

# ===================================================================================== TOPIC 13: STRUCTURES & UNIONS
chapter(13, 'Topic thirteen. Structures, unions and enums.')

p = page('Structures: Grouping Different Types', 13)
beat(p, '''An array holds many values of the same type. But a student has a roll number, which is an int, a name, which is a string, and a C G P A, which is a float. A structure groups different types under one name. It's a user-defined data type, made with the struct keyword.''',
     *(g := CO('struct', size=21, gap=32)),
     HLx(180, TOP, 32, 2, 5, g['cw']))
beat(p, '''To reach a member, use a dot with a structure variable: s one dot roll. With a pointer to a structure, use the arrow: p arrow cgpa, which is the same as star p in brackets, dot cgpa. Changing p arrow cgpa changes s one, because p points to it. The size is twenty eight bytes: four for roll, twenty for name, four for cgpa.''',
     HLx(180, TOP, 32, 13, 1, g['cw'], 'pink'), HLx(180, TOP, 32, 14, 1, g['cw'], 'green'),
     *Notes(g, [('variable -> dot:  s1.roll', 'black', 'bold'), ('pointer -> arrow:  p->cgpa', 'black', 'bold'), 'p->cgpa  ==  (*p).cgpa', '4 + 20 + 4 = 28 bytes'], size=28))

p = page('struct vs union', 13)
beat(p, '''A union looks like a structure, but all its members share the same memory. So its size is the size of the largest member. Our struct with an int, a float and a char takes twelve bytes. The union with the same members takes only four.''',
     *(g := CO('union', size=21, gap=32)),
     HLx(180, TOP, 32, 2, 2, g['cw']))
beat(p, '''Because the memory is shared, only one member holds a valid value at a time. We store sixty five in u dot i, and reading u dot c gives A, because the same byte is read as a character. Then storing two point five in u dot f overwrites i. Unions save memory, and are used when only one of the values is needed at a time, like in embedded systems.''',
     HLx(180, TOP, 32, 10, 2, g['cw'], 'pink'),
     *Notes(g, [('struct: each member has its own memory', 'black', 'bold'), ('union: all members share one memory', 'black', 'bold'), 'union size = largest member', 'only one member valid at a time'], size=28))

p = page('struct vs union: The Table', 13)
beat(p, '''Here's the difference table to write in your exam. Keyword: struct versus union. Memory: a struct gives every member its own space; a union shares one space. Size: a struct is at least the sum of its members; a union is the size of the largest. Values: a struct can hold all members at once; a union holds one at a time.''',
     Tab(180, L(0) - 34, [340, 600, 600], 60, [['', 'struct', 'union'], ['Keyword', 'struct', 'union'], ['Memory', 'separate for each member', 'shared by all members'],
         ['Size', '>= sum of members (padding)', '= largest member'], ['Valid values', 'all members at once', 'one member at a time'], ['Use', 'records: student, book', 'save memory, embedded']], color='blue', size=30))
beat(p, '''Why did the struct take twelve bytes, not nine? Padding. The C P U reads data fastest at addresses that are multiples of the data's size, so the compiler adds empty bytes for alignment. A struct with a char and an int takes eight bytes, not five: one for the char, three padding bytes, and four for the int.''',
     T(8, 'Padding: struct { char c; int i; }  =  1 + 3 (padding) + 4  =  8 bytes, not 5', size=31, font='mono', color='red'),
     Cells(330, L(9) + 6, ['c', 'pad', 'pad', 'pad', 'i', 'i', 'i', 'i'], cw=110, h=60, size=28, fills={1: 'pink', 2: 'pink', 3: 'pink'}))

p = page('typedef, enum and Self-Referential Structures', 13)
beat(p, '''typedef gives a new name to an existing type, like an alias. typedef unsigned int u int, then you can write u int marks. enum creates named integer constants. By default they start at zero and go up by one. Here MON is one, so TUE is two, WED three and FRI five. enums make code readable: today equals WED, instead of today equals three.''',
     *(g := CO('enum', size=21, gap=32)),
     HLx(180, TOP, 32, 2, 2, g['cw']))
beat(p, '''And a favourite viva question: what is a self-referential structure? It's a structure that contains a pointer to its own type. Struct Node has data, and next, a pointer to another struct Node. This is how linked lists, trees and graphs are built.''',
     Code(L(10) - 26, ['struct Node {', '    int data;', '    struct Node *next;    // pointer to its own type', '};'], 'self-referential structure', x=180, w=1100, size=24, gap=38),
     T(14, 'Used to build linked lists, trees and graphs', x=180, size=32, font='bold', color='green'))

p = page('Viva Questions: Structures and Unions', 13)
e1, m = VQ(0, 'Difference between structure and array?', 'An array holds many values of the SAME type. A structure groups values of DIFFERENT types.')
e2, m = VQ(m + 1, 'When do we use . and when -> ?', 'Dot with a structure variable (s.roll). Arrow with a pointer to a structure (p->roll).')
e3, m = VQ(m + 1, 'What is the size of a union?', 'The size of its largest member (rounded up for alignment).')
e4, m = VQ(m + 1, 'Why is sizeof(struct) sometimes bigger than the sum of its members?', 'Padding: the compiler adds empty bytes so members sit at aligned addresses.')
beat(p, '''Viva questions. Structure versus array? An array holds the same type; a structure groups different types. Dot versus arrow? Dot with a variable, arrow with a pointer.''', *e1, *e2)
beat(p, '''Size of a union? The size of its largest member. And why is a struct sometimes bigger than the sum of its members? Padding, for alignment.''', *e3, *e4)
