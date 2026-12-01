#!/usr/bin/env python3
"""drugs/availability.json: FDA Philippines registration facts for the medicines named in the guides (Dec 2026).

Read by assets/drug-avail.js (the "PH" chips beside drug names in the guides; markers written by patch_drug_chips.py).
Covers every generic the content guides name (tools/drugdb/guide_drug_terms.py, all content guides), so a guide added
to the rollout needs no rebuild unless it names a new medicine.

  {"asOf": "YYYY-MM-DD",            latest issuance date in the registry crawl (the data are at least that recent)
   "pnfAsOf", "dpriAsOf",
   "r": {slug: {"n": display name, "p": products, "b": brands, "f": [forms], "d": "rx"|"otc"|"mixed",
                "dd": 1 (S2 dangerous drug), "pnf": 1, "pr": "₱20.00 per tablet (Acetazolamide 250 mg Tablet)"}},
   "nr": {normalized name: {"n": display name, "dd": 1 (on the Dangerous Drugs Board list but not in the registry data)}},
   "ddAsOf": date of the Dangerous Drugs Board list (data/drugs/controlled.json)}

"Not registered" is never stated as a fact: a name in "nr" was NOT FOUND in our registry data (a crawl of the FDA
Philippines verification portal, which may be incomplete). A status checked by hand goes in
tools/drugdb/guide_drug_overrides.json and is carried on the entry as
  "v": "reg" | "nr"  (verified registered / verified not registered), "vs": source, "vd": date checked (YYYY-MM-DD),
  "vu": source URL, "vn": note, "vr": registration number(s).

No clinical content: registration counts, dosage forms, dispensing category, PNF listing and the DOH DPRI
government procurement reference price (2026 edition; 2021 where a medicine is not in it) (not a retail price), all from data/drugs/.

  python3 tools/drugdb/build_drug_availability.py
  python3 tools/drugdb/build_drug_availability.py --check     # exit 1 if drugs/availability.json is stale
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import guide_drug_terms as T  # noqa: E402

OUT = T.REPO / "drugs" / "availability.json"
OVERRIDES = HERE / "guide_drug_overrides.json"
VSTATUS = {"registered": "reg", "not_registered": "nr"}


def load_overrides() -> dict:
    """{key: {status, source, checked, url?, note?, reg_no?}}; key = a PH slug or a not-found name (normalized)."""
    if not OVERRIDES.exists():
        return {}
    raw = json.load(open(OVERRIDES, encoding="utf-8")).get("overrides") or {}
    out = {}
    for k, v in raw.items():
        st = VSTATUS.get(v.get("status"))
        if not st:
            raise SystemExit(f"guide_drug_overrides.json: {k}: status must be 'registered' or 'not_registered'")
        if not v.get("source") or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", v.get("checked") or ""):
            raise SystemExit(f"guide_drug_overrides.json: {k}: needs 'source' and 'checked' (YYYY-MM-DD)")
        e = {"v": st, "vs": v["source"], "vd": v["checked"]}
        for a, b in (("url", "vu"), ("note", "vn"), ("reg_no", "vr")):
            if v.get(a):
                e[b] = v[a]
        out[k if k in T.ph_data()[0] else T.norm(k)] = e
    return out

FORMS = [  # (regex on the registry's dosage form text, patient-friendly label), first match wins
    (r"inhal|nebul|metered dose|rotacap|turbuhaler|respule", "inhaler or nebule"),
    (r"eye|ophthalm", "eye drops or ointment"),
    (r"\bear\b|otic", "ear drops"),
    (r"nasal", "nasal spray"),
    (r"suppositor|rectal|enema", "suppository or enema"),
    (r"patch|transdermal", "skin patch"),
    (r"cream|ointment|gel\b|lotion|topical|liniment|shampoo|soap|wash|scrub|dusting", "cream, ointment or gel"),
    (r"inject|infusion|\bi\.?\s?v\b|\bim\b|\bs\.?c\b|vial|ampul|syringe|pen\b|cartridge|i\.m|i\.v", "injection"),
    (r"syrup|suspension|elixir|oral solution|drops|solution|liquid|emulsion", "oral liquid"),
    (r"sachet|granule|powder", "powder or granules"),
    (r"capsule|softgel|caplet", "capsule"),
    (r"tablet|lozenge|troche", "tablet"),
]


def form_of(text: str) -> str | None:
    t = (text or "").lower()
    for rx, label in FORMS:
        if re.search(rx, t):
            return label
    return None


def registry_as_of(reg) -> str:
    today = dt.date.today()
    best = None
    for rows in reg.values():
        for p in rows:
            try:
                d = dt.datetime.strptime((p.get("issuance_date") or "").strip(), "%d %B %Y").date()
            except ValueError:
                continue
            if d <= today and (best is None or d > best):
                best = d
    return best.isoformat() if best else ""


def price_line(rows) -> str:
    """Lowest DPRI reference across a generic's preparations, from the newest DPRI edition it appears in:
    the 2021 reference (median ceiling), or the 2026 median (the 2026 interim edition publishes lowest/median/highest)."""
    dpri = [r for r in rows or [] if r.get("price_type", "").startswith("dpri")]
    if not dpri:
        return ""
    newest = max(r.get("source_date") or "" for r in dpri)
    best, bv = None, None
    for r in dpri:
        if (r.get("source_date") or "") != newest:
            continue
        v = r.get("reference_price") or r.get("median_price") or r.get("price_low")
        if v and (bv is None or v < bv):
            best, bv = r, v
    if not best:
        return ""
    unit = (best.get("unit") or "").strip()
    form = re.sub(r"\s+", " ", best.get("dosage_form_strength") or "").strip()
    kind = "reference" if best.get("reference_price") else "median" if best.get("median_price") else "lowest"
    tag = f"DPRI {newest[:4]} {kind}" if newest else ""
    inner = "; ".join(x for x in (form, tag) if x)
    return f"₱{bv:,.2f} {unit}".strip() + (f" ({inner})" if inner else "")


def build() -> dict:
    generics, alias_main, reg = T.ph_data()
    conf = T.load_conf()
    display = conf.get("display") or {}
    pnf = json.load(open(T.DATA / "pnf.json", encoding="utf-8"))
    prices = json.load(open(T.DATA / "prices.json", encoding="utf-8"))
    ctrl_all = json.load(open(T.DATA / "controlled.json", encoding="utf-8"))
    ctrl = ctrl_all.get("items", {})
    dd_unmatched = {T.norm(x) for x in ctrl_all.get("unmatched_substances") or []}
    ov = load_overrides()

    slugs, nr = set(), {}
    for f in T.content_guides():
        raw = T.strip_markers(f.read_text(encoding="utf-8", errors="ignore"))
        for off, data, ctx in T.Walk(raw).chunks:
            if ctx["skip"] or not ctx["section"]:
                continue
            for s, e, kind, key in T.find(data):
                if kind == "ph":
                    slugs.add(key)
                else:
                    nr[key] = T.nr_map()[key]

    out = {}
    for s in sorted(slugs):
        g = generics[s]
        # pages merged by variant spelling (aliases.json) count toward the main page
        members = [s] + [a for a, m in alias_main.items() if T.main_slug(a) == s]
        rows = [p for m in members for p in reg.get(m, [])]
        brands = {re.sub(r"\s+", " ", (p.get("brand_name") or "")).strip().lower() for p in rows}
        brands = {b for b in brands if b and b not in ("none", "n/a", "-", g.get("name", "").lower())}
        forms = Counter(f for f in (form_of(p.get("dosage_strength_form")) for p in rows) if f)
        rx, otc = sum(generics[m].get("rx", 0) for m in members), sum(generics[m].get("otc", 0) + generics[m].get("hr", 0) for m in members)
        d = {"n": display.get(s) or g.get("name", s), "p": sum(generics[m].get("products", 0) for m in members),
             "b": len(brands), "f": [f for f, _ in forms.most_common(4)],
             "d": "rx" if rx and not otc else ("otc" if otc and not rx else "mixed")}
        c = ctrl.get(s) or {}
        if c.get("category", "").startswith("S2"):
            d["dd"] = 1
        if (pnf.get(s) or {}).get("in_pnf"):
            d["pnf"] = 1
        pr = price_line(prices.get(s))
        if pr:
            d["pr"] = pr
        d.update(ov.get(s, {}))
        out[s] = d
    nro = {}
    for k, v in sorted(nr.items()):
        e = {"n": v[:1].upper() + v[1:]}
        if k in dd_unmatched:
            e["dd"] = 1
        e.update(ov.get(k, {}))
        nro[k] = e
    unused = set(ov) - set(out) - set(nro)
    if unused:
        print("note: overrides for names no guide uses: " + ", ".join(sorted(unused)), file=sys.stderr)
    return {"_doc": "Built by tools/drugdb/build_drug_availability.py for assets/drug-avail.js; do not edit.",
            "asOf": registry_as_of(reg), "pnfAsOf": pnf.get("_meta", {}).get("pnf_as_of", ""),
            "dpriAsOf": prices.get("_meta", {}).get("as_of", {}).get("dpri", ""),
            "ddAsOf": ctrl_all.get("as_of", ""), "r": out, "nr": nro}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    data = build()
    text = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    if a.check:
        cur = OUT.read_text(encoding="utf-8") if OUT.exists() else ""
        if cur != text:
            print("drugs/availability.json is stale")
            sys.exit(1)
        print("drugs/availability.json is current")
        return
    OUT.write_text(text, encoding="utf-8")
    print(f"drugs/availability.json: {len(data['r'])} registered generics, {len(data['nr'])} not found in the registry data ({sum(1 for v in data['nr'].values() if v.get('dd'))} on the dangerous-drugs list), "
          f"registry as of {data['asOf']}, {len(text.encode()) / 1024:.0f} KB")


if __name__ == "__main__":
    main()
