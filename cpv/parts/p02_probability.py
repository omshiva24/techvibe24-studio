# ===================================================================================== TOPIC 2: SETS, COUNTING, PROBABILITY
chapter(2, 'Topic two. Sets, permutations and combinations, and probability. At least four questions in 2025, and you need only a handful of formulas.')

p = page('Sets, Counting and Probability: The Idea', 2)
beat(p, '''A set is a collection of different items. It's finite if you can finish counting it, and infinite if you never can. The union, A or B, has items in A, or B, or both. The intersection, A and B, has items in both. And the complement of A is everything not in A.''',
     Ell(1180, L(0) - 20, 360, 240, None, 'blue'), Ell(1400, L(0) - 20, 360, 240, None, 'red'),
     T(0, 'A', x=1260, y=L(2), size=40, font='bold', color='blue'), T(0, 'B', x=1660, y=L(2), size=40, font='bold', color='red'),
     HL(1405, L(0) + 30, 130, 140, 'yellow'), T(0, 'A ∩ B', x=1420, y=L(5) + 10, size=30, color='black'),
     *Bul(0, 'Set: finite or infinite'), *Bul(1, 'A ∪ B: in A or B or both'), *Bul(2, 'A ∩ B: in both'), *Bul(3, "A′: everything not in A"))
beat(p, '''A permutation is an arrangement, where order matters, like seating people in a row. A combination is a selection, where order does not matter, like picking a team of three. Ask yourself: if I swap two people, is it a new answer? If yes, it's a permutation.''',
     *Bul(6, 'Permutation = [r:arrangement] (order matters): seating in a row'),
     *Bul(7, 'Combination = [r:selection] (order does not matter): picking a team'),
     T(8, 'Test: swap two items. New answer? Then it is a permutation.', x=234, size=32, color='green'))
beat(p, '''Probability is favourable outcomes divided by all equally likely outcomes, so it's always between zero and one. Conditional probability, P of A given B, is the chance of A when you already know B happened. And Bayes' theorem works backwards: you see the result, and you find the chance it came from one particular source.''',
     *Bul(10, 'Probability = favourable ÷ total  (always between 0 and 1)'),
     *Bul(11, 'P(A | B) = chance of A when B has already happened'),
     *Bul(12, "Bayes: you see the result, find which source it came from"),
     Stamp(1560, 120, 'BASICS', rot=-6))

p = page('Formulas to Memorise: Sets, Counting, Probability', 2)
beat(p, '''Here are the formulas. For sets: the size of A union B is n of A plus n of B minus n of A intersection B, because the common part was counted twice. And a set with n elements has two to the power n subsets.''',
     T(0, 'n(A ∪ B) = n(A) + n(B) − n(A ∩ B)', size=36, color='black'),
     T(1, 'subsets of an n-element set = 2ⁿ', size=36, color='black'))
beat(p, '''For counting: n P r, arrangements, is n factorial over n minus r factorial. n C r, selections, is n factorial over r factorial times n minus r factorial. When letters repeat, divide by the factorial of each repeat count. And people around a round table can be arranged in n minus one factorial ways.''',
     T(3, 'nPr = n! ÷ (n − r)!          nCr = n! ÷ (r! (n − r)!)          nCr = nC(n − r)', size=34, color='blue'),
     T(4, 'repeated letters: n! ÷ (p! q! …)          round table: (n − 1)!', size=34, color='blue'))
beat(p, '''For probability: P of A union B is P A plus P B minus P of A and B. P of A given B is P of A and B, divided by P of B. And Bayes' theorem: the chance of source i, given the result, is P of source i times P of result given source i, divided by the same product added over all sources.''',
     T(6, 'P(A ∪ B) = P(A) + P(B) − P(A ∩ B)          P(A | B) = P(A ∩ B) ÷ P(B)', size=34, color='black'),
     T(7, 'Bayes:  P(Eᵢ | A) = P(Eᵢ) P(A | Eᵢ) ÷ Σ P(Eⱼ) P(A | Eⱼ)', size=36, font='bold', color='red'))
beat(p, '''And for the binomial distribution: the chance of exactly r successes in n trials is n C r times p to the r, times q to the n minus r, where q is one minus p. Its mean is n p, and its variance is n p q.''',
     T(9, 'Binomial: P(X = r) = nCr · pʳ · qⁿ⁻ʳ   (q = 1 − p)', size=34, color='blue'),
     T(10, 'mean = np          variance = npq', size=34, color='blue'),
     Stamp(1500, 120, 'MEMORISE', rot=-6))

p = page('PYQs 2025 Q16 and Q19: Factorials and Sets', 2)
beat(p, '''2025, question sixteen. If one over nine factorial plus one over ten factorial equals x over eleven factorial, find x. Options: one twenty-one, one twenty, twelve, twenty-four.''',
     *Q(0, '[2025 Q16]', 'If 1/9! + 1/10! = x/11!, find x.', ['121', '120', '12', '24'])[0])
beat(p, '''Multiply both sides by eleven factorial. Eleven factorial over nine factorial is eleven times ten, which is one ten. Eleven factorial over ten factorial is eleven. So x is one ten plus eleven, one twenty-one. Option one.''',
     T(4, '× 11! on both sides:  11!/9! + 11!/10! = x', size=34, color='blue'),
     T(5, '(11 × 10) + 11 = 110 + 11 = 121', size=34, color='blue'),
     *Ans(6, 'Answer: (1) 121'))
beat(p, '''Question nineteen: which of these sets is infinite? The solutions of x minus one times x minus two equals zero. The primes less than one ninety-nine. The solutions of x to the fifth minus one equals zero. Or the odd natural numbers.''',
     *Q(8, '[2025 Q19]', 'Which set is infinite?', ['solutions of (x−1)(x−2)=0', 'primes less than 199', 'solutions of x⁵ − 1 = 0', 'odd natural numbers'])[0])
beat(p, '''The first set is just one and two. Primes below one ninety-nine form a fixed list you can count. x to the fifth minus one equals zero has at most five solutions. But the odd natural numbers, one, three, five and so on, never end. Option four.''',
     T(12, '{1, 2} · a countable list · at most 5 solutions · 1, 3, 5, 7 … never ends', size=32, color='blue'),
     *Ans(13, 'Answer: (4) odd natural numbers'))

p = page('PYQ 2025 Q20: Three Coin Tosses', 2)
beat(p, '''Question twenty. A fair coin is tossed three times. Event A is exactly two heads. Event B is at most two tails. Find the probability of A union B. Options: one half, three eighths, one eighth, seven eighths.''',
     *Q(0, '[2025 Q20]', 'A fair coin is tossed 3 times. A = exactly two heads, B = at most two tails. Find P(A ∪ B).', ['1/2', '3/8', '1/8', '7/8'])[0])
beat(p, '''List all two to the power three, eight outcomes. Event A, exactly two heads, is H H T, H T H and T H H: three outcomes. Event B, at most two tails, is every outcome except T T T. That's seven outcomes.''',
     Cells(180, L(4) - 20, ['HHH', 'HHT', 'HTH', 'THH', 'HTT', 'THT', 'TTH', 'TTT'], cw=180, h=70, size=32),
     HL(362, L(4) - 18, 536, 66, 'yellow'), T(6, 'A = exactly two heads (3 outcomes, yellow)', size=32, color='black'),
     HL(1442, L(4) - 18, 176, 66, 'pink'), T(7, 'B = everything except TTT (7 outcomes)', size=32, color='black'))
beat(p, '''Now notice: every outcome in A has only one tail, so A sits completely inside B. When one event is inside another, the union is just the bigger event. So P of A union B equals P of B, which is seven eighths. Option four.''',
     T(9, 'A is inside B,  so  A ∪ B = B', size=36, color='blue'),
     T(10, 'P(A ∪ B) = P(B) = 7/8', size=36, color='blue'),
     *Ans(12, 'Answer: (4) 7/8'), Stamp(1500, 120, 'LIST IT', rot=-6))

p = page("PYQ 2025 Q34: Bayes' Theorem", 2)
beat(p, '''Question thirty-four, a classic Bayes question. Bag A has three red and four black balls. Bag B has five red and six black. A bag is chosen at random, and a red ball is drawn. What's the probability it came from bag B? Options: thirty-five over sixty-eight, seven over thirty-eight, fourteen over thirty-seven, thirty-four over forty-three.''',
     *Q(0, '[2025 Q34]', 'Bag A: 3 red, 4 black. Bag B: 5 red, 6 black. A bag is picked at random and a red ball is drawn. Find P(it came from B).', ['35/68', '7/38', '14/37', '34/43'])[0])
beat(p, '''Draw the tree. Each bag has a half chance of being picked. From bag A, red has chance three out of seven. From bag B, red has chance five out of eleven.''',
     Box(240, L(6) - 10, 200, 70, 'Start', 'black', size=32),
     Arr(440, L(6) + 10, 700, L(5) - 10, 'blue', '1/2', ly=-16), Arr(440, L(6) + 40, 700, L(8) + 10, 'blue', '1/2', ly=30),
     Box(700, L(5) - 50, 200, 70, 'Bag A', 'blue', size=32), Box(700, L(8) - 30, 200, 70, 'Bag B', 'red', size=32),
     Arr(900, L(5) - 15, 1140, L(5) - 15, 'blue', '3/7'), Arr(900, L(8) + 5, 1140, L(8) + 5, 'red', '5/11'),
     Box(1140, L(5) - 50, 180, 70, 'red', 'blue', size=32), Box(1140, L(8) - 30, 180, 70, 'red', 'red', size=32))
beat(p, '''Bayes says: the B path, divided by all red paths. The halves cancel, so it's five elevenths, over three sevenths plus five elevenths. Over seventy-seven, that's thirty-five, over thirty-three plus thirty-five, which is sixty-eight. So the answer is thirty-five over sixty-eight. Option one.''',
     T(10, 'P(B | red) = (½ × 5/11) ÷ (½ × 3/7 + ½ × 5/11)', size=34, color='black'),
     T(11, '= (5/11) ÷ (3/7 + 5/11) = (35/77) ÷ (68/77) = 35/68', size=34, color='blue'),
     *Ans(13, 'Answer: (1) 35/68'), Stamp(1500, 120, 'BAYES', rot=-6))

p = page('Practice: Arrangements and Dice', 2)
beat(p, '''Two practice questions. In how many ways can the letters of BANANA be arranged? There are six letters, but A repeats three times and N repeats two times. So it's six factorial over three factorial times two factorial: seven twenty over twelve, which is sixty.''',
     T(0, '[Practice]', size=28, font='bold', color='green'),
     T(1, 'Arrangements of BANANA?', size=36, font='bold', color='black'),
     T(2, '6 letters: A × 3, N × 2, B × 1', size=34, color='blue'),
     T(3, '6! ÷ (3! × 2!) = 720 ÷ 12 = 60', size=34, color='blue'), *Ans(4, 'Answer: 60'))
beat(p, '''Second: two dice are thrown. What's the probability that the sum is eight? The pairs are two-six, three-five, four-four, five-three, and six-two. That's five out of thirty-six outcomes, so five over thirty-six.''',
     T(7, '[Practice]', size=28, font='bold', color='green'),
     T(8, 'Two dice are thrown. P(sum = 8)?', size=36, font='bold', color='black'),
     T(9, '(2,6) (3,5) (4,4) (5,3) (6,2) = 5 outcomes out of 6 × 6 = 36', size=34, color='blue'),
     *Ans(10, 'Answer: 5/36'))
