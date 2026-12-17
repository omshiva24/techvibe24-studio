'''Thumbnail: receiving the award from the Honourable LG of Delhi.
python ficv/thumb.py OUT.jpg MASK.png   (MASK: a cut-out mask of the stage photo, white = people)'''
import os, sys, math
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops
sys.path.insert(0, os.path.dirname(__file__))
from kit import PH, _font, NAVY, GOLD, TEAL, WHITE

W, H = 1280, 720
OUT, MASK = sys.argv[1], sys.argv[2]
rng = np.random.default_rng(24)

# ---- background: deep blue with a spotlight behind the stage group, gold rays, sparkles
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
t = xx / W
base = np.stack([12 + 20 * t, 18 + 40 * t, 70 + 110 * t], -1)                       # RGB, navy -> royal blue
d = np.sqrt(((xx - 930) / 520) ** 2 + ((yy - 300) / 420) ** 2)
spot = np.clip(1 - d, 0, 1) ** 1.6
base = base + spot[..., None] * np.array([90, 120, 170], np.float32)
vign = np.clip(1 - 0.55 * np.sqrt(((xx - 640) / 900) ** 2 + ((yy - 360) / 560) ** 2), 0.35, 1)
bg = Image.fromarray(np.clip(base * vign[..., None], 0, 255).astype(np.uint8)).convert('RGBA')
rays = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(rays); cx, cy = 960, 470
for k in range(18):
    a0 = -math.pi + k * (2 * math.pi / 18) + 0.08; a1 = a0 + 0.07
    dr.polygon([(cx, cy), (cx + 1600 * math.cos(a0), cy + 1600 * math.sin(a0)), (cx + 1600 * math.cos(a1), cy + 1600 * math.sin(a1))], fill=(255, 214, 110, 34))
bg = Image.alpha_composite(bg, rays.filter(ImageFilter.GaussianBlur(6)))
spark = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(spark)
for _ in range(70):
    x, y = rng.uniform(0, W), rng.uniform(0, H * 0.75); r = rng.uniform(1.2, 3.4)
    c = (255, 220, 120, int(rng.uniform(90, 200))) if rng.random() < 0.7 else (255, 255, 255, int(rng.uniform(80, 170)))
    ds.ellipse([x - r, y - r, x + r, y + r], fill=c)
bg = Image.alpha_composite(bg, spark.filter(ImageFilter.GaussianBlur(0.6)))

# ---- cut-out of Om Shiva, the LG and the plaque, with a white outline
src = Image.open(PH['stage']).convert('RGB'); m = np.asarray(Image.open(MASK).convert('L'), np.float32) / 255
m = np.clip((m - 0.35) / 0.3, 0, 1); m = m * m * (3 - 2 * m)
n_, lab, st, _ = cv2.connectedComponentsWithStats((m > 0.2).astype(np.uint8), 8)
m = m * (lab == 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA])))          # keep only the people, drop stray specks
x0, y0, x1, y1 = 10, 110, 1060, 820; s = 0.82
cw, ch = int((x1 - x0) * s), int((y1 - y0) * s)
rgb = src.crop((x0, y0, x1, y1)).resize((cw, ch), Image.LANCZOS)
rgb = Image.fromarray(cv2.convertScaleAbs(np.asarray(rgb), alpha=1.07, beta=3))
al = cv2.resize(m[y0:y1, x0:x1], (cw, ch), interpolation=cv2.INTER_AREA)
fade = np.clip((ch - 1 - np.arange(ch, dtype=np.float32)) / 70, 0, 1)[:, None]          # melt the bottom edge
px, py = W - cw, H - ch
def layer(alpha, color=None, img=None):
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    a = Image.fromarray((np.clip(alpha, 0, 1) * 255).astype(np.uint8))
    body = Image.new('RGBA', (cw, ch), color) if color else img.convert('RGBA')
    body.putalpha(a); L.paste(body, (px, py), body); return L
outline = cv2.dilate((al > 0.5).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))).astype(np.float32)
outline = cv2.GaussianBlur(outline, (0, 0), 1.2) * fade
glow = cv2.GaussianBlur(outline, (0, 0), 14) * 0.85
bg = Image.alpha_composite(bg, layer(glow, (255, 210, 90, 255)))
bg = Image.alpha_composite(bg, layer(outline, (255, 255, 255, 255)))
bg = Image.alpha_composite(bg, layer(al * fade, img=rgb))
# a glint on the plaque
gx, gy = px + (755 - x0) * s, py + (585 - y0) * s
gl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dg = ImageDraw.Draw(gl)
for r, a_ in ((60, 40), (30, 70), (12, 140)): dg.ellipse([gx - r - 40, gy - r - 50, gx + r - 40, gy + r - 50], fill=(255, 240, 190, a_))
dg.polygon([(gx - 40, gy - 50 - 46), (gx - 34, gy - 56), (gx - 40, gy - 50 + 46), (gx - 46, gy - 56)], fill=(255, 255, 255, 230))
dg.polygon([(gx - 40 - 46, gy - 50), (gx - 46, gy - 44), (gx - 40 + 46, gy - 50), (gx - 46, gy - 56)], fill=(255, 255, 255, 230))
bg = Image.alpha_composite(bg, gl.filter(ImageFilter.GaussianBlur(2)))
# darken the left so the words stand out
lg = np.clip(1 - xx[:1] / 620, 0, 1) ** 1.3 * 0.55
dark = Image.fromarray(np.repeat((lg * 255).astype(np.uint8), H, 0))
bg = Image.composite(Image.new('RGBA', (W, H), (6, 8, 30, 255)), bg, dark)

# ---- words
def grad_text(s_, size, top, bottom, xy, stroke=5):
    f = _font('b', size); L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(L)
    dl.text(xy, s_, font=f, fill=(255, 255, 255, 255)); bb = L.getbbox()
    g = np.zeros((H, W, 4), np.uint8); k = np.clip((np.arange(H) - bb[1]) / max(1, bb[3] - bb[1]), 0, 1)[:, None]
    g[..., :3] = (np.array(top) * (1 - k[..., None]) + np.array(bottom) * k[..., None]).astype(np.uint8); g[..., 3] = np.asarray(L)[..., 3]
    S = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(S).text(xy, s_, font=f, fill=(8, 10, 34, 255), stroke_width=stroke, stroke_fill=(8, 10, 34, 255))
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).text((xy[0] + 7, xy[1] + 9), s_, font=f, fill=(0, 0, 0, 190), stroke_width=stroke)
    return [sh.filter(ImageFilter.GaussianBlur(7)), S, Image.fromarray(g)]
for L in grad_text('2nd', 196, (255, 236, 140), (247, 160, 20), (40, 4), 6): bg = Image.alpha_composite(bg, L)
for L in grad_text('RUNNER-UP', 88, (255, 255, 255), (220, 228, 255), (44, 226), 5): bg = Image.alpha_composite(bg, L)
for L in grad_text('FICCI 2026', 76, (120, 240, 228), (46, 196, 182), (46, 338), 5): bg = Image.alpha_composite(bg, L)
# pill: received from the Honourable LG of Delhi
d = ImageDraw.Draw(bg); f1 = _font('b', 30); f2 = _font('b', 47)
l1, l2 = 'RECEIVED FROM THE', 'HONOURABLE LG OF DELHI'
pw = int(max(f1.getlength(l1), f2.getlength(l2))) + 70; bx, by, bh = 34, 520, 160
sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([bx + 6, by + 10, bx + pw + 6, by + bh + 10], 30, fill=(0, 0, 0, 170))
bg = Image.alpha_composite(bg, sh.filter(ImageFilter.GaussianBlur(9)))
pill = np.zeros((bh, pw, 4), np.uint8); k = np.linspace(0, 1, bh)[:, None]
pill[..., :3] = (np.array([255, 222, 92]) * (1 - k[..., None]) + np.array([244, 160, 24]) * k[..., None]).astype(np.uint8)
pm = Image.new('L', (pw, bh), 0); ImageDraw.Draw(pm).rounded_rectangle([0, 0, pw - 1, bh - 1], 30, fill=255); pill[..., 3] = np.asarray(pm)
P = Image.fromarray(pill); bg.paste(P, (bx, by), P)
d = ImageDraw.Draw(bg); d.rounded_rectangle([bx, by, bx + pw, by + bh], 30, outline=(255, 250, 220), width=3)
d.text((bx + 35, by + 22), l1, font=f1, fill=(16, 22, 64)); d.text((bx + 35, by + 64), l2, font=f2, fill=(16, 22, 64))
bg.convert('RGB').save(OUT, quality=95)
print('thumb', OUT)
