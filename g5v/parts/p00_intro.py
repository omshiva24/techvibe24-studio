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

p = page('GATE CSE in 40 Days: Day 5', 0, kind='cover')
beat(p, '''नमस्ते दोस्तों! GATE CSE in 40 days के Day 5 में आपका स्वागत है, और आप सबको Happy New Year! आज से engineering maths शुरू, और पहला topic है linear algebra. आज भी video Hinglish में है।''')
beat(p, '''हर concept simple words में, और हर topic के बाद उसके सारे GATE PYQs. 2016 से 2026 तक के पूरे 33 questions. चलिए शुरू करते हैं।''')

p = page('Why This Topic Matters', 0)
beat(p, '''यह topic इतना important क्यों है? 2016 से 2026 तक के 17 GATE CS papers में से, हर एक paper में linear algebra आया है। 17 में से 17. Total 33 questions, 48 marks. और ज़्यादातर questions बस कुछ rules से solve हो जाते हैं।''',
     Tab(180, 208, [520, 1030], 60, [
         ['What I checked', 'Result'],
         ['GATE CS papers', '2016 to 2026: 17 papers'],
         ['Questions on linear algebra', '33, in ALL 17 papers'],
         ['Total marks', '48   (18 one-mark + 15 two-mark)'],
         ['Split', 'Determinants 7 · Rank & equations 11 · Eigenvalues 13 · LU 2']],
         color='blue', size=29, fills={(0, 0): 'sky', (0, 1): 'sky'}, colors={(2, 1): 'red'}))
beat(p, '''Plan: चार parts. Matrices और determinants, rank और linear equations, eigenvalues और eigenvectors, और LU decomposition. हर part में पहले concept, फिर उसी के PYQs. आखिर में revision sheet.''',
     T(8, 'Plan:', size=34, font='bold', color='black'),
     T(9, '1 Determinants → 7 PYQs      2 Rank & equations → 11      3 Eigenvalues → 13', x=200, size=31, color='blue'),
     T(10, '4 LU decomposition → 2      5 One-page revision sheet', x=200, size=31, color='blue'))
beat(p, '''Question आते ही video pause कीजिए, और पहले खुद try कीजिए। फिर solution देखिए।''',
     T(12, 'Pause → try it yourself → then watch the solution', size=36, font='bold', color='green'),
     Stamp(1500, 120, 'DAY 5', rot=-6))
