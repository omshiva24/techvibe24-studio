# ===================================================================================== CH 3: CELLS, DNA & RNA
p = chapter(3, 'Unit two: the basics of biology. Chapter three. Cells, DNA and RNA.')

p = page('The Cell', 3)
beat(p, '''Every living thing is made of cells. There are two kinds. Prokaryotes, like bacteria, are small and simple: they have no nucleus, and their DNA floats in the cell, usually as one circular chromosome. Eukaryotes, like plants, animals and us, have a nucleus that holds the DNA, as several linear chromosomes.''',
     Tab(180, 236, [380, 560, 600], 60, [['', 'Prokaryote', 'Eukaryote'], ['Examples', 'bacteria (E. coli)', 'yeast, plants, animals, humans'], ['Nucleus', 'no', 'yes (holds the DNA)'],
                                         ['DNA', 'one circular chromosome', 'many linear chromosomes'], ['Size', 'small (1-5 μm)', 'larger (10-100 μm)'], ['Genes', 'mostly no introns', 'genes split by introns (ch 5)']],
         color='blue', size=30, fills={(2, 0): 'yellow'}))
beat(p, '''Inside a eukaryotic cell, three parts matter most for us. The nucleus stores the DNA. Ribosomes read instructions and build proteins. And mitochondria make energy; they even have their own small DNA, inherited from the mother, which is used to trace human ancestry.''',
     *Bul(8, '[h:Nucleus]: stores DNA      [h:Ribosome]: builds proteins', size=32),
     *Bul(9, '[h:Mitochondria]: make energy; have their own small DNA (from the mother)', size=32),
     T(11, 'Human body: about 37 trillion cells, and almost every one has the full DNA', size=32, color='green'))

p = page('DNA Structure', 3)
beat(p, '''DNA, deoxyribonucleic acid, is a long chain of units called nucleotides. Each nucleotide has three parts: a sugar called deoxyribose, a phosphate group, and a base. There are four bases: adenine A, cytosine C, guanine G, and thymine T. A and G are purines, with two rings. C and T are pyrimidines, with one ring.''',
     T(0, 'Nucleotide = [h:sugar] (deoxyribose) + [h:phosphate] + [h:base]', size=34, color='black'),
     T(1, 'Bases:  A (adenine)   G (guanine)   = [h:purines] (2 rings)', x=220, size=32),
     T(2, '            C (cytosine)   T (thymine)   = [h:pyrimidines] (1 ring)', x=220, size=32))
beat(p, '''In 1953, Watson and Crick, using Rosalind Franklin's X-ray images, showed that DNA is a double helix: two strands twisted around each other. The bases pair up in the middle: A always pairs with T, using two hydrogen bonds, and G always pairs with C, using three hydrogen bonds. So G C rich DNA is harder to separate.''',
     T(4, 'Double helix: Watson & Crick (1953), using Rosalind Franklin\'s X-ray data', size=32, color='black'),
     *[Seq(300, L(6) + 80 * k, s, 40, c) for k, (s, c) in enumerate([("5'- A T G C G T -3'", 'blue'), ("    | | | | | |", 'grey'), ("3'- T A C G C A -5'", 'red')])],
     T(0, '[h:A = T]: 2 hydrogen bonds', x=1050, y=L(6) + 40, size=32, color='black'), T(0, '[h:G ≡ C]: 3 hydrogen bonds', x=1050, y=L(7) + 50, size=32, color='black'))
beat(p, '''The two strands are antiparallel: one runs from its five prime end to its three prime end, and the other runs the opposite way. We always write a sequence from five prime to three prime.
Because of pairing, A equals T and G equals C in amount. This is Chargaff's rule. So if a DNA sample has thirty percent A, it also has thirty percent T, and the remaining forty percent is split equally: twenty percent G and twenty percent C.''',
     T(11, 'Strands are [h:antiparallel] (5\' -> 3\' and 3\' -> 5\').  Always write 5\' -> 3\'.', size=31, color='black'),
     T(12, "Chargaff's rule: A = T, G = C.   e.g. A = 30%  ->  T = 30%,  G = C = (100 - 60)/2 = [h:20%]", size=31, color='black'),
     Stamp(1500, L(14), 'NUMERICAL', rot=-6))

p = page('Reverse Complement & GC Content: Numerical', 3)
A_, C_, G_, T_ = (GENE.count(b) for b in 'ACGT')
beat(p, f'''Since the two strands pair up, one strand tells us the other. To get the other strand written five prime to three prime, we take the reverse complement: reverse the sequence, and replace A with T, T with A, G with C, and C with G.
Let's do this for the sequence A T G G C T A A A G G T T G C T A A.''',
     T(0, 'Reverse complement = [h:reverse] the sequence + [h:complement] each base (A<->T, G<->C)', size=33, color='black'),
     T(1, 'given strand (5\'->3\'):', size=30, color='blue'), Seq(560, L(1), GENE, 34, 'blue'))
beat(p, f'''Reading from the right end backwards: A becomes T, A becomes T, T becomes A, C becomes G, and so on. The reverse complement is T T A G C A A C C T T T A G C C A T. If you reverse complement it again, you get the original back.''',
     T(2, 'reversed:', size=30, color='grey'), Seq(560, L(2), GENE[::-1], 34, 'grey'),
     T(3, 'reverse complement:', size=30, color='red'), Seq(560, L(3), revcomp(GENE), 34, 'red'),
     T(4, 'check: reverse complement twice = original', x=560, size=28, color='green'))
beat(p, f'''GC content is the fraction of G and C bases. Here we count: A six, C two, G five, T five. G plus C is seven, out of eighteen bases: thirty-eight point nine percent.
For short DNA pieces called primers, the Wallace rule estimates the melting temperature: two degrees for every A or T, and four degrees for every G or C. That's two times eleven, plus four times seven: fifty degrees Celsius.''',
     T(6, f'Counts: A = {A_}, C = {C_}, G = {G_}, T = {T_}   (total {len(GENE)})', size=32, color='black'),
     T(7, f'GC content = (G + C) / N = {G_ + C_} / {len(GENE)} = [h:{100 * gc(GENE):.1f}%]', size=34, color='black'),
     T(9, 'Wallace rule (short primers):  Tm = 2(A + T) + 4(G + C)', size=32, color='red'),
     T(10, f'Tm = 2 × {A_ + T_} + 4 × {G_ + C_} = {2 * (A_ + T_)} + {4 * (G_ + C_)} = [h:{2 * (A_ + T_) + 4 * (G_ + C_)} °C]', x=220, size=34, color='black'),
     T(12, 'Higher GC -> more hydrogen bonds -> higher melting temperature', size=31, color='green'))

p = page('RNA vs DNA', 3)
beat(p, '''RNA, ribonucleic acid, is DNA's close cousin. Three differences: RNA's sugar is ribose instead of deoxyribose. RNA uses uracil, U, instead of thymine, T. And RNA is usually single-stranded, so it can fold back on itself and pair with itself.''',
     Tab(180, 236, [360, 560, 620], 62, [['', 'DNA', 'RNA'], ['Sugar', 'deoxyribose', 'ribose'], ['Bases', 'A, C, G, [h:T]', 'A, C, G, [h:U] (uracil)'],
                                         ['Strands', 'double helix', 'usually single, folds on itself'], ['Job', 'long-term storage of genes', 'messenger, adaptor, machine part']],
         color='blue', size=31))
beat(p, '''There are three main kinds of RNA. Messenger RNA, mRNA, carries a copy of a gene to the ribosome. Transfer RNA, tRNA, brings the right amino acid for each codon. And ribosomal RNA, rRNA, is part of the ribosome itself.
Because RNA folds into a shape by pairing with itself, predicting that shape is a computer science problem. We'll solve it with grammars in chapter twenty-seven.''',
     *Bul(7, '[h:mRNA]: copy of a gene, sent to the ribosome', size=32), *Bul(8, '[h:tRNA]: brings the right amino acid for each codon', size=32),
     *Bul(9, '[h:rRNA]: part of the ribosome', size=32),
     T(11, 'RNA folds by pairing with itself -> structure prediction with [h:grammars] (ch 27)', size=32, color='green'))

# ===================================================================================== CH 4: CENTRAL DOGMA
p = chapter(4, 'Chapter four. The central dogma.')

p = page('The Central Dogma', 4)
beat(p, '''The central dogma, stated by Francis Crick in 1958, describes how information flows in a cell. DNA is copied into DNA: that's replication. DNA is copied into RNA: that's transcription. And RNA is read to build a protein: that's translation.''',
     Box(240, 380, 280, 110, 'DNA', 'blue', size=46, fill='sky'), Box(820, 380, 280, 110, 'RNA', 'green', size=46, fill='green'), Box(1400, 380, 300, 110, 'Protein', 'red', size=46, fill='pink'),
     Arr(540, 435, 800, 435, 'black', 'transcription', ly=-18), Arr(1120, 435, 1380, 435, 'black', 'translation', ly=-18),
     Arr(250, 372, 510, 372, 'blue', 'replication', ly=-8, curve=-130),
     T(0, 'Central dogma (Crick, 1958): how genetic information flows', size=34, color='black'))
beat(p, '''Transcription happens in the nucleus: an enzyme called RNA polymerase reads one strand of DNA and builds a matching mRNA. Translation happens in the ribosome: the mRNA is read three letters at a time, and each group of three adds one amino acid to the growing protein.''',
     *Bul(7, '[h:Transcription] (nucleus): RNA polymerase copies DNA -> mRNA', size=32),
     *Bul(8, '[h:Translation] (ribosome): read mRNA 3 letters at a time -> amino acids -> protein', size=32))
beat(p, '''There are exceptions. Retroviruses, like HIV, copy their RNA back into DNA, using an enzyme called reverse transcriptase. And some viruses copy RNA directly into RNA.''',
     T(10, 'Exceptions: [h:reverse transcription] RNA -> DNA (HIV, reverse transcriptase);  RNA -> RNA (some viruses)', size=30, color='black'),
     Stamp(1500, L(12), '5 MARKS', rot=-6))

p = page('The Genetic Code', 4)
beat(p, '''The genetic code is the dictionary from three-letter words, called codons, to amino acids. With four letters, there are four to the power three, which is sixty-four, codons. Sixty-one of them code for the twenty amino acids, and three are stop codons: T A A, T A G and T G A. The start codon is A T G, which also codes for methionine.''',
     T(0, 'Codon = 3 bases.   4³ = [h:64 codons]:  61 -> 20 amino acids,  3 [r:stop] (TAA, TAG, TGA)', size=33, color='black'),
     T(1, 'Start codon: [h:ATG] (methionine, Met, M)', size=33, color='black'))
CT = [['', 'T', 'C', 'A', 'G']] + [[a] + ['/'.join(CODON[a + b + c] for c in 'TCAG') for b in 'TCAG'] for a in 'TCAG']
beat(p, '''Here's the full code, written compactly. The row is the first letter, the column is the second letter, and inside each cell the four amino acids are for third letters T, C, A and G. Star means stop.
Notice the code is redundant: several codons give the same amino acid. For example, all four codons starting with G C give alanine. That's why a change in the third letter is often harmless.''',
     Tab(180, L(3) - 20, [150, 270, 270, 270, 270], 58, CT, color='blue', size=30, fills={(4, 2): 'yellow', (1, 3): 'pink'}),
     T(0, 'row = 1st base, column = 2nd base,', x=1450, y=L(4), size=27, color='black'), T(0, 'cell = 3rd base T/C/A/G', x=1450, y=L(5), size=27, color='black'),
     T(0, '* = stop', x=1450, y=L(6), size=27, color='red'), T(0, 'GCx = A (alanine):', x=1450, y=L(7), size=27, color='black'), T(0, 'redundant code', x=1450, y=L(8), size=27, color='black'),
     T(10, 'Redundant (degenerate): many codons per amino acid -> a 3rd-letter change is often [h:silent]', size=31, color='green'))

p = page('Translation: Numerical', 4)
cods = [GENE[i:i + 3] for i in range(0, len(GENE), 3)]
beat(p, f'''Let's translate our gene: A T G G C T A A A G G T T G C T A A. First, transcription gives the mRNA: the same letters, with U in place of T.''',
     T(0, 'DNA:', size=32, color='blue'), Seq(330, L(0), GENE, 36, 'blue'),
     T(1, 'mRNA:', size=32, color='green'), Seq(330, L(1), GENE.replace('T', 'U'), 36, 'green'))
beat(p, f'''Now split it into codons, starting from A T G. A U G is methionine. G C U is alanine. A A A is lysine. G G U is glycine. U G C is cysteine. And U A A is stop, so translation ends.
The protein is M A K G C: methionine, alanine, lysine, glycine, cysteine. Five amino acids from eighteen bases: six codons, the last one being stop.''',
     Tab(180, L(3), [200] * 6, 60, [[c.replace('T', 'U') for c in cods], [THREE.get(CODON[c], 'Stop') for c in cods], [CODON[c] for c in cods]], color='black', size=32,
         fills={(0, 0): 'green', (0, 5): 'pink'}, hdr=False),
     T(8, f'Protein: [h:{translate(GENE).rstrip("*")}]  (Met-Ala-Lys-Gly-Cys), 6 codons = 5 amino acids + stop', size=33, color='black'),
     Stamp(1500, L(9), 'NUMERICAL', rot=-6))

p = page('Six Reading Frames: Numerical', 4)
fr = frames(FRAME_SEQ)
beat(p, f'''Where does a gene start? A DNA sequence can be read in three ways on one strand, starting at the first, second or third letter. And the other strand gives three more. So every DNA sequence has six reading frames. Let's write all six for A T G C C A T G A A C G.''',
     T(0, '[h:6 reading frames]: 3 on the given strand (start at base 1, 2, 3) + 3 on the reverse complement', size=32, color='black'),
     T(1, 'seq:', size=30, color='blue'), Seq(330, L(1), FRAME_SEQ, 34, 'blue'), T(0, 'revcomp:', x=860, y=L(1), size=30, color='red'), Seq(1020, L(1), revcomp(FRAME_SEQ), 34, 'red'))
beat(p, f'''Frame plus one: A T G, C C A, T G A, A C G, which is methionine, proline, stop, threonine. Plus two: T G C, C A T, G A A: cysteine, histidine, glutamate. Plus three: G C C, A T G, A A C: alanine, methionine, asparagine.
The reverse complement is C G T T C A T G G C A T. Minus one gives R S W H. Minus two gives V H G. Minus three gives F M A.''',
     Tab(180, L(3), [140, 640, 340], 54, [['Frame', 'Codons', 'Protein']] +
         [[f, ' '.join((FRAME_SEQ if f[0] == '+' else revcomp(FRAME_SEQ))[int(f[1]) - 1:][i:i + 3] for i in range(0, len((FRAME_SEQ if f[0] == '+' else revcomp(FRAME_SEQ))[int(f[1]) - 1:]) - 2, 3)), pr] for f, pr in fr],
         color='blue', size=30, fills={(1, 2): 'yellow'}))
beat(p, '''An open reading frame, or ORF, is a stretch that starts with A T G and runs to a stop codon. In frame plus one, A T G is immediately followed by a stop after just two codons, so that ORF is far too short to be a gene. Real genes are long ORFs, usually hundreds of codons. Gene finders search all six frames for long ORFs.''',
     T(11, '[h:ORF] (open reading frame) = ATG ... up to a stop codon, in one frame', size=32, color='black'),
     T(12, 'Frame +1: ATG CCA TGA -> stops after 2 codons -> too short to be a gene', size=31),
     T(13, 'Gene finders search [h:all 6 frames] for [h:long ORFs] (hundreds of codons)', size=31, color='green'))

# ===================================================================================== CH 5: GENES, PROTEINS, EVOLUTION
p = chapter(5, 'Chapter five. Genes, proteins and evolution.')

p = page('Genes: Exons, Introns & Splicing', 5)
beat(p, '''A gene is a stretch of DNA that codes for a protein, or for a functional RNA. In eukaryotes, genes are split into pieces. Exons are the parts that are kept. Introns are the parts in between, which are cut out.''',
     T(0, 'Eukaryotic gene = [h:exons] (kept) + [h:introns] (cut out)', size=34, color='black'),
     Box(200, 340, 120, 70, 'prom', 'grey', size=24), Box(330, 340, 220, 70, 'exon 1', 'blue', size=28, fill='sky'), Box(550, 340, 240, 70, 'intron', 'red', size=28),
     Box(790, 340, 220, 70, 'exon 2', 'blue', size=28, fill='sky'), Box(1010, 340, 240, 70, 'intron', 'red', size=28), Box(1250, 340, 220, 70, 'exon 3', 'blue', size=28, fill='sky'),
     T(0, 'GT ......... AG', x=570, y=450, size=26, color='red'), T(0, 'GT ......... AG', x=1030, y=450, size=26, color='red'))
beat(p, '''After transcription, a machine called the spliceosome cuts out the introns and joins the exons. Almost every intron starts with G T and ends with A G. This is the G T A G rule, and gene finders look for it. The joined mRNA then goes to the ribosome.''',
     Arr(900, 480, 900, 560, 'black', 'splicing', lx=80, ly=10),
     Box(500, 580, 220, 70, 'exon 1', 'blue', size=28, fill='sky'), Box(720, 580, 220, 70, 'exon 2', 'blue', size=28, fill='sky'), Box(940, 580, 220, 70, 'exon 3', 'blue', size=28, fill='sky'),
     T(0, 'mature mRNA', x=1200, y=625, size=30, color='green'),
     T(10, 'Introns start with [h:GT] and end with [h:AG] (the GT-AG rule)', size=32, color='black'))
beat(p, '''Alternative splicing means one gene can be spliced in different ways, keeping different exons, to make different proteins. That's how humans make many more proteins than our roughly twenty thousand protein-coding genes. And only about one to two percent of our genome codes for proteins.
Finding exons in genomic DNA is the gene prediction problem, which we solve with spliced alignment in chapter thirteen.''',
     T(11, '[h:Alternative splicing]: one gene -> different exon combinations -> different proteins', size=31, color='black'),
     T(12, 'Humans: about 20,000 protein-coding genes; only about 1-2% of the genome codes for protein', size=31),
     T(13, 'Finding exons = gene prediction -> [h:spliced alignment] (ch 13)', size=32, color='green'))

p = page('Proteins and Their Structure', 5)
beat(p, '''Proteins are chains of amino acids, joined by peptide bonds. There are twenty standard amino acids, each with a one-letter code, like A for alanine and W for tryptophan. Every amino acid has the same backbone, and a different side chain, called the R group, which gives it its properties: some like water, some avoid it, some are charged.''',
     T(0, 'Protein = chain of [h:amino acids] joined by peptide bonds;  20 standard amino acids', size=33, color='black'),
     T(1, 'same backbone, different side chain (R group): water-loving, water-avoiding, charged...', size=31))
beat(p, '''Protein structure is described at four levels. Primary structure is the sequence of amino acids. Secondary structure is local shapes: the alpha helix and the beta sheet. Tertiary structure is the full three-dimensional fold of one chain. And quaternary structure is how several chains fit together, like the four chains of haemoglobin.''',
     Tab(180, L(3), [330, 700, 530], 62, [['Level', 'What it is', 'Example'], ['Primary', 'the amino acid sequence', 'MVLSPADKTN...'], ['Secondary', 'local shapes held by hydrogen bonds', 'α-helix, β-sheet'],
                                         ['Tertiary', 'full 3D fold of one chain', 'myoglobin'], ['Quaternary', 'several chains together', 'haemoglobin (4 chains)']], color='blue', size=31))
beat(p, '''The key idea, shown by Anfinsen, is that the sequence decides the structure, and the structure decides the function. Sequence, to structure, to function. That's why units three and four study sequences and structures.''',
     T(11, '[h:sequence -> structure -> function]   (Anfinsen: the sequence decides the fold)', size=34, color='red'),
     Stamp(1500, L(13), 'MOST ASKED', rot=-6))

p = page('Mutations and Homology', 5)
beat(p, '''DNA changes over time through mutations. A substitution changes one base. It's called a transition if it swaps a purine for a purine, A and G, or a pyrimidine for a pyrimidine, C and T. Otherwise it's a transversion. Insertions add bases and deletions remove them; together they're called indels. Notice: these are exactly the edit operations we'll use to align sequences.''',
     Tab(180, 236, [360, 640, 520], 60, [['Mutation', 'What changes', 'Example'], ['Substitution', 'one base replaced', 'ACGT -> ACAT'], ['  transition', 'purine<->purine, pyrimidine<->pyrimidine', 'A<->G, C<->T'],
                                         ['  transversion', 'purine <-> pyrimidine', 'A<->C, G<->T ...'], ['Insertion', 'bases added', 'ACGT -> ACGGT'], ['Deletion', 'bases removed', 'ACGT -> AGT']],
         color='blue', size=29, fills={(4, 0): 'yellow', (5, 0): 'yellow'}),
     T(8, 'insertion + deletion = [h:indel]   ->  exactly the [h:edit operations] of alignment', size=32, color='black'))
beat(p, '''Two genes are homologous if they come from a common ancestor. Homology is a yes or no fact; similarity is a measured percentage. High similarity is our evidence for homology. Orthologs are homologs separated by speciation, like human and mouse haemoglobin. Paralogs are homologs separated by a gene duplication, like the alpha and beta chains of human haemoglobin.''',
     T(10, '[h:Homologous] = share a common ancestor (yes / no).   Similarity = measured (%).', size=32, color='black'),
     T(11, '[h:Orthologs]: split by speciation (human vs mouse haemoglobin)', x=220, size=31),
     T(12, '[h:Paralogs]: split by gene duplication (α vs β haemoglobin in humans)', x=220, size=31),
     T(14, 'Never say "70% homologous": say "70% identical / similar"', size=32, color='red'), Stamp(1560, L(10), 'EXAM TRAP', rot=-6))

p = page('Biological Databases & FASTA', 5)
beat(p, '''Biological data lives in public databases. Primary databases store raw sequences: GenBank at NCBI in the USA, ENA at the European Bioinformatics Institute, and DDBJ in Japan. They exchange data every day. UniProt stores proteins, P D B stores 3D structures, and KEGG stores pathways.''',
     Tab(180, 236, [640, 900], 58, [['Database', 'Stores'], ['GenBank (NCBI), ENA (EMBL-EBI), DDBJ', 'DNA / RNA sequences (they share data daily)'], ['UniProt', 'protein sequences + function'],
                                    ['PDB', '3D structures of proteins and nucleic acids'], ['Pfam, PROSITE', 'protein families and motifs (secondary databases)'],
                                    ['KEGG, Reactome', 'pathways and networks'], ['GEO', 'gene expression (microarray, RNA-seq)']], color='blue', size=29))
beat(p, '''The simplest file format is FASTA. A line starting with a greater-than sign gives the name and description, and the next lines give the sequence. Here's the start of human haemoglobin alpha from UniProt.''',
     Code(L(9), ['>sp|P69905|HBA_HUMAN Hemoglobin subunit alpha', 'MVLSPADKTNVKAAWGKVGAHAGEYGAEALERMFLSFPTTKTYFPHF', '...'], label='FASTA format', w=1300, size=28),
     T(14, 'line 1: ">" + name and description;  next lines: the sequence', size=30, color='black'))
