# ===================================================================================== PART 3: FUNCTIONS
chapter(3, 'Part three: functions. यहाँ से भी पाँच PYQs आए हैं, और counting वाले questions सबसे ज़्यादा।')

p = page('What Is a Function?', 3)
DA = [(1190, 400), (1190, 520), (1190, 640)]; CB = [(1550, 400), (1550, 520), (1550, 640)]
beat(p, '''Function f, A से B तक, A के हर element को B का exactly एक element देता है। हर input का एक ही output. A को domain कहते हैं, और B को codomain.''',
     T(0, 'f : A → B   gives EVERY a in A', size=36, font='bold', color='black'),
     T(1, 'exactly ONE output f(a) in B', size=36, font='bold', color='black'),
     T(2, 'A = domain,   B = codomain', size=33, color='blue'),
     Ell(1090, 330, 200, 380, None, 'blue'), Ell(1450, 330, 200, 380, None, 'green'),
     T(0, 'A', x=1178, y=310, size=34, font='bold', color='blue'), T(0, 'B', x=1538, y=310, size=34, font='bold', color='green'),
     *[Node(p_, n_, 'blue', r=26) for p_, n_ in zip(DA, ['1', '2', '3'])], *[Node(p_, n_, 'green', r=26) for p_, n_ in zip(CB, ['x', 'y', 'z'])],
     Arr(1218, 400, 1520, 400, 'blue'), Arr(1218, 520, 1522, 410, 'blue'), Arr(1218, 640, 1520, 526, 'blue'))
beat(p, '''Output के सारे values का set, range कहलाता है। Range, codomain का subset है, पूरा codomain होना ज़रूरी नहीं। जैसे picture में z को कोई arrow नहीं मिला। लेकिन domain का हर element arrow भेजेगा, कोई element छूट नहीं सकता।''',
     T(4, 'range = set of outputs actually hit  ⊆  codomain', size=32, color='blue'),
     T(5, 'here: range = {x, y}   (z is never hit)', size=32, color='blue'),
     T(7, 'every element of A sends exactly ONE arrow', size=32, font='bold', color='red'),
     T(8, '(no arrow, or two arrows from one a  →  NOT a function)', size=29, color='red'),
     Stamp(1500, 120, 'BASICS', rot=-6))

p = page('One-to-One, Onto, Bijection', 3)
beat(p, '''One-to-one, यानी injective: अलग inputs के output भी अलग. दो inputs एक ही output पर नहीं जा सकते। Onto, यानी surjective: codomain का हर element hit होता है, मतलब range बराबर codomain.''',
     Tab(180, 208, [330, 600, 600], 62, [['Type', 'Rule', 'In the arrow picture'],
         ['One-to-one', 'f(a₁) = f(a₂)  ⇒  a₁ = a₂', 'no two arrows meet in B'],
         ['Onto', 'every b in B is hit', 'every b gets an arrow']],
         color='blue', size=31, fills={(0, c): 'sky' for c in range(3)}))
beat(p, '''Bijection: one-to-one भी और onto भी. हर element का एक perfect partner. और inverse function तभी exist करता है, जब function bijection हो।''',
     Tab(180, 208 + 62 * 3, [330, 600, 600], 62, [['Bijection', 'one-to-one AND onto', 'perfect pairs']], color='blue', size=31, hdr=False),
     T(6, 'f⁻¹ exists   ⟺   f is a bijection', size=36, font='bold', color='green'))
beat(p, '''Finite sets के लिए size वाले rules याद रखिए। One-to-one के लिए mod A, mod B से छोटा या बराबर होना चाहिए। Onto के लिए mod A बड़ा या बराबर। और bijection के लिए दोनों बराबर। यह pigeonhole principle है: ज़्यादा कबूतर, कम घर, तो किसी घर में दो।''',
     T(8, 'Finite sets:', size=34, font='bold', color='black'),
     T(9, 'one-to-one  ⇒  |A| ≤ |B|        onto  ⇒  |A| ≥ |B|        bijection  ⇒  |A| = |B|', size=32, color='blue'),
     T(10, '(pigeonhole: more pigeons than holes  ⇒  some hole gets two)', size=29, color='grey'),
     T(12, 'Equal finite sizes  ⇒  a bijection exists  (just pair them up)', size=33, font='bold', color='green'),
     Stamp(1500, 120, 'MEMORISE', rot=-6))

p = page('Counting Functions', 3)
beat(p, '''Counting. मान लो mod A बराबर m, और mod B बराबर n. Total functions: A के हर element के पास n choices हैं, और m elements हैं। तो n to the power m. ध्यान दीजिए: codomain का size base में, domain का size power में।''',
     T(0, '|A| = m,   |B| = n', size=36, font='bold', color='black'),
     T(1, 'All functions A → B:   n^m          (each of the m inputs picks 1 of n outputs)', size=33, color='blue'),
     T(2, 'base = size of B (codomain),   power = size of A (domain)', size=30, color='red'))
beat(p, '''One-to-one functions, m छोटा या बराबर n हो तो: पहले input के n choices, दूसरे के n minus one, ऐसे ही आगे। यानी n factorial by n minus m factorial. और bijection, जब m बराबर n, तो n factorial.''',
     T(4, 'One-to-one (m ≤ n):   n · (n−1) · ... · (n−m+1)  =  n! / (n−m)!', size=33, color='blue'),
     T(5, 'Bijections (m = n):   n!', size=33, color='blue'))
beat(p, '''Onto functions थोड़े tricky हैं। Two-element set पर onto: सारे 2 to the power m functions में से, वो दो हटा दो जो सब कुछ एक ही element पर भेजते हैं। यानी 2 to the power m minus 2. General case inclusion-exclusion से आता है, जो हम Day 3 में और detail में देखेंगे।''',
     T(7, 'Onto A → {x, y}:   2^m − 2        (remove "all to x" and "all to y")', size=33, color='blue'),
     T(8, 'General onto:   Σ (−1)ᵏ · C(n, k) · (n − k)^m      (inclusion-exclusion, Day 3)', size=31, color='blue'))
beat(p, '''एक छोटा example. Three elements से two elements तक: total functions 2 cube, आठ. One-to-one: zero, क्योंकि तीन, दो से बड़ा है। और onto: आठ minus दो, छह।''',
     Box(180, L(10) - 46, 1540, 140, None, 'green', fill='green'),
     T(10, 'm = 3, n = 2:   all = 2³ = 8      one-to-one = 0  (3 > 2)      onto = 8 − 2 = 6', x=210, size=32, font='bold', color='black'),
     T(11, 'check: 6 onto + 2 constant functions = 8  ✓', x=210, size=30, color='black'),
     Stamp(1500, 120, 'COUNTING', rot=-6))

p = page('Composition Rules', 3)
beat(p, '''Composition: g of f of x. पहले f लगता है, फिर g. f को inner function कहेंगे, और g को outer. A से B तक f, B से C तक g, तो g of f, A से C तक।''',
     T(0, '(g ∘ f)(x) = g( f(x) )        f first (inner),  then g (outer)', size=34, font='bold', color='black'),
     *Flow(400, L(1) - 4, ['A', 'B', 'C'], w=220, h=70, gap=200, color='blue', size=34, fill='sky'),
     T(2, 'f', x=718, y=L(1) + 14, size=32, font='bold', color='red'), T(2, 'g', x=1138, y=L(1) + 14, size=32, font='bold', color='red'))
beat(p, '''Forward rules आसान हैं: दोनों one-to-one हों तो composition one-to-one, दोनों onto हों तो composition onto.''',
     T(4, 'f, g one-to-one  ⇒  g ∘ f one-to-one          f, g onto  ⇒  g ∘ f onto', size=32, color='blue'))
beat(p, '''GATE उल्टा पूछता है। अगर g of f onto है, तो outer g पक्का onto है। अगर g of f one-to-one है, तो inner f पक्का one-to-one है। याद रखने की trick: Onto गया Outer के पास, और Injective गया Inner के पास। O के साथ O, I के साथ I.''',
     Box(180, L(6) - 46, 1540, 140, None, 'red', fill='pink'),
     T(6, 'g ∘ f onto  ⇒  OUTER g is onto          g ∘ f one-to-one  ⇒  INNER f is one-to-one', x=210, size=31, font='bold', color='red'),
     T(7, 'Trick:  Onto → Outer,   Injective → Inner     (O with O,  I with I)', x=210, size=31, color='black'))
beat(p, '''इससे ज़्यादा कुछ नहीं कह सकते। Example: A में एक element, B में दो, C में एक. f, A का element B के पहले element पर भेजे, और g सब कुछ C पर भेजे। g of f bijection है, फिर भी f onto नहीं, और g one-to-one नहीं।''',
     T(9, 'Nothing more is forced. Example:  A = {1},  B = {1, 2},  C = {1}', size=31, color='blue'),
     T(10, 'f(1) = 1,   g(1) = g(2) = 1   ⇒   g ∘ f is a bijection,', size=31, color='blue'),
     T(11, 'but f is NOT onto (2 is missed) and g is NOT one-to-one', size=31, color='red'),
     Stamp(1500, 120, 'TRAP!', rot=-6))

# ---------------------------------------------------------------- PYQ 9
qpage(9, 'GATE 2025 Set 1, Q17 · 1 mark', 'CS-2025-S1-Q17.png', '''GATE 2025 set 1. g, A से B तक, f, B से C तक, और composition f of g, A से C तक। अगर f और f of g दोनों onto हैं, तो g के बारे में क्या सच है? Pause कीजिए।''', 3, maxh=620)
p = page('PYQ 9 · Solution', 3)
beat(p, '''यहाँ inner function g है, और outer f. Rule कहता है, composition onto हो तो outer onto होता है, और f तो पहले से onto दिया है। Inner g के बारे में कुछ forced नहीं है।''',
     T(0, 'Here g is INNER, f is OUTER.', size=36, font='bold', color='black'),
     T(1, 'f ∘ g onto  ⇒  only the OUTER f must be onto  (already given)', size=33, color='blue'),
     T(2, 'nothing is forced about the inner g', size=33, color='blue'))
beat(p, '''Counterexample: A में दो elements, B में तीन, C में एक. g दोनों को B के पहले element पर भेजे, तो g न one-to-one, न onto. f सब कुछ C पर भेजे, onto है। f of g भी onto है। तो answer D: g को one-to-one या onto होना ज़रूरी नहीं।''',
     T(4, 'A = {1, 2},  B = {1, 2, 3},  C = {1}', size=33, color='blue'),
     T(5, 'g(1) = g(2) = 1   →  g is neither one-to-one nor onto', size=33, color='red'),
     T(6, 'f(everything) = 1  →  f onto;   f ∘ g onto  ✓', size=33, color='green'),
     *Ans(8, 'Answer (D): g need not be one-to-one or onto'),
     Stamp(1500, 120, '1 MARK', rot=-6))

# ---------------------------------------------------------------- PYQ 10
p = page('PYQ 10 · GATE 2024 Set 1, Q32 · 1 mark', 3, pyq='GATE 2024 Set 1, Q32')
img, n = QImg('CS-2024-S1-Q32.png', maxh=160)
beat(p, '''GATE 2024 set 1. A और B finite sets हैं। A से B तक bijection है, और A cross A से A union B तक भी bijection है। mod A के कितने possible values हैं? Pause कीजिए।''', img)
beat(p, '''A से B तक bijection, तो दोनों का size m है। A cross A का size m square. A union B का size कम से कम m, और ज़्यादा से ज़्यादा 2m, जब दोनों disjoint हों। Bijection है, तो m square बराबर mod A union B, जो 2m से ज़्यादा नहीं।''',
     T(n, 'A → B bijection   ⇒   |A| = |B| = m', size=34, color='blue'),
     T(n + 1, '|A × A| = m²   and   m ≤ |A ∪ B| ≤ 2m', size=34, color='blue'),
     T(n + 2, 'm² = |A ∪ B| ≤ 2m   ⇒   m ≤ 2', size=36, font='bold', color='blue'))
beat(p, '''m बराबर एक: A और B एक ही single element वाला set, union का size एक, और एक square भी एक. Works. m बराबर दो: A और B disjoint, union का size चार, और दो square भी चार. Works. तो दो values.''',
     T(n + 3, 'm = 1:  A = B = {a},  |A ∪ B| = 1 = 1²  ✓        m = 2:  A, B disjoint,  |A ∪ B| = 4 = 2²  ✓', size=28, color='green'),
     *Ans(n + 5, 'Answer: 2'),
     Stamp(1500, 120, 'NAT', rot=-6))

# ---------------------------------------------------------------- PYQ 11
qpage(11, 'GATE 2023, Q49 · 2 marks', 'CS-2023-Q49.png', '''GATE 2023, दो marks. f, A से B तक onto है। A पर relation: a1 और a2 related, अगर f of a1 बराबर f of a2. सारे equivalence classes का set E, और नया function F: class x को f of x पर भेजे। F well-defined है या नहीं, onto है, one-to-one है, या bijection? Pause कीजिए।''', 3, maxh=700)
p = page('PYQ 11 · Solution', 3)
beat(p, '''Well-defined का मतलब: एक ही class के अलग representatives लें, तो answer नहीं बदलना चाहिए। अगर class x बराबर class y, तो x और y related हैं, यानी f of x बराबर f of y. तो F well-defined है, और A गलत है।''',
     T(0, 'Well-defined?  If [x] = [y]  then  x ~ y  ⇒  f(x) = f(y)', size=33, color='blue'),
     T(1, '⇒  F([x]) does not depend on which x we pick  ⇒  well-defined.   (A) ✗', size=33, color='red'))
beat(p, '''Onto: B का कोई भी b लो। f onto है, तो कोई a है जिसका f of a बराबर b. तो F of class a बराबर b. F onto है, B सही।''',
     T(3, 'Onto:  any b ∈ B,  f onto  ⇒  some a with f(a) = b  ⇒  F([a]) = b    (B) ✓', size=32, color='green'))
beat(p, '''One-to-one: अगर F of class x बराबर F of class y, तो f of x बराबर f of y, यानी x और y related, तो दोनों classes same. One-to-one भी है, C सही। और दोनों हैं, तो bijection, D भी सही। Answer: B, C, D.''',
     T(5, 'One-to-one:  F([x]) = F([y])  ⇒  f(x) = f(y)  ⇒  x ~ y  ⇒  [x] = [y]    (C) ✓', size=32, color='green'),
     T(6, 'onto + one-to-one  ⇒  bijection    (D) ✓', size=32, color='green'),
     *Ans(8, 'Answer: (B), (C), (D)'),
     Stamp(1500, 120, '2 MARKS', rot=-6))

# ---------------------------------------------------------------- PYQ 12
qpage(12, 'GATE 2021 Set 2, Q21 · 1 mark', 'CS-2021-S2-Q21.png', '''GATE 2021 set 2. S1: n by n matrices, जिनकी entries a, b या c हों। S2: zero से n square minus one तक के set से, zero one two तक के सारे functions. S1 से S2 तक bijection, surjection, या injection exist करता है? Pause कीजिए।''', 3, maxh=650)
p = page('PYQ 12 · Solution', 3)
beat(p, '''दोनों के size गिनिए। S1: matrix में n square cells हैं, हर cell के तीन choices. तो 3 to the power n square. S2: n square inputs, हर input के तीन possible outputs. वही, 3 to the power n square.''',
     T(0, '|S1|:  n² cells,  3 choices each   →   3^(n²)', size=34, color='blue'),
     T(1, '|S2|:  n² inputs,  3 outputs each  →   3^(n²)', size=34, color='blue'))
beat(p, '''दोनों finite और equal size के हैं, तो bijection exist करता है। और bijection, surjection भी है और injection भी. तो B और C सही, A और D गलत।''',
     T(3, 'equal finite sizes  ⇒  a bijection exists   (C) ✓', size=34, color='green'),
     T(4, 'a bijection is also onto  ⇒  a surjection exists   (B) ✓', size=34, color='green'),
     T(5, '(A) ✗ and (D) ✗   (a bijection is also an injection)', size=34, color='red'),
     *Ans(7, 'Answer: (B), (C)'),
     Stamp(1500, 120, 'MSQ', rot=-6))

# ---------------------------------------------------------------- PYQ 13
p = page('PYQ 13 · GATE 2016 Set 1, Q38 · 2 marks', 3, pyq='GATE 2016 Set 1, Q38')
img, n = QImg('CS-2016-S1-Q38.png', maxh=340)
beat(p, '''GATE 2016 set 1, दो marks. f, positive integers पर: n even हो तो f of n बराबर f of n by 2, और n odd हो तो f of n बराबर f of n plus 5. f ज़्यादा से ज़्यादा कितनी अलग values ले सकता है? Pause कीजिए।''', img)
beat(p, '''एक observation: दोनों steps में, number 5 से divisible है या नहीं, यह नहीं बदलता। 2 से divide करने पर नहीं बदलता, क्योंकि 2 और 5 co-prime हैं। और 5 जोड़ने पर भी नहीं बदलता।''',
     T(n, 'Key: both rules keep "divisible by 5" unchanged   (n/2: gcd(2, 5) = 1;   n + 5)', size=31, color='blue'))
beat(p, '''अब chain बनाइए। One से: six, three, eight, four, two, फिर वापस one. 5 से divisible न होने वाला हर number, इसी cycle में पहुँच जाता है, तो सबकी एक ही value. और 5 के multiples: fifteen, twenty, ten, five, ten, five. सब five पर. तो सिर्फ दो groups, maximum दो values.''',
     T(n + 1, 'not ÷5:   1 → 6 → 3 → 8 → 4 → 2 → 1    (e.g. 7 → 12 → 6 → 3 ...)   →  one value', size=30, color='green'),
     T(n + 2, '÷5:   15 → 20 → 10 → 5 → 10 → 5 ...   →  one value', size=30, color='green'),
     *Ans(n + 4, 'Answer: 2'),
     Stamp(1500, 120, '2 MARKS', rot=-6))
