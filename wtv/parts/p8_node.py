# ===================================================================================== CH 35: NODE.JS
p = chapter(35, 'Unit eight: Node.js, Express, MongoDB and security. Chapter thirty-five. Node.js fundamentals.')

p = page('What Is Node.js? The Event Loop & Non-Blocking I/O', 35)
beat(p, '''Node.js runs JavaScript outside the browser, on servers. Ryan Dahl created it in 2009 by taking Chrome's V 8 engine and adding libraries for files, networks and more. Its big idea is non-blocking I O. Node runs your JavaScript on a single thread with an event loop. When it needs slow work, like reading a file or a database, it hands that to the system and keeps going. When the work finishes, its callback is queued and the event loop runs it. So one thread can serve thousands of users at once.''',
     Box(180, 260, 220, 70, 'request 1', 'blue', size=24, fill='sky'), Box(180, 345, 220, 70, 'request 2', 'blue', size=24, fill='sky'), Box(180, 430, 220, 70, 'request 3', 'blue', size=24, fill='sky'),
     Ell(520, 290, 330, 180, 'event loop\n(1 thread: your JS)', 'green', size=26, fill='green'), Box(1000, 290, 380, 180, 'libuv thread pool + OS\nfiles, network, DNS...', 'black', size=24, fill='grey'),
     *[Arr(404, 295 + 85 * i, 516, 380) for i in range(3)], Arr(854, 350, 996, 350, 'black', 'slow I/O', ly=-14), Arr(996, 420, 854, 420, 'red', 'callback queued', ly=34),
     T(0, 'good for: APIs, chat, real-time', x=1420, y=L(1), size=24, color='green'), T(0, '(I/O-heavy work)', x=1420, y=L(2) - 6, size=24, color='green'),
     T(0, 'not for: heavy CPU work', x=1420, y=L(3) + 10, size=24, color='red'), T(0, '(it blocks the one thread)', x=1420, y=L(4) + 4, size=24, color='red'))
beat(p, '''See it happen. This program asks to read a file with a callback, then prints line two. Node does not wait: line two prints first, then the callback prints three lines. Then the promise version with await prints the file content. Blocking code, like readFileSync, stops everything until it finishes: fine in a start-up script, bad in a server. Our demos ran on Node twenty-two, an L T S, long-term support, release.''',
     CodeFile(L(6) + 10, 'node/core/files.js', 4, 17, size=18, gap=24, w=1020, label='files.js (lines 4-17)'),
     OutF(L(6) + 10, 'node/core/files.out.txt', 0, 4, size=18, gap=26, x=1240, w=480, wrap=42, label='real output (Node 22)'),
     T(14, '[h:non-blocking]: start the I/O, keep going, run the callback later · [r:readFileSync] blocks', size=26, color='black', y=L(14) + 6))

p = page('Modules, NPM & the REPL', 35)
beat(p, '''Node organises code in modules. Each file is a module. Module dot exports says what a file shares; require loads it. Our math dot j s exports add and percent; modules dot j s requires it, plus two built-in modules: os and path. The newer standard, E S modules, uses import and export instead, and works in Node too. The output: add two three is five; forty-three out of fifty is eighty-six percent; the extension of report dot pdf is dot pdf.''',
     CodeFile(L(0) - 4, 'node/core/math.js', 1, 4, size=19, gap=25, label='math.js'),
     CodeFile(L(3) + 10, 'node/core/modules.js', 1, 8, size=19, gap=25, w=1060, label='modules.js'),
     OutF(L(3) + 10, 'node/core/modules.out.txt', 0, 4, size=17, gap=24, x=1270, w=450, wrap=40, label='real output'))
beat(p, '''N P M, the Node Package Manager, installs libraries. Npm init creates package dot json, which lists your dependencies; npm install express downloads them into node modules and records exact versions in package-lock dot json. Version numbers are major dot minor dot patch. A caret means compatible updates: caret five point one point zero allows anything from five point one point zero up to, but not including, six. That's why npm installed express five point three point zero on GitHub. A tilde allows only patch updates. And the REPL, Read Evaluate Print Loop, lets you try JavaScript instantly: type node.''',
     Tab(180, L(9) - 4, [420, 560], 42, [['package.json', 'installed (npm ls on GitHub)'], ['"express": "^5.1.0"', 'express@5.3.0'], ['"mongodb": "^6.10.0"', 'mongodb@6.22.0']], color='blue', size=24),
     T(0, '[h:^5.1.0] = ≥ 5.1.0 and < 6.0.0 · [h:~5.1.0] = ≥ 5.1.0 and < 5.2.0', x=180, y=L(13), size=26, color='black'),
     T(0, 'npm init · npm install · npm run start · npx', x=180, y=L(14), size=26, color='green'),
     OutF(L(9) - 4, 'node/core/repl.out.txt', 0, 12, size=16, gap=21, x=1250, w=470, label='real REPL session'))

p = page('Events & Callbacks', 35)
beat(p, '''Events are the heart of Node. An EventEmitter lets you name events, listen with on, and fire them with emit. Many listeners can listen to the same event. Once adds a listener that runs only one time. Node's own objects, like servers and streams, are event emitters: a server emits request, a stream emits data and end.''',
     CodeFile(L(0) - 4, 'node/core/events.js', 2, 14, size=18, gap=24, label='events.js (lines 2-14)'),
     OutF(L(7) - 4, 'node/core/events.out.txt', 0, 5, size=21, gap=28, w=760, label='real output'))
beat(p, '''The output: exam started printed once, because the second start was ignored. Riya's ninety-three triggered both listeners, so she got the O grade message; Arjun's seventy-eight triggered only the first. And there are two listeners for submit. Node callbacks follow the error-first style: the first argument is an error, or null if everything worked, as in our file example. Too many nested callbacks lead to callback hell, which is why promises and async-await took over.''',
     T(0, '[h:on] (listen) · [h:once] (one time) · [h:emit] (fire)', x=1000, y=L(8), size=26, color='black'),
     T(0, 'error-first callback:', x=1000, y=L(9) + 10, size=26, color='black'), M(1000, L(10) + 6, '(err, data) => { if (err) ... }', size=22, color='blue'),
     T(0, 'nested callbacks = [r:callback hell]', x=1000, y=L(11) + 14, size=26, color='black'), T(0, '-> promises, async/await', x=1000, y=L(12) + 10, size=26, color='green'))

p = page('A Web Server with the http Module', 35)
beat(p, '''Node can be the web server itself, with no Apache. The built-in h t t p module's createServer takes a function that runs for every request, with a request object and a response object. We parse the U R L, then route by method and path: slash returns H T M L, slash A P I slash students returns JSON, and anything else returns four oh four. WriteHead sets the status and headers; end sends the body. Listen starts the server on port three thousand.''',
     CodeFile(L(0) - 4, 'node/core/server.js', 1, 20, size=18, gap=24, label='server.js (lines 1-20)'))
beat(p, '''The real test: H T M L with status two hundred, JSON with status two hundred, and four oh four for an unknown path. It works, but routing with if-else gets painful as the app grows: no easy U R L parameters, no body parsing, no middleware. That's exactly what Express adds.''',
     OutF(L(9) + 20, 'node/core/server.out.txt', 0, 4, size=17, gap=24, wrap=110, label='real output (requests to the server)'),
     T(14, 'Plain http: routing by hand · no :params · no body parsing -> use [h:Express]', size=27, color='black'))

# ===================================================================================== CH 36: EXPRESS, REST, MONGODB
p = chapter(36, 'Chapter thirty-six. Express, REST A P Is and MongoDB.')

p = page('Express: Routing & Middleware', 36)
beat(p, '''Express is the most popular Node web framework. Version five, which we use, handles errors in async routes automatically. An Express app is a pipeline of middleware: functions that get the request, the response, and next. Each one can change the request, send a response, or call next to pass it on. Our three: express dot json parses JSON bodies; express dot static serves the front-end files; and a tiny logger prints each request. The last two app dot use lines catch unknown routes with four oh four, and errors with five hundred.''',
     CodeFile(L(0) - 4, 'node/api/app.js', 5, 11, size=19, gap=25, label='app.js (lines 5-11)'),
     CodeFile(L(4) + 14, 'node/api/app.js', 62, 63, size=19, gap=25, label='app.js (lines 62-63)'),
     Flow(180, L(7) + 10, ['request', 'express.json()', 'express.static', 'logger', 'route handler', '404 / error'], w=220, h=64, gap=44, color='blue', size=22))
beat(p, '''Routing: app dot get, post, put and delete match a method and a path. A colon in the path, like colon id, is a route parameter, read with req dot params dot id. Query strings arrive in req dot query. The response helpers: res dot json sends JSON, res dot status sets the status code, and res dot end ends with no body. The server's real log on GitHub shows every request passing through our logger.''',
     Tab(180, L(10) - 4, [420, 580], 42, [['Express', 'Meaning'], ['app.get("/api/students/:id")', 'route + parameter'], ['req.params.id · req.query.branch', ':id · ?branch=CSE'],
                                         ['req.body', 'parsed JSON (express.json)'], ['res.status(201).json(obj)', 'status + JSON']], color='blue', size=23),
     OutF(L(10) - 4, 'node/api/server_log.out.txt', 0, 9, size=16, gap=20, x=1260, w=460, wrap=42, label='real request log'))

p = page('The REST API Code', 36)
beat(p, '''Here's the full A P I. GET slash A P I slash students lists students, with an optional branch filter and C G P A sort. GET with an I D returns one, four hundred for an invalid I D, four oh four if missing. POST validates the body, inserts, and returns two oh one Created with the new document. PUT validates and updates with dollar set. DELETE removes one and returns two oh four, no content. Every route is async and uses await with the MongoDB driver.''',
     CodeFile(L(0) - 4, 'node/api/app.js', 24, 60, size=15, gap=19, w=1160, label='app.js (lines 24-60)'))
beat(p, '''And the proof: the automated test, run on GitHub against a real MongoDB eight database, passed all twelve checks, from create to delete to the four oh four for a deleted student. The front end, a plain H T M L page with fetch, lists the students and can add or delete them: this screenshot is from the same test run.''',
     OutF(L(0) - 4, 'node/api/test_api.out.txt', 0, 13, size=15, gap=20, x=1380, w=340, label='real test (GitHub)'),
     ImgW(1380, L(9) + 10, 340, 'srv_api_client.png'))

p = page('MongoDB: Documents & Collections', 36)
beat(p, '''MongoDB is a NoSQL database. Instead of tables with fixed columns, it stores documents: JSON-like objects, saved in a binary format called B SON. Documents live in collections, and collections in databases. Documents in one collection can have different fields, and can contain arrays and nested objects. Every document gets a unique underscore i d, an ObjectId, like the ones in our request log. Here's the mapping from S Q L words to MongoDB words.''',
     Tab(180, 236, [400, 400], 48, [['SQL', 'MongoDB'], ['database', 'database'], ['table', 'collection'], ['row', 'document (BSON)'], ['column', 'field'], ['primary key', '_id (ObjectId)'],
                                   ['JOIN', '$lookup (aggregation)']], color='blue', size=26),
     Card(236, ['{', '  "_id": ObjectId("6b1bd1fb9a14e660cd44199c"),', '  "name": "Meera Iyer",', '  "branch": "CSE",', '  "cgpa": 9.6,', '  "skills": ["Java", "Node.js"]', '}'],
          'a document', x=1040, w=680, size=22, gap=34, fill='green', color='black', lab_color='green'))
beat(p, '''Creating data. The database and collections are created automatically on the first write. InsertMany adds several documents at once: four students and three courses. CountDocuments returned four. SQL versus NoSQL in one line: S Q L databases have fixed schemas and strong relations, great for banking; MongoDB is flexible and scales out easily, great for fast-changing apps.''',
     CodeFile(L(8) + 6, 'node/api/mongo_ops.js', 6, 22, size=15, gap=19, w=1260, label='mongo_ops.js (lines 6-22)'),
     OutF(L(8) + 6, 'node/api/mongo_ops.out.txt', 0, 1, size=18, gap=24, x=1480, w=240, label='real output'))

p = page('MongoDB Query, Sort, Update, Delete & Join', 36)
beat(p, '''Querying. Find takes a filter: C G P A dollar g t eight point five means greater than eight point five. A projection picks the fields to return. Sort minus one means descending, and limit three keeps the top three. Updates use operators: dollar set replaces a value, dollar inc increases one. Our updateMany added point one to every C S E student, so Riya went from nine point one to nine point two. DeleteOne removed Kiran: the count dropped to three.''',
     CodeFile(L(0) - 4, 'node/api/mongo_ops.js', 24, 36, size=15, gap=19, label='mongo_ops.js (lines 24-36)'),
     OutF(L(6), 'node/api/mongo_ops.out.txt', 1, 5, size=18, gap=24, w=1000, label='real output (MongoDB 8 on GitHub)'),
     Tab(1240, L(6), [220, 260], 38, [['$gt $lt', 'greater / less'], ['$in', 'one of a list'], ['$set', 'set a field'], ['$inc', 'add to a number']], color='blue', size=22, hdr=False))
beat(p, '''And a join. MongoDB joins with the aggregation pipeline: dollar lookup matches each student's course code with the courses collection, dollar unwind flattens the result, dollar project picks the fields, and dollar sort orders them. The output shows each student with their course title and credits: the same result as a S Q L JOIN.''',
     CodeFile(L(10) + 6, 'node/api/mongo_ops.js', 38, 43, size=16, gap=21, w=1000, label='mongo_ops.js (lines 38-43): JOIN'),
     OutF(L(10) + 6, 'node/api/mongo_ops.out.txt', 5, 9, size=15, gap=21, x=1220, w=500, wrap=55, label='real output'))

# ===================================================================================== CH 37: SECURITY & PERFORMANCE
p = chapter(37, 'Chapter thirty-seven. Web security and performance.')

p = page('The OWASP Top 10 (2025)', 37)
OW = ['Broken Access Control', 'Security Misconfiguration', 'Software Supply Chain Failures', 'Cryptographic Failures', 'Injection (SQL, XSS...)', 'Insecure Design',
      'Authentication Failures', 'Software or Data Integrity Failures', 'Security Logging & Alerting Failures', 'Mishandling of Exceptional Conditions']
beat(p, '''Security is part of every web developer's job. The standard reference is the OWASP Top 10, a list of the most critical web application risks. The current edition is 2025, the first update since 2021. Number one is still broken access control: users reaching data or actions they shouldn't, like changing an I D in the U R L to see someone else's record. Two: security misconfiguration. Three, new: software supply chain failures: risky libraries and build tools. Then cryptographic failures, and injection, which includes S Q L injection and cross-site scripting.''',
     Tab(180, 236, [130, 700], 48, [['#', 'OWASP Top 10:2025']] + [[f'A{i + 1:02d}', s] for i, s in enumerate(OW[:5])], color='blue', size=26,
         fills={(5, 1): 'yellow'}))
beat(p, '''Then insecure design, authentication failures, software or data integrity failures, security logging and alerting failures, and, new in 2025, mishandling of exceptional conditions: like crashing or leaking details on unexpected errors. Our error handlers return clean messages for exactly this reason. You'll see the classic attacks next, with the defences we built and tested.''',
     Tab(1050, 236, [130, 540], 48, [['#', '(continued)']] + [[f'A{i + 6:02d}', s] for i, s in enumerate(OW[5:])], color='black', size=24),
     T(9, 'Source: owasp.org/Top10/2025 · updated about every four years · previous: 2021', size=26, color='grey'),
     Stamp(1550, L(10) + 20, 'MODERN', rot=-6))

p = page('XSS, SQL Injection & CSRF: Defences We Tested', 37)
beat(p, '''Three attacks you must be able to explain. Cross-site scripting, X S S: the attacker gets their script into your page, for example in a comment, and it runs in other users' browsers, stealing sessions. Defence: escape output, and never put user text into innerHTML. S Q L injection: user input changes your S Q L. Defence: prepared statements. Cross-site request forgery, C S R F: another site makes your logged-in browser send a request. Defence: random tokens, and SameSite cookies.''',
     Tab(180, 236, [300, 560, 680], 50, [['Attack', 'Defence', 'Where we tested it'], ['XSS', 'escape output, textContent, c:out', 'PHP portal: 1 escaped, 0 raw · servlet: &lt;b&gt;'],
                                        ['SQL injection', 'prepared statements', 'injection.php: 1 row -> 0 rows'], ['CSRF', 'secret token + SameSite cookie', 'PHP: no token -> 403 Forbidden'],
                                        ['Session fixation', 'regenerate the session ID', 'login.php: session_regenerate_id'], ['Weak passwords', 'password_hash (bcrypt)', 'register.php']],
         color='blue', size=24),
     Stamp(1550, 110, 'MOST ASKED', rot=-6))
beat(p, '''And broken access control, the number one risk, needs a check on the server for every request: is this user logged in, and allowed to see this record? Our dashboard redirects to login when there's no session, and the test confirmed it, before and after logout. Golden rules: never trust the client; validate input on the server; escape output; use H T T P S everywhere; and keep your libraries updated.''',
     T(9, 'Access control: check on the [h:server], every request (dashboard.php line 3: no session -> login)', size=27, color='black'),
     T(11, 'Golden rules: [h:never trust the client] · validate input · escape output · HTTPS · update libraries', size=27, color='green'))

p = page('HTTPS, Cookies, CORS & Secrets', 37)
beat(p, '''H T T P S everywhere. It needs a T L S certificate, and Let's Encrypt gives them free. The H S T S header tells browsers to always use H T T P S for your site. Cookies: HttpOnly, Secure and SameSite, as we set. Passwords: never stored in plain text, only slow, salted hashes like bcrypt or Argon2. Secrets like database passwords and A P I keys never go in your code or Git repository: put them in environment variables, like our MONGO underscore U R L.''',
     Tab(180, 236, [400, 1140], 50, [['Topic', 'Do this'], ['HTTPS', 'TLS certificate (Let\'s Encrypt is free) + HSTS header'], ['Cookies', 'HttpOnly · Secure · SameSite=Lax or Strict'],
                                    ['Passwords', 'bcrypt / Argon2 hashes (PHP password_hash)'], ['Secrets', 'environment variables (process.env.MONGO_URL), never in Git'],
                                    ['CORS', 'allow only the origins you trust (Access-Control-Allow-Origin)'], ['Headers', 'Content-Security-Policy · X-Content-Type-Options: nosniff']],
         color='blue', size=25))
beat(p, '''Two more headers worth knowing. Content Security Policy tells the browser which scripts may run: a strong second wall against X S S. And frame-ancestors stops clickjacking, as we saw with iframes. For Express, the helmet package sets these headers in one line. Security isn't one feature; it's layers.''',
     T(10, '[h:Content-Security-Policy]: which scripts may run (stops most XSS) · frame-ancestors: stops clickjacking', size=27, color='black'),
     T(11, 'Express: the [h:helmet] package sets security headers in one line', size=27, color='black'),
     T(12, 'Security = layers (defence in depth)', size=29, color='green'))

p = page('Web Performance & SEO', 37)
beat(p, '''Speed matters: slow pages lose users. Google measures it with Core Web Vitals. Largest Contentful Paint, how fast the main content appears: good is two and a half seconds or less. Interaction to Next Paint, how fast the page responds to a click: good is two hundred milliseconds or less; it replaced First Input Delay in 2024. And Cumulative Layout Shift, how much the page jumps around: good is point one or less. Setting image width and height, as we did, prevents layout shift.''',
     Tab(180, 236, [560, 340, 640], 50, [['Core Web Vital', 'Good', 'Measures'], ['LCP: Largest Contentful Paint', '≤ 2.5 s', 'loading speed'], ['INP: Interaction to Next Paint', '≤ 200 ms', 'responsiveness (replaced FID, 2024)'],
                                        ['CLS: Cumulative Layout Shift', '≤ 0.1', 'visual stability']], color='blue', size=25),
     T(6, 'Speed-ups: compress images (WebP, AVIF) · lazy loading · minify CSS/JS · caching (Cache-Control) · CDN · HTTP/2-3 · fewer requests (sprites)', size=24, color='black'))
beat(p, '''S E O, search engine optimisation, helps people find you. The basics we already used: a unique title and meta description; one h1 and headings in order; semantic H T M L; alt text on images; a mobile-friendly, responsive layout; H T T P S; and speed. Add a sitemap dot xml listing your pages, and robots dot txt to guide crawlers. Measure everything with Lighthouse in Chrome DevTools.''',
     Tab(180, L(8), [770, 770], 46, [['On the page', 'On the site'], ['<title> + <meta name="description">', 'sitemap.xml · robots.txt'], ['one <h1>, headings in order', 'HTTPS · mobile-friendly'],
                                    ['semantic HTML + alt text', 'fast (Core Web Vitals)']], color='black', size=25),
     T(13, 'Measure: [h:Lighthouse] (Chrome DevTools) · PageSpeed Insights', size=28, color='green'))
