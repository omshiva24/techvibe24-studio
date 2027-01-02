# ===================================================================================== PART 2: CONDITIONAL PROBABILITY & BAYES
chapter(2, 'Part two: conditional probability, total probability, और Bayes theorem. GATE का सबसे favourite हिस्सा. ग्यारह PYQs.')

p = page('Conditional Probability', 2)
beat(p, '''P of A given B: पता है कि B हो चुका है, अब A का chance क्या है? Formula: P of A intersection B, divided by P of B. Idea: B पता चलते ही sample space छोटा होकर सिर्फ B रह जाता है।''',
     T(0, 'P(A | B) = P(A ∩ B) / P(B)        ("A given B")', size=36, font='bold', color='black'),
     T(1, 'B has happened  →  the sample space shrinks to B', size=31, color='blue'))
beat(p, '''Example: dice फेंका, पता है कि even आया। अब 6 होने का chance? Even में तीन outcomes: 2, 4, 6. उनमें 6 एक. तो one third, पहले से ज़्यादा।''',
     T(3, 'die, given "even":  outcomes shrink to {2, 4, 6}   →   P(6 | even) = 1/3   (was 1/6)', size=31, color='blue'))
beat(p, '''Formula को उल्टा लिखो, तो multiplication rule: P of A intersection B बराबर P of B into P of A given B. और independent events के लिए, P of A given B बस P of A.''',
     T(5, 'multiplication rule:   P(A ∩ B) = P(B) · P(A | B) = P(A) · P(B | A)', size=32, color='red'),
     T(6, 'independent:   P(A | B) = P(A)', size=32, color='blue'),
     Stamp(1500, 120, 'GIVEN', rot=-6))

# ---------------------------------------------------------------- PYQ 9
p, n = qinline(9, 'GATE 2024 Set 1, Q63 · 2 marks', 'CS-2024-S1-Q63.png', '''GATE 2024 set 1, दो marks. Bag में 10 red और 15 blue balls. दो balls बिना replacement निकाले। पता है कि पहली ball red है। दोनों red हों, इसकी probability? Pause कीजिए।''')
beat(p, '''Shortcut: पहली red निकल चुकी है। अब bag में 9 red और 15 blue, कुल 24. दोनों red होने के लिए अब दूसरी red चाहिए: 9 by 24.''',
     T(n, 'first ball red is GIVEN  →  bag now: 9 red + 15 blue = 24 balls', size=32, color='blue'),
     T(n + 1, 'need the second to be red:  9/24', size=32, color='blue'))
beat(p, '''Formula से भी: P of दोनों red, 10 by 25 into 9 by 24, divided by P of पहली red, 10 by 25. वही 9 by 24, यानी zero point three seven five.''',
     T(n + 3, 'formula:  P(both red) / P(first red) = (10/25 · 9/24) / (10/25) = 9/24 = 0.375', size=31, color='grey'),
     *Ans(n + 5, 'Answer: 0.375'),
     Stamp(1500, 120, 'NAT', rot=-6))

# ---------------------------------------------------------------- PYQ 10
qpage(10, 'GATE 2017 Set 2, Q36 · 2 marks', 'CS-2017-S2-Q36s.png', '''GATE 2017 set 2, दो marks. P के apply करने की probability one fourth. Q ने apply किया हो, तो P की one half. P ने apply किया हो, तो Q की one third. Q apply न करे, तो P के apply न करने की probability? Pause कीजिए।''', 2, maxh=520)
p = page('PYQ 10 · Solution', 2)
beat(p, '''Multiplication rule से दोनों का apply करना: P of P into P of Q given P, one fourth into one third, one twelfth.''',
     T(0, 'P(P ∩ Q) = P(P) · P(Q | P) = 1/4 × 1/3 = 1/12', size=32, color='blue'))
beat(p, '''अब P of P given Q half है। तो P of Q बराबर P of P intersection Q divided by half: one twelfth into 2, one sixth.''',
     T(1, 'P(P | Q) = P(P ∩ Q) / P(Q)   →   1/2 = (1/12) / P(Q)   →   P(Q) = 1/6', size=32, color='blue'))
beat(p, '''Union: one fourth plus one sixth minus one twelfth. Twelfths में: 3 plus 2 minus 1, चार twelfths, यानी one third. तो दोनों में से कोई नहीं: 1 minus one third, two thirds.''',
     T(3, 'P(P ∪ Q) = 1/4 + 1/6 − 1/12 = (3 + 2 − 1)/12 = 1/3', size=32, color='blue'),
     T(4, 'P(neither) = P(Pᶜ ∩ Qᶜ) = 1 − 1/3 = 2/3', size=32, color='blue'))
beat(p, '''आखिरी step: P नहीं, given Q नहीं. Two thirds divided by P of Q नहीं, यानी five sixths. Two thirds into six fifths, four fifths. Answer A.''',
     T(6, 'P(Pᶜ | Qᶜ) = P(Pᶜ ∩ Qᶜ) / P(Qᶜ) = (2/3) / (5/6) = 4/5', size=34, font='bold', color='black'),
     *Ans(8, 'Answer (A): 4/5'),
     Stamp(1500, 120, '2 MARKS', rot=-6))

# ---------------------------------------------------------------- PYQ 11
qpage(11, 'GATE 2026 Set 2, Q63 · 2 marks', 'CS-2026-S2-Q63.png', '''GATE 2026 set 2, दो marks. Coin छह बार. E1: दूसरे, चौथे और छठे toss में कम से कम दो heads. E2: पहले, दूसरे, तीसरे और पाँचवें toss में heads और tails बराबर। P of E1 given E2? Pause कीजिए।''', 2, maxh=420)
p = page('PYQ 11 · Solution', 2)
beat(p, '''पहले देखो कौन से tosses share हैं। E2 में 1, 2, 3, 5. E1 में 2, 4, 6. Common सिर्फ toss number 2. Tosses 4 और 6 पर E2 का कोई असर नहीं।''',
     T(0, 'E₂ uses tosses 1, 2, 3, 5;   E₁ uses tosses 2, 4, 6   →   only toss 2 is shared', size=31, color='blue'))
beat(p, '''E2 given है: उन चार tosses में exactly दो heads. ऐसे 4 choose 2, छह patterns, सब equally likely. इनमें toss 2 head है 3 में। तो toss 2 head का chance अब भी half.''',
     T(2, 'given E₂:  2 heads in 4 tosses → C(4, 2) = 6 patterns;  toss 2 = H in 3 of them  →  1/2', size=30, color='blue'))
beat(p, '''Toss 2 head हो, तो E1 के लिए 4 और 6 में कम से कम एक head चाहिए: three fourths. Toss 2 tail हो, तो दोनों heads चाहिए: one fourth.''',
     T(4, 'toss 2 = H:  need ≥ 1 head in tosses 4, 6  →  3/4', size=32, color='blue'),
     T(5, 'toss 2 = T:  need both 4 and 6 heads  →  1/4', size=32, color='blue'))
beat(p, '''जोड़ो: half into three fourths plus half into one fourth, three eighths plus one eighth, half. Answer zero point five.''',
     T(7, 'P(E₁ | E₂) = 1/2 · 3/4 + 1/2 · 1/4 = 3/8 + 1/8 = 1/2', size=34, font='bold', color='black'),
     *Ans(9, 'Answer: 0.5'),
     Stamp(1500, 120, 'NAT', rot=-6))

p = page("Total Probability & Bayes' Theorem", 2)
beat(p, '''अब सबसे important tool. कोई result B, कई अलग causes से आ सकता है: A1, A2. Tree बनाओ। पहले cause की probability, फिर उस cause से B की probability. एक branch की probability बराबर दोनों numbers का product.''',
     Arr(1250, 590, 1450, 450, 'blue'), Arr(1250, 590, 1450, 730, 'blue'),
     Arr(1490, 440, 1690, 390, 'green'), Arr(1490, 740, 1690, 690, 'green'),
     T(0, 'P(A₁)', x=1250, y=490, size=26, color='blue'), T(0, 'P(A₂)', x=1250, y=712, size=26, color='blue'),
     T(0, 'A₁', x=1452, y=458, size=30, font='bold', color='black'), T(0, 'A₂', x=1452, y=758, size=30, font='bold', color='black'),
     T(0, 'B', x=1700, y=400, size=30, font='bold', color='green'), T(0, 'B', x=1700, y=700, size=30, font='bold', color='green'),
     T(0, 'P(B | A₁)', x=1540, y=390, size=24, color='green'), T(0, 'P(B | A₂)', x=1540, y=690, size=24, color='green'),
     T(0, 'a cause A, then the result B:', size=32, font='bold', color='black'),
     T(1, 'branch = P(A) × P(B | A)', size=32, color='blue'))
beat(p, '''Total probability: B की कुल probability बराबर B तक पहुँचने वाली सारी branches का sum.''',
     T(3, 'total probability:', size=32, font='bold', color='black'),
     T(4, 'P(B) = P(A₁)P(B|A₁) + P(A₂)P(B|A₂)', size=32, color='red'))
beat(p, '''Bayes theorem उल्टा सवाल पूछता है: B हो गया, अब बताओ कि cause A1 था, इसकी probability? Answer: A1 वाली branch, divided by B की सारी branches का sum. बस, यही पूरा Bayes theorem है।''',
     T(6, "Bayes (B happened, which cause?):", size=32, font='bold', color='black'),
     T(7, 'P(A₁ | B) = P(A₁)P(B|A₁) / P(B)', size=32, color='red'),
     T(8, '= (that branch) / (sum of all branches to B)', size=32, color='green'),
     Stamp(1500, 120, 'BAYES', rot=-6))

# ---------------------------------------------------------------- PYQ 12
p, n = qinline(12, 'GATE 2016 Set 2, Q15 · 1 mark', 'CS-2016-S2-Q15.png', '''GATE 2016 set 2. Shop में दो types के LED bulbs बराबर संख्या में। Type 1 का 100 hours से ज़्यादा चलने का chance zero point seven, type 2 का zero point four. Random bulb 100 hours से ज़्यादा चले, इसकी probability? Pause कीजिए।''')
beat(p, '''Total probability. दोनों types बराबर, तो हर type half. Half into zero point seven, zero point three five. Half into zero point four, zero point two. जोड़ो: zero point five five.''',
     T(n, 'P(> 100 h) = P(T1)·P(> 100 h | T1) + P(T2)·P(> 100 h | T2)', size=32, color='blue'),
     T(n + 1, '= 0.5 × 0.7 + 0.5 × 0.4 = 0.35 + 0.20 = 0.55', size=32, font='bold', color='black'),
     *Ans(n + 3, 'Answer: 0.55'),
     Stamp(1500, 120, 'TOTAL P', rot=-6))

# ---------------------------------------------------------------- PYQ 13
p, n = qinline(13, 'GATE 2025 Set 1, Q32 · 1 mark', 'CS-2025-S1-Q32.png', '''GATE 2025 set 1. Box में 5 coins: 4 regular, 1 fake. Fake coin पर हमेशा head. एक coin उठाया, दो बार उछाला, दोनों बार head. यह fake coin हो, इसकी probability? Pause कीजिए।''')
beat(p, '''Classic Bayes. Fake branch: one fifth into 1, one fifth. Regular branch: four fifths into half into half, यानी four fifths into one fourth, one fifth.''',
     T(n, 'fake:  1/5 × 1 = 1/5          regular:  4/5 × (1/2 × 1/2) = 4/5 × 1/4 = 1/5', size=32, color='blue'))
beat(p, '''Bayes: fake branch divided by दोनों branches का sum. One fifth divided by two fifths, half. Answer zero point five.''',
     T(n + 2, 'P(fake | HH) = (1/5) / (1/5 + 1/5) = 1/2', size=34, font='bold', color='black'),
     *Ans(n + 4, 'Answer: 0.5'),
     Stamp(1500, 120, 'BAYES', rot=-6))

# ---------------------------------------------------------------- PYQ 14
qpage(14, 'GATE 2021 Set 1, Q64 · 2 marks', 'CS-2021-S1-Q64s.png', '''GATE 2021 set 1, दो marks. Sender H या L भेजता है, probabilities zero point one और zero point nine. Graph में हर edge पर, भेजे गए signal से received signal की probability है। Received signal H है। भेजा गया भी H था, इसकी probability? Pause कीजिए।''', 2, maxh=690)
p = page('PYQ 14 · Solution', 2)
beat(p, '''पहले graph पढ़ो। H भेजा: H मिलने का chance zero point three, L मिलने का zero point seven, जैसा question में लिखा है। L भेजा: H मिलने का zero point eight, L मिलने का zero point two.''',
     T(0, 'sent H:  receive H 0.3,  receive L 0.7          sent L:  receive H 0.8,  receive L 0.2', size=31, color='blue'))
beat(p, '''H मिलने की दो branches. H भेजा और H मिला: zero point one into zero point three, zero point zero three. L भेजा और H मिला: zero point nine into zero point eight, zero point seven two. Total zero point seven five.''',
     T(2, 'sent H, got H:  0.1 × 0.3 = 0.03          sent L, got H:  0.9 × 0.8 = 0.72', size=31, color='blue'),
     T(3, 'P(receive H) = 0.03 + 0.72 = 0.75', size=32, color='blue'))
beat(p, '''Bayes: zero point zero three divided by zero point seven five, zero point zero four. यानी H मिला हो, फिर भी सिर्फ 4 percent chance कि H भेजा गया था। Answer zero point zero four.''',
     T(5, 'P(sent H | got H) = 0.03 / 0.75 = 0.04', size=34, font='bold', color='black'),
     *Ans(7, 'Answer: 0.04'),
     Stamp(1500, 120, 'BAYES', rot=-6))

# ---------------------------------------------------------------- PYQ 15
qpage(15, 'GATE 2018, Q54 · 2 marks', 'CS-2018-Q54s.png', '''GATE 2018, दो marks. Guwahati और Delhi का temperature: high, medium, low. Table में Guwahati के temperature given, Delhi के temperature की probabilities हैं। Delhi high हो, तो Guwahati high होने की probability? Pause कीजिए।''', 2, maxh=730)
p = page('PYQ 15 · Solution', 2)
beat(p, '''Causes: Guwahati का H, M, या L, probabilities zero point two, zero point five, zero point three. Result: Delhi high. Table का पहला column चाहिए: zero point four, zero point one, zero point zero one.''',
     T(0, 'causes:  H(G) 0.2,  M(G) 0.5,  L(G) 0.3;      result H(D) (first column):  0.40, 0.10, 0.01', size=30, color='blue'))
beat(p, '''तीन branches: zero point two into zero point four, zero point zero eight. Zero point five into zero point one, zero point zero five. Zero point three into zero point zero one, zero point zero zero three. Total zero point one three three.''',
     T(2, 'P(H(D)) = 0.2 × 0.40 + 0.5 × 0.10 + 0.3 × 0.01 = 0.08 + 0.05 + 0.003 = 0.133', size=31, color='blue'))
beat(p, '''Bayes: Guwahati high वाली branch, zero point zero eight, divided by zero point one three three. यानी zero point six zero. Answer zero point six zero.''',
     T(4, 'P(H(G) | H(D)) = 0.08 / 0.133 = 0.6015…', size=34, font='bold', color='black'),
     *Ans(6, 'Answer: 0.60'),
     Stamp(1500, 120, 'BAYES', rot=-6))

p = page('Urns & Repeated Trials', 2)
beat(p, '''दो pattern जो GATE बार-बार पूछता है। पहला: Polya urn. Ball निकालो, उसका colour देखो, और उसे उसी colour की एक extra ball के साथ वापस डालो। हर step के बाद balls एक बढ़ जाती है।''',
     T(0, 'urn rule: draw a ball, put it back WITH one extra ball of the same colour', size=32, font='bold', color='black'))
beat(p, '''Surprise: पहले के draws पता न हों, तो किसी भी draw पर red का chance वही रहता है: r by r plus b. दूसरे draw के लिए check: red फिर red, plus black फिर red. Simplify करो तो r by r plus b ही आता है।''',
     T(2, '[h:any draw, earlier draws unknown:  P(red) = r/(r + b)]', size=32, color='red'),
     T(3, 'draw 2:   r/(r+b) · (r+1)/(r+b+1) + b/(r+b) · r/(r+b+1) = r(r+b+1) / ((r+b)(r+b+1)) = r/(r+b)', size=27, color='blue'))
beat(p, '''दूसरा pattern: repeat until decided. हर round में Y का chance p, N का q, और बाकी में फिर से. तो आखिर में Y का chance p by p plus q. और first success ठीक k-th try पर: k minus 1 बार fail, फिर success.''',
     T(5, 'repeat until decided:   P(Y) = p / (p + q)', size=32, font='bold', color='black'),
     T(6, 'first success exactly on try k:   (fail)ᵏ⁻¹ × (success)', size=32, color='blue'),
     Stamp(1500, 120, 'PATTERNS', rot=-6))

# ---------------------------------------------------------------- PYQ 16
qpage(16, 'GATE 2026 Set 1, Q11 · 1 mark', 'CS-2026-S1-Q11c.png', '''GATE 2026 set 1. Urn में एक red और एक blue ball. हर step में एक ball निकालो, और उसे उसी colour की एक और ball के साथ वापस डालो। दो steps के बाद red और blue बराबर हों, इसकी probability? Pause कीजिए।''', 2, maxh=700)
p = page('PYQ 16 · Solution', 2)
beat(p, '''Tree बनाओ। Start: 1 red, 1 blue. Step 1: red निकली, half chance, तो 2 red 1 blue. Blue निकली, half, तो 1 red 2 blue.''',
     T(0, 'start 1R 1B;   step 1:  R (1/2) → 2R 1B        B (1/2) → 1R 2B', size=32, color='blue'))
beat(p, '''Step 2 के बाद 4 balls, बराबर मतलब 2 red 2 blue. 2 red 1 blue से blue निकले: one third. 1 red 2 blue से red निकले: one third.''',
     T(2, 'step 2 → 2R 2B:   from 2R 1B draw B  (1/3);      from 1R 2B draw R  (1/3)', size=32, color='blue'))
beat(p, '''जोड़ो: half into one third plus half into one third, one third. Answer B.''',
     T(4, 'P = 1/2 · 1/3 + 1/2 · 1/3 = 1/3', size=36, font='bold', color='black'),
     *Ans(6, 'Answer (B): 1/3'),
     Stamp(1500, 120, 'URN', rot=-6))

# ---------------------------------------------------------------- PYQ 17
qpage(17, 'GATE 2021 Set 2, Q43 · 2 marks', 'CS-2021-S2-Q43s.png', '''GATE 2021 set 2, दो marks. Bag में r red और b black balls. वही urn rule: ball निकालो, उसी colour की एक और के साथ वापस डालो। चार trials. चौथे trial में red निकलने की probability? Pause कीजिए।''', 2, maxh=710)
p = page('PYQ 17 · Solution', 2)
beat(p, '''यही Polya urn है। हमने अभी देखा: पहले के draws पता न हों, तो किसी भी draw पर red का chance r by r plus b.''',
     T(0, 'this is the urn rule:  any draw, earlier draws unknown  →  P(red) = r/(r + b)', size=31, color='blue'))
beat(p, '''Intuition: पहली red निकली तो reds बढ़ीं, black निकली तो blacks बढ़ीं, और ये दोनों effects बिल्कुल balance हो जाते हैं। दूसरे draw पर हमने check किया, तीसरे और चौथे पर भी same. Answer A.''',
     T(2, 'a red draw adds reds, a black draw adds blacks: the two effects balance exactly', size=31, color='blue'),
     T(3, 'draw 2 = r/(r+b)  (checked),   draw 3 = r/(r+b),   draw 4 = r/(r+b)', size=31, color='blue'),
     *Ans(5, 'Answer (A): r/(r + b)'))
beat(p, '''Option D trap है: वह चारों बार red निकलने की probability है, सिर्फ चौथी बार की नहीं।''',
     T(7, 'trap:  (D) = P(ALL four draws red), not P(4th draw red)', size=31, color='red'),
     Stamp(1500, 120, 'SURPRISE', rot=-6))

# ---------------------------------------------------------------- PYQ 18
p, n = qinline(18, 'GATE 2018, Q25 · 1 mark', 'CS-2018-Q25.png', '''GATE 2018. P और Q एक-एक dice फेंकते हैं, छोटा number जीतता है। Tie हो तो फिर से फेंकते हैं। ठीक तीसरे trial पर कोई जीते, इसकी probability? Pause कीजिए।''')
beat(p, '''एक trial में tie: दोनों के same number, 36 में से 6 pairs, one sixth. कोई जीते: five sixths.''',
     T(n, 'one trial:  tie = 6/36 = 1/6;      someone wins = 5/6', size=32, color='blue'))
beat(p, '''तीसरे trial पर जीत: पहले दो tie, फिर तीसरे में tie नहीं। One sixth square into five sixths, 5 by 216, zero point zero two three.''',
     T(n + 2, 'win on trial 3:  tie, tie, no tie  =  (1/6)² × 5/6 = 5/216 = 0.0231…', size=32, font='bold', color='black'),
     *Ans(n + 4, 'Answer: 0.023'),
     Stamp(1500, 120, 'NAT', rot=-6))

# ---------------------------------------------------------------- PYQ 19
qpage(19, 'GATE 2016 Set 1, Q39 · 2 marks', 'CS-2016-S1-Q39s.png', '''GATE 2016 set 1, दो marks. Coin दो बार उछालो। Tails heads आए तो Y output करो। Heads heads या heads tails आए तो N. Tails tails आए तो फिर से शुरू। Output Y होने की probability? Pause कीजिए।''', 2, maxh=540)
p = page('PYQ 19 · Solution', 2)
beat(p, '''हर round: TH, यानी Y, one fourth. HH या HT, यानी N, half. TT, फिर से, one fourth.''',
     T(0, 'each round:   Y (TH) = 1/4,     N (HH, HT) = 1/2,     repeat (TT) = 1/4', size=32, color='blue'))
beat(p, '''Repeat until decided: Y का chance p by p plus q. One fourth divided by one fourth plus half, यानी one fourth divided by three fourths, one third.''',
     T(2, 'P(Y) = p / (p + q) = (1/4) / (1/4 + 1/2) = 1/3', size=34, font='bold', color='black'))
beat(p, '''Series से भी: पहले round में Y, one fourth. एक repeat के बाद, one fourth into one fourth. दो repeat के बाद, one fourth cube. Geometric series: one fourth divided by 1 minus one fourth, one third. Answer zero point three three.''',
     T(4, 'check:  1/4 + (1/4)(1/4) + (1/4)²(1/4) + …  =  (1/4) / (1 − 1/4) = 1/3', size=31, color='grey'),
     *Ans(6, 'Answer: 0.33'),
     Stamp(1500, 120, 'REPEAT', rot=-6))
