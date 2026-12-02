# ===================================================================================== CH 4: SETUP
p = chapter(4)

p = page('Install These 5 Free Things', 4)
beat(p, '''Let's set up your laptop from zero. You need five free things. One: V S Code, a free code editor from Microsoft.
Two: Node dot j s, the L T S version. Node runs JavaScript on your computer, and it comes with N P M, which installs packages.''',
     Tab(180, 236, [70, 540, 470, 420], 62, [
         ['#', 'What', 'Get it from', 'Check it works'],
         ['1', 'VS Code (code editor)', 'code.visualstudio.com', 'opens'],
         ['2', 'Node.js LTS (+ npm)', 'nodejs.org', 'node -v'],
         ['3', 'Git (save points)', 'git-scm.com', 'git --version'],
         ['4', 'GitHub account', 'github.com', 'you can log in'],
         ['5', 'Vercel account', 'vercel.com (use GitHub)', 'you can log in']], color='blue', size=30, order='row'))
beat(p, '''Three: Git. Git saves snapshots of your project, so you can always go back. Four: a free GitHub account, where your code lives online.
And five: a free Vercel account, which puts your app on the internet. Just sign up with your GitHub account.''',
     HL(260, 236 + 62 * 3 + 6, 530, 50, 'yellow'))
beat(p, '''After installing, open a terminal and check. node dash v should print a version number, and so should git dash dash version.
On Windows, PowerShell works. For the smoothest experience, you can also use W S L, which gives you Linux inside Windows.''',
     Code(L(9), ['$ node -v', 'v24.11.1          <- a version number means it is installed', '$ git --version', 'git version 2.51.0'],
          label='TERMINAL', w=1100, size=27),
     T(0, 'Windows: PowerShell is fine', x=1320, y=L(10), size=30, color='black'),
     T(0, 'or [h:WSL] = Linux inside Windows', x=1320, y=L(11), size=30, color='black'))

p = page('Terminal Basics in 2 Minutes', 4)
beat(p, '''The terminal scares a lot of beginners, but you only need a few commands. p w d shows which folder you are in. l s lists the files.
c d moves into a folder, and c d dot dot goes back up. m k d i r makes a new folder. And code dot opens the folder in V S Code.''',
     Code(L(0) - 10, ['pwd                  # which folder am I in?', 'ls                   # list the files here',
                      'mkdir hostelsplit    # make a new folder', 'cd hostelsplit       # go into it',
                      'cd ..                # go back up one folder', 'code .               # open this folder in VS Code'], w=1100))
beat(p, '''Next, tell Git who you are. Here's a tip most videos skip: use the private no-reply email that GitHub gives you, under Settings, then Emails.
That way, your personal email does not become public in your project history.''',
     Code(L(7), ['git config --global user.name "Your Name"', 'git config --global user.email "ID+username@users.noreply.github.com"'],
          label='ONE-TIME SETUP', w=1540),
     T(11, 'GitHub -> Settings -> Emails -> [h:Keep my email addresses private]', size=34, color='black'))
beat(p, '''And one golden rule: never paste a command you don't understand from a random website. Ask the A I to explain it first.
Some commands can delete files or install harmful software.''',
     T(13, 'Golden rule: never run a command you do not understand. Ask AI: "explain this command".', size=32, color='red'),
     Stamp(1660, L(12) - 6, 'SAFETY', rot=-8))

p = page('Install a Coding Agent', 4)
beat(p, '''Now install one coding agent. For Claude Code, on Mac, Linux or W S L, run this one line from the official docs. On Windows PowerShell, use the second line.
Then type claude inside your project folder. Claude Code needs a paid Claude plan, Pro or higher.''',
     Code(L(0) - 10, ['curl -fsSL https://claude.ai/install.sh | bash     # Mac, Linux, WSL',
                      'irm https://claude.ai/install.ps1 | iex            # Windows PowerShell',
                      'claude                                            # start it in your project'],
          label='CLAUDE CODE  (needs Claude Pro or higher)'))
beat(p, '''For OpenAI's Codex, install it with N P M, then type codex and sign in with your ChatGPT account.
For Google's Antigravity, download the app from antigravity dot google, or its command line tool, called a g y, and sign in with Google.''',
     Code(L(5), ['npm i -g @openai/codex   # install', 'codex                    # start, sign in with ChatGPT'],
          label='OPENAI CODEX', w=1040),
     Code(L(9), ['agy        # the Antigravity CLI command', '# get the app or the CLI from antigravity.google'],
          label='GOOGLE ANTIGRAVITY  (free plan with weekly limits)', w=1040))
beat(p, '''For Copilot, open V S Code, set up GitHub Copilot from its Copilot or Extensions panel, and sign in with your GitHub account.
Always install from the official website, because fake look-alike packages exist. Then open your project folder, start the agent, and say hello. You're ready.''',
     T(0, 'VS Code + Copilot:', x=1300, y=L(5) + 30, size=32, color='black'),
     T(0, 'set up Copilot in', x=1320, y=L(6) + 30, size=30), T(0, 'VS Code, then', x=1320, y=L(7) + 30, size=30),
     T(0, 'sign in with GitHub', x=1320, y=L(8) + 30, size=30),
     T(14, '[h:Install only from the official website.] Fake look-alike packages exist.', size=32, color='black'))

p = page('Your First 10 Minutes With an Agent', 4)
beat(p, '''Here's what to do in your first ten minutes with any agent. Open your project folder, and start the agent inside it, so it only works on that project.
Then don't ask it to build anything yet. First ask: explain this project to me. Even for a nearly empty folder, it tells you what it sees.''',
     *Flow(180, 250, ['1. Open the project folder', '2. Start the agent there', '3. "Explain this project"'], w=460, h=80, gap=80, size=30, color='blue'))
beat(p, '''In Claude Code, the slash init command reads your project and writes a starter CLAUDE dot M D for you. Other tools have similar commands or settings.
Read what it wrote, and fix anything that's wrong.''',
     Code(L(5), ['/init      # Claude Code: writes a starter CLAUDE.md for this project'], w=1300),
     T(8, 'Then [h:read it and fix anything wrong.] It is your rules file.', size=34, color='black'))
beat(p, '''When the agent asks permission to edit a file or run a command, read the request before you approve. Start with one tiny change, like: add a footer with my name.
Check it in the browser, then make your first commit. Now you've done the whole loop once.''',
     *Bul(10, 'read every permission request before you approve'),
     *Bul(11, 'first task: tiny ("add a footer with my name")'),
     *Bul(12, 'check it in the browser -> [h:first commit]'))

# ===================================================================================== CH 5: PLAN FIRST
p = chapter(5)

p = page('Why Plan Before You Prompt?', 5)
beat(p, '''Here's the biggest mistake beginners make. They open the agent and type: make me an expense app.
The A I then fills every missing detail with its own guesses: which features, which screens, where the data is saved, and how money is calculated.
You get something, but not what you needed, and fixing it later costs much more.''',
     *Bubble(180, 250, 640, ['"make me an expense app"'], color='red', fill='pink'),
     Arr(830, L(1) - 10, 960, L(1) - 10, 'red'),
     T(0, 'AI guesses: features? screens?', x=990, y=L(1), size=32, color='red'),
     T(0, 'where is data saved? money maths?', x=990, y=L(2), size=32, color='red'))
beat(p, '''The fix is a P R D, a product requirements document. Don't worry, it's just one page in plain English.
It answers: what problem are we solving, for whom, which features are in the first version, what's not in it, what the rules are, and what done means.''',
     S(0, 'PRD = one page in plain English', y=L(4), color='black', size=40),
     *[T(5 + i, s, x=220, size=32) for i, s in enumerate(['Problem: what pain are we solving?', 'Users: for whom?', 'MVP: features in version 1',
                                                           'Out of scope: NOT now', 'Rules: things that must always be true', 'Done means: how we know it is finished'])])
beat(p, '''Here's the real P R D for HostelSplit. Look at this rule: money is stored as whole paise, never as decimal rupees.
This one line prevented a whole class of bugs, as you'll see in the build chapter.''',
     Code(L(4) - 20, ['# HostelSplit - one-page PRD', 'Problem: friends lose track of who paid what',
                      'Users: students in India, Android', 'MVP: groups, expenses, balances,', '     settle up, UPI pay, share, offline',
                      'Out of scope: login, cloud DB', 'Rule: money = whole paise (integers)', 'Done: tests pass + live on Vercel'],
          label='PRD.md (real file)', x=1000, w=760, size=25, gap=42),
     HL(1010, L(4) - 20 + 42 * 6 + 14, 640, 40, 'yellow'))

p = page('Let AI Interview You', 5)
beat(p, '''You don't have to write the P R D alone. Tell the A I your idea, and ask it to interview you with five questions before writing anything.
The questions force you to think about things you forgot.''',
     Prompt(L(0) + 10, ['I want to build an app for hostel friends to split trip expenses.',
                        'Before writing any code, ask me 5 questions, one at a time.',
                        'Then write a one-page PRD.md: problem, users, MVP features,',
                        'out of scope, rules, screens, and what "done" means.']))
beat(p, '''Then read the P R D carefully, cut features, and keep the first version small. A small app that works beats a big app that's half broken.
Out of scope is your best friend: login, a cloud database, and unequal splits all waited for version two.''',
     T(5, '[h:Cut features.]  Small and working  >  big and half-broken', size=36, color='black'),
     T(6, '"Out of scope" is your best friend: login, cloud DB, unequal splits -> version 2', size=32, color='green'))
beat(p, '''Finally, pick a simple, popular stack, because the A I knows popular tools best. For a web app: React and TypeScript.
For phones: a P W A, an installable web app. For data: start on the phone, and add a database only when you truly need login or syncing.
And ask the A I to explain why it suggests each choice.''',
     Tab(180, L(8) - 20, [520, 760], 58, [['You need', 'Simple, popular choice'], ['the screens (UI)', 'React + TypeScript'],
                                          ['works on phones', 'PWA (installable web app)'], ['save data', 'on the phone first; Supabase later'],
                                          ['put it online', 'Vercel (free Hobby plan)']], color='blue', size=30),
     T(0, 'Ask: "why this choice?"', x=1500, y=L(10), size=32, color='red'))

p = page('User Stories & Done Criteria', 5)
beat(p, '''Inside the P R D, write each feature as a user story. The format is simple: as a someone, I want something, so that some benefit.
For example: as a hostel student, I want to add what I paid, so that my friends know I spent money.''',
     T(0, 'User story:  As a [h:who], I want [h:what], so that [h:why].', size=36, color='black'),
     T(1, 'As a hostel student, I want to add what I paid,', x=220, size=34),
     T(2, 'so that my friends know I spent money.', x=220, size=34))
beat(p, '''Then add done criteria, which say exactly how to check it. A clear format is: given, when, then.
Given four friends, when Arjun adds bus tickets of one thousand two hundred and forty rupees split equally, then each friend's share is three hundred and ten rupees.''',
     S(4, 'Done criteria: Given / When / Then', color='green', size=38),
     T(5, 'Given 4 friends in a group,', x=220, size=34, color='green'),
     T(6, 'when Arjun adds bus tickets ₹1,240 split equally,', x=220, size=34, color='green'),
     T(7, "then each friend's share is ₹310.", x=220, size=34, color='green'))
beat(p, '''And here's the magic: every done criterion turns straight into a test. Give these to the agent and say: write a test for each one.
Now the A I knows exactly what correct means, and so do you.''',
     T(9, 'Each done criterion -> [h:one test]', size=40, color='black'),
     Prompt(L(11), ['Here are the done criteria for this feature. Write one test for each.',
                    'Run them, show me they fail, then write the code to make them pass.'], w=1400, size=27))

# ===================================================================================== CH 6: AGENTS.md
p = chapter(6)

p = page('What Is AGENTS.md?', 6)
beat(p, '''Remember, the agent forgets everything between sessions. AGENTS dot M D fixes that.
It's a simple text file in your project folder, like a README, but written for A I agents. Every time an agent starts, it reads this file first:
what the project is, how to run it, and your rules.''',
     Box(200, 260, 360, 200, None, 'black', fill='sky'), S(0, 'AGENTS.md', x=250, y=350, color='blue', size=44),
     T(0, 'in your project folder', x=230, y=410, size=28, color='grey'),
     Arr(580, 360, 820, 360, 'black', label='read first', size=30),
     Box(840, 280, 860, 170, None, 'green'), T(0, 'what the project is', x=880, y=330, size=32, color='green'),
     T(0, 'how to run & test it', x=880, y=380, size=32, color='green'), T(0, 'your rules', x=880, y=430, size=32, color='green'))
beat(p, '''It's an open standard. OpenAI introduced it in August twenty twenty-five, and in December twenty twenty-five it was donated to the new Agentic A I Foundation
under the Linux Foundation, together with M C P and goose. Tens of thousands of open-source projects use it, and tools like Codex, Cursor and GitHub Copilot read it.''',
     T(7, 'Open standard: OpenAI (Aug 2025) -> [h:Linux Foundation, Agentic AI Foundation] (9 Dec 2025)', size=32, color='black'),
     T(8, 'read by Codex, Cursor, GitHub Copilot and more; 60,000+ open-source projects', size=32))
beat(p, '''Claude Code reads a file called CLAUDE dot M D instead. The easy trick: create a CLAUDE dot M D with just one line, at AGENTS dot M D,
which imports your AGENTS file. Now every tool follows the same rules.''',
     Code(L(10) - 10, ['CLAUDE.md:   @AGENTS.md      # one line: Claude Code now reads AGENTS.md too'], label='FOR CLAUDE CODE', w=1300))

p = page('Our Real AGENTS.md', 6)
beat(p, '''Here's the real AGENTS dot M D from HostelSplit. It's short: what the project is, the stack, the commands, and six rules.''',
     Code(L(0) - 14, ['# AGENTS.md - rules for AI coding agents working on HostelSplit',
                      'Project: split trip & mess costs. Read PRD.md before any change.',
                      'Stack: React + TypeScript, esbuild, plain CSS. Only 2 runtime packages.',
                      'Commands: npm test (must pass before every commit), npm run build',
                      '1. Money is always integer paise. Never use floats for money.',
                      '2. Small slices: one feature per change, then run tests and build.',
                      '3. Do not add new npm packages without asking first.',
                      '4. Never use dangerouslySetInnerHTML. Never put secrets in the code.',
                      '5. Every screen must work on a 360px-wide phone.',
                      '6. Do not change PRD.md, AGENTS.md or LICENSE unless asked.'], label='AGENTS.md (real file)', size=26, gap=42))
beat(p, '''Every rule has a reason. Rule one prevents rounding bugs with money. Rule three blocks fake or risky packages.
Rule four blocks a common security hole, and leaked passwords and keys. Rule five keeps the app usable on a cheap phone.''',
     T(11, 'Every rule has a reason: rounding bugs, fake packages, security holes, cheap phones', size=32, color='green'))
beat(p, '''Keep it to about one page. And here's the pro habit: whenever the agent makes the same mistake twice, ask it to add a rule to AGENTS dot M D,
so it never happens again. That's how your agent learns your project.''',
     T(12, 'Pro habit: same mistake twice? -> [h:"Add a rule to AGENTS.md so this never happens again."]', size=32, color='black'))

# ===================================================================================== CH 7: PROMPTING
p = chapter(7)

p = page('Bad Prompt vs Good Prompt', 7)
beat(p, '''Let's compare. A bad prompt: make the settle up screen. It's short, but the A I has to guess everything:
which logic to use, how it should look, what to test, and which files it may touch.''',
     *Bubble(180, 240, 700, ['"make the settle up screen"'], color='red', fill='pink'),
     T(0, '-> AI guesses everything', x=920, y=L(1), size=34, color='red'))
beat(p, '''Here's a good prompt for the same task. It says what to read, the one task, what not to change, what done means,
and it asks for a plan before coding.''',
     Prompt(L(3), ['Read PRD.md and AGENTS.md. Task: add the Settle up screen.',
                   'Use balances() and settleUp() from src/lib/settle.ts. Do not change them.',
                   'Show each payment as "A pays B Rs X", with a Pay with UPI button',
                   'when the receiver has a valid UPI ID. Add tests for the UPI link builder.',
                   'Done when: npm test passes and it works on a 360px-wide screen.',
                   'Before coding, list the files you will change and wait for my OK.'], label='GOOD PROMPT  (real, from HostelSplit)'))
beat(p, '''It's longer, but it saves you hours. The A I knows exactly what to do, and you can check the result against the done-when line.''',
     T(13, 'Longer prompt, [h:shorter project]. You can check the result against "Done when".', size=34, color='black'))

p = page('The 5-Part Prompt Formula', 7)
beat(p, '''Every good prompt has five parts. One, context: what to read first. Two, the task: one clear thing.
Three, constraints: what not to change, and the rules. Four, done when: the test or check that proves it works. Five, check-in: ask for a plan, or questions, before coding.''',
     *Flow(180, 250, ['1. Context', '2. Task', '3. Limits', '4. Done when', '5. Check-in'], w=280, h=76, gap=52, size=32, fill='sky'),
     *[T(0, s, x=190 + 332 * i, y=390, size=26, color='grey') for i, s in enumerate(['what to read', 'ONE clear thing', "don't touch X", 'tests pass', 'plan first'])])
beat(p, '''A few more tips. Paste the exact error message, not your summary of it. Mention file names. For design problems, attach a screenshot.
Ask for two or three options with pros and cons when you're unsure. And when you don't understand something, say: explain it like I'm new to this.''',
     *Bul(6, 'paste the [h:exact] error message, not a summary'),
     *Bul(7, 'name the files: "in src/components/SettleView.tsx"'),
     *Bul(8, 'design problem? attach a screenshot'),
     *Bul(9, 'unsure? ask for 2-3 options with pros and cons'),
     *Bul(10, 'confused? "explain it like I am new to this"'))
beat(p, '''And one powerful habit: before a big change, ask the agent to explain its plan back to you in simple words. If the plan is wrong, fixing it costs one message instead of an hour.''',
     T(12, 'Big change? First: [h:"Explain your plan in simple words."]  Wrong plan = 1 message to fix.', size=32, color='black'))

p = page('Prompt Patterns to Copy', 7)
beat(p, '''Here are seven prompt patterns you can copy. All of them are in the free P D F. Plan first. Tests first. Stay in scope. Ask, don't guess.''',
     Code(L(0) - 10, ['Plan first:    "Make a plan. List the files to change. Wait for my OK."',
                      'Tests first:   "Write failing tests for this first, then make them pass."',
                      'Stay in scope: "Only change files in src/components. Nothing else."',
                      'Ask first:     "If anything is unclear, ask me before you code."'], label='COPY THESE', size=27))
beat(p, '''Explain the change. Review your own work. And fresh eyes: when a session gets long and confused, start a new one, and give it just the rules and the exact error.''',
     Code(L(5) + 10, ['Explain:       "Explain this change to me like I am new to React."',
                      'Self-review:   "Review your change for bugs, edge cases and security."',
                      'Fresh eyes:    "New session. Read AGENTS.md, then fix this error: ..."'], size=27))
beat(p, '''Notice something: none of these patterns needs advanced English. Short, clear sentences work best. You can even write in your own language,
but technical words like file names and errors should stay exactly as they are.''',
     T(12, 'Short, clear sentences work best. Keep file names and errors [h:exactly] as they are.', size=34, color='black'))

p = page('Prompting for Good Design', 7)
beat(p, '''A I-made apps often look the same: generic, with purple gradients and big rounded cards. To get a design that feels made for your users,
describe the subject and the people, not just the screens. For HostelSplit, I asked for a look based on the hostel hisaab notebook.''',
     T(0, 'Bad: "make it look modern"   ->   generic AI look', size=34, color='red'),
     T(1, 'Good: describe the [h:subject + the users], not just the screens', size=34, color='black'))
beat(p, '''Ask for two or three different design directions first, and pick one. Attach a screenshot when something looks wrong.
And always give the size: it must work on a three-hundred-sixty pixel wide phone.''',
     Prompt(L(3), ['Design this for hostel students on cheap Android phones.',
                   'Give me 3 different design directions in words first: colours, fonts,',
                   'and one memorable idea for each. Do not use generic gradients.',
                   'Everything must work on a 360px-wide screen.'], label='DESIGN PROMPT'))
beat(p, '''Finally, ask for the basics of accessibility, which also make the app better for everyone: clear labels on every input, strong colour contrast,
buttons big enough to tap, at least forty-four pixels, and error messages that say how to fix the problem.''',
     S(9, 'Accessibility basics = better for everyone', color='green', size=36),
     *Bul(10, 'a label on every input', color='green'), *Bul(11, 'strong colour contrast', color='green'),
     *Bul(12, 'tap targets at least 44px', color='green'), *Bul(13, 'errors that say how to fix it', color='green'))

# ===================================================================================== CH 8: BUILD LOOP & GIT
p = chapter(8)

p = page('The Build Loop', 8)
beat(p, '''Every feature goes through the same five-step loop. Plan the slice. Let the agent build it. Test it: run the tests, and actually open the app.
Review: read what changed. And commit: save a snapshot with Git. Then start the next slice.''',
     Ell(820, 240, 300, 90, '1. Plan', 'blue', size=34), Ell(1260, 380, 300, 90, '2. Build', 'blue', size=34),
     Ell(1120, 590, 300, 90, '3. Test', 'blue', size=34), Ell(520, 590, 300, 90, '4. Review', 'blue', size=34),
     Ell(380, 380, 300, 90, '5. Commit', 'green', size=34),
     Arr(1120, 300, 1300, 380, 'black'), Arr(1380, 472, 1300, 588, 'black'), Arr(1118, 636, 822, 636, 'black'),
     Arr(580, 588, 520, 472, 'black'), Arr(560, 378, 820, 300, 'black'),
     T(0, 'agent writes code', x=1580, y=430, size=28, color='grey'), T(0, 'npm test + open the app', x=1180, y=730, size=28, color='grey'),
     T(0, 'read the diff', x=560, y=730, size=28, color='grey'), T(0, 'git commit', x=200, y=500, size=28, color='grey'))
beat(p, '''The secret is small slices. One screen or one piece of logic at a time. HostelSplit took eight slices.
If a slice goes wrong, you lose ten minutes, not a whole day.''',
     T(13, 'Secret: [h:small slices]. HostelSplit = 8 slices. A bad slice costs 10 minutes, not a day.', size=34, color='black'))

p = page('Git: Your Undo Button', 8)
beat(p, '''Git is the most important safety tool for vibe coding. Each commit is a save point, like in a video game.
These are the only commands you need to start.''',
     Code(L(0) - 10, ['git init                  # start tracking this folder (once)', 'git status                # what changed?',
                      'git diff                  # show the exact changes, line by line', 'git add -A                # pick all changes for the next save',
                      'git commit -m "feat: ..." # save a snapshot with a message', 'git log --oneline         # list all your save points'],
          label='GIT BASICS'))
beat(p, '''And the two commands that save you when the A I breaks something. git restore dot throws away all changes since your last commit.
git revert, with a commit I D, safely undoes a saved commit. So you never need to panic.''',
     Code(L(8), ['git restore .             # throw away changes since the last commit', 'git revert <commit-id>    # safely undo one saved commit'],
          label='THE UNDO BUTTONS', fill='green'),
     T(12, 'AI broke everything? [h:git restore .] -> back to the last good save. No panic.', size=34, color='black'))
beat(p, '''One rule: commit only when the tests pass and the app works. Then every save point is a good one, and you can always go back to safety.''',
     T(13, 'Rule: commit only when tests pass and the app works = every save point is a good one', size=32, color='green'))

p = page('Our Real History & Reading the Diff', 8)
beat(p, '''Here's the real Git history of HostelSplit: eight commits, one per slice, from the plan to the About screen.
Each message says what changed. Recruiters and teammates can read your whole story here.''',
     Code(L(0) - 14, ['1f4eb3f feat: About screen, All Rights Reserved licence, README, headers',
                      '4f38ad1 feat: installable PWA: manifest, icons, offline cache',
                      '3b56609 feat: share a group as a link, WhatsApp summary',
                      'ef31aa2 feat: Balances and Settle up screens, UPI pay links',
                      'a392cea feat: groups, friends, Expenses screen, data validation',
                      '3b5dc31 feat: money in paise, splits, settle-up, tests first',
                      '0d8a1bd chore: scaffold React + TypeScript + esbuild',
                      '6cca172 docs: one-page PRD, AGENTS.md rules, prompt log'], label='git log --oneline  (real)', size=26, gap=42))
beat(p, '''Before every commit, read the diff. You don't need to understand every line. Check for five warning signs:
files changed that had nothing to do with the task, tests that were deleted or weakened, new packages you didn't ask for,
passwords or keys in the code, and a huge change for a small task.''',
     S(9, 'Read the diff: 5 warning signs', color='red', size=38),
     *[T(10 + i // 2, s, x=220 + 780 * (i % 2), size=30, color='red') for i, s in enumerate(
         ['1. files unrelated to the task', '2. tests deleted or weakened', '3. new packages you did not ask for',
          '4. passwords or keys in the code', '5. huge change for a small task'])])
beat(p, '''And if you don't understand a change, don't commit it blindly. Ask the agent: explain this diff in simple words. That's how you learn while you build.''',
     T(14, 'Do not understand a change? Ask: [h:"Explain this diff in simple words."]', size=34, color='black'))
