'''Voice + music mix for the trailer.   python mix.py VOICE_DIR MUSIC.wav OUT.wav
Each voice line sits at its scene's v0; the music ducks under the voice.'''
import sys, json, subprocess, wave
import numpy as np
from scipy.signal import butter, sosfilt
SR = 48000
VD, MW, OUT = sys.argv[1:4]
MG = float(sys.argv[4]) if len(sys.argv) > 4 else 0.30
TL = json.load(open('timeline.json'))
with wave.open(MW) as f: mus = np.frombuffer(f.readframes(f.getnframes()), np.int16).reshape(-1, 2).astype(np.float32) / 32767
N = len(mus); voice = np.zeros(N, np.float32)
for k, sc in TL['scenes'].items():
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{VD}/{k}.mp3', '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout
    v = np.frombuffer(raw, np.int16).astype(np.float32) / 32767
    i = int(sc['v0'] * SR); j = min(N, i + len(v)); voice[i:j] += v[:j - i]
# smooth voice envelope -> duck the music by up to ~9 dB
e = np.abs(voice); win = int(0.05 * SR)
e = np.convolve(e, np.ones(win) / win, 'same')
act = np.clip(e / 0.02, 0, 1)
a_att, a_rel = np.exp(-1 / (0.03 * SR)), np.exp(-1 / (0.35 * SR))
g = np.zeros(N, np.float32); y = 0.0
step = 64
for s in range(0, N, step):
    x = act[s]; c = a_att if x > y else a_rel; c = c ** step
    y = c * y + (1 - c) * x; g[s:s + step] = y
duck = 1 - 0.6 * g
vb = sosfilt(butter(2, 90, 'high', fs=SR, output='sos'), voice)
out = mus * duck[:, None] * MG + vb[:, None] * 1.0
out /= max(1.0, np.abs(out).max() / 0.95)
with wave.open(OUT, 'wb') as f:
    f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((out * 32767).astype(np.int16).tobytes())
print('mix', OUT, round(N / SR, 2))
