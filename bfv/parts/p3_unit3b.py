# ===================================================================================== CH 11: HIDDEN MARKOV MODELS
p = chapter(11)

p = page('Markov Chains', 11)
beat(p, '''Before hidden Markov models, let's understand plain Markov chains. A Markov chain is a sequence of states where the next state depends only on the current state, not on the whole history. That's the Markov property. The model is just a table of transition probabilities, a k l: the probability of going from state k to state l.''',
     T(0, '[h:Markov chain]: next state depends [h:only on the current state] (Markov property)', size=34, color='black'),
     T(1, 'transition probability  aₖₗ = P(xᵢ = l | xᵢ₋₁ = k);   each row of the table sums to 1', size=32))
beat(p, '''The probability of a whole sequence is the start probability of the first letter, times the transition probabilities along the way. For example, in DNA: P of A C G equals P of A, times a A C, times a C G.''',
     Box(180, L(3) - 10, 1500, 90, None, 'red', fill='pink'),
     T(3, 'P(x) = P(x₁) · Π aₓᵢ₋₁ₓᵢ        e.g.  P(ACG) = P(A) · a_AC · a_CG', x=210, y=L(3) + 30, size=34, color='black'))
beat(p, '''A classic use: CpG islands. In the human genome, a C followed by a G is rare, because the C is often chemically changed and then mutates. But near the start of many genes there are regions, a few hundred bases long, rich in C G pairs. These are CpG islands. We can train one Markov chain on islands and one on normal DNA, and score a sequence by the log-odds of the two models: positive means island.''',
     T(5, '[h:CpG islands]: regions rich in "CG" pairs, often near the start of genes', size=32, color='black'),
     T(6, 'Train 2 chains (+ island, - normal).  Score S(x) = log [ P(x | +) / P(x | -) ]  > 0 -> island', size=31),
     T(8, 'Problem: a long sequence has islands [h:inside] it. Where exactly? -> we need hidden states', size=32, color='red'))

p = page('Hidden Markov Models', 11)
cF, cL = (560, 560), (1100, 560)
beat(p, '''In a hidden Markov model, or HMM, the states are hidden. We only see the symbols they emit. The classic teaching example is the occasionally dishonest casino. A casino uses a fair die most of the time, but sometimes secretly switches to a loaded die, which rolls a six half the time. We see the rolls, but not which die was used.''',
     T(0, '[h:HMM]: hidden states emit visible symbols.   We see the rolls, not the die.', size=34, color='black'),
     Ell(cF[0] - 70, cF[1] - 70, 140, 140, 'Fair', 'blue', size=34), Ell(cL[0] - 70, cL[1] - 70, 140, 140, 'Loaded', 'red', size=30))
beat(p, '''The model has three parts. Transition probabilities: the fair die stays fair with probability zero point nine five, and switches to loaded with zero point zero five. The loaded die stays loaded with zero point nine, and switches back with zero point one. Emission probabilities: the fair die gives each face with probability one sixth. The loaded die gives six with probability one half, and each other face with one tenth. And start probabilities: half and half.''',
     Arr(635, 530, 1025, 530, 'black', '0.05', ly=-14), Arr(1025, 600, 635, 600, 'black', '0.10', ly=34),
     Arr(cF[0] - 40, cF[1] - 72, cF[0] + 40, cF[1] - 72, 'black', '0.95', ly=-60, curve=-110),
     Arr(cL[0] - 40, cL[1] - 72, cL[0] + 40, cL[1] - 72, 'black', '0.90', ly=-60, curve=-110),
     Box(380, 680, 360, 110, 'P(1..6) = 1/6 each', 'blue', size=28), Box(920, 680, 360, 110, 'P(6) = 1/2,  P(1..5) = 1/10', 'red', size=26),
     T(12, 'Parts: [h:transitions] aₖₗ,  [h:emissions] eₖ(b),  [h:start] probabilities (½, ½)', size=32, color='black'))
beat(p, '''In biology, the hidden states could be: inside a CpG island or not; exon, intron or intergenic, for gene finding; or match, insert and delete, for aligning to a protein family. The maths is exactly the same as the casino.''',
     T(13, 'Biology: island / not;  exon / intron (gene finding);  match / insert / delete (profiles)', size=31, color='green'))

p = page('Three Problems & the Viterbi Algorithm', 11)
beat(p, '''There are three classic problems for HMMs. Decoding: given the rolls, what's the most likely sequence of hidden states? That's solved by the Viterbi algorithm. Evaluation: what's the total probability of the rolls? That's the forward algorithm. And learning: how do we find the probabilities from data? That's Baum-Welch.''',
     Tab(180, 236, [330, 760, 450], 60, [['Problem', 'Question', 'Algorithm'], ['Decoding', 'most likely hidden path π* for x?', 'Viterbi'], ['Evaluation', 'total probability P(x)?', 'Forward (and backward)'],
                                         ['Learning', 'estimate aₖₗ and eₖ(b) from data?', 'Baum-Welch (EM)']], color='blue', size=31, fills={(1, 2): 'yellow'}))
beat(p, '''Viterbi is dynamic programming again. v k of i is the probability of the most likely path that ends in state k at position i. To extend to the next position in state l: take the best previous state k, by v k times a k l, then multiply by the emission e l of the next symbol. At the end, pick the best final state, and trace back the pointers.''',
     Box(180, L(6) - 10, 1500, 90, None, 'red', fill='pink'),
     T(6, '[k:vₗ(i+1) = eₗ(xᵢ₊₁) · maxₖ ( vₖ(i) · aₖₗ )]        start: vₖ(1) = startₖ · eₖ(x₁)', x=210, y=L(6) + 30, size=33, color='black'),
     T(8, 'End: best final state, then [h:traceback] the pointers.   Time O(N²L): N states, L symbols', size=32, color='black'),
     T(9, 'Long sequences: products get tiny -> use [h:log probabilities] (sums instead of products)', size=31, color='green'))

p = page('Viterbi: Numerical', 11)
V, vpath = viterbi(ROLLS); Fw, Px = forward(ROLLS)
r5 = lambda v: f'{v:.4f}' if v >= .001 else f'{v:.5f}'
beat(p, f'''Let's decode the rolls six, two, six. Position one, roll six. v Fair is the start half times one sixth: zero point zero eight three three. v Loaded is half times a half: zero point two five.''',
     T(0, 'Rolls x = 6, 2, 6.   Find the most likely sequence of dice.', size=34, color='black'),
     T(1, 'i = 1 (roll 6):  v_F = ½ × ⅙ = 0.0833,   v_L = ½ × ½ = [h:0.25]', size=32, color='blue'))
beat(p, f'''Position two, roll two. For Fair: the best way in is from Fair, zero point zero eight three three times zero point nine five, zero point zero seven nine two, which beats coming from Loaded, zero point two five times zero point one, zero point zero two five. Times one sixth: zero point zero one three two.
For Loaded: from Loaded is best, zero point two five times zero point nine is zero point two two five. Times the emission of two from the loaded die, one tenth: zero point zero two two five.''',
     T(3, 'i = 2 (roll 2):  v_F = ⅙ × max(0.0833×0.95, 0.25×0.10) = ⅙ × 0.0792 = 0.0132   (from F)', size=30, color='black'),
     T(4, '                         v_L = 0.1 × max(0.0833×0.05, 0.25×0.90) = 0.1 × 0.225 = [h:0.0225]   (from L)', size=30, color='black'))
beat(p, f'''Position three, roll six. Fair: zero point zero one three two times zero point nine five is best, times one sixth: zero point zero zero two one. Loaded: zero point zero two two five times zero point nine is best, times a half: zero point zero one zero one.
Loaded is larger at the end. Tracing back, Loaded came from Loaded, which came from Loaded. So the most likely path is L L L: the loaded die all three times. Even the roll of two is explained as a loaded roll, because switching dice is unlikely.''',
     T(6, 'i = 3 (roll 6):  v_F = ⅙ × max(0.0132×0.95, 0.0225×0.10) = 0.0021', size=30, color='black'),
     T(7, '                         v_L = ½ × max(0.0132×0.05, 0.0225×0.90) = [h:0.0101]', size=30, color='black'),
     Tab(180, L(9) - 10, [200, 260, 260, 260], 54, [['state', 'i=1 (6)', 'i=2 (2)', 'i=3 (6)'], ['F'] + [r5(V[i]['F']) for i in range(3)], ['L'] + [r5(V[i]['L']) for i in range(3)]],
         color='blue', size=30, fills={(2, 1): 'yellow', (2, 2): 'yellow', (2, 3): 'yellow'}),
     T(0, f'Viterbi path = [h:{vpath}]', x=1240, y=L(10), size=40, font='bold', color='red'),
     T(0, '(switching is unlikely)', x=1240, y=L(11), size=30, color='black'),
     Stamp(1500, L(13), 'NUMERICAL', rot=-6))

p = page('Forward Algorithm & Posterior: Numerical', 11)
Bw = backward(ROLLS); post = [Fw[i]['L'] * Bw[i]['L'] / Px for i in range(3)]
beat(p, '''Viterbi gives the single best path. But many paths are possible. The forward algorithm adds up the probabilities of all paths, giving the total probability of the rolls, P of x. It's the same as Viterbi, with the max replaced by a sum.''',
     Box(180, L(0) - 10, 1500, 90, None, 'red', fill='pink'),
     T(0, '[k:fₗ(i+1) = eₗ(xᵢ₊₁) · Σₖ fₖ(i) · aₖₗ]          P(x) = Σₖ fₖ(L)', x=210, y=L(0) + 30, size=34, color='black'))
beat(p, f'''For our rolls: position one is the same as Viterbi. Position two, Fair: one sixth times the sum of zero point zero seven nine two and zero point zero two five, giving zero point zero one seven four. Loaded: zero point one times the sum of zero point zero zero four two and zero point two two five: zero point zero two two nine. Position three: Fair zero point zero zero three one, Loaded zero point zero one zero seven. Adding them: P of x equals zero point zero one three nine.''',
     Tab(180, L(2), [200, 260, 260, 260], 54, [['state', 'i=1 (6)', 'i=2 (2)', 'i=3 (6)'], ['f_F'] + [r5(Fw[i]['F']) for i in range(3)], ['f_L'] + [r5(Fw[i]['L']) for i in range(3)]],
         color='blue', size=30),
     T(0, f'P(x) = {Fw[2]["F"]:.4f} + {Fw[2]["L"]:.4f} = [h:{Px:.4f}]', x=1240, y=L(3), size=32, color='black'))
beat(p, f'''With a backward algorithm, which runs from the end, we can find the posterior probability of each state at each position: the probability that the die was loaded at roll i, considering all paths. It's f times b divided by P of x. Here, the die was loaded with probability eighty-one percent at roll one, seventy-seven at roll two, and seventy-seven at roll three. Posterior decoding gives a confidence for every position, which Viterbi can't.''',
     T(7, 'Backward: bₖ(i) = Σₗ aₖₗ · eₗ(xᵢ₊₁) · bₗ(i+1).    Posterior: [h:P(πᵢ = k | x) = fₖ(i) · bₖ(i) / P(x)]', size=30, color='black'),
     Tab(180, L(8), [300, 220, 220, 220], 54, [['', 'roll 1', 'roll 2', 'roll 3'], ['P(Loaded | x)'] + [f'{100 * v:.0f}%' for v in post]], color='blue', size=31,
         fills={(1, 1): 'yellow', (1, 2): 'yellow', (1, 3): 'yellow'}),
     T(11, 'Posterior gives a [h:confidence for every position]; Viterbi gives only one path', size=32, color='green'))

p = page('Training HMMs: Baum-Welch', 11)
beat(p, '''Where do the probabilities come from? If we know the hidden states in the training data, like annotated genes, we simply count. a k l is the number of k to l transitions divided by all transitions out of k. And e k of b is the number of times k emitted b, divided by all emissions from k. Pseudocounts are added so nothing is zero.''',
     T(0, 'Paths known (labelled data): [h:count and divide]', size=34, color='black'),
     T(1, 'aₖₗ = Aₖₗ / Σₗ\' Aₖₗ\'        eₖ(b) = Eₖ(b) / Σ_b\' Eₖ(b\')        (+ pseudocounts so nothing is 0)', x=220, size=31))
beat(p, '''If the paths are unknown, we use the Baum-Welch algorithm, a form of expectation maximisation. Start with a guess. Use forward and backward to find the expected number of each transition and emission. Re-estimate the probabilities from those expected counts. Repeat until the likelihood stops improving. It always increases the likelihood, but may get stuck in a local maximum, so try several starting guesses.''',
     T(3, 'Paths unknown: [h:Baum-Welch] (EM):', size=34, color='black'),
     Flow(200, L(4) - 20, ['guess a, e', 'forward + backward:\nexpected counts', 're-estimate\na, e', 'repeat until\nno gain'], w=330, h=100, gap=70, color='blue', size=27),
     T(8, 'Likelihood never decreases, but may stop at a [r:local maximum] -> try several starts', size=31, color='black'),
     T(9, 'Faster alternative: [h:Viterbi training] (count along the Viterbi path)', size=31),
     Stamp(1500, L(11), '3 PROBLEMS', rot=-6))

# ===================================================================================== CH 12: PAIR HMMs
p = chapter(12, 'Chapter twelve. Pair hidden Markov models.')

p = page('Pair HMMs', 12)
cM, cX, cY = (900, 520), (520, 700), (1280, 700)
beat(p, '''A pair HMM generates two sequences at once, already aligned. It has three main states. State M emits a pair of letters, a from x and b from y, aligned to each other, with probability p a b. State X emits a letter from x only, aligned to a gap, with probability q a. State Y emits a letter from y only.''',
     T(0, '[h:Pair HMM]: emits an [h:aligned pair] of sequences.  An alignment = a path through the states.', size=33, color='black'),
     Ell(cM[0] - 80, cM[1] - 70, 160, 140, 'M', 'red', size=44), Ell(cX[0] - 70, cX[1] - 60, 140, 120, 'X', 'blue', size=40), Ell(cY[0] - 70, cY[1] - 60, 140, 120, 'Y', 'blue', size=40),
     T(0, 'emits xᵢ, yⱼ: p(xᵢ, yⱼ)', x=cM[0] + 100, y=cM[1] + 10, size=26, color='red'),
     T(0, 'emits xᵢ, gap: q(xᵢ)', x=cX[0] - 330, y=cX[1] + 100, size=26, color='blue'), T(0, 'emits gap, yⱼ: q(yⱼ)', x=cY[0] - 60, y=cY[1] + 100, size=26, color='blue'))
beat(p, '''The transitions are: from M, go to X or to Y with probability delta each, which opens a gap. Stay in X or Y with probability epsilon, which extends the gap. And tau is the probability of ending. So M stays in M with one minus two delta minus tau.''',
     Arr(cM[0] - 80, cM[1] + 30, cX[0] + 60, cX[1] - 40, 'black', 'δ', lx=-20, ly=-10), Arr(cM[0] + 80, cM[1] + 30, cY[0] - 60, cY[1] - 40, 'black', 'δ', lx=20, ly=-10),
     Arr(cX[0] + 70, cX[1] - 5, cM[0] - 60, cM[1] + 60, 'grey', '1-ε-τ', lx=40, ly=40), Arr(cY[0] - 70, cY[1] - 5, cM[0] + 60, cM[1] + 60, 'grey', '1-ε-τ', lx=-40, ly=40),
     Arr(cM[0] - 40, cM[1] - 72, cM[0] + 40, cM[1] - 72, 'black', '1-2δ-τ', ly=-62, curve=-110),
     Arr(cX[0] - 72, cX[1] - 30, cX[0] - 72, cX[1] + 30, 'black', 'ε', lx=-60, ly=10, curve=110),
     Arr(cY[0] + 72, cY[1] - 30, cY[0] + 72, cY[1] + 30, 'black', 'ε', lx=60, ly=10, curve=-110),
     T(13, 'δ = gap open,  ε = gap extend,  τ = end.     Compare: 3 states = Gotoh\'s 3 tables!', size=32, color='black'))

p = page('From Pair HMM to Scores: Numerical', 12)
add, dd, ee = pairhmm_scores(**PH)
d_, e_, t_, h_ = PH['delta'], PH['eps'], PH['tau'], PH['eta']
beat(p, f'''The most probable path through a pair HMM, found by Viterbi, is the best alignment. And if we take logs, and compare against a random model where the two sequences are unrelated, the Viterbi algorithm becomes exactly Gotoh's affine-gap alignment, with these scores. The substitution score is log of p a b over q a q b, plus a constant. The gap open penalty d and extension penalty e come from delta, epsilon, tau, and eta, the random model's end probability.''',
     T(0, 'Viterbi on a pair HMM (log-odds vs a random model) = [h:affine-gap alignment] (Durbin et al.):', size=31, color='black'),
     Box(180, L(1) - 10, 1500, 200, None, 'red', fill='pink'),
     T(1, "s(a, b) = log [ pₐᵦ / (qₐ qᵦ) ]  +  log [ (1 - 2δ - τ) / (1 - η)² ]", x=210, y=L(1) + 30, size=32, color='black'),
     T(2, "d = - log [ δ (1 - ε - τ) / ((1 - η)(1 - 2δ - τ)) ]", x=210, y=L(2) + 30, size=32, color='black'),
     T(3, "e = - log [ ε / (1 - η) ]", x=210, y=L(3) + 30, size=32, color='black'))
beat(p, f'''Numerical: let delta be zero point zero five, epsilon zero point five, tau zero point zero one, and eta zero point zero one. One minus two delta minus tau is zero point eight nine. In bits, using log base two: the constant added to every substitution score is log two of zero point eight nine over zero point nine nine squared: minus zero point one four. The gap open penalty d is minus log two of zero point zero five times zero point four nine, over zero point nine nine times zero point eight nine: five point one seven bits. And the extension penalty e is minus log two of zero point five over zero point nine nine: zero point nine nine bits.
So a small delta gives a large opening cost, and a large epsilon gives a cheap extension: exactly the affine behaviour we wanted.''',
     T(6, f'δ = {d_}, ε = {e_}, τ = {t_}, η = {h_}   ->   1 - 2δ - τ = {1 - 2 * d_ - t_:.2f}   (logs base 2, bits)', size=31, color='black'),
     T(7, f'constant = log₂(0.89 / 0.99²) = [h:{add:.2f}]', x=220, size=31, color='black'),
     T(8, f'd = -log₂( 0.05 × 0.49 / (0.99 × 0.89) ) = -log₂(0.0278) = [h:{dd:.2f} bits]', x=220, size=31, color='black'),
     T(9, f'e = -log₂( 0.5 / 0.99 ) = [h:{ee:.2f} bits]', x=220, size=31, color='black'),
     T(11, 'small δ -> expensive to open;   large ε -> cheap to extend   (affine!)', size=32, color='green'))
beat(p, f'''One more: the probability of one particular path. For the alignment A G over A dash: start in M with zero point eight nine, emit A A with probability, say, zero point one five; move to X with delta, zero point zero five; emit G with q G, zero point two five; then end with tau, zero point zero one. Multiply: one point six seven times ten to the minus five.''',
     T(13, 'Path for  A G / A - :  (1-2δ-τ)·p_AA · δ·q_G · τ = 0.89 × 0.15 × 0.05 × 0.25 × 0.01 = [h:1.67 × 10⁻⁵]', size=29, color='black'),
     Stamp(1500, L(10), 'NUMERICAL', rot=-6))

p = page('Full Probability & Posterior Alignment', 12)
beat(p, '''Here's the real advantage of the probabilistic view. Instead of only the best alignment, the forward algorithm on a pair HMM adds up the probabilities of all possible alignments. That gives P of x and y: how likely the two sequences are to be related, whatever the exact alignment. For distant relatives, where the best alignment is uncertain, this is a more reliable test of homology than a single score.''',
     T(0, 'Forward on a pair HMM:  [h:P(x, y) = Σ over all alignments P(x, y, alignment)]', size=33, color='black'),
     T(1, '-> are x and y related, [h:whatever the exact alignment]?  (better for distant relatives)', size=31))
beat(p, '''With forward and backward together, we get the posterior probability that x i is aligned to y j: f of i, j times b of i, j, divided by P of x, y. This tells us how reliable each column of an alignment is. A column with posterior zero point nine nine is solid; one with zero point three is a guess.
Alignment tools like ProbCons use these posteriors to build the maximum expected accuracy alignment.''',
     Box(180, L(3) - 10, 1500, 90, None, 'red', fill='pink'),
     T(3, '[k:P(xᵢ ◇ yⱼ | x, y) = f(i, j) · b(i, j) / P(x, y)]      (◇ = aligned to each other)', x=210, y=L(3) + 30, size=33, color='black'),
     T(5, 'Posterior 0.99 -> reliable column;   0.3 -> uncertain.   Used by ProbCons (max expected accuracy)', size=31),
     Tab(180, L(7), [480, 520, 520], 58, [['', 'Score-based (NW, SW)', 'Pair HMM'], ['Parameters', 'chosen by hand', 'probabilities, can be [h:trained]'],
                                         ['Output', 'one best alignment', 'best + all alignments + posteriors'], ['Homology test', 'one score', 'P(x, y) over all alignments']],
         color='blue', size=29),
     Stamp(1500, L(12), 'ADVANTAGES', rot=-6))

# ===================================================================================== CH 13: SPLICED ALIGNMENT
p = chapter(13)

p = page('The Gene Prediction Problem', 13)
beat(p, '''Recall that eukaryotic genes are split into exons and introns. Given a long piece of genomic DNA, where are the exons? This is the gene prediction problem. There are two approaches. Statistical gene finders, like GENSCAN, use HMMs trained on what exons, introns and splice sites look like. Similarity-based gene finders use a related protein or mRNA that we already know.''',
     T(0, '[h:Gene prediction]: find the exons in a long genomic DNA sequence', size=34, color='black'),
     T(1, '1. [h:Statistical]: HMMs of exons, introns, splice sites (GENSCAN)', x=220, size=32),
     T(2, '2. [h:Similarity-based]: use a related known protein / mRNA (the target)', x=220, size=32))
beat(p, '''Spliced alignment, by Gelfand, Mironov and Pevzner in 1996, is the similarity-based approach. First, find candidate exons: blocks of the genome between possible splice sites, an A G before and a G T after. Many candidates are false. The problem: choose a chain of non-overlapping candidate exons, in order, whose joined sequence best matches the target protein or mRNA.''',
     T(4, '[h:Spliced alignment] (Gelfand, Mironov & Pevzner, 1996):', size=34, color='black'),
     *Bul(5, 'candidate exons = blocks between possible splice sites (...AG | block | GT...)', size=31),
     *Bul(6, 'choose a [h:chain of non-overlapping blocks], in order, whose joined sequence', size=31),
     T(7, 'best matches the [h:target] (a related protein or mRNA)', x=234, size=31),
     Box(180, L(9) - 10, 1520, 90, None, 'red', fill='pink'),
     T(9, 'Simplified version first: [k:exon chaining] (each block has a weight = how well it matches)', x=210, y=L(9) + 30, size=32, color='black'),
     Stamp(1500, L(12), 'PROBLEM', rot=-6))

p = page('Exon Chaining: Numerical', 13)
ex, bests, total, chain = exon_chain(EXONS)
X = lambda pos: 260 + (pos - 1) * 68
beat(p, '''First, a simpler version called exon chaining. Each candidate exon is an interval from position l to position r, with a weight w: how well it matches the target. Find a set of non-overlapping intervals with the largest total weight. Here are eight candidates, on positions one to sixteen.''',
     T(0, 'Exon chaining: choose [h:non-overlapping] intervals with [h:maximum total weight]', size=34, color='black'),
     *[T(0, str(k), x=X(k) - 8, y=L(1) + 20, size=24, color='grey') for k in range(1, 17)],
     Ln([(X(1) - 20, L(1) + 30), (X(16) + 20, L(1) + 30)], 'grey', 2),
     *[Box(X(l) - 22, L(2) + 46 * i - 6, X(r) - X(l) + 44, 38, f'{l}-{r}: w={w}', 'blue', size=22) for i, (l, r, w) in enumerate(ex)])
beat(p, f'''Sort the intervals by their right end. For each interval, its best chain score is its own weight plus the best score of any interval that ends before it starts. Interval two to three: just three. One to five: five. Four to eight: its weight six plus the best chain ending before four, which is three: nine. Seven to nine: three plus five: eight. Six to ten: four plus five: nine. Nine to twelve: seven plus nine: sixteen. Eleven to fifteen: three plus nine: twelve. Thirteen to sixteen: four plus sixteen: twenty.''',
     Tab(1380, L(2) - 6, [160, 150], 46, [['interval', 'best']] + [[f'{l}-{r}', b] for (l, r, w), b in zip(ex, bests)], color='black', size=24, fills={(8, 1): 'yellow'}),
     T(11, 'best(I) = w(I) + max { best(J) : J ends before I starts }   (sorted by right end)', size=31, color='black'))
beat(p, f'''The maximum is twenty. Tracing back, the chain is: two to three, four to eight, nine to twelve, and thirteen to sixteen. Three plus six plus seven plus four: twenty. This is a longest path problem in a directed acyclic graph, solved in time linear in the number of intervals, after sorting.''',
     *[HL(X(l) - 20, L(2) + 46 * ex.index((l, r, w)) - 4, X(r) - X(l) + 40, 34, 'yellow') for l, r, w in chain],
     T(12, f'Best chain: 2-3, 4-8, 9-12, 13-16  ->  3 + 6 + 7 + 4 = [h:{total}]', size=33, color='red'),
     T(13, '= longest path in a DAG;  O(n log n) with sorting', size=31, color='green'))

p = page('Spliced Alignment: The DP', 13)
beat(p, '''Exon chaining uses fixed weights. Spliced alignment is smarter: it aligns the target across the chosen blocks, letting the alignment flow from the end of one block into the start of the next. Let S of i, j, B be the best score of aligning the target's first j letters to a chain of blocks ending inside block B at genome position i.''',
     T(0, 'S(i, j, B) = best score: target y₁..yⱼ vs a chain of blocks [h:ending at position i of block B]', size=32, color='black'))
beat(p, '''Inside a block, it's ordinary alignment: from i minus one in the same block, by a match, a gap in the genome, or a gap in the target. But if i is the first position of block B, the previous position can be the last position of any block B prime that ends before B starts. That jump is the splice: the intron is skipped for free.''',
     Box(180, L(2) - 10, 1520, 250, None, 'red', fill='pink'),
     T(2, 'if i is [k:not the first] position of B:   S(i, j, B) = max { S(i-1, j-1, B) + s(gᵢ, yⱼ),  S(i-1, j, B) - d,  S(i, j-1, B) - d }', x=210, y=L(2) + 30, size=26, color='black'),
     T(3, 'if i [k:is the first] position of B:', x=210, y=L(3) + 30, size=28, color='black'),
     T(4, 'S(i, j, B) = max over blocks B\' ending before B { S(last(B\'), j-1, B\') + s(gᵢ, yⱼ),  S(last(B\'), j, B\') - d }', x=240, y=L(4) + 30, size=26, color='black'),
     T(5, '-> the jump from B\' to B skips the intron [h:for free]', x=240, y=L(5) + 30, size=28, color='black'))
beat(p, '''The answer is the best S at the last position of any block, with j equal to the target length. The simple version takes time proportional to the genome length times the target length times the number of blocks; clever bookkeeping reduces this. Tools such as PROCRUSTES, and later Exonerate and GeneWise, use this idea to map proteins and mRNAs onto genomes.''',
     T(8, 'Answer: max S(last(B), m, B).   Time ≈ O(genome × target × blocks), improved with bookkeeping', size=31, color='black'),
     T(9, 'Tools: PROCRUSTES (the original), GeneWise, Exonerate', size=31, color='green'),
     Stamp(1500, L(11), 'RECURRENCE', rot=-6))

# ===================================================================================== CH 14: SPACE-EFFICIENT ALIGNMENT
p = chapter(14)

p = page('The Memory Problem', 14)
beat(p, '''Needleman-Wunsch needs a table of n times m cells. For two bacterial genomes of a million bases each, that's ten to the power twelve cells. At even one byte per cell, that's a terabyte of memory. Time is fine, but memory is the problem.''',
     T(0, 'NW needs n × m cells.  Two sequences of 10⁶ bases -> 10¹² cells -> [r:1 terabyte] (1 byte/cell)', size=32, color='black'),
     Tab(180, L(5) + 10, [300, 360, 420], 58, [['n = m', 'cells', 'memory (1 byte/cell)'], ['1,000', '10⁶', '1 MB'], ['100,000', '10¹⁰', '10 GB'], ['1,000,000', '10¹²', '1 TB']],
         color='blue', size=30, fills={(3, 2): 'pink'}))
beat(p, '''Notice that to compute one column, we only need the previous column. So if we only want the score, we can keep just two columns: order n memory. The problem is the traceback: to find the alignment itself, we normally need the whole table. Hirschberg's trick, from 1975, gets the alignment in linear space too.''',
     T(2, 'Score only: keep [h:2 columns] -> O(n) memory.   But traceback needs the whole table...', size=32, color='black'),
     T(3, "Hirschberg (1975; Myers & Miller 1988 for alignment): the alignment in [h:linear space]", size=32, color='red'))

p = page("Hirschberg's Divide and Conquer", 14)
beat(p, '''Split x at its middle row. The optimal path must cross the middle row somewhere, at some column j. To find it, compute forward scores from the top-left corner down to the middle row, using linear space. Then compute backward scores from the bottom-right corner up to the middle row, by aligning the reversed suffixes. Add them for each j.''',
     T(0, '1. Forward scores: source -> middle row, for every column j   (linear space)', size=32, color='black'),
     T(1, '2. Backward scores: sink -> middle row, on the [h:reversed] suffixes', size=32, color='black'),
     T(2, '3. [h:middle node] = the j with the largest  forward(j) + backward(j)', size=32, color='black'),
     Box(1180, L(4), 520, 380, None, 'black'), Ln([(1180, L(4) + 190), (1700, L(4) + 190)], 'red', 3),
     Ell(1180 + 300 - 14, L(4) + 190 - 14, 28, 28, None, 'red', fill='pink'),
     Box(1180, L(4), 300, 190, None, 'blue', fill='sky'), Box(1480, L(4) + 190, 220, 190, None, 'green', fill='green'),
     T(0, 'middle row', x=1720, y=L(4) + 200, size=26, color='red'))
beat(p, '''That middle node lies on an optimal path. Now recurse on two smaller problems: the top-left part, from the source to the middle node, and the bottom-right part, from the middle node to the sink. Each level of recursion halves the area. The total work is n m, plus n m over two, plus n m over four, and so on, which is at most two n m. So the time is still order n m, but the memory is only order n plus m.''',
     T(5, '4. Recurse on the two blue / green parts', size=32, color='black'),
     T(7, 'Work = nm + nm/2 + nm/4 + ... ≤ [h:2nm]', size=33, color='black'),
     T(8, 'Time [h:O(nm)],  space [h:O(n + m)]', size=36, color='red'),
     Stamp(900, L(11), 'KEY IDEA', rot=-6))

p = page("Hirschberg: Numerical", 14)
mid, fwd, bwd, tot = hirschberg_mid(HB_X, HB_Y)
beat(p, f'''Let's find the middle node for the LCS of A T C T G A T and T G C A T A. Split x after three letters: the top half is A T C, and the bottom half is T G A T. Forward: the LCS of A T C with each prefix of y. For the empty prefix it's zero; for T, one; T G, one; T G C, two; and it stays two.''',
     T(0, f'x = {HB_X} (split: top "{HB_X[:mid]}" | bottom "{HB_X[mid:]}"),  y = {HB_Y},  LCS scoring', size=31, color='black'),
     Tab(180, L(2), [460] + [120] * 7, 58, [['prefix of y (j)'] + [f"{HB_Y[:j] or 'ε'}" for j in range(7)],
                                           ['forward: LCS("ATC", y₁..ⱼ)'] + fwd], color='blue', size=27))
beat(p, f'''Backward: the LCS of T G A T with each suffix of y, starting after j. After zero letters, the suffix is the whole of y, T G C A T A, with LCS four. Then three, two, two, two, one, and zero for the empty suffix.''',
     Tab(180, L(2) + 116, [460] + [120] * 7, 58, [['backward: LCS("TGAT", yⱼ₊₁..)'] + bwd, ['sum'] + tot], color='blue', size=27, hdr=False,
         fills={(1, 5): 'yellow'}))
beat(p, f'''Add them: four, four, three, four, four, three, two. The largest sum is four, which is the length of the full LCS, as it must be. Several columns tie; we can pick any, say j equals four. So the optimal path crosses the middle at the node after A T C and T G C A. Now we solve two small problems: A T C with T G C A, which has LCS two; and T G A T with T A, which has LCS two. Two plus two is four. Correct.''',
     T(7, f'max sum = [h:{max(tot)}] = LCS length ✓   (ties: pick j = 4)', size=33, color='black'),
     T(8, 'middle node: after "ATC" and "TGCA"', size=32, color='red'),
     T(9, 'Recurse:  LCS("ATC", "TGCA") = 2   and   LCS("TGAT", "TA") = 2   ->   2 + 2 = 4 ✓', size=32, color='black'),
     Stamp(1500, L(11), 'NUMERICAL', rot=-6))
