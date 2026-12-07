"""Cut the four layers of plate A7 (Filtration Barrier, images/glomerular-filtration-barrier-2d.png) into separate
images for the exploded-view hero on the Illustrations page (tools/atlas/exploded_view.py; Dec 7 2026, Dr. Rivero).

The plate's central stack is drawn as horizontal bands. We take one clean band per structure and order them the way
filtrate crosses the barrier (Bowman's space on top, capillary blood at the bottom):
  1 podocyte foot processes with slit diaphragms, 2 glomerular basement membrane (three laminae),
  3 fenestrated endothelium, 4 capillary blood.
The plate's own leader lines that cross a band are painted out (column interpolation), and the label pointer in the
blood band is covered with blood texture from the same band. Output: images/atlas-exploded/gfb-<n>.webp at the source
resolution (390 px wide). Re-run only when the plate art changes; output names carry a short hash of the source.
"""
import hashlib
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "images/glomerular-filtration-barrier-2d.png"
OUT = ROOT / "images/atlas-exploded"
X0, X1 = 500, 890
BANDS = [("foot", 607, 686), ("gbm", 461, 586), ("endo", 410, 456), ("blood", 726, 806)]


def paint_out_column(a, x0, x1, y0, y1):
    """Linear interpolation across columns x0..x1 (inclusive) for rows y0..y1, from the pixels just outside."""
    left = a[y0:y1, x0 - 2].astype(float)
    right = a[y0:y1, x1 + 2].astype(float)
    n = x1 - x0 + 1
    for k in range(n):
        t = (k + 1) / (n + 1)
        a[y0:y1, x0 + k] = (left * (1 - t) + right * t).astype(np.uint8)


def build():
    im = Image.open(SRC).convert("RGB")
    a = np.array(im)
    # The plate's vertical leader line at x 653-657 runs from the blue band down into the foot processes.
    paint_out_column(a, 651, 659, 395, 606)
    # Leader line at x ~795 crossing the top of the blue band.
    paint_out_column(a, 792, 798, 399, 420)
    # Blood band: the label pointer and the efferent arteriole label sit at x >= 760; cover them with texture
    # from x 600-730 of the same band (it holds only plasma, small red cells and solute dots).
    patch = a[724:806, 600:730].copy()
    a[724:806, 760:890] = patch
    # soften the seam
    paint_out_column(a, 757, 763, 724, 806)
    src = Image.fromarray(a)
    h = hashlib.sha1(SRC.read_bytes()).hexdigest()[:8]
    OUT.mkdir(parents=True, exist_ok=True)
    for old in OUT.glob("gfb-*.webp"):
        old.unlink()
    names = []
    for name, y0, y1 in BANDS:
        p = OUT / f"gfb-{name}.{h}.webp"
        src.crop((X0, y0, X1, y1)).save(p, "WEBP", quality=86, method=6)
        names.append((name, "/" + str(p.relative_to(ROOT)), X1 - X0, y1 - y0))
    return names


if __name__ == "__main__":
    for n in build():
        print(*n)
