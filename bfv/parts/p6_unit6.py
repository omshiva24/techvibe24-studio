# ===================================================================================== CH 28: PATHWAYS & NETWORKS
p = chapter(28, 'Unit six: miscellaneous topics. Chapter twenty-eight. Pathways and networks.')

p = page('Biological Pathways', 28)
beat(p, '''A pathway is a chain of molecular events that together do one job. In a metabolic pathway, enzymes convert one molecule into another, step by step. The classic example is glycolysis: ten enzyme steps that break one glucose into two pyruvate, with a net gain of two A T P, the cell's energy currency.''',
     T(0, '[h:Pathway]: a chain of molecular events that together do one job', size=34, color='black'),
     Flow(200, L(1) + 10, ['glucose', 'glucose-6-P', 'fructose-6-P', '... (10 steps)', '2 pyruvate'], w=250, h=80, gap=60, color='blue', size=26),
     T(0, 'hexokinase', x=455, y=L(1) - 4, size=22, color='green'), T(0, 'isomerase', x=770, y=L(1) - 4, size=22, color='green'),
     T(4, 'Glycolysis: 10 enzyme steps, glucose -> 2 pyruvate, net [h:+2 ATP]', size=31, color='black'))
beat(p, '''There are three main kinds. Metabolic pathways make and break molecules. Signalling pathways carry a message from outside the cell to the nucleus, like the MAP kinase pathway that tells a cell to divide. And gene regulatory pathways control which genes are switched on. Pathway databases include KEGG, Reactome and BioCyc.''',
     Tab(180, L(6), [400, 640, 480], 60, [['Kind', 'What it does', 'Example'], ['Metabolic', 'enzymes convert molecules', 'glycolysis, TCA cycle'], ['Signalling', 'carry a signal into the cell', 'MAPK (cell division)'],
                                         ['Gene regulatory', 'switch genes on / off', 'lac operon']], color='blue', size=30),
     T(12, 'Databases: [h:KEGG], Reactome, BioCyc', size=32, color='black'))
beat(p, '''A neat computational tool for metabolism is flux balance analysis, or F B A. Write the stoichiometric matrix S, one row per molecule and one column per reaction. At steady state, nothing builds up, so S times v equals zero, where v is the vector of reaction rates, or fluxes. Then use linear programming to find the fluxes that maximise a goal, like growth.''',
     T(13, '[h:FBA]: steady state  [h:S · v = 0]  (S = stoichiometric matrix, v = fluxes) + linear programming', size=30, color='black'),
     T(14, 'e.g. uptake -> A (v₀ ≤ 10),  A -> B (v₁),  B -> C (v₂),  B -> D (v₃ ≥ 2):  v₀ = v₁ = v₂ + v₃  ->  max v₂ = [h:8]', size=27, color='black'))

p = page('Biological Networks', 28)
beat(p, '''When we put many pathways together, we get networks, which we study as graphs. In a protein-protein interaction network, nodes are proteins and an undirected edge means two proteins physically bind. In a gene regulatory network, a directed edge from a transcription factor to a gene means it switches that gene on or off. Metabolic networks connect metabolites through reactions.''',
     Tab(180, 236, [460, 420, 640], 62, [['Network', 'Nodes', 'Edges'], ['Protein-protein (PPI)', 'proteins', 'physical binding (undirected)'],
                                         ['Gene regulatory (GRN)', 'genes, transcription factors', 'activates / represses (directed, signed)'],
                                         ['Metabolic', 'metabolites (or reactions)', 'reactions (directed)'], ['Signalling', 'proteins', 'signal transfer (directed)']], color='blue', size=29))
beat(p, '''The data come from experiments like yeast two-hybrid screens and mass spectrometry for protein binding, and ChIP sequencing for gene regulation. Databases like STRING collect millions of known and predicted interactions.''',
     T(7, 'Data: yeast two-hybrid, mass spectrometry (PPI);  ChIP-seq (regulation).   Database: [h:STRING]', size=31, color='black'),
     Stamp(1500, L(9), 'TABLE', rot=-6))

p = page('Network Measures: Numerical', 28)
NP_ = {'A': (300, 360), 'B': (300, 660), 'D': (470, 510), 'C': (640, 510), 'E': (840, 510), 'F': (1020, 510)}
EDG = sorted({tuple(sorted((a, b))) for a, nb in NET.items() for b in nb})
cl = {v: clustering(NET, v) for v in NET}; dist = bfs(NET, 'A')
beat(p, '''Here's a small protein network with six proteins and eight interactions. The degree of a node is its number of edges. A has three, B three, C four, D three, E two, and F one. C has the highest degree: it's the hub. The average degree is two times eight edges divided by six nodes: two point six seven.''',
     *[x for a, b in EDG for x in WEdge(NP_[a], NP_[b], None, 'black', r=34)], *[Node(NP_[v], v, 'blue', r=34, size=30, fill=('pink' if v == 'C' else None)) for v in NP_],
     Tab(1180, L(2), [160, 120, 160, 200], 50, [['node', 'k', 'eᵢ', 'C(i)']] + [[v, cl[v][1], cl[v][2], f'{cl[v][0]:.2f}'] for v in 'ABCDEF'], color='blue', size=28, fills={(3, 0): 'pink'}),
     T(10, 'degree k = number of edges;  average degree = 2 × 8 / 6 = [h:2.67];   hub = C (k = 4)', size=31, color='black'))
beat(p, '''The clustering coefficient of a node measures how many of its neighbours are also connected to each other. It's two times e i, the number of edges among the neighbours, divided by k times k minus one. For A, the neighbours are B, C and D, and all three pairs are linked: three edges, so C of A is six over six, one. For C, the neighbours are A, B, D and E: only three of the six possible pairs are linked, so zero point five. E's neighbours, C and F, aren't linked: zero. The average is zero point five eight.''',
     T(11, '[h:C(i) = 2eᵢ / (kᵢ(kᵢ - 1))]    e.g. C(C) = 2×3 / (4×3) = 0.5;    average C = [h:0.58]', size=31, color='black'))
beat(p, f'''The shortest path from A to F has length three: A, C, E, F. Notice that every path to F goes through E, and every path from the dense group to E goes through C. Such bottleneck nodes have high betweenness centrality, and they're often essential proteins.''',
     T(12, f'shortest path A -> F = [h:{dist["F"]}] (A-C-E-F).   C and E = bottlenecks (high [h:betweenness])', size=31, color='black'),
     Stamp(1550, L(13), 'NUMERICAL', rot=-6))

p = page('Scale-Free Networks & Motifs', 28)
SF = mapper(300, 620, 52, 2.4)
beat(p, '''Real biological networks are not random. In 1999, Barabási and Albert showed that many real networks are scale-free: most nodes have only a few links, while a few hubs have very many. The fraction of nodes with degree k follows a power law: P of k is proportional to k to the minus gamma, usually with gamma between two and three. On a log-log plot, it's a straight line.''',
     T(0, '[h:Scale-free] (Barabási & Albert, 1999):  P(k) ∝ k^(-γ),  γ ≈ 2-3  -> few hubs, many small nodes', size=31, color='black'),
     Ln([SF(0, 0), SF(8.5, 0)], 'grey', 2), Ln([SF(0, 0), SF(0, 110)], 'grey', 2),
     *[Box(SF(k, 0)[0] - 18, SF(k, 0)[1] - 100 * k ** -2.2 * 2.4, 36, 100 * k ** -2.2 * 2.4, None, 'blue', fill='sky') for k in range(1, 9)],
     T(0, 'degree k ->', x=640, y=670, size=26, color='grey'), T(0, 'P(k)', x=250, y=340, size=26, color='grey'))
beat(p, '''Hubs make the network robust to random failures, since a random node is usually a small one. But it's fragile to attacks on hubs. And in yeast, Jeong and colleagues found in 2001 that hub proteins are much more likely to be essential: delete one, and the cell dies. Networks are also small-world: any two proteins are connected by just a few steps.''',
     *Bul(3, 'robust to [h:random] failure, fragile to [h:hub] attack', x=800, size=30), *Bul(4, 'hubs are more often [h:essential] (Jeong et al., 2001)', x=800, size=30),
     *Bul(5, '[h:small world]: short paths between any two nodes', x=800, size=30))
beat(p, '''Network motifs are small patterns that appear far more often than in random networks. In gene regulation, the most famous is the feed-forward loop: X controls Y, and both X and Y control Z. It acts as a filter: Z switches on only if the signal from X lasts long enough. Another is negative autoregulation, where a gene represses itself, which speeds up its response.''',
     T(10, '[h:Network motifs] (Milo et al., 2002): small patterns that are over-represented', size=31, color='black'),
     Node((1300, 860), 'X', 'blue', r=30), Node((1500, 780), 'Y', 'blue', r=30), Node((1700, 860), 'Z', 'blue', r=30),
     Arr(1330, 850, 1470, 792, 'black'), Arr(1530, 792, 1670, 848, 'black'), Arr(1332, 864, 1668, 864, 'black'),
     T(0, 'feed-forward loop: a persistence filter', x=1280, y=950, size=28, color='green'),
     T(13, 'Also: negative autoregulation (gene represses itself -> faster response)', size=30))

p = page('Boolean Networks: Numerical', 28)
cyc = boolean_cycles()
st = lambda s: ''.join(map(str, s))
beat(p, '''A simple way to model gene regulation is a Boolean network. Each gene is either on, one, or off, zero. At each time step, every gene updates using a logic rule of the current states. Here are three genes in a ring, like the famous repressilator built by Elowitz and Leibler in 2000. The rules: A next equals NOT C. B next equals A. C next equals B.''',
     T(0, '[h:Boolean network]: each gene is 1 (on) or 0 (off); all update together by logic rules', size=33, color='black'),
     T(1, "Repressilator-like rules:   A' = NOT C,    B' = A,    C' = B", x=220, size=34, color='red'))
beat(p, f'''With three genes there are two to the three, eight states. Let's find each next state. From zero zero zero: A becomes NOT zero, one; B becomes A, zero; C becomes B, zero. So one zero zero. From one zero zero: A is NOT zero, one; B is one; C is zero: one one zero. Then one one one, zero one one, zero zero one, and back to zero zero zero.''',
     Tab(180, L(3), [220, 220], 50, [['ABC', "A'B'C'"]] + [[st(s), st(boolean_step(s))] for s in sorted({x for c in cyc for x in c})], color='blue', size=30))
beat(p, f'''So the states form two cycles, called attractors. A cycle of length six: zero zero zero, one zero zero, one one zero, one one one, zero one one, zero zero one, and around again. The genes switch on and off in turn: an oscillation, like a biological clock. And a cycle of length two: zero one zero and one zero one, flipping back and forth. Every starting state ends up in one of these attractors.''',
     T(0, 'Attractor 1 (length 6):', x=760, y=L(4), size=31, color='red'),
     T(0, ' -> '.join(st(s) for s in cyc[0]) + ' -> 000', x=760, y=L(5), size=30, color='black'),
     T(0, 'Attractor 2 (length 2):  010 <-> 101', x=760, y=L(7), size=31, color='red'),
     T(0, 'genes switch on in turn = [h:oscillation] (a clock)', x=760, y=L(9), size=30, color='green'),
     T(0, 'every state ends in an attractor', x=760, y=L(10), size=30, color='black'),
     Stamp(1500, L(13), 'NUMERICAL', rot=-6))

# ===================================================================================== CH 29: MICROARRAYS
p = chapter(29)

p = page('How Microarrays Work', 29)
beat(p, '''A DNA microarray measures the expression of thousands of genes at once: how much messenger RNA each gene is making. It's a glass slide with thousands of spots, each holding many copies of a probe for one gene. The same hybridization idea as SBH, but now we want amounts, not sequences.''',
     T(0, '[h:Microarray]: measures expression (mRNA amount) of [h:thousands of genes at once]', size=34, color='black'))
beat(p, '''In a two-colour array: extract mRNA from two samples, for example normal cells and cancer cells. Convert each to c D N A, labelled with a dye: green, Cy3, for the control, and red, Cy5, for the treated sample. Mix them, and let them hybridize to the slide. A scanner measures the red and green light at every spot. Red means higher in treated cells, green means higher in control cells, and yellow means equal.''',
     Flow(200, L(1) + 10, ['mRNA from\n2 samples', 'cDNA + dyes\n(Cy3 green, Cy5 red)', 'mix and\nhybridize', 'scan red and\ngreen per spot'], w=330, h=100, gap=70, color='blue', size=26),
     *[Box(260 + 90 * k, L(5), 70, 70, None, 'black', fill=c) for k, c in enumerate(['pink', 'green', 'yellow', 'pink', 'yellow', 'green', 'pink', 'yellow'])],
     T(0, 'red = up in treated,  green = up in control,  yellow = equal', x=1020, y=L(5) + 44, size=29, color='black'))
beat(p, '''One-colour arrays, like Affymetrix GeneChips, use one sample per chip, with short twenty-five letter probes made directly on the chip. Today, R N A sequencing, which counts reads, has largely replaced microarrays, but the analysis ideas we'll see are the same.''',
     T(8, 'One-colour (Affymetrix GeneChip): one sample per chip, 25-mer probes', size=31, color='black'),
     T(9, 'Today: [h:RNA-seq] (counting reads) has mostly replaced arrays; the analysis ideas are the same', size=31),
     Stamp(1500, L(11), 'STEPS', rot=-6))

p = page('Log Ratios & Normalisation: Numerical', 29)
beat(p, '''For each spot, we compute the ratio of red to green, and take log base two. Why log two? Because it makes up and down symmetric: two times up is plus one, two times down is minus one, and no change is zero.''',
     T(0, 'M = log₂(R / G):   2× up = +1,   2× down = -1,   no change = 0   ([h:symmetric])', size=33, color='black'))
beat(p, f'''Gene one: red twelve hundred, green three hundred. Ratio four. Log two of four is two: four times higher in the treated cells. Gene two: two fifty over a thousand is a quarter: log two is minus two, four times lower. Gene three: eight hundred over eight twenty, almost one: log ratio about zero, no change. Gene four: three thousand over three seventy-five is eight: log two is three.''',
     Tab(180, L(2), [220, 220, 220, 220, 260, 420], 58, [['gene', 'red (Cy5)', 'green (Cy3)', 'R / G', 'log₂(R/G)', 'meaning']] +
         [[g, r, gr, f'{r / gr:.2f}', f'{math.log2(r / gr):+.2f}', m] for (g, r, gr), m in zip(MA_SPOTS, ['4× up', '4× down', 'no change', '8× up'])],
         color='blue', size=30, fills={(1, 4): 'pink', (2, 4): 'green', (4, 4): 'pink'}))
beat(p, '''Before comparing, the data must be normalised, because the two dyes don't shine equally, and spots vary. The simplest method shifts all log ratios so that their median is zero, since most genes don't change. A better method uses an M A plot: M, the log ratio, against A, the average log intensity, and fits a smooth LOWESS curve to remove intensity-dependent dye bias.''',
     T(8, '[h:Normalisation]: remove dye and spot bias.  Simplest: shift so the [h:median log ratio = 0]', size=31, color='black'),
     T(9, 'Better: MA plot (M = log₂(R/G),  A = ½ log₂(R·G)) + LOWESS curve fit', size=31),
     Stamp(1500, L(11), 'NUMERICAL', rot=-6))

p = page('Differential Expression: t-test Numerical', 29)
tt, pp_ = student(TT_C, TT_T)
beat(p, '''Is a gene really different between two conditions, or is it just noise? With replicates, we use a t-test. Here's one gene, measured three times in control and three times in treated cells, already as log two values. Control: five point one, five point three, four point nine. Treated: six point eight, seven point one, seven point oh.''',
     T(0, 'Control (log₂): 5.1, 5.3, 4.9          Treated (log₂): 6.8, 7.1, 7.0', size=33, color='black'))
beat(p, f'''The means are five point one and six point nine seven. The variances: control zero point zero four, treated zero point zero two three three. Pooled variance: their average, zero point zero three one seven. Standard error of the difference: the square root of zero point zero three one seven times one third plus one third: zero point one four five. t equals the difference of means, one point eight seven, divided by zero point one four five: twelve point eight five.''',
     T(2, 'means: 5.10 and 6.97      variances: s₁² = 0.040,  s₂² = 0.0233', x=220, size=31, color='black'),
     T(3, 'pooled s² = (0.040 + 0.0233) / 2 = 0.0317       SE = √(0.0317 × (1/3 + 1/3)) = 0.145', x=220, size=31, color='black'),
     T(4, f't = (6.97 - 5.10) / 0.145 = [h:{tt:.2f}]', x=220, size=34, color='black'))
beat(p, f'''With four degrees of freedom, the critical t value at five percent, two-sided, is two point seven seven six. Our t of twelve point eight five is far bigger, and the p-value is about zero point zero zero zero two. So the gene is significantly up. The fold change is two to the power one point eight seven: about three point six five times.''',
     T(6, f'df = 3 + 3 - 2 = 4;   t_crit (5%, two-sided) = 2.776;   {tt:.2f} > 2.776   ->   p ≈ [h:{pp_:.4f}]', size=31, color='black'),
     T(7, 'Significant!   Fold change = 2^1.87 ≈ [h:3.65×] up', size=33, color='red'),
     T(9, 'With few replicates, moderated t-tests (e.g. limma) borrow strength across genes', size=29, color='green'),
     Stamp(1500, L(11), 'NUMERICAL', rot=-6))

p = page('Multiple Testing: FDR Numerical', 29)
rows, kmax, bonf = bh(BH_P)
beat(p, '''Here's a big trap. An array tests twenty thousand genes. At p below zero point zero five, even if no gene really changed, we'd expect one thousand false positives. So we must correct for multiple testing. Bonferroni divides alpha by the number of tests: very safe, but it misses many real genes. The Benjamini-Hochberg method instead controls the false discovery rate, the expected fraction of false positives among the genes we call significant.''',
     T(0, '20,000 genes × 0.05 = [r:1000 false positives] if nothing changed!  -> correct for multiple tests', size=32, color='black'),
     T(1, '[h:Bonferroni]: p < α / m (very strict).   [h:Benjamini-Hochberg]: control the [h:FDR]', size=32, color='black'))
beat(p, f'''Benjamini-Hochberg with eight genes and an F D R of five percent. Sort the p-values, smallest first. Compare the p-value of rank r with r over m times alpha. Rank one: zero point zero zero one, below zero point zero zero six two five. Yes. Rank two: zero point zero zero eight, below zero point zero one two five. Yes. Rank three: zero point zero three nine, above zero point zero one eight seven five. No, and none of the later ones pass either.''',
     Tab(180, L(3), [160, 240, 360, 260], 50, [['rank r', 'p-value', 'r/m × 0.05', 'p ≤ ?']] + [[r, f'{p:g}', f'{t:.5f}', 'yes' if ok else 'no'] for r, p, t, ok in rows],
         color='blue', size=28, fills={(1, 3): 'green', (2, 3): 'green'}))
beat(p, f'''The largest rank that passes is two, so the top two genes are significant. Bonferroni, with a threshold of zero point zero five over eight, zero point zero zero six two five, would accept only one. So B H finds more real genes while keeping false discoveries at five percent.''',
     T(0, f'largest passing rank = {kmax} -> [h:{kmax} genes] significant', x=1260, y=L(4), size=30, color='red'),
     T(0, f'Bonferroni: p < 0.05/8 = {bonf:.5f}', x=1260, y=L(6), size=29, color='black'), T(0, '-> only 1 gene', x=1260, y=L(7), size=29, color='black'),
     Stamp(1500, L(10), 'NUMERICAL', rot=-6))

p = page('Clustering Expression Data: Numerical', 29)
mx, my, sxy, sxx, syy, r = pearson(PC_X, PC_Y)
km = kmeans_1d(KM_X, KM_C)
beat(p, f'''Genes with similar expression patterns across conditions often work together. To group them, we first need a similarity. Pearson correlation measures whether two patterns rise and fall together. Gene x: two, four, six, eight, ten. Gene y: one, three, seven, seven, twelve. Both means are six. The sum of products of deviations is fifty-two. The sums of squares are forty and seventy-two. r equals fifty-two over the square root of forty times seventy-two: zero point nine seven. Very similar patterns. As a distance, we use one minus r.''',
     T(0, f'x = {PC_X},  y = {PC_Y}   (means {mx:g}, {my:g})', size=31, color='black'),
     T(1, f'[h:r = Σ(x - mx)(y - my) / √( Σ(x - mx)² · Σ(y - my)² )] = 52 / √(40 × 72) = [h:{r:.3f}]    distance = 1 - r', x=220, size=29, color='black'))
beat(p, f'''Hierarchical clustering repeatedly joins the two closest clusters, just like UPGMA, which is average-linkage clustering. The result is a tree, called a dendrogram, usually drawn next to a red-green heatmap. Single linkage uses the closest pair of members; complete linkage, the farthest; average linkage, the mean.''',
     T(3, '[h:Hierarchical clustering] = UPGMA idea (average linkage);  dendrogram + heatmap', size=31, color='black'),
     T(4, 'linkage: single (closest members), complete (farthest), average (mean)', x=220, size=30))
beat(p, f'''k-means is the other classic. Choose k centres; assign each point to its nearest centre; move each centre to the mean of its points; repeat. Six genes with values one, two, three, eight, nine, twelve; k equals two, starting centres one and two. Round one: only one joins the first centre; the rest join the second, so the centres move to one and six point eight. Round two: one, two and three go to the first, eight, nine and twelve to the second. The centres move to two and nine point six seven. Round three: nothing changes. Done.''',
     Tab(180, L(6), [160, 260, 560, 360], 54, [['round', 'centres', 'clusters', 'new centres']] +
         [[k + 1, ', '.join(f'{c:g}' if c == int(c) else f'{c:.2f}' for c in cs), '  |  '.join('{' + ', '.join(map(str, g)) + '}' for g in gr), ', '.join(f'{c:g}' if c == int(c) else f'{c:.2f}' for c in new)] for k, (cs, gr, new) in enumerate(km)],
         color='blue', size=29, fills={(3, 3): 'yellow'}),
     T(11, 'k-means: assign to nearest centre -> move centres to means -> repeat until no change', size=31, color='black'),
     T(12, 'Classic use: Golub et al. (1999) separated two leukaemia types (ALL vs AML) from expression', size=29, color='green'),
     Stamp(1500, L(13) + 10, 'NUMERICAL', rot=-6))

# ===================================================================================== CH 30: BIOMEDICAL IMAGES
p = chapter(30, 'Chapter thirty. Biomedical images.')

p = page('Biomedical Imaging Modalities', 30)
beat(p, '''Biomedical images are a huge and growing data source. Here are the main kinds, called modalities. X-ray images show dense tissue, like bone. C T takes X-rays from many angles and builds 3D slices. M R I uses strong magnets and radio waves to see soft tissue, like the brain. P E T uses a radioactive tracer, often a glucose-like sugar, to show metabolism, which highlights cancer. Ultrasound uses sound echoes, safe for pregnancy and the heart. And microscopy images cells and tissue slides.''',
     Tab(180, 236, [300, 560, 680], 60, [['Modality', 'How it works', 'Best for'], ['X-ray', 'X-ray absorption', 'bones, chest'], ['CT', 'X-rays from many angles -> 3D slices', 'injuries, tumours (Hounsfield units)'],
                                         ['MRI', 'magnets + radio waves (hydrogen)', 'soft tissue, brain'], ['PET', 'radioactive tracer (e.g. FDG sugar)', 'metabolism, cancer'],
                                         ['Ultrasound', 'sound echoes', 'pregnancy, heart (real time)'], ['Microscopy', 'light / fluorescence', 'cells, tissue slides (histology)']],
         color='blue', size=29))
beat(p, '''Medical images are stored in the DICOM format, which keeps the pixels together with patient and scanner details, and are managed in hospital systems called PACS.''',
     T(10, 'Stored as [h:DICOM] (pixels + patient and scanner metadata); managed in hospital [h:PACS]', size=31, color='black'),
     Stamp(1500, L(12), 'TABLE', rot=-6))

p = page('Digital Images: Numerical', 30)
per, tot = image_size()
beat(p, '''A digital image is a grid of pixels; in 3D, of voxels. Each pixel stores a number: the grey level. With b bits per pixel, there are two to the b possible grey levels: eight bits gives two fifty-six, sixteen bits gives sixty-five thousand five hundred thirty-six. In C T, the values are in Hounsfield units: air is minus one thousand, water zero, and dense bone around plus one thousand or more.''',
     T(0, 'Image = grid of [h:pixels] (2D) or [h:voxels] (3D);  b bits -> 2ᵇ grey levels (8 bits: 256, 16 bits: 65,536)', size=30, color='black'),
     T(1, 'CT in Hounsfield units: air = -1000,  water = 0,  dense bone ≈ +1000 or more', x=220, size=30))
beat(p, f'''Numerical: how big is a C T scan? One slice is five twelve by five twelve pixels, at sixteen bits, which is two bytes, per pixel. That's five twelve times five twelve times two: five hundred twenty-four thousand, two hundred eighty-eight bytes, half a megabyte. A scan of three hundred slices is about one hundred fifty megabytes. A hospital makes thousands of these a day, which is why image analysis needs computers.''',
     T(3, f'One CT slice: 512 × 512 pixels × 16 bits (2 bytes) = {per:,.0f} bytes = [h:0.5 MB]', size=32, color='black'),
     T(4, f'300 slices:  300 × 0.5 MB = [h:150 MB] per scan  ({tot:,.0f} bytes)', size=32, color='black'),
     T(5, 'Thousands of scans a day -> analysis must be automated', size=31, color='green'),
     Stamp(1500, L(7), 'NUMERICAL', rot=-6))
beat(p, '''The typical analysis pipeline has five steps. Acquire the image. Pre-process it: remove noise and improve contrast. Segment it: separate the object, like a tumour or a cell, from the background. Extract features: size, shape, texture, intensity. And classify: for example, benign or malignant.''',
     Flow(200, L(9), ['acquire', 'pre-process\n(denoise, contrast)', 'segment\n(object vs background)', 'features\n(size, shape, texture)', 'classify'],
          w=270, h=100, gap=50, color='blue', size=24))

p = page('Image Filtering: Numerical', 30)
PT = [[''] + [str(j) for j in range(5)]] + [[str(i)] + PATCH[i] for i in range(5)]
beat(p, '''Pre-processing often uses filters. A filter slides a small window, called a kernel, over the image, and replaces each pixel by a weighted sum of its neighbours. Here's a five by five patch: a dark region of value ten, and a bright region of ninety in the bottom right, with a sharp edge between them.''',
     Tab(180, L(1), [70] * 6, 56, PT, color='black', size=29, fills={(r, c): 'grey' for r in range(3, 6) for c in range(3, 6)}),
     T(0, 'a 3 × 3 kernel slides over the image', x=700, y=L(1) + 20, size=30, color='black'))
beat(p, f'''The mean filter replaces a pixel by the average of its three by three neighbourhood. At the centre pixel, row two, column two: the window holds five tens and four nineties. Fifty plus three sixty is four ten, divided by nine: forty-five point six. The sharp jump from ten to ninety becomes softer. That removes noise, but also blurs edges.''',
     HL(180 + 70 * 2 + 4, L(1) + 56 * 2 + 4, 70 * 3 - 8, 56 * 3 - 8, 'yellow'),
     T(0, f'Mean filter at (2, 2):  (5 × 10 + 4 × 90) / 9 = 410 / 9 = [h:{mean3(PATCH, 2, 2):.1f}]', x=700, y=L(3), size=30, color='black'),
     T(0, 'smooths noise, but [r:blurs edges]', x=700, y=L(4), size=30, color='black'))
beat(p, f'''To find edges instead, use the Sobel kernel: minus one, zero, one; minus two, zero, two; minus one, zero, one. It measures how fast brightness changes from left to right. At the centre pixel: the top row gives minus ten plus ten, zero. The middle row: minus twenty plus one eighty, one sixty. The bottom row: minus ten plus ninety, eighty. Total: two hundred forty. A large value means a strong vertical edge here. In a flat region, Sobel gives zero.''',
     Tab(700, L(6), [80] * 3, 54, [[str(v) for v in r] for r in SOBEL_X], color='red', size=30, hdr=False),
     T(0, 'Sobel Gx', x=980, y=L(6) + 30, size=30, color='red'),
     T(0, f'Gx at (2, 2) = (-10 + 10) + (-20 + 180) + (-10 + 90) = [h:{sobel(PATCH, 2, 2)}]', x=700, y=L(10), size=30, color='black'),
     T(0, 'large -> strong vertical edge;  flat region -> 0', x=700, y=L(11), size=30, color='green'),
     Stamp(1500, L(13), 'NUMERICAL', rot=-6))

p = page("Segmentation: Otsu's Method Numerical", 30)
ot = otsu(OTSU_H); best = max(ot, key=lambda t: t[5])
tot_px = sum(OTSU_H.values())
beat(p, '''Segmentation separates objects from background. The simplest way is thresholding: pixels brighter than a threshold t are object, the rest background. But which t? Otsu's method, from 1979, tries every threshold and picks the one that best separates the two groups: the one with the largest between-class variance. That's w zero times w one times the square of the difference of their means.''',
     T(0, "[h:Otsu (1979)]: choose t that maximises  [h:σ_B²(t) = w₀ · w₁ · (μ₀ - μ₁)²]", size=33, color='black'),
     T(1, 'w = fraction of pixels in each class,  μ = mean grey level of each class', x=220, size=30))
beat(p, f'''Here's a histogram of a tiny image with twenty-two pixels, grey levels one to eight. Four pixels at level one, six at two, two at three, then two at six, five at seven, and three at eight. Two clear groups: dark and bright.''',
     *[Box(240 + 70 * (g - 1), L(9) - 30 * OTSU_H.get(g, 0), 56, 30 * OTSU_H.get(g, 0), None, 'blue', fill='sky') for g in range(1, 9) if OTSU_H.get(g)],
     *[T(0, str(g), x=258 + 70 * (g - 1), y=L(9) + 34, size=26, color='black') for g in range(1, 9)],
     *[T(0, str(OTSU_H[g]), x=258 + 70 * (g - 1), y=L(9) - 30 * OTSU_H[g] - 10, size=24, color='blue') for g in OTSU_H],
     Ln([(230, L(9)), (800, L(9))], 'black', 2))
beat(p, f'''Try t equals three. Class zero, levels one to three, has twelve pixels: w zero is twelve over twenty-two, zero point five four five, and its mean is twenty-two over twelve, one point eight three. Class one has ten pixels, mean seven point one. So sigma B squared is zero point five four five times zero point four five five times five point two seven squared: six point eight eight. For t equals two it's five point seven five, and for t equals six, five point six six. The best is t equals three. So pixels above three are the object.''',
     Tab(900, L(3), [100, 120, 120, 140, 140, 160], 50, [['t', 'w₀', 'w₁', 'μ₀', 'μ₁', 'σ_B²']] + [[t, f'{a:.3f}', f'{b:.3f}', f'{c:.2f}', f'{d:.2f}', f'{v:.2f}'] for t, a, b, c, d, v in ot],
         color='blue', size=27, fills={(3, 5): 'yellow'}),
     T(12, f'Best threshold t = [h:{best[0]}] (σ_B² = {best[5]:.2f});  t = 4, 5 tie (no pixels there).  Object = grey > 3', size=30, color='red'),
     T(13, 'Other methods: region growing, watershed, active contours (snakes), deep learning (U-Net)', size=29, color='green'))

p = page('Evaluating Segmentation: Dice & IoU Numerical', 30)
sm = seg_metrics(**SEG)
beat(p, '''How good is an automatic segmentation? Compare it with an expert's manual one, the ground truth. Say the model marks eighty pixels as tumour, the expert marks one hundred, and seventy pixels are marked by both. The image has one thousand pixels.''',
     Ell(260, 360, 360, 260, None, 'blue'), Ell(460, 360, 420, 260, None, 'red'),
     T(0, 'predicted 80', x=270, y=340, size=28, color='blue'), T(0, 'truth 100', x=720, y=340, size=28, color='red'), T(0, 'overlap 70', x=480, y=500, size=30, color='black'),
     T(0, 'TP = 70,  FP = 80 - 70 = 10,  FN = 100 - 70 = 30,  TN = 1000 - 110 = 890', x=960, y=L(2), size=27, color='black'))
beat(p, f'''The Dice coefficient is two times the overlap, divided by the sum of the two sizes: one forty over one eighty, zero point seven seven eight. Intersection over union, IoU, also called the Jaccard index, is the overlap divided by the union: seventy over one hundred ten, zero point six three six. They're related: Dice equals two IoU over one plus IoU.''',
     Box(180, L(8) - 10, 1520, 90, None, 'red', fill='pink'),
     T(8, f'[k:Dice = 2|A∩B| / (|A| + |B|) = 140 / 180 = {sm["dice"]:.3f}]        [k:IoU = |A∩B| / |A∪B| = 70 / 110 = {sm["iou"]:.3f}]', x=210, y=L(8) + 30, size=30, color='black'),
     T(10, 'Dice = 2·IoU / (1 + IoU);   both = 1 for a perfect match, 0 for no overlap', size=30, color='black'))
beat(p, f'''The usual medical measures too: sensitivity is seventy out of one hundred tumour pixels found: zero point seven. Specificity is eight ninety out of nine hundred background pixels correctly left out: zero point nine eight nine. Precision is seventy out of eighty: zero point eight seven five. Notice that specificity looks great only because most pixels are background. That's why Dice and IoU are preferred for segmentation.''',
     T(11, f'sensitivity = TP/(TP+FN) = 70/100 = [h:{sm["sens"]:.2f}]    specificity = TN/(TN+FP) = 890/900 = [h:{sm["spec"]:.3f}]', size=29, color='black'),
     T(12, f'precision = TP/(TP+FP) = 70/80 = [h:{sm["prec"]:.3f}]', size=29, color='black'),
     T(13, 'Specificity looks high just because most pixels are background -> prefer [h:Dice / IoU]', size=30, color='red'),
     Stamp(1500, L(4), 'NUMERICAL', rot=-6))

p = page('Deep Learning for Biomedical Images', 30)
beat(p, '''Today, most biomedical image analysis uses deep learning, especially convolutional neural networks, or CNNs. They learn the filters themselves, instead of using hand-made ones like Sobel. CNNs now classify chest X-rays, detect diabetic eye disease from retina photos, and grade cancer in tissue slides, often as well as specialists.''',
     T(0, '[h:CNNs] learn their own filters (instead of hand-made ones like Sobel)', size=33, color='black'),
     T(1, 'classify chest X-rays · diabetic retinopathy from retina photos · cancer grading in tissue slides', x=220, size=30))
beat(p, '''For segmentation, the standard is U-Net, from Ronneberger and colleagues in 2015, designed for biomedical images. An encoder shrinks the image to capture what is there; a decoder expands it back to full size to show where; and skip connections pass fine details across. It works even with a few hundred labelled images, thanks to data augmentation: rotating, flipping and stretching the training images.''',
     Box(300, 440, 120, 260, None, 'blue', fill='sky'), Box(450, 500, 100, 200, None, 'blue', fill='sky'), Box(580, 560, 80, 140, None, 'blue', fill='sky'),
     Box(860, 500, 100, 200, None, 'green', fill='green'), Box(990, 440, 120, 260, None, 'green', fill='green'), Box(700, 610, 120, 90, None, 'black'),
     Arr(430, 570, 445, 570, 'black'), Arr(560, 630, 575, 630, 'black'), Arr(670, 655, 695, 655, 'black'), Arr(825, 655, 855, 620, 'black'), Arr(965, 570, 985, 570, 'black'),
     Arr(420, 470, 985, 470, 'red', 'skip connections', ly=-12), Arr(550, 530, 855, 530, 'red'),
     T(0, 'encoder (what)', x=300, y=760, size=28, color='blue'), T(0, 'decoder (where)', x=860, y=760, size=28, color='green'),
     T(0, '[h:U-Net] (Ronneberger et al., 2015)', x=1200, y=L(5), size=31, color='black'), T(0, 'works with few labelled images', x=1200, y=L(6), size=29, color='black'),
     T(0, '+ data augmentation (rotate, flip, stretch)', x=1200, y=L(7), size=29, color='black'))
beat(p, '''The challenges: labelled medical data is scarce and expensive; tumours are small, so classes are imbalanced; models must be explainable, using tools like Grad-CAM heat maps; and patient privacy must be protected. And images are now being linked with genomics: radiogenomics connects image features with gene expression, and spatial transcriptomics measures gene expression at every position in a tissue image.''',
     T(12, 'Challenges: scarce labels · class imbalance · explainability (Grad-CAM) · patient privacy', size=30, color='red'),
     T(13, 'Images + genomics: [h:radiogenomics], [h:spatial transcriptomics]', size=31, color='green'),
     Stamp(1500, L(10), 'LATEST', rot=-6))
