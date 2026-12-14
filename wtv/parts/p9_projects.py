# ===================================================================================== CH 38: PROJECT 1 PORTFOLIO
p = chapter(38, 'Now the four projects, which you can put on your resume. Chapter thirty-eight. Project one: a responsive portfolio website.')

p = page('Project 1: A Responsive Portfolio: The HTML', 38)
beat(p, '''Project one is a personal portfolio website: the first thing a recruiter looks at. It uses only H T M L and C S S, everything from units two and three. The page has a sticky header with navigation links, a hero section with a headline and a button, an about section with skill tags, three project cards, and a contact form. The H T M L is fully semantic: header, nav, main, sections, articles and footer.''',
     CodeFile(L(0) - 4, 'html/portfolio/index.html', 11, 33, size=17, gap=22, w=1000, label='portfolio/index.html (lines 11-33)'),
     ImgW(1230, 250, 490, 'portfolio_desktop.png'))
beat(p, '''Notice the details that make it professional: the meta viewport tag for phones; a meta description for search results; nav links that jump to section I Ds; and a skills list built as a real u l, styled into tags. Good H T M L structure first, then style.''',
     T(0, '[h:semantic]: header · nav · main · section · article · footer', x=1230, y=L(8) + 10, size=22, color='black'),
     T(0, 'links jump to ids: href="#projects"', x=1230, y=L(9) + 10, size=22, color='blue'),
     T(0, 'skills = a real <ul>, styled as tags', x=1230, y=L(10) + 10, size=22, color='blue'),
     T(0, 'viewport + description meta tags', x=1230, y=L(11) + 10, size=22, color='blue'))

p = page('Project 1: The CSS: Variables, Flexbox & Grid', 38)
beat(p, '''The C S S. Line two sets box-sizing border-box everywhere and removes default margins. Line three defines C S S custom properties, variables, for the colours, used later with var. The heading size uses clamp, so it scales smoothly with the screen. The header is a flexbox with space-between, and position sticky, so it stays at the top. The hero has a linear gradient background, and the button lifts up on hover with a transition.''',
     CodeFile(L(0) - 4, 'html/portfolio/style.css', 1, 25, size=15, gap=19, w=1200, label='portfolio/style.css (lines 1-25)'))
beat(p, '''Skills use flex-wrap, so the tags flow onto new lines. The project cards use grid with repeat three, one f r: three equal columns. And the contact form is a grid too. Everything you learned, in about forty-five lines of C S S.''',
     CodeFile(L(10) + 6, 'html/portfolio/style.css', 28, 32, size=15, gap=19, w=1200, label='portfolio/style.css (lines 28-32)'),
     T(0, 'variables: --ink', x=1420, y=L(1), size=24, color='black'), T(0, 'clamp() font', x=1420, y=L(2), size=24, color='black'),
     T(0, 'flex header', x=1420, y=L(3), size=24, color='black'), T(0, 'sticky top: 0', x=1420, y=L(4), size=24, color='black'),
     T(0, 'gradient hero', x=1420, y=L(5), size=24, color='black'), T(0, 'hover transition', x=1420, y=L(6), size=24, color='black'),
     T(0, 'grid: 3 x 1fr', x=1420, y=L(11) + 20, size=24, color='green'), T(0, 'flex-wrap tags', x=1420, y=L(12) + 20, size=24, color='green'))

p = page('Project 1: Mobile View & Deploying on GitHub Pages', 38)
beat(p, '''On a phone, the media query at seven sixty-eight pixels switches the grid to one column and stacks the header. Here's the real phone screenshot from Chrome, at a phone width of three ninety pixels, next to the project cards on desktop. One H T M L file, two layouts, no JavaScript.''',
     ImgH(180, 250, 420, 'portfolio_mobile.png', frame='phone'), ImgW(480, 250, 620, 'portfolio_projects.png'),
     T(0, '390px phone: 1 column', x=180, y=L(9) + 6, size=24, color='grey'), T(0, 'desktop: 3 columns', x=520, y=L(9) + 6, size=24, color='grey'))
beat(p, '''Now put it online for free with GitHub Pages. Create a GitHub repository, push your files with git, then open Settings, Pages, choose deploy from the main branch, and save. In a minute, your site is live at your username dot github dot io slash the repository name. Netlify, Vercel and Cloudflare Pages work the same way. GitHub Pages hosts static sites only: no P H P or Node on the server.''',
     Code(L(10) - 4, ['git init', 'git add . && git commit -m "My portfolio"', 'git branch -M main', 'git remote add origin https://github.com/<you>/portfolio.git', 'git push -u origin main'],
          'push to GitHub', size=21, gap=30, w=900),
     T(0, 'Settings -> Pages ->', x=1160, y=L(10) + 10, size=26, color='black'), T(0, 'Deploy from branch: main', x=1160, y=L(11) + 4, size=26, color='black'),
     T(0, 'https://<you>.github.io/portfolio/', x=1160, y=L(12) + 6, size=22, color='blue', font='mono'),
     T(0, 'also: Netlify · Vercel · Cloudflare Pages', x=1160, y=L(13) + 6, size=24, color='green'), T(0, '[r:static files only]', x=1160, y=L(14) - 4, size=24, color='black'))

# ===================================================================================== CH 39: PROJECT 2 TO-DO
p = chapter(39, 'Chapter thirty-nine. Project two: a JavaScript to-do app.')

p = page('Project 2: State & Rendering', 39)
beat(p, '''Project two is a to-do app in plain JavaScript, using everything from unit four. The key idea, used by React and every modern framework: keep the data in one place, the state, and rebuild the screen from it. Our state is an array of tasks, loaded from localStorage, or empty at first. Save writes it back as JSON. Render clears the list, filters the tasks, creates one l i per task, and updates the count.''',
     CodeFile(L(0) - 4, 'js/todo/app.js', 1, 28, size=15, gap=19, w=1120, label='todo/app.js (lines 1-28)'),
     ImgW(1350, 250, 370, 'todo_all.png'))
beat(p, '''Look at line twenty-two: the task text goes in with textContent, not innerHTML. That's the X S S defence from chapter eighteen: our test added a task that was really an image tag with a script, and zero image elements appeared: the text was shown safely.''',
     T(0, 'line 22: [h:textContent] -> safe', x=1350, y=L(10) + 10, size=24, color='black'),
     T(0, 'XSS test: 0 <img> created', x=1350, y=L(11) + 10, size=24, color='green'),
     T(0, 'state -> render()', x=1350, y=L(12) + 10, size=24, color='blue'), T(0, '(the React idea)', x=1350, y=L(13) + 6, size=24, color='blue'))

p = page('Project 2: Events, Delegation & localStorage', 39)
beat(p, '''The events. On submit, preventDefault stops the page from reloading; the new task is pushed into the array; then save and render. One click listener on the whole list handles both the checkboxes and the delete buttons: event delegation, using closest and matches to find what was clicked. The filter buttons set the filter and re-render. Every change follows the same pattern: update the state, save, render.''',
     CodeFile(L(0) - 4, 'js/todo/app.js', 30, 52, size=15, gap=19, label='todo/app.js (lines 30-52)'))
beat(p, '''The automated test in Chrome: four tasks added and one ticked: three of four tasks left. The filter done showed one item. After a full page reload, still three of four, because localStorage kept the data. Deleting one: two of three. That's a complete, persistent app with no server at all.''',
     OutF(L(9) + 10, 'js/todo/test.out.txt', 0, 7, size=19, gap=25, label='real test in Chrome'),
     Stamp(1550, L(9), 'TESTED', rot=-6))

p = page('Project 2: fetch & async: A Daily Tip', 39)
beat(p, '''Finally, the app loads a study tip from a JSON file with fetch and await, inside try and catch. If the response isn't ok, we throw; if anything fails, the page shows a friendly message instead of crashing. The day of the month, modulo the number of tips, picks today's tip. In a real app, this would be an A P I on a server, like project four.''',
     CodeFile(L(0) - 4, 'js/todo/app.js', 54, 67, size=19, gap=25, label='todo/app.js (lines 54-67)'),
     CodeFile(632, 'js/todo/tips.json', 1, 6, size=19, gap=25, w=900, label='tips.json'))
beat(p, '''Ideas to extend it, for your portfolio: due dates and sorting; drag and drop to reorder; editing a task with a double-click; a dark mode toggle saved in localStorage; or syncing with the REST A P I from project four. Each one is a good interview talking point.''',
     T(0, 'Extend it:', x=1140, y=L(8), size=28, color='black'),
     *[T(0, s, x=1160, y=L(9) + 50 * i, size=25, color='blue') for i, s in enumerate(['· due dates + sorting', '· drag and drop to reorder', '· double-click to edit', '· dark mode (localStorage)', '· sync with Project 4\'s API'])])

# ===================================================================================== CH 40: PROJECT 3 PHP PORTAL
p = chapter(40, 'Chapter forty. Project three: a P H P student portal with login.')

p = page('Project 3: Architecture & Login', 40)
beat(p, '''Project three is a real web application with accounts: a student portal in P H P with a database. Users register and log in; then a protected dashboard lets them add, list and delete students. Six files: d b dot p h p for the connection, helpers and security; register, login, dashboard and logout; and a style sheet. The flow: register, then login, then the dashboard, then logout.''',
     Tab(180, 236, [300, 680], 46, [['File', 'Does'], ['db.php', 'PDO connection, tables, e(), CSRF helpers'], ['register.php', 'validate + password_hash + INSERT'], ['login.php', 'SELECT + password_verify + session'],
                                   ['dashboard.php', 'login guard + CRUD + CSRF'], ['logout.php', 'destroy session + cookie']], color='blue', size=24),
     ImgW(1220, 250, 500, 'php_login.png'),
     Flow(180, L(7), ['register', 'login', 'dashboard\n(CRUD)', 'logout'], w=230, h=76, gap=60, color='green', size=24))
beat(p, '''The register page validates the name, the email with filter-var, and the password length, then stores the user with a prepared INSERT and a password hash. A duplicate email hits the UNIQUE constraint, which we catch and show as a friendly message. Login looks up the email with a prepared statement, checks the password with password-verify, regenerates the session I D, and redirects to the dashboard.''',
     CodeFile(L(9) + 10, 'php/register.php', 8, 19, size=16, gap=20, w=1540, label='register.php (lines 8-19)'))

p = page('Project 3: Dashboard & 13 Automated Tests', 40)
beat(p, '''The dashboard you saw in chapter twenty-eight. Here it is running: logged in as Riya, three students sorted by C G P A, with delete buttons, and a form to add more. Every form includes the hidden C S R F token. To test the whole app automatically, a shell script starts P H P's built-in server and walks through every step with curl, keeping cookies in a jar file, exactly like a browser would.''',
     ImgW(180, 250, 640, 'php_dashboard.png'),
     CodeFile(L(0) - 4, 'php/test_portal.sh', 5, 8, size=15, gap=20, x=900, w=820, wrap=86, label='test_portal.sh (lines 5-8)'))
beat(p, '''Thirteen checks, all passing. Without login, the dashboard redirects to login. Bad registration data shows three errors. A good registration redirects. The same email again is rejected. A wrong password is rejected; the right one redirects to the dashboard. The C S R F token is thirty-two hex characters. Four adds, four rows. A script tag is escaped. A form without the token gets four oh three. After a delete, three rows; Meera is on top; and after logout, the dashboard is locked again.''',
     OutF(L(8) - 10, 'php/test_portal.out.txt', 0, 13, size=16, gap=21, x=900, w=820, wrap=82, label='real output: bash test_portal.sh (PHP 8.3)'),
     Stamp(1550, 110, 'TESTED', rot=-6))

# ===================================================================================== CH 41: PROJECT 4 FULL STACK
p = chapter(41, 'Chapter forty-one. Project four: a full-stack REST app with Node, Express and MongoDB.')

WF = open(os.path.join(HERE, '..', '.github', 'workflows', 'studio.yml')).read().split('\n')
w0 = WF.index('  wttest:')
def wf(text, start=w0):
    '''the real workflow line that contains text (after the wttest job starts)'''
    for i in range(start, len(WF)):
        if text in WF[i]: return WF[i]
    raise KeyError(text)

p = page('Project 4: Full-Stack Architecture', 41)
beat(p, '''Project four puts the whole stack together, the MERN way without the R: a MongoDB database, an Express A P I on Node, and a front end in plain JavaScript with fetch. The browser loads index dot h t m l and client dot j s, served by Express as static files. The client calls the REST A P I with JSON; the A P I validates and talks to MongoDB. Each layer can be replaced: swap the front end for React, and the A P I doesn't change.''',
     Box(180, 260, 420, 200, None, 'blue', fill='sky'), T(0, 'Browser', x=200, y=300, size=28, color='blue'), T(0, 'index.html + client.js', x=200, y=350, size=24, color='black'),
     T(0, 'fetch() + JSON', x=200, y=390, size=24, color='black'),
     Box(740, 260, 440, 200, None, 'green', fill='green'), T(0, 'Express API (Node)', x=760, y=300, size=28, color='green'), T(0, 'app.js: routes, validation', x=760, y=350, size=24, color='black'),
     T(0, 'express.static(public)', x=760, y=390, size=24, color='black'),
     Box(1320, 260, 400, 200, None, 'red', fill='pink'), T(0, 'MongoDB', x=1340, y=300, size=28, color='red'), T(0, 'college.students', x=1340, y=350, size=24, color='black'),
     Arr(604, 340, 736, 340, 'black', 'HTTP + JSON', both=True), Arr(1184, 340, 1316, 340, 'black', 'driver', both=True))
beat(p, '''To run it yourself: install Node and MongoDB, or use a free MongoDB Atlas cloud database. In the api folder, run npm install, set the MONGO underscore U R L environment variable if your database isn't local, and run npm start. Open localhost three thousand. Our package dot json defines the start script.''',
     Code(L(8), ['cd node/api', 'npm install', 'export MONGO_URL="mongodb+srv://<user>:<password>@<cluster>/"   # only for a cloud database', 'npm start          # -> API ready on http://localhost:3000'],
          'run it', size=22, gap=32),
     T(13, 'local MongoDB (port 27017) or free [h:MongoDB Atlas] · open http://localhost:3000', size=27, color='black'))

p = page('Project 4: The fetch Client', 41)
beat(p, '''The client. Load sends GET with sort equals C G P A, receives JSON, and builds the table rows. Again, names go in with textContent, never innerHTML, so the data can't inject code. Each delete button sends a DELETE request with that student's I D, then reloads the list. The form's submit handler sends POST with a JSON body and the Content-Type header, then shows validation errors from the A P I, or clears the form and reloads.''',
     CodeFile(L(0) - 4, 'node/api/public/client.js', 1, 32, size=14, gap=18, w=1140, label='public/client.js'),
     ImgW(1360, 250, 360, 'srv_api_client.png'))
beat(p, '''This is the same pattern as every modern web app: the server is a JSON A P I, and the front end renders the data. The screenshot is from the GitHub test run: after the tests, two students were left, Meera and Arjun, sorted by C G P A.''',
     T(0, 'GET  -> list', x=1360, y=L(6), size=24, color='blue', font='mono'), T(0, 'POST -> create', x=1360, y=L(7), size=24, color='blue', font='mono'),
     T(0, 'DELETE -> remove', x=1360, y=L(8), size=24, color='blue', font='mono'), T(0, 'textContent: safe', x=1360, y=L(9) + 10, size=24, color='green'))

p = page('Project 4: Automated Testing on GitHub Actions', 41)
beat(p, '''How do we know it works? Continuous integration. Every time I push with a tag in the commit message, GitHub Actions starts a fresh Linux machine, starts a real MongoDB eight database as a service, installs Node, runs the MongoDB demo, starts the A P I, and runs the test script. Here are the real lines from our workflow file. The same job also builds the Java WAR and tests it on Tomcat.''',
     Code(L(0), [wf('  wttest:'), wf('runs-on:'), wf('services:'), wf('mongo:'), wf('image: mongo:8'), wf("ports: ['27017:27017']"), wf('- name: Express + MongoDB'),
                 wf('npm install --no-audit'), wf('node mongo_ops.js'), wf('(node app.js'), wf('bash test_api.sh')], '.github/workflows/studio.yml (real lines)', size=19, gap=26, w=1060),
     OutF(L(0), 'node/api/test_api.out.txt', 0, 13, size=16, gap=21, x=1300, w=420, label='real result'))
beat(p, '''Why this matters: professional teams never ship untested code. Tests run automatically on every change, so bugs are caught early, like the J D B C driver bug we found. Putting a CI badge and tests in your GitHub projects tells recruiters you work like a professional.''',
     T(12, 'CI = [h:test automatically on every push] · catches bugs early (our JDBC driver bug!)', size=27, color='black'),
     T(13, 'Add tests + CI to your GitHub projects: recruiters notice', size=28, color='green'),
     Stamp(1550, L(13), 'TESTED', rot=-6))
