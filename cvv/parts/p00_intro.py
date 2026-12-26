# ===================================================================================== INTRO
p = page('C Programming Viva One Shot', 0, kind='cover')
beat(p, '''Welcome to the complete C programming one shot for your viva. Whether it's your lab viva, your semester viva or a placement interview, this one video covers every topic they ask, from the basics to pointers, structures and files.''')
beat(p, '''Everything is explained in the simplest words, with real programs that I compiled and ran, so every output you see is real. And after every topic, you'll get the exact viva questions examiners ask, with answers. Let's begin.''')

p = page('How This Video Helps You Crack the Viva', 0)
beat(p, '''First, what happens in a C viva? The examiner asks short questions. What is a pointer? Why do we use ampersand in scanf? What is the difference between malloc and calloc? Or they point at your program and ask, what will this print? So you need two things: clear concepts, and the ability to explain in one or two lines.''',
     S(0, 'What the examiner asks', color='red', size=40),
     *Bul(1, 'Definitions: "What is a pointer?"  "What is recursion?"'),
     *Bul(2, 'Reasons: "Why & in scanf?"  "Why does the index start at 0?"'),
     *Bul(3, 'Differences: "malloc vs calloc"  "struct vs union"  "while vs do-while"'),
     *Bul(4, 'Outputs: "What will this program print?"'))
beat(p, '''Here's the simple formula for any answer. One: give the definition in one line. Two: give a tiny example. Three: say where it's used. If you answer like this, you sound confident, even with short answers. We'll practise this formula in every topic.''',
     S(6, 'The 3-step answer formula', color='red', size=40),
     T(7, '1. Definition in one line', size=36, font='bold', color='black'),
     T(8, '2. A tiny example', size=36, font='bold', color='black'),
     T(9, '3. Where it is used', size=36, font='bold', color='black'),
     T(10, 'Example: "A pointer stores an address.  int *p = &x;  Used for arrays, strings, dynamic memory."', size=30, color='green'),
     Stamp(1480, 560, 'VIVA FORMULA', rot=-6))

p = page('The Road Map: 16 Topics', 0)
beat(p, '''Here's our road map. Sixteen topics, in the same order as your syllabus. Unit one: introduction, data types, input and output, and operators. Unit two: decisions and loops. Unit three: arrays, strings, functions and storage classes.''',
     Tab(180, L(0) - 34, [110, 690, 110, 690], 56, [['No.', 'Topic', 'No.', 'Topic'],
         ['1', 'Introduction to C', '9', 'Functions & Recursion'],
         ['2', 'Tokens, Variables & Data Types', '10', 'Storage Classes & Scope'],
         ['3', 'Input and Output', '11', 'Pointers'],
         ['4', 'Operators & Expressions', '12', 'Dynamic Memory Allocation'],
         ['5', 'Decision Making', '13', 'Structures, Unions & Enums'],
         ['6', 'Loops', '14', 'File Handling'],
         ['7', 'Arrays', '15', 'Preprocessor & Command-Line Args'],
         ['8', 'Strings', '16', 'Rapid-Fire Viva & Tricky Outputs']], color='blue', size=29))
beat(p, '''Unit four: pointers, dynamic memory, and structures. Unit five: files, the preprocessor and command line arguments. And topic sixteen is the most important: a rapid-fire viva round, the must-know differences, and tricky guess-the-output questions. Keep a notebook ready.''',
     T(10, 'Topic 16 = rapid-fire viva + differences + guess the output', size=34, font='bold', color='red'),
     T(11, 'Every program here was compiled with gcc and run: every output is real.', size=32, color='green'))
