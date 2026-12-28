# ===================================================================================== PART 2: TAUTOLOGY, EQUIVALENCE, INFERENCE
chapter(2, 'Part two. Tautologies, equivalences, the laws of logic, and the rules of inference.')

p = page('Tautology, Contradiction, Contingency', 2)
beat(p, '''A formula true in every row of its truth table is a tautology, like p or not p. False in every row is a contradiction, like p and not p. Anything in between is a contingency, like p implies q.''',
     Tab(180, 208, [330, 680, 330], 60, [['Type', 'Meaning', 'Example'], ['Tautology', 'TRUE in every row', 'p ∨ ¬p'],
                                         ['Contradiction', 'FALSE in every row', 'p ∧ ¬p'], ['Contingency', 'TRUE in some rows, FALSE in others', 'p → q']],
         color='blue', size=32, fills={(0, c): 'sky' for c in range(3)}, colors={(1, 0): 'green', (2, 0): 'red'}))
beat(p, '''Two more words. Satisfiable means true in at least one row. So tautologies and contingencies are satisfiable, but a contradiction is not. Valid is just another name for tautology. And a formula is a tautology exactly when its negation is a contradiction.''',
     T(6, 'Satisfiable  = TRUE in at least one row   (tautology or contingency)', size=33, color='blue'),
     T(7, 'Unsatisfiable = contradiction             Valid = tautology', size=33, color='blue'),
     Box(180, L(9) - 46, 1180, 76, None, 'red', fill='pink'),
     T(9, 'A is a tautology   ⇔   ¬A is a contradiction', x=210, size=36, font='bold', color='black'),
     Stamp(1500, 120, 'DEFINITIONS', rot=-6))

p = page('Equivalence and Implication', 2)
beat(p, '''Two formulas are equivalent when they have the same value in every row: exactly when A if and only if B is a tautology.''',
     T(0, 'A ≡ B  (equivalent)   ⇔   same value in EVERY row   ⇔   A ↔ B is a tautology', size=33, font='bold', color='black'),
     T(1, 'e.g.   p → q  ≡  ¬p ∨ q', size=34, color='blue'))
beat(p, '''Logical implication is weaker. A logically implies B when, in every row where A is true, B is true too: that is, A implies B is a tautology. p and q implies p. But p does not imply p and q.''',
     T(3, 'A ⇒ B  (A logically implies B)   ⇔   A → B is a tautology', size=33, font='bold', color='black'),
     T(4, 'whenever A is TRUE, B is TRUE too', size=34, color='blue'),
     T(5, 'e.g.   p ∧ q ⇒ p  ✓          p ⇒ p ∧ q  ✗', size=34, color='blue'))
beat(p, '''So equivalence is implication in both directions. And here's the trick for every 'implies' question: to check whether A implies B, look only at the rows where A is true. If B is true in all of them, A implies B.''',
     Box(180, L(7) - 46, 1440, 140, None, 'green', fill='green'),
     T(7, 'A ≡ B   means   A ⇒ B   and   B ⇒ A', x=210, size=36, font='bold', color='black'),
     T(8, 'To test A ⇒ B: look ONLY at the rows where A is TRUE.', x=210, size=34, color='black'),
     Stamp(1500, 120, 'EQUIV vs IMPLIES', rot=-6))

p = page('The Laws You Must Know', 2)
CW = [430, 1100]
beat(p, '''The laws you need. Double negation: not not p is p. De Morgan: the not flips and into or, and or into and.''',
     Tab(180, 208, CW, 52, [['Law', 'Formula'], ['Double negation', '¬¬p  ≡  p'], ['De Morgan', '¬(p ∧ q)  ≡  ¬p ∨ ¬q'], ['De Morgan', '¬(p ∨ q)  ≡  ¬p ∧ ¬q']],
         color='blue', size=30, fills={(0, 0): 'sky', (0, 1): 'sky'}))
beat(p, '''Distribution works both ways. And absorption is a fast simplifier: p or, p and q, is just p.''',
     Tab(180, 208 + 52 * 4, CW, 52, [['Distributive', 'p ∧ (q ∨ r)  ≡  (p ∧ q) ∨ (p ∧ r)'], ['Distributive', 'p ∨ (q ∧ r)  ≡  (p ∨ q) ∧ (p ∨ r)'],
                                     ['Absorption', 'p ∨ (p ∧ q)  ≡  p'], ['Absorption', 'p ∧ (p ∨ q)  ≡  p']], color='blue', size=30, hdr=False))
beat(p, '''And the implication laws. Exportation: p and q, implies r, is the same as p implies, q implies r. The biconditional is implication both ways. And if p gives r, and q gives r, then p or q gives r.''',
     Tab(180, 208 + 52 * 8, CW, 52, [['Implication', 'p → q  ≡  ¬p ∨ q  ≡  ¬q → ¬p'], ['Exportation', '(p ∧ q) → r  ≡  p → (q → r)'],
                                     ['Biconditional', 'p ↔ q  ≡  (p → q) ∧ (q → p)'], ['Same result', '(p → r) ∧ (q → r)  ≡  (p ∨ q) → r']],
         color='blue', size=30, hdr=False, colors={(0, 1): 'red', (1, 1): 'red'}),
     Stamp(1500, 120, 'MEMORISE', rot=-6))

p = page('The 10-Second Tautology Test', 2)
beat(p, '''Truth tables are slow with three variables. Faster: for A implies B, try to make it false, with A true and B false. If you can't, it's a tautology.''',
     T(0, 'Is  A → B  a tautology?   Try to make it FALSE:', size=36, font='bold', color='black'),
     *Steps(1, ['Assume  A = TRUE  and  B = FALSE.', 'Work out what each variable must be.',
                'Contradiction?  →  tautology ✓        Got values?  →  NOT a tautology ✗'], size=33)[0])
beat(p, '''Example: p implies q, and p, all implies q. Make it false: q is false, and the left side, p implies q and p, is true. So p is true, and p implies q is true. But with p true and q false, p implies q is false. That's a contradiction. We can't make it false, so it's a tautology.''',
     T(5, 'Example:   ((p → q) ∧ p) → q', size=38, font='bold', color='black'),
     T(6, 'q = F   and   (p → q) ∧ p = T   ⇒   p = T  and  p → q = T', size=33, color='blue'),
     T(7, 'but p = T, q = F   ⇒   p → q = F.     Contradiction!', size=33, color='red'),
     *Ans(9, 'Cannot be made false   ⇒   TAUTOLOGY'))
beat(p, '''And to show something is not a tautology, just find one row that makes it false. One counterexample is enough.''',
     T(11, 'NOT a tautology?   One row that makes it FALSE is enough.', size=34, font='bold', color='green'),
     Stamp(1500, 120, 'SHORTCUT', rot=-6))

p = page('Rules of Inference', 2)
CW2 = [480, 560, 400]
beat(p, '''Rules of inference say which conclusions follow. Modus ponens: from p, and p implies q, get q. Modus tollens: from not q, and p implies q, get not p. Hypothetical syllogism chains implications.''',
     Tab(180, 208, CW2, 54, [['Rule', 'From', 'Conclude'], ['Modus ponens', 'p,   p → q', 'q'], ['Modus tollens', '¬q,   p → q', '¬p'],
                             ['Hypothetical syllogism', 'p → q,   q → r', 'p → r']], color='blue', size=30, fills={(0, c): 'sky' for c in range(3)}))
beat(p, '''Disjunctive syllogism: from p or q, and not p, get q. Resolution: from p or q, and not p or r, get q or r: the p cancels out.''',
     Tab(180, 208 + 54 * 4, CW2, 54, [['Disjunctive syllogism', 'p ∨ q,   ¬p', 'q'], ['Resolution', 'p ∨ q,   ¬p ∨ r', 'q ∨ r'],
                                     ['Simplification / Addition', 'p ∧ q   /   p', 'p   /   p ∨ q']], color='blue', size=30, hdr=False))
beat(p, '''Now two famous mistakes. From q, and p implies q, you cannot conclude p. That's called affirming the consequent: a wet road doesn't prove it rained. And from not p, and p implies q, you cannot conclude not q. That's denying the antecedent.''',
     Box(180, L(10) - 46, 1440, 140, None, 'red', fill='pink'),
     T(10, '✗ Affirming the consequent:   q,  p → q   does NOT give  p', x=210, size=33, font='bold', color='red'),
     T(11, '✗ Denying the antecedent:   ¬p,  p → q   does NOT give  ¬q', x=210, size=33, font='bold', color='red'),
     Stamp(1500, 120, 'FALLACIES', rot=-6))
