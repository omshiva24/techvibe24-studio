# ===================================================================================== CH 16: JAVASCRIPT BASICS
def OutF(top, path, a=0, b=None, label=None, wrap=None, **kw):
    '''real output lines a..b of code/<path>; wrap=N folds long lines (continuation indented)'''
    import textwrap
    ls = out(path)[a:b]
    if wrap: ls = [w for l in ls for w in (textwrap.wrap(l, wrap, subsequent_indent='    ', break_on_hyphens=False) or [''])]
    lab = label if label is not None else 'real output: ' + path.split('/')[-1]
    return Out(top, ls, lab or None, **kw)      # label='' -> no label

p = chapter(16, 'Unit four: JavaScript. Chapter sixteen. JavaScript basics.')

p = page('What Is JavaScript? Adding It to a Page', 16)
beat(p, '''JavaScript is the programming language of the web. H T M L is the structure, C S S the style, and JavaScript the behaviour: it reacts to clicks, checks forms, and changes the page without reloading. Brendan Eich created it at Netscape in 1995. Its official standard is called ECMAScript; the big update was E S 6, also called E S 2015, and now there's a new edition every year. Browsers run it with engines like V 8 in Chrome; Node.js runs the same V 8 on servers. And no, it has nothing to do with Java, apart from the name.''',
     Tab(180, 236, [380, 580, 580], 48, [['', 'JavaScript', 'Java'], ['Runs in', 'browser (and Node.js)', 'JVM'], ['Typing', 'dynamic (let x = 5; x = "hi")', 'static (int x = 5;)'],
                                        ['Compiled?', 'interpreted / JIT by the engine', 'compiled to bytecode'], ['Objects', 'prototypes (+ class syntax)', 'classes']], color='blue', size=26),
     T(6, 'Standard: [h:ECMAScript] · ES6 = ES2015 · new edition every year · engines: [h:V8] (Chrome, Node), SpiderMonkey (Firefox)', size=27, color='black'))
beat(p, '''Like C S S, there are three ways to add it. Inline, in an event attribute like onclick: avoid this. Internal, inside a script element. And external, a dot j s file with script src: the best way. Where to put the script tag? Either just before the closing body tag, or in the head with the defer attribute, so the H T M L is fully parsed before your code runs. And for output: console dot log goes to the developer console, F twelve; to show things on the page, change the DOM. Document dot write is old and should be avoided.''',
     Code(L(8), ['<button onclick="alert(\'Hi\')">Inline (avoid)</button>', '<script> console.log("internal"); </script>',
                 '<script src="app.js" defer></script>   <!-- external: best; defer = run after HTML is parsed -->'], 'three ways to add JavaScript', size=25, gap=40),
     T(13, 'Output: [h:console.log()] (F12 console) · change the DOM (page) · alert() (pop-up) · [r:document.write()]: old, avoid', size=27, color='black'))

p = page('var, let, const & Data Types', 16)
beat(p, '''Variables. Var is the old way: it's function-scoped, it ignores blocks, and it's hoisted, so using it before the declaration gives undefined instead of an error. Let and const, from E S 6, are block-scoped. Using a let before its declaration throws a ReferenceError: the temporal dead zone. And a const can't be reassigned. Look at the real output: hoisted var is undefined; let throws ReferenceError; the count inside the block didn't change the outer count; var leaked out of its block; and reassigning the const gave a TypeError.''',
     CodeFile(L(0) - 4, 'js/node-demos/basics.js', 2, 11, size=22, gap=30, label='basics.js (lines 2-11)'),
     OutF(580, 'js/node-demos/basics.out.txt', 0, 4, size=22, gap=30, w=760),
     Tab(980, 580, [190, 180, 180, 190], 44, [['', 'var', 'let', 'const'], ['Scope', 'function', 'block', 'block'], ['Hoisting', 'undefined', 'TDZ error', 'TDZ error'],
                                                  ['Reassign', 'yes', 'yes', '[r:no]']], color='blue', size=25))
beat(p, '''JavaScript has eight data types. Seven primitives: number, for both integers and decimals; string; boolean; null, meaning no value on purpose; undefined, meaning not assigned yet; bigint for huge integers; and symbol for unique keys. And one non-primitive: object, which includes arrays and functions. The typeof operator tells you the type. Note two surprises in the output: typeof null is object, a famous old bug, and arrays are objects too, so use Array dot isArray.''',
     OutF(L(10) + 20, 'js/node-demos/basics.out.txt', 4, 5, size=22, gap=32, label='typeof each value (real output)'),
     T(13, 'primitives: number · string · boolean · null · undefined · bigint · symbol   |   object (arrays, functions)', size=27, color='black'),
     T(14, '[r:typeof null] -> "object" (old bug) · arrays: use [h:Array.isArray()]', size=27, color='black'))

p = page('Type Coercion Numerical: Predict the Output', 16)
CO = [l.split('->') for l in out('js/node-demos/coercion.out.txt')]
WHY = ['+ with a string joins text', '- only works on numbers', '* converts both strings', 'true becomes 1', '== converts types first', '=== no conversion: types differ',
       'special rule', 'different types', 'NaN never equals anything', 'binary floating point', 'a 1995 bug, kept forever', 'arrays are objects', 'functions get their own']
rows = [[e.strip(), r.strip(), w] for (e, r), w in zip(CO, WHY)]
beat(p, '''Now a numerical every interviewer loves: type coercion, where JavaScript converts types automatically. Pause and predict each answer, then check. Quote five plus three: when plus meets a string, it joins text, so the answer is the string fifty-three. Quote five minus three: minus only works on numbers, so the string becomes five: two. Quote five times quote two: both become numbers: ten. True plus one: true becomes one: two.''',
     Tab(180, 236, [440, 420, 680], 44, [['Expression', 'Result (node)', 'Why']] + rows[:4], color='blue', size=26))
beat(p, '''Equality. Double equals converts types before comparing, so quote five double-equals five is true. Triple equals doesn't convert, so it's false: always use triple equals. Null double-equals undefined is true by a special rule, but triple equals is false. NaN is never equal to anything, not even itself: use Number dot isNaN. Point one plus point two is not exactly point three, because computers store decimals in binary: round money values. And the typeof results we saw before. All results come from running this file in Node.''',
     Tab(180, 236 + 5 * 44, [440, 420, 680], 44, rows[4:], color='black', size=26, hdr=False,
         colors={(0, 1): 'green', (1, 1): 'red'}),
     T(14, 'Rule: always use [h:===] · NaN: [h:Number.isNaN()] · money: round, or use integers (paise)', size=28, color='black'),
     Stamp(1600, 110, 'NUMERICAL', rot=-6))

p = page('Operators', 16)
beat(p, '''Operators. Arithmetic: plus, minus, times, divide, percent for the remainder, and double star for power: seven divided by two is three point five, because JavaScript has no integer division; seven mod two is one; two to the power ten is ten twenty-four. Increment: x plus plus returns the old value, then adds one; plus plus x adds first. In the output, x plus plus gave five, then x was six, and plus plus x gave seven.''',
     CodeFile(L(0) - 4, 'js/node-demos/basics.js', 18, 22, size=22, gap=32, label='basics.js (lines 18-22)'),
     OutF(L(4) + 4, 'js/node-demos/basics.out.txt', 5, 8, size=22, gap=32))
beat(p, '''Logical operators return one of their values, not just true or false. And returns the first falsy value or the last one: true and yes gives yes. Or returns the first truthy value: null or default gives default: that's how default values were written. But zero or ten gives ten, because zero is falsy. The newer nullish operator, double question mark, only skips null and undefined, so zero double-question-mark ten keeps zero. And the ternary operator is a one-line if-else.''',
     Tab(180, L(8), [380, 1160], 46, [['Type', 'Operators'], ['Arithmetic', '+  -  *  /  %  **  ++  --'], ['Assignment', '=  +=  -=  *=  /=  ??='],
                                     ['Comparison', '==  ===  !=  !==  <  >  <=  >='], ['Logical', '&& (and)  || (or)  ! (not)  ?? (nullish)'], ['Other', 'cond ? a : b (ternary) · typeof · instanceof · ?. (optional chaining)']],
         color='blue', size=26),
     T(14, 'falsy values: [h:false, 0, "", null, undefined, NaN] · everything else is truthy', size=28, color='black'))

p = page('Control Flow & Loops', 16)
beat(p, '''Control flow works like C or Java. If, else if, else: here a function turns marks into grades. Switch compares one value against cases; don't forget break, or execution falls through to the next case. For loops: the classic for with a counter; while, which checks before each run; do-while, which always runs at least once; for-of, which loops over the values of an array; and for-in, which loops over the keys of an object. Break exits a loop; continue skips to the next round.''',
     CodeFile(L(0) - 4, 'js/node-demos/basics.js', 24, 41, size=22, gap=30, w=1180, label='basics.js (lines 24-41)'),
     OutF(L(0) - 4, 'js/node-demos/basics.out.txt', 8, 11, size=22, gap=32, x=1380, w=340))
beat(p, '''The output: ninety-three is O, eighty-six is A plus, seventy-four is A, sixty is B. The switch printed Wednesday. And the while loop added one, two, four and five, skipping three with continue: twelve.''',
     Tab(180, L(11) + 6, [380, 1160], 44, [['Loop', 'Use'], ['for (let i = 0; i < n; i++)', 'counting'], ['while / do...while', 'unknown count / runs at least once'],
                                          ['for...of  /  for...in', 'values of an array  /  keys of an object']], color='black', size=25))

p = page('Pop-up Boxes: alert, confirm, prompt', 16)
beat(p, '''Browsers have three built-in pop-up boxes. Alert shows a message with an OK button and returns nothing. Confirm asks a yes-or-no question with OK and Cancel, and returns true or false. Prompt asks the user to type something, with an optional default value, and returns the text, or null if they press Cancel. Here they work together: ask the name, confirm, then welcome.''',
     CodeFile(L(0) - 4, 'js/dom/dom.js', 45, 51, size=24, gap=36, label='dom.js (lines 45-51)'),
     Tab(180, L(6) + 10, [260, 560, 720], 48, [['Box', 'Shows', 'Returns'], ['alert(msg)', 'message + OK', 'undefined'], ['confirm(msg)', 'question + OK / Cancel', 'true / false'],
                                             ['prompt(msg, default)', 'question + text box', 'the text, or null if Cancel']], color='blue', size=26))
beat(p, '''I tested this in Chrome with an automated test: the three boxes appeared in order, the test typed Riya and pressed OK, and the page logged prompt Riya and confirm true. One warning: pop-ups block the whole page until closed, and they look old-fashioned, so real websites use custom dialogs, like the H T M L dialog element.''',
     OutF(L(11) + 4, 'js/dom/test.out.txt', 0, 1, size=24, gap=36, label='real test in Chrome: the dialogs that appeared'),
     T(14, 'pop-ups [r:block the page] until closed · modern sites use custom dialogs (HTML [h:<dialog>])', size=28, color='black'))

# ===================================================================================== CH 17: FUNCTIONS, OBJECTS, BUILT-INS
p = chapter(17, 'Chapter seventeen. Functions, objects and built-in objects.')

p = page('Functions, Scope & Closures', 17)
beat(p, '''Four ways to write a function. A declaration, with the function keyword: it's hoisted, so you can call it before it's written. A function expression, stored in a variable. An arrow function, shorter, from E S 6: if the body is one expression, it's returned automatically. And parameters can have default values. Template literals, with backticks, insert values with dollar curly braces. Rest parameters, three dots in the parameter list, collect any number of arguments into an array; spread, three dots in a call, does the opposite.''',
     CodeFile(L(0) - 4, 'js/node-demos/functions.js', 2, 10, size=22, gap=32, label='functions.js (lines 2-10)'),
     OutF(570, 'js/node-demos/functions.out.txt', 0, 2, size=24, gap=36, w=900))
beat(p, '''Scope means where a variable can be seen: global, function, or block. And a closure is a function that remembers the variables from where it was created, even after that outer function has finished. Make counter returns an arrow function that still sees count. Each call adds one: one, two, three. Closures give you private data: nothing outside can touch count.''',
     CodeFile(L(9), 'js/node-demos/functions.js', 13, 18, size=22, gap=30, w=900, label='functions.js (lines 13-18)'),
     OutF(L(9), 'js/node-demos/functions.out.txt', 2, 3, size=24, gap=36, x=1140, w=580),
     T(0, '[h:closure] = function + the variables', x=1140, y=L(12), size=26, color='black'), T(0, 'it remembers -> private data', x=1140, y=L(13), size=26, color='black'),
     Stamp(1550, 110, 'MOST ASKED', rot=-6))

p = page('Arrays & Higher-Order Functions: map, filter, reduce', 17)
beat(p, '''Arrays hold lists. A higher-order function takes another function as input. The three most important: map makes a new array by transforming each item: here, students into names. Filter keeps only items that pass a test: students with C G P A nine or more. Reduce combines all items into one value: here, the total C G P A, which we divide by three for the average: nine point zero three. None of them change the original array.''',
     CodeFile(L(0) - 4, 'js/node-demos/functions.js', 21, 26, size=22, gap=32, label='functions.js (lines 21-26)'),
     OutF(466, 'js/node-demos/functions.out.txt', 3, 4, size=22, gap=32))
beat(p, '''Other array methods to know. Push and pop add and remove at the end; unshift and shift at the start. Slice copies a part; splice inserts or deletes in place. IndexOf and includes search; find returns the first match. ForEach just loops. And sort: by default it sorts as text, which surprises everyone, as we'll see next. A callback is any function you pass to another function to be called later, like the result arrow here.''',
     Tab(180, L(7), [460, 640], 44, [['Method', 'Does'], ['push / pop', 'add / remove at the end'], ['unshift / shift', 'add / remove at the start'], ['slice(1, 3)', 'copy part (original unchanged)'],
                                     ['splice(i, n, ...)', 'delete / insert in place'], ['indexOf, includes, find', 'search'], ['forEach, map, filter, reduce', 'loop / transform / keep / combine']],
         color='blue', size=25),
     OutF(L(7) + 20, 'js/node-demos/functions.out.txt', 4, 5, size=22, gap=30, x=1330, w=390, label='callback (real output)'))

p = page('Objects, Classes & Prototypes', 17)
beat(p, '''Objects hold key-value pairs. An object literal uses curly braces, and a method is a function inside an object; this refers to the object itself. You can add or delete properties at any time. Object dot keys lists them: name, C G P A, intro and year, since we deleted skills.''',
     CodeFile(L(0) - 4, 'js/node-demos/objects.js', 2, 7, size=22, gap=32, label='objects.js (lines 2-7)'),
     OutF(470, 'js/node-demos/objects.out.txt', 0, 1, size=22, gap=32, w=900))
beat(p, '''Classes, from E S 6, are a cleaner syntax for creating objects. A constructor sets up each new object. A static property belongs to the class itself: a counter. A getter computes a value like a property. Extends creates a child class, and super calls the parent's constructor. Under the hood, JavaScript uses prototypes: every object links to a prototype object, and looks up missing properties along this chain. The output confirms it: Meera is an instance of Student, and the prototype chain is linked.''',
     CodeFile(L(7) - 14, 'js/node-demos/objects.js', 9, 18, size=22, gap=26, label='objects.js (lines 9-18)'),
     OutF(906, 'js/node-demos/objects.out.txt', 1, 3, size=21, gap=27))

p = page('Built-in Objects & Exceptions', 17)
beat(p, '''JavaScript has built-in objects. String: toUpperCase, split, trim and many more. Math: round, floor, ceil, max, random. Date: careful, months start at zero, so eleven is December; the eleventh of December 2026 is a Friday, day five. And Array sort: by default it converts items to strings, so a hundred comes before nine. Pass a compare function, a minus b, to sort numbers correctly. Destructuring unpacks values from objects and arrays into variables.''',
     CodeFile(L(0) - 4, 'js/node-demos/objects.js', 23, 32, size=22, gap=30, label='objects.js (lines 23-32)'),
     OutF(586, 'js/node-demos/objects.out.txt', 3, 8, size=22, gap=30))
beat(p, '''Errors. Throw creates an error; try runs risky code; catch handles the error; finally always runs, error or not. You can make your own error class by extending Error. Here, checking a hundred twenty marks throws a MarksError, it's caught, and finally runs. Built-in error types: SyntaxError, ReferenceError for unknown variables, TypeError for wrong types, and RangeError.''',
     CodeFile(796, 'js/node-demos/objects.js', 38, 44, size=20, gap=25, w=1000, label='objects.js (lines 38-44)'),
     OutF(796, 'js/node-demos/objects.out.txt', 8, 10, size=20, gap=28, x=1220, w=500),
     T(0, 'SyntaxError · ReferenceError', x=1220, y=L(13) + 10, size=24, color='black'), T(0, 'TypeError · RangeError', x=1220, y=L(14) - 4, size=24, color='black'))

# ===================================================================================== CH 18: DOM, BOM, EVENTS
p = chapter(18, 'Chapter eighteen. The DOM, the BOM and events.')

p = page('The DOM Tree', 18)
beat(p, '''When the browser loads a page, it builds the DOM, the Document Object Model: a tree of objects, one for every element, piece of text and attribute. JavaScript reads and changes this tree, and the page updates immediately. At the top is document. Under it, the html element, with two children, head and body. Elements are element nodes; the words inside are text nodes. Elements have parents, children and siblings, just like a family tree.''',
     Box(760, 250, 240, 64, 'document', 'black', size=28, fill='grey'), Box(760, 360, 240, 64, '<html>', 'blue', size=28, fill='sky'),
     Box(480, 470, 220, 64, '<head>', 'blue', size=28, fill='sky'), Box(1060, 470, 220, 64, '<body>', 'blue', size=28, fill='sky'),
     Box(480, 580, 220, 64, '<title>', 'blue', size=26, fill='sky'), Box(880, 580, 200, 64, '<h2>', 'blue', size=26, fill='sky'), Box(1200, 580, 200, 64, '<ul>', 'blue', size=26, fill='sky'),
     Box(470, 690, 240, 64, '"Web Club"', 'green', size=24, fill='green'), Box(860, 690, 240, 64, '"Members"', 'green', size=24, fill='green'),
     Box(1140, 690, 140, 64, '<li>', 'blue', size=24, fill='sky'), Box(1320, 690, 140, 64, '<li>', 'blue', size=24, fill='sky'),
     Arr(880, 314, 880, 356), Arr(840, 424, 620, 466), Arr(920, 424, 1150, 466), Arr(590, 534, 590, 576), Arr(1130, 534, 990, 576), Arr(1200, 534, 1290, 576),
     Arr(590, 644, 590, 686), Arr(980, 644, 980, 686), Arr(1260, 644, 1210, 686), Arr(1330, 644, 1390, 686),
     T(0, 'element node', x=1500, y=600, size=26, color='blue'), T(0, 'text node', x=1500, y=720, size=26, color='green'))
beat(p, '''A few facts for exams. The DOM is language-independent, but in browsers we use it from JavaScript. It was standardised by the W 3 C in levels one, two and three; today it's the WHATWG DOM living standard. And remember: the DOM is not your H T M L file. The browser fixes mistakes and JavaScript changes it, so the live DOM can differ from the source you wrote.''',
     T(12, 'DOM = live tree of the page · standards: W3C DOM Level 1-3 -> now [h:WHATWG DOM Living Standard]', size=28, color='black'),
     T(13, 'node relations: parentNode · children · firstElementChild · nextElementSibling', size=28, color='blue'),
     T(14, 'the live DOM can differ from your HTML source (browser fixes errors, JS changes it)', size=28, color='green'))

p = page('Selecting & Changing Elements', 18)
beat(p, '''To change the page, first select an element. GetElementById returns one element. GetElementsByClassName and getElementsByTagName return live collections. QuerySelector takes any C S S selector and returns the first match; querySelectorAll returns all matches. Then change it: textContent sets text; style changes inline C S S; classList adds, removes or toggles classes. In our demo, the h2 became Web Club 2026, teal and big.''',
     CodeFile(L(0) - 4, 'js/dom/dom.js', 3, 12, size=22, gap=30, w=1180, label='dom.js (lines 3-12)'),
     ImgW(1420, 250, 300, 'dom_demo.png'),
     Tab(180, L(7) - 10, [560, 680], 44, [['Select', 'Returns'], ['getElementById("title")', 'one element'], ['getElementsByClassName / ByTagName', 'live HTMLCollection'],
                                         ['querySelector(".info")', 'first match (any CSS selector)'], ['querySelectorAll("button")', 'static NodeList of all']], color='blue', size=24))
beat(p, '''Important: textContent versus innerHTML. TextContent treats everything as plain text. InnerHTML parses H T M L tags, which is powerful but dangerous: if you put user input into innerHTML, an attacker can inject a script. That's cross-site scripting, X S S. So use textContent for user data. To build new elements: createElement, set its text, and appendChild; remove deletes it. And setAttribute changes attributes like href or src.''',
     Tab(180, L(12) - 20, [500, 1040], 46, [['', 'Use'], ['textContent', 'plain text: [g:safe] for user input'], ['innerHTML', 'parses HTML: [r:XSS risk] with user input']], color='black', size=26),
     Stamp(1480, 110, 'SECURITY', rot=-6))

p = page('Events: Listeners, Bubbling & Delegation', 18)
beat(p, '''Events are things that happen: a click, a key press, a form submit, the page loading. AddEventListener attaches a function that runs when the event happens. Our Add button creates a new list item on each click. Common events: click and double-click, mouseover, keydown and keyup, input and change on form fields, submit on forms, and DOMContentLoaded when the H T M L is ready. The function receives an event object with details, like e dot target: the element that was clicked.''',
     CodeFile(L(0) - 4, 'js/dom/dom.js', 15, 31, size=20, gap=27, w=1060, label='dom.js (lines 15-31)'),
     Tab(1290, 236, [220, 210], 42, [['Event', 'When'], ['click', 'mouse click'], ['dblclick', 'double click'], ['mouseover', 'pointer enters'], ['keydown', 'key pressed'],
                                    ['input / change', 'field edited'], ['submit', 'form sent'], ['DOMContentLoaded', 'HTML ready'], ['load', 'all loaded']], color='blue', size=22))
beat(p, '''Now, event flow. A click travels in three phases: capture, from the document down to the target; target; then bubbling, back up through every parent. Listeners run in the bubbling phase by default; pass true to listen during capture. Our test clicked the inner button: the log shows outer capture, then inner target, then outer bubble. Event delegation uses bubbling: one listener on the u l handles clicks on every l i, even ones added later. Clicking member two removed it. StopPropagation stops bubbling; preventDefault stops the browser's default action, like following a link.''',
     OutF(L(10) - 10, 'js/dom/test.out.txt', 5, 10, size=22, gap=30, w=860, label='real test in Chrome: #log'),
     Flow(1080, L(10), ['capture\n(down)', 'target', 'bubble\n(up)'], w=170, h=80, gap=50, color='red', size=24),
     T(0, '[h:delegation]: one listener on the parent', x=1080, y=L(12) + 20, size=25, color='black'),
     T(0, '[h:stopPropagation()] stops bubbling', x=1080, y=L(13) + 16, size=25, color='black'),
     T(0, '[h:preventDefault()] stops the default action', x=1080, y=L(14) + 12, size=25, color='black'))

p = page('The BOM: window, location, history, navigator', 18)
beat(p, '''The B O M, Browser Object Model, is everything about the browser outside the page. The top object is window: global variables become its properties, and it has the pop-up methods, timers like setTimeout and setInterval, and the window size. Location holds the current U R L and can redirect. History moves back and forward. Navigator describes the browser: language, online status, geolocation. And screen has the display size. Our demo logged the protocol, language and width.''',
     Tab(180, 236, [300, 1240], 50, [['Object', 'Useful members'], ['window', 'innerWidth, setTimeout(), setInterval(), alert(), open()'], ['location', 'href, protocol, hostname, reload(), assign(url)'],
                                    ['history', 'back(), forward(), go(-1), pushState()'], ['navigator', 'language, onLine, userAgent, geolocation'], ['screen', 'width, height'],
                                    ['document', 'the DOM (it is window.document)']], color='blue', size=26),
     OutF(L(8), 'js/dom/test.out.txt', 4, 5, size=24, gap=36, label='real output (dom.js, line 54)'))
beat(p, '''The difference in one line: the DOM is the page's content; the B O M is the browser around it. Document is actually a property of window, so the DOM lives inside the B O M. Note that unlike the DOM, the B O M had no official standard for years; today, parts of it are defined in the H T M L living standard.''',
     Tab(180, L(11), [300, 620, 620], 48, [['', 'DOM', 'BOM'], ['Is about', 'the page content', 'the browser window'], ['Top object', 'document', 'window (contains document)']], color='black', size=26),
     Stamp(1480, 110, 'COMPARE', rot=-6))

# ===================================================================================== CH 19: FORM VALIDATION
p = chapter(19, 'Chapter nineteen. Form validation with JavaScript.')

p = page('Regular Expressions for Validation', 19)
beat(p, '''Form validation needs regular expressions: patterns that describe text. Caret means start, dollar means end, so the whole value must match. Square brackets list allowed characters: A to Z, or six to nine. Backslash d is a digit, backslash w a word character, backslash s a space. Curly braces count: exactly nine, or three to thirty. Plus means one or more, star zero or more, question mark optional. And brackets with question-mark equals are a lookahead: a check that something exists somewhere, without using it up.''',
     Tab(180, 236, [220, 520, 220, 580], 46, [['Symbol', 'Meaning', 'Symbol', 'Meaning'], ['^  $', 'start, end of text', '{9}  {3,30}', 'exactly 9 / 3 to 30 times'], ['[A-Za-z ]', 'one of these characters', '+  *  ?', '1+ / 0+ / optional'],
                                             ['\\d  \\w  \\s', 'digit, word char, space', '(?=.*\\d)', 'lookahead: has a digit'], ['.', 'any character', '[^\\w\\s]', 'NOT word or space: a symbol']],
         color='blue', size=25))
beat(p, '''Now our four rules. Name: three to thirty letters and spaces. Email: some word characters, an at sign, a domain, a dot, and more. Mobile: starts with six to nine, then exactly nine more digits: a ten-digit Indian mobile number. Password: four lookaheads require a lowercase letter, an uppercase letter, a digit and a symbol, and then dot, eight or more, means at least eight characters. The same rules file runs in the browser and in Node, so we can test it automatically.''',
     CodeFile(L(6) + 6, 'js/validate/rules.js', 2, 13, size=22, gap=30, label='rules.js (lines 2-13)'))

p = page('Validation Code & Test Results', 19)
beat(p, '''Here's the page's script. The form has novalidate, which turns off the browser's own checks so our JavaScript does the job. On submit, it loops through every input, validates the trimmed value, and writes OK or the error message next to the field, coloured green or red. If anything is invalid, preventDefault stops the form from being sent. In the screenshot, I filled the form with mixed values: two fields pass, two fail.''',
     CodeFile(L(0) - 4, 'js/validate/index.html', 24, 36, size=21, gap=28, w=1150, label='validate/index.html (lines 24-36)'),
     ImgW(1390, 250, 330, 'validate.png'))
beat(p, '''And the automated test: nine cases, valid and invalid, run in Node with the same rules file. Riya Sharma passes; R 2 fails. A full email passes; riya at com fails, because there's no dot in the domain. A mobile starting with five fails, and so does a five-digit one. Web at 2026 x passes the password rule; password one two three fails, with no uppercase or symbol. Remember: client-side validation is for user experience. Always validate again on the server.''',
     OutF(L(8) + 10, 'js/validate/test.out.txt', 0, 9, size=21, gap=28, label='node test.js  (real output)'),
     Stamp(1550, L(8), 'TESTED', rot=-6))

# ===================================================================================== CH 20: ES6+, JSON, ASYNC
p = chapter(20, 'Chapter twenty. E S 6 plus, JSON and asynchronous JavaScript.')

p = page('Modern JavaScript: ES6 and After', 20)
beat(p, '''E S 6, in 2015, was the biggest update in JavaScript's history, and new features arrive every year. Here are the ones to know, and where you've already seen them in this video. Let and const. Arrow functions. Template literals with backticks. Destructuring. Spread and rest, three dots. Default parameters. Classes. Promises, and async and await from 2017. Modules with import and export. And newer ones: optional chaining, question-mark dot, which stops safely at null, and the nullish operator.''',
     Tab(180, 236, [500, 560, 480], 46, [['Feature', 'Example', 'Seen in'], ['let / const', 'const PI = 3.14;', 'basics.js'], ['arrow function', 'const mul = (a, b) => a * b;', 'functions.js'],
                                        ['template literal', '`Hello, ${name}!`', 'functions.js'], ['destructuring', 'const { name } = m;', 'objects.js'], ['spread / rest', 'Math.max(...list)', 'functions.js'],
                                        ['class, extends', 'class PGStudent extends Student', 'objects.js'], ['Promise, async/await (2017)', 'await fetch(url)', 'ajax.js'],
                                        ['modules', 'import { add } from "./math.js";', 'Node chapter'], ['?.  and  ??', 'e.target.closest("li")?.dataset', 'todo app.js']], color='blue', size=25))
beat(p, '''Also Map and Set, for key-value pairs and unique values, and for-of loops. Two tips: put type equals module on a script tag to use import in the browser, and remember these features work in every modern browser, so there's no reason to write old var-style code today.''',
     T(13, 'also: [h:Map], [h:Set], for...of, Array.includes, Object.entries · browser modules: <script type="module">', size=28, color='black'),
     Stamp(1550, L(13) + 20, 'MODERN', rot=-6))

p = page('JSON: JavaScript Object Notation', 20)
beat(p, '''JSON is the most common format for sending data between a browser and a server. It looks like a JavaScript object, but the rules are strict. Keys must be in double quotes. Strings use double quotes only. Values can be: string, number, true, false, null, an array, or an object. No functions, no undefined, no comments, and no trailing commas. Two methods convert: JSON dot stringify turns an object into a JSON string; JSON dot parse turns the string back into an object.''',
     CodeFile(L(0) - 4, 'js/node-demos/json.js', 2, 10, size=22, gap=30, label='json.js (lines 2-10)'))
beat(p, '''The real output: stringify gave this compact string, and its type is string. Parse gave back an object, so skills index one is P H P. Passing two as the third argument pretty-prints with indentation. Parsing name colon single-quote Riya throws a SyntaxError, because the key and string aren't in double quotes. And the last line shows what stringify drops: the date became an I S O text, and the function and the undefined value disappeared.''',
     OutF(L(6) + 4, 'js/node-demos/json.out.txt', 0, 2, size=22, gap=30),
     OutF(L(9) - 6, 'js/node-demos/json.out.txt', 9, 11, size=22, gap=30, label='more real output'),
     T(13, 'JSON values: string · number · true/false · null · array · object   [r:no]: functions, undefined, comments, \'single\'', size=27, color='black'),
     T(14, 'JSON.[h:stringify](obj) -> text      JSON.[h:parse](text) -> obj', size=28, color='blue'))

p = page('Callbacks, Promises & async/await', 20)
beat(p, '''JavaScript runs on one thread, so slow work, like a network request or a timer, must not block. It runs asynchronously: you start it, carry on, and get the result later. There are three styles, all doing the same job here. First, a callback: pass a function that's called when the work is done. Too many nested callbacks become callback hell. Second, a promise: an object for a future result, in one of three states: pending, fulfilled, or rejected. Then handles success, catch handles errors.''',
     CodeFile(L(0) - 4, 'js/node-demos/async.js', 2, 8, size=21, gap=28, label='async.js (lines 2-8)'),
     Flow(180, L(5) + 10, ['pending', 'fulfilled\n(resolve)', 'rejected\n(reject)'], w=300, h=80, gap=80, color='blue', size=26))
beat(p, '''Third, async and await: an async function can await a promise, and the code reads top to bottom like normal code. Errors are handled with try and catch. In the output, all three got marks eighty-six, and the await with a bad I D was caught: bad id. Async-await is built on promises, so it's the same machinery with nicer syntax.''',
     CodeFile(L(8), 'js/node-demos/async.js', 10, 18, size=21, gap=28, w=900, label='async.js (lines 10-18)'),
     OutF(L(8), 'js/node-demos/async.out.txt', 0, 4, size=22, gap=32, x=1140, w=580))

p = page('The Event Loop Numerical: Predict the Order', 20)
EL = out('js/node-demos/eventloop.out.txt')
beat(p, '''Here's a puzzle. Six log statements. Predict the order before I show it. To solve it, you need the event loop. JavaScript has a call stack that runs normal code. Timers like setTimeout put their callback in the macrotask queue. Promise callbacks, then and the code after await, go in the microtask queue. The rule: first finish the current script; then run all microtasks; only then take the next macrotask, even a zero-millisecond timer.''',
     CodeFile(L(0) - 4, 'js/node-demos/eventloop.js', 2, 14, size=22, gap=30, w=1000, label='eventloop.js (lines 2-14)'),
     Box(1250, 250, 470, 70, 'call stack: the script', 'black', size=24, fill='grey'), Box(1250, 350, 470, 70, 'microtasks: then, after await', 'green', size=24, fill='green'),
     Box(1250, 450, 470, 70, 'macrotasks: setTimeout', 'red', size=24, fill='pink'), Arr(1222, 285, 1222, 485, 'blue'))
beat(p, '''Solution. Running the script: one, script start. The timeout callback is queued as a macrotask. The promise's then is queued as a microtask. The async function's body runs immediately: four. At await, the rest is queued as a microtask. Then six, script end. The script is done, so microtasks run: three, then five. Finally, the macrotask: two. The order is one, four, six, three, five, two, and Node printed exactly that. Lesson: a zero-millisecond setTimeout doesn't mean now.''',
     OutF(672, 'js/node-demos/eventloop.out.txt', 0, 6, size=22, gap=30, x=180, w=900),
     T(0, 'order: [h:1, 4, 6] (script) ->', x=1150, y=L(9), size=30, color='black'), T(0, '[h:3, 5] (microtasks) ->', x=1150, y=L(10), size=30, color='green'),
     T(0, '[h:2] (macrotask)', x=1150, y=L(11), size=30, color='red'), T(0, 'setTimeout(fn, 0) ≠ "now"', x=1150, y=L(13), size=28, color='black'),
     Stamp(1600, 110, 'NUMERICAL', rot=-6))

# ===================================================================================== CH 21: AJAX, FETCH, JQUERY, FRAMEWORKS
p = chapter(21, 'Chapter twenty-one. AJAX, fetch, jQuery and frameworks.')

p = page('AJAX & XMLHttpRequest', 21)
beat(p, '''AJAX means Asynchronous JavaScript and X M L. It's a technique, not a language: JavaScript requests data from the server in the background and updates part of the page, with no full reload. Think of Google Maps loading new tiles as you drag, or a like button. The name was coined in 2005, and despite the X in its name, today the data is usually JSON. The classic tool is the XMLHttpRequest object.''',
     Box(180, 250, 340, 220, None, 'blue', fill='sky'), T(0, 'Classic', x=200, y=290, size=28, color='blue'), T(0, 'click -> whole page', x=200, y=340, size=26, color='black'),
     T(0, 'reloads -> wait', x=200, y=380, size=26, color='black'), Box(580, 250, 400, 220, None, 'green', fill='green'), T(0, 'AJAX', x=600, y=290, size=28, color='green'),
     T(0, 'click -> JS requests data', x=600, y=340, size=26, color='black'), T(0, '-> updates one part', x=600, y=380, size=26, color='black'), T(0, '(no reload)', x=600, y=420, size=26, color='black'),
     T(0, 'AJAX = [h:A]synchronous [h:J]avaScript [h:a]nd [h:X]ML', x=1040, y=L(1), size=28, color='black'), T(0, 'term coined in 2005', x=1040, y=L(2), size=26, color='grey'),
     T(0, 'today: data is usually [h:JSON]', x=1040, y=L(3), size=28, color='black'), T(0, 'tools: XMLHttpRequest -> fetch()', x=1040, y=L(4), size=28, color='black'))
beat(p, '''The steps: create the object, set onreadystatechange, open with the method and U R L, and send. ReadyState goes from zero to four: zero unsent, one opened, two headers received, three loading, four done. When it's four and the status is two hundred, parse the response. Our test in Chrome logged every state and loaded three students.''',
     CodeFile(512, 'js/ajax/ajax.js', 5, 18, size=20, gap=26, w=1040, label='ajax.js (lines 5-18)'),
     Tab(1260, 512, [90, 370], 40, [['State', 'Meaning']] + [[str(n), f'{nm}'] for n, nm, d in XHR_STATES], color='blue', size=22),
     OutF(L(10) + 26, 'js/ajax/test.out.txt', 0, 6, size=18, gap=22, x=1260, w=460, label='real output (Chrome)'))

p = page('fetch(), async/await & CORS', 21)
beat(p, '''The modern way is fetch. It returns a promise, so it works with await. Await the response; check res dot ok, which is true for status two hundred to two ninety-nine; then await res dot json to parse the body. Important: fetch does not throw on a four oh four. In our test, fetching a missing file gave status four oh four and ok false, with no error. So always check ok yourself. Fetch only throws on network failures.''',
     CodeFile(L(0) - 4, 'js/ajax/ajax.js', 21, 33, size=22, gap=30, label='ajax.js (lines 21-33)'),
     OutF(668, 'js/ajax/test.out.txt', 6, 8, size=24, gap=36, label='real output (Chrome)'))
beat(p, '''And CORS. For security, browsers follow the same-origin policy: a page can only read responses from its own origin: the same scheme, host and port. To allow another site to read its data, a server sends the header Access-Control-Allow-Origin. Without it, the browser blocks the response. This is enforced by the browser, not the server.''',
     T(11, '[h:same-origin policy]: a page reads responses only from its own origin = scheme + host + port', size=28, color='black'),
     M(180, L(12) + 6, 'Access-Control-Allow-Origin: https://riya.dev', size=28, color='blue'),
     T(14, 'CORS = the server allowing other origins · enforced by the [h:browser]', size=28, color='green'),
     Stamp(1550, L(12) + 10, 'MOST ASKED', rot=-6))

p = page('jQuery', 21)
beat(p, '''jQuery is a JavaScript library from 2006 that made DOM work, events, effects and AJAX much shorter, and smoothed out browser differences. The dollar function selects elements with C S S selectors. Dot on attaches events. Dot text and dot css change elements. Dollar dot getJSON loads JSON in one line. Our demo used jQuery 4.1.0, the current version, and it counted two C S E students and changed the button.''',
     CodeFile(L(0) - 4, 'js/ajax/ajax.js', 36, 41, size=22, gap=32, label='ajax.js (lines 36-41)'),
     OutF(470, 'js/ajax/test.out.txt', 8, 10, size=24, gap=36, w=900),
     ImgW(1290, 460, 430, 'ajax_demo.png'))
beat(p, '''A comparison: plain JavaScript uses document dot querySelector, addEventListener and fetch; jQuery uses dollar, on and getJSON. Modern browsers now have all of this built in, so new projects rarely need jQuery, but millions of existing websites still use it, so you'll meet it at work.''',
     Tab(180, L(9), [240, 470, 340], 46, [['Task', 'Plain JavaScript', 'jQuery'], ['select', 'document.querySelector("#jq")', '$("#jq")'], ['event', 'el.addEventListener("click", f)', '$("#jq").on("click", f)'],
                                        ['change text', 'el.textContent = "Hi"', '$("#jq").text("Hi")'], ['AJAX', 'await fetch(url)', '$.getJSON(url, f)']], color='blue', size=25),
     T(14, 'jQuery effects: .hide() .show() .fadeIn() .slideUp() · new projects: plain JS or a framework', size=27, color='black'))

p = page('Front-End Frameworks: React, Angular, Vue', 21)
beat(p, '''For big apps, developers use frameworks. Most build single-page applications: the page loads once, and JavaScript swaps views and fetches data, like Gmail. The three big names. React, from Meta, is a library for building UIs from components, written in J S X, and it updates the page efficiently with a virtual DOM. Angular, from Google, is a complete framework using TypeScript. Vue is a lighter, easy-to-learn framework. Note: AngularJS, version one, in some syllabi, reached end of life in 2021; modern Angular is a rewrite.''',
     Tab(180, 236, [240, 300, 500, 500], 48, [['', 'Made by', 'Type', 'Key ideas'], ['React', 'Meta (2013)', 'UI library', 'components, JSX, virtual DOM'],
                                             ['Angular', 'Google (2016)', 'full framework', 'TypeScript, components, services'], ['Vue', 'Evan You (2014)', 'progressive framework', 'easy to learn, components'],
                                             ['AngularJS (1.x)', 'Google (2010)', 'old framework', '[r:end of life Dec 2021]']], color='blue', size=25),
     T(7, '[h:SPA] (single-page app): load once, then JS swaps views + fetches JSON (Gmail, Google Maps)', size=28, color='black'))
beat(p, '''What they share: the page is built from reusable components; the U I is a function of the data, so when the data changes, the view updates; and they talk to back-end A P Is with JSON, exactly like the fetch code we wrote. Learn plain JavaScript and the DOM first. Then any framework becomes easy. Related tools: TypeScript adds types to JavaScript, and meta-frameworks like Next.js add server rendering.''',
     T(9, 'Shared ideas: [h:components] · UI = f(data) (state -> view) · [h:JSON APIs] (like our fetch code)', size=28, color='black'),
     T(10, 'Learn plain JavaScript + the DOM first; a framework is then easy', size=28, color='green'),
     T(11, 'Related: [h:TypeScript] (JS + types) · [h:Next.js] (React + server rendering)', size=28, color='black'),
     Stamp(1550, L(12), 'CAREER TIP', rot=-6))
