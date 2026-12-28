'''Notes PDF and thumbnail for Day 1.   python g1v/make_extras.py PAGES_DIR OUT_DIR'''
import glob, json, os, subprocess, sys
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); PD, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
pages = sorted(glob.glob(f'{PD}/page_*.png'))
imgs = [Image.open(p).convert('RGB') for p in pages]
imgs[0].save(f'{OUT}/GATE_CSE_40_Days_Day_01_Logic_Handwritten_Notes.pdf', save_all=True, append_images=imgs[1:], resolution=150, quality=85)
tl = json.load(open(f'{HERE}/build/tl.json'))
pg = [p for p in tl['pages'] if p['title'].startswith('All and Some')][0]
Image.open(f"{PD}/page_{pg['i']:03d}.png").convert('RGB').crop((150, 40, 1350, 720)).save(f'{HERE}/thumb/page.png')
subprocess.run(['node', f'{HERE}/thumb/thumb.mjs', f'{OUT}/GATE_CSE_40_Days_Day_01_Thumbnail.jpg'], check=True)
print('pdf pages', len(imgs))
