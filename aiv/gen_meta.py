'''YouTube chapters + English subtitles (SRT) from the final timeline.   python aiv/gen_meta.py OUT_DIR'''
import json, os, re, sys, textwrap
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
tl = json.load(open(f'{HERE}/build/tl.json'))
def ts(t): return '%d:%02d:%02d' % (t // 3600, t % 3600 // 60, t % 60) if t >= 3600 else '%d:%02d' % (t // 60, t % 60)
chap = ['0:00 Why most students use AI wrong']; LAST = [0]
for pg in tl['pages']:
    if pg['kind'] == 'chapter': chap.append(f"{ts(int(pg['t0']))} " + (f"Hack {pg['num']}: " if pg['num'] <= 7 else "Bonus: ") + pg['title']); LAST[0] = pg['t0']
    NUM = {'Copy-Paste vs Smart Use': 'Copy-paste vs smart use of AI', 'Your AI Tutor: Gemini Notebook': 'Gemini Notebook (old NotebookLM) + tutor prompt',
           'Lecture to Notes in 4 Steps': 'Lecture audio to notes (Whisper)', 'The Semester Folder System': 'Semester folder system + gap finder',
           'PYQ Pattern Finder': 'PYQ topic table + 7-day plan', 'AI as Your Examiner': 'Examiner prompt', 'Demo: A Tutor Session': 'Demo: a tutor session', 'Demo: Examiner Feedback': 'Demo: examiner feedback', 'The Science: Test Yourself': 'The 40% vs 61% experiment',
           'Flashcards & Spaced Revision': 'Flashcards & spaced revision', 'Build Tools & a Portfolio': 'Tools for college + portfolio website',
           '3 Golden Rules': 'The 3 rules', 'Free Tool Kit': 'Free tool kit', 'Student AI Offers (checked 29 Nov 2026)': 'Student offers (checked 29 Nov 2026)'}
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
with open(f'{OUT}/AI_Study_Hacks_English.srt', 'w') as f:
    for i, (a, b, s) in enumerate(subs, 1): f.write(f'{i}\n{srt_t(a)} --> {srt_t(b)}\n{s}\n\n')
print('\n'.join(chap)); print('subtitles', len(subs))
