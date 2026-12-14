#!/usr/bin/env python3
"""Find Kidney Care: build the clinic data file the locator page reads (Dec 2 2026, Dr. Rivero).

Input (data/locator/, never published: cf_build.py serves only DATA_SERVED folders of data/):
  fdc_geocoded_v2.csv     preferred when present: the city-level points moved to city halls / town centers
                          (precision "city_center", column point_source). Same columns as v1 plus point_source.
  fdc_geocoded.csv        v1 fallback (precision "municipality" for the city-level points)
  overrides.json          corrections by stable id ({"<id>": {"action": "move"|"keep", "lat", "lon", "precision",
                          "verified", "date", "note", "source_no", "name"}}); applied after every rebuild, so fixes
                          survive new PhilHealth lists. Seeded once from location_corrections.csv (keyed by PhilHealth
                          No. of the Sep 30, 2026 list) when overrides.json does not exist yet.
  id_map.json             stable ids: "<normalized name>|<PSGC municipality code>|<normalized street>" -> id

Output:
  kidney-care/data/fdc.<hash>.json   compact, fingerprinted; meta {as_of, built, count, source, ...}
  (older fdc.*.json copies are removed; tools/locator/build_locator.py writes the new name into the page)

    python3 tools/locator/build_locator_data.py                   # build (prefers v2 input)
    python3 tools/locator/build_locator_data.py --input <csv>     # a specific geocoded CSV
    python3 tools/locator/build_locator_data.py --check           # exit 1 when the data file is stale
"""
import csv, datetime as dt, gzip, hashlib, json, re, sys, unicodedata
from pathlib import Path
from coordinate_fixes import apply_coordinate_fix
from check_address_overrides import load_overrides, apply_address, optional_ids

ROOT = Path(__file__).resolve().parents[2]
IN_DIR = ROOT / "data" / "locator"
OUT_DIR = ROOT / "kidney-care" / "data"
SOURCE_URL = "https://www.philhealth.gov.ph/partners/providers/facilities/accredited/"
SOURCE_TITLE = "PhilHealth List of Accredited Freestanding Dialysis Clinics"
AS_OF = "2026-09-30"            # date of the PhilHealth list the input CSV was parsed from
CHECKED = "2026-12-02"          # the day the list was last checked against PhilHealth's site
INPUTS = ("fdc_geocoded_v2.csv", "fdc_geocoded.csv")

# PhilHealth Z Benefits kidney facilities (Dec 2 2026, Dr. Rivero): a second layer in the same data file ("z"), from
# data/locator/zben_geocoded.csv (tools/locator/extract_zbenefits.py, then tools/locator/geocoding/geocode_zbenefits.py).
Z_INPUT = "zben_geocoded.csv"
Z_SOURCE_PDF = "https://www.philhealth.gov.ph/partners/providers/facilities/contracted/20260930_ContractedZBen.pdf"
Z_SOURCE_PAGE = "https://www.philhealth.gov.ph/partners/providers/facilities/contracted/"
Z_SOURCE_TITLE = "PhilHealth Contracted Health Facilities for Z Benefit Packages"
Z_AS_OF = "2026-09-30"          # "as of Septemeber [sic] 30, 2026" on every page of the PDF
Z_CHECKED = "2026-12-02"
Z_PACKAGES = ("kt", "kt_post_adult", "kt_post_child", "pd")
PREC_RANK = {"facility": 5, "building": 4, "street": 3, "barangay": 2, "city_center": 1, "municipality": 0}

REGIONS = {
    "NCR": "NCR (Metro Manila)", "CORDILLERA ADMINISTRATIVE REGION": "CAR (Cordillera)",
    "REGION I": "Region I (Ilocos)", "REGION II": "Region II (Cagayan Valley)", "REGION III": "Region III (Central Luzon)",
    "REGION IV-A": "Region IV-A (CALABARZON)", "REGION IV-B": "Region IV-B (MIMAROPA)", "REGION V": "Region V (Bicol)",
    "REGION VI": "Region VI (Western Visayas)", "REGION VII": "Region VII (Central Visayas)",
    "REGION VIII": "Region VIII (Eastern Visayas)", "REGION IX": "Region IX (Zamboanga Peninsula)",
    "REGION X": "Region X (Northern Mindanao)", "REGION XI": "Region XI (Davao Region)",
    "REGION XII": "Region XII (SOCCSKSARGEN)", "CARAGA REGION": "Caraga",
    "BANGSAMORO AUTONOMOUS REGION OF MUSLIM MINDANAO": "BARMM (Bangsamoro)",
}
REGION_ORDER = list(REGIONS.values())
PRECISIONS = ("facility", "building", "street", "barangay", "city_center", "municipality")

# ── title case for PhilHealth's all-caps text ─────────────────────────────────────────────────────────────
KEEP_UPPER = {"INC.", "INC", "CORP.", "CORP", "CO.", "LTD.", "LTD", "OPC", "II", "III", "IV", "VI", "VII", "VIII", "IX",
              "XI", "XII", "NCR", "PH", "HD", "RHU", "LGU", "DOH", "UP", "PGH", "NKTI", "OB", "MC", "MD", "BPI",
              "SM", "G/F", "GF", "UST", "FEU", "USA", "CDO", "GMA", "LRT", "MRT", "C3", "C5"}
SMALL = {"of", "and", "the", "de", "del", "dela", "ng", "sa", "ni", "y", "at", "for", "in", "on", "cor.", "cor"}
WORD_RE = re.compile(r"[A-Za-zÀ-ÿ0-9'./&]+|[^A-Za-zÀ-ÿ0-9'./&]+")


ABBR = {"ST", "STS", "BRGY", "BRGYS", "BLDG", "BLK", "LT", "MT", "DR", "HWY", "BLVD", "RD", "CTR", "SQ", "JR", "SR",
        "PKWY", "NTL", "PL", "CPD", "DRS", "PUROK"}
TWO = {"OF", "DE", "SA", "NG", "NI", "AT", "IN", "ON", "TO", "NO", "LA", "EL", "MA", "BY", "OR", "AS", "IS", "IT"}


def tcase(s):
    s = re.sub(r"\s+", " ", (s or "").strip())
    s = re.sub(r"\.(?=[A-Za-zÀ-ÿ]{2})", ". ", s)            # BRGY.PLEASANT -> BRGY. PLEASANT
    out, first = [], True
    for tok in WORD_RE.findall(s):
        if not re.match(r"[A-Za-zÀ-ÿ0-9]", tok):
            out.append(tok); continue
        up = tok.upper()
        letters = re.sub(r"[^A-Za-zÀ-ÿ]", "", tok)
        bare = up.rstrip(".")
        if up in KEEP_UPPER or re.fullmatch(r"\d+/F", up) or re.fullmatch(r"[A-Z]\.", up):
            out.append(up)
        elif letters and bare not in ABBR and (
                (not re.search(r"[AEIOUYaeiouyÀ-ÿ]", letters) and len(letters) <= 5)
                or (len(letters) == 2 and letters == bare and bare not in TWO)):
            out.append(up)                                    # JMC, KDC, AK: acronyms stay capitals
        elif not first and tok.lower() in SMALL:
            out.append(tok.lower())
        elif re.match(r"\d", tok):
            out.append(tok.upper() if len(letters) <= 1 else tok.lower())   # 2ND -> 2nd, 3A stays
        else:
            out.append("-".join(p[:1].upper() + p[1:].lower() for p in tok.split("-")))
        first = False
    t = "".join(out)
    t = re.sub(r"\b(\d+)(ST|ND|RD|TH)\b", lambda m: m.group(1) + m.group(2).lower(), t)
    return t


def norm(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\b(inc|corp|corporation|co|ltd|opc)\b\.?", " ", s)
    return " ".join(re.findall(r"[a-z0-9]+", s))


# ── phones and emails ──────────────────────────────────────────────────────────────────────────────────────
def phones(raw, region):
    """[[display, tel or ""], ...]; tel only when the number can be dialed from a mobile phone as written."""
    out = []
    for part in re.split(r"\s*(?:/|,|;|\bor\b|&)\s*", raw or ""):
        part = part.strip(" -.")
        if not part:
            continue
        bits = re.split(r"\s*\b(?:loc(?:al)?|ext)\b\.?\s*", part, maxsplit=1, flags=re.I)
        base, ext = bits[0], (bits[1] if len(bits) > 1 else "")     # "8888 8999 loc 3701": dial the line, then ask
        d = re.sub(r"\D", "", base)
        tel, show = "", part
        if len(d) == 11 and d.startswith("09"):
            tel, show = "+63" + d[1:], f"{d[:4]} {d[4:7]} {d[7:]}"
        elif len(d) == 12 and d.startswith("639"):
            tel, show = "+" + d, f"0{d[2:5]} {d[5:8]} {d[8:]}"
        elif len(d) == 10 and d.startswith("02"):
            tel, show = "+632" + d[2:], f"(02) {d[2:6]} {d[6:]}"
        elif len(d) == 10 and d.startswith("0") and not d.startswith("09"):
            tel, show = "+63" + d[1:], f"({d[:3]}) {d[3:6]} {d[6:]}"
        elif len(d) == 11 and d.startswith("0") and not d.startswith("09"):    # provincial 8-digit numbers
            tel, show = "+63" + d[1:], f"({d[:3]}) {d[3:7]} {d[7:]}"
        elif len(d) == 8 and region == "NCR":
            tel, show = "+632" + d, f"(02) {d[:4]} {d[4:]}"
        if tel and ext:
            show += " local " + re.sub(r"\D", "", ext)
        out.append([show, tel])
    return out


EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")


def emails(raw):
    """[[text, ok]]: ok = 1 when the address is well formed (mailto link), 0 when shown as PhilHealth printed it."""
    parts = [re.sub(r"\s+", "", p).strip(".") for p in re.split(r"\s*[;/,]\s*", (raw or "").strip())]
    parts = [p for p in parts if p]
    out, i = [], 0
    while i < len(parts):
        part = parts[i]
        if not EMAIL_RE.fullmatch(part) and i + 1 < len(parts):    # an address split across a line break or comma
            for glue in ("", "."):
                if EMAIL_RE.fullmatch(part + glue + parts[i + 1]):
                    part = part + glue + parts[i + 1]; i += 1; break
        ok = bool(EMAIL_RE.fullmatch(part))
        out.append([part.lower() if ok else part, 1 if ok else 0])
        i += 1
    return out


# ── stable ids ─────────────────────────────────────────────────────────────────────────────────────────────
def short(s, n=8):
    return hashlib.sha1(s.encode()).hexdigest()[:n]


def assign_ids(rows, id_map):
    """id = short hash of normalized name + PSGC municipality code; when two clinics of one name share a
    municipality, the street joins the hash. id_map keeps every id ever issued, so links survive new lists."""
    taken = set(id_map.values())
    by_base = {}
    for r in rows:
        r["_key"] = f"{norm(r['Facility'])}|{r['psgc_municipality_code']}|{norm(r['Street'])}"
        by_base.setdefault(f"{norm(r['Facility'])}|{r['psgc_municipality_code']}", []).append(r)
    used = set()
    for base, group in by_base.items():
        for r in group:
            known = id_map.get(r["_key"])
            if known and known not in used:
                r["id"] = known
            else:
                cand = short(base) if len(group) == 1 else short(r["_key"])
                while cand in used or cand in taken:
                    cand = short(cand + "+")
                r["id"] = cand
                id_map[r["_key"]] = cand
                taken.add(cand)
            used.add(r["id"])
    return id_map


# ── overrides ──────────────────────────────────────────────────────────────────────────────────────────────
def friendly(tag):
    t = (tag or "").strip()
    t = re.sub(r"^CORRECTED \(([^)]*)\):\s*", r"Location corrected (\1): ", t)
    t = re.sub(r"^WEB CHECK \(([^)]*)\):\s*NOT CONFIRMED\.\s*", r"Location not confirmed (\1): ", t)
    t = re.sub(r"^WEB CHECK \(([^)]*)\):\s*", r"Location checked (\1): ", t)
    t = re.sub(r"\bQC\b", "Quezon City", t)
    t = re.sub(r"\s*Verify by phone\.$", " Call ahead to confirm.", t)
    t = re.sub(r"\s*Verify\.$", " Call ahead to confirm.", t)
    return t


def seed_overrides(rows):
    src = IN_DIR / "location_corrections.csv"
    if not src.exists():
        return {}
    by_no = {r["No."]: r for r in rows}
    out = {}
    for c in csv.DictReader(open(src, newline="", encoding="utf-8")):
        r = by_no.get(c["No."])
        if not r:
            continue
        o = {"action": c["action"], "name": r["Facility"], "source_no": c["No."], "source_list": AS_OF,
             "date": "2026-12-02", "by": "web search", "tag": c["tag"], "note": friendly(c["tag"])}
        if c["action"] == "move":
            o.update({"lat": float(c["latitude"]), "lon": float(c["longitude"]), "precision": c["precision"],
                      "verified": "web search"})
        out[r["id"]] = o
    return out


def num(v):
    return round(float(v), 6)


def build_z(rows, clinics, id_map, overrides, addresses):
    """Z Benefits kidney facilities -> list of compact records; links same-place clinics both ways (never merged)."""
    src = IN_DIR / Z_INPUT
    if not src.exists():
        return [], None
    zrows = list(csv.DictReader(open(src, newline="", encoding="utf-8")))
    by_no = {r["No."]: r for r in rows}
    by_id = {c["id"]: c for c in clinics}
    # province / municipality spelled as on the clinic list (NCR cities and independent cities stand alone there)
    place = {}
    for r in rows:
        place.setdefault(r["psgc_municipality_code"], (r["Municipality"], r["Province / City"]))
    taken = set(id_map.values())
    out, counts, prec = [], {k: 0 for k in Z_PACKAGES}, {}
    for z in zrows:
        if not z["latitude"]:
            print("Z facility without a point (not shown):", z["name"]); continue
        key = f"z|{norm(z['name'])}|{z['psgc_municipality_code']}"
        zid = id_map.get(key)
        if not zid:
            zid = short(key)
            while zid in taken:
                zid = short(zid + "+")
            id_map[key] = zid; taken.add(zid)
        code = z["psgc_municipality_code"]
        muni, prov = place.get(code) or next(((m, p) for k, (m, p) in place.items() if code == "1380600000" and k.startswith("13806")),
                                             (z["municipality"], z["province"]))
        if code == "1380600000":
            muni = re.sub(r",\s*MANILA$", "", z["municipality"])          # Ermita, Santa Cruz: the district, as PhilHealth wrote it
        pk = [p for p in z["packages"].split() if p in Z_PACKAGES]
        cat = z["category"].strip().upper()
        lv = {"FREE STANDING DIALYSIS CLINIC": "Freestanding dialysis clinic"}.get(cat, cat.capitalize())   # "Level 3 hospital"
        # the name exactly as PhilHealth prints it (Dr. Rivero, Dec 2 2026: same spelling, punctuation, capitals)
        c = {"id": zid, "z": 1, "n": z["name"].strip(), "s": tcase(z["street"]), "m": tcase(muni), "p": tcase(prov),
             "r": REGIONS.get(z["region_standard"], tcase(z["region_standard"])), "g": "G" if z["sector"] == "G" else "P",
             "lv": lv, "h": 1 if "HOSPITAL" in cat else 0, "zp": pk, "y": num(z["latitude"]), "x": num(z["longitude"]),
             "q": z["precision"]}
        if z.get("point_source") and c["q"] == "city_center":
            c["ps"] = z["point_source"]
        link = by_no.get(z.get("fdc_no") or "")
        if link and norm(link["Facility"]) == norm(z["name"]):
            cl = by_id[link["id"]]
            c["f"] = cl["id"]; cl["zf"] = zid
            if PREC_RANK.get(cl["q"], 0) > PREC_RANK.get(c["q"], 0):      # the clinic list already has a finer point
                c["y"], c["x"], c["q"] = cl["y"], cl["x"], cl["q"]
                c.pop("ps", None)
                if cl.get("ps"):
                    c["ps"] = cl["ps"]
        elif z.get("fdc_no"):
            print("Z link dropped (clinic list changed):", z["name"], z["fdc_no"])
        o = overrides.get(zid)
        if o and o.get("action") == "move":
            c["y"], c["x"], c["q"] = num(o["lat"]), num(o["lon"]), o["precision"]
            c.pop("ps", None)
            if o.get("verified"):
                c["v"] = o["verified"]
        if o:
            c["k"] = o.get("note") or friendly(o.get("tag", ""))
        apply_coordinate_fix(c, clinic=True)
        apply_address(c, addresses)
        assert c["q"] in PRECISIONS and 4 < c["y"] < 22 and 116 < c["x"] < 127, (zid, c)
        if not c["s"]:
            del c["s"]
        for p in pk:
            counts[p] += 1
        prec[c["q"]] = prec.get(c["q"], 0) + 1
        out.append(c)
    out.sort(key=lambda c: (REGION_ORDER.index(c["r"]) if c["r"] in REGION_ORDER else 99, c["p"], c["m"], c["n"]))
    meta = {"as_of": Z_AS_OF, "checked": Z_CHECKED, "count": len(out), "source": Z_SOURCE_PDF, "page": Z_SOURCE_PAGE,
            "source_title": Z_SOURCE_TITLE, "packages": counts, "precision": prec,
            "transplant": sum(1 for c in out if any(p.startswith("kt") for p in c["zp"])),
            "pd": sum(1 for c in out if "pd" in c["zp"])}
    return out, meta


def main():
    args = sys.argv[1:]
    check = "--check" in args
    src = None
    if "--input" in args:
        src = Path(args[args.index("--input") + 1])
    else:
        for name in INPUTS:
            if (IN_DIR / name).exists():
                src = IN_DIR / name; break
    if not src or not src.exists():
        sys.exit("no geocoded input in data/locator/ (fdc_geocoded_v2.csv or fdc_geocoded.csv)")
    rows = list(csv.DictReader(open(src, newline="", encoding="utf-8")))
    id_path = IN_DIR / "id_map.json"
    id_map = json.loads(id_path.read_text(encoding="utf-8")) if id_path.exists() else {}
    id_map = assign_ids(rows, id_map)
    ov_path = IN_DIR / "overrides.json"
    if ov_path.exists():
        overrides = json.loads(ov_path.read_text(encoding="utf-8"))
    else:
        overrides = seed_overrides(rows)
    addresses = load_overrides(set(id_map.values()) | optional_ids())
    ids = {r["id"] for r in rows}
    dropped = [k for k in overrides if not k.startswith("_") and k not in ids]

    clinics, counts = [], {}
    for r in rows:
        reg = r["Region (standard)"].strip()
        prec = (r.get("precision") or "").strip()
        c = {"id": r["id"], "n": r["Facility"].strip(), "s": tcase(r["Street"]), "m": tcase(r["Municipality"]),
             "p": tcase(r["Province / City"]), "r": REGIONS.get(reg, tcase(reg)),
             "g": "G" if r["Sector"].strip().upper() == "G" else "P", "a": r["Accredited until"].strip(),
             "phone": r["Phone"], "t": phones(r["Phone"], reg), "e": emails(r["Email"]), "y": num(r["latitude"]), "x": num(r["longitude"]),
             "q": prec}
        ps = (r.get("point_source") or "").strip()
        if ps and prec == "city_center":
            c["ps"] = ps
        o = overrides.get(r["id"])
        if o:
            if o.get("action") == "move":
                c["y"], c["x"], c["q"] = num(o["lat"]), num(o["lon"]), o["precision"]
                if o.get("verified", "web search"):  # "" = moved but not independently confirmed
                    c["v"] = o.get("verified", "web search")
                c.pop("ps", None)
            c["k"] = o.get("note") or friendly(o.get("tag", ""))
        apply_coordinate_fix(c, clinic=True)
        apply_address(c, addresses)
        assert c["q"] in PRECISIONS, (c["id"], c["q"])
        assert 4 < c["y"] < 22 and 116 < c["x"] < 127, (c["id"], c["y"], c["x"])
        dt.date.fromisoformat(c["a"])
        for k in ("t", "e", "s"):
            if not c[k]:
                del c[k]
        counts[c["q"]] = counts.get(c["q"], 0) + 1
        clinics.append(c)
    clinics.sort(key=lambda c: (REGION_ORDER.index(c["r"]) if c["r"] in REGION_ORDER else 99, c["p"], c["m"], c["n"]))
    assert len({c["id"] for c in clinics}) == len(clinics), "duplicate ids"
    zfac, zmeta = build_z(rows, clinics, id_map, overrides, addresses)
    assert not ({c["id"] for c in zfac} & {c["id"] for c in clinics}), "Z id collides with a clinic id"

    if set(addresses) - optional_ids() - {c["id"] for c in clinics + zfac}:
        raise ValueError("Address override ID is not in the current HD/PD/transplant source")
    meta = {"as_of": AS_OF, "built": dt.date.today().isoformat(), "checked": CHECKED, "count": len(clinics),
            "source": SOURCE_URL, "source_title": SOURCE_TITLE, "input": src.name,
            "precision": counts, "regions": REGION_ORDER}
    # Presentation hints inferred from the existing data casing rules; names stay verbatim.
    meta["name_acronyms"] = sorted({token for row in rows for token in re.findall(r"\b[A-Z]{2,6}\b", tcase(row["Facility"]))
                                     if token not in {"INC", "CORP", "CO", "ST", "STO", "STA", "MA", "DR", "JR", "SR"}})
    if zmeta:
        meta["z"] = zmeta
    from nhfr.overlay import integrate
    integrate(clinics, zfac)
    # Units reported directly by Dr. Rivero (hospital-based HD units are not in the PhilHealth freestanding list).
    sup_path = IN_DIR / "supplied-centers.json"
    if sup_path.exists():
        for c in json.loads(sup_path.read_text(encoding="utf-8")).get("centers", []):
            assert c["id"].startswith("sup-") and c["id"] not in {x["id"] for x in clinics}, c["id"]
            assert c["supplied_by"] and c["supplied_date"] and isinstance(c.get("stations", 0), int), c["id"]
            dt.date.fromisoformat(c["supplied_date"])
            assert 4 < c["y"] < 22 and 116 < c["x"] < 127 and c["q"] in PRECISIONS, c["id"]
            assert set(c.get("hep", [])) <= {"B", "C"}, c["id"]
            clinics.append(dict(c, philhealth_accredited=bool(c.get("accredited_hd")), a=""))
    # Hospital dialysis services from the DOH 2025 licensed-hospitals list (eFOI), not already in the layer.
    from doh2025_hospitals import append as append_doh2025
    append_doh2025(clinics)
    from phone_normalize import enrich
    for record in clinics + zfac: enrich(record)
    meta["count"] = len(clinics)
    meta["precision"] = dict(__import__("collections").Counter(c["q"] for c in clinics))
    meta["nhfr"] = {"source":"https://nhfr.doh.gov.ph/VActivefacilitiesList", "export_date":"2026-12-03", "license_note":"License dates reproduced as supplied; NHFR does not establish PhilHealth accreditation.", "unmapped":sum(c["x"] is None for c in clinics+zfac)}
    if zmeta:
        zmeta["count"] = len(zfac)
        zmeta["transplant"] = sum(any(p.startswith("kt") for p in c["zp"]) for c in zfac)
    # the fingerprint ignores the build date, so a rebuild with the same clinics keeps the same file name
    stable = json.dumps({"meta": {k: v for k, v in meta.items() if k != "built"}, "c": clinics, "z": zfac}, ensure_ascii=False,
                        separators=(",", ":"), sort_keys=True)
    h = hashlib.sha1(stable.encode()).hexdigest()[:10]
    name = f"fdc.{h}.json"
    existing = sorted(OUT_DIR.glob("fdc.*.json")) if OUT_DIR.exists() else []
    if check:
        ok = [p.name for p in existing] == [name]
        print("locator data:", "current" if ok else f"stale (want {name})")
        sys.exit(0 if ok else 1)
    if (OUT_DIR / name).exists():
        old = json.loads((OUT_DIR / name).read_text(encoding="utf-8"))
        meta["built"] = old["meta"].get("built", meta["built"])
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    text = json.dumps({"meta": meta, "c": clinics, "z": zfac}, ensure_ascii=False, separators=(",", ":"))
    for p in existing:
        if p.name != name:
            p.unlink()
    (OUT_DIR / name).write_text(text, encoding="utf-8")
    id_path.write_text(json.dumps(dict(sorted(id_map.items())), indent=0, ensure_ascii=False) + "\n", encoding="utf-8")
    if not ov_path.exists():
        doc = {"_about": "Corrections by stable clinic id, applied after every rebuild (tools/locator/build_locator_data.py). "
                         "action move: lat, lon, precision and verified replace the geocoded point; keep: the point stays and "
                         "the note is shown on the card. Overrides whose clinic left the list are reported, never applied."}
        doc.update(overrides)
        ov_path.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"locator data: {len(clinics)} clinics from {src.name} -> kidney-care/data/{name} "
          f"({len(text) / 1024:.0f} KB, {len(gzip.compress(text.encode())) / 1024:.0f} KB gzipped); precision {counts}")
    if zmeta:
        print(f"Z Benefits: {zmeta['count']} facilities ({zmeta['transplant']} kidney transplant, {zmeta['pd']} peritoneal dialysis); "
              f"listings {zmeta['packages']}; precision {zmeta['precision']}; linked to a clinic: {sum(1 for c in zfac if c.get('f'))}")
    dropped = [k for k in dropped if k not in {c["id"] for c in zfac}]
    if dropped:
        print("overrides for clinics no longer on the list (not applied):", ", ".join(dropped))


if __name__ == "__main__":
    main()
