# ===================================================================================== PART 5: GENERATING FUNCTIONS
chapter(5, 'Part five: generating functions. नाम डरावना है, लेकिन चार formulas से चारों PYQs solve हो जाते हैं।')

p = page('What Is a Generating Function?', 5)
beat(p, '''Sequence a 0, a 1, a 2, ऐसे. उसका generating function: a 0 plus a 1 x plus a 2 x square, ऐसे। x to the n बस एक label है, जो बताता है कि यह number position n पर है। x में कोई value नहीं डालते।''',
     T(0, 'Sequence  a₀, a₁, a₂, ...   ⟷   G(x) = a₀ + a₁x + a₂x² + a₃x³ + ...', size=34, font='bold', color='black'),
     T(1, 'xⁿ is just a LABEL for position n   (we never plug in a value)', size=32, color='blue'))
beat(p, '''Example: सारे 1, यानी 1 plus x plus x square, ऐसे। यह geometric series है, जिसका closed form 1 by 1 minus x है। Closed form मतलब पूरी sequence का छोटा formula.''',
     T(3, '1, 1, 1, ...   ⟷   1 + x + x² + ...  =  1 / (1 − x)', size=34, color='green'),
     T(4, 'closed form = a short formula for the whole sequence', size=32, color='blue'),
     Stamp(1500, 120, 'LABELS', rot=-6))

p = page('The 4 Series to Know', 5)
beat(p, '''बस चार series याद रखिए। 1 by 1 minus x: सारे 1. 1 by 1 minus a x: powers of a. x by 1 minus x का square: a n बराबर n. और 1 by 1 minus x to the k: a n बराबर n plus k minus 1 choose k minus 1. यह वही stars and bars है!''',
     Tab(180, 208, [520, 500, 520], 56, [['Closed form', 'Sequence', 'aₙ'],
         ['1 / (1 − x)', '1, 1, 1, 1, ...', '1'],
         ['1 / (1 − ax)', '1, a, a², a³, ...', 'aⁿ'],
         ['x / (1 − x)²', '0, 1, 2, 3, ...', 'n'],
         ['1 / (1 − x)ᵏ', 'k = 3:  1, 3, 6, 10, 15, ...', 'C(n + k − 1, k − 1)']],
         color='blue', size=30, fills={(0, c): 'sky' for c in range(3)}, colors={(4, 2): 'red'}))
beat(p, '''Tricks. Sequences जोड़ो, तो functions जोड़ो। x to the m से multiply करो, तो sequence m जगह right shift होती है। 1 plus x से multiply करो, तो हर term में उसका पिछला term जुड़ जाता है। और x की जगह x square, तो सिर्फ even positions बचती हैं।''',
     T(7, 'add sequences  →  add the functions', size=31, color='blue'),
     T(8, '× xᵐ  →  shift right by m:   [xⁿ] xᵐF(x) = [xⁿ⁻ᵐ] F(x)', size=31, color='blue'),
     T(9, '× (1 + x)  →  bₙ = aₙ + aₙ₋₁          x → x²  →  only the even positions', size=31, color='blue'))
beat(p, '''Options वाले questions में सबसे fast trick: हर option की पहली दो तीन coefficients निकालो, और sequence से मिलाओ। जो match न करे, बाहर।''',
     Box(180, L(11) - 46, 1540, 76, None, 'green', fill='green'),
     T(11, 'Fastest MCQ trick: expand each option to a₀, a₁, a₃ and compare.', x=210, size=33, font='bold', color='black'),
     Stamp(1500, 120, 'MEMORISE', rot=-6))

# ---------------------------------------------------------------- PYQ 24
p, n = qinline(24, 'GATE 2018, Q11 · 1 mark', 'CS-2018-Q11.png', '''GATE 2018. a n बराबर 2n plus 3. इसका generating function का closed form कौन सा है? Pause कीजिए।''', 5, maxh=280)
beat(p, '''a n को दो known series में तोड़ो: 2 into n, plus 3 into 1. n वाली series x by 1 minus x का square, और 1 वाली 1 by 1 minus x. तो 2x by 1 minus x का square, plus 3 by 1 minus x.''',
     T(n, 'aₙ = 2·n + 3·1   →   G(x) = 2x/(1 − x)² + 3/(1 − x)', size=34, color='blue'))
beat(p, '''Common denominator: 2x plus 3 into 1 minus x, यानी 3 minus x, over 1 minus x का square. Check: x बराबर zero पर 3, और a 0 भी 3. Answer D.''',
     T(n + 1, '= [2x + 3(1 − x)] / (1 − x)²  =  (3 − x)/(1 − x)²        check a₀ = 3  ✓', size=33, font='bold', color='green'),
     *Ans(n + 3, 'Answer (D):  (3 − x)/(1 − x)²'),
     Stamp(1500, 120, '1 MARK', rot=-6))

# ---------------------------------------------------------------- PYQ 25
p, n = qinline(25, 'GATE 2017 Set 2, Q57 · 2 marks', 'CS-2017-S2-Q57.png', '''GATE 2017 set 2, दो marks. Generating function 1 plus z, by 1 minus z का cube. a 3 minus a 0 कितना है? Pause कीजिए।''', 5, maxh=180)
beat(p, '''1 by 1 minus z का cube: k बराबर 3, coefficients n plus 2 choose 2: 1, 3, 6, 10. 1 plus z से multiply, तो हर term में पिछला जुड़ता है। a 0 बराबर 1. a 3 बराबर 10 plus 6, 16. Answer: 16 minus 1, 15.''',
     T(n, '1/(1 − z)³:   1, 3, 6, 10, ...   (C(n + 2, 2))', size=33, color='blue'),
     T(n + 1, '× (1 + z):   aₙ = cₙ + cₙ₋₁   →   a₀ = 1,   a₃ = 10 + 6 = 16', size=33, color='blue'),
     *Ans(n + 3, 'Answer: 16 − 1 = 15'),
     Stamp(1500, 120, '2 MARKS', rot=-6))

# ---------------------------------------------------------------- PYQ 26
p, n = qinline(26, 'GATE 2016 Set 1, Q36 · 2 marks', 'CS-2016-S1-Q36.png', '''GATE 2016 set 1, दो marks. x cube plus x to the 4 plus x to the 5, ऐसे, पूरे का cube. इसमें x to the 12 का coefficient? Pause कीजिए।''', 5, maxh=100)
beat(p, '''हर bracket से x cube बाहर निकालो: x to the 9, into 1 plus x plus x square, ऐसे, का cube, यानी x to the 9 by 1 minus x का cube. अब x to the 12 चाहिए, तो 1 by 1 minus x का cube में x cube का coefficient: 5 choose 2, यानी 10.''',
     T(n, '(x³ + x⁴ + ...)³ = x⁹ (1 + x + x² + ...)³ = x⁹ / (1 − x)³', size=34, color='blue'),
     T(n + 1, '[x¹²]  →  [x³] of 1/(1 − x)³  =  C(3 + 2, 2) = C(5, 2) = 10', size=34, font='bold', color='blue'))
beat(p, '''Stars and bars से भी check: तीन numbers, हर एक कम से कम 3, sum 12. हर एक को पहले 3 दो, बचे 3, तीन जगह बाँटो: 5 choose 2, 10. Answer 10.''',
     T(n + 2, 'check: three parts ≥ 3 summing to 12  →  share the extra 3 among 3:  C(5, 2) = 10', size=30, color='green'),
     *Ans(n + 4, 'Answer: 10'),
     Stamp(1500, 120, '2 MARKS', rot=-6))

# ---------------------------------------------------------------- PYQ 27
qpage(27, 'GATE 2022, Q36 · 2 marks', 'CS-2022-Q36.png', '''Last PYQ, GATE 2022, दो marks. a n बराबर n plus 1, जब n odd हो, और 1, otherwise. इसका closed form कौन सा है? Pause कीजिए।''', 5, maxh=760, x=180)
p = page('PYQ 27 · Solution', 5)
beat(p, '''Sequence लिखो: 1, 2, 1, 4, 1, 6. हर term में एक 1 है, plus odd positions पर extra n. Options सबमें 1 by 1 minus x है, तो बस odd part चाहिए: x plus 3 x cube plus 5 x to the 5, ऐसे।''',
     T(0, 'aₙ:   1, 2, 1, 4, 1, 6, ...   =   1   +   (n when n is odd)', size=33, color='blue'),
     T(1, 'every option has 1/(1 − x)   →   we only need   x + 3x³ + 5x⁵ + ...', size=32, color='blue'))
beat(p, '''Fast trick: options के first odd coefficients मिलाओ। x और x cube के coefficients 1 और 3 होने चाहिए। A: x into 1 plus x square, into 1 plus 2 x square: x plus 3 x cube. सही। B: 3x से शुरू, गलत। C: 2x, गलत। D: x plus 2 x cube, गलत। Answer A.''',
     T(3, 'need:  coefficient of x = 1,  of x³ = 3', size=32, font='bold', color='black'),
     T(4, '(A)  x(1 + x²)(1 + 2x² + ...) = x + 3x³ + ...   ✓', size=32, color='green'),
     T(5, '(B)  starts 3x   ✗       (C)  starts 2x   ✗       (D)  x + 2x³   ✗', size=32, color='red'),
     T(6, '(full form:  x + 3x³ + 5x⁵ + ... = x(1 + x²)/(1 − x²)²)', size=28, color='grey'),
     *Ans(8, 'Answer: (A)'),
     Stamp(1500, 120, 'TRICK', rot=-6))
