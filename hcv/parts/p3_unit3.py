# ===================================================================================== CH 9: MODEL-BASED DESIGN
p = chapter(9, 'Unit three. Chapter nine. Model-based design and evaluation.')

p = page('Model-Based Design: The Basic Idea', 9)
beat(p, '''Testing every design with real users is slow and costly. Model-based design offers a shortcut: use a mathematical or computational model of human behaviour to predict how users will perform, before building anything, and even before finding any users.
For example, a model can predict that a new screen layout will take two seconds longer per task. If that task is done millions of times, that's a huge cost, found on paper.''',
     T(0, '[h:Model-based design]: use a model of human behaviour to [h:predict] performance, before building', size=33, color='black'),
     T(1, 'e.g. predict "2 s slower per task" on paper; × millions of tasks = huge cost avoided', size=31))
beat(p, '''Models are cheap, fast and repeatable. They let us compare design A and design B objectively. But they have limits: most models assume skilled, error-free users, and they don't capture satisfaction, fatigue, or how easy something is to learn. So models complement user testing; they don't replace it.''',
     T(3, '[g:+] cheap, fast, repeatable, compare designs before building', size=32, color='black'),
     T(4, '[r:-] assume expert, error-free users; ignore satisfaction, learning, fatigue', size=32, color='black'),
     T(5, 'Models [h:complement] user testing, they do not replace it', size=33, color='green'))

p = page('Types of Models', 9)
beat(p, '''There are two broad types. Descriptive models describe or explain behaviour, to help designers think. For example, Norman's seven stages of action, or the key-action model. They don't give numbers.
Predictive models give numbers: they predict time, errors or effort. For example, KLM, GOMS, Fitts' law and Hick-Hyman's law.''',
     Tab(180, 236, [330, 620, 600], 62, [['Type', 'What it does', 'Examples'], ['Descriptive', 'describes / explains behaviour', "Norman's 7 stages, key-action model"],
                                         ['Predictive', 'predicts time, errors, effort', "KLM, GOMS, Fitts' law, Hick-Hyman law"]], color='blue', size=31,
         fills={(2, 0): 'yellow'}))
beat(p, '''Models can also be grouped by what they describe. Cognitive models describe thinking: GOMS and the Model Human Processor. Motor models describe physical movement: Fitts' law for pointing. Perceptual and decision models describe choosing: Hick-Hyman's law. And task models describe what users do: H T A and C T T, in unit six.''',
     Tab(180, L(5), [330, 600, 620], 60, [['Model of', 'Describes', 'Examples'], ['Cognition', 'thinking, memory, planning', 'GOMS, Model Human Processor'],
                                         ['Motor action', 'physical movement', "Fitts' law (pointing)"], ['Decision', 'choosing among options', "Hick-Hyman law"],
                                         ['Tasks', 'what users do, in what order', 'HTA, CTT (unit 6)']], color='blue', size=31),
     Stamp(1500, L(12), '5 MARKS', rot=-6))

# ===================================================================================== CH 10: GOMS
p = chapter(10)

p = page('GOMS: Goals, Operators, Methods, Selection', 10)
beat(p, '''GOMS was proposed by Card, Moran and Newell in 1983. It models how a skilled user does a task, with four parts. G is for goals: what the user wants to achieve, like delete a file. Goals can have subgoals.
O is for operators: the basic actions, perceptual, motor or mental, that the user performs, like press a key or move the mouse.''',
     T(0, 'GOMS (Card, Moran & Newell, 1983): models a [h:skilled] user doing a task', size=34, color='black'),
     *Bul(1, '[h:G]oals: what the user wants to achieve (with subgoals)   e.g. delete a file', size=31),
     *Bul(2, '[h:O]perators: basic actions: perceptual, motor, mental   e.g. press a key', size=31))
beat(p, '''M is for methods: a sequence of operators and subgoals that achieves a goal. One goal can have several methods. For example, to delete a file: drag it to the bin, or select it and press the delete key, or use the right-click menu.
S is for selection rules: when there are several methods, the rule that decides which one the user picks. For example: if the hand is on the mouse, drag; if it's on the keyboard, press delete.''',
     *Bul(3, '[h:M]ethods: sequences of operators + subgoals that reach a goal', size=31),
     T(4, 'delete a file: drag to bin  |  select + Delete key  |  right-click > Delete', x=254, size=29),
     *Bul(5, '[h:S]election rules: which method to use when there are several', size=31),
     T(6, 'IF hand on mouse THEN drag-to-bin;  IF hand on keyboard THEN press Delete', x=254, size=29, color='red'),
     Stamp(1500, L(8), 'MOST ASKED', rot=-6))
beat(p, '''GOMS gives predictions: how long a task takes, how long it takes to learn, which is related to the number of methods, and how consistent the interface is: similar tasks should use similar methods.''',
     T(10, 'GOMS predicts: [h:execution time], learning time (number of methods), consistency', size=32, color='black'))

p = page('The GOMS Family', 10)
beat(p, '''GOMS is a family of models, with different levels of detail. KLM, the keystroke-level model, is the simplest: just a list of operators and their times. CMN-GOMS, the original version by Card, Moran and Newell, adds a goal hierarchy and selection rules. NGOMSL, natural GOMS language, writes the methods like a program, and also predicts learning time. And CPM-GOMS, the critical path method version, allows perceptual, cognitive and motor operators to happen in parallel, for very skilled users.''',
     Tab(180, 236, [300, 600, 620], 64, [['Model', 'Level of detail', 'Special feature'], ['KLM', 'lowest: operators only', 'quick time estimate'],
                                         ['CMN-GOMS', 'goal hierarchy + methods + selection', 'original GOMS (1983)'], ['NGOMSL', 'methods written like a program', 'also predicts learning time'],
                                         ['CPM-GOMS', 'parallel operators (critical path)', 'very skilled users, overlap']], color='blue', size=30,
         fills={(1, 0): 'yellow', (2, 0): 'yellow'}))
beat(p, '''The syllabus asks for KLM and CMN-GOMS, so let's study both, with worked examples.''',
     T(8, 'Syllabus: [h:KLM] and [h:CMN-GOMS]', size=36, color='red'))

# ===================================================================================== CH 11: KLM
p = chapter(11, 'Chapter eleven. The keystroke-level model.')

p = page('KLM Operators', 11)
beat(p, '''The keystroke-level model, or KLM, predicts how long an expert takes to do a task without errors. Write the task as a list of operators, then add up their times. Here are the six operators, with their standard times from Card, Moran and Newell.''',
     T(0, 'KLM: list the operators of a task, [h:add their times] (expert, error-free)', size=34, color='black'))
beat(p, '''K: a keystroke or button press: about zero point two seconds for an average skilled typist, and it ranges from zero point zero eight for the best typist to one point two for the worst. P: pointing to a target with the mouse: one point one seconds. H: homing, moving the hand between keyboard and mouse: zero point four. M: mentally preparing for an action: one point three five. B: pressing or releasing a mouse button: zero point one, so a click, press plus release, is zero point two. And R: waiting for the system's response, which depends on the system.''',
     Tab(180, L(2) - 10, [120, 620, 360], 60, [['Op', 'Meaning', 'Time (s)'], ['K', 'keystroke (average skilled typist)', '0.20 (0.08 to 1.2)'],
                                             ['P', 'point with the mouse', '1.10'], ['H', 'home hand: keyboard <-> mouse', '0.40'],
                                             ['M', 'mental preparation', '1.35'], ['B', 'mouse button press or release', '0.10 (click BB = 0.2)'],
                                             ['R(t)', 'system response time', 't (measured)']], color='blue', size=31, fills={(4, 2): 'yellow'}),
     Stamp(1500, L(9), 'LEARN TABLE', rot=-6))

p = page('Where to Put M: The Rules', 11)
beat(p, '''The tricky part is placing the M operators, the thinking pauses. Card, Moran and Newell gave rules. Rule zero: first, place an M in front of every K, and in front of every P that selects a command. Then remove some.''',
     T(0, 'Rule 0: put [h:M before every K], and before every [h:P that selects a command]; then delete some:', size=31, color='black'))
beat(p, '''Rule one: if an operator after an M is fully expected from the previous operator, delete the M. For example, point and then click: P M K becomes P K. Rule two: if a string of M K's belongs to one cognitive unit, like typing a word or a number, delete all the M's except the first.
Rule three: if a K is a redundant terminator, like pressing Enter right after a command that ends itself, delete its M. Rule four: if a K ends a constant string, like a command name, delete its M; but if it ends a variable string, like a file name, keep it.''',
     *[T(2 + 2 * i, a, x=200, size=31, color='blue') for i, (a, b) in enumerate([
         ('Rule 1: [h:anticipated] operator: delete M   (P M K -> P K: point then click)', ''),
         ('Rule 2: one [h:cognitive unit] (a word, a number): keep only the first M', ''),
         ('Rule 3: redundant terminator (Enter after a self-ending command): delete M', ''),
         ('Rule 4: K ending a [h:constant] string: delete M;  ending a [h:variable] string: keep M', '')])])
beat(p, '''In practice: one M before each new decision, one M before typing each new word or name, and no M before an action you were already planning, like clicking after pointing.''',
     T(11, 'In practice: [h:one M per new decision] or per new word; no M before an expected action', size=32, color='green'))

p = page('KLM: Worked Example', 11)
rowsA, tA = klm(KLM_A); rowsB, tB = klm(KLM_B)
beat(p, '''Example: an average skilled typist wants to rename a file called report to final. Method A uses the mouse and the right-click menu. Method B uses the keyboard shortcut F2. Which is faster, and by how much?''',
     T(0, 'Rename a file to "final":  Method A = mouse + right-click menu,  Method B = keyboard F2', size=32, color='black'))
beat(p, f'''Method A. H: hand to the mouse, zero point four. M: find the file, one point three five. P: point at it, one point one. B B: right-click, zero point two. M: look for Rename, one point three five. P: point to Rename, one point one. B B: click, zero point two. H: hand back to the keyboard, zero point four. M: recall the new name, one point three five. Five K's to type final: one second. And K for Enter: zero point two. Total: eight point six five seconds.''',
     Tab(180, L(1) + 10, [110, 70, 420, 150], 44, [['Op', 'n', 'Method A', 'time']] + [[op, n, note, f'{tm:.2f}'] for op, n, note, tm in rowsA] + [['', '', 'TOTAL', f'{tA:.2f}']],
         color='blue', size=26, fills={(len(rowsA) + 1, 2): 'yellow', (len(rowsA) + 1, 3): 'yellow'}))
beat(p, f'''Method B, with the hand already on the keyboard and the file selected. M: recall the shortcut, one point three five. K: press F2, zero point two. M: recall the name, one point three five. Five K's: one second. K: Enter, zero point two. Total: four point one seconds.
So the keyboard method is about four point five five seconds faster, more than twice as fast. Notice where the time goes: the M operators and the pointing, not the typing.''',
     Tab(1000, L(1) + 10, [110, 70, 380, 150], 44, [['Op', 'n', 'Method B', 'time']] + [[op, n, note, f'{tm:.2f}'] for op, n, note, tm in rowsB] + [['', '', 'TOTAL', f'{tB:.2f}']],
         color='green', size=26, fills={(len(rowsB) + 1, 2): 'yellow', (len(rowsB) + 1, 3): 'yellow'}),
     T(0, f'B is {tA - tB:.2f} s faster', x=1000, y=L(10), size=34, font='bold', color='red'),
     T(0, '(more than 2× faster)', x=1000, y=L(11), size=30, color='red'))
beat(p, '''KLM's lesson for design: shortcuts help experts; fewer mode switches between mouse and keyboard save H operators; and fewer decisions save M operators, which are the biggest single cost.''',
     T(14, 'Design lessons: shortcuts for experts · fewer mouse/keyboard switches (H) · fewer decisions (M)', size=29, color='green'))

# ===================================================================================== CH 12: CMN-GOMS
p = chapter(12)

p = page('CMN-GOMS: Goal Hierarchy', 12)
beat(p, '''CMN-GOMS writes a task as a goal hierarchy. The top goal is broken into subgoals, again and again, down to operators. Methods say how to reach each goal, and selection rules choose between methods. It's written in an indented, program-like form.
Here's the example of editing a document: the top goal, edit the document, repeats a unit task until there are no more changes.''',
     Code(L(1), ['GOAL: EDIT-DOCUMENT', '  GOAL: EDIT-UNIT-TASK   ... repeat until no more unit tasks',
                 '    GOAL: ACQUIRE-UNIT-TASK      (read the next change on the paper)', '    GOAL: EXECUTE-UNIT-TASK',
                 '      GOAL: LOCATE-LINE', '        [select: USE-MOUSE-METHOD  |  USE-FIND-METHOD]', '      GOAL: MODIFY-TEXT',
                 '        [select: RETYPE-METHOD  |  DELETE-AND-INSERT-METHOD]', '      VERIFY-EDIT'], label='CMN-GOMS', w=1300, size=26))
beat(p, '''The selection rules for locating the line could be: if the line is visible on the screen, use the mouse method. If it's far away, use the find method. This captures how a skilled user thinks.''',
     T(12, 'Selection rule: IF line visible THEN USE-MOUSE-METHOD;  IF far away THEN USE-FIND-METHOD', size=31, color='red'))

p = page('CMN-GOMS: Worked Example', 12)
cg_mouse = [('M', 1, 'decide: line is visible'), ('H', 1, 'hand to mouse'), ('P', 1, 'point to the word'), ('BB', 2, 'double-click to select')]
cg_find = [('M', 1, 'decide: use Find'), ('K', 2, 'Ctrl + F'), ('M', 1, 'recall the word'), ('K', 6, 'type the word'), ('K', 1, 'Enter')]
rm1, tm1 = klm(cg_mouse); rm2, tm2 = klm(cg_find)
beat(p, '''Let's estimate times for the LOCATE-LINE goal, using KLM times for each operator. The mouse method: M to decide, H to reach the mouse, P to point to the word, and a double-click. That's one point three five plus zero point four plus one point one plus zero point four: three point two five seconds.''',
     T(0, 'GOAL: LOCATE-LINE — time each method with KLM operator times', size=33, color='black'),
     Tab(180, L(1) + 10, [100, 60, 440, 140], 48, [['Op', 'n', 'USE-MOUSE-METHOD', 'time']] + [[o, n, nt, f'{t:.2f}'] for o, n, nt, t in rm1] + [['', '', 'TOTAL', f'{tm1:.2f}']],
         color='blue', size=27, fills={(len(rm1) + 1, 3): 'yellow'}))
beat(p, f'''The find method: M to decide, two K's for control F, M to recall the word, six K's to type it, and K for Enter. That's one point three five plus zero point four plus one point three five plus one point two plus zero point two: four point five seconds.
So when the line is visible, the mouse method is faster by one point two five seconds. When the line is many pages away, the mouse method would need scrolling, so the find method wins. That's exactly what the selection rule says.''',
     Tab(1000, L(1) + 10, [100, 60, 420, 140], 48, [['Op', 'n', 'USE-FIND-METHOD', 'time']] + [[o, n, nt, f'{t:.2f}'] for o, n, nt, t in rm2] + [['', '', 'TOTAL', f'{tm2:.2f}']],
         color='green', size=27, fills={(len(rm2) + 1, 3): 'yellow'}),
     T(10, f'Visible line: mouse {tm1:.2f} s vs find {tm2:.2f} s  ->  mouse faster by {tm2 - tm1:.2f} s', size=32, color='black'),
     T(11, 'Far away: mouse needs scrolling  ->  find wins  (= the selection rule)', size=32, color='black'))
beat(p, '''CMN-GOMS versus KLM: KLM only times one fixed method. CMN-GOMS also shows the structure of goals, the alternative methods, and the selection rules. That makes it better for comparing designs and checking consistency.''',
     T(13, 'KLM: one fixed method, just time.  CMN-GOMS: [h:goal structure + methods + selection rules]', size=31, color='green'))

# ===================================================================================== CH 13: FITTS' LAW
p = chapter(13)

p = page("Fitts' Law", 13)
fF = mapper(300, 760, 1)
beat(p, '''Fitts' law, from Paul Fitts in 1954, predicts the time to move a pointer to a target. It depends on two things: the distance D to the target, and the width W of the target. Far and small targets take longer; near and big targets are quick.''',
     T(0, "Fitts' law (1954): pointing time depends on [h:distance D] and [h:target width W]", size=34, color='black'),
     Ell(290, 560, 24, 24, None, 'red', fill='pink'), Box(1050, 480, 120, 180, None, 'blue', fill='sky'),
     Arr(320, 572, 1104, 572, 'black', 'D', ly=-14), Arr(1200, 482, 1200, 658, 'green', 'W', lx=24, ly=0, both=True),
     T(0, 'start', x=250, y=630, size=28, color='red'), T(0, 'target', x=1250, y=610, size=28, color='blue'))
beat(p, '''The formula, in MacKenzie's Shannon form, which is used in the ISO standard: movement time M T equals a plus b times log base two of D over W plus one. The log part is called the index of difficulty, I D, measured in bits. a and b are constants found by experiment for a device; one over b is the throughput, in bits per second.''',
     Box(180, L(9) - 10, 1500, 90, None, 'red', fill='pink'),
     T(9, '[k:MT = a + b · log₂(D/W + 1)]      ID = log₂(D/W + 1) bits      throughput = 1/b', x=210, y=L(9) + 30, size=36, font='bold', color='black'),
     T(11, "Fitts' original: ID = log₂(2D/W).  The Shannon form (MacKenzie) is used in ISO 9241-9", size=30, color='blue'))

p = page("Fitts' Law: Worked Example", 13)
a, b = FITTS['a'], FITTS['b']
ex = [(256, 32), (256, 16), (512, 32), (128, 64)]
beat(p, f'''Example: for a mouse, a is fifty milliseconds and b is one fifty milliseconds per bit. A button thirty-two pixels wide is two fifty-six pixels away. D over W is eight. Plus one is nine. Log base two of nine is three point one seven bits. So M T is fifty plus one fifty times three point one seven: five twenty-five point five milliseconds.''',
     T(0, 'a = 50 ms, b = 150 ms/bit (mouse)', size=34, color='red'),
     T(1, 'D = 256 px, W = 32 px:  ID = log₂(256/32 + 1) = log₂ 9 = 3.17 bits', x=220, size=32, color='black'),
     T(2, f'MT = 50 + 150 × 3.17 = [h:{fitts_mt(a, b, 256, 32):.1f} ms]', x=220, size=34, color='black'))
beat(p, f'''What if we halve the button's width to sixteen pixels? I D becomes log two of seventeen, four point oh nine bits, and the time rises to six sixty-three milliseconds. Doubling the distance to five twelve gives the same I D and the same time: only the ratio D over W matters. And a big sixty-four pixel button, one twenty-eight pixels away, takes just two eighty-eight milliseconds.''',
     Tab(180, L(4), [220, 200, 200, 330, 300], 56, [['D (px)', 'W (px)', 'D/W', 'ID (bits)', 'MT (ms)']] +
         [[D, W, f'{D / W:g}', f'{fitts_id(D, W):.2f}', f'{fitts_mt(a, b, D, W):.1f}'] for D, W in ex], color='blue', size=31,
         fills={(1, 4): 'yellow'}))
beat(p, '''So the design lessons are: make important targets big, and put them close to where the pointer already is.''',
     T(11, 'Only the [h:ratio D/W] matters:  bigger + closer targets = faster', size=34, color='green'))

p = page("Fitts' Law: Design Lessons", 13)
beat(p, '''Fitts' law explains many familiar designs. Big buttons for important actions, like Pay or Send. Pop-up and right-click menus that appear right where the pointer is, so D is small. And pie menus, where every item is the same short distance from the centre.''',
     *Bul(0, 'Big buttons for important actions (Pay, Send)', size=32), *Bul(1, 'Pop-up / right-click menus open at the pointer: [h:D is small]', size=32),
     *Bul(2, '[h:Pie menus]: every item at the same short distance', size=32))
beat(p, '''Screen edges and corners are special: the pointer stops at the edge, so you can't overshoot. They behave like targets with infinite width. That's why the Mac menu bar at the top edge, and the Windows Start button in the corner, are so fast to hit. Corners are sometimes called magic pixels.''',
     *Bul(4, '[h:Screen edges and corners]: pointer cannot overshoot -> width is effectively [h:infinite]', size=32),
     T(5, 'e.g. Mac menu bar at the top edge, Windows Start button in the corner', x=254, size=30))
beat(p, '''And on touch screens, the finger is wide, so targets should be at least about nine millimetres, around forty-four to forty-eight pixels. Small links close together cause wrong taps.''',
     *Bul(7, 'Touch screens: fingers are wide -> targets about [h:9 mm (44-48 px)] or more', size=32),
     Stamp(1500, L(9), 'MOST ASKED', rot=-6))

# ===================================================================================== CH 14: HICK-HYMAN
p = chapter(14)

p = page('Hick-Hyman Law', 14)
beat(p, '''Fitts' law is about moving. Hick-Hyman's law is about choosing. It predicts the reaction time to choose one option from n options. The more choices, the longer it takes, but it grows slowly, as a logarithm, not in a straight line.''',
     T(0, 'Hick-Hyman law: time to [h:choose] one of n options grows as a [h:logarithm] of n', size=34, color='black'))
beat(p, '''For n equally likely choices, reaction time R T equals a plus b times log base two of n plus one. The plus one accounts for the uncertainty about whether to respond at all. a and b are found by experiment.
When the choices have different probabilities p i, Hyman's form uses the information content H: R T equals a plus b H, where H is the sum of p i times log two of one over p i, plus one.''',
     Box(180, L(2) - 10, 1500, 90, None, 'red', fill='pink'),
     T(2, '[k:RT = a + b · log₂(n + 1)]    (n equally likely choices)', x=210, y=L(2) + 30, size=36, font='bold', color='black'),
     T(4, "Unequal probabilities (Hyman):  [h:RT = a + b · H],   H = Σ pᵢ · log₂(1/pᵢ + 1)", size=33, color='black'),
     T(5, 'with equal pᵢ = 1/n this gives H = log₂(n + 1): the same formula', x=220, size=30, color='green'))

p = page('Hick-Hyman: Worked Examples', 14)
ha, hb = HICK['a'], HICK['b']; ps = [.5, .25, .125, .125]; H = hyman_H(ps)
beat(p, f'''Example: a menu where a is two hundred milliseconds and b is one fifty milliseconds per bit. With eight equally likely items: log two of nine is three point one seven. R T is two hundred plus one fifty times three point one seven: six seventy-five point five milliseconds.
Doubling to sixteen items adds only about one thirty-eight milliseconds, not double the time.''',
     T(0, 'a = 200 ms, b = 150 ms/bit', size=34, color='red'),
     Tab(180, L(1), [200, 330, 330], 54, [['n', 'log₂(n + 1)', 'RT (ms)']] + [[n, f'{math.log2(n + 1):.2f}', f'{hick_rt(ha, hb, n):.1f}'] for n in (2, 4, 8, 16, 64)],
         color='blue', size=31, fills={(3, 2): 'yellow'}))
beat(p, f'''Now unequal choices. Four items with probabilities half, a quarter, an eighth and an eighth. H is half times log two of three, plus a quarter times log two of five, plus two times an eighth times log two of nine: two point one seven bits. R T is two hundred plus one fifty times two point one seven: five twenty-five milliseconds.
With four equally likely items, it would be five forty-eight. So when some options are much more common, choosing is faster.''',
     T(0, 'p = ½, ¼, ⅛, ⅛:', x=1100, y=L(1), size=32, color='red'),
     T(0, 'H = ½log₂3 + ¼log₂5 + 2·⅛log₂9', x=1100, y=L(2), size=30),
     T(0, f'  = 0.79 + 0.58 + 0.79 = {H:.2f} bits', x=1100, y=L(3), size=30),
     T(0, f'RT = 200 + 150 × {H:.2f} = [h:{ha + hb * H:.0f} ms]', x=1100, y=L(4), size=32, color='black'),
     T(0, f'equal (4 items): {hick_rt(ha, hb, 4):.0f} ms', x=1100, y=L(5), size=30, color='green'))

p = page('Hick-Hyman Law: Menu Design', 14)
one = hick_rt(ha, hb, 64); two = 2 * hick_rt(ha, hb, 8)
beat(p, f'''Hick-Hyman's law gives a surprising lesson for menus. Suppose we have sixty-four commands. One big menu of sixty-four items: log two of sixty-five is six point oh two, so the choice takes about eleven hundred milliseconds. Two levels of eight items each: two choices of six seventy-five point five each, which is thirteen fifty-one milliseconds.
So a broad, shallow menu is faster to decide in than a narrow, deep one, as long as the items are well organised and easy to scan.''',
     T(0, '64 commands:', size=34, color='red'),
     T(1, f'one menu of 64:   200 + 150 × log₂ 65 = 200 + 150 × 6.02 = [h:{one:.0f} ms]', x=220, size=32, color='black'),
     T(2, f'two levels of 8:  2 × (200 + 150 × log₂ 9) = 2 × 675.5 = [h:{two:.0f} ms]', x=220, size=32, color='black'),
     T(3, '-> [h:broad, shallow] menus are faster than narrow, deep ones (if well organised)', size=32, color='green'))
beat(p, '''Important limits: the law applies when users must search and choose among unfamiliar options. Experts who know exactly where an item is don't pay this cost. And if the list isn't sorted, users must scan it item by item, which grows linearly, not logarithmically.''',
     T(5, 'Limits: experts who know the position skip it; an [r:unsorted] list needs linear scanning', size=31, color='black'),
     T(7, "Fitts = [h:moving] to a target.   Hick-Hyman = [h:choosing] the target.   Total ≈ choose + move", size=32, color='black'),
     Stamp(1500, L(9), 'COMPARE THEM', rot=-6))

# ===================================================================================== CH 15: CASE STUDIES
p = chapter(15, 'Chapter fifteen. Model-based design case studies.')

p = page('Case Study 1: Designing a Keyboard Layout', 15)
lays = {lay: keyboard_mt(lay, x=KB['x'], W=KB['W'], P=DIG, a=KB['a'], b=KB['b']) for lay in ('the', 'hte')}
beat(p, '''Case study one: designing an on-screen keyboard, like those used for touch typing or for people who type with a single pointer. Every key press is a pointing movement, so we can predict typing speed with Fitts' law, and choose the best layout before building it.
The method: for every pair of letters, the digraph, get its probability from a text corpus. Compute the Fitts time from the first key to the second. The average time per character is the sum of probability times time.''',
     T(0, 'Average time per character:  [h:MT_avg = Σ Pᵢⱼ · MTᵢⱼ]   (Pᵢⱼ = digraph probability)', size=33, color='black'),
     T(1, 'MTᵢⱼ by Fitts\' law from key i to key j;   speed (wpm) = 60 / MT_avg / 5', size=31))
beat(p, f'''A tiny example with three keys, t, h and e, in one row, twenty pixels wide and twenty pixels apart. a is fifty milliseconds, b is one fifty. The common digraphs t h and h e each have probability zero point three.
Layout t, h, e puts t next to h, and h next to e. Its average time is two hundred and two point five milliseconds per character. Layout h, t, e puts h and e far apart, and gives two fifteen point seven.''',
     Tab(180, L(3), [130, 110, 130, 160, 160], 46, [['pair', 'P', 'D (px)', 'MT (ms)', 'P × MT']] + [[r[0], r[1], r[2], r[3], r[4]] for r in lays['the'][0]] + [['', '', '', 'avg', lays['the'][1]]],
         color='blue', size=26, fills={(10, 4): 'yellow'}),
     T(0, 'layout  t h e', x=180, y=L(3) - 20, size=28, color='blue'),
     Tab(1000, L(3), [130, 110, 130, 160, 160], 46, [['pair', 'P', 'D (px)', 'MT (ms)', 'P × MT']] + [[r[0], r[1], r[2], r[3], r[4]] for r in lays['hte'][0]] + [['', '', '', 'avg', lays['hte'][1]]],
         color='green', size=26, fills={(10, 4): 'yellow'}),
     T(0, 'layout  h t e', x=1000, y=L(3) - 20, size=28, color='green'))
beat(p, f'''In words per minute, assuming five characters per word: sixty thousand over two oh two point five four over five is fifty-nine point two, versus fifty-five point six. Putting frequent letter pairs close together wins. Real keyboard designs use exactly this method, with all twenty-six letters and a real corpus, often in many Indian languages too.''',
     T(14, f'speed: t h e = 60000 / {lays["the"][1]} / 5 = [h:{60000 / lays["the"][1] / 5:.1f} wpm]   vs   h t e = {60000 / lays["hte"][1] / 5:.1f} wpm', size=31, color='black'))

p = page('Case Study 2: Project Ernestine', 15)
beat(p, '''Case study two is the most famous: Project Ernestine, by Gray, John and Atwood. The telephone company NYNEX planned to buy new workstations for its toll and assistance operators, the people who help callers. The new workstation was expected to be faster.''',
     T(0, '[h:Project Ernestine] (Gray, John & Atwood): NYNEX telephone operators\' new workstation', size=33, color='black'))
beat(p, '''The team built CPM-GOMS models of the operators' tasks on both workstations. Contrary to expectations, GOMS predicted that the new workstation would be slower. A field trial with real operators, covering over seventy-two thousand calls, confirmed it: the new workstation was slower.
The extra time per call translated into a cost of almost two million dollars a year for NYNEX. The GOMS models predicted performance with exceptional accuracy, and also explained why: the new design added steps on the critical path of the task.''',
     *Bul(2, 'CPM-GOMS models of both workstations predicted: new one is [r:slower]', size=32),
     *Bul(3, 'Field trial (72,450 calls) [h:confirmed] it', size=32),
     *Bul(4, 'cost of the extra time: almost [h:$2 million a year]', size=32),
     *Bul(5, 'models also explained [h:why]: extra steps on the critical path', size=32),
     Stamp(1500, L(6), 'FAMOUS CASE', rot=-6))
beat(p, '''The lessons: a small time difference per task becomes a huge cost when the task is repeated millions of times. And a model can find this on paper, before money is spent. That's the power of model-based design.''',
     T(8, 'Lessons: small time × millions of repetitions = big cost;  models find it [h:before] buying', size=32, color='green'))
