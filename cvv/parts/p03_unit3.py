# ===================================================================================== TOPIC 7: ARRAYS
chapter(7, 'Topic seven. Arrays.')

p = page('What Is an Array?', 7)
beat(p, '''An array is a collection of elements of the same data type, stored in continuous memory locations, under one name. Instead of five separate variables for five marks, you write one array: int a of five. Each element is reached by its index, written in square brackets.''',
     S(0, 'Array = same-type elements, continuous memory, one name', color='black', size=38),
     T(1, 'int a[5] = {12, 45, 7, 30, 21};', size=34, font='mono', color='black'),
     Cells(300, L(2) + 10, [12, 45, 7, 30, 21], cw=150, h=70, size=34),
     *[T(0, f'a[{i}]', x=330 + 150 * i, y=L(4) + 10, size=28, font='mono', color='red') for i in range(5)],
     *[T(0, str(1000 + 4 * i), x=335 + 150 * i, y=L(5) + 6, size=26, color='grey') for i in range(5)],
     T(0, 'index', x=180, y=L(4) + 10, size=28, color='red'), T(0, 'address', x=180, y=L(5) + 6, size=26, color='grey'))
beat(p, '''Why does the index start at zero? This is a top viva question. Because the index is the offset, the distance from the start. The first element is zero steps away from the start. In memory, the address of a of i is the base address plus i times the size of one element. So a of zero is the base itself. The last index is n minus one.''',
     S(7, 'Why does the index start at 0?', color='red', size=38),
     T(8, 'Index = offset from the start:  address of a[i] = base + i x sizeof(int)', size=32, color='blue'),
     T(9, 'a[0] = base + 0      a[3] = 1000 + 3 x 4 = 1012      last index = n - 1', size=32, font='mono', color='black'),
     Stamp(1500, 520, 'TOP VIVA Q', rot=-6))
beat(p, '''Three more facts. If you initialize only some elements, the rest become zero: int a of five equals one, two, gives one, two, zero, zero, zero. If you give all values, you can skip the size. And C does not check bounds: writing a of five in an array of size five is undefined behaviour. It may crash, or silently change another variable.''',
     *Bul(11, 'int a[5] = {1, 2};       ->  1 2 0 0 0   (rest become 0)', size=32),
     *Bul(12, 'int a[] = {4, 5, 6};     ->  size 3 is worked out for you', size=32),
     *Bul(13, 'NO bounds checking: a[5] in a size-5 array = undefined behaviour!', size=32, color='red'))

p = page('Array Program: Sum, Max, Linear Search', 7)
beat(p, '''One loop does three jobs. It adds every element to sum. It keeps the biggest value in max, starting from a of zero. And it does a linear search: compare each element with the key, thirty, and remember where it was found. Linear search checks elements one by one, so it takes order n time, and works on unsorted arrays too.''',
     *(g := CO('array', size=22, gap=34)),
     HLx(180, TOP, 34, 7, 5, g['cw']))
beat(p, '''The last line prints size of the array: twenty bytes, because it's five ints of four bytes each. So the number of elements is size of a, divided by size of a of zero. That trick is a common viva question.''',
     HLx(180, TOP, 34, 14, 1, g['cw'], 'pink'),
     *Notes(g, [('count = sizeof(a) / sizeof(a[0])', 'red', 'bold'), '20 / 4 = 5 elements', 'Linear search: O(n), any order']))

p = page('Bubble Sort', 7)
beat(p, '''Bubble sort compares neighbours and swaps them if they're in the wrong order. After the first pass, the biggest element has bubbled to the end. So each pass can stop one place earlier: that's the n minus one minus i. With n elements, we need n minus one passes.''',
     *(g := CO('bubble', size=22, gap=34)),
     HLx(180, TOP, 34, 6, 7, g['cw']))
beat(p, '''Swapping needs a temporary variable, t, like using an empty glass to swap two drinks. Bubble sort takes order n squared time, so it's slow for big data, but it's the easiest to explain in a viva. The output: one, two, four, five, eight.''',
     HLx(180, TOP, 34, 9, 3, g['cw'], 'pink'),
     *Notes(g, [('Swap needs a temp: t = a; a = b; b = t;', 'black', 'bold'), 'Biggest bubbles to the end each pass', 'Time: O(n²)']))

p = page('Binary Search', 7)
beat(p, '''Binary search is much faster, but the array must be sorted first. Look at the middle element. If it's the key, done. If the key is bigger, throw away the left half. If smaller, throw away the right half. Repeat on what's left.''',
     *(g := CO('binsearch', size=22, gap=34)),
     HLx(180, TOP, 34, 7, 6, g['cw']))
beat(p, '''Searching for forty two in seven elements: mid is index three, value twenty three. Forty two is bigger, so low becomes four. New mid is index five, value fifty seven. Forty two is smaller, so high becomes four. Mid is four, value forty two: found at index four, in just three steps. Each step halves the search, so it's order log n.''',
     *Notes(g, ['mid=3 (23) -> go right', 'mid=5 (57) -> go left', ('mid=4 (42) -> found!', 'green', 'bold'), ('Needs SORTED data.  Time: O(log n)', 'red', 'bold')]))

p = page('2D Arrays: Matrix Multiplication', 7)
beat(p, '''A two dimensional array is an array of arrays, like a table with rows and columns. int A of two two is two rows and two columns. In memory, C stores it row by row; that's called row-major order. Matrix multiplication needs three loops: i for rows, j for columns, and k to walk along a row of A and down a column of B.''',
     *(g := CO('matrix', size=21, gap=32)),
     HLx(180, TOP, 32, 6, 6, g['cw']))
beat(p, '''C of zero zero is one times five plus two times seven, nineteen. C of zero one is one times six plus two times eight, twenty two. And the rule: you can multiply A by B only when the columns of A equal the rows of B.''',
     *Notes(g, ['C[0][0] = 1x5 + 2x7 = 19', 'C[0][1] = 1x6 + 2x8 = 22', ('Rule: columns of A = rows of B', 'red', 'bold'), 'Stored row by row (row-major)']))

p = page('Viva Questions: Arrays', 7)
e1, m = VQ(0, 'Why does the array index start from 0?', 'The index is the offset from the start. a[i] is at base + i x size, so the first element is at offset 0.')
e2, m = VQ(m + 1, 'Does C check array bounds?', 'No. Accessing a[10] in a size-5 array is undefined behaviour; it may crash or corrupt data.')
e3, m = VQ(m + 1, 'Linear vs binary search?', 'Linear: checks one by one, O(n), works on any array. Binary: halves each time, O(log n), needs a sorted array.')
e4, m = VQ(m + 1, 'Can we assign one array to another: a = b; ?', 'No. Copy element by element with a loop (or memcpy). An array name cannot be reassigned.')
beat(p, '''Viva questions. Why does the index start at zero? Because the index is the offset from the start. Does C check bounds? No. It's undefined behaviour.''', *e1, *e2)
beat(p, '''Linear versus binary search? Linear checks one by one, order n, any array. Binary halves each time, order log n, but needs sorted data. Can we write a equals b for arrays? No. Copy element by element.''', *e3, *e4)

# ===================================================================================== TOPIC 8: STRINGS
chapter(8, 'Topic eight. Strings.')

p = page('A String Is a char Array Ending in \\0', 8)
beat(p, '''C has no separate string type. A string is just a character array that ends with the null character, backslash zero, whose ASCII value is zero. That null character marks the end, so functions like printf know where to stop.''',
     S(0, 'String = char array ending with \\0 (null character)', color='black', size=38),
     T(1, 'char s[] = "Ravi";      // size = 4 letters + 1 for \\0 = 5', size=32, font='mono', color='black'),
     Cells(300, L(2) + 10, ['R', 'a', 'v', 'i', '\\0'], cw=150, h=70, size=34, fills={4: 'pink'}),
     *[T(0, f's[{i}]', x=335 + 150 * i, y=L(4) + 10, size=28, font='mono', color='red') for i in range(5)])
beat(p, '''So char s equals Ravi takes five bytes, not four. When you write double quotes, C adds the backslash zero for you automatically. But if you build a string character by character, you must add it yourself, otherwise printf keeps printing garbage until it finds a zero somewhere.''',
     *Bul(6, 'With " " the \\0 is added for you automatically', size=32),
     *Bul(7, 'Building a string char by char? Add \\0 yourself!', size=32, color='red'),
     *Bul(8, 'char s[4] = "Ravi";   -> no room for \\0: a bug', size=32),
     T(10, "'A' = 1 character         \"A\" = 2 bytes  ('A' + '\\0')", size=32, font='mono', color='green'))

p = page('string.h Functions', 8)
beat(p, '''The string dot h header has ready-made functions. strlen counts the characters before the null character: Hello has five. But size of s one gives twenty, the full size of the array. That difference is a classic viva question. strcpy copies one string into another, and strcat joins one string to the end of another.''',
     *(g := CO('strings', size=21, gap=32)),
     HLx(180, TOP, 32, 9, 1, g['cw']), HLx(180, TOP, 32, 10, 2, g['cw'], 'pink'))
beat(p, '''strcmp compares two strings, character by character, by ASCII value. It returns zero if they're equal, a negative number if the first comes earlier, and a positive number if it comes later. Remember: never compare strings with double equals. That compares their addresses, not their letters.''',
     HLx(180, TOP, 32, 13, 2, g['cw'], 'green'),
     *Notes(g, [('strlen = letters before \\0', 'black', 'bold'), ('sizeof = whole array in bytes', 'black', 'bold'), 'strcmp: 0 equal, <0 less, >0 more', ('Never use == for strings!', 'red', 'bold')], size=28))

p = page('All the String Functions You Need', 8)
beat(p, '''Here's the full list to remember. strlen, strcpy, strcat and strcmp we've seen. The n versions, like strncpy and strncat, copy at most n characters, which is safer. strchr finds a character, and strstr finds a word inside a string. And strrev, strupr and strlwr are not standard C. They exist only in Turbo C, so in G C C you write your own reverse.''',
     Tab(180, L(0) - 34, [420, 1100], 54, [['Function', 'What it does'], ['strlen(s)', 'length, without \\0'], ['strcpy(d, s)', 'copy s into d'],
         ['strcat(d, s)', 'join s to the end of d'], ['strcmp(a, b)', '0 if equal, <0 if a < b, >0 if a > b'], ['strncpy / strncat', 'copy / join at most n chars (safer)'],
         ['strchr(s, c)', 'find a character'], ['strstr(s, w)', 'find a word inside s'], ['strrev, strupr, strlwr', 'NOT standard (Turbo C only)']], color='blue', size=29),
     T(11, 'char s[] = "Hi";  -> can change letters     char *p = "Hi";  -> read-only, do not change', size=29, font='mono', color='red'))

p = page('String Program: Reverse and Palindrome', 8)
beat(p, '''A classic program: is a string a palindrome? Compare the first and last characters, then the second and second-last, moving inward. If any pair differs, it's not a palindrome. Then reverse it with two indexes, i from the start and j from the end, swapping and moving inward until they meet.''',
     *(g := CO('strrev', size=21, gap=32)),
     HLx(180, TOP, 32, 7, 3, g['cw']), HLx(180, TOP, 32, 10, 3, g['cw'], 'pink'),
     *Notes(g, ['Compare s[i] with s[n-1-i]', 'Only n/2 comparisons needed', ('madam reversed = madam', 'green', 'bold')]))

p = page('Viva Questions: Strings', 8)
e1, m = VQ(0, 'What is the null character?', '\\0, with ASCII value 0. It marks the end of a string.')
e2, m = VQ(m + 1, 'Difference between strlen and sizeof?', 'strlen counts the characters before \\0, at run time. sizeof gives the bytes of the whole array, at compile time.')
e3, m = VQ(m + 1, 'Why not compare strings with == ?', '== compares the addresses of the arrays, not the letters. Use strcmp(a, b) == 0.')
e4, m = VQ(m + 1, 'How to read a string with spaces?', 'Use fgets(s, sizeof(s), stdin). scanf("%s") stops at the first space.')
beat(p, '''Viva questions. What is the null character? Backslash zero, ASCII zero, it ends a string. strlen versus size of? strlen counts the letters before the null; size of gives the whole array in bytes.''', *e1, *e2)
beat(p, '''Why not compare strings with double equals? Because that compares addresses. Use strcmp. How do you read a string with spaces? Use fgets, because scanf stops at the first space.''', *e3, *e4)

# ===================================================================================== TOPIC 9: FUNCTIONS
chapter(9, 'Topic nine. Functions and recursion.')

p = page('What Is a Function?', 9)
beat(p, '''A function is a named block of code that does one task. Why use functions? Write once, use many times. Big programs split into small, easy pieces. And bugs are easier to find. There are two kinds: library functions, already written for you, like printf and strlen, and user-defined functions, which you write.''',
     S(0, 'Function = a named block of code that does one task', color='black', size=38),
     *Bul(1, 'Reuse: write once, call many times'), *Bul(2, 'Modularity: big program -> small pieces'), *Bul(3, 'Easy to test and debug'),
     T(4, 'Library: printf, scanf, strlen, sqrt      User-defined: written by you', size=32, color='green'))
beat(p, '''A function has three parts. The declaration, also called the prototype, tells the compiler its name, its return type and its parameter types, before it's used. The definition is the actual body. And the call runs it. The values in the call are actual parameters, or arguments. The names in the definition are formal parameters.''',
     Code(L(6) - 30, ['int add(int, int);              // 1. declaration (prototype)', '',
                      'int main() {', '    int s = add(3, 4);          // 3. call: 3, 4 = actual parameters', '    printf("%d", s);', '}', '',
                      'int add(int a, int b) {        // 2. definition: a, b = formal parameters', '    return a + b;', '}'], 'add.c', x=180, w=1400, size=23, gap=35))

p = page('Call by Value vs Call by Reference', 9)
beat(p, '''This is the most important function question. In call by value, the function gets copies of the variables. swapValue swaps its own copies, x and y, and the originals, a and b, don't change. That's why the first line still shows a ten, b twenty.''',
     *(g := CO('swap', size=21, gap=32)),
     HLx(180, TOP, 32, 2, 4, g['cw']), HLx(180, TOP, 32, 15, 1, g['cw']))
beat(p, '''In call by reference, we pass the addresses, ampersand a and ampersand b. The function receives pointers, and star x means the value at that address, so it changes the originals. Now a is twenty and b is ten. One deep point: strictly, C only has call by value. Call by reference is simulated by passing addresses, which are themselves copied.''',
     HLx(180, TOP, 32, 7, 4, g['cw'], 'pink'), HLx(180, TOP, 32, 17, 1, g['cw'], 'pink'),
     *Notes(g, [('By value: copies, originals safe', 'black', 'bold'), ('By reference: addresses, originals change', 'black', 'bold'), 'C passes everything by value; pointers simulate reference.'], size=28))

p = page('Recursion', 9)
beat(p, '''Recursion means a function calling itself. Every recursive function needs a base case, a condition where it stops without calling itself again. For factorial, the base case is: if n is zero, return one. Otherwise, return n times fact of n minus one.''',
     *(g := CO('recursion', size=21, gap=32)),
     HLx(180, TOP, 32, 4, 2, g['cw']))
beat(p, '''Fact of five becomes five times fact of four, which is four times fact of three, and so on down to fact of zero, which returns one. Then the answers multiply back up: one twenty. Each call gets its own space on the stack. Without a base case, the calls never end, the stack fills up, and the program crashes with a stack overflow.''',
     *Notes(g, ['fact(5) = 5 x fact(4)', '= 5 x 4 x 3 x 2 x 1 x fact(0)', '= 120', ('No base case -> stack overflow!', 'red', 'bold')]))

p = page('Recursion vs Iteration', 9)
beat(p, '''When is recursion better than a loop? Recursion is shorter and more natural for problems that repeat inside themselves, like factorial, tree traversal, Tower of Hanoi and quick sort. But each call uses stack memory and time, so loops are usually faster. The recursive Fibonacci is a famous example of waste: fib of seven is thirteen, but it calculates the same values again and again.''',
     Tab(180, L(0) - 34, [380, 560, 560], 58, [['', 'Recursion', 'Iteration (loop)'], ['How', 'function calls itself', 'loop repeats a block'],
         ['Stops at', 'base case', 'loop condition'], ['Memory', 'more: a stack frame per call', 'less'], ['Speed', 'slower (call overhead)', 'faster'],
         ['Best for', 'trees, Hanoi, quick sort', 'simple counting']], color='blue', size=29),
     T(8, 'fib(7) = 13, but fib(2) alone is calculated 8 times!', size=32, font='bold', color='red'))

p = page('Viva Questions: Functions', 9)
e1, m = VQ(0, 'What is a function prototype?', 'A declaration that tells the compiler the name, return type and parameter types before the function is used.')
e2, m = VQ(m + 1, 'Call by value vs call by reference?', 'Value: a copy is passed; the original does not change. Reference: the address is passed; the original changes.')
e3, m = VQ(m + 1, 'Can a function return more than one value?', 'Not directly. Use pointer parameters, an array, or return a struct.')
e4, m = VQ(m + 1, 'What is a base case? What if it is missing?', 'The condition where recursion stops. Without it, calls never end: stack overflow.')
beat(p, '''Viva questions. What is a prototype? A declaration that tells the compiler the name, return type and parameters in advance. Call by value versus reference? A copy versus the address.''', *e1, *e2)
beat(p, '''Can a function return more than one value? Not directly. Use pointers, an array, or a struct. And what is a base case? Where recursion stops. Without it, you get a stack overflow.''', *e3, *e4)

# ===================================================================================== TOPIC 10: STORAGE CLASSES
chapter(10, 'Topic ten. Storage classes and scope.')

p = page('Scope, Lifetime and the 4 Storage Classes', 10)
beat(p, '''Every variable has a scope and a lifetime. Scope is where in the program the variable can be used. Lifetime is how long it exists in memory. A storage class decides both, plus where it's stored and its default value. C has four storage classes: auto, register, static and extern.''',
     T(0, 'Scope = WHERE it can be used        Lifetime = HOW LONG it lives', size=34, font='bold', color='black'),
     Tab(180, L(1) - 30, [260, 330, 260, 380, 400], 60, [['Class', 'Stored in', 'Default', 'Scope', 'Lifetime'],
         ['auto', 'memory (stack)', 'garbage', 'local (block)', 'till the block ends'], ['register', 'CPU register*', 'garbage', 'local (block)', 'till the block ends'],
         ['static', 'memory (data)', '0', 'local or file', 'whole program'], ['extern', 'memory (data)', '0', 'global (all files)', 'whole program']], color='blue', size=29,
         colors={(3, 2): 'red', (4, 2): 'red', (3, 4): 'red', (4, 4): 'red'}))
beat(p, '''auto is the default for local variables, so we never write it. register asks the compiler to keep the variable in a C P U register for speed; it's only a request, and you can't take its address with ampersand. static keeps its value between function calls. And extern declares a variable that's defined in another file.''',
     *Bul(7, 'auto: the default for local variables (nobody writes it)', size=32),
     *Bul(8, 'register: a request for speed; cannot use & on it  (* = only a request)', size=32),
     *Bul(9, 'static: keeps its value between calls; default 0', size=32),
     *Bul(10, 'extern: "this variable is defined in another file"', size=32),
     T(12, 'Local = inside a block, garbage by default.   Global = outside all functions, 0 by default.', size=30, color='green'))

p = page('static vs auto: See It', 10)
beat(p, '''Let's see static in action. visit is called three times. a is auto, so it's created fresh with zero on every call, and always prints one. s is static, so it's created only once, and keeps its value: one, two, three. And total is a global variable, visible in every function, so it ends at three.''',
     *(g := CO('storage', size=21, gap=32)),
     HLx(180, TOP, 32, 6, 2, g['cw']), HLx(180, TOP, 32, 2, 1, g['cw'], 'pink'))
beat(p, '''A static variable is initialized only once, at the start of the program, not on every call. One more use: static before a global variable or a function makes it private to that file, so other files can't use it.''',
     *Notes(g, [('auto: fresh every call -> 1, 1, 1', 'black', 'bold'), ('static: created once -> 1, 2, 3', 'black', 'bold'), 'static global/function: private to its file']))

p = page('Viva Questions: Storage Classes', 10)
e1, m = VQ(0, 'What is the default value of a static variable?', 'Zero. Global variables are also 0 by default; local (auto) variables hold garbage.')
e2, m = VQ(m + 1, 'Why can\'t we use & on a register variable?', 'It may be stored in a CPU register, which has no memory address.')
e3, m = VQ(m + 1, 'Difference between local and global variables?', 'Local: inside a block, visible only there, garbage default. Global: outside all functions, visible everywhere, 0 default.')
e4, m = VQ(m + 1, 'What does extern do?', 'Declares a variable that is defined in another file, without creating new memory.')
beat(p, '''Viva questions. Default value of a static variable? Zero. Why no ampersand on register? It may live in a register, which has no memory address.''', *e1, *e2)
beat(p, '''Local versus global? Local is inside a block, garbage by default. Global is outside all functions, visible everywhere, zero by default. And extern? It declares a variable defined in another file.''', *e3, *e4)
