# ===================================================================================== STEP 7: PUT IT ONLINE
chapter(7, 'Step seven. Put it online.')

p = page('A README That Sells Your Project', 7)
beat(p, '''A project that lives only on your laptop doesn't exist for anyone else. So put it on GitHub, with a good README. The README is the first thing a recruiter reads, so make it answer five questions.''',
     *Card(L(0) + 6, ['# Attendance Planner', 'Know how many classes you can miss...', '**Live app:** https://' + LIVE, '![screenshot](screenshot.png)',
                      '## Why I made this', '## Features', '## The maths', '## How it works', '## Licence'],
           'README.md', w=980, size=24, gap=40, fill='sky', color='blue', lab_color='blue'))
beat(p, '''What is it? Can I try it right now? That's the live link. What does it look like? Add a screenshot. Why did you make it? And how does it work? Five answers, and your project looks professional.''',
     T(0, 'A README answers:', x=1230, size=34, font='bold', color='black'),
     T(1, '1. What is it?', x=1230, size=32, color='blue'), T(2, '2. Can I try it? (live link)', x=1230, size=32, color='blue'),
     T(3, '3. What does it look like?', x=1230, size=32, color='blue'), T(4, '4. Why did you make it?', x=1230, size=32, color='blue'),
     T(5, '5. How does it work?', x=1230, size=32, color='blue'))
beat(p, '''And choose a licence. All rights reserved means people can look, but they must ask you before copying. MIT means anyone can reuse your code. Pick what you want, but always pick one.''',
     T(9, 'LICENSE:', size=34, font='bold', color='black'),
     T(10, 'All rights reserved = look, but ask me before copying', size=32, color='red'),
     T(11, 'MIT = anyone may reuse it', size=32, color='green'),
     Stamp(1500, 110, 'README', rot=-6))

p = page('GitHub, Then a Free Live Link', 7)
beat(p, '''Then push your code. Create an empty repository on GitHub, and run these commands inside your project folder. Init starts tracking the folder. Add and commit save a snapshot. And push uploads it.''',
     *Code(L(0) + 6, ['git init', 'git add .', 'git commit -m "Attendance Planner: first version"', 'git branch -M main',
                      'git remote add origin https://github.com/YOUR-NAME/attendance-planner.git', 'git push -u origin main'],
           'terminal (inside your project folder)', w=1300, size=24, gap=40))
beat(p, '''Now get a live link. For a web project, sign in to Vercel with GitHub, import the repository, and click deploy. In under a minute, it's on the internet. Ours is attendance planner dash omshiva dot vercel dot app. And every new push updates the site automatically.''',
     *Flow(180, L(6) - 10, ['vercel.com', 'sign in with GitHub', 'import repo', 'Deploy'], w=330, h=72, gap=50, color='blue', size=28, fill='sky'),
     T(8, LIVE, size=36, font='bold', color='red'),
     T(9, 'Every git push to main -> the live site updates by itself.', size=32, color='green'))
beat(p, '''Python projects can go live on Streamlit Cloud or Hugging Face Spaces, in the same way. So there's no excuse: every project you make should have a link that anyone can open.''',
     T(11, 'Python / ML demos: Streamlit Cloud or Hugging Face Spaces.', size=32, color='blue'),
     T(12, 'Every project should have a link anyone can open.', size=36, font='bold', color='red'),
     Stamp(1500, 110, 'LIVE!', rot=-6))
