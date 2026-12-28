# ===================================================================================== HELPERS + INTRO
def qpage(num, tag, src, say, ch, maxh=680):
    '''question shown alone on its own page (tall question images); the solution goes on the next page'''
    p = page(f'PYQ {num} · {tag}', ch, pyq=tag)
    img, n = QImg(src, maxh=maxh)
    beat(p, say, img, T(14, 'Pause the video and try it first!', x=1300, size=30, font='bold', color='red'))
    return p

def hasse(pos, edges, color='blue', r=26, size=26, fills=None):
    '''Hasse diagram: pos = {name: (x, y)}, edges = [(lower, upper), ...]; lines stop at the circles'''
    out = []
    for a, b in edges:
        (x1, y1), (x2, y2) = pos[a], pos[b]; d = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / d, (y2 - y1) / d
        out.append(Ln([(x1 + ux * r, y1 + uy * r), (x2 - ux * r, y2 - uy * r)], color, 3))
    out += [Node(p_, nm, color, r=r, size=size, fill=(fills or {}).get(nm)) for nm, p_ in pos.items()]
    return out

p = page('GATE CSE in 40 Days: Day 2', 0, kind='cover')
beat(p, '''नमस्ते दोस्तों! GATE CSE in 40 days के Day 2 में आपका स्वागत है। आज का topic है sets, relations, functions, partial orders और lattices. और इस बार video Hinglish में है, ताकि हर concept और आसानी से समझ आए।''')
beat(p, '''पहले हर concept simple words में समझेंगे, और हर topic के तुरंत बाद उसी के GATE PYQs solve करेंगे। 2016 से 2026 तक के सारे 16 questions. चलिए, शुरू करते हैं।''')

p = page('Why This Topic Matters', 0)
beat(p, '''पहले देखते हैं यह topic कितना important है। 2016 से 2026 तक के 17 GATE CS papers में, इस topic से 16 questions आए, 17 में से 14 papers में, total 23 marks. मतलब आपके exam में भी एक या दो questions पक्के हैं।''',
     Tab(180, 208, [520, 1030], 60, [
         ['What I checked', 'Result'],
         ['GATE CS papers', '2016 to 2026: 17 papers'],
         ["Questions on today's topic", '16, in 14 of the 17 papers'],
         ['Total marks', '23   (9 one-mark + 7 two-mark)'],
         ['Split', 'Sets 3 · Relations 5 · Functions 5 · Posets & lattices 3']],
         color='blue', size=30, fills={(0, 0): 'sky', (0, 1): 'sky'}, colors={(2, 1): 'red'}))
beat(p, '''आज का plan simple है। चार topics: sets, relations, functions, और partial orders के साथ lattices. हर topic में पहले concept, फिर उसी के PYQs. और आखिर में एक page की revision sheet.''',
     T(8, 'Plan:', size=34, font='bold', color='black'),
     T(9, '1 Sets → 3 PYQs      2 Relations → 5 PYQs      3 Functions → 5 PYQs', x=200, size=31, color='blue'),
     T(10, '4 Partial orders & lattices → 3 PYQs      5 One-page revision sheet', x=200, size=31, color='blue'))
beat(p, '''हर question बिल्कुल वैसा ही दिखेगा जैसा official paper में आया था। Question आते ही video pause कीजिए, और पहले खुद try कीजिए। फिर solution देखिए। ऐसे ही concept पक्का होता है।''',
     T(12, 'Pause → try it yourself → then watch the solution', size=36, font='bold', color='green'),
     Stamp(1500, 120, 'DAY 2', rot=-6))
