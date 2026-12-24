# ===================================================================================== STEP 1: FIND A REAL PROBLEM
chapter(1, 'Step one. Find a real problem.')

p = page('Where Good Project Ideas Come From', 1)
beat(p, '''Most students start by searching "project ideas" on Google. That's exactly why everyone builds the same projects. Good ideas don't come from a list. They come from problems you can see around you.''',
     S(0, 'Don\'t Google "project ideas". Look around you:'),
     Stamp(1480, 110, 'REAL > COOL', rot=-6))
SRC = [('Your own daily pain', 'What annoys you', 'every week?'), ('Your college', 'notices, timetable,', 'attendance, canteen'),
       ('Friends and family', 'What do they still', 'do on paper?'), ('Boring manual work', 'A sheet someone', 'updates by hand')]
beat(p, '''Look in four places. Your own daily pain: what annoys you every week? Your college: notices, timetables, attendance, the canteen queue. Your friends and family: what do they still do on paper? And any boring manual work, like a sheet that someone updates by hand every day. Each one is a project waiting to be built.''',
     *[e for i, (h, a, b) in enumerate(SRC) for e in (Box(180 + 400 * i, L(2) - 34, 360, 96, h, 'blue', size=30, fill='sky'),
                                                     T(4, a, x=200 + 400 * i, size=28, color='black'), T(5, b, x=200 + 400 * i, size=28, color='black'))])
beat(p, '''Here's a simple habit. For one week, write down every small problem you notice. By the end of the week, you'll have more ideas than you can build.''',
     T(8, 'Habit: for 1 week, write down every small problem you notice.', size=34, font='bold', color='red'),
     T(9, 'By Sunday you will have more ideas than you can build.', size=32, color='blue'))

p = page('The 3-Question Test', 1)
beat(p, '''Before you pick an idea, ask three questions. One: who will use it? If the honest answer is nobody, drop it. Two: what pain does it remove? You should say it in one sentence. Three: can I build version one in a week? If not, it's too big for now.''',
     Tab(180, L(0) - 34, [560, 1000], 70, [['Question', 'Drop the idea if...'], ['1. Who will use it?', 'the honest answer is "nobody"'],
                                         ['2. What pain does it remove?', 'you can\'t say it in one sentence'], ['3. Can I build v1 in a week?', 'no: it is too big for now']],
         color='blue', size=30))
beat(p, '''Our example passes all three. Who? Every college student in India. What pain? Guessing whether you can miss a class, and getting detained for a wrong guess. Can I build it in a week? Yes: the first version took one weekend.''',
     S(6, 'Our idea: "Can I miss tomorrow\'s class?"', color='black'),
     T(7, '1. Who?  Every college student with a 75% attendance rule', size=32, color='green'),
     T(8, '2. Pain?  Guessing, and getting detained for a wrong guess', size=32, color='green'),
     T(9, '3. A week?  Yes: version 1 took one weekend', size=32, color='green'),
     Stamp(1480, 110, 'PASSED', color='green', rot=-6))
beat(p, '''Notice something: a useful small idea beats a fancy idea that nobody needs. When people actually use your project, you have something real to talk about in every interview.''',
     T(11, 'Useful + small  >  fancy + useless', size=38, font='bold', color='red'),
     T(12, 'Real users = real things to talk about in interviews.', size=32, color='blue'))
