'''Best Paper Presentation Award (SOLETE) motivation video, 16:9.
python solv/main_video.py VOICE_DIR OUT.mp4 [--stills t1,t2,...]
Uses the full award clip (frames in CLIPF, audio in CLIPA) and the trophy + certificate photo.'''
import json, os, subprocess, sys, wave
import cv2, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'ficv'))
from kit import *

VD = sys.argv[1]; OUT = sys.argv[2]
W, H, FPS = 1920, 1080, 30
WORK = '/home/claude/sol_work'; CLIPF = f'{WORK}/clipf'; CLIPA = f'{WORK}/clip_audio.wav'
NCLIP = len(os.listdir(CLIPF)); CLIPDUR = NCLIP / 30.0
CERT = '/mnt/user-data/uploads/93aa6c84-image.jpg'
MEDIA = f'{WORK}/pptx/ppt/media/'
WD = Words(f'{VD}/words.json', VD)
LEAD, GAP, TAIL, XF = 0.3, 0.5, 3.2, 0.45

_cf = {}
def clip_frame(t):
    i = int(min(max(round(t * 30), 0), NCLIP - 1)) + 1
    if i not in _cf:
        if len(_cf) > 12: _cf.pop(next(iter(_cf)))
        _cf[i] = cv2.imread(f'{CLIPF}/{i:05d}.jpg')
    return _cf[i].copy()

class Scene:
    def __init__(s, sid, dur): s.sid, s.dur = sid, dur
    def w(s, word, n=1):
        k = 0
        for t, a, b in WD.w[s.sid]['words']:
            if t.strip('.,!?:;').lower().startswith(word.lower()):
                k += 1
                if k == n: return a + s.off
        raise KeyError(f'{s.sid}: {word}')
    def setup(s): pass

def chip(f, s_, x, y, a=1.0, size=32, k='isb', fill=(16, 22, 64, 215), outline=TEAL, color=WHITE, padx=26, pady=12):
    tw, th = text_size(s_, k=k, size=size, shadow=False)
    p = panel(tw + 2 * padx, th + 2 * pady, r=(th + 2 * pady) // 2, fill=fill, outline=outline)
    blend(f, p, x, y + (1 - a) * 14, a); put_text(f, s_, x + padx, y + pady - 2 + (1 - a) * 14, a, k=k, size=size, color=color, shadow=False)
    return tw + 2 * padx
def bullet(f, s_, x, y, a, size=40, color=WHITE, dot=TEAL, k='isb', max_w=None):
    if a <= 0: return
    if a > 0.5: cv2.circle(f, (x + 12, int(y + size * 0.62)), 10, dot[::-1], -1, cv2.LINE_AA)
    put_text(f, s_, x + 40, y, a, 18, k=k, size=size, color=color, max_w=max_w)
def card(s, img, x, y, w, h, z0=1.0, z1=1.08, c0=(0.5, 0.5), c1=None, r=24):
    shadow_into(s.bg, x, y, w, h, r=r); return (KB(img, w, h, z0, z1, c0, c1, s.dur), x, y, rr_mask(w, h, r))

class Hook(Scene):                     # v01: the award moment from the clip
    def setup(s):
        s.t0 = 21.0
    def frame(s, t):
        tc = s.t0 + t; f = clip_frame(min(tc, CLIPDUR - 0.05))
        a = ease(t / s.dur); z = 1.0 + 0.22 * a; cx, cy = 0.5 + 0.1 * a, 0.5 - 0.05 * a
        M = np.float32([[z, 0, W / 2 - z * cx * W], [0, z, H / 2 - z * cy * H]])
        f = cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT101)
        bottom_shade(f, 470, 0.95, 0.9)
        chip(f, '20 December 2026  |  Vijayawada', 110, 80, appear(t, 0.2))
        put_text(f, 'BEST PAPER', 108, 690, appear(t, 0.5), 36, k='b', size=112, color=GOLD)
        put_text(f, 'PRESENTATION AWARD', 110, 820, appear(t, 0.8), 30, k='b', size=76)
        chip(f, '2nd national award in 1 week', 112, 950, appear(t, s.w('four') - 0.2), size=34, k='b', fill=(247, 179, 43, 240), outline=None, color=NAVY)
        return f

class Intro(Scene):                    # v02: who I am + the award photo
    def setup(s):
        s.bg = blurred_bg(photo(CERT), W, H, 0.3, tint_a=0.55)
        s.c = card(s, photo(CERT), 960, 170, 880, 660, 1.0, 1.08, (0.5, 0.5), (0.45, 0.5))
    def frame(s, t):
        f = s.bg.copy(); kb, x, y, m = s.c; put_card(f, kb.frame(t), x, y, m)
        put_text(f, "Hi, I'm", 120, 230, appear(t, 0.1), 20, k='m', size=52, color=SOFT)
        put_text(f, 'P Om Shiva', 116, 296, appear(t, 0.3), 30, k='b', size=104)
        put_text(f, 'M.Tech CSE (2nd year)', 122, 445, appear(t, 0.8), 20, k='isb', size=42, color=GOLD)
        put_text(f, 'Pondicherry University', 122, 503, appear(t, 1.0), 20, k='isb', size=42)
        chip(f, 'Award by SOLETE: Society for Learning Technologies', 120, 610, appear(t, s.w('Solete') - 0.2), size=30)
        chip(f, 'Watch the moment on stage', 120, 700, appear(t, s.w('Watch') - 0.2), size=34, k='b', fill=(247, 179, 43, 240), outline=None, color=NAVY)
        return f

class Clip(Scene):                     # the full award video, with its own sound
    def frame(s, t):
        f = clip_frame(t)
        chip(f, 'LIVE FROM THE STAGE  |  20 Dec 2026  |  Vijayawada', 60, 50, appear(t, 0.4) * (1 - appear(t, s.dur - 0.6, 0.4)), size=28)
        a = appear(t, 21.6) * (1 - appear(t, s.dur - 0.7, 0.4))
        if a > 0:
            bottom_shade(f, 330, 0.9 * a, 1.0)
            put_text(f, 'P Om Shiva, Pondicherry University', 80, 905, a, 20, k='b', size=52)
            put_text(f, 'Best Paper Presentation Award  |  SOLETE 2026', 82, 975, a, 16, k='isb', size=34, color=GOLD)
        return f

class Paper(Scene):                    # v03: the paper and where the award was given
    def setup(s):
        s.kb = KB(photo(CERT), W, H, 1.0, 1.75, (0.5, 0.5), (0.74, 0.5), min(s.dur, 7.0))
    def frame(s, t):
        f = s.kb.frame(t); bottom_shade(f, 380, 0.9, 1.0)
        put_text(f, 'THE PAPER', 110, 760, appear(t, 0.2), k='ib', size=30, color=TEAL)
        steps = [(0.4, 'Depth-Adaptive Predictive Obstacle Detection for Collision Risk Assessment in Monocular Assistive Navigation', 'b', 40, WHITE),
                 (s.w('national') - 0.2, 'National Level Online Paper Presentation Contest by SOLETE', 'isb', 34, GOLD),
                 (s.w('Industry') - 0.2, 'Industry\u2013Academia\u2013Institution Networking Summit 2026', 'isb', 34, GOLD),
                 (s.w('20th') - 0.2, '20 December 2026  |  Hotel Minerva Grand, Vijayawada', 'isb', 34, GOLD)]
        cur = max([i for i, x in enumerate(steps) if t >= x[0]] or [0])
        t0, txt, k, size, col = steps[0]; put_text(f, txt, 110, 805, appear(t, t0), 16, k=k, size=size, color=col, max_w=1700)
        if cur > 0:
            t1, txt, k, size, col = steps[cur]; put_text(f, txt, 112, 960, appear(t, t1), 14, k=k, size=size, color=col)
        return f

class Research(Scene):                 # v04: the research in simple words
    STEPS = [('camera', 'Just one phone camera'), ('spots', 'Spots people, vehicles, obstacles, crosswalks and traffic signals'),
             ('guesses', 'Estimates how far away they are'), ('predicts', 'Predicts if a collision is coming'), ('warns', 'Warns early with sound')]
    def setup(s):
        s.bg = solid_bg(W, H)
        s.c = card(s, photo(MEDIA + 'image-9-2.jpg'), 100, 200, 880, 670, 1.0, 1.12, (0.5, 0.5), (0.42, 0.45))
    def frame(s, t):
        f = s.bg.copy(); kb, x, y, m = s.c; put_card(f, kb.frame(t), x, y, m)
        put_text(f, 'My research in simple words', 100, 80, appear(t, 0.05), 20, k='b', size=62)
        put_text(f, 'Safe walking for visually impaired people', 104, 900, appear(t, 0.5), 14, k='isb', size=34, color=GOLD)
        y0 = 230
        for i, (word, lab) in enumerate(s.STEPS):
            a = appear(t, s.w(word) - 0.2)
            if a <= 0: continue
            cv2.circle(f, (1070, y0 + 36), 30, GOLD[::-1], -1, cv2.LINE_AA)
            put_text(f, str(i + 1), 1059, y0 + 10, a, k='ib', size=36, color=NAVY, shadow=False)
            put_text(f, lab, 1125, y0 + 8, a, 14, k='isb', size=36, max_w=700); y0 += 135 if len(lab) < 38 else 165
        return f

class Lesson(Scene):                   # v05..v08: what you can learn
    DATA = {'v05': ('1', 'Start with a real problem', 'How can a person who cannot see know what is in front of them?', 'img', MEDIA + 'image-9-1.jpg'),
            'v06': ('2', 'Don\u2019t wait to be perfect', 'Build a small version, test it and keep improving it.', 'img', MEDIA + 'image-14-1.png'),
            'v07': ('3', 'Say yes to every opportunity', 'An online contest from my laptop brought me to this stage.', 'clip', 30.0),
            'v08': ('4', 'Learn to present your work', 'A great idea wins only when people understand it.', 'img', CERT)}
    def setup(s):
        num, s.title, s.sub, kind, src = s.DATA[s.sid]; s.num = num
        img = clip_frame(src) if kind == 'clip' else photo(src)
        s.bg = blurred_bg(img, W, H, 0.28, tint_a=0.6)
        h_ = 620; w_ = int(min(820, h_ * img.shape[1] / img.shape[0])); h_ = int(w_ * img.shape[0] / img.shape[1]) if w_ == 820 else h_
        s.c = card(s, img, W - 100 - w_, (H - h_) // 2 + 40, w_, h_, 1.0, 1.08)
    def frame(s, t):
        f = s.bg.copy(); kb, x, y, m = s.c; put_card(f, kb.frame(t), x, y, m)
        if s.sid == 'v05': put_text(f, 'What can you learn from this?', 110, 110, appear(t, 0.05), 18, k='isb', size=40, color=TEAL)
        a = appear(t, 0.1 if s.sid != 'v05' else s.w('One') - 0.2)
        if a > 0:
            cv2.circle(f, (200, 420), int(90 * a), GOLD[::-1], -1, cv2.LINE_AA)
            nw, _ = text_size(s.num, k='b', size=110, shadow=False); put_text(f, s.num, 200 - nw // 2, 340, a, k='b', size=110, color=NAVY, shadow=False)
            put_text(f, s.title, 110, 560, a, 24, k='b', size=66, max_w=820)
            put_text(f, s.sub, 112, 740, appear(t, (s.w('Mine') if s.sid == 'v05' else 1.2) - 0.2), 16, k='isb', size=38, color=SOFT, max_w=800)
        return f

class TwoAwards(Scene):                # v09: FICCI + SOLETE in one week
    def setup(s):
        s.bg = solid_bg(W, H)
        s.l = card(s, photo('stage'), 110, 250, 820, 546, 1.0, 1.08, (0.45, 0.45))
        s.r = card(s, photo(CERT), 990, 250, 820, 546, 1.0, 1.08)
        s.tr = s.w('Two') - 0.2
    def frame(s, t):
        f = s.bg.copy()
        put_text(f, '2 national awards in 1 week', 110, 90, appear(t, s.tr), 24, k='b', size=72, color=GOLD)
        a = appear(t, 0.0, 0.5)
        kb, x, y, m = s.l; put_card(f, kb.frame(t), x, y + int((1 - a) * 30), m, a)
        put_text(f, '16 Dec  |  FICCI, New Delhi', 112, 820, a, k='b', size=38)
        put_text(f, '2nd Runner-Up for Story Teacher', 112, 875, a, k='isb', size=32, color=SOFT)
        kb, x, y, m = s.r; put_card(f, kb.frame(t), x, y + int((1 - a) * 30), m, a)
        b = appear(t, s.tr)
        put_text(f, '20 Dec  |  SOLETE, Vijayawada', 992, 820, a, k='b', size=38)
        put_text(f, 'Best Paper Presentation Award', 992, 875, a, k='isb', size=32, color=SOFT)
        return f

class End(Scene):                      # v10 + tail
    def setup(s):
        s.bg = solid_bg(W, H)
        s.c = card(s, photo(CERT), 1000, 160, 820, 615, 1.0, 1.06)
    def frame(s, t):
        f = s.bg.copy(); kb, x, y, m = s.c; put_card(f, kb.frame(t), x, y, m)
        put_text(f, 'Thank you', 110, 90, appear(t, 0.05), 24, k='b', size=92, color=GOLD)
        for i, (word, lab) in enumerate([('Solete', 'SOLETE, Society for Learning Technologies'), ('guide', 'My guide, Dr. K. S. Kuppusamy'), ('Department', 'Department of Computer Science, Pondicherry University')]):
            bullet(f, lab, 110, 250 + i * 80, appear(t, s.w(word) - 0.2), size=36, max_w=820)
        a = appear(t, s.w('If') - 0.2)
        if a > 0:
            blend(f, panel(850, 120, 26, (247, 179, 43, 240)), 110, 520 + (1 - a) * 20, a)
            put_text(f, 'If I can do this, so can you.', 150, 552 + (1 - a) * 20, a, k='b', size=46, color=NAVY, shadow=False)
        chip(f, 'Comment the problem you want to solve', 110, 690, appear(t, s.w('Comment') - 0.2), size=32)
        chip(f, 'Subscribe to TechVibe24', 110, 780, appear(t, s.w('subscribe') - 0.2), size=44, k='b', fill=(204, 0, 0, 245), outline=None, padx=34, pady=14)
        put_text(f, 'Made by P Om Shiva, M.Tech CSE (2nd year), Pondicherry University. Voiceover is AI-generated.', 112, 960, appear(t, 1.0), k='im', size=26, color=SOFT, max_w=1700)
        fo = (t - (s.dur - 1.0)) / 1.0
        if fo > 0: f = (f.astype(np.float32) * (1 - ease(fo))).astype(np.uint8)
        return f

PLAN = [('v01', Hook), ('v02', Intro), (None, Clip), ('v03', Paper), ('v04', Research), ('v05', Lesson), ('v06', Lesson),
        ('v07', Lesson), ('v08', Lesson), ('v09', TwoAwards), ('v10', End)]
scenes, t = [], 0.0
for i, (sid, C) in enumerate(PLAN):
    if sid is None:
        sc = C('clip', CLIPDUR + 0.3); sc.off = 0.0
    else:
        d = WD.dur(sid); off = LEAD if i == 0 else 0.0
        sc = C(sid, off + d + (TAIL if sid == 'v10' else GAP)); sc.off = off
    sc.start = t; sc.vstart = t + sc.off; scenes.append(sc); t += sc.dur
TOTAL = t
for sc in scenes: sc.setup()
def frame_at(T):
    i = max(k for k, sc in enumerate(scenes) if sc.start <= T + 1e-9); sc = scenes[i]; f = sc.frame(T - sc.start)
    if i + 1 < len(scenes):
        nx = scenes[i + 1]; k = (T - (nx.start - XF)) / XF
        if k > 0: f = cv2.addWeighted(f, 1 - ease(k), nx.frame(max(T - nx.start, 0)), ease(k), 0)
    return f

if '--stills' in sys.argv:
    os.makedirs(OUT, exist_ok=True)
    for T in [float(x) for x in sys.argv[sys.argv.index('--stills') + 1].split(',')]:
        cv2.imwrite(f'{OUT}/still_{T:07.2f}.jpg', frame_at(T), [cv2.IMWRITE_JPEG_QUALITY, 88])
    print('total', round(TOTAL, 2), {sc.sid: round(sc.start, 2) for sc in scenes}); sys.exit()

# ---------- audio ----------
def dec(p, ch=1):
    return np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'error', '-i', p, '-ac', str(ch), '-ar', '44100', '-f', 'f32le', '-']), np.float32)
SR = 44100; n = int(TOTAL * SR) + SR; voice = np.zeros(n, np.float32); orig = np.zeros(n, np.float32)
for sc in scenes:
    if sc.sid == 'clip':
        c = dec(CLIPA) * 0.6; i = int(sc.start * SR); orig[i:i + len(c)] += c[:n - i]
    else:
        v = dec(f'{VD}/{sc.sid}.mp3'); i = int(sc.vstart * SR); voice[i:i + len(v)] += v[:n - i]
hook = scenes[0]; c = dec(CLIPA); s0 = int(21.0 * SR); seg = c[s0:s0 + int(hook.dur * SR)] * 0.12
orig[:len(seg)] += seg[:n]
work = os.path.dirname(OUT) or '.'; mw = f'{work}/music_main.wav'
subprocess.run([sys.executable, '/home/claude/techvibe24-studio/ficv/music.py', str(TOTAL + 1), mw], check=True)
mus = dec(mw)[:n]; mus = np.pad(mus, (0, n - len(mus)))
env = np.convolve(np.abs(voice), np.ones(4410) / 4410, 'same')
gain = np.where(env > 0.01, 0.30, 0.62).astype(np.float32)
cl = scenes[2]; a0, a1 = int((cl.start - 0.5) * SR), int((cl.start + cl.dur + 0.3) * SR)
gain[a0:a1] = 0.0                                             # let the real stage sound play alone
gain = np.convolve(gain, np.ones(22050) / 22050, 'same')
mix = voice + orig + mus * 0.20 * gain
pre = f'{work}/mix_main_pre.wav'
with wave.open(pre, 'wb') as w_:
    w_.setnchannels(1); w_.setsampwidth(2); w_.setframerate(SR); w_.writeframes((np.clip(mix, -1, 1) * 32767).astype('<i2').tobytes())
m = subprocess.run(['ffmpeg', '-hide_banner', '-i', pre, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
st = json.loads(m[m.rindex('{'):]); aud = f'{work}/mix_main.wav'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', pre, '-af', f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={st['input_i']}:measured_TP={st['input_tp']}:measured_LRA={st['input_lra']}:measured_thresh={st['input_thresh']}:offset={st['target_offset']}:linear=true", '-ar', '48000', '-ac', '2', aud], check=True)
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', aud,
                      '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-c:a', 'aac', '-b:a', '192k', '-shortest', OUT], stdin=subprocess.PIPE)
N = int(TOTAL * FPS)
for k in range(N):
    p.stdin.write(frame_at(k / FPS).tobytes())
    if k % 900 == 0: print('frame', k, '/', N, flush=True)
p.stdin.close(); p.wait()
open(f'{work}/timeline_main.json', 'w').write(json.dumps({sc.sid: [round(sc.start, 3), round(sc.vstart, 3)] for sc in scenes} | {'total': TOTAL}))
print('done', OUT, round(TOTAL, 2))
