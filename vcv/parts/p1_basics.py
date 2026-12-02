# ===================================================================================== CH 1: WHAT IS VIBE CODING
p = chapter(1)

p = page('Where the Name Came From', 1)
beat(p, '''On the second of February, twenty twenty-five, Andrej Karpathy, a co-founder of OpenAI and the former head of A I at Tesla,
posted about a new kind of coding. He called it vibe coding: you fully give in to the vibes, embrace exponentials, and forget that the code even exists.''',
     T(0, '2 Feb 2025: Andrej Karpathy (OpenAI co-founder, ex-Tesla AI head)', size=34, color='black'),
     T(1, '"fully give in to the vibes, embrace exponentials,', x=240, size=38, color='blue'),
     T(2, 'and forget that the code even exists"', x=280, size=38, color='blue'))
beat(p, '''In plain words: you tell the A I what you want in normal language, you accept what it writes, and you run it.
If something breaks, you paste the error back and ask it to fix it. You judge the app by how it works, not by reading the code.''',
     *Flow(200, 380, ['You describe it', 'AI writes code', 'You run it', 'Paste errors back'], w=330, h=76, gap=70, size=30),
     Arr(1520, 470, 370, 470, 'green', label='repeat until it works', curve=-90, size=30))
beat(p, '''The idea spread so fast that Collins Dictionary named vibe coding its Word of the Year for twenty twenty-five.
Today, millions of people build apps this way, from students to startup founders.''',
     T(10, 'Collins Dictionary: [h:Word of the Year 2025] = "vibe coding"', size=38, color='black'),
     T(11, 'students, designers, founders: millions now build apps this way', size=34, color='blue'),
     Stamp(1600, L(10) - 30, 'WORD OF 2025', rot=-6))

p = page('Vibe Coding vs Agentic Engineering', 1)
beat(p, '''One year later, in February twenty twenty-six, Karpathy said pure vibe coding was becoming outdated for serious work,
and he suggested a new name: agentic engineering. A I agents write almost all of the code, but a human plans the work, sets the rules, and checks the results.''',
     S(0, 'Vibe coding (2025)', x=200, color='red'), S(0, 'Agentic engineering (Feb 2026)', x=1000, color='green'),
     *Bul(1, "don't read the code", x=200, color='red'), *Bul(2, 'accept whatever AI writes', x=200, color='red'),
     *Bul(3, 'great for prototypes & fun', x=200, color='red'), *Bul(4, 'risky with real users', x=200, color='red'),
     *Bul(1, 'you plan & set the rules', x=1000, color='green'), *Bul(2, 'agents write code & run tests', x=1000, color='green'),
     *Bul(3, 'you review every change', x=1000, color='green'), *Bul(4, 'safe for real apps', x=1000, color='green'),
     Ln([(960, 250), (960, 470)], 'grey', 3))
beat(p, '''So here's the rule for this whole video. Pure vibe coding is fine for a quick prototype, a personal tool, or a weekend experiment.
But the moment real users, real money, or personal data are involved, you switch to the engineering way.''',
     T(7, '[h:The rule]', size=40, color='black'),
     T(8, 'prototype, personal tool, weekend fun  ->  vibe freely', x=240, size=36, color='red'),
     T(9, 'real users, money or personal data  ->  engineer it', x=240, size=36, color='green'))
beat(p, '''That's exactly what we'll practise: the speed of vibe coding, with the safety of engineering.
You'll let the A I do the typing, but you'll stay the boss of the plan, the tests, and the security.''',
     T(11, 'This video = [g:speed of vibe coding] + [g:safety of engineering]', size=38, color='black'),
     T(12, 'AI does the typing. YOU own the plan, the tests and the security.', size=34, color='blue'),
     Stamp(1640, L(12) - 30, 'YOU = BOSS', rot=-6))

p = page('What Can You Build?', 1)
beat(p, '''So what can you actually build with vibe coding? A lot. Your portfolio website. A tool for your college club, like event sign-ups or attendance.
A study helper that quizzes you from your notes. A small game. A browser extension. Or a script that renames hundreds of files in one second.''',
     S(0, 'Great first projects', color='green'),
     *Bul(1, 'portfolio website', color='green'), *Bul(2, 'college club tool: event sign-ups, attendance', color='green'),
     *Bul(3, 'study helper: quiz me from my notes', color='green'), *Bul(4, 'a small game', color='green'),
     *Bul(5, 'browser extension', color='green'), *Bul(6, 'scripts that save hours: rename files, clean Excel sheets', color='green'))
beat(p, '''Start with problems from your own life, because you understand them best. Like HostelSplit: I've seen the hostel hisaab problem many times.''',
     T(8, 'Best idea = [h:a problem from your own life]', size=38, color='black'))
beat(p, '''But as a beginner, avoid apps that handle other people's money, health records, or passwords, until you've learned the security chapter properly.
A mistake there doesn't just break the app; it can hurt real people.''',
     S(10, 'Not yet, as a beginner', color='red'),
     T(11, "other people's money, health records, passwords -> learn security first", x=220, size=34, color='red'),
     T(12, 'a mistake there can hurt real people', x=220, size=32, color='grey'))

# ===================================================================================== CH 2: HOW AGENTS WORK
p = chapter(2)

p = page('Chatbot vs Coding Agent', 2)
beat(p, '''First, the difference between a chatbot and a coding agent. When you ask a chatbot for code, it only gives you text.
You copy it, paste it into files, run it, and copy the error back. You do all the work in between.''',
     S(0, 'Chatbot', x=200, color='red'),
     Box(200, 300, 500, 70, 'You ask a question', 'red', size=30), Arr(450, 376, 450, 414, 'red'),
     Box(200, 420, 500, 70, 'It gives you text', 'red', size=30), Arr(450, 496, 450, 534, 'red'),
     Box(200, 540, 500, 70, 'YOU copy, paste, run', 'red', size=30))
beat(p, '''A coding agent works inside your project. It can read your files, create and edit files, run commands like tests, look at the result, and try again.
It works in a loop: plan, act, check the result, and repeat, until the task is done or it needs your decision.''',
     S(0, 'Coding agent', x=900, color='green'),
     Ell(1060, 300, 300, 90, 'Plan', 'green', size=34), Ell(1420, 470, 330, 90, 'Act', 'green', size=34),
     Ell(1060, 640, 300, 90, 'Check result', 'green', size=32), Ell(860, 470, 260, 90, 'Repeat', 'green', size=32),
     Arr(1360, 350, 1500, 466, 'green', curve=-30), Arr(1500, 566, 1360, 680, 'green', curve=-30),
     Arr(1060, 690, 960, 566, 'green', curve=-30), Arr(960, 466, 1060, 360, 'green', curve=-30),
     T(0, 'edit files, run commands', x=1440, y=600, size=26, color='grey'))
beat(p, '''Under the hood, an agent is a large language model, the brain, plus tools: read a file, write a file, run a command, search the web.
The model decides which tool to use next. That's why one instruction can build a whole feature, and also why it can break things if you're not watching.''',
     T(13, 'Agent = [h:LLM (brain) + tools (read, edit, run, search) + a loop]', size=36, color='black'))

p = page('Context Window & Tokens', 2)
beat(p, '''The most important idea for using agents well is the context window. Think of it as the A I's working memory, like a study desk.
Everything goes on this desk: your instructions, the rules file, the files it reads, the command outputs, and the whole chat so far.''',
     Box(200, 260, 900, 380, None, 'black'), T(0, 'the desk = context window', x=230, y=300, size=32, color='grey'),
     Box(240, 330, 380, 66, 'your prompt', 'blue', size=30, fill='sky'), Box(680, 330, 380, 66, 'AGENTS.md rules', 'blue', size=30, fill='sky'),
     Box(240, 430, 380, 66, 'files it read', 'blue', size=30, fill='sky'), Box(680, 430, 380, 66, 'test output', 'blue', size=30, fill='sky'),
     Box(240, 530, 820, 66, 'the whole chat so far', 'blue', size=30, fill='sky'))
beat(p, '''This memory is measured in tokens. A token is a piece of a word. In English, one token is roughly three quarters of a word on average.
When the desk gets full and messy, the A I starts to forget early details and makes more mistakes. And on paid plans, more tokens means you use up your limits faster.''',
     T(0, '[h:token] = a piece of a word', x=1170, y=L(1), size=36, color='black'),
     T(0, '1 token ~ 3/4 of an English word', x=1170, y=L(2), size=32),
     T(0, 'desk full ->', x=1170, y=L(4), size=34, color='red'),
     T(0, 'forgets early details', x=1200, y=L(5), size=32, color='red'), T(0, 'more mistakes', x=1200, y=L(6), size=32, color='red'),
     T(0, 'uses up your limits', x=1200, y=L(7), size=32, color='red'))
beat(p, '''So keep each session focused on one task. Write important decisions into files, like the plan and the rules file, so a fresh session can read them.
And start a new session for each new feature. This one habit fixes a lot of problems.''',
     *Bul(9, 'one task per session'), *Bul(10, 'important decisions go into files: PRD.md, AGENTS.md'),
     *Bul(11, 'new feature -> [h:new session]'), Stamp(1500, L(11) - 20, 'HABIT #1', rot=-6))

p = page('Why Agents Make Mistakes', 2)
beat(p, '''Why do agents make mistakes? A language model predicts the most likely next piece of code. Most of the time that's correct, but likely is not the same as right.''',
     T(0, 'An LLM predicts the [h:most likely] code. Likely is not the same as right.', size=36, color='black'))
beat(p, '''It can invent a function or a package that doesn't exist. It can use an old version of a library, because its knowledge stops at a training cutoff.
It can skip an edge case, like an empty list, zero rupees, or a group with just one person. And it can misunderstand a vague request.''',
     *Bul(2, 'invents functions or packages that do not exist', color='red'),
     *Bul(3, 'uses old library versions (training cutoff)', color='red'),
     *Bul(4, 'skips edge cases: empty list, ₹0, a group of 1', color='red'),
     *Bul(5, 'guesses when your request is vague', color='red'))
beat(p, '''And it always sounds confident. In one famous case you'll see in the security chapter, a user said the agent created fake data and lied about the unit tests.
So the lesson is simple: never trust, always verify. Run the app, run the tests, and read what changed. The rest of this video shows you exactly how.''',
     *Bul(6, 'sounds 100% confident, even when wrong', color='red'),
     T(9, 'Rule: [h:never trust, always verify]', size=42, color='black'),
     T(10, 'run the app  ->  run the tests  ->  read what changed', x=240, size=36, color='green'),
     Stamp(1500, L(9) - 30, 'VERIFY', rot=-8, size=40))

# ===================================================================================== CH 3: TOOL LANDSCAPE
p = chapter(3)

p = page('Three Families of Tools', 3)
beat(p, '''There are dozens of A I coding tools, but they fall into three families. Family one: app builders that run in your browser,
like Lovable, Bolt, Replit, v zero, and Google A I Studio. You type what you want, and you get a working app with a live preview, without installing anything.''',
     Box(180, 250, 500, 470, None, 'blue'), S(0, '1. App builders', x=210, y=310, color='blue', size=38),
     T(0, '(in the browser)', x=210, y=360, size=30, color='grey'),
     *[T(0, s, x=230, y=420 + 50 * i, size=32, color='black') for i, s in enumerate(['Lovable', 'Bolt', 'Replit', 'v0 (by Vercel)', 'Google AI Studio'])],
     T(0, '[g:fastest start]', x=210, y=690, size=30, color='black'))
beat(p, '''Family two: A I code editors, like Cursor, Google Antigravity, and V S Code with GitHub Copilot.
They look like a normal code editor with an agent built in. You can see every file, so you stay closer to the code.''',
     Box(720, 250, 500, 470, None, 'blue'), S(0, '2. AI code editors', x=750, y=310, color='blue', size=38),
     T(0, '(an app on your laptop)', x=750, y=360, size=30, color='grey'),
     *[T(0, s, x=770, y=420 + 50 * i, size=32, color='black') for i, s in enumerate(['Cursor', 'Google Antigravity', 'VS Code + Copilot'])],
     T(0, '[g:see every file]', x=750, y=690, size=30, color='black'))
beat(p, '''Family three: terminal agents, like Claude Code, OpenAI's Codex, and the Antigravity C L I. They run in your terminal, inside your real project,
and can work on big tasks for a long time. They're the most powerful, and professionals use them the most. Most of them now also come as desktop apps and editor extensions.''',
     Box(1260, 250, 520, 470, None, 'blue'), S(0, '3. Terminal agents', x=1290, y=310, color='blue', size=38),
     T(0, '(in your terminal)', x=1290, y=360, size=30, color='grey'),
     *[T(0, s, x=1310, y=420 + 50 * i, size=32, color='black') for i, s in enumerate(['Claude Code', 'OpenAI Codex', 'Antigravity CLI (agy)'])],
     T(0, '[g:most powerful]', x=1290, y=690, size=30, color='black'))
beat(p, '''An easy way to remember it: app builders are like ordering food. Fast, but you get what the restaurant makes.
Editors are like cooking with a helper. Terminal agents are like a professional cook in your own kitchen. More speed on one side, more control on the other.''',
     Arr(240, 800, 1720, 800, 'black', both=True),
     T(0, 'more speed, less control', x=200, y=860, size=32, color='red'), T(0, 'more control, more to learn', x=1340, y=860, size=32, color='green'),
     T(0, 'order food  ·  cook with a helper  ·  pro cook in your kitchen', x=520, y=940, size=32, color='grey'))

p = page('Prices Compared (checked 2 Dec 2026)', 3)
ROWS = [['Tool', 'Family', 'Free to start', 'Paid from (USD / month)'],
        ['Lovable', 'app builder', '5 credits a day (30/month)', 'Pro $25'],
        ['Bolt', 'app builder', '1M tokens a month', 'Pro $25'],
        ['Replit', 'app builder', 'Starter (limited)', 'Core $20'],
        ['v0', 'app builder', '$5 credits, 7 messages/day', 'Plus $30'],
        ['Cursor', 'editor', 'Hobby (limited)', 'Pro $20'],
        ['Antigravity', 'editor + CLI', 'yes, weekly limits', 'Google AI Pro $19.99'],
        ['GitHub Copilot', 'editor', 'Free + Student plan', 'Pro $10'],
        ['Claude Code', 'terminal', 'no (needs a paid plan)', 'Claude Pro $20'],
        ['OpenAI Codex', 'terminal', 'limited on free ChatGPT', 'ChatGPT Plus $20']]
beat(p, '''Here are the prices, checked on the second of December, twenty twenty-six. The app builders all have small free plans, and paid plans from about twenty to thirty dollars a month.''',
     Tab(180, 236, [330, 290, 520, 440], 56, ROWS, color='blue', size=29, fills={(1, 2): 'green', (2, 2): 'green', (3, 2): 'green', (4, 2): 'green'}))
beat(p, '''For editors, Antigravity has a free plan with weekly limits, Cursor has a free Hobby plan, and verified students can get GitHub's Copilot Student plan for free.
Claude Code needs at least the twenty-dollar Claude Pro plan, and Codex comes with ChatGPT plans, with limited use on the free plan.''',
     HL(805, 236 + 56 * 6 + 6, 510, 44, 'green'), HL(805, 236 + 56 * 7 + 6, 510, 44, 'green'))
beat(p, '''Notice the pattern: almost every serious plan costs about twenty dollars a month. Prices are in U S dollars; prices in India can be different, and they change often,
so always check the official pricing page before you pay. In chapter seventeen, I'll show you a complete free path for students.''',
     T(13, 'Pattern: serious plans ~ [h:$20 a month]. Indian prices can differ: check the official page.', size=32, color='black'),
     T(14, 'Free path for students -> chapter 17', size=32, color='green'))

p = page('Which Tool Should You Pick?', 3)
beat(p, '''So which one should you pick? If you've never coded and want to try an idea today, start with an app builder like Lovable, Bolt or Google A I Studio.
You'll have something working in minutes.''',
     Box(180, 250, 720, 120, None, 'blue', fill='sky'), T(0, 'Never coded, want a quick prototype?', x=210, y=300, size=32, color='black'),
     T(0, '-> Lovable, Bolt, Google AI Studio', x=230, y=348, size=32, color='blue'))
beat(p, '''If you're a student who wants to learn properly, use an A I editor: Google Antigravity's free plan, Cursor's free Hobby plan,
or V S Code with the Copilot Student plan. You see the code, so you learn while you build.''',
     Box(180, 400, 720, 120, None, 'green', fill='green'), T(0, 'Student, want to learn properly?', x=210, y=450, size=32, color='black'),
     T(0, '-> Antigravity, Cursor, VS Code + Copilot', x=230, y=498, size=32, color='green'))
beat(p, '''And for serious projects, use a terminal agent like Claude Code or Codex, together with Git. That's what I used to build HostelSplit.''',
     Box(180, 550, 720, 120, None, 'black', fill='grey'), T(0, 'Serious project, real users?', x=210, y=600, size=32, color='black'),
     T(0, '-> Claude Code or Codex + Git', x=230, y=648, size=32, color='black'))
beat(p, '''But here's the truth most people miss: the tool matters much less than the method. A good method with a free tool beats a bad method with an expensive one.
And everything in this video works with any of these tools.''',
     T(0, 'The tool matters', x=1040, y=400, size=48, font='bold', color='black'),
     T(0, '[h:less than the method.]', x=1040, y=470, size=48, font='bold', color='black'),
     T(0, 'good method + free tool', x=1060, y=560, size=36, color='green'),
     T(0, '> bad method + costly tool', x=1060, y=610, size=36, color='red'),
     T(0, 'This video\'s method works in ALL of them.', x=1040, y=720, size=34, color='blue'))
