#!/usr/bin/env python3
"""Typeset the Kidney Care Finder social card; no external artwork required."""
from io import BytesIO
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'images/og/kidney-care-v3.jpg'

def card(subtitle):
    # Keep the builder API stable; the share card uses concise service labels
    # instead of the page's longer subtitle so it stays legible in a feed.
    candidates = [Path('/System/Library/Fonts/Supplemental/Arial.ttf'), Path('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')]
    font = next(p for p in candidates if p.exists())
    bold = font.with_name('Arial Bold.ttf') if font.name == 'Arial.ttf' else font.with_name('DejaVuSans-Bold.ttf')
    scale = 2
    im = Image.new('RGB', (2400, 1260), '#FAF7F0')
    d = ImageDraw.Draw(im)
    def box(coords, fill, radius=0, outline=None, width=1):
        d.rounded_rectangle(tuple(int(v*scale) for v in coords), radius=radius*scale,
                            fill=fill, outline=outline, width=width*scale)
    def line(points, fill, width):
        d.line([(int(x*scale), int(y*scale)) for x,y in points], fill=fill, width=width*scale, joint='curve')
    def text(x, y, value, size, color, heavy=False):
        d.text((x*scale,y*scale), value,
               font=ImageFont.truetype(str(bold if heavy else font), size*scale), fill=color)
    navy, teal = '#071B42', '#008C82'
    logo = Image.open(ROOT / 'brand/logo-horizontal-light-transparent.png').convert('RGBA')
    logo.thumbnail((470,174), Image.Resampling.LANCZOS)
    im.paste(logo, (112,80), logo)
    text(60,155,'KIDNEY CARE FINDER',18,teal,True)
    text(55,199,'Find kidney',72,navy,True)
    text(55,279,'care near you.',72,teal,True)
    services = [
        'Hemodialysis · Peritoneal dialysis · Transplant',
        'YAKAP primary care · GAMOT · TB-DOTS',
        'Hospitals · Clinical labs · Blood stations',
        'Ambulance · Financial assistance',
    ]
    for row, label in enumerate(services):
        text(60,374+32*row,label,23,navy)
    # An abstract street map: decorative, with no implied facility locations.
    box((767,46,1144,493),'#E4EEEA',32)
    roads = [[(785,46),(840,180),(790,310),(900,493)],
             [(1020,46),(970,160),(1080,303),(1020,493)],
             [(767,131),(1144,196)],[(767,395),(1144,308)]]
    for road in roads:
        line(road,'#FAF7F0',22)
    line([(815,374),(875,340),(943,267),(1048,220)],teal,5)
    for x,y,r in [(815,374,13),(1048,220,13)]:
        box((x-r,y-r,x+r,y+r),teal,r)
        box((x-5,y-5,x+5,y+5),'#FAF7F0',5)
    # Large destination pin, with a simple medical cross.
    x,y=943,239
    d.ellipse(((x-49)*2,(y-70)*2,(x+49)*2,(y+28)*2),fill=navy)
    d.polygon([( (x-36)*2,(y+10)*2),((x+36)*2,(y+10)*2),(x*2,(y+65)*2)],fill=navy)
    box((x-7,y-47,x+7,y+3),'#FAF7F0',2)
    box((x-25,y-29,x+25,y-15),'#FAF7F0',2)
    box((811,421,1100,471),'#FAF7F0',25)
    text(843,434,'Search. Call. Get directions.',17,navy,True)
    box((0,529,1200,630),navy)
    text(60,562,'renalcarematters.com/kidney-care/',25,'#FAF7F0',True)
    text(940,566,'PHILIPPINES',17,'#81D8C9',True)
    im = im.resize((1200,630),Image.Resampling.LANCZOS)
    buf = BytesIO(); im.save(buf, 'JPEG', quality=92, optimize=True)
    return buf.getvalue()

def build(subtitle, check=False):
    data = card(subtitle)
    stale = not OUT.exists() or OUT.read_bytes() != data
    if not check and stale:
        OUT.parent.mkdir(parents=True, exist_ok=True); OUT.write_bytes(data)
    return stale
