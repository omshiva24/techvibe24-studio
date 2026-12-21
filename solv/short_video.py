'''Best Paper Presentation Award Short, 9:16, with the full award clip and word-by-word captions.
python solv/short_video.py VOICE_DIR OUT.mp4 [--stills t1,t2]'''
import json, os, subprocess, sys, wave
import cv2, numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'ficv'))
from kit import *
from kit import _font

VD = sys.argv[1]; OUT = sys.argv[2]
W, H, FPS = 1080, 1920, 30
WORK = '/home/claude/sol_work'; CLIPF = f'{WORK}/clipf'; CLIPA = f'{WORK}/clip_audio.wav'
NCLIP = len(os.listdir(CLIPF)); CLIPDUR = NCLIP / 30.0
CERT = f'{WORK}/cert_safe.jpg'          # paper title blurred (patent pending)
WD = Words(f'{VD}/words.json', VD)
SHOW = json.load(open(os.path.join(os.path.dirname(__file__), 'script.json')))['show']
GAP, TAIL, XF = 0.35, 1.2, 0.35

_cf = {}
def clip_frame(t):
    i = int(min(max(round(t * 30), 0), NCLIP - 1)) + 1
    if i not in _cf:
        if len(_cf) > 12: _cf.pop(next(iter(_cf)))
        _cf[i] = cv2.imread(f'{CLIPF}/{i:05d}.jpg')
    return _cf[i].copy()
_bgc = {}
def clip_bg(t):                       # blurred, darkened clip frame for the top and bottom (done small)
    k = int(t * 6)
    if k not in _bgc:
        if len(_bgc) > 6: _bgc.pop(next(iter(_bgc)))
        _bgc[k] = blurred_bg(clip_frame(k / 6), W, H, 0.4, tint_a=0.45)
    return _bgc[k].copy()

def tokens(sid, off):
    ws = [[t, a + off, b + off] for t, a, b in WD.w[sid]['words']]; out = []; i = 0
    keys = sorted(SHOW, key=lambda k: -len(k.split()))
    while i < len(ws):
        for k in keys:
            n = len(k.split()); seq = ' '.join(x[0].strip('.,!?') for x in ws[i:i + n])
            if seq == k:
                out.append([SHOW[k], ws[i][1], ws[i + n - 1][2]]); i += n; break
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
        d.text((x, 16), w, font=f, fill=GOLD if i == active else WHITE, stroke_width=7, stroke_fill=(0, 0, 0)); x += f.getlength(w) + sp
    arr = to_bgra(im); _cap[key] = arr; return arr

class Scene:
    def __init__(s, sid, dur): s.sid, s.dur = sid, dur
    def setup(s): pass
def headline(f, t, lines, y, t0=0.0):
    for i, (s_, size, col) in enumerate(lines):
        tw, th = text_size(s_, k='b', size=size)
        put_text(f, s_, (W - tw) // 2, y, appear(t, t0 + 0.15 * i), 26, k='b', size=size, color=col); y += int(size * 1.12)
def pill(f, s_, y, a, fill=(247, 179, 43, 240), color=NAVY, size=46):
    if a <= 0: return
    tw, th = text_size(s_, k='b', size=size, shadow=False)
    blend(f, panel(tw + 70, th + 36, (th + 36) // 2, fill), (W - tw - 70) // 2, y + (1 - a) * 16, a)
    put_text(f, s_, (W - tw) // 2, y + 16 + (1 - a) * 16, a, k='b', size=size, color=color, shadow=False)

class Hook(Scene):                     # t01
    def frame(s, t):
        tc = 24.5 + t; f = clip_bg(tc)
        band = clip_frame(tc); a = ease(t / s.dur); z = 1.25 + 0.15 * a
        M = np.float32([[z * W / 1920, 0, W / 2 - z * W / 1920 * 0.6 * 1920], [0, z * W / 1920, 608 / 2 - z * W / 1920 * 0.46 * 1080]])
        f[620:1228] = cv2.warpAffine(band, M, (W, 608), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT101)
        headline(f, t, [('BEST PAPER', 120, GOLD), ('PRESENTATION', 92, WHITE), ('AWARD', 92, WHITE)], 150)
        return f
class Clip(Scene):                     # the full award clip with its own sound
    def frame(s, t):
        f = clip_bg(t); band = cv2.resize(clip_frame(t), (W, 608), interpolation=cv2.INTER_AREA); f[620:1228] = band
        headline(f, t, [('LIVE FROM THE STAGE', 70, WHITE), ('20 Dec 2026  |  Vijayawada', 48, GOLD)], 220, 0.2)
        pill(f, 'Wait for it...', 1330, appear(t, 1.0) * (1 - appear(t, 20.8, 0.3)), fill=(16, 22, 64, 230), color=WHITE, size=52)
        pill(f, "That's me receiving the award!", 1330, appear(t, 21.6) * (1 - appear(t, s.dur - 0.5, 0.3)), size=52)
        return f
class Award(Scene):                    # t02: the award photo and the stage
    def setup(s):
        s.bg = solid_bg(W, H)
        s.a = KB(photo(CERT), 980, 735, 1.0, 1.1, (0.5, 0.5), (0.55, 0.5), s.dur); s.ma = rr_mask(980, 735, 24); shadow_into(s.bg, 50, 330, 980, 735)
        s.b = KB(clip_frame(28.0), 980, 551, 1.05, 1.15, (0.55, 0.45), dur=s.dur); s.mb = rr_mask(980, 551, 24); shadow_into(s.bg, 50, 1110, 980, 551)
    def frame(s, t):
        f = s.bg.copy(); put_card(f, s.a.frame(t), 50, 330, s.ma); put_card(f, s.b.frame(t), 50, 1110, s.mb, appear(t, 1.8))
        headline(f, t, [('National level', 64, WHITE), ('paper contest', 76, GOLD)], 110); return f
class Outro(Scene):                    # t03
    def setup(s):
        im = photo(CERT); h_, w_ = im.shape[:2]; s.kb = KB(im[:, :int(w_ * 0.5)], W, H, 1.0, 1.1, (0.5, 0.55), (0.5, 0.5), s.dur)
    def frame(s, t):
        f = s.kb.frame(t); top = f[:620]; top[:] = (top.astype(np.float32) * np.linspace(0.15, 1, 620, dtype=np.float32)[:, None, None] ** 0.8).astype(np.uint8)
        bottom_shade(f, 900, 0.96, 0.8)
        blend(f, panel(900, 260, 30, (16, 22, 64, 225)), 90, 110, appear(t, 0.0))
        headline(f, t, [('If I can do it,', 80, WHITE), ('so can you', 96, GOLD)], 130)
        pill(f, 'Full story on TechVibe24', 1690, appear(t, s.w_full - 0.2), fill=(204, 0, 0, 245), color=WHITE, size=52)
        fo = (t - (s.dur - 0.8)) / 0.8
        if fo > 0: f = (f.astype(np.float32) * (1 - ease(fo))).astype(np.uint8)
        return f

PLAN = [('t01', Hook), (None, Clip), ('t02', Award), ('t03', Outro)]
scenes, t = [], 0.0
for sid, C in PLAN:
    if sid is None: sc = C('clip', CLIPDUR + 0.2); sc.off = 0
    else: d = WD.dur(sid); sc = C(sid, 0.15 + d + (TAIL if sid == 't03' else GAP)); sc.off = 0.15
    sc.start = t; sc.vstart = t + sc.off; scenes.append(sc); t += sc.dur
TOTAL = t
for sc in scenes:
    if sc.sid == 't03':
        sc.w_full = next(a for w, a, b in WD.w['t03']['words'] if w.lower().startswith('full')) + sc.off
    sc.setup()
CAPS = []
for sc in scenes:
    if sc.sid != 'clip': CAPS += chunks(tokens(sc.sid, sc.vstart))
def caption(f, T):
    for i, ch in enumerate(CAPS):
        end = CAPS[i + 1][0][1] if i + 1 < len(CAPS) and CAPS[i + 1][0][1] - ch[-1][2] < 0.6 else ch[-1][2] + 0.3
        if ch[0][1] - 0.05 <= T < end:
            act = max([j for j, w in enumerate(ch) if w[1] <= T] or [0])
            im = caption_img([w[0] for w in ch], act); blend(f, im, (W - im.shape[1]) // 2, 1440 if T < scenes[2].start else 1640 if T < scenes[3].start else 1440); return
def frame_at(T):
    i = max(k for k, sc in enumerate(scenes) if sc.start <= T + 1e-9); sc = scenes[i]; f = sc.frame(T - sc.start)
    if i + 1 < len(scenes):
        nx = scenes[i + 1]; k = (T - (nx.start - XF)) / XF
        if k > 0: f = cv2.addWeighted(f, 1 - ease(k), nx.frame(max(T - nx.start, 0)), ease(k), 0)
    caption(f, T); return f

if '--stills' in sys.argv:
    os.makedirs(OUT, exist_ok=True)
    for T in [float(x) for x in sys.argv[sys.argv.index('--stills') + 1].split(',')]:
        cv2.imwrite(f'{OUT}/s_{T:06.2f}.jpg', frame_at(T), [cv2.IMWRITE_JPEG_QUALITY, 88])
    print('total', round(TOTAL, 2), {sc.sid: round(sc.start, 2) for sc in scenes}); sys.exit()

def dec(p):
    return np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', '44100', '-f', 'f32le', '-']), np.float32)
SR = 44100; n = int(TOTAL * SR) + SR; voice = np.zeros(n, np.float32); orig = np.zeros(n, np.float32)
for sc in scenes:
    if sc.sid == 'clip':
        c = dec(CLIPA) * 0.6; i = int(sc.start * SR); orig[i:i + len(c)] += c[:n - i]
    else:
        v = dec(f'{VD}/{sc.sid}.mp3'); i = int(sc.vstart * SR); voice[i:i + len(v)] += v[:n - i]
work = os.path.dirname(OUT) or '.'; mw = f'{work}/music_short.wav'
subprocess.run([sys.executable, '/home/claude/techvibe24-studio/ficv/music.py', str(TOTAL + 1), mw], check=True)
mus = dec(mw)[:n]; mus = np.pad(mus, (0, n - len(mus)))
env = np.convolve(np.abs(voice), np.ones(4410) / 4410, 'same'); gain = np.where(env > 0.01, 0.34, 0.65).astype(np.float32)
cl = scenes[1]; gain[int((cl.start - 0.3) * SR):int((cl.start + cl.dur + 0.2) * SR)] = 0.0
gain = np.convolve(gain, np.ones(13230) / 13230, 'same')
mix = voice + orig + mus * 0.22 * gain; pre = f'{work}/mix_short_pre.wav'
with wave.open(pre, 'wb') as w_:
    w_.setnchannels(1); w_.setsampwidth(2); w_.setframerate(SR); w_.writeframes((np.clip(mix, -1, 1) * 32767).astype('<i2').tobytes())
m = subprocess.run(['ffmpeg', '-hide_banner', '-i', pre, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
st = json.loads(m[m.rindex('{'):]); aud = f'{work}/mix_short.wav'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', pre, '-af', f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={st['input_i']}:measured_TP={st['input_tp']}:measured_LRA={st['input_lra']}:measured_thresh={st['input_thresh']}:offset={st['target_offset']}:linear=true", '-ar', '48000', '-ac', '2', aud], check=True)
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', aud,
                      '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-c:a', 'aac', '-b:a', '192k', '-shortest', OUT], stdin=subprocess.PIPE)
for k in range(int(TOTAL * FPS)): p.stdin.write(frame_at(k / FPS).tobytes())
p.stdin.close(); p.wait(); print('done', OUT, round(TOTAL, 2))
