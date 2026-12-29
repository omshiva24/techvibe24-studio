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

p = page('GATE CSE in 40 Days: Day 3', 0, kind='cover')
beat(p, '''नमस्ते दोस्तों! GATE CSE in 40 days के Day 3 में आपका स्वागत है। आज का topic है groups और combinatorics, यानी counting, recurrences और generating functions. आज भी video Hinglish में है।''')
beat(p, '''Discrete maths में marks के हिसाब से यह सबसे बड़ा day है। हर concept simple words में, और हर topic के बाद उसके सारे GATE PYQs. 2016 से 2026 तक के पूरे 27 questions. चलिए शुरू करते हैं।''')

p = page('Why This Topic Matters', 0)
beat(p, '''पहले numbers देखिए। 2016 से 2026 तक के 17 GATE CS papers में, आज के topics से 27 questions आए, 17 में से 15 papers में, total 42 marks. Discrete maths में इससे ज़्यादा marks किसी और part से नहीं आए।''',
     Tab(180, 208, [520, 1030], 60, [
         ['What I checked', 'Result'],
         ['GATE CS papers', '2016 to 2026: 17 papers'],
         ["Questions on today's topics", '27, in 15 of the 17 papers'],
         ['Total marks', '42   (12 one-mark + 15 two-mark)'],
         ['Split', 'Groups 8 · Powers mod n 2 · Counting 7 · Recurrences 6 · Gen. functions 4']],
         color='blue', size=29, fills={(0, 0): 'sky', (0, 1): 'sky'}, colors={(3, 1): 'red'}))
beat(p, '''Plan: पाँच parts. Groups, फिर powers mod n, फिर counting, recurrences, और generating functions. हर part में पहले concept, फिर उसी के PYQs. आखिर में एक page की revision sheet.''',
     T(8, 'Plan:', size=34, font='bold', color='black'),
     T(9, '1 Groups → 8 PYQs      2 Powers mod n → 2      3 Counting → 7', x=200, size=31, color='blue'),
     T(10, '4 Recurrences → 6      5 Generating functions → 4      6 Revision sheet', x=200, size=31, color='blue'))
beat(p, '''Question आते ही video pause कीजिए, और पहले खुद try कीजिए। फिर solution देखिए।''',
     T(12, 'Pause → try it yourself → then watch the solution', size=36, font='bold', color='green'),
     Stamp(1500, 120, 'DAY 3', rot=-6))
