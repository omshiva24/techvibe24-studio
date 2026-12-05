# ===================================================================================== CH 6: SEQUENCE COMPARISON
p = chapter(6, 'Unit three: sequences. Chapter six. Sequence comparison: the problem.')

p = page('Why Compare Sequences?', 6)
beat(p, '''The most common task in bioinformatics is comparing sequences. Why? Because when a new gene is sequenced, we usually don't know what it does. But if it looks very similar to a gene whose function we already know, it probably does something similar. Similar sequence suggests a common ancestor, and similar function.''',
     T(0, 'New gene, unknown function  ->  compare with known genes  ->  similar? then [h:probably similar function]', size=31, color='black'),
     Flow(220, 330, ['new sequence', 'search a database', 'similar known gene', 'guess function'], w=330, h=80, gap=70, color='blue', size=28))
beat(p, '''A famous early success: in 1983, Russell Doolittle and colleagues compared a cancer-causing virus gene, called v-sis, with a database of known proteins. It was almost identical to a normal human growth factor, called P D G F. This showed, for the first time, that some cancers are caused by normal growth signals switched on at the wrong time. One sequence comparison changed cancer biology.''',
     Box(180, L(6) - 10, 1520, 160, None, 'red', fill='pink'),
     T(6, '1983, Doolittle et al.: cancer virus gene [k:v-sis] ≈ human growth factor [k:PDGF]', x=210, y=L(6) + 30, size=32, color='black'),
     T(7, '-> some cancers = normal growth signals switched on at the wrong time', x=210, y=L(7) + 30, size=31, color='black'),
     T(10, 'Other uses: find genes, build trees, find conserved (important) regions, assemble genomes', size=31, color='green'))

p = page('The Alignment Problem', 6)
AX, AY = 'ACGT-AC', 'A-GTTAG'
kinds = ['match' if a == b else ('gap' if '-' in (a, b) else 'mismatch') for a, b in zip(AX, AY)]
sc = [1 if k == 'match' else (-2 if k == 'gap' else -1) for k in kinds]
beat(p, '''To compare two sequences, we align them: we write one above the other and insert gaps, shown as dashes, so that similar letters line up in columns. Each column is one of three things: a match, a mismatch, which means a substitution, or a gap, which means an insertion or deletion.''',
     T(0, '[h:Alignment]: write the sequences in rows, insert gaps (-) so that similar letters share a column', size=32, color='black'),
     Seq(400, L(2) + 10, ' '.join(AX), 44, 'blue'), Seq(400, L(3) + 20, ' '.join(AY), 44, 'red'),
     Seq(400, L(4) + 20, ' '.join({'match': '|', 'gap': ' ', 'mismatch': 'x'}[k] for k in kinds), 44, 'green'),
     T(0, '|  = match      x  = mismatch      -  = gap (indel)', x=900, y=L(3), size=30, color='black'))
beat(p, f'''We give each column a score: say plus one for a match, minus one for a mismatch, and minus two for a gap. The score of the alignment is the sum of the column scores. Here: one, minus two, one, one, minus two, one, minus one. Total: minus one.
The alignment problem is: given two sequences and a scoring scheme, find the alignment with the highest score.''',
     *[M(400 + 2 * 26.4 * i - 3, L(5) + 30, f'{v:+d}', 24, 'black') for i, v in enumerate(sc)],
     T(0, f'= {sum(sc)}', x=800, y=L(5) + 30, size=30, color='red'),
     T(7, 'Scores: match +1, mismatch -1, gap -2.   Alignment score = [h:sum of column scores]', size=32, color='black'),
     Box(180, L(9) - 10, 1520, 90, None, 'red', fill='pink'),
     T(9, '[k:Problem]: given sequences x, y and a scoring scheme, find the alignment with the [k:maximum score]', x=210, y=L(9) + 30, size=31, color='black'),
     Stamp(1500, L(12), 'PROBLEM STATEMENT', rot=-6))
beat(p, '''Two versions: global alignment aligns the whole of both sequences, end to end. Local alignment finds the best matching parts, ignoring the rest. We'll solve both with dynamic programming.''',
     T(11, '[h:Global]: whole sequences, end to end.   [h:Local]: best matching parts only.', size=32, color='black'))

p = page('Dot Plots', 6)
DX, DY = 'THEFATCAT', 'THEFASTCAT'
DOT = [[''] + list(DY)] + [[a] + ['●' if a == b else '' for b in DY] for a in DX]
beat(p, '''Before computers did alignments, people used dot plots. Write one sequence across the top and the other down the side. Put a dot wherever the letters are the same. Here we compare the phrase, the fat cat, with the phrase, the fast cat, written without spaces.''',
     Tab(180, 236, [56] * 11, 50, DOT, color='black', size=30, fills={(r, 0): 'grey' for r in range(1, 10)}))
beat(p, '''Similar regions show up as diagonal lines. The letters T H E F A give a diagonal from the top left. Then the extra S in fast shifts the second diagonal one step to the right, for T C A T. A shift between diagonals means an insertion or deletion. Scattered single dots are just random matches.''',
     *DPHL(180, 236, [(i, i) for i in range(5)], cw=56, rh=50, color='green'), *DPHL(180, 236, [(i, i + 1) for i in range(5, 9)], cw=56, rh=50, color='pink'),
     T(0, 'diagonal = similar region', x=960, y=L(1), size=31, color='green'), T(0, 'shifted diagonal = an indel (the S)', x=960, y=L(2), size=31, color='red'),
     T(0, 'single dots = random matches', x=960, y=L(3), size=31, color='black'),
     T(0, 'reverse diagonal = inverted repeat', x=960, y=L(4), size=31, color='black'),
     T(11, 'Dot plots are quick to see, but give no score.  For a best alignment we need an [h:algorithm].', size=31, color='black'))

p = page('Counting Alignments', 6)
beat(p, '''Why not try every possible alignment and pick the best? Because there are far too many. The number of global alignments of two sequences of length n is about two n choose n, which grows like two to the power two n, divided by the square root of pi n.''',
     T(0, 'Number of global alignments of two length-n sequences (Durbin):', size=33, color='black'),
     T(1, '[h:C(2n, n) = (2n)! / (n!)²  ≈  2²ⁿ / √(πn)]', x=260, size=38, color='black'))
beat(p, f'''For two sequences of length ten, that's already one hundred eighty-four thousand, seven hundred fifty-six. For length one hundred, a typical short protein, it's about nine times ten to the power fifty-eight. More than the number of atoms in the Earth. No computer can try them all.''',
     Tab(180, L(3), [260, 520], 60, [['n', 'alignments'], ['10', f'{n_alignments(10):,}'], ['20', f'{n_alignments(20):,}'], ['100', '≈ 9 × 10⁵⁸']], color='blue', size=32,
         fills={(3, 1): 'yellow'}),
     T(0, 'more than the atoms', x=1050, y=L(5), size=32, color='red'), T(0, 'in the Earth (≈10⁵⁰)', x=1050, y=L(6), size=32, color='red'))
beat(p, '''The solution is dynamic programming: solve the problem for short prefixes, store the answers in a table, and build up to the full sequences. This takes time proportional to n times m, for two sequences of lengths n and m. For two sequences of length one hundred, that's just ten thousand cells.''',
     Box(180, L(9) - 10, 1520, 90, None, 'red', fill='pink'),
     T(9, '[k:Dynamic programming]: answers for prefixes in a table  ->  only n × m cells, O(nm) time', x=210, y=L(9) + 30, size=32, color='black'),
     T(11, 'n = m = 100:  10,000 cells instead of 9 × 10⁵⁸ alignments', size=32, color='green'))

# ===================================================================================== CH 7: EDIT DISTANCE & LCS
p = chapter(7)

p = page('Edit Distance', 7)
beat(p, '''The simplest way to compare two strings is the edit distance, defined by Levenshtein in 1966. It's the smallest number of edit operations needed to turn one string into the other. The three operations are: insert a letter, delete a letter, and substitute one letter for another. Each costs one.''',
     T(0, "[h:Edit distance] (Levenshtein, 1966): minimum number of edits to turn x into y", size=34, color='black'),
     T(1, 'edits: [h:insert], [h:delete], [h:substitute] a letter  (cost 1 each)', size=32))
beat(p, '''Let D of i, j be the edit distance between the first i letters of x and the first j letters of y. There are three ways the best alignment of these prefixes can end. x i aligned with y j: cost zero if they're equal, one if not. x i deleted: cost one. Or y j inserted: cost one. We take the minimum.''',
     Box(180, L(3) - 10, 1300, 200, None, 'red', fill='pink'),
     T(3, 'D(i, j) = min {  D(i-1, j-1) + (0 if xᵢ = yⱼ else 1)     <- match / substitute', x=210, y=L(3) + 30, size=31, color='black'),
     T(4, '                       D(i-1, j) + 1                                    <- delete xᵢ', x=210, y=L(4) + 30, size=31, color='black'),
     T(5, '                       D(i, j-1) + 1                                    <- insert yⱼ  }', x=210, y=L(5) + 30, size=31, color='black'))
beat(p, '''The start values: turning i letters into nothing takes i deletions, so D of i, zero is i. And D of zero, j is j. The answer is D of n, m, in the bottom right corner.''',
     T(8, 'Start: D(i, 0) = i,  D(0, j) = j.     Answer: [h:D(n, m)] (bottom-right cell)', size=33, color='black'),
     Stamp(1500, L(10), 'FORMULA', rot=-6))

p = page('Edit Distance: Numerical', 7)
D, ea, eb, epath = edit_table(ED_X, ED_Y)
beat(p, f'''Let's find the edit distance from A G T C G A to A T C G T A. Draw a table with x down the side and y across the top, with an extra row and column for the empty prefix. Fill the first row zero to six and the first column zero to six.''',
     T(0, f'x = {ED_X} (rows),  y = {ED_Y} (columns)', size=33, color='black'),
     DPT(180, L(1) - 10, ED_X, ED_Y, D, cw=74, rh=56, size=30))
beat(p, f'''Now fill row by row. Cell A, A: the letters match, so the diagonal gives zero plus zero, which is zero. Cell G, A: from above it's zero plus one; so one. Cell G, T: diagonal zero plus one for a mismatch, so one.
Keep going, always taking the smallest of three: diagonal plus zero or one, above plus one, left plus one. The bottom right cell is two. So the edit distance is two.''',
     T(0, 'D(A, A) = 0 + 0 = 0   (match)', x=880, y=L(2), size=30, color='black'),
     T(0, 'D(AG, A) = min(1+1, 0+1, 2+1) = 1', x=880, y=L(3), size=30, color='black'),
     T(0, 'D(AG, AT) = min(0+1, 1+1, 1+1) = 1', x=880, y=L(4), size=30, color='black'),
     T(0, 'always: min(diag + 0/1, up + 1, left + 1)', x=880, y=L(5), size=30, color='blue'),
     T(0, f'Edit distance = D(6, 6) = [h:{D[-1][-1]}]', x=880, y=L(7), size=36, color='red'))
beat(p, f'''To find the edits, trace back from the bottom right, at each step moving to the cell that gave the minimum. The path gives the alignment: A G T C G dash A over A dash T C G T A. G is deleted, and T is inserted. Two edits.''',
     *DPHL(180, L(1) - 10, epath, cw=74, rh=56),
     T(0, 'traceback (yellow path) gives:', x=880, y=L(9), size=30, color='blue'),
     Seq(900, L(10), ' '.join(ea), 36, 'blue'), Seq(900, L(11), ' '.join(eb), 36, 'red'),
     T(0, 'delete G, insert T  =  2 edits', x=880, y=L(12) + 10, size=31, color='green'),
     Stamp(1550, L(13), 'NUMERICAL', rot=-6))

p = page('The Alignment Graph & LCS', 7)
G0 = (300, 330); gs = 130
beat(p, '''A neat way to see this: the alignment graph. Put a node at every cell of the table. A move right means a gap in x. A move down means a gap in y. And a diagonal move means aligning two letters. Every path from the top-left corner to the bottom-right corner is one alignment. So the best alignment is the best path in this grid. That's why dynamic programming works.''',
     *[Ell(G0[0] + c * gs - 12, G0[1] + r * gs - 12, 24, 24, None, 'blue') for r in range(3) for c in range(3)],
     *[Arr(G0[0] + c * gs + 14, G0[1] + r * gs, G0[0] + (c + 1) * gs - 14, G0[1] + r * gs, 'grey') for r in range(3) for c in range(2)],
     *[Arr(G0[0] + c * gs, G0[1] + r * gs + 14, G0[0] + c * gs, G0[1] + (r + 1) * gs - 14, 'grey') for r in range(2) for c in range(3)],
     *[Arr(G0[0] + c * gs + 12, G0[1] + r * gs + 12, G0[0] + (c + 1) * gs - 12, G0[1] + (r + 1) * gs - 12, 'red') for r in range(2) for c in range(2)],
     T(0, 'right = gap in x,  down = gap in y,  diagonal = align 2 letters', x=760, y=L(2), size=30, color='black'),
     T(0, 'every source -> sink path = one alignment', x=760, y=L(3), size=30, color='black'),
     T(0, 'best alignment = [h:best path] in a grid (DAG)', x=760, y=L(4), size=30, color='black'),
     T(0, '(Pevzner: the "Manhattan tourist" problem)', x=760, y=L(5), size=28, color='blue'))
S_ = lcs_table('ATCTGAT', 'TGCATA')
beat(p, f'''A special case is the longest common subsequence, or LCS: letters that appear in both strings in the same order, not necessarily side by side. Score one for a match, zero for everything else, and maximise. For A T C T G A T and T G C A T A, the LCS has length four: for example, T C T A.''',
     T(8, 'LCS: s(i, j) = max { s(i-1, j),  s(i, j-1),  s(i-1, j-1) + 1 if xᵢ = yⱼ }', size=33, color='black'),
     T(9, f'x = ATCTGAT, y = TGCATA:   LCS length = [h:{S_[-1][-1]}]   e.g. T C T A', size=33, color='black'))
beat(p, '''And there's a simple link: if only insertions and deletions are allowed, the edit distance is n plus m minus two times the LCS. Here: seven plus six minus eight, which is five.''',
     T(11, f'Indel-only edit distance = n + m - 2·LCS = 7 + 6 - 2 × 4 = [h:5]', size=34, color='black'),
     Stamp(1500, L(13), 'LINK', rot=-6))

# ===================================================================================== CH 8: SUBSTITUTION MATRICES
p = chapter(8)

p = page('Scoring Pairs: Log-Odds', 8)
beat(p, '''Edit distance treats every substitution the same. But in proteins, some swaps are common and harmless, like leucine for isoleucine, which are both water-avoiding and similar in size. Others are rare and damaging. So we need a score for every pair of amino acids: a twenty by twenty substitution matrix.''',
     T(0, 'Not all substitutions are equal: L <-> I (similar) is common;  W <-> G is rare', size=33, color='black'),
     T(1, '-> a score s(a, b) for every pair: a 20 × 20 [h:substitution matrix]', size=33))
beat(p, '''The score is a log-odds ratio. p a b is how often a and b are seen aligned in real, related proteins. q a times q b is how often they would line up by pure chance. If a pair is seen more often than chance, the ratio is above one, and the log is positive. If it's seen less often, the score is negative.''',
     Box(180, L(3) - 24, 1300, 96, None, 'red', fill='pink'),
     T(3, '[k:s(a, b) = log ( pₐᵦ / (qₐ · qᵦ) )]', x=420, y=L(3) + 36, size=42, font='bold', color='black'),
     T(5, 'pₐᵦ = frequency of a aligned with b in [h:real related] proteins', x=220, size=31),
     T(6, 'qₐ · qᵦ = frequency expected by [h:chance]', x=220, size=31),
     T(7, 'more often than chance -> positive;   less often -> negative', x=220, size=31, color='green'))
beat(p, f'''Because these are logs, adding scores along an alignment is the same as multiplying probabilities. For example, in BLOSUM62: tryptophan with tryptophan scores {B62[('W', 'W')]}, because tryptophan is rare and highly conserved. Cysteine with cysteine scores {B62[('C', 'C')]}. Leucine with isoleucine scores plus {B62[('L', 'I')]}. And tryptophan with glycine scores {B62[('W', 'G')]}.''',
     T(9, 'Adding log scores = multiplying probabilities (we assume columns are independent)', size=31, color='black'),
     Tab(180, L(10), [300] * 4, 58, [['W-W', 'C-C', 'L-I', 'W-G'], [B62[('W', 'W')], B62[('C', 'C')], f"+{B62[('L', 'I')]}", B62[('W', 'G')]]], color='blue', size=32),
     T(0, 'BLOSUM62 examples', x=1440, y=L(11), size=30, color='blue'))

p = page('PAM Matrices', 8)
beat(p, '''The first substitution matrices were the PAM matrices, made by Margaret Dayhoff in 1978. PAM means point accepted mutation: a mutation that was accepted by natural selection and stayed in the protein. She studied seventy-one families of very closely related proteins, more than eighty-five percent identical, and counted one thousand five hundred seventy-two accepted mutations.''',
     T(0, '[h:PAM] = Point Accepted Mutation  (Margaret Dayhoff, 1978)', size=35, color='black'),
     T(1, '71 protein families, > 85% identical,  1572 accepted mutations counted', size=32))
beat(p, '''From these counts she built PAM1: the substitution probabilities after one percent of the amino acids have changed. One PAM is one accepted mutation per one hundred amino acids. To model longer times, multiply the matrix by itself: PAM two fifty is PAM1 to the power two fifty. This treats evolution as a Markov chain.''',
     T(3, 'PAM1 = probabilities after [h:1% of residues changed]  (1 mutation / 100 amino acids)', size=32, color='black'),
     T(4, '[h:PAMn = (PAM1)ⁿ]  (matrix power: evolution as a Markov chain)', size=34, color='black'),
     T(5, 'scores = log-odds of PAMn:   s(a, b) = 10 · log₁₀( Mₐᵦ / fᵦ )   (rounded)', size=31))
idn = [(k, pam_identity(k)) for k in (1, 50, 100, 250, 500)]
beat(p, f'''Here's a toy numerical with DNA, where PAM1 changes each base with probability one percent. The chance a site is still the same after k PAMs is a quarter plus three quarters times one minus four thirds of zero point zero one, to the power k. After fifty PAMs: sixty-three percent identical. After two fifty: about twenty-eight percent. It never goes below twenty-five percent, which is pure chance. For proteins, PAM two fifty corresponds to about twenty percent identity: very distant relatives.''',
     T(7, 'Toy DNA numerical (PAM1: each base changes with prob 0.01):', size=31, color='red'),
     T(8, 'P(same after k PAMs) = ¼ + ¾ · (1 - 4/3 × 0.01)ᵏ', x=220, size=31, color='black'),
     Tab(220, L(9) - 10, [200, 160, 160, 160, 160, 160], 52, [['k (PAM)'] + [str(k) for k, _ in idn], ['% same'] + [f'{100 * v:.1f}' for _, v in idn]], color='blue', size=30,
         fills={(1, 4): 'yellow'}),
     T(12, 'Proteins: PAM250 ≈ 20% identity.  [h:Bigger PAM number = more distant] sequences', size=32, color='green'))

p = page('BLOSUM Matrices', 8)
beat(p, '''In 1992, Steven and Jorja Henikoff made the BLOSUM matrices: BLOcks SUbstitution Matrix. Instead of extrapolating from close relatives, they counted substitutions directly in blocks: short, gap-free, conserved regions of distantly related proteins, from the BLOCKS database.''',
     T(0, '[h:BLOSUM] = BLOcks SUbstitution Matrix  (Henikoff & Henikoff, 1992)', size=35, color='black'),
     T(1, 'counted directly in [h:blocks]: gap-free conserved regions of distant proteins', size=32))
beat(p, '''To avoid counting near-identical sequences many times, sequences that are more than X percent identical are clustered and counted as one. That gives BLOSUM X. BLOSUM62 uses sixty-two percent, and it's the default in BLAST. So for BLOSUM, a bigger number means closer sequences. That's the opposite of PAM.''',
     T(2, 'Sequences > X% identical are clustered -> [h:BLOSUM-X].   BLOSUM62 = BLAST default', size=32, color='black'))
beat(p, '''Here's the comparison, a favourite exam question. PAM is extrapolated from close relatives using a Markov model; BLOSUM is counted directly from distant relatives. PAM's number is evolutionary distance, so bigger means more distant; BLOSUM's number is the clustering threshold, so bigger means closer. Roughly, PAM two fifty is like BLOSUM forty-five, PAM one sixty like BLOSUM sixty-two, and PAM one twenty like BLOSUM eighty.''',
     Tab(180, L(4), [360, 580, 580], 60, [['', 'PAM', 'BLOSUM'], ['Made by', 'Dayhoff, 1978', 'Henikoff & Henikoff, 1992'], ['Data', 'close relatives (> 85% id)', 'blocks of distant relatives'],
                                         ['Method', 'PAM1, then powers (Markov)', 'counted directly, per % cluster'], ['Number means', 'distance: [r:bigger = more distant]', 'threshold: [g:bigger = closer]'],
                                         ['Similar pairs', 'PAM250 · PAM160 · PAM120', 'BLOSUM45 · BLOSUM62 · BLOSUM80']], color='blue', size=29, fills={(4, 0): 'yellow'}),
     Stamp(1500, L(14) - 20, 'MOST ASKED', rot=-6))

p = page('BLOSUM: Numerical', 8)
pair, tot, q, pp, e, sc = blosum_from_block(BLOCK)
kk = [('A', 'A'), ('A', 'S'), ('A', 'T'), ('S', 'S'), ('S', 'T'), ('T', 'T')]
beat(p, f'''Let's build a tiny BLOSUM matrix from one block of four sequences, five columns long, using just three amino acids: A, S and T. In each column, we count every pair of letters. With four sequences, each column has four choose two, which is six pairs. Five columns give thirty pairs.''',
     *[Seq(220, L(1) + 50 * k, ' '.join(s), 40, 'blue') for k, s in enumerate(BLOCK)],
     T(0, 'pairs per column = C(4, 2) = 6;  5 columns -> 30 pairs', x=700, y=L(1) + 10, size=30, color='black'),
     T(0, 'col 1: T T T T -> 6 TT pairs', x=700, y=L(2) + 10, size=28, color='black'), T(0, 'col 2: T S A S -> TS 2, TA 1, SA 2, SS 1', x=700, y=L(3) + 10, size=28, color='black'),
     T(0, 'col 5: A T S A -> AT 2, AS 2, TS 1, AA 1', x=700, y=L(4) + 10, size=28, color='black'))
beat(p, f'''The totals are: A A seven, A S four, A T three, S S seven, S T three, and T T six. Dividing by thirty gives the observed frequencies q. Then the frequency of each letter, p, is q of the same pair, plus half of q of every mixed pair: p of A is zero point two three three plus half of zero point one three three plus zero point one, which is zero point three five. p S is also zero point three five, and p T is zero point three.''',
     Tab(180, L(6), [240] + [160] * 6, 46, [['pair'] + [a + b for a, b in kk], ['count'] + [pair.get(k, 0) for k in kk], ['q = count/30'] + [f'{q.get(k, 0):.3f}' for k in kk],
                                           ['e (chance)'] + [f'{e[k]:.4f}' for k in kk], ['s = 2 log₂(q/e)'] + [f'{sc[k]:.2f}' for k in kk], ['rounded'] + [f'{round(sc[k]):+d}' for k in kk]],
         color='blue', size=26, order='col'),
     T(12, f'p(A) = qAA + ½(qAS + qAT) = 0.233 + ½(0.133 + 0.1) = [h:{pp["A"]:.2f}];  p(S) = {pp["S"]:.2f},  p(T) = {pp["T"]:.2f}', size=29, color='black'))
beat(p, f'''The chance frequency is p a times p b for a same pair, and two times p a times p b for a mixed pair, because it can occur in two orders. For A A: zero point three five squared, zero point one two two five. The score is two times log base two of q over e, in half-bit units. For A A: two times log two of zero point two three three over zero point one two two five, which is one point eight six, rounded to plus two. A S gives minus one point seven six, rounded to minus two. Conserved pairs score positive; rare swaps score negative.''',
     T(13, 'e = pₐ² (same) or 2pₐpᵦ (mixed).   AA: e = 0.35² = 0.1225,  s = 2 log₂(0.233/0.1225) = 1.86 -> [h:+2]', size=28, color='black'),
     T(14, 'Conserved pairs (AA, SS, TT) positive;  rare swaps negative', size=30, color='green'))

p = page('Gap Penalties', 8)
beat(p, '''Now gaps. The simplest is a linear gap penalty: a gap of length g costs g times d. But in real evolution, one insertion or deletion event often adds or removes several letters at once. So opening a gap should cost more than making it longer. That's the affine gap penalty: d to open, plus e for each extra letter.''',
     T(0, 'Linear:  γ(g) = -g·d', size=36, color='black'),
     T(1, '[h:Affine]:  γ(g) = -d - (g - 1)·e      d = gap open,  e = gap extend  (e < d)', size=36, color='black'),
     T(2, 'Why: one indel event often adds / removes [h:several letters at once]', size=32))
beat(p, f'''Numerical: with BLAST's default for proteins, open eleven and extend one, a gap of length three costs eleven plus two times one: thirteen. Three separate gaps of length one cost eleven each: thirty-three. So affine penalties prefer one long gap over many short ones, which is biologically realistic. With a linear penalty of eight, both would cost twenty-four, and the aligner couldn't tell them apart.''',
     Tab(180, L(4), [600, 420, 420], 60, [['', 'one gap of length 3', 'three gaps of length 1'], ['affine (d = 11, e = 1)', f'11 + 2×1 = {affine_cost(3, 11, 1)}', f'3 × 11 = {3 * affine_cost(1, 11, 1)}'],
                                         ['linear (d = 8)', '3 × 8 = 24', '3 × 8 = 24']], color='blue', size=31, fills={(1, 1): 'yellow'}),
     T(8, 'Affine prefers [h:one long gap] (one event) over many short ones', size=33, color='green'),
     Stamp(1500, L(10), 'NUMERICAL', rot=-6))

# ===================================================================================== CH 9: GLOBAL ALIGNMENT
p = chapter(9, 'Chapter nine. Global alignment: the Needleman-Wunsch algorithm.')

p = page('The Needleman-Wunsch Algorithm', 9)
beat(p, '''The Needleman-Wunsch algorithm, from 1970, finds the best global alignment using dynamic programming. F of i, j is the best score for aligning the first i letters of x with the first j letters of y. The best alignment of these prefixes ends in one of three ways: x i with y j, x i with a gap, or a gap with y j.''',
     T(0, 'Needleman-Wunsch (1970): best [h:global] alignment by dynamic programming', size=34, color='black'),
     T(1, 'F(i, j) = best score of aligning x₁..xᵢ with y₁..yⱼ', size=32))
beat(p, '''So F of i, j is the maximum of three values: F of i minus one, j minus one, plus the score of x i and y j. F of i minus one, j, minus d. And F of i, j minus one, minus d. We start with F of zero, zero equals zero, F of i, zero equals minus i d, and F of zero, j equals minus j d. The answer is F of n, m.''',
     Box(180, L(3) - 10, 1300, 200, None, 'red', fill='pink'),
     T(3, 'F(i, j) = max {  F(i-1, j-1) + s(xᵢ, yⱼ)        <- xᵢ aligned with yⱼ', x=210, y=L(3) + 30, size=32, color='black'),
     T(4, '                       F(i-1, j) - d                     <- xᵢ with a gap', x=210, y=L(4) + 30, size=32, color='black'),
     T(5, '                       F(i, j-1) - d                     <- gap with yⱼ  }', x=210, y=L(5) + 30, size=32, color='black'),
     T(7, 'Start: F(0, 0) = 0,  F(i, 0) = -i·d,  F(0, j) = -j·d.     Answer: [h:F(n, m)]', size=32, color='black'))
beat(p, '''Fill the table row by row, and remember which of the three choices gave each maximum, with a pointer. Then trace the pointers back from the bottom right to the top left to read off the alignment. Time and space are both order n times m.''',
     Code(L(9), ['for i in 0..n: F[i][0] = -i*d', 'for j in 0..m: F[0][j] = -j*d', 'for i in 1..n, j in 1..m:',
                 '    F[i][j] = max(F[i-1][j-1] + s(x[i], y[j]), F[i-1][j] - d, F[i][j-1] - d)', 'traceback from (n, m) to (0, 0)   ->  O(nm) time and space'],
          label='Needleman-Wunsch', w=1500, size=27))

p = page('Needleman-Wunsch: Numerical', 9)
F, na, nb, npath = nw(NW_X, NW_Y, s_simple, 1)
beat(p, f'''Let's align G C A T G C U with G A T T A C A, using match plus one, mismatch minus one, and gap minus one. x goes down the side, y across the top. The first row and column are zero, minus one, minus two, and so on, because they're all gaps.''',
     T(0, f'x = {NW_X} (rows),  y = {NW_Y} (columns);   match +1, mismatch -1, gap d = 1', size=31, color='black'),
     DPT(180, L(1) - 10, NW_X, NW_Y, F, cw=74, rh=54, size=28))
beat(p, f'''Cell G, G: diagonal zero plus one for the match: one. That beats the two gap options, minus two each. Cell G, A: diagonal minus one plus minus one is minus two; from above, minus two minus one is minus three; from the left, one minus one is zero. So zero.
Cell C, G: diagonal minus one minus one, minus two; above, one minus one, zero; left, minus two minus one, minus three. So zero again.''',
     T(0, 'F(G,G) = max(0+1, -1-1, -1-1) = 1', x=880, y=L(1) + 10, size=29, color='black'),
     T(0, 'F(G,GA) = max(-1-1, -2-1, 1-1) = 0', x=880, y=L(2) + 10, size=29, color='black'),
     T(0, 'F(GC,G) = max(-1-1, 1-1, -2-1) = 0', x=880, y=L(3) + 10, size=29, color='black'),
     T(0, 'max(diag + s, up - 1, left - 1)', x=880, y=L(4) + 10, size=29, color='blue'))
beat(p, f'''Continuing to the bottom right, we get zero. So the best global alignment score is zero. Tracing back from that corner along the pointers, the yellow path, gives: G C A dash T G C U over G dash A T T A C A.
Check: match, gap, match, gap, match, mismatch, match, mismatch. Plus one, minus one, plus one, minus one, plus one, minus one, plus one, minus one: zero. Correct.''',
     *DPHL(180, L(1) - 10, npath, cw=74, rh=54),
     T(0, f'Score = F(7, 7) = [h:{F[-1][-1]}]', x=880, y=L(6), size=36, color='red'),
     Seq(900, L(8), ' '.join(na), 36, 'blue'), Seq(900, L(9), ' '.join(nb), 36, 'red'),
     T(0, '+1 -1 +1 -1 +1 -1 +1 -1 = 0  ✓', x=880, y=L(10) + 10, size=30, color='green'))
beat(p, '''Often there are several alignments with the same best score, where two choices tie. Any of them is a correct answer, as long as the score is the best.''',
     T(12, 'Ties -> several optimal alignments; any one with the best score is correct', x=180, size=31, color='black'),
     Stamp(1550, L(13), 'NUMERICAL', rot=-6))

# ===================================================================================== CH 10: LOCAL ALIGNMENT
p = chapter(10, 'Chapter ten. Local alignment: the Smith-Waterman algorithm.')

p = page('The Smith-Waterman Algorithm', 10)
beat(p, '''Often, two proteins share only one region, like a common domain, while the rest is unrelated. A global alignment would be forced to align the unrelated parts too, and the real similarity would be lost. Local alignment finds the best matching pair of substrings. The Smith-Waterman algorithm, from 1981, does this with one small change.''',
     T(0, '[h:Local alignment]: best matching pair of [h:substrings] (shared domain, motif)', size=34, color='black'),
     T(1, 'Smith-Waterman (1981) = Needleman-Wunsch with [h:one small change]:', size=33))
beat(p, '''Add a fourth option, zero, to the maximum. Zero means: start a new alignment here. So the score never goes negative; a bad region is simply dropped. The answer is not the corner cell, but the largest value anywhere in the table. And the traceback starts from that cell and stops when it reaches a zero.''',
     Box(180, L(3) - 10, 1300, 250, None, 'red', fill='pink'),
     T(3, 'F(i, j) = max {  [k:0]                                   <- start a new alignment here', x=210, y=L(3) + 30, size=32, color='black'),
     T(4, '                       F(i-1, j-1) + s(xᵢ, yⱼ)', x=210, y=L(4) + 30, size=32, color='black'),
     T(5, '                       F(i-1, j) - d', x=210, y=L(5) + 30, size=32, color='black'),
     T(6, '                       F(i, j-1) - d  }', x=210, y=L(6) + 30, size=32, color='black'),
     T(8, 'First row and column = 0.   Answer = [h:largest value anywhere].   Traceback [h:stops at 0].', size=32, color='black'))
beat(p, '''One condition: for local alignment to make sense, a random match must score negative on average. Otherwise the best local alignment would just grow into a global one.''',
     T(10, 'Needs: expected score of a random pair < 0  (else local -> global)', size=32, color='red'),
     Stamp(1500, L(12), 'DIFFERENCES', rot=-6))

p = page('Smith-Waterman: Numerical', 10)
F, la, lb, (best, bi, bj), lpath = sw(DUR_X, DUR_Y, s50, 8)
sub = [[''] + list('PAWHE')] + [[r] + [B50[(r, c)] for c in 'PAWHE'] for r in 'HEAGW']
beat(p, f'''Here's the classic example from the textbook by Durbin and colleagues. Align H E A G A W G H E E with P A W H E A E, using the BLOSUM fifty matrix and a linear gap penalty of eight. The scores we need from BLOSUM fifty are in this small table: for example, W with W is fifteen, H with H is ten, A with A is five, E with E is six.''',
     T(0, f'x = {DUR_X},  y = {DUR_Y},  BLOSUM50, gap d = 8   (Durbin et al.)', size=31, color='black'),
     Tab(1140, L(1), [64] * 6, 46, sub, color='blue', size=25, fills={(r, 0): 'grey' for r in range(1, 6)}),
     T(0, 'BLOSUM50 scores', x=1140, y=L(1) - 10, size=26, color='blue'))
beat(p, f'''Fill the table, with zero as the floor. The first positive value appears at H, H: ten. Then E, E right after it: ten plus six, sixteen. At W, W we get twenty: the A, A match gives five, then plus fifteen. The largest value in the whole table is twenty-eight, at E, E near the end.''',
     DPT(180, L(1) - 20, DUR_X, DUR_Y, F, cw=64, rh=48, size=25),
     T(0, 'F(H,H) = 0 + 10 = 10', x=1140, y=L(8), size=28, color='black'), T(0, 'F(W,W) = 5 + 15 = 20', x=1140, y=L(9), size=28, color='black'),
     T(0, f'max anywhere = [h:{best}]', x=1140, y=L(10), size=32, color='red'))
beat(p, f'''Trace back from twenty-eight until we hit zero: E with E, H with H, G with a gap, W with W, A with A. The best local alignment is A W G H E over A W dash H E. Check the score: five plus fifteen minus eight plus ten plus six: twenty-eight.
For comparison, the best global alignment of the same two sequences scores only one. Local alignment found the strong shared region that the global one diluted.''',
     *DPHL(180, L(1) - 20, lpath[1:], cw=64, rh=48),
     Seq(1160, L(11) + 6, ' '.join(la), 34, 'blue'), Seq(1160, L(12) + 6, ' '.join(lb), 34, 'red'),
     T(0, '5 + 15 - 8 + 10 + 6 = 28 ✓', x=1140, y=L(13) + 10, size=28, color='green'),
     T(0, 'global score of same pair: 1', x=1140, y=L(14) + 10, size=28, color='black'))

p = page("Affine Gaps: Gotoh's Algorithm", 10)
beat(p, '''With affine gaps, one table is not enough, because the cost of a gap depends on whether we are opening it or extending it. Gotoh's algorithm, from 1982, keeps three tables. M of i, j: the best score where x i is aligned with y j. I x of i, j: the best score where x i is aligned to a gap. And I y of i, j: where y j is aligned to a gap.''',
     T(0, "Gotoh (1982): affine gaps with [h:3 tables]", size=35, color='black'),
     T(1, 'M(i, j): xᵢ aligned to yⱼ      Ix(i, j): xᵢ aligned to a gap      Iy(i, j): yⱼ aligned to a gap', size=30))
beat(p, '''M takes the best of the three tables at i minus one, j minus one, plus the substitution score. I x either opens a new gap from M, paying d, or extends an existing gap in I x, paying only e. I y is the same, in the other direction. The time is still order n m, just three times the work.''',
     Box(180, L(3) - 10, 1400, 260, None, 'red', fill='pink'),
     T(3, 'M(i, j) = s(xᵢ, yⱼ) + max { M(i-1, j-1),  Ix(i-1, j-1),  Iy(i-1, j-1) }', x=210, y=L(3) + 30, size=31, color='black'),
     T(4, 'Ix(i, j) = max { M(i-1, j) - [h:d]  (open),   Ix(i-1, j) - [h:e]  (extend) }', x=210, y=L(4) + 30, size=31, color='black'),
     T(5, 'Iy(i, j) = max { M(i, j-1) - d,   Iy(i, j-1) - e }', x=210, y=L(5) + 30, size=31, color='black'),
     T(6, 'answer = max of the three tables at (n, m);   still [h:O(nm)] time', x=210, y=L(6) + 30, size=31, color='black'))
beat(p, f'''For the Durbin pair with open twelve and extend two, the best global score is {gotoh(DUR_X, DUR_Y, s50, 12, 2)}. In chapter twelve, we'll see that this three-table algorithm is exactly the Viterbi algorithm of a pair hidden Markov model.''',
     T(9, f'e.g. HEAGAWGHEE vs PAWHEAE, BLOSUM50, d = 12, e = 2: best global score = {gotoh(DUR_X, DUR_Y, s50, 12, 2)}', size=31, color='black'),
     T(10, '3 tables = 3 states  ->  the [h:pair HMM] (ch 12)', size=33, color='green'))

p = page('Alignment Variants', 10)
beat(p, '''Let's summarise the variants. Global alignment, Needleman-Wunsch, aligns whole sequences of similar length. Local alignment, Smith-Waterman, finds shared regions. Semi-global, or overlap, alignment doesn't charge for gaps at the ends: used when one sequence's end overlaps another's start, as in genome assembly. And fitting alignment fits a short sequence completely inside a long one, like a read mapped to a genome.''',
     Tab(180, 236, [400, 540, 620], 62, [['Variant', 'Rule change', 'Use'], ['Global (NW)', 'none', 'whole sequences, similar length'], ['Local (SW)', 'add 0 to max; best cell anywhere', 'shared domain or motif'],
                                         ['Semi-global / overlap', 'end gaps are free', 'overlapping reads (assembly)'], ['Fitting', 'short seq fully inside a long one', 'read mapping to a genome']],
         color='blue', size=30, fills={(1, 0): 'yellow', (2, 0): 'yellow'}))
beat(p, '''All of them are the same dynamic programming with small changes in the start values and the answer cell. In exams, global versus local is the most asked comparison.''',
     T(7, 'Same DP, different [h:start values] and [h:answer cell].', size=34, color='black'),
     Tab(180, L(8), [400, 560, 560], 58, [['', 'Global (NW)', 'Local (SW)'], ['Start row/col', '-i·d, -j·d', '0'], ['Max over', '3 options', '3 options + [h:0]'],
                                         ['Answer', 'F(n, m)', 'max cell anywhere'], ['Traceback stops', 'at (0, 0)', 'at a 0']], color='blue', size=29),
     Stamp(1520, L(7) + 14, 'MOST ASKED', rot=-6))
