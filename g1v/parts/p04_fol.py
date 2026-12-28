# ===================================================================================== PART 4: FIRST-ORDER LOGIC
chapter(4, 'Part four. First-order logic, also called predicate logic: statements about all things, or some things.')

p = page('Predicates and Quantifiers', 4)
beat(p, '''All students are smart. Ravi is a student. So Ravi is smart. Obviously correct, but plain p, q and r can't show why. First-order logic can, with predicates and quantifiers.''',
     T(0, '"All students are smart.  Ravi is a student.  So Ravi is smart."', size=34, font='bold', color='black'),
     T(1, 'p, q, r cannot show WHY this is correct   →   first-order logic', size=33, color='blue'))
beat(p, '''A predicate is a statement with a variable, like S of x: x is a student. It becomes true or false once x is chosen from a set called the domain.''',
     T(3, 'Predicate:   S(x) = "x is a student"    → TRUE or FALSE once x is given', size=33, color='blue'),
     T(4, 'Domain (universe): the set the values of x come from', size=33, color='blue'))
beat(p, '''Then there are two quantifiers. For all x, P of x, written with an upside-down A, means P is true for every x in the domain. There exists x, P of x, written with a backwards E, means P is true for at least one x.''',
     T(6, '∀x P(x) :   P is TRUE for EVERY x in the domain             "for all"', size=33, color='black'),
     T(7, '∃x P(x) :   P is TRUE for AT LEAST ONE x                     "there exists"', size=33, color='black'))
beat(p, '''Easy way to remember: over the domain one, two, three, for all is a big and, and there exists is a big or. A variable controlled by a quantifier is bound; otherwise it's free.''',
     Box(180, L(9) - 46, 1300, 140, None, 'blue', fill='sky'),
     T(9, 'Domain {1, 2, 3}:     ∀x P(x)  =  P(1) ∧ P(2) ∧ P(3)', x=210, size=34, font='bold', color='black'),
     T(10, '∃x P(x)  =  P(1) ∨ P(2) ∨ P(3)', x=612, size=34, font='bold', color='black'),
     T(12, 'In  ∀x P(x, y):   x is bound,   y is free', size=32, color='grey'),
     Stamp(1500, 120, 'ALL = AND, SOME = OR', rot=-6))

p = page('All and Some: The Golden Pattern', 4)
beat(p, '''Now the most important pattern in this whole chapter. All A's are B's becomes: for all x, A of x implies B of x. Some A's are B's becomes: there exists x, A of x and B of x. For all goes with implies. There exists goes with and.''',
     T(0, '"All A are B"      →    ∀x ( A(x) → B(x) )', size=38, font='bold', color='black'),
     T(1, '"Some A are B"    →    ∃x ( A(x) ∧ B(x) )', size=38, font='bold', color='black'),
     HL(170, L(2) - 44, 900, 60, 'yellow'),
     T(2, '∀ goes with →          ∃ goes with ∧', size=38, font='bold', color='red'))
beat(p, '''Mix them up and the meaning breaks. For all x, A and B, says everything is an A and a B: too strong. There exists x, A implies B, is true as soon as anything is not an A: too weak.''',
     T(4, '✗  ∀x ( A(x) ∧ B(x) )  =  "EVERYTHING is an A and a B"        (too strong)', size=31, color='red'),
     T(5, '✗  ∃x ( A(x) → B(x) )  =  TRUE if ANYTHING is not an A        (too weak)', size=31, color='red'))
beat(p, '''And the two negative forms. No A is a B: for all x, A of x implies not B of x. That's the same as: there's no x that is both A and B. And not all A's are B's: there exists x, A of x and not B of x.''',
     T(7, '"No A is B"           →   ∀x ( A(x) → ¬B(x) )   ≡   ¬∃x ( A(x) ∧ B(x) )', size=32, color='blue'),
     T(8, '"Not all A are B"   →   ∃x ( A(x) ∧ ¬B(x) )', size=32, color='blue'))
beat(p, '''So: all students are smart is for all x, S implies M. Some students are smart is there exists x, S and M.''',
     T(10, 'S(x): x is a student,    M(x): x is smart', size=30, color='grey'),
     T(11, 'All students are smart:  ∀x (S(x) → M(x))          Some are:  ∃x (S(x) ∧ M(x))', size=31, color='green'),
     Stamp(1500, 120, 'GOLDEN RULE', rot=-6))

p = page('Negating Quantifiers', 4)
beat(p, '''To negate a quantifier, flip it and push the not inside. Not for all x, P of x, is there exists x, not P of x. 'Not everyone passed' means 'someone failed'. And not there exists x, P of x, is for all x, not P of x. 'Nobody passed' means 'everyone failed'.''',
     T(0, '¬∀x P(x)  ≡  ∃x ¬P(x)          "Not everyone passed" = "someone failed"', size=33, color='blue'),
     T(1, '¬∃x P(x)  ≡  ∀x ¬P(x)          "Nobody passed" = "everyone failed"', size=33, color='blue'))
beat(p, '''With several quantifiers, flip every one the not passes, then negate the inside. Not for all x, there exists y, P of x, y, becomes there exists x, for all y, not P of x, y. It's De Morgan's law, for quantifiers.''',
     T(3, '¬∀x ∃y P(x, y)  ≡  ∃x ¬∃y P(x, y)  ≡  ∃x ∀y ¬P(x, y)', size=36, font='bold', color='black'),
     T(4, 'flip EVERY quantifier the ¬ passes, then negate the inside', size=33, color='green'))
beat(p, '''So the negation of 'all A's are B's' is: there exists x, A of x and not B of x. Some A is not a B.''',
     T(6, '¬∀x ( A(x) → B(x) )  ≡  ∃x ¬( A(x) → B(x) )  ≡  ∃x ( A(x) ∧ ¬B(x) )', size=32, color='blue'),
     T(7, '"Not all A are B"  =  "some A is not a B"', size=33, color='green'),
     Stamp(1500, 120, 'FLIP', rot=-6))

p = page('Nested Quantifiers: Order Matters', 4)
beat(p, '''When quantifiers of the same kind sit together, you can swap them freely. For all x, for all y, is the same as for all y, for all x. And there exists x, there exists y, is the same as there exists y, there exists x.''',
     T(0, 'Same kind: swap freely     ∀x∀y ≡ ∀y∀x         ∃x∃y ≡ ∃y∃x', size=34, font='bold', color='green'))
PEO = ['Ravi', 'Asha', 'Meena']
def people(x0, ys, color='blue'): return [Ell(x0, y, 170, 58, nm, color, size=28) for nm, y in zip(PEO, ys)]
YS = [L(5) - 30, L(7) - 30, L(9) - 30]
beat(p, '''Mixed ones are different. L of x, y: x loves y. For all x, there exists y: everyone loves someone, maybe different people. There exists y, for all x: one single person whom everyone loves.''',
     T(2, 'L(x, y) = "x loves y"', size=32, color='grey'),
     T(3, '∀x ∃y L(x, y)', x=200, size=36, font='bold', color='blue'), T(3, '∃y ∀x L(x, y)', x=1000, size=36, font='bold', color='red'),
     *people(220, YS), *people(560, YS),
     Arr(392, YS[0] + 29, 558, YS[1] + 29, 'blue'), Arr(392, YS[1] + 29, 558, YS[2] + 29, 'blue'), Arr(392, YS[2] + 29, 558, YS[0] + 29, 'blue'),
     *people(1000, YS, 'red'), Ell(1380, YS[1], 170, 58, 'Kiran', 'red', size=28, fill='pink'),
     *[Arr(1172, y + 29, 1378, YS[1] + 29, 'red') for y in YS],
     T(11, 'everyone loves SOMEONE (may differ)', x=200, size=30, color='blue'), T(11, 'ONE person loved by everyone', x=1000, size=30, color='red'))
beat(p, '''The second one is stronger. If there's one person everyone loves, then of course everyone loves someone. So there exists y, for all x, implies for all x, there exists y. But not the other way round. GATE tests this exact point.''',
     Box(180, L(13) - 46, 1520, 76, None, 'red', fill='pink'),
     T(13, '∃y ∀x L(x, y)   ⇒   ∀x ∃y L(x, y)          but NOT the reverse ✗', x=210, size=36, font='bold', color='black'),
     Stamp(1500, 120, 'ORDER!', rot=-6))

p = page('Rules for ∀ and ∃ with ∧ and ∨', 4)
beat(p, '''For all distributes over and: for all x, P and Q, is for all x P, and for all x Q. There exists distributes over or: there exists x, P or Q, is there exists x P, or there exists x Q. These two are full equivalences.''',
     T(0, '∀x ( P(x) ∧ Q(x) )   ≡   ∀x P(x) ∧ ∀x Q(x)', size=36, font='bold', color='green'),
     T(1, '∃x ( P(x) ∨ Q(x) )   ≡   ∃x P(x) ∨ ∃x Q(x)', size=36, font='bold', color='green'))
beat(p, '''The other two combinations work in one direction only. For all x P, or for all x Q, implies for all x, P or Q. But the reverse fails. Take the natural numbers: every number is even or odd. But it's not true that all numbers are even, or that all are odd.''',
     T(3, '∀x P(x) ∨ ∀x Q(x)   ⇒   ∀x ( P(x) ∨ Q(x) )          reverse ✗', size=34, font='bold', color='black'),
     T(4, 'counterexample: every number is even or odd, but NOT (all even, or all odd)', size=31, color='red'))
beat(p, '''Similarly, there exists x, P and Q, implies there exists x P, and there exists x Q. But not back: some number is even, and some number is odd, yet no number is both.''',
     T(6, '∃x ( P(x) ∧ Q(x) )   ⇒   ∃x P(x) ∧ ∃x Q(x)          reverse ✗', size=34, font='bold', color='black'),
     T(7, 'counterexample: some number is even, some is odd, but none is both', size=31, color='red'))
beat(p, '''Remember: for all likes and, there exists likes or. The other two are one-way only.''',
     Box(180, L(9) - 46, 1520, 76, None, 'blue', fill='sky'),
     T(9, '∀ likes ∧ (≡)       ∃ likes ∨ (≡)       the other two: one-way only (⇒)', x=210, size=34, font='bold', color='black'),
     Stamp(1500, 120, 'ONE-WAY', rot=-6))

p = page('When One Part Has No x', 4)
beat(p, '''Sometimes one part of a formula doesn't contain x at all. Call it W. Then the quantifier can move past it. For all x, P of x or W, is for all x P of x, or W. And there exists x, P of x and W, is there exists x P of x, and W.''',
     T(0, 'W = a formula with no free x', size=32, color='grey'),
     T(1, '∀x ( P(x) ∨ W )  ≡  ∀x P(x) ∨ W              ∃x ( P(x) ∧ W )  ≡  ∃x P(x) ∧ W', size=32, color='green'))
beat(p, '''With implies, careful. If x is on the right of the arrow, nothing changes. But if x is on the left, the quantifier flips. For all x, P of x implies W, becomes there exists x P of x, implies W. And there exists becomes for all.''',
     T(3, '∀x ( W → P(x) )  ≡  W → ∀x P(x)               x on the right: no change', size=32, color='blue'),
     T(4, '∀x ( P(x) → W )  ≡  [r:∃x] P(x) → W               x on the LEFT: FLIP!', size=32, font='bold', color='black'),
     T(5, '∃x ( P(x) → W )  ≡  [r:∀x] P(x) → W', size=32, font='bold', color='black'))
beat(p, '''Why? P of x implies W is not P of x, or W. And moving a quantifier past that not flips it.''',
     T(7, '∀x (P(x) → W) ≡ ∀x (¬P(x) ∨ W) ≡ ∀x ¬P(x) ∨ W ≡ ¬∃x P(x) ∨ W ≡ ∃x P(x) → W', size=28, color='green'))
beat(p, '''In words: 'if anyone fails, the trip is cancelled' means 'for every student, if that student fails, the trip is cancelled'. This rule decides a two-mark question from GATE 2020.''',
     T(9, '"If anyone fails, the trip is cancelled"   =   ∃x F(x) → C', size=31, color='blue'),
     T(10, '=  "for every student x: if x fails, the trip is cancelled"   =   ∀x ( F(x) → C )', size=31, color='blue'),
     Stamp(1500, 120, 'GATE 2020', rot=-6))

p = page('Exactly One, and Validity', 4)
beat(p, '''GATE loves the words 'exactly one'. Exactly one x has property P means two things: some x has P, and no other element has P. In logic: there exists x, P of x and, for all y, P of y implies y equals x.''',
     T(0, '"Exactly one x has P":', size=34, font='bold', color='black'),
     T(1, '∃x ( P(x)  ∧  ∀y ( P(y) → y = x ) )', size=40, font='bold', color='blue'),
     T(2, 'someone has P     +     anyone with P is that same one', size=32, color='green'))
beat(p, '''The second part can also be written with not equal: for all y, if y is not equal to x, then not P of y. Or: there's no y, different from x, with P of y. All three forms say the same thing.''',
     T(4, '≡  ∃x ( P(x) ∧ ∀y ( y ≠ x → ¬P(y) ) )   ≡   ∃x ( P(x) ∧ ¬∃y ( y ≠ x ∧ P(y) ) )', size=31, color='blue'))
beat(p, '''Last idea: a first-order formula is valid when it's true in every non-empty domain, for every meaning of its predicates. To show it's not valid, one counterexample is enough, usually a tiny domain with two elements.''',
     T(6, 'Valid formula:  TRUE in every non-empty domain, for every meaning of the predicates', size=31, font='bold', color='black'),
     T(7, 'NOT valid?   Give ONE counterexample: a tiny domain like {1, 2}', size=33, color='red'),
     T(8, 'Valid?   Use the rules: ∀ with ∧, ∃ with ∨, the no-x rules, De Morgan', size=33, color='green'),
     Stamp(1500, 120, 'EXACTLY ONE', rot=-6))
