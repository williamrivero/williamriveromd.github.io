#!/usr/bin/env python3
"""Convert Codex PNGs (tools/kitchen/art/*.png) into site webp sizes and build the Kidney Kitchen OG card
(new kidney-in-hand logo, images/brand-rcm-logo-pdf.png). Run from the repo root."""
import os, sys
from PIL import Image, ImageDraw, ImageFont
ART = sys.argv[1] if len(sys.argv) > 1 else 'tools/kitchen/art'
OUT = 'images/kitchen'; os.makedirs(OUT, exist_ok=True)
import glob
NAMES = sys.argv[2:] or sorted(os.path.basename(f)[:-4] for f in glob.glob(os.path.join(ART, 'kk-*.png')))
for name in NAMES:
    src = os.path.join(ART, name + '.png')
    if not os.path.exists(src): print('missing', src); continue
    im = Image.open(src).convert('RGB')
    im.save(f'{OUT}/{name}.webp', quality=84, method=6)
    im.resize((800, round(800 * im.height / im.width)), Image.LANCZOS).save(f'{OUT}/{name}-800.webp', quality=82, method=6)
    # small tile for the Plan my week lists and the sample week (about 6 KB)
    im.resize((240, round(240 * im.height / im.width)), Image.LANCZOS).save(f'{OUT}/{name}-240.webp', quality=74, method=6)
    print('ok', name, im.size)
# OG card 1200x630
F = 'assets/fonts/inter-pdf/'
W, H = 1200, 630
og = Image.new('RGB', (W, H), (250, 246, 238))
hero = Image.open(os.path.join(ART, 'kk-hero.png')).convert('RGB').resize((630, 630), Image.LANCZOS)
og.paste(hero, (W - 630, 0))
fade = Image.new('L', (160, H)); d = ImageDraw.Draw(fade)
for x in range(160): d.line([(x, 0), (x, H)], fill=int(255 * (1 - x / 160)))
og.paste(Image.new('RGB', (160, H), (250, 246, 238)), (W - 630, 0), fade)
d = ImageDraw.Draw(og)
navy, teal = (7, 27, 66), (0, 140, 130)
d.text((60, 150), 'Kidney', font=ImageFont.truetype(F + 'inter-extrabold.ttf', 84), fill=navy)
d.text((60, 240), 'Kitchen', font=ImageFont.truetype(F + 'inter-extrabold.ttf', 84), fill=teal)
sub = ImageFont.truetype(F + 'inter-semibold.ttf', 28)
for i, line in enumerate(['Recipes for CKD and dialysis,', 'with a Nutrition Facts label', 'for your own plate']):
    d.text((62, 360 + i * 40), line, font=sub, fill=(40, 52, 70))
logo = Image.open('images/brand-rcm-logo-pdf.png').convert('RGBA'); lw = 300
logo = logo.resize((lw, round(lw * logo.height / logo.width)), Image.LANCZOS)
og.paste(logo, (60, 40), logo)
d.text((62, 560), 'renalcarematters.com/kidney-kitchen', font=ImageFont.truetype(F + 'inter-semibold.ttf', 22), fill=(90, 100, 115))
os.makedirs('images/og', exist_ok=True); og.save('images/og/kidney-kitchen.jpg', quality=88); print('og ok')
