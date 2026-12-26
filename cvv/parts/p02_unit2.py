# ===================================================================================== TOPIC 5: DECISION MAKING
chapter(5, 'Topic five. Decision making.')

p = page('if, if-else and the else-if Ladder', 5)
beat(p, '''Decision-making statements let a program choose what to do. The simple if runs a block only when the condition is true. If else picks one of two blocks. And when there are many choices, we use the else if ladder: C checks each condition from the top, and runs the first one that's true.''',
     *(g := CO('grade', size=22, gap=34)),
     HLx(180, TOP, 34, 6, 8, g['cw']))
beat(p, '''Here, marks is seventy eight. Is it ninety or more? No. Seventy five or more? Yes. So it prints Grade B, and skips all the remaining checks. The last line uses the ternary operator to print even or odd. Seventy eight percent two is zero, so it's even.''',
     HLx(180, TOP, 34, 8, 2, g['cw'], 'green'), HLx(180, TOP, 34, 15, 1, g['cw'], 'pink'),
     *Notes(g, ['Checks from the top,', 'runs the FIRST true one,', 'skips the rest.', ('Ladder ends with else (default)', 'black', 'bold')]))

p = page('Two Classic if Traps', 5)
beat(p, '''Two traps that examiners love. Trap one: writing if x equals five with a single equals. That assigns five to x, and five is non-zero, so the condition is always true. Always use double equals to compare.''',
     S(0, 'Trap 1: = inside if', color='red', size=38),
     T(1, 'if (x = 5)   // assigns 5 -> always TRUE  (bug!)', size=32, font='mono', color='red'),
     T(2, 'if (x == 5)  // compares  (correct)', size=32, font='mono', color='green'))
beat(p, '''Trap two: the dangling else. When you have two ifs and one else, which if does the else belong to? Rule: an else always pairs with the nearest if that doesn't have an else yet, no matter how you indent it. So always use braces to make your meaning clear.''',
     S(4, 'Trap 2: the dangling else', color='red', size=38),
     Code(L(6) - 26, ['if (a > 0)', '    if (b > 0)', '        printf("both positive");', 'else                        // looks like the outer if...',
                      '    printf("a is not positive");   // ...but pairs with if (b > 0)!'], 'dangling else', x=180, w=1300, size=24, gap=38),
     T(13, 'Rule: else pairs with the NEAREST unmatched if.  Use { } to be clear.', size=34, font='bold', color='black'))

p = page('switch: Choosing by Value', 5)
beat(p, '''The switch statement picks a case by matching a value. Here, op is the star character, so it jumps straight to case star and prints forty eight. Then break exits the switch. If no case matches, the default block runs.''',
     *(g := CO('switch', size=23, gap=36)),
     HLx(180, TOP, 36, 10, 1, g['cw']))
beat(p, '''The rules of switch, all common viva questions. The switch value must be an integer or a character, never a float or a string. Case labels must be constants, and no two can be the same. Default is optional and can be written anywhere. And break is needed to stop; without it, execution falls into the next case.''',
     *Notes(g, [('switch rules:', 'red', 'bold'), 'value: int or char only (no float, no string)', 'case labels: unique constants',
                'default: optional, can be anywhere', ('break: stops; without it -> fall-through', 'black', 'bold')], size=28))

p = page('Fall-Through, switch vs if-else, goto', 5)
beat(p, '''What happens without break? Day is two, so C jumps to case two and prints Tuesday. But there's no break, so it keeps going: Wednesday, and Done. This is called fall-through. It's usually a bug, but sometimes it's used on purpose, to give several cases the same code.''',
     *(g := CO('fallthrough', size=22, gap=34)),
     HLx(180, TOP, 34, 7, 3, g['cw'], 'pink'))
beat(p, '''When to use switch, and when if else? Use switch when you compare one variable against fixed values, like a menu. It's cleaner and can be faster. Use if else for ranges and complex conditions, like marks greater than seventy five. And goto jumps to a label anywhere in the function. It works, but it makes code hard to follow, spaghetti code, so avoid it.''',
     *Notes(g, [('switch: one variable vs fixed values (menus)', 'black', 'bold'), ('if-else: ranges, complex conditions', 'black', 'bold'),
                ('goto: jumps to a label; avoid it (spaghetti code)', 'red', 'bold')], size=28))

p = page('Viva Questions: Decision Making', 5)
e1, m = VQ(0, 'Can we use a float or a string in switch?', 'No. The switch expression must be an integer type (int, char, enum). Case labels must be constant integers.')
e2, m = VQ(m + 1, 'What happens if we forget break?', 'Fall-through: execution continues into the next cases until a break or the end of the switch.')
e3, m = VQ(m + 1, 'Is default compulsory? Where can it go?', 'No, it is optional. It can be written anywhere inside the switch; it runs when no case matches.')
e4, m = VQ(m + 1, 'What is the output of if (x = 0) printf("yes"); ?', 'Nothing is printed. x = 0 assigns 0, and 0 means false.')
beat(p, '''Viva questions. Can we use a float or a string in switch? No, only integer types like int, char and enum. What if we forget break? Fall-through: it runs into the next cases.''', *e1, *e2)
beat(p, '''Is default compulsory? No, it's optional and can go anywhere. And a tricky one: what does if x equals zero, with a single equals, print? Nothing! It assigns zero, and zero means false.''', *e3, *e4)

# ===================================================================================== TOPIC 6: LOOPS
chapter(6, 'Topic six. Loops.')

p = page('Three Loops: while, do-while, for', 6)
beat(p, '''A loop repeats a block of code while a condition is true. C has three loops. The while loop checks the condition first, then runs the body. The for loop is the same idea, but keeps the start, the condition and the update in one line. Both are entry-controlled loops: the condition is checked at the entry.''',
     T(0, 'while (condition) { body; }', size=32, font='mono', color='black'),
     T(1, 'for (init; condition; update) { body; }', size=32, font='mono', color='black'),
     T(2, 'do { body; } while (condition);    <- note the semicolon!', size=32, font='mono', color='black'),
     *Flow(180, L(4) - 20, ['init: i = 1', 'check: i <= 5 ?', 'body', 'update: i++'], w=330, h=70, gap=60, color='blue', size=28),
     Arr(1515, L(4) + 56, 735, L(4) + 56, 'red', 'repeat', ly=46, curve=0.25))
beat(p, '''The do while loop is different. It runs the body first, and checks the condition at the end. So it's an exit-controlled loop, and its body always runs at least once, even if the condition is false from the start. And notice the semicolon after while: forgetting it is a syntax error.''',
     Tab(180, L(7) - 30, [400, 560, 560], 56, [['', 'while / for', 'do-while'], ['Checks condition', 'first (entry-controlled)', 'last (exit-controlled)'],
                                              ['Minimum runs', '0 times', 'at least 1 time'], ['Semicolon', 'no ; after while( )', 'needs ; after while( )'],
                                              ['Use for', 'count known (for), unknown (while)', 'menus: show at least once']], color='blue', size=28))

p = page('while vs do-while: Proof', 6)
beat(p, '''Let's prove the difference. i starts at ten. The while loop checks ten less than five: false, so its body never runs. The do while loop runs its body first and prints do while ten, and only then checks the condition, which is false, so it stops. One line of output, from the do while.''',
     *(g := CO('dowhile', size=22, gap=34)),
     HLx(180, TOP, 34, 6, 4, g['cw'], 'pink'), HLx(180, TOP, 34, 11, 4, g['cw'], 'green'),
     *Notes(g, ['while: 0 runs', ('do-while: 1 run, even though i < 5 is false', 'black', 'bold'), 'Perfect for menus: show once, then ask.']))

p = page('break, continue and Infinite Loops', 6)
beat(p, '''Two keywords control loops. continue skips the rest of this round, and goes to the next round. break exits the loop completely. Here, when i is three, continue skips the printf. When i is seven, break stops the loop. So the output is one, two, four, five, six.''',
     *(g := CO('breakcontinue', size=23, gap=36)),
     HLx(180, TOP, 36, 5, 1, g['cw']), HLx(180, TOP, 36, 6, 1, g['cw'], 'pink'),
     *Notes(g, [('continue: skip to the next round', 'black', 'bold'), ('break: leave the loop now', 'black', 'bold'), 'In a for loop, continue still runs i++.']))
beat(p, '''An infinite loop never stops on its own: while one, or for with nothing inside, for semicolon semicolon. All three parts of a for loop are optional. These loops are used in servers and embedded systems, and we leave them with break. Also, break works in loops and switch, but continue works only in loops.''',
     T(11, 'while (1) { ... }      for (;;) { ... }    -> infinite loops', size=30, font='mono', color='black'),
     T(12, 'break: loops + switch        continue: loops only', size=32, font='bold', color='red'))

p = page('Loop Program 1: Prime Number', 6)
beat(p, '''Now the must-know loop programs. Number one: prime check. A prime has exactly two factors, one and itself. We try dividing n by every i from two upward. If any divides evenly, n is not prime, and we break.''',
     *(g := CO('prime', size=23, gap=36)),
     HLx(180, TOP, 36, 7, 3, g['cw']))
beat(p, '''The smart part: we only check while i times i is at most n, that is, up to the square root of n. Why? If n had a factor bigger than its square root, it would also have a matching factor smaller than it. For twenty nine, we only try two, three, four and five. None divide it, so twenty nine is prime.''',
     *Notes(g, [('Check only up to sqrt(n)', 'red', 'bold'), '29: try 2, 3, 4, 5 -> none divide', 'n < 2 is not prime (0, 1)']))

p = page('Loop Program 2: Factorial and Fibonacci', 6)
beat(p, '''Factorial of n is one times two times three, up to n. Start fact at one, not zero, because anything times zero is zero. Multiply by i in each round. Five factorial is one hundred twenty. We use long, because factorials grow very fast.''',
     *(g := CO('factfib', size=21, gap=32)),
     HLx(180, TOP, 32, 4, 5, g['cw']))
beat(p, '''Fibonacci: each number is the sum of the previous two. We keep two variables, a and b, starting at zero and one. In each round we print a, find next as a plus b, then shift: a becomes b, b becomes next. Zero, one, one, two, three, five, eight, thirteen.''',
     HLx(180, TOP, 32, 11, 7, g['cw'], 'pink'),
     *Notes(g, [('fact starts at 1, not 0', 'red', 'bold'), 'use long: factorials grow fast', 'Fibonacci: next = a + b, then shift']))

p = page('Loop Program 3: Reverse and Palindrome', 6)
beat(p, '''Digit programs all use the same two tricks. n percent ten gives the last digit. n divided by ten removes the last digit. To reverse twelve thirty four, take each last digit and add it to rev, times ten. Rev goes four, forty three, four thirty two, four three two one. A palindrome reads the same reversed, like one two two one. Twelve thirty four is not one.''',
     *(g := CO('reverse', size=21, gap=32)),
     HLx(180, TOP, 32, 6, 5, g['cw']),
     *Notes(g, [('n % 10 -> last digit', 'black', 'bold'), ('n / 10 -> remove last digit', 'black', 'bold'), 'rev = rev * 10 + digit']))

p = page('Loop Program 4: Armstrong Number', 6)
beat(p, '''An Armstrong number equals the sum of its digits, each raised to the number of digits. For a three digit number, use cubes. One fifty three: one cubed is one, five cubed is one twenty five, three cubed is twenty seven. One plus one twenty five plus twenty seven is one fifty three. So it's an Armstrong number.''',
     *(g := CO('armstrong', size=21, gap=32)),
     T(0, '153 = 1³ + 5³ + 3³ = 1 + 125 + 27', x=g['ox'], y=g['obot'] + 60, size=32, font='bold', color='green'))
p = page('Pattern Programs: Nested Loops', 6)
beat(p, '''Pattern programs use nested loops: a loop inside a loop. The outer loop counts rows. The inner loop prints the stars for that row. In row i, the inner loop runs i times. So row one has one star, row four has four.''',
     *Code(TOP, [l.rstrip() for l in open(os.path.join(HERE, 'code/pattern.c')).read().rstrip().split('\n')], 'pattern.c', x=180, w=1100, size=23, gap=36),
     HLx(180, TOP, 36, 5, 1, 1100), HLx(180, TOP, 36, 6, 2, 1100, 'pink'),
     *Out(TOP, open(os.path.join(HERE, 'code/out/pattern.txt')).read().rstrip('\n').split('\n'), 'output', x=1330, w=420, size=24, gap=36))

p = page('Viva Questions: Loops', 6)
e1, m = VQ(0, 'Difference between while and do-while?', 'while checks first, so it can run 0 times. do-while checks last, so it runs at least once. do-while needs a ; at the end.')
e2, m = VQ(m + 1, 'Difference between break and continue?', 'break exits the loop (or switch). continue skips the rest of this round and starts the next one.')
e3, m = VQ(m + 1, 'Which parts of a for loop are optional?', 'All three: init, condition and update. for(;;) is an infinite loop.')
e4, m = VQ(m + 1, 'What does for (i = 0; i < 3; i++); printf("%d", i); print?', '3. The semicolon makes an empty loop. printf runs once, after the loop, when i is 3.')
beat(p, '''Viva questions. while versus do while? while checks first and can run zero times. do while checks last and runs at least once. break versus continue? break exits; continue skips to the next round.''', *e1, *e2)
beat(p, '''Which parts of a for loop are optional? All three. And a trick question: a for loop with a semicolon right after the brackets. What prints? Three. The semicolon is an empty body, so the loop just counts to three, and printf runs once, after it.''', *e3, *e4)
