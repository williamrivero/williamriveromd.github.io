#!/usr/bin/env python3
"""Add or update single FDA portal records in the registry shards without a full crawl.

Use when a portal check finds registrations issued after the last crawl (new brands, renewals) and Dr. Rivero
approves adding them. Input: data/drugs/portal-additions/<date>.json {"retrieved_at", "source", "records": [raw
portal cdrr records, exactly as /api/search returns them]}. Each record is normalized the same way build_registry.py
normalizes a crawl record (generic_slug, ingredients, source_url, formulation, dispensing), keeps the pi_links and
vat_exempt flag of the record it replaces (or of its generic), and is upserted into data/drugs/registry/<c>.json
in registration-number order. generics.json is recounted for the touched generics only. Idempotent.
Usage: python3 tools/drugdb/add_portal_records.py data/drugs/portal-additions/2026-12-15.json [--check]
"""
import argparse, json, os, re, sys
from collections import Counter
from urllib.parse import urlencode
sys.path.insert(0, os.path.dirname(__file__))
from build_registry import ingredients_of, slug_of, normalize_dispensing, is_veterinary
from formulations import product_formulation

DATA = os.path.join(os.path.dirname(__file__), "..", "..", "data", "drugs")

def shard_of(slug):
    return slug[0] if slug[0].isalpha() else "0"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--check", action="store_true", help="exit 1 if a run would change anything")
    a = ap.parse_args()
    src = json.load(open(a.file))
    gen_path = os.path.join(DATA, "generics.json")
    generics = json.load(open(gen_path))
    shards, touched_shards, touched_slugs, changed = {}, set(), set(), []
    def load(c):
        if c not in shards:
            shards[c] = json.load(open(os.path.join(DATA, "registry", f"{c}.json"), encoding="utf-8"))
        return shards[c]
    for r in src["records"]:
        rn = r["registration_number"].strip()
        if is_veterinary(r): raise SystemExit(f"{rn}: veterinary product, not added")
        ings = ingredients_of(r.get("generic_name"))
        if not ings: raise SystemExit(f"{rn}: no ingredients parsed from {r.get('generic_name')!r}")
        slug = slug_of(ings)
        p = {k: (v.strip() if isinstance(v, str) else v) for k, v in r.items()}
        p["registration_number"] = rn
        p["generic_slug"] = slug
        p["ingredients"] = ings
        p["source_url"] = "https://verification.fda.gov.ph/drug_productsview.php?" + urlencode({"registration_number": rn})
        if src.get("retrieved_at"): p["retrieved_at"] = src["retrieved_at"]
        p["formulation"] = product_formulation(p)
        lst = load(shard_of(slug))
        old = next((q for q in lst if q["registration_number"] == rn), None)
        p["pi_links"] = old.get("pi_links", []) if old else []
        p["vat_exempt"] = old["vat_exempt"] if old else bool(generics.get(slug, {}).get("vat_exempt", False))
        disp, flag = normalize_dispensing(r.get("classification"))
        p["dispensing"] = disp
        if flag: p["dispensing_flag"] = flag
        if old == p: continue
        if old: lst.remove(old)
        lst.append(p)
        lst.sort(key=lambda q: q["registration_number"])
        touched_shards.add(shard_of(slug)); touched_slugs.add(slug)
        changed.append(f"{'updated' if old else 'added'} {rn} {p.get('brand_name')} ({slug})")
    for slug in sorted(touched_slugs):
        prods = [q for q in load(shard_of(slug)) if q["generic_slug"] == slug and not q.get("renumbered_to")]
        names, cats = Counter(), Counter()
        for q in prods:
            names[re.sub(r"\s+", " ", q.get("generic_name") or "").strip()] += 1
            if q.get("pharmacologic_category"): cats[q["pharmacologic_category"].strip()] += 1
        ds = Counter(q.get("dispensing") for q in prods)
        g = generics.get(slug) or {"name": " + ".join(i[:1].upper() + i[1:] for i in prods[0]["ingredients"]),
                                   "ingredients": prods[0]["ingredients"], "vat_exempt": False}
        g.update({"products": len(prods), "registered_names": [n for n, _ in names.most_common(5)],
                  "categories": [c for c, _ in cats.most_common(3)], "rx": ds["Rx"], "otc": ds["OTC"] + ds["HR"],
                  "hr": ds["HR"], "dispensing": [d for d in ("Rx", "OTC", "HR") if ds[d]]})
        generics[slug] = {k: g[k] for k in ("name", "ingredients", "products", "registered_names", "categories",
                                            "rx", "otc", "hr", "dispensing", "vat_exempt")}
    for line in changed: print(line)
    if not changed: print("nothing to change"); return
    if a.check: sys.exit(1)
    for c in touched_shards:
        json.dump(shards[c], open(os.path.join(DATA, "registry", f"{c}.json"), "w", encoding="utf-8"),
                  ensure_ascii=False, separators=(",", ":"))
    json.dump(dict(sorted(generics.items())), open(gen_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

if __name__ == "__main__":
    main()
