# Web Technology one-shot: tested code (TechVibe24)

Made by P Om Shiva, M.Tech CSE (2nd year), Pondicherry University.

Every program in the video is in this folder. Each `*.out.txt` file is the real output of a real run.

| Folder | What it is | How to run |
|---|---|---|
| `html/portfolio/` | **Project 1**: responsive portfolio (HTML5 + CSS3, flexbox, grid, media query) | Open `index.html` in a browser |
| `html/basics/` | Lists, links, images, table (rowspan/colspan), HTML5 form, audio/video with captions, canvas vs SVG | Open the `.html` files (`media.html` needs a server: `python -m http.server`) |
| `css/` | Specificity, box model, units, flexbox, grid, positioning, sprites, CSS3 effects, Bootstrap 5.3.9 | Open the `.html` files; `measured*.json` are the sizes Chrome measured |
| `js/node-demos/` | Variables, data types, coercion, functions, closures, objects, classes, JSON, async, event loop | `node basics.js` (etc.) |
| `js/dom/` | DOM, events, bubbling, delegation, pop-up boxes, BOM | `python -m http.server`, then open `/js/dom/` |
| `js/validate/` | Form validation with regular expressions | Open `index.html`; `node test.js` runs the 9 test cases |
| `js/ajax/` | XMLHttpRequest, fetch, jQuery 4.1.0 | `python -m http.server`, then open `/js/ajax/` |
| `js/todo/` | **Project 2**: to-do app (state, render, localStorage, fetch, XSS-safe) | `python -m http.server`, then open `/js/todo/` |
| `xml/` | XML, DTD, XSD, XPath, XSLT, DOM and SAX parsers in Java | `xmllint --noout --valid students.xml`; `javac DomParse.java && java DomParse` |
| `php/` | PHP basics, forms, cookies and sessions, SQL-injection demo, **Project 3**: student portal with login | `php -S localhost:8000`; `bash test_portal.sh` runs 13 tests |
| `java/` | Java networking (InetAddress, URL, URLConnection, TCP, UDP) and a JavaBean | `javac NetDemo.java && java NetDemo` |
| `java-web/` | Servlets, filter, session tracking, JSP, JSTL, EL, JDBC (H2), MVC | `mvn package`, copy `target/portal.war` to Tomcat 10.1 `webapps/`; `bash test_web.sh http://localhost:8080/portal` runs 18 tests |
| `node/core/` | Node modules, events, files, http server | `node modules.js` (etc.) |
| `node/api/` | **Project 4**: Express 5 REST API + MongoDB + fetch front end | `npm install`, then `npm start` (set `MONGO_URL` for a cloud database); `bash test_api.sh` runs 12 tests |

Tested with Chrome, Node 22, PHP 8.3, Java 21, Maven 3.9, Apache Tomcat 10.1, MongoDB 8 and Express 5.
The Tomcat and MongoDB tests run automatically on GitHub Actions; their outputs are saved in `java-web/` and `node/api/`.
