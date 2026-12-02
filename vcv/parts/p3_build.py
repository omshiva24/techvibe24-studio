# ===================================================================================== CH 9: REAL BUILD 1
p = chapter(9)

p = page('Slice 1: The Scaffold', 9)
beat(p, '''Time for the real build. After the P R D and AGENTS dot M D, slice one is the scaffold: an empty project that runs, with no features yet.
Here's the prompt. Notice the last line: do not build features yet. You want a working skeleton first.''',
     Prompt(L(0), ['Set up React + TypeScript with an esbuild build script (build.mjs)',
                   'and npm scripts for dev, test, typecheck and build.',
                   'Only the scaffold and one placeholder screen. Do not build features yet.']))
beat(p, '''Here's the shape of the project. Pure logic, like money and settling up, lives in its own folder with its tests.
The screens live in components. And public holds the icons and fonts. Keeping logic separate from screens makes testing easy.''',
     Code(L(5), ['hostelsplit/', '  PRD.md  AGENTS.md  package.json  build.mjs  vercel.json',
                 '  src/lib/          <- pure logic + tests: money, settle, upi, share',
                 '  src/components/   <- screens: Expenses, Balances, Settle up, About',
                 '  public/           <- icons, fonts, app manifest'], label='PROJECT SHAPE'))
beat(p, '''We also kept the project tiny: only two packages run in the app, React and React DOM, and the tests use Node's built-in test runner.
Fewer packages means fewer things that can break or be attacked. A Vite setup is also a great choice, and most tools suggest it by default.''',
     T(12, 'Only [h:2 runtime packages]: react + react-dom. Fewer packages = fewer risks.', size=34, color='black'),
     T(13, 'Vite is also a great default; most tools suggest it.', size=32, color='grey'))

p = page('Why Money Is Stored in Paise', 9)
beat(p, '''Now the core logic, and the most interesting bug that never happened. Computers store decimal numbers in binary, so some simple decimals can't be stored exactly.
In JavaScript, zero point one plus zero point two is not exactly zero point three. And zero point two nine times one hundred gives twenty-eight point nine nine nine, and so on.''',
     Code(L(0) - 10, ['> 0.1 + 0.2', '0.30000000000000004', '> 0.29 * 100', '28.999999999999996'], label='JAVASCRIPT CONSOLE', w=760),
     T(0, 'decimals in binary =', x=1020, y=L(1), size=34, color='red'), T(0, 'tiny errors', x=1020, y=L(2), size=34, color='red'),
     T(0, 'in money, tiny errors', x=1020, y=L(3), size=34, color='red'), T(0, 'add up and look like cheating!', x=1020, y=L(4), size=34, color='red'))
beat(p, '''In a money app, a missing paisa here and there adds up, and friends will think someone is cheating.
So the rule in our P R D: store money as whole paise, which are integers. One hundred and twenty rupees fifty paise is stored as twelve thousand and fifty paise.
Integers are always exact.''',
     T(7, 'Fix: store [h:whole paise] (integers). Integers are always exact.', size=38, color='black'),
     T(8, '₹120.50  ->  12050 paise          ₹1,240  ->  124000 paise', x=240, size=36, color='green'))
beat(p, '''Splitting is also done in paise. One hundred rupees between three friends is ten thousand paise: three thousand three hundred and thirty-four for the first,
and three thousand three hundred and thirty-three for the others. The total is exactly one hundred rupees. A test checks this for thousands of cases.''',
     T(10, '₹100 between 3 friends = 10000 paise:', size=36, color='black'),
     T(11, '3334 + 3333 + 3333 = [h:10000] (the extra paisa goes to the first person)', x=240, size=34),
     T(12, 'a test checks the total for thousands of amounts and group sizes', x=240, size=32, color='green'))

p = page('The Settle-Up Algorithm', 9)
beat(p, '''Next, balances. For each friend: balance equals what they paid, minus their fair share. Here's the sample Pondy beach trip.
Arjun paid one thousand four hundred and twenty, but his share is two thousand and seventy-two fifty, so he owes six hundred and fifty-two fifty.
Meena and Karthik get money back, and Divya owes the most. And notice: all the balances add up to exactly zero.''',
     Tab(180, 230, [260, 270, 300, 380], 60, [['Friend', 'Paid', 'Fair share', 'Balance'],
                                             ['Arjun', '₹1,420', '₹2,072.50', 'owes ₹652.50'],
                                             ['Meena', '₹2,410', '₹1,722.50', 'gets ₹687.50'],
                                             ['Karthik', '₹3,000', '₹1,662.50', 'gets ₹1,337.50'],
                                             ['Divya', '₹700', '₹2,072.50', 'owes ₹1,372.50'],
                                             ['Total', '₹7,530', '₹7,530', '₹0']], color='blue', size=30,
         colors={(1, 3): 'red', (2, 3): 'green', (3, 3): 'green', (4, 3): 'red', (5, 3): 'black'}, fills={(5, 3): 'yellow'}))
beat(p, '''Now the settle-up rule. The person who owes the most pays the person who is owed the most, as much as possible. Repeat.
Divya pays Karthik one thousand three hundred and thirty-seven fifty. Divya pays Meena thirty-five. Arjun pays Meena six hundred and fifty-two fifty. Done: three payments.''',
     T(0, 'Biggest ower pays', x=1440, y=262, size=30, color='black'), T(0, 'biggest getter. Repeat.', x=1440, y=302, size=30, color='black'),
     *[T(0, s, x=1460, y=350 + 62 * i, size=32, color='blue') for i, s in enumerate(['Divya -> Karthik ₹1,337.50', 'Divya -> Meena ₹35', 'Arjun -> Meena ₹652.50'])],
     Stamp(1600, 600, '3 PAYMENTS', rot=-6))
beat(p, '''Why does this always work? Every payment clears at least one person to zero. So with four friends, you never need more than three payments.
The perfect minimum in every possible case is a much harder problem; it's N P hard. For a hostel app, simple and correct wins.''',
     T(10, 'Each payment clears at least one person -> at most [h:(friends - 1)] payments', size=36, color='black'),
     T(11, 'The perfect minimum in every case is NP-hard. Simple + correct wins.', size=32, color='grey'))

p = page('Tests Before Code', 9)
beat(p, '''Here's the most important prompt of the whole build. Write the tests first. The tests describe what correct means,
before any logic exists: the split adds up exactly, balances add up to zero, and the number of payments is at most people minus one.''',
     Prompt(L(0), ['In src/lib, write the settle-up logic: equal splits, balances and payments.',
                   'Write the tests FIRST in settle.test.ts, including: Rs 100 split between',
                   '3 people must add up to exactly Rs 100, balances must sum to zero, and',
                   'the number of payments must be at most (people - 1). Then make them pass.'], label='PROMPT 3  (real)'))
beat(p, '''When I ran the tests before the code existed, they failed. That's expected: red first. Then the agent wrote the code, and they turned green.
We also added a test that creates five hundred random trips, with random people and amounts, and checks that every single one settles exactly.''',
     *Flow(200, 500, ['Tests first: RED', 'Write code', 'Tests: GREEN'], w=400, h=76, gap=70, size=32),
     T(0, '+ 1 test makes [h:500 random trips] and checks every one settles exactly', x=200, y=650, size=32, color='black'))
beat(p, '''In the end, HostelSplit has thirty-three tests, and they run in under a second. Why does this matter so much for vibe coding?
Because the A I will change your code again and again. Tests are the alarm that rings when something old breaks. Without tests, you're vibing blind.''',
     Code(L(10), ['$ npm test', '# tests 33', '# pass 33', '# fail 0'], label='TERMINAL (real)', w=520, fill='green'),
     T(0, 'AI changes code again and again.', x=800, y=L(11), size=34, color='black'),
     T(0, 'Tests = the alarm when old things break.', x=800, y=L(12), size=34, color='black'),
     T(0, '[h:No tests = vibing blind.]', x=800, y=L(13), size=36, color='red'))

p = page('How to Read Our Real Tests', 9)
beat(p, '''Many beginners have never read a test, so let's read one from HostelSplit. A test has a name that says what should be true, and assertions that check it.
assert equal, parse rupees of one twenty point five, should give twelve thousand and fifty paise. If the code ever returns something else, the test fails and shows the exact line.''',
     Code(L(0) - 10, ["test('reads whole rupees and paise', () => {", "  assert.equal(parseRupees('120'), 12000);",
                      "  assert.equal(parseRupees('120.5'), 12050);", "  assert.equal(parseRupees(' 1,240 '), 124000);", '});'],
          label='src/lib/money.test.ts  (real, shortened)', w=1250),
     T(0, 'name = the rule', x=1480, y=L(0) + 20, size=32, color='green'),
     T(0, 'assert = the check', x=1480, y=L(2) + 20, size=32, color='green'))
beat(p, '''Good tests also check bad input. This one feeds in empty text, letters, a negative number, too many decimals, and a number in scientific notation,
and checks that every single one is rejected.''',
     Code(L(7), ["for (const bad of ['', 'abc', '-5', '0', '1.234', '1e5', '12..5']) {", '  assert.equal(parseRupees(bad), null);   // must be rejected', '}'],
          label='BAD INPUT TEST', w=1250))
beat(p, '''You don't have to write tests by hand. Ask the agent to write them from your done criteria, then read them like this, and ask yourself:
does this name describe a real rule? Is a tricky case missing? Reading tests is the fastest way to check that the A I understood you.''',
     T(12, '[h:Read the tests the AI writes:] a real rule? a tricky case missing?', size=36, color='black'))

# ===================================================================================== CH 10: REAL BUILD 2
p = chapter(10)

p = page('The Screens', 10)
beat(p, '''With the logic tested, the screens are the easy part. Slice four was the Expenses screen: a form to add an expense, the list of expenses, and the friends list.
Everything is saved on the phone, so there's no server and no login.''',
     Img('v_expenses.png', 1080, 200, h=740), Img('v_balances.png', 1490, 200, h=740),
     T(0, 'Slice 4: Expenses screen', size=36, color='black'),
     *Bul(1, 'add expense: what, amount, paid by, split', size=32),
     *Bul(2, 'list of expenses + total', size=32), *Bul(3, 'friends + optional UPI ID', size=32),
     *Bul(4, 'saved on the phone: no server, no login', size=32))
beat(p, '''For the design, I asked for a look based on the subject, not a generic template. So it looks like the hisaab notebook every hostel has:
a red cover, ruled paper with a red margin, and amounts in blue handwriting. It's built for a three-hundred-sixty pixel phone screen first.''',
     T(6, 'Design idea: the hostel [h:hisaab notebook]', size=34, color='black'),
     T(7, 'red cover, ruled paper, blue handwriting', size=32), T(8, 'mobile first: 360px-wide phones', size=32))
beat(p, '''Slice five added Balances and Settle up. Every balance shows paid, share, and a bar. At the bottom, a check line confirms that everything adds up to zero rupees,
so users can trust it.''',
     T(10, 'Slice 5: Balances (right) + Settle up', size=34, color='black'),
     T(11, 'check line: "all balances add up to ₹0"', size=32, color='green'),
     T(12, '-> users can [h:trust] the maths', size=32, color='black'))

p = page('One-Tap UPI Pay Links', 10)
beat(p, '''Now the feature Indian users love: one-tap U P I payments. A U P I app can be opened with a special link that starts with u p i colon slash slash pay.
The link carries the receiver's U P I I D, their name, the amount, the currency, and a note.''',
     Img('v_settle.png', 1490, 200, h=740),
     Code(L(0), ['upi://pay?pa=meena@example&pn=Meena&am=652.50&cu=INR&tn=Pondy%20trip'], label='UPI PAY LINK', w=1230, size=26),
     *[T(2 + i, s, x=220, size=32, color=c) for i, (s, c) in enumerate([('pa = the receiver\'s UPI ID', 'blue'), ('pn = receiver\'s name', 'blue'),
                                                                      ('am = amount, always 2 decimals', 'blue'), ('cu = INR (rupees)', 'blue'), ('tn = a short note', 'blue')])])
beat(p, '''On an Android phone, tapping it opens your U P I app with everything filled in. You just check and enter your PIN.
Honest note: some U P I apps limit payments started from a link. So the app also shows a Copy U P I I D button as a backup.''',
     T(8, 'Android: tap -> UPI app opens, details filled -> you enter your PIN', size=32, color='green'),
     T(9, 'Honest note: some apps limit link payments -> [h:Copy UPI ID] backup', size=32, color='black'))
beat(p, '''And the tests for this link builder check the tricky cases: names with an ampersand can't break the link, the note is cut to a safe length,
and a wrong U P I I D gives no button at all, instead of a broken one.''',
     *Bul(11, 'tests: "A & K" cannot break the link (encoded)', size=30),
     *Bul(12, 'tests: the note is cut to 50 characters', size=30),
     *Bul(13, 'tests: wrong UPI ID -> no button, never a broken one', size=30))

p = page('Share a Group With One Link', 10)
beat(p, '''Slice six: sharing. How do friends see the same group, without a server? The whole group is turned into text and put inside the link, after the hash sign.
The part after the hash never even reaches the server. When a friend opens the link, the app asks: save to my groups?''',
     Img('s6_banner.png', 1080, 200, h=740), Img('v_share.png', 1490, 200, h=740),
     T(0, 'group -> text -> inside the link', size=34, color='black'),
     M(200, L(1) + 6, 'https://.../#g=eyJpZCI6...', 28, 'blue'),
     T(2, 'the part after # never reaches a server', size=32, color='green'))
beat(p, '''There's also a Send on WhatsApp button, which writes a neat summary: total spent, and every payment with U P I I Ds.''',
     T(4, '+ "Send on WhatsApp": total + every payment', size=32, color='black'))
beat(p, '''But here's the security lesson. Anyone can edit a link. Someone could change an amount to minus five hundred, or add strange code.
So the app never trusts incoming data: it checks every single field, keeps only the fields it knows, and rejects anything broken. A test sends tampered links on purpose.''',
     T(6, 'Anyone can edit a link! e.g. amount = -500', size=34, color='red'),
     T(7, '[h:Never trust incoming data:]', size=34, color='black'),
     *Bul(8, 'check every field (type, range, length)', size=30), *Bul(9, 'keep only known fields', size=30),
     *Bul(10, 'reject broken data', size=30), *Bul(11, 'a test sends tampered links on purpose', size=30),
     Stamp(780, L(13), 'VALIDATE', rot=-6))

p = page('Polish: Make It Feel Like a Real App', 10)
beat(p, '''The difference between a demo and a real app is in the small details. An empty screen should tell people what to do next, like: no expenses yet, add the first one above.
And an error message should say how to fix the problem: write the amount in rupees, like four fifty, or four fifty point five zero.''',
     S(0, 'Empty screen', color='blue', size=38), T(1, '"No expenses yet. Add the first one above."', x=220, size=34, color='green'),
     S(3, 'Helpful error', color='blue', size=38), T(4, '"Write the amount in rupees, like 450 or 450.50."', x=220, size=34, color='green'),
     T(5, 'not: "Invalid input"', x=220, size=32, color='red'))
beat(p, '''Every action should show feedback, like a small message: added bus tickets. Dangerous actions, like deleting a group, should ask first.
And the app should still work on a weak network, which is why HostelSplit saves everything on the phone.''',
     *Bul(7, 'feedback after every action: "Added Bus tickets, ₹1,240"'),
     *Bul(8, 'ask before deleting'), *Bul(9, 'works on a weak network'))
beat(p, '''A great prompt for this: act as a first-time user on a cheap phone, go through every screen, and list everything confusing or unfinished.
Then fix the list, one item at a time.''',
     Prompt(L(11), ['Act as a first-time user on a cheap phone. Go through every screen and',
                    'list everything confusing, unfinished or unclear. Do not fix anything yet.'], label='POLISH PROMPT'))

# ===================================================================================== CH 11: DEBUGGING
p = chapter(11)

p = page('The Debugging Loop', 11)
beat(p, '''Bugs will happen, so let's learn to debug with A I properly. First, read the error. Second, reproduce it: find the exact steps that cause it every time.
Third, tell the A I everything: the exact error, the steps, what you expected, and what actually happened.''',
     *Flow(180, 250, ['Read the error', 'Reproduce it', 'Tell the AI', 'Fix', 'Add a test'], w=280, h=76, gap=52, size=30))
beat(p, '''Fourth, ask it to find the cause and explain it before fixing, so it doesn't just hide the symptom. And fifth, add a test so the same bug can't come back.
Here's the exact prompt I used.''',
     Prompt(L(5), ['Bug: after tapping "Try a sample trip", the screen goes blank.',
                   'Steps: open the app -> tap "Or try it with a sample trip".',
                   'Expected: the sample group opens. Actual: a blank screen.',
                   'Console: TypeError: destroy is not a function',
                   'Find the cause first and explain it simply. Then fix it.'], label='BUG REPORT PROMPT  (real)'))
beat(p, '''Where do you find the error? In the browser, press F twelve and open the Console tab. In the terminal, read the red lines from the top.''',
     T(14, 'Find errors: browser [h:F12 -> Console]; terminal: read the first red lines', size=32, color='black'))

p = page('How to Read an Error Message', 11)
beat(p, '''Error messages look scary, but they have a simple shape. The first line tells you the type of error and the message.
The next lines are the stack trace: the path the code took, with file names and line numbers. Start from the top, and find the first file that is yours.''',
     Code(L(0) - 10, ['TypeError: Cannot read properties of undefined (reading \'name\')',
                      '    at payerName (src/components/Ledger.tsx:42:31)',
                      '    at Ledger (src/components/Ledger.tsx:18:9)',
                      '    at renderWithHooks (react-dom.development.js:15486)'], label='EXAMPLE ERROR', fill='pink'),
     T(5, '1. [h:type + message]: what went wrong', size=32, color='black'),
     T(6, '2. the first line with YOUR file: where (file : line : column)', size=32, color='black'),
     T(7, '3. lines from libraries (react-dom...): usually not the cause', size=32, color='grey'))
beat(p, '''Here are the errors you'll see most often. Cannot read properties of undefined: something you expected doesn't exist yet. Something is not defined: a typo or a missing import.
Module not found: a wrong path, or a package that isn't installed. And a C O R S error: the browser blocked a request to another website.''',
     Tab(180, L(8) + 10, [700, 840], 54, [['Error', 'Usually means'],
                                         ['Cannot read properties of undefined', 'a value is missing (not loaded yet?)'],
                                         ['X is not defined', 'typo, or a missing import'],
                                         ['Module not found', 'wrong path, or package not installed'],
                                         ['CORS error', 'browser blocked a call to another site']], color='blue', size=28))

p = page('Our Real Bug', 11)
beat(p, '''Here's a real bug from HostelSplit. I tapped try a sample trip, and the screen went blank. The production build only said: d is not a function.
That's useless, because production code is minified. So I made a development build, and React gave a clear warning: an effect must not return anything except a clean-up function.''',
     T(0, 'Symptom: blank screen. Error: "d is not a function" (minified, useless)', size=32, color='red'),
     T(1, 'Development build -> React: "useEffect must not return anything', size=32, color='black'),
     T(2, 'besides a function, which is used for clean-up"', x=240, size=32, color='black'))
beat(p, '''Here's the cause. This line used an arrow function without curly braces, so it returns whatever scroll to returns. For years, that was nothing.
But new versions of Chrome make scroll to return a Promise. React tried to call that Promise as a clean-up function, and crashed.''',
     Code(L(4), ['useEffect(() => window.scrollTo(0, 0), [view]);      // before: returns a Promise'], label='BEFORE (crash)', fill='pink', w=1540),
     Code(L(7), ['useEffect(() => { window.scrollTo(0, 0); }, [view]);  // after: returns nothing'], label='AFTER (fixed)', fill='green', w=1540))
beat(p, '''The fix was two curly braces. And the lesson is big: code that worked for years broke because the browser changed.
That's why we test in a real, current browser, and why I wrote this bug into a bug log file in the project, so future me, and future agents, learn from it.''',
     T(11, 'Fix = 2 curly braces. Lesson: [h:the browser changed], not our code.', size=36, color='black'),
     T(12, 'test in a real, current browser  ·  write it in docs/BUG-LOG.md', size=32, color='green'))

p = page('When AI Goes in Circles', 11)
beat(p, '''Sometimes the A I gets stuck. Signs: it tries the same fix again, fixing one thing breaks another, it keeps adding more and more code,
or it keeps apologising and saying, now it's fixed, when it isn't.''',
     S(0, 'Signs the AI is stuck', color='red'),
     *Bul(1, 'tries the same fix again', color='red'), *Bul(2, 'fixing one thing breaks another', color='red'),
     *Bul(3, 'keeps adding more and more code', color='red'), *Bul(4, '"Sorry! Now it is fixed." (it is not)', color='red'))
beat(p, '''Here's what to do. Stop. Run git restore dot to go back to the last good commit. Start a new session, so the messy history is gone.
Give it only the rules and the exact error, and make the step smaller.''',
     S(6, 'What to do', color='green'),
     *Bul(7, 'STOP. [h:git restore .] -> back to the last good save', color='green'),
     *Bul(8, 'new session (clean desk) + AGENTS.md + exact error', color='green'),
     *Bul(9, 'make the step smaller', color='green'))
beat(p, '''Ask it to add logging, so you can see what's really happening. Check the official docs of the library. Ask a different A I model for a second opinion.
And sometimes the fastest fix is to take a break, and read the code yourself.''',
     *Bul(10, 'add logging: "print the values at each step"', color='green'),
     *Bul(11, 'check the official docs of the library', color='green'),
     *Bul(12, 'second opinion from a different AI model', color='green'),
     *Bul(13, 'take a break, then read the code yourself', color='green'))
