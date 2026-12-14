'''Web Technology one-shot: narration beats + handwritten note elements.
Merged syllabus of major universities (B.Tech, MCA, MSc, M.Tech) + 4 hands-on projects. Every number comes from wt_numericals.py or measured output; all code is in code/ and is run.
Chapters live in parts/*.py (run in this namespace, in order).
Markup inside text: [r:red] [g:green] [k:black] [h:yellow highlight] [p:pink highlight]'''
import os, json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from wt_numericals import *

PAGES = []
import re
SPEAK = {'HTTPS': 'H T T P S', 'HTTP/1.1': 'H T T P 1 point 1', 'HTTP/2': 'H T T P 2', 'HTTP/3': 'H T T P 3', 'HTTP': 'H T T P', 'HTML5': 'H T M L 5', 'HTML': 'H T M L', 'XHTML': 'X H T M L',
         'DHTML': 'D H T M L', 'CSS3': 'C S S 3', 'CSS': 'C S S', 'XML': 'X M L', 'XSLT': 'X S L T', 'XSL': 'X S L', 'XSD': 'X S D', 'DTD': 'D T D', 'DTDs': 'D T Ds', 'XPath': 'X path',
         'DOM': 'dom', 'BOM': 'bom', 'SAX': 'sax', 'JSON': 'jason', 'AJAX': 'ajax', 'API': 'A P I', 'APIs': 'A P Is', 'URL': 'U R L', 'URLs': 'U R Ls', 'URI': 'U R I', 'URN': 'U R N',
         'TCP/IP': 'T C P I P', 'TCP': 'T C P', 'UDP': 'U D P', 'IP': 'I P', 'IPv4': 'I P v 4', 'IPv6': 'I P v 6', 'DNS': 'D N S', 'FTP': 'F T P', 'SMTP': 'S M T P', 'POP3': 'pop 3',
         'IMAP': 'eye map', 'MIME': 'mime', 'TLS': 'T L S', 'SSL': 'S S L', 'QUIC': 'quick', 'W3C': 'W 3 C', 'WWW': 'W W W', 'WHATWG': 'what W G', 'CERN': 'sern', 'NCSA': 'N C S A',
         'ARPANET': 'arpanet', 'NSFNET': 'N S F net', 'ISP': 'I S P', 'ISPs': 'I S Ps', 'LAN': 'lan', 'CGI': 'C G I', 'MVC': 'M V C', 'CRUD': 'crud', 'NPM': 'N P M', 'npm': 'N P M',
         'REPL': 'repple', 'PDO': 'P D O', 'XSS': 'X S S', 'CSRF': 'C S R F', 'CORS': 'cors', 'SOAP': 'soap', 'WSDL': 'W S D L', 'UDDI': 'U D D I', 'REST': 'rest', 'RESTful': 'restful',
         'JSTL': 'J S T L', 'JSP': 'J S P', 'JSPs': 'J S Ps', 'JDBC': 'J D B C', 'ODBC': 'O D B C', 'EJB': 'E J B', 'EJBs': 'E J Bs', 'JPA': 'J P A', 'JVM': 'J V M', 'JDK': 'J D K',
         'BDK': 'B D K', 'PHP': 'P H P', 'MySQL': 'my S Q L', 'SQL': 'S Q L', 'SQLite': 'S Q Lite', 'NoSQL': 'no S Q L', 'SVG': 'S V G', 'UI': 'U I', 'UX': 'U X', 'IDE': 'I D E',
         'OOP': 'O O P', 'SEO': 'S E O', 'ARIA': 'aria', 'CDN': 'C D N', 'SPA': 'S P A', 'SPAs': 'S P As', 'PWA': 'P W A', 'JS': 'J S', 'ES6': 'E S 6', 'ES2015': 'E S 2015', 'V8': 'V 8',
         'GET': 'get', 'POST': 'post', 'PUT': 'put', 'PATCH': 'patch', 'DELETE': 'delete', 'HEAD': 'head', 'OPTIONS': 'options', 'ID': 'I D', 'IDs': 'I Ds', 'OWASP': 'oh wasp',
         'XHR': 'X H R', 'jQuery': 'jay query', 'AngularJS': 'angular J S', 'Node.js': 'node J S', 'Express.js': 'express J S', 'MERN': 'mern', 'MEAN': 'mean', 'LAMP': 'lamp',
         'WAR': 'war', 'WAMP': 'wamp', 'XAMPP': 'zamp', 'CSV': 'C S V', 'PDF': 'P D F', 'RGB': 'R G B', 'HSL': 'H S L', 'em': 'em', 'rem': 'rem', 'vw': 'V W', 'vh': 'V H',
         'px': 'pixels', 'UTF-8': 'U T F 8', 'GUI': 'G U I', 'CLI': 'C L I', 'OS': 'O S', 'CPU': 'C P U', 'RAM': 'ram', 'Mbps': 'megabits per second', 'MB': 'megabytes',
         'KB': 'kilobytes', 'ms': 'milliseconds', 'RTT': 'round trip', 'RTTs': 'round trips', 'AKTU': 'A K T U', 'VTU': 'V T U', 'KTU': 'K T U', 'JNTU': 'J N T U', 'MCA': 'M C A',
         'MSc': 'M Sc', 'B.Tech': 'B tech', 'M.Tech': 'M tech', 'CSE': 'C S E', 'IT': 'I T', 'ECE': 'E C E', 'CGPA': 'C G P A', 'BaaS': 'bass', 'FaaS': 'fass', 'AWS': 'A W S',
         'H2': 'H 2', 'GUID': 'goo-id', 'MDN': 'M D N', 'VS': 'V S', 'AI': 'A I', 'LLM': 'L L M', 'LLMs': 'L L Ms', 'WebSocket': 'web socket', 'WebSockets': 'web sockets'}
def L(n): return 222 + 54 * n            # baseline of ruled line n (0..14)
def page(title, ch, kind='page', **kw): p = dict(kind=kind, title=title, ch=ch, beats=[], **kw); PAGES.append(p); return p
def beat(p, say, *els):
    flat = []
    for e in els:
        if isinstance(e, list): flat += e
        elif e: flat.append(e)
    for a, b in SPEAK.items(): say = re.sub(r'\b' + re.escape(a) + r'\b', b, say)
    p['beats'].append({'say': ' '.join(say.split()), 'els': flat})
def T(n, s, x=180, size=38, font='body', color='blue', y=None): return dict(t='text', x=int(round(x)), y=int(round(L(n) if y is None else y)), s=s, size=size, font=font, color=color)
def S(n, s, x=180, color='black', size=42, y=None): return T(n, s, x, size, 'bold', color, y)
def Box(x, y, w, h, label=None, color='black', size=32, fill=None, lc=None): return dict(t='rect', x=round(x), y=round(y), w=round(w), h=round(h), label=label, color=color, size=size, fill=fill, lc=lc or color)
def Ell(x, y, w, h, label=None, color='black', size=32, fill=None, lc=None): return dict(t='ellipse', x=round(x), y=round(y), w=round(w), h=round(h), label=label, color=color, size=size, fill=fill, lc=lc or color)
def Arr(x1, y1, x2, y2, color='black', label=None, lx=0, ly=-14, curve=0, head=True, size=28, both=False, lc=None): return dict(t='arrow', p1=(round(x1), round(y1)), p2=(round(x2), round(y2)), color=color, label=label, lx=round(lx), ly=round(ly), curve=curve, head=head, size=size, both=both, lc=lc or color)
def Ln(pts, color='black', w=4): return dict(t='line', pts=[(round(a), round(b)) for a, b in pts], color=color, w=w)
def Tab(x, y, cw, rh, rows, color='black', size=30, hdr=True, order='row', colors=None, fills=None): return dict(t='table', x=x, y=y, cw=cw, rh=rh, rows=[[str(c) for c in r] for r in rows], color=color, size=size, hdr=hdr, order=order, colors={f'{r},{c}': v for (r, c), v in (colors or {}).items()}, fills={f'{r},{c}': v for (r, c), v in (fills or {}).items()})
def Stamp(x, y, text='IMP!', color='red', rot=-8, size=34): return dict(t='stamp', x=x, y=y, text=text, color=color, rot=rot, size=size)
def M(x, y, s, size=30, color='black'): return T(0, s, x=x, y=y, size=size, font='mono', color=color)
def HL(x, y, w, h, color='yellow'): return dict(t='hl', x=round(x), y=round(y), w=round(w), h=round(h), color=color)
def Mat(x, y, rows, cw=110, rh=50, size=28, bar=None, color='black', colors=None, fills=None):
    '''matrix as a table without a header row; bar = column index after which a red | is drawn'''
    out = [Tab(x, y, [cw] * len(rows[0]), rh, rows, color=color, size=size, hdr=False, colors=colors, fills=fills)]
    if bar is not None: out.append(Ln([(x + cw * (bar + 1), y - 6), (x + cw * (bar + 1), y + rh * len(rows) + 6)], 'red', 5))
    return out
def Cells(x, y, vals, cw=64, h=56, size=28, colors=None, fills=None, color='black'):
    return Tab(x, y, [cw] * len(vals), h, [[str(v) for v in vals]], size=size, hdr=False, colors={(0, c): v for c, v in (colors or {}).items()}, fills={(0, c): v for c, v in (fills or {}).items()}, color=color)
def Node(p, name, color='blue', r=32, size=26, fill=None): return Ell(p[0] - r, p[1] - r, 2 * r, 2 * r, str(name), color=color, size=size, fill=fill)
def WEdge(a, b, w=None, color='black', r=32, side=1, size=26, off=22, width=4, at=.5):
    (x1, y1), (x2, y2) = a, b; d = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / d, (y2 - y1) / d; nx, ny = -uy, ux
    if ny > 0 or (abs(ny) < 1e-9 and nx < 0): nx, ny = -nx, -ny
    nx, ny = nx * side, ny * side; mx, my = x1 + (x2 - x1) * at + nx * off, y1 + (y2 - y1) * at + ny * off
    out = [Ln([(x1 + ux * r, y1 + uy * r), (x2 - ux * r, y2 - uy * r)], color, width)]
    if w is not None: out.append(T(0, str(w), x=mx - size * .3 * len(str(w)), y=my + size * .35, size=size, color='red'))
    return out
def board(x, y, sol, n=4, cs=62, marks=None):
    '''n x n chess board; sol = list of columns (1-based) per row, may be partial; marks = {(r, c): 'x'} for failed squares'''
    out = [Box(x + c * cs, y + r * cs, cs, cs, None, 'black', fill=('grey' if (r + c) % 2 else None)) for r in range(n) for c in range(n)]
    out += [T(0, 'Q', x=x + (col - 1) * cs + cs * .29, y=y + r * cs + cs * .74, size=int(cs * .58), font='bold', color='red') for r, col in enumerate(sol)]
    out += [T(0, 'x', x=x + (c - 1) * cs + cs * .34, y=y + (r - 1) * cs + cs * .7, size=int(cs * .5), color='grey') for (r, c) in (marks or {})]
    return out
def Card(top, lines, label=None, x=180, w=1540, size=27, gap=44, fill='sky', color='blue', lab_color='red'):
    '''card with monospace lines (pseudocode)'''
    assert all(len(s) <= int(w / (size * .6)) - 2 for s in lines), [s for s in lines if len(s) > int(w / (size * .6)) - 2]
    h = 26 + gap * len(lines)
    return ([T(0, label, x=x, y=top - 12, size=26, font='bold', color=lab_color)] if label else []) + \
           [Box(x, top, w, h, None, color, fill=fill), *[M(x + 26, top + gap * (i + 1) - 4, s, size, 'black') for i, s in enumerate(lines)]]
def Code(top, lines, label=None, **kw):
    kw.setdefault('fill', 'grey'); kw.setdefault('color', 'black'); kw.setdefault('lab_color', 'green')
    return Card(top, lines, label, **kw)
def Flow(x, y, labels, w=300, h=70, gap=60, color='blue', size=30, fill=None):
    out = []
    for i, lab in enumerate(labels):
        bx = x + i * (w + gap); out.append(Box(bx, y, w, h, lab, color, size=size, fill=fill))
        if i: out.append(Arr(bx - gap + 6, y + h / 2, bx - 6, y + h / 2, 'black'))
    return out
def Gantt(x, y, u, h, segs, color='blue', size=30): return dict(t='gantt', x=x, y=y, u=u, h=h, segs=segs, color=color, size=size)
def Bul(n, s, x=200, size=34, color='blue', dot='black'): return [T(n, '•', x=x, size=size, color=dot), T(n, s, x=x + 34, size=size, color=color)]
def fmt(v):
    if v == INF: return '∞'
    if isinstance(v, float): return f'{v:g}'
    return str(v)

def Poly(pts, color='black', w=4): return Ln(pts, color, w)
def Swatch(x, y, w, h, hexcol, label=None, size=26): return Box(x, y, w, h, label, 'black', size=size, fill=hexcol)
def mapper(ox, oy, sx, sy=None):
    sy = sx if sy is None else sy
    return lambda x, y: (ox + x * sx, oy - y * sy)
def Axes(f, xr, yr, color='grey', ticks=True, size=22, step=1):
    (xa, xb), (ya, yb) = xr, yr
    out = [Arr(*f(xa, 0), *f(xb, 0), color), Arr(*f(0, ya), *f(0, yb), color)]
    if ticks:
        out += [T(0, str(v), x=f(v, 0)[0] - 6, y=f(v, 0)[1] + 26, size=size, color='grey') for v in range(int(xa) + 1, int(xb), step) if v]
        out += [T(0, str(v), x=f(0, v)[0] - 30, y=f(0, v)[1] + 8, size=size, color='grey') for v in range(int(ya) + 1, int(yb), step) if v]
    return out
def PixGrid(x0, y0, cell, xr, yr, pix=(), fill='sky', line=None, num=True, size=22, every=1):
    """pixel grid; integer pixel (x, y) is a cell centred on that coordinate; y grows upwards"""
    (xa, xb), (ya, yb) = xr, yr
    cx = lambda x: x0 + (x - xa) * cell + cell / 2; cy = lambda y: y0 + (yb - y) * cell + cell / 2
    out = [Ln([(x0 + k * cell, y0), (x0 + k * cell, y0 + (yb - ya + 1) * cell)], 'grey', 1) for k in range(xb - xa + 2)]
    out += [Ln([(x0, y0 + k * cell), (x0 + (xb - xa + 1) * cell, y0 + k * cell)], 'grey', 1) for k in range(yb - ya + 2)]
    if num:
        out += [T(0, str(x), x=cx(x) - 7 * len(str(x)), y=y0 + (yb - ya + 1) * cell + 26, size=size, color='grey') for x in range(xa, xb + 1, every)]
        out += [T(0, str(y), x=x0 - 14 - 12 * len(str(y)), y=cy(y) + 8, size=size, color='grey') for y in range(ya, yb + 1, every)]
    out += [HL(cx(x) - cell / 2 + 2, cy(y) - cell / 2 + 2, cell - 4, cell - 4, fill) for x, y in pix]
    if line: out.append(Ln([(cx(line[0]), cy(line[1])), (cx(line[2]), cy(line[3]))], 'red', 3))
    return out, cx, cy

def CodeFile(top, path, start=1, end=None, label=None, size=24, gap=36, wrap=None, **kw):
    '''show lines start..end (1-based, inclusive) of a real, tested file in code/; wrap=N folds long lines'''
    lines = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'code', path)).read().rstrip('\n').split('\n')
    sel = [l.rstrip() for l in lines[start - 1:end]]
    if wrap:
        import textwrap
        sel = [w for l in sel for w in (textwrap.wrap(l, wrap, subsequent_indent=' ' * (len(l) - len(l.lstrip()) + 6),
                                                     break_on_hyphens=False, drop_whitespace=False) or [''])]
    return Code(top, sel, label or f'{path}  (lines {start}-{end or len(lines)})', size=size, gap=gap, **kw)
def Out(top, lines, label='output', size=24, gap=36, **kw):
    kw.setdefault('fill', 'sky'); kw.setdefault('color', 'blue')
    return Card(top, lines, label, size=size, gap=gap, lab_color='blue', **kw)
def H(s, n=8): return s[:n] + '…'
def Img(x, y, w, h, src, frame='card'): return dict(t='img', x=round(x), y=round(y), w=round(w), h=round(h), src='shots/' + src, frame=frame)
def ImgW(x, y, w, src, frame='card'):
    '''screenshot at width w, height from its own aspect ratio'''
    from PIL import Image as _I
    W, Hh = _I.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'shots', src)).size
    return Img(x, y, w, w * Hh / W, src, frame)
def ImgH(x, y, h, src, frame='card'):
    from PIL import Image as _I
    W, Hh = _I.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'shots', src)).size
    return Img(x, y, h * W / Hh, h, src, frame)
def HLc(top, gap, i0, n, w=1400, color='yellow'): return HL(180, top + gap * i0 + 6, w, gap * n, color)   # highlight code lines i0..i0+n-1 of a Card
CHAPTERS = [
 (1, 'How the Web Works', ['What happens when you open a website', 'Front end, back end, full stack', 'Tech stacks: LAMP, MERN, Java'], 3),
 (2, 'History of the Internet & Web', ['ARPANET to TCP/IP', 'Tim Berners-Lee and the WWW', 'Web 1.0, 2.0, 3.0'], 4),
 (3, 'Client-Server Computing', ['Internet vs WWW', 'Browsers and web servers', '2-tier, 3-tier, n-tier'], 4),
 (4, 'Internet Protocols & URLs', ['TCP/IP model', 'IP, DNS, email and FTP', 'URL anatomy numerical'], 4),
 (5, 'HTTP in Depth', ['Request and response messages', 'Methods and status codes', 'HTTP/1.1, 2, 3 and page-load numerical'], 5),
 (6, 'Web Development Strategies', ['Planning a web project', 'Internet services and tools', 'Hosting, domains, connecting'], 3),
 (7, 'HTML Basics', ['Document structure', 'Elements, attributes, entities', 'HTML vs XHTML vs HTML5'], 4),
 (8, 'Lists, Links, Images & Tables', ['Lists, links and images', 'Tables: rowspan and colspan numerical', 'Frames and iframes'], 4),
 (9, 'HTML Forms', ['GET vs POST', 'Form controls and HTML5 validation', 'URL-encoding numerical'], 5),
 (10, 'HTML5: Semantics, Media & APIs', ['Semantic tags', 'Audio, video, captions', 'Canvas, SVG, HTML5 APIs, accessibility'], 4),
 (11, 'CSS Basics & Selectors', ['Three ways to add CSS', 'All selector types', 'Colours and backgrounds'], 4),
 (12, 'Cascade & Specificity', ['The cascade and inheritance', 'Specificity numerical', '!important'], 5),
 (13, 'Box Model, Text & Units', ['Box model numerical', 'Margin collapsing', 'em, rem, %, vw numerical'], 5),
 (14, 'Positioning, Flexbox & Grid', ['Display, position, float', 'Flexbox numerical', 'CSS Grid'], 5),
 (15, 'Responsive Design & CSS3 Effects', ['Media queries', 'Transitions, transforms, animations', 'Bootstrap grid numerical'], 4),
 (16, 'JavaScript Basics', ['Variables and data types', 'Type coercion numerical', 'Operators, control, pop-up boxes'], 4),
 (17, 'Functions, Objects & Built-ins', ['Functions, scope, closures', 'Arrays and objects', 'Built-in objects, exceptions'], 4),
 (18, 'DOM, BOM & Events', ['The DOM tree', 'Changing the page', 'Events, bubbling, delegation'], 5),
 (19, 'Form Validation with JavaScript', ['Regular expressions', 'Validation code', 'Test results'], 4),
 (20, 'ES6+, JSON & Asynchronous JS', ['Modern syntax', 'JSON', 'Event loop numerical'], 5),
 (21, 'AJAX, Fetch, jQuery & Frameworks', ['XMLHttpRequest and readyState', 'fetch and CORS', 'jQuery, Angular, React'], 4),
 (22, 'XML Basics', ['XML rules', 'Well-formed vs valid', 'Namespaces, XML vs HTML'], 4),
 (23, 'DTD & XML Schema', ['DTD', 'XML Schema (XSD)', 'Validation output'], 5),
 (24, 'DOM, SAX, XPath & XSLT', ['DOM vs SAX parsers', 'XPath numerical', 'XSLT transformation'], 5),
 (25, 'Web Services: SOAP & REST', ['SOAP, WSDL, UDDI', 'REST principles', 'XML vs JSON numerical'], 4),
 (26, 'PHP Basics', ['How PHP runs', 'Variables, arrays, functions', 'Superglobals'], 4),
 (27, 'PHP Forms, Cookies & Sessions', ['Form handling', 'Cookies and sessions', 'State management compared'], 5),
 (28, 'PHP with MySQL, Security & MVC', ['PDO CRUD', 'SQL injection demo', 'MVC and Laravel'], 5),
 (29, 'Java Servlets', ['CGI vs servlets', 'Servlet life cycle', 'Forward vs redirect'], 5),
 (30, 'Session Tracking, Cookies & Filters', ['Four techniques', 'HttpSession and cookies', 'Filters'], 4),
 (31, 'JSP', ['JSP life cycle', 'Elements and implicit objects', 'Actions, EL, JSTL, MVC'], 5),
 (32, 'JDBC', ['Architecture and drivers', 'Steps to connect', 'PreparedStatement'], 4),
 (33, 'JavaBeans & EJB', ['JavaBean rules', 'Bound properties', 'Session, entity, message beans'], 4),
 (34, 'Java Networking', ['InetAddress and URL', 'TCP sockets', 'UDP datagrams'], 3),
 (35, 'Node.js Fundamentals', ['Event loop and non-blocking I/O', 'Modules, NPM, REPL', 'Events, callbacks, http server'], 4),
 (36, 'Express, REST APIs & MongoDB', ['Routing and middleware', 'REST API code', 'MongoDB CRUD and join'], 5),
 (37, 'Web Security & Performance', ['XSS, SQL injection, CSRF', 'HTTPS, CORS, cookies', 'Speed and SEO'], 4),
 (38, 'Project 1: Responsive Portfolio', ['HTML and CSS code', 'Mobile view', 'Deploy on GitHub Pages'], 4),
 (39, 'Project 2: JavaScript To-Do App', ['State and rendering', 'Events and storage', 'fetch and async'], 4),
 (40, 'Project 3: PHP Student Portal', ['Register and login', 'CRUD dashboard', 'Tests'], 5),
 (41, 'Project 4: Full-Stack REST App', ['Express API', 'fetch client', 'Tests'], 5),
 (42, 'Web Developer Roadmap', ['Front end, back end, full stack', 'Projects and portfolio', 'Careers'], 3),
 (43, 'Revision & Exam Questions', ['Comparisons', 'Numbers to remember', 'Most asked questions'], 5),
]
def chapter(i, say=None):
    n, t, subs, stars = CHAPTERS[i - 1]
    p = page(t, n, kind='chapter', num=n, subs=subs, stars=stars)
    beat(p, say or f'Chapter {n}. ' + t.replace('&', 'and'))
    return p

for part in sorted(os.listdir(f'{HERE}/parts')):
    if part.endswith('.py'): exec(open(f'{HERE}/parts/{part}').read())

if __name__ == '__main__':
    json.dump({'pages': PAGES, 'chapters': CHAPTERS}, open(f'{HERE}/wt_script.json', 'w'), indent=1, ensure_ascii=False)
    nb = sum(len(p['beats']) for p in PAGES); nw = sum(len(b['say'].split()) for p in PAGES for b in p['beats'])
    print('pages', len(PAGES), 'beats', nb, 'words', nw, 'est minutes', round(nw / 150, 1))
