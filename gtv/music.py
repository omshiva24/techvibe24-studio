'''Original trailer score for "GATE CSE in 40 Days", synthesised from scratch (no samples, no existing melody)
and locked to timeline.json: countdown ticks, impacts on scene changes, a blip for every subject on the plan,
UI sounds for the app scene and a final hit.   python music.py OUT.wav'''
import sys, json, wave
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve

SR = 48000
TL = json.load(open('timeline.json'))
T = TL['T']; N = int(SR * (T + 3))
SC = TL['scenes']; BEAT = TL['beat']; BAR = BEAT * 4
L = np.zeros(N); R = np.zeros(N); RL = np.zeros(N); RR = np.zeros(N)
rng = np.random.default_rng(4027)

def W(sid, word, n=1):
    c = 0
    for w, a, b in TL['words'][sid]:
        if w.strip('.,!?:;').lower().startswith(word.lower()):
            c += 1
            if c == n: return a
    raise KeyError(sid + word)
def hz(m): return 440.0 * 2 ** ((m - 69) / 12)
def tt(d): return np.arange(int(SR * d)) / SR
def add(sig, t0, g=1.0, pan=0.0, rev=0.2):
    i = int(round(t0 * SR))
    if i >= N or i + len(sig) <= 0: return
    if i < 0: sig = sig[-i:]; i = 0
    j = min(N, i + len(sig)); s = sig[:j - i] * g
    gl, gr = np.sqrt(0.5 * (1 - pan)), np.sqrt(0.5 * (1 + pan))
    L[i:j] += s * gl; R[i:j] += s * gr; RL[i:j] += s * gl * rev; RR[i:j] += s * gr * rev
def lp(x, fc, o=2): return sosfilt(butter(o, min(fc, SR * .45), 'low', fs=SR, output='sos'), x)
def hp(x, fc, o=2): return sosfilt(butter(o, fc, 'high', fs=SR, output='sos'), x)
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, min(hi, SR * .45)], 'band', fs=SR, output='sos'), x)
def saw(f, t): return 2 * ((f * t) % 1.0) - 1
def env(t, a, d): return (1 - np.exp(-t / max(a, 1e-4))) * np.exp(-t / d)

# ---------- instruments ----------
def kick(g=1.0):
    t = tt(0.5); f = 44 + 110 * np.exp(-t / 0.035)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.22)
    s += 0.25 * hp(rng.standard_normal(len(t)), 2000) * np.exp(-t / 0.004)
    return s * g
def clap():
    t = tt(0.35); n = bp(rng.standard_normal(len(t)), 900, 5000)
    e = np.zeros(len(t))
    for k, o in enumerate((0, .011, .022)): e += (t >= o) * np.exp(-np.clip(t - o, 0, None) / (0.009 if k < 2 else 0.11))
    return n * e * 0.8 + 0.3 * np.sin(2 * np.pi * 190 * t) * np.exp(-t / 0.03)
def hat(open_=False):
    t = tt(0.3 if open_ else 0.06); n = hp(rng.standard_normal(len(t)), 7500, 4)
    return n * np.exp(-t / (0.09 if open_ else 0.018))
def bass(m, d):
    t = tt(d); f = hz(m)
    s = 0.6 * saw(f, t) + 0.6 * saw(f * 1.006, t) + 0.5 * np.sin(2 * np.pi * f * t)
    s = lp(s, 300 + 900 * np.exp(-t[-1] * 0) * 0.5)
    return s * env(t, 0.004, d * 0.6) * (t < d - 0.01)
def pad(ms, d, cut=1400):
    t = tt(d + 1.2); s = np.zeros(len(t))
    for m in ms:
        for dt in (-0.08, 0.0, 0.09):
            s += saw(hz(m + dt * 0.1) * (1 + dt * 0.01), t + rng.random())
    s = lp(s / (len(ms) * 3), cut, 2)
    a = np.clip(t / 0.5, 0, 1); r = np.clip((d + 1.2 - t) / 1.2, 0, 1)
    return s * a * r
def pluck(m, d=0.35, bright=3000):
    t = tt(d); f = hz(m)
    s = 0.7 * saw(f, t) + 0.4 * np.sign(np.sin(2 * np.pi * f * t))
    e = np.exp(-t / 0.06)
    return (lp(s, 400 + bright, 2) * e + lp(s, 500, 2) * (1 - e)) * env(t, 0.002, d * 0.35)
def tick(hi=True):
    t = tt(0.05); f = 2600 if hi else 1900
    return (np.sin(2 * np.pi * f * t) * np.exp(-t / 0.008) + 0.4 * hp(rng.standard_normal(len(t)), 4000) * np.exp(-t / 0.003))
def boom(g=1.0, d=2.6):
    t = tt(d); f = 32 + 70 * np.exp(-t / 0.12)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.9)
    s += 0.5 * lp(rng.standard_normal(len(t)), 900) * np.exp(-t / 0.25)
    s += 0.25 * hp(rng.standard_normal(len(t)), 3000) * np.exp(-t / 0.05)
    return s * g
def riser(d, f0=300, f1=5000):
    t = tt(d); n = rng.standard_normal(len(t)); out = np.zeros(len(t)); seg = 2400
    for k in range(0, len(t), seg):
        x = k / len(t); fc = f0 * (f1 / f0) ** x
        out[k:k + seg] = bp(n[k:k + seg], fc * 0.7, fc * 1.4, 1)
    sw = np.sin(2 * np.pi * np.cumsum(200 * (8 ** (t / d))) / SR) * 0.25
    return (out + sw) * (t / d) ** 2
def whoosh(d=0.7):
    t = tt(d); n = rng.standard_normal(len(t)); out = np.zeros(len(t)); seg = 1200
    for k in range(0, len(t), seg):
        x = k / len(t); fc = 500 + 5000 * np.sin(np.pi * x)
        out[k:k + seg] = bp(n[k:k + seg], fc * 0.6, fc * 1.5, 1)
    return out * np.sin(np.pi * t / d) ** 2
def chime(m, d=1.6):
    t = tt(d); f = hz(m)
    s = np.sin(2 * np.pi * f * t + 1.2 * np.exp(-t / 0.2) * np.sin(2 * np.pi * 2 * f * t))
    s += 0.4 * np.sin(2 * np.pi * 2.01 * f * t) * np.exp(-t / 0.4)
    return s * env(t, 0.002, 0.6)
def click():
    t = tt(0.03); return hp(rng.standard_normal(len(t)), 3000) * np.exp(-t / 0.004) + np.sin(2 * np.pi * 1500 * t) * np.exp(-t / 0.006) * 0.5

# ---------- harmony: D minor, one chord per bar ----------
CH = [([50, 53, 57], 38), ([46, 50, 53], 34), ([41, 45, 48], 41), ([48, 52, 55], 36)]   # Dm  Bb  F  C (MIDI, bass root)
def bar_at(t): return int(t // BAR)
def chord(t): return CH[bar_at(t) % 4]

s1, s2, s3, s4, s5, s6, s7 = (SC[f's{i}'] for i in range(1, 8))
drop = W('s2', 'So') - 0.05; hit3 = W('s3', 'GATE') - 0.12; fin = W('s7', 'Forty') - 0.1; last = W('s7', 'crack') - 0.05

# --- S1: dark drone + clock ---
for b in np.arange(0, s1['t1'], BAR):
    ms, root = CH[0] if (bar_at(b) % 2 == 0) else CH[1]
    add(pad([m - 12 for m in ms], BAR, cut=700), b, 0.22, rev=0.5)
    add(np.sin(2 * np.pi * hz(38) * tt(BAR)) * np.clip(tt(BAR) / .2, 0, 1) * np.clip((BAR - tt(BAR)) / .3, 0, 1), b, 0.16, rev=0)
r0 = W('s1', 'From') - .1; land = W('s1', 'forty')
k = 0
for b in np.arange(BEAT, r0, BEAT): add(tick(k % 2 == 0), b, 0.30, pan=0.3 if k % 2 else -0.3, rev=0.15); k += 1
def io(p): return 4 * p ** 3 if p < .5 else 1 - (-2 * p + 2) ** 3 / 2
prev = 100
for x in np.linspace(0, 1, 2400):                       # one tick per number on the countdown
    n = round(100 + (40 - 100) * io(x))
    if n != prev: add(tick(n % 2 == 0), r0 + x * (land - r0), 0.22, pan=-0.2 if n % 2 else 0.2, rev=0.1); prev = n
add(boom(0.7, 2.0), land, 1.0, rev=0.45)
add(chime(81, 2.4), land, 0.35, rev=0.6)
add(whoosh(0.8), s2['t0'] - 0.6, 0.35, rev=0.3)

# --- S2: arpeggio building, drop on the question, riser to the title ---
for b in np.arange(s2['t0'], drop, BEAT / 4):
    x = (b - s2['t0']) / (drop - s2['t0'])
    ms, root = chord(b); step = int(round((b - s2['t0']) / (BEAT / 4)))
    m = (ms + [m + 12 for m in ms])[step % 6] + 12
    add(pluck(m, 0.25, 1200 + 4000 * x), b, 0.20 + 0.12 * x, pan=0.35 if step % 2 else -0.35, rev=0.25)
    if step % 2 == 0: add(bass(root, BEAT / 2), b, 0.30 * x, rev=0)
add(riser(hit3 - drop + 0.05), drop, 0.42, rev=0.4)
add(boom(1.0, 3.0), hit3, 1.0, rev=0.5)
add(chime(74, 2.5), hit3, 0.25, rev=0.7)

# --- groove: S3 title to the final drop ---
g0 = hit3; g1 = fin
b = np.ceil(g0 / BEAT) * BEAT
while b < g1:
    beat = int(round(b / BEAT)); ms, root = chord(b)
    light = s4['t0'] <= b < s4['t1']                      # lighter bed under the "inside the video" scene
    if beat % 2 == 0 or not light: add(kick(), b, 0.62 if not light else 0.48, rev=0.05)
    if beat % 4 in (1, 3): add(clap(), b, 0.30 if not light else 0.18, rev=0.25)
    add(hat(), b + BEAT / 2, 0.16, pan=0.25, rev=0.05)
    if not light: add(hat(), b + BEAT / 4 * 3, 0.07, pan=-0.25, rev=0.05)
    for e in range(2): add(bass(root, BEAT / 2 - 0.01), b + e * BEAT / 2, 0.36 * (0.55 if e == 0 else 1.0), rev=0)   # off-beat pump
    if beat % 4 == 0: add(pad(ms, BAR, 1600), b, 0.20, rev=0.45)
    if s5['t0'] <= b < s5['t1'] or s3['t0'] <= b < s3['t1']:
        for q in range(2):
            stp = beat * 2 + q; m = (ms + [m + 12 for m in ms])[stp % 6] + 12
            add(pluck(m, 0.22, 2600), b + q * BEAT / 2, 0.11, pan=0.4 if stp % 2 else -0.4, rev=0.3)
    b += BEAT
for sc in (s4, s5, s6):
    add(whoosh(0.7), sc['t0'] - 0.5, 0.32, rev=0.3)
    add(boom(0.45, 1.6), sc['t0'], 1.0, rev=0.4)

# --- S5: one blip per subject, rising D minor pentatonic ---
PENT = [62, 65, 67, 69, 72, 74, 77, 79, 81, 84, 86, 89]
for i, (w, n) in enumerate([('Engineering', 1), ('Digital', 1), ('Organization', 1), ('Programming', 1), ('Algorithms', 1), ('Theory', 1),
                            ('Compiler', 1), ('Operating', 1), ('Databases', 1), ('Networks', 1), ('Aptitude', 1), ('forty', 1)]):
    tw = W('s5', w, n) - 0.12
    add(chime(PENT[i], 1.0), tw, 0.20, pan=-0.5 + i / 11, rev=0.35)
add(chime(86, 2.0), W('s5', 'revised') - 0.1, 0.22, rev=0.5)

# --- S6: app UI sounds ---
add(click(), W('s6', 'Unlock') - 0.05, 0.5, rev=0.1)
add(whoosh(0.5), W('s6', 'ten') - 0.5, 0.25, rev=0.2)
add(chime(79, 1.2), W('s6', 'Pay') + 0.7, 0.25, rev=0.3); add(chime(86, 1.2), W('s6', 'Pay') + 0.82, 0.2, rev=0.3)
add(whoosh(0.5), W('s6', 'link') - 0.3, 0.22, rev=0.2)
add(chime(74, 1.5), W('s6', 'link') + 0.0, 0.25, rev=0.4)

# --- S7: subscribe click, bell, drop, final hit ---
add(boom(0.8, 2.0), s7['t0'], 1.0, rev=0.45)
add(click(), W('s7', 'TechVibe') + 0.33, 0.6, rev=0.1)
for k2, m in enumerate((88, 93)): add(chime(m, 1.4), W('s7', 'bell') - 0.05 + k2 * 0.12, 0.22, rev=0.4)
add(riser(last - fin), fin, 0.40, rev=0.4)
add(pad([m - 12 for m in CH[0][0]], last - fin + 0.5, 900), fin, 0.25, rev=0.5)
add(boom(1.2, 4.0), last, 1.0, rev=0.6)
add(kick(1.2), last, 0.8, rev=0.2)
add(pad(CH[0][0] + [62], T - last + 1.5, 1800), last, 0.26, rev=0.7)
add(chime(74, 4.0), last, 0.30, rev=0.8); add(chime(81, 4.0), last + 0.02, 0.22, rev=0.8)

# ---------- reverb, master ----------
ir_t = tt(2.4)
irL = lp(rng.standard_normal(len(ir_t)), 5000) * np.exp(-ir_t / 0.55); irR = lp(rng.standard_normal(len(ir_t)), 5000) * np.exp(-ir_t / 0.55)
irL /= np.abs(irL).sum() ** 0.5 * 12; irR /= np.abs(irR).sum() ** 0.5 * 12
L += fftconvolve(RL, irL)[:N] * 3.0; R += fftconvolve(RR, irR)[:N] * 3.0
mix = np.stack([L, R], 1)
mix = hp(mix.T, 28).T
mix *= np.clip((T + 2.5 - np.arange(N) / SR) / 2.5, 0, 1)[:, None]     # tail fade
pk = np.abs(mix).max(); mix = np.tanh(mix / pk * 1.4) / np.tanh(1.4) * 0.89
with wave.open(sys.argv[1], 'wb') as f:
    f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR)
    f.writeframes((mix * 32767).astype(np.int16).tobytes())
print('music', sys.argv[1], round(N / SR, 2), 's')
