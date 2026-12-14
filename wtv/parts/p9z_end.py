# ===================================================================================== CH 42: ROADMAP
p = chapter(42, 'Chapter forty-two. The web developer roadmap: what to learn next.')

p = page('Front End, Back End or Full Stack: What Next?', 42)
beat(p, '''You now know the foundations of the whole web. Here's a roadmap for what comes next. Front-end path: modern C S S like Tailwind, TypeScript, then one framework, React is the most in demand, and testing. Back-end path: pick one language and go deep: Node with Express, Java with Spring Boot, P H P with Laravel, or Python with Django; plus S Q L databases, REST and authentication. Both paths share: Git and GitHub, the command line, deployment and the cloud, and security.''',
     Flow(180, L(0) + 10, ['HTML, CSS,\nJavaScript', 'Git +\nGitHub', 'React or\nAngular', 'Node / Java /\nPHP / Python', 'SQL +\nMongoDB', 'deploy +\ncloud'], w=220, h=90, gap=44, color='blue', size=22),
     Tab(180, L(3), [380, 580, 580], 46, [['Role', 'Main skills', 'Build'], ['Front-end developer', 'HTML, CSS, JS, TypeScript, React', 'UIs, single-page apps'],
                                         ['Back-end developer', 'Node / Spring Boot / Laravel, SQL, REST', 'APIs, databases, auth'], ['Full-stack developer', 'both + deployment', 'complete products (Project 4)'],
                                         ['Also', 'UI/UX design · DevOps · web security · testing', '']], color='black', size=24))
beat(p, '''And today, A I coding assistants are part of the job. Use them to learn faster and to write boilerplate, but understand every line you ship: interviews and real bugs will test that. The fundamentals in this video, H T T P, the DOM, S Q L, security, are exactly what lets you judge whether generated code is right.''',
     T(11, 'AI assistants: use them to learn + speed up, but [h:understand every line you ship]', size=28, color='black'),
     T(12, 'Fundamentals (HTTP, DOM, SQL, security) let you judge generated code', size=28, color='green'))

p = page('Build a Portfolio That Gets Interviews', 42)
beat(p, '''Projects beat certificates. Put this video's four projects on GitHub, each with a clear README: what it does, a screenshot, how to run it, and a live link. Deploy the portfolio and to-do app on GitHub Pages, and the full-stack app on a free host. Then build one project of your own that solves a real problem, for your college, a shop, or a club. Commit regularly, so your GitHub shows steady work.''',
     Tab(180, 236, [600, 940], 48, [['Project', 'Shows'], ['1. Responsive portfolio', 'HTML5, CSS3, flexbox, grid, media queries'], ['2. JavaScript to-do', 'DOM, events, localStorage, fetch, XSS-safe'],
                                   ['3. PHP student portal', 'sessions, PDO, password hashing, CSRF, 13 tests'], ['4. Full-stack REST app', 'Express, MongoDB, REST, fetch, CI on GitHub'],
                                   ['5. Your own idea', 'a real problem you solved']], color='blue', size=25))
beat(p, '''Where to practise and apply: build daily, read M D N web docs, contribute small fixes to open source, and apply for internships. In interviews, expect exactly the questions in this video: what happens when you type a U R L, GET versus POST, cookies versus sessions, the event loop, S Q L injection. Our revision chapter is next.''',
     T(8, 'README for every repo: what · screenshot · how to run · live link', size=28, color='black'),
     T(9, 'Learn from: [h:MDN Web Docs] · official docs · build daily · open source · internships', size=28, color='black'),
     T(10, 'Interview favourites: URL -> page · GET vs POST · cookies vs sessions · event loop · SQL injection', size=27, color='green'),
     Stamp(1550, L(11), 'CAREER TIP', rot=-6))

# ===================================================================================== CH 43: REVISION
p = chapter(43, 'Chapter forty-three. Revision and the most asked exam questions.')

p = page('Revision: Top Comparisons', 43)
CMP = [('Internet vs WWW', 'network of networks vs a service on it (pages + HTTP)', '3'), ('TCP vs UDP', 'reliable, ordered vs fast, no guarantee', '4'),
       ('GET vs POST', 'data in URL, cached vs in body, any size', '9'), ('HTML vs XHTML / XML', 'forgiving vs strict; display vs carry data', '7, 22'),
       ('Block vs inline', 'new line, full width vs inside a line', '7'), ('display:none vs visibility:hidden', 'space removed vs space kept', '14'),
       ('== vs ===', 'converts types vs no conversion', '16'), ('let vs var vs const', 'block vs function scope; const not reassigned', '16'),
       ('DOM vs BOM', 'page content vs the browser window', '18'), ('DTD vs XSD', 'no types vs data types + XML syntax', '23'),
       ('DOM vs SAX parser', 'whole tree in memory vs event stream', '24'), ('SOAP vs REST', 'XML protocol vs HTTP style, JSON', '25'),
       ('Cookie vs session', 'stored in browser vs on server', '27'), ('Forward vs redirect', 'same request vs new request (302)', '29'),
       ('Servlet vs JSP', 'Java writing HTML vs HTML with Java', '31'), ('Statement vs PreparedStatement', 'fixed SQL vs ? params, injection-safe', '32')]
beat(p, '''Let's revise. Here are the sixteen comparisons that appear most often in exams, each with a one-line answer and the chapter to revise. Pause here, and cover the middle column to test yourself.''',
     Tab(180, 236, [470, 880, 190], 44, [['Compare', 'One-line answer', 'Chapter']] + [list(r) for r in CMP[:8]], color='blue', size=24))
beat(p, '''The second half: DOM versus BOM, D T D versus X S D, DOM versus SAX parsers, SOAP versus REST, cookies versus sessions, forward versus redirect, servlet versus J S P, and Statement versus PreparedStatement. In a long answer, always present a comparison as a table: it's quick to read and easy to mark.''',
     Tab(180, 236 + 9 * 44, [470, 880, 190], 44, [list(r) for r in CMP[8:]], color='black', size=24, hdr=False),
     Stamp(1480, 110, 'REVISE', rot=-6))

p = page('Revision: Numbers to Remember', 43)
beat(p, '''Numbers examiners love. Ports: eighty for H T T P, four four three for H T T P S, twenty-one F T P, twenty-two S S H, twenty-five S M T P, fifty-three D N S, plus thirty-three oh six for MySQL, eight oh eight oh for Tomcat, twenty-seven oh one seven for MongoDB. Status codes: two hundred, two oh one, two oh four, three oh one, three oh two, three oh four, four hundred, four oh one, four oh three, four oh four, five hundred.''',
     Tab(180, 236, [300, 1240], 46, [['Ports (web)', 'HTTP 80 · HTTPS 443 · FTP 20/21 · SSH 22 · SMTP 25 · DNS 53'],
                                    ['Ports (more)', 'POP3 110 · IMAP 143 · MySQL 3306 · Tomcat 8080 · MongoDB 27017'],
                                    ['Status 2xx, 3xx', '200 OK · 201 Created · 204 No Content · 301 · 302 · 304 Not Modified'],
                                    ['Status 4xx, 5xx', '400 Bad Request · 401 · 403 Forbidden · 404 Not Found · 500 · 503'],
                                    ['Addresses', 'IPv4 32 bits = 2³² ≈ 4.3 billion · IPv6 128 bits ≈ 3.4 × 10³⁸']], color='blue', size=24, hdr=False))
beat(p, '''Years: ARPANET 1969, T C P I P switch 1983, the Web proposed 1989, JavaScript and P H P 1995, X M L 1998, AJAX named 2005, Node 2009, H T M L 5 2014, E S 6 2015, H T T P 3 2022, and the OWASP Top 10 2025. Limits: a cookie about four kilobytes; P H P sessions twenty-four minutes by default, our Java app thirty. And Core Web Vitals: L C P two and a half seconds, I N P two hundred milliseconds, C L S point one.''',
     Tab(180, L(6), [300, 1240], 46, [['Years (1)', 'ARPANET 1969 · TCP/IP 1983 · WWW 1989 · JavaScript + PHP 1995 · XML 1998'],
                                     ['Years (2)', 'AJAX 2005 · Node.js 2009 · HTML5 2014 · ES6 2015 · HTTP/3 2022 · OWASP 2025'],
                                     ['Limits', 'cookie ≈ 4 KB · PHP session 1440 s = 24 min · our web.xml 30 min'], ['Cookie maths', '7 days = 7 × 24 × 60 × 60 = 604,800 s'],
                                     ['Web Vitals', 'LCP ≤ 2.5 s · INP ≤ 200 ms · CLS ≤ 0.1'], ['Bootstrap', '12 columns · sm 576 · md 768 · lg 992 · xl 1200 · xxl 1400']],
         color='black', size=24, hdr=False),
     Stamp(1480, 110, 'MEMORISE', rot=-6))

p = page('Revision: Every Numerical in This Video', 43)
NUM = [('URL parts', 'scheme, host, port 8443, path, query, fragment', '4'), ('URL encoding', 'space -> +, ! -> %21, % -> %25, & -> %26', '9'),
       ('Page load', '2.5 MB at 20 Mbps = 1 s + 4 RTT = 1.2 s', '5'), ('rowspan/colspan', '12 cells for a 4 × 4 grid', '8'), ('Hex colour', '#0f766e = rgb(15, 118, 110)', '11'),
       ('Specificity', '(1,1,0) beats (0,1,2); tie -> last wins', '12'), ('Box model', 'content-box 350 px; border-box 300 px', '13'), ('Margin collapse', 'max(40, 25) = 40 px', '13'),
       ('Units', 'em 30 · rem 24 · % 400 · vw 320 px', '13'), ('Flex grow/shrink', '150/200/250 · 245.45/190.91/163.64', '14'), ('Grid fr', '760 / 3 -> 253.33 and 506.67', '14'),
       ('Bootstrap', 'col-md-4 = 952 / 3 = 317.33 px', '15'), ('Coercion', '"5" + 3 = "53"; "5" - 3 = 2', '16'), ('Event loop', 'order 1, 4, 6, 3, 5, 2', '20'),
       ('SAX events', '21 elements × 2 = 42', '24'), ('XML vs JSON', '487 vs 331 bytes: 32% smaller', '25')]
beat(p, '''Every numerical, with its answer, all checked by real code or measured in Chrome. If you can solve these sixteen without looking, you're ready for the numerical part of any web technology paper. Pause and try them.''',
     Tab(180, 236, [360, 1000, 180], 42, [['Numerical', 'Answer', 'Chapter']] + [list(r) for r in NUM], color='blue', size=23),
     Stamp(1480, 110, 'NUMERICAL', rot=-6))

p = page('Most Asked Questions (2-5 marks)', 43)
SQ = [('What happens when you type a URL and press Enter?', 'DNS -> TCP -> TLS -> HTTP request -> response -> render', '1'),
      ('Why is HTTP called stateless? How do sites remember users?', 'no memory of requests; cookies, sessions', '5, 27'),
      ('Difference between GET and POST', 'URL vs body; cached vs not; size limit vs none', '9'), ('What are semantic elements? Give examples', 'tags with meaning: header, nav, main, article', '10'),
      ('Explain the CSS box model', 'content + padding + border + margin', '13'), ('What is event bubbling? What is delegation?', 'event travels up; one listener on a parent', '18'),
      ('What is AJAX? List the readyState values', 'update without reload; 0-4', '21'), ('Well-formed vs valid XML', 'syntax OK vs also matches DTD/XSD', '22'),
      ('What is a JavaBean? List its rules', 'public, no-arg constructor, getters/setters, Serializable', '33'), ('What is JSON? Write an example', 'text format: {"name": "Riya"}', '20')]
beat(p, '''The most asked short questions, each with a one-line answer and its chapter. These alone cover a big part of most question papers.''',
     Tab(180, 236, [700, 680, 160], 54, [['Question', 'Key points', 'Ch']] + [list(r) for r in SQ], color='blue', size=22),
     Stamp(1480, 110, 'MOST ASKED', rot=-6))

p = page('Most Asked Questions (10-16 marks)', 43)
LQ = [('Explain client-server architecture with 2-tier and 3-tier models', '3'), ('Explain HTTP: request/response format, methods, status codes', '5'),
      ('Design a registration form with HTML5 validation and JavaScript', '9, 19'), ('Explain CSS: selectors, specificity, box model, flexbox (with numericals)', '11-14'),
      ('Explain the DOM; write JavaScript to add and remove elements', '18'), ('Explain AJAX with XMLHttpRequest and fetch, with code', '21'),
      ('Explain DTD and XSD with an example; compare them', '23'), ('Explain DOM and SAX parsers; write XPath and XSLT examples', '24'),
      ('Explain the servlet life cycle; session tracking techniques', '29, 30'), ('Explain JSP elements, implicit objects and JDBC steps', '31, 32'),
      ('Write a PHP program for login with sessions and MySQL', '26-28, 40'), ('Explain Node.js, Express and a REST API with MongoDB', '35, 36')]
beat(p, '''And the most asked long questions, each with the chapters to revise. Notice how many ask you to write code: our tested code is perfect material, because you know it actually runs.''',
     Tab(180, 236, [1360, 180], 50, [['Question', 'Chapter']] + [list(r) for r in LQ], color='blue', size=24))
beat(p, '''How to write a top-scoring long answer: start with a one-line definition. Draw a neat, labelled diagram. Explain in numbered points. Add a short code example or a numerical. Mention advantages and disadvantages, or a comparison table. And end with a one-line conclusion.''',
     Card(924, ['definition -> diagram -> numbered points -> code / numerical -> pros & cons -> conclusion'], 'the 6-step answer format', size=25, gap=44,
          fill='green', color='green', lab_color='green'),
     Stamp(1480, 110, 'MOST ASKED', rot=-6))

p = page('You Did It!', 43)
beat(p, '''And that's the complete Web Technology course. You've covered the syllabus of every major university: the internet and H T T P; H T M L 5; C S S 3 with flexbox, grid and Bootstrap; JavaScript, the DOM, AJAX and JSON; X M L with D T D, schemas, parsers and web services; P H P with MySQL; servlets, J S P and J D B C; and Node.js with Express and MongoDB. You solved sixteen numericals, and every one was checked by real code.''',
     T(0, 'You learned', size=36, font='bold', color='green'),
     T(1, '8 units: Internet + HTTP · HTML5 · CSS3 · JavaScript · XML + web services · PHP · Java (Servlets, JSP, JDBC) · Node.js', x=200, size=27, color='black'),
     T(2, '16 numericals: URL encoding, specificity, box model, flexbox, grid, event loop, XPath, ... all checked by real code', x=200, size=27, color='black'),
     T(4, 'You built', size=36, font='bold', color='green'),
     T(5, 'a responsive portfolio · a JavaScript to-do app · a PHP portal with login (13 tests) · a full-stack REST app (12 tests)', x=200, size=27, color='black'))
beat(p, '''The notes P D F and all the tested code are linked in the description. If this helped, please like, subscribe to TechVibe twenty-four, and share it with your classmates before the exam. Tell me in the comments which project you'll build first. All the best for your exams, and keep building!''',
     Box(180, L(7) - 42, 1540, 190, None, 'blue', fill='sky'),
     T(7, '[k:Notes PDF + tested code: links in the description]', x=220, size=32, color='black'),
     T(8, 'Like · Subscribe to @TECHVIBE24 · Share with your classmates', x=220, size=32, color='blue'),
     T(9, 'Comment: which project will you build first?', x=220, size=32, color='blue'),
     T(12, 'All the best for your exams, and keep building!', size=36, font='bold', color='red'),
     T(14, 'Made by P Om Shiva, M.Tech CSE (2nd year), Pondicherry University · Voiceover is AI-generated', size=24, color='grey'),
     Stamp(1480, 110, 'THE END', rot=-6))
