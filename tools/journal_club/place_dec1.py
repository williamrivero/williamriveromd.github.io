#!/usr/bin/env python3
"""Place the Codex art for the four December 1, 2026 Journal Club appraisals.

    python3 tools/journal_club/place_dec1.py --src "$HOME/Downloads/Journal Club Images Dec 1/images" --status
    python3 tools/journal_club/place_dec1.py --src "$HOME/Downloads/Journal Club Images Dec 1/images"

Prompts: docs/journal-club/codex-dec1/HANDOFF.md · steps: docs/journal-club/codex-dec1/PLACE.md

The image generator makes 1536 x 1024 PNGs; the prompts keep every element inside a centered safe band, so this
script crops to the target shape from the center and then resizes (a PNG already at the target size is used as is).

For each slug whose PNG is present:
- share card journal-club-<slug>.png -> images/og/journal-club-<slug>.jpg (1200 x 630, <= 300 KB) and .webp, plus the
  <name>.final marker so make_placeholders.py never overwrites it; the list tile images/journal-club/tiles/<slug>.webp
  (320 x 320) is cut from the card's illustration panel (TILE_BOX, adjustable per slug), replacing the placeholder tile;
  the page's og:image and the landing tile src get ?v=2 (the placeholder art was live under the same names and
  /images/ is cached);
- visual abstract journal-club-va-<slug>.png -> cropped to 16:9 and handed to wire_visual_abstracts.py, which writes
  images/journal-club/va/<slug>.webp / -800.webp / .jpg and inserts the figure after the "In plain words" box.
Idempotent.
"""
import argparse
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
OG = ROOT / "images" / "og"
TILES = ROOT / "images" / "journal-club" / "tiles"
JC = ROOT / "journal-club"
SLUGS = [
    "bicaricu-2-bicarbonate-severe-acidemia",
    "icraki-intermittent-vs-continuous-rrt",
    "find-ckd-finerenone-without-diabetes",
    "majesty-obinutuzumab-membranous",
]
# box on the 1200 x 630 card (left, top, right, bottom); the illustration panel is the right 42% (x >= ~700)
TILE_BOX = {s: (820, 120, 1180, 480) for s in SLUGS}
# checked against the placed art (Dec 1 2026): wider boxes keep each motif whole
TILE_BOX.update({
    "bicaricu-2-bicarbonate-severe-acidemia": (760, 130, 1180, 550),
    "icraki-intermittent-vs-continuous-rrt": (670, 55, 1160, 545),
    "find-ckd-finerenone-without-diabetes": (710, 65, 1180, 535),
    "majesty-obinutuzumab-membranous": (730, 85, 1180, 535),
})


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


def bump(path: Path, old: str, new: str) -> bool:
    s = path.read_text(encoding="utf-8")
    t = s.replace(old + '"', new + '"')
    if t != s:
        path.write_text(t, encoding="utf-8")
    return t != s


def place_card(slug, png):
    card = cover(Image.open(png), 1200, 630)
    out = OG / f"journal-club-{slug}.jpg"
    q = jpeg_under(card, out)
    card.save(out.with_suffix(".webp"), "WEBP", quality=84, method=6)
    out.with_suffix(".final").write_text("final art placed (Codex, Dec 1 2026)\n")
    tile = card.crop(TILE_BOX[slug]).resize((320, 320), Image.LANCZOS)
    TILES.mkdir(parents=True, exist_ok=True)
    tile.save(TILES / f"{slug}.webp", "WEBP", quality=88, method=6)
    a = bump(JC / f"{slug}.html", f"/images/og/journal-club-{slug}.jpg", f"/images/og/journal-club-{slug}.jpg?v=2")
    b = bump(JC / "index.html", f"/images/journal-club/tiles/{slug}.webp", f"/images/journal-club/tiles/{slug}.webp?v=2")
    print(f"card {slug}: jpg q{q} {out.stat().st_size} B; tile written; og:image bumped={a}; landing tile bumped={b}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True)
    ap.add_argument("--status", action="store_true")
    ap.add_argument("--only", nargs="*", help="slugs to place (default: all present)")
    a = ap.parse_args()
    src = Path(a.src).expanduser()
    todo = a.only or SLUGS
    for s in SLUGS:
        c = (src / f"journal-club-{s}.png").exists()
        v = (src / f"journal-club-va-{s}.png").exists()
        print(f"{'✓' if c else '·'} card  {'✓' if v else '·'} visual abstract  {s}")
    if a.status:
        return
    with tempfile.TemporaryDirectory() as tmp:
        nva = 0
        for s in todo:
            p = src / f"journal-club-{s}.png"
            if p.exists():
                place_card(s, p)
            v = src / f"journal-club-va-{s}.png"
            if v.exists():
                cover(Image.open(v), 1600, 900).save(Path(tmp) / v.name)
                nva += 1
        if nva:
            subprocess.run([sys.executable, str(ROOT / "tools" / "journal_club" / "wire_visual_abstracts.py"), "--src", tmp],
                           check=True)
    print("done · next: see docs/journal-club/codex-dec1/PLACE.md (study tools, theme, checks)")


if __name__ == "__main__":
    main()
