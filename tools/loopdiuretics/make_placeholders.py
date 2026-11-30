#!/usr/bin/env python3
"""Typeset placeholder share cards (and related-card thumbs) for the loop diuretics guide and the
Loop Diuretic Response calculator, used until the GPT art arrives (IMAGE-PROMPTS.md OG1/OG2).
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
    # motif: concentric capillary loops at right
    cx, cy = 1000, 330
    for r, c in [(170, (210, 232, 234)), (130, (226, 240, 241)), (90, (238, 246, 247))]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=TEAL, width=3, fill=c)
    d.arc([cx - 60, cy - 60, cx + 60, cy + 60], 200, 340, fill=(185, 28, 28), width=10)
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
card("loop-diuretics-og", "Medicines guide", "Loop Diuretics: How the Water Pill Works",
     "Furosemide and the thick ascending limb, why salt cancels it, diuretic resistance, and the 2-hour urine sodium test.")
card("calc-loop-diuretic-response-og", "Clinical calculator", "Loop Diuretic Response",
     "Predicted 6-hour sodium output from a 2-hour spot urine, with the ESC 2026 checks.")
