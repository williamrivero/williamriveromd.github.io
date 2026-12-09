#!/usr/bin/env python3
"""Publish the original ESC/ERA illustration as the Journal Club tile and OG card.

Figma image-generation master: images/journal-club/art/ckm-guideline-2026-kidney.png.
Original house art: heart, kidney, blood pressure gauge and sample tube; no publisher figure.
"""
from pathlib import Path
import hashlib
import re
import io
import subprocess
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parents[2]
SLUG = 'esc-era-2026-cvd-ckd-guideline'
FONT = ROOT / 'tools/journal_club/visual_abstracts/editorial-fonts'

def font(size, weight=500):
    return ImageFont.truetype(str(FONT / f'sans-{weight}.ttf'), size)

def lines(draw, text, face, width):
    result, row = [], ''
    for word in text.split():
        trial = (row + ' ' + word).strip()
        if draw.textlength(trial, font=face) <= width:
            row = trial
        else:
            result.append(row)
            row = word
    return result + [row]

def render():
    art = Image.open(ROOT / f'images/journal-club/art/{SLUG}.png').convert('RGB')
    mark_bytes = subprocess.check_output([
        'node', '-e',
        "const fs=require('fs');const {Resvg}=require('./tools/journal_club/node_modules/@resvg/resvg-js');process.stdout.write(new Resvg(fs.readFileSync('brand/care-loop-v2/master/rcm-symbol-color.svg'),{fitTo:{mode:'width',value:512}}).render().asPng());"
    ], cwd=ROOT)
    mark = Image.open(io.BytesIO(mark_bytes)).convert('RGBA')
    tile = art.resize((640, 640), Image.Resampling.LANCZOS)
    icon = mark.resize((30, 30), Image.Resampling.LANCZOS)
    tile.paste(icon, (20, 590), icon)
    ImageDraw.Draw(tile).text((60, 595), '© renalcarematters.com', font=font(17), fill='#0f1e2e')
    tile_path = ROOT / f'images/journal-club/tiles/{SLUG}.webp'
    tile.save(tile_path, 'WEBP', quality=90, method=6)
    card = Image.new('RGB', (1200, 630), '#fafafa')
    draw = ImageDraw.Draw(card)
    # Preserve the full organ illustration. Extend its pale background above/below.
    panel = art.resize((500, 500), Image.Resampling.LANCZOS)
    card.paste(panel.crop((0, 0, 500, 1)).resize((500, 65)), (700, 0))
    card.paste(panel, (700, 65))
    card.paste(panel.crop((0, 499, 500, 500)).resize((500, 65)), (700, 565))
    draw.rectangle((0, 0, 1200, 10), fill='#4B3280')
    draw.text((60, 66), 'JOURNAL CLUB', font=font(24, 900), fill='#4B3280')
    y = 120
    for line in lines(draw, 'Guideline watch: the 2026 ESC/ERA guideline on CVD and CKD', font(52, 900), 610):
        draw.text((60, y), line, font=font(52, 900), fill='#0f1e2e')
        y += 64
    y += 20
    label = 'Evidence watch'
    width = draw.textlength(label, font=font(22, 700))
    draw.rounded_rectangle((60, y, 96 + width, y + 44), radius=22, fill='#fee2e2')
    draw.text((78, y + 9), label, font=font(22, 700), fill='#991b1b')
    y += 68
    for line in lines(draw, 'Screen every heart patient for CKD; how it compares with KDIGO 2024.', font(24), 610):
        draw.text((60, y), line, font=font(24), fill='#45515D')
        y += 34
    icon = mark.resize((36, 36), Image.Resampling.LANCZOS)
    card.paste(icon, (60, 552), icon)
    draw.text((108, 560), '© renalcarematters.com', font=font(22), fill='#0f1e2e')
    og_path = ROOT / f'images/og/journal-club-{SLUG}.jpg'
    card.save(og_path, 'JPEG', quality=90, optimize=True, progressive=True)
    assert og_path.stat().st_size < 300_000
    og_path.with_suffix('.final').write_text('Original ESC/ERA house illustration. Regenerate with tools/journal_club/render_esc_tile.py.\n')
    tile_hash = hashlib.sha256(tile_path.read_bytes()).hexdigest()[:12]
    page = ROOT / 'journal-club/index.html'
    text = page.read_text()
    text = re.sub(r'/images/journal-club/tiles/' + SLUG + r'\.webp(?:\?v=[a-f0-9]+)?', f'/images/journal-club/tiles/{SLUG}.webp?v={tile_hash}', text)
    page.write_text(text)
    og_hash = hashlib.sha256(og_path.read_bytes()).hexdigest()[:12]
    url = f'https://renalcarematters.com/images/og/journal-club-{SLUG}.jpg?v={og_hash}'
    page = ROOT / f'journal-club/{SLUG}.html'
    text = page.read_text()
    text = re.sub(r'(<meta property="og:image" content=")[^"]+', lambda m: m[1] + url, text)
    if 'name="twitter:image"' not in text:
        text = text.replace('<meta name="twitter:card" content="summary_large_image">', '<meta name="twitter:card" content="summary_large_image">\n<meta name="twitter:image" content="' + url + '">')
    else:
        text = re.sub(r'(<meta name="twitter:image" content=")[^"]+', lambda m: m[1] + url, text)
    page.write_text(text)
    print('Rendered ESC/ERA tile 640×640 and OG card 1200×630; URLs content-versioned.')

if __name__ == '__main__':
    render()
