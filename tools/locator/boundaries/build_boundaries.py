"""Provinces & regions layer for Kidney Care Finder.

Source: faeldon/philippines-json-maps v1.1.1 (PSGC 3Q 2026), MIT, copyright James Faeldon; medium-resolution GeoJSON
(latest/geojson/country/medres/country.0.01.json and latest/geojson/regions/medres/provdists-region-<code>.0.01.json).
Download those 19 files into --src, then: python3 tools/locator/boundaries/build_boundaries.py --src /tmp/bnd
Writes kidney-care/data/boundaries/2026-3q/boundaries.json: region and province outlines (simplified ~400 m, 3 decimals)
and one label point per area. NCR's four districts are left out (NCR is shown as a region)."""
import argparse, json, re, pathlib
from shapely.geometry import shape, mapping
ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = ROOT / "kidney-care/data/boundaries/2026-3q"
TOL = 0.004

def short_region(n):
    m = re.match(r"(Region [IVX]+(?:-[AB])?) \((.+)\)", n)
    if m: return f"{m.group(2)} ({m.group(1)})"
    return {"National Capital Region (NCR)": "Metro Manila (NCR)", "Cordillera Administrative Region (CAR)": "Cordillera (CAR)",
            "Bangsamoro Autonomous Region In Muslim Mindanao (BARMM)": "Bangsamoro (BARMM)", "MIMAROPA Region": "MIMAROPA",
            "Negros Island Region (NIR)": "Negros Island Region (NIR)"}.get(n, n)

def short_prov(n):
    n = re.sub(r"\s*\(Not a Province\)", "", n)
    return n.replace("City of ", "") if n.startswith("City of Isabela") else n

def rnd(geom):
    def r(c):
        if isinstance(c[0], (int, float)): return [round(c[0], 3), round(c[1], 3)]
        return [r(x) for x in c]
    g = mapping(geom); return {"type": g["type"], "coordinates": r(g["coordinates"])}

def feat(f, name, kind, code):
    g = shape(f["geometry"]).simplify(TOL, preserve_topology=True)
    if g.is_empty: return None, None
    pt = g.representative_point() if kind == "province" else max(getattr(g, "geoms", [g]), key=lambda p: p.area).representative_point()
    return ({"type": "Feature", "properties": {"k": kind, "n": name, "c": code}, "geometry": rnd(g)},
            {"type": "Feature", "properties": {"k": kind, "n": name}, "geometry": {"type": "Point", "coordinates": [round(pt.x, 4), round(pt.y, 4)]}})

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--src", default="/tmp/bnd"); a = ap.parse_args(); src = pathlib.Path(a.src)
    shapes, labels = [], []
    for f in json.load(open(src / "country-medres.json"))["features"]:
        p = f["properties"]; s, l = feat(f, short_region(p["adm1_en"]), "region", p["adm1_psgc"])
        if s: shapes.append(s); labels.append(l)
    for path in sorted(src.glob("prov-*.json")):
        for f in json.load(open(path))["features"]:
            p = f["properties"]
            if p.get("geo_level") == "Dist": continue
            s, l = feat(f, short_prov(p["adm2_en"]), "province", p["adm2_psgc"])
            if s: shapes.append(s); labels.append(l)
    OUT.mkdir(parents=True, exist_ok=True)
    data = {"source": "faeldon/philippines-json-maps v1.1.1, PSGC 3Q 2026 (MIT)", "shapes": {"type": "FeatureCollection", "features": shapes},
            "labels": {"type": "FeatureCollection", "features": labels}}
    (OUT / "boundaries.json").write_text(json.dumps(data, separators=(",", ":"), ensure_ascii=False))
    print(sum(1 for s in shapes if s["properties"]["k"] == "region"), "regions,", sum(1 for s in shapes if s["properties"]["k"] == "province"), "provinces,",
          (OUT / "boundaries.json").stat().st_size // 1024, "KB")

if __name__ == "__main__": main()
