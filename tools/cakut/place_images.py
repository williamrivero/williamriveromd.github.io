#!/usr/bin/env python3
"""Place the CAKUT guide images produced from docs/cakut/IMAGE-PROMPTS.md.

Usage: python3 tools/cakut/place_images.py --src ~/Downloads/CAKUT/images [--status]

- Figures F1–F10: copied to images/<name>.png and a WebP (quality 82) beside it.
- Hero F0: resized to 1536 px (png + webp), as the other v3 heroes.
- OG1/OG2: written as images/og/<name>.jpg at 1200×630, ≤300 KB, and a marker <name>.final
  so make_placeholders.py never overwrites them; related-card thumbs are rebuilt from them.
- T1 tile: images/cakut-congenital-kidney-anomalies-tile.webp (and the guide's -rg-thumb.webp from it).
Then run ./tools/cakut/pipeline.sh so the figures appear in the page.
"""
import argparse
import os
import shutil
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
IMG = os.path.join(ROOT, "images")
FIGS = ["cakut-%s" % s for s in (
    "01-built-before-birth", "02-anomaly-map", "03-life-course", "04-look-beyond-the-kidney", "05-reflux-then-and-now",
    "06-single-kidney-plan", "07-care-checklist", "08-nephrogenesis-mechanism", "09-adult-years",
    "10-testing-and-follow-up-algorithm")]
HERO = "cakut-congenital-kidney-anomalies-vignette-hero"
OGS = ["cakut-congenital-kidney-anomalies-og", "calc-cakut-genetic-testing-og"]
TILE = "cakut-congenital-kidney-anomalies-tile"
ALL = FIGS + [HERO] + OGS + [TILE]


def jpeg_under(im, path, limit=300 * 1024):
    for q in (88, 84, 80, 76, 72, 68, 64):
        im.save(path, "JPEG", quality=q, optimize=True, progressive=True)
        if os.path.getsize(path) <= limit:
            return q
    return q


def thumb(im, out):
    w, h = im.size
    r = max(220 / w, 160 / h)
    t = im.resize((round(w * r), round(h * r)), Image.LANCZOS)
    x = (t.width - 220) // 2
    y = (t.height - 160) // 2
    t.crop((x, y, x + 220, y + 160)).save(out, "WEBP", quality=82)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True)
    ap.add_argument("--status", action="store_true")
    a = ap.parse_args()
    src = os.path.expanduser(a.src)
    have = {n for n in ALL if os.path.exists(os.path.join(src, n + ".png"))}
    if a.status:
        for n in ALL:
            print(("✓ " if n in have else "· ") + n + ".png")
        return
    for n in FIGS:
        if n in have:
            p = os.path.join(src, n + ".png")
            shutil.copyfile(p, os.path.join(IMG, n + ".png"))
            Image.open(p).convert("RGB").save(os.path.join(IMG, n + ".webp"), "WEBP", quality=82)
            print("figure", n)
    if HERO in have:
        im = Image.open(os.path.join(src, HERO + ".png")).convert("RGB")
        if im.width > 1536:
            im = im.resize((1536, 1536), Image.LANCZOS)
        im.save(os.path.join(IMG, HERO + ".png"), optimize=True)
        im.save(os.path.join(IMG, HERO + ".webp"), "WEBP", quality=84)
        print("hero", HERO)
    for n in OGS:
        if n in have:
            im = Image.open(os.path.join(src, n + ".png")).convert("RGB").resize((1200, 630), Image.LANCZOS)
            out = os.path.join(IMG, "og", n + ".jpg")
            q = jpeg_under(im, out)
            open(out[:-4] + ".final", "w").write("final art placed\n")
            thumb(im, os.path.join(IMG, n.replace("-og", "") + "-rg-thumb.webp"))
            print("og", n, q, os.path.getsize(out))
    if TILE in have:
        im = Image.open(os.path.join(src, TILE + ".png")).convert("RGB")
        im.resize((768, 768), Image.LANCZOS).save(os.path.join(IMG, TILE + ".webp"), "WEBP", quality=84)
        thumb(im, os.path.join(IMG, "cakut-congenital-kidney-anomalies-rg-thumb.webp"))
        print("tile", TILE)
    print("placed", len(have), "of", len(ALL), "· now run ./tools/cakut/pipeline.sh")


if __name__ == "__main__":
    main()
