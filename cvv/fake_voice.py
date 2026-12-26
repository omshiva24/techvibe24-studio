'''Silent stand-in voice files (one per beat, timed by word count) to preview layouts before the real voiceover.   python fake_voice.py OUTDIR'''
import json, subprocess, sys, os
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
s = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cv_script.json')))
for pi, p in enumerate(s['pages']):
    for bi, b in enumerate(p['beats']):
        f = f'{out}/b{pi:03d}_{bi:02d}.mp3'
        if os.path.exists(f): continue
        d = max(1.2, len(b['say'].split()) / 2.6)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=mono', '-t', f'{d:.2f}', '-q:a', '9', f], check=True)
