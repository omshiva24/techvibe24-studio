# ===================================================================================== CH 1: HOW THE WEB WORKS
p = chapter(1, 'Unit one: the internet and the web. Chapter one. How the web works.')

p = page('What Happens When You Open a Website?', 1)
STEPS = ['you type a URL', 'DNS: name -> IP address', 'TCP connection (3-way handshake)', 'TLS handshake (HTTPS)', 'HTTP request: GET /',
         'server runs code + database', 'HTTP response: 200 OK + HTML', 'browser builds DOM + CSSOM, runs JS', 'layout + paint: page appears']
beat(p, '''A favourite interview question: what happens when you type a web address and press enter? First, the browser needs the server's I P address, so it asks D N S, the internet's phone book. Then it opens a T C P connection with a three-way handshake. For H T T P S, it also does a T L S handshake to set up encryption.''',
     *[x for i, s in enumerate(STEPS[:4]) for x in (Box(180, 250 + 82 * i, 60, 60, str(i + 1), 'blue', size=30, fill='sky'), T(0, s, x=270, y=292 + 82 * i, size=31, color='black'))],
     Box(1200, 260, 260, 90, 'Browser', 'blue', size=32, fill='sky'), Box(1200, 600, 260, 90, 'Web server', 'green', size=32, fill='green'),
     Box(1520, 420, 180, 80, 'DNS', 'red', size=30, fill='pink'), Arr(1464, 330, 1560, 416, 'red', 'name?', lx=40), Arr(1520, 470, 1420, 596, 'grey', 'IP', lx=-40),
     Arr(1300, 354, 1300, 596, 'black', 'request', lx=-70), Arr(1370, 596, 1370, 354, 'green', 'response', lx=70))
beat(p, '''Now the browser sends an H T T P request, like get slash. The server finds the file, or runs a program in P H P, Java or Node.js, often reading a database, and sends back an H T T P response: status two hundred, OK, plus the H T M L. The browser reads the H T M L into a tree called the DOM, applies the C S S, runs the JavaScript, works out the layout and paints the page. Every image, style sheet and script is another request.''',
     *[x for i, s in enumerate(STEPS[4:]) for x in (Box(180, 578 + 82 * i, 60, 60, str(i + 5), 'green', size=30, fill='green'), T(0, s, x=270, y=620 + 82 * i, size=31, color='black'))],
     Stamp(1500, 740, 'INTERVIEW Q', rot=-6))

p = page('Front End, Back End, Full Stack', 1)
beat(p, '''Web development has two sides. The front end, or client side, is everything that runs in the browser: H T M L for structure, C S S for style, and JavaScript for behaviour. The back end, or server side, runs on the server: languages like P H P, Java with servlets and J S P, or JavaScript with Node.js, plus a database like MySQL or MongoDB.''',
     Box(180, 260, 700, 330, None, 'blue', fill='sky'), T(0, 'Front end (client side)', x=210, y=310, size=34, font='bold', color='blue'),
     *[T(0, s, x=230, y=370 + 52 * i, size=30, color='black') for i, s in enumerate(['HTML  = structure (the bones)', 'CSS   = style (the skin)', 'JavaScript = behaviour (the muscles)', 'runs in the browser', 'frameworks: React, Angular, Vue'])],
     Box(1020, 260, 700, 330, None, 'green', fill='green'), T(0, 'Back end (server side)', x=1050, y=310, size=34, font='bold', color='green'),
     *[T(0, s, x=1070, y=370 + 52 * i, size=30, color='black') for i, s in enumerate(['PHP, Java (Servlets, JSP), Node.js', 'business logic, logins, payments', 'databases: MySQL, MongoDB', 'runs on the server', 'sends HTML or JSON to the client'])],
     Arr(884, 420, 1016, 420, 'black', 'HTTP', both=True))
beat(p, '''A full-stack developer works on both. Popular stacks have short names. LAMP: Linux, Apache, MySQL, P H P. MERN: MongoDB, Express, React, Node. MEAN is the same with Angular. And the Java stack uses Tomcat with servlets, J S P and J D B C. In this video, you'll build with three of these stacks.''',
     Tab(180, L(8) + 10, [300, 1240], 52, [['Stack', 'Parts'], ['LAMP', 'Linux · Apache · MySQL · PHP   (unit 6, chapter 40)'], ['MERN / MEAN', 'MongoDB · Express · React / Angular · Node.js   (unit 8, chapter 41)'],
                                          ['Java EE / Jakarta EE', 'Tomcat · Servlets · JSP · JDBC   (unit 7)']], color='blue', size=28))

# ===================================================================================== CH 2: HISTORY
p = chapter(2, 'Chapter two. History of the internet and the web.')

p = page('Timeline: ARPANET to HTTP/3', 2)
HIST = [('1969', 'ARPANET: first 4 computers connected (UCLA, SRI, UCSB, Utah)'), ('1971', 'first network email (Ray Tomlinson, the @ sign)'),
        ('1974', 'TCP/IP designed by Vint Cerf and Bob Kahn'), ('1 Jan 1983', 'ARPANET switches to TCP/IP: birthday of the internet; DNS follows'),
        ('1989', 'Tim Berners-Lee proposes the World Wide Web at CERN'), ('1990-91', 'first web server, browser and website; HTML + HTTP + URL'),
        ('1993', 'Mosaic browser (NCSA); CERN makes the web free for everyone'), ('1994', 'W3C founded; Netscape Navigator')]
HIST2 = [('1995', 'JavaScript (Brendan Eich, in 10 days); PHP; Java'), ('1996', 'CSS level 1; HTTP/1.0'), ('1997', 'HTTP/1.1'),
         ('1998', 'XML 1.0'), ('2004-05', 'Web 2.0; Gmail; the term "AJAX"'), ('2009', 'Node.js'), ('2014', 'HTML5 becomes a W3C Recommendation'),
         ('2015', 'ES6 (ES2015) JavaScript; HTTP/2'), ('2019', 'one HTML: the WHATWG Living Standard'), ('2022', 'HTTP/3 over QUIC')]
beat(p, '''The internet came first. In 1969, ARPANET connected four computers in the U S. Email arrived in 1971. In 1974, Vint Cerf and Bob Kahn designed T C P I P, and on the first of January 1983 ARPANET switched to it: often called the birthday of the internet. D N S followed soon after. Then, in 1989, Tim Berners-Lee at CERN proposed the World Wide Web, and by 1991 he had built the first web server, browser and website, inventing H T M L, H T T P and U R Ls.''',
     *[x for i, (y, s) in enumerate(HIST) for x in (T(i, y, size=29, font='bold', color='red'), T(i, s, x=420, size=28, color='black'))])
beat(p, '''The web exploded after the Mosaic browser in 1993, and the W 3 C was founded in 1994 to set standards. 1995 gave us JavaScript, written in just ten days, plus P H P and Java. C S S came in 1996, X M L in 1998. Web 2.0 and AJAX arrived around 2004 and 2005, Node.js in 2009, H T M L 5 in 2014, and modern JavaScript, E S 6, in 2015. Since 2019, there's one H T M L: the living standard. And H T T P 3 was standardised in 2022.''',
     *[x for i, (y, s) in enumerate(HIST2) for x in (T(8 + i * 0 if i < 0 else 8 + i // 2, y, x=180 + 780 * (i % 2), size=27, font='bold', color='red'),
                                                     T(8 + i // 2, s, x=330 + 780 * (i % 2), size=26, color='black'))],
     Stamp(1550, L(13), 'TIMELINE', rot=-6))

p = page('Web 1.0, Web 2.0 and Web 3.0', 2)
beat(p, '''The web is often described in three generations. Web 1.0, roughly 1991 to 2004, was the read-only web: static pages made by a few people, read by everyone, like an online brochure. Web 2.0 is the read-write web: users create content on blogs, social media, YouTube and Wikipedia; pages update with AJAX; and sites share data through A P Is.''',
     Tab(180, 236, [260, 420, 430, 430], 64, [['', 'Web 1.0', 'Web 2.0', 'Web 3.0'], ['Idea', 'read-only', 'read-write, social', 'read-write-own, intelligent'],
                                             ['Content by', 'site owners', 'users too', 'users, owned by users'], ['Pages', 'static HTML', 'dynamic, AJAX, APIs', 'semantic data, AI, blockchain'],
                                             ['Examples', 'early news sites', 'YouTube, Wikipedia', 'Semantic Web (RDF), dApps'], ['Years', '1991-2004', '2004-now', 'emerging']],
         color='blue', size=28))
beat(p, '''Web 3.0 has two meanings, and you should mention both. Tim Berners-Lee's Semantic Web: data with meaning that machines can understand, using standards like R D F. And the newer idea of a decentralised web built on blockchains, where users own their data. Today, A I assistants are also changing how we use the web.''',
     T(9, 'Web 3.0 has [h:two meanings]: (1) [h:Semantic Web] (Berners-Lee): machine-readable data, RDF, ontologies', size=29, color='black'),
     T(10, '(2) [h:decentralised web] on blockchains: users own their data and identity', x=400, size=29, color='black'),
     Stamp(1550, L(12), 'MOST ASKED', rot=-6))

# ===================================================================================== CH 3: CLIENT-SERVER
p = chapter(3, 'Chapter three. Client-server computing, browsers and servers.')

p = page('Internet vs World Wide Web', 3)
beat(p, '''Students often mix these up. The internet is the global network of networks: the cables, routers, and the T C P I P protocols connecting billions of devices. The World Wide Web is one service that runs on top of the internet: a huge collection of pages, linked by hyperlinks, that you reach with a browser using H T T P. Email, file transfer and video calls also use the internet, but they're not the web.''',
     Tab(180, 236, [360, 590, 590], 60, [['', 'Internet', 'World Wide Web'], ['What', 'network of networks (infrastructure)', 'a service on the internet'],
                                         ['Made of', 'cables, routers, TCP/IP', 'web pages, hyperlinks, HTTP'], ['Started', '1969 (ARPANET), TCP/IP in 1983', '1989-1991 (Tim Berners-Lee)'],
                                         ['Accessed by', 'any network app', 'a web browser'], ['Other services', 'email, FTP, VoIP, gaming', '(only the web)']], color='blue', size=28),
     T(8, 'Analogy: the internet is the [h:road network]; the web is one kind of [h:traffic] on it.', size=31, color='green'),
     Stamp(1550, L(10), 'COMPARE', rot=-6))

p = page('Client-Server Computing', 3)
beat(p, '''The web is built on client-server computing. A client asks for a service; a server provides it. Your browser is the client; the machine that hosts the website is the server. One server can serve thousands of clients at once. In a peer-to-peer system, by contrast, every computer is both client and server, like BitTorrent.''',
     *[Box(180, 270 + 110 * i, 220, 80, f'Client {i + 1}', 'blue', size=28, fill='sky') for i in range(3)],
     Box(700, 340, 260, 130, 'Server', 'green', size=34, fill='green'), *[Arr(404, 310 + 110 * i, 696, 380 + 30 * i, 'grey', both=True) for i in range(3)],
     T(0, 'client: [h:requests]  ·  server: [h:responds]', x=1060, y=L(2), size=30, color='black'), T(0, 'one server, many clients', x=1060, y=L(3), size=30, color='black'),
     T(0, 'peer-to-peer: every node is both', x=1060, y=L(4), size=30, color='black'))
beat(p, '''Web applications are usually split into tiers. In two-tier, the client talks directly to the database server. In three-tier, the most common for web apps, there's a presentation tier, the browser; an application tier, the web server running your P H P, Java or Node code; and a data tier, the database. N-tier adds more layers like caches, load balancers, or separate services. More tiers means better security and scalability, but more complexity.''',
     Flow(180, L(8), ['Presentation\n(browser)', 'Application\n(PHP / Java / Node)', 'Data\n(MySQL / MongoDB)'], w=420, h=100, gap=140, color='blue', size=29),
     T(11, '[h:2-tier]: client <-> database   ·   [h:3-tier]: client <-> app server <-> database   ·   [h:n-tier]: + caches, load balancers', size=28, color='black'),
     T(12, 'More tiers: better security and scaling, but more complexity', size=29, color='green'),
     Stamp(1550, L(13), 'DRAW THIS', rot=-6))

p = page('Browsers, Web Servers & Static vs Dynamic', 3)
beat(p, '''A web browser has a user interface, a rendering engine that turns H T M L and C S S into pixels, like Blink in Chrome, Gecko in Firefox, and WebKit in Safari, a JavaScript engine like V8, a networking layer, and storage for cookies and cache. A web server is software that listens for H T T P requests: Apache H T T P Server, Nginx, and Microsoft I I S serve files and run scripts, Apache Tomcat runs Java servlets, and Node.js can be its own server.''',
     Tab(180, 236, [770, 770], 54, [['Browser parts (client)', 'Web servers'], ['user interface (address bar, tabs)', 'Apache HTTP Server: static files, PHP'],
                                    ['rendering engine: Blink, Gecko, WebKit', 'Nginx: fast, reverse proxy'], ['JavaScript engine: V8, SpiderMonkey', 'Microsoft IIS: ASP.NET'],
                                    ['networking, storage (cookies, cache)', 'Apache Tomcat: Servlets + JSP'], ['', 'Node.js: the app is the server']], color='blue', size=27))
beat(p, '''A static website sends the same pre-written files to everyone: fast and simple, like a portfolio. A dynamic website builds each page when it's requested, using server-side code and a database, so content changes per user: like a bank or a shopping site. Client-side scripts, in JavaScript, run in the browser; server-side scripts run on the server.''',
     Tab(180, L(8) + 10, [360, 590, 590], 54, [['', 'Static website', 'Dynamic website'], ['Pages', 'same files for everyone', 'built per request, per user'],
                                              ['Made with', 'HTML, CSS, JS only', '+ PHP / JSP / Node + database'], ['Speed, cost', 'fast, cheap hosting', 'slower, needs a server'],
                                              ['Example', 'portfolio, documentation', 'banking, shopping, social media']], color='black', size=27),
     Stamp(1550, L(14) - 4, 'COMPARE', rot=-6))

# ===================================================================================== CH 4: PROTOCOLS & URLS
p = chapter(4, 'Chapter four. Internet protocols and U R Ls.')

p = page('The TCP/IP Model', 4)
beat(p, '''A protocol is a set of rules for communication. The internet uses the T C P I P model with four layers. The application layer holds the protocols apps use: H T T P, F T P, S M T P and D N S. The transport layer, T C P or U D P, carries data between programs using port numbers. The internet layer, I P, routes packets between networks using I P addresses. And the link layer moves bits over Ethernet or Wi-Fi.''',
     Tab(180, 236, [330, 700, 510], 60, [['TCP/IP layer', 'Protocols', 'OSI layers'], ['Application', 'HTTP, HTTPS, FTP, SMTP, POP3, IMAP, DNS, SSH', '7, 6, 5'],
                                         ['Transport', 'TCP (reliable), UDP (fast)', '4'], ['Internet', 'IP (IPv4, IPv6), ICMP', '3'], ['Link', 'Ethernet, Wi-Fi', '2, 1']], color='blue', size=28))
beat(p, '''T C P versus U D P is a classic question. T C P is connection-oriented: it sets up a connection with a handshake, numbers every byte, resends lost data, and delivers everything in order. U D P just sends packets, with no connection and no guarantee, which makes it faster. Web pages, email and file transfers use T C P. Video calls, online games and D N S lookups often use U D P, and H T T P 3 runs on QUIC, which is built on U D P.''',
     Tab(180, L(7), [360, 590, 590], 54, [['', 'TCP', 'UDP'], ['Connection', 'yes (3-way handshake)', 'no'], ['Reliable, ordered', 'yes: resends lost data', 'no guarantee'],
                                         ['Speed', 'slower', 'faster, less overhead'], ['Used by', 'HTTP/1.1, HTTP/2, email, FTP', 'DNS, video calls, games, QUIC (HTTP/3)']], color='black', size=27),
     Stamp(1550, L(13), 'MOST ASKED', rot=-6))

p = page('IP Addresses, DNS, Ports & Email Protocols', 4)
beat(p, f'''Every device on the internet has an I P address. I P version four uses thirty-two bits, written like one nine two dot one six eight dot one dot ten: that's two to the thirty-two, about four point three billion addresses, which ran out. I P version six uses one hundred twenty-eight bits: about three point four times ten to the thirty-eight addresses. Humans use names, so D N S translates a name like example dot com into an I P address, asking the root servers, then the dot com servers, then the domain's own server.''',
     T(0, f'IPv4: 32 bits, e.g. 192.168.1.10  ->  2³² = [h:{IPV4:,}] ≈ 4.3 billion (ran out)', size=30, color='black'),
     T(1, f'IPv6: 128 bits, e.g. 2001:db8::1  ->  2¹²⁸ ≈ [h:3.4 × 10³⁸] addresses', size=30, color='black'),
     Flow(180, L(2) + 10, ['browser asks\nresolver', 'root server\n(.)', 'TLD server\n(.com, .in)', 'authoritative\n(example.com)', 'IP address\nreturned'], w=270, h=96, gap=47, color='blue', size=25))
beat(p, '''Port numbers tell the server which program should get the data. Remember these: eighty for H T T P, four four three for H T T P S, twenty-one for F T P, twenty-two for S S H, twenty-five for S M T P, one ten for pop 3, one forty-three for eye map, fifty-three for D N S. For email: S M T P sends mail; pop 3 downloads it to one device and usually deletes it from the server; eye map keeps it on the server and syncs all your devices. MIME lets email carry attachments and non-English text.''',
     Tab(180, L(6) + 4, [230, 230, 230, 230, 230, 230, 230], 50, [['HTTP', 'HTTPS', 'FTP', 'SSH', 'SMTP', 'POP3', 'IMAP'], ['80', '443', '20, 21', '22', '25 / 587', '110', '143']], color='black', size=28),
     T(0, 'also: DNS 53 · MySQL 3306 · Tomcat 8080 · MongoDB 27017', x=180, y=L(9) + 20, size=28, color='blue'),
     T(11, '[h:SMTP] sends mail · [h:POP3] downloads (usually deletes from server) · [h:IMAP] keeps it on the server, syncs devices', size=28, color='black'),
     T(12, '[h:MIME]: attachments, images, non-English text in email · [h:FTP]: file transfer · [h:SSH]: secure remote login', size=28, color='black'),
     Stamp(1550, L(13) + 20, 'MEMORISE', rot=-6))

p = page('Anatomy of a URL: Numerical', 4)
UP = url_parts()
beat(p, f'''A U R L, uniform resource locator, is the address of a resource. Let's take it apart. H T T P S is the scheme, the protocol. www dot example dot com is the host. Eight four four three is the port: when it's missing, the default for H T T P S is four four three. Slash students slash list dot p h p is the path. After the question mark comes the query string, with name-value pairs joined by ampersands: branch equals C S E and year equals three. And after the hash is the fragment, which jumps to a part of the page and is never even sent to the server.''',
     M(180, L(1), URL_EX, 33, 'black'),
     Tab(180, L(2) + 20, [300, 520, 720], 52, [['Part', 'Value', 'Meaning'], ['scheme', UP['scheme'], 'protocol'], ['host', UP['host'], 'server name (DNS turns it into an IP)'],
                                             ['port', UP['port'], 'default: 80 for http, 443 for https'], ['path', UP['path'], 'which file / resource'],
                                             ['query', UP['query'], 'name=value pairs after ?, joined by &'], ['fragment', UP['fragment'], 'after #: a spot on the page (not sent to server)']],
         color='blue', size=27))
beat(p, '''Two more terms. A U R I, uniform resource identifier, is the general name for any identifier. A U R L is a U R I that also tells you where and how to fetch it. A U R N names something without a location, like an I S B N for a book. So every U R L is a U R I, but not every U R I is a U R L.''',
     T(11, '[h:URI] = any identifier · [h:URL] = URI + location ("https://...") · [h:URN] = name only (urn:isbn:9780131103627)', size=28, color='black'),
     T(12, 'Every URL is a URI, but not every URI is a URL', size=30, color='green'),
     Stamp(1580, L(0), 'NUMERICAL', rot=-6))

# ===================================================================================== CH 5: HTTP IN DEPTH
p = chapter(5, 'Chapter five. H T T P in depth.')

BODY = 'email=riya%40example.com&password=Web%402026x'
p = page('HTTP Request and Response Messages', 5)
beat(p, f'''H T T P, the hypertext transfer protocol, is a request-response protocol, and it's stateless: each request is independent, and the server doesn't remember the previous one. That's why we need cookies and sessions. Here's a real request message. The first line is the request line: method, path, and version. Then headers, one per line, a blank line, and the body. This is a login form being posted, so the body holds the form data, and Content-Length says it's {len(BODY)} bytes.''',
     Card(L(0) - 6, ['POST /login.php HTTP/1.1                       <- request line: method, path, version', 'Host: www.example.com', 'User-Agent: Mozilla/5.0 ... Chrome/158',
                     'Content-Type: application/x-www-form-urlencoded', f'Content-Length: {len(BODY)}', 'Cookie: PHPSESSID=9f2c...', '                                               <- blank line',
                     BODY], 'HTTP request', size=24, gap=36, fill='sky'))
beat(p, '''The response has the same shape: a status line, H T T P one point one, two hundred, OK; headers like Content-Type, Content-Length, Set-Cookie and Cache-Control; a blank line; and the body, here the H T M L page. Open your browser's developer tools, press F twelve, and the Network tab shows these messages for every request.''',
     Card(L(9) - 2, ['HTTP/1.1 200 OK                                <- status line', 'Content-Type: text/html; charset=UTF-8', 'Set-Cookie: PHPSESSID=9f2c...; HttpOnly; Secure',
                     'Cache-Control: no-store', '', '<!DOCTYPE html><html>...'], 'HTTP response', size=24, gap=36, fill='green', color='green', lab_color='green'),
     Stamp(1480, 110, 'F12 > NETWORK', rot=-6))

p = page('HTTP Methods & Status Codes', 5)
MET = [('GET', 'read a resource', 'no', 'yes', 'yes'), ('POST', 'create / submit data', 'yes', 'no', 'no'), ('PUT', 'replace a resource', 'yes', 'no', 'yes'),
       ('PATCH', 'change part of it', 'yes', 'no', 'no'), ('DELETE', 'delete it', 'optional', 'no', 'yes'), ('HEAD', 'headers only, no body', 'no', 'yes', 'yes'),
       ('OPTIONS', 'which methods are allowed (CORS)', 'no', 'yes', 'yes')]
beat(p, '''H T T P methods say what you want to do. GET reads, POST creates or submits, PUT replaces, PATCH changes part of something, DELETE deletes, HEAD gets only the headers, and OPTIONS asks what's allowed. Two exam words. Safe means it doesn't change anything on the server: GET, HEAD and OPTIONS. Idempotent means doing it twice has the same effect as doing it once: GET, PUT and DELETE are idempotent; POST is not, which is why the browser warns you before resubmitting a payment form.''',
     Tab(180, 236, [220, 560, 220, 220, 300], 50, [['Method', 'Purpose', 'Body?', 'Safe?', 'Idempotent?']] + [list(r) for r in MET], color='blue', size=26))
beat(p, '''Status codes come in five classes. One hundreds are informational. Two hundreds mean success: two hundred OK, two oh one created, two oh four no content. Three hundreds are redirects: three oh one moved permanently, three oh two found, three oh four not modified, meaning use your cached copy. Four hundreds are client errors: four hundred bad request, four oh one unauthorized, four oh three forbidden, four oh four not found. Five hundreds are server errors: five hundred internal server error, five oh three service unavailable.''',
     Tab(180, L(8) + 6, [180, 340, 1020], 50, [['Class', 'Meaning', 'Common codes'], ['1xx', 'informational', '100 Continue, 101 Switching Protocols'],
                                              ['2xx', 'success', '200 OK · 201 Created · 204 No Content'], ['3xx', 'redirect', '301 Moved Permanently · 302 Found · 304 Not Modified'],
                                              ['4xx', 'client error', '400 Bad Request · 401 Unauthorized · 403 Forbidden · 404 Not Found · 405'],
                                              ['5xx', 'server error', '500 Internal Server Error · 502 Bad Gateway · 503 Service Unavailable']], color='black', size=26,
         fills={(4, 0): 'pink', (5, 0): 'pink'}))

p = page('HTTP Versions, HTTPS & Page-Load: Numerical', 5)
tr, su, tot = page_load(); tr3, su3, tot3 = page_load(rtts=3); b64 = basic_auth()
beat(p, '''H T T P has evolved. Version one point oh, in 1996, opened a new connection for every file. One point one, in 1997, added persistent connections and the Host header, so one server can host many websites. H T T P 2, in 2015, is binary, compresses headers, and multiplexes many requests on one connection. H T T P 3, in 2022, runs over QUIC on U D P: faster connection set-up, and a lost packet no longer blocks everything else. H T T P S is H T T P inside T L S encryption, on port four four three: it gives confidentiality, integrity, and proves the server's identity with a certificate.''',
     Tab(180, 236, [220, 160, 1160], 50, [['Version', 'Year', 'Key change'], ['HTTP/1.0', '1996', 'one TCP connection per request'],
                                         ['HTTP/1.1', '1997', 'persistent connections, Host header (virtual hosting), chunked transfer'],
                                         ['HTTP/2', '2015', 'binary frames, multiplexing, header compression (HPACK)'], ['HTTP/3', '2022', 'over QUIC (UDP): faster set-up, no head-of-line blocking']],
         color='blue', size=27),
     T(6, '[h:HTTPS] = HTTP + TLS (port 443): confidentiality · integrity · server authentication (certificate)', size=29, color='black'))
beat(p, f'''Two numericals. One: how long does a two point five megabyte page take on a twenty megabit per second connection with fifty millisecond round trips? Transfer time: two point five times eight megabits, divided by twenty, is one second. Set-up: one round trip each for D N S, T C P, T L S and the request itself, four times fifty, two hundred milliseconds. Total: one point two seconds. With H T T P 3, QUIC combines the T C P and T L S set-up, saving a round trip: one point one five seconds. Two: for basic authentication, the browser sends riya colon password in Base64, which is encoding, not encryption, so always use H T T P S.''',
     T(8, f'Transfer = 2.5 MB × 8 / 20 Mbps = [h:{tr:.1f} s];  set-up = 4 RTT (DNS, TCP, TLS, request) × 50 ms = [h:{su * 1000:.0f} ms]', size=28, color='black'),
     T(9, f'Total ≈ [h:{tot:.2f} s].   HTTP/3 (QUIC merges TCP + TLS): 3 RTT -> {su3 * 1000:.0f} ms -> [h:{tot3:.2f} s]', size=28, color='black'),
     T(11, f'Basic auth: base64("{BASIC_EX}") = [h:{b64}]  ->  header  Authorization: Basic {b64}', size=28, color='black'),
     T(12, '[r:Base64 is encoding, not encryption]: anyone can decode it, so use HTTPS', size=29, color='black'),
     Stamp(1580, L(8) - 20, 'NUMERICAL', rot=-6))

# ===================================================================================== CH 6: WEB DEVELOPMENT STRATEGIES
p = chapter(6, 'Chapter six. Web development strategies, services and tools.')

p = page('Web Development Strategy & Writing Web Projects', 6)
beat(p, '''A successful website needs a plan, not just code. A typical web development strategy has seven steps. Define the goals and the audience. Plan the content and a sitemap. Design wireframes and the user interface. Develop the front end and back end. Test on different browsers and phones, and for accessibility and security. Deploy to a host with a domain and H T T P S. And maintain it: updates, backups, S E O and analytics.''',
     Flow(180, L(0) + 10, ['1. goals,\naudience', '2. plan: content,\nsitemap', '3. design: wire-\nframes, UI/UX', '4. develop:\nfront + back'], w=330, h=96, gap=73, color='blue', size=27),
     Flow(180, L(2) + 30, ['5. test: browsers,\naccessibility', '6. deploy:\nhost, domain', '7. maintain:\nSEO, updates'], w=330, h=96, gap=73, color='green', size=27))
beat(p, '''Some strategy terms to know. Mobile-first: design for small screens, then enhance for larger ones. Progressive enhancement: a basic page that works everywhere, with extras for modern browsers; its opposite is graceful degradation. And when writing a web project, keep a clean folder structure, use version control with Git, test locally on a development server like XAMPP for P H P, Tomcat for Java or Node for JavaScript, and only then deploy.''',
     T(5, '[h:Mobile-first]: design for phones first, then enhance for bigger screens', size=30, color='black'),
     T(6, '[h:Progressive enhancement]: basic page works everywhere, extras where supported (opposite: [h:graceful degradation])', size=28, color='black'),
     Card(L(8) - 10, ['my-site/', '  index.html      css/style.css      js/app.js      images/', '  (server side) php/ or src/ + a database', 'git init -> commit -> test locally (XAMPP / Tomcat / Node) -> deploy'],
          'writing a web project', size=27, gap=46),
     Stamp(1550, L(13), 'LONG ANSWER', rot=-6))

p = page('Internet Services, Tools & Connecting to the Internet', 6)
beat(p, '''Internet services you should be able to list: the World Wide Web, email, file transfer, chat and video calls, search engines, social media, cloud storage, remote login with S S H, and online forums. And the developer's tools: browsers with developer tools, code editors like V S Code, web servers, Git and GitHub, and A P I testers like curl or Postman.''',
     Tab(180, 236, [770, 770], 52, [['Internet services', 'Developer tools'], ['WWW, email, FTP', 'browser + DevTools (F12)'], ['chat, video calls (VoIP)', 'code editor: VS Code'],
                                    ['search engines, social media', 'local servers: XAMPP, Tomcat, Node'], ['cloud storage, online office', 'Git + GitHub'],
                                    ['remote login (SSH), forums', 'curl / Postman to test APIs']], color='blue', size=27))
beat(p, '''To connect to the internet, you need a device, a modem or router, and an internet service provider, an I S P. Connection types include fibre to the home, the fastest wired option today, cable and D S L over phone lines, mobile data on 4G and 5G, Wi-Fi to share it locally, and satellite for remote places. To publish a website, you need hosting, shared, V P S, cloud, or free static hosting like GitHub Pages, and a domain name, connected through D N S records: an A record points a name to an I P version four address, a C name to another name, and M X to the mail server.''',
     Tab(180, L(7) + 6, [380, 1160], 50, [['Connection', 'Notes'], ['Fibre (FTTH)', 'fastest wired, very low latency'], ['Cable, DSL', 'over TV cable / phone lines'],
                                         ['Mobile 4G / 5G', 'wireless, anywhere with coverage'], ['Satellite', 'remote areas, higher latency']], color='black', size=26),
     T(13, 'Publish: [h:hosting] (shared, VPS, cloud, GitHub Pages) + [h:domain] + DNS records (A, AAAA, CNAME, MX)', size=28, color='black'))
