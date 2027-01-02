'''Tamil hits different v2: two-character dialogue with cuts, deadpan answers, rap finale (1080x1920, 30 fps).
python short2.py DIALOGUE.mp3 SONG.mp3 SONG_START SONG_LEN OUT.mp4 [--still t1,t2,...]
DIALOGUE.mp3 = the vidIQ two-voice dialogue (turn timings below); SONG = the Tamil rap track.'''
import json, math, os, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, S = 1080, 1920, 30, 2
DLG, SONG, SONG0, SONGL, OUT = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
STILLS = [float(t) for t in sys.argv[sys.argv.index('--still') + 1].split(',')] if '--still' in sys.argv else None
F = '/home/claude/ts2/fonts/'
def font(name, size): return ImageFont.truetype(F + name, int(size * S))
LAT = 'catamaran-latin-900-normal.ttf'; LAT8 = 'catamaran-latin-800-normal.ttf'; TAM = 'catamaran-tamil-900-normal.ttf'
EMO = '/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf'
SR = 44100
INK = (22, 22, 26); SKIN = (238, 198, 160); SKIN2 = (214, 170, 130)
SC0, SC1 = 437, 1413                      # the white scene band (like the original's letterboxed frame)

# ----------------------------------------------------------------------------- the dialogue (vidIQ turn timings)
TURNS = [(0, 2.043, 'A', 'Tamil is easy, right?'), (2.043, 2.27, 'A', 'How do you say "egg" in Tamil?'),
         (4.313, 0.899, 'B', 'முட்ட|Mutta'), (5.212, 0.844, 'A', 'Headbutt?'), (6.056, 0.85, 'B', 'முட்ட|Mutta'),
         (6.906, 0.879, 'A', 'Crane?'), (7.785, 0.812, 'B', 'கொக்கு|Kokku'), (8.597, 0.763, 'A', 'Tall?'),
         (9.36, 0.845, 'B', 'நெட்ட|Netta'), (10.205, 0.829, 'A', 'Laid?'), (11.034, 0.765, 'B', 'இட்ட|Itta'),
         (11.799, 0.819, 'A', 'Short?'), (12.618, 0.76, 'B', 'கட்ட|Katta'), (13.378, 0.87, 'A', 'Build?'),
         (14.248, 0.863, 'B', 'கட்ட|Katta'), (15.111, 0.879, 'B', 'Try this'), (15.99, 5.69, 'A', 'SENTENCE')]
REPEAT = {4, 14}                          # same word again: punch in on his face
PAUSE = 1.35                              # the deadpan "......" after turn 0

def load(p, sr=SR):
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(sr), '-f', 's16le', '-'])
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768

dlg = load(DLG)
# timeline: each turn keeps its own audio; the pause goes in after turn 0
EV = []; t = 0.25
for i, (s, d, who, txt) in enumerate(TURNS):
    EV.append(dict(i=i, t=t, src=s, d=d, who=who, txt=txt))
    t += d
    if i == 0: PAUSE_T = (t, t + PAUSE); t += PAUSE
SENT = EV[-1]
# the sentence's phrases: split its audio at the internal pauses
seg = dlg[int(SENT['src'] * SR): int((SENT['src'] + SENT['d']) * SR)]
fr = np.array([np.sqrt(np.mean(seg[k:k + 441] ** 2)) for k in range(0, len(seg) - 441, 441)])
quiet = fr < 0.02; cuts = []; run = 0
for k, q in enumerate(quiet):
    run = run + 1 if q else 0
    if run == 12: cuts.append((k - 6) * 0.01)                 # a 120 ms pause
PH = ['Crane.', 'Tall crane.', 'The tall crane laid an egg.', 'A short egg.']
starts = [0.0] + [c for c in cuts if 0.3 < c < SENT['d'] - 0.3][:3]
while len(starts) < 4: starts.append(starts[-1] + (SENT['d'] - starts[-1]) / 2)
SENT['ph'] = starts
RAP0 = t + 0.25                                              # the finale starts
T = RAP0 + SONGL + 0.6
BPM = 95.703125; BEAT = 60 / BPM

# ----------------------------------------------------------------------------- audio
def lofi(n):
    '''soft original background beat for the Q&A'''
    out = np.zeros(n, np.float32); rng = np.random.default_rng(3); b = 60 / 88; st = b / 4
    tk = np.arange(int(0.3 * SR)) / SR
    kick = np.sin(2 * np.pi * np.cumsum(45 + 60 * np.exp(-tk * 35)) / SR) * np.exp(-tk * 9)
    th = np.arange(int(0.05 * SR)) / SR; hn = rng.standard_normal(len(th)); hat = np.diff(np.diff(hn, prepend=0), prepend=0) * np.exp(-th * 80) * 0.25
    ts_ = np.arange(int(0.18 * SR)) / SR; sn = np.diff(rng.standard_normal(len(ts_)), prepend=0) * np.exp(-ts_ * 25) * 0.35
    bass_notes = [55, 55, 49, 52]
    def add(x, at, g):
        i = int(at * SR); j = min(n, i + len(x))
        if 0 <= i < n: out[i:j] += g * np.asarray(x[:j - i], np.float32)
    t0 = EV[2]['t'] - 0.1; t1 = SENT['t'] - 0.05
    k = 0
    while t0 + k * st < t1:
        at = t0 + k * st; s = k % 16
        if s in (0, 10): add(kick, at, 0.8)
        if s in (4, 12): add(sn, at, 0.6)
        if s % 2 == 0: add(hat, at, 0.5)
        if s in (0, 8):
            f0 = bass_notes[(k // 16) % 4]; tb = np.arange(int(b * 1.8 * SR)) / SR
            add(np.sin(2 * np.pi * f0 * tb) * np.exp(-tb * 1.2) * 0.35, at, 1.0)
        k += 1
    fade = np.ones(n, np.float32); i1 = int(t1 * SR); fl = int(0.25 * SR)
    fade[max(0, i1 - fl):i1] = np.linspace(1, 0, min(fl, i1)); fade[i1:] = 0
    return out * fade

def build_audio():
    n = int((T + 0.3) * SR); vo = np.zeros(n, np.float32)
    for e in EV:
        a = dlg[int(e['src'] * SR): int((e['src'] + e['d']) * SR)]; i = int(e['t'] * SR); vo[i:i + len(a)] += a[:max(0, n - i)]
    song = load(SONG)[int(SONG0 * SR): int((SONG0 + SONGL) * SR)]
    env = np.ones(len(song), np.float32); fo = int(0.5 * SR); env[-fo:] = np.linspace(1, 0, fo); env[:int(0.02 * SR)] = np.linspace(0, 1, int(0.02 * SR))
    mus = np.zeros(n, np.float32); i = int(RAP0 * SR); mus[i:i + len(song)] = (song * env)[:max(0, n - i)]
    full = load(SONG); BARL = 4 * 60 / 95.703125
    loop = full[int(0.12 * SR): int((0.12 + 3 * BARL) * SR)]                       # the song's own 3-bar instrumental intro
    bed = np.tile(loop, int(n / len(loop)) + 2)[:n]
    g = np.zeros(n, np.float32)
    def seg_gain(t0, t1, v, ramp=0.15):
        i0, i1 = int(t0 * SR), int(t1 * SR); g[i0:i1] = v
        r = int(ramp * SR); g[i0:i0 + r] = np.linspace(g[max(0, i0 - 1)], v, len(g[i0:i0 + r]))
    seg_gain(0, EV[2]['t'], 0.22)                                                  # quiet under the opening and the stare
    seg_gain(EV[2]['t'], SENT['t'], 0.5)                                           # full bed from the first Tamil answer
    seg_gain(SENT['t'], RAP0 - 0.05, 0.2)                                          # ducked under the English sentence
    bed = bed * g
    tk = np.arange(int(0.7 * SR)) / SR
    boom = (np.sin(2 * np.pi * np.cumsum(42 + 70 * np.exp(-tk * 18)) / SR) * np.exp(-tk * 4.5)).astype(np.float32)
    bm = np.zeros(n, np.float32)
    for e in EV:
        if e['who'] == 'B' and '|' in e['txt']:
            i = int((e['t'] + 0.02) * SR); bm[i:i + len(boom)] += boom[:max(0, n - i)]
    vpk = np.abs(vo).max() + 1e-6; spk = np.abs(mus).max() + 1e-6; bpk = np.abs(full).max() + 1e-6
    mix = vo / vpk * 0.9 + bed / bpk * 0.85 + 0.55 * bm + mus / spk * 0.85
    with wave.open('/tmp/t2_mix.wav', 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes())
    envv = np.array([np.sqrt(np.mean(vo[int(f / FPS * SR): int((f + 1) / FPS * SR)] ** 2) + 1e-12) for f in range(int(T * FPS) + 2)])
    envs = np.array([np.sqrt(np.mean(mus[int(f / FPS * SR): int((f + 1) / FPS * SR)] ** 2) + 1e-12) for f in range(int(T * FPS) + 2)])
    return envv / max(1e-6, np.percentile(envv[envv > 1e-4], 90)), envs / max(1e-6, np.percentile(envs[envs > 1e-4], 90))

# ----------------------------------------------------------------------------- drawing helpers
def P(v): return v * S
def oval(d, cx, cy, rx, ry, fill, w=7, outline=INK):
    d.ellipse([P(cx - rx), P(cy - ry), P(cx + rx), P(cy + ry)], fill=fill, outline=outline, width=int(w * S))
def line(d, pts, w=8, fill=INK):
    d.line([(P(x), P(y)) for x, y in pts], fill=fill, width=int(w * S), joint='curve')
    for x, y in (pts[0], pts[-1]): d.ellipse([P(x - w / 2), P(y - w / 2), P(x + w / 2), P(y + w / 2)], fill=fill)
def poly(d, pts, fill, w=7): d.polygon([(P(x), P(y)) for x, y in pts], fill=fill, outline=INK, width=int(w * S))
def rrect(d, x0, y0, x1, y1, r, fill, w=7): d.rounded_rectangle([P(x0), P(y0), P(x1), P(y1)], radius=P(r), fill=fill, outline=INK, width=int(w * S))

def mouth_draw(d, x, y, m, smile=False):
    if m > 0.1: oval(d, x, y, 16 + 6 * m, 5 + 18 * m, (120, 30, 40), 5)
    elif smile: d.arc([P(x - 18), P(y - 12), P(x + 18), P(y + 8)], 20, 160, fill=INK, width=P(6))
    else: line(d, [(x - 16, y), (x + 16, y)], 6)

def eyes_deadpan(d, hx, hy, look, blink):
    for ex in (hx - 34, hx + 34):
        if blink > 0.6:
            line(d, [(ex - 20, hy - 4), (ex + 20, hy - 4)], 6)
        else:
            oval(d, ex, hy - 6, 23, 19, 'white', 5)
            oval(d, ex + look, hy - 2, 8, 8, INK, 1)
            lid = 0.5 + 0.5 * blink                                              # half-closed, deadpan
            d.chord([P(ex - 25), P(hy - 30), P(ex + 25), P(hy - 30 + 44 * lid)], 180, 360, fill=SKIN, outline=INK, width=P(5))
        line(d, [(ex - 22, hy - 40), (ex + 20, hy - 40)], 7)

def tamil_guy(d, cx, hy, m, gesture, look, blink, bob=0):
    '''curly hair, moustache, mustard kurta (upper body from the neck down to the hips at hy+400)'''
    y = hy + bob
    poly(d, [(cx - 72, y + 92), (cx + 72, y + 92), (cx + 116, y + 400), (cx - 116, y + 400)], (244, 182, 45))
    line(d, [(cx, y + 96), (cx, y + 180)], 5, (190, 120, 20))
    if gesture > 0.05:                                                          # open palm toward the other guy
        g = min(1, gesture); hx_, hy_ = cx - 150 - 60 * g, y + 250 - 150 * g
        line(d, [(cx - 64, y + 120), (cx - 130, y + 220 - 60 * g), (hx_, hy_)], 13)
        oval(d, hx_ - 6, hy_ - 6, 19, 14, SKIN, 5)
    else:
        line(d, [(cx - 64, y + 120), (cx - 140, y + 240), (cx - 96, y + 300)], 13)
    line(d, [(cx + 64, y + 120), (cx + 140, y + 240), (cx + 96, y + 300)], 13)
    oval(d, cx, y, 98, 104, SKIN)
    for k in range(7):
        a = math.pi * (0.08 + 0.84 * k / 6)
        oval(d, cx - 100 * math.cos(a) * 0.92, y - 62 - 44 * math.sin(a), 32, 28, INK, 1)
    oval(d, cx - 98, y + 6, 14, 24, SKIN, 5); oval(d, cx + 98, y + 6, 14, 24, SKIN, 5)
    eyes_deadpan(d, cx, y, look, blink)
    mouth_draw(d, cx, y + 58, m)
    d.polygon([(P(cx - 46), P(y + 42)), (P(cx - 4), P(y + 32)), (P(cx + 4), P(y + 32)), (P(cx + 46), P(y + 42)),
               (P(cx + 30), P(y + 50)), (P(cx), P(y + 42)), (P(cx - 30), P(y + 50))], fill=INK)

def english_guy(d, cx, hy, m, gesture, look, blink, bob=0, eyes_closed=False):
    '''spiky hair, round glasses, red hoodie'''
    y = hy + bob
    poly(d, [(cx - 80, y + 90), (cx + 80, y + 90), (cx + 122, y + 400), (cx - 122, y + 400)], (214, 58, 52))
    line(d, [(cx - 30, y + 100), (cx - 24, y + 170)], 5, 'white'); line(d, [(cx + 30, y + 100), (cx + 24, y + 170)], 5, 'white')
    rrect(d, cx - 60, y + 250, cx + 60, y + 320, 20, (190, 44, 40), 5)                  # hoodie pocket
    if gesture > 0.05:
        g = min(1, gesture); hx_, hy_ = cx + 150 + 60 * g, y + 250 - 150 * g
        line(d, [(cx + 70, y + 120), (cx + 136, y + 220 - 60 * g), (hx_, hy_)], 15, (214, 58, 52))
        oval(d, hx_ + 6, hy_ - 6, 19, 14, SKIN, 5)
    else:
        line(d, [(cx + 70, y + 120), (cx + 146, y + 240), (cx + 100, y + 300)], 15, (214, 58, 52))
    line(d, [(cx - 70, y + 120), (cx - 146, y + 240), (cx - 100, y + 300)], 15, (214, 58, 52))
    oval(d, cx, y, 96, 100, SKIN)
    for k in range(6):                                                                   # spiky hair
        x0 = cx - 95 + k * 38
        poly(d, [(x0 - 4, y - 50), (x0 + 18, y - 128 - (k % 2) * 16), (x0 + 42, y - 52)], (70, 44, 30), 6)
    d.rectangle([P(cx - 92), P(y - 70), P(cx + 92), P(y - 46)], fill=(70, 44, 30))
    oval(d, cx - 96, y + 8, 14, 24, SKIN, 5); oval(d, cx + 96, y + 8, 14, 24, SKIN, 5)
    for ex in (cx - 36, cx + 36):
        if eyes_closed or blink > 0.6:
            d.arc([P(ex - 18), P(y - 16), P(ex + 18), P(y + 8)], 200, 340, fill=INK, width=P(6))
        else:
            oval(d, ex + look, y - 2, 9, 9, INK, 1)
        oval(d, ex, y - 4, 30, 28, None, 7)                                             # round glasses
        line(d, [(ex - 24, y - 50), (ex + 22, y - 56)], 7)                              # confident raised brows
    line(d, [(cx - 6, y - 4), (cx + 6, y - 4)], 6)
    mouth_draw(d, cx, y + 56, m, smile=True)

def plastic_chair(d, cx, top, seat):
    blue = (38, 112, 206)
    rrect(d, cx - 150, top, cx + 150, top + 250, 30, blue)
    for k in range(3): rrect(d, cx - 110, top + 40 + 60 * k, cx + 110, top + 70 + 60 * k, 12, (28, 86, 166), 4)
    rrect(d, cx - 190, seat, cx + 190, seat + 60, 26, blue)
    for x0, x1 in ((cx - 170, cx - 200), (cx + 170, cx + 200)): line(d, [(x0, seat + 50), (x1, SC1 - 10)], 16, (28, 86, 166))

def beanbag(d, cx, y):
    teal = (40, 160, 150)
    pts = [(cx - 300, y + 150), (cx - 330, y + 40), (cx - 250, y - 120), (cx - 120, y - 190), (cx + 120, y - 190), (cx + 250, y - 120), (cx + 330, y + 40), (cx + 300, y + 150)]
    d.polygon([(P(a), P(b)) for a, b in pts], fill=teal, outline=INK, width=P(7))
    line(d, [(cx - 200, y - 30), (cx - 120, y + 40)], 5, (30, 130, 120)); line(d, [(cx + 210, y - 20), (cx + 140, y + 50)], 5, (30, 130, 120))

def legs_seated(d, cx, y, col, shoe=INK):
    poly(d, [(cx - 112, y), (cx - 6, y), (cx - 20, y + 190), (cx - 100, y + 190)], col, 6)
    poly(d, [(cx + 6, y), (cx + 112, y), (cx + 100, y + 190), (cx + 20, y + 190)], col, 6)
    oval(d, cx - 70, y + 200, 46, 20, shoe, 4); oval(d, cx + 70, y + 200, 46, 20, shoe, 4)

def legs_standing(d, cx, y, col, bob=0):
    line(d, [(cx - 45, y), (cx - 50, y + 170 + bob), (cx - 52, SC1 - 40)], 26, col)
    line(d, [(cx + 45, y), (cx + 52, y + 170 + bob), (cx + 56, SC1 - 40)], 26, col)
    oval(d, cx - 70, SC1 - 32, 42, 18, INK, 3); oval(d, cx + 76, SC1 - 32, 42, 18, INK, 3)

# ----------------------------------------------------------------------------- text
def emoji(txt, size):
    f = ImageFont.truetype(EMO, 109); im = Image.new('RGBA', (140 * len(txt), 140), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((0, 0), txt, font=f, embedded_color=True); im = im.crop(im.getbbox()); r = size * S / im.height
    return im.resize((int(im.width * r), int(size * S)), Image.LANCZOS)
def ctext(d, y, txt, f, fill, cx=W / 2):
    w = d.textlength(txt, font=f); d.text((cx * S - w / 2, y * S), txt, font=f, fill=fill)
def fitfont(d, name, size, txt, maxw=W - 100):
    while size > 28 and d.textlength(txt, font=font(name, size)) > maxw * S: size -= 3
    return font(name, size)
EMO_T = emoji('😏😂', 60); EMO_L = emoji('😂', 80)
VOC = np.load('' + os.path.join(os.path.dirname(os.path.abspath(__file__)), 'vocratio.npy') + '')
RAPL = [('கொக்கு நெட்ட கொக்கு', 'Kokku netta kokku'), ('நெட்ட கொக்கு இட்ட முட்ட', 'Netta kokku itta mutta'), ('கட்ட முட்ட', 'Katta mutta!')]


def crane_draw(d, x, y, neck):
    line(d, [(x - 20, y + 50), (x - 30, y + 170), (x - 10, SC1 - 20)], 8, (70, 70, 76))
    line(d, [(x + 30, y + 50), (x + 40, y + 180), (x + 30, SC1 - 20)], 8, (70, 70, 76))
    d.polygon([(P(x - 150), P(y - 10)), (P(x - 200), P(y + 30)), (P(x - 110), P(y + 40))], fill=INK)
    oval(d, x, y, 130, 66, (250, 250, 252))
    top = (x + 90, y - 40 - neck)
    line(d, [(x + 80, y - 30), (x + 104, y - 30 - neck * 0.5), top], 26, INK)
    line(d, [(x + 80, y - 30), (x + 104, y - 30 - neck * 0.5), top], 15, (250, 250, 252))
    hx, hy = top
    oval(d, hx, hy - 8, 32, 28, (250, 250, 252)); oval(d, hx - 2, hy - 32, 12, 8, (220, 40, 40), 1)
    d.polygon([(P(hx + 26), P(hy - 18)), (P(hx + 120), P(hy - 2)), (P(hx + 26), P(hy + 4))], fill=(240, 190, 40), outline=INK, width=P(4))
    oval(d, hx + 6, hy - 12, 5, 5, INK, 1)
    d.text((P(x - 250), P(y + 60)), 'Kokku', font=font(LAT, 44), fill=(225, 90, 20))

def egg_draw(d, x, y, sx, sy):
    oval(d, x, y - 80 * sy, 62 * sx, 80 * sy, (255, 246, 222), 7)
    oval(d, x - 20 * sx, y - 112 * sy, 12 * sx, 18 * sy, 'white', 1, 'white')
    d.text((P(x - 60), P(y - 80 * sy * 2 - 70)), 'Mutta', font=font(LAT, 44), fill=(225, 90, 20))

# ----------------------------------------------------------------------------- frame
def frame(tm, ENVV, ENVS):
    im = Image.new('RGB', (W * S, H * S), (10, 10, 12)); d = ImageDraw.Draw(im)
    d.rectangle([0, P(SC0), P(W), P(SC1)], fill='white')
    ft = font(LAT, 60); tx = 'Tamil hits different '; wt = d.textlength(tx, font=ft); x0 = (W * S - wt - EMO_T.width) / 2
    d.text((x0, P(340)), tx, font=ft, fill='white'); im.paste(EMO_T, (int(x0 + wt), P(346)), EMO_T)
    ctext(d, 1700, '@TECHVIBE24', font(LAT8, 38), (120, 120, 128))
    fi = min(len(ENVV) - 1, int(tm * FPS)); mv = min(1.2, ENVV[fi] * 1.1); ms = min(1.2, ENVS[fi] * 1.1)
    # which shot?
    cur = None
    for e in EV:
        if e['t'] - 0.05 <= tm: cur = e
    lay = Image.new('RGBA', (W * S, H * S), (0, 0, 0, 0)); L = ImageDraw.Draw(lay)
    cap = None; zoom = 1.0
    blink = 0.0
    if tm >= RAP0:                                                                       # ---- finale: the full song
        st = SONG0 + (tm - RAP0)                                                         # time inside the song
        kb = (st - 0.12) / BEAT; ph = kb % 1; bob = 14 * (1 - abs(2 * ph - 1)); beat_i = int(kb)
        bar = int((tm - RAP0 + 0.05) / (4 * BEAT)); shot = ['wide', 'rapper', 'tamil', 'crane'][(bar // 2) % 4]
        vi = np.searchsorted(VOC[0], st); voc = VOC[1][min(vi, len(VOC[1]) - 1)] > 0.055
        brk = 31.0 <= st < 39.6                                                          # the song's instrumental break
        end = st >= SONG0 + SONGL - 3.2
        if brk or end: shot = 'dance'
        HY = 870; zc = None
        if shot in ('wide', 'rapper', 'tamil', 'dance'):
            if shot != 'dance':
                line(L, [(490, SC1 - 20), (490, HY + 150)], 10, (70, 70, 76)); line(L, [(440, SC1 - 20), (540, SC1 - 20)], 12, (70, 70, 76))
                line(L, [(490, HY + 150), (440, HY + 100)], 10, (70, 70, 76)); oval(L, 428, HY + 86, 18, 24, (90, 90, 98), 5)
            legs_standing(L, 330, HY + 390, (50, 78, 140), 0)
            gA = (1.0 if beat_i % 2 == 0 else 0.2) if shot == 'dance' else 0
            english_guy(L, 330, HY, (ms * 0.9 if voc else 0) if shot != 'dance' else 0.3 * (beat_i % 2), gA, 6, 0, bob, eyes_closed=(shot != 'dance'))
            legs_standing(L, 770, HY + 390, (235, 235, 228), 0)
            gB = (1.0 if beat_i % 2 else 0.2) if shot in ('dance', 'tamil') else 0.6 + 0.4 * math.sin(kb * math.pi)
            tamil_guy(L, 770, HY, 0.25 * (beat_i % 2) if shot == 'dance' else 0, gB, -8, 0, bob * 1.3)
            if shot == 'rapper': zc = (330, HY + 60, 1.45)
            if shot == 'tamil': zc = (770, HY + 60, 1.45)
        else:                                                                            # crane + egg bouncing on the beat
            cy = 1090 - 18 * (1 - abs(2 * ph - 1))
            crane_draw(L, 420, cy, 190)
            sq = 1 - 0.18 * max(0, 1 - ph * 4)
            egg_draw(L, 760, SC1 - 40, 1.25 / sq ** 0.5, 1.25 * sq)
        if zc:
            zx, zy, zf = zc; ox, oy = zx * S, zy * S
            Lz = lay.resize((int(W * S * zf), int(H * S * zf)), Image.BICUBIC)
            lay = Lz.crop((int(ox * zf - W * S / 2), int(oy * zf - 1000 * S), int(ox * zf - W * S / 2) + W * S, int(oy * zf - 1000 * S) + H * S))
            L = ImageDraw.Draw(lay)
        # words on screen
        if brk:
            ctext(d, SC0 + 30, 'Say it 3 times fast', font(LAT, 70), INK); im.paste(EMO_L, (int((W / 2 - 40) * S), P(SC0 + 130)), EMO_L)
        elif end:
            ctext(d, SC0 + 30, 'Comment if you can! 👇'.replace(' 👇', ''), font(LAT, 70), INK); ctext(d, SC0 + 124, 'Tag a friend who can\'t say it', font(LAT8, 48), (225, 90, 20))
        else:
            pulse = 1 + 0.06 * max(0, 1 - ph * 5)
            ft = fitfont(d, TAM, 64 * pulse, RAPL[1][0])
            for i, (ta, tr) in enumerate(RAPL):
                ctext(d, SC0 + 14 + 78 * i, ta, ft, INK if i != 2 else (225, 90, 20))
        ctext(d, SC1 + 26, 'Kokku netta kokku, netta kokku itta mutta, katta mutta!', fitfont(d, LAT, 40, 'Kokku netta kokku, netta kokku itta mutta, katta mutta!', W - 60), (245, 140, 60))
        ctext(d, SC1 + 86, '= The tall crane laid a short egg', font(LAT8, 38), (200, 200, 206))
    else:
        who = cur['who'] if cur else 'A'; e = cur
        in_pause = PAUSE_T[0] <= tm < PAUSE_T[1]
        if in_pause: who = 'B'
        speaking = e is not None and e['t'] <= tm < e['t'] + e['d'] and not in_pause
        gest = 0.0
        if speaking: gest = min(1, (tm - e['t']) / 0.18)
        if who == 'A':
            beanbag(L, 540, 1250)
            legs_seated(L, 540, 1170, (50, 78, 140))
            english_guy(L, 540, 800, mv if speaking else 0, gest * (1 if e and e['i'] in (0, 1, 16) else 0.7), 10, 0)
        else:
            plastic_chair(L, 540, 770, 1150)
            legs_seated(L, 540, 1180, (235, 235, 228), (110, 70, 40))
            if in_pause:                                                                  # slow deadpan blink
                u = (tm - PAUSE_T[0]) / PAUSE; blink = max(0, 1 - abs(u - 0.55) / 0.2) if 0.35 < u < 0.75 else 0
            tamil_guy(L, 540, 800, mv if speaking else 0, gest if (e and e['txt'] != 'Try this') else gest * 0.6, -10, blink)
            if e and e['i'] in REPEAT and speaking: zoom = 1.0 + 0.16 * min(1, (tm - e['t']) / 0.12)
        # caption
        if in_pause: cap = ('......', None)
        elif e:
            if e['txt'] == 'SENTENCE':
                k = max((i for i, s in enumerate(e['ph']) if tm - e['t'] >= s - 0.02), default=0)
                cap = (PH[k], None)
            elif '|' in e['txt']: cap = tuple(e['txt'].split('|'))
            else: cap = (e['txt'], None)
    if zoom > 1.0:                                                                        # punch in on his face
        cx, cy = 540 * S, 800 * S
        lay = lay.resize((int(W * S * zoom), int(H * S * zoom)), Image.BICUBIC)
        lay = lay.crop((int(cx * zoom - cx), int(cy * zoom - cy), int(cx * zoom - cx) + W * S, int(cy * zoom - cy) + H * S))
    band = lay.crop((0, P(SC0), P(W), P(SC1)))
    im.paste(band, (0, P(SC0)), band); d = ImageDraw.Draw(im)
    if cap:
        a, b = cap
        if b is None:
            ctext(d, SC0 + 34, a, fitfont(d, LAT, 64, a), INK)
        else:
            ctext(d, SC0 + 22, a, font(TAM, 84), INK); ctext(d, SC0 + 140, b, font(LAT8, 46), (120, 120, 128))
    return im.resize((W, H), Image.LANCZOS)

ENVV_G = ENVS_G = None
def job(f): return frame(f / FPS, ENVV_G, ENVS_G).tobytes()

if __name__ == '__main__':
    ENVV, ENVS = build_audio(); ENVV_G, ENVS_G = ENVV, ENVS
    print('T', round(T, 2), 'finale', round(RAP0, 2), 'pause', [round(x, 2) for x in PAUSE_T], 'phrases', [round(x, 2) for x in SENT['ph']])
    print([(round(e['t'], 2), e['txt'][:14]) for e in EV])
    if STILLS:
        for t_ in STILLS: frame(t_, ENVV, ENVS).save(f'/tmp/t2_still_{t_:05.2f}.jpg', quality=88)
        sys.exit()
    # loudness: compress, lift to about -14 LUFS, true-peak limit
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '/tmp/t2_mix.wav', '-af',
                    'acompressor=threshold=0.25:ratio=3:attack=5:release=80,volume=9dB,aresample=192000,alimiter=limit=0.84:level=false:attack=2:release=40,aresample=48000',
                    '-ac', '2', '-c:a', 'aac', '-b:a', '192k', '/tmp/t2_audio.m4a'], check=True)
    from multiprocessing import Pool
    N = int(T * FPS)
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-i', '/tmp/t2_audio.m4a', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p',
                           '-c:a', 'copy', '-shortest', '-movflags', '+faststart', OUT + '.tmp.mp4'], stdin=subprocess.PIPE)
    with Pool(8) as pool:
        for b in pool.imap(job, range(N), chunksize=4): ff.stdin.write(b)
    ff.stdin.close(); ff.wait()
    if ff.returncode == 0: os.replace(OUT + '.tmp.mp4', OUT)
    print('done', OUT, N)
