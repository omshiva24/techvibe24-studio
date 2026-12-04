# ===================================================================================== CH 3: HISTORY
p = chapter(3, 'Unit two. Chapter three. The historical evolution of H C I.')

p = page('History of HCI: The Early Years', 3)
HIST1 = [('1945', 'Vannevar Bush: "As We May Think", the Memex idea (linked documents)'), ('1950s', 'batch processing with punched cards: no real interaction'),
         ('1960', 'J. C. R. Licklider: "Man-Computer Symbiosis"'), ('1963', 'Ivan Sutherland: Sketchpad, draw with a light pen (first GUI ideas)'),
         ('1960s', 'time-sharing + command-line terminals'), ('1968', 'Douglas Engelbart: "Mother of All Demos": mouse, windows, hypertext')]
beat(p, '''H C I grew along with computers. In 1945, Vannevar Bush wrote As We May Think, describing the Memex, a desk that stored and linked documents: the idea behind hypertext. In the 1950s, computers used batch processing with punched cards: you handed in your program and came back hours later. There was no real interaction.''',
     Tab(180, 236, [190, 1350], 58, [['Year', 'Event']] + [list(h) for h in HIST1[:2]], color='blue', size=29))
beat(p, '''In 1960, Licklider wrote Man-Computer Symbiosis, imagining people and computers working closely together. In 1963, Ivan Sutherland built Sketchpad, where you drew directly on the screen with a light pen: the start of graphical interfaces.
Time-sharing in the 1960s let many users type commands on terminals. And in 1968, Douglas Engelbart gave the famous Mother of All Demos, showing the mouse, windows, hypertext links and video conferencing.''',
     Tab(180, 236 + 58 * 3, [190, 1350], 58, [list(h) for h in HIST1[2:]], color='blue', size=29, hdr=False, fills={(3, 0): 'yellow', (3, 1): 'yellow'}))

p = page('History of HCI: GUI to Today', 3)
HIST2 = [('1973', 'Xerox PARC Alto: first computer with a mouse-driven GUI'), ('1981', 'Xerox Star: desktop metaphor, icons, WYSIWYG'),
         ('1982-83', 'ACM SIGCHI formed; first CHI conference; book by Card, Moran, Newell'), ('1984', 'Apple Macintosh brings the GUI to the public'),
         ('1985', 'Microsoft Windows 1.0'), ('1991', 'World Wide Web goes public (Tim Berners-Lee)'), ('2007', 'iPhone: multi-touch smartphones'),
         ('2010s', 'voice assistants, wearables, VR / AR'), ('2020s', 'conversational AI: talking to computers in plain language')]
beat(p, '''In 1973, Xerox PARC built the Alto, the first computer with a mouse-driven graphical user interface. The Xerox Star, in 1981, introduced the desktop metaphor, with icons, folders and what you see is what you get editing.
In 1982 and 83, H C I became a field: A C M SIGCHI was formed, the first CHI conference was held, and Card, Moran and Newell published The Psychology of Human-Computer Interaction.''',
     Tab(180, 236, [190, 1350], 54, [['Year', 'Event']] + [list(h) for h in HIST2[:3]], color='blue', size=28, fills={(3, 0): 'yellow', (3, 1): 'yellow'}))
beat(p, '''In 1984, the Apple Macintosh brought the G U I to ordinary people, and Windows followed in 1985. The World Wide Web went public in 1991. The iPhone in 2007 made multi-touch normal. Then came voice assistants, wearables, and virtual reality, and today, conversational A I.''',
     Tab(180, 236 + 54 * 4, [190, 1350], 54, [list(h) for h in HIST2[3:]], color='blue', size=28, hdr=False))
beat(p, '''Notice the trend: from machine-centred, where people adapted to computers, to human-centred, where computers adapt to people. In exams, write this as: batch, command line, G U I, web, touch, voice and A I.''',
     T(14, 'Trend: [h:batch -> command line -> GUI -> web -> touch -> voice -> AI]  (machine-centred to human-centred)', size=29, color='black'),
     Stamp(1550, L(12), 'EXAM: TIMELINE', rot=-6))

# ===================================================================================== CH 4: INTERACTIVE SYSTEM DESIGN
p = chapter(4)

p = page('Interactive System Design', 4)
beat(p, '''An interactive system is one where the user and the computer have a two-way conversation: the user acts, the system responds, and the user acts again. Designing it means deciding what the system does, and how the user will do it.
The key idea is user-centred design, or U C D: put the users and their tasks at the centre of every design decision, from the very start.''',
     T(0, 'Interactive system: two-way conversation (user acts -> system responds -> user acts ...)', size=32, color='black'),
     T(1, '[h:User-centred design (UCD)]: users and their tasks at the centre of every decision, from the start', size=32, color='black'))
beat(p, '''Gould and Lewis, in 1985, gave three principles of user-centred design. One: early focus on users and tasks. Know who the users are and what they do. Two: empirical measurement. Watch real users try prototypes, and measure their performance. Three: iterative design. When you find problems, fix them, and test again.''',
     T(3, 'Gould and Lewis (1985), 3 principles:', size=34, color='red'),
     *Bul(4, '1. [h:Early focus on users and tasks]', size=33), *Bul(5, '2. [h:Empirical measurement] (watch and measure real users)', size=33),
     *Bul(6, '3. [h:Iterative design] (fix, then test again)', size=33),
     Stamp(1500, L(6), 'REMEMBER 3', rot=-6))

p = page('The User-Centred Design Lifecycle', 4)
CY = [('Understand the\ncontext of use', 950, 300), ('Specify user\nrequirements', 1350, 520), ('Produce design\nsolutions', 950, 740), ('Evaluate against\nrequirements', 550, 520)]
beat(p, '''The standard ISO 9241-210 describes four U C D activities that repeat in a cycle. One: understand the context of use: who are the users, what are their tasks, and where do they work? Two: specify the user requirements. Three: produce design solutions, usually as prototypes. Four: evaluate the designs against the requirements.
If the design doesn't meet them, go round the cycle again.''',
     *[Box(x - 170, y - 60, 340, 120, None, 'blue', fill='sky') for _, x, y in CY],
     *[T(0, ln, x=x - 150, y=y - 12 + 40 * j, size=28, color='black') for s, x, y in CY for j, ln in enumerate(s.split('\n'))],
     Arr(1120, 330, 1330, 455, 'black'), Arr(1330, 585, 1120, 710, 'black'), Arr(780, 710, 570, 585, 'black'), Arr(570, 455, 780, 330, 'black'),
     T(0, 'ISO 9241-210', x=860, y=530, size=30, color='red'))
beat(p, '''Hartson and Hix's star lifecycle puts evaluation at the centre: you can start at any activity, like task analysis, requirements, design or prototyping, but you must evaluate after each one.''',
     T(14, '[h:Star lifecycle] (Hartson & Hix): evaluation at the centre, done after every activity', size=32, color='black'))

p = page('Know Your User', 4)
beat(p, '''User-centred design starts by knowing the users. We describe them by their characteristics: age, skills, computer experience, domain knowledge, and physical abilities. We classify them as novice, intermediate, or expert users, because each needs different support.''',
     Tab(180, 236, [330, 560, 640], 58, [['User type', 'Needs', 'Design support'], ['Novice', 'learn quickly, avoid errors', 'menus, wizards, clear labels, help'],
                                         ['Intermediate', 'remember how to do things', 'consistent layout, tooltips'], ['Expert', 'work fast', 'shortcuts, macros, command line']],
         color='blue', size=30))
beat(p, '''Designers often create personas: realistic made-up characters that represent a user group. For example, Ravi, a 45-year-old shopkeeper who uses a phone but has never used a laptop, and wants to send invoices quickly. Personas keep the whole team thinking about real users.''',
     Box(180, L(6), 1500, 170, None, 'green', fill='green'),
     T(6, 'Persona: [k:"Ravi, 45, shopkeeper"]', x=210, y=L(6) + 40, size=32, color='black'),
     T(7, 'uses a phone daily, never used a laptop; wants to send invoices fast; dislikes long forms', x=210, y=L(7) + 40, size=29, color='black'))
beat(p, '''Along with users, we study their tasks, and the environment: is it noisy, dark, outdoors, or are the users wearing gloves? All of this is the context of use.''',
     T(11, 'Context of use = [h:users + tasks + environment] (noise, light, gloves, hurry...)', size=33, color='black'))

# ===================================================================================== CH 5: USABILITY
p = chapter(5)

p = page('Usability: The Definition', 5)
beat(p, '''Usability is the central concept of H C I. The ISO 9241-11 standard defines it as: the extent to which a product can be used by specified users to achieve specified goals with effectiveness, efficiency and satisfaction in a specified context of use.''',
     Box(180, L(0) - 10, 1500, 150, None, 'red', fill='pink'),
     T(0, '"The extent to which a product can be used by [k:specified users] to achieve [k:specified goals]', x=210, y=L(0) + 30, size=31, color='black'),
     T(1, 'with [k:effectiveness, efficiency and satisfaction] in a [k:specified context of use]."  (ISO 9241-11)', x=210, y=L(1) + 30, size=31, color='black'),
     Stamp(1550, L(3), 'LEARN BY HEART', rot=-6))
beat(p, '''Let's elaborate the three measures. Effectiveness: can users complete the task correctly? We measure the completion rate and errors. Efficiency: how much effort or time does it take? We measure task time or number of clicks. Satisfaction: do users like it? We measure with questionnaires like S U S.''',
     Tab(180, L(5), [300, 560, 680], 60, [['Measure', 'Question', 'Measured by'], ['Effectiveness', 'can users complete the task?', 'completion rate, number of errors'],
                                         ['Efficiency', 'how much time / effort?', 'task time, clicks, keystrokes'], ['Satisfaction', 'do users like it?', 'questionnaires, e.g. SUS']], color='blue', size=30))
beat(p, '''Notice the words specified users and specified context. A product can be very usable for experts in an office, but not usable for first-time users in a crowded railway station. Usability always depends on who, what and where.''',
     T(11, 'Usability depends on [h:who] uses it, [h:for what], and [h:where]', size=34, color='black'))

p = page("Nielsen's Five Usability Components", 5)
NC = [('Learnability', 'how easy is it for first-time users to do basic tasks?'), ('Efficiency', 'once learned, how quickly can users work?'),
      ('Memorability', 'after a break, can users use it again easily?'), ('Errors', 'how many errors, how serious, how easy to recover?'),
      ('Satisfaction', 'how pleasant is it to use?')]
beat(p, '''Jakob Nielsen elaborates usability into five components. Learnability: how easy is it for first-time users to do basic tasks? Efficiency: once they've learned it, how quickly can they work? Memorability: after a break of some weeks, can users use it again without relearning?''',
     *[x for i, (a, b) in enumerate(NC[:3]) for x in (T(2 * i, f'{i + 1}. {a}', size=36, font='bold', color='black'), T(2 * i + 1, b, x=240, size=31, color='blue'))])
beat(p, '''Errors: how many errors do users make, how serious are they, and how easily can they recover? And satisfaction: how pleasant is it to use? An easy way to remember all five is the phrase: Learn, Efficient, Memory, Errors, Satisfy.''',
     *[x for i, (a, b) in enumerate(NC[3:]) for x in (T(6 + 2 * i, f'{i + 4}. {a}', size=36, font='bold', color='black'), T(7 + 2 * i, b, x=240, size=31, color='blue'))],
     T(11, 'Remember: [h:L E M E S]  (Learnability, Efficiency, Memorability, Errors, Satisfaction)', size=32, color='green'),
     Stamp(1500, L(9), 'MOST ASKED', rot=-6))
beat(p, '''Usability is also different from usefulness, or utility. Utility asks: does it do what users need? Usability asks: how easy and pleasant are those features to use? A product needs both. Together they make it useful.''',
     T(13, '[h:Utility]: does it do what users need?   [h:Usability]: how easy to use?   Useful = utility + usability', size=31, color='black'))

p = page('Measuring Satisfaction: SUS Numerical', 5)
odd, even, sus_score = sus(SUS_R)
beat(p, '''The System Usability Scale, or S U S, is a ten-question survey. Users answer each statement from one, strongly disagree, to five, strongly agree. Odd-numbered statements are positive, like I thought the system was easy to use. Even ones are negative, like I found the system unnecessarily complex.''',
     T(0, 'SUS: 10 statements, answers 1 (strongly disagree) to 5 (strongly agree)', size=33, color='black'),
     T(1, 'odd items are [g:positive] ("easy to use");  even items are [r:negative] ("unnecessarily complex")', size=31))
beat(p, '''The scoring rule. For odd items, the score is the answer minus one. For even items, it's five minus the answer. Add all ten scores, and multiply by two point five. This gives a score from zero to a hundred.''',
     Box(180, L(3) - 10, 1500, 90, None, 'red', fill='pink'),
     T(3, 'odd: (answer - 1)    even: (5 - answer)    [k:SUS = (sum of all 10) × 2.5]   (0 to 100)', x=210, y=L(3) + 30, size=32, font='bold', color='black'))
beat(p, f'''Example: one user's answers are four, two, four, one, five, two, four, two, four, three. The odd items give three, three, four, three, three: sixteen. The even items give three, four, three, three, two: fifteen. The total is thirty-one. Times two point five: seventy-seven point five.
An average S U S score is about sixty-eight, so seventy-seven point five is above average: good usability.''',
     Tab(180, L(5), [200] + [110] * 10, 54, [['item'] + [str(i) for i in range(1, 11)], ['answer'] + [str(v) for v in SUS_R],
                                           ['score'] + [str(odd[i // 2]) if i % 2 == 0 else str(even[i // 2]) for i in range(10)]], color='blue', size=30,
         fills={(2, c): ('green' if c % 2 else 'pink') for c in range(1, 11)}),
     T(10, f'odd: {" + ".join(map(str, odd))} = {sum(odd)}     even: {" + ".join(map(str, even))} = {sum(even)}', size=32, color='black'),
     T(11, f'SUS = ({sum(odd)} + {sum(even)}) × 2.5 = [h:{sus_score}]    (average ≈ 68, so above average)', size=34, color='black'))

# ===================================================================================== CH 6: HCI AND SOFTWARE ENGINEERING
p = chapter(6, 'Chapter six. H C I and software engineering.')

p = page('HCI and Software Engineering', 6)
beat(p, '''Traditional software engineering often uses the waterfall model: requirements, design, coding, testing, and maintenance, one after another. The problem for usability: real users see the system only at the end. By then, usability problems are very costly to fix, because the design is already built.''',
     *Flow(200, 280, ['Requirements', 'Design', 'Coding', 'Testing', 'Maintenance'], w=270, h=80, gap=45, size=27, fill='sky'),
     T(4, 'Waterfall problem: users see the system only [r:at the end] -> late usability fixes are costly', size=32, color='black'))
beat(p, '''Software engineering focuses on functional requirements: what the system does. H C I adds usability requirements: how well people can use it. They must be integrated. We add user studies to requirements, prototyping to design, and usability testing at every stage, and we iterate.''',
     Tab(180, L(6), [440, 540, 580], 58, [['', 'Software engineering', 'HCI adds'], ['Focus', 'functional correctness', 'usability, user experience'],
                                         ['Requirements', 'what the system does', 'who uses it, tasks, context'], ['Design', 'architecture, modules', 'interface design, prototypes'],
                                         ['Testing', 'does the code work?', 'can users use it? (usability testing)'], ['Process', 'often linear (waterfall)', 'iterative, user-centred']], color='blue', size=29))

p = page('Usability Engineering', 6)
beat(p, '''Usability engineering means treating usability like an engineering goal: set measurable targets early, then test against them. A usability specification lists each attribute, how it's measured, the current level, the worst acceptable level, the planned target, and the best possible level.''',
     T(0, '[h:Usability engineering]: set [h:measurable] usability targets early, then test against them', size=33, color='black'))
beat(p, '''Example, for a railway ticket booking app. Attribute: time to book a ticket for a first-time user. Measured with a timed task. Today's system takes four minutes. The worst acceptable is three minutes, the planned target is two minutes, and the best possible is one minute. A second attribute: the error rate, with a planned target of less than five percent.''',
     Tab(180, L(2), [300, 260, 200, 230, 210, 230], 58, [['Attribute', 'Measured by', 'Now', 'Worst OK', 'Target', 'Best'],
                                                        ['Booking time', 'timed task', '4 min', '3 min', '2 min', '1 min'],
                                                        ['Error rate', 'errors / tasks', '15%', '10%', '< 5%', '0%'],
                                                        ['Satisfaction', 'SUS score', '55', '68', '80', '90']], color='blue', size=29,
         fills={(1, 4): 'green', (2, 4): 'green', (3, 4): 'green'}))
beat(p, '''Such targets are like non-functional requirements. They tell the team when the design is good enough, and they make usability something you can test, not just an opinion.''',
     T(9, 'Usability targets = testable [h:non-functional requirements]: "good enough" becomes measurable', size=32, color='black'),
     Stamp(1500, L(11), '10 MARKS', rot=-6))

# ===================================================================================== CH 7: GUI DESIGN & AESTHETICS
p = chapter(7, 'Chapter seven. G U I design and aesthetics.')

p = page('GUI Elements', 7)
beat(p, '''A graphical user interface, or G U I, uses pictures instead of typed commands. Its basic elements are called WIMP: windows, icons, menus and pointer. Plus widgets: buttons, text fields, check boxes, radio buttons, sliders, tabs and dialog boxes.''',
     T(0, '[h:WIMP]: Windows, Icons, Menus, Pointer  + widgets: buttons, text fields, check boxes, sliders, tabs', size=32, color='black'),
     Box(300, 330, 760, 420, None, 'black'), Box(300, 330, 760, 50, None, 'black', fill='sky'), T(0, 'Window title', x=320, y=365, size=26, color='black'),
     T(0, 'File   Edit   View   Help', x=320, y=420, size=26, color='blue'), Ln([(300, 435), (1060, 435)], 'grey', 2),
     Box(340, 480, 280, 54, None, 'black'), T(0, 'Name', x=350, y=470, size=22, color='grey'),
     Box(340, 570, 26, 26, None, 'black'), T(0, 'Remember me', x=380, y=592, size=26),
     Box(820, 660, 180, 60, 'OK', 'blue', size=28, fill='sky'),
     T(0, 'menu bar', x=1100, y=420, size=26, color='red'), T(0, 'text field', x=1100, y=515, size=26, color='red'),
     T(0, 'check box', x=1100, y=590, size=26, color='red'), T(0, 'button', x=1100, y=700, size=26, color='red'))
beat(p, '''The big advantage of a G U I is direct manipulation, a term by Shneiderman: objects are visible, actions are physical, like dragging, and the result is shown immediately and can be undone. Users recognise options instead of remembering commands.''',
     T(14, '[h:Direct manipulation] (Shneiderman): visible objects, physical actions, immediate + reversible results', size=30, color='black'))

p = page('Gestalt Principles of Layout', 7)
def dots(x0, y0, pts, col='blue', r=14):
    return [Ell(x0 + a - r, y0 + b - r, 2 * r, 2 * r, None, col, fill=('sky' if col == 'blue' else 'pink')) for a, b in pts]
beat(p, '''How do people see a screen? The Gestalt principles describe how our eyes group things. Proximity: items close together are seen as a group. Similarity: items that look alike, in colour or shape, seem to belong together. Closure: we see complete shapes even when parts are missing.''',
     *dots(220, 300, [(0, 0), (40, 0), (0, 40), (40, 40), (160, 0), (200, 0), (160, 40), (200, 40)]), T(0, 'proximity', x=230, y=400, size=28, color='black'),
     *dots(560, 300, [(0, 0), (40, 0), (80, 0), (120, 0)]), *dots(560, 340, [(0, 0), (40, 0), (80, 0), (120, 0)], 'red'), T(0, 'similarity', x=570, y=400, size=28, color='black'),
     Ln([(860, 290), (940, 290)], 'blue', 4), Ln([(980, 290), (980, 340)], 'blue', 4), Ln([(980, 380), (900, 380)], 'blue', 4), Ln([(860, 380), (860, 320)], 'blue', 4),
     T(0, 'closure', x=880, y=430, size=28, color='black'))
beat(p, '''Continuity: our eyes follow smooth lines and curves. Figure and ground: we separate the main object from its background. And common region: items inside the same box or card are seen as one group.
In a form, this means: put related fields close together, inside one box, and give similar items the same style.''',
     T(8, '[h:Continuity]: eyes follow smooth lines   ·   [h:Figure-ground]: object vs background', size=31, color='black'),
     T(9, '[h:Common region]: items in the same box form a group', size=31, color='black'),
     T(11, 'Use: related fields close together, in one box, with the same style', size=32, color='green'),
     Stamp(1500, L(13), '5 MARKS', rot=-6))

p = page('Aesthetics and Visual Design', 7)
beat(p, '''Aesthetics is about how beautiful and pleasing a design looks. It matters more than you might think. The aesthetic-usability effect, found by Kurosu and Kashimura in 1995, says that people believe attractive designs are easier to use, and they're more patient with small problems in them.''',
     T(0, '[h:Aesthetic-usability effect] (Kurosu & Kashimura, 1995): attractive designs are [h:perceived] as easier to use', size=30, color='black'))
beat(p, '''Good visual design uses a few simple rules. Alignment: line things up on a grid. Consistency: the same style for the same kind of element. Visual hierarchy: the most important thing is the biggest or boldest. White space: leave empty space so the page can breathe. Limit colours and fonts: a few colours, and one or two fonts. And colour should never be the only way to show meaning, because some users are colour blind.''',
     *Bul(2, '[h:Alignment] on a grid', size=31), *Bul(3, '[h:Consistency]: same style for the same kind of element', size=31),
     *Bul(4, '[h:Visual hierarchy]: most important = biggest / boldest', size=31), *Bul(5, '[h:White space]: let the page breathe', size=31),
     *Bul(6, 'Few colours, 1-2 fonts;  never colour alone for meaning (colour blindness)', size=31))

p = page('Colour Contrast: Numerical', 7)
c1, c2, c3 = contrast('#777777', '#FFFFFF'), contrast('#767676', '#FFFFFF'), contrast('#000000', '#FFFFFF')
beat(p, '''Text must stand out from its background. The Web Content Accessibility Guidelines, WCAG, measure this with the contrast ratio: L one plus zero point zero five, over L two plus zero point zero five, where L one is the relative luminance, the brightness, of the lighter colour, and L two of the darker one. The ratio goes from one to one, no contrast, up to twenty-one to one, black on white.
For normal text, WCAG level double A needs at least four point five to one.''',
     T(0, '[h:Contrast ratio = (L₁ + 0.05) / (L₂ + 0.05)]   L = relative luminance (L₁ lighter)', size=34, color='black'),
     T(1, 'range 1 : 1 (none) to 21 : 1 (black on white);  WCAG AA normal text needs [h:≥ 4.5 : 1]', size=31))
beat(p, f'''Example. Black text on white: L one is one, L two is zero. One point zero five over zero point zero five is twenty-one to one. Perfect.
Now grey hash seven seven seven seven seven seven on white. Its luminance is about zero point one eight four five. So the ratio is one point zero five over zero point two three four five: four point four eight to one. Just below four point five, so it fails. The slightly darker grey seven six seven six seven six gives four point five four to one, and passes.''',
     Swatch(220, L(3), 360, 90, '#FFFFFF'), T(0, 'Aa black', x=250, y=L(4) + 10, size=40, font='bold', color='#000000'),
     Swatch(660, L(3), 360, 90, '#FFFFFF'), T(0, 'Aa #777777', x=690, y=L(4) + 10, size=40, font='bold', color='#777777'),
     Swatch(1100, L(3), 360, 90, '#FFFFFF'), T(0, 'Aa #767676', x=1130, y=L(4) + 10, size=40, font='bold', color='#767676'),
     T(6, f'{c3:.0f} : 1  [g:pass]', x=250, size=32, color='black'), T(6, f'{c1:.2f} : 1  [r:fails AA]', x=690, size=32, color='black'),
     T(6, f'{c2:.2f} : 1  [g:passes]', x=1130, size=32, color='black'),
     T(8, '#777777: L = 0.1845  ->  (1 + 0.05) / (0.1845 + 0.05) = 1.05 / 0.2345 = [h:4.48] < 4.5', size=32, color='black'))
beat(p, '''So two greys that look almost the same can fall on opposite sides of the rule. Always check contrast with a tool. Large text, eighteen points or bigger, needs only three to one.''',
     T(10, 'Large text (≥ 18 pt, or 14 pt bold): only [h:3 : 1] needed', size=32, color='green'))

# ===================================================================================== CH 8: PROTOTYPING
p = chapter(8)

p = page('What Is a Prototype?', 8)
beat(p, '''A prototype is an early, cheap version of a design that users can see and try, before the real system is built. It answers questions quickly: do users understand it? Is this the right feature? Testing a prototype costs a little; fixing a finished product costs a lot.''',
     T(0, '[h:Prototype]: an early, cheap version users can see and try, before building the real system', size=33, color='black'))
beat(p, '''Prototypes differ in fidelity, meaning how close they are to the final product. A low-fidelity prototype uses paper sketches, sticky notes or a storyboard. It's fast and cheap, and users feel free to criticise it. A high-fidelity prototype looks and works almost like the real thing, made with tools like Figma, or in code. It's better for testing details and timing, but slower to make and change.''',
     Tab(180, L(2), [340, 600, 600], 60, [['', 'Low fidelity', 'High fidelity'], ['Made with', 'paper, sketches, storyboards', 'Figma, Adobe XD, code'],
                                         ['Cost, speed', 'cheap, very fast', 'costly, slower'], ['Best for', 'early ideas, layout, flow', 'details, look, timing'],
                                         ['User feedback', 'free to criticise', 'focus on details (fonts, colours)'], ['Interaction', 'a person changes the papers', 'clickable, realistic']],
         color='blue', size=29))

p = page('Kinds of Prototypes', 8)
beat(p, '''A horizontal prototype shows many features, but with little depth: all the menus and screens, but nothing behind them really works. A vertical prototype shows few features, but in full depth: one feature works completely, from the screen to the database.''',
     Box(240, 300, 600, 70, 'horizontal: wide, shallow', 'blue', size=28, fill='sky'),
     Box(1100, 300, 110, 360, None, 'green', fill='green'), T(0, 'vertical:', x=1230, y=340, size=28, color='green'), T(0, 'narrow, deep', x=1230, y=380, size=28, color='green'))
beat(p, '''By what happens to the prototype later, there are three types. Throwaway, or rapid, prototypes are built to learn, then thrown away. Evolutionary prototypes are improved step by step until they become the final system. Incremental prototypes build the final system in separate parts, one at a time.''',
     Tab(180, L(9), [360, 620, 560], 56, [['Type', 'What happens', 'Good for'], ['Throwaway (rapid)', 'built to learn, then thrown away', 'unclear requirements'],
                                         ['Evolutionary', 'improved until it becomes the system', 'changing requirements'], ['Incremental', 'final system built part by part', 'large systems']],
         color='blue', size=29))

p = page('Prototyping Techniques', 8)
beat(p, '''Common techniques. Sketches and storyboards: a comic-strip story of a user doing a task. Paper prototypes: screens drawn on paper; a team member acts as the computer and swaps the papers when the user taps. Wireframes: simple screen layouts showing structure, without colour. Clickable mockups: high-fidelity screens linked together.''',
     *Bul(0, '[h:Storyboard]: comic-strip story of a user doing a task', size=31), *Bul(1, '[h:Paper prototype]: a person plays the computer, swaps paper screens', size=31),
     *Bul(2, '[h:Wireframe]: layout only, no colour or detail', size=31), *Bul(3, '[h:Clickable mockup]: realistic linked screens (Figma)', size=31))
beat(p, '''And the Wizard of Oz technique: the user thinks they're using a working system, but a hidden person, the wizard, is actually producing the responses. It's great for testing ideas that are hard to build, like a voice assistant, before writing any code.''',
     *Bul(5, '[h:Wizard of Oz]: a hidden person ("wizard") fakes the system\'s responses', size=31),
     T(6, 'e.g. test a voice assistant before building it: a person types the replies secretly', x=254, size=29),
     Stamp(1500, L(6), 'MOST ASKED', rot=-6))
beat(p, '''Advantages of prototyping: early feedback, fewer costly changes later, and better communication with users. Disadvantages: users may think the system is almost finished, managers may push to ship a throwaway prototype, and high-fidelity prototypes take time.''',
     T(9, '[g:+] early feedback, cheaper changes, clear communication', size=32, color='black'),
     T(10, '[r:-] users think it\'s nearly done; pressure to ship a throwaway; hi-fi takes time', size=32, color='black'))
