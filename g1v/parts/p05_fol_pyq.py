# ===================================================================================== PART 5: FIRST-ORDER LOGIC PYQs
chapter(5, 'Part five. The nine first-order logic questions from GATE, 2016 to 2026. Same drill: pause, try, then watch.')

# ---------------------------------------------------------------- PYQ 9
qpage(9, 'GATE 2026 Set 2, Q11 · 1 mark', 'CS-2026-S2-Q11.png', '''GATE 2026, set 2. M of x, y means x knows y. Represent: there is a person who does not know anyone else, but is known by everyone else. All four options differ only in the quantifiers. Pause and try it.''', 5)
p = page('PYQ 9 · Solution', 5)
beat(p, '''Call the special person y. 'There is a person' means there exists y, and it must come first, because it's one fixed person for everybody.''',
     T(0, '"[r:There is] a person (y) ..."    →    ∃y  comes FIRST  (one fixed person)', size=33, color='blue'))
beat(p, '''Then 'everyone else' means for all x, with x not equal to y. Everyone else knows y: that's M of x, y. And y doesn't know them: not M of y, x.''',
     T(2, '"... known by [r:everyone else]"    →    ∀x ( x ≠ y → ... )', size=33, color='blue'),
     T(3, 'x knows y:  M(x, y)              y does not know x:  ¬M(y, x)', size=33, color='blue'))
beat(p, '''Put it together: there exists y, for all x, x not equal to y implies, M of x, y and not M of y, x. That's option A.''',
     *Ans(5, '∃y ∀x ( (x ≠ y) → ( M(x, y) ∧ ¬M(y, x) ) )      ⇒   Answer (A)'))
beat(p, '''Option B swaps the order to for all y, there exists x, so there's no single special person. Option C only needs one x, and even x equal to y makes it true. And option D says every person is special, which is impossible with two or more people.''',
     T(7, '(B)  ∀y∃x :  no single special person  ✗', size=31, color='red'),
     T(8, '(C)  ∃y∃x :  only one x needed (even x = y makes it true)  ✗', size=31, color='red'),
     T(9, '(D)  ∀y∀x :  EVERY person is special: impossible with 2 or more people  ✗', size=31, color='red'),
     Stamp(1500, 120, 'ORDER!', rot=-6))

# ---------------------------------------------------------------- PYQ 10
qpage(10, 'GATE 2025 Set 1, Q48 · 2 marks', 'CS-2025-S1-Q48.png', '''GATE 2025, set 1, two marks, multiple select. Which formulas correctly say: everyone has exactly one mother? Here, mother of y, x means y is the mother of x, and the second predicate means x and y are not equal. Pause, and check all four options.''', 5)
p = page('PYQ 10 · Solution', 5)
beat(p, '''Use the exactly-one pattern. For every x, there exists y who is the mother of x, and nobody else is a mother of x.''',
     T(0, 'Exactly one mother:   ∀x ∃y [ mother(y, x)  ∧  "nobody else is x\'s mother" ]', size=31, font='bold', color='black'))
beat(p, '''Option B: for all z, if z is not equal to y, then z is not the mother of x. That's exactly 'nobody else'. Correct. Option D: there is no z, different from y, who is a mother of x. The same meaning, written with 'there is no'. Also correct. These are the two forms from the exactly-one page.''',
     T(2, '(B)  ∀z ( noteq(z, y) → ¬mother(z, x) )   =  nobody else   ✓', size=31, color='green'),
     T(3, '(D)  ¬∃z ( noteq(z, y) ∧ mother(z, x) )   =  nobody else   ✓', size=31, color='green'))
beat(p, '''Option A is still true if x has two mothers. Wrong. Option C is always true, just take z equal to y, so it says nothing. Wrong. The answer is B and D.''',
     T(5, '(A)  ∃y∃z ( mother(y, x) ∧ ¬mother(z, x) ) :  allows two mothers  ✗', size=30, color='red'),
     T(6, '(C)  mother(y, x) → ∃z ( mother(z, x) ∧ z = y ) :  always true, says nothing  ✗', size=30, color='red'),
     *Ans(8, 'Answer: (B) and (D)'),
     Stamp(1500, 120, '2 MARKS', rot=-6))

# ---------------------------------------------------------------- PYQ 11
qpage(11, 'GATE 2023, Q26 · 1 mark', 'CS-2023-Q26.png', '''GATE 2023. Geetha's conjecture: for all x, P of x implies, there exists y, Q of x, y. Which of the four options would imply it? Pause and try it.''', 5)
p = page('PYQ 11 · Solution', 5)
beat(p, '''In words, Geetha says: every x with property P has at least one partner y with Q of x, y. An option implies this if, whenever the option is true, the claim is true for every x.''',
     T(0, 'Claim:  EVERY x with P(x) has SOME y with Q(x, y)', size=34, font='bold', color='black'))
beat(p, '''Option B: Q is true for every pair. Then for any x, any y works, so the claim holds. B implies it. Option C: there's one y that works for every x with P. Then each such x has a partner: that same y. C implies it too. This is the order rule: there exists y, for all x, is stronger than for all x, there exists y.''',
     T(2, '(B)  ∀x∀y Q(x, y) :  any y works for every x   ✓', size=32, color='green'),
     T(3, '(C)  ∃y∀x ( P(x) → Q(x, y) ) :  ONE y works for all x   ⇒  claim   ✓', size=32, color='green'),
     T(4, '(∃y∀x is stronger than ∀x∃y)', size=29, color='grey'))
beat(p, '''Options A and D both start with there exists x. They only talk about one x, so they can't guarantee the claim for every x. The answer is B and C.''',
     T(6, '(A), (D)  ∃x ... :  only about ONE x, nothing about the others   ✗', size=32, color='red'),
     *Ans(8, 'Answer: (B) and (C)'),
     Stamp(1500, 120, 'MSQ', rot=-6))

# ---------------------------------------------------------------- PYQ 12
p = page('PYQ 12 · GATE 2017 Set 1, Q12 · 1 mark', 5, pyq='GATE 2017 Set 1, Q12')
img, n = QImg('CS-2017-S1-Q12.png', maxh=410)
beat(p, '''GATE 2017, set 1. F is: for all x, there exists y, R of x, y. Which of the four sentences does F imply? Pause and try it.''', img)
beat(p, '''F says every x has some partner y. Statement one: take any x. It has a partner, so some pair exists. Implied. Statement two swaps to there exists y, for all x: one y for everyone. That's stronger than F, so it's not implied.''',
     T(n, 'I:  some pair exists  ✓              II:  ∃y∀x is STRONGER than F  ✗', size=31, color='blue'))
beat(p, '''Statement three says every y is a partner of someone. F says nothing about that. Not implied. Statement four: push the not inside. Not there exists x becomes for all x, not. And not for all y, not R, becomes there exists y, R. That's exactly F. Implied. The answer is one and four.''',
     T(n + 1, 'III:  every y is somebody\'s partner: F does not say this  ✗', size=31, color='blue'),
     T(n + 2, 'IV:  ¬∃x∀y¬R(x, y)  ≡  ∀x¬∀y¬R(x, y)  ≡  ∀x∃y R(x, y)  =  F   ✓', size=31, color='blue'),
     *Ans(n + 4, 'Answer (B): I and IV only'),
     Stamp(1500, 120, '1 MARK', rot=-6))

# ---------------------------------------------------------------- PYQ 13
p = page('PYQ 13 · GATE 2016 Set 2, Q37 · 2 marks', 5, pyq='GATE 2016 Set 2, Q37')
img, n = QImg('CS-2016-S2-Q37.png', maxh=300)
beat(p, '''GATE 2016, set 2, two marks. Which of these four formulas is not valid? Pause and try it.''', img)
beat(p, '''D should ring a bell: it's the reverse of a one-way rule. Counterexample: domain one and two, p true only for one, q true only for two. Every x has p or q, but not all have p, and not all have q. D is not valid.''',
     T(n, '(D)  ∀x(p ∨ q)  ⇒  ∀x p ∨ ∀x q :  the REVERSE of a one-way rule!', size=32, font='bold', color='red'),
     T(n + 1, 'domain {1, 2}:   p(1) = T, p(2) = F;     q(1) = F, q(2) = T', size=31, color='blue'),
     T(n + 2, 'every x has p or q ✓     but not all p, not all q   ⇒   T → F = F', size=31, color='blue'))
beat(p, '''The others are valid: A by the implication law, B by 'there exists likes or', and C is the safe direction. The answer is D.''',
     T(n + 4, '(A)  ∀p → ∀q ≡ ¬∀p ∨ ∀q ≡ ∃¬p ∨ ∀q  ✓    (B)  ∃ likes ∨  ✓    (C)  safe direction  ✓', size=28, color='green'),
     *Ans(n + 6, 'Answer (D)'),
     Stamp(1500, 120, 'COUNTEREXAMPLE', rot=-6))

# ---------------------------------------------------------------- PYQ 14
p = page('PYQ 14 · GATE 2020, Q49 · 2 marks', 5, pyq='GATE 2020, Q49')
img, n = QImg('CS-2020-Q49.png', maxh=340)
beat(p, '''GATE 2020, two marks. W has no free x. Which of these four is not logically valid? Pause and try it.''', img)
beat(p, '''A and B are the safe no-x rules. For C and D, remember the flip: when x is on the left of the arrow, the quantifier flips. For all x, p implies W, is really there exists x p, implies W. So C, which keeps for all, is wrong. And D, which flips there exists into for all, is correct.''',
     T(n, '(A), (B):  the safe no-x rules  ✓', size=31, color='green'),
     T(n + 1, '∀x (p(x) → W)  ≡  [r:∃x] p(x) → W      so (C) is NOT valid  ✗', size=31, font='bold', color='black'),
     T(n + 2, '∃x (p(x) → W)  ≡  ∀x p(x) → W      so (D) is valid  ✓', size=31, color='green'))
beat(p, '''Check C: W false, p true for one element only. The left side is false, but the right side is false implies false, which is true. The answer is C.''',
     T(n + 3, 'check: W = F, p(1) = T, p(2) = F :   left = F  (x = 1 gives T → F),   right = F → F = T', size=28, color='blue'),
     *Ans(n + 5, 'Answer (C)'),
     Stamp(1500, 120, 'FLIP!', rot=-6))

# ---------------------------------------------------------------- PYQ 15
qpage(15, 'GATE 2025 Set 2, Q15 · 1 mark', 'CS-2025-S2-Q15.png', '''GATE 2025, set 2. P of x is any predicate over the natural numbers. Which one statement is true? Pause and try it.''', 5)
p = page('PYQ 15 · Solution', 5)
beat(p, '''This is the principle of mathematical induction, written in logic. If P of zero is true, and each P of x passes the truth on to P of x plus one, then the truth flows like falling dominoes: zero, one, two, three, all the way up. So P is true for every natural number. Option A is exactly induction.''',
     T(0, '(A)   P(0) ∧ ∀x [ P(x) → P(x + 1) ]   →   ∀x P(x)', size=34, font='bold', color='black'),
     *Flow(180, L(1) + 10, ['P(0)', 'P(1)', 'P(2)', 'P(3)', 'P(4)', '...'], w=170, h=64, gap=70, color='green', size=32, fill='green'),
     T(4, 'start ✓   +   each step passes the truth forward   ⇒   TRUE for ALL x  ✓  (induction)', size=31, color='green'))
beat(p, '''Option B passes the truth backwards, from x to x minus one. Starting at zero, it can't go anywhere: zero is the bottom. Counterexample: P of x is 'x is at most five'. It's true at zero and it passes truth downward, but it's false at six.''',
     T(6, '(B)  P(0)  and  P(x) → P(x − 1) :  truth flows DOWN from 0, nowhere to go  ✗', size=30, color='red'),
     T(7, 'counterexample:  P(x) = "x ≤ 5"   →   both premises true, but P(6) is false', size=29, color='red'))
beat(p, '''Options C and D start at one thousand. Going down, as in C, you get every number up to one thousand, but nothing above it. Going up, as in D, you get one thousand and everything above, but you miss zero to nine hundred ninety-nine. The answer is A.''',
     T(9, '(C)  from 1000 going down: only 0 to 1000  ✗       (D)  from 1000 going up: misses 0 to 999  ✗', size=28, color='red'),
     *Ans(11, 'Answer (A)'),
     Stamp(1500, 120, 'INDUCTION', rot=-6))

# ---------------------------------------------------------------- PYQ 16
p = page('PYQ 16 · GATE 2019, Q45 · 2 marks', 5, pyq='GATE 2019, Q45')
img, n = QImg('CS-2019-Q45.png', maxh=400)
beat(p, '''GATE 2019, two marks. The bar symbol means divides. Which of the three sets satisfy this formula phi? Pause and try it.''', img)
beat(p, '''First, read it in plain words. 'Every z that divides x is x or one' means x has no divisors other than itself and one. In other words, x is prime, or x is one. The same pattern for w. So phi says: for every prime x, there's a bigger prime w. There is no largest prime.''',
     T(n, '"every divisor z of x is x or 1"   =   x is PRIME  (or x = 1)', size=33, color='blue'),
     T(n + 1, 'φ  =  "for every prime x, there is a BIGGER prime w"   (no largest prime)', size=33, font='bold', color='black'))
p = page('PYQ 16 · Solution', 5)
beat(p, '''Set one: the numbers one to a hundred. The largest prime here is ninety-seven. Is there a bigger prime in the set? Ninety-eight, ninety-nine and a hundred are all composite. No. So set one fails.''',
     T(0, 'S1 = {1, ..., 100}:   97 is prime;  98, 99, 100 are not   ⇒   no bigger prime  ✗', size=31, color='blue'))
beat(p, '''Set two: all positive integers. There are infinitely many primes, as Euclid proved, so every prime has a bigger one. Set two satisfies phi.''',
     T(2, 'S2 = positive integers:  infinitely many primes (Euclid)   ⇒   always a bigger one  ✓', size=31, color='blue'))
beat(p, '''Set three: all integers. Now minus one divides every integer, so the test 'only divisors are x and one' fails, the if-part is false, and the implication is true. The official key counts set three as satisfying phi. The answer is S2 and S3: option C. Strictly, x equal to minus one is an edge case, which the key ignores.''',
     T(4, 'S3 = all integers:   −1 divides EVERY integer   ⇒   "only divisors are x and 1" fails', size=31, color='blue'),
     T(5, 'if-part FALSE  ⇒  implication TRUE (vacuous)   ⇒   official key: S3 satisfies φ  ✓', size=31, color='blue'),
     *Ans(7, 'Answer (C): S2 and S3'),
     T(9, '(x = −1 is an edge case; the official key ignores it)', size=27, color='grey'))
beat(p, '''The lesson: in a finite set, a statement like 'there's always a bigger one' must fail at the top. Look at the largest element first.''',
     T(11, 'Finite set + "always a bigger one"   ⇒   fails at the largest element.', size=32, color='green'),
     Stamp(1500, 120, '2 MARKS', rot=-6))

# ---------------------------------------------------------------- PYQ 17
p = page('PYQ 17 · GATE 2018, Q38 · 2 marks', 5, pyq='GATE 2018, Q38')
img, n = QImg('CS-2018-Q38.png', maxh=560)
beat(p, '''The last one, GATE 2018, two marks, the toughest. Phi is: there exist s, t, u, for all v, w, x, y, psi, with no function symbols. Phi has a model with seven elements. Which statement is necessarily true? Pause and try it.''', img)
beat(p, '''A model is just a domain, plus a meaning for each predicate, that makes phi true. So the question is: what sizes of domain can make phi true?''',
     T(n, 'model  =  a domain + meanings of the predicates that make φ TRUE', size=33, color='blue'))
p = page('PYQ 17 · Solution', 5)
DOTS = [(330, 330), (470, 300), (610, 340), (380, 450), (530, 470), (680, 440), (760, 330)]
beat(p, '''Take the seven-element model. Phi starts with there exist s, t, u, so three of its elements act as s, t and u. Now throw away everything else, and keep only those three elements. Or fewer, if some of them are the same.''',
     Ell(220, 240, 660, 300, None, 'black'),
     *[Node(pt, nm, 'red' if nm in 'stu' else 'grey', r=30, size=26, fill='pink' if nm in 'stu' else None) for pt, nm in zip(DOTS, ['s', '·', 't', '·', 'u', '·', '·'])],
     T(0, '7 elements', x=440, y=580, size=30, color='grey'),
     Arr(900, 390, 1080, 390, 'black', 'keep s, t, u', ly=-20),
     Ell(1100, 290, 430, 200, None, 'red'),
     *[Node(pt, nm, 'red', r=30, size=26, fill='pink') for pt, nm in zip([(1200, 390), (1315, 360), (1430, 400)], 's t u'.split())],
     T(0, '≤ 3 elements', x=1220, y=540, size=30, color='red'))
beat(p, '''Is phi still true here? The for-all part held for every choice from the seven elements, so it holds for choices from the smaller set. And with no function symbols, nothing points outside it.''',
     T(8, '∀ part: ψ held for ALL choices from the 7 elements  ⇒  still holds for choices from {s, t, u}', size=28, color='blue'),
     T(9, 'no function symbols   ⇒   nothing can point outside the small set', size=31, color='blue'))
beat(p, '''So phi always has a model with at most three elements. Option A is necessarily true, and option B is false. C and D aren't necessary: if psi is always true, phi has models of every size, including more than seven. The answer is A.''',
     *Ans(11, 'Answer (A): a model of size ≤ 3 always exists'),
     T(13, '(C), (D)  ✗ :  if ψ is always true, φ has models of EVERY size', size=31, color='red'))
beat(p, '''Remember the idea: for-all statements stay true when you shrink the domain, as long as you keep the witnesses of the there-exists part.''',
     T(14, '∀ statements survive shrinking the domain (keep the ∃ witnesses).', size=32, color='green'),
     Stamp(1500, 120, 'TOUGHEST', rot=-6))
