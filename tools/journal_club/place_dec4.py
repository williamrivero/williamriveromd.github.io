#!/usr/bin/env python3
"""Place the December 4 FLOW share card only. Never imports a generated visual abstract.

Use --src with the Downloads image folder and optional --only slug.
Center-crops 1536 x 1024 to 1200 x 630; exports JPEG/WebP/final marker and a 320px tile.
FLOW share-image and tile URLs use v4 for the matching Inter title reset.
"""
import argparse
import re
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
OG = ROOT / "images" / "og"
TILES = ROOT / "images" / "journal-club" / "tiles"
JC = ROOT / "journal-club"
SLUGS = ["flow-semaglutide-kidney-incretins"]
# Coordinates on the placed 1200 x 630 card; inspect and widen for the full motif.
TILE_BOX = {s: (650, 45, 1165, 560) for s in SLUGS}


# Native source title bounds only; every pixel outside this box is retained.
TITLE_BOX = (50, 355, 817, 520)
TITLE_LINES = ("Semaglutide and the kidney", "and where tirzepatide fits")

def typeset_title(im):
    """Reset title in bundled Inter Bold, identical 56px size and zero tracking.

    Reconstruct only the quiet title-panel background by interpolating the clean
    rows above/below the old title. Illustration, rule, eyebrow and credits stay
    pixel-identical in the lossless master. No generated-art call is involved.
    """
    im = im.convert("RGB")
    if im.size != (1536, 1024):
        raise ValueError("Expected the original 1536 x 1024 FLOW source")
    out = im.copy()
    left, top, right, bottom = TITLE_BOX
    for y in range(top, bottom):
        blend = (y-top)/(bottom-top)
        for x in range(left, right):
            a, b = im.getpixel((x, top-1)), im.getpixel((x, bottom))
            out.putpixel((x,y), tuple(round(a[i]*(1-blend)+b[i]*blend) for i in range(3)))
    font = ImageFont.truetype(str(ROOT/"tools/journal_club/visual_abstracts/editorial-fonts/sans-700.ttf"),56)
    draw = ImageDraw.Draw(out)
    for text, y in zip(TITLE_LINES, (368, 451)):
        draw.text((57,y), text, font=font, fill="#0f1e2e", anchor="lt")
    return out


def cover(im, w, h):
    """Center-crop to w:h, then resize to w x h."""
    im = im.convert("RGB")
    if im.size == (w, h):
        return im
    W, H = im.size
    if W / H > w / h:
        nw = round(H * w / h)
        x = (W - nw) // 2
        im = im.crop((x, 0, x + nw, H))
    else:
        nh = round(W * h / w)
        y = (H - nh) // 2
        im = im.crop((0, y, W, y + nh))
    return im.resize((w, h), Image.LANCZOS)


def jpeg_under(im, path, limit=300 * 1024):
    for q in (88, 84, 80, 76, 72, 68, 64):
        im.save(path, "JPEG", quality=q, optimize=True, progressive=True)
        if path.stat().st_size <= limit:
            return q
    return q


def place_card(slug, png):
    master = typeset_title(Image.open(png))
    master.save(png.with_name(png.stem + "-inter.png"))
    master.save(png.with_name(png.stem + "-inter.webp"), "WEBP", quality=95, method=6)
    card = cover(master, 1200, 630)
    out = OG / f"journal-club-{slug}.jpg"
    q = jpeg_under(card, out)
    card.save(out.with_suffix(".webp"), "WEBP", quality=84, method=6)
    out.with_suffix(".final").write_text("final art placed (Codex, Dec 4 2026)\n")
    tile = card.crop(TILE_BOX[slug]).resize((320, 320), Image.LANCZOS)
    TILES.mkdir(parents=True, exist_ok=True)
    tile.save(TILES / f"{slug}.webp", "WEBP", quality=88, method=6)
    page = JC / f"{slug}.html"
    text = page.read_text(encoding="utf-8")
    base = f"/images/og/journal-club-{slug}.jpg"
    text = re.sub(re.escape(base) + r'(?:\?v=[^"\s]+)?', base + '?v=4', text)
    page.write_text(text, encoding="utf-8")
    landing = JC / "index.html"
    text = landing.read_text(encoding="utf-8")
    pattern = r'(<a class="jc-item[^"]*"[^>]*href="' + re.escape(slug) + r'.html".*?</a>)'
    def update_tile(match):
        tile = re.sub(r'(<img[^>]* src=")[^"]*', r'\g<1>' + f'/images/journal-club/tiles/{slug}.webp?v=4', match.group())
        return re.sub(r'alt="[^"]*"', 'alt=""', tile)
    text = re.sub(pattern, update_tile, text, flags=re.S)
    landing.write_text(text, encoding="utf-8")
    print(f"card {slug}: jpg q{q} {out.stat().st_size} B; tile box {TILE_BOX[slug]}; image URLs v4")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True)
    ap.add_argument("--status", action="store_true")
    ap.add_argument("--only", nargs="*", choices=SLUGS, help="slugs to place (default: all present)")
    a = ap.parse_args()
    src = Path(a.src).expanduser()
    todo = a.only or SLUGS
    for slug in todo:
        png = src / f"journal-club-{slug}.png"
        print(f"{'✓' if png.exists() else '·'} card {slug}")
        if not a.status and png.exists():
            place_card(slug, png)
    print("Card-only placement; visual abstract comes from the editorial renderer.")


if __name__ == "__main__":
    main()
