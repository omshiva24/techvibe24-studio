'''Thumbnail (1280x720) and notes PDF for the How to Make Tech Projects video.   python wtv/make_extras.py PAGES_DIR OUT_DIR'''
import glob, os, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); PD, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
F = lambda n, s: ImageFont.truetype(f'{HERE}/fonts/{n}', s)
pages = sorted(glob.glob(f'{PD}/page_*.png'))
# ---- notes PDF
imgs = [Image.open(p).convert('RGB') for p in pages]
imgs[0].save(f'{OUT}/How_To_Make_Tech_Projects_Handwritten_Notes_TechVibe24.pdf', save_all=True, append_images=imgs[1:], resolution=150, quality=85)
# ---- thumbnail
import json
def find(title):
    tl = json.load(open(f'{HERE}/build/tl.json'))
    for pg in tl['pages']:
        if pg['title'] == title: return Image.open(f'{PD}/page_{pg["i"]:03d}.png').convert('RGB')
    raise SystemExit(f'page not found: {title}')
def fitF(txt, name, size, maxw):
    while F(name, size).getlength(txt) > maxw: size -= 2
    return F(name, size)
paper = Image.new('RGB', (1280, 720), (251, 248, 239)); d0 = ImageDraw.Draw(paper)
for k in range(12): d0.line([(0, 100 + 52 * k), (1280, 100 + 52 * k)], fill=(176, 200, 232), width=2)
d0.line([(96, 0), (96, 720)], fill=(232, 150, 150), width=2)
base = paper.convert('RGBA')
def card(img, box, w, rot):
    c = img.crop(box); c = c.resize((w, int(w * c.height / c.width)), Image.LANCZOS)
    bd = Image.new('RGB', (c.width + 16, c.height + 16), (255, 255, 255)); bd.paste(c, (8, 8))
    return bd.convert('RGBA').rotate(rot, expand=True, resample=Image.BICUBIC)
def place(im, x, y):
    sh = Image.new('RGBA', base.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 110), (x + 14, y + 18), im.split()[3])
    base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14))); base.alpha_composite(im, (x, y))
app = Image.open(f'{HERE}/shots/app_sample.png').convert('RGB'); ph = Image.open(f'{HERE}/shots/mobile_cards.png').convert('RGB')
c1 = card(app, (0, 0, app.width, app.height), 600, 4)
c2 = card(ph, (0, 0, ph.width, 1180), 250, -6)
place(c1, 650, 70); place(c2, 990, 262)
d = ImageDraw.Draw(base)
d.text((60, 150), 'HOW TO MAKE', font=fitF('HOW TO MAKE', 'Anton.ttf', 130, 590), fill=(16, 24, 58), anchor='ls')
d.text((60, 280), 'TECH PROJECTS', font=fitF('TECH PROJECTS', 'Anton.ttf', 130, 590), fill=(22, 60, 190), anchor='ls')
d.rounded_rectangle([60, 312, 330, 400], radius=14, fill=(214, 34, 46))
d.text((195, 356), '8 STEPS', font=F('Anton.ttf', 64), fill=(255, 255, 255), anchor='mm')
fk = F('Kalam-Bold.ttf', 38); d.text((350, 376), 'idea', font=fk, fill=(16, 24, 58), anchor='ls')
xa = 350 + fk.getlength('idea') + 10; d.line([(xa, 362), (xa + 40, 362)], fill=(204, 36, 40), width=6); d.polygon([(xa + 38, 351), (xa + 58, 362), (xa + 38, 373)], fill=(204, 36, 40))
d.text((xa + 68, 376), 'live app', font=fk, fill=(16, 24, 58), anchor='ls')
d.rectangle([60, 440, 610, 486], fill=(255, 232, 64))
d.text((66, 476), 'Real proof: a brand-new app, built + live', font=fitF('Real proof: a brand-new app, built + live', 'Kalam-Bold.ttf', 34, 536), fill=(30, 30, 36), anchor='ls')
d.text((62, 570), 'Stop copying to-do lists!', font=fitF('Stop copying to-do lists!', 'Kalam-Bold.ttf', 48, 600), fill=(204, 36, 40), anchor='ls')
d.rounded_rectangle([60, 625, 330, 685], radius=30, fill=(10, 14, 24))
d.ellipse([68, 633, 112, 677], fill=(46, 230, 255)); d.polygon([(84, 643), (84, 667), (102, 655)], fill=(255, 255, 255))
f = F('SpaceGrotesk.ttf', 28)
try: f.set_variation_by_axes([700])
except Exception: pass
d.text((124, 656), '@TECHVIBE24', font=f, fill=(255, 255, 255), anchor='lm')
base.convert('RGB').save(f'{OUT}/How_To_Make_Tech_Projects_Thumbnail.jpg', quality=92)
print('pdf pages', len(imgs), 'thumbnail ok')
