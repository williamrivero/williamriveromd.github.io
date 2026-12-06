#!/usr/bin/env python3
"""Kasama scenes: turn hand-drawn pictures into the web files the game loads.

Usage: python3 tools/arcade/kasama_scenes.py --src <folder with <id>.png or <id>.webp>

For every scene id that has a picture in the folder, writes
  kasama/assets/scenes/<id>.webp       full picture (1200x900)
  kasama/assets/scenes/<id>-line.webp  ink line only, navy on transparent
For the ten scenes with people it also looks for a second frame <id>-b.png or <id>-b.webp and writes
  kasama/assets/scenes/<id>-b.webp and <id>-b-line.webp
and rewrites kasama/assets/scenes.js (ids that have pictures, twins: ids that also have a second frame).
Safe to re-run: the same input gives the same output.
"""
import argparse, os, sys
import numpy as np
from PIL import Image

IDS = ('title glass bottle pillbox scale kitchen table jeepney unitdoor chair clock '
       'crossword callbutton nurse stairs classroom evening dawn pile waiting hands tomorrow').split()
# scenes with people have a second hand-drawn frame, <id>-b, that the game alternates with the first
TWINS = 'title bottle scale callbutton nurse stairs classroom waiting hands tomorrow'.split()
W, H = 1200, 900
NAVY = (0x1F, 0x38, 0x64)
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
OUT = os.path.join(ROOT, 'kasama', 'assets', 'scenes')
JS = os.path.join(ROOT, 'kasama', 'assets', 'scenes.js')
# luminance (0-255): at or above L_PAPER a pixel carries no ink, at or below L_INK it is full ink.
L_PAPER, L_INK = 196.0, 92.0


def line_layer(rgb):
    a = np.asarray(rgb, dtype=np.float32)
    lum = 0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]
    t = np.clip((L_PAPER - lum) / (L_PAPER - L_INK), 0, 1)
    t = t * t * (3 - 2 * t)  # smoothstep: crisp line, soft anti-aliased edge
    alpha = (t * 255 + 0.5).astype(np.uint8)
    out = np.zeros(a.shape[:2] + (4,), dtype=np.uint8)
    out[..., 0], out[..., 1], out[..., 2] = NAVY
    out[..., 3] = alpha
    return Image.fromarray(out, 'RGBA')


def find(src, sid):
    for ext in ('png', 'webp'):
        p = os.path.join(src, sid + '.' + ext)
        if os.path.isfile(p):
            return p
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True)
    ap.add_argument('--preview', help='optional folder for ivory-composite previews of the line layers')
    args = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)
    have = []
    jobs = [(sid, sid) for sid in IDS] + [(sid, sid + '-b') for sid in TWINS]
    for sid, name in jobs:
        p = find(args.src, name)
        if not p:
            continue
        im = Image.open(p).convert('RGB').resize((W, H), Image.LANCZOS)
        full = os.path.join(OUT, name + '.webp')
        line = os.path.join(OUT, name + '-line.webp')
        im.save(full, 'WEBP', quality=82, method=6)
        ln = line_layer(im)
        ln.save(line, 'WEBP', quality=90, alpha_quality=90, method=6)
        if args.preview:
            os.makedirs(args.preview, exist_ok=True)
            bg = Image.new('RGBA', (W, H), (250, 247, 240, 255))
            bg.alpha_composite(ln)
            bg.convert('RGB').save(os.path.join(args.preview, name + '-line-preview.png'))
        have.append(name)
        print('%-12s picture %6.1f KB   line %6.1f KB' % (name, os.path.getsize(full) / 1024, os.path.getsize(line) / 1024))
    if not have:
        sys.exit('no pictures found in ' + args.src)
    # keep ids already on disk from earlier runs
    on_disk = [s for s in IDS if os.path.isfile(os.path.join(OUT, s + '.webp')) and os.path.isfile(os.path.join(OUT, s + '-line.webp'))]
    twins = [s for s in TWINS if s in on_disk and os.path.isfile(os.path.join(OUT, s + '-b.webp')) and os.path.isfile(os.path.join(OUT, s + '-b-line.webp'))]
    js = ("/* Kasama scenes that have a hand-drawn picture. Written by tools/arcade/kasama_scenes.py; do not edit. */\n"
          "(function(root,factory){\n  const core=factory();\n  if(typeof module==='object'&&module.exports) module.exports=core;\n"
          "  if(root) root.KASAMA_SCENES=core;\n})(typeof window!=='undefined'?window:globalThis,function(){\n  'use strict';\n"
          "  return {ids:%s,twins:%s,w:%d,h:%d};\n});\n") % (str(on_disk).replace("'", '"'), str(twins).replace("'", '"'), W, H)
    with open(JS, 'w') as f:
        f.write(js)


if __name__ == '__main__':
    main()
