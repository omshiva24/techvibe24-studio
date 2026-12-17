'''FICCI award YouTube Short, 9:16 with word-by-word captions.   python ficv/short_video.py VOICE_DIR OUT.mp4 [--stills t1,t2]'''
import json, os, subprocess, sys, wave
import cv2, numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
from kit import *
from kit import _font

VD = sys.argv[1]; OUT = sys.argv[2]
W, H, FPS = 1080, 1920, 30
WD = Words(f'{VD}/words.json', VD)
SHOW = json.load(open(os.path.join(os.path.dirname(__file__), 'script.json')))['show']
IDS = ['s01', 's02', 's03', 's04']; LEAD, GAP, TAIL, XF = 0.2, 0.35, 1.2, 0.35
SS_ = lambda n: cv2.imread(SS + n)

def tokens(sid, off):
    '''Spoken words with their times; spoken spellings (Fikki) shown as written (FICCI).'''
    ws = [[t, a + off, b + off] for t, a, b in WD.w[sid]['words']]; out = []; i = 0
    keys = sorted(SHOW, key=lambda k: -len(k.split()))
    while i < len(ws):
        for k in keys:
            n = len(k.split()); seq = ' '.join(x[0].strip('.,!?') for x in ws[i:i + n])
            if seq == k:
                tail = ws[i + n - 1][0][len(ws[i + n - 1][0].rstrip('.,!?')):]
                out.append([SHOW[k] + tail, ws[i][1], ws[i + n - 1][2]]); i += n; break
        else:
            out.append(ws[i]); i += 1
    return out
def chunks(tok):
    out, cur = [], []
    for i, w in enumerate(tok):
        cur.append(w); pause = i + 1 < len(tok) and tok[i + 1][1] - w[2] > 0.22
        if len(cur) == 3 or len(' '.join(x[0] for x in cur)) > 16 or pause:
            out.append(cur); cur = []
    if cur: out.append(cur)
    return out
_cap = {}
def caption_img(words, active):
    key = (tuple(words), active)
    if key in _cap: return _cap[key]
    f = _font('b', 80); sp = f.getlength(' ')
    tw = sum(f.getlength(w) for w in words) + sp * (len(words) - 1)
    if tw > 980: f = _font('b', int(80 * 980 / tw)); sp = f.getlength(' '); tw = sum(f.getlength(w) for w in words) + sp * (len(words) - 1)
    im = Image.new('RGBA', (int(tw) + 40, 140), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = 20
    for i, w in enumerate(words):
        d.text((x, 16), w, font=f, fill=GOLD if i == active else WHITE, stroke_width=7, stroke_fill=(0, 0, 0))
        x += f.getlength(w) + sp
    arr = to_bgra(im); _cap[key] = arr; return arr

class Scene:
    def __init__(s, sid, dur): s.sid, s.dur = sid, dur
    def w(s, word, n=1):
        k = 0
        for t, a, b in WD.w[s.sid]['words']:
            if t.strip('.,!?').lower().startswith(word.lower()):
                k += 1
                if k == n: return a + s.off
        raise KeyError(word)
def headline(f, t, lines, y, t0=0.1):
    for i, (s_, size, col) in enumerate(lines):
        tw, th = text_size(s_, k='b', size=size)
        put_text(f, s_, (W - tw) // 2, y, appear(t, t0 + 0.15 * i), 26, k='b', size=size, color=col); y += int(size * 1.12)

class S1(Scene):
    def setup(s):
        s.bg = blurred_bg(photo('stage'), W, H, 0.35); s.kb = KB(photo('stage'), W, 780, 1.0, 1.12, (0.5, 0.5), (0.42, 0.45), s.dur + 0.5)
    def frame(s, t):
        f = s.bg.copy(); f[560:1340] = s.kb.frame(t)
        headline(f, t, [('AWARD FROM', 96, WHITE), ('DELHI LG', 150, GOLD)], 180, 0.0)
        return f
class S2(Scene):
    def setup(s):
        s.tB = s.w('at', 2) - 0.1
        s.a = KB(photo('plaque'), W, H, 1.0, 1.08, (0.5, 0.45), (0.5, 0.42), s.tB + 0.5)
        s.bg = blurred_bg(photo('cert'), W, H, 0.3); s.m = rr_mask(1000, 563, 20); shadow_into(s.bg, 40, 640, 1000, 563)
        s.b = KB(photo('cert'), 1000, 563, 1.02, 1.12, (0.5, 0.5), (0.5, 0.42), s.dur - s.tB + 0.5)
    def frame(s, t):
        f = s.a.frame(t); top = f[:520]; top[:] = (top.astype(np.float32) * np.linspace(0.25, 1, 520, dtype=np.float32)[:, None, None]).astype(np.uint8)
        headline(f, t, [('2nd RUNNER-UP', 112, GOLD), ('FICCI 2026', 84, WHITE)], 150, 0.0)
        if t >= s.tB:
            g = s.bg.copy(); put_card(g, s.b.frame(t - s.tB), 40, 640, s.m)
            headline(g, t - s.tB, [('Poster Presentation', 70, WHITE), ('Competition', 70, WHITE)], 300, 0.0)
            k = ease((t - s.tB) / 0.4); f = g if k >= 1 else cv2.addWeighted(f, 1 - k, g, k, 0)
        return f
class S3(Scene):
    def setup(s):
        s.bg = solid_bg(W, H); s.ph = []
        for fn, word in (('16-mobile-home.png', None), ('21-mobile-story-video.png', 'narrated'), ('17-mobile-story.png', 'quiz')):
            im, m = phone_frame(SS_(fn), 940); s.ph.append((0.0 if word is None else s.w(word) - 0.2, im, m))
        s.px = (W - s.ph[0][1].shape[1]) // 2; shadow_into(s.bg, s.px, 400, s.ph[0][1].shape[1], 940, r=60)
    def frame(s, t):
        f = s.bg.copy(); headline(f, t, [('Story Teacher', 110, GOLD), ('AI lessons where the child is the hero', 44, WHITE)], 140, 0.0)
        cur = max((i for i, x in enumerate(s.ph) if t >= x[0]), default=0); t0, im, m = s.ph[cur]
        g = f.copy(); put_card(g, im, s.px, 400, m)
        if cur > 0 and t - t0 < 0.4:
            put_card(f, s.ph[cur - 1][1], s.px, 400, s.ph[cur - 1][2]); k = ease((t - t0) / 0.4); return cv2.addWeighted(f, 1 - k, g, k, 0)
        if cur == 0:
            a = appear(t, 0.0, 0.5); put_card(f, im, s.px, int(400 + (1 - a) * 40), m, a); return f
        return g
class S4(Scene):
    def setup(s):
        s.kb = KB(photo('beside'), W, H, 1.16, 1.24, (0.58, 0.62), (0.6, 0.6), s.dur + 0.5); s.tw = s.w('Watch') - 0.2
    def frame(s, t):
        f = s.kb.frame(t); top = f[:720]; top[:] = (top.astype(np.float32) * np.linspace(0.1, 1, 720, dtype=np.float32)[:, None, None] ** 0.8).astype(np.uint8)
        bottom_shade(f, 700, 0.75, 1.0)
        blend(f, panel(860, 250, 30, (16, 22, 64, 225)), 110, 125, appear(t, 0.0))
        headline(f, t, [('Classroom to', 84, WHITE), ('national stage', 96, GOLD)], 150, 0.0)
        a = appear(t, s.tw)
        if a > 0:
            lab = 'Full story on TechVibe24'; tw, th = text_size(lab, k='b', size=52, shadow=False)
            blend(f, panel(tw + 70, th + 40, 40, (204, 0, 0, 245)), (W - tw - 70) // 2, 1640 + (1 - a) * 20, a)
            put_text(f, lab, (W - tw) // 2, 1658 + (1 - a) * 20, a, k='b', size=52, shadow=False)
        fo = (t - (s.dur - 0.8)) / 0.8
        if fo > 0: f = (f.astype(np.float32) * (1 - ease(fo))).astype(np.uint8)
        return f

starts, scenes, t = {}, [], 0.0
for i, (sid, C) in enumerate(zip(IDS, [S1, S2, S3, S4])):
    d = WD.dur(sid); off = LEAD if i == 0 else 0.0; sd = off + d + (TAIL if sid == IDS[-1] else GAP)
    sc = C(sid, sd); sc.off = off; sc.start = t; sc.vstart = t + off; scenes.append(sc); t += sd
TOTAL = t
for sc in scenes: sc.setup()
CAPS = []
for sc in scenes:
    for ch in chunks(tokens(sc.sid, sc.vstart)): CAPS.append(ch)
def caption(f, T):
    for i, ch in enumerate(CAPS):
        end = CAPS[i + 1][0][1] if i + 1 < len(CAPS) and CAPS[i + 1][0][1] - ch[-1][2] < 0.6 else ch[-1][2] + 0.3
        if ch[0][1] - 0.05 <= T < end:
            act = max([j for j, w in enumerate(ch) if w[1] <= T] or [0])
            im = caption_img([w[0] for w in ch], act); blend(f, im, (W - im.shape[1]) // 2, 1430); return
def frame_at(T):
    i = max(k for k, sc in enumerate(scenes) if sc.start <= T + 1e-9); sc = scenes[i]; f = sc.frame(T - sc.start)
    if i + 1 < len(scenes):
        nx = scenes[i + 1]; k = (T - (nx.start - XF)) / XF
        if k > 0: f = cv2.addWeighted(f, 1 - ease(k), nx.frame(T - nx.start), ease(k), 0)
    caption(f, T); return f

if '--stills' in sys.argv:
    os.makedirs(OUT, exist_ok=True)
    for T in [float(x) for x in sys.argv[sys.argv.index('--stills') + 1].split(',')]:
        cv2.imwrite(f'{OUT}/s_{T:06.2f}.jpg', frame_at(T), [cv2.IMWRITE_JPEG_QUALITY, 88])
    print('total', round(TOTAL, 2)); sys.exit()

def dec(p):
    return np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', '44100', '-f', 'f32le', '-']), np.float32)
SR = 44100; n = int(TOTAL * SR) + SR; voice = np.zeros(n, np.float32)
for sc in scenes:
    v = dec(f'{VD}/{sc.sid}.mp3'); i = int(sc.vstart * SR); voice[i:i + len(v)] += v[:n - i]
work = os.path.dirname(OUT) or '.'; mw = f'{work}/music_short.wav'
subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), 'music.py'), str(TOTAL + 1), mw], check=True)
mus = dec(mw)[:n]; mus = np.pad(mus, (0, n - len(mus)))
env = np.convolve(np.abs(voice), np.ones(4410) / 4410, 'same'); duck = np.convolve(np.where(env > 0.01, 0.34, 0.65).astype(np.float32), np.ones(13230) / 13230, 'same')
mix = voice + mus * 0.22 * duck; pre = f'{work}/mix_short_pre.wav'
with wave.open(pre, 'wb') as w_:
    w_.setnchannels(1); w_.setsampwidth(2); w_.setframerate(SR); w_.writeframes((np.clip(mix, -1, 1) * 32767).astype('<i2').tobytes())
m = subprocess.run(['ffmpeg', '-hide_banner', '-i', pre, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
st = json.loads(m[m.rindex('{'):]); aud = f'{work}/mix_short.wav'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', pre, '-af', f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={st['input_i']}:measured_TP={st['input_tp']}:measured_LRA={st['input_lra']}:measured_thresh={st['input_thresh']}:offset={st['target_offset']}:linear=true", '-ar', '48000', '-ac', '2', aud], check=True)
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', aud,
                      '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-c:a', 'aac', '-b:a', '192k', '-shortest', OUT], stdin=subprocess.PIPE)
for k in range(int(TOTAL * FPS)): p.stdin.write(frame_at(k / FPS).tobytes())
p.stdin.close(); p.wait(); print('done', OUT, round(TOTAL, 2))
