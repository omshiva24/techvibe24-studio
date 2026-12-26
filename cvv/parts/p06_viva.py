# ===================================================================================== TOPIC 16: RAPID-FIRE VIVA
chapter(16, 'Topic sixteen. The rapid-fire viva round. Pause the video, try to answer each question yourself, then check.')

def rapid(title, qa, says):
    p = page(title, 16)
    els, m = [], 0
    chunks = []
    for q, a in qa:
        e, m2 = VQ(m, q, a, size=30); chunks.append(e); m = m2 + 1
    half = (len(qa) + 1) // 2
    beat(p, says[0], *[x for c in chunks[:half] for x in c])
    beat(p, says[1], *[x for c in chunks[half:] for x in c], Stamp(1560, 120, 'RAPID FIRE', rot=-6, size=30))

rapid('Rapid-Fire Viva: Round 1', [
    ('Declaration vs definition?', 'Declaration announces the name and type. Definition also creates the memory (or gives the function body).'),
    ('What are lvalue and rvalue?', 'lvalue: has a memory address, can be on the left of =. rvalue: just a value. 10 = x; is an error.'),
    ('What is a null statement?', 'A lone semicolon ; that does nothing. Used for empty loop bodies.'),
    ('What is void used for?', 'A function that returns nothing, void fun(); or takes nothing, and the generic pointer void *.'),
    ('What is typecasting?', 'Converting a value to another type on purpose: (float)a / b.')],
    ['''Round one. Declaration versus definition? A declaration announces the name and type. A definition also creates the memory, or gives a function its body. What are L value and R value? An L value has an address and can stand on the left of equals. An R value is just a value, so ten equals x is an error. What is a null statement? A lone semicolon that does nothing.''',
     '''What is void used for? For a function that returns nothing, or takes nothing, and for the generic pointer, void star. And what is typecasting? Converting a value to another type on purpose, like bracket float a.'''])

rapid('Rapid-Fire Viva: Round 2', [
    ('exit(0) vs return 0?', 'return ends the current function (the program only if it is main). exit() ends the whole program from anywhere; it is in stdlib.h.'),
    ('What is a segmentation fault?', 'A crash from touching memory you do not own: a NULL pointer, an out-of-bounds index, or freed memory.'),
    ('++*p vs *p++ ?', '++*p increases the VALUE that p points to. *p++ reads the value, then moves the POINTER ahead.'),
    ('What does volatile mean?', 'The value can change at any time (hardware, interrupts), so the compiler must not optimize it away.'),
    ('What is in a header file?', 'Declarations of functions, macros and types, e.g. stdio.h declares printf. Included with #include.')],
    ['''Round two. exit zero versus return zero? return ends the current function; exit ends the whole program from anywhere. What is a segmentation fault? A crash from touching memory you don't own, like a null pointer or an out of bounds index. Plus plus star p versus star p plus plus? The first increases the value; the second reads the value, then moves the pointer.''',
     '''What does volatile mean? The value can change at any time, like a hardware register, so the compiler must not optimize it away. And what's in a header file? Declarations of functions, macros and types, like stdio dot h declaring printf.'''])

rapid('Rapid-Fire Viva: Round 3', [
    ('Why is C called a structured language?', 'Programs are split into functions and blocks, using if, loops and switch, without needing goto.'),
    ('Compiler error vs warning?', 'An error stops compilation. A warning still compiles, but points to a likely bug. Never ignore warnings.'),
    ('What is a nested structure?', 'A structure inside another, like struct Date inside struct Student.'),
    ('What does the comma operator do?', 'Evaluates left to right; the result is the last value. x = (1, 2, 3); makes x = 3.'),
    ('Why is C so fast?', 'It compiles straight to machine code, runs close to the hardware and has almost no runtime overhead.')],
    ['''Round three. Why is C called a structured language? Because programs are split into functions and blocks, with if, loops and switch, without needing goto. Compiler error versus warning? An error stops compilation; a warning still compiles but points to a likely bug. What is a nested structure? A structure inside another, like a date inside a student.''',
     '''What does the comma operator do? It evaluates left to right, and the result is the last value, so x equals bracket one, two, three gives three. And why is C so fast? It compiles straight to machine code and runs close to the hardware.'''])

rapid('Rapid-Fire Viva: Round 4', [
    ('Can main() take arguments?', 'Yes: int main(int argc, char *argv[]) for command-line arguments.'),
    ('What are bit fields?', 'Structure members with a fixed number of bits, to save memory: unsigned int flag : 1;'),
    ('Static array vs dynamic array?', 'Static: size fixed at compile time. Dynamic: size chosen at run time with malloc, can grow with realloc.'),
    ('What does const do?', 'Makes a variable read-only after it is initialized: const float PI = 3.14;'),
    ('What is the difference between a library function and a system call?', 'A library function (printf) runs in your program; it may ask the OS for help through a system call (write).')],
    ['''Round four. Can main take arguments? Yes, arg c and arg v, for command line arguments. What are bit fields? Structure members with a fixed number of bits, to save memory. Static versus dynamic array? Static has a size fixed at compile time; dynamic is sized at run time with malloc, and can grow with realloc.''',
     '''What does const do? It makes a variable read-only after it's set. And library function versus system call? A library function like printf runs inside your program, and it asks the operating system for help through a system call, like write.'''])

p = page('Must-Know Differences (Part 1)', 16)
beat(p, '''Now the must-know differences. Examiners love "what is the difference between" questions, so here they are in one place. Equals versus double equals: assignment versus comparison. while versus do while: checked first, zero or more runs, versus checked last, at least one run. break versus continue: leave the loop, versus skip to the next round. Call by value versus reference: a copy versus the address.''',
     Tab(180, L(0) - 40, [380, 570, 570], 64, [['Difference', 'First', 'Second'], ['=  vs  ==', 'assigns a value', 'compares, gives 1 or 0'],
         ['while vs do-while', 'checks first: 0+ runs', 'checks last: 1+ runs'], ['break vs continue', 'leaves the loop', 'skips to the next round'],
         ['call by value vs reference', 'copy: original safe', 'address: original changes'], ['local vs global', 'inside a block, garbage', 'outside all, visible, 0'],
         ['array vs structure', 'same type', 'different types'], ['struct vs union', 'separate memory, sum', 'shared memory, largest']], color='blue', size=29))
beat(p, '''Local versus global: inside a block with a garbage default, versus outside all functions, visible everywhere, with a zero default. Array versus structure: same type, versus different types. And struct versus union: separate memory, about the sum of the members, versus shared memory, the size of the largest.''')

p = page('Must-Know Differences (Part 2)', 16)
beat(p, '''Part two. malloc versus calloc: one argument and garbage values, versus two arguments and zeros. Stack versus heap: automatic memory for locals, versus manual memory for malloc. Array versus pointer: a fixed block whose name can't be reassigned, versus a variable holding an address that can point anywhere.''',
     Tab(180, L(0) - 40, [380, 570, 570], 64, [['Difference', 'First', 'Second'], ['malloc vs calloc', '1 argument, garbage', '2 arguments, all zero'],
         ['stack vs heap', 'locals, automatic', 'malloc memory, manual free'], ['array vs pointer', 'fixed block, name fixed', 'holds an address, can move'],
         ['macro vs function', 'text replaced, no type check', 'compiled once, type checked'], ['compiler vs interpreter', 'whole program at once', 'line by line'],
         ['strlen vs sizeof', 'letters before \\0 (run time)', 'bytes of the array (compile time)'], ['text vs binary file', 'readable characters', 'raw bytes']], color='blue', size=29))
beat(p, '''Macro versus function: text replacement with no type checking, versus compiled code with type checking. Compiler versus interpreter: the whole program at once, versus line by line. strlen versus size of: letters before the null character, versus bytes of the whole array. And text versus binary files: readable characters, versus raw bytes.''')

p = page('Guess the Output: Tricky Program', 16)
beat(p, '''Now, guess the output. These are the tricks examiners use. Line one: printf inside printf. The inner printf runs first and prints Hi. It returns the number of characters it printed, two, and the outer printf prints that two. So the output is Hi two, on one line. Line two: size of character A. In C, a character constant like A is an int, so it's four, not one. In C plus plus it would be one.''',
     *(g := CO('tricky', size=21, gap=32)),
     HLx(180, TOP, 32, 4, 2, g['cw']))
beat(p, '''Line three: five by two times two. Five by two is two, integer division, then times two is four. But five by two times two point zero is four point zero, because the division still happened first, as integers. Then the float trap: point one stored in a float is not exactly the same as the double point one, so they're not equal. Never compare floats with double equals.''',
     HLx(180, TOP, 32, 6, 2, g['cw'], 'pink'), HLx(180, TOP, 32, 8, 2, g['cw'], 'green'))
beat(p, '''Next, an unsigned char can only hold zero to two fifty five. Two fifty five plus one wraps around to zero. And last, the semicolon after the for loop makes an empty loop. The loop just counts i up to three, then the printf runs once, printing i equals three.''',
     HLx(180, TOP, 32, 10, 3, g['cw']), HLx(180, TOP, 32, 14, 2, g['cw'], 'pink'),
     *Notes(g, [('printf returns the count: 2', 'black', 'bold'), "sizeof('A') = 4 in C", 'int / int happens first', ('never compare floats with ==', 'red', 'bold')], size=27))

p = page('Guess the Output: Speed Round', 16)
beat(p, '''Speed round. Pause and answer all six yourself, then check. One: printf of seven by two. Two: minus seven percent two. Three: int a equals five, b equals a plus plus, print a and b. Four: ten minus four minus three. Five: tilde five. Six: the square macro without brackets, square of two plus three.''',
     *[T(i * 2, f'{i + 1}.  {q}', size=31, font='mono', color='black') for i, q in enumerate([
         'printf("%d", 7 / 2);', 'printf("%d", -7 % 2);', 'int a = 5, b = a++;   printf("%d %d", a, b);',
         'printf("%d", 10 - 4 - 3);', 'printf("%d", ~5);', '#define SQUARE(x) x*x     printf("%d", SQUARE(2+3));'])],
     Stamp(1560, 120, 'PAUSE!', rot=-6))
beat(p, '''Answers. One: three, integer division. Two: minus one, the sign follows the left number. Three: six and five, post-increment gives the old value to b. Four: three, left to right. Five: minus six, minus of n plus one. Six: eleven, because it becomes two plus three times two plus three. Every one of these came from the real programs in this video.''',
     *[x for i, a in enumerate(['3   (int / int)', '-1  (sign of the left side)', '6 5 (b gets the old value)', '3   (left to right)', '-6  (-(5+1))', '11  (2 + 3 x 2 + 3)'])
       for x in Ans(i * 2 + 1, a, x=300, size=30)])

p = page('How to Answer in the Viva', 16)
beat(p, '''Before we finish, some tips for the viva itself. First, know your own lab programs line by line. Most questions come from your record: why did you use this loop, what does this line do? Second, practise dry runs: trace the variables on paper, round by round. That's how you answer what will this print questions.''',
     *Steps(0, ['Know your own lab programs line by line: most questions come from your record.',
                'Dry run on paper: write each variable and update it round by round.',
                'Use the right words: dereference, null character, base case, fall-through.'], size=32)[0])
beat(p, '''Use the correct words: dereference, null character, base case, fall-through. Answer with the three-step formula: definition, small example, where it's used. Expect follow-ups like: what's the time complexity, or what if the input is zero or negative? And if you don't know something, say so honestly, and tell what you do know. That works much better than guessing.''',
     *[x for k, s in enumerate(['Answer with: definition -> tiny example -> where it is used.', 'Expect follow-ups: time complexity? what if n = 0 or negative?',
                                'Do not know? Say so honestly, then explain what you DO know.'])
       for x in [T(4 + k, f'{4 + k}.', x=200, size=32, font='bold', color='red'), T(4 + k, s, x=244, size=32, color='blue')]],
     Stamp(1500, 560, 'YOU CAN DO IT', rot=-6))

p = page('Last-Minute Revision', 16)
beat(p, '''Last-minute revision. Read this page just before you walk in. C: Dennis Ritchie, nineteen seventy two, thirty two keywords, middle-level and procedural. int divided by int is an int. Ampersand in scanf gives the address. a plus plus uses then increases; plus plus a increases then uses. do while runs at least once. switch takes only integers and characters, and needs break. Array index starts at zero, as an offset. A string ends with backslash zero.''',
     *Bul(0, 'C: Dennis Ritchie, 1972, Bell Labs · 32 keywords · middle-level, procedural', size=31),
     *Bul(1, 'int / int = int · % only for integers · = assigns, == compares', size=31),
     *Bul(2, '& in scanf = address · a++ use-then-add, ++a add-then-use', size=31),
     *Bul(3, 'do-while runs at least once · switch: int/char only, needs break', size=31),
     *Bul(4, 'index starts at 0 (offset) · string ends with \\0 · strcmp, not ==', size=31))
beat(p, '''Functions: call by value copies, call by reference uses addresses, and recursion needs a base case. static keeps its value and defaults to zero. A pointer stores an address; star means value at; a of i equals star of a plus i. malloc gives garbage, calloc gives zeros, and every malloc needs a free. struct members have separate memory; a union shares one. Always fclose your files. Bracket your macros. And arg c includes the program name.''',
     *Bul(6, 'by value = copy · by reference = address · recursion needs a base case', size=31),
     *Bul(7, 'static: keeps value, default 0 · register: no & · extern: defined elsewhere', size=31),
     *Bul(8, 'pointer = address · *p = value at · a[i] == *(a+i) · NULL, wild, dangling, void', size=31),
     *Bul(9, 'malloc = garbage, calloc = zeros, realloc resizes, free every malloc', size=31),
     *Bul(10, 'struct: separate memory · union: shared, size of largest · padding', size=31),
     *Bul(11, 'fopen -> NULL check -> fclose · bracket macro args · argc counts program name', size=31),
     Stamp(1540, 120, 'REVISE', rot=-6))
beat(p, '''That's the complete C programming viva, every topic from the basics to files. If this helped you, like the video, share it in your class group, and subscribe to TechVibe twenty-four. Comment any doubt below, and I'll answer it. All the best for your viva.''',
     T(13, 'Like · Share with your class · Subscribe to @TECHVIBE24 · Comment your doubts!', size=31, font='bold', color='black'),
     T(14, 'Made by P Om Shiva, M.Tech CSE (2nd year), Pondicherry University · Voiceover is AI-generated', size=24, color='grey'))

p = page('All the best!', 0, kind='outro')
beat(p, '''All the best. See you in the next one shot.''')
