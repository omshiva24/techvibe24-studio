# ===================================================================================== STEP 8: GITHUB AND GOING LIVE
chapter(8, 'Step eight. GitHub, and going live.')

p = page('README and LICENSE', 8)
beat(p, '''Before uploading, add two small files. The README is the front door of your GitHub project. Recruiters read it first. Ours says what the app does, gives the live link, explains why I made it, lists the features, and explains how the three files work.''',
     *Card(L(0) - 4, ['# Front Page Maker', 'Make a neat front page in one minute.', '**Live app:** https://' + LIVE, '![screenshot](screenshot.png)',
                      '## Why I made this', '## Features', '## How it works', '## Author', '## Licence'],
           'README.md', w=1000, size=24, gap=36, fill='sky', color='blue', lab_color='blue'))
beat(p, '''Add a screenshot too. A picture sells your project in one second, so people actually click your link.''',
     ImgW(1260, 250, 580, 'app_logo.png'))
beat(p, '''The LICENSE file decides what other people may do with your code. I chose all rights reserved: people can view the code and use the app, but copying it needs my permission. If you want others to reuse your code freely, choose the MIT licence instead. GitHub can add it for you.''',
     *Card(L(8) + 10, ['Copyright (c) 2026 P Om Shiva.', 'All rights reserved.', 'You may view the code and use the app.', 'Copying or reusing it needs my written permission.'],
           'LICENSE', w=1000, size=24, gap=36, fill='pink', color='red', lab_color='red'),
     T(9, 'All rights reserved = ask me first', x=1260, size=30, color='red'),
     T(10, 'MIT = anyone may reuse it', x=1260, size=30, color='green'),
     Stamp(1500, 120, 'README', rot=-6))

p = page('Pushing the Code to GitHub', 8)
beat(p, '''Now GitHub. Go to github dot com slash new, and create a repository called front page maker. Make it public, and leave add a README unticked, because we already have one.''',
     *Flow(180, L(0) - 10, ['github.com/new', 'name: front-page-maker', 'Public', 'no README'], w=380, h=76, gap=50, color='blue', size=28, fill='sky'))
beat(p, '''Then open a terminal in your project folder, and run these commands. git init starts tracking the folder. git add dot picks every file. git commit saves a snapshot with a message. git branch dash M main names the branch main.''',
     *Code(L(2) + 10, ['git init', 'git add .', 'git commit -m "Front Page Maker: first version"', 'git branch -M main',
                       'git remote add origin https://github.com/YOUR-NAME/front-page-maker.git', 'git push -u origin main'],
           'terminal (inside the front-page-maker folder)', w=1240, size=24, gap=40),
     HLx(180, L(2) + 10, 40, 0, 4, 1240))
beat(p, '''git remote add origin tells git where your GitHub repository is. Use your own username here. And git push sends everything up. Refresh GitHub, and your code is there.''',
     HLx(180, L(2) + 10, 40, 4, 2, 1240, 'pink'),
     T(9, 'init = start · add = pick files · commit = snapshot · push = upload', size=30, color='blue'))
beat(p, '''One tip before your first commit. Set your name and email with git config. That name appears on every commit, and recruiters see it on your profile. So use your real name.''',
     *Code(L(10) + 10, ['git config --global user.name "Your Name"', 'git config --global user.email "you@example.com"'], 'once per computer', w=1240, size=24, gap=40),
     Stamp(1500, 120, 'git push', rot=-6))

p = page('Deploying on Vercel', 8)
beat(p, '''Now let's put it on the internet, for free. Go to vercel dot com, and sign in with GitHub. Click add new, then project. Find front page maker in the list, and click import.''',
     *Flow(180, L(0) - 10, ['vercel.com', 'sign in with GitHub', 'Add New → Project', 'Import repo', 'Deploy'], w=300, h=76, gap=40, color='blue', size=26, fill='sky'))
beat(p, '''For framework, choose other. There's no build command, because this is plain HTML, CSS and JavaScript. Vercel serves the files exactly as they are. Click deploy, and in about twenty seconds, it's live, with its own link.''',
     T(2, 'Framework preset: Other  ·  Build command: none (plain HTML, CSS, JS)', size=31, color='black'),
     ImgW(180, L(3) + 10, 900, 'app_logo.png'))
beat(p, '''Here's ours: front page maker dash omshiva dot vercel dot app. In the project's domain settings, you can pick any free name ending in vercel dot app, if no one else has it.''',
     T(4, LIVE, x=1150, size=32, font='bold', color='red'),
     T(5, 'Settings → Domains: pick any free', x=1150, size=28, color='blue'),
     T(6, 'name.vercel.app', x=1150, size=28, color='blue'))
beat(p, '''And the best part: from now on, every git push to main updates the live site automatically. Fix a typo, push, and a few seconds later, the whole world sees the new version.''',
     *Flow(1150, L(8), ['edit code', 'git push', 'live!'], w=200, h=70, gap=40, color='green', size=28, fill='green'),
     T(11, 'Every push to main', x=1150, size=30, color='green'), T(12, 'redeploys automatically', x=1150, size=30, color='green'),
     Stamp(1500, 120, 'LIVE!', rot=-6))

p = page('Make It Your Own', 8)
beat(p, '''You've built a real project. Now make it yours. Here are some ideas. Add fields like roll number and section. Add more page styles. Add an index page for lab records, with experiment names and dates. Or add a dark mode for the form.''',
     S(0, 'Ideas to upgrade it:'),
     *Bul(1, 'more fields: roll number, section, batch'), *Bul(2, 'more page styles: your college colours'),
     *Bul(3, 'a lab-record INDEX page: experiment names and dates'), *Bul(4, 'dark mode for the form'))
beat(p, '''Then put it on your resume like this: Front Page Maker, a web app that makes printable A4 front pages, built with HTML, CSS and JavaScript, live on Vercel, with your GitHub link. That's much stronger than another to-do list.''',
     Box(180, L(6) - 40, 1560, 130, None, 'blue', fill='sky'),
     T(6, 'Front Page Maker | HTML, CSS, JavaScript | live on Vercel', x=210, size=32, font='bold', color='black'),
     T(7, 'Web app that makes printable A4 front pages; live preview, PDF export, saved details.', x=210, size=29, color='blue'))
beat(p, '''Try the live app, and see the full code on GitHub. Both links are in the description. If this helped, like the video, subscribe to TechVibe twenty-four, and comment which mini project you want next. See you in the next one.''',
     T(9, 'Live app: ' + LIVE, size=32, font='bold', color='red'),
     T(10, 'Code: ' + REPO, size=32, font='bold', color='red'),
     T(12, 'Like · Subscribe to @TECHVIBE24 · Comment your next mini project idea', size=30, color='blue'),
     T(14, 'Made by P Om Shiva, M.Tech CSE (2nd year), Pondicherry University · Voiceover is AI-generated', size=24, color='grey'),
     Stamp(1480, 110, 'YOUR TURN', rot=-6))

p = page('Now build yours!', 8, kind='outro')
beat(p, '''Now go and build yours. See you in the next video.''')
