#!/usr/bin/env python3
"""Placeholder list tiles for Journal Club entries whose illustrated art has not arrived yet.

    python3 tools/journal_club/make_tiles.py

Writes images/journal-club/tiles/<slug>.webp (320 x 320) by cropping the motif from that entry's typeset share card
(images/og/journal-club-<slug>.jpg) and tinting it to the entry's verdict color, so the landing list has no broken
image while the Codex art is pending. A tile that already exists is left alone: the illustrated tiles are cropped from
the final share-card art by hand, and this script must never overwrite one. Delete a tile to regenerate it.
"""
import os
from PIL import Image, ImageEnhance

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TILES = os.path.join(ROOT, "images", "journal-club", "tiles")
BOX = (845, 130, 1185, 470)          # the magnifier-over-kidney motif on the typeset card
TINT = {"inf": (219, 234, 254), "pro": (254, 243, 199), "hyp": (237, 233, 254),
        "ew": (254, 226, 226), "chg": (220, 252, 231)}

PENDING = [
    ("icraki-intermittent-vs-continuous-rrt", "inf"),
    ("find-ckd-finerenone-without-diabetes", "inf"),
    ("majesty-obinutuzumab-membranous", "inf"),
    ("bicaricu-2-bicarbonate-severe-acidemia", "inf"),
    ("lupus-nephritis-triple-therapy-debate", "inf"),
    ("genetic-bias-creatinine-cystatin-egfr", "hyp"),
    ("pegcetacoplan-podocyte-vacuolization", "inf"),
    ("gut-nitrate-indole-ckd-progression", "hyp"),
    ("ckm-guideline-2026-kidney", "ew"),
    ("esc-era-2026-cvd-ckd-guideline", "ew"),
    ("ten-myths-egfr", "inf"),
]


def tile(slug, vk):
    out = os.path.join(TILES, slug + ".webp")
    if os.path.exists(out):
        return
    src = os.path.join(ROOT, "images", "og", "journal-club-" + slug + ".jpg")
    im = Image.open(src).crop(BOX).resize((320, 320), Image.LANCZOS).convert("RGB")
    wash = Image.new("RGB", im.size, TINT.get(vk, (240, 240, 245)))
    im = Image.blend(im, wash, 0.22)
    im = ImageEnhance.Color(im).enhance(1.05)
    os.makedirs(TILES, exist_ok=True)
    if slug in ("ckm-guideline-2026-kidney", "esc-era-2026-cvd-ckd-guideline"):
        logo = Image.open(os.path.join(ROOT, "brand", "care-loop-v2", "master", "rcm-icon-512.png")).convert("RGBA")
        logo.thumbnail((44, 44), Image.Resampling.LANCZOS)
        im.paste(logo, (18, 258), logo)
    im.save(out, "WEBP", quality=88, method=6)
    print("wrote", out, os.path.getsize(out))


if __name__ == "__main__":
    for s, v in PENDING:
        tile(s, v)
