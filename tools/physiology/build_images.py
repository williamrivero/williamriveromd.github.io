#!/usr/bin/env python3
"""Place the Normal Kidney Physiology images that Codex generated, and build share cards and tiles.

  python3 tools/physiology/build_images.py --src ~/Downloads/Physiology/images   # place + build
  python3 tools/physiology/build_images.py --status                              # what is still missing

Expected file names in --src (exact; see docs/physiology/IMAGE-PROMPTS.md):
  <page>-vignette-hero.png     2048 x 2048   Modules 1-12 (wordless circular vignette)
  <page>-<key>.png             1792 x 1024   teaching figures (figures.FIGS)
  <page>-og-art.png            1200 x 630    wordless share-card art (course home, Modules 1-12, Explorer)
where <page> is normal-kidney-physiology-NN-<slug>, normal-kidney-physiology, or calc-kidney-balance-explorer.

Writes images/<stem>.png + .webp (heroes at 1536 px, figures at 1792 px), images/<page>-tile.webp (640 x 360, cut from the
hero), and images/og/<page>-og.jpg (1200 x 630, <= 300 KB): the og-art with the title typeset in Inter, or, without
og-art, the hero disc on a typeset card. Rebuild the pages afterwards: python3 tools/physiology/build_course.py --pipeline
"""
import argparse, pathlib, re, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = pathlib.Path(__file__).resolve().parents[2]
HERE = ROOT / 'tools' / 'physiology'
sys.path.insert(0, str(HERE))
import course as C
import figures as FG

IMG = ROOT / 'images'
OGD = IMG / 'og'
FONT_DIRS = ['/usr/share/fonts/opentype/inter', '/Library/Fonts', str(pathlib.Path.home() / 'Library/Fonts'), '/System/Library/Fonts/Supplemental']

def font(w, size):
    names = {'bold': ['Inter-Bold.otf', 'Inter-Bold.ttf', 'Arial Bold.ttf'], 'semi': ['Inter-SemiBold.otf', 'Inter-SemiBold.ttf', 'Arial Bold.ttf'],
             'reg': ['Inter-Regular.otf', 'Inter-Regular.ttf', 'Arial.ttf']}[w]
    for d in FONT_DIRS:
        for nm in names:
            p = pathlib.Path(d) / nm
            if p.exists(): return ImageFont.truetype(str(p), size)
    return ImageFont.load_default(size)

def pages():
    """(page stem, module number or None, title, question)"""
    out = [(C.COURSE_SLUG, None, 'Normal Kidney Physiology', 'Thirteen short modules on how healthy kidneys keep you in balance')]
    for (n, slug, short, title, q, mins, icon, routes) in C.MODULES:
        if n: out.append((C.file_for(n, slug)[:-5], n, title, q))
    out.append(('calc-kidney-balance-explorer', None, 'Kidney Balance Explorer', 'Filtered load, urine volume, free-water clearance and indexed GFR'))
    return out

def expected():
    names = []
    for stem, n, *_ in pages():
        if n: names.append(f'{stem}-vignette-hero.png')
        names.append(f'{stem}-og-art.png')
    for f in FG.FIGS:
        stem = C.file_for(f['n'], [m[1] for m in C.MODULES if m[0] == f['n']][0])[:-5]
        names.append(f'{stem}-{f["key"]}.png')
    return names

def save_pair(im, stem, width):
    if im.width != width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    im.convert('RGB').save(IMG / f'{stem}.png', optimize=True)
    im.convert('RGB').save(IMG / f'{stem}.webp', quality=82, method=6)
    return im

def tile_from_hero(hero, stem):
    W = hero.width
    w = int(W * 0.62); h = int(w * 9 / 16)
    x = (W - w) // 2; y = (W - h) // 2 + int(W * 0.04)   # nudge below the upper-left title-safe zone
    hero.crop((x, y, x + w, y + h)).resize((640, 360), Image.LANCZOS).convert('RGB').save(IMG / f'{stem}-tile.webp', quality=80, method=6)

def wrap(draw, text, f, maxw):
    words, lines, cur = text.split(), [], ''
    for wd in words:
        t = (cur + ' ' + wd).strip()
        if draw.textlength(t, font=f) <= maxw: cur = t
        else: lines.append(cur); cur = wd
    if cur: lines.append(cur)
    return lines

def og_card(stem, n, title, q, art, hero):
    card = Image.new('RGB', (1200, 630), (246, 247, 251))
    if art is not None:
        card.paste(art.convert('RGB').resize((1200, 630), Image.LANCZOS), (0, 0))
    elif hero is not None:   # hero disc on the right
        disc = hero.convert('RGB').resize((600, 600), Image.LANCZOS)
        mask = Image.new('L', (600, 600), 0); ImageDraw.Draw(mask).ellipse((30, 30, 570, 570), fill=255)
        card.paste(disc, (590, 15), mask.filter(ImageFilter.GaussianBlur(2)))
    else:   # placeholder until Codex art arrives: quiet rings of light on the right
        g = Image.new('RGBA', (1200, 630), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
        cx, cy = 900, 315
        for i, r in enumerate(range(250, 40, -30)):
            gd.ellipse((cx - r, cy - r * 0.62, cx + r, cy + r * 0.62), outline=(99, 102, 241, 40 + i * 14), width=2)
        gd.ellipse((cx - 60, cy - 60, cx + 60, cy + 60), fill=(217, 164, 65, 70))
        card.paste(g, (0, 0), g)
    d = ImageDraw.Draw(card)
    # soft panel behind the text so it reads over any art
    panel = Image.new('RGBA', (560, 630), (246, 247, 251, 232)); card.paste(panel, (0, 0), panel)
    d = ImageDraw.Draw(card)
    x, y, maxw = 56, 70, 480
    eyebrow = 'NORMAL KIDNEY PHYSIOLOGY' + (f' · MODULE {n}' if n else (' · TOOL' if stem.startswith('calc') else ' · COURSE'))
    d.text((x, y), eyebrow, font=font('semi', 19), fill=(67, 56, 202)); y += 48
    tf = font('bold', 50 if len(title) < 34 else 42)
    for ln in wrap(d, title, tf, maxw)[:3]:
        d.text((x, y), ln, font=tf, fill=(15, 30, 46)); y += int(tf.size * 1.16)
    y += 14
    qf = font('reg', 24)
    for ln in wrap(d, q, qf, maxw)[:3]:
        d.text((x, y), ln, font=qf, fill=(71, 85, 105)); y += 34
    d.rounded_rectangle((x, 540, x + 6, 572), 3, fill=(217, 164, 65))
    d.text((x + 18, 543), 'renalcarematters.com', font=font('semi', 22), fill=(26, 107, 114))
    out = OGD / f'{stem}-og.jpg'
    for qual in (86, 80, 74, 68, 62):
        card.save(out, quality=qual, optimize=True, progressive=True)
        if out.stat().st_size <= 300_000: break
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', default=str(pathlib.Path.home() / 'Downloads' / 'Physiology' / 'images'))
    ap.add_argument('--status', action='store_true')
    a = ap.parse_args()
    src = pathlib.Path(a.src).expanduser()
    if a.status:
        miss = [nm for nm in expected() if not (src / nm).exists()]
        print(f'{len(expected()) - len(miss)}/{len(expected())} present in {src}')
        for nm in miss: print('  missing', nm)
        return
    OGD.mkdir(parents=True, exist_ok=True)
    placed = 0
    for f in FG.FIGS:
        stem = C.file_for(f['n'], [m[1] for m in C.MODULES if m[0] == f['n']][0])[:-5] + '-' + f['key']
        p = src / f'{stem}.png'
        if p.exists(): save_pair(Image.open(p), stem, 1792); placed += 1
    for stem, n, title, q in pages():
        hero = None
        hp = src / f'{stem}-vignette-hero.png'
        if n and hp.exists():
            hero = save_pair(Image.open(hp), f'{stem}-vignette-hero', 1536); tile_from_hero(hero, stem); placed += 1
        elif n and (IMG / f'{stem}-vignette-hero.png').exists():
            hero = Image.open(IMG / f'{stem}-vignette-hero.png')
        ap_ = src / f'{stem}-og-art.png'
        art = Image.open(ap_) if ap_.exists() else None
        if art is not None or hero is not None or not (OGD / f'{stem}-og.jpg').exists():
            og_card(stem, n, title, q, art, hero); placed += 1
    print(f'placed or built {placed} image(s); now run: python3 tools/physiology/build_course.py --pipeline')

if __name__ == '__main__':
    main()
