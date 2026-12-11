'''Every number shown in the Web Technology one-shot comes from here (or from files the code produced).'''
import base64, json, os, re, urllib.parse
HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.join(HERE, 'code')

# ---------------------------------------------------------------- Unit 1: URLs, HTTP, page-load time
URL_EX = 'https://www.example.com:8443/students/list.php?branch=CSE&year=3#top'
def url_parts(u=URL_EX):
    p = urllib.parse.urlsplit(u)
    return dict(scheme=p.scheme, host=p.hostname, port=p.port, path=p.path, query=p.query, fragment=p.fragment)

FORM_EX = {'name': 'Riya Sharma', 'msg': 'Hi! 50% off & more'}
def form_encoded(d=FORM_EX): return urllib.parse.urlencode(d)                  # application/x-www-form-urlencoded

BASIC_EX = 'riya:Web@2026'
def basic_auth(s=BASIC_EX): return base64.b64encode(s.encode()).decode()     # Authorization: Basic ...
def base64_len(n): return 4 * ((n + 2) // 3)                                  # Base64 output length

def page_load(size_mb=2.5, mbps=20, rtt_ms=50, rtts=4):
    transfer = size_mb * 8 / mbps                                              # seconds
    setup = rtts * rtt_ms / 1000                                               # DNS + TCP + TLS + HTTP request
    return transfer, setup, transfer + setup

IPV4 = 2 ** 32; IPV6 = 2 ** 128

# ---------------------------------------------------------------- Unit 3: CSS (all measured in Chrome by code/css/*.html)
MEAS = json.load(open(os.path.join(CODE, 'css', 'measured.json')))
MEAS2 = json.load(open(os.path.join(CODE, 'css', 'measured2.json')))     # position, grid fr, Bootstrap columns (Chrome)
SPEC = [('p', (0, 0, 1)), ('.note', (0, 1, 0)), ('#intro', (1, 0, 0)), ('div p.note', (0, 1, 2)), ('#box .note', (1, 1, 0)),
        ('p (written last)', (0, 0, 1))]
def specificity(sel):
    '''(ids, classes/attributes/pseudo-classes, elements/pseudo-elements) for simple selectors'''
    ids = len(re.findall(r'#[\w-]+', sel))
    cls = len(re.findall(r'\.[\w-]+|\[[^\]]+\]|(?<!:):(?!:)[\w-]+', sel))
    els = len(re.findall(r'(?:^|[\s>+~])([a-zA-Z][\w-]*)', sel)) + len(re.findall(r'::[\w-]+', sel))
    return ids, cls, els
SPEC_MORE = ['ul li', 'nav a:hover', '#menu li.active a', 'input[type="email"]', 'p::first-line', 'body #main .card h2']

def box(width=300, padding=20, border=5, margin=30, sizing='content-box'):
    if sizing == 'content-box':
        content = width; total = width + 2 * padding + 2 * border
    else:
        total = width; content = width - 2 * padding - 2 * border
    return content, total, total + 2 * margin

def flex_grow(container=600, basis=(100, 100, 100), grow=(1, 2, 3)):
    free = container - sum(basis)
    return [b + free * g / sum(grow) for b, g in zip(basis, grow)]
def flex_shrink(container=600, basis=(300, 300, 200), shrink=(1, 2, 1)):
    over = sum(basis) - container
    w = [s * b for s, b in zip(shrink, basis)]
    return [b - over * x / sum(w) for b, x in zip(basis, w)]

def bootstrap_col(n, row_px=1200): return n / 12 * 100, n / 12 * row_px

# ---------------------------------------------------------------- Unit 4: JavaScript (outputs captured from node)
def out(path): return open(os.path.join(CODE, path)).read().rstrip('\n').split('\n')
XHR_STATES = [(0, 'UNSENT', 'object created, open() not called'), (1, 'OPENED', 'open() called'),
              (2, 'HEADERS_RECEIVED', 'send() called, headers arrived'), (3, 'LOADING', 'body downloading'),
              (4, 'DONE', 'complete (check status 200)')]

# ---------------------------------------------------------------- Unit 5: XML vs JSON size for the same 3 students
def xml_json_sizes():
    import xml.etree.ElementTree as ET
    root = ET.parse(os.path.join(CODE, 'xml', 'students-xsd.xml')).getroot()
    data = []
    for s in root:
        d = {'id': s.get('id'), 'name': s.findtext('name'), 'branch': s.findtext('branch'), 'cgpa': float(s.findtext('cgpa'))}
        if s.find('email') is not None: d['email'] = s.findtext('email')
        d['skills'] = [k.text for k in s.findall('skill')]
        data.append(d)
    xml_min = re.sub(r'>\s+<', '><', ET.tostring(root, encoding='unicode'))
    js = json.dumps({'students': data}, separators=(',', ':'))
    return len(xml_min.encode()), len(js.encode()), js

# ---------------------------------------------------------------- Units 6-8: sessions, cookies
COOKIE_7_DAYS = 7 * 24 * 60 * 60
SESSION_TIMEOUT_MIN = 30

if __name__ == '__main__':
    print(url_parts()); print(form_encoded()); print(basic_auth(), base64_len(len(BASIC_EX)))
    print(page_load(), page_load(rtts=3)); print(IPV4, f'{IPV6:.2e}')
    for s, v in SPEC: print(s, v, specificity(s.split(' (')[0]))
    for s in SPEC_MORE: print(s, specificity(s))
    print(box(), box(sizing='border-box')); print(flex_grow(), flex_shrink()); print(bootstrap_col(4), bootstrap_col(3))
    print(MEAS['flex']); print(xml_json_sizes()[:2]); print(COOKIE_7_DAYS)
