# ===================================================================================== CH 31: REVISION
p = chapter(31, 'Chapter thirty-one. Revision and exam questions.')

p = page('All Formulas: Sequences', 31)
FS = [('Edit distance', 'D(i,j) = min{ D(i-1,j-1) + [xᵢ≠yⱼ],  D(i-1,j) + 1,  D(i,j-1) + 1 }'),
      ('Global (NW)', 'F(i,j) = max{ F(i-1,j-1) + s(xᵢ,yⱼ),  F(i-1,j) - d,  F(i,j-1) - d };  F(i,0) = -id'),
      ('Local (SW)', 'same + 0 in the max;  answer = max cell;  traceback stops at 0'),
      ('Affine gap', 'γ(g) = -d - (g-1)e;   Gotoh: 3 tables M, Ix, Iy'),
      ('Log-odds', 's(a,b) = log( pₐᵦ / qₐqᵦ );   BLOSUM: s = 2 log₂(q / e)'),
      ('PAM', 'PAMn = (PAM1)ⁿ;  bigger PAM = more distant;  bigger BLOSUM = closer'),
      ('Alignments', 'C(2n, n) ≈ 2²ⁿ / √(πn);   MSA DP: O(2ᵏ nᵏ)'),
      ('E-value', "E = K m n e^(-λS);   S' = (λS - ln K) / ln 2;   E = m n 2^(-S')"),
      ('Viterbi', 'vₗ(i+1) = eₗ(xᵢ₊₁) · maxₖ vₖ(i) aₖₗ;   forward: replace max by Σ'),
      ('Posterior', 'P(πᵢ = k | x) = fₖ(i) bₖ(i) / P(x)'),
      ('Pair HMM', 'd = -log[ δ(1-ε-τ) / ((1-η)(1-2δ-τ)) ],   e = -log[ ε / (1-η) ]'),
      ('Profile HMM', 'eₖ(b) = (count + 1) / (total + 4);  match column if gaps < 50%')]
beat(p, '''Here are all the sequence formulas on one page. Edit distance, Needleman-Wunsch and Smith-Waterman, which differ only by the zero and the answer cell. Affine gaps, with Gotoh's three tables. The log-odds score, and the BLOSUM formula, two log two of q over e. PAM's matrix powers. And the number of alignments, two n choose n.''',
     *[x for i, (a, b) in enumerate(FS[:7]) for x in (T(i, a, size=29, font='bold', color='red'), T(i, b, x=470, size=29, color='black'))])
beat(p, '''BLAST's E-value and bit score. The Viterbi and forward recurrences, and the posterior. The pair HMM's gap penalties. And the profile HMM's emissions with pseudocounts. Pause the video and copy this page: it's your formula sheet for unit three.''',
     *[x for i, (a, b) in enumerate(FS[7:]) for x in (T(7 + i, a, size=29, font='bold', color='red'), T(7 + i, b, x=470, size=29, color='black'))],
     Stamp(1550, L(13), 'COPY THIS', rot=-6))

p = page('All Formulas: Structures, Trees, Systems', 31)
FT = [('RMSD', 'RMSD = √( (1/N) Σ dᵢ² );   < 2 Å very similar'),
      ('TM-score', 'TM = (1/L) Σ 1 / (1 + (dᵢ/d₀)²);   d₀ = 1.24 (L-15)^(1/3) - 1.8;   > 0.5 same fold'),
      ('Chou-Fasman', 'helix: 4 of 6 with Pα > 1.03;  sheet: 3 of 5 with Pβ > 1.00'),
      ('Number of trees', 'unrooted (2n-5)!!,   rooted (2n-3)!!'),
      ('Neighbour-joining', 'Q(i,j) = (n-2) d(i,j) - Rᵢ - Rⱼ;   branch i = d/2 + (Rᵢ - Rⱼ)/(2(n-2))'),
      ('Fitch / Sankoff', 'intersect else union (+1);   sₖ(a) = Σ children min_b [ s(b) + c(a,b) ]'),
      ('Jukes-Cantor', 'd = -¾ ln(1 - 4p/3);   K2P: d = -½ ln(1-2P-Q) - ¼ ln(1-2Q)'),
      ('Likelihood', 'L = Πsites Σroot πₐ Lᵣ(a)   (pruning, bottom-up)'),
      ('Nussinov', 'γ(i,j) = max{ γ(i+1,j), γ(i,j-1), γ(i+1,j-1)+1, maxₖ γ(i,k)+γ(k+1,j) }'),
      ('Clustering coeff.', 'C(i) = 2eᵢ / (kᵢ(kᵢ-1));   scale-free P(k) ∝ k^(-γ)'),
      ('Microarray', 'M = log₂(R/G);  t = (mean₂ - mean₁) / SE;  BH: p(r) ≤ (r/m) α'),
      ('Images', 'Dice = 2|A∩B| / (|A|+|B|);   IoU = |A∩B| / |A∪B|;   Otsu: max w₀w₁(μ₀-μ₁)²')]
beat(p, '''Now units four to six. RMSD and TM-score, with d zero. Chou-Fasman's rules. The number of trees. Neighbour-joining's Q and branch lengths. Fitch and Sankoff.''',
     *[x for i, (a, b) in enumerate(FT[:6]) for x in (T(i, a, size=29, font='bold', color='red'), T(i, b, x=500, size=29, color='black'))])
beat(p, '''Jukes-Cantor and Kimura distances. The likelihood with Felsenstein's pruning. Nussinov's recurrence. The clustering coefficient and the power law. The microarray log ratio, t-test and Benjamini-Hochberg rule. And for images: Dice, IoU and Otsu's criterion.''',
     *[x for i, (a, b) in enumerate(FT[6:]) for x in (T(6 + i, a, size=29, font='bold', color='red'), T(6 + i, b, x=500, size=29, color='black'))],
     Stamp(1550, L(13), 'COPY THIS', rot=-6))

p = page('Algorithm Complexities', 31)
beat(p, '''Examiners love asking for time complexity. Here's every algorithm in one table. All the pairwise alignment algorithms are order n m time. Hirschberg keeps that time but needs only linear space. Exact multiple alignment is exponential in the number of sequences. Viterbi and forward are order N squared L. Nussinov is L cubed, and CYK for SCFGs is L cubed M cubed. Fitch is linear per site, Sankoff is n k squared, Felsenstein's pruning is n times sixteen per site. Neighbour-joining and UPGMA are n cubed. And large parsimony and exact MSA are NP-hard.''',
     Tab(180, 236, [560, 380, 300, 300], 52, [['Algorithm', 'Time', 'Space', 'Chapter'],
                                              ['Edit distance, NW, SW, Gotoh', 'O(nm)', 'O(nm)', '7, 9, 10'], ['Hirschberg', 'O(nm)', '[h:O(n + m)]', '14'],
                                              ['Exact MSA (k sequences)', '[r:O(2ᵏ nᵏ)] NP-hard', 'O(nᵏ)', '15'], ['Viterbi / forward (N states)', 'O(N² L)', 'O(NL)', '11, 12'],
                                              ['Exon chaining', 'O(n log n)', 'O(n)', '13'], ['Eulerian path (SBH)', 'O(edges)', 'O(edges)', '17'],
                                              ['Nussinov / CYK', 'O(L³) / O(L³M³)', 'O(L²)', '27'], ['Fitch / Sankoff (per site)', 'O(n) / O(nk²)', 'O(n) / O(nk)', '24'],
                                              ['Felsenstein pruning (per site)', 'O(n · 4²)', 'O(n)', '26'], ['UPGMA, neighbour-joining', 'O(n³)', 'O(n²)', '23'],
                                              ['Large parsimony', '[r:NP-hard]', '-', '25']], color='blue', size=27),
     Stamp(1550, L(13), 'MOST ASKED', rot=-6))

p = page('Most Asked Exam Questions', 31)
QS = [('Unit 1-2', 'Define bioinformatics, scope, applications · central dogma · genetic code, ORFs · exons/introns · homology'),
      ('Unit 3 (a)', 'Edit distance · PAM vs BLOSUM · NW and SW numericals + comparison · affine gaps (Gotoh)'),
      ('Unit 3 (b)', 'HMM: Viterbi / forward numerical · pair HMM · spliced alignment · Hirschberg'),
      ('Unit 3 (c)', 'MSA: SP score, center star, ClustalW · FASTA vs BLAST, steps, E-value · SBH (Euler) · profile HMM'),
      ('Unit 4', 'Ramachandran plot · RMSD, TM-score · DALI, CE · Chou-Fasman · homology modelling · AlphaFold'),
      ('Unit 5', 'UPGMA / NJ numerical · Fitch, Sankoff · large parsimony, NNI · Jukes-Cantor · ML pruning · Nussinov, SCFG'),
      ('Unit 6', 'Networks: degree, clustering, scale-free · Boolean network · microarray steps, log ratio, FDR · Dice, Otsu')]
beat(p, '''Now the most asked questions. Units one and two: define bioinformatics and its applications, the central dogma, the genetic code and reading frames, exons and introns, and homology. Unit three: edit distance; PAM versus BLOSUM; Needleman-Wunsch and Smith-Waterman numericals; and affine gaps. Then HMMs with Viterbi, pair HMMs, spliced alignment and Hirschberg. Then MSA, BLAST and FASTA with E-values, sequencing by hybridization, and profile HMMs.''',
     *[x for i, (u, q) in enumerate(QS[:4]) for x in (T(2 * i, u, size=31, font='bold', color='red'), T(2 * i + 1, q, x=220, size=27, color='blue'))])
beat(p, '''Unit four: the Ramachandran plot, RMSD and TM-score, DALI and CE, Chou-Fasman, homology modelling, and AlphaFold. Unit five: U P G M A and neighbour-joining numericals, Fitch and Sankoff, large parsimony with NNI, Jukes-Cantor, maximum likelihood with pruning, and Nussinov with SCFGs. Unit six: network measures, Boolean networks, microarray steps with log ratios and F D R, and Dice and Otsu for images.''',
     *[x for i, (u, q) in enumerate(QS[4:]) for x in (T(8 + 2 * i, u, size=31, font='bold', color='red'), T(9 + 2 * i, q, x=220, size=27, color='blue'))],
     Stamp(1550, L(14) - 10, 'REVISE THESE', rot=-6))

p = page('How to Write Answers for Full Marks', 31)
beat(p, '''How to write answers for full marks. One: start with a clear definition, and name who proposed the method and when, like Smith and Waterman, 1981. Two: write the recurrence or formula in a box. Three: for numericals, draw the full table, show a few cell calculations, and trace back with arrows, exactly like in this video.''',
     *[T(i, s, x=200, size=34, color='blue') for i, s in enumerate([
         '1. Start with a [h:definition] + who proposed it and when', '2. Write the [h:recurrence / formula] in a box', '3. Numericals: [h:full table], a few cell calculations, traceback arrows'])])
beat(p, '''Four: draw a diagram: an HMM with its states, a tree, a de Bruijn graph, or a Ramachandran plot. Five: box the final answer, like the score or the alignment. Six: end with the time complexity, and a comparison table: global versus local, PAM versus BLOSUM, UPGMA versus neighbour-joining.
Practise each numerical from this video once on paper, and you'll be ready.''',
     *[T(3 + i, s, x=200, size=34, color='blue') for i, s in enumerate([
         '4. Draw a [h:diagram] (HMM states, tree, de Bruijn graph, Ramachandran plot)', '5. [h:Box] the final answer (score, alignment, tree)',
         '6. End with [h:complexity] + a comparison table'])],
     T(8, 'Practise every numerical from this video once on paper!', size=36, color='green'),
     Stamp(1500, L(10), 'ALL THE BEST', color='green', rot=-6, size=40))

# ===================================================================================== OUTRO
p = page('All the Best!', 0, kind='outro')
beat(p, '''That's the complete Bioinformatics syllabus, all six units: the biology basics, sequence alignment from edit distance to profile HMMs, BLAST and sequencing by hybridization,
protein structure alignment and prediction up to AlphaFold, phylogenetic trees with parsimony, likelihood and grammars, and finally networks, microarrays and biomedical images.''')
beat(p, '''The handwritten notes from this video are in a free P D F; the link is in the description. If this helped you, share it with friends who have the exam, and subscribe to TechVibe24.
Comment below which subject you want next. All the best for your exams!''')
