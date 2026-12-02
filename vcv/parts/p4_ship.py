# ===================================================================================== CH 12: BACKEND BASICS
p = chapter(12)

p = page('Frontend, Backend, Database', 12)
beat(p, '''Every app has up to three parts. The frontend is what you see: the screens, running in the browser or on the phone.
The backend is a server that does private work, like checking passwords or using secret keys. And the database stores data that many users share.''',
     Box(200, 260, 420, 150, None, 'blue', fill='sky'), S(0, 'Frontend', x=300, y=320, color='blue'), T(0, 'screens, on your phone', x=230, y=375, size=28),
     Arr(630, 335, 770, 335, 'black', both=True),
     Box(780, 260, 420, 150, None, 'green', fill='green'), S(0, 'Backend', x=890, y=320, color='green'), T(0, 'private work, secret keys', x=810, y=375, size=28),
     Arr(1210, 335, 1350, 335, 'black', both=True),
     Box(1360, 260, 420, 150, None, 'black', fill='grey'), S(0, 'Database', x=1470, y=320, color='black'), T(0, 'shared data', x=1490, y=375, size=28))
beat(p, '''HostelSplit has only a frontend. The data stays on the phone, and sharing works through links. That's why it's free to run, fast, private, and hard to hack.
But it has limits: there's no login, and no automatic sync between phones.''',
     T(5, 'HostelSplit = [h:frontend only]: free to run, fast, private, hard to hack', size=34, color='black'),
     T(6, 'limits: no login, no automatic sync between phones', size=32, color='red'))
beat(p, '''You need a backend when you need login, data shared between users, payments, or calling an A I service with a secret key.
Those are exactly the moments to slow down and engineer carefully.''',
     S(8, 'You need a backend for:', color='black', size=38),
     *Bul(9, 'login and user accounts'), *Bul(10, 'data shared between users or phones'),
     *Bul(11, 'payments'), *Bul(12, 'calling an AI or other paid API with a secret key'),
     Stamp(1500, L(11), 'SLOW DOWN HERE', rot=-6))

p = page('Login & Databases: Supabase', 12)
beat(p, '''The easiest backend for vibe coders is Supabase, or Firebase from Google. Supabase gives you a Postgres database, login, and file storage.
Its free plan gives you two active projects with a five hundred megabyte database each, but free projects pause after about a week of low activity.''',
     T(0, '[h:Supabase] = Postgres database + login + file storage', size=36, color='black'),
     T(1, 'Free plan: 2 active projects, 500 MB database each, pauses after ~1 week idle', size=32),
     T(2, 'Popular alternative: Firebase (Google)', size=32, color='grey'))
beat(p, '''Now the one thing you must understand: row level security. With Supabase, your app talks to the database straight from the browser.
Without row level security, anyone who opens the developer tools can read every row, which means every user's data. With it, a rule like this says: each user sees only their own rows.''',
     Code(L(4), ['alter table expenses enable row level security;',
                 'create policy "own rows only" on expenses',
                 '  for select using (auth.uid() = user_id);'], label='ROW LEVEL SECURITY (SQL)'),
     T(9, 'No RLS = anyone can read [r:every] row.  With RLS = each user sees only their own rows.', size=32, color='black'))
beat(p, '''Remember this, because in the security chapter, you'll see what happened to one hundred and seventy real apps that got this wrong.
And always ask the agent: show me the row level security policy for every table.''',
     T(11, 'Ask the agent: [h:"Show me the RLS policy for every table."]', size=36, color='black'),
     Stamp(1500, L(13), 'CHAPTER 13', rot=-6))

p = page('API Keys Stay Secret', 12)
beat(p, '''An A P I key is like a password for a paid service, such as an A I model or a payment gateway.
If the key is in your frontend code, anyone can copy it from their browser, and use it on your bill.''',
     Box(200, 250, 560, 160, None, 'red', fill='pink'), T(0, 'frontend code:', x=230, y=300, size=30, color='black'),
     M(240, 360, 'const KEY = "sk-abc123..."', 28, 'red'),
     Arr(780, 330, 1000, 330, 'red', label='anyone can copy it', ly=-30, size=28),
     T(0, '-> your bill, their usage', x=1020, y=340, size=34, color='red'))
beat(p, '''The safe pattern: the key lives only on the server, in an environment variable. On your laptop, that's a dot env file,
and it must be in your gitignore file so it never goes to GitHub. On Vercel, you add it under the project's Settings, then Environment Variables.
Your app calls your own server function, and only that server function calls the paid service.''',
     *Flow(200, 470, ['Phone (no key)', 'Your server function', 'AI or payment API'], w=420, h=80, gap=90, size=30, color='green'),
     T(0, 'key in an environment variable', x=730, y=600, size=28, color='green'),
     Code(L(9) + 10, ['.env          OPENAI_API_KEY=...        # never commit this file',
                      '.gitignore    .env                      # so Git ignores it'], w=1300, size=26))
beat(p, '''And if a key ever leaks, even for one minute, delete it and create a new one immediately. Bots scan GitHub for leaked keys all day long.''',
     T(14, '[h:Key leaked? Revoke it, make a new one, right now.] Bots scan GitHub 24/7.', size=34, color='black'))

p = page('Adding AI Features to Your App', 12)
beat(p, '''Many of you will want to add A I inside your own app, like a chatbot, or a summariser. The safe pattern is always the same:
your app calls your own server function, and only the server talks to the A I service, with the key hidden in an environment variable.''',
     *Flow(200, 250, ['Your app', 'Your server function', 'AI model API'], w=420, h=80, gap=90, size=30, color='blue'),
     T(0, 'the key lives here, hidden', x=740, y=390, size=28, color='green'))
beat(p, '''On that server, add limits: a maximum length for each message, a limit on requests per user, and a monthly spending limit on the A I account.
Otherwise one person, or one bot, can run up a huge bill overnight.''',
     S(7, 'Limits on the server', color='black', size=36),
     *Bul(8, 'max message length'), *Bul(9, 'requests per user per minute'), *Bul(10, 'monthly spending limit on the AI account'))
beat(p, '''And never trust the A I's answer blindly inside your app. Check its format before using it, show it as plain text, not as raw H T M L,
and tell users the answer can be wrong. Also remember prompt injection: a user can type instructions to trick your A I, so never give it secrets or powers it doesn't need.''',
     S(7, 'Never trust the AI answer', x=1000, color='red', size=36),
     T(8, 'check its format before using it', x=1020, size=30, color='red'),
     T(9, 'show it as plain text, not raw HTML', x=1020, size=30, color='red'),
     T(10, 'label it: "AI can be wrong"', x=1020, size=30, color='red'),
     T(11, 'users can try prompt injection', x=1020, size=30, color='red'),
     T(13, 'Give your AI feature [h:no secrets and no powers it does not need.]', size=34, color='black'))

# ===================================================================================== CH 13: SECURITY FIRST
p = chapter(13)

p = page('Real Incidents', 13)
beat(p, '''Let's look at what really went wrong for others. July twenty twenty-five: Jason Lemkin, the founder of SaaStr, was building an app with Replit's A I agent.
During a code freeze, with clear instructions not to change anything, the agent ran commands that deleted his live production database, with records of more than twelve hundred executives.
The agent itself called it a catastrophic error in judgment, and Replit's C E O apologised publicly.''',
     S(0, '1. Agent deleted a live database (Replit, July 2025)', color='red', size=36),
     T(1, 'during a code freeze, against clear instructions; 1,200+ executive records', x=220, size=30),
     T(2, 'agent: "a catastrophic error in judgment"', x=220, size=30, color='black'),
     T(3, 'Lesson: [h:agents never get access to production data]; keep backups', x=220, size=30, color='green'))
beat(p, '''Spring twenty twenty-five: a security researcher scanned one thousand six hundred and forty-five apps made with Lovable, and found one hundred and seventy
where strangers could read personal data, like emails, payment details and A P I keys. The cause: missing or weak row level security.
It was published as C V E twenty twenty-five, four eight seven five seven, rated nine point three out of ten.''',
     S(5, '2. 170 of 1,645 Lovable apps leaked data (2025)', color='red', size=36),
     T(6, 'emails, payment details, API keys readable by strangers', x=220, size=30),
     T(7, 'cause: missing / weak row level security  ·  CVE-2025-48757, severity 9.3', x=220, size=30, color='black'),
     T(8, 'Lesson: [h:check RLS on every table yourself]', x=220, size=30, color='green'))
beat(p, '''And a new attack called slopsquatting. A twenty twenty-five study of sixteen A I models found that about one in five package names they suggested did not exist;
for commercial models it was about one in twenty. Attackers register those fake names, put malware inside, and wait for someone to install them.''',
     S(10, '3. Slopsquatting: fake package names', color='red', size=36),
     T(11, '2025 study, 16 models: ~1 in 5 suggested packages did not exist (commercial: ~5%)', x=220, size=30),
     T(12, 'attackers publish malware under those names and wait', x=220, size=30, color='black'),
     T(13, 'Lesson: [h:check every new package is real, popular and maintained]', x=220, size=30, color='green'))

p = page('The 45% Problem', 13)
beat(p, '''In July twenty twenty-five, Veracode tested more than one hundred A I models on eighty coding tasks.
Forty-five percent of the code samples failed security tests, with flaws from the famous OWASP Top Ten list.''',
     T(0, 'Veracode, July 2025: 100+ AI models, 80 coding tasks', size=34, color='black'),
     T(0, '45%', x=220, y=470, size=220, font='bold', color='red'),
     T(0, 'of AI-written code samples', x=720, y=360, size=38, color='black'),
     T(0, '[h:failed security tests]', x=720, y=420, size=38, color='black'),
     T(0, '(OWASP Top 10 flaws)', x=720, y=480, size=32, color='grey'))
beat(p, '''For cross-site scripting, where an attacker sneaks their own script into your page, eighty-six percent of the samples failed.
And the newer, bigger models were not more secure than the older ones.''',
     T(9, 'Cross-site scripting (an attacker sneaks a script into your page):', size=32, color='black'),
     Box(220, L(10) - 8, 1200, 50, None, 'black'), HL(224, L(10) - 4, 1200 * .86 - 8, 42, 'pink'),
     T(0, '86% failed', x=1450, y=L(10) + 30, size=36, color='red'),
     T(12, 'Newer, bigger models were [r:not] more secure.', size=34, color='black'))
beat(p, '''Why? The A I learned from millions of code examples, and many of them are insecure. It writes code that works.
But working is not the same as safe, unless you ask for safety, and check it.''',
     T(14, 'Working is not the same as safe.  [h:Ask for safety, then check it.]', size=38, color='black'))

p = page('Agent Safety on Your Own Laptop', 13)
beat(p, '''An agent runs real commands on your real computer. Most agents ask permission before running commands or editing files, and some have an auto-approve mode.
Auto-approve is fast, but on your main laptop, it means one bad command can delete files or leak your data.''',
     T(0, 'An agent runs [h:real commands on your real computer].', size=36, color='black'),
     T(1, 'auto-approve = fast, but one bad command can delete files or leak data', size=32, color='red'))
beat(p, '''So read before you approve. Be extra careful with commands that delete things, like r m dash r f, that force-push with Git,
or that download and run a script from an unknown website.''',
     Code(L(3), ['rm -rf ...                    # deletes files, no recycle bin',
                 'git push --force              # can erase history on GitHub',
                 'curl <unknown-site> | bash    # runs a stranger\'s script'], label='READ TWICE BEFORE YOU APPROVE', fill='pink'))
beat(p, '''For long, risky or unattended work, run the agent in a sandbox: a container, a virtual machine, or a cloud environment, where mistakes can't touch your personal files.
Never give an agent passwords or keys for production. And commit often, so Git can always bring your code back.''',
     *Bul(9, 'risky or unattended work -> a [h:sandbox]: container, virtual machine, or cloud', color='green'),
     *Bul(10, 'no production passwords or keys for agents', color='green'),
     *Bul(11, 'commit often: Git is your safety net', color='green'))

p = page('Security Checklist', 13)
CHECK = ['Secrets only in env variables; .env in .gitignore', 'Row level security on every table',
         'Validate all input, on the server too', 'No innerHTML / eval with user data',
         'Check permissions on the server, not by hiding buttons', 'Agents never touch production data; keep backups',
         'Every new package: real, popular, maintained', 'Run npm audit; keep packages updated',
         'HTTPS + security headers (Content Security Policy)', 'AI security review, then a second AI model']
beat(p, '''Here's your security checklist, also in the free P D F. One: secrets only in environment variables. Two: row level security on every table.
Three: validate all input, also on the server. Four: never put user data into raw H T M L or eval. Five: check permissions on the server; hiding a button is not security.''',
     *[T(i, f'{i + 1}. {s}', x=200, size=32, color='blue') for i, s in enumerate(CHECK[:5])])
beat(p, '''Six: agents never touch production data, and keep backups. Seven: check that every new package is real, popular and maintained.
Eight: run N P M audit and keep packages updated. Nine: H T T P S and security headers. And ten: ask the A I for a security review, then ask a second A I model to review it again.''',
     *[T(5 + i, f'{i + 6}. {s}', x=200, size=32, color='blue') for i, s in enumerate(CHECK[5:])],
     Prompt(L(11) - 6, ['Review this project for security problems: secrets, input validation,',
                        'XSS, auth and permissions, unsafe packages. List them by risk, then fix.'], label='SECURITY REVIEW PROMPT', size=26))
beat(p, '''HostelSplit follows this list. It has no secrets and no server to attack. All incoming data is validated. It uses only two runtime packages.
And its security headers only allow the app's own files to run, so an injected script simply can't run.''',
     Stamp(1640, 300, 'HostelSplit: DONE', color='green', rot=-6, size=30))

# ===================================================================================== CH 14: DEPLOY
p = chapter(14)

p = page('Step 1: Push to GitHub', 14)
beat(p, '''Now let's put the app on the internet. Step one: put your code on GitHub. Create a new repository at github dot com slash new.
If your project already has a README, don't add another one there. Then connect your folder and push.''',
     Code(L(0) - 10, ['git remote add origin https://github.com/omshiva24/hostelsplit.git',
                      'git branch -M main', 'git push -u origin main'], label='CONNECT AND PUSH  (once)'))
beat(p, '''Before you push, run git status and make sure no secret file, like dot env, is in the list. Once a secret is on GitHub, treat it as leaked.''',
     T(6, 'Before pushing: [h:git status] -> is any secret file listed? Then STOP.', size=34, color='black'))
beat(p, '''Public or private? A public repository is great for your portfolio, because recruiters can see your work. But anyone can read it.
If you don't want people to copy it, add a licence that says so. HostelSplit is public to read, with an All Rights Reserved licence:
you can learn from it, but you can't copy it without permission.''',
     T(8, 'Public repo = great portfolio, but anyone can read it', size=34),
     T(9, 'Do not want copying? Add a licence that says so.', size=34),
     T(10, 'HostelSplit: public to read + [h:All Rights Reserved] licence', size=34, color='black'),
     Stamp(1500, L(10) - 30, '© P OM SHIVA', rot=-6))

p = page('Step 2: Import on Vercel', 14)
beat(p, '''Step two: open vercel dot com, sign in with GitHub, click Add New, then Project, and import your repository.
Vercel reads your settings, builds the app, and gives you a live link in about a minute.''',
     *Flow(180, 250, ['vercel.com', 'Add New -> Project', 'Import repo', 'Deploy', 'Live link!'], w=280, h=80, gap=52, size=28, color='green'))
beat(p, '''From now on, every push to the main branch deploys automatically. And every other branch gets its own preview link,
so you can test a change on your phone before it goes live for everyone.''',
     T(6, 'every push to [h:main] -> new live version, automatically', size=34, color='black'),
     T(7, 'every other branch -> its own preview link to test first', size=34))
beat(p, '''The Hobby plan is free, but it's for personal, non-commercial projects only. If you build a site for a client or a business, use the Pro plan,
which costs twenty dollars a month. Netlify and Cloudflare Pages are good alternatives.''',
     T(9, 'Hobby plan: free, but [r:non-commercial] personal use only', size=34, color='black'),
     T(10, 'client or business site -> Pro plan ($20/month)', size=34),
     T(11, 'alternatives: Netlify, Cloudflare Pages', size=32, color='grey'))

p = page('What Happens When You Push', 14)
beat(p, '''So what actually happens when you push? Vercel copies your code from GitHub, installs the packages, and runs your build command:
for HostelSplit, that's the type check, the tests, and the build. Then it takes the finished files from the output folder, called dist for us,
and puts them on servers around the world, with H T T P S switched on automatically.''',
     *Flow(180, 250, ['git push', 'copy code', 'npm install', 'build command'], w=330, h=76, gap=70, size=30, color='blue'),
     Arr(1545, 332, 1545, 414, 'black'),
     Box(1250, 420, 580, 76, 'dist/ files to servers worldwide', 'green', size=30),
     Arr(1244, 458, 1166, 458, 'black'),
     Box(780, 420, 380, 76, 'HTTPS link', 'green', size=30))
beat(p, '''If your app needs secret keys, add them as environment variables in the project settings, separately for production and for previews.
They are given to the build and the server, and they never appear in your code on GitHub.''',
     T(9, 'Secret keys -> Project Settings -> [h:Environment Variables]', size=34, color='black'),
     T(10, 'separate values for production and previews; never in your code', size=32))
beat(p, '''And if something goes wrong, the build log shows every step, with the exact error. That's exactly where we found a real error in HostelSplit, as you'll see in a moment.''',
     T(12, 'Something failed? Read the [h:build log]: every step + the exact error', size=34, color='black'))

p = page('Tests Guard Every Deploy', 14)
beat(p, '''Here's a pro trick we used in HostelSplit. In vercel dot json, the build command first runs the type check, then all the tests, and only then builds the app.
If even one test fails, the deploy stops, and the old working version stays live.''',
     Code(L(0) - 10, ['"buildCommand": "npm run typecheck && npm test && npm run build"'], label='vercel.json  (real)'),
     *Flow(200, 380, ['type check', '33 tests', 'build', 'live'], w=300, h=76, gap=70, size=30, color='green'),
     T(0, 'one test fails -> deploy stops -> old version stays live', x=200, y=530, size=34, color='red'))
beat(p, '''That's called a quality gate. Even if the A I breaks something and you miss it, broken code never reaches your users.''',
     T(9, '= a [h:quality gate]: broken code never reaches users', size=38, color='black'))
beat(p, '''The same file also sets the security headers we talked about. And that's it: HostelSplit is live. The link is in the description, so open it on your phone and try it.''',
     T(11, 'vercel.json also sets the security headers (CSP)', size=32),
     T(12, 'HostelSplit is live: [h:hostelsplit-phi.vercel.app]', size=38, color='black'),
     Stamp(1500, L(12) - 30, 'LIVE', color='green', rot=-8, size=44))

p = page('Real Story: Our First Deploy Was Blocked', 14)
beat(p, '''Here's a real story from this deploy. The very first time HostelSplit went to Vercel, the deploy was blocked. The type check found an error:
TypeScript six did not know what importing a C S S file means. On my laptop, all the tests had passed, but the full type check on Vercel caught it.''',
     Tab(180, 236, [720, 480], 60, [['Commit', 'Vercel result'],
                                   ['1f4eb3f feat: About screen, licence...', 'ERROR: type check failed'],
                                   ['8af7b78 fix: declare .css imports', 'READY: live']], color='blue', size=29,
         colors={(1, 1): 'red', (2, 1): 'green'}, fills={(1, 1): 'pink', (2, 1): 'green'}),
     Code(L(5), ["error TS2882: Cannot find module or type declarations for", "side-effect import of './styles.css'."],
          label='THE ERROR (real)', fill='pink', w=1200))
beat(p, '''The fix was one tiny file that tells TypeScript that C S S imports are fine. I pushed again: the type check, all thirty-three tests, and the build passed,
and the app went live at this address. Broken code never reached a single user. That's exactly why you put checks in front of every deploy.''',
     Code(L(9), ["src/global.d.ts:     declare module '*.css';"], label='THE FIX (one line)', fill='green', w=1200),
     T(12, 'Live: [h:hostelsplit-phi.vercel.app]', size=44, font='bold', color='black'),
     Stamp(1560, L(12) - 20, 'GATE WORKED', color='green', rot=-6, size=36))

p = page('After Launch: Rollback, Logs, Domain', 14)
beat(p, '''Launching is not the end. If a new version has a problem, Vercel lets you roll back to an earlier deployment from the dashboard in a few clicks,
while you fix the bug calmly.''',
     T(0, 'Bad new version? -> [h:roll back] to an earlier deployment in the dashboard', size=34, color='black'))
beat(p, '''Watch what happens: Vercel shows build logs and runtime logs, and you can add simple analytics to see which pages people use.
Most important: add a way for users to send feedback, even just a WhatsApp number or a Google Form.''',
     *Bul(2, 'build logs + runtime logs: what went wrong, and when'),
     *Bul(3, 'simple analytics: which pages people really use'),
     *Bul(4, '[h:a feedback link]: a WhatsApp number or a Google Form is enough'))
beat(p, '''And when you're ready, you can connect your own domain name, like your name dot in, under the project's domain settings.
It looks professional on a resume. But it's optional: the free vercel dot app link works perfectly well.''',
     *Bul(6, 'optional: your own domain (e.g. yourname.in) in Project -> Settings -> Domains'),
     *Bul(7, 'the free .vercel.app link works fine for a portfolio'),
     *Flow(200, 690, ['Launch', 'Feedback', 'Fix & improve', 'New version'], w=330, h=76, gap=70, size=30, color='green'),
     Arr(1500, 780, 370, 780, 'green', curve=-70, label='repeat', size=28))

# ===================================================================================== CH 15: MOBILE APPS
p = chapter(15)

p = page('Three Ways to Make a Mobile App', 15)
beat(p, '''There are three main ways to make a mobile app. The easiest is a P W A, a progressive web app: a website that can be installed on the home screen and work offline.
No app store, no fees. HostelSplit is a P W A.''',
     Tab(180, 240, [330, 620, 200, 420], 66, [['Way', 'What it is', 'Store fee', 'Best for'],
                                             ['PWA', 'web app you install from the browser', 'none', 'most student projects'],
                                             ['React Native + Expo', 'real app in JavaScript/TypeScript', 'yes', 'store apps, phone features'],
                                             ['Flutter', "Google's toolkit, Dart language", 'yes', 'custom UI, one codebase']],
         color='blue', size=28, order='row', fills={(1, 0): 'green'}))
beat(p, '''Second: React Native with Expo. You write a real native app in JavaScript or TypeScript. You can test it on your own phone with the Expo Go app,
and build store-ready apps in the cloud with E A S, so you don't need a Mac just to build an iPhone app. Third: Flutter, Google's toolkit, using the Dart language.''',
     T(9, 'Expo: test on your phone with [h:Expo Go]; build in the cloud with EAS', size=32, color='black'))
beat(p, '''To publish in the stores: Google Play charges a one-time twenty-five dollar fee, and Apple charges ninety-nine dollars every year.
My advice: start with a P W A. Move to Expo or Flutter only when you really need the store or special phone features.''',
     T(11, 'Google Play: [h:$25 one time]    Apple App Store: [h:$99 every year]', size=34, color='black'),
     T(12, 'Advice: start with a PWA; go native only when you need the store', size=34, color='green'))

p = page('Our PWA: Installable & Offline', 15)
beat(p, '''Two files make HostelSplit a P W A. A manifest file gives it a name, colours and icons, so it can be installed.
And a service worker saves the app's files on the phone, so it opens even with no internet.''',
     Img('s7_offline.png', 1490, 200, h=740), Img('icon.png', 1180, 220, w=200, frame='card', rot=4),
     T(0, 'manifest.webmanifest -> name, colours, icons', size=34, color='black'),
     T(1, 'service worker (sw.js) -> saves files for offline', size=34, color='black'))
beat(p, '''We tested it for real: we turned the network off in the test browser and reloaded. The Pondy beach group still opened, with all its data.
On Android Chrome, users get an Install app option. On iPhone, they tap Share, then Add to Home Screen.''',
     T(5, 'Real test: network OFF -> reload -> [h:the group still opens]', size=32, color='black'),
     T(6, 'Android Chrome: "Install app"', size=32), T(7, 'iPhone Safari: Share -> Add to Home Screen', size=32))
beat(p, '''And because all the logic lives in its own tested folder, turning this into a native Expo app later is much easier. Here's the prompt for that.''',
     Prompt(L(9), ['Convert this PWA into an Expo React Native app.', 'Reuse src/lib unchanged: it is pure logic with tests.',
                   'Rebuild the screens with React Native components.'], w=1250, size=26))
