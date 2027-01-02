# ===================================================================================== PART 1: LIMITS
chapter(1, 'Part one: limits. पाँच PYQs, और तीन tricks जिनसे लगभग हर limit निकल जाती है।')

p = page('What Is a Limit?', 1)
beat(p, '''Limit का मतलब: x किसी value a के बहुत पास जाए, पर a के बराबर नहीं, तब f of x किस number के पास पहुँचता है। Left side से आओ, या right side से, दोनों तरफ से same number आना चाहिए।''',
     T(0, 'lim  f(x)  as  x → a :  the value f(x) gets close to when x gets close to a', size=32, font='bold', color='black'),
     T(1, 'left-hand limit (x → a⁻)  must equal  right-hand limit (x → a⁺)', size=31, color='blue'))
beat(p, '''पहला step हमेशा: x की जगह a सीधे रख दो। Number मिल गया, तो वही answer है। Problem तब है, जब zero by zero, या infinity by infinity आए। इसे indeterminate form कहते हैं: इसका मतलब answer अभी पता नहीं, zero नहीं।''',
     T(3, 'Step 1:  put x = a.   A normal number?  That is the answer.', size=32, color='green'),
     T(4, '0/0  or  ∞/∞  =  "indeterminate":  answer not known YET  (it is NOT 0)', size=32, color='red'))
beat(p, '''कुछ standard limits याद रखिए, x zero की तरफ जाए तो: sin x by x, बराबर 1. e to the x minus 1, by x, बराबर 1. और ln of 1 plus x, by x, बराबर 1. Small x पर sin x लगभग x है, और e to the x लगभग 1 plus x.''',
     Tab(180, L(6) - 36, [560, 560], 54, [['Standard limit (x → 0)', 'Value'],
         ['sin x / x', '1'], ['(eˣ − 1) / x', '1'], ['ln(1 + x) / x', '1']],
         color='blue', size=30, fills={(0, 0): 'sky', (0, 1): 'sky'}),
     T(12, 'small x:   sin x ≈ x,    eˣ ≈ 1 + x,    ln(1 + x) ≈ x', size=31, color='red'),
     Stamp(1500, 120, 'BASICS', rot=-6))

# ---------------------------------------------------------------- PYQ 1
p, n = qinline(1, 'GATE 2016 Set 1, Q13 · 1 mark', 'CS-2016-S1-Q13.png', '''पहला PYQ, GATE 2016 set 1. limit x tends to 4, sin of x minus 4, by x minus 4. Pause कीजिए।''', 1, maxh=180)
beat(p, '''x बराबर 4 रखो, तो zero by zero. अब t बराबर x minus 4 लो। x, 4 की तरफ, तो t, zero की तरफ। Limit बन जाती है sin t by t, जो standard limit है: 1.''',
     T(n, 'x = 4  gives  0/0.     Let t = x − 4:   x → 4  means  t → 0', size=33, color='blue'),
     T(n + 1, 'lim  sin t / t  (t → 0)  =  1', size=38, font='bold', color='green'),
     *Ans(n + 3, 'Answer: 1'),
     Stamp(1500, 120, 'NAT', rot=-6))

p = page('0/0: Three Tricks', 1)
beat(p, '''Zero by zero आए, तो ये तीन tricks. पहली: factor करके cancel. Zero by zero का मतलब है, ऊपर और नीचे दोनों में x minus a factor छिपा है। उसे निकालो, cancel करो, फिर x बराबर a रखो।''',
     T(0, 'Trick 1:  FACTOR and cancel', size=34, font='bold', color='black'),
     T(1, '0/0 at x = a   ⇒   (x − a) hides in the top AND the bottom', size=31, color='blue'),
     T(2, 'e.g.  (x² − 9)/(x − 3) = (x − 3)(x + 3)/(x − 3) = x + 3  →  6 at x = 3', size=31, color='blue'))
beat(p, '''दूसरी: square root हो, तो rationalise करो। Conjugate से ऊपर नीचे multiply करो, यानी root minus 4 हो तो root plus 4 से। a minus b, into a plus b, बराबर a square minus b square, तो root गायब।''',
     T(4, 'Trick 2:  RATIONALISE (square roots)', size=34, font='bold', color='black'),
     T(5, 'multiply top and bottom by the conjugate:   (√A − 4)(√A + 4) = A − 16', size=31, color='blue'))
beat(p, '''तीसरी: substitution और approximation. Complicated चीज़ को नए variable t से बदलो, और small t के लिए e to the t को 1 plus t लिखो। और जब ये न चलें, तो L'Hopital's rule, जो अगले PYQs के बाद आएगा।''',
     T(7, 'Trick 3:  SUBSTITUTE and approximate', size=34, font='bold', color='black'),
     T(8, 'e.g.  t = √x;    small t:  e^(2t) ≈ 1 + 2t', size=31, color='blue'),
     T(10, "Nothing works?  L'Hôpital's rule  (after the next PYQs)", size=32, color='red'),
     Stamp(1500, 120, 'TRICKS', rot=-6))

# ---------------------------------------------------------------- PYQ 2
p, n = qinline(2, 'GATE 2019, Q23 · 1 mark', 'CS-2019-Q23.png', '''GATE 2019. limit x tends to 3, x to the 4 minus 81, by 2 x square minus 5x minus 3. Pause कीजिए।''', 1, maxh=240)
beat(p, '''x बराबर 3: ऊपर 81 minus 81 zero, नीचे 18 minus 15 minus 3 zero. Zero by zero, तो factor करो। x to the 4 minus 81, बराबर x minus 3, into x plus 3, into x square plus 9. और नीचे, 2x plus 1, into x minus 3.''',
     T(n, 'x = 3:  81 − 81 = 0,   18 − 15 − 3 = 0   →  0/0:  factor', size=32, color='blue'),
     T(n + 1, 'x⁴ − 81 = (x − 3)(x + 3)(x² + 9)        2x² − 5x − 3 = (2x + 1)(x − 3)', size=31, color='blue'))
beat(p, '''x minus 3 cancel करो। बचा: x plus 3, into x square plus 9, by 2x plus 1. अब x बराबर 3: 6 into 18, by 7. यानी 108 by 7. Answer C.''',
     T(n + 3, 'cancel (x − 3):   (x + 3)(x² + 9)/(2x + 1)   at x = 3:   6·18/7 = 108/7', size=32, font='bold', color='green'),
     *Ans(n + 5, 'Answer (C): 108/7'),
     Stamp(1500, 120, '1 MARK', rot=-6))

# ---------------------------------------------------------------- PYQ 3
p, n = qinline(3, 'GATE 2021 Set 1, Q30 · 1 mark', 'CS-2021-S1-Q30.png', '''GATE 2021 set 1. limit x tends to minus 3, root of 2x plus 22, minus 4, by x plus 3. Pause कीजिए।''', 1, maxh=300)
beat(p, '''x बराबर minus 3: root of 16, यानी 4, minus 4, zero. नीचे भी zero. Square root है, तो rationalise: root plus 4 से ऊपर नीचे multiply करो। ऊपर बनता है 2x plus 22 minus 16, यानी 2x plus 6, यानी 2 into x plus 3.''',
     T(n, 'x = −3:  √16 − 4 = 0,  x + 3 = 0   →  0/0,  square root:  rationalise', size=32, color='blue'),
     T(n + 1, 'top × (√(2x+22) + 4):   (2x + 22) − 16 = 2(x + 3)', size=32, color='blue'))
beat(p, '''x plus 3 cancel. बचा 2 by root of 2x plus 22, plus 4. x बराबर minus 3 रखो: 2 by 4 plus 4, यानी 2 by 8, zero point two five.''',
     T(n + 3, 'cancel (x + 3):   2 / (√(2x + 22) + 4)   at x = −3:   2/8 = 0.25', size=33, font='bold', color='green'),
     *Ans(n + 5, 'Answer: 0.25'),
     Stamp(1500, 120, 'NAT', rot=-6))

# ---------------------------------------------------------------- PYQ 4
p, n = qinline(4, 'GATE 2022, Q34 · 1 mark', 'CS-2022-Q34.png', '''GATE 2022. limit x tends to zero plus, root x, by 1 minus e to the power 2 root x. Pause कीजिए।''', 1, maxh=250)
beat(p, '''Root x बार बार आ रहा है, तो t बराबर root x लो। x zero plus की तरफ, तो t भी zero plus. Limit बन जाती है: t by 1 minus e to the 2t.''',
     T(n, 'let t = √x:   x → 0⁺  ⇒  t → 0⁺', size=33, color='blue'),
     T(n + 1, 'limit  =  t / (1 − e^(2t))', size=33, color='blue'))
beat(p, '''Small t के लिए e to the 2t, लगभग 1 plus 2t. तो 1 minus e to the 2t, लगभग minus 2t. t by minus 2t, बराबर minus half. ध्यान रहे, minus sign मत छोड़िए: answer minus zero point five.''',
     T(n + 3, 'e^(2t) ≈ 1 + 2t   ⇒   1 − e^(2t) ≈ −2t   ⇒   t/(−2t) = −0.5', size=33, font='bold', color='green'),
     T(n + 4, 'careful: the bottom is NEGATIVE for t > 0, so the sign is minus', size=30, color='red'),
     *Ans(n + 6, 'Answer: −0.5'),
     Stamp(1500, 120, 'NAT', rot=-6))

p = page("L'Hôpital's Rule", 1)
beat(p, '''L'Hopital's rule: अगर limit zero by zero, या infinity by infinity हो, तो ऊपर वाले का derivative, और नीचे वाले का derivative, अलग अलग लो। फिर limit लो।''',
     Box(180, L(0) + 4, 1300, 90, None, 'red', fill='yellow'),
     T(1, '0/0 or ∞/∞:     lim f/g  =  lim f′/g′', x=220, size=40, font='bold', color='red'))
beat(p, '''दो गलतियाँ मत करना। पहली: यह quotient rule नहीं है, ऊपर और नीचे अलग अलग differentiate होते हैं। दूसरी: rule तभी लगाओ, जब सच में zero by zero हो। Derivative के बाद भी zero by zero आए, तो फिर से लगा सकते हो।''',
     T(4, 'NOT the quotient rule:  differentiate top and bottom SEPARATELY', size=32, color='blue'),
     T(5, 'use it ONLY for 0/0 or ∞/∞;   still 0/0?  apply it again', size=32, color='blue'))
beat(p, '''Example: sin x by x. zero by zero है। Derivative लो: cos x by 1. x बराबर zero पर, 1. वही standard limit.''',
     T(7, 'e.g.  sin x / x  (0/0)   →   cos x / 1   →   1  at x = 0', size=33, color='green'),
     Stamp(1500, 120, 'RULE', rot=-6))

# ---------------------------------------------------------------- PYQ 5
p, n = qinline(5, 'GATE 2017 Set 1, Q38 · 2 marks', 'CS-2017-S1-Q38.png', '''GATE 2017 set 1, दो marks. limit x tends to 1, x to the 7 minus 2x to the 5 plus 1, by x cube minus 3x square plus 2. Pause कीजिए।''', 1, maxh=360)
beat(p, '''x बराबर 1: ऊपर 1 minus 2 plus 1, zero. नीचे 1 minus 3 plus 2, zero. Zero by zero, तो L'Hopital. ऊपर का derivative: 7x to the 6 minus 10x to the 4. नीचे का: 3x square minus 6x.''',
     T(n, 'x = 1:   1 − 2 + 1 = 0,   1 − 3 + 2 = 0   →  0/0', size=32, color='blue'),
     T(n + 1, "L'Hôpital:   (7x⁶ − 10x⁴) / (3x² − 6x)", size=33, color='blue'))
beat(p, '''x बराबर 1 रखो: 7 minus 10, minus 3. नीचे 3 minus 6, minus 3. Minus 3 by minus 3, बराबर 1. Answer C.''',
     T(n + 3, 'at x = 1:   (7 − 10)/(3 − 6) = (−3)/(−3) = 1', size=35, font='bold', color='green'),
     *Ans(n + 5, 'Answer (C): 1'),
     Stamp(1500, 120, '2 MARKS', rot=-6))
