# ===================================================================================== PART 1: GROUPS
chapter(1, 'Part one: groups. आठ PYQs, और ज़्यादातर बस definitions check करने से solve हो जाते हैं।')

p = page('Algebraic Structures: The Ladder', 1)
beat(p, '''Set S पर एक binary operation, दो elements लेकर एक element देता है, जैसे integers पर plus. Closure का मतलब है: result भी S के अंदर ही रहे।''',
     T(0, 'Binary operation ∗ on a set S:  takes a, b  →  gives a ∗ b', size=34, font='bold', color='black'),
     T(1, 'Closure:  a ∗ b is again in S   (e.g. integer + integer = integer)', size=32, color='blue'))
beat(p, '''अब एक सीढ़ी सोचिए। हर step पर एक rule जुड़ता है। सिर्फ closure हो, तो algebraic structure. Associative भी हो, तो semigroup. Identity भी हो, तो monoid. हर element का inverse भी हो, तो group. और commutative भी हो, तो abelian group.''',
     *Flow(180, L(3) - 22, ['Closure', '+ Associative', '+ Identity', '+ Inverse', '+ Commutative'], w=272, h=70, gap=50, color='blue', size=27, fill='sky'),
     *[T(5, s, x=180 + i * 322 + 136 - len(s) * 7, size=29, font='bold', color='red') for i, s in enumerate(['algebraic str.', 'semigroup', 'monoid', 'group', 'abelian group'])])
beat(p, '''Rules का मतलब: associative, यानी brackets कहीं भी लगाओ, answer same. Identity e, जो किसी के साथ जुड़कर उसे बदलता नहीं। और a का inverse, वो element जो a के साथ मिलकर identity देता है। Commutative, यानी order बदलने से फ़र्क नहीं पड़ता।''',
     T(7, 'Associative:   (a ∗ b) ∗ c  =  a ∗ (b ∗ c)', size=32, color='blue'),
     T(8, 'Identity e:   a ∗ e  =  e ∗ a  =  a', size=32, color='blue'),
     T(9, 'Inverse of a:   some b with   a ∗ b  =  b ∗ a  =  e', size=32, color='blue'),
     T(10, 'Commutative:   a ∗ b  =  b ∗ a', size=32, color='blue'),
     T(12, 'Each rung = the one before + ONE more rule.', size=34, font='bold', color='green'),
     Stamp(1500, 120, 'LADDER', rot=-6))

p = page('Which Rung? Examples, and the Distributive Law', 1)
beat(p, '''कुछ examples. Positive integers plus के साथ: semigroup, क्योंकि zero नहीं है, तो identity नहीं। Zero वाले natural numbers: monoid, identity zero, लेकिन one का inverse minus one, जो set में नहीं। Integers plus: abelian group. Integers minus: associative भी नहीं। और matrices multiplication: monoid, लेकिन commutative नहीं।''',
     Tab(180, 208, [560, 560], 54, [['Structure', 'Highest rung'],
         ['positive integers {1, 2, ...}, +', 'semigroup  (no 0, so no identity)'],
         ['ℕ = {0, 1, 2, ...}, +', 'monoid  (1 has no inverse −1)'],
         ['ℤ, +', 'abelian group'],
         ['ℤ, −', 'not even associative'],
         ['n × n matrices, ×', 'monoid, NOT commutative']],
         color='blue', size=29, fills={(0, 0): 'sky', (0, 1): 'sky'}))
beat(p, '''दो operations हों, तो distributive law. Times, plus के ऊपर distribute होता है: a into b plus c, बराबर a b plus a c. लेकिन plus, times के ऊपर नहीं: a plus b c, बराबर नहीं a plus b, into a plus c.''',
     T(8, 'Distributive (∘ over ∗):   a ∘ (b ∗ c)  =  (a ∘ b) ∗ (a ∘ c)', size=32, font='bold', color='black'),
     T(9, '× over + :   a(b + c) = ab + ac   ✓', size=32, color='green'),
     T(10, '+ over × :   a + bc  ≠  (a + b)(a + c)   ✗', size=32, color='red'))
beat(p, '''Law check करने का तरीका: दोनों sides को expand करो। Same आए तो law holds. नहीं तो एक छोटा counterexample काफी है।''',
     T(12, 'To test a law: expand both sides. Different? One small counterexample kills it.', size=31, font='bold', color='green'),
     Stamp(1500, 120, 'EXAMPLES', rot=-6))

# ---------------------------------------------------------------- PYQ 1
qpage(1, 'GATE 2025 Set 1, Q49 · 2 marks', 'CS-2025-S1-Q49.png', '''पहला PYQ, GATE 2025 set 1, दो marks. A, non-negative integers. F, A से A तक के सारे functions. दो functions का operation: हर n पर उनकी values जोड़ दो। यह abelian group है, abelian monoid, non-abelian group, या non-abelian monoid? Pause कीजिए।''', 1, maxh=640)
p = page('PYQ 1 · Solution', 1)
beat(p, '''सीढ़ी चढ़िए। Closure: दो non-negative numbers का sum भी non-negative. Associative: normal addition है, तो हाँ। Identity: zero function, जो हर n पर zero दे। तो monoid तक पहुँच गए।''',
     T(0, 'Closure:  f₁(n) + f₂(n) ≥ 0   ✓        Associative: ordinary +   ✓', size=31, color='green'),
     T(1, 'Identity:  z(n) = 0 for all n,   since f(n) + 0 = f(n)   ✓    →  a MONOID', size=31, color='green'))
beat(p, '''Inverse? Function f लो, जो हर जगह one दे। उसका inverse हर जगह minus one देगा, लेकिन minus one, A में नहीं है। तो group नहीं।''',
     T(3, 'Inverse?  f(n) = 1 needs g(n) = −1,  but −1 is not in A   ✗   →  NOT a group', size=31, color='red'))
beat(p, '''Commutative: f1 plus f2, बराबर f2 plus f1. हाँ। तो यह abelian monoid है। Answer सिर्फ B.''',
     T(5, 'Commutative:  f₁ + f₂ = f₂ + f₁   ✓   →  ABELIAN monoid', size=31, color='green'),
     *Ans(7, 'Answer: (B) only'),
     Stamp(1500, 120, '2 MARKS', rot=-6))

# ---------------------------------------------------------------- PYQ 2
qpage(2, 'GATE 2024 Set 1, Q52 · 2 marks', 'CS-2024-S1-Q52.png', '''GATE 2024 set 1, दो marks. Positive integers पर दो operators: diamond, a diamond b बराबर a plus 2 b, और box, a box b बराबर a b. Options: diamond associative है? Box associative है? Diamond, box के ऊपर distributive है? Box, diamond के ऊपर distributive है? Pause कीजिए।''', 1, maxh=600)
p = page('PYQ 2 · Solution', 1)
beat(p, '''Diamond associative? Left side: a plus 2b, फिर उसमें plus 2c, यानी a plus 2b plus 2c. Right side: a plus 2 into b plus 2c, यानी a plus 2b plus 4c. अलग हैं। A गलत। Box सिर्फ multiplication है, associative है। B सही।''',
     T(0, '(A)  (a ◇ b) ◇ c = a + 2b + 2c      a ◇ (b ◇ c) = a + 2b + 4c      ✗', size=31, color='red'),
     T(1, '(B)  □ is ordinary ×, which is associative   ✓', size=31, color='green'))
beat(p, '''C: a diamond, b box c, बराबर a plus 2 b c. दूसरी side: a plus 2b, into a plus 2c. Expand करो तो a square वाले terms आते हैं, अलग है। C गलत।''',
     T(3, '(C)  a ◇ (b □ c) = a + 2bc        (a ◇ b) □ (a ◇ c) = (a + 2b)(a + 2c)      ✗', size=31, color='red'))
beat(p, '''D: a box, b diamond c, बराबर a into b plus 2c, यानी a b plus 2 a c. दूसरी side: a b diamond a c, बराबर a b plus 2 a c. Same! D सही। Answer: B और D.''',
     T(5, '(D)  a □ (b ◇ c) = a(b + 2c) = ab + 2ac', size=31, color='blue'),
     T(6, '      (a □ b) ◇ (a □ c) = ab + 2ac      same   ✓', size=31, color='green'),
     *Ans(8, 'Answer: (B), (D)'),
     Stamp(1500, 120, 'EXPAND', rot=-6))

p = page('Useful Group Facts', 1)
beat(p, '''Group के कुछ facts जो बहुत काम आते हैं। Identity सिर्फ एक होती है, और हर element का inverse भी सिर्फ एक। Cancellation चलता है: a b बराबर a c हो, तो b बराबर c.''',
     T(0, 'In a group:', size=34, font='bold', color='black'),
     *Bul(1, 'the identity is unique;  each element has exactly ONE inverse', size=32),
     *Bul(2, 'cancellation:   ab = ac  ⇒  b = c        ba = ca  ⇒  b = c', size=32))
beat(p, '''और a b का inverse, b inverse a inverse होता है, order उल्टा। जैसे पहले socks पहनते हो फिर shoes, और उतारते समय पहले shoes फिर socks.''',
     T(4, '(ab)⁻¹  =  b⁻¹ a⁻¹        (socks then shoes;  off: shoes then socks)', size=33, font='bold', color='red'))
beat(p, '''Sets पर एक important group: symmetric difference, A delta B, यानी जो exactly एक set में हो। इसकी identity empty set है, क्योंकि A delta empty बराबर A. और A delta A बराबर empty, तो हर set अपना खुद का inverse है।''',
     T(6, 'Symmetric difference:   A Δ B = (A − B) ∪ (B − A)   = in EXACTLY one of them', size=31, color='blue'),
     T(7, 'A Δ ∅ = A   →  identity is ∅          A Δ A = ∅   →  every A is its own inverse', size=31, color='blue'),
     Stamp(1500, 120, 'FACTS', rot=-6))

# ---------------------------------------------------------------- PYQ 3
qpage(3, 'GATE 2023, Q51 · 2 marks', 'CS-2023-Q51.png', '''GATE 2023, दो marks. X का power set, और उस पर symmetric difference operation. H group है? हर element का inverse है लेकिन group नहीं? Inverse complement है? या inverse A खुद है? Pause कीजिए।''', 1, maxh=640)
p = page('PYQ 3 · Solution', 1)
beat(p, '''Rules check कीजिए। Closure: A delta B भी X का subset है। Associative: कोई element result में तभी आता है, जब वह odd number of sets में हो, तो brackets से फ़र्क नहीं पड़ता।''',
     T(0, 'Closure:  A Δ B ⊆ X   ✓', size=32, color='green'),
     T(1, 'Associative:  x is in the result  ⟺  x is in an ODD number of the sets   ✓', size=32, color='green'))
beat(p, '''Identity empty set, और हर A का inverse A खुद, क्योंकि A delta A बराबर empty. तो H group है, A सही, D सही। B गलत, क्योंकि group है। C गलत: A delta A complement, पूरा X देता है, empty नहीं। Answer: A और D.''',
     T(3, 'Identity ∅   ✓        inverse of A is A   (A Δ A = ∅)   ✓    →  a group   (A) ✓   (D) ✓', size=30, color='green'),
     T(4, "(B) ✗  it IS a group        (C) ✗  A Δ A′ = X,  not ∅", size=30, color='red'),
     *Ans(6, 'Answer: (A), (D)'),
     Stamp(1500, 120, '2 MARKS', rot=-6))

p = page('Zₙ, Order of an Element, Self-Inverse Elements', 1)
beat(p, '''Z n: zero से n minus one तक के numbers, plus mod n के साथ। Identity zero, और x का inverse, n minus x. जैसे Z 5 में, 2 का inverse 3, क्योंकि 2 plus 3 बराबर 5, यानी zero.''',
     T(0, 'Zₙ = {0, 1, ..., n−1}  with  + mod n', size=34, font='bold', color='black'),
     T(1, 'identity 0;   inverse of x is  n − x        e.g. in Z₅:  2 + 3 = 5 ≡ 0', size=32, color='blue'))
beat(p, '''Element a का order: वो सबसे छोटा k, जिससे a को k बार combine करने पर identity मिले। जैसे Z 6 में, 2 का order 3: 2, 4, 6 यानी zero.''',
     T(3, 'Order of a = smallest k ≥ 1 with  aᵏ = e    (in Zₙ:  k·a ≡ 0)', size=32, color='blue'),
     T(4, 'e.g. in Z₆:  2, 4, 6 ≡ 0   →   order of 2 is 3', size=32, color='blue'))
beat(p, '''Self-inverse element: जो अपना inverse खुद हो, यानी a square बराबर identity. Z n में इसका मतलब 2x, mod n zero. n odd हो तो सिर्फ zero. n even हो तो zero और n by 2.''',
     T(6, 'Self-inverse:  a = a⁻¹   ⟺   a² = e       in Zₙ:   2x ≡ 0 (mod n)', size=32, font='bold', color='black'),
     T(7, 'n odd → only 0          n even → 0 and n/2', size=32, color='red'))
beat(p, '''और product group, G cross H: pairs, और operation हर position पर अलग से। Size, mod G गुणा mod H. कोई pair self-inverse तभी है, जब हर part self-inverse हो।''',
     T(9, 'G × H: pairs (g, h), operation done in each part separately;   |G × H| = |G|·|H|', size=31, color='blue'),
     T(10, '(g, h) is self-inverse  ⟺  g and h both are   →  multiply the counts', size=31, color='green'),
     Stamp(1500, 120, 'Z n', rot=-6))

# ---------------------------------------------------------------- PYQ 4
p, n = qinline(4, 'GATE 2024 Set 2, Q63 · 2 marks', 'CS-2024-S2-Q63.png', '''GATE 2024 set 2, दो marks. Z 2 cross Z 3 cross Z 4 में, कितने elements अपना खुद का inverse हैं? Pause कीजिए।''', 1, maxh=170)
beat(p, '''हर part अलग से। Z 2, even है: zero और one, दो choices. Z 3, odd है: सिर्फ zero, एक choice. Z 4, even है: zero और two, दो choices. Multiply: 2 into 1 into 2, चार।''',
     T(n, 'Z₂:  2x ≡ 0 (mod 2)  →  x = 0, 1      (2)', size=32, color='blue'),
     T(n + 1, 'Z₃:  2x ≡ 0 (mod 3)  →  x = 0         (1)', size=32, color='blue'),
     T(n + 2, 'Z₄:  2x ≡ 0 (mod 4)  →  x = 0, 2      (2)', size=32, color='blue'),
     T(n + 3, '2 × 1 × 2 = 4:   (0,0,0)  (1,0,0)  (0,0,2)  (1,0,2)', size=32, font='bold', color='green'),
     *Ans(n + 5, 'Answer: 4'),
     Stamp(1500, 120, 'NAT', rot=-6))

p = page('Abelian Shortcuts', 1)
beat(p, '''Group abelian है या नहीं, इसके shortcuts. पहला: अगर हर x का square identity है, तो group abelian. क्योंकि हर element अपना inverse है, तो x y बराबर x y का inverse, बराबर y inverse x inverse, बराबर y x.''',
     T(0, '1.  x² = e for every x   ⇒   abelian', size=34, font='bold', color='black'),
     T(1, '     xy = (xy)⁻¹ = y⁻¹x⁻¹ = yx', size=32, color='blue'))
beat(p, '''दूसरा: अगर x y का square, बराबर x square y square, तो भी abelian. x y x y बराबर x x y y. Left से x cancel, right से y cancel, बचता है y x बराबर x y.''',
     T(3, '2.  (xy)² = x²y² for all x, y   ⇒   abelian', size=34, font='bold', color='black'),
     T(4, '     xyxy = xxyy   →  cancel x on the left, y on the right   →   yx = xy', size=32, color='blue'))
beat(p, '''तीसरा: order 1 से 5 तक के सारे groups abelian हैं। सबसे छोटा non-abelian group order 6 का है: तीन चीज़ों की सारी arrangements, S 3. चौथा: abelian group का हर subgroup भी abelian, क्योंकि वही operation है।''',
     T(6, '3.  every group of order 1, 2, 3, 4, 5 is abelian;  smallest non-abelian: S₃ (order 6)', size=31, font='bold', color='black'),
     T(7, '4.  a subgroup of an abelian group is abelian   (same operation)', size=31, font='bold', color='black'),
     Stamp(1500, 120, 'SHORTCUTS', rot=-6))

# ---------------------------------------------------------------- PYQ 5
qpage(5, 'GATE 2022, Q27 · 1 mark', 'CS-2022-Q27.png', '''GATE 2022. Group G के लिए कौन से statements सही हैं? A: x y का square, x square y square हो, तो commutative. B: हर x square, identity हो, तो commutative. C: order 2 हो, तो commutative. D: G commutative हो, तब भी subgroup commutative न हो। Pause कीजिए।''', 1, maxh=620)
p = page('PYQ 5 · Solution', 1)
beat(p, '''A, shortcut नंबर दो: सही। B, shortcut नंबर एक: सही। C, order 2, यानी 5 से छोटा, तो abelian: सही। D गलत, क्योंकि abelian group का subgroup भी abelian होता है। Answer: A, B, C.''',
     T(0, '(A)  shortcut 2   ✓', size=33, color='green'),
     T(1, '(B)  shortcut 1   ✓', size=33, color='green'),
     T(2, '(C)  order 2 ≤ 5   ⇒   abelian   ✓', size=33, color='green'),
     T(3, '(D)  a subgroup of a commutative group is commutative   ✗', size=33, color='red'),
     *Ans(5, 'Answer: (A), (B), (C)'),
     Stamp(1500, 120, '1 MARK', rot=-6))

p = page("Subgroups and Lagrange's Theorem", 1)
beat(p, '''Subgroup: group का ऐसा subset, जो उसी operation के साथ खुद भी group हो। अब सबसे important theorem, Lagrange: finite group में, हर subgroup का size, group के size को divide करता है।''',
     T(0, 'Subgroup H of G:  a subset that is a group under the same operation', size=33, color='blue'),
     Box(180, L(2) - 46, 1540, 140, None, 'red', fill='pink'),
     T(2, "Lagrange:   |H| divides |G|", x=210, size=40, font='bold', color='red'),
     T(3, 'and the order of every element divides |G|', x=210, size=32, color='black'))
beat(p, '''तो possible subgroup sizes, बस |G| के divisors हैं। जैसे order 12: एक, दो, तीन, चार, छह, बारह। ध्यान रहे, यह सिर्फ possible sizes हैं। हर divisor का subgroup होना ज़रूरी नहीं।''',
     T(5, 'possible subgroup sizes = divisors of |G|     e.g. |G| = 12:  1, 2, 3, 4, 6, 12', size=31, color='blue'),
     T(6, 'Trap: a divisor need NOT give a subgroup in every group', size=31, color='red'))
beat(p, '''Cyclic group: एक element g से पूरा group बनता है: e, g, g square, ऐसे। Z n cyclic है, one से generate होता है। और prime order का हर group cyclic है, क्योंकि कोई भी non-identity element का order prime को divide करेगा, तो वह p ही होगा।''',
     T(8, 'Cyclic:  G = {e, g, g², ...} for one g        Zₙ is cyclic (generated by 1)', size=31, color='blue'),
     T(9, '|G| = p prime   ⇒   G is cyclic   (and so abelian)', size=33, font='bold', color='green'))
beat(p, '''और Cauchy का theorem: अगर कोई prime p, group के size को divide करता है, तो order p का element, यानी order p का subgroup, ज़रूर होता है। Cyclic group Z n में तो हर divisor का subgroup होता है।''',
     T(11, 'Cauchy:  prime p divides |G|   ⇒   G has a subgroup of size p', size=31, color='blue'),
     T(12, 'Zₙ has a subgroup for EVERY divisor of n', size=31, color='blue'),
     Stamp(1500, 120, 'LAGRANGE', rot=-6))

# ---------------------------------------------------------------- PYQ 6
qpage(6, 'GATE 2021 Set 1, Q44 · 2 marks', 'CS-2021-S1-Q44.png', '''GATE 2021 set 1, दो marks. G order 6 का group है, और H उसका subgroup, जिसका size 1 से बड़ा और 6 से छोटा है। G और H cyclic हैं या नहीं? Pause कीजिए।''', 1, maxh=620)
p = page('PYQ 6 · Solution', 1)
beat(p, '''Lagrange से mod H, 6 को divide करेगा, और 1 और 6 के बीच है, तो 2 या 3. दोनों prime हैं, और prime order का group हमेशा cyclic. तो H हमेशा cyclic.''',
     T(0, 'Lagrange:  |H| divides 6,   1 < |H| < 6   ⇒   |H| = 2 or 3', size=33, color='blue'),
     T(1, '2 and 3 are prime   ⇒   H is ALWAYS cyclic', size=33, color='green'))
beat(p, '''G? Order 6 के दो groups हैं: Z 6, जो cyclic है, और S 3, जो abelian भी नहीं, तो cyclic भी नहीं। तो G cyclic हो भी सकता है, नहीं भी। Answer B: G may not be cyclic, but H is always cyclic.''',
     T(3, 'Order 6:   Z₆ (cyclic)   or   S₃ (not even abelian)   ⇒   G may not be cyclic', size=32, color='red'),
     *Ans(5, 'Answer (B): G may not be cyclic, H always is'),
     Stamp(1500, 120, '2 MARKS', rot=-6))

# ---------------------------------------------------------------- PYQ 7
p, n = qinline(7, 'GATE 2020, Q28 · 1 mark', 'CS-2020-Q28.png', '''GATE 2020. 35 elements वाला group. G के अलावा, सबसे बड़ा subgroup कितना बड़ा हो सकता है? Pause कीजिए।''', 1, maxh=110)
beat(p, '''35 के divisors: 1, 5, 7, 35. G को छोड़ दें, तो सबसे बड़ा 7. और 7 prime है, जो 35 को divide करता है, तो Cauchy से size 7 का subgroup सच में है। Answer 7.''',
     T(n, 'Divisors of 35:   1, 5, 7, 35   →   largest proper:  7', size=34, color='blue'),
     T(n + 1, '7 is prime and divides 35   ⇒   a subgroup of size 7 exists  (Cauchy)', size=32, color='green'),
     *Ans(n + 3, 'Answer: 7'),
     Stamp(1500, 120, 'NAT', rot=-6))

# ---------------------------------------------------------------- PYQ 8
p, n = qinline(8, 'GATE 2018, Q29 · 1 mark', 'CS-2018-Q29.png', '''GATE 2018. 84 elements वाले group का सबसे बड़ा possible proper subgroup? Pause कीजिए।''', 1, maxh=110)
beat(p, '''Shortcut: सबसे बड़ा proper divisor, बराबर n by उसका सबसे छोटा prime factor. 84 का सबसे छोटा prime 2, तो 42. और cyclic group Z 84 में size 42 का subgroup है, even numbers वाला। Answer 42.''',
     T(n, 'largest proper divisor of n  =  n / (smallest prime factor)', size=33, font='bold', color='black'),
     T(n + 1, '84 / 2 = 42;   in Z₈₄ the even numbers form a subgroup of size 42', size=32, color='green'),
     *Ans(n + 3, 'Answer: 42'),
     Stamp(1500, 120, 'NAT', rot=-6))
