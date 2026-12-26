# ===================================================================================== TOPIC 1: INTRODUCTION
chapter(1, 'Topic one. Introduction to C.')

p = page('What Is C?', 1)
beat(p, '''C is a general-purpose programming language. It was developed by Dennis Ritchie at Bell Labs in 1972, mainly to write the UNIX operating system. It came from two older languages: B C P L, and then B, written by Ken Thompson. That's why it's called C: the next letter after B.''',
     S(0, 'C = general-purpose, procedural language', color='black', size=40),
     T(1, 'Developed by Dennis Ritchie, Bell Labs, 1972, to write UNIX', size=36, color='blue'),
     *Flow(180, L(2) - 10, ['BCPL', 'B', 'C'], w=220, h=66, gap=80, color='blue', size=32),
     T(3, '(Ken Thompson wrote B; C is "the next letter")', x=1050, size=30, color='grey'))
beat(p, '''Why is C still taught first? Because it's fast, it's portable, meaning the same code runs on many machines, and it lets you work close to the hardware, with memory addresses and bits. Operating systems, compilers, embedded devices like your washing machine, all use C. And most modern languages, like C plus plus, Java and Python, borrowed ideas from C. That's why it's called the mother of programming languages.''',
     S(5, 'Features (a favourite viva question)', color='red', size=38),
     *Bul(6, 'Fast: compiled straight to machine code'),
     *Bul(7, 'Portable: the same code compiles on many machines'),
     *Bul(8, 'Structured: a program is split into functions'),
     *Bul(9, 'Low-level access: pointers, memory addresses, bits'),
     *Bul(10, 'Rich library: printf, scanf, strlen, malloc ...'),
     T(12, 'Used in: operating systems, compilers, embedded systems, databases', size=32, color='green'))
beat(p, '''One more classic question: why is C called a middle-level language? Because it has the easy, readable features of a high-level language, like functions and loops, and also the low-level power of assembly, like pointers and direct memory access. It's in the middle. And C is procedural, not object-oriented: there are no classes. That's C plus plus.''',
     T(13, 'Middle-level = high-level readability + low-level power.   Procedural, not OOP.', size=32, font='bold', color='red'),
     Stamp(1500, 120, 'VIVA!', rot=-6))

p = page('Structure of a C Program', 1)
beat(p, '''Every C program follows the same structure. At the top, comments that describe the program. Then the link section, with hash include lines that bring in header files. Then hash define for constants, then global variables. Then the main function, where execution starts. And finally, your own functions.''',
     *[Box(180, L(0) - 40 + 64 * i, 760, 56, lab, 'blue', size=30, fill=f) for i, (lab, f) in enumerate([
         ('1. Documentation: /* comments */', None), ('2. Link section: #include <stdio.h>', 'sky'),
         ('3. Definition section: #define PI 3.14', None), ('4. Global declarations', None),
         ('5. main() { ... }  <- execution starts', 'yellow'), ('6. User-defined functions', None)])])
beat(p, '''Here's the smallest real program, Hello World. Line one: hash include stdio dot h. Hash means it's a preprocessor directive. It copies the standard input output header, which declares printf. Next, int main. Every C program starts running from main, and int means main returns a whole number to the operating system.''',
     *Code(L(7) - 30, [l.rstrip() for l in open(os.path.join(HERE, 'code/hello.c')).read().rstrip().split('\n')], 'hello.c', x=1000, w=880, size=21, gap=32),
     HLx(1000, L(7) - 30, 32, 0, 1, 880), HLx(1000, L(7) - 30, 32, 2, 1, 880, 'pink'))
beat(p, '''Inside the braces, printf prints the text. Backslash n is an escape sequence that moves to a new line. Every statement ends with a semicolon. And return zero tells the operating system that the program ended successfully. The output is: Hello, World.''',
     HLx(1000, L(7) - 30, 32, 4, 1, 880, 'green'), HLx(1000, L(7) - 30, 32, 5, 1, 880, 'sky'),
     T(14, 'Output:  Hello, World!', x=1000, size=34, font='bold', color='green'))

p = page('From Code to Program: Compile, Link, Run', 1)
beat(p, '''What happens when you compile? Four steps. First, the preprocessor handles every line starting with hash. It pastes header files, replaces macros and removes comments. Second, the compiler translates C into assembly language. Third, the assembler turns assembly into machine code, an object file. Fourth, the linker joins your object file with library code, like the real printf, and makes the final program.''',
     *Flow(180, L(0) - 20, ['hello.c', 'Preprocessor', 'Compiler', 'Assembler', 'Linker'], w=270, h=70, gap=60, color='blue', size=28),
     T(2, 'hello.c  ->  hello.i  ->  hello.s  ->  hello.o  ->  a.out / hello.exe', size=32, font='mono', color='black'),
     *Bul(3, 'Preprocessor: #include, #define, removes comments', size=32),
     *Bul(4, 'Compiler: C code -> assembly (finds syntax errors)', size=32),
     *Bul(5, 'Assembler: assembly -> machine code (object file)', size=32),
     *Bul(6, 'Linker: joins library code (printf) -> executable', size=32),
     *Bul(7, 'Loader: copies the program into RAM and runs it', size=32))
beat(p, '''Then the loader puts the program into memory and runs it. With G C C, you type: gcc hello dot c, dash o hello, and then dot slash hello. And remember: C uses a compiler, not an interpreter. A compiler translates the whole program at once, before running. An interpreter translates and runs line by line, like Python.''',
     T(9, '$ gcc hello.c -o hello', size=32, font='mono', color='black'), T(10, '$ ./hello', size=32, font='mono', color='black'),
     Tab(880, L(9) - 40, [300, 310, 310], 56, [['', 'Compiler (C)', 'Interpreter'], ['Translates', 'whole program', 'line by line'],
                                              ['Speed', 'faster to run', 'slower'], ['Errors', 'all at the end', 'stops at first']], color='blue', size=27))

p = page('Types of Errors', 1)
beat(p, '''Examiners love this one: what types of errors can a C program have? Four. Syntax errors, found by the compiler, like a missing semicolon. Linker errors, like calling a function that was never defined: undefined reference. Run-time errors, which happen while running, like dividing by zero. And logical errors: the program runs, but gives the wrong answer, like using plus instead of minus. The compiler can't find logical errors; only you can.''',
     *[x for i, (a, b, c) in enumerate([('Syntax (compile-time)', 'missing ; or }', 'compiler'),
                                        ('Linker', 'undefined reference to fun()', 'linker'),
                                        ('Run-time', 'divide by zero, bad pointer', 'while running'),
                                        ('Logical', 'wrong formula: + instead of -', 'only you!')])
       for x in [Box(180, L(0) - 40 + 130 * i, 460, 90, a, 'red', size=30), T(0, b, x=680, y=L(0) + 10 + 130 * i, size=32, font='mono', color='black'),
                 T(0, 'found by: ' + c, x=1340, y=L(0) + 10 + 130 * i, size=32, color='green')]])

p = page('Viva Questions: Introduction', 1)
e1, m = VQ(0, 'Who developed C, and when?', 'Dennis Ritchie, at Bell Labs, in 1972, to write the UNIX operating system.')
e2, m = VQ(m + 1, 'Is C case-sensitive?', 'Yes. "main" and "Main" are different names. Keywords are always lowercase.')
beat(p, '''Viva time. Question: who developed C, and when? Answer: Dennis Ritchie, at Bell Labs, in 1972, to write UNIX. Question: is C case-sensitive? Yes. Small main and capital Main are different names, and all keywords are lowercase.''', *e1, *e2)
e3, m = VQ(m + 1, 'Why does every program need main()?', 'Execution always starts from main(). Without it, the linker gives an error.')
e4, m = VQ(m + 1, 'Difference between #include <stdio.h> and #include "my.h"?', '< > searches the system folders. " " searches your own folder first, then the system folders.')
e5, m = VQ(m + 1, 'Why return 0 from main?', 'It tells the operating system the program ended successfully. A non-zero value means an error.')
beat(p, '''Question: why does every program need main? Because execution always starts from main. Without it, the linker gives an error. Question: what's the difference between angle brackets and double quotes in hash include? Angle brackets search the system folders. Double quotes search your own folder first, then the system. Question: why return zero? It tells the operating system that everything went fine. A non-zero value means some error.''', *e3, *e4, *e5)

# ===================================================================================== TOPIC 2: TOKENS & DATA TYPES
chapter(2, 'Topic two. Tokens, variables and data types.')

p = page('Tokens: The Smallest Units', 2)
beat(p, '''A C program is made of tokens. A token is the smallest unit the compiler understands, like a word in a sentence. There are six kinds: keywords, identifiers, constants, strings, operators, and special symbols. In int age equals twenty one semicolon, there are five tokens.''',
     S(0, 'Token = smallest meaningful unit of a program', color='black', size=38),
     Tab(180, L(1) - 30, [330, 1180], 54, [['Token', 'Examples'], ['Keywords', 'int  float  if  while  return  struct'],
         ['Identifiers', 'age  total  main  printf  my_var'], ['Constants', '21   3.14   \'A\''], ['Strings', '"Hello"'],
         ['Operators', '+  -  *  /  =  ==  &&'], ['Special symbols', '{ }  ( )  [ ]  ;  ,  #']], color='blue', size=29),
     T(9, 'int  age  =  21  ;     ->  5 tokens', size=34, font='mono', color='red'))
beat(p, '''Keywords are reserved words with a fixed meaning, and you can't use them as names. Standard ANSI C has thirty two keywords. That number is a very common viva question: thirty two. Newer standards added a few more, like inline and underscore Bool, but say thirty two.''',
     S(10, '32 keywords in ANSI C (C89)', color='red', size=38),
     T(11, 'auto break case char const continue default do double else enum extern float for goto if', size=27, font='mono', color='black'),
     T(12, 'int long register return short signed sizeof static struct switch typedef union unsigned', size=27, font='mono', color='black'),
     T(13, 'void volatile while          (C99/C11 added: inline, restrict, _Bool ...)', size=27, font='mono', color='black'))

p = page('Identifiers and Variables', 2)
beat(p, '''An identifier is a name you give: to a variable, a function, or an array. The rules: use only letters, digits and underscore. It can't start with a digit. It can't be a keyword. No spaces or special symbols. And it's case-sensitive.''',
     S(0, 'Rules for identifiers', color='red', size=38),
     *Bul(1, 'Only letters, digits and _ (underscore)'), *Bul(2, 'Cannot start with a digit'),
     *Bul(3, 'Cannot be a keyword'), *Bul(4, 'No spaces, no special symbols like @ # $ -'),
     T(5, 'Valid:    total   _count   marks2   student_name', size=32, font='mono', color='green'),
     T(6, 'Invalid:  2marks  int  total marks  roll-no', size=32, font='mono', color='red'))
beat(p, '''A variable is a named memory location that stores a value, and the value can change. Declaring tells the compiler the type and the name: int age semicolon. Initializing gives it a first value: int age equals twenty one. Important: a local variable that you don't initialize holds a garbage value, whatever was left in that memory.''',
     S(8, 'Variable = named memory location', color='black', size=38),
     T(9, 'int age;          // declaration: type + name', size=32, font='mono', color='black'),
     T(10, 'int age = 21;     // declaration + initialization', size=32, font='mono', color='black'),
     Box(1250, L(8) - 10, 260, 90, 'age = 21', 'blue', size=34), T(0, 'address 1000', x=1290, y=L(10) + 20, size=28, color='grey'),
     T(12, 'A local variable that is not initialized holds a GARBAGE value.', size=34, font='bold', color='red'))

p = page('Data Types and Their Sizes', 2)
beat(p, '''Data types tell the compiler what kind of value a variable holds, and how much memory it needs. The basic types are int for whole numbers, char for a single character, float for decimals, and double for decimals with double the precision. Let's print their real sizes with size of.''',
     *(g := CO('sizes', size=21, gap=32)))
beat(p, '''On this sixty four bit computer with G C C: char is one byte, short two, int four, long eight, float four, double eight. Now the trap: the size of int is not fixed by C. On the old sixteen bit Turbo C compiler, int was only two bytes. So the right viva answer is: it depends on the compiler and the system, usually four bytes today.''',
     *Notes(g, [('int = 4 bytes here, but 2 bytes in old Turbo C!', 'red', 'bold'), 'Size depends on compiler + system.',
                'float: about 7 digits  ·  double: about 15']))

p = page('Kinds of Data Types, Ranges and Modifiers', 2)
beat(p, '''Data types come in four families. Basic: int, char, float, double. Derived: arrays, pointers and functions, built from basic types. User-defined: struct, union, enum and typedef. And void, which means no value.''',
     Tab(180, L(0) - 34, [360, 1150], 56, [['Family', 'Types'], ['Basic (primary)', 'int  char  float  double'],
         ['Derived', 'array  pointer  function'], ['User-defined', 'struct  union  enum  typedef'], ['Void', 'void = no value (e.g. void fun())']], color='blue', size=30))
beat(p, '''Modifiers change the size or the sign: signed, unsigned, short and long. A signed char holds minus one twenty eight to one twenty seven. An unsigned char holds zero to two fifty five, because it has no negative side. A four byte int goes from about minus two point one billion to plus two point one billion.''',
     S(6, 'Modifiers: signed  unsigned  short  long', color='red', size=38),
     Tab(180, L(7) - 30, [420, 700], 54, [['Type', 'Range'], ['signed char (1 byte)', '-128 to 127'], ['unsigned char', '0 to 255'],
                                         ['int (4 bytes)', '-2,147,483,648 to 2,147,483,647'], ['unsigned int', '0 to 4,294,967,295']], color='blue', size=30),
     T(13, 'Formula: n bits signed = -2^(n-1) to 2^(n-1) - 1', size=32, font='mono', color='green'))

p = page('Constants, Escape Sequences, Format Specifiers', 2)
beat(p, '''A constant is a value that can't change. You can write it in two ways: const int max equals one hundred, or hash define MAX one hundred. Difference: const is a real variable with a type, checked by the compiler. Hash define is just text replacement done by the preprocessor, with no type. Also note: single quotes A is one character. Double quotes A is a string of two bytes: A plus the null character.''',
     T(0, 'const int MAX = 100;     // typed, checked by the compiler', size=30, font='mono', color='black'),
     T(1, '#define MAX 100          // text replaced by the preprocessor', size=30, font='mono', color='black'),
     T(2, "'A' = one character         \"A\" = 2 bytes: 'A' + '\\0'", size=30, font='mono', color='red'))
beat(p, '''Escape sequences start with a backslash and mean something special: backslash n is a new line, backslash t is a tab, backslash zero is the null character, and to print a backslash or a quote, you put a backslash before it.''',
     S(4, 'Escape sequences', color='red', size=36),
     Tab(180, L(5) - 32, [130, 290, 130, 290], 52, [['\\n', 'new line', '\\t', 'tab'], ['\\0', 'null character', '\\\\', 'backslash'],
                                                     ['\\"', 'double quote', '\\\'', 'single quote'], ['\\a', 'beep (alert)', '\\r', 'carriage return']], color='blue', size=28, hdr=False))
beat(p, '''Format specifiers tell printf and scanf the type. Percent d for int, percent f for float, percent l f for double in scanf, percent c for char, percent s for a string, percent u for unsigned, percent x for hexadecimal, percent p for an address, and percent percent to print the percent sign itself.''',
     S(4, 'Format specifiers', x=1100, color='red', size=36),
     Tab(1100, L(5) - 32, [140, 400], 46, [['%d', 'int'], ['%f', 'float (%lf double in scanf)'], ['%c', 'char'], ['%s', 'string'],
                                            ['%u / %ld', 'unsigned / long'], ['%x  %o', 'hex  octal'], ['%p', 'address'], ['%%', 'prints %']], color='blue', size=27, hdr=False))

p = page('printf Formatting in Action', 2)
beat(p, '''Let's see the format specifiers working. Percent d prints twenty one. Percent f prints nine point zero two, with six decimal places by default. Percent point two f gives exactly two decimals. Percent x prints two fifty five in hexadecimal, f f. And percent five d prints forty two right-aligned in a space five wide.''',
     *(g := CO('format', size=21, gap=32)),
     HLx(180, TOP, 32, 10, 2, g['cw']), HLx(180, TOP, 32, 14, 2, g['cw'], 'pink'))
beat(p, '''Notice: percent f printed nine point zero two zero zero zero zero, not exactly what you'd guess from nine point zero two. That's because floats store an approximation. Always use point two f when you want a clean number.''',
     *Notes(g, ['%f shows 6 decimals by default.', ('Use %.2f for 2 decimals.', 'green', 'bold')]))

p = page('Viva Questions: Data Types', 2)
e1, m = VQ(0, 'What is the size of int?', 'It depends on the compiler: 4 bytes on modern 32/64-bit systems, 2 bytes on old 16-bit Turbo C. Use sizeof(int) to check.')
e2, m = VQ(m + 1, 'Difference between float and double?', 'float: 4 bytes, about 7 digits of precision. double: 8 bytes, about 15 digits.')
beat(p, '''Viva questions. What is the size of int? It depends on the compiler. Four bytes on modern systems, two bytes on old Turbo C. Use size of to check. Difference between float and double? Float is four bytes, about seven digits of precision. Double is eight bytes, about fifteen digits.''', *e1, *e2)
e3, m = VQ(m + 1, 'What is a garbage value?', 'The leftover value in an uninitialized local variable. Always initialize variables.')
e4, m = VQ(m + 1, 'Is sizeof a function?', 'No. sizeof is an operator (a keyword). It works at compile time and returns size_t.')
beat(p, '''What is a garbage value? It's the random leftover value in an uninitialized local variable. Is size of a function? No! It's an operator, one of the thirty two keywords. It works at compile time.''', *e3, *e4)

# ===================================================================================== TOPIC 3: INPUT & OUTPUT
chapter(3, 'Topic three. Input and output.')

p = page('printf and scanf', 3)
beat(p, '''Input and output functions live in stdio.h. printf prints to the screen. scanf reads from the keyboard. Here's a program that reads your age and your name. Look closely at the two scanf lines.''',
     *(g := CO('io', size=22, gap=34)))
beat(p, '''For age, we write ampersand age. For name, no ampersand. Why? scanf has to store the value inside your variable, so it needs the variable's address, and ampersand gives the address. printf only needs the value, so no ampersand there. And name is an array. An array's name already is the address of its first element, so no ampersand is needed.''',
     HLx(180, TOP, 34, 8, 1, g['cw']), HLx(180, TOP, 34, 10, 1, g['cw'], 'pink'),
     *Notes(g, [('scanf needs an ADDRESS to store into:', 'red', 'bold'), '&age = address of age', 'name is an array: already an address', 'printf needs only the value']))

p = page('More I/O: getchar, putchar, gets vs fgets', 3)
beat(p, '''Two more points about scanf. First, percent s stops at the first space. If you type Ravi Kumar, it reads only Ravi. To read a full line with spaces, use fgets: fgets of name, size of name, stdin. Second, scanf returns the number of values it read successfully, and printf returns the number of characters it printed.''',
     *Bul(0, 'scanf("%s") stops at the first space: "Ravi Kumar" -> "Ravi"'),
     T(1, 'fgets(name, sizeof(name), stdin);   // reads a whole line safely', size=31, font='mono', color='black'),
     *Bul(2, 'scanf returns how many values it read;  printf returns how many characters it printed'))
beat(p, '''And gets? Never use gets. It doesn't check the size of the array, so a long input overflows memory. It was so dangerous that it was removed from the C language in C11. Use fgets instead.''',
     S(4, 'gets vs fgets', color='red', size=38),
     Tab(180, L(5) - 30, [300, 600, 600], 56, [['', 'gets(s)', 'fgets(s, size, stdin)'], ['Size check', 'no -> buffer overflow', 'yes, safe'],
                                              ['Status', 'removed in C11', 'recommended'], ['Newline', 'not stored', 'stored in the string']], color='blue', size=29))
beat(p, '''For single characters: getchar reads one character, putchar prints one character, and puts prints a whole string with a new line. And getch, which you may have used in Turbo C, comes from conio dot h. It's not standard C, so it doesn't work in G C C.''',
     T(10, 'char c = getchar();    putchar(c);    puts("Hello");', size=31, font='mono', color='black'),
     T(11, 'getch() / clrscr() come from conio.h: Turbo C only, not standard C', size=31, color='red'))

p = page('Viva Questions: Input and Output', 3)
e1, m = VQ(0, 'Why do we use & in scanf but not in printf?', 'scanf stores a value, so it needs the address of the variable. printf only reads the value.')
e2, m = VQ(m + 1, 'Why no & when reading a string with scanf?', 'The array name already gives the address of its first element.')
e3, m = VQ(m + 1, 'What does printf return?', 'The number of characters it printed. printf("Hi") returns 2.')
e4, m = VQ(m + 1, 'Why is gets() dangerous?', 'It does not check the array size, so input can overflow memory. Removed in C11; use fgets.')
beat(p, '''Viva questions. Why ampersand in scanf but not in printf? scanf stores a value, so it needs the address. printf only reads the value. Why no ampersand for a string? Because the array name is already an address.''', *e1, *e2)
beat(p, '''What does printf return? The number of characters printed. printf of Hi returns two. Why is gets dangerous? It doesn't check the size, so input can overflow memory. It was removed in C11. Use fgets.''', *e3, *e4)

# ===================================================================================== TOPIC 4: OPERATORS
chapter(4, 'Topic four. Operators and expressions.')

p = page('Types of Operators', 4)
beat(p, '''An operator is a symbol that performs an operation on values called operands. C has these groups: arithmetic, relational, logical, bitwise, assignment, increment and decrement, the conditional operator, and special ones like size of, comma, ampersand, star, dot and arrow.''',
     Tab(180, L(0) - 34, [380, 1130], 56, [['Group', 'Operators'], ['Arithmetic', '+   -   *   /   %'], ['Relational', '<   >   <=   >=   ==   !='],
         ['Logical', '&&   ||   !'], ['Bitwise', '&   |   ^   ~   <<   >>'], ['Assignment', '=   +=   -=   *=   /=   %='],
         ['Increment / decrement', '++   --'], ['Conditional (ternary)', '?  :'], ['Special', 'sizeof   ,   &   *   .   ->']], color='blue', size=29))
beat(p, '''By the number of operands: unary operators take one, like minus x or plus plus. Binary take two, like a plus b. And the only ternary operator, taking three, is the conditional operator: question mark and colon. Also, one equals is assignment; two equals compares. Mixing them up is the most common bug.''',
     T(11, 'Unary: -x  ++i  !a      Binary: a + b      Ternary: c ? x : y', size=31, font='mono', color='black'),
     T(12, '=  assigns a value        ==  compares two values', size=34, font='bold', color='red'))

p = page('The Division and Remainder Traps', 4)
beat(p, '''Arithmetic has two traps. First: an int divided by an int gives an int. Seven by two is three, not three point five; the decimal part is just thrown away. Second: percent gives the remainder, seven percent two is one, and it works only on integers.''',
     *(g := CO('operators', size=21, gap=32)),
     HLx(180, TOP, 32, 4, 2, g['cw']))
beat(p, '''With negative numbers, division rounds toward zero, so minus seven by two is minus three. And the remainder takes the sign of the left number: minus one. To get three point five, make one side a float: seven point zero by two, or cast it, bracket float seven by two.''',
     HLx(180, TOP, 32, 6, 2, g['cw'], 'pink'), HLx(180, TOP, 32, 8, 2, g['cw'], 'green'),
     *Notes(g, [('int / int = int (decimals dropped)', 'red', 'bold'), '% works only on integers', 'make one side float for 3.5']))

p = page('Increment, Decrement and Short-Circuit', 4)
beat(p, '''Now the most-asked operator question: a plus plus versus plus plus a. Post-increment, a plus plus, uses the old value first, then increases. So b becomes five, and a becomes six. Pre-increment, plus plus a, increases first, then uses the new value. So a becomes seven, and c gets seven.''',
     *(g := CO('incdec', size=23, gap=36)),
     HLx(180, TOP, 36, 5, 1, g['cw']), HLx(180, TOP, 36, 7, 1, g['cw'], 'pink'),
     *Notes(g, [('a++ : use, then increase', 'black', 'bold'), ('++a : increase, then use', 'black', 'bold')]))
beat(p, '''A warning: never write things like i equals i plus plus plus plus plus i, changing the same variable twice in one line. That's undefined behaviour. Different compilers give different answers. If an examiner asks for the output, say: it's undefined behaviour.''',
     T(12, 'i = i++ + ++i;   ->  UNDEFINED behaviour (different compilers, different answers)', size=30, font='bold', color='red'))

p = page('Logical Operators and Short-Circuit Evaluation', 4)
beat(p, '''Relational and logical operators give one for true and zero for false. In C, any non-zero value is true. And double ampersand and double bar use short-circuit evaluation. In the first if, x is zero, so the left side is false, and C doesn't even check the right side. That's why ten by x never runs, and the program doesn't crash.''',
     *(g := CO('logical', size=21, gap=32)),
     HLx(180, TOP, 32, 6, 1, g['cw']))
beat(p, '''In the second if, the left side, x equals zero, is already true. For OR, one true side is enough, so plus plus count is skipped, and count stays zero. The last line prints zero, one, zero: AND is false, OR is true, and not five is zero, because five is true.''',
     HLx(180, TOP, 32, 9, 1, g['cw'], 'pink'), HLx(180, TOP, 32, 12, 1, g['cw'], 'green'),
     *Notes(g, [('&& stops at the first false', 'black', 'bold'), ('|| stops at the first true', 'black', 'bold'), 'true = 1, false = 0', 'any non-zero value is true']))

p = page('Bitwise Operators', 4)
beat(p, '''Bitwise operators work on the binary bits. Five is zero one zero one, three is zero zero one one. AND keeps a one only where both bits are one: one. OR gives one where either is one: seven. XOR gives one where the bits are different: six.''',
     *(g := CO('bitwise', size=21, gap=32)),
     HLx(180, TOP, 32, 4, 3, g['cw']))
beat(p, '''Tilde flips every bit; tilde five is minus six, using the rule minus of n plus one. Left shift by one multiplies by two: ten. Right shift by one divides by two: two. Bitwise operators are used in embedded systems, flags and fast tricks, like checking if a number is odd with n and one.''',
     HLx(180, TOP, 32, 7, 3, g['cw'], 'pink'),
     *Notes(g, [('~n = -(n+1)', 'black', 'bold'), '<< 1 multiplies by 2', '>> 1 divides by 2', ('n & 1 == 1  ->  n is odd', 'green', 'bold')]))

p = page('Ternary, Precedence and Type Conversion', 4)
beat(p, '''The conditional operator is a short if else. Condition, question mark, value if true, colon, value if false. Here, max becomes twenty. Then precedence: multiplication happens before addition, so two plus three times four is fourteen. Brackets come first, so with brackets it's twenty. And when operators have equal precedence, associativity decides: minus goes left to right, so ten minus four minus three is three.''',
     *(g := CO('precedence', size=21, gap=32)),
     HLx(180, TOP, 32, 5, 1, g['cw']), HLx(180, TOP, 32, 7, 3, g['cw'], 'pink'))
beat(p, '''Last two lines: a char is really a small integer, its ASCII code. A is sixty five, so A plus one is sixty six, and printed as a char, it's B. This is type conversion. Implicit conversion happens automatically, small types promote to bigger ones: char to int to float to double. Explicit conversion is a cast, like bracket float.''',
     HLx(180, TOP, 32, 10, 2, g['cw'], 'green'),
     *Notes(g, ["'A' = 65 (ASCII), 'a' = 97, '0' = 48", 'Implicit: char -> int -> float -> double', ('Explicit (cast): (float)x', 'black', 'bold')]))

p = page('Precedence Table (Remember the Order)', 4)
beat(p, '''Here's the precedence order, highest first. Brackets. Then unary operators like plus plus, not and size of. Then multiply, divide and remainder. Then plus and minus. Then shifts. Then the comparisons, then equality. Then bitwise AND, XOR and OR. Then logical AND, then logical OR. Then the ternary, then assignment, and the comma is the lowest of all. Almost everything goes left to right, except unary, ternary and assignment, which go right to left.''',
     Tab(180, L(0) - 34, [110, 760, 420], 52, [['#', 'Operators', 'Associativity'], ['1', '( )  [ ]  ->  .', 'left to right'],
         ['2', '++  --  !  ~  -(unary)  *  &  sizeof  (cast)', 'RIGHT to left'], ['3', '*   /   %', 'left to right'], ['4', '+   -', 'left to right'],
         ['5', '<<   >>', 'left to right'], ['6', '<  <=  >  >=', 'left to right'], ['7', '==   !=', 'left to right'], ['8', '&  then  ^  then  |', 'left to right'],
         ['9', '&&   then   ||', 'left to right'], ['10', '?  :', 'RIGHT to left'], ['11', '=  +=  -=  *=  /= ...', 'RIGHT to left'], ['12', ',  (comma)', 'left to right']],
         color='blue', size=27),
     T(14, 'Trick: "Unary, Arithmetic, Shift, Relational, Logical, Ternary, Assignment"', x=1000, size=26, color='red'))

p = page('Viva Questions: Operators', 4)
e1, m = VQ(0, 'Difference between = and ==?', '= assigns a value to a variable. == compares two values and gives 1 (true) or 0 (false).')
e2, m = VQ(m + 1, 'What is short-circuit evaluation?', 'In && and ||, C stops as soon as the answer is known. In a && b, if a is false, b is not checked.')
e3, m = VQ(m + 1, 'Can we use % with float?', 'No, % works only with integers. For floats, use fmod() from math.h.')
e4, m = VQ(m + 1, 'Which is the only ternary operator?', 'The conditional operator ?: . Example: max = (a > b) ? a : b;')
beat(p, '''Viva questions. Equals versus double equals? One assigns, the other compares. What is short-circuit evaluation? In AND and OR, C stops as soon as the answer is known.''', *e1, *e2)
beat(p, '''Can we use percent with float? No, only with integers. For floats, use f mod from math dot h. And which is the only ternary operator? The conditional operator, question mark colon.''', *e3, *e4)
