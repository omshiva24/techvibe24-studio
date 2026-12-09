'''YouTube chapters + English subtitles (SRT) from the final timeline.   python bcv/gen_meta.py OUT_DIR'''
import json, os, re, sys, textwrap
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
tl = json.load(open(f'{HERE}/build/tl.json'))
def ts(t): return '%d:%02d:%02d' % (t // 3600, t % 3600 // 60, t % 60) if t >= 3600 else '%d:%02d' % (t // 60, t % 60)
chap = ['0:00 Introduction and syllabus map']; LAST = [0]
for pg in tl['pages']:
    if pg['kind'] == 'chapter': chap.append(f"{ts(int(pg['t0']))} Ch {pg['num']}: {pg['title']}"); LAST[0] = pg['t0']
    NUM = {'Reverse Complement & GC Content: Numerical': 'Reverse complement, GC content numerical', 'Six Reading Frames: Numerical': 'Six reading frames numerical', 'Genes: Exons, Introns & Splicing': 'Exons, introns, splicing', 'Edit Distance: Numerical': 'Edit distance numerical', 'PAM Matrices': 'PAM matrices', 'BLOSUM: Numerical': 'BLOSUM numerical', 'Gap Penalties': 'Linear vs affine gap penalty', 'Needleman-Wunsch: Numerical': 'Needleman-Wunsch numerical', 'Smith-Waterman: Numerical': 'Smith-Waterman numerical', "Affine Gaps: Gotoh's Algorithm": "Gotoh's algorithm", 'Viterbi: Numerical': 'Viterbi numerical', 'Forward Algorithm & Posterior: Numerical': 'Forward and posterior numerical', 'Training HMMs: Baum-Welch': 'Baum-Welch training', 'From Pair HMM to Scores: Numerical': 'Pair HMM to scores numerical', 'Exon Chaining: Numerical': 'Exon chaining numerical', 'Spliced Alignment: The DP': 'Spliced alignment DP', 'Hirschberg: Numerical': 'Hirschberg numerical', 'SP Score: Numerical': 'SP score numerical', 'Center Star Alignment: Numerical': 'Center star numerical', 'Progressive Alignment: ClustalW': 'ClustalW, MUSCLE, T-Coffee', 'FASTA: Numerical': 'FASTA numerical', 'BLAST: The Steps': 'BLAST steps', 'BLAST Neighbourhood: Numerical': 'BLAST neighbourhood words numerical', 'E-value & Bit Score: Numerical': 'E-value and bit score numerical', 'Hamiltonian vs Eulerian Paths': 'Hamiltonian vs Eulerian path', 'SBH: Numerical': 'SBH numerical', 'Building a Profile HMM: Numerical': 'Profile HMM numerical', 'The Ramachandran Plot': 'Ramachandran plot', 'RMSD: Numerical': 'RMSD numerical', 'Kabsch, DALI & CE': 'Kabsch, DALI, CE', 'TM-score: Numerical': 'TM-score numerical', 'Chou-Fasman: Numerical': 'Chou-Fasman numerical', 'Tertiary Structure: Three Approaches': 'Homology modelling, threading, ab initio', 'AlphaFold & CASP': 'AlphaFold and CASP', 'Counting Trees: Numerical': 'Counting trees numerical', 'UPGMA: Numerical': 'UPGMA numerical', 'Neighbour-Joining: Numerical': 'Neighbour-joining numerical', "Fitch's Algorithm: Numerical": 'Fitch numerical', "Sankoff's Algorithm: Numerical": 'Sankoff numerical', 'Large Parsimony: Numerical (4 Taxa)': 'Large parsimony numerical', 'Tree Rearrangements: NNI, SPR, TBR': 'NNI, SPR, TBR', 'Jukes-Cantor Model: Numerical': 'Jukes-Cantor numerical', "Felsenstein's Pruning: Numerical": "Felsenstein's pruning numerical", 'Bootstrap & Bayesian Methods': 'Bootstrap and Bayesian', 'Formal Grammars & the Chomsky Hierarchy': 'Chomsky hierarchy', 'Nussinov Algorithm: Numerical': 'Nussinov numerical', 'Stochastic Context-Free Grammars': 'SCFG numerical', 'Covariance Models & Phylo-Grammars': 'Covariance models, phylo-SCFGs', 'Network Measures: Numerical': 'Network measures numerical', 'Boolean Networks: Numerical': 'Boolean network numerical', 'Log Ratios & Normalisation: Numerical': 'Log ratio numerical', 'Differential Expression: t-test Numerical': 't-test numerical', 'Multiple Testing: FDR Numerical': 'FDR (Benjamini-Hochberg) numerical', 'Clustering Expression Data: Numerical': 'Correlation and k-means numerical', 'Image Filtering: Numerical': 'Mean and Sobel filter numerical', "Segmentation: Otsu's Method Numerical": "Otsu's method numerical", 'Evaluating Segmentation: Dice & IoU Numerical': 'Dice and IoU numerical', 'Algorithm Complexities': 'All complexities', 'Most Asked Exam Questions': 'Most asked exam questions'}
    if pg['kind'] == 'page' and pg['title'] in NUM and pg['t0'] - LAST[0] >= 12:      # YouTube rejects < and > in descriptions, so no '->' here
        chap.append(f"{ts(int(pg['t0']))}   • {NUM[pg['title']]}"); LAST[0] = pg['t0']
open(f'{OUT}/chapters.txt', 'w').write('\n'.join(chap) + '\n')
def srt_t(t): ms = int(round(t * 1000)); return '%02d:%02d:%02d,%03d' % (ms // 3600000, ms % 3600000 // 60000, ms % 60000 // 1000, ms % 1000)
subs = []
for pg in tl['pages']:
    for b in pg['beats']:
        sents = [s.strip() for s in re.split(r'(?<=[.!?])\s+', b['say']) if s.strip()]
        tot = sum(len(s) for s in sents); t = b['t0']
        for s in sents:
            d = b['d'] * len(s) / tot
            chunks = textwrap.wrap(s, 84) or [s]; per = d / len(chunks)
            for c in chunks:
                subs.append((t, t + per, '\n'.join(textwrap.wrap(c, 42)))); t += per
with open(f'{OUT}/Blockchain_Technology_English.srt', 'w') as f:
    for i, (a, b, s) in enumerate(subs, 1): f.write(f'{i}\n{srt_t(a)} --> {srt_t(b)}\n{s}\n\n')
print('\n'.join(chap)); print('subtitles', len(subs))
