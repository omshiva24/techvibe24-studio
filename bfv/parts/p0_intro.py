# ===================================================================================== INTRO
p = page('Bioinformatics', 0, kind='cover')
beat(p, '''Bioinformatics. The complete syllabus, all six units, in one video. Every topic is explained in simple words, and every algorithm is solved as a full numerical, step by step:
Needleman-Wunsch, Smith-Waterman, Viterbi, BLAST, Fitch, Felsenstein, Nussinov, and many more.''')
beat(p, '''You don't need a biology background. Unit two teaches all the biology you need, from scratch. Every number in this video was checked with a computer program.
The handwritten notes from this video are in a free P D F, and the link is in the description. Let's start.''')

p = page('The Syllabus Map', 0)
beat(p, '''Here's the whole syllabus on one page. Unit one: the objective, scope and outcome of the course. Unit two: the basics of biology: cells, DNA, the central dogma, genes and proteins.''',
     Tab(180, 236, [130, 1430], 62, [
         ['Unit', 'Topics (chapter numbers)'],
         ['1', 'What bioinformatics is · objective, scope and outcome of the course (1-2)'],
         ['2', 'Basics of biology: cells, DNA, RNA · central dogma · genetic code · genes, proteins, evolution (3-5)'],
         ['3', 'Sequences: edit distance · PAM, BLOSUM · global, local · HMMs, pair HMMs · spliced and space-efficient'],
         ['', 'alignment · multiple alignment · FASTA, BLAST · sequencing by hybridization · profile HMMs (6-18)'],
         ['4', 'Structures: protein structure alignment · protein structure prediction (19-21)'],
         ['5', 'Phylogenetic trees: small and large parsimony · probabilistic and grammar-based approaches (22-27)'],
         ['6', 'Pathways and networks · microarrays · biomedical images (28-30)']],
         color='blue', size=26, fills={(1, 0): 'sky'}))
beat(p, '''Unit three is the biggest: sequences. Edit distance, substitution matrices, global and local alignment, hidden Markov models and pair HMMs, spliced alignment, space-efficient alignment, multiple alignment, database searching with FASTA and BLAST, sequencing by hybridization, and profile HMMs.''',
     HL(184, 236 + 62 * 3 + 6, 122, 112, 'yellow'))
beat(p, '''Unit four: protein structures, how to align them and how to predict them, up to AlphaFold. Unit five: phylogenetic trees, with parsimony, probabilistic and grammar-based approaches. And unit six: pathways and networks, microarrays and biomedical images.''',
     HL(184, 236 + 62 * 5 + 6, 122, 50, 'green'), HL(184, 236 + 62 * 6 + 6, 122, 50, 'pink'), HL(184, 236 + 62 * 7 + 6, 122, 50, 'sky'))
beat(p, '''Chapter thirty-one is a full revision, with every formula, the time complexity of every algorithm, and the most asked exam questions.
Use the chapters in the description to jump to any topic, and pause the video to try each numerical yourself before you see the answer.''',
     T(13, 'Ch 31 = revision: every formula + complexities + most asked questions', size=34, color='black'),
     T(14, 'Tip: [h:pause and solve] each numerical first, then check', size=34, color='green'),
     Stamp(1500, L(14) - 30, 'ALL 6 UNITS', rot=-6))
