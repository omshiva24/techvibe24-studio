'''Soft, hopeful background music (made from scratch, no samples), for the award video.
python ficv/music.py SECONDS OUT.wav'''
import sys, wave
import numpy as np
from scipy.signal import fftconvolve, butter, sosfilt
SR = 44100
dur = float(sys.argv[1]); out = sys.argv[2]
N = int(SR * (dur + 4)); L = np.zeros(N); R = np.zeros(N)
BPM = 92; beat = 60 / BPM; bar = 4 * beat
def hz(m): return 440 * 2 ** ((m - 69) / 12)
# D major: D  A  Bm  G   (I V vi IV), two bars each
chords = [[62, 66, 69], [61, 64, 69], [62, 66, 71], [62, 67, 71]]
roots = [50, 45, 47, 43]
rng = np.random.default_rng(7)
def add(sig, start, pan=0.0):
    i = int(start * SR); j = min(N, i + len(sig))
    if j <= i: return
    L[i:j] += sig[:j - i] * (1 - pan) * 0.5 ** 0.5 * 1.0
    R[i:j] += sig[:j - i] * (1 + pan) * 0.5 ** 0.5 * 1.0
def pad_note(f, length):
    t = np.arange(int(SR * (length + 2.5))) / SR
    env = np.minimum(t / 1.4, 1.0) * np.where(t < length, 1.0, np.exp(-(t - length) / 0.9))
    s = np.zeros_like(t)
    for det in (-0.004, 0.0, 0.004):
        ff = f * (1 + det)
        s += np.sin(2 * np.pi * ff * t) + 0.35 * np.sin(4 * np.pi * ff * t) + 0.12 * np.sin(6 * np.pi * ff * t)
    return s * env / 3
def pluck(f, amp):
    t = np.arange(int(SR * 1.6)) / SR
    env = (1 - np.exp(-t / 0.004)) * np.exp(-t / 0.42)
    return amp * env * (np.sin(2 * np.pi * f * t) + 0.25 * np.sin(4 * np.pi * f * t) + 0.06 * np.sin(6 * np.pi * f * t))
def bass(f):
    t = np.arange(int(SR * 2.2)) / SR
    env = (1 - np.exp(-t / 0.01)) * np.exp(-t / 1.1)
    return env * (np.sin(2 * np.pi * f * t) + 0.2 * np.sin(4 * np.pi * f * t))
t0 = 0.0; k = 0
while t0 < dur + 2:
    ch = chords[k % 4]; rt = roots[k % 4]; seg = 2 * bar
    for m in ch: add(0.055 * pad_note(hz(m - 12), seg), t0, pan=rng.uniform(-0.4, 0.4))
    add(0.10 * bass(hz(rt)), t0); add(0.07 * bass(hz(rt)), t0 + bar)
    if t0 > 1.5:   # arpeggio: up through the chord, one octave higher, eighth notes
        tones = [ch[0] + 12, ch[1] + 12, ch[2] + 12, ch[1] + 24, ch[2] + 12, ch[1] + 12, ch[0] + 24, ch[2] + 12]
        for e in range(16):
            m = tones[e % 8]; a = 0.045 if e % 4 == 0 else 0.03
            add(pluck(hz(m), a), t0 + e * beat / 2 + rng.uniform(0, 0.006), pan=0.35 if e % 2 else -0.35)
    t0 += seg; k += 1
# room: a short soft reverb
ir_t = np.arange(int(SR * 2.4)) / SR
ir = rng.standard_normal(len(ir_t)) * np.exp(-ir_t / 0.55)
ir = sosfilt(butter(2, 3500, 'low', fs=SR, output='sos'), ir); ir /= np.abs(ir).sum() ** 0.5 * 6
L = L + 0.35 * fftconvolve(L, ir)[:N]; R = R + 0.35 * fftconvolve(R, ir[::-1].copy())[:N]
sos = butter(2, 9000, 'low', fs=SR, output='sos'); L = sosfilt(sos, L); R = sosfilt(sos, R)
n = int(SR * dur); L, R = L[:n], R[:n]
fade = np.ones(n); fi = int(SR * 2.5); fo = int(SR * 4)
fade[:fi] = np.linspace(0, 1, fi); fade[-fo:] = np.linspace(1, 0, fo) ** 1.5
st = np.stack([L * fade, R * fade], 1); st /= np.abs(st).max() / 0.8
with wave.open(out, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype('<i2').tobytes())
print('music', out, round(dur, 1), 's')
