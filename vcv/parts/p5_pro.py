# ===================================================================================== CH 16: MCP, SKILLS, SUB-AGENTS
p = chapter(16)

p = page('MCP: Connect AI to Your Tools', 16)
beat(p, '''Now some pro-level features. M C P, the Model Context Protocol, is an open standard that lets an A I agent connect to other tools and data:
GitHub, your database, a browser, Figma, or Vercel. Think of it like a U S B C port for A I: one standard plug, many devices.''',
     Ell(760, 420, 400, 130, 'AI agent', 'blue', size=40, fill='sky'),
     *[Box(x, y, 260, 70, s, 'green', size=30) for x, y, s in [(240, 260, 'GitHub'), (240, 470, 'Database'), (240, 680, 'Browser'),
                                                              (1420, 260, 'Vercel'), (1420, 470, 'Figma'), (1420, 680, 'Docs')]],
     *[Arr(a, b, c, d, 'black') for a, b, c, d in [(510, 300, 770, 450), (510, 505, 750, 485), (510, 710, 770, 525),
                                                   (1410, 300, 1150, 450), (1410, 505, 1170, 485), (1410, 710, 1150, 525)]],
     T(0, 'MCP = [h:USB-C port for AI]', x=760, y=620, size=34, color='black'))
beat(p, '''Anthropic released M C P in November twenty twenty-four. In December twenty twenty-five, it moved to the Linux Foundation's Agentic A I Foundation,
and there are now more than ten thousand public M C P servers. I used the Vercel M C P server myself while making this project.''',
     T(11, 'Anthropic, Nov 2024 -> Linux Foundation (AAIF), Dec 2025 · 10,000+ public MCP servers', size=30, color='black'))
beat(p, '''But be careful. An M C P server can read and change real things. Only connect servers from trusted sources, give them the smallest permissions possible,
and watch out for prompt injection: text hidden inside a web page or a file that tries to give your agent new instructions.''',
     T(12, '[r:Careful:] trusted servers only  ·  smallest permissions  ·  watch for prompt injection', size=30, color='black'),
     T(13, 'prompt injection = hidden text in a page or file that tries to give your agent orders', size=28, color='grey'))

p = page('Skills, Commands & Sub-agents', 16)
beat(p, '''Skills are folders of instructions that teach an agent how to do one job well, like making a P D F, or following your college's report format.
The agent loads a skill only when it needs it, so it doesn't fill up the desk. Custom slash commands are saved prompts you run with one word.''',
     S(0, 'Skills', color='blue'), T(0, '= folders of instructions for one job (loaded only when needed)', x=360, y=L(0), size=32),
     S(1, 'Slash commands', color='blue'), T(0, '= saved prompts, e.g. /review or /test', x=560, y=L(1), size=32))
beat(p, '''Sub-agents are helpers with their own fresh context. The main agent can send one to search the whole project, or to review a change,
and it gets back only a short summary. That keeps the main desk clean.''',
     S(3, 'Sub-agents', color='blue'),
     Box(200, 430, 380, 80, 'Main agent', 'blue', size=32, fill='sky'),
     Arr(590, 470, 820, 420, 'black', label='search', size=26), Arr(590, 470, 820, 540, 'black', label='review', size=26),
     Box(830, 380, 400, 76, 'Helper 1 (fresh desk)', 'green', size=28), Box(830, 500, 400, 76, 'Helper 2 (fresh desk)', 'green', size=28),
     T(0, '-> sends back a short summary only', x=1260, y=500, size=30, color='green'))
beat(p, '''And with Git worktrees, you can run two agents at the same time, on two separate copies of your project.
For example, one fixes a bug while another builds a feature, without stepping on each other.''',
     S(10, 'Git worktrees', color='blue'),
     Code(L(11), ['git worktree add ../hostelsplit-bugfix -b bugfix    # a second working copy'], w=1400, size=27),
     T(14, 'agent 1 fixes a bug  ·  agent 2 builds a feature  ·  no clashes', size=32, color='green'))

p = page('Context Management Like a Pro', 16)
beat(p, '''Let's finish the pro section with context management, because this is what separates beginners from pros.
Start a new session for every task. Use plan mode first, where the agent can read and plan but not change anything.''',
     *Bul(0, 'new session for every task (clean desk)'),
     *Bul(1, '[h:plan mode] first: read and plan, no changes yet'))
beat(p, '''Keep notes in files, not in the chat: the P R D, AGENTS dot M D, a plan file, and the bug log. When a session gets long, ask the agent to summarise it into a file,
then start fresh with that summary.''',
     *Bul(2, 'notes live in files: PRD.md, AGENTS.md, PLAN.md, BUG-LOG.md'),
     *Bul(3, 'long session? "Summarise this into PLAN.md" -> start fresh'))
beat(p, '''Pick the right model for the job: a fast, cheap one for simple edits, and the strongest one for hard design or debugging.
And keep permissions tight: the agent should ask before deleting files, installing packages, or running anything risky.''',
     *Bul(4, 'fast, cheap model for simple edits; strongest model for hard problems'),
     *Bul(5, 'tight permissions: ask before deleting, installing or risky commands'),
     T(8, 'Pros manage the [h:context], not just the prompt.', size=44, font='bold', color='black'))

# ===================================================================================== CH 17: COSTS
p = chapter(17)

p = page('The ₹0 Student Stack', 17)
beat(p, '''Now money. Good news first: as a student, you can build and launch a real app for zero rupees. Here's the free stack, checked in December twenty twenty-six.''',
     Tab(180, 236, [440, 1100], 62, [['You need', 'Free option'],
                                    ['AI coding agent', 'Antigravity (free, weekly limits) or Cursor Hobby'],
                                    ['if you are a student', 'GitHub Copilot Student: unlimited completions + 200 AI credits/month'],
                                    ['code editor', 'VS Code'],
                                    ['code online', 'GitHub (free)'],
                                    ['website hosting', 'Vercel Hobby (personal, non-commercial)'],
                                    ['database + login', 'Supabase free plan (2 projects)'],
                                    ['quick prototypes', 'Lovable (5 credits/day), Bolt, Google AI Studio'],
                                    ['TOTAL', '₹0']], color='blue', size=29, colors={(8, 1): 'green'}, fills={(8, 1): 'yellow'}))
beat(p, '''For the Copilot Student plan, verify yourself as a student through GitHub Education, using your college email or I D card.
The same programme gives you the GitHub Student Developer Pack, with many other free tools.''',
     T(12, 'Copilot Student: verify at [h:education.github.com] with your college email or ID', size=32, color='black'),
     T(13, 'bonus: the GitHub Student Developer Pack (many free tools)', size=32))

p = page('Paid Plans & Saving Credits', 17)
beat(p, '''If you want more power, the standard is about twenty dollars a month: Claude Pro for Claude Code, ChatGPT Plus for Codex, Cursor Pro,
or Google A I Pro at nineteen ninety-nine. Heavy users pay one hundred to two hundred dollars. Indian prices can be different, so check the official page.''',
     Tab(180, 236, [520, 560], 60, [['Plan (USD / month)', 'Gives you'], ['Claude Pro $20', 'Claude Code'], ['ChatGPT Plus $20', 'Codex'],
                                    ['Cursor Pro $20', 'Cursor agent'], ['Google AI Pro $19.99', 'more Antigravity'], ['$100 - $200 plans', 'heavy daily use']],
         color='blue', size=30))
beat(p, '''And here's how to make your credits last. One task per session. Ask for a plan first, because planning is cheap and rewriting is expensive.
Use a faster model for easy edits. Stop the agent the moment it goes in circles. And set a spending limit, so there are no surprise bills.''',
     S(0, 'Make credits last', x=1320, y=L(0) + 10, color='green', size=38),
     *[T(0, s, x=1320, y=L(1 + i) + 10, size=30, color='green') for i, s in enumerate(
         ['one task per session', 'plan first (cheap)', 'fast model for easy edits', 'stop it when it loops', 'set a spending limit'])])
beat(p, '''My honest advice: learn one tool deeply before paying for many. Most students only need the free path, or one twenty-dollar plan.''',
     T(12, 'Honest advice: [h:one tool, learned deeply] > five tools, used badly', size=36, color='black'))

# ===================================================================================== CH 18: HONEST TRUTH
p = chapter(18)

p = page('The METR Study', 18)
beat(p, '''Now the honest truth. In July twenty twenty-five, a research group called METR ran a careful experiment. Sixteen experienced open-source developers
did two hundred and forty-six real tasks in their own big projects, some with A I tools and some without. The result surprised everyone: with A I, they were nineteen percent slower.''',
     T(0, 'METR, July 2025: 16 experienced developers, 246 real tasks, randomised', size=34, color='black'),
     T(1, 'with AI tools of early 2025, they took [r:19% longer]', size=36, color='black'))
beat(p, '''Even more surprising: before the study, they expected A I to make them twenty-four percent faster. And even after it, they believed it had made them about twenty percent faster.
Our feeling of speed can be completely wrong.''',
     Ln([(600, 420), (600, 760)], 'black', 3),
     Box(600, 440, 24 * 22, 70, None, 'green', fill='green'), T(0, 'expected: 24% faster', x=200, y=490, size=32, color='green'),
     Box(600, 540, 20 * 22, 70, None, 'green', fill='green'), T(0, 'believed: 20% faster', x=200, y=590, size=32, color='green'),
     Box(600 - 19 * 22, 640, 19 * 22, 70, None, 'red', fill='pink'), T(0, 'measured: 19% SLOWER', x=640, y=690, size=34, color='red'))
beat(p, '''To be fair, those were early twenty twenty-five tools, on huge projects the developers already knew very well. In February twenty twenty-six,
METR shared early results from a newer study, and said developers are likely sped up now. So the lesson isn't that A I is slow. The lesson is: measure, don't assume.''',
     T(12, 'Feb 2026: METR says developers are [g:likely sped up now] with newer tools', size=32, color='black'),
     T(13, 'Lesson: [h:measure, do not assume.]', size=40, color='black'))

p = page('Where AI Shines and Where It Fails', 18)
beat(p, '''A I is excellent at many things: boilerplate code, quick prototypes, writing tests, explaining code, converting between formats, and small, clear features.''',
     S(0, 'AI shines at', x=200, color='green'),
     *[T(1 + i, s, x=220, size=32, color='green') for i, s in enumerate(['boilerplate and setup', 'quick prototypes', 'writing tests', 'explaining code',
                                                                          'converting formats', 'small, clear features'])])
beat(p, '''But it still struggles with big, old projects full of hidden rules, subtle logic and edge cases, security, brand-new libraries it never saw in training,
design taste, and knowing what users really need. That part is still your job.''',
     S(0, 'AI still struggles with', x=1000, color='red'),
     *[T(1 + i, s, x=1020, size=32, color='red') for i, s in enumerate(['big old projects, hidden rules', 'subtle logic and edge cases', 'security (remember 45%)',
                                                                         'libraries newer than its training', 'design taste', 'what users really need'])],
     T(9, 'That part is [h:your job].', x=1020, size=38, color='black'))

p = page('Skills You Still Need', 18)
beat(p, '''So which skills do you still need? Reading code, even if you don't write it all. Debugging. Git. The basics of how the web works: H T M L, C S S and JavaScript.''',
     *Bul(0, 'reading code (you review everything)'), *Bul(1, 'debugging: read errors, reproduce, isolate'),
     *Bul(2, 'Git: commits, diffs, undo'), *Bul(3, 'web basics: HTML, CSS, JavaScript'))
beat(p, '''Data structures and algorithms, so you can tell when code is slow or wrong; we have a full D S A one-shot on this channel. Databases and S Q L. Security basics.
And the most underrated skill: writing a clear plan in plain English, because that's what the A I runs on.''',
     *Bul(4, 'data structures & algorithms (full DSA one-shot on this channel)'),
     *Bul(5, 'databases and SQL'), *Bul(6, 'security basics'),
     *Bul(7, '[h:writing a clear plan in plain English]'))
beat(p, '''Think of it this way: A I multiplies what you know. The more you understand, the more it can do for you.''',
     T(10, 'AI [h:multiplies] what you know.', size=56, font='bold', color='black'),
     T(12, 'more understanding -> more AI power', size=36, color='green'))

p = page('Top 7 Beginner Mistakes', 18)
beat(p, '''Before we move on, here are the seven mistakes I see beginners make most. One: a giant prompt like build everything. Two: no Git, so there's no way back.
Three: never reading the diff. Four: putting A P I keys in the frontend.''',
     *[T(i, f'{i + 1}. {s}', x=200, size=36, color='red') for i, s in enumerate(
         ['one giant prompt: "build everything"', 'no Git -> no way back', 'never reading the diff', 'API keys in the frontend'])])
beat(p, '''Five: believing the agent when it says it's fixed, without testing. Six: one endless chat session for everything. And seven: adding new features before the basics work.''',
     *[T(4 + i, f'{i + 5}. {s}', x=200, size=36, color='red') for i, s in enumerate(
         ['believing "it is fixed" without testing', 'one endless chat session', 'new features before the basics work'])])
beat(p, '''Every one of these has a fix you've already learned in this video: small slices, Git, reading the diff, secrets on the server, tests, fresh sessions, and a small first version.''',
     T(9, 'Fixes: small slices · Git · read the diff · secrets on the server', size=34, color='green'),
     T(10, 'tests · fresh sessions · a [h:small first version]', size=34, color='green'),
     Stamp(1500, L(3), 'AVOID THESE', rot=-6, size=40))

# ===================================================================================== CH 19: CAREER
p = chapter(19)

p = page('A Portfolio That Gets Noticed', 19)
beat(p, '''Let's talk careers. Recruiters don't want to see a to-do app. They want real projects that solve real problems, with a live link they can open on their phone.
Three solid projects beat twenty half-finished ones.''',
     T(0, 'Recruiters want: [h:real problem + live link + clean repo]', size=36, color='black'),
     T(1, '3 solid projects > 20 half-finished ones', size=34, color='green'))
beat(p, '''Make each project easy to judge in one minute: a README with why you built it, screenshots, the live link, and how to run the tests.
And show your process: the P R D, the AGENTS dot M D, clean commits, and the bug log. That proves you can engineer with A I, not just copy from it.''',
     *Bul(3, 'README: why you built it, screenshots, live link, how to test'),
     *Bul(4, 'show the process: PRD.md, AGENTS.md, clean commits, BUG-LOG.md'),
     *Bul(5, 'tests that pass (a green badge or "33 tests" in the README)'))
beat(p, '''Be honest that you used A I, and explain how you checked its work. In twenty twenty-six, that's a strength, not a weakness. Then write a short LinkedIn post for each project,
with the problem, a screenshot, the live link, and one thing you learned.''',
     T(8, 'Be honest you used AI + explain [h:how you verified it] = a strength', size=34, color='black'),
     T(9, 'LinkedIn post per project: problem, screenshot, live link, 1 lesson', size=32))

p = page('Earn & Grow', 19)
beat(p, '''Hackathons are perfect for vibe coding: you can build a working demo in hours, and judges love a live link. But practise the method before the event.''',
     S(0, 'Hackathons', color='blue'), T(0, 'build fast, show a live demo; practise the method before', x=420, y=L(0), size=32))
beat(p, '''Freelancing: local shops, coaching centres, and college clubs need simple websites and tools. Start small, charge fairly, and remember:
a client's site is commercial, so use a paid hosting plan, and always run the security checklist before handing it over.''',
     S(2, 'Freelancing', color='blue'),
     T(3, 'shops, coaching centres, college clubs: simple sites and tools', x=220, size=32),
     T(4, 'client site = commercial -> paid hosting + [h:security checklist]', x=220, size=32, color='black'))
beat(p, '''And jobs. Companies now expect developers to use A I tools, but interviews still test the fundamentals, because they need people who can check the A I.
So be the person who can build fast, and also prove it works. That combination is rare, and valuable.''',
     S(6, 'Jobs', color='blue'),
     T(7, 'companies expect AI tools; interviews still test fundamentals', x=220, size=32),
     T(9, 'Be the person who can [h:build fast AND prove it works.]', size=40, color='black'),
     Stamp(1500, L(11), 'RARE SKILL', rot=-6))

p = page('Interview Questions on AI Coding', 19)
beat(p, '''Interviewers now ask about A I coding. Here are three common questions with strong answers. Question one: how do you make sure A I-written code is correct?
A strong answer: I write the done criteria and tests first, I review every diff, and I never merge code that I can't explain.''',
     S(0, 'Q1. How do you make sure AI code is correct?', color='blue', size=36),
     T(1, 'tests from done criteria first · review every diff · never merge what I cannot explain', x=220, size=30, color='green'))
beat(p, '''Question two: tell me about a bug the A I caused. Answer with a real story, like our blank screen: the error, how you reproduced it, the cause, the fix,
and the note or test you added. Question three: how do you keep secrets safe? Keys only on the server, in environment variables, never in the frontend,
and if a key leaks, you revoke it immediately.''',
     S(3, 'Q2. Tell me about a bug the AI caused.', color='blue', size=36),
     T(4, 'a real story: error -> reproduce -> cause -> fix -> test or note', x=220, size=30, color='green'),
     S(6, 'Q3. How do you keep secrets safe?', color='blue', size=36),
     T(7, 'server-side env variables only · never in the frontend · revoke leaked keys', x=220, size=30, color='green'))
beat(p, '''Notice the pattern: every strong answer shows that you stayed in control. That's exactly what companies want from developers who use A I.''',
     T(10, 'Every strong answer shows: [h:you stayed in control.]', size=40, color='black'),
     Stamp(1500, L(12), 'HIRED', color='green', rot=-6, size=44))

# ===================================================================================== CH 20: REVISION
p = chapter(20)

p = page('The Whole Workflow on One Page', 20)
beat(p, '''Here's the whole video on one page. It starts with an idea from your own life. Write a one-page P R D, with user stories and done criteria.
Write your rules in AGENTS dot M D. Then build in small slices.''',
     *Flow(180, 240, ['Idea', 'PRD.md', 'AGENTS.md'], w=300, h=76, gap=70, size=32, color='blue'),
     Arr(1230, 278, 1360, 278, 'black'), Box(1370, 240, 360, 76, 'Small slices', 'green', size=32, fill='green'))
beat(p, '''Each slice goes round the same loop: a clear prompt, the agent builds, you test, you review the diff, and you commit.''',
     *Flow(180, 420, ['Prompt', 'Build', 'Test', 'Review diff', 'Commit'], w=260, h=76, gap=60, size=30, color='green'),
     Arr(1680, 500, 300, 500, 'green', curve=-70, label='next slice', size=28))
beat(p, '''When the features are done: run the security checklist, deploy through GitHub and Vercel with tests guarding every deploy, launch, collect feedback,
and start again with version two. That's it. That's the method.''',
     *Flow(180, 700, ['Security check', 'GitHub -> Vercel', 'Launch', 'Feedback -> v2'], w=330, h=76, gap=70, size=30, color='blue'),
     Stamp(1500, 880, 'THE METHOD', rot=-6, size=40))

RULES = ['Plan first: a one-page PRD', 'Write your rules in AGENTS.md', 'One small slice at a time', 'Prompt: context, task, limits, done when, check-in',
         'Tests before code', 'Commit every working slice', 'Read the diff before you commit', 'Never trust, always verify',
         'Security checklist before launch', 'Ship it, get feedback, improve']
p = page('10 Golden Rules', 20)
beat(p, '''Let's revise everything with ten golden rules. One: plan first, with a one-page P R D. Two: write your rules in AGENTS dot M D.
Three: one small slice at a time. Four: prompts with context, task, limits, done when, and a check-in. Five: tests before code.''',
     *[T(i, f'{i + 1}. {s}', x=200, size=36, color='blue') for i, s in enumerate(RULES[:5])])
beat(p, '''Six: commit every working slice. Seven: read the diff before you commit. Eight: never trust, always verify.
Nine: run the security checklist before launch. And ten: ship it, get feedback from real users, and improve.''',
     *[T(5 + i, f'{i + 6}. {s}', x=200, size=36, color='blue') for i, s in enumerate(RULES[5:])],
     Stamp(1500, L(4), 'REVISE', rot=-6, size=40))

p = page('Prompt Templates', 20)
beat(p, '''Here are the five prompts you'll use the most. All of them are in the free P D F, ready to copy. The P R D interview, and the feature slice.''',
     Code(L(0) - 14, ['PRD:     "Ask me 5 questions, one at a time, then write a one-page PRD.md."',
                      'Feature: "Read PRD.md + AGENTS.md. Task: ... Do not change ... Done when: ...',
                      '          List the files you will change and wait for my OK."'], label='1-2', size=26, gap=42))
beat(p, '''The bug report, the security review, and the explainer for when you don't understand a change.''',
     Code(L(5) - 6, ['Bug:      "Steps: ... Expected: ... Actual: ... Error: ... Find the cause first."',
                     'Security: "Review for secrets, input checks, XSS, auth, packages. Rank by risk."',
                     'Explain:  "Explain this diff in simple words, like I am new to this."'], label='3-5', size=26, gap=42))
beat(p, '''Save them in a notes file, and you'll never start from a blank prompt again.''',
     T(13, 'Save them in a notes file -> [h:never start from a blank prompt]', size=36, color='black'))

p = page('Launch Checklist', 20)
LAUNCH = ['all tests pass', 'works on a cheap phone (360px)', 'no secrets in the repo', 'RLS on every table (if you have a database)',
          'security headers + HTTPS', 'clear error messages', 'README + licence', 'privacy: say what data you store',
          'live link works on mobile data', '3 friends tried it and gave feedback']
beat(p, '''And before you share your app with the world, go through this launch checklist. All tests pass. It works on a cheap phone. No secrets in the repository.
Row level security, if you have a database. Security headers. And clear error messages.''',
     *[T(i, f'[ ]  {s}', x=200, size=34, color='blue') for i, s in enumerate(LAUNCH[:6])])
beat(p, '''A README and a licence. A privacy note that says what data you store. The live link works on mobile data. And three friends have tried it and given you feedback.
Then launch it, and be proud. You built something real.''',
     *[T(6 + i, f'[ ]  {s}', x=200, size=34, color='blue') for i, s in enumerate(LAUNCH[6:])],
     Stamp(1450, L(11), 'READY TO LAUNCH', color='green', rot=-6, size=36))

p = page('Your 7-Day Starter Plan', 20)
DAYS = [('Day 1', 'install the tools; set up Git, GitHub and Vercel'), ('Day 2', 'pick an idea from your life; AI interview -> PRD.md'),
        ('Day 3', 'AGENTS.md + scaffold + [h:deploy the empty app]'), ('Day 4', 'core logic, tests first'),
        ('Day 5', 'the screens, one slice at a time'), ('Day 6', 'security checklist + polish on a real phone'),
        ('Day 7', 'launch: README, licence, share with 3 friends')]
beat(p, '''Here's a seven-day plan to build your first real app. Day one: install the tools, and set up Git, GitHub and Vercel. Day two: pick an idea from your own life,
and let the A I interview you to write the P R D. Day three: write AGENTS dot M D, make the scaffold, and deploy the empty app.''',
     *[x for i, (d, s) in enumerate(DAYS[:3]) for x in (T(i, d, x=200, size=36, font='bold', color='black'), T(i, s, x=380, size=34))])
beat(p, '''Yes, deploy on day three, while the app is still empty. Deploying early catches setup problems early. Day four: the core logic, tests first.
Day five: the screens, one slice at a time. Day six: the security checklist, and polish it on a real phone.''',
     *[x for i, (d, s) in enumerate(DAYS[3:6]) for x in (T(3 + i, d, x=200, size=36, font='bold', color='black'), T(3 + i, s, x=380, size=34))])
beat(p, '''And day seven: launch. Write the README, add a licence, and share it with three friends. Then post it on LinkedIn, and put the link in the comments of this video.
I'll be happy to see it.''',
     T(6, DAYS[6][0], x=200, size=36, font='bold', color='black'), T(6, DAYS[6][1], x=380, size=34),
     T(9, 'Deploy early (day 3) = catch setup problems early', size=34, color='green'),
     T(10, 'Share your live link in the comments!', size=38, color='black'), Stamp(1500, L(10), '7 DAYS', rot=-6, size=44))

# ===================================================================================== OUTRO
p = page('Now Build Yours', 0, kind='outro')
beat(p, '''That's vibe coding, done the right way. You learned what agents are, the tools and their prices, how to plan, prompt, test, debug, secure, deploy,
and how to go further with mobile apps and pro features.''')
beat(p, '''Now it's your turn. Pick one small problem from your own life, write a one-page plan, and build it this week.
Share your live link in the comments; I'd love to see what you build. The notes, all the prompts, and the HostelSplit live app and source code are in the description.
If this helped you, subscribe to TechVibe24, and share this video with a friend who wants to build apps. See you in the next one-shot.''')
