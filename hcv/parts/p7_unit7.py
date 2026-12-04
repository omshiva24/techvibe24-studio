# ===================================================================================== CH 33: COGNITIVE ARCHITECTURES
p = chapter(33, 'Unit seven. Chapter thirty-three. Cognitive architectures.')

p = page('What Is a Cognitive Architecture?', 33)
beat(p, '''A cognitive architecture, or C A, is a theory of the fixed structures of the human mind, like its memories and processors, and how they work together to produce behaviour. It's usually built as a computer program, so it can simulate a person doing a task, and predict their time, errors and learning.
Allen Newell called this a unified theory of cognition: one model that explains many kinds of human behaviour, not separate theories for each.''',
     T(0, '[h:Cognitive architecture]: theory of the [h:fixed structures] of the mind (memories, processors)', size=32, color='black'),
     T(1, 'and how they work together; built as a program that [h:simulates] people doing tasks', x=220, size=31),
     T(2, 'Allen Newell: a [h:unified theory of cognition]', size=32, color='blue'))
beat(p, '''Most cognitive architectures have the same parts: perception modules, like vision and hearing; memories, both working memory and long-term memory, which is split into declarative memory, facts, and procedural memory, skills; a central decision cycle that picks the next action; motor modules for hands, eyes and speech; and learning mechanisms.''',
     *Flow(220, 480, ['Perception', 'Working memory', 'Decision cycle', 'Motor actions'], w=330, h=80, gap=60, size=28, fill='sky'),
     Box(600, 640, 700, 80, 'Long-term memory: declarative (facts) + procedural (skills)', 'green', size=26, fill='green'),
     Arr(780, 560, 780, 636, 'black', both=True), T(14, '+ learning mechanisms (e.g. chunking, strengthening)', size=30, color='blue'))

p = page('Types of Cognitive Architectures', 33)
beat(p, '''There are three types. Symbolic, or cognitivist, architectures represent knowledge as symbols and rules, like if-then production rules. Soar and EPIC are examples. Emergent, or connectionist, architectures use networks of simple units, like neural networks, where knowledge emerges from learning. And hybrid architectures combine both: symbolic rules, plus numeric, sub-symbolic values like memory activation. ACT-R and CLARION are hybrid.''',
     Tab(180, 236, [400, 640, 480], 62, [['Type', 'How knowledge is represented', 'Examples'], ['Symbolic (cognitivist)', 'symbols + if-then production rules', 'Soar, EPIC'],
                                         ['Emergent (connectionist)', 'networks of simple units, learned', 'neural-network models'], ['Hybrid', 'symbolic rules + numeric activations', 'ACT-R, CLARION']],
         color='blue', size=30, fills={(3, 0): 'yellow'}))
beat(p, '''Three famous architectures. Soar, by Newell, Laird and Rosenbloom, solves problems by searching problem spaces, and learns by chunking. ACT-R, by John Anderson, has declarative chunks, production rules, and perceptual and motor modules that give precise timing predictions. EPIC, by Kieras and Meyer, has parallel perceptual and motor processors, so it's good at modelling multitasking.''',
     Tab(180, L(6), [220, 620, 680], 62, [['Architecture', 'Key idea', 'Good for'], ['Soar', 'problem spaces, subgoals, chunking', 'problem solving, learning'],
                                         ['ACT-R', 'chunks + production rules + modules', 'precise timing, memory, learning'],
                                         ['EPIC', 'parallel perceptual + motor processors', 'multitasking']], color='blue', size=30),
     Stamp(1500, L(12), '5 MARKS', rot=-6))

p = page('Relevance of CA in Interactive System Design', 33)
beat(p, '''Why do cognitive architectures matter for designing interactive systems? First, they predict performance, time and errors, before anything is built, like GOMS but deeper. Second, they let us compare designs objectively. Third, they model learning: how performance improves with practice. Fourth, they model multitasking: for example, ACT-R models of drivers have been used to study how using a phone while driving disturbs steering.''',
     *Bul(0, 'predict [h:time and errors] before building', size=32), *Bul(1, 'compare designs objectively', size=32),
     *Bul(2, 'model [h:learning] with practice', size=32), *Bul(3, 'model [h:multitasking]: e.g. phone use while driving (ACT-R driver models)', size=32))
beat(p, '''Fifth, they can act as simulated users, testing interfaces automatically. And sixth, they explain why a design works or fails, by linking it to limits of human memory and attention. The limits: they're complex to build and need expertise, so in practice designers often use simpler models like KLM and the Model Human Processor, our next chapter.''',
     *Bul(5, 'simulated users for automatic testing', size=32), *Bul(6, 'explain [h:why] a design works (memory, attention limits)', size=32),
     T(8, '[r:Limits]: complex, need experts  ->  in practice: simpler models (KLM, [h:MHP])', size=32, color='black'),
     Stamp(1500, L(10), 'MOST ASKED', rot=-6))

# ===================================================================================== CH 34: MHP
p = chapter(34, 'Chapter thirty-four. The Model Human Processor.')

p = page('MHP: The Architecture', 34)
beat(p, '''The Model Human Processor, or M H P, by Card, Moran and Newell, in 1983, describes the human as an information processor, like a computer. It has three processors, perceptual, cognitive and motor, each with a cycle time, and several memories, each with a capacity and a decay time.''',
     T(0, 'MHP (Card, Moran & Newell, 1983): human = information processor, like a computer', size=33, color='black'),
     Box(200, 340, 360, 110, 'Perceptual processor', 'blue', size=28, fill='sky'), Box(760, 340, 360, 110, 'Cognitive processor', 'blue', size=28, fill='sky'),
     Box(1320, 340, 360, 110, 'Motor processor', 'blue', size=28, fill='sky'),
     Arr(560, 395, 756, 395, 'black'), Arr(1120, 395, 1316, 395, 'black'),
     T(0, 'eyes, ears', x=290, y=320, size=26, color='grey'), T(0, 'hands, eyes, voice', x=1400, y=320, size=26, color='grey'))
beat(p, '''Sensations from the eyes and ears first go into sensory buffers: the visual image store and the auditory image store. The perceptual processor recognises what's there. The cognitive processor uses working memory and long-term memory to decide what to do. And the motor processor carries out the action.''',
     Box(200, 500, 360, 70, 'Visual image store', 'green', size=24, fill='green'), Box(200, 590, 360, 70, 'Auditory image store', 'green', size=24, fill='green'),
     Box(760, 500, 360, 70, 'Working memory', 'green', size=24, fill='green'), Box(760, 590, 360, 70, 'Long-term memory', 'green', size=24, fill='green'),
     Arr(380, 498, 380, 454, 'black'), Arr(940, 498, 940, 454, 'black'), Arr(1120, 535, 1120, 625, 'black', both=True))
beat(p, '''The processors can work in parallel, but the cognitive processor is basically serial: it does one thing per cycle. That's why we can walk and talk, but we can't easily solve two hard problems at once.''',
     T(13, 'Processors run in parallel, but the [h:cognitive processor is serial]: one decision per cycle', size=31, color='black'))

p = page('MHP Parameters', 34)
beat(p, '''Here are the MHP numbers. Each has a typical value, and a range in square brackets from different experiments. Processor cycle times: perceptual, one hundred milliseconds, range fifty to two hundred. Cognitive, seventy milliseconds, range twenty-five to one seventy. Motor, seventy milliseconds, range thirty to one hundred.''',
     Tab(180, 236, [560, 340, 380], 56, [['Processor', 'Cycle time', 'Range'], ['Perceptual  τP', '100 ms', '[50 - 200] ms'],
                                         ['Cognitive  τC', '70 ms', '[25 - 170] ms'], ['Motor  τM', '70 ms', '[30 - 100] ms']], color='blue', size=31))
beat(p, '''The memories. The visual image store holds about seventeen letters, with a decay half-life of two hundred milliseconds. The auditory store holds about five letters, but lasts much longer, about one and a half seconds. Working memory holds about three chunks on its own, or seven plus or minus two, five to nine, with help from long-term memory, and fades in about seven seconds without rehearsal. Long-term memory has practically unlimited capacity, and it doesn't decay.''',
     Tab(180, L(6), [470, 460, 520], 54, [['Memory', 'Capacity', 'Decay'], ['Visual image store', '17 [7 - 17] letters', '200 [90 - 1000] ms'],
                                         ['Auditory image store', '5 [4.4 - 6.2] letters', '1500 [900 - 3500] ms'],
                                         ['Working memory', '3 chunks; 7 ± 2 with LTM', '7 [5 - 226] s'], ['Long-term memory', 'unlimited', 'none']], color='blue', size=29),
     Stamp(1550, L(4), 'LEARN NUMBERS', rot=-6))

p = page('MHP: Principles of Operation', 34)
PR = [('Recognise-act cycle', 'each cognitive cycle: WM contents trigger actions from LTM'), ('Variable perceptual rate', 'stronger stimuli are perceived faster'),
      ('Encoding specificity', 'recall works best with the same cues as when learned'), ('Discrimination', 'similar items are confused in memory'),
      ('Variable cognitive rate', 'faster with effort and practice'), ("Fitts' law", 'pointing time = a + b log₂(D/W + 1)'),
      ('Power law of practice', 'Tₙ = T₁ · n^(-α),  α ≈ 0.4'), ('Uncertainty (Hick)', 'more choices -> longer decisions'),
      ('Rationality', 'people act to reach goals, within their limits'), ('Problem space', 'problems are solved by searching states with operators')]
beat(p, '''Card, Moran and Newell also gave principles of operation. The recognise-act cycle: in each cognitive cycle, the contents of working memory trigger actions linked to them in long-term memory. Variable perceptual rate: stronger stimuli are perceived faster. Encoding specificity: we recall best with the same cues we had when learning. Discrimination: similar items get confused.''',
     *[T(i, f'{i + 1}. [h:{a}]: {b}', size=29, color='blue') for i, (a, b) in enumerate(PR[:4])])
beat(p, '''Variable cognitive rate: we think faster with effort and practice. Fitts' law and the power law of practice, which says the time for the n-th trial is the first time, times n to the power minus alpha, with alpha about zero point four. The uncertainty principle: more choices mean longer decisions, which is Hick's law. Rationality: people act to reach their goals. And the problem space principle: problems are solved by searching through states.''',
     *[T(4 + i, f'{i + 5}. [h:{a}]: {b}', size=29, color='blue') for i, (a, b) in enumerate(PR[4:])],
     Stamp(1500, L(11), '10 MARKS', rot=-6))

p = page('MHP: Worked Numericals', 34)
SIM = [('Simple reaction (press a key when a light appears)', (1, 1, 1)), ('Physical match ("A" vs "A": same shape?)', (1, 2, 1)),
       ('Name match ("A" vs "a": same letter?)', (1, 3, 1)), ('Class match ("A" vs "E": both vowels?)', (1, 4, 1))]
beat(p, '''Now numericals. Simple reaction time: press a key as soon as a light appears. The light is perceived in one perceptual cycle, one cognitive cycle decides, and one motor cycle presses. Time: tau P plus tau C plus tau M: one hundred plus seventy plus seventy, two hundred and forty milliseconds. The range: fifty plus twenty-five plus thirty, one oh five, up to two hundred plus one seventy plus one hundred, four seventy.''',
     T(0, 'Simple reaction:  τP + τC + τM = 100 + 70 + 70 = [h:240 ms]   range [50+25+30, 200+170+100] = [105, 470] ms', size=29, color='black'))
beat(p, '''Harder decisions add cognitive cycles. Physical match: are two letters the same shape? One extra cycle: three hundred and ten milliseconds. Name match: is capital A the same letter as small a? Two extra cycles: three hundred and eighty. Class match: are both letters vowels? Three extra cycles: four hundred and fifty.''',
     Tab(180, L(1) + 10, [820, 300, 240, 260], 54, [['Task', 'Formula', 'Typical', 'Range']] +
         [[s, f'τP + {c[1] if c[1] > 1 else ""}τC + τM'.replace(' 1τC', ' τC'), f'{mhp(*c)[0]} ms', f'[{mhp(*c)[1]}, {mhp(*c)[2]}]'] for s, c in SIM], color='blue', size=28,
         fills={(1, 2): 'yellow'}))
beat(p, '''Perceptual fusion: two events within one perceptual cycle, a hundred milliseconds, are seen as one. So to look like smooth motion, an animation needs at least one over tau P: ten frames per second, and the range gives five to twenty. And the power law of practice: if a task takes ten seconds the first time, then after ten trials it takes ten times ten to the minus zero point four, three point nine eight seconds; after a hundred trials, one point five eight; after a thousand, zero point six three.''',
     T(8, 'Smooth animation: ≥ 1 / τP = 1 / 100 ms = [h:10 frames/s]  (range 5 to 20)', size=30, color='black'),
     T(9, f'Practice: Tₙ = 10 · n^(-0.4):  n = 10 -> {practice(10, 10):.2f} s,  n = 100 -> {practice(10, 100):.2f} s,  n = 1000 -> {practice(10, 1000):.2f} s', size=30, color='black'))
beat(p, '''And chunking in working memory: a ten-digit phone number, nine eight seven six five four three two one zero, is ten items, more than seven. Grouped as nine eight seven six five, four three two one zero, it's just two chunks, easy to hold. That's why phone numbers, card numbers and O T Ps are shown in groups.''',
     T(11, 'Chunking: 9876543210 (10 items) -> 98765 43210 ([h:2 chunks]); so card numbers are shown in groups', size=30, color='black'),
     Stamp(1500, L(13), 'NUMERICAL', rot=-6))

# ===================================================================================== CH 35: OOP
p = chapter(35, 'Chapter thirty-five. Introduction to object-oriented programming.')

p = page('OOP: Classes and Objects', 35)
beat(p, '''Before object-oriented modelling of user interfaces, a quick introduction to object-oriented programming, O O P. In O O P, a program is built from objects. A class is a blueprint: it defines the attributes, the data, and the methods, the actions, that its objects have. An object is one instance made from a class.
For example, a class Button has attributes label, x, y, width and height, and methods draw and on click. The O K button and the cancel button are two objects of that class.''',
     T(0, '[h:Class]: blueprint (attributes = data, methods = actions).   [h:Object]: one instance of a class', size=31, color='black'),
     Code(L(2), ['class Button {', '    label, x, y, width, height      // attributes', '    draw()                          // methods', '    onClick()', '}',
                 'okButton     = new Button("OK", 600, 400, 120, 50)', 'cancelButton = new Button("Cancel", 740, 400, 120, 50)'], label='CLASS AND OBJECTS', w=1200, size=27))

p = page('OOP: The Four Pillars', 35)
beat(p, '''O O P has four main ideas. Encapsulation: an object keeps its data private, and others use it only through its methods. Abstraction: show only what's needed and hide the details; you call draw without knowing how it draws. Inheritance: a new class reuses and extends an existing one: an icon button is a button with an icon. Polymorphism: the same method name works differently for different classes: draw draws a plain button or an icon button.''',
     Tab(180, 236, [300, 640, 600], 62, [['Idea', 'Meaning', 'UI example'], ['Encapsulation', 'data hidden, used through methods', 'button state changed only by its methods'],
                                         ['Abstraction', 'show what is needed, hide details', 'call draw() without knowing how'],
                                         ['Inheritance', 'new class reuses + extends an old one', 'IconButton extends Button'],
                                         ['Polymorphism', 'same method, different behaviour', 'draw() differs for each widget']], color='blue', size=30))
beat(p, '''User interface toolkits are built exactly this way. A base class Component has a position and a size. Container, Window and Panel inherit from it, and so do Button, Text field and Check box. Each widget overrides draw, so the toolkit can draw a whole window by calling draw on every component.''',
     Box(820, 640, 280, 64, 'Component', 'red', size=28, fill='pink'),
     *[Box(260 + 300 * k, 800, 250, 60, s, 'blue', size=24, fill='sky') for k, s in enumerate(['Window', 'Panel', 'Button', 'TextField', 'CheckBox'])],
     *[Arr(385 + 300 * k, 796, 960, 708, 'black') for k in range(5)], T(0, 'inherits from', x=1180, y=690, size=26, color='grey'))

# ===================================================================================== CH 36: OOM OF UI DESIGN
p = chapter(36, 'Chapter thirty-six. Object-oriented modelling of user interface design.')

p = page('Object-Oriented UI Design', 36)
beat(p, '''Object-oriented modelling, O O M, of user interface design means building the interface around the objects that users work with in their tasks, not around the program's functions. Users see objects, like files, messages and contacts, and act on them.
This leads to the object-action style: first select an object, then choose the action, like right-click a file, then delete. The older action-object style, common in command lines, chooses the action first: type delete, then the file name.''',
     T(0, '[h:OOM of UI]: design around the [h:objects users work with] (files, messages, contacts)', size=32, color='black'),
     Tab(180, L(2), [360, 560, 640], 60, [['Style', 'Order', 'Example'], ['Object-action', 'select object, then action', 'right-click a file > Delete'],
                                         ['Action-object', 'choose action, then object', 'type "del report.txt"']], color='blue', size=30, fills={(1, 0): 'yellow'}))
beat(p, '''Why is object-action better for G U Is? The user sees what they can act on, so it's recognition, not recall. The menu shows only the actions that make sense for the selected object, which prevents errors. And the same actions, like open, copy and delete, work the same way on every kind of object, which gives consistency.''',
     *Bul(7, 'objects visible: [h:recognition], not recall', size=32), *Bul(8, 'menu shows only valid actions: [h:prevents errors]', size=32),
     *Bul(9, 'same actions on all objects: [h:consistency] (polymorphism!)', size=32),
     Stamp(1500, L(11), 'MOST ASKED', rot=-6))

p = page('OOM Steps', 36)
OS = [('Identify the task objects', 'nouns from task analysis: Message, Folder, Contact'), ('Define attributes', 'Message: from, to, subject, date, read?'),
      ('Define actions (methods)', 'verbs: open, reply, forward, move, delete'), ('Define relationships', 'containment (Folder has Messages), inheritance (Draft is a Message)'),
      ('Design views', 'how each object is shown: list row, full view, icon'), ('Map to UI elements', 'containers -> windows, objects -> icons/rows, actions -> menus, buttons')]
beat(p, '''The modelling steps. One: identify the task objects, usually the nouns from the task analysis. Two: define their attributes. Three: define the actions on each object, usually the verbs. Four: define relationships: containment, like a folder contains messages, and inheritance, like a draft is a kind of message.''',
     *[x for i, (a, b) in enumerate(OS[:4]) for x in (T(2 * i, f'{i + 1}. {a}', size=34, font='bold', color='black'), T(2 * i + 1, b, x=240, size=30, color='blue'))])
beat(p, '''Five: design the views, how each object is shown, as a row in a list, a full view, or an icon. Six: map the model to user interface elements: containers become windows or panels, objects become icons or list rows, and actions become menu items and buttons.''',
     *[x for i, (a, b) in enumerate(OS[4:]) for x in (T(8 + 2 * i, f'{i + 5}. {a}', size=34, font='bold', color='black'), T(9 + 2 * i, b, x=240, size=30, color='blue'))],
     Stamp(1500, L(12), '6 STEPS', rot=-6))

p = page('OOM Example: Email Client', 36)
def cls(x, y, w, name, attrs, ops, col='blue'):
    h = 54 + 38 * (len(attrs) + len(ops)) + 20
    out = [Box(x, y, w, h, None, col), Box(x, y, w, 54, name, col, size=28, fill='sky'), Ln([(x, y + 54 + 38 * len(attrs) + 10), (x + w, y + 54 + 38 * len(attrs) + 10)], col, 2)]
    out += [T(0, a, x=x + 16, y=y + 54 + 38 * (k + 1) - 6, size=24, color='black') for k, a in enumerate(attrs)]
    out += [T(0, o, x=x + 16, y=y + 54 + 38 * len(attrs) + 10 + 38 * (k + 1) - 8, size=24, color='green') for k, o in enumerate(ops)]
    return out
beat(p, '''Here's an object model for an email client. Class Folder has a name and an unread count, with actions open, rename and delete. A folder contains many messages. Class Message has from, to, subject, date and a read flag, with actions open, reply, forward, move and delete.''',
     *cls(200, 250, 360, 'Folder', ['name', 'unreadCount'], ['open()', 'rename()', 'delete()']),
     *cls(760, 250, 400, 'Message', ['from, to', 'subject, date', 'isRead'], ['open()', 'reply()', 'forward()', 'move(folder)', 'delete()']),
     Ln([(560, 330), (760, 330)], 'black', 3), T(0, '1', x=570, y=320, size=26, color='red'), T(0, 'contains  *', x=630, y=320, size=24, color='red'),
     *cls(1340, 250, 360, 'Contact', ['name', 'email'], ['email()', 'edit()', 'delete()']))
beat(p, '''A Draft inherits from Message: it has everything a message has, plus send and edit. And a Contact has a name and email, with actions email, edit and delete. Notice that delete appears in Folder, Message and Contact. That's polymorphism: one consistent action across objects, so users learn it once.''',
     *cls(800, 720, 320, 'Draft', [], ['send()', 'edit()'], 'green'),
     Arr(960, 716, 960, 654, 'green', 'inherits', lx=60, ly=0),
     T(14, 'delete() on Folder, Message, Contact = [h:polymorphism] -> consistent UI, learned once', size=31, color='black'))
beat(p, '''Mapped to the screen: the folder list is a panel on the left, messages are rows in the middle, the open message is a full view on the right, and actions appear as buttons and right-click menus. Every part of the screen comes straight from the object model.''',
     T(0, 'UI mapping:', x=1340, y=L(9), size=28, color='red'), T(0, 'folders -> left panel', x=1340, y=L(10), size=26), T(0, 'messages -> list rows', x=1340, y=L(11), size=26),
     T(0, 'open message -> full view', x=1340, y=L(12), size=26), T(0, 'actions -> buttons, menus', x=1340, y=L(13), size=26))

# ===================================================================================== CH 37: REVISION
p = chapter(37, 'Chapter thirty-seven. Revision, and the most asked exam questions.')

p = page('All Formulas and Numbers', 37)
beat(p, '''Here's every formula and number in one place. Pause and take a photo, or use the notes P D F.''',
     Tab(180, 236, [420, 1140], 52, [['Topic', 'Formula / values'], ['Usability (ISO 9241-11)', 'effectiveness, efficiency, satisfaction, for specified users, goals, context'],
         ['SUS', 'odd: answer - 1;  even: 5 - answer;  sum × 2.5  (average ≈ 68)'], ['Contrast (WCAG)', '(L₁ + 0.05) / (L₂ + 0.05);  AA ≥ 4.5 : 1 (large text 3 : 1)'],
         ['KLM', 'K 0.2,  P 1.1,  H 0.4,  M 1.35,  B 0.1 (click 0.2),  R(t)  seconds'], ["Fitts' law", 'MT = a + b log₂(D/W + 1);  ID in bits;  throughput = 1/b'],
         ['Hick-Hyman', 'RT = a + b log₂(n + 1);  RT = a + b·H,  H = Σ p log₂(1/p + 1)'], ['Keyboard design', 'MT_avg = Σ Pᵢⱼ · MTᵢⱼ;  wpm = 60 / MT_avg / 5'],
         ['Problems found', '1 - (1 - λ)ⁿ,  λ ≈ 0.31;  5 users -> 84%'], ['One-way ANOVA', 'F = MSB / MSW;  df = k - 1, N - k;  reject H₀ if F > F crit'],
         ['MHP', 'τP 100, τC 70, τM 70 ms;  reaction = τP + τC + τM = 240 ms'], ['Practice', 'Tₙ = T₁ · n^(-0.4)'], ['FSM vs state chart', 'n toggles: 2ⁿ vs 2n states']],
         color='blue', size=26))

p = page('All Lists to Remember', 37)
beat(p, '''And every list you must remember. Gould and Lewis: three principles. Nielsen's five usability components. Shneiderman's eight rules. Norman's seven principles and seven stages. Nielsen's ten heuristics. The four principles of contextual inquiry, and the four questions of the cognitive walkthrough.''',
     Tab(180, 236, [420, 1140], 56, [['List', 'Items'], ['Gould & Lewis (3)', 'early focus on users + tasks, empirical measurement, iterative design'],
         ['Nielsen components (5)', 'learnability, efficiency, memorability, errors, satisfaction'],
         ['Shneiderman (8)', 'consistency, universal usability, feedback, closure, prevent errors, reversal, control, memory load'],
         ['Norman principles (7)', 'world + head knowledge, simplify, visible, mappings, constraints, design for error, standardise'],
         ['Norman stages (7)', 'goal, plan, specify, perform, perceive, interpret, compare'],
         ['Nielsen heuristics (10)', 'status, real world, control, consistency, prevention, recognition, flexibility, minimalist, errors, help'],
         ['Contextual inquiry (4)', 'context, partnership, interpretation, focus'], ['Cognitive walkthrough (4)', 'right effect? notice? associate? see progress?'],
         ['CTT task types (4)', 'user, application, interaction, abstract']], color='blue', size=24))

p = page('Most Asked Exam Questions', 37)
QS = [('Unit 1', 'Define HCI · objective, scope, outcome · why HCI matters'),
      ('Unit 2', 'History timeline · UCD · usability definition + 5 components · SUS · HCI & SE · prototyping types'),
      ('Unit 3', 'GOMS · KLM numerical · CMN-GOMS · Fitts\' and Hick-Hyman numericals · Project Ernestine'),
      ('Unit 4', 'Shneiderman 8 · Norman 7 + 7 stages + gulfs · Nielsen 10 with examples · HE, CI, CW'),
      ('Unit 5', 'Research question, H₀ / H₁, variables · within vs between · Latin square · one-way ANOVA numerical'),
      ('Unit 6', 'HTA with plans · CTT operators · FSM vs state chart vs Petri net with an example'),
      ('Unit 7', 'CA types + relevance · MHP parameters + reaction-time numericals · OOM of an interface')]
beat(p, '''Now the most asked questions. Unit one: define H C I, and its objective, scope and outcome. Unit two: the history timeline, user-centred design, the definition and components of usability, S U S, and prototyping. Unit three: GOMS, the KLM numerical, CMN-GOMS, and Fitts' and Hick-Hyman numericals. Unit four: Shneiderman, Norman and Nielsen, and the three evaluation methods.''',
     *[x for i, (u, q) in enumerate(QS[:4]) for x in (T(2 * i, u, size=32, font='bold', color='red'), T(2 * i + 1, q, x=220, size=27, color='blue'))])
beat(p, '''Unit five: research questions, hypotheses and variables, experiment designs, Latin squares, and the one-way ANOVA numerical. Unit six: H T A with plans, C T T operators, and comparing F S Ms, state charts and Petri nets with examples. Unit seven: types and relevance of cognitive architectures, the MHP parameters and reaction-time numericals, and object-oriented modelling of an interface.''',
     *[x for i, (u, q) in enumerate(QS[4:]) for x in (T(8 + 2 * i, u, size=32, font='bold', color='red'), T(9 + 2 * i, q, x=220, size=27, color='blue'))],
     Stamp(1550, L(14) - 10, 'REVISE THESE', rot=-6))

p = page('How to Write Answers for Full Marks', 37)
beat(p, '''How to write answers for full marks. One: start with a clear definition, and name who proposed it, like Shneiderman or Nielsen. Two: list the points with a one-line example for each. Three: for numericals, write the formula, the values, and every step in a table, exactly like in this video.''',
     *[T(i, s, x=200, size=34, color='blue') for i, s in enumerate([
         '1. Start with a [h:definition] + who proposed it', '2. List points, each with a [h:one-line example]', '3. Numericals: [h:formula, values, steps] in a table'])])
beat(p, '''Four: draw a diagram: the seven stages cycle, an H T A tree, a state chart, or a Petri net. Five: box the final answer. Six: end with advantages and limits, or a comparison table.
Practise each numerical from this video once on paper, and you'll be ready.''',
     *[T(3 + i, s, x=200, size=34, color='blue') for i, s in enumerate([
         '4. Draw a [h:diagram] (7 stages, HTA tree, state chart)', '5. [h:Box] the final answer', '6. End with pros / limits or a comparison table'])],
     T(8, 'Practise every numerical from this video once on paper!', size=36, color='green'),
     Stamp(1500, L(10), 'ALL THE BEST', color='green', rot=-6, size=40))

# ===================================================================================== OUTRO
p = page('All the Best!', 0, kind='outro')
beat(p, '''That's the complete Human Computer Interaction syllabus, all seven units: the basics and usability, models like GOMS, KLM, Fitts and Hick, the guidelines of Shneiderman, Norman and Nielsen,
experiments and ANOVA, task models and dialog design, and cognitive architectures with the Model Human Processor.''')
beat(p, '''The handwritten notes from this video are in a free P D F; the link is in the description. If this helped you, share it with friends who have the exam, and subscribe to TechVibe24.
Comment below which subject you want next. All the best for your exams!''')
