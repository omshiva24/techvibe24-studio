# ===================================================================================== PART 1: PROBABILITY BASICS & COUNTING
chapter(1, 'Part one: probability के basics और counting. आठ PYQs.')

p = page('What is Probability?', 1)
beat(p, '''Probability का मतलब: कोई event होने का chance. जब सारे outcomes equally likely हों, तो probability बराबर favourable outcomes divided by total outcomes. जैसे एक dice फेंका: total 6 outcomes. Even number आने के favourable outcomes तीन: 2, 4, 6. तो probability 3 by 6, यानी half.''',
     T(0, 'P(E) = favourable outcomes / total outcomes      (all outcomes equally likely)', size=33, font='bold', color='black'),
     T(1, 'one die:  total = {1, 2, 3, 4, 5, 6}  →  P(even) = 3/6 = 1/2', size=31, color='blue'))
beat(p, '''सारे possible outcomes की list को sample space कहते हैं। दो coins के लिए: HH, HT, TH, TT, चार outcomes. Probability हमेशा zero और 1 के बीच होती है। Zero मतलब कभी नहीं, 1 मतलब पक्का।''',
     T(3, 'sample space = list of ALL outcomes;   two coins:  HH, HT, TH, TT', size=31, color='blue'),
     T(4, '0 ≤ P(E) ≤ 1:     0 = impossible,   1 = certain', size=31, color='blue'))
beat(p, '''सबसे काम का rule: complement. Event नहीं होने की probability बराबर 1 minus event होने की probability. "At least one" वाले questions में सीधा गिनने से आसान है: 1 minus "एक भी नहीं".''',
     T(6, 'complement:   P(not A) = P(Aᶜ) = 1 − P(A)', size=34, font='bold', color='red'),
     T(7, 'trick:  P(at least one) = 1 − P(none)', size=31, color='blue'),
     Stamp(1500, 120, 'BASICS', rot=-6))

p = page('Union, Intersection & Independence', 1)
beat(p, '''अब दो events, A और B. A union B मतलब A या B, कम से कम एक. A intersection B मतलब दोनों एक साथ. Addition rule: P of A union B बराबर P of A plus P of B minus P of A intersection B. Minus इसलिए, क्योंकि बीच वाला हिस्सा दो बार गिना गया।''',
     Ell(1300, 250, 300, 230, None, 'blue'), Ell(1470, 250, 300, 230, None, 'red'),
     T(0, 'A', x=1350, y=L(2), size=40, font='bold', color='blue'), T(0, 'B', x=1700, y=L(2), size=40, font='bold', color='red'),
     T(0, 'A ∩ B', x=1488, y=L(2) + 8, size=28, color='black'),
     T(0, 'A ∪ B = A or B (at least one);   A ∩ B = both', size=31, color='blue'),
     T(1, 'P(A ∪ B) = P(A) + P(B) − P(A ∩ B)', size=34, font='bold', color='black'),
     T(2, '(the middle part was counted twice)', size=28, color='grey'))
beat(p, '''दो words जिन्हें लोग mix कर देते हैं। Mutually exclusive: दोनों एक साथ हो ही नहीं सकते, P of A intersection B zero. Independent: एक के होने से दूसरे का chance नहीं बदलता, और तब P of A intersection B बराबर P of A into P of B.''',
     T(4, 'mutually exclusive:   P(A ∩ B) = 0   (cannot happen together)', size=31, color='blue'),
     T(5, '[h:independent:]   P(A ∩ B) = P(A) · P(B)   (one does not change the other)', size=31, color='red'),
     T(6, 'these are DIFFERENT:  exclusive events (with P > 0) are never independent', size=29, color='grey'))
beat(p, '''दो और pieces. सिर्फ A, B नहीं: P of A minus P of A intersection B. और न A, न B: 1 minus P of A union B.''',
     T(8, 'only A (not B):   P(A ∩ Bᶜ) = P(A) − P(A ∩ B)', size=31, color='blue'),
     T(9, 'neither:   P(Aᶜ ∩ Bᶜ) = 1 − P(A ∪ B)', size=31, color='blue'),
     Stamp(1500, 120, 'VENN', rot=-6))

# ---------------------------------------------------------------- PYQ 1
qpage(1, 'GATE 2024 Set 1, Q27 · 1 mark', 'CS-2024-S1-Q27c.png', '''पहला PYQ, GATE 2024 set 1, MSQ. P of A zero point three, P of B zero point five, और P of A intersection B zero point one. कौन से statements सही हैं? Pause कीजिए।''', 1, maxh=640)
p = page('PYQ 1 · Solution', 1)
beat(p, '''Option A: independent के लिए P of A into P of B चाहिए: zero point three into zero point five, zero point one five. लेकिन intersection zero point one है। बराबर नहीं, तो independent नहीं। A गलत।''',
     T(0, '(A)  P(A)·P(B) = 0.3 × 0.5 = 0.15 ≠ 0.1   →  not independent   ✗', size=32, color='red'))
beat(p, '''Option B: union बराबर zero point three plus zero point five minus zero point one, यानी zero point seven. सही। Option C: सिर्फ A, zero point three minus zero point one, zero point two. सही।''',
     T(2, '(B)  P(A ∪ B) = 0.3 + 0.5 − 0.1 = 0.7   ✓', size=32, color='green'),
     T(3, '(C)  P(A ∩ Bᶜ) = P(A) − P(A ∩ B) = 0.3 − 0.1 = 0.2   ✓', size=32, color='green'))
beat(p, '''Option D: न A न B, 1 minus union, 1 minus zero point seven, zero point three. Option में zero point four लिखा है, गलत। Answer: B और C.''',
     T(5, '(D)  P(Aᶜ ∩ Bᶜ) = 1 − P(A ∪ B) = 1 − 0.7 = 0.3,  not 0.4   ✗', size=32, color='red'),
     *Ans(7, 'Answer: (B), (C)'),
     Stamp(1500, 120, 'MSQ', rot=-6))

# ---------------------------------------------------------------- PYQ 2
qpage(2, 'GATE 2023, Q53 · 2 marks', 'CS-2023-Q53.png', '''GATE 2023, दो marks, MSQ. दो fair coins. A: दोनों heads. B: पहला head. C: दूसरा head. कौन से statements सही हैं? Pause कीजिए।''', 1, maxh=700)
p = page('PYQ 2 · Solution', 1)
beat(p, '''Golden rule: पहले sample space. HH, HT, TH, TT, चार outcomes. A सिर्फ HH, तो one fourth. B में HH और HT, half. C में HH और TH, half.''',
     T(0, 'sample space:  HH, HT, TH, TT   (4 equally likely)', size=32, color='black'),
     T(1, 'A = {HH} → 1/4        B = {HH, HT} → 1/2        C = {HH, TH} → 1/2', size=32, color='blue'))
beat(p, '''A intersection B: दोनों heads और पहला head, यानी HH, one fourth. लेकिन P of A into P of B, one eighth. बराबर नहीं, तो A और B independent नहीं। यही बात A और C के साथ।''',
     T(3, 'A ∩ B = {HH} = 1/4,   but  P(A)·P(B) = 1/4 × 1/2 = 1/8   →  not independent   ✗ (A)', size=30, color='red'),
     T(4, 'same for A and C   ✗ (B)', size=30, color='red'))
beat(p, '''B intersection C भी HH, one fourth, और P of B into P of C भी half into half, one fourth. बराबर! B और C independent. Option D: P of B given C. Given का detail part two में, लेकिन idea simple है: independent हो, तो C पता चलने से B का chance नहीं बदलता, half ही रहता है। Answer: C और D.''',
     T(6, 'B ∩ C = {HH} = 1/4 = 1/2 × 1/2   →  independent   ✓ (C)', size=30, color='green'),
     T(7, 'P(B | C) = P(B ∩ C) / P(C) = (1/4)/(1/2) = 1/2 = P(B)   ✓ (D)', size=30, color='green'),
     *Ans(9, 'Answer: (C), (D)'),
     Stamp(1500, 120, '2 MARKS', rot=-6))

# ---------------------------------------------------------------- PYQ 3
qpage(3, 'GATE 2024 Set 1, Q14 · 1 mark', 'CS-2024-S1-Q14c.png', '''GATE 2024 set 1. 1 से n तक की एक random permutation. X: 1, 2 से पहले आता है। Y: 3, 4 से पहले आता है। कौन सा statement सही है? Pause कीजिए।''', 1, maxh=640)
p = page('PYQ 3 · Solution', 1)
beat(p, '''Symmetry: हर permutation में या तो 1 पहले है या 2, और दोनों बराबर possible हैं। तो P of X half. इसी तरह P of Y half.''',
     T(0, '1 before 2  or  2 before 1:  equally likely   →   P(X) = 1/2,   P(Y) = 1/2', size=31, color='blue'))
beat(p, '''दोनों एक साथ? सिर्फ 1, 2, 3, 4 का आपस का order देखो: 4 factorial, 24 orders, सब equally likely. इनमें से आधे में 1 पहले, और उनमें से आधे में 3 पहले। तो 24 का one fourth, 6 orders. Probability one fourth, जो P of X into P of Y के बराबर है। Independent!''',
     T(2, 'order of 1, 2, 3, 4 only:  4! = 24 orders;   1 before 2 AND 3 before 4:  24/4 = 6', size=31, color='blue'),
     T(3, 'P(X ∩ Y) = 6/24 = 1/4 = P(X) · P(Y)   →   independent', size=32, font='bold', color='green'))
beat(p, '''बाकी options: दोनों साथ हो सकते हैं, तो mutually exclusive नहीं। दोनों न हों, यह भी one fourth chance से होता है, तो "either must occur" गलत। और दोनों बराबर likely हैं। Answer B.''',
     T(5, '(A) ✗ both can happen     (C) ✗ neither happens with P = 1/4     (D) ✗ equally likely', size=30, color='red'),
     *Ans(7, 'Answer (B): X and Y are independent'),
     Stamp(1500, 120, 'SYMMETRY', rot=-6))

p = page('Counting the Outcomes', 1)
beat(p, '''Probability के ज़्यादातर questions असल में counting के questions हैं। Multiplication rule: पहला काम m तरीकों से, दूसरा n तरीकों से, तो दोनों m into n तरीकों से। k dice फेंके, तो 6 to the k outcomes. n bits, तो 2 to the n.''',
     T(0, 'multiplication rule:  m ways, then n ways  →  m × n ways', size=33, font='bold', color='black'),
     T(1, 'k dice → 6ᵏ outcomes;     n bits → 2ⁿ;     13 choices twice → 13 × 13', size=31, color='blue'))
beat(p, '''n अलग चीज़ों को line में लगाने के तरीके: n factorial. और independent repeats: हर बार success का chance p है, तो k बार लगातार success का chance p to the k.''',
     T(3, 'n different things in a row:  n!  ways        (6 dice all different: 6! = 720)', size=31, color='blue'),
     T(4, 'independent repeats:   P(all k succeed) = pᵏ', size=31, color='blue'))
beat(p, '''और हमेशा याद रखो: दो independent events दोनों हों, तो multiply. एक या दूसरा हो, और दोनों एक साथ न हो सकें, तो add.''',
     T(6, 'AND (independent) → multiply          OR (cannot happen together) → add', size=33, font='bold', color='red'),
     Stamp(1500, 120, 'COUNT!', rot=-6))

# ---------------------------------------------------------------- PYQ 4
qpage(4, 'GATE 2024 Set 2, Q18 · 1 mark', 'CS-2024-S2-Q18c.png', '''GATE 2024 set 2. छह unbiased dice एक साथ फेंके। सारे numbers अलग आएँ, यानी 1 से 6 सब, इसकी probability क्या है? Pause कीजिए।''', 1, maxh=640)
p = page('PYQ 4 · Solution', 1)
beat(p, '''Total outcomes: हर dice के 6, तो 6 to the 6, यानी 46656.''',
     T(0, 'total:  6⁶ = 46656', size=34, color='blue'))
beat(p, '''Favourable: छह dice पर 1 से 6 तक के numbers, हर एक एक बार। यह बस 6 numbers को 6 dice पर arrange करना है: 6 factorial, 720.''',
     T(2, 'favourable:  1 to 6 each once  =  arrange 6 numbers on 6 dice  =  6! = 720', size=32, color='blue'))
beat(p, '''Probability 720 by 46656. ऊपर नीचे 144 से divide करो: 5 by 324. Answer B.''',
     T(4, 'P = 720 / 46656 = 5/324     (divide both by 144)', size=34, font='bold', color='black'),
     *Ans(6, 'Answer (B): 5/324'),
     Stamp(1500, 120, '1 MARK', rot=-6))

# ---------------------------------------------------------------- PYQ 5
p, n = qinline(5, 'GATE 2025 Set 1, Q56 · 2 marks', 'CS-2025-S1-Q56.png', '''GATE 2025 set 1, दो marks. 5 bit का message noisy channel से भेजा। हर bit के flip होने का chance zero point zero one, independently. Message बिना error के पहुँचे, इसकी probability? Pause कीजिए।''')
beat(p, '''Error free मतलब एक भी bit flip नहीं हुई। एक bit सही पहुँचे: 1 minus zero point zero one, zero point nine nine. पाँचों independent, तो multiply: zero point nine nine to the power 5.''',
     T(n, 'error-free = no bit flips;   one bit correct:  1 − 0.01 = 0.99', size=32, color='blue'),
     T(n + 1, 'all 5 correct (independent):  0.99⁵', size=32, color='blue'))
beat(p, '''Calculate: zero point nine nine square, zero point nine eight zero one. Cube, zero point nine seven zero three. Fourth power, zero point nine six zero six. Fifth, zero point nine five zero nine nine. Three decimal places तक: zero point nine five one.''',
     T(n + 3, '0.99² = 0.9801 → 0.99³ = 0.9703 → 0.99⁴ = 0.9606 → 0.99⁵ = 0.95099', size=31, color='blue'),
     *Ans(n + 5, 'Answer: 0.951'),
     Stamp(1500, 120, 'NAT', rot=-6))

# ---------------------------------------------------------------- PYQ 6
p, n = qinline(6, 'GATE 2019, Q32 · 1 mark', 'CS-2019-Q32.png', '''GATE 2019. 1 से 13 में से दो numbers independently चुने। दोनों के 4 bit binary में most significant bit same हो, इसकी probability? Pause कीजिए।''')
beat(p, '''4 bits में MSB 1 होता है जब number 8 या ज़्यादा हो। 8 से 13: छह numbers. MSB zero: 1 से 7, सात numbers.''',
     T(n, 'MSB = 1:  8 to 13  (1000 … 1101)  →  6 numbers', size=32, color='blue'),
     T(n + 1, 'MSB = 0:  1 to 7  (0001 … 0111)  →  7 numbers', size=32, color='blue'))
beat(p, '''Same MSB: या दोनों zero, या दोनों 1. दोनों choices independent हैं, तो 7 by 13 का square plus 6 by 13 का square. 49 plus 36, 85, by 169. यानी zero point five zero three.''',
     T(n + 3, 'P = (7/13)² + (6/13)² = (49 + 36)/169 = 85/169 = 0.50296…', size=32, font='bold', color='black'),
     *Ans(n + 5, 'Answer: 0.503'),
     Stamp(1500, 120, 'NAT', rot=-6))

# ---------------------------------------------------------------- PYQ 7
p, n = qinline(7, 'GATE 2020, Q55 · 2 marks', 'CS-2020-Q55.png', '''GATE 2020, दो marks. a एक non-zero vector है, zeros और ones का. x को random चुना। Sum of a i into x i odd हो, इसकी probability? Pause कीजिए।''')
beat(p, '''a non-zero है, तो कोई एक position j है जहाँ a j बराबर 1. Sum बराबर x j, plus बाकी terms. बाकी terms कुछ भी हों, x j zero या 1 होकर sum को even या odd बना देता है, दोनों half chance से।''',
     T(n, 'a ≠ 0  →  some position j has aⱼ = 1:    sum = xⱼ + (all the other terms)', size=31, color='blue'),
     T(n + 1, 'whatever the others give, xⱼ = 0 or 1 (each 1/2) decides even or odd', size=31, color='blue'))
beat(p, '''छोटा check: n बराबर 3, a बराबर 1 1 0. आठ x vectors में से odd sum वाले: जहाँ x1 plus x2 odd, यानी चार. चार by आठ, half. Answer zero point five.''',
     T(n + 3, 'check:  a = (1, 1, 0):   odd when x₁ + x₂ is odd  →  4 of the 8 vectors', size=31, color='grey'),
     *Ans(n + 5, 'Answer: 0.5'),
     Stamp(1500, 120, 'PARITY', rot=-6))

# ---------------------------------------------------------------- PYQ 8
qpage(8, 'GATE 2025 Set 2, Q64 · 2 marks', 'CS-2025-S2-Q64.png', '''GATE 2025 set 2, दो marks. Quadratic x minus alpha into x minus beta को square invariant कहते हैं अगर वह x minus alpha square into x minus beta square के बराबर हो। ऐसे सारे polynomials में से एक random चुना। उसके roots equal हों, इसकी probability? Pause कीजिए।''', 1, maxh=420)
p = page('PYQ 8 · Solution', 1)
beat(p, '''दोनों polynomials बराबर, मतलब roots का set same: alpha, beta का set बराबर alpha square, beta square का set. दो cases.''',
     T(0, 'equal polynomials  ⇔  same roots:   {α, β} = {α², β²}', size=33, font='bold', color='black'))
beat(p, '''Case 1: alpha बराबर alpha square, और beta बराबर beta square. तो हर root zero या 1. Polynomials: x square, x into x minus 1, और x minus 1 का square.''',
     T(2, 'case 1:  α = α²,  β = β²   →   α, β ∈ {0, 1}', size=31, color='blue'),
     T(3, '→   x²,    x(x − 1),    (x − 1)²', size=31, color='blue'))
beat(p, '''Case 2: alpha बराबर beta square, और beta बराबर alpha square. तो alpha बराबर alpha to the 4. Alpha zero, 1, या 1 के complex cube roots, omega और omega square. नया polynomial सिर्फ एक: roots omega और omega square, यानी x square plus x plus 1. Check: omega का square omega square, और omega square का square omega to the 4, यानी omega.''',
     T(5, 'case 2:  α = β²,  β = α²   →   α = α⁴   →   α = 0, 1, ω, ω²   (ω³ = 1)', size=31, color='blue'),
     T(6, 'new one:  roots ω, ω²   →   x² + x + 1      (ω² squared = ω⁴ = ω  ✓)', size=31, color='blue'))
beat(p, '''तो कुल चार polynomials. Equal roots वाले: x square और x minus 1 का square, दो. Probability 2 by 4, zero point five.''',
     T(8, 'all of them:  x²,  (x − 1)²,  x(x − 1),  x² + x + 1   →   4 polynomials', size=31, font='bold', color='black'),
     T(9, 'equal roots:  x²  and  (x − 1)²   →   2 of 4', size=31, color='green'),
     *Ans(11, 'Answer: 2/4 = 0.5'),
     Stamp(1500, 120, 'TRICKY', rot=-6))
