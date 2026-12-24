# ===================================================================================== STEP 8: SHOW IT TO THE WORLD
chapter(8, 'Step eight. Show it to the world.')

p = page('Turn It Into a Strong Resume Line', 8)
beat(p, '''A great project that nobody sees, doesn't help your career. So first, write a strong resume line. Use this formula: what you built, who it's for, which tech you used, and one real result. Then add the live link.''',
     Box(180, L(0) - 40, 1560, 90, None, 'red', fill='pink'),
     T(0, 'Built [WHAT] for [WHO] using [TECH]; [ONE REAL RESULT]  +  live link', x=210, size=34, font='bold', color='red'))
beat(p, '''Like this. Attendance Planner. A web app that tells students exactly how many classes they can miss, or must attend, to stay above seventy-five percent. Maths verified on more than twenty-five thousand test cases. Plus the live link, and the GitHub link. That's a line an interviewer wants to ask you about.''',
     Box(180, L(3) - 40, 1560, 200, None, 'blue', fill='sky'),
     T(3, 'Attendance Planner | HTML, CSS, JavaScript | live on Vercel', x=210, size=34, font='bold', color='black'),
     T(4, 'Web app that tells students how many classes they can miss or must attend to stay', x=210, size=29, color='blue'),
     T(5, 'above 75%; maths verified on 25,000+ test cases.   ' + LIVE, x=210, size=29, color='blue'))
beat(p, '''Compare that with: made a to-do list using HTML. Which one would you call for an interview?''',
     T(8, 'vs.  "Made a to-do list using HTML."', size=34, color='grey'),
     T(9, 'Which one gets the interview call?', size=36, font='bold', color='red'),
     Stamp(1500, 110, 'RESUME', rot=-6))

p = page('Real Users, Then Version 2', 8)
beat(p, '''Next, get real users. Share the link in your class WhatsApp group. Post a short demo on LinkedIn: the problem, a screen recording, and the link. And ask people one question: what's missing?''',
     *Flow(180, L(0) - 20, ['share in class group', 'LinkedIn: problem + demo + link', 'ask: "what\'s missing?"'], w=480, h=80, gap=60, color='green', size=28, fill='green'))
beat(p, '''Their answers become version two. For our app, version two could add holidays to the plan, a reminder before each class, or even AI: take a photo of your timetable, and it fills in your subjects for you. That's how a small project grows into a strong one.''',
     S(3, 'Version 2 ideas from real users:', color='black'),
     *Bul(4, 'holidays and exam days in the plan'), *Bul(5, 'a reminder before each class'),
     *Bul(6, 'AI: photo of your timetable -> subjects filled in'),
     T(8, 'Small project + real users + updates = a strong project.', size=36, font='bold', color='green'),
     Stamp(1500, 110, 'VERSION 2', rot=-6))

# ===================================================================================== OUTRO
p = page('5 Mistakes to Avoid', 0)
MIST = [('Copying a full YouTube project and calling it yours', 'build your own problem; use tutorials only to learn one skill'),
        ('Starting too big ("an Instagram clone")', 'one job, done well: version 1 in a week'),
        ('No README, no live link', 'README with a screenshot + a link anyone can open'),
        ('Never finishing: tutorial after tutorial', 'ship version 1, then improve it'),
        ('Pushing secret API keys to GitHub', 'keys live in environment variables only')]
beat(p, '''Before we finish, five mistakes to avoid. One: copying a full YouTube project, and calling it yours. Instead, solve your own problem, and use tutorials only to learn one skill at a time. Two: starting too big, like an Instagram clone. Instead: one job, done well, version one in a week.''',
     *[e for i, (m, f) in enumerate(MIST[:2]) for e in (T(2 * i + i // 1 * 0, f'{i + 1}. ' + m, size=34, font='bold', color='red'), T(2 * i + 1, '-> instead: ' + f, x=230, size=32, color='green'))],
     Stamp(1500, 110, 'AVOID', rot=-6))
beat(p, '''Three: no README, and no live link. Always add both. Four: never finishing, jumping from tutorial to tutorial. Ship version one, then improve it. And five: pushing secret API keys to GitHub. Keys belong in environment variables, never in your code.''',
     *[e for i, (m, f) in enumerate(MIST[2:], 2) for e in (T(2 * i, f'{i + 1}. ' + m, size=34, font='bold', color='red'), T(2 * i + 1, '-> instead: ' + f, x=230, size=32, color='green'))])

p = page('10 Project Ideas to Start Today', 0)
beat(p, '''And here are ten ideas to start today. Easy ones: a C G P A calculator with credits, an exam countdown with a revision plan, a hostel mess menu with feedback, and a bill splitter for roommates.''',
     S(0, 'Easy', color='green', size=38),
     *Bul(1, 'CGPA calculator with credits', color='green'), *Bul(2, 'exam countdown + revision plan', color='green'),
     *Bul(3, 'hostel mess menu + feedback', color='green'), *Bul(4, 'bill splitter for roommates', color='green'))
beat(p, '''Medium ones: a lost and found board for your campus, a placement preparation tracker, and a college events finder.''',
     S(6, 'Medium', color='blue', size=38),
     *Bul(7, 'campus lost & found board'), *Bul(8, 'placement preparation tracker'), *Bul(9, 'college events finder'))
beat(p, '''And with AI: turn your notes into a quiz, a resume checker, and a question paper analyser that finds the topics asked again and again.''',
     S(0, 'With AI', x=1000, color='red', size=38),
     *Bul(1, 'notes -> quiz generator', x=1020, color='red'), *Bul(2, 'AI resume checker', x=1020, color='red'),
     *Bul(3, 'question paper analyser:', x=1020, color='red'), T(4, 'finds topics asked again and again', x=1054, size=34, color='red'))
beat(p, '''Pick one problem today. Build version one this week. And put your live link in the comments. I'd love to see what you build. If this helped, like the video, and subscribe to TechVibe twenty-four.''',
     T(11, 'Pick 1 problem today  ->  build version 1 this week  ->  post your live link!', size=34, font='bold', color='black'),
     T(12, 'Like · Subscribe to @TECHVIBE24 · App + code links in the description', size=30, color='blue'),
     T(14, 'Made by P Om Shiva, M.Tech CSE (2nd year), Pondicherry University · Voiceover is AI-generated', size=24, color='grey'))

p = page('Now build yours!', 0, kind='outro')
beat(p, '''Now go and build yours. See you in the next video.''')
