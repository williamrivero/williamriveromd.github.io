"""Share cards for the Atlas case pages (Nov 30 2026).

    python3 tools/atlas/make_atlas_og.py            # Video Lessons card + current counts on the radiology/biopsy cards

- images/og/nephrology-atlas-videos-og.jpg (1200 x 630): drawn here, in the style of the radiology and biopsy cards
  (dark gradient, gold Atlas pill, Inter type). The right side is four topic tiles with a play symbol, not video stills,
  so the card carries no third-party picture.
- The radiology and biopsy cards keep their pictures; only the number in their description line is repainted to the
  current case count.
"""
import re
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).parent))
F = "/usr/share/fonts/opentype/inter/Inter-{}.otf"
OG = ROOT / "images" / "og"
W, H = 1200, 630
C0, C1 = (19, 25, 45), (43, 31, 69)


def font(w, s):
    return ImageFont.truetype(F.format(w), s)


def bg():
    im = Image.new("RGB", (W, H))
    px = im.load()
    for x in range(W):
        t = x / (W - 1)
        c = tuple(round(C0[i] + (C1[i] - C0[i]) * t) for i in range(3))
        for y in range(H):
            px[x, y] = c
    return im


def wrap(d, text, f, width):
    out, line = [], ""
    for w in text.split():
        t = (line + " " + w).strip()
        if d.textlength(t, font=f) <= width:
            line = t
        else:
            out.append(line)
            line = w
    out.append(line)
    return out


def video_card(n):
    im = bg()
    d = ImageDraw.Draw(im)
    pill = font("SemiBold", 18)
    tw = d.textlength("NEPHROLOGY VISUAL ATLAS", font=pill)
    d.rounded_rectangle([56, 87, 56 + tw + 36, 123], radius=18, fill=(232, 194, 122))
    d.text((74, 93), "NEPHROLOGY VISUAL ATLAS", font=pill, fill=(44, 21, 54))
    t = font("Bold", 64)
    d.text((56, 150), "Video", font=t, fill="white")
    d.text((56, 222), "lessons", font=t, fill="white")
    b = font("Regular", 25)
    y = 318
    for ln in wrap(d, f"{n} open-licensed kidney videos, each with questions to ask, our teaching points and what has changed since it was made.", b, 500):
        d.text((56, y), ln, font=b, fill=(214, 221, 233))
        y += 37
    d.text((56, 540), "© renalcarematters.com", font=font("SemiBold", 19), fill=(226, 231, 240))
    s = font("Regular", 14)
    for i, ln in enumerate(["Videos: Osmosis, CDC, Wikipedia VideoWiki and other Wikimedia", "Commons contributors (credited on each lesson)"]):
        d.text((56, 570 + i * 19), ln, font=s, fill=(170, 180, 198))
    tiles = [("How the kidney works", (26, 107, 114)), ("Acute kidney injury", (31, 56, 100)),
             ("Glomerular disease", (91, 30, 74)), ("Dialysis safety", (14, 74, 80))]
    lab = font("SemiBold", 21)
    for k, (name, col) in enumerate(tiles):
        x0, y0 = 620 + (k % 2) * 290, 40 + (k // 2) * 280
        d.rounded_rectangle([x0, y0, x0 + 270, y0 + 260], radius=14, fill=col)
        cx, cy = x0 + 135, y0 + 108
        d.ellipse([cx - 44, cy - 44, cx + 44, cy + 44], fill=(255, 255, 255))
        d.polygon([(cx - 13, cy - 21), (cx - 13, cy + 21), (cx + 23, cy)], fill=col)
        for i, ln in enumerate(wrap(d, name, lab, 230)):
            lw = d.textlength(ln, font=lab)
            d.text((cx - lw / 2, y0 + 178 + i * 28), ln, font=lab, fill="white")
    im.save(OG / "nephrology-atlas-videos-og.jpg", quality=88, optimize=True)


def recount(path, line, y_top, y_bot, size, x=56, x_end=600):
    """Repaint the first description line (which carries the case count) on the sampled gradient."""
    im = Image.open(path).convert("RGB")
    d = ImageDraw.Draw(im)
    for cx in range(x - 4, x_end):
        d.line([(cx, y_top), (cx, y_bot)], fill=im.getpixel((cx, y_top - 3)))
    d.text((x, y_top), line, font=font("Regular", size), fill=(214, 221, 233))
    im.save(path, quality=88, optimize=True)


if __name__ == "__main__":
    from video_cases import CASES as VA
    video_card(sum(1 for c in VA if c.get("clips")))
    print("wrote images/og/nephrology-atlas-videos-og.jpg")
