# ===================================================================================== CH 26: PHP BASICS
p = chapter(26, 'Unit six: server-side programming with P H P. Chapter twenty-six. P H P basics.')

p = page('What Is PHP? How It Runs', 26)
beat(p, '''Now the server side. P H P stands for P H P: Hypertext Preprocessor, a recursive name. Rasmus Lerdorf created it in the mid-1990s. It's a server-side scripting language: P H P code runs on the server, and the browser only ever receives the H T M L it produces. You can never see P H P code with view source. It powers a huge part of the web, including WordPress, and it's easy to start with.''',
     Box(180, 260, 230, 90, 'Browser', 'blue', size=28, fill='sky'), Box(560, 260, 300, 90, 'Web server\n(Apache, Nginx)', 'black', size=24, fill='grey'),
     Box(1000, 260, 250, 90, 'PHP engine', 'green', size=28, fill='green'), Box(1400, 260, 300, 90, 'Database\n(MySQL)', 'red', size=26, fill='pink'),
     Arr(414, 290, 556, 290, 'blue', '1. request', ly=-14), Arr(864, 290, 996, 290, 'black', '2. run .php'), Arr(1254, 290, 1396, 290, 'green', '3. query'),
     Arr(556, 330, 414, 330, 'blue', '5. only HTML', ly=34), Arr(996, 330, 864, 330, 'green', '4. HTML', ly=34),
     T(7, 'PHP runs on the [h:server] · the browser gets only HTML · view-source never shows PHP code', size=28, color='black'))
beat(p, '''To run P H P, you need a web server with P H P. The easy way on a laptop is XAMPP: Apache, MySQL and P H P in one installer; put your files in the h t docs folder. Or use P H P's built-in server: php space dash capital S localhost colon eight thousand. P H P code goes inside the opening tag, angle-bracket question-mark php. Statements end with semicolons. Echo prints output, and the short tag, question-mark equals, prints a value inside H T M L. All P H P code in this video was tested with P H P 8.3.''',
     Code(L(8) + 10, ['<?php', '  echo "<h1>Hello from PHP</h1>";   // runs on the server', '?>', '<p>Today is <?= date("l") ?></p>   <!-- short echo tag inside HTML -->'],
          'hello.php', size=23, gap=38, w=1030),
     T(0, 'Run it:', x=1240, y=L(9), size=28, color='black'), T(0, '[h:XAMPP]: Apache + MySQL + PHP', x=1240, y=L(10), size=26, color='black'),
     T(0, '(files in htdocs/)', x=1240, y=L(11) - 6, size=24, color='grey'), M(1240, L(12), 'php -S localhost:8000', size=24, color='blue'),
     T(0, 'tested: PHP 8.3', x=1240, y=L(13), size=26, color='green'))

p = page('Variables, Strings & Arrays', 26)
beat(p, '''P H P variables start with a dollar sign, and you don't declare types: P H P works them out. Double quotes expand variables inside the string: Hello, Riya. Single quotes don't: dollar name stays as it is. The dot joins strings. Arrays come in two kinds: indexed, with number keys, and associative, with your own keys, using the double arrow. Square brackets with nothing inside append. Implode joins an array into a string; explode splits a string into an array.''',
     CodeFile(L(0) - 4, 'php/basics.php', 3, 11, size=21, gap=29, label='basics.php (lines 3-11)'),
     OutF(L(6) + 4, 'php/basics.out.txt', 0, 5, size=22, gap=30, w=760))
beat(p, '''The output: the average of seventy-eight, ninety-one, eighty-five and eighty-eight is eighty-five point five. And foreach with key arrow value walks through the associative array. P H P's data types: integer, float, string, boolean, array, object and null. Useful array functions: count, sort and rsort, asort and ksort for associative arrays, in-array, and array-push.''',
     Tab(980, L(6) + 4, [270, 470], 44, [['Data types', 'int · float · string · bool'], ['', 'array · object · null'], ['count()', 'number of items'], ['sort() / rsort()', 'by value, up / down'],
                                        ['asort() / ksort()', 'associative: by value / key'], ['implode / explode', 'array <-> string']], color='blue', size=24, hdr=False))

p = page('Functions, match & Comparison', 26)
beat(p, '''Functions use the function keyword. In P H P 7 and 8 you can add types: float m, returning a string. The match expression, new in P H P 8, is a cleaner switch: it returns a value, and compares strictly. Loops: for, while, do-while, and foreach for arrays, which we use to grade every mark: seventy-eight is A, ninety-one is O. String functions: strtoupper, strlen and str-replace.''',
     CodeFile(L(0) - 4, 'php/basics.php', 13, 22, size=21, gap=29, label='basics.php (lines 13-22)'),
     OutF(574, 'php/basics.out.txt', 5, 8, size=22, gap=30))
beat(p, '''And the same trap as JavaScript: double equals compares after converting types, so five equals string five is true; triple equals also compares types, so it's false. Use triple equals. Two more things you'll use everywhere: include and require pull in another P H P file, like our d b dot p h p. If the file is missing, include just warns, but require stops with a fatal error.''',
     Tab(180, L(10) + 6, [400, 1140], 46, [['== / ===', 'converts types / no conversion: [h:use ===]'], ['include "x.php"', 'missing file -> warning, script continues'],
                                          ['require "x.php"', 'missing file -> fatal error, script stops (used for db.php)']], color='black', size=26, hdr=False))

p = page('Superglobals & Form Handling', 26)
beat(p, '''P H P gives you superglobals: built-in arrays available everywhere. Dollar underscore GET holds U R L parameters; underscore POST holds form data sent by POST; underscore SERVER holds request information like the method; plus SESSION, COOKIE, and FILES for uploads. Here's a complete form handler in one file. If the request method is POST, read the fields, validate them with checks and filter-var, and collect error messages. If there are none, save.''',
     CodeFile(L(0) - 4, 'php/form.php', 3, 15, size=20, gap=27, w=1300, label='form.php (lines 3-15)'),
     Tab(180, L(8) + 4, [300, 640], 40, [['$_GET', 'URL parameters (?q=...)'], ['$_POST', 'form data sent by POST'], ['$_SERVER', 'request info: REQUEST_METHOD ...'], ['$_SESSION / $_COOKIE', 'state'],
                                       ['$_FILES', 'uploaded files'], ['$_REQUEST', 'GET + POST + COOKIE (avoid)']], color='blue', size=23, hdr=False))
beat(p, '''Testing with curl, a command-line H T T P client. First, a search parameter containing a script tag: htmlspecialchars turned the angle brackets into entities, so the browser shows it as text and the attack fails. Second, a POST with a two-letter name, branch MECH and C G P A twelve: three error messages. Third, valid data: saved. Rule: validate every input, and escape every output.''',
     OutF(L(8) + 4, 'php/form.out.txt', 0, 9, size=16, gap=21, x=1150, w=570, wrap=55, label='real output: curl tests'),
     T(14, 'Rule: [h:validate every input] (filter_var) · [h:escape every output] (htmlspecialchars)', size=27, color='black'))

# ===================================================================================== CH 27: COOKIES & SESSIONS
p = chapter(27, 'Chapter twenty-seven. State management: cookies and sessions.')

p = page('HTTP Is Stateless: How Do Sites Remember You?', 27)
beat(p, '''Remember, H T T P is stateless: every request is independent, and the server doesn't know that two requests came from the same person. So how does a shopping cart or a login work? With state management. Four classic techniques. Cookies: small text stored in the browser and sent with every request. Sessions: data stored on the server, with only an I D kept in a cookie. Hidden form fields, which carry values from one form to the next. And U R L rewriting: adding the value to the U R L.''',
     Tab(180, 236, [380, 600, 560], 48, [['Technique', 'Where data lives', 'Example'], ['Cookie', 'browser (sent with every request)', 'theme=dark'], ['Session', 'server (only an ID in a cookie)', 'PHPSESSID=e968om...'],
                                        ['Hidden form field', 'inside the form', '<input type="hidden" name="step" value="2">'], ['URL rewriting', 'in the URL', 'cart.php?sid=e968om'],
                                        ['Web storage (JS)', 'browser only, not sent', 'localStorage (Project 2)']], color='blue', size=24),
     Stamp(1550, 110, 'MOST ASKED', rot=-6))
beat(p, '''Here's the session flow. On the first request, the server creates a session, stores data, and sends back a cookie with the session I D. The browser sends that cookie with every later request, and the server uses the I D to find the right data. The same four techniques appear again for Java servlets in chapter thirty.''',
     Box(180, L(8), 260, 80, 'Browser', 'blue', size=28, fill='sky'), Box(1300, L(8), 300, 80, 'Server', 'green', size=28, fill='green'),
     Arr(444, L(8) + 20, 1296, L(8) + 20, 'black', '1. first request', ly=-14), Arr(1296, L(9) + 6, 444, L(9) + 6, 'green', '2. Set-Cookie: PHPSESSID=abc', ly=-14),
     Arr(444, L(10) + 10, 1296, L(10) + 10, 'blue', '3. Cookie: PHPSESSID=abc  -> server finds the data', ly=-14),
     Box(1300, L(11) + 10, 300, 70, 'abc: visits=2', 'black', size=24, fill='yellow'),
     T(13, 'Same techniques in Java servlets: chapter 30', size=27, color='grey'))

p = page('Cookies & Sessions in PHP: Tested', 27)
beat(p, '''Here's state dot p h p. Session-start creates or resumes a session, and P H P sends the P H P SESSID cookie automatically. We count visits in the session array, stored on the server. Setcookie sets a theme cookie in the browser, with an expiry of seven days: seven times twenty-four times sixty times sixty, six hundred four thousand eight hundred seconds; plus HttpOnly, so JavaScript can't read it, and SameSite. To delete a cookie, set its expiry in the past.''',
     CodeFile(L(0) - 4, 'php/state.php', 3, 17, size=18, gap=23, w=1140, label='state.php (lines 3-17)'),
     T(0, f'7 × 24 × 60 × 60 = [h:{COOKIE_7_DAYS:,}] s', x=1360, y=L(1), size=26, color='black'),
     T(0, 'HttpOnly: JS can\'t read it', x=1360, y=L(2), size=24, color='black'), T(0, 'SameSite: blocks most', x=1360, y=L(3) - 4, size=24, color='black'),
     T(0, 'cross-site sending', x=1360, y=L(4) - 18, size=24, color='black'))
beat(p, '''Five real requests with curl. Request one sets both cookies; notice the response headers. But the theme shows no cookie yet: a cookie set now only arrives with the next request. Request two, same browser: two visits, and the theme is dark. Request three, a different browser: a new session, one visit. Request four logs out: the session is destroyed and the cookie deleted. Request five: back to one visit, no cookie.''',
     OutF(622, 'php/state.out.txt', 0, 18, size=15, gap=19, w=900, label='real output: 5 requests with curl'),
     T(0, 'A cookie set now arrives', x=1150, y=L(9), size=26, color='red'), T(0, 'with the [h:next] request', x=1150, y=L(10) - 6, size=26, color='red'),
     T(0, 'new browser = new session', x=1150, y=L(11), size=26, color='black'), T(0, 'session_destroy() = logout', x=1150, y=L(12), size=26, color='black'),
     Stamp(1550, L(13) + 10, 'TESTED', rot=-6))

p = page('Cookies vs Sessions', 27)
beat(p, '''The most asked comparison in this unit. A cookie is stored in the browser; a session is stored on the server. Cookies are limited to about four kilobytes each; sessions can hold much more. Cookies can be seen and changed by the user, so never trust them for anything important; session data is safer, since only the I D travels. A cookie lasts until its expiry date, or until the browser closes if it has none; a session ends on logout or after inactivity. In P H P, the default is twenty-four minutes: fourteen forty seconds.''',
     Tab(180, 236, [330, 600, 610], 48, [['', 'Cookie', 'Session'], ['Stored in', 'the browser', 'the server'], ['Size', '~4 KB per cookie', 'large (server memory/files)'],
                                        ['Security', 'user can read/change it', 'safer: only the ID travels'], ['Lifetime', 'until expires (or browser closes)', 'logout or idle timeout'],
                                        ['PHP', 'setcookie() · $_COOKIE', 'session_start() · $_SESSION'], ['Use for', 'theme, language, "remember me"', 'login, cart, user data']],
         color='blue', size=25),
     T(8, 'PHP session idle timeout (default) = session.gc_maxlifetime = [h:1440 s = 24 min]', size=28, color='black'),
     Stamp(1550, 110, 'MOST ASKED', rot=-6))
beat(p, '''Security for both. Mark cookies HttpOnly, so scripts can't steal them; Secure, so they're only sent over H T T P S; and SameSite, to stop most cross-site attacks. After a login, call session-regenerate-id, which gives the user a fresh session I D so an attacker can't fix one in advance: that's called session fixation. Our login page does exactly that.''',
     T(10, 'Cookie flags: [h:HttpOnly] (no JS access) · [h:Secure] (HTTPS only) · [h:SameSite] (cross-site protection)', size=28, color='black'),
     T(11, 'After login: [h:session_regenerate_id(true)] -> stops [r:session fixation]  (login.php line 9)', size=28, color='black'))

# ===================================================================================== CH 28: PHP + MYSQL, SECURITY, MVC
p = chapter(28, 'Chapter twenty-eight. P H P with MySQL, security and M V C.')

p = page('Connecting to a Database with PDO', 28)
beat(p, '''P H P talks to databases through two extensions: my S Q L i, for MySQL only, and P D O, P H P Data Objects, which works with twelve different databases using the same code. We use P D O. The connection is one line: a D S N string says which database. Our portal uses an S Q Lite file so it runs anywhere with no setup; for MySQL, only the D S N changes, as the comment shows. Error mode exception means every database error throws, so mistakes can't hide.''',
     CodeFile(L(0) - 4, 'php/db.php', 2, 14, size=20, gap=27, label='db.php (lines 2-14)'),
     Tab(180, L(8) + 4, [300, 620, 620], 44, [['', 'mysqli', 'PDO'], ['Databases', 'MySQL only', 'MySQL, SQLite, PostgreSQL, ...'], ['Prepared statements', 'yes', 'yes (named :id or ?)'],
                                             ['Style', 'procedural or OOP', 'OOP']], color='blue', size=25))
beat(p, '''The steps for any query: connect; prepare the S Q L with placeholders; execute with the values; then fetch the results. Fetch gets one row, fetchAll gets them all. Fetch mode assoc returns each row as an associative array, so you write row name, row C G P A.''',
     Flow(180, L(13) - 10, ['1. connect\n(new PDO)', '2. prepare\n(SQL + ?)', '3. execute\n([values])', '4. fetch /\nfetchAll'], w=300, h=80, gap=80, color='green', size=24))

p = page('CRUD with Prepared Statements', 28)
beat(p, '''CRUD means create, read, update, delete: the four things every data app does. Here's our dashboard. First, protect the page: if there's no user in the session, redirect to login. On a POST, check the CSRF token, then: add runs an INSERT, update runs an UPDATE, and delete runs a DELETE, each with question-mark placeholders. Then it redirects back to the dashboard: the Post-Redirect-Get pattern, so refreshing the page doesn't submit the form again. Finally, read: SELECT, ordered by C G P A.''',
     CodeFile(L(0) - 4, 'php/dashboard.php', 3, 20, size=17, gap=24, label='dashboard.php (lines 3-20)'))
beat(p, '''The four S Q L statements to remember. And the result in the browser, from our real test run: the students sorted by C G P A. Full project walkthrough in chapter forty.''',
     Tab(180, L(9) + 10, [250, 700], 42, [['CRUD', 'SQL'], ['Create', 'INSERT INTO students (...) VALUES (?, ?, ?, ?)'], ['Read', 'SELECT * FROM students ORDER BY cgpa DESC'],
                                        ['Update', 'UPDATE students SET cgpa = ? WHERE id = ?'], ['Delete', 'DELETE FROM students WHERE id = ?']], color='blue', size=22),
     ImgW(1320, L(9), 400, 'php_dashboard.png'))

p = page('SQL Injection: A Live Demo', 28)
beat(p, '''S Q L injection is one of the most dangerous attacks. It happens when user input is glued directly into an S Q L string. Here, an attacker types, in both the email and password boxes: anything, quote, OR, quote one quote equals quote one. Glued into the query, the S Q L becomes: email equals anything OR one equals one, which is always true. The database returns a row, and the attacker is logged in, without knowing any password.''',
     CodeFile(L(0) - 4, 'php/injection.php', 7, 13, size=20, gap=28, label='injection.php (lines 7-13): UNSAFE'),
     OutF(L(5) - 6, 'php/injection.out.txt', 0, 2, size=19, gap=26, label='real output', fill='pink', color='red'))
beat(p, '''The fix: prepared statements. The S Q L has question-mark placeholders, and the values are sent separately, as pure data. The database never treats them as code, so the quotes and the OR are just characters in an email that doesn't exist. Zero rows: attack blocked. Rule: never build S Q L by joining strings with user input. Always use prepared statements.''',
     CodeFile(L(8) - 10, 'php/injection.php', 15, 19, size=20, gap=28, label='injection.php (lines 15-19): SAFE'),
     OutF(L(12) - 4, 'php/injection.out.txt', 3, 5, size=19, gap=26, label='real output', fill='green', color='green'),
     Stamp(1480, 110, 'SECURITY', rot=-6))

p = page('Passwords, XSS & CSRF in PHP', 28)
beat(p, '''Three more defences, all in our portal. One: never store plain passwords. Password-hash makes a salted, slow hash with bcrypt by default; at login, password-verify checks a typed password against it. Even if the database leaks, the passwords aren't readable. Two: escape output with htmlspecialchars, our little e function, to stop cross-site scripting. Our test added a student named with a script tag, and the page showed it as harmless text.''',
     CodeFile(L(0) - 4, 'php/register.php', 13, 14, size=20, gap=28, label='register.php (lines 13-14): store a hash'),
     CodeFile(L(2) + 30, 'php/login.php', 5, 9, size=20, gap=28, label='login.php (lines 5-9): verify + new session id'),
     CodeFile(L(7) - 4, 'php/db.php', 16, 16, size=20, gap=28, label='db.php (line 16): escape output'))
beat(p, '''Three: cross-site request forgery, C S R F. A malicious site could make your logged-in browser submit our delete form. The defence is a secret random token, stored in the session and placed in a hidden field in every form; check-csrf compares them with hash-equals, and rejects a mismatch with four oh three Forbidden. Our test sent a form without the token: four oh three.''',
     CodeFile(L(9) + 10, 'php/db.php', 18, 24, size=18, gap=24, label='db.php (lines 18-24): CSRF token'),
     T(14, 'tested: [h:script tag escaped] (1 escaped, 0 raw) · [h:no CSRF token -> 403]', size=27, color='green'))

p = page('MVC & Laravel', 28)
beat(p, '''As apps grow, mixing database code and H T M L in one file gets messy. The M V C pattern splits an app into three parts. The Model handles data and business rules: talking to the database. The View shows data to the user: the H T M L templates. And the Controller receives the request, asks the model for data, and passes it to a view. Each part can change without breaking the others. Our small portal mixes them; a framework enforces the split.''',
     Box(760, 250, 400, 90, 'Controller', 'red', size=30, fill='pink'), Box(260, 430, 400, 90, 'Model (data)', 'green', size=30, fill='green'),
     Box(1260, 430, 400, 90, 'View (HTML)', 'blue', size=30, fill='sky'), Arr(760, 320, 560, 426, 'black', 'asks for data', lx=-70), Arr(1160, 320, 1360, 426, 'black', 'passes data', lx=70),
     Arr(180, 290, 756, 290, 'grey', 'request', ly=-14), T(0, 'Model: data + rules · View: display · Controller: handles the request', x=260, y=L(7) + 6, size=28, color='black'))
beat(p, '''The most popular P H P framework is Laravel, created by Taylor Otwell in 2011. It gives you routes, controllers, the Eloquent O R M, which lets you use database rows as objects, Blade templates for views, migrations to version your database, and the Artisan command-line tool. Here's what our student list looks like in Laravel. This snippet shows the syntax only; it's not part of our tested code folder. Other P H P frameworks: Symfony and CodeIgniter.''',
     Card(L(8) + 10, ["Route::get('/students', [StudentController::class, 'index']);    // routes/web.php",
                      'public function index() {                                            // controller',
                      "    $students = Student::orderBy('cgpa', 'desc')->get();               // Eloquent model",
                      "    return view('students', ['students' => $students]);              // Blade view", '}'],
          'Laravel syntax example (not in the tested folder)', size=22, gap=32, fill='grey', color='black', lab_color='grey'),
     T(14, 'Laravel: routing · [h:Eloquent ORM] · Blade templates · migrations · Artisan CLI · also: Symfony, CodeIgniter', size=26, color='black'))
