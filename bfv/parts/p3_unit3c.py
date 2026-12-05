# ===================================================================================== CH 15: MULTIPLE SEQUENCE ALIGNMENT
p = chapter(15)

p = page('Multiple Sequence Alignment', 15)
beat(p, '''A multiple sequence alignment, or MSA, aligns three or more sequences at once. It shows which positions are conserved across a whole family, which is a strong sign that they matter for function. MSAs are used to find motifs, to build profiles and profile HMMs, and as the input for phylogenetic trees.''',
     T(0, '[h:MSA]: align 3 or more sequences at once -> see what is [h:conserved] in a whole family', size=34, color='black'),
     *[Seq(300, L(2) + 46 * k, s, 36, 'blue') for k, s in enumerate(['V L S P A D K T N V', 'V L S E G D K S N V', 'V L S A A D K T N I', 'V H S P E D K S N V'])],
     *[HL(300 + 2 * 21.6 * c - 4, L(2) - 34, 30, 46 * 4 + 4, 'yellow') for c in (0, 2, 5, 6, 8)],
     T(0, 'yellow = conserved columns', x=820, y=L(3), size=31, color='black'),
     T(8, 'Uses: motifs and domains · profiles and profile HMMs (ch 18) · input for phylogenetic trees (unit 5)', size=31))
beat(p, '''How do we score an MSA? The most common way is the sum of pairs, or SP score. For each column, score every pair of letters in it, using the pairwise scores, and add them up. Then add up all the columns. A pair of two gaps scores zero.''',
     Box(180, L(10) - 10, 1520, 90, None, 'red', fill='pink'),
     T(10, '[k:SP score] = Σ over columns  Σ over pairs (i < j) in the column  s(aᵢ, aⱼ);    s(-, -) = 0', x=210, y=L(10) + 30, size=32, color='black'))

p = page('SP Score: Numerical', 15)
spc, spt = sp_score(MSA3)
beat(p, f'''Let's score this alignment of three sequences: A T dash C G, A T T C G, and A dash T C A. Use match plus one, mismatch minus one, and gap minus two. Each column has three pairs: rows one and two, one and three, and two and three.''',
     T(0, 'match +1, mismatch -1, letter-gap -2, gap-gap 0;   3 pairs per column', size=32, color='black'),
     *[Seq(400, L(2) + 54 * k, ' '.join(s), 44, 'blue') for k, s in enumerate(MSA3)])
beat(p, f'''Column one: A, A, A. Three matches: plus three. Column two: T, T, gap. T T is a match, plus one; and two letter-gap pairs, minus two each. Total minus three. Column three: gap, T, T: the same, minus three. Column four: C, C, C: plus three. Column five: G, G, A: one match and two mismatches: plus one minus one minus one, which is minus one.
The SP score is three minus three minus three plus three minus one: minus one.''',
     *[M(400 + 2 * 26.4 * c - 6, L(5) + 20, f'{v:+d}', 30, 'red') for c, v in enumerate(spc)],
     Tab(180, L(7), [260, 420, 180], 52, [['column', 'pairs (1-2, 1-3, 2-3)', 'score'],
                                         ['1: A A A', '+1, +1, +1', '+3'], ['2: T T -', '+1, -2, -2', '-3'], ['3: - T T', '-2, -2, +1', '-3'],
                                         ['4: C C C', '+1, +1, +1', '+3'], ['5: G G A', '+1, -1, -1', '-1']], color='blue', size=28),
     T(0, f'SP = 3 - 3 - 3 + 3 - 1 = [h:{spt}]', x=1000, y=L(3), size=40, font='bold', color='black'),
     Stamp(1500, L(5), 'NUMERICAL', rot=-6))

p = page('Why Exact MSA Is Hard', 15)
c3, o3 = msa_cells(100, 3)
beat(p, '''Can we use dynamic programming for k sequences? Yes, in principle: a k-dimensional table, with n to the power k cells. Each cell has two to the power k minus one predecessors, because each sequence can either contribute a letter or a gap, but not all gaps. So the time is order two to the k times n to the k.''',
     T(0, 'k sequences of length n:  k-dimensional DP table with [h:nᵏ cells]', size=34, color='black'),
     T(1, 'each cell has 2ᵏ - 1 predecessors   ->   time [h:O(2ᵏ · nᵏ)]', size=34, color='black'))
beat(p, f'''For three sequences of length one hundred: a million cells, times seven: seven million steps. Easy. For ten sequences of length one hundred: ten to the twenty cells, times one thousand twenty-three: about ten to the power twenty-three steps. Impossible. In fact, MSA with the SP score is NP-hard, proved by Wang and Jiang in 1994. So in practice we use heuristics.''',
     Tab(180, L(3), [200, 420, 420], 60, [['k', 'cells nᵏ (n = 100)', 'steps (2ᵏ - 1) nᵏ'], ['2', '10⁴', '3 × 10⁴'], ['3', f'{c3:,}', f'{o3:,}'], ['10', '10²⁰', '≈ 1.0 × 10²³']],
         color='blue', size=31, fills={(3, 2): 'pink'}),
     T(8, 'MSA with SP score is [r:NP-hard] (Wang & Jiang, 1994)  ->  [h:heuristics]', size=33, color='black'),
     T(9, 'center star (2-approximation) · progressive (ClustalW) · iterative (MUSCLE) · consistency (T-Coffee)', size=30, color='green'))

p = page('Center Star Alignment: Numerical', 15)
Dcs, sums, cidx = center_star(CS_SEQS)
beat(p, '''The center star method, by Gusfield in 1993, is simple and has a guarantee. Step one: compute the pairwise distance between every two sequences. Step two: pick the center: the sequence with the smallest total distance to all the others. Step three: align every other sequence to the center, and merge them, following the rule: once a gap, always a gap.''',
     T(0, '[h:Center star] (Gusfield, 1993):', size=34, color='black'),
     T(1, '1. all pairwise distances   2. center = [h:smallest total distance]   3. align all to the center, merge', size=31))
beat(p, f'''Here are five sequences, with their pairwise edit distances. Add up each row: fifteen, fifteen, twenty-one, seventeen, twenty-two. The smallest total is fifteen, for sequence one, A T T G C C A T T. It ties with sequence two; we pick the first. So sequence one is the center.''',
     *[T(0, f's{k + 1} = {s}', x=200, y=L(3) + 46 * k, size=29, color='blue') for k, s in enumerate(CS_SEQS)],
     Tab(720, L(2) + 10, [100] * 6 + [130], 50, [[''] + [f's{k + 1}' for k in range(5)] + ['total']] + [[f's{i + 1}'] + Dcs[i] + [sums[i]] for i in range(5)],
         color='black', size=27, fills={(1, 6): 'yellow', (1, 0): 'yellow'}),
     T(9, f'center = s1 (total [h:{sums[cidx]}], tie with s2 -> pick the first)', size=33, color='red'))
beat(p, '''Now align s two, s three, s four and s five to s one, one by one, adding any new gaps to all sequences already aligned. The guarantee: for scores that behave like distances, the SP cost of the center star alignment is at most two minus two over k times the best possible. So it's never more than twice as bad as optimal, and it runs in polynomial time.''',
     T(10, 'Merge rule: [h:"once a gap, always a gap"] (new gaps are added to all aligned sequences)', size=31, color='black'),
     T(11, 'Guarantee: SP cost ≤ (2 - 2/k) × optimal   ->  a [h:2-approximation], polynomial time', size=32, color='black'),
     Stamp(1500, L(13), 'NUMERICAL', rot=-6))

p = page('Progressive Alignment: ClustalW', 15)
beat(p, '''The most widely used approach is progressive alignment, as in ClustalW, from 1994. Step one: align every pair of sequences and compute distances. Step two: build a guide tree from the distances, using neighbour-joining. Step three: following the tree from the leaves to the root, align the closest sequences first, then align groups to groups, as profiles.''',
     Flow(200, L(0) + 20, ['all pairwise alignments, distances', 'guide tree (NJ)', 'align along the tree, closest first'], w=470, h=90, gap=70, color='blue', size=27),
     T(3, 'Groups are aligned to groups as [h:profiles] (column frequencies)', size=32, color='black'))
beat(p, '''Its big weakness: once a gap is placed early on, it can never be fixed, even if later sequences show it was wrong. Newer tools fix this. MUSCLE refines the alignment iteratively. T-Coffee uses consistency between all pairwise alignments. MAFFT uses fast Fourier transforms. And Clustal Omega uses HMM profiles to align hundreds of thousands of sequences.''',
     T(5, 'Weakness: [r:"once a gap, always a gap"] -> early mistakes are never fixed', size=32, color='black'),
     Tab(180, L(6) + 10, [400, 1100], 56, [['Tool', 'Main idea'], ['ClustalW (1994)', 'progressive along an NJ guide tree'], ['MUSCLE (2004)', 'progressive + iterative refinement'],
                                          ['T-Coffee (2000)', 'consistency with a library of all pairwise alignments'], ['MAFFT (2002)', 'fast Fourier transform to find matching regions fast'],
                                          ['Clustal Omega (2011)', 'HMM profile alignment; scales to 100,000s of sequences']], color='blue', size=29),
     Stamp(1500, L(14), 'MOST ASKED', rot=-6))

# ===================================================================================== CH 16: DATABASE SEARCHING
p = chapter(16, 'Chapter sixteen. Database searching tools: FASTA and BLAST.')

p = page('Why Heuristic Search?', 16)
beat(p, '''Database searching means: given a query sequence, find every similar sequence in a huge database. Smith-Waterman would be exact, but it takes time proportional to the query length times the whole database length. With databases of billions of letters, and thousands of searches a day, that's far too slow.''',
     T(0, 'Search a query against a database of [h:billions of letters]: Smith-Waterman is exact but [r:too slow]', size=32, color='black'))
beat(p, '''The heuristic tools use one key observation: real similar sequences almost always share at least one short exact or near-exact word. So first find short word hits quickly, using a lookup table, and only then do careful alignment around those hits. This loses a tiny bit of sensitivity, but is fifty to a hundred times faster.''',
     T(2, 'Key idea: related sequences share [h:short words] -> find word hits fast (lookup table),', size=32, color='black'),
     T(3, 'then align carefully [h:only around the hits]', size=32, color='black'),
     Tab(180, L(5), [400, 560, 560], 60, [['', 'FASTA', 'BLAST'], ['Authors', 'Lipman & Pearson (1985, 1988)', 'Altschul et al. (1990)'], ['Seed', 'exact k-tuples (ktup)', 'words + [h:neighbourhood] words ≥ T'],
                                         ['Speed', 'fast', 'faster'], ['Statistics', 'z-scores, E()', 'Karlin-Altschul E-values']], color='blue', size=30))

p = page('FASTA: Numerical', 16)
idx, hits, cnt = fasta_diagonals(FA_Q, FA_D)
beat(p, f'''FASTA, step one: make a lookup table of every k-tuple in the query, with its positions. With k equals two, the query G C A T C G G C has G C at positions one and seven, C A at two, A T at three, T C at four, C G at five, and G G at six.''',
     T(0, f'query q = {FA_Q},   database d = {FA_D},   ktup = 2', size=33, color='black'),
     Tab(180, L(1) + 10, [130] * 7, 50, [['2-mer'] + list(idx), ['q pos'] + [', '.join(map(str, v)) for v in idx.values()]], color='blue', size=28))
beat(p, f'''Step two: slide along the database. For every database two-mer found in the table, record a hit, and its diagonal: the database position minus the query position. Hits on the same diagonal belong to the same ungapped alignment.
Here, C A, A T, T C and C G at database positions two to five all have diagonal zero. And the same four two-mers again at database positions eight to eleven all have diagonal six.''',
     Tab(180, L(4) + 10, [130] + [104] * 10, 48, [['d pos'] + [h[2] for h in hits], ['2-mer'] + [h[0] for h in hits], ['q pos'] + [h[1] for h in hits], ['diag j-i'] + [h[3] for h in hits]],
         color='black', size=26, fills={**{(3, k + 1): 'yellow' for k, h in enumerate(hits) if h[3] == 0}, **{(3, k + 1): 'green' for k, h in enumerate(hits) if h[3] == 6}}),
     T(9, 'diagonal counts:  ' + ',   '.join(f'{k}: {v}' for k, v in sorted(cnt.items())), size=32, color='black'))
beat(p, '''So diagonals zero and six each have four hits: two hot spots. The query's C A T C G matches the database twice. FASTA then scores the best regions, called init one, joins nearby regions allowing gaps, called init n, and finally runs a banded Smith-Waterman around the best diagonal, called opt.''',
     T(10, 'Hot spots: diagonal [h:0] and diagonal [h:6] (4 hits each) -> "CATCG" occurs twice in d', size=32, color='red'),
     T(11, 'Then: best regions (init1) -> join with gaps (initn) -> banded Smith-Waterman (opt)', size=31, color='black'),
     Stamp(1500, L(13), 'NUMERICAL', rot=-6))

p = page('BLAST: The Steps', 16)
beat(p, '''BLAST, the Basic Local Alignment Search Tool, from 1990, is the most used program in bioinformatics. Its steps. One: remove low-complexity regions, like A A A A A, which give false hits. Two: list every word of length w in the query: three letters for proteins, eleven for DNA.''',
     *[T(i, s, x=200, size=32, color='blue') for i, s in enumerate([
         '1. Filter [h:low-complexity] regions (e.g. AAAAAAA) -> avoid false hits',
         '2. List all query words of length [h:w] (w = 3 protein, 11 DNA)'])])
beat(p, '''Three: for each word, find all neighbourhood words, the words that score at least a threshold T against it, using BLOSUM62. Four: scan the database for exact matches to any of these words, using a fast lookup structure. Five: extend each hit in both directions without gaps, and stop when the score drops by more than X below the best seen. The result is a high-scoring segment pair, or HSP.''',
     *[T(2 + i, s, x=200, size=32, color='blue') for i, s in enumerate([
         '3. [h:Neighbourhood words]: all words scoring ≥ T against each query word (BLOSUM62)',
         '4. Scan the database for exact matches to these words (hash table / automaton)',
         '5. Extend each hit without gaps; stop when the score drops X below the best -> [h:HSP]'])])
beat(p, '''Six: from the best HSPs, do a gapped extension. Seven: compute the E-value for each alignment, and report the significant ones. In BLAST 2, from 1997, the two-hit method only extends when two hits fall on the same diagonal close together, which makes it about three times faster.''',
     *[T(5 + i, s, x=200, size=32, color='blue') for i, s in enumerate([
         '6. Gapped extension of the best HSPs', '7. Compute [h:E-values], report significant hits'])],
     T(8, 'BLAST 2 (1997): [h:two-hit] method: extend only if 2 hits on one diagonal are close (≈3× faster)', size=31, color='green'),
     Stamp(1500, L(10), 'STEPS: 7 MARKS', rot=-6))

p = page('BLAST Neighbourhood: Numerical', 16)
nb13 = neighborhood('PQG', 13); n11 = len(neighborhood('PQG', 11))
beat(p, f'''Take the query word P Q G. With BLOSUM62, its score against itself is P P seven, plus Q Q five, plus G G six: eighteen. Now change one letter. P E G scores seven plus two plus six, which is fifteen, because Q and E are similar. P R G and P K G score fourteen.''',
     T(0, 'Query word [h:PQG], BLOSUM62, threshold [h:T = 13]', size=34, color='black'),
     T(1, f"PQG: {B62[('P', 'P')]} + {B62[('Q', 'Q')]} + {B62[('G', 'G')]} = 18      PEG: 7 + {B62[('Q', 'E')]} + 6 = 15      PRG: 7 + {B62[('Q', 'R')]} + 6 = 14", size=31, color='blue'))
beat(p, f'''With threshold thirteen, exactly nine words make the list: P Q G eighteen, P E G fifteen, P K G and P R G fourteen, and P D G, P H G, P M G, P N G and P S G thirteen. Words like P Q A score twelve, just below the threshold. BLAST looks for all nine of these in the database, not just P Q G itself.''',
     Tab(180, L(3), [150] * 9, 56, [[w for w, s in nb13], [s for w, s in nb13]], color='blue', size=30, hdr=False, fills={(0, 0): 'yellow', (1, 0): 'yellow'}),
     T(6, f"just below: PQA = 7 + 5 + {B62[('G', 'A')]} = 12  (not listed)", size=31, color='black'))
beat(p, f'''The threshold T is a trade-off. Lower T, like eleven, gives {n11} words: more sensitive, but slower. Higher T gives fewer words: faster, but distant relatives may be missed.''',
     Tab(180, L(8), [400, 420, 680], 58, [['T', 'words for PQG', 'effect'], ['11', n11, 'more sensitive, slower'], ['13', len(nb13), 'BLASTP-like balance'], ['18', 1, 'exact only: fast, misses distant hits']],
         color='blue', size=30, fills={(2, 1): 'yellow'}),
     Stamp(1500, L(13), 'NUMERICAL', rot=-6))

p = page('E-value & Bit Score: Numerical', 16)
bs = bitscore(BL['S'], BL['lam'], BL['K']); Ev = evalue(BL['S'], BL['lam'], BL['K'], BL['m'], BL['n'])
beat(p, '''How do we know a hit is not just luck? The Karlin-Altschul statistics give the E-value: the number of hits with at least this score that we'd expect to see by chance in a search of this size. E equals K m n e to the minus lambda S. m and n are the query and database lengths. Lambda and K depend on the scoring system.''',
     Box(180, L(0) - 10, 1500, 90, None, 'red', fill='pink'),
     T(0, '[k:E = K · m · n · e^(-λS)]       bit score  [k:S\' = (λS - ln K) / ln 2]       E = m · n · 2^(-S\')', x=210, y=L(0) + 30, size=31, color='black'),
     T(2, 'E = expected number of chance hits with score ≥ S.   m = query length, n = database length', size=31))
beat(p, f'''The bit score normalises the raw score, so different matrices can be compared. Let's compute. BLOSUM62 with gap costs eleven and one has lambda zero point two six seven and K zero point zero four one. A query of two hundred fifty letters, a database of one hundred million letters, and a raw score of one hundred.
Bit score: zero point two six seven times one hundred is twenty-six point seven. Minus the natural log of zero point zero four one, which is minus three point one nine, gives twenty-nine point nine. Divided by the natural log of two: forty-three point one bits.''',
     T(4, f"λ = {BL['lam']}, K = {BL['K']} (BLOSUM62, gaps 11/1);  m = {BL['m']},  n = 10⁸,  raw score S = {BL['S']}", size=31, color='black'),
     T(5, f"S' = (0.267 × 100 - ln 0.041) / ln 2 = (26.7 + 3.19) / 0.693 = [h:{bs:.1f} bits]", x=220, size=32, color='black'))
beat(p, f'''E-value: m times n times two to the minus forty-three point one. That's two point five times ten to the ten, times about one point zero six times ten to the minus thirteen: zero point zero zero two six. So we'd expect only zero point zero zero two six such hits by chance: this hit is significant.
The rule of thumb: E below zero point zero zero one is strong evidence of homology; E around one or more is probably chance. Note: the same score in a ten times bigger database gives a ten times bigger E.''',
     T(7, f"E = 250 × 10⁸ × 2^(-{bs:.1f}) = [h:{Ev:.4f}]   ->  significant", x=220, size=32, color='black'),
     Tab(180, L(9), [300, 620], 56, [['E-value', 'meaning'], ['< 0.001', 'strong evidence of homology'], ['0.001 - 1', 'grey zone, check more'], ['≥ 1', 'probably chance']],
         color='blue', size=30, fills={(1, 0): 'green'}),
     T(0, 'Bigger database -> bigger E', x=1160, y=L(10), size=31, color='red'), T(0, 'for the same score (E ∝ m · n)', x=1160, y=L(11), size=31, color='red'),
     Stamp(1500, L(13) + 10, 'NUMERICAL', rot=-6))

p = page('The BLAST Family', 16)
beat(p, '''BLAST is really a family of programs, chosen by the type of query and database. BLASTN compares DNA with DNA. BLASTP compares protein with protein. BLASTX translates a DNA query in all six frames and compares it to proteins. TBLASTN compares a protein query to a DNA database translated in six frames. And TBLASTX translates both.''',
     Tab(180, 236, [300, 360, 400, 560], 60, [['Program', 'Query', 'Database', 'Use'], ['BLASTN', 'DNA', 'DNA', 'find similar genes / regions'], ['BLASTP', 'protein', 'protein', 'find protein homologs'],
                                              ['BLASTX', 'DNA -> 6 frames', 'protein', 'what does my DNA encode?'], ['TBLASTN', 'protein', 'DNA -> 6 frames', 'find unannotated genes'],
                                              ['TBLASTX', 'DNA -> 6 frames', 'DNA -> 6 frames', 'distant DNA (slow)']], color='blue', size=30, fills={(3, 0): 'yellow'}))
beat(p, '''Two special versions. MegaBLAST uses long words, like twenty-eight letters, for very fast searches of near-identical DNA. And PSI-BLAST, position-specific iterated BLAST, runs a search, builds a position-specific scoring matrix from the hits, and searches again with that matrix, repeating a few times. Each round finds more distant relatives. It's the bridge to profile methods.''',
     T(8, '[h:MegaBLAST]: long words (28) for near-identical DNA, very fast', size=32, color='black'),
     T(9, '[h:PSI-BLAST]: search -> build a PSSM (position-specific scores) from hits -> search again -> repeat', size=31, color='black'),
     T(10, '-> each round finds more distant relatives  (bridge to profile HMMs, ch 18)', size=31, color='green'),
     Stamp(1500, L(12), 'MOST ASKED', rot=-6))

# ===================================================================================== CH 17: SEQUENCING BY HYBRIDIZATION
p = chapter(17)

p = page('DNA Arrays and the Spectrum', 17)
beat(p, '''Sequencing by hybridization, or SBH, was proposed around 1988 as a way to read DNA. Make a DNA array: a chip with every possible short probe of length l, attached at known spots. For l equals eight, that's four to the power eight, sixty-five thousand five hundred thirty-six probes.''',
     T(0, '[h:SBH] (about 1988): a chip with [h:all 4ˡ probes] of length l at known spots', size=34, color='black'),
     T(1, 'l = 8:  4⁸ = 65,536 probes', x=220, size=32))
beat(p, '''Pour on many copies of the unknown DNA, labelled with a fluorescent dye. The DNA sticks, or hybridizes, to every probe that is complementary to a part of it. Scanning the chip shows which spots light up. So we learn which l-mers are in the DNA, but not their order. This set is called the spectrum of the DNA.''',
     *[Box(300 + 70 * (k % 8), L(3) + 70 * (k // 8), 60, 60, None, 'blue', fill=('green' if k in (3, 9, 12, 18, 21, 27, 30) else None)) for k in range(32)],
     T(0, 'lit spots = l-mers present', x=900, y=L(4), size=32, color='green'), T(0, 'order is NOT known', x=900, y=L(5), size=32, color='red'),
     Box(180, L(9) - 10, 1520, 90, None, 'red', fill='pink'),
     T(9, '[k:Spectrum(s, l)] = the set of all l-mers in s.   Problem: rebuild s from its spectrum', x=210, y=L(9) + 30, size=32, color='black'),
     Stamp(1500, L(11), 'PROBLEM', rot=-6))

p = page('Hamiltonian vs Eulerian Paths', 17)
beat(p, '''The first idea, by Lysov and others: make each l-mer a node, and draw an edge from one l-mer to another if the last l minus one letters of the first equal the first l minus one letters of the second. Then the DNA is a path that visits every node exactly once: a Hamiltonian path. Unfortunately, finding Hamiltonian paths is NP-complete.''',
     T(0, '[h:Idea 1] (Lysov): l-mers = [h:nodes], overlaps = edges  ->  visit every node once', size=33, color='black'),
     T(1, '= [h:Hamiltonian path]  ->  [r:NP-complete] (no fast algorithm known)', x=220, size=32))
beat(p, '''Pevzner's brilliant idea, in 1989: flip it around. Make each l minus one-mer a node, and each l-mer an edge, from its prefix to its suffix. Now the DNA is a path that uses every edge exactly once: an Eulerian path. And Eulerian paths can be found in linear time.''',
     T(3, '[h:Idea 2] (Pevzner, 1989): (l-1)-mers = [h:nodes], l-mers = [h:edges] (prefix -> suffix)', size=33, color='black'),
     T(4, '= [h:Eulerian path] (every edge once)  ->  [g:linear time]!', x=220, size=32))
beat(p, '''Euler's theorem tells us when such a path exists. The graph must be connected, and every node must be balanced: in-degree equals out-degree. Except for two nodes: the start, with one more outgoing edge, and the end, with one more incoming edge. This is the same graph idea, the de Bruijn graph, that modern genome assemblers like Velvet and SPAdes use today.''',
     T(6, "Euler: path exists if connected and all nodes balanced (in = out), except", size=32, color='black'),
     T(7, 'start: out - in = 1,    end: in - out = 1', x=220, size=32, color='red'),
     T(9, 'Same idea = the [h:de Bruijn graph] used by modern assemblers (Velvet, SPAdes)', size=32, color='green'),
     Stamp(1500, L(11), 'COMPARE', rot=-6))

p = page('SBH: Numerical', 17)
edges, outd, ind, start, recs = eulerian_reconstructions(SBH)
nodes = ['AT', 'TG', 'GG', 'GC', 'CG', 'GT', 'CA']
pos = {'AT': (260, 460), 'TG': (560, 460), 'GG': (860, 330), 'GC': (1160, 460), 'CA': (1460, 460), 'CG': (1010, 650), 'GT': (710, 650)}
beat(p, f'''The spectrum, with l equals three, is: A T G, T G G, T G C, G T G, G G C, G C A, G C G, and C G T. Eight three-mers. Each one becomes an edge between two-mers: A T G is an edge from A T to T G. T G G goes from T G to G G. And so on.''',
     T(0, 'Spectrum (l = 3): ' + ', '.join(SBH), size=32, color='black'),
     *[Node(pos[n], n, 'blue', r=40, size=26) for n in nodes],
     *[Arr(pos[a][0] + 40 * (pos[b][0] - pos[a][0]) / math.hypot(pos[b][0] - pos[a][0], pos[b][1] - pos[a][1]),
           pos[a][1] + 40 * (pos[b][1] - pos[a][1]) / math.hypot(pos[b][0] - pos[a][0], pos[b][1] - pos[a][1]),
           pos[b][0] - 44 * (pos[b][0] - pos[a][0]) / math.hypot(pos[b][0] - pos[a][0], pos[b][1] - pos[a][1]),
           pos[b][1] - 44 * (pos[b][1] - pos[a][1]) / math.hypot(pos[b][0] - pos[a][0], pos[b][1] - pos[a][1]), 'black', a + b[-1], size=22) for a, b in edges])
beat(p, f'''Check the degrees. A T has one edge out and none in: it's the start. C A has one edge in and none out: it's the end. Every other node is balanced: T G has two in and two out, G C two and two, and the rest one and one. So an Eulerian path exists.''',
     Tab(1290, L(10) - 10, [84] * 7, 46, [nodes, [f'{ind[n]}/{outd[n]}' for n in nodes]], color='black', size=24, hdr=False, fills={(1, 0): 'green', (1, 6): 'pink'}),
     T(0, 'in / out:', x=1100, y=L(10) + 20, size=26, color='black'))
beat(p, f'''Starting from A T, there are two different ways to use every edge once. One gives A T G C G T G G C A. The other gives A T G G C G T G C A. Both have exactly the same spectrum! So this spectrum can't tell them apart. That's SBH's weakness: repeated l minus one-mers create ambiguity, and real chips also have errors. SBH lost the race to other sequencing methods, but its graph idea won: it powers genome assembly today.''',
     T(12, f'Eulerian path 1: [h:{recs[0]}]      path 2: [h:{recs[1]}]', size=33, color='red'),
     T(13, 'Both have the same spectrum -> [r:ambiguous].  (Repeats + chip errors limited SBH)', size=31, color='black'),
     Stamp(1500, L(1) + 20, 'NUMERICAL', rot=-6))

# ===================================================================================== CH 18: PROFILE HMMs
p = chapter(18, 'Chapter eighteen. Profile hidden Markov models.')

p = page('Profile HMMs', 18)
beat(p, '''A profile describes a whole family of sequences, from its multiple alignment: which letters are likely at each position. The simplest profile is a position-specific scoring matrix, or PSSM. But a PSSM can't handle insertions and deletions well. A profile HMM, from Krogh and colleagues in 1994, and Sean Eddy's HMMER, adds states for them.''',
     T(0, 'Profile = model of a [h:family], built from its MSA.   PSSM: no indels.   [h:Profile HMM]: handles indels', size=31, color='black'))
bx = lambda k: 240 + 330 * k
beat(p, '''For each column of the alignment, there are three states. A match state M k emits a letter with position-specific probabilities. An insert state I k emits extra letters between columns, usually with background probabilities, and can loop on itself. And a delete state D k emits nothing: it skips a column. Transitions connect them from left to right.''',
     *[Box(bx(k) - 60, 560, 120, 90, f'M{k}', 'red', size=34, fill='pink') for k in (1, 2, 3)],
     *[Ell(bx(k) + 120, 420, 100, 80, f'I{k}', 'blue', size=30) for k in (1, 2)], *[Arr(bx(k) + 150, 422, bx(k) + 190, 422, 'blue', curve=-60) for k in (1, 2)],
     *[Ell(bx(k) - 50, 300, 100, 80, f'D{k}', 'grey', size=30) for k in (1, 2, 3)],
     *[Arr(bx(k) + 62, 605, bx(k + 1) - 62, 605, 'black') for k in (1, 2)],
     *[Arr(bx(k) + 40, 558, bx(k) + 130, 490, 'black') for k in (1, 2)], *[Arr(bx(k) + 218, 490, bx(k + 1) - 40, 558, 'black') for k in (1, 2)],
     *[Arr(bx(k) + 52, 340, bx(k + 1) - 52, 340, 'grey') for k in (1, 2)],
     *[Arr(bx(k) + 30, 558, bx(k + 1) - 30, 382, 'grey') for k in (1, 2)],
     T(0, 'M = match (emits, position-specific)', x=1360, y=L(6), size=28, color='red'),
     T(0, 'I = insert (emits, self-loop)', x=1360, y=L(7), size=28, color='blue'), T(0, 'D = delete (silent, skips)', x=1360, y=L(8), size=28, color='grey'))
beat(p, '''To score a new sequence against the family, run Viterbi through the profile HMM to find its best alignment, or forward for its total probability, and compare with a background model. Profile HMMs find much more distant relatives than BLAST.''',
     T(12, 'Score a sequence: [h:Viterbi] (best alignment) or [h:forward] (all paths), log-odds vs background', size=31, color='black'),
     T(13, '-> finds far more distant family members than pairwise BLAST', size=31, color='green'))

p = page('Building a Profile HMM: Numerical', 18)
match, em = profile(PROF)
mcols = [i for i, m in enumerate(match) if m]
beat(p, '''Let's build one from five DNA sequences, six columns wide. First, decide which columns are match columns. The common rule: a column is a match column if fewer than half of its entries are gaps. Columns three and four are mostly gaps, so they're insert columns. Columns one, two, five and six are match columns: M one to M four.''',
     *[Seq(240, L(1) + 50 * k, '  '.join(s), 38, 'blue') for k, s in enumerate(PROF)],
     *[T(0, ('M' if m else 'I'), x=240 + 3 * 22.8 * c + 2, y=L(1) - 46, size=30, color=('red' if m else 'blue')) for c, m in enumerate(match)],
     HL(240 + 3 * 22.8 * 2 - 6, L(1) - 36, 3 * 22.8 + 30, 50 * 5 + 4, 'sky'),
     T(0, 'rule: match column if gaps < 50%', x=900, y=L(1), size=30, color='black'),
     T(0, 'cols 3, 4: mostly gaps -> insert', x=900, y=L(2), size=30, color='blue'), T(0, 'cols 1, 2, 5, 6 -> M1, M2, M3, M4', x=900, y=L(3), size=30, color='red'))
beat(p, f'''Next, emission probabilities, with a pseudocount of one for each letter, so no probability is ever zero. Column one has four A's and one T. Adding one to each count: A five, C one, G one, T two, out of nine. So A is five ninths, zero point five six. Column two has three C's, one G and one gap: C four eighths, which is zero point five, G zero point two five, A and T zero point one two five.''',
     Tab(180, L(7) - 10, [200, 170, 170, 170, 170], 50, [['state', 'A', 'C', 'G', 'T']] + [[f'M{k + 1}'] + [f'{e[b]:.3f}' for b in 'ACGT'] for k, e in enumerate(em)],
         color='blue', size=28, fills={(1, 1): 'yellow', (2, 2): 'yellow', (3, 3): 'yellow', (4, 4): 'yellow'}),
     T(0, 'eₖ(b) = (count + 1) / (total + 4)', x=1120, y=L(8), size=30, color='black'), T(0, 'M1: A = (4+1)/(5+4) = 5/9 = 0.556', x=1120, y=L(9), size=28, color='black'),
     T(0, 'M2: C = (3+1)/(4+4) = 0.5', x=1120, y=L(10), size=28, color='black'))
beat(p, '''Transitions are counted the same way. From M one, four sequences go to M two, and sequence two, which has a gap in column two, goes to D two: so four fifths and one fifth. From M two, three sequences go straight to M three, and sequence four, with the extra T T, goes into the insert state: three quarters and one quarter.''',
     T(13, 'M1 -> M2: 4/5,  M1 -> D2: 1/5 (seq 2);    M2 -> M3: 3/4,  M2 -> I2: 1/4 (seq 4, "TT");  I2 -> I2: 1/2', size=28, color='black'),
     Stamp(1550, L(4) + 20, 'NUMERICAL', rot=-6))

p = page('Scoring with a Profile HMM', 18)
s1, s2 = profile_logodds('ACGT', em), profile_logodds('TGCA', em)
beat(p, f'''Now score a new sequence along the match states, using log-odds against a background of a quarter for each base. For A C G T: log two of zero point five five six over zero point two five is one point one five. Plus log two of zero point five over zero point two five, which is one. Plus one point one five, plus one point one five. Total: four point four six bits. Positive, so it fits the family.''',
     T(0, 'Log-odds score along M1..M4 (background 0.25):  S = Σ log₂( eₖ(xₖ) / 0.25 )', size=32, color='black'),
     T(1, f'ACGT: log₂(0.556/0.25) + log₂(0.5/0.25) + log₂(0.556/0.25) + log₂(0.556/0.25)', x=220, size=30),
     T(2, f'        = 1.15 + 1 + 1.15 + 1.15 = [h:{s1:.2f} bits]  ->  fits the family', x=220, size=31, color='black'))
beat(p, f'''For T G C A: each letter is unlikely at its position: log two of zero point two two two over zero point two five is minus zero point one seven, three times, plus zero. Total minus zero point five one. Negative: not a family member. A full search adds transition probabilities, using Viterbi or forward through all three kinds of states.''',
     T(4, f'TGCA: -0.17 + 0 - 0.17 - 0.17 = [h:{s2:.2f} bits]  ->  not a member', x=220, size=31, color='black'),
     T(5, 'Real scoring also includes transitions (Viterbi / forward through M, I, D states)', size=31))
beat(p, '''In practice: Pfam is a database of about twenty thousand protein families, each stored as a profile HMM. HMMER's hmmbuild makes a profile from an alignment, and hmmsearch searches a database with it. When you look up a new protein's domains in InterPro, profile HMMs are doing the work.''',
     Tab(180, L(7), [440, 1080], 58, [['Tool / database', 'What it does'], ['Pfam', '≈ 20,000 protein families, each a profile HMM'], ['HMMER: hmmbuild', 'MSA -> profile HMM'],
                                     ['HMMER: hmmsearch', 'search a database with a profile HMM'], ['InterPro', 'combines Pfam and others to annotate domains']], color='blue', size=30),
     Stamp(1500, L(13), 'APPLICATIONS', rot=-6))
