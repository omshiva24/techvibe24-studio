# ===================================================================================== INTRO
p = page('How to Make Tech Projects', 0, kind='cover')
beat(p, '''Most student projects are a to-do list, or a weather app, copied from a YouTube video. Recruiters have seen thousands of them, and they skip them in seconds. In this video, I'll give you a simple eight-step method to make tech projects that people actually use, and that make your resume stand out.''')
beat(p, '''And I won't just talk. To prove that this method works, I used it to build a brand-new app, from the first idea to a live website. You'll see every step on that real project. Let's go.''')

p = page('The App I Built With This Method', 0)
beat(p, '''Here's the app. It's called Attendance Planner. Most colleges in India need seventy-five percent attendance, and every student keeps asking the same question: can I miss tomorrow's class? This app gives the exact answer, for every subject.''',
     ImgW(180, 250, 1000, 'app_sample.png'),
     T(0, 'Attendance Planner', x=1250, size=40, font='bold', color='black'),
     T(1, '"Can I miss tomorrow\'s class?"', x=1250, size=32, color='blue'),
     T(2, 'The exact answer, for every subject.', x=1250, size=30, color='blue'))
beat(p, '''You tap present or absent after each class. Green means safe, and it tells you how many classes you can miss. Amber means you're right on the line. And red means danger: it tells you how many classes you must attend in a row, to get back to seventy-five.''',
     T(4, 'green = safe: "you can miss 4"', x=1250, size=30, font='bold', color='green'),
     T(5, 'amber = right on the line', x=1250, size=30, font='bold', color='black'),
     T(6, 'red = danger: "attend the next 6"', x=1250, size=30, font='bold', color='red'))
beat(p, '''It's free, it works on any phone, there's nothing to install, and it's live on the internet right now. The link is in the description.''',
     T(8, 'free · any phone · no install', x=1250, size=30, color='blue'),
     T(10, LIVE, x=1250, size=27, font='bold', color='red'),
     Stamp(1500, 120, 'LIVE NOW', rot=-6))

p = page('The 8-Step Method', 0)
STEPS8 = ['1. Find a real problem', '2. Shrink it to version 1', '3. Pick the simplest tech', '4. Plan before you code',
          '5. Build in small pieces', '6. Test like a user', '7. Put it online', '8. Show it to the world']
beat(p, '''Here's the whole method. One: find a real problem. Two: shrink it to version one. Three: pick the simplest tech. Four: plan before you code.''',
     *[Box(180, 236 + 170 * i, 740, 110, STEPS8[i], 'blue', size=36, fill='sky') for i in range(4)])
beat(p, '''Five: build in small pieces. Six: test like a user. Seven: put it online. And eight: show it to the world. Let's go through them one by one, on our real app.''',
     *[Box(1000, 236 + 170 * i, 740, 110, STEPS8[4 + i], 'green', size=36, fill='green') for i in range(4)],
     Stamp(1500, 110, '8 STEPS', rot=-6))
