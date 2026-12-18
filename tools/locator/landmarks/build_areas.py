"""Cities, municipalities and provinces for the Finder's search suggestions (areas.json).

Dec 18 2026 UX review: typing "Davao", "Iloilo", "Baguio" or "Lucena" suggested only streets with those names
(Davao Street in Tacloban, Quezon City ...), so the first suggestion sent the map to the wrong island. This adds a
small area index next to the name shards, built only from data already published with the Finder:

- cities and municipalities: the locality names in the OpenStreetMap place shards (field 2, "barangay, city"),
  split by the PSGC province (or Metro Manila) their points fall in, so the three San Fernandos stay apart.
  The point shown is the city or municipal hall when OpenStreetMap maps one in that town, else the median of the
  town's mapped streets and places.
- provinces: the PSGC 3Q 2026 province label points and outline bounds already in boundaries.<hash>.json.

Usage (repo root):  python3 tools/locator/landmarks/build_areas.py
Writes kidney-care/data/places/<newest dated folder>/areas.json (assets/locator-places.js reads it from namesDir).
Re-running on the same inputs writes the same bytes.
"""
import glob
import json
import re
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PLACES = sorted(p for p in (ROOT / "kidney-care/data/places").iterdir() if p.is_dir() and re.match(r"\d{4}-\d\d-\d\d$", p.name))[-1]
BOUNDS = sorted(glob.glob(str(ROOT / "kidney-care/data/boundaries/*/boundaries.*.json")))
BOUNDS = [b for b in BOUNDS if re.search(r"boundaries\.[0-9a-f]{10}\.json$", b)][-1]
MIN_POINTS = 4  # a locality must have at least this many mapped streets/places in one province to be listed


def rings(geom):
    polys = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
    return [poly for poly in polys]


def bbox(geom):
    xs, ys = [], []
    for poly in rings(geom):
        for x, y in poly[0]:
            xs.append(x); ys.append(y)
    return min(xs), min(ys), max(xs), max(ys)


def inside(x, y, poly):
    def in_ring(ring):
        hit = False
        j = len(ring) - 1
        for i in range(len(ring)):
            xi, yi = ring[i]; xj, yj = ring[j]
            if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / ((yj - yi) or 1e-12) + xi:
                hit = not hit
            j = i
        return hit
    return in_ring(poly[0]) and not any(in_ring(h) for h in poly[1:])


def main():
    b = json.loads(Path(BOUNDS).read_text())
    areas = []  # (name, bbox, polys)
    for f in b["shapes"]["features"]:
        k, n = f["properties"]["k"], f["properties"]["n"]
        if k == "province" or (k == "region" and "NCR" in n.upper() or k == "region" and "National Capital" in n):
            areas.append(("Metro Manila" if k == "region" else n, bbox(f["geometry"]), rings(f["geometry"])))

    def province_of(x, y):
        for name, (w, s, e, nn), polys in areas:
            if w <= x <= e and s <= y <= nn and any(inside(x, y, p) for p in polys):
                return name
        return None

    rows = []
    for path in sorted(PLACES.glob("*.json")):
        if path.name in ("manifest.json", "areas.json"):
            continue
        rows.extend(json.loads(path.read_text()))
    seen, groups, halls = set(), {}, {}
    for r in rows:
        if not r[1]:
            continue
        key = (r[0], r[1], r[2], r[3])
        if key in seen:
            continue
        seen.add(key)
        town = r[1].split(", ")[-1].strip()
        if not town:
            continue
        prov = province_of(r[2], r[3])
        if not prov:
            continue
        groups.setdefault((town, prov), []).append((r[2], r[3]))
        if len(r) > 4 and r[4] == "g" and re.search(r"\b(city|municipal|town) hall\b|\bmunicipio\b", r[0], re.I) \
                and not re.search(r"barangay|district|annex|old ", r[0], re.I):
            halls.setdefault((town, prov), []).append((r[0], r[2], r[3]))

    def bare(s):
        return re.sub(r"\b(city of|city|municipality of)\b", "", s.lower()).strip()

    top = {}
    for (town, prov), pts in groups.items():
        if len(pts) > len(top.get(town, ())):
            top[town] = pts
    province_names = {a[0].lower() for a in areas}
    cities = []
    for (town, prov), pts in groups.items():
        if len(pts) < MIN_POINTS:
            continue
        # spill-over across a border (9 "Davao City" streets inside Davao del Norte) is not a second town
        main = top[town]
        if pts is not main and len(pts) < 0.05 * len(main):
            mx, my = statistics.median(p[0] for p in main), statistics.median(p[1] for p in main)
            gx, gy = statistics.median(p[0] for p in pts), statistics.median(p[1] for p in pts)
            if ((mx - gx) ** 2 + (my - gy) ** 2) ** 0.5 * 111 < 60:
                continue
        # a locality spelled like a province ("Iloilo", "Davao de Oro") is the province suggestion's job
        if town.lower() in province_names:
            continue
        cand = halls.get((town, prov), [])
        named = [h for h in cand if bare(town) and bare(town) in h[0].lower()]
        if named or cand:
            h = sorted(named or cand)[0]
            x, y, hall = h[1], h[2], 1
        else:
            x = statistics.median(p[0] for p in pts); y = statistics.median(p[1] for p in pts); hall = 0
        cities.append([town, prov, round(x, 5), round(y, 5), len(pts), hall])
    cities.sort(key=lambda c: (c[0].lower(), c[1]))

    provinces = []
    labels = {f["properties"]["n"]: f["geometry"]["coordinates"] for f in b["labels"]["features"] if f["properties"]["k"] == "province"}
    for name, (w, s, e, n), _ in areas:
        if name == "Metro Manila" or name == "Special Geographic Area":
            continue
        x, y = labels.get(name, [(w + e) / 2, (s + n) / 2])
        provinces.append([name, round(x, 4), round(y, 4), [round(w, 3), round(s, 3), round(e, 3), round(n, 3)]])
    # duplicate province names (Isabela province vs Isabela City shapes) keep the larger outline only
    best = {}
    for p in provinces:
        area = (p[3][2] - p[3][0]) * (p[3][3] - p[3][1])
        if p[0] not in best or area > best[p[0]][0]:
            best[p[0]] = (area, p)
    provinces = sorted((v[1] for v in best.values()), key=lambda p: p[0])

    out = {
        "source": "Cities and municipalities: OpenStreetMap contributors (ODbL), place-name shards in this folder; "
                  "provinces: " + b["source"],
        "fields": {"cities": ["name", "province", "lon", "lat", "mapped points", "point is the city or municipal hall"],
                   "provinces": ["name", "lon", "lat", "bounds w,s,e,n"]},
        "cities": cities,
        "provinces": provinces,
    }
    dest = PLACES / "areas.json"
    dest.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")) + "\n")
    print(f"{dest.relative_to(ROOT)}: {len(cities)} cities/municipalities, {len(provinces)} provinces, {dest.stat().st_size:,} bytes")


if __name__ == "__main__":
    sys.exit(main())
