#!/usr/bin/env python3
"""Place the December 4 FLOW share card only. Never imports a generated visual abstract.

Use --src with the Downloads image folder and optional --only slug.
Center-crops 1536 x 1024 to 1200 x 630; exports JPEG/WebP/final marker and a 320px tile.
All FLOW share-image and tile URLs use v3 because v2 held the draft placeholder.
"""
import argparse
import re
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
OG = ROOT / "images" / "og"
TILES = ROOT / "images" / "journal-club" / "tiles"
JC = ROOT / "journal-club"
SLUGS = ["flow-semaglutide-kidney-incretins"]
# Coordinates on the placed 1200 x 630 card; inspect and widen for the full motif.
TILE_BOX = {s: (650, 45, 1165, 560) for s in SLUGS}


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
    card = cover(Image.open(png), 1200, 630)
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
    text = re.sub(re.escape(base) + r'(?:\?v=[^"\s]+)?', base + '?v=3', text)
    page.write_text(text, encoding="utf-8")
    landing = JC / "index.html"
    text = landing.read_text(encoding="utf-8")
    pattern = r'(<a class="jc-item[^"]*"[^>]*href="' + re.escape(slug) + r'.html".*?</a>)'
    def update_tile(match):
        tile = re.sub(r'(<img[^>]* src=")[^"]*', r'\g<1>' + f'/images/journal-club/tiles/{slug}.webp?v=3', match.group())
        return re.sub(r'alt="[^"]*"', 'alt=""', tile)
    text = re.sub(pattern, update_tile, text, flags=re.S)
    landing.write_text(text, encoding="utf-8")
    print(f"card {slug}: jpg q{q} {out.stat().st_size} B; tile box {TILE_BOX[slug]}; image URLs v3")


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
