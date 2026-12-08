#!/usr/bin/env python3
"""Draw images/dialysis-not-a-free-pass-01-weekly-sawtooth.png/.webp (schematic; PIL only)."""
import os
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
F = "/usr/share/fonts/opentype/inter/Inter-{}.otf"
def font(w, s): return ImageFont.truetype(F.format(w), s)
W, H = 1600, 900
NAVY, TEAL, RED, AMBER, MUTED, GRID = (31, 56, 100), (26, 107, 114), (185, 28, 28), (180, 110, 10), (90, 104, 122), (226, 231, 238)
im = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(im)
d.text((70, 40), "The saw-tooth week on Monday–Wednesday–Friday hemodialysis", font=font("Bold", 38), fill=NAVY)
d.text((70, 92), "What you eat and drink piles up between sessions. The weekend gap is the longest climb.", font=font("Medium", 26), fill=MUTED)
X0, X1 = 150, 1530
HOURS = 168
def x(h): return X0 + (X1 - X0) * h / HOURS
# sessions: Mon 8-12 (h 8-12), Wed 56-60, Fri 104-108, next Mon 176 (off chart) -> session at 168+8; show Mon start at 0..
sessions = [(8, 12), (56, 60), (104, 108)]
panels = [("Body water above dry weight", TEAL, 170, 470, [0.15, 1.0]), ("Potassium in the blood", RED, 560, 800, [0.2, 1.0])]
# weekend shading
for top, bot in [(170, 470), (560, 800)]:
    d.rectangle([x(108), top, X1, bot], fill=(253, 244, 225))
for (lab, col, top, bot, _) in panels:
    for i in range(5):
        y = top + (bot - top) * i / 4
        d.line([X0, y, X1, y], fill=GRID, width=1)
    d.text((X0, top - 40), lab, font=font("SemiBold", 26), fill=col)
    for a, b in sessions:
        d.rectangle([x(a), top, x(b), bot], fill=(222, 238, 240))
    # curve: level relative 0..1
    def level(h):
        # value right after session end = base; rises linearly per hour
        base, rate = 0.08, 0.0125
        if h < 8: return base + rate * (h + 60)  # carried over from weekend (Fri 108 -> Mon 8 = 68h)
        for a, b in sessions:
            if a <= h <= b:
                start = base + rate * (a - prev_end(a))
                return start - (start - base) * (h - a) / (b - a)
        return base + rate * (h - prev_end(h))
    def prev_end(h):
        ends = [b for a, b in sessions if b <= h]
        return ends[-1] if ends else -60
    pts = []
    for k in range(0, HOURS * 4 + 1):
        h = k / 4
        v = min(level(h), 1.0)
        pts.append((x(h), bot - (bot - top) * v))
    d.line(pts, fill=col, width=6, joint="curve")
    # end of week continuing to Monday peak
for a, b in sessions:
    d.text((x(a) - 10, 476), "Dialysis", font=font("SemiBold", 18), fill=TEAL)
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
for i, dd in enumerate(days):
    d.text((x(i * 24 + 12) - 22, 815), dd, font=font("SemiBold", 24), fill=NAVY)
d.text((x(120), 180), "Long gap ≈ 68 hours", font=font("Bold", 26), fill=AMBER)
d.text((x(116), 570), "Still climbing into Monday", font=font("Bold", 24), fill=AMBER)
d.text((x(16), 180), "Monday peak", font=font("Bold", 24), fill=AMBER)
d.text((x(14), 860), "Short gaps ≈ 44 hours", font=font("Medium", 22), fill=MUTED)
d.text((X1 - 160 - 330, 860), "Schematic, not patient data", font=font("Medium", 22), fill=MUTED)
logo = Image.open(os.path.join(ROOT, "brand", "logo-horizontal-light-transparent.png")).convert("RGBA")
logo = logo.resize((int(logo.width * 44 / logo.height), 44), Image.LANCZOS)
im.paste(logo, (X1 - logo.width, 850), logo)
out = os.path.join(ROOT, "images", "dialysis-not-a-free-pass-01-weekly-sawtooth")
im.save(out + ".png", optimize=True); im.save(out + ".webp", "WEBP", quality=86)
print("wrote", out)
