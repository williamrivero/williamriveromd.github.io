"""Find a Kidney Center: geocode the PhilHealth Z Benefits kidney facilities (Dec 2 2026).

Input  data/locator/zben_rows.csv (tools/locator/extract_zbenefits.py), one row per package listing.
Output data/locator/zben_geocoded.csv, one row per facility, with its packages, PSGC municipality code, point and
       precision, and the id of the matching freestanding dialysis clinic when the same place is on that list.

Same rules as geocode_fdc.py / city_center_points.py (their helpers are loaded from geocode_fdc.py): Nominatim,
1 request per 1.1 s, User-Agent RenalCareMatters-DialysisGeocoding/1.0 (admin@renalcarematters.com), every response
cached in ~/Downloads/Dialysis Locator/geocoding_cache, every point checked inside the PSGC municipality polygon
(faeldon/philippines-json-maps, PSGC 2026-3Q) after rounding. Order: facility name -> named street -> city hall /
town center (the city-center point already used for the dialysis clinics when there is one). No point is invented.

    /usr/bin/python3 tools/locator/geocoding/geocode_zbenefits.py      (needs the shapely in .geocoding_deps)
"""
import ast, csv, collections, difflib, hashlib, json, math, os, re, sys, time, unicodedata, urllib.error, urllib.parse, urllib.request  # noqa: F401 (the geocode_fdc.py helpers use them)
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
WORK = Path(os.environ.get("LOCATOR_WORK", Path.home() / "Downloads" / "Dialysis Locator"))
sys.path.insert(0, str(WORK / ".geocoding_deps"))
from shapely.geometry import shape, Point  # noqa: E402
from shapely.ops import unary_union  # noqa: E402

CACHE = WORK / "geocoding_cache"
UA = "RenalCareMatters-DialysisGeocoding/1.0 (admin@renalcarematters.com)"
last = 0; calls = 0; errors = []; rejections = []
_src = ast.parse((Path(__file__).resolve().parent / "geocode_fdc.py").read_text())
exec(compile(ast.Module(body=[n for n in _src.body if isinstance(n, ast.FunctionDef)], type_ignores=[]), "geocode_fdc.py", "exec"))

IN = REPO / "data" / "locator" / "zben_rows.csv"
FDC = REPO / "data" / "locator" / "fdc_geocoded_v2.csv"
OUT = REPO / "data" / "locator" / "zben_geocoded.csv"
PKG_ORDER = ["kt", "kt_post_adult", "kt_post_child", "pd"]

# PSGC region prefix (first two digits) -> the region names the dialysis-clinic list uses
PSGC_REGION = {"01": "REGION I", "02": "REGION II", "03": "REGION III", "04": "REGION IV-A", "17": "REGION IV-B",
               "05": "REGION V", "06": "REGION VI", "07": "REGION VII", "08": "REGION VIII", "09": "REGION IX",
               "10": "REGION X", "11": "REGION XI", "12": "REGION XII", "13": "NCR", "14": "CORDILLERA ADMINISTRATIVE REGION",
               "16": "CARAGA REGION", "19": "BANGSAMORO AUTONOMOUS REGION OF MUSLIM MINDANAO"}


def n(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().upper()
    s = re.sub(r"\bSTA\.?\s", "SANTA ", s); s = re.sub(r"\bSTO\.?\s", "SANTO ", s)
    s = re.sub(r"\(.*?\)", " ", s)
    s = re.sub(r"\b(CITY OF|CITY|PROVINCE OF|PROVINCE)\b", " ", s)
    return " ".join(re.findall(r"[A-Z0-9]+", s))


def nname(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\b(inc|corp|corporation|co|ltd|opc)\b\.?", " ", s)
    return " ".join(re.findall(r"[a-z0-9]+", s))


# ── boundaries and the dialysis-clinic list (for PSGC codes, regions and city-center points) ─────────────────────
polys, bnames = {}, {}
for p in sorted((CACHE / "boundaries_hires").glob("*.json")):
    for f in json.loads(p.read_text())["features"]:
        code = str(f["properties"]["adm3_psgc"]).zfill(10)
        g = shape(f["geometry"]); polys[code] = g if g.is_valid else g.buffer(0); bnames[code] = f["properties"]


def polygon(code):
    if code in polys:
        return polys[code]
    if code.startswith("13806"):
        return unary_union([g for k, g in polys.items() if k.startswith("13806")])


fdc = list(csv.DictReader(open(FDC, newline="", encoding="utf-8")))
by_mp, prov_prefix, region_of, center = {}, collections.defaultdict(collections.Counter), {}, {}
for r in fdc:
    code = r["psgc_municipality_code"]
    by_mp.setdefault((n(r["Municipality"]), n(r["Province / City"])), code)
    prov_prefix[n(r["Province / City"])][code[:5]] += 1
    region_of[code] = r["Region (standard)"]
    region_of.setdefault(code[:5], r["Region (standard)"])
    if r["precision"] == "city_center" and r.get("point_source") in ("city hall", "town place node"):
        center[code] = (r["latitude"], r["longitude"], r["point_source"], r["geocoder_query"], r["geocoder_display_name"])


def variants(name):
    """Shorter spellings of a hospital name, the way OpenStreetMap usually has it."""
    out = []
    v = re.sub(r"\s*\(.*?\)", "", name)                       # DAVAO DOCTORS HOSPITAL (CLINICA HILARIO)
    v = re.sub(r",?\s*\b(INC|CORP)\.?\b", "", v).strip(" ,")
    v = re.sub(r"^DR\.\s+", "", v)
    v = v.replace("&", "AND")
    out.append(v)
    out.append(re.sub(r"\s+(AND|&)\s+MEDICAL CENTER$", "", v))   # BAGUIO GENERAL HOSPITAL AND MEDICAL CENTER
    out.append(re.sub(r"\s+-\s+.*$", "", v))                      # ALLIED CARE EXPERTS (ACE) MEDICAL CENTER - TACLOBAN
    out.append(re.sub(r"^HEALTHWAY\s+", "", v))
    out.append(re.sub(r"\bREGION I\b", "REGION 1", v))
    out.append(re.sub(r"\s+FOUNDATION OF .*$", "", v))           # CAPITOL UNIVERSITY MEDICAL CENTER FOUNDATION OF CAGAYAN
    if "(ACE)" in name:
        out.append("ACE MEDICAL CENTER")
    return [x.title() for x in dict.fromkeys(o.strip() for o in out) if x and x != name]

# names on the Z list that differ from the clinic list or the boundary names (checked by hand)
MANUAL = {("ERMITA MANILA", "METRO MANILA"): "1380600000", ("SANTA CRUZ MANILA", "METRO MANILA"): "1380600000",
          ("DARAGA", "ALBAY"): None, ("COTABATO", "COTABATO"): None}


def psgc(muni, prov):
    m, p = n(muni), n(prov)
    if (m, p) in MANUAL and MANUAL[(m, p)]:
        return MANUAL[(m, p)], "manual"
    for key in ((m, p), (m, m)):
        if key in by_mp:
            return by_mp[key], "clinic list"
    # province prefix from the clinic list, then the boundary name inside it
    prefixes = [k for k, _ in prov_prefix.get(p, collections.Counter()).most_common()]
    if p == "METRO MANILA":
        prefixes = ["13"]
    for pre in prefixes or [""]:
        hits = [c for c, pr in bnames.items() if c.startswith(pre if pre else "X") and n(pr["adm3_en"]) == m]
        if len(hits) == 1:
            return hits[0], "boundary name"
    hits = [c for c, pr in bnames.items() if n(pr["adm3_en"]) == m]
    if len(hits) == 1:
        return hits[0], "boundary name (whole country)"
    return "", "unmatched"


ADDR_STOP = {"street", "st", "avenue", "ave", "road", "rd", "boulevard", "blvd", "highway", "hwy", "hi", "way", "drive", "dr",
             "brgy", "bgy", "barangay", "corner", "cor", "city", "district", "dist", "g", "f", "floor", "flr", "bldg", "building",
             "national", "no", "purok", "zone", "poblacion", "the", "of", "and", "sr", "jr", "e"}


def addr_words(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    return {w for w in re.findall(r"[a-z]+", s) if len(w) > 2 and w not in ADDR_STOP}


def manila_code(code):
    return "1380600000" if code.startswith("13806") else code


def main():
    rows = list(csv.DictReader(open(IN, newline="", encoding="utf-8")))
    fac = {}
    for r in rows:
        key = (nname(r["name"]), n(r["municipality"]))
        f = fac.setdefault(key, {"name": r["name"], "category": r["category"], "street": r["street"],
                                 "municipality": r["municipality"], "province": r["province"], "sector": r["sector"],
                                 "z_region": r["region"], "packages": [], "listing": []})
        if r["package"] not in f["packages"]:
            f["packages"].append(r["package"])
        f["listing"].append(f'{r["package"]} No. {r["No."]}')
        for k in ("category", "street", "sector"):
            if f[k] != r[k]:
                print("DIFFERS between sections:", r["name"], k, f[k], "|", r[k])
    print("facilities", len(fac), flush=True)
    out = []
    for i, f in enumerate(fac.values(), 1):
        code, how = psgc(f["municipality"], f["province"])
        if f["municipality"].upper().startswith("DARAGA"):
            code, how = next(c for c, pr in bnames.items() if c.startswith("05") and n(pr["adm3_en"]) == "DARAGA"), "boundary name"
        if f["municipality"].upper() == "COTABATO CITY":
            code, how = by_mp[("COTABATO", "COTABATO")], "clinic list (Cotabato City)"
        poly = polygon(code) if code else None
        notes = [f"PSGC from {how}"]
        loc = ", ".join(dict.fromkeys([re.sub(r"\s*\(.*?\)", "", f["municipality"]).title(), f["province"].title(), "Philippines"]))
        loc = loc.replace("Metro Manila, Philippines", "Metro Manila, Philippines")
        best = None
        if poly is None:
            notes.append("no municipality polygon")
        else:
            name = re.sub(r",?\s*\b(INC|CORP)\.?$", "", f["name"]).strip()
            name = re.sub(r"^UP-", "", name)
            queries = [("facility", f"{name}, {loc}"), ("facility", f"{name}, Philippines")]
            city = re.sub(r"^City of ", "", bnames.get(code, {}).get("adm3_en", "") or f["municipality"].title())
            city = "Manila" if code.startswith("13806") else re.sub(r"\s*\(.*?\)", "", city)
            for v in variants(name):
                queries += [("facility", f"{v}, {city}, Philippines")]
            queries += [("street", f'{f["street"]}, {loc}')]
            for level, q in queries:
                if best:
                    break
                for hit in search(q):
                    typ = hit.get("type", ""); cat = hit.get("category", ""); addr = hit.get("addresstype", ""); hn = hit.get("name", "")
                    if level == "facility":
                        ok = (typ in ("clinic", "hospital", "doctors", "dialysis", "healthcare") or cat == "healthcare"
                              or (hit.get("extratags") or {}).get("healthcare") in ("dialysis", "clinic", "hospital")) \
                            and nameok(q.split(",")[0], hn) and (nameok(hn, q.split(",")[0]) or typ == "hospital") \
                            and not re.search(r"\b(annex|extension|satellite)\b", hn, re.I)    # an annex is another site
                    else:
                        ok = (addr in ("house", "building", "road", "street") or cat == "highway") and streetmatch(f["street"], hit)
                    if not ok:
                        continue
                    lat, lon = float(hit["lat"]), float(hit["lon"])
                    if not poly.covers(Point(round(lon, 6), round(lat, 6))):
                        rejections.append((f["name"], q, lat, lon, hit.get("display_name", ""))); continue
                    best = (lat, lon, level, q, hit.get("display_name", ""), ""); break
            if not best and manila_code(code) in center or (not best and code in center):
                c = center.get(code) or center.get(manila_code(code))
                best = (float(c[0]), float(c[1]), "city_center", c[3], c[4], c[2])
            if not best:
                base = re.sub(r"\s+City$", "", city)
                prov = f["province"].title()
                for q in (f"{base} City Hall, {prov}, Philippines", f"{base} Municipal Hall, {prov}, Philippines", f"{base} City Hall, Philippines"):
                    for h in search(q):
                        nm = h.get("name", "").lower()
                        if re.search(r"\b(city|municipal|town) hall\b", nm) and not re.search(r"\b(barangay|brgy)\b", nm) \
                                and poly.covers(Point(round(float(h["lon"]), 6), round(float(h["lat"]), 6))):
                            best = (float(h["lat"]), float(h["lon"]), "city_center", q, h.get("display_name", ""), "city hall"); break
                    if best:
                        break
            if not best:
                for q in (f"{city}, {f['province'].title()}, Philippines", f"{base}, Philippines"):
                    for h in search(q):
                        if h.get("osm_type") == "node" and h.get("category") == "place" and h.get("type") in ("city", "town", "municipality") \
                                and poly.covers(Point(round(float(h["lon"]), 6), round(float(h["lat"]), 6))):
                            best = (float(h["lat"]), float(h["lon"]), "city_center", q, h.get("display_name", ""), "town place node"); break
                    if best:
                        break
        # the same place on the freestanding dialysis-clinic list?
        # same name in the same city AND a shared street or barangay word; a different address is reported, not linked
        link, cands = "", []
        for r in fdc:
            if manila_code(r["psgc_municipality_code"]) != manila_code(code) or nname(r["Facility"]) != nname(f["name"]):
                continue
            cands.append((len(addr_words(r["Street"]) & addr_words(f["street"])), r))
        cands.sort(key=lambda t: -t[0])
        for k, (shared, r) in enumerate(cands):
            if shared and k == 0:
                link = r["No."]
                notes.append(f'same place as dialysis clinic No. {r["No."]} ({r["Facility"]}, {r["Street"]}; {shared} address words shared)')
            else:
                notes.append(f'same name as dialysis clinic No. {r["No."]} at another address ({r["Street"]}): not linked')
        lat = lon = None
        if best:
            lat, lon, prec, q, disp, ps = best
        else:
            prec, q, disp, ps = "unmatched", "", "", ""
        out.append({"name": f["name"], "category": f["category"], "street": f["street"], "municipality": f["municipality"],
                    "province": f["province"], "sector": f["sector"], "z_region": f["z_region"],
                    "region_standard": region_of.get(code) or region_of.get(code[:5]) or PSGC_REGION.get(code[:2], ""),
                    "packages": " ".join(p for p in PKG_ORDER if p in f["packages"]), "listing": "; ".join(f["listing"]),
                    "psgc_municipality_code": code, "latitude": f"{lat:.6f}" if lat is not None else "",
                    "longitude": f"{lon:.6f}" if lon is not None else "", "precision": prec, "point_source": ps,
                    "geocoder_query": q, "geocoder_display_name": disp, "fdc_no": link, "note": "; ".join(notes)})
        print(i, prec, f["name"], "|", disp[:90], flush=True)
    with open(OUT, "w", newline="", encoding="utf-8") as h:
        w = csv.DictWriter(h, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
    print("precision", dict(collections.Counter(r["precision"] for r in out)), "requests", calls, "errors", errors)
    for r in rejections:
        print("REJECTED (outside polygon):", r)


if __name__ == "__main__":
    main()
