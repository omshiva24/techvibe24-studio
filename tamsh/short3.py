'''Tamil hits different v3 (1080x1920, 30 fps): deadpan two-shot dialogue, then the full rap song in one wide shot.
python short3.py DIALOGUE.mp3 SONG.mp3 SONG_START SONG_LEN OUT.mp4 [--still t1,t2,...]'''
import math, os, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H, FPS, S = 1080, 1920, 30, 2
DLG, SONG, SONG0, SONGL, OUT = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
STILLS = [float(t) for t in sys.argv[sys.argv.index('--still') + 1].split(',')] if '--still' in sys.argv else None
FD = os.path.join(HERE, 'fonts') + '/'
def font(name, size): return ImageFont.truetype(FD + name, int(size * S))
CAP = 'comic-neue-latin-700-normal.ttf'; TAM = 'catamaran-tamil-800-normal.ttf'; TAMB = 'catamaran-tamil-900-normal.ttf'
EMO = '/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf'
SR = 44100
SC0, SC1 = 437, 1413
# muted, calm palette
INK = (34, 34, 38); PAPER = (255, 255, 255)
E_SKIN = (238, 208, 180); E_HAIR = (64, 46, 36); E_TOP = (170, 84, 74); E_TOP2 = (146, 68, 60); E_PANTS = (74, 88, 118); BAG = (140, 166, 146); BAG2 = (118, 144, 124)
T_SKIN = (196, 148, 110); T_SHIRT = (212, 172, 92); T_SHIRT2 = (184, 144, 66); T_VESHTI = (240, 236, 224); CHAIR = (96, 130, 178); CHAIR2 = (74, 104, 150)
ACC = (214, 98, 40)

# ----------------------------------------------------------------------------- dialogue timings (from vidIQ)
TURNS = [(0, 2.043, 'A', 'Tamil is easy right?'), (2.043, 2.27, 'A', 'How do you say "egg" in Tamil?'),
         (4.313, 0.899, 'B', 'முட்ட|Mutta'), (5.212, 0.844, 'A', 'Headbutt?'), (6.056, 0.85, 'B', 'முட்ட|Mutta'),
         (6.906, 0.879, 'A', 'Crane?'), (7.785, 0.812, 'B', 'கொக்கு|Kokku'), (8.597, 0.763, 'A', 'Tall?'),
         (9.36, 0.845, 'B', 'நெட்ட|Netta'), (10.205, 0.829, 'A', 'Laid?'), (11.034, 0.765, 'B', 'இட்ட|Itta'),
         (11.799, 0.819, 'A', 'Short?'), (12.618, 0.76, 'B', 'கட்ட|Katta'), (13.378, 0.87, 'A', 'Build?'),
         (14.248, 0.863, 'B', 'கட்ட|Katta'), (15.111, 0.879, 'B', 'Try this'), (15.99, 5.69, 'A', 'SENTENCE')]
PAUSE = 1.6

def load(p, sr=SR):
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(sr), '-f', 's16le', '-'])
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768
dlg = load(DLG)
EV = []; t = 0.3
for i, (s, d, who, txt) in enumerate(TURNS):
    EV.append(dict(i=i, t=t, src=s, d=d, who=who, txt=txt)); t += d
    if i == 0: PAUSE_T = (t, t + PAUSE); t += PAUSE
SENT = EV[-1]
seg = dlg[int(SENT['src'] * SR): int((SENT['src'] + SENT['d']) * SR)]
fr = np.array([np.sqrt(np.mean(seg[k:k + 441] ** 2)) for k in range(0, len(seg) - 441, 441)])
cuts = []; run = 0
for k, q in enumerate(fr < 0.02):
    run = run + 1 if q else 0
    if run == 12: cuts.append((k - 6) * 0.01)
PH = ['Crane.', 'Tall crane.', 'The tall crane laid an egg.', 'A short egg.']
st_ = [0.0] + [c for c in cuts if 0.3 < c < SENT['d'] - 0.3][:3]
while len(st_) < 4: st_.append(st_[-1] + (SENT['d'] - st_[-1]) / 2)
SENT['ph'] = st_
RAP0 = t + 0.25
T = RAP0 + SONGL + 0.5
BPM = 95.703125; BEAT = 60 / BPM; BAR = 4 * BEAT
VOC = np.load(os.path.join(HERE, 'vocratio.npy'))

# ----------------------------------------------------------------------------- audio
def build_audio():
    n = int((T + 0.3) * SR); vo = np.zeros(n, np.float32)
    for e in EV:
        a = dlg[int(e['src'] * SR): int((e['src'] + e['d']) * SR)]; i = int(e['t'] * SR); vo[i:i + len(a)] += a[:max(0, n - i)]
    full = load(SONG)
    song = full[int(SONG0 * SR): int((SONG0 + SONGL) * SR)].copy()
    fo = int(0.6 * SR); song[-fo:] *= np.linspace(1, 0, fo)
    mus = np.zeros(n, np.float32); i = int(RAP0 * SR); mus[i:i + len(song)] = song[:max(0, n - i)]
    loop = full[int(0.12 * SR): int((0.12 + 3 * BAR) * SR)]
    bed = np.tile(loop, int(n / len(loop)) + 2)[:n]
    g = np.zeros(n, np.float32)
    def seg_gain(t0, t1, v, ramp=0.15):
        i0, i1 = int(t0 * SR), int(t1 * SR); prev = g[max(0, i0 - 1)]; g[i0:i1] = v
        r = min(int(ramp * SR), i1 - i0); g[i0:i0 + r] = np.linspace(prev, v, r)
    seg_gain(0, EV[2]['t'], 0.2); seg_gain(EV[2]['t'], SENT['t'], 0.5); seg_gain(SENT['t'], RAP0 - 0.03, 0.18)
    bed *= g
    tk = np.arange(int(0.7 * SR)) / SR
    boom = (np.sin(2 * np.pi * np.cumsum(42 + 70 * np.exp(-tk * 18)) / SR) * np.exp(-tk * 4.5)).astype(np.float32)
    bm = np.zeros(n, np.float32)
    for e in EV:
        if e['who'] == 'B' and '|' in e['txt']:
            i = int((e['t'] + 0.02) * SR); bm[i:i + len(boom)] += boom[:max(0, n - i)]
    vpk = np.abs(vo).max() + 1e-6; fpk = np.abs(full).max() + 1e-6
    mix = vo / vpk * 0.9 + bed / fpk * 0.85 + 0.55 * bm + mus / fpk * 0.85
    with wave.open('/tmp/t3_mix.wav', 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes())
    envv = np.array([np.sqrt(np.mean(vo[int(f / FPS * SR): int((f + 1) / FPS * SR)] ** 2) + 1e-12) for f in range(int(T * FPS) + 2)])
    envs = np.array([np.sqrt(np.mean(mus[int(f / FPS * SR): int((f + 1) / FPS * SR)] ** 2) + 1e-12) for f in range(int(T * FPS) + 2)])
    nv = lambda e: e / max(1e-6, np.percentile(e[e > 1e-4], 90))
    return nv(envv), nv(envs)

# ----------------------------------------------------------------------------- drawing primitives
def P(v): return int(round(v * S))
def oval(d, cx, cy, rx, ry, fill, w=6, outline=INK):
    d.ellipse([P(cx - rx), P(cy - ry), P(cx + rx), P(cy + ry)], fill=fill, outline=outline if w else None, width=P(w) if w else 0)
def line(d, pts, w=7, fill=INK):
    d.line([(P(x), P(y)) for x, y in pts], fill=fill, width=P(w), joint='curve')
    for x, y in (pts[0], pts[-1]): d.ellipse([P(x - w / 2), P(y - w / 2), P(x + w / 2), P(y + w / 2)], fill=fill)
def poly(d, pts, fill, w=6): d.polygon([(P(x), P(y)) for x, y in pts], fill=fill, outline=INK, width=P(w))
def curve(a, b, c, n=14):
    return [((1 - u) ** 2 * a[0] + 2 * (1 - u) * u * b[0] + u * u * c[0], (1 - u) ** 2 * a[1] + 2 * (1 - u) * u * b[1] + u * u * c[1]) for u in np.linspace(0, 1, n)]

def mouth(d, x, y, m):
    if m < 0.12:
        line(d, [(x - 14, y), (x + 14, y + 1)], 5)
    else:
        rx, ry = 13 + 5 * m, 4 + 15 * min(1, m)
        oval(d, x, y, rx, ry, (110, 36, 44), 5)
        if ry > 9: d.rectangle([P(x - rx * 0.7), P(y - ry + 3), P(x + rx * 0.7), P(y - ry + 8)], fill='white')

def blink_at(tm, seed):
    '''natural blinks: short closes every ~3 s'''
    ph = (tm * 0.33 + seed) % 1.0
    return 1.0 if ph < 0.045 else 0.0

# ----------------------------------------------------------------------------- characters (own designs)
def tamil_guy(d, cx, hy, m, face, gest, blink, bob=0, arms='rest', wob=0.0):
    '''curly hair + moustache, ochre shirt. face = -1 looks left, +1 right. gest 0..1 raises the near hand'''
    y = hy + bob; f = face
    # torso (slightly turned)
    poly(d, [(cx - 70 + 8 * f, y + 94), (cx + 70 + 8 * f, y + 94), (cx + 112, y + 400), (cx - 112, y + 400)], T_SHIRT)
    line(d, [(cx + 6 * f, y + 98), (cx + 2 * f, y + 190)], 4, T_SHIRT2)
    for k in range(3): oval(d, cx + 2 * f, y + 124 + 26 * k, 3, 3, T_SHIRT2, 0)
    near = -1 if f < 0 else 1                                        # the hand on the side he faces
    def arm(side, up, wav=0.0):
        sx = cx + side * 66 + 6 * f; sy = y + 120
        if arms == 'wave':
            pts = [(sx + side * k * 26, sy + 40 + 14 * math.sin(k * 1.3 + wav)) for k in range(7)]
            line(d, pts, 8); return
        if up > 0.05:
            hx = sx + side * (70 + 70 * up); hy2 = sy + 150 - 150 * up + 8 * math.sin(wob)
            line(d, curve((sx, sy), (sx + side * 40, sy + 110), (hx, hy2)), 11)
            oval(d, hx + side * 6, hy2 - 4, 18, 11, T_SKIN, 5)
        else:
            line(d, curve((sx, sy), (sx + side * 70, sy + 110), (sx + side * 36, sy + 190)), 11)
    arm(near, gest); arm(-near, 0 if arms != 'up' else 0.9)
    # head (three-quarter: features shift toward the face direction)
    oval(d, cx, y, 98, 104, T_SKIN)
    for k in range(7):
        a = math.pi * (0.08 + 0.84 * k / 6)
        oval(d, cx - 100 * math.cos(a) * 0.92 - 6 * f, y - 62 - 44 * math.sin(a), 32, 28, INK, 0)
    oval(d, cx - 96 * f, y + 8, 13, 22, T_SKIN, 5)                  # far-side ear
    fx = cx + 16 * f
    for ex in (fx - 32, fx + 32):
        if blink > 0.5:
            line(d, [(ex - 18, y - 4), (ex + 18, y - 2)], 5)
        else:
            oval(d, ex, y - 6, 21, 17, 'white', 5)
            oval(d, ex + 8 * f, y - 2, 7, 7, INK, 0)
            d.chord([P(ex - 23), P(y - 28), P(ex + 23), P(y - 28 + 38)], 180, 360, fill=T_SKIN, outline=INK, width=P(5))   # heavy lids
        line(d, [(ex - 20, y - 36), (ex + 18, y - 37)], 6)
    line(d, [(fx + 4 * f, y + 4), (fx + 14 * f, y + 24), (fx, y + 26)], 4, (150, 100, 70))
    mouth(d, fx, y + 60, m)
    d.polygon([(P(fx - 44), P(y + 42)), (P(fx - 4), P(y + 33)), (P(fx + 4), P(y + 33)), (P(fx + 44), P(y + 42)),
               (P(fx + 28), P(y + 50)), (P(fx), P(y + 43)), (P(fx - 28), P(y + 50))], fill=INK)

def english_guy(d, cx, hy, m, face, gest, blink, bob=0, arms='rest', wob=0.0, closed=False):
    '''spiky brown hair, round glasses, brick-red sweater'''
    y = hy + bob; f = face
    poly(d, [(cx - 78 + 8 * f, y + 92), (cx + 78 + 8 * f, y + 92), (cx + 118, y + 400), (cx - 118, y + 400)], E_TOP)
    d.rectangle([P(cx - 118), P(y + 372), P(cx + 118), P(y + 400)], fill=E_TOP2)
    line(d, curve((cx - 40 + 8 * f, y + 94), (cx + 8 * f, y + 130), (cx + 40 + 8 * f, y + 94)), 5)
    near = 1 if f > 0 else -1
    def arm(side, up, wav=0.0):
        sx = cx + side * 72 + 6 * f; sy = y + 120
        if arms == 'wave':
            pts = [(sx + side * k * 26, sy + 40 + 16 * math.sin(k * 1.2 + wav * side)) for k in range(7)]
            line(d, pts, 12, E_TOP); line(d, pts[-1:] + [(pts[-1][0] + side * 14, pts[-1][1])], 10, E_SKIN); return
        if up > 0.05:
            hx = sx + side * (70 + 70 * up); hy2 = sy + 150 - 150 * up + 8 * math.sin(wob)
            line(d, curve((sx, sy), (sx + side * 40, sy + 110), (hx, hy2)), 15, E_TOP)
            oval(d, hx + side * 6, hy2 - 4, 18, 11, E_SKIN, 5)
        else:
            line(d, curve((sx, sy), (sx + side * 70, sy + 110), (sx + side * 36, sy + 190)), 15, E_TOP)
            oval(d, sx + side * 36, sy + 196, 14, 12, E_SKIN, 5)
    arm(near, gest, wob); arm(-near, 0, wob)
    oval(d, cx, y, 96, 100, E_SKIN)
    d.chord([P(cx - 92), P(y - 100), P(cx + 92), P(y + 20)], 180, 360, fill=E_HAIR)                       # hair cap under the spikes
    for k in range(6):
        x0 = cx - 96 + k * 36 - 8 * f
        poly(d, [(x0 - 4, y - 48), (x0 + 18, y - 122 - (k % 2) * 14), (x0 + 40, y - 50)], E_HAIR, 5)
    d.rectangle([P(cx - 90), P(y - 68), P(cx + 90), P(y - 50)], fill=E_HAIR)
    oval(d, cx - 94 * f, y + 8, 13, 22, E_SKIN, 5)
    fx = cx + 16 * f
    for ex in (fx - 34, fx + 34):
        if closed or blink > 0.5:
            d.arc([P(ex - 16), P(y - 14), P(ex + 16), P(y + 8)], 200, 340, fill=INK, width=P(5))
        else:
            oval(d, ex + 8 * f, y - 2, 8, 8, INK, 0)
            d.chord([P(ex - 26), P(y - 30), P(ex + 26), P(y - 30 + 30)], 180, 360, fill=E_SKIN, outline=None)   # lazy lids
        oval(d, ex, y - 4, 28, 26, None, 6)
        line(d, [(ex - 20, y - 36), (ex + 18, y - 40)], 6)
    line(d, [(fx - 6, y - 4), (fx + 6, y - 4)], 5)
    line(d, [(fx + 6 * f, y + 8), (fx + 16 * f, y + 28), (fx + 2 * f, y + 30)], 4, (190, 140, 110))
    mouth(d, fx + 4 * f, y + 56, m)

def seated_legs(d, cx, y, face, col, shoe=INK, floor=SC1 - 18):
    f = face
    for side in (-1, 1):
        hx = cx + side * 52; kx = hx + 70 * f + side * 6
        poly(d, [(hx - 46, y), (hx + 46, y), (kx + 44, y + 70), (kx - 44, y + 70)], col, 5)
        poly(d, [(kx - 40, y + 60), (kx + 40, y + 60), (kx + 30 + 10 * f, floor - 12), (kx - 30 + 10 * f, floor - 12)], col, 5)
        oval(d, kx + 14 * f, floor - 8, 40, 14, shoe, 4)

def beanbag(d, cx, y, face):
    f = face; pts = []
    for k in range(120):
        t = 2 * math.pi * k / 120; c, sn = math.cos(t), math.sin(t)
        yy = y + 60 + 105 * sn
        if sn < 0: yy -= 170 * math.exp(-((c + 0.18 * f) ** 2) / 0.22) * (-sn) ** 0.8     # the back hump
        pts.append((cx + 330 * c, yy))
    d.polygon([(P(a_), P(b_)) for a_, b_ in pts], fill=BAG, outline=INK, width=P(6))
    d.arc([P(cx - 190), P(y + 30), P(cx + 190), P(y + 140)], 20, 160, fill=BAG2, width=P(4))

def plastic_chair(d, cx, top, seat, face):
    '''the classic blue plastic chair, turned three-quarter toward face'''
    f = face; back = cx - f * 60
    poly(d, [(back - 150, top + 20 * f), (back + 150, top - 20 * f), (back + 150, top + 250 - 20 * f), (back - 150, top + 250 + 20 * f)], CHAIR)
    for k in range(3):
        yk = top + 50 + 62 * k
        poly(d, [(back - 110, yk + 14 * f), (back + 110, yk - 14 * f), (back + 110, yk + 26 - 14 * f), (back - 110, yk + 26 + 14 * f)], CHAIR2, 3)
    poly(d, [(cx - 200, seat + 10 * f), (cx + 200, seat - 10 * f), (cx + 190, seat + 56 - 10 * f), (cx - 190, seat + 56 + 10 * f)], CHAIR)
    for x0, x1 in ((cx - 176, cx - 204), (cx + 176, cx + 204), (cx - 110, cx - 120), (cx + 110, cx + 120)):
        line(d, [(x0, seat + 50), (x1, SC1 - 8)], 14, CHAIR2)

def standing_legs(d, cx, y, col, floor, knee=0.0, shoe=INK):
    for side in (-1, 1):
        hx = cx + side * 44; kx = hx + side * 30 * knee; ky = y + (floor - y) * 0.5 + 10 * knee
        line(d, [(hx, y), (kx, ky), (hx + side * 6, floor - 14)], 24, col)
        oval(d, hx + side * 22, floor - 8, 40, 15, shoe, 3)

# ----------------------------------------------------------------------------- text
def emoji(txt, size):
    f = ImageFont.truetype(EMO, 109); im = Image.new('RGBA', (140 * len(txt), 140), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((0, 0), txt, font=f, embedded_color=True); im = im.crop(im.getbbox()); r = size * S / im.height
    return im.resize((int(im.width * r), int(size * S)), Image.LANCZOS)
def ctext(d, y, txt, f, fill, cx=W / 2):
    w = d.textlength(txt, font=f); d.text((cx * S - w / 2, y * S), txt, font=f, fill=fill)
def fitfont(d, name, size, txt, maxw=W - 110):
    while size > 26 and d.textlength(txt, font=font(name, size)) > maxw * S: size -= 2
    return font(name, size)
EMO_T = emoji('😏😂', 52); EMO_L = emoji('😂', 64)
RAPL = ['கொக்கு நெட்ட கொக்கு', 'நெட்ட கொக்கு இட்ட முட்ட', 'கட்ட முட்ட']

# ----------------------------------------------------------------------------- frame
def frame(tm, ENVV, ENVS):
    im = Image.new('RGB', (W * S, H * S), (10, 10, 12)); d = ImageDraw.Draw(im)
    d.rectangle([0, P(SC0), P(W), P(SC1)], fill=PAPER)
    ft = font(CAP, 50); tx = 'Tamil hits different '; wt = d.textlength(tx, font=ft); x0 = (W * S - wt - EMO_T.width) / 2
    d.text((x0, P(362)), tx, font=ft, fill='white'); im.paste(EMO_T, (int(x0 + wt), P(366)), EMO_T)
    fi = min(len(ENVV) - 1, int(tm * FPS)); mv = min(1.2, ENVV[fi] * 1.15); ms = min(1.2, ENVS[fi] * 1.1)
    lay = Image.new('RGBA', (W * S, H * S), (0, 0, 0, 0)); L = ImageDraw.Draw(lay)
    cap = None; zoom, zc = 1.0, (540, 900); tint = 0.0
    if tm >= RAP0:                                                          # ---- the full song, one wide shot
        st = SONG0 + (tm - RAP0); kb = (st - 0.12) / BEAT; ph = kb % 1; bi = int(kb)
        groove = 1 - abs(2 * ph - 1)                                        # 0..1 per beat
        vi = min(np.searchsorted(VOC[0], st), len(VOC[1]) - 1); voc = VOC[1][vi] > 0.055
        brk = 31.0 <= st < 39.6; end = tm >= RAP0 + SONGL - 3.4
        floor = 1170
        # mic stand
        line(L, [(392, floor - 6), (392, 720)], 9, (86, 86, 92)); line(L, [(342, floor - 4), (442, floor - 4)], 11, (86, 86, 92))
        line(L, [(392, 720), (346, 676)], 9, (86, 86, 92)); oval(L, 336, 656, 17, 24, (120, 120, 128), 5)
        standing_legs(L, 250, 950, E_PANTS, floor)
        english_guy(L, 250, 600, (ms * 0.95 if voc else 0.0) if not (brk or end) else 0.0, 1, 0, 0, bob=6 * groove,
                    arms='wave', wob=kb * math.pi, closed=not (brk or end))
        standing_legs(L, 830, 950 + 26 * groove, T_VESHTI, floor, knee=0.6 + 0.4 * groove)
        pose = (bi // 8) % 3
        tamil_guy(L, 830, 600 + 26 * groove, 0.0, -1, 0.85 if pose != 2 else 0.0, blink_at(tm, 0.3), 0,
                  arms='up' if pose == 1 else ('wave' if pose == 2 else 'rest'), wob=kb * math.pi)
        # the beat flash (strong hit on each bar's downbeat)
        barph = ((st - 0.12) / BAR) % 1
        if not (brk or end): tint = max(0.0, 1 - barph * BAR / 0.28) * 0.55
        zoom = 0.8 * (1.0 + 0.035 * (((st - 0.12) / (4 * BAR)) % 1)); zc = (540, floor)
        # text
        if brk:
            ctext(d, SC0 + 26, 'Say it 3 times fast', font(CAP, 62), INK); im.paste(EMO_L, (P(W / 2 - 32), P(SC0 + 100)), EMO_L)
        elif end:
            ctext(d, SC0 + 26, 'Comment if you can!', font(CAP, 62), INK); ctext(d, SC0 + 104, "Tag a friend who can't say it", font(CAP, 42), ACC)
        base = floor + 22
        fl = fitfont(d, TAM, 52, RAPL[1])
        for i, l in enumerate(RAPL):
            ctext(d, base + 58 * i, l, fl, INK if i < 2 else ACC)
        ctext(d, SC1 + 22, 'Kokku netta kokku, netta kokku itta mutta, katta mutta!', fitfont(d, CAP, 38, 'Kokku netta kokku, netta kokku itta mutta, katta mutta!', W - 60), (240, 150, 80))
        ctext(d, SC1 + 74, '= The tall crane laid a short egg', font(CAP, 34), (190, 190, 196))
    else:
        cur = None
        for e in EV:
            if e['t'] - 0.04 <= tm: cur = e
        e = cur; who = e['who'] if e else 'A'
        in_pause = PAUSE_T[0] <= tm < PAUSE_T[1]
        if in_pause: who = 'B'
        speaking = e is not None and e['t'] <= tm < e['t'] + e['d'] and not in_pause
        since = tm - e['t'] if e else 0
        gest = min(1, since / 0.22) * (1 - max(0, (since - e['d'] + 0.15) / 0.3)) if speaking else 0.0
        gest = max(0.0, gest)
        breath = 3 * math.sin(tm * 2 * math.pi / 3.3)
        nod = -5 * mv if speaking else 0
        if who == 'A':
            beanbag(L, 520, 1240, 1)
            seated_legs(L, 520, 1160, 1, E_PANTS)
            english_guy(L, 520, 790, mv if speaking else 0, 1, gest * 0.8, blink_at(tm, 0.0), bob=breath + nod, wob=tm * 9)
        else:
            plastic_chair(L, 560, 760, 1140, -1)
            seated_legs(L, 560, 1170, -1, T_VESHTI, (110, 70, 40))
            bl = blink_at(tm, 0.55)
            if in_pause:                                                      # the long deadpan blink
                u = (tm - PAUSE_T[0]) / PAUSE; bl = 1.0 if 0.45 < u < 0.7 else 0.0
            g2 = gest * (0.9 if (e and e['txt'] != 'Try this') else 0.55)
            tamil_guy(L, 560, 790, mv if speaking else 0, -1, g2, bl, bob=breath + nod, wob=tm * 9)
            if e and e['i'] in (4, 14) and speaking:                          # same word again: punch in
                zoom = 1.0 + 0.17 * min(1, since / 0.12); zc = (560, 800)
        if in_pause: cap = ('......', None)
        elif e:
            if e['txt'] == 'SENTENCE':
                k = max((i for i, s in enumerate(e['ph']) if tm - e['t'] >= s - 0.02), default=0); cap = (PH[k], None)
            elif '|' in e['txt']: cap = tuple(e['txt'].split('|'))
            else: cap = (e['txt'], None)
    if abs(zoom - 1.0) > 1e-3:
        cx, cy = zc[0] * S, zc[1] * S
        big = lay.resize((int(W * S * zoom), int(H * S * zoom)), Image.BICUBIC)
        lay = Image.new('RGBA', (W * S, H * S), (0, 0, 0, 0)); lay.paste(big, (int(cx - cx * zoom), int(cy - cy * zoom)), big)
    band = lay.crop((0, P(SC0), P(W), P(SC1)))
    im.paste(band, (0, P(SC0)), band); d = ImageDraw.Draw(im)
    if cap:
        a, b = cap
        if b is None: ctext(d, SC0 + 26, a, fitfont(d, CAP, 58, a), INK)
        else:
            ctext(d, SC0 + 14, a, font(TAMB, 80), INK); ctext(d, SC0 + 124, b, font(CAP, 40), (128, 128, 134))
    if tint > 0.01:                                                           # beat flash over the scene
        ov = Image.new('RGB', (P(W), P(SC1 - SC0)), (120, 70, 90))
        box = (0, P(SC0), P(W), P(SC1)); sc = im.crop(box)
        im.paste(Image.blend(sc, Image.composite(ov, ov, Image.new('L', ov.size, 255)), tint * 0.55), box)
    out = im.resize((W, H), Image.LANCZOS)
    dd = ImageDraw.Draw(out); f_ = ImageFont.truetype(FD + CAP, 34)
    w_ = dd.textlength('@TECHVIBE24', font=f_); dd.text(((W - w_) / 2, 1660), '@TECHVIBE24', font=f_, fill=(110, 110, 118))
    return out

ENVV_G = ENVS_G = None
def job(f): return frame(f / FPS, ENVV_G, ENVS_G).tobytes()

if __name__ == '__main__':
    ENVV, ENVS = build_audio(); ENVV_G, ENVS_G = ENVV, ENVS
    print('T', round(T, 2), 'finale', round(RAP0, 2), 'pause', [round(x, 2) for x in PAUSE_T], 'phrases', [round(x, 2) for x in SENT['ph']])
    if STILLS:
        for t_ in STILLS: frame(t_, ENVV, ENVS).save(f'/tmp/t3_still_{t_:06.2f}.jpg', quality=90)
        sys.exit()
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '/tmp/t3_mix.wav', '-af',
                    'acompressor=threshold=0.25:ratio=3:attack=5:release=80,volume=7dB,aresample=192000,alimiter=limit=0.84:level=false:attack=2:release=40,aresample=48000',
                    '-ac', '2', '-c:a', 'aac', '-b:a', '192k', '/tmp/t3_audio.m4a'], check=True)
    from multiprocessing import Pool
    N = int(T * FPS)
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-i', '/tmp/t3_audio.m4a', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p',
                           '-c:a', 'copy', '-shortest', '-movflags', '+faststart', OUT + '.tmp.mp4'], stdin=subprocess.PIPE)
    with Pool(8) as pool:
        for b in pool.imap(job, range(N), chunksize=4): ff.stdin.write(b)
    ff.stdin.close(); ff.wait()
    if ff.returncode == 0: os.replace(OUT + '.tmp.mp4', OUT)
    print('done', OUT, N)
