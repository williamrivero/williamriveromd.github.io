"""Province choropleth for the Kidney Health Observatory (Dialysis access by province, Dec 14 2026).

Reads the Kidney Care Finder boundary file (faeldon/philippines-json-maps v1.1.1, PSGC 3Q 2026, MIT) and
returns an inline SVG map of dialysis centers per million people. Shapes are simplified
(Ramer-Douglas-Peucker) and tiny islands dropped, so the map stays small. Deterministic output.
"""
import html
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BOUNDS = ROOT / "kidney-care" / "data" / "boundaries" / "2026-3q" / "boundaries.json"

LON0, LAT0, LAT1 = 116.85, 4.5, 21.2
COSL = math.cos(math.radians(12.5))
SCALE = 62.0          # px per degree of latitude
TOL = 0.012           # simplification tolerance, degrees
MIN_AREA = 0.0009     # drop islands smaller than this (square degrees), unless it is the province's largest

# Upper bounds of the color steps (centers per million); 0 is its own "none listed" class.
BINS = [(5, "s1"), (10, "s2"), (15, "s3"), (20, "s4"), (1e9, "s5")]
LEGEND = [("s0", "None listed"), ("s1", "Under 5"), ("s2", "5 to 9.9"), ("s3", "10 to 14.9"), ("s4", "15 to 19.9"), ("s5", "20 or more")]

ALIAS = {"Isabela|990100000": "Basilan"}   # City of Isabela shape is counted with Basilan


def step(v):
    if v == 0:
        return "s0"
    for top, c in BINS:
        if v < top:
            return c
    return "s5"


def _xy(lon, lat):
    return ((lon - LON0) * COSL * SCALE, (LAT1 - lat) * SCALE)


def _rdp(pts, tol):
    if len(pts) < 4:
        return pts
    keep = [False] * len(pts)
    keep[0] = keep[-1] = True
    stack = [(0, len(pts) - 1)]
    while stack:
        a, b = stack.pop()
        ax, ay = pts[a]
        bx, by = pts[b]
        dx, dy = bx - ax, by - ay
        L = math.hypot(dx, dy)
        best, bi = -1.0, -1
        for i in range(a + 1, b):
            px, py = pts[i]
            dist = abs(dy * px - dx * py + bx * ay - by * ax) / L if L else math.hypot(px - ax, py - ay)
            if dist > best:
                best, bi = dist, i
        if best > tol and bi > 0:
            keep[bi] = True
            stack += [(a, bi), (bi, b)]
    return [p for p, k in zip(pts, keep) if k]


def _area(ring):
    s = 0.0
    for (x1, y1), (x2, y2) in zip(ring, ring[1:] + ring[:1]):
        s += x1 * y2 - x2 * y1
    return abs(s) / 2


def _path(geom):
    polys = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
    outers = [p[0] for p in polys]
    biggest = max(_area(r) for r in outers)
    parts = []
    for ring in outers:
        if _area(ring) < MIN_AREA and _area(ring) < biggest:
            continue
        r = _rdp([tuple(p) for p in ring], TOL)
        if len(r) < 4:
            continue
        pts = [_xy(*p) for p in r[:-1]]
        parts.append("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z")
    return "".join(parts)


def shapes():
    d = json.loads(BOUNDS.read_text())
    out = []
    for f in d["shapes"]["features"]:
        pr = f["properties"]
        if pr["k"] == "province":
            name = ALIAS.get(f'{pr["n"]}|{pr["c"]}', pr["n"])
            # Reconstruct source regions for the regional overlay only.
            # Isabela City stays in IX here and counts with Basilan for the Finder.
            region = int(pr["c"]) // 100_000_000
            if region == 18:
                region = {"Negros Occidental": 6, "Negros Oriental": 7, "Siquijor": 7}[name]
            if name == "Sulu":
                region = 19
            out.append((name, pr["n"], _path(f["geometry"]), region))
        elif pr["k"] == "region" and pr["n"] == "Metro Manila (NCR)":
            out.append(("Metro Manila", "Metro Manila", _path(f["geometry"]), 13))
    return out


def svg(rows, nat_pm):
    """rows: dicts with name, pop, centers, pm. Returns the map SVG."""
    by = {r["name"]: r for r in rows}
    W = round((126.75 - LON0) * COSL * SCALE)
    H = round((LAT1 - LAT0) * SCALE)
    paths = []
    missing = []
    for name, shape_name, d, region in shapes():
        r = by.get(name)
        if r is None:
            missing.append(name)
            continue
        extra = " (City of Isabela, counted with Basilan)" if shape_name != name and name == "Basilan" else ""
        tip = (f'{name}{extra}: {r["centers"]} dialysis center{"s" if r["centers"] != 1 else ""} for '
               f'{r["pop"]:,} people, {r["pm"]:g} per million')
        paths.append(f'<path class="{step(r["pm"])}" d="{d}" data-area="{html.escape(name)}" data-region="{region}" data-tip="{html.escape(tip)}"/>')
    if missing:
        raise SystemExit(f"provmap: no data row for {sorted(set(missing))}")
    # Metro Manila leader label (NCR is too small to read on its own)
    mx, my = _xy(121.02, 14.6)
    lx, ly = _xy(118.3, 15.3)
    label = (f'<g class="hs-map-lab" aria-hidden="true"><path d="M{mx:.1f} {my:.1f}L{lx + 4:.1f} {ly:.1f}"/>'
             f'<text x="{lx:.1f}" y="{ly + 4:.1f}" text-anchor="end">Metro Manila</text></g>')
    return (f'<svg class="hs-map" viewBox="0 0 {W} {H}" role="img" aria-label="Map of the Philippines shaded by '
            f'dialysis centers per million people in each province. The table below lists every province.">'
            f'<defs><pattern id="hs-hatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
            f'<rect width="6" height="6" class="hs-hb"/><line x1="0" y1="0" x2="0" y2="6" class="hs-hl"/></pattern></defs>'
            f'<g class="hs-map-g">{"".join(paths)}</g>{label}</svg>')


def legend_html():
    items = "".join(f'<li><i class="{c}"></i>{t}</li>' for c, t in LEGEND)
    return f'<ul class="hs-mapkey" aria-label="Centers per million people">{items}</ul>'
