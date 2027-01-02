# ===================================================================================== HELPERS + INTRO
def qpage(num, tag, src, say, ch, maxh=680, x=None):
    '''question shown alone on its own page (tall question images); the solution goes on the next page'''
    p = page(f'PYQ {num} · {tag}', ch, pyq=tag)
    img, n = QImg(src, maxh=maxh, x=x)
    beat(p, say, img, T(14, 'Pause the video and try it first!', x=1300, size=30, font='bold', color='red'))
    return p

def qinline(num, tag, src, say, ch, maxh=300):
    '''short question image at the top of a page; returns (page, first free line under it)'''
    p = page(f'PYQ {num} · {tag}', ch, pyq=tag)
    img, n = QImg(src, maxh=maxh)
    beat(p, say, img)
    return p, n

def Plot(px, py, w, h, xr, yr, curves, axis='grey', dots=(), notes=()):
    '''small hand-drawn graph: box (px, py, w, h) maps x in xr and y in yr.
    curves = [(f, color, (a, b))]; dots = [(x, y, color, label)]; notes = [(x, y, text, color)] in data units'''
    (x0, x1), (y0, y1) = xr, yr
    X = lambda x: px + (x - x0) / (x1 - x0) * w
    Y = lambda y: py + h - (y - y0) / (y1 - y0) * h
    els = []
    if y0 <= 0 <= y1: els.append(Arr(px, Y(0), px + w, Y(0), axis, head=True, size=22))
    if x0 <= 0 <= x1: els.append(Arr(X(0), py + h, X(0), py, axis, head=True, size=22))
    for f, color, (a, b) in curves:
        seg = []
        for k in range(81):
            t = a + (b - a) * k / 80
            v = f(t)
            if v is not None and y0 <= v <= y1: seg.append((X(t), Y(v)))
            else:
                if len(seg) > 1: els.append(Ln(seg, color, 5))
                seg = []
        if len(seg) > 1: els.append(Ln(seg, color, 5))
    for d in dots:
        x, y, color, label = d[:4]; dx, dy = (d[4], d[5]) if len(d) > 4 else (16, -14)
        els.append(Ell(X(x) - 10, Y(y) - 10, 20, 20, None, color=color, fill={'red': 'pink', 'blue': 'sky', 'green': 'green'}.get(color, 'grey')))
        if label: els.append(T(0, label, x=round(X(x) + dx), y=round(Y(y) + dy), size=26, color=color))
    for x, y, text, color in notes:
        els.append(T(0, text, x=round(X(x)), y=round(Y(y)), size=26, color=color))
    return els

p = page('GATE CSE in 40 Days: Day 6', 0, kind='cover')
beat(p, '''नमस्ते दोस्तों! GATE CSE in 40 days के Day 6 में आपका स्वागत है। कल linear algebra complete हुआ, आज engineering maths का दूसरा topic: calculus. आज भी video Hinglish में है।''')
beat(p, '''Limits, continuity, derivatives, maxima minima, और integration. हर concept simple words में, और उसके बाद 2016 से 2026 तक के सारे 20 PYQs. चलिए शुरू करते हैं।''')

p = page('Why This Topic Matters', 0)
beat(p, '''Calculus क्यों important है? 2016 से 2026 तक के 17 GATE CS papers, और हर एक paper में calculus का कम से कम एक question आया है। 17 में से 17. Total 20 questions, 23 marks. ज़्यादातर one mark के, यानी आसान marks.''',
     Tab(180, 208, [520, 1030], 60, [
         ['What I checked', 'Result'],
         ['GATE CS papers', '2016 to 2026: 17 papers'],
         ['Questions on calculus', '20, in ALL 17 papers'],
         ['Total marks', '23   (17 one-mark + 3 two-mark)'],
         ['Split', 'Limits 5 · Continuity 4 · Derivatives & max-min 5 · Integrals 6']],
         color='blue', size=29, fills={(0, 0): 'sky', (0, 1): 'sky'}, colors={(2, 1): 'red'}))
beat(p, '''Plan: चार parts. Limits, continuity और differentiability, derivatives और maxima minima, और integration. हर part में पहले concept, फिर उसके PYQs. आखिर में one-page revision sheet.''',
     T(8, 'Plan:', size=34, font='bold', color='black'),
     T(9, '1 Limits → 5 PYQs      2 Continuity & differentiability → 4      3 Derivatives, max & min → 5', x=200, size=30, color='blue'),
     T(10, '4 Integration → 6      5 One-page revision sheet', x=200, size=30, color='blue'))
beat(p, '''हमेशा की तरह: question आते ही video pause कीजिए, खुद try कीजिए, फिर solution देखिए।''',
     T(12, 'Pause → try it yourself → then watch the solution', size=36, font='bold', color='green'),
     Stamp(1500, 120, 'DAY 6', rot=-6))
