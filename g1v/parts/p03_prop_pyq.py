# ===================================================================================== PART 3: PROPOSITIONAL LOGIC PYQs
chapter(3, 'Part three. The eight propositional logic questions GATE asked from 2016 to 2026. Remember: pause at each question and try it first.')

def qpage(num, tag, src, say, ch, maxh=680):
    '''question shown alone on its own page (for tall question images); the solution goes on the next page'''
    p = page(f'PYQ {num} · {tag}', ch, pyq=tag)
    img, n = QImg(src, maxh=maxh)
    beat(p, say, img, T(14, 'Pause the video and try it first!', x=1300, size=30, font='bold', color='red'))
    return p

# ---------------------------------------------------------------- PYQ 1
qpage(1, 'GATE 2024 Set 2, Q12 · 1 mark', 'CS-2024-S2-Q12.png', '''First question, GATE 2024, set 2. p: fail grade can be given. q: student scores more than fifty percent. Represent: fail grade cannot be given when student scores more than fifty percent marks. Pause and try it.''', 3)
p = page('PYQ 1 · Solution', 3)
beat(p, '''The trap word here is 'when'. A when B means: whenever B happens, A happens. So B is the condition, and it goes on the left of the arrow. Here, B is: the student scores more than fifty percent. That's q.''',
     T(0, '"Fail grade cannot be given  [r:when]  student scores more than 50%"', size=33, font='bold', color='black'),
     T(1, 'A when B   =   B → A        (the part after "when" goes on the LEFT)', size=33, color='blue'),
     T(3, 'B = "student scores more than 50%"  =  q', size=33, color='blue'))
beat(p, '''And A, fail grade cannot be given, is the negation of p: not p. Put together: q implies not p. The answer is A.''',
     T(4, 'A = "fail grade cannot be given"  =  ¬p', size=33, color='blue'),
     *Ans(6, 'q → ¬p     ⇒   Answer (A)'))
beat(p, '''Option B says a student above fifty can be failed: the opposite. C makes no sense. And D is the converse of A, a different statement.''',
     T(8, '(B)  q → p  :  "scores above 50% ⇒ can be failed"   opposite meaning ✗', size=30, color='red'),
     T(9, '(C)  p → q  :  "can be failed ⇒ scored above 50%"   makes no sense ✗', size=30, color='red'),
     T(10, '(D)  ¬p → q  :  the converse of (A), a different statement ✗', size=30, color='red'),
     Stamp(1500, 120, 'WHEN', rot=-6))

# ---------------------------------------------------------------- PYQ 2
p = page('PYQ 2 · GATE 2017 Set 2, Q21 · 1 mark', 3, pyq='GATE 2017 Set 2, Q21')
img, n = QImg('CS-2017-S2-Q21.png', maxh=300)
beat(p, '''GATE 2017, set 2. p, q and r are: it is raining, it is cold, and it is pleasant. Translate: it is not raining and it is pleasant, and it is not pleasant only if it is raining and it is cold. Pause and try it.''', img)
beat(p, '''Split the sentence at the middle 'and'. The first half: it is not raining and it is pleasant. That's not p, and r.''',
     T(n, 'Part 1:  "it is not raining and it is pleasant"   =   ¬p ∧ r', size=33, color='blue'))
beat(p, '''The second half has 'only if'. X only if Y means X implies Y. X is: it is not pleasant, which is not r. Y is: it is raining and it is cold, which is p and q. So: not r implies, p and q.''',
     T(n + 1, 'Part 2:  "it is not pleasant  [r:only if]  it is raining and it is cold"', size=33, color='blue'),
     T(n + 2, 'X only if Y  =  X → Y      ⇒      ¬r → (p ∧ q)', size=33, color='blue'))
beat(p, '''Join the halves with and: option A. B reverses the 'only if', and C and D use or in the middle.''',
     *Ans(n + 4, '(¬p ∧ r) ∧ (¬r → (p ∧ q))     ⇒   Answer (A)'),
     T(n + 6, '(B) reverses the "only if"       (C), (D) join the halves with ∨ instead of ∧   ✗', size=30, color='red'),
     Stamp(1500, 120, 'ONLY IF', rot=-6))

# ---------------------------------------------------------------- PYQ 3
p = page('PYQ 3 · GATE 2017 Set 1, Q11 · 1 mark', 3, pyq='GATE 2017 Set 1, Q11')
img, n = QImg('CS-2017-S1-Q11.png', maxh=410)
beat(p, '''GATE 2017, set 1. Not p implies not q is logically equivalent to which of these? One: p implies q. Two: q implies p. Three: not q, or p. Four: not p, or q. Pause and try it.''', img)
beat(p, '''Use the contrapositive: swap the sides and negate both. Not not q implies not not p, which is q implies p. So statement two is equivalent.''',
     T(n, '¬p → ¬q    contrapositive:   ¬(¬q) → ¬(¬p)   =   q → p     ✓ II', size=33, color='blue'))
beat(p, '''And by the implication law, q implies p is not q or p. Statement three is in too. Statements one and four are both p implies q, which is the converse here: not equivalent. So two and three. The answer is D.''',
     T(n + 1, 'q → p   ≡   ¬q ∨ p     ✓ III          I and IV are both  p → q  (the converse) ✗', size=31, color='blue'),
     *Ans(n + 3, 'Answer (D): II and III only'),
     Stamp(1500, 120, 'CONTRAPOSITIVE', rot=-6))

# ---------------------------------------------------------------- PYQ 4
qpage(4, 'GATE 2021 Set 1, Q17 · 1 mark', 'CS-2021-S1-Q17.png', '''GATE 2021, set 1. S1 is: not p and, p or q, implies q. S2 is: q implies, not p and, p or q. Which is correct: both are tautologies, only S1 is a tautology, only S2 is, or neither? Pause and try it.''', 3)
p = page('PYQ 4 · Solution', 3)
beat(p, '''Use the ten-second test. Can S1 be false? Then q must be false, and the left side must be true. Not p is true, so p is false. And p or q must be true. But p and q are both false, so p or q is false. Contradiction. S1 can never be false, so it's a tautology.''',
     T(0, 'S1:   (¬p ∧ (p ∨ q)) → q', size=36, font='bold', color='black'),
     T(1, 'make it FALSE:   q = F   and   ¬p ∧ (p ∨ q) = T   ⇒   p = F', size=32, color='blue'),
     T(2, 'then  p ∨ q = F ∨ F = F.    Contradiction!   ⇒   S1 is a tautology ✓', size=32, color='green'))
beat(p, '''Can S2 be false? We need q true and the right side false. Try p true: then not p is false, so the right side is false. So p true and q true make S2 false. S2 is not a tautology. The answer is B.''',
     T(4, 'S2:   q → (¬p ∧ (p ∨ q))', size=36, font='bold', color='black'),
     T(5, 'try q = T, p = T:   ¬p = F   ⇒   right side = F   ⇒   S2 = T → F = F', size=32, color='blue'),
     T(6, 'one row makes it false   ⇒   S2 is NOT a tautology ✗', size=32, color='red'),
     *Ans(8, 'Answer (B): S1 is a tautology, S2 is not'))
beat(p, '''And notice: S1 is just disjunctive syllogism. p or q, and not p, give q. Spot the inference rule and you have the answer in seconds.''',
     T(10, 'Spot the rule:  S1 = disjunctive syllogism  (p ∨ q, ¬p  give  q)  ⇒  tautology', size=31, color='green'),
     Stamp(1500, 120, 'TAUTOLOGY', rot=-6))

# ---------------------------------------------------------------- PYQ 5
qpage(5, 'GATE 2021 Set 2, Q25 · 1 mark', 'CS-2021-S2-Q25.png', '''GATE 2021, set 2, multiple select. S is: P and Q implies R, implies, P and Q implies, Q implies R. Is S a tautology, a contradiction, neither? And is the antecedent equivalent to the consequent? Pause and try it.''', 3)
p = page('PYQ 5 · Solution', 3)
beat(p, '''The antecedent is the part before the main arrow, and the consequent is the part after it. Rewrite both with the implication law. The antecedent, P and Q implies R, becomes not P, or not Q, or R.''',
     T(0, 'Antecedent   A  =  (P ∧ Q) → R', size=36, font='bold', color='black'),
     T(1, '=  ¬(P ∧ Q) ∨ R   =   ¬P ∨ ¬Q ∨ R', size=34, color='blue'))
beat(p, '''The consequent: P and Q implies, Q implies R. Q implies R is not Q or R. So the whole thing is not P, or not Q, or not Q, or R. Two not Q's are the same as one: not P or not Q or R.''',
     T(3, 'Consequent   B  =  (P ∧ Q) → (Q → R)', size=36, font='bold', color='black'),
     T(4, '=  ¬P ∨ ¬Q ∨ (¬Q ∨ R)   =   ¬P ∨ ¬Q ∨ R', size=34, color='blue'))
beat(p, '''They are identical! So the antecedent is equivalent to the consequent: D is correct. And S has the form A implies A, which is always true. So S is a tautology: B is correct. A and C are wrong. The answer is B and D.''',
     T(6, 'A ≡ B   ⇒   (D) ✓', size=36, font='bold', color='green'),
     T(7, 'S = A → A  is always TRUE   ⇒   tautology   ⇒   (B) ✓', size=34, font='bold', color='green'),
     *Ans(9, 'Answer: (B) and (D)'))
beat(p, '''In M S Q, check every option: no negative marks, but no partial marks either.''',
     T(11, 'MSQ: tick ALL correct options. No negative marks, but no partial marks either.', size=31, color='grey'),
     Stamp(1500, 120, 'MSQ', rot=-6))

# ---------------------------------------------------------------- PYQ 6
p = page('PYQ 6 · GATE 2016 Set 2, Q11 · 1 mark', 3, pyq='GATE 2016 Set 2, Q11')
img, n = QImg('CS-2016-S2-Q11.png', maxh=380)
beat(p, '''GATE 2016, set 2, a numerical answer question. How many of these are logically implied by P and, P implies Q? False. Q. True. P or Q. And not Q, or P. Pause and try it.''', img)
beat(p, '''First simplify. P and, P implies Q, means P is true, and because P implies Q, Q is true too. That's modus ponens. So this formula is true in only one row: P true and Q true.''',
     T(n, 'P ∧ (P → Q)  ≡  P ∧ Q    (modus ponens)   ⇒   only row:  P = T,  Q = T', size=32, color='blue'))
beat(p, '''Now check each expression in that one row. False is false, so it's not implied. Q is true. True is true. P or Q is true. And not Q or P is true, because P is true. That's four expressions.''',
     Tab(180, L(n + 1) - 36, [300] * 5, 54, [['(i) false', '(ii) Q', '(iii) true', '(iv) P ∨ Q', '(v) ¬Q ∨ P'], ['F   ✗', 'T   ✓', 'T   ✓', 'T   ✓', 'T   ✓']],
         color='blue', size=30, fills={(0, c): 'sky' for c in range(5)}, colors={(1, 0): 'red', **{(1, c): 'green' for c in range(1, 5)}}),
     *Ans(n + 4, 'Answer: 4'))
beat(p, '''Lesson: check B only where A is true.''',
     T(n + 5, 'A ⇒ B:  check B only in the rows where A is TRUE.', x=560, size=32, color='green'),
     Stamp(1500, 120, 'NAT', rot=-6))

# ---------------------------------------------------------------- PYQ 7
p = page('PYQ 7 · GATE 2017 Set 1, Q39 · 2 marks', 3, pyq='GATE 2017 Set 1, Q39')
img, n = QImg('CS-2017-S1-Q39.png', maxh=260)
beat(p, '''GATE 2017, set 1, two marks. p implies q, implies r, is a contradiction. Then, r implies p, implies q, is: a tautology, a contradiction, always true when p is false, or always true when q is true. Pause and try it.''', img)
beat(p, '''Read 'is a contradiction' as: this expression is false. An implication is false only when its left side is true and its right side is false. So r is false, and p implies q is true.''',
     T(n, 'Given:   (p → q) → r  =  FALSE', size=34, font='bold', color='black'),
     T(n + 1, 'false only for  T → F    ⇒    p → q = T    and    r = F', size=33, color='blue'))
beat(p, '''Now the second expression. r is false, so r implies p is true, whatever p is. Vacuous truth again. Then the whole thing is true implies q, and that has the same value as q.''',
     T(n + 3, '(r → p) → q :     r = F   ⇒   r → p = T     (vacuous truth)', size=33, color='blue'),
     T(n + 4, 'so it becomes   T → q,   which has the same value as   q', size=33, color='blue'))
beat(p, '''So it's true exactly when q is true: option D. Not a tautology, not a contradiction, and p being false tells us nothing about q.''',
     *Ans(n + 6, 'Answer (D): always TRUE when q is TRUE'),
     T(n + 8, '(A) ✗ q can be F      (B) ✗ q can be T      (C) ✗ p = F says nothing about q', size=30, color='red'),
     Stamp(1500, 120, '2 MARKS', rot=-6))

# ---------------------------------------------------------------- PYQ 8
p = page('PYQ 8 · GATE 2016 Set 1, Q11 · 1 mark', 3, pyq='GATE 2016 Set 1, Q11')
img, n = QImg('CS-2016-S1-Q11.png', maxh=380)
beat(p, '''GATE 2016, set 1. p: x is in the set eight to twelve. q: x is composite. r: x is a perfect square. s: x is prime. Find the integer x, at least two, that satisfies: not of, p implies q, and, not r or not s. Pause and try it.''', img)
beat(p, '''Push the not inside with De Morgan. Not of A and B is not A or not B. Not of p implies q is p and not q. And not of, not r or not s, is r and s. So we need: p and not q, or, r and s.''',
     T(n, '¬((p → q) ∧ (¬r ∨ ¬s))  =  ¬(p → q) ∨ ¬(¬r ∨ ¬s)  =  (p ∧ ¬q) ∨ (r ∧ s)', size=31, color='blue'))
beat(p, '''r and s, a perfect square that is prime, is impossible. So we need p and not q: a number from eight to twelve that is not composite. Eight, nine, ten and twelve are composite. Only eleven is left.''',
     T(n + 1, 'r ∧ s :  a perfect square AND prime   →   impossible ✗', size=32, color='red'),
     T(n + 2, 'p ∧ ¬q :  x ∈ {8, 9, 10, 11, 12}  and NOT composite', size=32, color='blue'),
     T(n + 3, '8, 9, 10, 12 are composite   ⇒   only 11', size=32, color='blue'),
     *Ans(n + 5, 'Answer:  x = 11'),
     Stamp(1500, 120, 'NAT', rot=-6))
