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

def gdraw(pos, edges, color='blue', r=24, size=24, fills=None, ecolors=None, width=3, labels=True):
    '''graph drawing: pos = {name: (x, y)}, edges = [(a, b), ...]; lines stop at the circles'''
    out = []
    for i, (a, b) in enumerate(edges):
        (x1, y1), (x2, y2) = pos[a], pos[b]; d = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / d, (y2 - y1) / d
        out.append(Ln([(x1 + ux * r, y1 + uy * r), (x2 - ux * r, y2 - uy * r)], (ecolors or {}).get((a, b), color), width))
    out += [Node(p_, nm if labels else '', color, r=r, size=size, fill=(fills or {}).get(nm)) for nm, p_ in pos.items()]
    return out

p = page('GATE CSE in 40 Days: Day 4', 0, kind='cover')
beat(p, '''नमस्ते दोस्तों! GATE CSE in 40 days के Day 4 में आपका स्वागत है। आज का topic है graph theory, और इसके साथ discrete maths पूरा हो जाएगा। आज भी video Hinglish में है।''')
beat(p, '''हर concept simple words में, diagrams के साथ, और हर topic के बाद उसके सारे GATE PYQs. 2016 से 2026 तक के पूरे 24 questions. चलिए शुरू करते हैं।''')

p = page('Why This Topic Matters', 0)
beat(p, '''Numbers देखिए। 2016 से 2026 तक के 17 GATE CS papers में, graph theory से 24 questions आए, 17 में से 13 papers में, total 39 marks. और ज़्यादातर questions concepts से solve होते हैं, बड़ी calculation नहीं।''',
     Tab(180, 208, [520, 1030], 60, [
         ['What I checked', 'Result'],
         ['GATE CS papers', '2016 to 2026: 17 papers'],
         ['Questions on graph theory', '24, in 13 of the 17 papers'],
         ['Total marks', '39   (9 one-mark + 15 two-mark)'],
         ['Split', 'Basics 5 · Trees 4 · Colouring 7 · Planar & covers 4 · Matrix 4']],
         color='blue', size=29, fills={(0, 0): 'sky', (0, 1): 'sky'}, colors={(3, 1): 'red'}))
beat(p, '''Plan: पाँच parts. Basics और degrees, trees, colouring, planar graphs और covers, और adjacency matrix. हर part में पहले concept, फिर उसी के PYQs. आखिर में revision sheet.''',
     T(8, 'Plan:', size=34, font='bold', color='black'),
     T(9, '1 Basics & degrees → 5 PYQs      2 Trees → 4      3 Colouring → 7', x=200, size=31, color='blue'),
     T(10, '4 Planar, Hamiltonian & covers → 4      5 Adjacency matrix → 4      6 Revision', x=200, size=31, color='blue'))
beat(p, '''Question आते ही video pause कीजिए, और पहले खुद try कीजिए। फिर solution देखिए।''',
     T(12, 'Pause → try it yourself → then watch the solution', size=36, font='bold', color='green'),
     Stamp(1500, 120, 'DAY 4', rot=-6))
