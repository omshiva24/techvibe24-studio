# ===================================================================================== CH 19: PROTEIN STRUCTURE BASICS
p = chapter(19, 'Unit four: structures. Chapter nineteen. Protein structure basics.')

p = page('The Protein Backbone', 19)
beat(p, '''Every amino acid has the same core: a central carbon atom called C alpha, joined to an amino group, a carboxyl group, a hydrogen, and a side chain R. In a protein, the carboxyl of one amino acid joins the amino group of the next, by a peptide bond, releasing water. The repeating chain N, C alpha, C, N, C alpha, C is the backbone.''',
     T(0, 'Amino acid: central [h:Cα] + amino group (NH₂) + carboxyl group (COOH) + H + side chain [h:R]', size=32, color='black'),
     *[x for k in range(3) for x in (Ell(300 + 420 * k, 380, 90, 70, 'N', 'blue', size=30), Ell(430 + 420 * k, 380, 90, 70, 'Cα', 'red', size=30), Ell(560 + 420 * k, 380, 90, 70, 'C', 'black', size=30),
                                      Ln([(390 + 420 * k, 415), (430 + 420 * k, 415)], 'black', 4), Ln([(520 + 420 * k, 415), (560 + 420 * k, 415)], 'black', 4),
                                      T(0, 'R', x=462 + 420 * k, y=540, size=32, color='green'), Ln([(475 + 420 * k, 450), (475 + 420 * k, 505)], 'green', 3))],
     *[Ln([(650 + 420 * k, 415), (720 + 420 * k, 415)], 'red', 5) for k in range(2)],
     T(0, 'peptide bond (planar)', x=640, y=350, size=26, color='red'))
beat(p, '''The peptide bond is rigid and flat, because it partly behaves like a double bond. So the backbone can only rotate around two bonds per amino acid. Phi is the rotation around the bond between N and C alpha. Psi is the rotation around the bond between C alpha and C. And omega, around the peptide bond itself, is almost always one eighty degrees. So a protein's backbone shape is fully described by a list of phi and psi angles.''',
     T(8, 'Peptide bond is rigid and flat ->  backbone rotates only around 2 bonds per residue:', size=32, color='black'),
     T(9, '[h:φ (phi)]: around N-Cα          [h:ψ (psi)]: around Cα-C          ω (omega) ≈ 180° (peptide bond)', x=220, size=31),
     T(11, 'Backbone shape = the list of (φ, ψ) angles of all residues', size=33, color='green'),
     Stamp(1500, L(13), 'DEFINE φ, ψ', rot=-6))

p = page('The Ramachandran Plot', 19)
RP = mapper(560, 600, 1.35)
beat(p, '''In 1963, G. N. Ramachandran and colleagues, at the University of Madras, in India, plotted phi against psi and showed that most combinations are impossible, because atoms would bump into each other. Only a few regions are allowed. This is the Ramachandran plot.''',
     Ln([RP(-180, 0), RP(180, 0)], 'grey', 2), Ln([RP(0, -180), RP(0, 180)], 'grey', 2), Box(*RP(-180, 180), 360 * 1.35, 360 * 1.35, None, 'black'),
     T(0, 'φ', x=RP(180, 0)[0] + 14, y=RP(180, 0)[1] + 10, size=34, color='black'), T(0, 'ψ', x=RP(0, 180)[0] - 10, y=RP(0, 180)[1] - 14, size=34, color='black'),
     *[T(0, str(v), x=RP(v, 0)[0] - 22, y=RP(-180, -180)[1] + 30, size=22, color='grey') for v in (-180, -90, 90, 180)],
     *[T(0, str(v), x=RP(-180, 0)[0] - 64, y=RP(0, v)[1] + 8, size=22, color='grey') for v in (-180, -90, 90, 180)],
     T(0, 'Ramachandran (1963), Madras, India', x=1000, y=L(1), size=31, color='black'))
beat(p, '''The biggest allowed region, at bottom left, is the right-handed alpha helix, around phi minus sixty, psi minus forty-five. At top left is the beta sheet region, around phi minus one twenty, psi plus one thirty. And a small region at top right is the rare left-handed helix.''',
     Ell(*RP(-100, -10), 75 * 1.35, 70 * 1.35, None, 'red'), T(0, 'α-helix', x=RP(-150, -75)[0], y=RP(-150, -75)[1] + 30, size=28, color='red'),
     Ell(*RP(-170, 180), 120 * 1.35, 80 * 1.35, None, 'blue'), T(0, 'β-sheet', x=RP(-178, 88)[0], y=RP(-178, 88)[1] + 14, size=28, color='blue'),
     Ell(*RP(40, 75), 45 * 1.35, 50 * 1.35, None, 'green'), T(0, 'left α', x=RP(45, 20)[0], y=RP(45, 20)[1] + 10, size=24, color='green'),
     T(0, 'α-helix: φ ≈ -60°, ψ ≈ -45°', x=1000, y=L(3), size=30, color='red'), T(0, 'β-sheet: φ ≈ -120°, ψ ≈ +130°', x=1000, y=L(4), size=30, color='blue'),
     T(0, 'left-handed helix: φ ≈ +60° (rare)', x=1000, y=L(5), size=30, color='green'))
beat(p, '''Two special amino acids: glycine, with no side chain, can go almost anywhere on the plot. Proline, whose side chain loops back to its own backbone, is very restricted. The plot is used to check protein models: in a good model, over ninety percent of residues fall in the favoured regions.''',
     T(7, 'Glycine (no side chain): almost anywhere.  Proline: very restricted.', x=1000, size=28, color='black'),
     T(9, 'Use: [h:validate models]', x=1000, size=32, color='black'), T(10, 'good model: > 90% in favoured regions', x=1000, size=30, color='green'),
     Stamp(1500, L(13), 'DRAW THIS', rot=-6))

p = page('Secondary Structure & Classification', 19)
beat(p, '''The two main secondary structures. The alpha helix is a right-handed spiral, with three point six residues per turn, and a rise of one point five angstroms per residue, so the pitch is five point four angstroms. It's held by hydrogen bonds from the C O of residue i to the N H of residue i plus four. The beta sheet is made of extended strands lying side by side, with hydrogen bonds between strands, which can run parallel or antiparallel. Turns and loops connect them.''',
     Tab(180, 236, [300, 620, 620], 60, [['', 'α-helix', 'β-sheet'], ['Shape', 'right-handed spiral', 'extended strands side by side'], ['Numbers', '3.6 residues/turn, 1.5 Å rise, 5.4 Å pitch', 'strands 5-10 residues'],
                                         ['H-bonds', 'C=O (i) -> N-H (i + 4), within the helix', 'between neighbouring strands'], ['Types', 'also 3₁₀ and π helices (rare)', 'parallel / antiparallel']],
         color='blue', size=29))
beat(p, '''Structures are stored in the Protein Data Bank, P D B, founded in 1971, which now holds over two hundred thousand structures. To organise them, two classification databases group proteins by shape. SCOP uses four levels: class, fold, superfamily and family. CATH uses class, architecture, topology and homologous superfamily: C A T H.''',
     T(7, '[h:PDB] (1971): over 200,000 experimental structures (X-ray, NMR, cryo-EM)', size=32, color='black'),
     T(8, '[h:SCOP]: class -> fold -> superfamily -> family', size=32, color='black'),
     T(9, '[h:CATH]: Class -> Architecture -> Topology -> Homologous superfamily', size=32, color='black'),
     T(11, 'Classes: all-α, all-β, α/β (mixed), α+β (separate)', size=31, color='green'),
     Stamp(1500, L(13), 'SHORT NOTE', rot=-6))

# ===================================================================================== CH 20: PROTEIN STRUCTURE ALIGNMENT
p = chapter(20)

p = page('Why Align Structures?', 20)
beat(p, '''Protein structure is far more conserved than sequence. Two proteins can have less than twenty percent sequence identity, so a sequence alignment sees nothing, and yet fold into almost the same shape, with the same function. So comparing structures directly finds distant relationships that sequences miss.''',
     T(0, 'Structure is [h:more conserved] than sequence:', size=34, color='black'),
     T(1, '< 20% sequence identity, yet the [h:same fold] and function  ->  sequence methods miss it', x=220, size=31))
beat(p, '''The structure alignment problem has two parts. First, find which residues of protein A correspond to which residues of protein B. Second, find the rigid motion, a rotation and a translation, that best places one structure on top of the other. These two depend on each other, which makes the problem hard. Many methods alternate between them.''',
     T(3, '[h:Structure alignment] = 2 linked problems:', size=34, color='black'),
     T(4, '1. [h:Correspondence]: which residue of A matches which residue of B?', x=220, size=32),
     T(5, '2. [h:Superposition]: the best rotation + translation to place B on A', x=220, size=32),
     T(7, 'Each depends on the other -> methods alternate, or use distance matrices (DALI)', size=31, color='green'),
     Stamp(1500, L(9), 'PROBLEM', rot=-6))

p = page('RMSD: Numerical', 20)
dd2 = ((STRUCT_A - STRUCT_B) ** 2).sum(1)
beat(p, '''Once the correspondence and superposition are fixed, how close are the two structures? The standard measure is the root mean square deviation, RMSD: the square root of the average squared distance between matching atoms, usually the C alpha atoms.''',
     Box(180, L(0) - 10, 1300, 90, None, 'red', fill='pink'),
     T(0, '[k:RMSD = √( (1/N) · Σᵢ dᵢ² )]      dᵢ = distance between matching Cα atoms', x=210, y=L(0) + 30, size=34, color='black'))
fmt3 = lambda v: '(' + ', '.join(f'{c:g}' for c in v) + ')'
beat(p, f'''Here are four matching C alpha atoms from two structures, already superimposed, in angstroms. For atom one: zero point two squared plus zero point one squared: zero point zero five. Atom two: zero point zero three. Atom three: zero point zero five. Atom four: zero point zero six. The sum is zero point one nine. Divide by four: zero point zero four seven five. The square root: zero point two two angstroms.''',
     Tab(180, L(2), [130, 340, 400, 200], 58, [['atom', 'A (x, y, z)', 'B (x, y, z)', 'dᵢ²']] + [[k + 1, fmt3(STRUCT_A[k]), fmt3(STRUCT_B[k]), f'{dd2[k]:.2f}'] for k in range(4)] + [['', '', 'sum', f'{dd2.sum():.2f}']],
         color='blue', size=29, fills={(5, 3): 'yellow'}),
     T(9, f'RMSD = √(0.19 / 4) = √0.0475 = [h:{rmsd(STRUCT_A, STRUCT_B):.2f} Å]', size=36, color='black'))
beat(p, f'''If we let the computer find the best superposition, using the Kabsch algorithm, the RMSD drops to zero point one seven angstroms. How to read RMSD: below about two angstroms, the structures are very similar. Above about four, they're different. But RMSD grows with protein length, and a few badly matched loops can dominate it. That's why we also use TM-score.''',
     T(10, f'After optimal superposition (Kabsch): RMSD = [h:{kabsch_rmsd(STRUCT_A, STRUCT_B):.2f} Å]', size=32, color='black'),
     T(12, 'RMSD < 2 Å: very similar;   > 4 Å: different.   [r:Grows with length; outliers dominate]', size=31, color='black'),
     Stamp(1500, L(3), 'NUMERICAL', rot=-6))

p = page('Kabsch, DALI & CE', 20)
beat(p, '''The Kabsch algorithm, from 1976, finds the rotation that minimises RMSD for a fixed correspondence. Step one: move both structures so their centres are at the origin. Step two: compute the three by three covariance matrix H, A transpose B. Step three: take its singular value decomposition, H equals U sigma V transpose. The best rotation is V times U transpose, with a sign fix so it's a true rotation, not a mirror.''',
     T(0, '[h:Kabsch] (1976): best rotation for a fixed correspondence', size=34, color='black'),
     T(1, '1. centre both (subtract centroids)   2. H = Aᵀ B (3 × 3)   3. SVD: H = U Σ Vᵀ   4. R = V · diag(1, 1, d) · Uᵀ', x=220, size=29),
     T(2, 'd = sign(det(V Uᵀ)) avoids a mirror image', x=220, size=29, color='green'))
beat(p, '''DALI, by Holm and Sander in 1993, avoids superposition altogether. It compares the internal distance matrices of the two proteins: the table of distances between every pair of C alpha atoms. Similar structures have similar patterns in these matrices, wherever they are in space. DALI reports a Z-score; above two usually means a real similarity.''',
     T(4, '[h:DALI] (Holm & Sander, 1993): compare [h:Cα-Cα distance matrices], no superposition needed', size=32, color='black'),
     T(5, 'distance matrices do not change under rotation -> compare patterns.   Z-score > 2 = similar', x=220, size=29))
beat(p, '''CE, combinatorial extension, by Shindyalov and Bourne in 1998, cuts both proteins into short fragments of eight residues, finds pairs of fragments that superimpose well, called aligned fragment pairs, and extends a path of them. And TM-align, from 2005, optimises the TM-score directly. It's one of the most used tools today.''',
     T(7, '[h:CE] (Shindyalov & Bourne, 1998): aligned fragment pairs (8 residues), extend a path of AFPs', size=32, color='black'),
     T(8, '[h:TM-align] (Zhang & Skolnick, 2005): maximise TM-score directly; very widely used', size=32, color='black'),
     Tab(180, L(9) - 6, [300, 620, 600], 50, [['Method', 'Idea', 'Score'], ['Kabsch', 'optimal rotation (SVD)', 'RMSD'], ['DALI', 'distance matrices', 'Z-score'], ['CE', 'aligned fragment pairs', 'Z-score, RMSD'],
                                          ['TM-align', 'optimise TM-score', 'TM-score']], color='blue', size=29))

p = page('TM-score: Numerical', 20)
d0 = tm_d0(100)
beat(p, '''TM-score, from Zhang and Skolnick, fixes RMSD's problems. Each matched residue contributes between zero and one: one over one plus d i over d zero, squared. Close residues contribute nearly one; far residues contribute little, so outliers can't dominate. We divide by the length L of the target. And d zero grows with length, so the score is independent of protein size.''',
     Box(180, L(0) - 10, 1500, 90, None, 'red', fill='pink'),
     T(0, '[k:TM = (1/L) · Σᵢ 1 / (1 + (dᵢ / d₀)²)]       d₀ = 1.24 · (L - 15)^(1/3) - 1.8', x=210, y=L(0) + 30, size=33, color='black'),
     T(2, 'close residues -> ≈ 1;  far residues -> ≈ 0  (outliers cannot dominate);  length-independent', size=31))
beat(p, f'''Numerical: a protein of length one hundred. d zero is one point two four times eighty-five to the power one third, which is four point four oh, minus one point eight: three point six five angstroms. Suppose eighty residues are one angstrom apart, and twenty are five angstroms apart. Each close residue contributes one over one plus zero point two seven four squared: zero point nine three. Each far residue: one over one plus one point three seven squared: zero point three five.''',
     T(4, f'L = 100:  d₀ = 1.24 × 85^(1/3) - 1.8 = 1.24 × 4.40 - 1.8 = [h:{d0:.2f} Å]', size=32, color='black'),
     T(5, f'80 residues at 1 Å:  1 / (1 + (1/3.65)²) = {1 / (1 + (1 / d0) ** 2):.3f}', x=220, size=31),
     T(6, f'20 residues at 5 Å:  1 / (1 + (5/3.65)²) = {1 / (1 + (5 / d0) ** 2):.3f}', x=220, size=31))
beat(p, f'''TM-score equals eighty times zero point nine three, plus twenty times zero point three five, divided by one hundred: zero point eight one. The rule: TM-score above zero point five means the two proteins have the same fold. Below zero point one seven means they're as different as random structures.''',
     T(8, f'TM = (80 × {1 / (1 + (1 / d0) ** 2):.3f} + 20 × {1 / (1 + (5 / d0) ** 2):.3f}) / 100 = [h:{tm_score([1.0] * 80 + [5.0] * 20, 100):.2f}]', size=34, color='black'),
     Tab(180, L(10), [400, 900], 56, [['TM-score', 'meaning'], ['> 0.5', 'same fold'], ['0.17 - 0.5', 'partly similar'], ['< 0.17', 'like random structures']], color='blue', size=30,
         fills={(1, 0): 'green'}),
     Stamp(1500, L(8), 'NUMERICAL', rot=-6))

# ===================================================================================== CH 21: PROTEIN STRUCTURE PREDICTION
p = chapter(21)

p = page("Levinthal's Paradox: Numerical", 21)
conf, sec, yrs = levinthal()
beat(p, '''Can we predict a protein's 3D structure from its sequence? Anfinsen showed that the sequence alone decides the fold: unfold a protein in the lab, and it refolds by itself. So in principle, yes. But a famous thought experiment, Levinthal's paradox, shows why it's hard.''',
     T(0, "Anfinsen: the [h:sequence alone decides the fold] (unfolded proteins refold by themselves)", size=33, color='black'))
beat(p, f'''Suppose each residue's backbone can take just three shapes. A protein of one hundred residues then has three to the power one hundred shapes: about five times ten to the forty-seven. If the protein tried ten to the thirteen shapes every second, it would need about five times ten to the thirty-four seconds: one point six times ten to the twenty-seven years. The universe is only fourteen billion years old.''',
     T(2, '100 residues, 3 shapes each:  3¹⁰⁰ ≈ [h:5.15 × 10⁴⁷] conformations', size=34, color='black'),
     T(3, 'at 10¹³ tries per second:  5.15 × 10⁴⁷ / 10¹³ = 5.15 × 10³⁴ s ≈ [h:1.6 × 10²⁷ years]', size=34, color='black'),
     T(4, '(the universe is only about 1.4 × 10¹⁰ years old)', x=220, size=30, color='red'))
beat(p, '''Yet real proteins fold in milliseconds to seconds. So folding can't be a random search. The energy landscape is shaped like a funnel that guides the protein downhill to its native state. For prediction, this means we can't search blindly either: we need clever methods.''',
     T(6, 'Real proteins fold in [h:milliseconds to seconds] -> not a random search', size=33, color='black'),
     T(7, 'Energy landscape is a [h:funnel] that guides folding -> prediction needs clever methods too', size=32, color='green'),
     Stamp(1500, L(9), 'NUMERICAL', rot=-6))

p = page('Secondary Structure: Chou-Fasman', 21)
beat(p, '''The first secondary structure prediction method was by Chou and Fasman in 1974. From known structures, they computed a propensity for each amino acid: how much more often it appears in helices, or sheets, than average. A propensity above one means it likes that structure; below one means it avoids it.''',
     T(0, '[h:Chou-Fasman] (1974): propensity  Pα(a) = (fraction of a in helices) / (fraction of all residues in helices)', size=30, color='black'),
     T(1, 'P > 1: likes that structure (former);   P < 1: avoids it (breaker)', x=220, size=31))
CFT = [('Glu E', 'E'), ('Met M', 'M'), ('Ala A', 'A'), ('Leu L', 'L'), ('Lys K', 'K'), ('Val V', 'V'), ('Ile I', 'I'), ('Tyr Y', 'Y'), ('Phe F', 'F'), ('Pro P', 'P'), ('Gly G', 'G')]
beat(p, '''Here are some values. Strong helix formers: glutamate one point five one, methionine one point four five, alanine one point four two. Strong sheet formers: valine one point seven, isoleucine one point six, tyrosine one point four seven. And proline and glycine break both: proline zero point five seven for helices and zero point five five for sheets.''',
     Tab(180, L(3), [180] + [118] * 11, 54, [['', *[a for a, _ in CFT]], ['Pα'] + [f'{CF_A[c]:.2f}' for _, c in CFT], ['Pβ'] + [f'{CF_B[c]:.2f}' for _, c in CFT]], color='blue', size=26,
         fills={**{(1, k): 'pink' for k in (1, 2, 3)}, **{(2, k): 'sky' for k in (6, 7, 8)}, **{(1, k): 'grey' for k in (10, 11)}, **{(2, k): 'grey' for k in (10, 11)}}))
beat(p, '''The rules. A helix starts where four out of six neighbouring residues are helix formers, with P alpha above one point oh three. A sheet starts where three out of five are sheet formers. The region is extended in both directions until the average propensity falls below one. Finally, a region is called helix if its average P alpha is above one point oh three and larger than its average P beta, and sheet if average P beta is above one point oh five and larger than P alpha.''',
     T(7, 'Helix nucleus: [h:4 of 6] residues with Pα > 1.03.   Sheet nucleus: [h:3 of 5] with Pβ > 1.00', size=31, color='black'),
     T(8, 'Extend both ways until the average of 4 residues drops below 1.00', size=31),
     T(9, 'Helix if avg Pα > 1.03 and > avg Pβ;    sheet if avg Pβ > 1.05 and > avg Pα', size=31, color='black'),
     Stamp(1500, L(11), 'RULES', rot=-6))

p = page('Chou-Fasman: Numerical', 21)
w1, w2 = CF_SEQ[:6], CF_SEQ2[:6]
a1, b1 = cf_window(w1); a2, b2 = cf_window(w2)
beat(p, f'''Window one: M E E L L K. P alpha values: one point four five, one point five one, one point five one, one point two one, one point two one, one point one six. All six are above one point oh three, so this is a helix nucleus. The average P alpha is one point three four. The P beta values average only zero point eight six. So: helix.''',
     Tab(180, L(1), [180] + [140] * 6 + [180], 56, [['residue'] + list(w1) + ['average'], ['Pα'] + [f'{CF_A[c]:.2f}' for c in w1] + [f'{a1:.2f}'], ['Pβ'] + [f'{CF_B[c]:.2f}' for c in w1] + [f'{b1:.2f}']],
         color='blue', size=29, fills={(1, 7): 'pink'}),
     T(5, f'6 of 6 have Pα > 1.03 (helix nucleus);  avg Pα = {a1:.2f} > 1.03 and > avg Pβ = {b1:.2f}  ->  [h:HELIX]', size=31, color='black'))
beat(p, f'''Window two: K I I F V V. P alpha averages one point one oh, which is above one point oh three. But P beta averages one point four five: isoleucine one point six, valine one point seven. Five of six are sheet formers. P beta is above one point oh five and larger than P alpha, so: sheet.''',
     Tab(180, L(7), [180] + [140] * 6 + [180], 56, [['residue'] + list(w2) + ['average'], ['Pα'] + [f'{CF_A[c]:.2f}' for c in w2] + [f'{a2:.2f}'], ['Pβ'] + [f'{CF_B[c]:.2f}' for c in w2] + [f'{b2:.2f}']],
         color='blue', size=29, fills={(2, 7): 'sky'}),
     T(11, f'avg Pβ = {b2:.2f} > 1.05 and > avg Pα = {a2:.2f}  ->  [h:SHEET]', size=32, color='black'))
beat(p, '''Chou-Fasman is simple, but only about fifty to sixty percent accurate, because it looks at single residues, not their context.''',
     T(13, 'Accuracy only ≈ 50-60%: looks at single residues, ignores context', size=32, color='red'),
     Stamp(1500, L(13) - 10, 'NUMERICAL', rot=-6))

p = page('Better Secondary Structure Methods', 21)
beat(p, '''Accuracy is measured by Q three: the percentage of residues correctly predicted as helix, sheet or coil. For example, if seventy-two out of ninety residues are right, Q three is eighty percent. The methods improved over the years. GOR, from 1978, uses information theory over a window of seventeen residues: about sixty-four percent. PSIPRED, from 1999, feeds PSI-BLAST profiles into a neural network: about eighty percent, now over eighty-four. And modern deep learning methods reach about eighty-five to ninety percent.''',
     T(0, '[h:Q3] = % of residues correctly predicted as helix (H), sheet (E) or coil (C).   e.g. 72/90 = [h:80%]', size=31, color='black'),
     Tab(180, L(2), [380, 820, 320], 60, [['Method', 'Idea', 'Q3'], ['Chou-Fasman (1974)', 'single-residue propensities', '50-60%'], ['GOR (1978)', 'information theory, window of 17 residues', '≈ 64%'],
                                         ['PSIPRED (1999)', 'neural network on PSI-BLAST profiles', '≈ 80-84%'], ['Deep learning (today)', 'deep networks on profiles / language models', '≈ 85-90%']],
         color='blue', size=30, fills={(3, 0): 'yellow'}))
beat(p, '''The big lesson: using evolution, through profiles of related sequences, was the biggest jump in accuracy. Each position's neighbours in the family tell us much more than one sequence alone.''',
     T(9, 'Biggest jump: using [h:evolutionary profiles] (many related sequences), not one sequence', size=32, color='green'),
     Stamp(1500, L(11), 'COMPARE', rot=-6))

p = page('Tertiary Structure: Three Approaches', 21)
beat(p, '''For the full 3D structure, there are three classic approaches. The first is homology modelling, also called comparative modelling. If our protein's sequence is more than about thirty percent identical to a protein with a known structure, called the template, we can copy the template's shape. The steps: find a template, align, build the backbone, model the loops, add side chains, refine, and validate. Tools: MODELLER and SWISS-MODEL.''',
     T(0, '1. [h:Homology (comparative) modelling]: sequence > ≈30% identical to a known structure (template)', size=31, color='black'),
     Flow(200, L(1) + 4, ['find template\n(BLAST vs PDB)', 'align target\nto template', 'build backbone,\nloops, side chains', 'refine +\nvalidate'], w=330, h=96, gap=70, color='blue', size=26),
     T(4, 'Tools: MODELLER, SWISS-MODEL.  Below ≈ 25% identity ("twilight zone") it becomes unreliable', x=220, size=29))
beat(p, '''The second is threading, or fold recognition, for when no close template exists. There are only a few thousand distinct folds in nature. So we thread our sequence onto each known fold, and score how well it fits, using statistical energy potentials. The best-fitting fold is the prediction. Tools: Phyre2 and I-TASSER.''',
     T(6, '2. [h:Threading / fold recognition]: no close template.  Fit the sequence onto each known fold;', size=31, color='black'),
     T(7, 'score the fit with statistical potentials; best fold wins.   Tools: Phyre2, I-TASSER', x=220, size=29))
beat(p, '''The third is ab initio, or de novo, prediction: build the structure from scratch, using physics or statistics, and search for the lowest energy shape. Rosetta, from David Baker's lab, assembles short fragments from known structures, using Monte Carlo search to minimise energy. It works best for small proteins.''',
     T(9, '3. [h:Ab initio / de novo]: from scratch; search for the lowest-energy shape', size=31, color='black'),
     T(10, 'Rosetta (Baker lab): assemble 3- and 9-residue fragments + Monte Carlo energy minimisation', x=220, size=29),
     Tab(180, L(11) - 8, [440, 560, 520], 44, [['Approach', 'When', 'Example tools'], ['Homology modelling', 'identity > ≈ 30%', 'MODELLER, SWISS-MODEL'], ['Threading', 'no close template, known fold', 'Phyre2, I-TASSER'],
                                               ['Ab initio', 'new fold, small protein', 'Rosetta']], color='blue', size=28))

p = page('AlphaFold & CASP', 21)
beat(p, '''How do we know which method is best? Through CASP, the Critical Assessment of protein Structure Prediction, held every two years since 1994. Teams predict structures that have been solved but not yet published, and are scored blindly, mainly with G D T, a score from zero to one hundred.''',
     T(0, '[h:CASP]: blind test every 2 years since 1994;  scored by [h:GDT] (0-100) against unpublished structures', size=31, color='black'))
beat(p, '''In CASP fourteen, in 2020, DeepMind's AlphaFold two reached a median G D T of about ninety-two: close to experimental accuracy for most proteins. This was called the solution to a fifty-year-old problem. It combines the multiple alignment of related sequences with a pair representation of residues, refines both in a deep network called the Evoformer, and then builds 3D coordinates in a structure module. It also gives a confidence for every residue, called p L D D T.''',
     T(2, '[h:AlphaFold2] (DeepMind), CASP14 (2020): median GDT ≈ 92  ≈ experimental accuracy', size=32, color='black'),
     Flow(200, L(3) + 10, ['sequence +\nMSA of relatives', 'Evoformer\n(MSA + pair repr.)', 'structure\nmodule', '3D model +\npLDDT confidence'], w=330, h=96, gap=70, color='blue', size=26),
     T(6, 'pLDDT (0-100) = confidence per residue;  > 90 very high,  < 50 low (often disordered)', size=30))
beat(p, '''The impact was huge. The AlphaFold database now holds over two hundred million predicted structures, nearly every known protein. In 2024, Demis Hassabis and John Jumper shared the Nobel Prize in Chemistry for AlphaFold, together with David Baker for computational protein design. AlphaFold three, also from 2024, predicts complexes of proteins with DNA, RNA and small molecules. Remember: AlphaFold still learns from evolution, through MSAs, so it builds on everything in unit three.''',
     T(8, 'AlphaFold DB: [h:200+ million] predicted structures (nearly every known protein)', size=32, color='black'),
     T(9, '[h:Nobel Prize in Chemistry 2024]: Hassabis & Jumper (AlphaFold) + David Baker (protein design)', size=31, color='black'),
     T(10, 'AlphaFold 3 (2024): complexes with DNA, RNA, small molecules', size=31),
     T(12, 'Still uses evolution (MSAs) -> builds on unit 3!', size=33, color='green'),
     Stamp(1500, L(12), 'LATEST', rot=-6))
