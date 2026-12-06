#!/usr/bin/env python3
"""Hotels & landmarks layer and the offline street index for Find Kidney Care.

Reads the same Geofabrik Philippines extract as the Transport layer and writes static JSON
under kidney-care/data/landmarks/ and kidney-care/data/places/ (one dated folder per OSM
snapshot, so a published file is never overwritten with different data).

  python3 -m venv work/landmarks/venv && work/landmarks/venv/bin/pip install osmium shapely
  work/landmarks/venv/bin/python tools/locator/landmarks/build_landmarks.py work/transport/philippines-latest.osm.pbf

Everything the browser needs is precomputed: the map loads only the grid cells it shows, and
street search loads only the shard for the first letters typed. No geocoding service is called
at build time or in the browser, so searches never leave the visitor's device.
ODbL 1.0, (c) OpenStreetMap contributors. See data/locator/SOURCES.md, "Hotels & landmarks".
"""
import argparse
import json
import math
import re
import shutil
import unicodedata
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

import osmium
from shapely import STRtree, wkb
from shapely.geometry import Point

ROOT = Path(__file__).resolve().parents[3]
OUT_LM = ROOT / "kidney-care/data/landmarks"
OUT_ST = ROOT / "kidney-care/data/places"
SOURCE = "https://download.geofabrik.de/asia/philippines-latest.osm.pbf"
CELL = 0.25  # degrees; about 28 km. A city view needs 1-4 cells.

# kind code -> label. The browser holds the same table (assets/locator-places.js).
KINDS = {
    "h": "Hotel", "r": "Resort", "m": "Motel", "i": "Inn or guest house", "o": "Hostel", "a": "Serviced apartment",
    "s": "Mall", "c": "Church or place of worship", "u": "University or college", "g": "City or town hall",
    "t": "Tourist attraction or museum", "p": "Park or plaza", "f": "Airport", "x": "Police station",
    "q": "Pharmacy", "b": "Bank", "y": "ATM", "e": "Supermarket or grocery", "k": "Public market", "z": "Parking",
}
LODGING = set("hrmioa")
UNNAMED = {"y": "ATM", "z": "Parking"}  # kinds kept without a name; the label stands in
NO_SEARCH = set("yz")                  # too many identical names to be useful in the search box
STREET_TYPES = {"motorway", "trunk", "primary", "secondary", "tertiary", "unclassified", "residential",
                "living_street", "pedestrian", "service", "road"}
SKIP_NAME = re.compile(r"(?i)^(unnamed|no name|none|n/?a|road|street|kalye|daan)$")


def kind(t):
    """Return the kind code for an OSM object, or None. Only explicit tags; nothing is inferred."""
    if t.get("disused") == "yes" or t.get("abandoned") == "yes" or t.get("proposed") == "yes":
        return None
    tour, amen = t.get("tourism"), t.get("amenity")
    if tour == "hotel": return "h"
    if tour == "resort" or t.get("leisure") == "resort": return "r"
    if tour == "motel": return "m"
    if tour == "guest_house": return "i"
    if tour == "hostel": return "o"
    if tour == "apartment": return "a"
    if t.get("shop") == "mall": return "s"
    if amen == "place_of_worship": return "c"
    if amen in ("university", "college"): return "u"
    if amen == "townhall": return "g"
    if amen == "marketplace": return "k"
    if tour in ("attraction", "museum") or t.get("historic") == "monument": return "t"
    if t.get("leisure") == "park" or t.get("place") == "square": return "p"
    if t.get("aeroway") == "aerodrome" and (t.get("iata") or t.get("aerodrome") in ("international", "public", "regional")
                                             or t.get("aerodrome:type") in ("international", "public", "regional")):
        return "f"
    if amen == "police": return "x"
    if amen == "pharmacy" or t.get("healthcare") == "pharmacy": return "q"
    if amen == "bank": return "b"
    if amen == "atm": return "y"
    if t.get("shop") in ("supermarket", "grocery"): return "e"
    if amen == "parking" and t.get("access") in (None, "yes", "public", "customers", "permissive") and t.get("parking") != "street_side":
        return "z"
    return None


def wheelchair(t, k):
    """'y' yes, 'l' limited, 'n' no, '' unknown. Parking with marked disabled spaces counts as 'y'."""
    v = t.get("wheelchair")
    if v in ("yes", "designated"): return "y"
    if v == "limited": return "l"
    if v == "no": return "n"
    cap = t.get("capacity:disabled", "")
    if k == "z" and (cap == "yes" or cap.isdigit() and int(cap) > 0): return "y"
    return ""


def clean(s):
    return re.sub(r"\s+", " ", (s or "").strip())


def fold(s):
    s = unicodedata.normalize("NFKD", s.lower())
    s = "".join(ch for ch in s if not unicodedata.combining(ch))
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def phone(t):
    v = clean(t.get("phone") or t.get("contact:phone") or "")
    v = re.split(r"[;,/]", v)[0].strip()
    return v if re.fullmatch(r"\+?[0-9 ()\-]{7,20}", v) else ""


def website(t):
    v = clean(t.get("website") or t.get("contact:website") or "")
    if v and not v.startswith(("http://", "https://")): v = "https://" + v
    return v if re.fullmatch(r"https?://[^\s\"'<>]{3,200}", v) and not re.search(r"(?i)google\.|goo\.gl", v) else ""


class Admin:
    """Barangay (admin_level 10), city/municipality (6) and province (4) lookup, plus nearest place nodes."""
    def __init__(self, path):
        fac = osmium.geom.WKBFactory()
        self.levels = {4: [], 6: [], 10: []}
        fp = (osmium.FileProcessor(path).with_areas(osmium.filter.TagFilter(("boundary", "administrative")))
              .with_filter(osmium.filter.EntityFilter(osmium.osm.AREA)))
        for a in fp:
            lv = a.tags.get("admin_level")
            if lv not in ("4", "6", "10") or not a.tags.get("name"): continue
            try: g = wkb.loads(fac.create_multipolygon(a), hex=True)
            except Exception: continue
            self.levels[int(lv)].append((clean(a.tags["name"]), g))
        self.trees = {lv: STRtree([g for _, g in items]) for lv, items in self.levels.items()}
        self.places, self.towns = [], []  # (lon, lat, name) from place nodes, for points outside mapped boundaries
        for o in osmium.FileProcessor(path, osmium.osm.NODE).with_filter(osmium.filter.KeyFilter("place")):
            p = o.tags.get("place")
            if p in ("village", "suburb", "quarter", "neighbourhood", "hamlet") and o.tags.get("name"):
                self.places.append((o.location.lon, o.location.lat, clean(o.tags["name"])))
            elif p in ("city", "town", "municipality") and o.tags.get("name"):
                self.towns.append((o.location.lon, o.location.lat, clean(o.tags["name"])))
        self.pgrid, self.tgrid = defaultdict(list), defaultdict(list)
        for p in self.places: self.pgrid[(int(p[0] * 20), int(p[1] * 20))].append(p)
        for p in self.towns: self.tgrid[(int(p[0] * 5), int(p[1] * 5))].append(p)

    def area(self, lv, pt):
        hits = self.trees[lv].query(pt, predicate="within")
        if not len(hits): return ""
        # smallest polygon wins where boundaries overlap
        best = min(hits, key=lambda i: self.levels[lv][i][1].area)
        return self.levels[lv][best][0]

    def near_place(self, lon, lat, km=1.5, towns=False):
        best, bd = "", km
        grid, k = (self.tgrid, 5) if towns else (self.pgrid, 20)
        gx, gy = int(lon * k), int(lat * k)
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                for p in grid.get((gx + dx, gy + dy), ()):
                    d = haversine(lon, lat, p[0], p[1])
                    if d < bd: best, bd = p[2], d
        return best

    def locality(self, lon, lat):
        """'Barangay, City' (or 'City, Province'), from the boundaries mapped in OSM."""
        pt = Point(lon, lat)
        city = self.area(6, pt) or self.near_place(lon, lat, 15, towns=True)
        brgy = self.area(10, pt) or self.near_place(lon, lat)
        prov = self.area(4, pt)
        parts = [x for x in (brgy, city) if x]
        if not brgy and prov and prov != city: parts.append(prov)
        out = []
        for x in parts:
            if fold(x) not in [fold(y) for y in out]: out.append(x)
        return ", ".join(out)


def haversine(lon1, lat1, lon2, lat2):
    r = math.radians
    a = math.sin(r(lat2 - lat1) / 2) ** 2 + math.cos(r(lat1)) * math.cos(r(lat2)) * math.sin(r(lon2 - lon1) / 2) ** 2
    return 12742 * math.asin(math.sqrt(a))


def snapshot(path):
    reader = osmium.io.Reader(str(path), osmium.osm.osm_entity_bits.NOTHING)
    ts = reader.header().get("osmosis_replication_timestamp")
    reader.close()
    if not ts: raise SystemExit("PBF header has no osmosis_replication_timestamp; refusing to guess the snapshot date")
    return ts


def extract(path):
    pois, ways = [], defaultdict(list)
    keys = osmium.filter.KeyFilter("tourism", "amenity", "shop", "aeroway", "leisure", "historic", "highway", "place", "healthcare")
    for o in osmium.FileProcessor(path).with_locations().with_filter(keys):
        t = o.tags
        if o.is_relation(): continue
        name = clean(t.get("name:en") if t.get("name:en") and not t.get("name") else t.get("name"))
        if not name or len(name) < 3 or SKIP_NAME.match(name):
            k0 = kind(t) if not t.get("highway") else None
            if k0 not in UNNAMED: continue
            name = clean(t.get("brand") or t.get("operator") or "")
            name = (name + " " + UNNAMED[k0]) if name and k0 == "y" and "atm" not in name.lower() else name or UNNAMED[k0]
        if o.is_way():
            pts = [(n.lon, n.lat) for n in o.nodes if n.location.valid()]
            if not pts: continue
            h = t.get("highway")
            if h in STREET_TYPES and t.get("area") != "yes":
                ways[name].append(pts)
                continue
            xs, ys = [p[0] for p in pts], [p[1] for p in pts]
            lon, lat = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2  # bounding-box center, as for Transport
        elif o.is_node():
            if t.get("place") and t.get("place") != "square": continue
            lon, lat = o.location.lon, o.location.lat
        else:
            continue
        k = kind(t)
        if k: pois.append((k, name, lon, lat, phone(t) if k in LODGING or k == "q" else "", website(t) if k in LODGING else "",
                           wheelchair(t, k), ("w" if o.is_way() else "n") + str(o.id)))
    return pois, ways


def dedupe_pois(pois):
    """The same place is sometimes mapped as a node and as a building: keep one per type+name within 150 m
    (30 m for ATMs, banks, pharmacies, shops and parking, where same-name neighbors are often real)."""
    seen, out = defaultdict(list), []
    for p in sorted(pois, key=lambda p: (p[7][0] != "w", p[7])):  # prefer the mapped building
        group = "lodging" if p[0] in LODGING else p[0] if p[0] in "qbyekz" else "landmark"
        near = 0.03 if p[0] in "qbyekz" else 0.15
        gx, gy = int(p[2] * 500), int(p[3] * 500)  # ~220 m cells
        if any(haversine(p[2], p[3], q[2], q[3]) < near for dx in (-1, 0, 1) for dy in (-1, 0, 1)
               for q in seen[(group, fold(p[1]), gx + dx, gy + dy)]): continue
        seen[(group, fold(p[1]), gx, gy)].append(p); out.append(p)
    return out


def streets(ways, admin):
    """One entry per street name per locality: ways with the same name within about 1.5 km are joined."""
    out = []
    for name, segs in ways.items():
        clusters = []  # [points, sum lon, sum lat, n]
        for seg in segs:
            mid = seg[len(seg) // 2]
            for c in clusters:
                if haversine(mid[0], mid[1], c[1] / c[3], c[2] / c[3]) < 1.5:
                    c[0].extend(seg); c[1] += mid[0]; c[2] += mid[1]; c[3] += 1; break
            else:
                clusters.append([list(seg), mid[0], mid[1], 1])
        for pts, sx, sy, n in clusters:
            cx, cy = sx / n, sy / n
            lon, lat = min(pts, key=lambda p: (p[0] - cx) ** 2 + (p[1] - cy) ** 2)  # a point on the street itself
            out.append([name, admin.locality(lon, lat), round(lon, 5), round(lat, 5)])
    # same name and locality from two clusters: keep both only when far apart (long roads cross a town)
    return out


def shard_key(name, n=2):
    """First letters of the street name's first word; the browser picks the longest key the manifest lists."""
    words = fold(name).split()
    return (words[0][:n] if words else "_").ljust(n, "_")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("pbf")
    a = ap.parse_args()
    ts = snapshot(a.pbf)
    day = ts[:10]
    print("snapshot", ts)
    admin = Admin(a.pbf)
    print("admin areas", {k: len(v) for k, v in admin.levels.items()}, "places", len(admin.places))
    pois, ways = extract(a.pbf)
    pois = dedupe_pois(pois)
    print("pois", len(pois), "street names", len(ways))

    # ── landmarks: grid cells ──
    cells = defaultdict(list)
    counts = Counter()
    named = []  # landmarks also go into the name index, so "SM Megamall" or a hotel name can be searched
    for k, name, lon, lat, tel, web, wc, _ in pois:
        row = [k, name, round(lon, 5), round(lat, 5), admin.locality(lon, lat), tel, web, wc]
        if k not in NO_SEARCH: named.append([name, row[4], row[2], row[3], k])
        while len(row) > 5 and not row[-1]: row.pop()  # drop empty trailing phone / website / wheelchair
        cells[f"{math.floor(lon / CELL)}_{math.floor(lat / CELL)}"].append(row)
        counts[k] += 1
    d = OUT_LM / day
    if d.exists(): shutil.rmtree(d)
    d.mkdir(parents=True)
    for key, rows in cells.items():
        rows.sort(key=lambda r: (r[0] not in LODGING, r[1]))
        (d / f"{key}.json").write_text(json.dumps(rows, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    manifest = {"snapshot": ts, "source": SOURCE, "license": "ODbL-1.0", "cell": CELL, "dir": day,
                "kinds": KINDS, "counts": dict(sorted(counts.items())), "lodging": sum(counts[k] for k in LODGING),
                "cells": {k: len(v) for k, v in sorted(cells.items())}}
    (d / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")

    # ── name index (streets + landmarks): shards by the first letters of the name ──
    rows = streets(ways, admin)
    shards = defaultdict(list)
    for r in rows + named: shards[shard_key(r[0])].append(r)
    for key in [k for k, v in shards.items() if len(v) > 2500]:  # "sa", "ma" ...: split by a third letter
        for r in shards.pop(key): shards[shard_key(r[0], 3)].append(r)
    d = OUT_ST / day
    if d.exists(): shutil.rmtree(d)
    d.mkdir(parents=True)
    for key, items in shards.items():
        items.sort(key=lambda r: (fold(r[0]), r[1]))
        (d / f"{key}.json").write_text(json.dumps(items, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    (d / "manifest.json").write_text(json.dumps({"snapshot": ts, "source": SOURCE, "license": "ODbL-1.0", "dir": day,
        "streets": len(rows), "places": len(named), "shards": sorted(shards)}, separators=(",", ":")) + "\n", encoding="utf-8")
    print("landmark cells", len(cells), dict(counts), "lodging", manifest["lodging"])
    print("streets", len(rows), "shards", len(shards))


if __name__ == "__main__":
    main()
