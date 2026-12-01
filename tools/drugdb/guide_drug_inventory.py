#!/usr/bin/env python3
"""Inventory of the medicines named in every content guide, and whether each is registered with FDA Philippines.

Scans the English body text of every content guide (Symptom-Checker eligibility; calculators, logs, atlas, academy and
the physiology course are skipped; the hero, nav, references, glossary, figure captions, headings, links and other
chrome are not read: see guide_drug_terms.Walk). Each name is matched by tools/drugdb/guide_drug_terms.py:

  registered      matched to a PH generic slug (products count from data/drugs/generics.json)
  not registered  a curated INN (guide_drug_terms.json "not_registered") absent from every PH registered name
  unclear         a word that looks like a medicine (INN stem) but is in neither list: review, then add it to
                  "not_registered", "skip" or "force"

Writes /tmp/rx/inventory.md and /tmp/rx/inventory.json (override with --out-dir).

  python3 tools/drugdb/guide_drug_inventory.py
  python3 tools/drugdb/guide_drug_inventory.py --guide anemia-management.html
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import guide_drug_terms as T  # noqa: E402

# Ordinary words that happen to end in a drug stem; never "unclear".
STEM_STOP = set("""
peptide peptides nucleotide nucleotides oligopeptide polypeptide disease diseases release increase decrease purchase
phase phases database base lease cease case cases please erase chase crease phrase vase ease unease release released
because whose those these close dose doses lose choose chose suppose purpose purposes expose oppose propose compose
impose diagnose rose nose hose prose glucose sucrose fructose lactose cellulose dextrose maltose galactose ribose
pentose hexose ketose aldose xylose lipase amylase protease kinase kinases phosphatase oxidase reductase synthase
transferase dehydrogenase isomerase ligase lyase hydrolase esterase peroxidase catalase urease elastase collagenase
nuclease polymerase transcriptase integrase helicase convertase renin angiotensin aldosterone diastase
determine undermine examine famine margarine marine machine engine routine medicine medicines vaccine vaccines
quarantine feminine masculine discipline genuine pristine figurine cuisine magazine gasoline vaseline baseline
guideline guidelines deadline hairline headline lifeline outline pipeline timeline airline online offline
decline incline define refine combine combined confine opine shrine spine spines urine saline
toxin toxins insulin insulins albumin globulin hemoglobin myoglobin bilirubin biliverdin troponin ferritin
transferrin protein proteins vitamin vitamins penicillin cytokine cytokines chemokine creatinine creatine
histamine serotonin dopamine melatonin heparin thrombin fibrin plasmin prothrombin calcitonin erythropoietin
interleukin interferon endothelin bradykinin prostaglandin leukotriene thromboxane
tide tides outside inside beside aside side sides wide pride bride guide guides provide provides decide
override divide include includes exclude excludes conclude preclude seclude allude elude collude
attitude latitude altitude aptitude gratitude multitude solitude magnitude amplitude fortitude
ride rides hide slide slides stride tribute
sulfide chloride fluoride bromide iodide oxide peroxide hydroxide cyanide amide amides imide nitride carbide
dioxide monoxide trioxide saccharide polysaccharide monosaccharide disaccharide oligosaccharide
glyceride triglyceride triglycerides diglyceride nucleoside nucleosides glycoside glycosides
olive olives alive drive drives five live lives native natives motive motives active inactive
olol olone
""".split())


def scan(path: Path):
    raw = T.strip_markers(path.read_text(encoding="utf-8", errors="ignore"))
    w = T.Walk(raw)
    ph, nr, uncl = Counter(), Counter(), Counter()
    by_section = defaultdict(set)
    for off, data, ctx in w.chunks:
        if ctx["skip"] or (ctx["lang"] not in (None, "en")):
            continue
        covered = []
        for s, e, kind, key in T.find(data):
            covered.append((s, e))
            (ph if kind == "ph" else nr)[key] += 1
            if ctx["section"]:
                by_section[ctx["section"]].add((kind, key))
        for m in T.TOKEN.finditer(data):
            if any(s <= m.start() < e for s, e in covered):
                continue
            wd = T.fold(m.group())
            lw = wd.lower()
            if (len(wd) >= 6 and wd.isalpha() and not wd.isupper() and lw not in STEM_STOP
                    and T.INN_STEM.search(lw) and lw not in T.NOT_ALONE and lw not in skip_set()):
                uncl[lw] += 1
    return ph, nr, uncl, by_section


_SKIP = None


def skip_set():
    global _SKIP
    if _SKIP is None:
        conf = T.load_conf()
        _SKIP = {T.norm(x) for x in conf.get("skip", [])} | {T.norm(x) for x in conf.get("ignore_unclear", [])}
    return _SKIP


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--guide")
    ap.add_argument("--out-dir", default="/tmp/rx")
    a = ap.parse_args()
    generics, _, _ = T.ph_data()
    files = T.content_guides()
    if a.guide:
        files = [f for f in files if f.name == a.guide] or [T.REPO / "guides" / a.guide]
    out = {"_doc": "Built by tools/drugdb/guide_drug_inventory.py", "guides": {}}
    site_nr, site_unclear, site_ph, site_combo = defaultdict(list), defaultdict(list), defaultdict(list), defaultdict(list)
    combo = {T.norm(k): v for k, v in (T.load_conf().get("combination_only") or {}).items()}
    for f in files:
        ph, nr, un, secs = scan(f)
        nrd = T.nr_map()
        out["guides"][f.name] = {
            "registered": [{"slug": s, "name": generics[s]["name"], "products": generics[s].get("products", 0), "mentions": n}
                           for s, n in sorted(ph.items())],
            "not_registered": [{"name": nrd.get(k, k), "mentions": n} for k, n in sorted(nr.items())],
            "combination_only": [{"word": k, "combination": combo[k], "mentions": n} for k, n in sorted(un.items()) if k in combo],
            "unclear": [{"word": k, "mentions": n} for k, n in sorted(un.items()) if k not in combo],
            "sections": {s: sorted(f"{k}:{v}" for k, v in xs) for s, xs in secs.items()},
        }
        for s in ph:
            site_ph[s].append(f.name)
        for k in nr:
            site_nr[nrd.get(k, k)].append(f.name)
        for k in un:
            (site_combo if k in combo else site_unclear)[k].append(f.name)
    out["site"] = {"registered": {s: v for s, v in sorted(site_ph.items())},
                   "not_registered": dict(sorted(site_nr.items())),
                   "combination_only": dict(sorted(site_combo.items())), "unclear": dict(sorted(site_unclear.items()))}
    od = Path(a.out_dir)
    od.mkdir(parents=True, exist_ok=True)
    (od / ("inventory.json" if not a.guide else f"inventory-{a.guide[:-5]}.json")).write_text(
        json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

    L = ["# Medicines named in the guides: FDA Philippines registration", "",
         f"Guides scanned: {len(files)}. Distinct registered generics named: {len(site_ph)}. "
         f"Not registered: {len(site_nr)}. Combination only: {len(site_combo)}. Unclear (review): {len(site_unclear)}.", "",
         "Matching rules: see `python3 tools/drugdb/guide_drug_terms.py` (docstring).", "",
         "## Site-wide: NOT registered with FDA Philippines", "", "| Medicine | Guides |", "|---|---|"]
    for k, v in sorted(site_nr.items(), key=lambda x: x[0].lower()):
        L.append(f"| {k} | {', '.join(v)} |")
    L += ["", "## Site-wide: registered in the Philippines only inside a combination (no chip)", "",
          "| Name | PH combination | Guides |", "|---|---|---|"]
    for k, v in sorted(site_combo.items()):
        L.append(f"| {k} | {generics[combo[k]]['name'] if combo[k] in generics else combo[k]} | {', '.join(v)} |")
    L += ["", "## Site-wide: unclear (looks like a medicine, not in any list)", "", "| Word | Guides |", "|---|---|"]
    for k, v in sorted(site_unclear.items()):
        L.append(f"| {k} | {', '.join(v[:8])}{' …' if len(v) > 8 else ''} ({len(v)}) |")
    L += ["", "## Site-wide: registered generics (by number of guides)", "", "| Generic | Slug | Products | Guides |",
          "|---|---|---|---|"]
    for s, v in sorted(site_ph.items(), key=lambda x: (-len(x[1]), x[0])):
        L.append(f"| {generics[s]['name']} | {s} | {generics[s].get('products', 0)} | {len(v)} |")
    L += ["", "## Per guide", ""]
    for g, d in out["guides"].items():
        L.append(f"### {g}")
        L.append("- Registered (" + str(len(d["registered"])) + "): " +
                 (", ".join(f"{x['name']} ({x['products']})" for x in d["registered"]) or "none"))
        L.append("- Not registered: " + (", ".join(x["name"] for x in d["not_registered"]) or "none"))
        if d["unclear"]:
            L.append("- Unclear: " + ", ".join(x["word"] for x in d["unclear"]))
        L.append("")
    (od / ("inventory.md" if not a.guide else f"inventory-{a.guide[:-5]}.md")).write_text("\n".join(L), encoding="utf-8")
    print(f"guides {len(files)} · registered generics {len(site_ph)} · not registered {len(site_nr)} · unclear {len(site_unclear)}"
          f" -> {od}")


if __name__ == "__main__":
    main()
