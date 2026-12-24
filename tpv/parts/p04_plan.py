# ===================================================================================== STEP 4: PLAN BEFORE YOU CODE
chapter(4, 'Step four. Plan before you code.')

p = page('Sketch the Screen, List the Data', 4)
SX, SY = 180, L(0) - 30
beat(p, '''Before you write any code, spend thirty minutes with a pen. First, sketch the screen. What does the user see? For us, one card per subject: the subject name, a big percentage, a bar, the answer in words, and two buttons: present, and absent.''',
     Box(SX, SY, 660, 560, None, 'black'),
     T(0, 'DBMS', x=SX + 30, size=34, font='bold', color='black', y=SY + 60),
     T(0, '70.6%', x=SX + 30, size=64, font='bold', color='black', y=SY + 150),
     T(0, '24 of 34 classes', x=SX + 260, size=28, color='grey', y=SY + 146),
     Box(SX + 30, SY + 190, 600, 34, None, 'red', fill='pink'),
     T(0, 'Attend the next 6 classes', x=SX + 30, size=30, color='red', y=SY + 290),
     T(0, 'in a row to get back to 75%.', x=SX + 30, size=30, color='red', y=SY + 330),
     Box(SX + 30, SY + 400, 280, 80, 'Present', 'green', size=32, fill='green'),
     Box(SX + 350, SY + 400, 280, 80, 'Absent', 'red', size=32, fill='pink'),
     T(11, 'paper sketch of one card', x=SX + 150, size=28, color='grey'))
beat(p, '''Second, list the data. Each subject needs only three things: a name, classes attended, and classes held. That's it. The percentage and the answer are calculated, so we never store them.''',
     T(0, 'Data for one subject:', x=960, size=36, font='bold', color='black'),
     *Card(L(1) + 10, ['{', '  name: "DBMS",', '  attended: 24,', '  total: 34', '}'], None, x=960, w=600, size=28, gap=46, fill='sky'),
     T(7, 'Only 3 things are stored.', x=960, size=32, color='green'),
     T(8, '% and the answer are calculated.', x=960, size=32, color='blue'),
     Stamp(1500, 110, 'PEN FIRST', rot=-6))

p = page('Solve the Logic on Paper', 4)
beat(p, '''Third, and most important: solve the logic on paper. Let A be classes attended, and T be classes held. The target is seventy-five percent, which is zero point seven five.''',
     T(0, 'A = classes attended     T = classes held     target = 75% = 0.75', size=34, font='bold', color='black'))
beat(p, '''If you're above the target, how many classes can you miss? Divide A by zero point seven five, and subtract T. Example: thirty out of thirty-six. Thirty divided by zero point seven five is forty. Forty minus thirty-six is four. So you can miss four classes.''',
     S(2, 'Above 75%: how many can I miss?', color='green', size=38),
     T(3, 'can miss = floor( A / 0.75 - T )', size=34, font='mono', color='black'),
     T(4, '30 of 36:   30 / 0.75 = 40,   40 - 36 = 4   ->  miss up to 4 classes', size=32, color='green'))
beat(p, '''If you're below, how many must you attend in a row? Example: twenty-four out of thirty-four. Seventy-five percent of thirty-four is twenty-five point five, so you're short by one point five. Each class you attend closes zero point two five of that gap. One point five divided by zero point two five is six. So attend six classes. Check it: thirty out of forty is exactly seventy-five percent.''',
     S(6, 'Below 75%: how many must I attend?', color='red', size=38),
     T(7, 'must attend = ceil( (0.75 x T - A) / (1 - 0.75) )', size=34, font='mono', color='black'),
     T(8, '24 of 34:   0.75 x 34 = 25.5,   short by 1.5,   1.5 / 0.25 = 6', size=32, color='red'),
     T(9, 'check:  (24 + 6) / (34 + 6) = 30 / 40 = 75%', size=32, color='green'))
beat(p, '''When the logic is clear on paper, the code becomes easy. Most beginners skip this step, and then fight bugs for days.''',
     T(11, 'Clear logic on paper  =  easy code.', size=38, font='bold', color='red'),
     Stamp(1500, 110, 'PAPER FIRST', rot=-6))
