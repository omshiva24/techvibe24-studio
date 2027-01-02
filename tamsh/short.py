'''Tamil hits different: English -> Tamil tongue-twister Short (1080x1920, 30 fps).
python short.py VOICEDIR OUT.mp4 [--still t1,t2,...]'''
import json, math, os, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS, S = 1080, 1920, 30, 2          # S = supersampling for smooth lines
SC = 1.22                                  # characters drawn bigger than their coordinates
VD = sys.argv[1]; OUT = sys.argv[2]
STILLS = [float(t) for t in sys.argv[sys.argv.index('--still') + 1].split(',')] if '--still' in sys.argv else None
F = '/home/claude/ts1/fonts/'
def font(name, size): return ImageFont.truetype(F + name, size * S)
LAT = 'catamaran-latin-900-normal.ttf'; LAT8 = 'catamaran-latin-800-normal.ttf'
TAM = 'catamaran-tamil-900-normal.ttf'
EMO = '/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf'
SR = 44100

# ----------------------------------------------------------------------------- audio: voice lines + timeline
def dur(p):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]))
def load(p):
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'])
    a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    nz = np.where(np.abs(a) > 0.01)[0]                       # trim the TTS leading/trailing silence
    return a[max(0, nz[0] - 800): nz[-1] + 2400] if len(nz) else a
V = {k: load(f'{VD}/{k}.mp3') for k in ['q0', 'q1', 'a1', 'q2', 'a2', 'q3', 'a3', 'q4', 'a4', 'q5', 'a5', 's1', 'r1', 'r2', 'r3', 'r4', 'e1']}
D = {k: len(a) / SR for k, a in V.items()}

BPM = 108; BEAT = 60 / BPM; BAR = 4 * BEAT
EV = []          # (start, key, kind) kind: q / a / s / r / e
t = 0.35
def put(k, kind, gap):
    global t
    EV.append((t, k, kind)); t += D[k] + gap
put('q0', 'q', 0.25)
THINK = (t, t + 1.1); t += 1.3
put('q1', 'q', 0.35)
for q, a in [('a1', None), ('q2', 'a2'), ('q3', 'a3'), ('q4', 'a4'), ('q5', 'a5')]:
    if q == 'a1': put('a1', 'a', 0.45); continue
    put(q, 'q', 0.25); put(a, 'a', 0.45)
RHYME = (t, t + 1.6); t += 1.7                      # the "-tta" reveal
put('s1', 's', 0.3)
RAP0 = t                                            # beat starts: 1 bar intro, then the lines on bars
RAPL = [('r1', RAP0 + BAR / 2), ('r2', RAP0 + 1.5 * BAR), ('r3', RAP0 + 2.5 * BAR), ('r4', RAP0 + 3.5 * BAR)]
for k, s in RAPL: EV.append((s, k, 'r'))
RAP1 = RAP0 + 3.5 * BAR + max(BAR * 1.5, D['r4'] + 0.4)
EV.append((RAP1 + 0.2, 'e1', 'e'))
T = RAP1 + 0.2 + D['e1'] + 1.4
EV.sort()

# beat (original, made here): boom-bap at 100 BPM
def beat_track(n):
    out = np.zeros(n, np.float32); step = BEAT / 4
    tk = np.arange(int(0.4 * SR)) / SR
    kick = (np.sin(2 * np.pi * np.cumsum(50 + 90 * np.exp(-tk * 30)) / SR) * np.exp(-tk * 7)).astype(np.float32)
    ts_ = np.arange(int(0.25 * SR)) / SR; rng = np.random.default_rng(7)
    nz = rng.standard_normal(len(ts_)).astype(np.float32); nz = np.diff(nz, prepend=0)
    snare = (0.55 * nz * np.exp(-ts_ * 16) + 0.5 * np.sin(2 * np.pi * 185 * ts_) * np.exp(-ts_ * 22)).astype(np.float32)
    th = np.arange(int(0.06 * SR)) / SR; hn = rng.standard_normal(len(th)).astype(np.float32)
    hat = (np.diff(np.diff(hn, prepend=0), prepend=0) * np.exp(-th * 70) * 0.35).astype(np.float32)
    def add(x, at, g):
        i = int(at * SR); j = min(n, i + len(x))
        if i < n: out[i:j] += g * x[:j - i]
    bars = int(math.ceil((RAP1 - RAP0) / BAR))
    for b in range(bars):
        b0 = RAP0 + b * BAR
        for s in range(16):
            at = b0 + s * step
            if at >= RAP1: break
            if s in (0, 7, 10): add(kick, at, 0.9)
            if s in (4, 12): add(snare, at, 0.7)
            if s % 2 == 0: add(hat, at, 0.6 if s % 4 else 0.9)
    add(kick, RAP1, 1.0)                               # final hit
    return out

def build_audio(path):
    n = int((T + 0.5) * SR); vo = np.zeros(n, np.float32)
    for s, k, kind in EV:
        a = V[k]; i = int(s * SR); vo[i:i + len(a)] += a[:max(0, n - i)]
    bt = beat_track(n)
    mix = vo + 0.32 * bt
    mix = mix / max(1e-6, np.abs(mix).max()) * 0.9
    with wave.open('/tmp/tam_mix.wav', 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
    m = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', '/tmp/tam_mix.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
    j = json.loads(m[m.rindex('{'):m.rindex('}') + 1])
    ln = f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '/tmp/tam_mix.wav', '-af', ln, '-ar', '48000', '-ac', '2', path], check=True)
    env = np.array([np.sqrt(np.mean(vo[int(f / FPS * SR): int((f + 1) / FPS * SR)] ** 2) + 1e-12) for f in range(int(T * FPS) + 2)])
    return env / max(1e-6, np.percentile(env, 97))

# ----------------------------------------------------------------------------- captions
TAMW = {'a1': ('கொக்கு', '', 'Kokku', ''), 'a2': ('நெ', 'ட்ட', 'Ne', 'tta'), 'a3': ('இ', 'ட்ட', 'I', 'tta'),
        'a4': ('மு', 'ட்ட', 'Mu', 'tta'), 'a5': ('க', 'ட்ட', 'Ka', 'tta')}
QCAP = {'q0': ['Tamil is easy, right?'], 'q1': ['How do you say', '"Crane" in Tamil?'], 'q2': ['Tall'], 'q3': ['Laid'],
        'q4': ['Egg'], 'q5': ['Short']}
S1 = ['Crane.', 'Tall crane.', 'The tall crane laid an egg...', 'a short egg.']
RAPCAP = {'r1': ('கொக்கு நெட்ட கொக்கு', 'Kokku, netta kokku'), 'r2': ('நெட்ட கொக்கு இட்ட முட்ட', 'Netta kokku itta mutta'),
          'r3': ('கட்ட முட்ட', 'Katta mutta!'), 'r4': ('கொக்கு நெட்ட கொக்கு\nநெட்ட கொக்கு இட்ட முட்ட\nகட்ட முட்ட', 'Say it with me!')}
INK = (25, 25, 30); ORANGE = (235, 96, 20); GREY = (120, 120, 128)

def emoji(txt, size):
    f = ImageFont.truetype(EMO, 109)
    im = Image.new('RGBA', (140 * len(txt), 140), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((0, 0), txt, font=f, embedded_color=True)
    im = im.crop(im.getbbox()); r = size * S / im.height
    return im.resize((int(im.width * r), int(size * S)), Image.LANCZOS)

def ctext(d, y, txt, f, fill, cx=W // 2):
    w = d.textlength(txt, font=f); d.text((cx * S - w / 2, y * S), txt, font=f, fill=fill)

def fitfont(d, name, size, txt, maxw=W - 90):
    while size > 30 and d.textlength(txt, font=font(name, size)) > maxw * S: size -= 4
    return font(name, size)

def two_tone(d, y, a, b, f, cx=W // 2):
    wa = d.textlength(a, font=f); wb = d.textlength(b, font=f) if b else 0
    x = cx * S - (wa + wb) / 2
    d.text((x, y * S), a, font=f, fill=INK)
    if b: d.text((x + wa, y * S), b, font=f, fill=ORANGE)

# ----------------------------------------------------------------------------- drawing
STAGE0, STAGE1 = 300, 1620
def oval(d, cx, cy, rx, ry, fill, w=7, outline=INK):
    d.ellipse([(cx - rx) * S, (cy - ry) * S, (cx + rx) * S, (cy + ry) * S], fill=fill, outline=outline, width=w * S)
def line(d, pts, w=8, fill=INK):
    d.line([(x * S, y * S) for x, y in pts], fill=fill, width=w * S, joint='curve')
    for x, y in (pts[0], pts[-1]): d.ellipse([(x - w / 2) * S, (y - w / 2) * S, (x + w / 2) * S, (y + w / 2) * S], fill=fill)

def speaker(d, tm, mouth, pose, bob):
    '''pose: 'q' asks, 'a' answers (hand up), 'think' eyes closed, 'rap' holds mic'''
    cx, hy = 300, 1010 + bob
    # stool
    line(d, [(185, 1418), (415, 1418)], 20, (150, 96, 52)); line(d, [(215, 1428), (190, 1600)], 12, (120, 76, 40))
    line(d, [(385, 1428), (410, 1600)], 12, (120, 76, 40)); line(d, [(300, 1428), (300, 1600)], 12, (120, 76, 40))
    # legs
    line(d, [(262, 1400), (255, 1500), (235, 1588)], 14); line(d, [(338, 1400), (350, 1500), (372, 1588)], 14)
    line(d, [(215, 1590), (250, 1590)], 16); line(d, [(360, 1590), (400, 1590)], 16)
    # kurta body
    body = [(cx - 70, 1100 + bob), (cx + 70, 1100 + bob), (cx + 112, 1405), (cx - 112, 1405)]
    d.polygon([(x * S, y * S) for x, y in body], fill=(244, 182, 45), outline=INK, width=7 * S)
    line(d, [(cx, 1104 + bob), (cx, 1190 + bob)], 5, (190, 120, 20))
    # arms
    if pose == 'a':
        line(d, [(cx - 62, 1130 + bob), (cx - 140, 1240 + bob), (cx - 92, 1300 + bob)], 12)
        line(d, [(cx + 62, 1130 + bob), (cx + 150, 1120 + bob), (cx + 205, 1060 + bob)], 12)      # palm up, presenting
        oval(d, cx + 212, 1052 + bob, 18, 14, (236, 196, 160), 5)
    elif pose == 'rap':
        line(d, [(cx - 62, 1130 + bob), (cx - 140, 1240 + bob), (cx - 92, 1300 + bob)], 12)
        line(d, [(cx + 62, 1130 + bob), (cx + 112, 1190 + bob), (cx + 96, 1112 + bob)], 12)
        line(d, [(cx + 96, 1120 + bob), (cx + 70, 1050 + bob)], 16, (60, 60, 66))                    # mic
        oval(d, cx + 66, 1036 + bob, 20, 24, (90, 90, 98), 5)
    else:
        line(d, [(cx - 62, 1130 + bob), (cx - 140, 1240 + bob), (cx - 92, 1300 + bob)], 12)
        line(d, [(cx + 62, 1130 + bob), (cx + 140, 1240 + bob), (cx + 92, 1300 + bob)], 12)
    # head
    tilt = 8 if pose == 'a' else 0
    hx = cx + tilt
    oval(d, hx, hy, 98, 104, (236, 196, 160))
    for k in range(7):                                                                           # curly hair
        a = math.pi * (0.08 + 0.84 * k / 6)
        oval(d, hx - 100 * math.cos(a) * 0.92, hy - 62 - 44 * math.sin(a), 32, 28, INK, 1)
    oval(d, hx - 98, hy + 6, 14, 24, (236, 196, 160), 5); oval(d, hx + 98, hy + 6, 14, 24, (236, 196, 160), 5)
    # eyes: deadpan half-lids
    for ex in (hx - 36, hx + 36):
        if pose == 'think':
            line(d, [(ex - 20, hy - 6), (ex, hy), (ex + 20, hy - 6)], 6)
        else:
            oval(d, ex, hy - 8, 24, 20, 'white', 5)
            oval(d, ex + 3, hy - 4, 9, 9, INK, 1)
            d.chord([(ex - 26) * S, (hy - 30) * S, (ex + 26) * S, (hy + 14) * S], 180, 360, fill=(236, 196, 160), outline=INK, width=5 * S)
        line(d, [(ex - 24, hy - 42), (ex + 20, hy - 46)], 7)
    # moustache + mouth
    m = max(0.0, min(1.0, mouth))
    if m > 0.08:
        oval(d, hx, hy + 56, 20 + 6 * m, 6 + 20 * m, (120, 30, 40), 5)
    else:
        line(d, [(hx - 18, hy + 56), (hx + 18, hy + 56)], 6)
    d.polygon([((hx - 46) * S, (hy + 40) * S), ((hx - 4) * S, (hy + 30) * S), ((hx + 4) * S, (hy + 30) * S), ((hx + 46) * S, (hy + 40) * S),
               ((hx + 30) * S, (hy + 48) * S), ((hx) * S, (hy + 40) * S), ((hx - 30) * S, (hy + 48) * S)], fill=INK)

def crane(d, x, neck, bob, alpha=1.0):
    y = 1280 + bob
    line(d, [(x - 20, y + 50), (x - 30, y + 170), (x - 10, y + 300)], 7, (70, 70, 76))            # legs
    line(d, [(x + 30, y + 50), (x + 40, y + 180), (x + 30, y + 300)], 7, (70, 70, 76))
    d.polygon([((x - 150) * S, (y - 10) * S), ((x - 200) * S, (y + 30) * S), ((x - 110) * S, (y + 40) * S)], fill=INK)  # tail
    oval(d, x, y, 120, 62, (250, 250, 252))
    top = (x + 70 + 20 * neck / 200, y - 40 - neck)
    line(d, [(x + 80, y - 30), (x + 100, y - 30 - neck * 0.5), top], 24, INK)
    line(d, [(x + 80, y - 30), (x + 100, y - 30 - neck * 0.5), top], 14, (250, 250, 252))
    hx, hy = top
    oval(d, hx, hy - 8, 30, 26, (250, 250, 252))
    oval(d, hx - 2, hy - 30, 12, 8, (220, 40, 40), 1)
    d.polygon([((hx + 24) * S, (hy - 16) * S), ((hx + 96) * S, (hy - 2) * S), ((hx + 24) * S, (hy + 4) * S)], fill=(240, 190, 40), outline=INK, width=4 * S)
    oval(d, hx + 6, hy - 12, 5, 5, INK, 1)

def egg(d, x, y, sx, sy):
    oval(d, x, y - 80 * sy, 62 * sx, 80 * sy, (255, 246, 222), 7)
    oval(d, x - 20 * sx, y - 112 * sy, 12 * sx, 18 * sy, 'white', 1, 'white')

# ----------------------------------------------------------------------------- one frame
EMO_T = emoji('😏😂', 66); EMO_E = emoji('😂', 86); EMO_MIC = emoji('🎤', 110)
def active(tm):
    cur = None
    for s, k, kind in EV:
        if s <= tm < s + D[k] + (0.45 if kind in 'aq' else 0.25): cur = (s, k, kind)
    return cur

def frame(tm, ENV):
    im = Image.new('RGB', (W * S, H * S), 'white'); d = ImageDraw.Draw(im)
    rap = RAP0 <= tm < RAP1
    pulse = 0.0
    if rap:
        ph = ((tm - RAP0) % BEAT) / BEAT; pulse = max(0, 1 - ph * 3)
        c = int(255 - 14 * pulse); d.rectangle([0, STAGE0 * S, W * S, STAGE1 * S], fill=(255, c, int(235 - 30 * pulse) if c < 255 else 255))
    # bands
    d.rectangle([0, 0, W * S, STAGE0 * S], fill=(12, 12, 14)); d.rectangle([0, STAGE1 * S, W * S, H * S], fill=(12, 12, 14))
    ft = font(LAT, 62); txt = 'Tamil hits different '
    wt = d.textlength(txt, font=ft); x0 = (W * S - wt - EMO_T.width) / 2
    d.text((x0, 118 * S), txt, font=ft, fill='white'); im.paste(EMO_T, (int(x0 + wt), 124 * S), EMO_T)
    f1, f2, f3 = font(LAT8, 40), ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 36 * S), font(TAM, 40)
    parts = [('English  ', f1, 0), ('→', f2, 4), ('  தமிழ்', f3, -2)]
    wsum = sum(d.textlength(p_, font=f_) for p_, f_, _ in parts); x_ = (W * S - wsum) / 2
    for p_, f_, dy in parts:
        d.text((x_, (210 + dy) * S), p_, font=f_, fill=(170, 170, 178)); x_ += d.textlength(p_, font=f_)
    ctext(d, 1730, '@TECHVIBE24', font(LAT8, 40), (150, 150, 158))
    fi = min(len(ENV) - 1, int(tm * FPS)); mouth = ENV[fi] * 1.2
    cur = active(tm); kind = cur[2] if cur else None; key = cur[1] if cur else None
    pose = 'rap' if (rap or kind == 'r') else ('a' if kind in ('a',) else 'q')
    if THINK[0] <= tm < THINK[1]: pose = 'think'
    bob = 10 * math.sin((tm - RAP0) / BEAT * math.pi) ** 2 if rap else 0
    # props: crane appears at a1, grows at a2; egg appears at a3, squishes at a5
    t_a = {k: s for s, k, _ in EV}
    dmain = d
    show_crane = tm >= t_a['a1']
    lay = Image.new('RGBA', (W * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    neck = 110
    if tm >= t_a['a2']: neck = 110 + 170 * min(1, (tm - t_a['a2']) / 0.35)
    if show_crane:
        pop = min(1, (tm - t_a['a1']) / 0.25)
        crane(d, 730, neck * pop, (-10 * pulse) if rap else 0)
    if tm >= t_a['a3']:
        k = min(1, (tm - t_a['a3']) / 0.3); ey = 1380 + 200 * (1 - (1 - k) ** 2)
        sx, sy = 1.0, 1.0
        if tm >= t_a['a5']:
            q = min(1, (tm - t_a['a5']) / 0.25); sx, sy = 1 + 0.45 * q, 1 - 0.42 * q
        if rap: sy *= 1 - 0.12 * pulse; sx *= 1 + 0.1 * pulse
        if tm >= t_a['a4'] and tm < t_a['a4'] + D['a4'] + 0.45:
            d.ellipse([(700 - 95) * S, (ey - 190) * S, (700 + 95) * S, (ey + 20) * S], outline=ORANGE, width=6 * S)
        egg(d, 700, ey, sx, sy)
    speaker(d, tm, mouth if pose != 'think' else 0, pose, bob)
    lay = lay.resize((int(W * S * SC), int(H * S * SC)), Image.BICUBIC)
    ox, oy = int(540 * S - 540 * S * SC), int(1600 * S - 1600 * S * SC)
    box = lay.crop((-ox, (STAGE0 * S) - oy, -ox + W * S, (STAGE1 * S) - oy))
    im.paste(box, (0, STAGE0 * S), box); d = ImageDraw.Draw(im)
    if rap and tm >= RAP0:
        im.paste(EMO_MIC, (880 * S, 330 * S), EMO_MIC) if False else None
    # captions (top of stage)
    if THINK[0] <= tm < THINK[1]:
        ctext(d, 380, '. . . . . .', font(LAT, 90), INK)
    elif RHYME[0] <= tm < RHYME[1]:
        k = (tm - RHYME[0]) / 0.25
        words = [('நெ', 'ட்ட'), ('இ', 'ட்ட'), ('மு', 'ட்ட'), ('க', 'ட்ட')]
        for i, (a, b) in enumerate(words):
            if k > i: two_tone(d, 316 + 128 * (i // 2), a, b, font(TAM, 100), cx=310 + 460 * (i % 2))
        if k > 4: ctext(d, 584, 'Netta · Itta · Mutta · Katta', font(LAT, 60), ORANGE)
    elif kind == 'q':
        lines = QCAP[key]; ft = font(LAT, 92 if len(lines) == 1 and len(lines[0]) < 12 else 80)
        for i, l in enumerate(lines): ctext(d, 370 + i * 100, l, ft, INK)
    elif kind == 'a':
        a, b, ta, tb = TAMW[key]
        two_tone(d, 330, a, b, font(TAM, 150))
        two_tone(d, 560, ta, tb, font(LAT, 80))
    elif kind == 's':
        s0 = cur[0]; frac = (tm - s0) / D['s1']; tot = sum(len(x) for x in S1); acc = 0; shown = []
        for x in S1:
            if frac * tot * 1.1 >= acc: shown.append(x)
            acc += len(x)
        ft = font(LAT, 70)
        cap = ' '.join(shown)
        words = cap.split(); lines, cur_l = [], ''
        for w_ in words:
            if d.textlength((cur_l + ' ' + w_).strip(), font=ft) > (W - 120) * S: lines.append(cur_l); cur_l = w_
            else: cur_l = (cur_l + ' ' + w_).strip()
        lines.append(cur_l)
        for i, l in enumerate(lines): ctext(d, 360 + i * 86, l, ft, INK)
    elif kind == 'r' or rap:
        rk = key if kind == 'r' else None
        if rk is None:
            for k_, s in RAPL:
                if tm >= s: rk = k_
        if rk is None:
            ctext(d, 400, 'Drop the beat...', font(LAT, 84), INK)
            im.paste(EMO_MIC, (int((W / 2 - 55) * S), 520 * S), EMO_MIC)
        else:
            ta, tr = RAPCAP[rk]
            tl = ta.split('\n'); ft = fitfont(d, TAM, 100 if len(tl) == 1 else 70, max(tl, key=len))
            for i, l in enumerate(tl):
                if len(tl) == 1:
                    ctext(d, 350, l, ft, INK)
                else:
                    ctext(d, 330 + i * 92, l, ft, INK)
            ctext(d, 350 + 150 if len(tl) == 1 else 330 + 3 * 92 + 10, tr, font(LAT, 62), ORANGE)
    elif kind == 'e' or tm >= RAP1:
        ctext(d, 380, 'Say it 3 times fast', font(LAT, 88), INK)
        im.paste(EMO_E, (int((W / 2 - 43) * S), 500 * S), EMO_E)
        ctext(d, 630, 'Comment if you can!', font(LAT8, 60), ORANGE)
    elif tm < EV[0][0] + 0.01:
        pass
    return im.resize((W, H), Image.LANCZOS)

ENV_G = None
def job(f): return frame(f / FPS, ENV_G).tobytes()

if __name__ == '__main__':
    ENV = build_audio('/tmp/tam_audio.m4a' if not STILLS else '/tmp/tam_audio_test.m4a')
    print('T', round(T, 2), 'rap', round(RAP0, 2), round(RAP1, 2), 'think', THINK, 'rhyme', RHYME)
    print([(round(a, 2), k) for a, k, _ in EV])
    if STILLS:
        for t_ in STILLS: frame(t_, ENV).save(f'/tmp/tam_still_{t_:05.2f}.jpg', quality=88)
        sys.exit()
    from multiprocessing import Pool
    N = int(T * FPS)
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-i', '/tmp/tam_audio.m4a', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p',
                           '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', OUT + '.tmp.mp4'], stdin=subprocess.PIPE)
    ENV_G = ENV
    globals()['ENV_G'] = ENV
    with Pool(8) as pool:
        for i, b in enumerate(pool.imap(job, range(N), chunksize=4)):
            ff.stdin.write(b)
    ff.stdin.close(); ff.wait()
    if ff.returncode == 0: os.replace(OUT + '.tmp.mp4', OUT)
    print('done', OUT, N, 'frames')
