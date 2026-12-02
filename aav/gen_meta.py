'''YouTube chapters + English subtitles (SRT) from the final timeline.   python aav/gen_meta.py OUT_DIR'''
import json, os, re, sys, textwrap
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
tl = json.load(open(f'{HERE}/build/tl.json'))
def ts(t): return '%d:%02d:%02d' % (t // 3600, t % 3600 // 60, t % 60) if t >= 3600 else '%d:%02d' % (t // 60, t % 60)
chap = ['0:00 Introduction: what we build']; LAST = [0]
for pg in tl['pages']:
    if pg['kind'] == 'chapter': chap.append(f"{ts(int(pg['t0']))} Ch {pg['num']}: {pg['title']}"); LAST[0] = pg['t0']
    NUM = {'The App We Build Together': 'The app we build: HostelSplit (live)', 'Prices Compared (checked 2 Dec 2026)': 'Tool prices compared (Dec 2026)', 'Which Tool Should You Pick?': 'Which tool should you pick?', 'Install a Coding Agent': 'Install Claude Code, Codex, Antigravity', 'Our Real AGENTS.md': 'Our real AGENTS.md', 'Bad Prompt vs Good Prompt': 'Bad prompt vs good prompt', 'Prompting for Good Design': 'Prompting for good design', 'Git: Your Undo Button': 'Git: your undo button', 'Why Money Is Stored in Paise': 'Why money is stored in paise', 'Tests Before Code': 'Tests before code', 'One-Tap UPI Pay Links': 'One-tap UPI pay links', 'Our Real Bug': 'Our real bug and the fix', 'Adding AI Features to Your App': 'Adding AI features safely', 'Real Incidents': 'Real incidents: Replit, Lovable, slopsquatting', 'Security Checklist': 'Security checklist', 'Real Story: Our First Deploy Was Blocked': 'Our first deploy was blocked', 'Our PWA: Installable & Offline': 'Our PWA: installable and offline', 'The ₹0 Student Stack': '₹0 student stack', 'The METR Study': 'The METR study', 'Top 7 Beginner Mistakes': 'Top 7 beginner mistakes', '10 Golden Rules': '10 golden rules', 'Your 7-Day Starter Plan': 'Your 7-day starter plan'}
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
