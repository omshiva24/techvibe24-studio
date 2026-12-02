'''YouTube chapters + English subtitles (SRT) from the final timeline.   python aav/gen_meta.py OUT_DIR'''
import json, os, re, sys, textwrap
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
tl = json.load(open(f'{HERE}/build/tl.json'))
def ts(t): return '%d:%02d:%02d' % (t // 3600, t % 3600 // 60, t % 60) if t >= 3600 else '%d:%02d' % (t // 60, t % 60)
chap = ['0:00 Introduction and syllabus map']; LAST = [0]
for pg in tl['pages']:
    if pg['kind'] == 'chapter': chap.append(f"{ts(int(pg['t0']))} Ch {pg['num']}: {pg['title']}"); LAST[0] = pg['t0']
    NUM = {'Master Theorem': 'Master theorem + 6 solved recurrences', 'Binary Search: Worked Example': 'Binary search trace', 'Merge Sort: Full Trace': 'Merge sort full trace', 'Quick Sort: Partition Trace': 'Quick sort partition trace', 'Strassen: Worked Example': 'Strassen 2x2 solved', 'Fractional Knapsack: Solution': 'Fractional knapsack solved', 'Job Sequencing: Solution': 'Job sequencing solved', "Kruskal's Algorithm": "Kruskal's algorithm solved", "Prim's Algorithm": "Prim's algorithm solved", 'Matrix Chain: Filling the Table': 'Matrix chain table solved', 'LCS: The Table': 'LCS table + trace back', '0/1 Knapsack: The Table': '0/1 knapsack table solved', 'TSP: Reducing the Matrix': 'TSP reduced cost matrix', 'TSP: State Space Tree': 'TSP state space tree + answer', 'Comparison Trees: Sorting': 'Sorting lower bound (n log n)', '4-Queens: Step by Step': '4-queens step by step', 'Backtracking vs Branch & Bound': 'Backtracking vs branch and bound', 'Rabin-Karp: Worked Example': 'Rabin-Karp: spurious hit example', 'KMP: The Prefix Function': 'KMP prefix function', 'Boyer-Moore: Bad Character Rule': 'Boyer-Moore bad character rule', 'Hungarian Method: Example 1': 'Hungarian method: example 1', 'Hungarian Method: Fewer Lines': 'Hungarian method: example 2 (adjust step)', 'Quadratic Assignment Problem': 'Quadratic assignment problem (QAP)', "Monte Carlo: Freivalds' Check": "Freivalds' matrix check", "Karger's Randomized Min-Cut": "Karger's min-cut", 'Randomized 2-SAT': 'Randomized 2-SAT', 'Flow Shop Scheduling': "Flow shop: Johnson's rule + Gantt chart", 'Network Capacity Assignment': 'Network capacity assignment', 'The Classes P and NP': 'P and NP', "Cook's Theorem": "Cook's theorem", 'Vertex Cover is NP-Complete': 'Vertex cover is NP-complete (proof)', 'Vertex Cover: 2-Approximation': 'Vertex cover 2-approximation', 'Set Cover: Greedy Approximation': 'Set cover greedy', 'Most Asked Exam Questions': 'Most asked exam questions'}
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
with open(f'{OUT}/Analysis_of_Algorithms_English.srt', 'w') as f:
    for i, (a, b, s) in enumerate(subs, 1): f.write(f'{i}\n{srt_t(a)} --> {srt_t(b)}\n{s}\n\n')
print('\n'.join(chap)); print('subtitles', len(subs))
