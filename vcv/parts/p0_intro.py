# ===================================================================================== INTRO
p = page('Vibe Coding: Build Real Apps with AI', 0, kind='cover')
beat(p, '''What if you could build a real app, put it live on the internet, and share it with your friends,
without being an expert programmer? That's vibe coding. You describe what you want in plain English, and an AI agent writes the code.''')
beat(p, '''But here's what most videos won't tell you. A lot of vibe-coded apps break, leak user data, or never get finished.
In this one-shot video, you'll learn to do it the right way: plan, prompt, test, secure, and deploy.
Every tool, price and fact in this video is checked for December twenty twenty-six.''')

p = page('The App We Build Together', 0)
beat(p, '''Here's the app we build together in this video. It's called HostelSplit.
After a hostel trip or a mess party, one friend paid for the bus, another for the food, and someone else for the room.
HostelSplit adds it all up and tells everyone who should pay whom.''',
     Img('v_expenses.png', 1080, 200, h=740), Img('v_settle.png', 1490, 200, h=740),
     S(0, 'HostelSplit', color='blue', size=48),
     T(1, 'split trip & mess costs with friends', size=34, color='black'),
     *Bul(3, 'add friends & expenses (split equally)'),
     *Bul(4, 'balances: who gets back, who owes'),
     *Bul(5, '[h:settle up]: at most (friends - 1) payments'))
beat(p, '''Each payment gets a one-tap U P I button. You can share the whole group with one link on WhatsApp,
and it works offline, and you can install it on your phone like a normal app.''',
     *Bul(6, 'one-tap UPI pay buttons'),
     *Bul(7, 'share a group with one link / WhatsApp'),
     *Bul(8, 'works offline, installs like an app'))
beat(p, '''And this is not a toy demo. It has thirty-three automated tests, it was built in eight small steps saved with Git,
and it is live on Vercel right now. The link to the app and its full source code are in the description.''',
     T(10, '33 tests  ·  8 Git commits  ·  live on Vercel', size=34, color='green'),
     T(11, '[h:live link + source code in the description]', size=34, color='black'),
     T(12, 'hostelsplit-phi.vercel.app', size=34, color='blue'),
     Stamp(830, L(13) - 10, 'REAL APP', rot=-6))

p = page('Why This Video Is Different', 0)
beat(p, '''Most vibe coding videos show a quick to-do list app and stop there. That's not how real apps are made.
In this video, you get the complete process, from an idea to a live app, in the same order a professional would do it.''',
     T(0, 'Most videos: a to-do app in 10 minutes, then stop', size=36, color='red'),
     T(1, 'This video: the [h:complete process], idea -> live app', size=36, color='green'))
beat(p, '''Here's what you'll get. All the main tools compared, with real prices. The exact prompts.
A real build with tests and Git. Debugging a real bug. Security, with real incidents where vibe-coded apps went wrong.
Deploying for free. Mobile apps. Pro-level features. And an honest look at what A I still can't do.''',
     Tab(200, 320, [90, 640, 90, 640], 62, [
         ['1', 'All main tools compared + prices', '5', 'Security with real incidents'],
         ['2', 'The exact prompts (free PDF)', '6', 'Free deploy + mobile apps'],
         ['3', 'Real build: tests + Git', '7', 'Pro level: MCP, skills, agents'],
         ['4', 'Debugging a real bug', '8', 'Honest limits + career tips']], color='blue', size=30, hdr=False))
beat(p, '''Everything is in simple words. You don't need to be a coding expert, but by the end, you'll understand what the A I is doing,
so you stay in control. All notes and prompts are in a free P D F, and the link is in the description.''',
     T(10, 'Simple words. You stay [h:in control] of the AI.', size=36, color='black'),
     T(11, 'Free PDF: notes + every prompt -> link in description', size=34, color='blue'),
     Stamp(1520, L(11) - 30, 'FREE PDF', rot=-6))

p = page('Roadmap: 20 Chapters', 0)
beat(p, '''Here's the roadmap. First, the basics: what vibe coding is, how A I agents work, the tools, and the setup.
Then the method: planning, rules for your A I, prompting, and the build loop with Git.''',
     *[T(i, f'{n}. {t}', x=200, size=32, color='blue' if n <= 8 else 'black') for i, (n, t, _, _) in enumerate(CHAPTERS[:10])])
beat(p, '''Then we build the real app, debug it, add backend basics and security, and deploy it.
And finally: mobile apps, pro-level features, costs, the honest truth, careers, and a revision cheat sheet. Let's start.''',
     *[T(i, f'{n}. {t}', x=1040, size=32, color='black' if n <= 14 else 'green') for i, (n, t, _, _) in enumerate(CHAPTERS[10:])],
     T(11, '[h:Basics -> Method -> Real build -> Ship it -> Level up]', x=200, size=34, color='black'))
