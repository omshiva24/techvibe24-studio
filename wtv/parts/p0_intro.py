# ===================================================================================== INTRO
p = page('Web Technology', 0, kind='cover')
beat(p, '''Web Technology, the complete subject in one video. I collected the Web Technology syllabus of many universities, A K T U, Anna University, J N T U, V T U, K T U, Delhi University, and B Sc, B C A, M C A and M Sc courses, and merged them into one course. So whatever your course, B.Tech, B Sc, B C A, M C A, M Sc or M.Tech, your syllabus is inside this video. And it's two courses in one: the full exam syllabus, plus the job skills, with four real projects.''')
beat(p, '''And it's not only theory. You'll see real code running, with real output: every web page, every PHP, Java and Node.js program in this video was actually run and tested, and the screenshots are real. You also get worked numericals, like CSS specificity, the box model, flexbox and HTTP, that most videos skip. The code and the handwritten notes P D F are linked in the description. Let's begin.''')

p = page('The Syllabus Map', 0)
beat(p, '''Here's the map. Unit one: how the internet and the web work, protocols, and H T T P. Unit two: H T M L, from basic tags to forms and H T M L 5. Unit three: C S S, including the box model, flexbox, grid and responsive design. Unit four: JavaScript, the DOM, events, validation, JSON and AJAX.''',
     Tab(180, 236, [190, 1170, 180], 56, [
         ['Unit', 'Topics', 'Chapters'],
         ['1', 'Internet, WWW, client-server, protocols, URL, HTTP, web strategies', '1-6'],
         ['2', 'HTML: structure, lists, links, images, tables, forms, HTML5', '7-10'],
         ['3', 'CSS3: selectors, specificity, box model, flexbox, grid, responsive, Bootstrap', '11-15'],
         ['4', 'JavaScript: basics, objects, DOM, events, validation, ES6, JSON, AJAX', '16-21'],
         ['5', 'XML: DTD, XSD, DOM and SAX, XPath, XSLT, web services (SOAP, REST)', '22-25'],
         ['6', 'Server side 1: PHP, forms, cookies, sessions, MySQL, security', '26-28'],
         ['7', 'Server side 2: Servlets, JSP, JDBC, JavaBeans, EJB, Java networking', '29-34'],
         ['8', 'Node.js, Express, REST APIs, MongoDB, web security', '35-37'],
         ['Projects', 'portfolio · to-do app · PHP portal · full-stack REST app', '38-41']],
         color='blue', size=26, fills={(9, 0): 'green', (9, 1): 'green', (9, 2): 'green'}))
beat(p, '''Unit five: X M L, D T D, schemas, parsers and web services. Units six and seven: server-side programming with P H P, and with Java: servlets, J S P and J D B C. Unit eight: Node.js, Express and MongoDB. Then four hands-on projects, a career roadmap, and a full revision with the most asked exam questions in chapter forty-three.''',
     T(12, 'Ch 42: roadmap  ·  Ch 43: revision + most asked questions', size=31, color='black'),
     T(13, 'Tip: use the chapters in the description to jump to your university\'s topics', size=30, color='green'),
     Stamp(1530, L(12) - 8, 'ALL UNIVERSITIES', rot=-6, size=30))

p = page('Which University Covers What?', 0)
U = ['AKTU BCS502', 'Anna CCS375', 'JNTU', 'VTU', 'KTU CST463', 'BSc / BCA', 'MCA']
Y, N = '✓', ''
COV = [('Internet, HTTP, protocols', [Y, Y, Y, Y, Y, Y, Y]), ('HTML, HTML5, forms', [Y, Y, Y, Y, Y, Y, Y]), ('CSS3, Bootstrap', [Y, Y, Y, Y, Y, Y, Y]),
       ('JavaScript, DOM, AJAX', [Y, Y, Y, Y, Y, Y, Y]), ('XML, DTD, XSD, DOM/SAX', [Y, Y, Y, Y, N, Y, Y]), ('JSON, web services', [N, Y, N, Y, Y, N, N]),
       ('PHP + MySQL', [N, Y, Y, Y, Y, Y, Y]), ('Servlets, JSP, JDBC', [Y, Y, Y, N, N, Y, Y]), ('JavaBeans, EJB', [Y, N, Y, N, N, N, Y]),
       ('Java networking', [Y, N, N, N, N, N, N]), ('Node.js, Express, MongoDB', [Y, Y, N, N, N, N, Y]), ('Frameworks (Angular, Laravel...)', [N, Y, N, Y, Y, N, N])]
beat(p, '''Different universities teach different parts. A K T U's B C S 502 includes Java networking, Enterprise Java Beans, and Node.js with MongoDB. Anna University's C C S 375 includes P H P, X M L, servlets, J S P, and AngularJS with other frameworks. J N T U focuses on P H P, X M L, servlets and J S P. V T U and K T U focus on P H P, MySQL, and frameworks like jQuery and Laravel. B Sc and B C A courses, like Delhi University's web design course, cover H T M L, C S S, JavaScript, P H P and MySQL, and some add X M L, servlets and J D B C.''',
     Tab(180, 236, [372] + [167] * 7, 52, [['Topic'] + U] + [[t] + r for t, r in COV], color='black', size=22,
         fills={(0, c): 'sky' for c in range(8)}))
beat(p, '''This video covers the union of all of them, so you can find your topics using the chapter list. Note: B Sc, B C A and M C A courses differ a lot between universities, so treat those columns as the common pattern. Always check your own syllabus copy, and skip what's not in it.''',
     T(14, 'This video = the union of all of them.  BSc/BCA/MCA = common pattern; check your own syllabus copy.', size=27, color='green'))

p = page('Why This Video Is Different', 0)
beat(p, '''Before we start, here's what makes this video different. First: real, tested code. Every page and program you'll see was run: the web pages in Chrome, P H P with its built-in server, servlets on Apache Tomcat ten, and Node.js with a real MongoDB database. Second: numericals with proof. When we calculate C S S widths, we also measured them in a real browser, and they match.''',
     *[x for i, (a, b) in enumerate([('Real, tested code', 'pages run in Chrome · PHP built-in server · servlets on Tomcat 10.1 · Node + MongoDB'),
                                     ('Numericals with proof', 'CSS specificity, box model, flexbox, units: calculated AND measured in Chrome'),
                                     ('Exam + skills', 'definitions, diagrams, comparisons, most asked questions + 4 projects'),
                                     ('Up to date (2026)', 'HTML living standard, ES2015+ JavaScript, HTTP/3, Jakarta EE, Express 5')])
       for x in (Box(180, 250 + 150 * i, 70, 70, str(i + 1), 'red', size=34, fill='pink'), T(0, a, x=290, y=280 + 150 * i, size=34, font='bold', color='black'),
                 T(0, b, x=290, y=330 + 150 * i, size=28, color='blue'))])
beat(p, '''Third: exam and skills together: definitions, diagrams, comparisons and the most asked questions, plus four projects for your resume. And fourth: it's up to date. Some syllabus topics are old, like frames or entity beans, and I'll tell you what's used in industry today, so your knowledge isn't outdated. Let's begin with unit one.''',
     Stamp(1500, 230, 'TESTED CODE', rot=-6))
