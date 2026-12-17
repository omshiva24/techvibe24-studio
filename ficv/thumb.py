'''Thumbnail: receiving the award from the Lt. Governor of Delhi.   python ficv/thumb.py OUT.jpg'''
import os, sys
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(__file__))
from kit import photo, _font, NAVY, GOLD, TEAL, WHITE

W, H = 1280, 720
src = cv2.cvtColor(photo('stage'), cv2.COLOR_BGR2RGB)
# right part: Om Shiva, the LG and the plaque
x0, y0, x1 = 95, 95, 1075; pw = 820; s = pw / (x1 - x0); ph = H
sy1 = int(y0 + ph / s)
part = cv2.resize(src[y0:sy1, x0:x1], (pw, ph), interpolation=cv2.INTER_AREA)
part = cv2.convertScaleAbs(part, alpha=1.08, beta=4)               # a little more punch
canvas = np.zeros((H, W, 3), np.float32)
g = np.linspace(0, 1, H, dtype=np.float32)[:, None]
for c in range(3): canvas[..., c] = NAVY[c] * (1 - g) + 6 * g
px = W - pw
feather = np.clip((np.arange(pw, dtype=np.float32) - 0) / 170, 0, 1)[None, :, None]
canvas[:, px:] = canvas[:, px:] * (1 - feather) + part.astype(np.float32) * feather
im = Image.fromarray(canvas.clip(0, 255).astype(np.uint8)).convert('RGBA')

def txt(layer, xy, s, k, size, fill, stroke=0, sc=(0, 0, 0)):
    ImageDraw.Draw(layer).text(xy, s, font=_font(k, size), fill=fill, stroke_width=stroke, stroke_fill=sc)
sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); fg = Image.new('RGBA', im.size, (0, 0, 0, 0))
for L, off, col in ((sh, 6, (0, 0, 0, 200)), (fg, 0, None)):
    txt(L, (44 + off, 30 + off), '2nd', 'b', 178, col or GOLD)
    txt(L, (48 + off, 228 + off), 'RUNNER-UP', 'b', 86, col or WHITE)
    txt(L, (50 + off, 338 + off), 'FICCI 2026', 'b', 74, col or TEAL)
im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(7))); im = Image.alpha_composite(im, fg)
# bottom pill
d = ImageDraw.Draw(im); f = _font('b', 50); lab = 'AWARD FROM DELHI LG'
tw = f.getlength(lab); bx, by, bh = 40, 560, 96
d.rounded_rectangle([bx, by, bx + tw + 64, by + bh], 26, fill=GOLD)
d.text((bx + 32, by + 14), lab, font=f, fill=NAVY)
im.convert('RGB').save(sys.argv[1], quality=94)
print('thumb', sys.argv[1])
