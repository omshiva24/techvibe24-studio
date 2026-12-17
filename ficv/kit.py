'''Drawing kit for the FICCI award video: photos with slow camera moves, cards, text and timing helpers.'''
import json, os, subprocess
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

U = '/mnt/user-data/uploads/'
PH = {'stage': U + '6c053ee7-image.jpg', 'stagewide': U + '815ee3c3-image.jpg', 'plaque': U + '15a4e9a2-image.jpg',
      'beside': U + 'f46d3a5a-image.jpg', 'board': U + '02d098f4-image.jpg', 'group': U + '886e63cc-image.jpg',
      'winners': U + '0e6a2223-image.jpg', 'certppl': U + '51daa7cd-image.jpg', 'cert': U + '5f85a23e-image.jpg'}
SS = '/home/claude/omshiva24/story-teacher/docs/screenshots/'
GF = '/usr/share/fonts/truetype/google-fonts/'; IF = '/usr/share/fonts/opentype/inter/'
FONT = {'b': GF + 'Poppins-Bold.ttf', 'm': GF + 'Poppins-Medium.ttf', 'r': GF + 'Poppins-Regular.ttf',
        'ib': IF + 'Inter-Bold.otf', 'isb': IF + 'Inter-SemiBold.otf', 'im': IF + 'Inter-Medium.otf'}
# colours (RGB): the summit's own blue, teal and saffron
NAVY = (16, 22, 64); INDIGO = (35, 48, 122); TEAL = (46, 196, 182); GOLD = (247, 179, 43); WHITE = (255, 255, 255)
SOFT = (214, 222, 255)

def ease(x):
    x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x)
def appear(t, t0, d=0.45): return ease((t - t0) / d)

_img = {}
def photo(key):
    if key not in _img:
        p = PH.get(key, key)
        im = cv2.imread(p, cv2.IMREAD_COLOR)
        if key == 'cert': im = cv2.rotate(im, cv2.ROTATE_90_COUNTERCLOCKWISE)
        _img[key] = im
    return _img[key]
def crop(im, x0, y0, x1, y1):
    h, w = im.shape[:2]; return im[int(y0 * h):int(y1 * h), int(x0 * w):int(x1 * w)].copy()

class KB:
    '''A photo seen through a w x h window with a slow zoom/pan. Centres are 0..1 of the photo.'''
    def __init__(self, im, w, h, z0=1.0, z1=1.08, c0=(0.5, 0.5), c1=None, dur=6.0, fit='cover'):
        self.w, self.h, self.z0, self.z1, self.c0, self.c1, self.dur = w, h, z0, z1, c0, c1 or c0, dur
        sh, sw = im.shape[:2]
        base = max(w / sw, h / sh) if fit == 'cover' else min(w / sw, h / sh)
        pre = min(1.0, base * max(z0, z1) * 1.15)          # shrink once so every frame is close to 1:1
        self.src = cv2.resize(im, (max(1, int(sw * pre)), max(1, int(sh * pre))), interpolation=cv2.INTER_AREA) if pre < 1 else im
        self.base = base / pre if pre < 1 else base; self.fit = fit
    def frame(self, t):
        a = ease(t / self.dur); z = self.z0 + (self.z1 - self.z0) * a
        cx = self.c0[0] + (self.c1[0] - self.c0[0]) * a; cy = self.c0[1] + (self.c1[1] - self.c0[1]) * a
        sh, sw = self.src.shape[:2]; s = self.base * z
        vw, vh = self.w / s, self.h / s
        px = cx * sw; py = cy * sh
        if self.fit == 'cover':
            px = min(max(px, vw / 2), sw - vw / 2); py = min(max(py, vh / 2), sh - vh / 2)
        M = np.float32([[s, 0, self.w / 2 - s * px], [0, s, self.h / 2 - s * py]])
        return cv2.warpAffine(self.src, M, (self.w, self.h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT101)

def blurred_bg(im, W, H, dark=0.42, tint=NAVY, tint_a=0.35):
    sh, sw = im.shape[:2]; s = max(W / 4 / sw, H / 4 / sh)
    small = cv2.resize(im, (int(sw * s) + 1, int(sh * s) + 1), interpolation=cv2.INTER_AREA)
    y = (small.shape[0] - H // 4) // 2; x = (small.shape[1] - W // 4) // 2
    small = small[y:y + H // 4, x:x + W // 4]
    small = cv2.GaussianBlur(small, (0, 0), 9)
    bg = cv2.resize(small, (W, H), interpolation=cv2.INTER_LINEAR).astype(np.float32) * dark
    bg = bg * (1 - tint_a) + np.array(tint[::-1], np.float32) * tint_a
    return np.clip(bg, 0, 255).astype(np.uint8)
def solid_bg(W, H, top=NAVY, bottom=(8, 10, 32)):
    g = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
    c = np.array(top[::-1], np.float32) * (1 - g) + np.array(bottom[::-1], np.float32) * g
    return np.repeat(c, W, 1).astype(np.uint8)

def rr_mask(w, h, r):
    m = Image.new('L', (w * 4, h * 4), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w * 4 - 1, h * 4 - 1], r * 4, fill=255)
    return np.asarray(m.resize((w, h), Image.LANCZOS), np.float32)[..., None] / 255.0
def shadow_into(bg, x, y, w, h, r=28, blur=28, strength=0.55, off=14):
    H, W = bg.shape[:2]; m = np.zeros((H, W), np.float32)
    cv2.rectangle(m, (x + 6, y + off), (x + w - 6, y + h + off), 1.0, -1)
    m = cv2.GaussianBlur(m, (0, 0), blur)[..., None] * strength
    bg[:] = (bg.astype(np.float32) * (1 - m)).astype(np.uint8)
def put_card(dst, content, x, y, mask, a=1.0):
    h, w = content.shape[:2]; roi = dst[y:y + h, x:x + w]
    m = mask[:roi.shape[0], :roi.shape[1]] * a
    roi[:] = (roi.astype(np.float32) * (1 - m) + content[:roi.shape[0], :roi.shape[1]].astype(np.float32) * m).astype(np.uint8)

def blend(dst, lay, x, y, a=1.0):
    if a <= 0.003: return
    h, w = lay.shape[:2]; x, y = int(round(x)), int(round(y))
    x0, y0 = max(x, 0), max(y, 0); x1, y1 = min(x + w, dst.shape[1]), min(y + h, dst.shape[0])
    if x1 <= x0 or y1 <= y0: return
    l = lay[y0 - y:y1 - y, x0 - x:x1 - x]; al = l[..., 3:4].astype(np.float32) * (a / 255.0)
    roi = dst[y0:y1, x0:x1]
    roi[:] = (roi.astype(np.float32) * (1 - al) + l[..., :3].astype(np.float32) * al).astype(np.uint8)

def to_bgra(im):
    a = np.asarray(im.convert('RGBA')); return np.ascontiguousarray(a[..., [2, 1, 0, 3]])
def _font(k, size): return ImageFont.truetype(FONT[k], size)
def wrap(text, f, max_w):
    out = []
    for para in text.split('\n'):
        line = ''
        for wd in para.split(' '):
            tr = (line + ' ' + wd).strip()
            if f.getlength(tr) <= max_w or not line: line = tr
            else: out.append(line); line = wd
        out.append(line)
    return out
_tl = {}
def text(s, k='b', size=60, color=WHITE, max_w=None, lh=1.18, shadow=True, align='left', stroke=0, stroke_color=(0, 0, 0)):
    key = (s, k, size, color, max_w, lh, shadow, align, stroke)
    if key in _tl: return _tl[key]
    f = _font(k, size); lines = wrap(s, f, max_w) if max_w else s.split('\n')
    asc, desc = f.getmetrics(); lhp = int(size * lh)
    tw = int(max(f.getlength(l) for l in lines)) + 2 * stroke + 4
    th = lhp * (len(lines) - 1) + asc + desc + 2 * stroke + 4
    pad = 24 if shadow else 0
    im = Image.new('RGBA', (tw + 2 * pad, th + 2 * pad), (0, 0, 0, 0))
    if shadow:
        sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(sh)
        for i, l in enumerate(lines):
            lx = pad + stroke + (tw - f.getlength(l) if align == 'right' else (tw - f.getlength(l)) / 2 if align == 'center' else 0)
            d.text((lx, pad + stroke + i * lhp + 4), l, font=f, fill=(0, 0, 0, 170), stroke_width=stroke, stroke_fill=(0, 0, 0, 170))
        im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(8)))
    d = ImageDraw.Draw(im)
    for i, l in enumerate(lines):
        lx = pad + stroke + (tw - f.getlength(l) if align == 'right' else (tw - f.getlength(l)) / 2 if align == 'center' else 0)
        d.text((lx, pad + stroke + i * lhp), l, font=f, fill=color, stroke_width=stroke, stroke_fill=stroke_color)
    arr = to_bgra(im); _tl[key] = (arr, pad); return arr, pad
def put_text(dst, s, x, y, a=1.0, rise=0.0, **kw):
    '''Draw text with its top-left at (x, y); rise slides it up as it appears.'''
    arr, pad = text(s, **kw); blend(dst, arr, x - pad, y - pad + (1 - a) * rise, a); return arr.shape[1] - 2 * pad, arr.shape[0] - 2 * pad
def text_size(s, **kw):
    arr, pad = text(s, **kw); return arr.shape[1] - 2 * pad, arr.shape[0] - 2 * pad

_pl = {}
def panel(w, h, r=22, fill=(16, 22, 64, 215), outline=None, width=2):
    key = (w, h, r, fill, outline, width)
    if key not in _pl:
        im = Image.new('RGBA', (w * 2, h * 2), (0, 0, 0, 0))
        ImageDraw.Draw(im).rounded_rectangle([0, 0, w * 2 - 1, h * 2 - 1], r * 2, fill=fill, outline=outline, width=width * 2)
        _pl[key] = to_bgra(im.resize((w, h), Image.LANCZOS))
    return _pl[key]
def bottom_shade(dst, h0, strength=0.85, power=1.4):
    H = dst.shape[0]; g = np.linspace(0, 1, h0, dtype=np.float32) ** power * strength
    roi = dst[H - h0:]; roi[:] = (roi.astype(np.float32) * (1 - g[:, None, None])).astype(np.uint8)
def left_shade(dst, w0, strength=0.8):
    g = np.linspace(1, 0, w0, dtype=np.float32) ** 1.3 * strength
    roi = dst[:, :w0]; roi[:] = (roi.astype(np.float32) * (1 - g[None, :, None])).astype(np.uint8)

def browser_frame(shot, w):
    '''A screenshot inside a simple browser window, returned as BGR plus its rounded mask.'''
    sh, sw = shot.shape[:2]; bar = int(w * 0.035); h = int(w * sh / sw) + bar
    im = np.zeros((h, w, 3), np.uint8); im[:] = (246, 242, 240)
    im[bar:] = cv2.resize(shot, (w, h - bar), interpolation=cv2.INTER_AREA)
    for i, c in enumerate([(95, 95, 255), (80, 190, 255), (90, 200, 120)]):
        cv2.circle(im, (int(bar * 0.8 + i * bar * 0.7), bar // 2), max(4, bar // 6), c, -1, cv2.LINE_AA)
    return im, rr_mask(w, h, 16)
def phone_frame(shot, h):
    sh, sw = shot.shape[:2]; bz = int(h * 0.022); ih = h - 2 * bz; iw = int(ih * sw / sh); w = iw + 2 * bz
    im = np.zeros((h, w, 3), np.uint8); im[:] = (28, 24, 22)
    inner = cv2.resize(shot, (iw, ih), interpolation=cv2.INTER_AREA)
    m = rr_mask(iw, ih, int(w * 0.09)); roi = im[bz:bz + ih, bz:bz + iw]
    roi[:] = (roi * (1 - m) + inner * m).astype(np.uint8)
    return im, rr_mask(w, h, int(w * 0.12))

def dur_of(path):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path]).decode())
class Words:
    def __init__(self, words_json, voice_dir):
        self.w = json.load(open(words_json)); self.dir = voice_dir
    def dur(self, sid): return dur_of(f'{self.dir}/{sid}.mp3')
    def at(self, sid, word, n=1):
        '''Start time (s) of the n-th word in segment sid that starts with `word`.'''
        k = 0
        for t, s, e in self.w[sid]['words']:
            if t.strip('.,!?:;').lower().startswith(word.lower()):
                k += 1
                if k == n: return s
        raise KeyError(f'{sid}: {word}')
