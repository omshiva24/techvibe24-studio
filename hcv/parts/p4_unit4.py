# ===================================================================================== CH 16: SHNEIDERMAN
p = chapter(16, 'Unit four. Chapter sixteen. Shneiderman\'s eight golden rules.')

p = page("Shneiderman's Eight Golden Rules (1-4)", 16)
GR = [('Strive for consistency', 'same terms, layout, colours and actions everywhere', 'Save is always Ctrl + S, always top-left'),
      ('Seek universal usability', 'serve novices and experts, all ages, abilities (older: enable shortcuts for frequent users)', 'tooltips for novices, shortcuts for experts'),
      ('Offer informative feedback', 'every action gets a response, sized to its importance', '"Payment successful", progress bar'),
      ('Design dialogs to yield closure', 'group actions into a beginning, middle and end', 'checkout ends with "Order placed #1234"'),
      ('Prevent errors', 'make errors hard to make (older: offer simple error handling)', 'grey out Submit until the form is valid'),
      ('Permit easy reversal of actions', 'undo, so users feel free to explore', 'Ctrl + Z, "Undo send" in email'),
      ('Keep users in control', 'users start actions; no surprises (older: support internal locus of control)', 'no auto-playing videos, no forced changes'),
      ('Reduce short-term memory load', 'recognise, do not recall; about 7 ± 2 chunks', 'show recent files; no copying codes between screens')]
def gr_beat(i):
    a, b, c = GR[i]; r = (i % 4) * 3
    return [T(r, f'{i + 1}. {a}', size=36, font='bold', color='black'), T(r + 1, b, x=240, size=29, color='blue'), T(r + 2, 'e.g. ' + c, x=240, size=29, color='green')]
beat(p, '''Ben Shneiderman's eight golden rules of interface design are the most asked guidelines in H C I exams. Rule one: strive for consistency. Use the same terms, layouts, colours and actions everywhere. For example, save is always control S.''', *gr_beat(0))
beat(p, '''Rule two: seek universal usability. Design for novices and experts, young and old, and people with disabilities. Older editions call this rule: enable frequent users to use shortcuts. So: tooltips for beginners, keyboard shortcuts for experts.''', *gr_beat(1))
beat(p, '''Rule three: offer informative feedback. Every action should get a response, small for frequent actions, bigger for important ones. Like a message saying payment successful, or a progress bar.''', *gr_beat(2))
beat(p, '''Rule four: design dialogs to yield closure. Group actions into a clear beginning, middle and end, so users know when they're done. Like a checkout that ends with order placed, and an order number.''', *gr_beat(3))

p = page("Shneiderman's Eight Golden Rules (5-8)", 16)
beat(p, '''Rule five: prevent errors. Design so that serious errors are hard to make, for example, keep the submit button disabled until the form is valid, or use a date picker instead of free typing. Older editions say: offer simple error handling.''', *gr_beat(4))
beat(p, '''Rule six: permit easy reversal of actions. If users know they can undo, they explore without fear. Like control Z, or undo send in email.''', *gr_beat(5))
beat(p, '''Rule seven: keep users in control. Users should feel they start the actions, and the system should never surprise them. Older editions say: support internal locus of control. No auto-playing videos, and no settings changed without asking.''', *gr_beat(6))
beat(p, '''Rule eight: reduce short-term memory load. People can hold only about seven, plus or minus two, chunks in working memory. So show options instead of making users remember them, and never make them copy a code from one screen to another.
To remember all eight: Consistency, Universal, Feedback, Closure, Errors, Reversal, Control, Memory.''', *gr_beat(7),
     Stamp(1500, L(13), 'MOST ASKED', rot=-6))

# ===================================================================================== CH 17: NORMAN'S SEVEN PRINCIPLES
p = chapter(17)

p = page("Norman's Seven Principles (1-4)", 17)
NP = [('Use both knowledge in the world and in the head', 'put needed information on the screen; don\'t rely only on memory', 'labels on buttons, not just icons'),
      ('Simplify the structure of tasks', 'reduce steps and memory needed; automate the boring parts', 'one-tap payment instead of a 5-page form'),
      ('Make things visible: bridge the gulfs', 'users should see what they can do, and what happened', 'show the current state of a toggle'),
      ('Get the mappings right', 'controls should match their effects naturally', 'stove knobs laid out like the burners'),
      ('Exploit the power of constraints', 'physical, logical, cultural limits that block wrong actions', 'USB-C fits either way; greyed-out menu items'),
      ('Design for error', 'expect errors; make them easy to detect, undo and recover from', 'confirm before delete, undo, autosave'),
      ('When all else fails, standardise', 'if no natural mapping exists, use one standard everywhere', 'red = stop, green = go; standard icons')]
def np_beat(i, r0):
    a, b, c = NP[i]
    return [T(r0, f'{i + 1}. {a}', size=34, font='bold', color='black'), T(r0 + 1, b, x=240, size=29, color='blue'), T(r0 + 2, 'e.g. ' + c, x=240, size=29, color='green')]
beat(p, '''Don Norman, in his book The Design of Everyday Things, gives seven principles for turning difficult tasks into simple ones. Principle one: use both knowledge in the world and knowledge in the head. Put the needed information in the interface, like labels on buttons, so users don't have to remember everything.''', *np_beat(0, 0))
beat(p, '''Principle two: simplify the structure of tasks. Reduce the number of steps and the memory needed, and let technology do the boring parts. Like one-tap payment instead of a five-page form.''', *np_beat(1, 3))
beat(p, '''Principle three: make things visible, and bridge the gulfs of execution and evaluation. Users should see what actions are possible, and see the result of their actions. We'll study the gulfs in the next chapter.''', *np_beat(2, 6))
beat(p, '''Principle four: get the mappings right. The relation between controls and their effects should be natural. The classic example is a stove: if the knobs are arranged in the same pattern as the burners, you always turn the right one.''', *np_beat(3, 9),
     *[Ell(1460 + dx, 560 + dy, 80, 80, None, 'black') for dx, dy in [(0, 0), (130, 0), (0, 110), (130, 110)]],
     *[Ell(1460 + dx, 800, 34, 34, None, 'red', fill='pink') for dx in (10, 60, 140, 190)], T(0, 'knobs match burners', x=1440, y=880, size=24, color='grey'))

p = page("Norman's Seven Principles (5-7)", 17)
beat(p, '''Principle five: exploit the power of constraints. Constraints limit the possible actions, so wrong ones become impossible. Physical constraints, like a plug that fits only one way. Logical constraints, like greyed-out menu items that can't be used now. And cultural constraints, like knowing that red means stop.''', *np_beat(4, 0))
beat(p, '''Principle six: design for error. Assume that people will make errors. Make errors easy to detect, and easy to undo. For example, confirm before deleting, provide undo, and save automatically.
Norman separates slips, where you intend the right thing but do the wrong action, like clicking the wrong button, from mistakes, where your plan itself is wrong.''', *np_beat(5, 3),
     T(6, '[h:Slip]: right goal, wrong action (clicked the wrong button)   ·   [h:Mistake]: wrong goal or plan', x=240, size=28, color='black'))
beat(p, '''Principle seven: when all else fails, standardise. If there's no natural mapping, agree on one standard and use it everywhere: like red for stop and green for go, the order of letters on keyboards, or the standard icons for play and pause.''', *np_beat(6, 8))
beat(p, '''Norman's book also gives the key concepts behind these principles: affordances, what actions an object allows; signifiers, signs that show where to act; mappings; constraints; feedback; and the conceptual model, the user's understanding of how the system works.''',
     T(12, "Key concepts: [h:affordances, signifiers, mappings, constraints, feedback, conceptual model]", size=30, color='black'),
     Stamp(1500, L(13), '10 MARKS', rot=-6))

# ===================================================================================== CH 18: NORMAN'S MODEL OF INTERACTION
p = chapter(18)

p = page("Norman's Seven Stages of Action", 18)
ST = [('Goal', 950, 260), ('Plan (intention)', 560, 400), ('Specify (action sequence)', 560, 540), ('Perform (execute)', 560, 680),
      ('Perceive', 1340, 680), ('Interpret', 1340, 540), ('Compare (evaluate)', 1340, 400)]
beat(p, '''Norman's model of interaction explains what happens in our head when we use any device. It has seven stages. First, we form a goal: what we want. Then three stages of execution: plan, or form the intention; specify the action sequence; and perform, or execute, the action.''',
     *[Box(x - 190, y - 40, 380, 80, s, 'blue', size=28, fill=('sky' if i < 4 else 'green')) for i, (s, x, y) in enumerate(ST[:4])],
     Arr(800, 280, 600, 356, 'black'), Arr(560, 442, 560, 498, 'black'), Arr(560, 582, 560, 638, 'black'),
     T(0, 'EXECUTION', x=200, y=540, size=30, font='bold', color='blue'))
beat(p, '''The action changes the world, the system. Then three stages of evaluation: perceive the new state of the world; interpret what we perceive; and compare, or evaluate, the result with our goal. If the goal isn't met, we go round again.''',
     *[Box(x - 190, y - 40, 380, 80, s, 'blue', size=28, fill='green') for s, x, y in ST[4:]],
     Box(800, 760, 300, 80, 'the WORLD', 'black', size=30, fill='yellow'),
     Arr(760, 700, 800, 760, 'black'), Arr(1100, 780, 1150, 720, 'black'),
     Arr(1340, 638, 1340, 582, 'black'), Arr(1340, 498, 1340, 442, 'black'), Arr(1300, 356, 1100, 280, 'black'),
     T(0, 'EVALUATION', x=1560, y=540, size=30, font='bold', color='green'))
beat(p, '''The newer edition of Norman's book uses short names: goal, plan, specify, perform, perceive, interpret, compare. Older books say: forming the goal, forming the intention, specifying an action, executing it, perceiving the state of the world, interpreting it, and evaluating the outcome. Both are correct.''',
     T(14, 'Goal · Plan · Specify · Perform | Perceive · Interpret · Compare   (older names also accepted)', size=29, color='black'))

p = page('The Gulfs of Execution and Evaluation', 18)
beat(p, '''Between the user and the system there are two gulfs, two gaps. The gulf of execution is the gap between what the user wants to do, and the actions the system allows. The user asks: how do I do this? If the answer isn't obvious, the gulf is wide.''',
     Box(220, 330, 300, 120, 'USER', 'blue', size=40, fill='sky'), Box(1300, 330, 300, 120, 'SYSTEM', 'blue', size=40, fill='sky'),
     Arr(540, 360, 1280, 360, 'red', 'Gulf of EXECUTION: "How do I do this?"', ly=-18),
     T(6, '[h:Gulf of execution]: gap between the user\'s intention and the actions the system allows', size=31, color='black'))
beat(p, '''The gulf of evaluation is the gap between the system's state and what the user can perceive and understand. The user asks: did it work? What happened? If the system gives no clear feedback, this gulf is wide.''',
     Arr(1280, 430, 540, 430, 'green', 'Gulf of EVALUATION: "What happened? Did it work?"', ly=40),
     T(7, '[h:Gulf of evaluation]: gap between the system\'s state and what the user can perceive and understand', size=31, color='black'))
beat(p, '''We bridge the gulf of execution with clear signifiers, natural mappings, constraints and good labels. We bridge the gulf of evaluation with feedback and visible system state.
Example: a photocopier with a single unlabelled button and no display has wide gulfs on both sides. A phone that shows sending, then sent, then delivered, has a narrow gulf of evaluation.''',
     Tab(180, L(9), [380, 600, 560], 56, [['', 'Gulf of execution', 'Gulf of evaluation'], ['User asks', '"How do I do this?"', '"Did it work?"'],
                                         ['Bridge with', 'signifiers, mappings, constraints, labels', 'feedback, visible system state'],
                                         ['Example fix', 'a labelled "Send" button', '"sending > sent > delivered"']], color='blue', size=30),
     Stamp(1500, L(14), 'MOST ASKED', rot=-6))

# ===================================================================================== CH 19: NIELSEN'S HEURISTICS
p = chapter(19)

NH = [('Visibility of system status', 'keep users informed, with timely feedback', 'upload progress bar: "45% uploaded"'),
      ('Match between system and the real world', "use the users' language and real-world order", 'a "shopping cart", dates as 12 Jan, not 2026-012'),
      ('User control and freedom', 'clearly marked exits: undo, redo, cancel', '"Cancel" in every dialog; undo delete'),
      ('Consistency and standards', 'same words and actions mean the same thing', 'logo at top-left always goes home'),
      ('Error prevention', 'prevent problems before they happen', 'disable past dates in a booking calendar'),
      ('Recognition rather than recall', 'make options visible; minimise memory load', 'recent searches shown in the search box'),
      ('Flexibility and efficiency of use', 'accelerators for experts, invisible to novices', 'keyboard shortcuts, saved addresses'),
      ('Aesthetic and minimalist design', 'no irrelevant or rarely needed information', 'a clean login screen, not 20 links'),
      ('Help users recognise, diagnose, recover from errors', 'plain-language error messages with a solution', '"Password needs 8 characters" not "Error 403"'),
      ('Help and documentation', 'easy to search, task-focused, short steps', 'a searchable FAQ, "?" tooltips')]
def nh_beat(i, r0):
    a, b, c = NH[i]
    return [T(r0, f'{i + 1}. {a}', size=33, font='bold', color='black'), T(r0 + 1, b, x=240, size=29, color='blue'), T(r0 + 2, 'e.g. ' + c, x=240, size=29, color='green')]

p = page("Nielsen's Ten Heuristics (1-5)", 19)
beat(p, '''Jakob Nielsen's ten usability heuristics, from 1994, are broad rules of thumb for judging any interface. Heuristic one: visibility of system status. Always keep users informed about what's going on, with timely feedback, like an upload progress bar.''', *nh_beat(0, 0))
beat(p, '''Two: match between the system and the real world. Speak the users' language, with familiar words and concepts, not technical terms, and follow real-world order. Like a shopping cart in an online store.''', *nh_beat(1, 3))
beat(p, '''Three: user control and freedom. Users often click by mistake, so give clearly marked emergency exits: undo, redo and cancel.''', *nh_beat(2, 6))
beat(p, '''Four: consistency and standards. Users shouldn't wonder whether different words or actions mean the same thing. Follow platform conventions, like the logo at the top left always taking you home. Five: error prevention. Better than good error messages is preventing the problem, like disabling past dates in a booking calendar.''', *nh_beat(3, 9), *nh_beat(4, 12))

p = page("Nielsen's Ten Heuristics (6-10)", 19)
beat(p, '''Six: recognition rather than recall. Make objects, actions and options visible, so users don't have to remember information from one screen to another. Like showing recent searches.''', *nh_beat(5, 0))
beat(p, '''Seven: flexibility and efficiency of use. Accelerators, hidden from novices, speed up experts: keyboard shortcuts, saved addresses, frequent actions. Eight: aesthetic and minimalist design. Don't show irrelevant or rarely needed information: every extra item competes with the important ones.''', *nh_beat(6, 3), *nh_beat(7, 6))
beat(p, '''Nine: help users recognise, diagnose and recover from errors. Error messages in plain language, saying exactly what's wrong and how to fix it. Password needs eight characters, not error four-oh-three. Ten: help and documentation. Ideally the system needs none, but if needed, make help easy to search and focused on tasks.''', *nh_beat(8, 9), *nh_beat(9, 12))

p = page("Nielsen's Heuristics: Example of Use", 19)
HE = [('"Error 0x80070057" when the card fails', '9: Recover from errors', '3 major'), ('no progress shown while payment is processed', '1: Visibility of status', '3 major'),
      ('"Proceed" on one page, "Continue" on the next', '4: Consistency', '1 cosmetic'), ('cannot go back to change the seat', '3: User control', '3 major'),
      ('past travel dates can be selected', '5: Error prevention', '2 minor'), ('must remember the train number from page 1', '6: Recognition', '2 minor')]
beat(p, '''The syllabus asks for an example of their use. Here's a heuristic evaluation of a train ticket booking website. For each problem we find, we write which heuristic it violates, and how severe it is.
The card failure shows error zero x eight oh oh seven, which violates heuristic nine. No progress is shown while payment processes: heuristic one, visibility of status.''',
     Tab(180, 236, [700, 470, 300], 58, [['Problem found', 'Heuristic violated', 'Severity']] + [list(h) for h in HE[:2]], color='blue', size=28))
beat(p, '''Proceed on one page and continue on the next: heuristic four, consistency. You can't go back to change your seat: heuristic three, user control. Past dates can be selected: heuristic five, error prevention. And you must remember the train number from page one: heuristic six, recognition rather than recall.''',
     Tab(180, 236 + 58 * 3, [700, 470, 300], 58, [list(h) for h in HE[2:]], color='blue', size=28, hdr=False))
beat(p, '''The severity scale is in the next chapter. In the exam, a table like this, with three columns, problem, heuristic and severity, is the best way to answer.''',
     T(12, 'Exam answer format: [h:problem | heuristic violated | severity]', size=34, color='black'),
     Stamp(1500, L(13), '10 MARKS', rot=-6))

# ===================================================================================== CH 20: HEURISTIC EVALUATION
p = chapter(20)

p = page('Heuristic Evaluation: The Process', 20)
beat(p, '''Heuristic evaluation is an expert-based inspection method by Nielsen and Molich. A small group of evaluators, usually usability experts, examine the interface and judge it against the heuristics. No users are needed, which makes it fast and cheap: a discount usability method.''',
     T(0, '[h:Heuristic evaluation] (Nielsen & Molich): experts judge the interface against heuristics; [h:no users needed]', size=30, color='black'))
beat(p, '''The process has four steps. One: briefing: tell the evaluators about the system and its users. Two: evaluation: each evaluator works alone, going through the interface at least twice: once for the overall flow, then for details. They note every problem and the heuristic it violates.
Three: debriefing: the evaluators meet, combine their lists, and remove duplicates. Four: severity rating: rate each problem, and suggest fixes.''',
     *Flow(200, 360, ['1. Briefing', '2. Evaluate alone (2 passes)', '3. Debrief + merge', '4. Rate severity + fix'], w=340, h=90, gap=60, size=26, fill='sky'),
     T(5, 'Evaluators work [h:independently] first, so they don\'t influence each other', size=32, color='black'))
beat(p, '''Evaluators work alone first, so that one person's ideas don't influence the others, and more different problems are found.''',
     Stamp(1500, L(7), 'PROCESS', rot=-6))

p = page('Severity Ratings', 20)
beat(p, '''Nielsen's severity scale has five levels. Zero: I don't agree this is a problem at all. One: cosmetic problem only, fix only if there's extra time. Two: minor usability problem, low priority. Three: major usability problem, high priority, important to fix. Four: usability catastrophe, it must be fixed before the product is released.''',
     Tab(180, 236, [130, 520, 760], 60, [['Level', 'Meaning', 'Action'], ['0', 'not a usability problem', 'none'], ['1', 'cosmetic problem', 'fix if there is extra time'],
                                         ['2', 'minor problem', 'low priority'], ['3', 'major problem', 'high priority, important to fix'],
                                         ['4', 'usability catastrophe', 'must fix before release']], color='blue', size=31, fills={(5, 1): 'pink', (4, 1): 'yellow'}))
beat(p, '''Severity depends on three factors: frequency, how often the problem occurs; impact, how hard it is for users to overcome; and persistence, whether it bothers users once, or every time.''',
     T(8, 'Severity depends on [h:frequency], [h:impact], [h:persistence]', size=34, color='black'))

p = page('How Many Evaluators or Users?', 20)
fnd = [found(n) for n in range(1, 16)]
fE = mapper(1150, 880, 1, 1)
beat(p, '''How many people do we need? Nielsen and Landauer gave a formula: the proportion of problems found by n people is one minus, one minus lambda, to the power n, where lambda is the proportion found by one person. In their usability tests, lambda was about thirty-one percent.''',
     Box(180, L(0) - 10, 1500, 90, None, 'red', fill='pink'),
     T(0, '[k:Found(n) = 1 - (1 - λ)ⁿ]      λ ≈ 0.31 (one person finds about 31%)', x=210, y=L(0) + 30, size=36, font='bold', color='black'))
beat(p, f'''Let's calculate. One person: thirty-one percent. Three: one minus zero point six nine cubed, sixty-seven percent. Five: one minus zero point six nine to the fifth, which is eighty-four point four percent. Ten: ninety-seven point six. And fifteen: ninety-nine point six.
Notice the curve flattens. After five, each extra person finds very few new problems.''',
     Tab(180, L(2) + 10, [160, 400, 200], 52, [['n', '1 - 0.69ⁿ', 'found']] + [[n, f'1 - {0.69 ** n:.3f}', f'{100 * found(n):.1f}%'] for n in (1, 2, 3, 5, 10, 15)],
         color='blue', size=30, fills={(4, 2): 'yellow'}),
     Poly([fE(1000 + 40 * (n - 1) - 1000, 400 * fnd[n - 1]) for n in range(1, 16)], 'blue', 4),
     Ln([fE(0, 0), fE(600, 0)], 'grey', 2), Ln([fE(0, 0), fE(0, 420)], 'grey', 2),
     Ell(fE(160, 400 * fnd[4])[0] - 9, fE(160, 400 * fnd[4])[1] - 9, 18, 18, None, 'red', fill='pink'),
     T(0, '5 people: 84%', x=fE(160, 400 * fnd[4])[0] + 16, y=fE(160, 400 * fnd[4])[1] + 30, size=26, color='red'),
     T(0, 'people ->', x=fE(520, 0)[0], y=fE(520, 0)[1] + 30, size=24, color='grey'), T(0, 'found', x=fE(0, 420)[0] - 70, y=fE(0, 420)[1], size=24, color='grey'))
beat(p, '''So the famous advice: test with about five users, fix the problems, then test again, rather than one big test with many users. For heuristic evaluation, Nielsen recommends three to five evaluators.''',
     T(12, 'Advice: about [h:5 users], fix, test again  ·  heuristic evaluation: [h:3 to 5 evaluators]', size=32, color='black'),
     Stamp(1550, L(10), 'NUMERICAL', rot=-6))

p = page('Heuristic Evaluation: Pros and Cons', 20)
beat(p, '''Advantages: it's fast and cheap, it needs no users, it can be used early on sketches and prototypes, and it finds many problems. Disadvantages: it needs experts; it can report false alarms, problems that real users don't actually have; and it can miss problems that only real users with real tasks would find. So it's best combined with user testing.''',
     Tab(180, 236, [760, 760], 62, [['Advantages', 'Disadvantages'], ['fast and cheap ("discount usability")', 'needs trained evaluators'],
                                   ['no users needed', 'false alarms (problems users don\'t have)'], ['works early, on prototypes', 'misses problems of real users and tasks'],
                                   ['finds many problems', 'depends on evaluators\' skill']], color='blue', size=30))

# ===================================================================================== CH 21: CONTEXTUAL INQUIRY
p = chapter(21)

p = page('Contextual Inquiry', 21)
beat(p, '''Contextual inquiry, by Beyer and Holtzblatt, is a field method to understand users. The designer goes to the user's real workplace, watches them doing their real work, and asks questions while they work. It's part of contextual design.
The relationship is like a master and an apprentice: the user is the master, the expert in their own work, and the designer is the apprentice, learning by watching and asking.''',
     T(0, '[h:Contextual inquiry] (Beyer & Holtzblatt): watch and ask users [h:in their real workplace], during real work', size=30, color='black'),
     Box(300, 360, 420, 120, 'User = master', 'blue', size=34, fill='sky'), Box(1100, 360, 460, 120, 'Designer = apprentice', 'green', size=34, fill='green'),
     Arr(740, 400, 1080, 400, 'black', 'teaches by doing', ly=-16), Arr(1080, 450, 740, 450, 'black', 'watches, asks', ly=34))
beat(p, '''Why not just interview people in an office? Because people can't fully describe their own work. They forget details, skip habits, and don't mention their workarounds, like sticky notes on the monitor. Watching in context reveals them.''',
     T(8, 'Why in context? People [r:cannot fully describe] their work: forgotten steps, habits, workarounds (sticky notes!)', size=29, color='black'))

p = page('Contextual Inquiry: Four Principles', 21)
CI = [('Context', 'go to the workplace; watch real, ongoing work, not summaries'), ('Partnership', 'user and designer explore the work together (master-apprentice)'),
      ('Interpretation', 'share your interpretations with the user, and let them correct you'), ('Focus', 'have a clear focus that guides what to watch and ask')]
beat(p, '''Contextual inquiry follows four principles. Context: go to the workplace and watch the real, ongoing work. Partnership: the user and designer explore the work together. Interpretation: share what you think the observations mean, and let the user correct you. Focus: have a clear focus that guides what you watch and ask.''',
     *[x for i, (a, b) in enumerate(CI) for x in (T(2 * i, f'{i + 1}. {a}', size=36, font='bold', color='black'), T(2 * i + 1, b, x=240, size=31, color='blue'))],
     Stamp(1500, L(7), '4 PRINCIPLES', rot=-6))
beat(p, '''A session usually lasts about two hours: a short conventional interview, then the main contextual part of watching and asking, then a wrap-up, where you summarise what you learned and check it with the user. Afterwards, the team builds models of the work, like flow and sequence models, and an affinity diagram, grouping all the notes into themes.''',
     *Flow(200, 640, ['Interview (start)', 'Watch + ask (main)', 'Wrap-up'], w=380, h=80, gap=80, size=28, fill='sky'),
     T(14, 'Afterwards: work models (flow, sequence) + [h:affinity diagram] (group the notes into themes)', size=30, color='black'))

# ===================================================================================== CH 22: COGNITIVE WALKTHROUGH
p = chapter(22)

p = page('Cognitive Walkthrough', 22)
beat(p, '''Cognitive walkthrough, by Wharton, Rieman, Lewis and Polson, is an expert method that focuses on learnability: can a new user, with no training, work out how to do a task just by exploring? The evaluators walk through the correct action sequence of a task, step by step, imagining they're a first-time user.''',
     T(0, '[h:Cognitive walkthrough]: experts step through a task as a [h:first-time user]; focus on [h:learnability]', size=31, color='black'))
beat(p, '''Before starting, we need four things: a description of the users, the tasks to test, the correct sequence of actions for each task, and the interface or prototype.
At every action, the evaluators ask four questions. One: will the user try to achieve the right effect? Two: will the user notice that the correct action is available? Three: will the user associate the correct action with the effect they want? Four: if the correct action is performed, will the user see that progress is being made?''',
     T(2, 'Inputs: users · tasks · correct action sequence · interface / prototype', size=32, color='black'),
     Box(180, L(3) + 10, 1500, 240, None, 'red', fill='pink'),
     *[T(4 + i, s, x=210, size=31, color='black') for i, s in enumerate([
         '1. Will the user try to achieve the [k:right effect]?', '2. Will the user [k:notice] that the correct action is available?',
         '3. Will the user [k:associate] the correct action with the effect they want?', '4. After the action, will the user [k:see that progress] is being made?'])],
     Stamp(1500, L(9), 'LEARN 4 QUESTIONS', rot=-6))

p = page('Cognitive Walkthrough: Worked Example', 22)
CW = [('1. Tap the clock icon', 'yes', 'yes', 'yes', 'yes: clock opens'), ('2. Tap the "+" button', 'yes', 'no: "+" is tiny, grey', 'yes', 'yes: time picker opens'),
      ('3. Scroll to 6:30 AM', 'yes', 'yes', 'no: AM/PM wheel unclear', 'yes'), ('4. Tap "Save"', 'yes', 'yes', 'yes', 'no: no confirmation shown')]
beat(p, '''Example: a first-time smartphone user wants to set an alarm for six thirty A M. The correct sequence: tap the clock icon, tap the plus button, scroll to six thirty A M, and tap save. Let's ask the four questions at every step.''',
     T(0, 'Task: a first-time user sets an alarm for 6:30 AM', size=34, color='black'))
beat(p, '''Step one, tap the clock icon: yes to all four. Step two, tap plus: the user wants to add an alarm, but the plus is tiny and grey, so they may not notice it. That's a failure on question two. Step three: the A M P M wheel is unclear, so they may not connect it with choosing morning: question three fails. Step four, save: no confirmation is shown, so they can't see progress: question four fails.''',
     Tab(180, L(1) + 10, [360, 160, 360, 380, 360], 62, [['Action', 'Q1 effect', 'Q2 notice', 'Q3 associate', 'Q4 progress']] + [list(c) for c in CW], color='blue', size=26,
         colors={(2, 2): 'red', (3, 3): 'red', (4, 4): 'red'}))
beat(p, '''Each no becomes a problem with a fix: make the plus button bigger and labelled add alarm; show A M and P M as clear buttons; and show a message, alarm set for six thirty A M, eight hours from now.''',
     T(10, 'Fixes: bigger "+ Add alarm" button · clear AM / PM buttons · "Alarm set for 6:30 AM, in 8 hours"', size=30, color='green'))

p = page('Comparing the Evaluation Methods', 22)
beat(p, '''Let's compare the three methods in this unit. Heuristic evaluation: experts check the whole interface against general rules, and find many kinds of problems. Cognitive walkthrough: experts step through specific tasks as a new user, and focus on learnability. Contextual inquiry: designers watch real users at their real work, and it's used before design, to understand needs.''',
     Tab(180, 236, [320, 400, 400, 440], 62, [['', 'Heuristic evaluation', 'Cognitive walkthrough', 'Contextual inquiry'], ['Who', 'experts', 'experts', 'designers + real users'],
                                             ['How', 'check against heuristics', 'step through tasks (4 Qs)', 'watch + ask at workplace'],
                                             ['Focus', 'all kinds of problems', 'learnability for new users', 'understanding work + needs'],
                                             ['When', 'any stage, prototypes', 'early, prototypes', 'before design'], ['Users needed?', 'no', 'no', 'yes']],
         color='blue', size=29),
     Stamp(1500, L(11), 'COMPARE TABLE', rot=-6))
