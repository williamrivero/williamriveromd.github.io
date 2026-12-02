#!/usr/bin/env python3
"""Typeset the Kidney Care Finder social card; no external artwork required."""
from io import BytesIO
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'images/og/kidney-care.jpg'

def card(subtitle):
    candidates = [Path('/System/Library/Fonts/Supplemental/Arial.ttf'), Path('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')]
    font = next(p for p in candidates if p.exists())
    bold = font.with_name('Arial Bold.ttf') if font.name == 'Arial.ttf' else font.with_name('DejaVuSans-Bold.ttf')
    im = Image.new('RGB', (1200, 630), '#e4f3ee')
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 1200, 18), fill='#1a6b72')
    d.text((76, 82), 'CONNECT · KIDNEY CARE FINDER', font=ImageFont.truetype(str(bold), 23), fill='#1f3864')
    f = ImageFont.truetype(str(bold), 76)
    d.text((72, 156), 'Find Kidney', font=f, fill='#1f3864')
    d.text((72+d.textlength('Find Kidney ', font=f), 156), 'Care', font=f, fill='#1a6b72')
    d.rounded_rectangle((76, 264, 236, 272), radius=4, fill='#bc9444')
    f = ImageFont.truetype(str(font), 30)
    lines, line = [], ''
    for word in subtitle.split():
        trial = (line+' '+word).strip()
        if d.textlength(trial, font=f) > 1040:
            lines.append(line); line = word
        else:
            line = trial
    lines.append(line)
    for i, line in enumerate(lines):
        d.text((76, 316+i*44), line, font=f, fill='#263d4d')
    d.text((76, 536), 'renalcarematters.com/kidney-care/', font=ImageFont.truetype(str(bold), 26), fill='#1a6b72')
    buf = BytesIO(); im.save(buf, 'JPEG', quality=90, optimize=True)
    return buf.getvalue()

def build(subtitle, check=False):
    data = card(subtitle)
    stale = not OUT.exists() or OUT.read_bytes() != data
    if not check and stale:
        OUT.parent.mkdir(parents=True, exist_ok=True); OUT.write_bytes(data)
    return stale
