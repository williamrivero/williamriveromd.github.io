#!/usr/bin/env python3
"""Typeset the share card (and related-card thumb) for the pregnancy-on-dialysis guide.
Only writes a file if the final art is not already in place (marker: images/og/<name>.final)."""
import os
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
# New care-in-hand lockup (commit 9e2f433d brand refresh); source: project files figma-brand/logo-system/
LOGO = os.environ.get("RCM_LOCKUP", "/mnt/project-files/figma-brand/logo-system/rcm-lockup-horizontal-light@2x.png")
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
    # motif: a week of near-daily sessions (6 tall bars) vs the usual 3
    d.text((850, 200), "usual", font=font("SemiBold", 20), fill=MUTED)
    for k in range(3):
        d.rounded_rectangle([850 + k * 40, 240, 874 + k * 40, 300], 6, fill=(200, 210, 220))
    d.text((850, 330), "in pregnancy", font=font("SemiBold", 20), fill=GOLD)
    for k in range(6):
        d.rounded_rectangle([850 + k * 40, 370, 874 + k * 40, 480], 6, fill=TEAL)
    logo = Image.open(LOGO).convert("RGBA")
    bg = logo.getpixel((2, 2))[:3]  # lockup ships on a cream ground: key it out
    logo.putdata([(r, g, b, 0) if abs(r - bg[0]) + abs(g - bg[1]) + abs(b - bg[2]) < 24 else (r, g, b, a) for r, g, b, a in logo.getdata()])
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
card("pregnancy-on-dialysis-og", "Pregnancy and dialysis", "Pregnancy on Dialysis",
     "More dialysis, more protein, a closer watch for preeclampsia, and a plan for birth.")
