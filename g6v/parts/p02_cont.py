# ===================================================================================== PART 2: CONTINUITY & DIFFERENTIABILITY
chapter(2, 'Part two: continuity और differentiability. चार PYQs.')

p = page('Continuity', 2)
beat(p, '''Continuous का simple मतलब: graph बिना pen उठाए बन जाए। Point a पर continuity के लिए तीन चीज़ें बराबर होनी चाहिए: left-hand limit, right-hand limit, और f of a, यानी उस point की actual value.''',
     T(0, 'Continuous = draw the graph without lifting the pen', size=33, font='bold', color='black'),
     Box(180, L(1) + 4, 1100, 80, None, 'red', fill='yellow'),
     T(2, 'continuous at a:   LHL  =  RHL  =  f(a)', x=220, size=38, font='bold', color='red'))
beat(p, '''Discontinuity के तीन types दिखते हैं। Jump: left और right अलग values, जैसे यहाँ step. Hole: दोनों limits same, पर f of a अलग. और blow-up: function infinity की तरफ भाग जाए, जैसे 1 by x, zero के पास।''',
     *Plot(180, L(4), 420, 300, (-2, 2), (-1.5, 2.5), [(lambda x: 0.5, 'blue', (-2, 0)), (lambda x: 1.8, 'blue', (0, 2))], dots=[(0, 1.8, 'blue', None)]),
     T(10, 'Jump', x=330, size=32, font='bold', color='blue'),
     *Plot(680, L(4), 420, 300, (-2, 2), (-1.5, 2.5), [(lambda x: 0.4 * x + 1, 'green', (-2, 2))], dots=[(0, 2.1, 'red', None)]),
     Ell(890 - 11, L(4) + 300 - (1 + 1.5) / 4 * 300 - 11, 22, 22, None, color='green', fill=None),
     T(10, 'Hole', x=840, size=32, font='bold', color='green'),
     *Plot(1180, L(4), 420, 300, (-2, 2), (-3, 3), [(lambda x: 1 / x if abs(x) > 0.33 else None, 'red', (-2, 2))]),
     T(10, 'Blow-up', x=1310, size=32, font='bold', color='red'))
beat(p, '''अच्छी खबर: polynomials, e to the x, sin और cos हर जगह continuous हैं। लेकिन log of x, zero के पास minus infinity की तरफ जाता है, और log of 1 by x, plus infinity की तरफ।''',
     T(12, 'always continuous:  polynomials, eˣ, sin x, cos x', size=31, color='blue'),
     T(13, 'near x = 0⁺:   ln x → −∞,    ln(1/x) → +∞', size=31, color='red'),
     Stamp(1500, 120, 'CONTINUITY', rot=-6))

# ---------------------------------------------------------------- PYQ 6
qpage(6, 'GATE 2026 Set 1, Q32 · 1 mark', 'CS-2026-S1-Q32.png', '''GATE 2026 set 1. x बड़ा zero से, तो f of x बराबर c 1 e to the x, minus c 2 log of 1 by x. बाकी जगह f of x बराबर 3. f, x बराबर zero पर continuous है। c 1 plus c 2? Pause कीजिए।''', 2, maxh=440)
p = page('PYQ 6 · Solution', 2)
beat(p, '''Zero पर value 3 है, और left side से भी 3. Right side देखो: x zero plus की तरफ, e to the x, 1 की तरफ जाता है, लेकिन log of 1 by x, infinity की तरफ। अगर c 2 zero नहीं, तो right side की value infinite हो जाएगी, 3 कभी नहीं।''',
     T(0, 'f(0) = 3 and the left side is 3;   the right side must also reach 3', size=32, color='blue'),
     T(1, 'x → 0⁺:   eˣ → 1,   but  ln(1/x) → ∞   ⇒   need c₂ = 0', size=33, color='blue'))
beat(p, '''तो c 2 बराबर zero. अब right limit, c 1 into 1, बराबर c 1, और इसे 3 होना चाहिए। c 1 बराबर 3. c 1 plus c 2, बराबर 3.''',
     T(3, 'c₂ = 0,   then   c₁ · 1 = 3   ⇒   c₁ = 3', size=36, color='green'),
     T(4, 'c₁ + c₂ = 3 + 0 = 3', size=38, font='bold', color='green'),
     *Ans(6, 'Answer: 3'),
     Stamp(1500, 120, 'NAT', rot=-6))

# ---------------------------------------------------------------- PYQ 7
qpage(7, 'GATE 2026 Set 2, Q64 · 2 marks', 'CS-2026-S2-Q64.png', '''GATE 2026 set 2, दो marks. f of r बराबर 1, अगर decimal के बाद दूसरा digit 2, 3, 6 या 7 हो. वरना zero. Zero और 1 के बीच f कितने points पर discontinuous है? Pause कीजिए।''', 2, maxh=440)
p = page('PYQ 7 · Solution', 2)
beat(p, '''f सिर्फ दूसरे digit को देखता है। पहला digit कुछ भी हो, जैसे 0.3 वाली range में, दूसरा digit 0 से 9 तक बदलता है, और f की values ऐसी बनती हैं: 0, 0, 1, 1, 0, 0, 1, 1, 0, 0.''',
     Tab(180, 208, [300] + [110] * 10, 58, [['2nd digit d', '0', '1', '2', '3', '4', '5', '6', '7', '8', '9'],
         ['f', '0', '0', '1', '1', '0', '0', '1', '1', '0', '0']],
         color='blue', size=30, fills={(0, 0): 'sky', (1, 3): 'yellow', (1, 4): 'yellow', (1, 7): 'yellow', (1, 8): 'yellow'}))
beat(p, '''Function जहाँ value बदलती है, वहाँ jump है, यानी discontinuity. 1 से 2 पर, 3 से 4 पर, 5 से 6 पर, और 7 से 8 पर. हर पहले digit के लिए चार jumps. जैसे 0.32, 0.34, 0.36, 0.38.''',
     T(4, 'f changes value at d = 2, 4, 6, 8   →   4 jumps for every first digit', size=32, color='blue'),
     T(5, 'e.g. first digit 3:   0.32,  0.34,  0.36,  0.38', size=32, color='blue'))
beat(p, '''और 9 से अगले range के 0 पर, दोनों values zero, कोई jump नहीं। पहला digit 0 से 9, यानी 10 options. 10 into 4, चालीस points.''',
     T(7, 'd = 9 → next range d = 0:  0 → 0,  no jump', size=32, color='blue'),
     T(8, '10 first digits × 4 jumps = 40', size=38, font='bold', color='green'),
     *Ans(10, 'Answer: 40'),
     Stamp(1500, 120, '2 MARKS', rot=-6))

p = page('Differentiability', 2)
beat(p, '''Differentiable का मतलब: उस point पर एक साफ़ slope है, graph smooth है। Left side का slope, और right side का slope, बराबर होने चाहिए। Corner पर दोनों slopes अलग होते हैं।''',
     T(0, 'differentiable at a:   left slope  =  right slope   (smooth, no corner)', size=32, font='bold', color='black'),
     *Plot(1250, L(1), 440, 300, (-2, 2), (-0.5, 2.2), [(abs, 'red', (-2, 2))], dots=[(0, 0, 'red', 'corner', 18, 44)]),
     T(7, 'y = |x|', x=1420, size=30, font='bold', color='red'))
beat(p, '''Example: mod x. Zero पर continuous है, pen उठाना नहीं पड़ता। लेकिन left slope minus 1, right slope plus 1. तो differentiable नहीं। Rule: differentiable हो तो continuous ज़रूर है, लेकिन continuous हो तो differentiable ज़रूरी नहीं।''',
     T(2, '|x| at 0:  continuous,  but slopes −1 and +1   →   NOT differentiable', size=30, color='red'),
     T(3, 'differentiable ⇒ continuous', size=31, color='green'),
     T(4, 'continuous ⇏ differentiable', size=31, color='red'))
beat(p, '''Piecewise function के लिए, joining point पर दो checks: दोनों pieces मिलने चाहिए, यानी continuity, और दोनों pieces के slopes बराबर होने चाहिए। और max of दो functions में, जहाँ दोनों cross करें और slopes अलग हों, वहाँ corner बनता है।''',
     T(9, 'piecewise at the joint:   1) pieces MEET    2) SLOPES match', size=32, font='bold', color='black'),
     T(10, 'max{f, g}:  a corner where f and g cross with different slopes', size=31, color='blue'),
     Stamp(900, 120, 'SMOOTH?', rot=-6))

# ---------------------------------------------------------------- PYQ 8
p, n = qinline(8, 'GATE 2025 Set 1, Q31 · 1 mark', 'CS-2025-S1-Q31c.png', '''GATE 2025 set 1. x छोटा 1 से, तो f बराबर a x plus b. x 1 या ज़्यादा, तो x cube plus x square plus 1. f हर जगह differentiable है। b की value? Pause कीजिए।''', 2, maxh=300)
beat(p, '''Joining point x बराबर 1. पहला check, meet: left piece, a plus b. Right piece, 1 plus 1 plus 1, तीन. तो a plus b बराबर 3.''',
     T(n, '1) meet at x = 1:   a·1 + b = 1 + 1 + 1   ⇒   a + b = 3', size=33, color='blue'))
beat(p, '''दूसरा check, slopes: left piece का slope a. Right piece का derivative, 3x square plus 2x, x बराबर 1 पर पाँच. तो a बराबर 5, और b बराबर 3 minus 5, minus 2.''',
     T(n + 1, '2) slopes:   left = a,   right = 3x² + 2x = 5 at x = 1   ⇒   a = 5', size=33, color='blue'),
     T(n + 2, 'b = 3 − 5 = −2', size=38, font='bold', color='green'),
     *Ans(n + 4, 'Answer: −2'),
     Stamp(1500, 120, 'NAT', rot=-6))

# ---------------------------------------------------------------- PYQ 9
p, n = qinline(9, 'GATE 2024 Set 1, Q11 · 1 mark', 'CS-2024-S1-Q11c.png', '''GATE 2024 set 1. f of x बराबर max of x और x cube. किन points पर f differentiable नहीं है? Pause कीजिए।''', 2, maxh=200)
beat(p, '''पहले देखो x और x cube कहाँ cross करते हैं: x cube बराबर x, यानी x बराबर minus 1, zero, और 1. इन points के बीच कभी x बड़ा है, कभी x cube. Graph में मोटी line, max वाला हिस्सा है।''',
     T(n, 'x³ = x   ⇒   x = −1, 0, 1   (the two graphs cross)', size=32, color='blue'),
     *Plot(1060, L(n) + 20, 620, 400, (-1.6, 1.6), (-1.6, 2.0),
           [(lambda x: x, 'grey', (-1.6, 1.6)), (lambda x: x ** 3, 'grey', (-1.25, 1.25)),
            (lambda x: max(x, x ** 3), 'red', (-1.6, 1.25))],
           dots=[(-1, -1, 'blue', '−1'), (0, 0, 'blue', '0'), (1, 1, 'blue', '1')]))
beat(p, '''हर crossing पर slopes compare करो। x का slope हमेशा 1. x cube का slope 3x square: minus 1 और 1 पर 3, और zero पर zero. तीनों जगह slopes अलग, तो तीनों जगह corner. Answer D: minus 1, zero, 1.''',
     T(n + 2, 'slope of x = 1;   slope of x³ = 3x²', size=31, color='blue'),
     T(n + 3, 'at ±1:  1 vs 3;    at 0:  1 vs 0', size=31, color='blue'),
     T(n + 4, '→ a corner at all three', size=31, font='bold', color='green'),
     *Ans(n + 6, 'Answer (D): {−1, 0, 1}'),
     Stamp(1500, 120, '1 MARK', rot=-6))
