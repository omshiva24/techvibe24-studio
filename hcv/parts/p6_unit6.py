# ===================================================================================== CH 28: HTA
p = chapter(28, 'Unit six. Chapter twenty-eight. Hierarchical task analysis.')

p = page('Task Analysis and HTA', 28)
beat(p, '''Task analysis is the study of what users do to achieve their goals: the actions, the knowledge needed, and the order. It helps us design systems that fit the real tasks, write manuals, and plan training.
Hierarchical task analysis, H T A, by Annett and Duncan, breaks a main task into subtasks, and those into smaller subtasks, as a tree. Plans then say in which order, and under what conditions, the subtasks are done.''',
     T(0, '[h:Task analysis]: what users do to reach their goals: actions, knowledge, order', size=33, color='black'),
     T(1, '[h:HTA] (Annett & Duncan): task -> subtasks -> smaller subtasks (a tree)  +  [h:plans] (order, conditions)', size=31, color='black'))
beat(p, '''When do we stop breaking tasks down? HTA uses the P times C rule: stop when the probability of failure, P, times the cost of failure, C, is acceptably small. Simple, safe steps don't need more detail.
Plans can be of several types: fixed sequence, do one then two; optional, do three only if needed; wait for an event; repeat, a cycle; any order; or do two things at the same time.''',
     T(3, 'Stop rule: [h:P × C] (probability of failure × cost of failure) is small enough', size=32, color='black'),
     Tab(180, L(5), [380, 680], 54, [['Plan type', 'Example'], ['Fixed sequence', 'do 1 - 2 - 3 in order'], ['Optional', 'do 4 only if a receipt is wanted'],
                                   ['Wait for event', 'when the cash appears, do 5'], ['Cycle', 'repeat 2 until the PIN is correct'], ['Any order / parallel', 'do 1 and 2 in any order']],
         color='blue', size=29))

p = page('HTA Example: Withdraw Cash', 28)
HT = [('1. Insert card', 0), ('2. Enter PIN', 1), ('3. Choose withdraw', 2), ('4. Enter amount', 3), ('5. Collect items', 4)]
cxs = [180 + 155 + 310 * k for k in range(5)]
beat(p, '''Here's an H T A for withdrawing cash from an A T M. Task zero, withdraw cash, has five subtasks: one, insert card. Two, enter PIN. Three, choose withdraw. Four, enter the amount. And five, collect the items.''',
     Box(760, 240, 400, 70, '0. Withdraw cash', 'red', size=30, fill='pink'),
     *[Box(cx - 140, 380, 280, 66, s, 'blue', size=24, fill='sky') for (s, _), cx in zip(HT, cxs)],
     *[Ln([(960, 310), (cx, 380)], 'black', 2) for cx in cxs])
beat(p, '''Subtask three splits into: three point one, select withdraw, and three point two, select the account type. Subtask five splits into: five point one, take the card; five point two, take the cash; and five point three, take the receipt.''',
     Box(cxs[2] - 140, 520, 280, 58, '3.1 select Withdraw', 'blue', size=22), Box(cxs[2] - 140, 600, 280, 58, '3.2 select account', 'blue', size=22),
     Ln([(cxs[2], 446), (cxs[2], 520)], 'black', 2),
     Box(cxs[4] - 140, 520, 280, 58, '5.1 take card', 'blue', size=22), Box(cxs[4] - 140, 600, 280, 58, '5.2 take cash', 'blue', size=22),
     Box(cxs[4] - 140, 680, 280, 58, '5.3 take receipt', 'blue', size=22), Ln([(cxs[4], 446), (cxs[4], 520)], 'black', 2))
beat(p, '''And the plans, written under the tree. Plan zero: do one, two, three, four, five in order; if the PIN is wrong, repeat two, at most three times. Plan three: do three point one, then three point two. Plan five: do five point one, then five point two, as the machine gives them; do five point three only if a receipt was asked for.''',
     T(10, 'Plan 0: do 1 - 2 - 3 - 4 - 5;  if PIN wrong, repeat 2 (max 3 times)', size=30, color='red'),
     T(11, 'Plan 3: do 3.1 then 3.2', size=30, color='red'),
     T(12, 'Plan 5: do 5.1 then 5.2 (as the machine gives them); do 5.3 only if a receipt was asked for', size=30, color='red'),
     Stamp(1500, L(13), '10 MARKS', rot=-6))
beat(p, '''From this, designers notice a famous problem: older A T Ms gave cash first, and people walked away leaving their card. Putting take card before take cash in plan five fixed that error. That's task analysis improving design.''',
     T(14, 'Insight: give the card [h:before] the cash, so users never forget the card', size=31, color='green'))

# ===================================================================================== CH 29: CTT
p = chapter(29, 'Chapter twenty-nine. Engineering task models, and ConcurTaskTrees.')

p = page('Engineering Task Models', 29)
beat(p, '''H T A is easy to read, but informal: its plans are free text. Engineering task models are more precise: they have a formal notation with exact meaning, tool support, and they can be checked and even used to generate parts of the user interface. They also show who does each task: the user, the system, or both.''',
     T(0, '[h:Engineering task models]: formal notation + exact meaning + tool support + "who does what"', size=32, color='black'))
beat(p, '''The best known is C T T, ConcurTaskTrees, by Fabio Paternò. It's a tree like H T A, but with four task types, and formal temporal operators between sibling tasks. It's supported by a tool called C T T E, the ConcurTaskTrees environment.''',
     T(2, '[h:CTT] = ConcurTaskTrees (Fabio Paternò): tree + [h:4 task types] + [h:temporal operators];  tool: CTTE', size=31, color='black'),
     Tab(180, L(4), [380, 560, 600], 60, [['', 'HTA', 'CTT'], ['Notation', 'informal text plans', 'formal temporal operators'], ['Who does it', 'not shown', 'user / application / interaction'],
                                         ['Tool support', 'little', 'CTTE: check, simulate'], ['Concurrency', 'described in words', 'operators |||, |[]|']], color='blue', size=30))

p = page('CTT Task Types and Operators', 29)
beat(p, '''The four task types. User tasks are done only by the user, in their head, like deciding the amount. Application tasks are done only by the system, like checking the PIN. Interaction tasks are done by the user with the system, like typing the PIN. And abstract tasks are complex tasks with subtasks of different types.''',
     Tab(180, 236, [300, 640, 520], 56, [['Task type', 'Done by', 'Example'], ['User', 'the user alone (thinking)', 'decide the amount'],
                                         ['Application', 'the system alone', 'check the PIN'], ['Interaction', 'user acting on the system', 'type the PIN'],
                                         ['Abstract', 'mix of the above', 'withdraw cash']], color='blue', size=30))
OPS = [('T1 >> T2', 'enabling: T2 starts after T1 ends'), ('T1 []>> T2', 'enabling with information passing'), ('T1 [] T2', 'choice: one or the other'),
       ('T1 ||| T2', 'interleaving: in any order, or mixed'), ('T1 |[]| T2', 'synchronisation: interleave, but exchange data'),
       ('T1 [> T2', 'disabling: T2 interrupts and ends T1'), ('T1 |> T2', 'suspend-resume: T2 pauses T1, then T1 resumes'),
       ('T1 |=| T2', 'order independence: both, either order, not mixed'), ('T*', 'iteration: repeat'), ('[T]', 'optional task')]
beat(p, '''The temporal operators. Enabling: T one, double greater-than, T two: T two starts after T one ends. Enabling with information passing: T one passes data to T two. Choice: one or the other. Interleaving: both, in any order or mixed. Synchronisation: interleaved, but they exchange information.
Disabling: T two interrupts and ends T one, like cancel. Suspend-resume: T two pauses T one, which continues later. Order independence: both, in either order, but not mixed. A star means iteration, and square brackets mean optional.''',
     Tab(180, 530, [260, 900], 42, [['Operator', 'Meaning']] + [list(o) for o in OPS], color='blue', size=26, fills={(1, 0): 'yellow', (6, 0): 'yellow'}),
     Stamp(1500, L(9), 'MOST ASKED', rot=-6))

p = page('CTT Example: ATM', 29)
CT = [('Insert card', 'I', 180), ('Enter PIN', 'I', 490), ('Check PIN', 'A', 800), ('Do transaction', 'Ab', 1110), ('Cancel', 'I', 1420)]
OPX = ['>>', '[]>>', '>>', '[>']
beat(p, '''Here's a C T T for the A T M. The root, use A T M, is abstract. Its children, from left to right: insert card, an interaction task; enter PIN, interaction; check PIN, an application task; do transaction, abstract; and cancel, interaction.
The operators between them: insert card enables enter PIN. Enter PIN passes the PIN to check PIN, with information passing. Check PIN enables the transaction. And cancel, with the disabling operator, can interrupt everything.''',
     Box(760, 240, 380, 66, 'Use ATM (abstract)', 'red', size=28, fill='pink'),
     *[Box(x, 380, 230, 70, None, 'blue', fill=('green' if ty == 'A' else 'sky' if ty == 'I' else 'yellow')) for s, ty, x in CT],
     *[T(0, s, x=x + 16, y=412, size=24, color='black') for s, ty, x in CT], *[T(0, {'I': 'interaction', 'A': 'application', 'Ab': 'abstract'}[ty], x=x + 16, y=440, size=20, color='grey') for s, ty, x in CT],
     *[Ln([(950, 306), (x + 115, 380)], 'black', 2) for s, ty, x in CT],
     *[T(0, op, x=CT[k][2] + 236, y=420, size=24, font='bold', color='red') for k, op in enumerate(OPX)])
beat(p, '''Do transaction expands into a choice: withdraw, or check balance. Withdraw is: decide the amount, a user task, then enter it, an interaction task, with information passing, then dispense cash, an application task.''',
     Box(890, 540, 160, 60, 'Withdraw', 'blue', size=22, fill='yellow'), Box(1140, 540, 220, 60, 'Check balance', 'blue', size=22, fill='yellow'),
     T(0, '[]', x=1066, y=578, size=26, font='bold', color='red'), Ln([(1225, 450), (970, 540)], 'black', 2), Ln([(1225, 450), (1250, 540)], 'black', 2),
     Box(600, 700, 200, 60, 'Decide amount', 'blue', size=20, fill='pink'), Box(860, 700, 200, 60, 'Enter amount', 'blue', size=20, fill='sky'),
     Box(1120, 700, 200, 60, 'Dispense cash', 'blue', size=20, fill='green'),
     T(0, '>>', x=808, y=738, size=24, font='bold', color='red'), T(0, '[]>>', x=1062, y=738, size=24, font='bold', color='red'),
     *[Ln([(970, 600), (x, 700)], 'black', 2) for x in (700, 960, 1220)],
     T(0, 'pink = user task, blue = interaction, green = application, yellow = abstract', x=180, y=860, size=26, color='grey'))
beat(p, '''Notice how much more precise this is than H T A: who does each task is shown by its type, and the order is exact, not just described in words.''',
     T(14, 'More precise than HTA: [h:who] does each task + the [h:exact order]', size=32, color='green'))

# ===================================================================================== CH 30: FSM
p = chapter(30, 'Chapter thirty. Formalism in dialog design, and finite state machines.')

p = page('Why Formal Dialog Design?', 30)
beat(p, '''A dialog is the structure of the conversation between the user and the system: which inputs are allowed, in which order, and what the system does in response. Describing it in plain English is ambiguous, and leaves gaps: what happens if the user presses cancel here?
Formal notations describe dialogs precisely. They let us check for problems before building: dead ends with no way out, unreachable states, missing cancel options, and inconsistent behaviour.''',
     T(0, '[h:Dialog]: structure of the user-system conversation: allowed inputs, order, responses', size=32, color='black'),
     T(1, 'Plain English is ambiguous: "what if the user presses Cancel here?"', size=31, color='red'),
     T(3, '[h:Formal notations]: precise; check before building for:', size=32, color='black'),
     *Bul(4, 'dead ends (no way out), unreachable states, missing Cancel, inconsistent behaviour', size=30))
beat(p, '''The syllabus covers three formal notations: finite state machines, state charts, and Petri nets. Let's start with finite state machines.''',
     *Flow(250, 620, ['Finite state machines', 'State charts', 'Petri nets'], w=420, h=80, gap=90, size=28, fill='sky'))

p = page('FSM: ATM Dialog', 30)
SP = {'Idle': (300, 520), 'AskPIN': (620, 360), 'Menu': (980, 360), 'AskAmount': (1340, 360), 'Dispense': (1340, 700), 'Retain': (620, 700)}
def st(n, col='blue', fill=None): x, y = SP[n]; return Ell(x - 105, y - 45, 210, 90, n, col, size=26, fill=fill)
beat(p, '''A finite state machine, or F S M, describes a dialog as a set of states, with transitions between them caused by user inputs. It's drawn as a state transition diagram: circles for states, and arrows labelled with the input that causes the change.
Here's an A T M. It starts in Idle. Insert card takes it to Ask PIN. A correct PIN goes to Menu. Choosing withdraw goes to Ask Amount. Entering an amount goes to Dispense. And taking the cash and card returns to Idle.''',
     T(0, '[h:FSM]: states + transitions caused by user inputs (state transition diagram)', size=33, color='black'),
     st('Idle', 'red'), st('AskPIN'), st('Menu'), st('AskAmount'), st('Dispense'),
     Arr(370, 490, 520, 400, 'black', 'insert card', ly=-14), Arr(725, 360, 875, 360, 'black', 'correct PIN', ly=-16),
     Arr(1085, 360, 1235, 360, 'black', 'withdraw', ly=-16), Arr(1340, 405, 1340, 655, 'black', 'enter amount', lx=110, ly=0),
     Arr(1235, 715, 400, 545, 'black', 'take cash + card', ly=36, curve=-.08),
     Ell(585, 262, 70, 64, None, 'green'), Arr(648, 300, 640, 318, 'green'), T(0, 'wrong PIN (< 3)', x=670, y=280, size=26, color='green'))
beat(p, '''A wrong PIN loops back to Ask PIN. After three wrong PINs, the machine goes to Retain card, and back to Idle. The input sequence: insert card, wrong PIN, correct PIN, withdraw, enter amount, take cash: passes through Idle, Ask PIN, Ask PIN, Menu, Ask Amount, Dispense, and Idle.''',
     st('Retain', 'red'), Arr(620, 405, 620, 655, 'red', '3rd wrong PIN', lx=-120, ly=0), Arr(540, 700, 330, 565, 'red', 'card kept', ly=30),
     T(14, 'Input run: Idle -> AskPIN -> AskPIN -> Menu -> AskAmount -> Dispense -> Idle', size=30, color='black'))

p = page('FSM: Transition Table and Limits', 30)
beat(p, '''The same F S M can be written as a state transition table: one row for each state and input, giving the next state. Tables are easy to check: any blank, a state with no transition for some input, shows a gap in the design.''',
     Tab(180, 236, [300, 380, 300], 52, [['State', 'Input', 'Next state'], ['Idle', 'insert card', 'AskPIN'], ['AskPIN', 'correct PIN', 'Menu'],
                                         ['AskPIN', 'wrong PIN (< 3)', 'AskPIN'], ['AskPIN', 'wrong PIN (3rd)', 'Retain'], ['Menu', 'withdraw', 'AskAmount'],
                                         ['AskAmount', 'enter amount', 'Dispense'], ['Dispense', 'take cash + card', 'Idle'], ['Retain', '(timeout)', 'Idle']], color='blue', size=28))
beat(p, '''F S Ms are simple and easy to understand, and every possible state is visible. But they have two big problems. First, adding cancel to every state needs an arrow from every state back to Idle: the diagram fills with arrows. Second, independent features multiply the states. A text editor with bold and italic on or off needs two times two, four states. With ten such toggles, two to the ten: one thousand and twenty-four states. This is called state explosion.''',
     T(0, '[r:Problem 1]: "Cancel" from every', x=1220, y=L(1), size=26, color='black'),
     T(0, 'state = an arrow from each state', x=1220, y=L(2), size=26, color='black'),
     T(0, '[r:Problem 2]: n independent toggles', x=1220, y=L(4), size=26, color='black'),
     T(0, 'need 2ⁿ states (n = 10: 1024)', x=1220, y=L(5), size=26, color='black'),
     T(0, '= [h:state explosion]', x=1220, y=L(6), size=28, color='black'),
     T(0, 'Fix: [h:state charts] (next chapter)', x=1220, y=L(8), size=28, color='green'),
     Stamp(1450, L(10), 'LIMITS', rot=-6))

# ===================================================================================== CH 31: STATE CHARTS
p = chapter(31)

p = page('State Charts: Hierarchy', 31)
beat(p, '''State charts were introduced by David Harel in 1987, to fix the problems of F S Ms. They add three features: hierarchy, concurrency, and history.
Hierarchy: states can contain sub-states. A superstate groups related states, and one arrow from the superstate applies to all its sub-states.''',
     T(0, '[h:State charts] (David Harel, 1987) = FSM + [h:hierarchy] + [h:concurrency] + [h:history]', size=33, color='black'))
beat(p, '''For the A T M: put Ask PIN, Menu, Ask Amount and Dispense inside one superstate called In session. Now a single cancel arrow from the In session box back to Idle replaces four separate cancel arrows. The diagram stays clean however many states we add.''',
     Box(560, 330, 1100, 300, None, 'blue'), T(0, 'In session', x=580, y=320, size=30, font='bold', color='blue'),
     *[Ell(600 + 265 * k, 430, 220, 90, s, 'blue', size=24) for k, s in enumerate(['AskPIN', 'Menu', 'AskAmount', 'Dispense'])],
     *[Arr(822 + 265 * k, 475, 862 + 265 * k, 475, 'black') for k in range(3)],
     Ell(200, 430, 200, 90, 'Idle', 'red', size=26), Arr(400, 465, 596, 465, 'black', 'insert card', ly=-16),
     Arr(560, 600, 330, 525, 'red'), T(0, 'Cancel: ONE arrow for all 4 states', x=200, y=660, size=28, color='red'),
     T(10, 'One arrow from the superstate = cancel from [h:every] sub-state', size=32, color='green'))

p = page('State Charts: Concurrency and History', 31)
beat(p, '''Concurrency: a state can be split into independent regions, shown with a dashed line, that run at the same time. A text editor's style has two regions: bold on or off, and italic on or off. Each region has just two states, so four states in total, instead of the four combinations.
With n toggles, an F S M needs two to the n states, but a state chart needs only two n. For ten toggles: one thousand and twenty-four, versus twenty.''',
     Box(220, 260, 900, 260, None, 'blue'), T(0, 'Text style', x=240, y=250, size=28, font='bold', color='blue'),
     *[Ln([(670, 270 + 20 * k), (670, 280 + 20 * k)], 'grey', 3) for k in range(12)],
     Ell(260, 300, 170, 70, 'Bold off', 'blue', size=22), Ell(460, 300, 170, 70, 'Bold on', 'blue', size=22),
     Ell(710, 300, 180, 70, 'Italic off', 'blue', size=22), Ell(910, 300, 180, 70, 'Italic on', 'blue', size=22),
     Arr(430, 330, 460, 330, 'black'), Arr(890, 330, 910, 330, 'black'),
     T(0, 'B', x=440, y=310, size=22, color='red'), T(0, 'I', x=895, y=310, size=22, color='red'),
     Tab(1180, 260, [140, 200, 200], 50, [['n', 'FSM: 2ⁿ', 'chart: 2n']] + [[n, 2 ** n, 2 * n] for n in (2, 3, 4, 10)], color='blue', size=28, fills={(4, 1): 'pink', (4, 2): 'green'}))
beat(p, '''History: a special state marked H in a circle remembers the last sub-state that was active. When we come back into the superstate, we return to where we were, instead of starting again. For example, if a phone call interrupts a music app, the music resumes at the same song.''',
     Ell(260, 640, 60, 60, 'H', 'black', size=30), T(0, '= history state: re-enter the superstate at the [h:last active] sub-state', x=350, y=682, size=30, color='black'),
     T(12, 'e.g. a call interrupts music; afterwards the music app resumes the same song', size=30, color='blue'))
beat(p, '''So state charts keep everything good about F S Ms, but scale to real interfaces. They're used in U M L, where they're called state machine diagrams.''',
     T(14, 'State charts are used in [h:UML] (state machine diagrams)', size=32, color='green'),
     Stamp(1500, L(13), 'MOST ASKED', rot=-6))

# ===================================================================================== CH 32: PETRI NETS
p = chapter(32, 'Chapter thirty-two. Classical Petri nets in dialog design.')

p = page('Petri Nets: The Basics', 32)
beat(p, '''Petri nets were invented by Carl Adam Petri in 1962. They're especially good at showing concurrency and synchronisation, things that happen in parallel and must wait for each other. A Petri net has four parts. Places, drawn as circles, are conditions or states. Transitions, drawn as bars, are events or actions. Arcs connect places to transitions and transitions to places. And tokens, drawn as dots in places, show which conditions are currently true.''',
     T(0, 'Petri nets (Carl Adam Petri, 1962): great for [h:concurrency] and [h:synchronisation]', size=33, color='black'),
     Ell(300, 380, 90, 90, None, 'blue'), Ell(333, 413, 24, 24, None, 'black', fill='#1f2937'), T(0, 'place + token', x=270, y=520, size=28, color='blue'),
     Box(660, 370, 24, 110, None, 'black', fill='#1f2937'), T(0, 'transition', x=600, y=520, size=28, color='black'),
     Arr(400, 425, 650, 425, 'black'), Arr(694, 425, 930, 425, 'black'), Ell(940, 380, 90, 90, None, 'blue'), T(0, 'arc', x=500, y=410, size=26, color='grey'))
beat(p, '''The firing rule: a transition is enabled when every one of its input places has at least one token. When it fires, it removes one token from each input place, and adds one token to each output place. The distribution of tokens over the places is called the marking, the state of the net.
Classical Petri nets use plain, identical tokens. Extensions like coloured Petri nets give tokens data.''',
     Box(180, L(9) - 10, 1500, 140, None, 'red', fill='pink'),
     T(9, '[k:Enabled]: every input place has ≥ 1 token.   [k:Fire]: remove 1 token from each input,', x=210, y=L(9) + 30, size=31, color='black'),
     T(10, 'add 1 token to each output.   [k:Marking] = tokens in every place (the state of the net)', x=210, y=L(10) + 30, size=31, color='black'),
     T(13, 'Classical Petri nets: plain identical tokens (coloured Petri nets add data)', size=29, color='blue'))

p = page('Petri Net Example: Login Form', 32)
pr = petri_run(PN_P, PN_T, PN_M0, ['EnterPwd', 'EnterName', 'Submit'])
PP = {'NameEmpty': (260, 330), 'PwdEmpty': (260, 610), 'NameFilled': (800, 330), 'PwdFilled': (800, 610), 'LoggedIn': (1400, 470)}
TP = {'EnterName': (530, 330), 'EnterPwd': (530, 610), 'Submit': (1100, 470)}
def place(n, tokens):
    x, y = PP[n]
    return [Ell(x - 45, y - 45, 90, 90, None, 'blue'), T(0, n, x=x - 70, y=y + 80, size=24, color='blue')] + ([Ell(x - 12, y - 12, 24, 24, None, 'black', fill='#1f2937')] if tokens else [])
def trans(n, col='black'):
    x, y = TP[n]; return [Box(x - 10, y - 50, 20, 100, None, col, fill='#1f2937'), T(0, n, x=x - 60, y=y - 64, size=24, color=col)]
ARCS = [Arr(305, 330, 516, 330, 'black'), Arr(544, 330, 755, 330, 'black'), Arr(305, 610, 516, 610, 'black'), Arr(544, 610, 755, 610, 'black'),
        Arr(845, 345, 1086, 455, 'black'), Arr(845, 595, 1086, 485, 'black'), Arr(1114, 470, 1355, 470, 'black')]
beat(p, '''Example: a login form. The user must fill in the name and the password, in any order, and only then can they submit. Places: name empty, password empty, name filled, password filled, and logged in. Transitions: enter name, enter password, and submit.
At the start, the marking is one, one, zero, zero, zero: one token in name empty and one in password empty. Both enter name and enter password are enabled: they can happen in any order, which is concurrency.''',
     *place('NameEmpty', 1), *place('PwdEmpty', 1), *place('NameFilled', 0), *place('PwdFilled', 0), *place('LoggedIn', 0),
     *trans('EnterName', 'green'), *trans('EnterPwd', 'green'), *trans('Submit'), *ARCS,
     T(0, 'M0 = (1, 1, 0, 0, 0)', x=1250, y=300, size=30, font='bold', color='red'))
beat(p, '''Say the user enters the password first. The token moves from password empty to password filled. Then the name: the token moves from name empty to name filled. Now submit is enabled, because both of its input places, name filled and password filled, have tokens. That's synchronisation: submit waits for both. Firing it takes both tokens and puts one in logged in.''',
     Tab(180, 730, [380, 360, 400, 360], 42, [['Fired', 'Marking', 'Enabled next', '']] +
         [[('start' if k == 0 else pr[k - 1][2]), str(m), ', '.join(en) if en else 'none', 'done' if not en else ''] for k, (m, en, t) in enumerate(pr)], color='blue', size=25))
beat(p, '''An F S M would need separate states for every combination of filled and empty fields. The Petri net shows the two independent fields, and the waiting for both, directly. That's why Petri nets are used for multimodal and parallel dialogs, like speaking and pointing at the same time.''',
     T(14, 'FSM: a state for every combination  ·  Petri net: independence + waiting shown directly', size=28, color='green'),
     Stamp(1560, 650, 'NUMERICAL', rot=-6))

p = page('FSM vs State Charts vs Petri Nets', 32)
beat(p, '''A final comparison of the three dialog notations. F S Ms are the simplest and easiest to read, but suffer state explosion and can't show concurrency well. State charts add hierarchy, concurrency and history, so they scale to real interfaces. Petri nets are the best for concurrency and synchronisation, and can be analysed mathematically, but large nets are hard to read.''',
     Tab(180, 236, [360, 400, 400, 440], 64, [['', 'FSM', 'State chart', 'Petri net'], ['Notation', 'states + arrows', 'nested states + regions', 'places, transitions, tokens'],
                                             ['Concurrency', 'poor (2ⁿ states)', 'good (regions)', 'best (tokens)'], ['Scales to big UIs', 'no', 'yes (hierarchy)', 'hard to read'],
                                             ['Analysis', 'simple', 'tool support', 'mathematical'], ['Best for', 'small, simple dialogs', 'complex UIs, UML', 'parallel, multimodal dialogs']],
         color='blue', size=29),
     Stamp(1500, L(12), 'COMPARE TABLE', rot=-6))
