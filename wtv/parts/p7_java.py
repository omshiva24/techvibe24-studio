# ===================================================================================== CH 29: SERVLETS
J = 'java-web/src/main/java/com/techvibe/web/'
W = 'java-web/src/main/webapp/'
p = chapter(29, 'Unit seven: server-side Java. Chapter twenty-nine. Java servlets.')

p = page('What Is a Servlet? CGI vs Servlets', 29)
beat(p, '''A servlet is a Java class that runs on a web server and answers H T T P requests. It doesn't run by itself: it lives inside a servlet container, like Apache Tomcat, which receives requests, calls the right servlet, and sends back the response. Servlets are part of Jakarta E E, the enterprise Java standard. Since Jakarta E E nine, the package names changed from javax dot servlet to jakarta dot servlet. Our project uses Tomcat ten point one, which supports Servlet six and J S P three point one.''',
     Box(180, 260, 240, 90, 'Browser', 'blue', size=28, fill='sky'), Box(560, 240, 720, 250, None, 'black', fill='grey'),
     T(0, 'Servlet container: Apache Tomcat 10.1', x=590, y=280, size=26, color='black'),
     Box(600, 310, 300, 70, 'HelloServlet', 'green', size=24, fill='green'), Box(940, 310, 300, 70, 'RegisterServlet', 'green', size=24, fill='green'),
     Box(600, 400, 300, 70, 'index.jsp', 'blue', size=24, fill='sky'), Box(940, 400, 300, 70, 'LogFilter', 'red', size=24, fill='pink'),
     Arr(424, 290, 556, 290, 'blue', 'request', ly=-14), Arr(556, 330, 424, 330, 'green', 'response', ly=32),
     T(0, 'javax.servlet  ->  [h:jakarta.servlet]', x=1330, y=L(1), size=26, color='black'), T(0, '(Jakarta EE 9+)', x=1330, y=L(2) - 6, size=24, color='grey'),
     T(0, 'Tomcat 10.1 = Servlet 6.0', x=1330, y=L(3), size=26, color='black'), T(0, '+ JSP 3.1', x=1330, y=L(4) - 6, size=26, color='black'))
beat(p, '''Before servlets, dynamic pages used C G I: for every request, the server started a new process, ran a program, and threw it away: slow and heavy. A servlet is loaded once and stays in memory, and each request runs in a lightweight thread. It's written in Java, so it's portable and type-safe, and the container handles sessions, security and more. That's the classic comparison.''',
     Tab(180, L(9) - 10, [330, 600, 610], 46, [['', 'CGI', 'Servlet'], ['Per request', 'new process (slow, heavy)', 'new thread (fast, light)'], ['Stays in memory', 'no: started every time', 'yes: loaded once'],
                                              ['Language', 'any (C, Perl...)', 'Java: portable, type-safe'], ['Sessions, security', 'do it yourself', 'provided by the container']], color='blue', size=25),
     Stamp(1480, 110, 'MOST ASKED', rot=-6))

p = page('The Servlet Life Cycle', 29)
beat(p, '''The life cycle has three methods. Init runs once, when the servlet is first loaded: here at start-up, because of loadOnStartup one. Service runs for every request, and calls doGet or doPost depending on the H T T P method. Destroy runs once, when the server shuts down or the app is removed. Our HelloServlet extends HttpServlet, logs init and destroy, and counts requests in a field.''',
     CodeFile(L(0) - 4, J + 'HelloServlet.java', 8, 33, size=17, gap=21, w=1120, label='HelloServlet.java (lines 8-33)'),
     Box(1340, 250, 380, 70, 'load class, create object', 'black', size=22, fill='grey'),
     Box(1340, 350, 380, 70, 'init()  (once)', 'green', size=26, fill='green'), Box(1340, 450, 380, 90, 'service() -> doGet / doPost\n(every request, a thread)', 'blue', size=22, fill='sky'),
     Box(1340, 570, 380, 70, 'destroy()  (once)', 'red', size=26, fill='pink'), Arr(1530, 324, 1530, 346), Arr(1530, 424, 1530, 446), Arr(1530, 544, 1530, 566))
beat(p, '''The proof, from the real Tomcat log on GitHub: init called once at start-up. Then the test made three requests; the second response said request number two, so the same servlet object served both, with each request on its own thread. And at shutdown: destroy called, served three requests. One object, many threads: so don't store per-user data in servlet fields; that's what sessions are for.''',
     OutF(824, 'java-web/tomcat_log.out.txt', 0, 1, size=20, gap=26, w=1120, label='real Tomcat log (GitHub Actions)'),
     OutF(890, 'java-web/tomcat_log.out.txt', 16, 17, size=20, gap=26, w=1120, label=''),
     ImgW(1340, L(11) - 10, 380, 'srv_servlet_hello.png'),
     T(14, '[r:One object, many threads]: never keep per-user data in servlet fields', size=27, color='black'))

p = page('Reading a Form: doPost, Forward & Redirect', 29)
beat(p, '''Here's RegisterServlet, mapped to slash register with an annotation. DoPost reads the form fields with getParameter, converts the C G P A with parseDouble, validates, and saves the student with J D B C. Then it stores the name in the session, and sends a redirect to the students page. If anything is wrong, it sets an error attribute on the request and forwards back to the form page.''',
     CodeFile(L(0) - 4, J + 'RegisterServlet.java', 10, 31, size=17, gap=22, label='RegisterServlet.java (lines 10-31)'))
beat(p, '''Forward versus redirect is a favourite question. Forward happens inside the server: the same request goes to another resource, the U R L in the browser doesn't change, and request attributes survive. Redirect sends status three oh two back to the browser, which makes a brand-new request, so the U R L changes and request attributes are lost. Our tests confirm both: valid data gave a three oh two to slash students; a bad C G P A was forwarded with the message C G P A must be a number.''',
     Tab(180, L(10) - 4, [330, 600, 610], 42, [['', 'forward()', 'sendRedirect()'], ['Where', 'inside the server', 'browser makes a new request'], ['URL in browser', 'unchanged', 'changes'],
                                              ['Request attributes', 'kept', 'lost'], ['Our test', 'bad CGPA -> form + message', 'POST register -> 302 /students']], color='blue', size=24),
     Stamp(1480, 110, 'MOST ASKED', rot=-6))

p = page('Deploying: WAR, web.xml & Annotations', 29)
beat(p, '''A Java web app is packaged as a WAR file, a web archive. Inside: your J S Ps and static files at the top, and a WEB-INF folder that browsers can't access, holding the compiled classes, the library jars, like the H 2 database driver and J S T L, and the deployment descriptor, web dot xml. Maven builds it with mvn package: our portal dot war is about six megabytes. Copy it into Tomcat's webapps folder, and Tomcat deploys it automatically.''',
     Card(L(0), ['portal.war', '├── index.jsp, jspdemo.jsp, style.css, notfound.html', '└── WEB-INF/              <- browsers can NOT access this', '    ├── web.xml           <- deployment descriptor',
                 '    ├── views/students.jsp', '    ├── classes/com/techvibe/web/*.class', '    └── lib/  h2.jar, jakarta.servlet.jsp.jstl.jar ...'], 'WAR structure (built by mvn package)',
          size=23, gap=34, w=1000, fill='grey', color='black', lab_color='green'),
     T(0, 'build: [h:mvn package]', x=1240, y=L(1), size=26, color='black'), T(0, '-> target/portal.war (≈ 6 MB)', x=1240, y=L(2), size=26, color='black'),
     T(0, 'deploy: copy into', x=1240, y=L(3) + 10, size=26, color='black'), T(0, 'tomcat/webapps/', x=1240, y=L(4) + 4, size=26, color='blue', font='mono'),
     T(0, 'URL: localhost:8080/portal/', x=1240, y=L(5) + 6, size=24, color='green'))
beat(p, '''Mapping a U R L to a servlet: the modern way is the WebServlet annotation, as you've seen. The older way is servlet and servlet-mapping elements in web dot xml. We still use web dot xml for what annotations can't do: the welcome file, a session timeout of thirty minutes, and a custom four oh four error page, which our test confirmed.''',
     CodeFile(L(8) + 4, W + 'WEB-INF/web.xml', 7, 17, size=19, gap=25, w=820, label='web.xml (lines 7-17)'),
     Code(L(8) + 4, ['<servlet>', '  <servlet-name>hello</servlet-name>', '  <servlet-class>com.techvibe.web.HelloServlet</servlet-class>', '</servlet>',
                     '<servlet-mapping>', '  <servlet-name>hello</servlet-name>', '  <url-pattern>/hello</url-pattern>', '</servlet-mapping>'],
          'old way (same as @WebServlet("/hello"))', size=17, gap=25, x=1040, w=680))

# ===================================================================================== CH 30: SESSION TRACKING, COOKIES, FILTERS
p = chapter(30, 'Chapter thirty. Session tracking, cookies and filters.')

p = page('Session Tracking: Four Techniques in One Servlet', 30)
beat(p, '''H T T P is stateless, so Java web apps use the same four session tracking techniques as P H P. This one servlet uses all four. One, HttpSession: getSession returns the user's session, creating one if needed, and we keep a visit counter in it. Two, cookies: read them with getCookies, and write one with a Cookie object, max age seven days, HttpOnly. Three, U R L rewriting: encodeURL adds the session I D to a link if cookies are off. Four, a hidden form field.''',
     CodeFile(L(0) - 4, J + 'VisitServlet.java', 10, 34, size=16, gap=20, label='VisitServlet.java (lines 10-34)'))
beat(p, '''Results from the real test: a second visit in the same session showed visits in this session: two, and the response header contained theme equals dark, Max-Age six oh four eight hundred, exactly seven days in seconds. The session itself lasts until it's invalidated or idle for thirty minutes, set in web dot xml.''',
     Tab(180, 786, [330, 760], 40, [['Technique', 'Servlet API (line)'], ['1. HttpSession', 'req.getSession(), setAttribute / getAttribute (12-15)'],
                                            ['2. Cookies', 'new Cookie(...), setMaxAge, res.addCookie(c) (17-26)'], ['3. URL rewriting', 'res.encodeURL("visits") (32)'], ['4. Hidden field', '<input type="hidden" ...> (33)']],
         color='blue', size=23),
     OutF(786, 'java-web/test_web.out.txt', 11, 13, size=18, gap=24, x=1300, w=420, label='real test'))

p = page('HttpSession & Cookie Methods', 30)
beat(p, '''The HttpSession methods to remember. GetSession, or getSession false, which returns null instead of creating one. SetAttribute and getAttribute store and read objects. RemoveAttribute deletes one. Invalidate ends the session: that's logout. SetMaxInactiveInterval sets the idle timeout in seconds. GetId returns the session I D, and isNew tells you if it was just created.''',
     Tab(180, 236, [620, 920], 44, [['HttpSession', 'Does'], ['req.getSession() / getSession(false)', 'get or create / get only (null if none)'], ['setAttribute / getAttribute', 'store / read an object'],
                                   ['removeAttribute(name)', 'delete one value'], ['invalidate()', 'end the session (logout)'], ['setMaxInactiveInterval(1800)', 'idle timeout in seconds (30 min)'],
                                   ['getId() / isNew()', 'session ID / just created?']], color='blue', size=24))
beat(p, '''And cookies in Java: new Cookie with a name and value; setMaxAge in seconds, where zero deletes it and minus one means until the browser closes; setHttpOnly and setSecure for safety; add it to the response with addCookie; read all cookies with getCookies, which returns an array, or null if there are none. In Java, the session I D cookie is called J SESSIONID.''',
     Tab(180, L(9) - 4, [620, 920], 44, [['Cookie', 'Does'], ['new Cookie("theme", "dark")', 'create'], ['setMaxAge(604800) / 0 / -1', '7 days / delete now / until browser closes'],
                                        ['setHttpOnly(true) · setSecure(true)', 'no JS access · HTTPS only'], ['res.addCookie(c) / req.getCookies()', 'send / read all (array or null)']],
         color='black', size=24),
     T(14, 'Java session cookie name: [h:JSESSIONID]  (PHP: PHPSESSID)', size=27, color='green'))

p = page('Filters', 30)
beat(p, '''A filter runs before and after requests, like a security guard at the door. Mapped to slash star, our LogFilter wraps every request: it notes the start time, calls chain dot doFilter to pass the request on to the servlet or J S P, and when that returns, logs how long it took. Uses for filters: logging, checking login for a whole folder, compressing responses, setting the character encoding, and blocking bad requests.''',
     CodeFile(L(0) - 4, J + 'LogFilter.java', 7, 16, size=17, gap=23, label='LogFilter.java (lines 7-16)'),
     Flow(180, L(6) + 4, ['request', 'LogFilter\n(before)', 'servlet / JSP', 'LogFilter\n(after)', 'response'], w=250, h=80, gap=72, color='blue', size=24))
beat(p, '''The real Tomcat log shows the filter timing every request in the test run: the first request took longer while Tomcat compiled the J S P, and later ones took about a millisecond. Related: listeners react to events, like a ServletContextListener when the app starts, or an HttpSessionListener when a session is created or destroyed: handy for counting online users.''',
     OutF(L(9) - 4, 'java-web/tomcat_log.out.txt', 1, 12, size=16, gap=20, w=760, label='real Tomcat log'),
     T(0, 'uses: logging · login check · compression', x=1000, y=L(10), size=26, color='black'), T(0, '· character encoding · blocking', x=1000, y=L(11), size=26, color='black'),
     T(0, '[h:Listeners]: ServletContextListener', x=1000, y=L(12) + 10, size=26, color='black'), T(0, '(app start/stop) · HttpSessionListener', x=1000, y=L(13) + 4, size=26, color='black'))

# ===================================================================================== CH 31: JSP
p = chapter(31, 'Chapter thirty-one. J S P: JavaServer Pages.')

p = page('What Is JSP? Life Cycle & JSP vs Servlet', 31)
beat(p, '''Writing H T M L inside Java print statements is painful. J S P, JavaServer Pages, flips it: H T M L with small pieces of Java inside. But here's the key fact: a J S P is turned into a servlet. On the first request, the container translates the dot j s p file into a Java servlet source file, compiles it to a class, loads it and creates an object, then calls jspInit once, underscore jspService for every request, and jspDestroy at the end. That's why the first request is slower: our filter log showed it.''',
     Flow(180, L(0) + 10, ['1. translate\n.jsp -> .java', '2. compile\n-> .class', '3. load +\ninstantiate', '4. jspInit()\n(once)', '5. _jspService()\n(each request)', '6. jspDestroy()\n(once)'],
          w=220, h=96, gap=44, color='green', size=21))
beat(p, '''J S P versus servlet. A servlet is Java code that writes H T M L; a J S P is H T M L that contains Java. Servlets are better for logic, processing and control; J S Ps are better for presentation. In practice you use both: the servlet as the controller, the J S P as the view, as we'll see in M V C. A J S P is recompiled automatically when you edit it; a servlet needs a rebuild.''',
     Tab(180, L(5), [330, 600, 610], 46, [['', 'Servlet', 'JSP'], ['What', 'Java code that writes HTML', 'HTML with Java inside'], ['Best for', 'logic, control (controller)', 'presentation (view)'],
                                         ['After an edit', 'rebuild + redeploy', 'recompiled automatically'], ['Becomes', 'a class you write', 'a servlet generated for you']], color='blue', size=25),
     Stamp(1550, L(11), 'MOST ASKED', rot=-6))

p = page('JSP Elements: Directives, Declarations, Scriptlets, Expressions', 31)
beat(p, '''J S P has five kinds of elements. A comment, with percent dash dash: never sent to the browser. A directive, with percent at: page sets imports and the content type; include and taglib are the others. A declaration, with percent exclamation: becomes a field or method of the generated servlet: here a hit counter and a grade method. A scriptlet, plain percent: Java that runs on each request. And an expression, percent equals: its value is printed into the page.''',
     CodeFile(L(0) - 4, W + 'jspdemo.jsp', 1, 8, size=19, gap=26, label='jspdemo.jsp (lines 1-8)'),
     Tab(180, L(5) - 10, [300, 360, 880], 42, [['Element', 'Syntax', 'Becomes'], ['comment', '<%-- ... --%>', 'nothing (not sent)'], ['directive', '<%@ page / include / taglib %>', 'settings for the translation'],
                                              ['declaration', '<%! ... %>', 'field / method of the servlet class'], ['scriptlet', '<% ... %>', 'code inside _jspService()'],
                                              ['expression', '<%= ... %>', 'out.print(value)']], color='blue', size=24))
beat(p, '''Running on Tomcat, the expression printed the date, the declared grade method returned A plus for eighty-six, and the scriptlet's counter went up on each hit. Note the include directive copies a file in at translation time, while the jsp include action, coming next, includes it at request time.''',
     CodeFile(L(11) + 10, W + 'jspdemo.jsp', 14, 16, size=17, gap=23, w=820, label='jspdemo.jsp (lines 14-16)'),
     OutF(L(11) + 10, 'java-web/ci_output/jspdemo.html', 5, 8, size=17, gap=23, x=1040, w=680, label='real output from Tomcat'))

p = page('JSP Implicit Objects', 31)
beat(p, '''Inside a J S P you get nine implicit objects for free, without declaring them. Request, the HttpServletRequest. Response. Out, the writer for the page. Session, the HttpSession. Application, the ServletContext, shared by the whole app. Config, the servlet configuration. PageContext, access to everything in the page. Page, which is this, the servlet object. And exception, only on error pages.''',
     Tab(180, 236, [300, 680, 560], 44, [['Object', 'Type', 'Use'], ['request', 'HttpServletRequest', 'parameters, attributes'], ['response', 'HttpServletResponse', 'headers, redirect'],
                                        ['out', 'JspWriter', 'write to the page'], ['session', 'HttpSession', 'per-user data'], ['application', 'ServletContext', 'app-wide data'],
                                        ['config', 'ServletConfig', 'init parameters'], ['pageContext', 'PageContext', 'all scopes'], ['page', 'Object (this)', 'rarely used'],
                                        ['exception', 'Throwable', 'only in error pages']], color='blue', size=24),
     Stamp(1550, 110, 'MEMORISE', rot=-6))
beat(p, '''In our demo, three of them in action: request dot getMethod printed GET; application dot getServerInfo printed Apache Tomcat; and session dot isNew printed whether the session was just created.''',
     CodeFile(L(10) + 20, W + 'jspdemo.jsp', 17, 19, size=19, gap=25, w=900, label='jspdemo.jsp (lines 17-19)'),
     OutF(L(10) + 20, 'java-web/ci_output/jspdemo.html', 8, 11, size=19, gap=25, x=1120, w=600, label='real output'))

p = page('Standard Actions, EL & JSTL', 31)
beat(p, '''Scriptlets get messy, so J S P offers cleaner tools. Standard actions are X M L-style tags: jsp useBean creates or finds a JavaBean; setProperty and getProperty set and read its properties. Others: jsp include, jsp forward and jsp param. Expression Language, E L, uses dollar curly braces to read values simply: dollar param dot city reads a request parameter, with no Java at all. Our test passed city equals Puducherry, and E L printed it.''',
     CodeFile(L(0) - 4, W + 'jspdemo.jsp', 20, 25, size=19, gap=26, label='jspdemo.jsp (lines 20-25)'),
     OutF(L(4) + 6, 'java-web/ci_output/jspdemo.html', 14, 16, size=19, gap=25, w=900, label='real output'))
beat(p, '''J S T L, the J S P Standard Tag Library, adds logic tags. C if shows content conditionally; c forEach loops over a list; c out prints a value safely escaped. Here's the students view: it shows the last added name from the session scope, then one table row per student. E L scopes: param, requestScope, sessionScope and applicationScope.''',
     CodeFile(L(8) - 4, W + 'WEB-INF/views/students.jsp', 9, 16, size=17, gap=23, w=1140, label='students.jsp (lines 9-16)'),
     ImgW(1360, L(8) + 10, 360, 'srv_jsp_students.png'),
     T(14, 'EL scopes: [h:param] · [h:requestScope] · [h:sessionScope] · [h:applicationScope]', size=27, color='black'))

p = page('MVC with Servlets and JSP (Model 2)', 31)
beat(p, '''Now put it together: M V C in Java, called Model 2. The browser requests slash students. The controller, StudentsServlet, asks the model, our D B class and Student beans, for the data; puts the list in a request attribute; and forwards to the view, students dot j s p, kept inside WEB-INF so nobody can open it directly. The J S P only displays. In Model 1, the old way, J S Ps did everything themselves.''',
     CodeFile(L(0) - 4, J + 'StudentsServlet.java', 9, 20, size=18, gap=24, label='StudentsServlet.java (lines 9-20)'),
     Box(180, L(7), 240, 80, 'Browser', 'blue', size=26, fill='sky'), Box(560, L(7), 400, 80, 'Controller\nStudentsServlet', 'red', size=24, fill='pink'),
     Box(1100, L(6) - 20, 400, 70, 'Model: DB + Student', 'green', size=24, fill='green'), Box(1100, L(8) + 10, 400, 70, 'View: students.jsp', 'blue', size=24, fill='sky'),
     Arr(424, L(7) + 40, 556, L(7) + 40, 'black', '1'), Arr(964, L(7) + 20, 1096, L(6) + 30, 'green', '2 data'), Arr(964, L(7) + 60, 1096, L(8) + 40, 'blue', '3 forward'),
     Arr(1100, L(9) + 30, 424, L(8) + 70, 'grey', '4 HTML', ly=24))
beat(p, '''The test proved the whole chain: three students saved by RegisterServlet with J D B C, read back by the model ordered by C G P A, passed by the controller, and rendered by the J S P with J S T L: Meera first, and the session message, last added Meera Iyer. Today, frameworks like Spring M V C and Spring Boot follow exactly this pattern.''',
     OutF(L(12) - 10, 'java-web/test_web.out.txt', 8, 11, size=19, gap=25, w=760, label='real test (Tomcat 10.1)'),
     T(0, 'Model 1: JSP does everything (old)', x=1000, y=L(12), size=26, color='grey'), T(0, '[h:Model 2] = MVC: servlet + JSP', x=1000, y=L(13), size=26, color='black'),
     T(0, 'today: Spring MVC / Spring Boot', x=1000, y=L(14) - 4, size=26, color='green'))

# ===================================================================================== CH 32: JDBC
p = chapter(32, 'Chapter thirty-two. J D B C: Java Database Connectivity.')

p = page('JDBC Architecture & the Four Driver Types', 32)
beat(p, '''J D B C is Java's standard A P I for talking to databases. Your code uses only the J D B C interfaces: Connection, Statement, ResultSet. The DriverManager finds a driver for the database, and the driver, a jar from the database vendor, does the real communication. So switching from H 2 to MySQL means changing the driver jar and the U R L, not your code.''',
     Box(180, 260, 300, 80, 'Java app', 'blue', size=28, fill='sky'), Box(560, 260, 300, 80, 'JDBC API', 'black', size=28, fill='grey'),
     Box(940, 260, 300, 80, 'DriverManager', 'black', size=26, fill='grey'), Box(1320, 240, 400, 60, 'MySQL driver -> MySQL', 'green', size=22, fill='green'),
     Box(1320, 320, 400, 60, 'H2 driver -> H2 (our test)', 'green', size=22, fill='green'),
     Arr(484, 300, 556, 300), Arr(864, 300, 936, 300), Arr(1244, 290, 1316, 270), Arr(1244, 310, 1316, 350),
     T(6, 'java.sql: [h:Connection] · [h:Statement / PreparedStatement] · [h:ResultSet] · DriverManager', size=28, color='black'))
beat(p, '''Exams love the four driver types. Type one, the J D B C-O D B C bridge, translated to O D B C; it was removed in Java eight. Type two, native A P I, uses the database's C libraries. Type three, network protocol, talks to a middleware server. Type four, the thin driver, is pure Java and talks directly to the database: the fastest and most common today. MySQL's Connector J and the H 2 driver we use are type four.''',
     Tab(180, L(7) + 10, [380, 600, 560], 46, [['Type', 'How it works', 'Today'], ['1: JDBC-ODBC bridge', 'JDBC -> ODBC -> database', '[r:removed in Java 8]'], ['2: native-API', 'uses vendor C libraries', 'rare'],
                                              ['3: network protocol', 'via a middleware server', 'rare'], ['4: thin (pure Java)', 'talks to the database directly', '[g:most used] (MySQL, H2)']],
         color='blue', size=25),
     Stamp(1550, L(13), 'MOST ASKED', rot=-6))

p = page('JDBC Steps & a Real Bug We Hit', 32)
beat(p, '''The J D B C steps. One, load the driver with Class dot forName. Two, open a connection with DriverManager dot getConnection, giving the U R L, user and password. Three, create a statement. Four, execute it. Five, process the results. Six, close everything: here, try-with-resources closes the connection and statement automatically. Our U R L is j d b c colon h 2 colon mem: an in-memory database; for MySQL, it would be j d b c colon mysql, localhost, port thirty-three oh six.''',
     CodeFile(L(0) - 4, J + 'DB.java', 6, 22, size=16, gap=21, label='DB.java (lines 6-22)'),
     Flow(180, L(8) + 4, ['1. load\ndriver', '2. get\nConnection', '3. create\nStatement', '4. execute', '5. read\nResultSet', '6. close'], w=210, h=80, gap=56, color='green', size=22))
beat(p, '''And a true story from building this video. Since J D B C four, drivers usually register themselves, so step one is often optional. But on Tomcat, my first test run failed with: no suitable driver found for j d b c h 2. Tomcat loads the DriverManager before the web app's jars, so the driver in WEB-INF lib was never registered. Adding Class dot forName on line seven fixed it, and all eighteen tests passed. So in web apps, keep step one.''',
     Card(L(11), ['first run: java.sql.SQLException: No suitable driver found for jdbc:h2:mem:portal', 'fix:       Class.forName("org.h2.Driver");   ->   RESULT: 18 passed, 0 failed'],
          'real CI runs on GitHub (before and after the fix)', size=21, gap=32, fill='yellow', color='black', lab_color='red'),
     T(14, 'Lesson: in a web container, [h:load the driver explicitly] (step 1)', size=27, color='green'))

p = page('Statement, PreparedStatement & ResultSet', 32)
beat(p, '''Three statement types. Statement runs fixed S Q L. PreparedStatement has question-mark placeholders, filled with setString, setDouble and so on: it's precompiled, faster when repeated, and safe from S Q L injection: always use it for user input. CallableStatement calls stored procedures in the database. ExecuteQuery runs a SELECT and returns a ResultSet; executeUpdate runs INSERT, UPDATE or DELETE and returns the number of rows changed.''',
     CodeFile(L(0) - 4, J + 'DB.java', 24, 42, size=16, gap=21, w=1150, label='DB.java (lines 24-42)'),
     Tab(1360, 236, [200, 160], 40, [['Statement', 'fixed SQL'], ['Prepared', '? params, safe'], ['Callable', 'procedures']], color='blue', size=22, hdr=False),
     Tab(1360, 380, [200, 160], 40, [['executeQuery', 'SELECT'], ['executeUpdate', 'INSERT...'], ['execute', 'any']], color='black', size=22, hdr=False))
beat(p, '''A ResultSet is like a cursor that starts before the first row. Each call to next moves it down one row and returns false at the end, so you loop with while rs dot next. Read columns by name or number with getString, getDouble, getInt. Our test confirmed the query: three students, ordered by C G P A descending, Meera first.''',
     T(0, 'ResultSet = cursor before row 1', x=1360, y=L(8), size=24, color='black'), T(0, 'while (rs.next()) { ... }', x=1360, y=L(9), size=24, color='blue', font='mono'),
     T(0, 'getString("name")', x=1360, y=L(10), size=24, color='blue', font='mono'), T(0, 'getDouble("cgpa")', x=1360, y=L(11) - 8, size=24, color='blue', font='mono'),
     OutF(L(12), 'java-web/test_web.out.txt', 8, 10, size=19, gap=25, x=1360, w=360, label='real test'))

# ===================================================================================== CH 33: JAVABEANS & EJB
p = chapter(33, 'Chapter thirty-three. JavaBeans and Enterprise JavaBeans.')

p = page('JavaBeans: Rules & Properties', 33)
beat(p, '''A JavaBean is just a Java class that follows a few rules, so tools and frameworks can use it automatically. It's public, with a public no-argument constructor. Its fields are private. Each property has a public getter and setter, named get plus the property name and set plus the name; for a boolean, the getter starts with is. And it implements Serializable, so it can be saved or sent. Our StudentBean has three properties: name, C G P A and placed.''',
     CodeFile(L(0) - 4, 'java/StudentBean.java', 4, 27, size=16, gap=21, w=1180, label='StudentBean.java (lines 4-27)'),
     T(0, 'Rules:', x=1400, y=L(0) + 20, size=26, color='black'),
     *[T(0, s, x=1400, y=L(1) + 46 * i, size=23, color='blue') for i, s in enumerate(['public class', 'no-arg constructor', 'private fields', 'getX() / setX()', 'isX() for boolean', 'Serializable'])])
beat(p, '''Property kinds: a simple property has one value; a boolean property uses is; an indexed property is an array with index-based getters; a bound property notifies listeners when it changes; and a constrained property lets listeners veto a change. Our C G P A is a bound property: the setter fires a property change event.''',
     Tab(1400, L(9) - 10, [150, 170], 40, [['simple', 'one value'], ['boolean', 'isPlaced()'], ['indexed', 'array'], ['bound', 'notifies'], ['constrained', 'can be vetoed']], color='black', size=22, hdr=False))

p = page('Bound Properties & Introspection: Real Output', 33)
beat(p, '''Here's the main method. It adds a listener that prints every change, then sets the name, sets the C G P A to eight point nine, then to nine point one, and marks the student placed. The output shows two change events for C G P A, zero to eight point nine, and eight point nine to nine point one, because only C G P A is bound. Then introspection: the Introspector discovers the properties by reading the getter and setter names: C G P A as double, name as String, placed as boolean.''',
     CodeFile(L(0) - 4, 'java/StudentBean.java', 29, 37, size=17, gap=23, label='StudentBean.java (lines 29-37)'),
     OutF(L(6) - 6, 'java/StudentBean.out.txt', 0, 6, size=21, gap=28, w=760, label='real output: java StudentBean'))
beat(p, '''That's exactly how J S P's useBean and getProperty work, and how frameworks like Spring and Hibernate find properties: by these naming rules. A JavaBean is not the same as an Enterprise JavaBean: E J Bs are server components, next.''',
     T(0, 'Introspection finds properties', x=1000, y=L(7), size=26, color='black'), T(0, 'from the getter/setter names', x=1000, y=L(8), size=26, color='black'),
     T(0, 'used by: <jsp:useBean>, Spring,', x=1000, y=L(9) + 10, size=26, color='blue'), T(0, 'Hibernate, JSON libraries', x=1000, y=L(10) + 4, size=26, color='blue'),
     T(0, '[r:JavaBean ≠ EJB]', x=1000, y=L(11) + 20, size=28, color='black'))

p = page('Enterprise JavaBeans (EJB)', 33)
beat(p, '''E J Bs are server-side business components that run inside an E J B container, part of a full Jakarta E E application server like WildFly, GlassFish or Open Liberty. Tomcat alone can't run them. The container gives them transactions, security, pooling and remote access for free. There are three kinds. Session beans hold business logic: stateless, for independent calls like calculating a grade; stateful, which remember one client's data, like a shopping cart; and singleton, one shared instance.''',
     Tab(180, 236, [360, 560, 620], 46, [['Bean', 'Purpose', 'Example'], ['Session: @Stateless', 'logic, no client state (pooled)', 'calculate a grade'], ['Session: @Stateful', 'keeps one client\'s state', 'shopping cart'],
                                        ['Session: @Singleton', 'one shared instance', 'app-wide cache'], ['Message-driven', 'reacts to JMS messages (async)', 'process an order queue'],
                                        ['Entity (EJB 2.x)', 'database rows [r:(old)]', 'replaced by JPA @Entity']], color='blue', size=24))
beat(p, '''Message-driven beans listen to a message queue and process messages asynchronously. Entity beans represented database rows in old E J B two; since E J B three, in 2006, they've been replaced by J P A entities, plain classes with an Entity annotation. E J B three made everything simple annotations. This snippet shows the syntax; it needs a full application server, so unlike the rest of the Java code, it's not in our tested folder. Today, many teams use Spring Boot for the same jobs.''',
     Card(L(8) + 10, ['@Stateless', 'public class GradeService {', '    public String grade(double marks) { return marks >= 90 ? "O" : "A+"; }', '}',
                      '@Entity  public class Student { @Id private String roll; private String name; ... }   // JPA'],
          'EJB 3 / JPA syntax example (needs an application server; not in the tested folder)', size=21, gap=30, fill='grey', color='black', lab_color='grey'),
     T(14, 'Servers: WildFly · GlassFish · Open Liberty (Tomcat = servlets/JSP only) · modern alternative: Spring Boot', size=26, color='black'))

# ===================================================================================== CH 34: JAVA NETWORKING
p = chapter(34, 'Chapter thirty-four. Java networking.')

p = page('InetAddress, URL & URLConnection', 34)
beat(p, '''Java's java dot net package handles networking. InetAddress represents an I P address. It has no public constructor; you use factory methods: getByName, getLocalHost, getAllByName, getByAddress. Then instance methods: getHostName, getHostAddress, isLoopbackAddress, isSiteLocalAddress. The output: localhost is one twenty-seven dot zero dot zero dot one, a loopback address; and one nine two dot one six eight dot one dot ten is a private, site-local address.''',
     CodeFile(L(0) - 4, 'java/NetDemo.java', 8, 18, size=16, gap=21, label='NetDemo.java (lines 8-18)'),
     OutF(506, 'java/NetDemo.out.txt', 0, 3, size=17, gap=23, label='real output: java NetDemo (Java 21)'))
beat(p, '''The U R L class splits an address into its parts, the same answers as our U R L numerical in chapter four. And URLConnection actually fetches a resource: here from a tiny Java web server started inside the program, so the demo works offline. It read the content type, text slash html, the length, thirty-three bytes, and the body.''',
     CodeFile(L(9) + 4, 'java/NetDemo.java', 29, 33, size=16, gap=21, label='NetDemo.java (lines 29-33)'),
     OutF(L(12) + 22, 'java/NetDemo.out.txt', 3, 4, size=17, gap=23, label=''),
     Tab(180, L(14) - 18, [770, 770], 36, [['factory: getByName() · getLocalHost() · getAllByName() · getByAddress()', 'instance: getHostName() · getHostAddress() · isLoopbackAddress()']],
         color='blue', size=19, hdr=False))

p = page('TCP Sockets: Server & Client', 34)
beat(p, '''Sockets are the low-level way programs talk over T C P. The server side: create a ServerSocket on a port, then accept waits for a client and returns a Socket. The client side: create a Socket with the host and port. Both sides then get an input stream and an output stream, and talk. Here, the server runs on its own thread, reads a line, and sends it back in upper case. Port zero lets the system pick any free port.''',
     CodeFile(L(0) - 4, 'java/NetDemo.java', 36, 54, size=16, gap=21, label='NetDemo.java (lines 36-54)'))
beat(p, '''The client sent hello web technology, and got back ECHO: HELLO WEB TECHNOLOGY. That's the same request-and-reply pattern that every web server uses underneath H T T P. Remember the steps for both sides.''',
     OutF(674, 'java/NetDemo.out.txt', 4, 5, size=21, gap=28, w=800, label='real output'),
     Tab(180, L(10) + 10, [770, 770], 42, [['TCP server', 'TCP client'], ['1. new ServerSocket(port)', '1. new Socket(host, port)'], ['2. accept()  (waits)', '2. getOutputStream(): send'],
                                         ['3. getInputStream() / getOutputStream()', '3. getInputStream(): read reply'], ['4. close()', '4. close()']], color='blue', size=24))

p = page('UDP Datagrams & TCP vs UDP in Java', 34)
beat(p, '''U D P is connectionless: no handshake, no guarantee of delivery or order, but fast. In Java, a DatagramSocket sends and receives, and a DatagramPacket is one message, with the bytes, the length, and the destination address and port. The sender sends the packet; the receiver waits in receive and gets the data. Our thirty-nine-byte message arrived.''',
     CodeFile(L(0) - 4, 'java/NetDemo.java', 56, 63, size=16, gap=21, label='NetDemo.java (lines 56-63)'),
     OutF(L(4) + 6, 'java/NetDemo.out.txt', 5, 6, size=21, gap=28, w=900, label='real output'))
beat(p, '''The Java classes for each. T C P uses Socket and ServerSocket, with streams: reliable and ordered, used for web pages and file transfer. U D P uses DatagramSocket and DatagramPacket: fast, no connection, used for live video, games and D N S. Also in java dot net: the modern HttpClient, from Java eleven, for calling web A P Is.''',
     Tab(180, L(7) + 10, [330, 600, 610], 46, [['', 'TCP', 'UDP'], ['Java classes', 'Socket, ServerSocket', 'DatagramSocket, DatagramPacket'], ['Connection', 'yes (streams)', 'no (packets)'],
                                              ['Reliable', 'yes, in order', 'no guarantee'], ['Used for', 'web, email, files', 'video, games, DNS']], color='blue', size=25),
     T(14, 'Modern: [h:java.net.http.HttpClient] (Java 11+) for calling web APIs', size=27, color='black'))
