# ===================================================================================== CH 1: WHAT IS BIOINFORMATICS
p = chapter(1, 'Unit one. Chapter one. What is bioinformatics?')

p = page('What Is Bioinformatics?', 1)
beat(p, '''Bioinformatics is the use of computers to store, search and analyse biological data, especially DNA, RNA and protein sequences, protein structures, and gene expression. It joins three subjects: biology, computer science, and statistics.''',
     T(0, '[h:Bioinformatics]: using computers to store, search and analyse [h:biological data]', size=35, color='black'),
     T(1, '(DNA, RNA, protein sequences · protein structures · gene expression · networks · images)', size=30),
     Box(200, 400, 280, 100, 'Biology', 'green', size=38, fill='green'), T(0, '+', x=505, y=468, size=50, color='black'),
     Box(560, 400, 380, 100, 'Computer science', 'blue', size=36, fill='sky'), T(0, '+', x=965, y=468, size=50, color='black'),
     Box(1020, 400, 300, 100, 'Statistics', 'red', size=38, fill='pink'), T(0, '=', x=1345, y=468, size=50, color='black'),
     Ell(1400, 390, 330, 120, 'Bioinformatics', 'black', size=36))
beat(p, '''The word was coined by Paulien Hogeweg and Ben Hesper in 1970. A closely related term is computational biology. Many people use the two words for the same thing. If we must separate them: bioinformatics builds the tools and databases, and computational biology uses them, with models, to answer biological questions.''',
     T(10, 'Word coined by Paulien Hogeweg and Ben Hesper (1970)', size=32, color='black'),
     T(11, 'Bioinformatics: builds [h:tools + databases].  Computational biology: uses models to answer biology questions', size=30),
     Stamp(1500, L(13), 'DEFINITION', rot=-6))

p = page('Why We Need Computers in Biology', 1)
beat(p, '''Why do we need computers? Because of the data explosion. The Human Genome Project took thirteen years, from 1990 to 2003, and cost about three billion dollars, to read one human genome of about three point two billion letters. Today, a whole genome can be sequenced in a day, for a few hundred dollars.''',
     T(0, 'The [h:data explosion]:', size=36, color='black'),
     Tab(180, L(1), [560, 980], 60, [['', 'Fact'], ['Human Genome Project', '1990-2003, about $3 billion, one genome'], ['Human genome size', 'about 3.2 billion letters (bases)'],
                                    ['Today', 'a genome in about a day, for a few hundred dollars']], color='blue', size=31, fills={(3, 1): 'yellow'}))
beat(p, '''So biologists now have far more data than any person can read. One genome printed as letters would fill about a thousand thick books. The questions we ask, like which genes are similar, or how species are related, become computer science problems: string matching, dynamic programming, graphs, probability and machine learning.''',
     T(7, 'One genome printed as letters = about [h:1000 thick books]', size=32, color='black'),
     T(9, 'Biology questions become [h:computer science problems]:', size=34, color='red'),
     Tab(180, L(10) - 20, [700, 840], 52, [['Biology question', 'CS tool (chapter)'], ['How similar are two genes?', 'dynamic programming (7-10)'],
                                          ['Where are the genes in DNA?', 'hidden Markov models (11, 13)'], ['How are species related?', 'trees, graphs, likelihood (22-27)'],
                                          ['What does this protein look like?', 'optimisation, deep learning (21)']], color='blue', size=28))

p = page('Applications of Bioinformatics', 1)
beat(p, '''Bioinformatics is used everywhere in modern biology and medicine. In medicine: finding the genes behind diseases, personalised medicine, where a drug is chosen from your genome, and cancer genomics.''',
     *Bul(0, '[h:Medicine]: disease genes · personalised medicine · cancer genomics', size=33))
beat(p, '''In drug discovery: finding drug targets, and predicting protein structures for drug design. In agriculture: crops that resist disease or drought. In forensics: DNA fingerprinting. And in evolution: building the tree of life.''',
     *Bul(1, '[h:Drug discovery]: drug targets, protein structure for drug design', size=33),
     *Bul(2, '[h:Agriculture]: disease- and drought-resistant crops', size=33),
     *Bul(3, '[h:Forensics]: DNA fingerprinting   ·   [h:Evolution]: the tree of life', size=33))
beat(p, '''A recent example everyone knows: COVID-19. The genome of the virus was sequenced and shared online in January 2020, within weeks of the outbreak. Vaccines were designed from that sequence, and phylogenetic trees were used every day to track new variants like Delta and Omicron. Almost every tool in this video was used.''',
     Box(180, L(5) - 10, 1520, 160, None, 'red', fill='pink'),
     T(5, 'COVID-19: virus genome sequenced and shared online in [k:January 2020]', x=210, y=L(5) + 30, size=32, color='black'),
     T(6, '-> vaccines designed from the sequence · variants (Delta, Omicron) tracked with [k:phylogenetic trees]', x=210, y=L(6) + 30, size=30, color='black'),
     Stamp(1500, L(9), 'REAL EXAMPLE', rot=-6))

# ===================================================================================== CH 2: OBJECTIVE, SCOPE, OUTCOME
p = chapter(2, 'Chapter two. Objective, scope, and outcome of the course.')

p = page('Objective and Scope', 2)
beat(p, '''The objective of this course is to learn the main algorithms and models used to analyse biological data, to understand why they work, and to be able to solve them by hand, so that you can use and design such tools.''',
     T(0, '[h:Objective]: learn the main [h:algorithms and models] for biological data, why they work,', size=33, color='black'),
     T(1, 'and how to solve them by hand, so you can use and design bioinformatics tools', size=33, color='black'))
beat(p, '''The scope covers four kinds of data. Sequences: comparing, aligning and searching DNA and proteins. Structures: aligning and predicting protein shapes. Trees: how species and genes evolved. And systems data: pathways, networks, gene expression from microarrays, and biomedical images.''',
     Tab(180, L(3), [360, 760, 380], 62, [['Data', 'What we do with it', 'Unit'], ['Sequences', 'compare, align, search, find genes', '3'], ['Structures', 'align and predict 3D protein shapes', '4'],
                                         ['Trees', 'infer evolution of species and genes', '5'], ['Systems', 'pathways, networks, expression, images', '6']], color='blue', size=31,
         fills={(1, 0): 'yellow'}))

p = page('Learning Outcomes', 2)
OUT = ['explain the basic biology behind the data (DNA, genes, proteins)', 'align sequences with dynamic programming and choose scoring matrices',
       'use HMMs, pair HMMs and profile HMMs, and search databases with BLAST', 'align and predict protein structures, and judge them (RMSD, TM-score)',
       'build phylogenetic trees with distance, parsimony, likelihood and grammars', 'analyse networks, microarray data and biomedical images']
beat(p, '''After this course, you should be able to do six things. One: explain the basic biology behind the data. Two: align sequences with dynamic programming, and choose the right scoring matrix. Three: use HMMs, pair HMMs and profile HMMs, and search databases with BLAST.''',
     T(0, 'After this course you can:', size=36, color='black'),
     *[T(1 + i, f'CO{i + 1}: {s}', x=200, size=31) for i, s in enumerate(OUT[:3])])
beat(p, '''Four: align and predict protein structures, and judge their quality. Five: build phylogenetic trees with four kinds of methods. And six: analyse networks, microarray data and biomedical images.
Each outcome matches one or two units, and every one of them is covered here with worked numericals.''',
     *[T(4 + i, f'CO{i + 4}: {s}', x=200, size=31) for i, s in enumerate(OUT[3:])],
     T(8, 'Every outcome is covered here with [h:worked numericals]', size=34, color='green'),
     Stamp(1500, L(10), 'COs', rot=-6))
