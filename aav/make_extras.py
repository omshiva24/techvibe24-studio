'''Thumbnail (1280x720) and notes PDF for the Analysis of Algorithms video.   python aav/make_extras.py PAGES_DIR OUT_DIR'''
import glob, os, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); PD, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
F = lambda n, s: ImageFont.truetype(f'{HERE}/fonts/{n}', s)
pages = sorted(glob.glob(f'{PD}/page_*.png'))
# ---- notes PDF
imgs = [Image.open(p).convert('RGB') for p in pages]
imgs[0].save(f'{OUT}/Analysis_of_Algorithms_Handwritten_Notes_TechVibe24.pdf', save_all=True, append_images=imgs[1:], resolution=150, quality=85)
# ---- thumbnail
def fitF(txt, name, size, maxw):
    while F(name, size).getlength(txt) > maxw: size -= 2
    return F(name, size)
paper = Image.new('RGB', (1280, 720), (251, 248, 239)); d0 = ImageDraw.Draw(paper)
for k in range(12): d0.line([(0, 100 + 52 * k), (1280, 100 + 52 * k)], fill=(176, 200, 232), width=2)
d0.line([(96, 0), (96, 720)], fill=(232, 150, 150), width=2)
base = paper.convert('RGBA')
def phone(src, h, rot):
    im = Image.open(f'{HERE}/shots/{src}').convert('RGB'); w = round(h * im.width / im.height); im = im.resize((w, h), Image.LANCZOS)
    pad = 9; fr = Image.new('RGBA', (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0)); ImageDraw.Draw(fr).rounded_rectangle([0, 0, fr.width - 1, fr.height - 1], radius=34, fill=(26, 29, 38, 255))
    mask = Image.new('L', im.size, 0); ImageDraw.Draw(mask).rounded_rectangle([0, 0, w - 1, h - 1], radius=26, fill=255); fr.paste(im, (pad, pad), mask)
    return fr.rotate(rot, expand=True, resample=Image.BICUBIC)
def place(im, x, y):
    sh = Image.new('RGBA', base.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 120), (x + 14, y + 18), im.split()[3])
    base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14))); base.alpha_composite(im, (x, y))
place(phone('v_expenses.png', 560, 7), 735, 120)
place(phone('v_settle.png', 600, -6), 925, 60)
d = ImageDraw.Draw(base)
d.text((60, 172), 'VIBE', font=F('Anton.ttf', 150), fill=(16, 24, 58), anchor='ls')
d.text((60, 318), 'CODING', font=fitF('CODING', 'Anton.ttf', 150, 640), fill=(163, 23, 43), anchor='ls')
d.text((62, 392), 'BUILD REAL APPS WITH AI', font=fitF('BUILD REAL APPS WITH AI', 'Anton.ttf', 62, 640), fill=(16, 24, 58), anchor='ls')
d.rounded_rectangle([60, 418, 420, 503], radius=14, fill=(214, 34, 46))
d.text((240, 461), 'ONE SHOT', font=F('Anton.ttf', 64), fill=(255, 255, 255), anchor='mm')
d.rectangle([60, 530, 700, 574], fill=(255, 232, 64))
d.text((68, 564), 'Real app built live + prompts + security', font=fitF('Real app built live + prompts + security', 'Kalam-Bold.ttf', 34, 620), fill=(30, 30, 36), anchor='ls')
d.text((62, 616), 'Claude Code · Cursor · Codex · Antigravity · Lovable', font=fitF('Claude Code · Cursor · Codex · Antigravity · Lovable', 'Kalam-Bold.ttf', 30, 660), fill=(22, 50, 168), anchor='ls')
d.rounded_rectangle([60, 640, 330, 700], radius=30, fill=(10, 14, 24))
d.ellipse([68, 648, 112, 692], fill=(46, 230, 255)); d.polygon([(84, 658), (84, 682), (102, 670)], fill=(255, 255, 255))
f = F('SpaceGrotesk.ttf', 28)
try: f.set_variation_by_axes([700])
except Exception: pass
d.text((124, 671), '@TECHVIBE24', font=f, fill=(255, 255, 255), anchor='lm')
base.convert('RGB').save(f'{OUT}/Analysis_of_Algorithms_Thumbnail.jpg', quality=92)
print('pdf pages', len(imgs), 'thumbnail ok')
