# ===================================================================================== TOPIC 14: FILE HANDLING
chapter(14, 'Topic fourteen. File handling.')

p = page('Why Files? FILE Pointer and fopen Modes', 14)
beat(p, '''Variables live in RAM, and RAM is cleared when the program ends. To keep data permanently, like marks or a bank balance, we store it in a file on the disk. In C, you work with a file through a FILE pointer. fopen opens the file and gives you that pointer. If it can't open the file, it returns null, so always check.''',
     S(0, 'RAM is temporary.  Files keep data permanently.', color='black', size=38),
     T(1, 'FILE *fp = fopen("notes.txt", "w");    if (fp == NULL) { ... }', size=31, font='mono', color='black'))
beat(p, '''The second argument is the mode. r opens for reading, and the file must already exist. w opens for writing: it creates the file, or erases it if it exists. a means append: it adds to the end without erasing. A plus after the letter allows both reading and writing. And adding b, like r b or w b, opens it as a binary file.''',
     Tab(180, L(3) - 30, [170, 820, 520], 56, [['Mode', 'Meaning', 'If the file does not exist'], ['"r"', 'read', 'returns NULL'],
         ['"w"', 'write: ERASES old content', 'creates it'], ['"a"', 'append: add to the end', 'creates it'], ['"r+"', 'read + write', 'returns NULL'],
         ['"w+"', 'read + write, erases first', 'creates it'], ['"a+"', 'read + append', 'creates it'], ['"rb", "wb"', 'binary versions', '(same as above)']], color='blue', size=28,
         colors={(2, 1): 'red'}))

p = page('Write a File, Then Read It Back', 14)
beat(p, '''Here's the full cycle. Open notes dot txt in write mode, check for null, and write two lines with fprintf. fprintf works just like printf, but its first argument is the file pointer. Then fclose. fclose is important: it saves any data still waiting in the buffer, and frees the file.''',
     *(g := CO('file', size=21, gap=32)),
     HLx(180, TOP, 32, 4, 4, g['cw']))
beat(p, '''Then we open the same file in read mode, and read it line by line with fgets, until fgets returns null, which means the end of the file. Each line is printed with Read in front. And the output shows exactly the two lines we wrote.''',
     HLx(180, TOP, 32, 9, 5, g['cw'], 'pink'),
     *Notes(g, [('fprintf(fp, ...) = printf into a file', 'black', 'bold'), 'fgets returns NULL at the end', ('Always fclose: saves the buffer', 'red', 'bold')], size=28))

p = page('File Functions, EOF, Text vs Binary', 14)
beat(p, '''The file functions come in pairs. fprintf and fscanf, for formatted text. fputc and fgetc, for one character. fputs and fgets, for one line. fwrite and fread, for blocks of binary data, like a whole structure. And fseek moves to a position in the file, ftell tells the current position, and rewind goes back to the start.''',
     Tab(180, L(0) - 34, [520, 520, 480], 56, [['Write', 'Read', 'For'], ['fprintf(fp, ...)', 'fscanf(fp, ...)', 'formatted text'], ['fputc(c, fp)', 'fgetc(fp)', 'one character'],
         ['fputs(s, fp)', 'fgets(s, n, fp)', 'one line'], ['fwrite(&x, size, n, fp)', 'fread(&x, size, n, fp)', 'binary blocks (structs)'],
         ['fseek(fp, pos, from)', 'ftell(fp)  rewind(fp)', 'move / find position']], color='blue', size=28))
beat(p, '''E O F means end of file. It's a constant, usually minus one, returned by functions like fgetc when there's nothing more to read. And text versus binary files: a text file stores data as readable characters, like a notepad file. A binary file stores the raw bytes from memory, so it's smaller and faster, but you can't read it in notepad.''',
     T(8, 'EOF = End Of File, a constant (usually -1), returned by fgetc / fscanf at the end', size=30, color='red'),
     Tab(180, L(9) - 30, [360, 580, 580], 56, [['', 'Text file', 'Binary file'], ['Stores', 'readable characters', 'raw bytes from memory'],
         ['Open with', '"r", "w", "a"', '"rb", "wb", "ab"'], ['Example', '.txt, .c, .csv', '.exe, .jpg, .dat']], color='blue', size=28))

p = page('Viva Questions: Files', 14)
e1, m = VQ(0, 'Difference between "w" and "a" mode?', '"w" erases the old content (or creates the file). "a" keeps the old content and adds to the end.')
e2, m = VQ(m + 1, 'What does fopen return if the file cannot be opened?', 'NULL. Always check if (fp == NULL) before using the file.')
e3, m = VQ(m + 1, 'What is EOF?', 'A constant (usually -1) that marks the end of a file, returned by fgetc, fscanf and others.')
e4, m = VQ(m + 1, 'Why should we call fclose?', 'It writes any data left in the buffer to the disk and releases the file. Without it, data can be lost.')
beat(p, '''Viva questions. w versus a mode? w erases the old content; a adds to the end. What does fopen return on failure? Null, so always check.''', *e1, *e2)
beat(p, '''What is E O F? A constant, usually minus one, marking the end of the file. And why call fclose? It saves the buffered data and releases the file. Without it, data can be lost.''', *e3, *e4)

# ===================================================================================== TOPIC 15: PREPROCESSOR & COMMAND LINE
chapter(15, 'Topic fifteen. The preprocessor and command line arguments.')

p = page('The Preprocessor and Macros', 15)
beat(p, '''The preprocessor runs before the compiler. Every line that starts with hash is a preprocessor directive, and it has no semicolon at the end. The main directives: hash include to paste a header file, hash define to make a macro, hash undef to remove one, and hash if def, hash if n def, hash else and hash endif for conditional compilation.''',
     *(g := CO('macro', size=21, gap=32)),
     HLx(180, TOP, 32, 1, 4, g['cw']))
beat(p, '''Now the famous macro trap. square of x is defined as x times x, with no brackets. A macro is pure text replacement. So square of two plus three becomes two plus three times two plus three, which is two plus six plus three: eleven, not twenty five! The safe version puts brackets around every x and around the whole thing, and gives twenty five.''',
     HLx(180, TOP, 32, 9, 2, g['cw'], 'pink'),
     *Notes(g, [('SQUARE(2+3) -> 2 + 3 * 2 + 3 = 11', 'red', 'bold'), ('SQ(2+3) -> ((2+3) * (2+3)) = 25', 'green', 'bold'), 'Always bracket macro arguments!'], size=28))
beat(p, '''And conditional compilation: because DEBUG is defined, the line between hash if def DEBUG and hash endif is compiled, and Debug mode is on is printed. Remove the define, and that line disappears from the program completely. Header files use the same idea, called include guards, so they're never pasted twice.''',
     HLx(180, TOP, 32, 11, 3, g['cw'], 'green'))

p = page('Macro vs Function', 15)
beat(p, '''Macro versus function, a classic difference. A macro is replaced by the preprocessor, as text, before compiling. A function is compiled once and called at run time. Macros have no type checking; functions check the types of their arguments. Macros are faster, because there's no function call, but the code gets bigger, since the text is copied everywhere it's used. And macros are harder to debug.''',
     Tab(180, L(0) - 34, [360, 580, 580], 60, [['', 'Macro (#define)', 'Function'], ['Handled by', 'preprocessor (text replacement)', 'compiler (compiled once)'],
         ['Type checking', 'no', 'yes'], ['Speed', 'faster: no call overhead', 'slower: call overhead'], ['Code size', 'bigger: copied every time', 'smaller: one copy'],
         ['Debugging', 'hard', 'easy']], color='blue', size=30),
     T(8, 'Include guard:   #ifndef MY_H   #define MY_H   ...   #endif', size=31, font='mono', color='black'))

p = page('Command-Line Arguments', 15)
beat(p, '''Command line arguments let you give inputs to a program when you start it, from the terminal. main is written with two parameters: int arg c, and char star arg v, square brackets. arg c is the argument count. arg v is an array of strings holding each argument.''',
     *(g := CO('cmdargs', size=22, gap=34)),
     HLx(180, TOP, 34, 2, 1, g['cw']),
     T(0, '$ ./cmdargs hello 42', x=g['ox'], y=g['obot'] + 60, size=30, font='mono', color='black'))
beat(p, '''We ran it as dot slash cmdargs hello forty two. So arg c is three, not two, because the program's own name counts as the first argument. arg v of zero is the program name, arg v of one is hello, and arg v of two is forty two. Note: forty two arrives as a string. To use it as a number, convert it with a to i.''',
     *Notes(g, [('argc counts the program name too', 'red', 'bold'), 'argv[0] = program name', ('"42" is a string -> atoi(argv[2])', 'black', 'bold')], start=1, size=28))

p = page('Viva Questions: Preprocessor', 15)
e1, m = VQ(0, 'What is a preprocessor directive?', 'A line starting with # that is handled before compilation, like #include and #define. No semicolon at the end.')
e2, m = VQ(m + 1, 'What is the output of #define SQUARE(x) x*x and SQUARE(2+3)?', '11, because it expands to 2 + 3 * 2 + 3. Use ((x) * (x)) to get 25.')
e3, m = VQ(m + 1, 'What are argc and argv?', 'argc = number of command-line arguments (including the program name). argv = array of those arguments as strings.')
e4, m = VQ(m + 1, 'Difference between a header file and a library?', 'A header (.h) has declarations. A library has the compiled code of those functions, joined by the linker.')
beat(p, '''Viva questions. What is a preprocessor directive? A line starting with hash, handled before compiling, with no semicolon. The square macro trap? Eleven, because it expands to two plus three times two plus three.''', *e1, *e2)
beat(p, '''What are arg c and arg v? The count of arguments, including the program name, and the arguments themselves as strings. And header file versus library? A header has declarations; the library has the compiled code, joined in by the linker.''', *e3, *e4)
