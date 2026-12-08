#!/usr/bin/env python3
"""Typeset the share card (and related-card thumb) for the dialysis free-pass guide.
Only writes a file if the final art is not already in place (marker: images/og/<name>.final)."""
import os
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
F = "/usr/share/fonts/opentype/inter/Inter-{}.otf"
def font(w, s): return ImageFont.truetype(F.format(w), s)
NAVY, TEAL, GOLD, MUTED = (15, 30, 46), (26, 107, 114), (184, 134, 11), (90, 104, 122)
def wrap(d, text, f, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= width: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines
def card(name, eyebrow, title, sub):
    out = os.path.join(ROOT, "images", "og", name + ".jpg")
    if os.path.exists(out[:-4] + ".final"): return
    im = Image.new("RGB", (1200, 630), (250, 250, 250)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 1200, 10], fill=TEAL); d.rectangle([0, 620, 1200, 630], fill=GOLD)
    # motif: saw-tooth week at right
    d.rectangle([1004, 230, 1150, 470], fill=(253, 244, 225))
    d.text((1012, 480), "weekend", font=font("SemiBold", 22), fill=GOLD)
    pts, x0, base = [], 840, 470
    for seg, (rise, gap) in enumerate([(90, 70), (90, 70), (150, 120)]):
        pts += [(x0, base), (x0 + gap, base - rise), (x0 + gap + 12, base)]
        x0 += gap + 12
    d.line(pts, fill=TEAL, width=8, joint="curve")
    logo = Image.open(os.path.join(ROOT, "brand", "logo-horizontal-light-transparent.png")).convert("RGBA")
    logo = logo.resize((int(logo.width * 56 / logo.height), 56), Image.LANCZOS)
    im.paste(logo, (1200 - 60 - logo.width, 545), logo)
    d.text((80, 90), eyebrow.upper(), font=font("SemiBold", 24), fill=TEAL)
    y = 140
    for ln in wrap(d, title, font("ExtraBold", 66), 720):
        d.text((80, y), ln, font=font("ExtraBold", 66), fill=NAVY); y += 78
    y += 14
    for ln in wrap(d, sub, font("Medium", 28), 700):
        d.text((80, y), ln, font=font("Medium", 28), fill=MUTED); y += 40
    d.text((80, 560), "renalcarematters.com", font=font("SemiBold", 24), fill=NAVY)
    im.save(out, "JPEG", quality=86, optimize=True)
    t = im.resize((220, 116)).crop((0, 0, 220, 116))
    thumb = Image.new("RGB", (220, 160), (250, 250, 250)); thumb.paste(im.resize((304, 160)).crop((0, 0, 220, 160)))
    thumb.save(os.path.join(ROOT, "images", name.replace("-og", "") + "-rg-thumb.webp"), "WEBP", quality=82)
    print("wrote", out, os.path.getsize(out))
card("dialysis-not-a-free-pass-og", "Dialysis and food", "Dialysis Is Not a Free Pass",
     "Why the weekend gap is the riskiest stretch, why protein needs go up, and Filipino swaps for lechon, sabaw, fruit and softdrinks.")
