# ===================================================================================== CH 1: WHAT IS HCI
p = chapter(1, 'Unit one. Chapter one. What is H C I?')

p = page('What Is HCI?', 1)
beat(p, '''Human Computer Interaction, or H C I, is the study of how people use computers, and how to design computers that people can use easily. It looks at three things together: the human, the computer, and the interaction between them.''',
     T(0, 'HCI = study of how [h:people] use [h:computers], and how to design systems that are easy to use', size=33, color='black'),
     Box(260, 380, 320, 140, 'Human', 'blue', size=40, fill='sky'), Box(1180, 380, 320, 140, 'Computer', 'blue', size=40, fill='sky'),
     Arr(600, 420, 1160, 420, 'red', 'input: keys, touch, voice', ly=-18), Arr(1160, 490, 600, 490, 'green', 'output: screen, sound', ly=34),
     T(0, 'the interaction', x=780, y=600, size=32, color='black'))
beat(p, '''The standard definition comes from the A C M SIGCHI curriculum of 1992: H C I is a discipline concerned with the design, evaluation and implementation of interactive computing systems for human use, and with the study of major phenomena surrounding them.
Remember the three key words: design, evaluation and implementation.''',
     Box(180, L(9) - 10, 1500, 140, None, 'red', fill='pink'),
     T(9, '"HCI is a discipline concerned with the [k:design, evaluation and implementation] of interactive', x=210, y=L(9) + 30, size=31, color='black'),
     T(10, 'computing systems for human use and with the study of major phenomena surrounding them."  (ACM SIGCHI, 1992)', x=210, y=L(10) + 30, size=29, color='black'),
     Stamp(1500, L(12), 'DEFINITION', rot=-6))

p = page('Why HCI Matters', 1)
beat(p, '''Why does H C I matter? Because a system that is hard to use wastes time, causes errors, and sometimes causes real harm. Think of a door with a handle that you pull, but it has to be pushed. That's bad design, not a careless user. Such doors are even called Norman doors.''',
     T(0, 'A hard-to-use system wastes time, causes errors, and can cause real harm', size=34, color='black'),
     T(1, 'e.g. a door you try to pull when it must be pushed: a [h:"Norman door"] (bad design, not a bad user)', size=31))
beat(p, '''A serious example: in January 2018, people in Hawaii received a false missile alert on their phones. Part of the cause was a confusing menu, where the option for a test alert and the option for a real alert looked very similar. One wrong click caused panic for thirty-eight minutes.''',
     T(3, 'Hawaii, January 2018: a [r:false missile alert]; test and real options looked alike in a menu', size=31, color='black'),
     T(4, '-> one wrong click, 38 minutes of panic.  Good HCI prevents such errors.', size=31))
beat(p, '''Good H C I gives real benefits: users learn faster, work faster, make fewer errors, and feel more satisfied. Companies spend less on training and support, and sell more. That's why every software company now hires user experience, or U X, designers.''',
     Tab(180, L(6), [520, 1000], 58, [['Good HCI gives', 'Example'], ['faster learning', 'a new user books a ticket without help'], ['faster work', 'fewer clicks, shortcuts for experts'],
                                     ['fewer errors', 'confirmation before deleting'], ['more satisfaction', 'users come back'], ['lower cost', 'less training and support']], color='blue', size=30))

p = page('HCI Is Multidisciplinary', 1)
DISC = [('Computer science', 'build the system'), ('Psychology', 'how people perceive, think, remember'), ('Cognitive science', 'models of the mind'),
        ('Ergonomics', 'body, posture, physical comfort'), ('Design', 'visual layout, colour, aesthetics'), ('Sociology / anthropology', 'people in groups and cultures'),
        ('Linguistics', 'language, voice interfaces')]
beat(p, '''H C I is multidisciplinary: it borrows from many subjects. Computer science builds the system. Psychology and cognitive science explain how people perceive, think and remember. Ergonomics studies the body and physical comfort. Design brings layout and colour. Sociology looks at people in groups, and linguistics helps with language and voice interfaces.''',
     Ell(720, 430, 380, 160, 'HCI', 'red', size=60),
     *[x for k, (d, w) in enumerate(DISC) for x in (
         Box(910 + 560 * math.cos(math.radians(90 + k * 360 / 7)) - 170, 510 - 270 * math.sin(math.radians(90 + k * 360 / 7)) - 34, 340, 68, d, 'blue', size=24, fill='sky'),)])
beat(p, '''So an H C I team often has programmers, designers, psychologists and domain experts working together.''',
     T(14, 'An HCI team: programmers + designers + psychologists + domain experts', size=32, color='green'))

# ===================================================================================== CH 2: OBJECTIVE, SCOPE, OUTCOME
p = chapter(2, 'Chapter two. Objective, scope, and outcome of the course.')

p = page('Objective of the Course', 2)
beat(p, '''Unit one of the syllabus asks for the objective, scope and outcome of the course. Exams ask this as a short question, so let's write a clear answer.
The objective: to understand how people interact with computers, and to learn the principles, models and methods to design, build and evaluate interactive systems that are usable.''',
     T(0, '[h:Objective]: understand how people interact with computers, and learn the principles,', size=33, color='black'),
     T(1, 'models and methods to [h:design, build and evaluate usable interactive systems]', x=220, size=33, color='black'))
beat(p, '''In smaller parts: one, learn the abilities and limits of human users. Two, learn design principles and guidelines. Three, learn models that predict user performance before building anything. Four, learn how to evaluate designs with experts and with real users. And five, learn formal methods to model tasks and dialogs.''',
     *[T(3 + i, s, x=200, size=32, color='blue') for i, s in enumerate([
         '1. Know the [h:abilities and limits] of human users', '2. Learn design [h:principles and guidelines]',
         '3. Learn [h:models] that predict performance before building', '4. Learn to [h:evaluate] with experts and with real users',
         '5. Learn [h:formal methods] to model tasks and dialogs'])])

p = page('Scope of HCI', 2)
beat(p, '''The scope of H C I is very wide, because every system with a user needs it. Desktop and web applications. Mobile apps with touch. Games. Voice assistants. Cars and aircraft cockpits. Medical devices. Smart TVs and A T Ms. Virtual and augmented reality. Wearables like smart watches.
It also includes accessibility: designing for people with disabilities, and for elderly and first-time users.''',
     *[Box(220 + 290 * (k % 5), 260 + 120 * (k // 5), 260, 90, s, 'blue', size=26, fill='sky') for k, s in enumerate(
         ['Desktop + web', 'Mobile, touch', 'Games', 'Voice assistants', 'Cars, cockpits', 'Medical devices', 'ATMs, kiosks', 'VR / AR', 'Wearables', 'Accessibility'])],
     T(6, 'Scope: [h:every system that has a human user]', size=34, color='black'))
beat(p, '''It covers the whole life of a product: understanding users, designing, prototyping, building, and evaluating, again and again.''',
     *Flow(220, 620, ['Understand users', 'Design', 'Prototype', 'Build', 'Evaluate'], w=260, h=80, gap=50, size=26, fill='green'),
     Arr(1560, 720, 300, 720, 'black', 'repeat (iterate)', curve=.12, ly=40))

p = page('Outcome of the Course', 2)
beat(p, '''And the outcome: after this course, you should be able to do these things. Explain usability and why it matters. Apply guidelines like Shneiderman's golden rules and Nielsen's heuristics to judge an interface. Predict task times with KLM, Fitts' law and Hick's law. Design an experiment and analyse it with ANOVA. Model tasks with H T A and C T T, and dialogs with state machines and Petri nets. And explain the Model Human Processor.''',
     *[T(i, s, x=200, size=31, color='blue') for i, s in enumerate([
         '1. Explain usability and its measures', '2. Apply guidelines and heuristics to judge an interface',
         '3. Predict task times with KLM, Fitts\' law, Hick-Hyman law', '4. Design an experiment and analyse it with one-way ANOVA',
         '5. Model tasks (HTA, CTT) and dialogs (FSM, state charts, Petri nets)', '6. Explain cognitive architectures and the Model Human Processor',
         '7. Model a user interface with objects'])],
     Stamp(1500, L(9), '5 MARKS', rot=-6))
beat(p, '''In one line: you will be able to design user interfaces that people find easy, fast and pleasant to use, and prove it with evidence.''',
     T(10, 'In one line: design interfaces that are [h:easy, fast and pleasant], and [h:prove it with evidence]', size=33, color='black'))
