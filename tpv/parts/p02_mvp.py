# ===================================================================================== STEP 2: SHRINK IT TO VERSION 1
chapter(2, 'Step two. Shrink it to version one.')

p = page('Must-Have Now vs Later', 2)
beat(p, '''Here's the most common reason student projects fail: they're too big. You plan login, chat, AI and ten screens, and you never finish. So take a page, and make two lists: must-have for version one, and later.''',
     Box(180, L(0) - 40, 760, 80, 'MUST-HAVE (version 1)', 'green', size=34, fill='green'),
     Box(1000, L(0) - 40, 740, 80, 'LATER (version 2+)', 'red', size=34, fill='pink'))
beat(p, '''For our app, the must-have list is short. A list of subjects. Classes attended and classes held. The percentage. A clear answer: how many classes you can miss, or must attend. And the data saved on the phone, so it's still there tomorrow.''',
     *Bul(2, 'list of subjects', x=200, color='green'), *Bul(3, 'classes attended + classes held', x=200, color='green'),
     *Bul(4, 'the percentage', x=200, color='green'), *Bul(5, '"can miss X" or "must attend Y"', x=200, color='green'),
     *Bul(6, 'saved on the phone', x=200, color='green'))
beat(p, '''Everything else goes to later. Login and cloud sync. Importing the timetable. Reminders before each class. And AI that reads a photo of your timetable. All good ideas, but not for version one.''',
     *Bul(2, 'login and cloud sync', x=1020, color='red'), *Bul(3, 'import the timetable', x=1020, color='red'),
     *Bul(4, 'reminders before each class', x=1020, color='red'), *Bul(5, 'AI reads a photo of the timetable', x=1020, color='red'))
beat(p, '''This first small version has a name: an MVP, a minimum viable product. It does one job, and does it well. And remember: a finished small project beats an unfinished big one, every single time.''',
     T(9, 'MVP = Minimum Viable Product: one job, done well.', size=36, font='bold', color='black'),
     T(11, 'A finished small project  >  an unfinished big one.', size=38, font='bold', color='red'),
     Stamp(1500, 110, 'MVP', rot=-6))
