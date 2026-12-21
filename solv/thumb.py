'''Thumbnail: 2 national awards in 1 week.   python solv/thumb.py OUT.jpg PLAQUE_MASK.png'''
import math, os, sys
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'ficv'))
from kit import _font, NAVY, GOLD, TEAL
W, H = 1280, 720; rng = np.random.default_rng(3)
OUT, MASK = sys.argv[1], sys.argv[2]
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); t = xx / W
base = np.stack([10 + 22 * t, 16 + 44 * t, 60 + 120 * t], -1)
d = np.sqrt(((xx - 900) / 560) ** 2 + ((yy - 320) / 420) ** 2); base += (np.clip(1 - d, 0, 1) ** 1.6)[..., None] * np.array([90, 120, 170], np.float32)
bg = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert('RGBA')
rays = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(rays); cx, cy = 930, 420
for k in range(18):
    a0 = -math.pi + k * (2 * math.pi / 18) + 0.08; a1 = a0 + 0.07
    dr.polygon([(cx, cy), (cx + 1600 * math.cos(a0), cy + 1600 * math.sin(a0)), (cx + 1600 * math.cos(a1), cy + 1600 * math.sin(a1))], fill=(255, 214, 110, 32))
bg = Image.alpha_composite(bg, rays.filter(ImageFilter.GaussianBlur(6)))
sp = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(sp)
for _ in range(70):
    x, y, r = rng.uniform(0, W), rng.uniform(0, H * 0.8), rng.uniform(1.2, 3.2); ds.ellipse([x - r, y - r, x + r, y + r], fill=(255, 220, 120, int(rng.uniform(80, 190))))
bg = Image.alpha_composite(bg, sp)
# the SOLETE trophy and certificate as a tilted photo card
cert = Image.open('/home/claude/sol_work/cert_safe.jpg').convert('RGB')   # paper title blurred
cw = 470; ch = int(cw * cert.height / cert.width)
c = ImageEnhance.Contrast(cert.resize((cw, ch), Image.LANCZOS)).enhance(1.08)
frame = Image.new('RGBA', (cw + 20, ch + 20), (255, 255, 255, 255)); frame.paste(c, (10, 10))
frame = frame.rotate(-7, expand=True, resample=Image.BICUBIC)
shd = Image.new('RGBA', (W, H), (0, 0, 0, 0)); fx, fy = 540, 240
sm = Image.new('RGBA', frame.size, (0, 0, 0, 170)); sm.putalpha(frame.split()[3].point(lambda v: int(v * 0.65)))
shd.paste(sm, (fx + 10, fy + 16), sm); bg = Image.alpha_composite(bg, shd.filter(ImageFilter.GaussianBlur(10)))
bg.paste(frame, (fx, fy), frame)
# Om Shiva with the FICCI plaque, cut out, white outline + gold glow
src = Image.open('/mnt/user-data/uploads/2db9f023-image.jpg').convert('RGB')
m = np.asarray(Image.open(MASK).convert('L'), np.float32) / 255
m = np.clip((m - 0.35) / 0.3, 0, 1); m = m * m * (3 - 2 * m)
n_, lab, st, _ = cv2.connectedComponentsWithStats((m > 0.2).astype(np.uint8), 8); m = m * (lab == 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA])))
x0, y0, x1, y1 = 120, 10, 820, 960; s = H / (y1 - y0) * 1.0
pw, ph = int((x1 - x0) * s), H
rgb = ImageEnhance.Brightness(src.crop((x0, y0, x1, y1)).resize((pw, ph), Image.LANCZOS)).enhance(1.08)
al = cv2.resize(m[y0:y1, x0:x1], (pw, ph), interpolation=cv2.INTER_AREA)
fade = np.clip((ph - 1 - np.arange(ph, dtype=np.float32)) / 50, 0, 1)[:, None]
px, py = W - pw + 10, 0
def layer(alpha, color=None, img=None):
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); a = Image.fromarray((np.clip(alpha, 0, 1) * 255).astype(np.uint8))
    b = Image.new('RGBA', (pw, ph), color) if color else img.convert('RGBA'); b.putalpha(a); L.paste(b, (px, py), b); return L
ol = cv2.GaussianBlur(cv2.dilate((al > 0.5).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))).astype(np.float32), (0, 0), 1.2) * fade
bg = Image.alpha_composite(bg, layer(cv2.GaussianBlur(ol, (0, 0), 14) * 0.85, (255, 210, 90, 255)))
bg = Image.alpha_composite(bg, layer(ol, (255, 255, 255, 255)))
bg = Image.alpha_composite(bg, layer(al * fade, img=rgb))
# darken the left for the words
lg = np.clip(1 - xx[:1] / 560, 0, 1) ** 1.3 * 0.6
bg = Image.composite(Image.new('RGBA', (W, H), (6, 8, 30, 255)), bg, Image.fromarray(np.repeat((lg * 255).astype(np.uint8), H, 0)))
def big(s_, size, top, bottom, xy, stroke=5):
    f = _font('b', size); L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(L).text(xy, s_, font=f, fill=(255, 255, 255, 255)); bb = L.getbbox()
    g = np.zeros((H, W, 4), np.uint8); k = np.clip((np.arange(H) - bb[1]) / max(1, bb[3] - bb[1]), 0, 1)[:, None]
    g[..., :3] = (np.array(top) * (1 - k[..., None]) + np.array(bottom) * k[..., None]).astype(np.uint8); g[..., 3] = np.asarray(L)[..., 3]
    S = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(S).text(xy, s_, font=f, fill=(8, 10, 34, 255), stroke_width=stroke, stroke_fill=(8, 10, 34, 255))
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).text((xy[0] + 6, xy[1] + 8), s_, font=f, fill=(0, 0, 0, 190), stroke_width=stroke)
    return [sh.filter(ImageFilter.GaussianBlur(7)), S, Image.fromarray(g)]
for L in big('2 NATIONAL', 104, (255, 236, 140), (247, 160, 20), (36, 40), 6): bg = Image.alpha_composite(bg, L)
for L in big('AWARDS', 120, (255, 255, 255), (220, 228, 255), (36, 160), 6): bg = Image.alpha_composite(bg, L)
for L in big('IN 1 WEEK', 92, (120, 240, 228), (46, 196, 182), (40, 300), 5): bg = Image.alpha_composite(bg, L)
d = ImageDraw.Draw(bg); f = _font('b', 40); lab = 'BEST PAPER AWARD'; tw = f.getlength(lab)
d.rounded_rectangle([40, 560, 40 + tw + 56, 560 + 76], 24, fill=GOLD, outline=(255, 250, 220), width=3); d.text((68, 572), lab, font=f, fill=NAVY)
bg.convert('RGB').save(OUT, quality=95); print('thumb', OUT)
