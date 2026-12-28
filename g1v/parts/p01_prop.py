# ===================================================================================== PART 1: PROPOSITIONAL LOGIC
chapter(1, 'Part one. Propositional logic: the logic of simple statements that are either true or false.')

p = page('What Is a Proposition?', 1)
beat(p, '''A proposition is a sentence that is either true or false, but not both. Five is a prime number: a true proposition. Two plus two equals five: a false proposition, but still a proposition.''',
     T(0, 'Proposition = a sentence that is either TRUE or FALSE (not both)', size=36, font='bold', color='black'),
     *Bul(1, '"5 is a prime number."   →  proposition (TRUE)'),
     *Bul(2, '"2 + 2 = 5."   →  proposition (FALSE, but still a proposition)'))
beat(p, '''Not propositions: close the door, a command. What time is it, a question. And x plus one equals three: it depends on x. We'll meet that kind of sentence in part four.''',
     *Bul(4, '"Close the door."   →  a command  ✗', color='red'),
     *Bul(5, '"What time is it?"   →  a question  ✗', color='red'),
     *Bul(6, '"x + 1 = 3"   →  depends on x  ✗   (a predicate: part 4)', color='red'))
beat(p, '''We name propositions with letters like p, q and r, and join them with connectives. If p is: it is raining, and q is: it is cold, then 'it is raining and it is cold' is p and q.''',
     T(8, 'p: It is raining.        q: It is cold.', size=34, color='black'),
     T(9, '"It is raining and it is cold"  =  p ∧ q', size=36, font='bold', color='blue'),
     T(10, 'atomic: p, q, r        compound: built from them with connectives', size=32, color='green'),
     Stamp(1500, 120, 'BASICS', rot=-6))

p = page('The Five Connectives', 1)
TT = [['p', 'q', '¬p', 'p ∧ q', 'p ∨ q'], ['T', 'T', 'F', 'T', 'T'], ['T', 'F', 'F', 'F', 'T'], ['F', 'T', 'T', 'F', 'T'], ['F', 'F', 'T', 'F', 'F']]
beat(p, '''There are five connectives. Not p, written with this hook symbol, flips the value. p and q is true only when both are true. p or q is true when at least one is true. This is the inclusive or: both true also counts.''',
     Tab(180, 208, [110, 110, 140, 170, 170], 58, TT, color='blue', size=32, order='col', fills={(0, c): 'sky' for c in range(5)},
         colors={(1, 3): 'green', (4, 4): 'red'}))
beat(p, '''p implies q, read as if p then q, is false in only one row: p true and q false. And p if and only if q, the biconditional, is true when both sides have the same value.''',
     Tab(880, 208, [200, 200], 58, [['p → q', 'p ↔ q'], ['T', 'T'], ['F', 'F'], ['T', 'F'], ['T', 'T']], color='blue', size=32, order='col',
         fills={(0, 0): 'sky', (0, 1): 'sky', (2, 0): 'pink'}, colors={(2, 0): 'red'}),
     T(1, '← only false row of p → q', x=1300, y=208 + 58 * 2.5 + 12, size=30, color='red'))
beat(p, '''Exclusive or, X OR, is true when exactly one side is true: the opposite of the biconditional. And the order of strength: not first, then and, then or, then implies, then if and only if.''',
     T(6, 'XOR:  p ⊕ q  =  ¬(p ↔ q)   → TRUE when exactly one is TRUE', size=32, color='blue'),
     T(8, 'Precedence:   ¬   >   ∧   >   ∨   >   →   >   ↔', size=38, font='bold', color='black'),
     T(9, 'so   ¬p ∧ q → r   means   ((¬p) ∧ q) → r', size=34, color='green'),
     Stamp(1500, 120, 'MEMORISE', rot=-6))

p = page('Implication: The Promise Rule', 1)
beat(p, '''Implication confuses many students, so think of a promise. Your teacher says: if you score above ninety, I'll give you a laptop. When is the teacher lying? Only when you score above ninety and get no laptop. That's the only false row.''',
     T(0, 'p → q :  "If you score above 90, I will give you a laptop."', size=34, font='bold', color='black'),
     Tab(180, 262, [330, 260, 260, 560], 54, [['p: score > 90', 'q: laptop', 'p → q', 'promise'],
                                             ['T', 'T', 'T', 'kept ✓'], ['T', 'F', 'F', 'BROKEN ✗'], ['F', 'T', 'T', 'not broken (a gift)'], ['F', 'F', 'T', 'not broken']],
         color='blue', size=30, fills={(0, c): 'sky' for c in range(4)}, colors={(2, 2): 'red', (2, 3): 'red'}))
beat(p, '''And if you score below ninety? The teacher promised nothing about that case. Laptop or no laptop, the promise is not broken, so p implies q is true. This is called vacuous truth: when the if-part is false, the whole implication is true.''',
     HL(180, 262 + 54 * 3 + 4, 1410, 104, 'yellow'),
     T(7, 'p FALSE  ⇒  p → q is TRUE      (vacuous truth)', size=36, font='bold', color='red'))
beat(p, '''Two formulas you'll use in almost every question: p implies q is the same as not p, or q. And, not of p implies q, is p and not q.''',
     Box(180, L(9) - 46, 1000, 140, None, 'green', fill='green'),
     T(9, 'p → q   ≡   ¬p ∨ q', x=220, size=40, font='bold', color='black'),
     T(10, '¬(p → q)   ≡   p ∧ ¬q', x=220, size=40, font='bold', color='black'),
     Stamp(1500, 120, 'KEY RULE', rot=-6))

p = page('Converse, Inverse, Contrapositive', 1)
beat(p, '''From one implication, p implies q, we can make three others. The converse swaps the two sides: q implies p. The inverse negates both sides: not p implies not q. And the contrapositive swaps and negates: not q implies not p.''',
     Tab(180, 208, [380, 360], 58, [['Name', 'Form'], ['Original', 'p → q'], ['Converse', 'q → p'], ['Inverse', '¬p → ¬q'], ['Contrapositive', '¬q → ¬p']],
         color='blue', size=32, fills={(0, 0): 'sky', (0, 1): 'sky'}))
beat(p, '''The rule GATE tests again and again: the contrapositive always means the same as the original. The converse and the inverse do not, but they are the same as each other.''',
     T(0, '≡ original  ✓', x=960, y=208 + 58 * 4.5 + 12, size=34, font='bold', color='green'),
     T(0, 'NOT the same as the original  ✗', x=960, y=208 + 58 * 2.5 + 12, size=32, color='red'),
     T(0, 'NOT the same as the original  ✗', x=960, y=208 + 58 * 3.5 + 12, size=32, color='red'),
     T(6, 'converse ≡ inverse   (each is the contrapositive of the other)', size=32, color='blue'))
beat(p, '''Example: if it rains, the road is wet. The contrapositive, if the road is not wet, it did not rain, is just as true. But the converse, if the road is wet, it rained, can fail. Maybe a water tanker passed by.''',
     T(8, '"If it rains, the road is wet."', size=34, font='bold', color='black'),
     T(9, 'Contrapositive: "If the road is not wet, it did not rain."   ✓ same meaning', size=32, color='green'),
     T(10, 'Converse: "If the road is wet, it rained."   ✗ (a water tanker!)', size=32, color='red'),
     Stamp(1500, 120, 'GATE FAVOURITE', rot=-6))

p = page('English to Logic: The Trap Words', 1)
beat(p, '''Now where most marks are lost: English into logic. If p then q, and p only if q, both mean p implies q: whatever comes after 'only if' goes on the right. But 'if' alone is the opposite: p if q means q implies p.''',
     T(0, 'if p, then q', x=200, size=34, color='black'), T(0, 'p → q', x=820, size=36, font='bold', color='blue'),
     T(1, 'p only if q', x=200, size=34, color='black'), T(1, 'p → q', x=820, size=36, font='bold', color='blue'),
     T(1, '(after "only if" → RIGHT side)', x=1100, size=28, color='green'),
     T(2, 'p if q', x=200, size=34, color='black'), T(2, 'q → p', x=820, size=36, font='bold', color='red'),
     T(2, '(after "if" → LEFT side)', x=1100, size=28, color='green'))
beat(p, '''The same goes for 'when' and 'whenever'. q when p means p implies q. And sufficient and necessary: p is sufficient for q means p implies q. q is necessary for p also means p implies q.''',
     T(3, 'q when p,   q whenever p', x=200, size=34, color='black'), T(3, 'p → q', x=820, size=36, font='bold', color='blue'),
     T(4, 'p is sufficient for q', x=200, size=34, color='black'), T(4, 'p → q', x=820, size=36, font='bold', color='blue'),
     T(5, 'q is necessary for p', x=200, size=34, color='black'), T(5, 'p → q', x=820, size=36, font='bold', color='blue'))
beat(p, '''Three more. p unless q means: if not q, then p, which is the same as p or q. p if and only if q is the biconditional. 'But' means 'and'. And neither p nor q means not p and not q.''',
     T(6, 'p unless q', x=200, size=34, color='black'), T(6, '¬q → p   ≡   p ∨ q', x=820, size=36, font='bold', color='blue'),
     T(7, 'p if and only if q', x=200, size=34, color='black'), T(7, 'p ↔ q', x=820, size=36, font='bold', color='blue'),
     T(8, 'p but q', x=200, size=34, color='black'), T(8, 'p ∧ q', x=820, size=36, font='bold', color='blue'),
     T(9, 'neither p nor q', x=200, size=34, color='black'), T(9, '¬p ∧ ¬q', x=820, size=36, font='bold', color='blue'))
beat(p, '''A quick test: the part that is guaranteed goes on the right. You can board the train only if you have a ticket: boarding guarantees a ticket, so board implies ticket. A ticket alone doesn't put you on the train.''',
     Box(180, L(11) - 46, 1560, 140, None, 'red', fill='pink'),
     T(11, '"You can board the train only if you have a ticket."', x=210, size=34, font='bold', color='black'),
     T(12, 'board → ticket     (NOT ticket → board: a ticket alone does not put you on the train)', x=210, size=30, color='red'),
     Stamp(1500, 120, 'TRAP WORDS', rot=-6))
