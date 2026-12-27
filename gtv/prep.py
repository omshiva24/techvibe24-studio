'''Timeline for the GATE CSE 40-days trailer.   python prep.py VOICE_DIR
Places each voice line inside its scene, snaps scene changes to the music beat (120 bpm)
and writes timeline.json (absolute word times) for the page, the music and the mix.'''
import json, math, subprocess, sys

VD = sys.argv[1]
S = json.load(open('script.json'))
W = json.load(open(f'{VD}/words.json'))
PLAN = json.load(open('plan.json'))
BEAT = 0.5
PRE = {'s1': 1.4, 's2': 0.45, 's3': 1.1, 's4': 0.55, 's5': 0.6, 's6': 0.55, 's7': 0.7}
POST = {'s1': 0.5, 's2': 0.9, 's3': 0.5, 's4': 0.45, 's5': 0.7, 's6': 0.45, 's7': 4.2}

def dur(p):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p],
                                capture_output=True, text=True).stdout)

t, scenes, words = 0.0, {}, {}
for seg in S['segments']:
    k = seg['id']
    d = dur(f'{VD}/{k}.mp3')
    v0 = t + PRE[k]
    t1 = v0 + d + POST[k]
    if k != 's7': t1 = math.ceil(t1 / BEAT) * BEAT          # scene changes land on a beat
    scenes[k] = {'t0': round(t, 3), 't1': round(t1, 3), 'v0': round(v0, 3), 'v1': round(v0 + d, 3)}
    words[k] = [[w, round(v0 + a, 3), round(v0 + b, 3)] for w, a, b in W[k]['words']]
    t = t1
T = round(t, 3)
json.dump({'T': T, 'beat': BEAT, 'scenes': scenes, 'words': words, 'plan': PLAN}, open('timeline.json', 'w'), indent=1)
print('T', T, {k: (v['t0'], v['t1']) for k, v in scenes.items()})
