#!/usr/bin/env python3
"""
rx_check.py — Renal Rx Check: renal dose & safety before you prescribe (/drugs/rx-check), Dec 7 2026.

One screen used just before an order is written: drug(s) + intended dose, kidney function (CKD-EPI 2021 eGFR and
Cockcroft–Gault CrCl calculated in the browser), modality (none / HD / PD / CRRT / transplant), AKI flag, optional
current medicines and potassium. Output per drug: a traffic light, the reviewed kidney dose for that band or modality,
dialysis notes, dialyzability, monitoring, kidney-injury tags, graded interactions, and the sources with their
review date.

Clinical text is NEVER written here. Every dose line is copied verbatim from an APPROVED kidney-dosing file
(data/drugs/renal/<slug>.json, review_status "approved", reviewed by Dr. Rivero) — the same files the Drug Reference
monographs show. A drug in SELECTION whose file is missing or not approved stops the build. Interactions are read in
the browser from the Interaction Analyzer's own data (/drugs/interactions.json via /drugs/data-v.json); nothing is
copied or re-graded here.

Outputs (idempotent; written only when changed):
  drugs/rx-check-data.json   the 71-drug dataset (compact)
  drugs/rx-check.html        the page (RCM landing composition + the tool)

  python3 tools/drugdb/rx_check.py            # build
  python3 tools/drugdb/rx_check.py --check    # exit 1 if a build would change anything
Then: python3 patch_theme_modes.py && python3 patch_site_nav.py
"""
from __future__ import annotations

import hashlib
import html
import json
import re
import sys
from pathlib import Path

if __package__:
    from .formulations import pending_kidney_review
else:
    from formulations import pending_kidney_review

REPO = Path(__file__).resolve().parents[2]
RENAL = REPO / "data" / "drugs" / "renal"
OUT_JSON = REPO / "drugs" / "rx-check-data.json"
OUT_HTML = REPO / "drugs" / "rx-check.html"
OUT_HEP = REPO / "drugs" / "rx-check-hepatic.json"
OUT_LABELS = REPO / "drugs" / "rx-check-labels.json"
SITE = "https://renalcarematters.com"

# High-risk renal drugs (all have approved kidney dosing). Order = group order on the page.
SELECTION = [
    ("Antimicrobials & antivirals", "acyclovir valacyclovir amikacin gentamicin vancomycin teicoplanin amoxicillin "
     "amoxicillin-clavulanic-acid ampicillin ampicillin-sulbactam sultamicillin cloxacillin flucloxacillin piperacillin-tazobactam "
     "cefalexin cefadroxil cefaclor cefazolin cefepime ceftazidime cefuroxime cefixime cefpodoxime ceftriaxone "
     "cefoperazone-sulbactam cilastatin-imipenem meropenem ertapenem aztreonam ciprofloxacin levofloxacin norfloxacin "
     "clarithromycin azithromycin roxithromycin doxycycline tigecycline sulfamethoxazole-trimethoprim nitrofurantoin "
     "fluconazole caspofungin daptomycin linezolid metronidazole isoniazid-rifampicin oseltamivir valganciclovir "
     "ganciclovir tenofovir-disoproxil entecavir lamivudine"),
    ("Anticoagulants & antiplatelets", "apixaban rivaroxaban dabigatran-etexilate enoxaparin tinzaparin bemiparin heparin warfarin "
     "aspirin-clopidogrel fondaparinux"),
    ("Pain, nerve, muscle & mood", "gabapentin pregabalin levetiracetam piracetam tramadol morphine oxycodone baclofen "
     "lithium-carbonate topiramate memantine"),
    ("NSAIDs", "ibuprofen naproxen diclofenac aceclofenac dexketoprofen celecoxib etoricoxib parecoxib ketorolac lornoxicam "
     "mefenamic-acid meloxicam nimesulide"),
    ("Glucose-lowering", "metformin metformin-sitagliptin metformin-vildagliptin dapagliflozin-metformin sitagliptin linagliptin "
     "vildagliptin teneligliptin gliclazide glimepiride glipizide dapagliflozin empagliflozin insulin-glargine insulin-human "
     "insulin-lispro insulin-aspart"),
    ("RAAS, MRA & potassium", "enalapril lisinopril ramipril captopril perindopril imidapril losartan valsartan irbesartan candesartan sacubitril-valsartan hydrochlorothiazide hydrochlorothiazide-losartan amlodipine-losartan "
     "amlodipine-perindopril telmisartan spironolactone eplerenone finerenone potassium-chloride potassium-citrate "
     "calcium-polystyrene-sulfonate"),
    ("Heart, vessels & lipids", "digoxin atenolol bisoprolol amlodipine cilnidipine lacidipine lercanidipine trimetazidine "
     "atorvastatin atorvastatin-ezetimibe rosuvastatin simvastatin fenofibrate"),
    ("Kidney bone, mineral & acid", "alfacalcidol sodium-bicarbonate"),
    ("Stomach & allergy", "famotidine metoclopramide domperidone mosapride levocetirizine bilastine"),
    ("Gout", "allopurinol febuxostat colchicine"),
    ("Immunosuppressive, oncology & bone", "methotrexate cyclophosphamide zoledronic-acid alendronic-acid tacrolimus mycophenolate-mofetil"),
    ("Gadolinium contrast (MRI)", "gadobutrol gadoteric-acid gadobenate-dimeglumine gadodiamide"),
]

# Asked for but not covered: listed on the page and in the report, never invented.
NOT_YET = ("ethambutol and pyrazinamide (their US labels give no kidney dose)",
           "edoxaban and hydromorphone (not registered with the FDA Philippines)")

HERO_DRUGS = ["metformin", "gabapentin", "apixaban", "enoxaparin", "sulfamethoxazole-trimethoprim", "colchicine",
              "ibuprofen", "dapagliflozin"]
HERO_COLS = [("ge60", "≥60"), ("30_59", "30–59"), ("15_29", "15–29"), ("lt15", "<15"), ("hd", "HD"), ("pd", "PD")]

LEVELS = {"none", "adjust", "avoid", "nodata"}

# Same rules as tools/drugdb/related_calculators.json (dosing calculators only).
CALCS = [
    (r"^vancomycin", "calc-vancomycin-auc", "Vancomycin AUC dosing"),
    (r"^(gentamicin|amikacin)$", "calc-aminoglycoside-dosing", "Aminoglycoside dosing"),
    (r"^tacrolimus", "calc-tacrolimus-dosing", "Tacrolimus dosing"),
    (r"^(apixaban|rivaroxaban|dabigatran)", "calc-doac-renal-dosing", "DOAC renal dosing"),
    (r"metformin", "calc-metformin-ckd-safety", "Metformin CKD safety"),
    (r"(dapagliflozin|empagliflozin)", "calc-sglt2i-eligibility", "SGLT2 inhibitor eligibility"),
    (r"^(allopurinol|febuxostat)", "calc-uric-acid", "Uric acid"),
]

GENERAL_SOURCES = [
    'Kidney Disease: Improving Global Outcomes (KDIGO) CKD Work Group. (2024). KDIGO 2024 clinical practice guideline '
    'for the evaluation and management of chronic kidney disease. <em>Kidney International</em>, <em>105</em>(4S), '
    'S117–S314. <a href="https://doi.org/10.1016/j.kint.2023.10.018">https://doi.org/10.1016/j.kint.2023.10.018</a>',
    'Inker, L. A., Eneanya, N. D., Coresh, J., Tighiouart, H., Wang, D., Sang, Y., Crews, D. C., Doria, A., Estrella, '
    'M. M., Froissart, M., Grams, M. E., Greene, T., Grubb, A., Gudnason, V., Gutiérrez, O. M., Kalil, R., Karger, A. '
    'B., Mauer, M., Navis, G., … Levey, A. S. (2021). New creatinine- and cystatin C–based equations to estimate GFR '
    'without race. <em>New England Journal of Medicine</em>, <em>385</em>(19), 1737–1749. '
    '<a href="https://doi.org/10.1056/NEJMoa2102953">https://doi.org/10.1056/NEJMoa2102953</a>',
    'Cockcroft, D. W., & Gault, M. H. (1976). Prediction of creatinine clearance from serum creatinine. '
    '<em>Nephron</em>, <em>16</em>(1), 31–41. <a href="https://doi.org/10.1159/000180580">https://doi.org/10.1159/000180580</a>',
    'Du Bois, D., & Du Bois, E. F. (1916). A formula to estimate the approximate surface area if height and weight be '
    'known. <em>Archives of Internal Medicine</em>, <em>17</em>(6), 863–871. '
    '<a href="https://doi.org/10.1001/archinte.1916.00080130010002">https://doi.org/10.1001/archinte.1916.00080130010002</a>',
    'Devine, B. J. (1974). Gentamicin therapy. <em>Drug Intelligence &amp; Clinical Pharmacy</em>, <em>8</em>(11), 650–655.',
]


def band_key(rng: str) -> str | None:
    r = (rng or "").replace(" ", "")
    if re.search(r"[≥>]=?60", r):
        return "ge60"
    if re.search(r"30[–-]59", r):
        return "30_59"
    if re.search(r"15[–-]29", r):
        return "15_29"
    if re.search(r"<15", r):
        return "lt15"
    return None


def mod(v):
    if not v:
        return None
    if isinstance(v, str):
        return {"t": v, "sh": "", "l": "nodata"}
    lv = v.get("level") or "nodata"
    if lv not in LEVELS:
        raise SystemExit(f"unexpected level {lv!r}")
    return {"t": v.get("text", ""), "sh": v.get("short", ""), "l": lv}


def load_related_guides():
    p = REPO / "data" / "drugs" / "related_guides.json"
    d = json.loads(p.read_text(encoding="utf-8"))
    return d.get("guides", {}), d.get("drugs", {})


def build_data():
    guides, by_drug = load_related_guides()
    drugs, reviewed, n_src = [], [], set()
    for group, names in SELECTION:
        for slug in names.split():
            f = RENAL / f"{slug}.json"
            if not f.exists():
                raise SystemExit(f"{slug}: no kidney-dosing file")
            d = json.loads(f.read_text(encoding="utf-8"))
            if pending_kidney_review(d):
                continue
            if d.get("review_status") != "approved":
                raise SystemExit(f"{slug}: kidney dosing not approved")
            bands = {}
            for b in d.get("bands") or []:
                k = band_key(b.get("range", ""))
                lv = b.get("level") or "nodata"
                if not k or lv not in LEVELS:
                    raise SystemExit(f"{slug}: unexpected band {b.get('range')!r} / {lv!r}")
                bands[k] = {"r": b["range"], "t": b.get("recommendation", ""), "sh": b.get("short", ""), "l": lv}
            if set(bands) != {"ge60", "30_59", "15_29", "lt15"}:
                raise SystemExit(f"{slug}: bands incomplete")
            first = d["bands"][0]["range"]
            basis = "crcl" if first.strip().lower().startswith("crcl") else "egfr"
            g = []
            for fn, _score in (by_drug.get(slug) or [])[:2]:
                meta = guides.get(fn)
                if meta:
                    g.append([meta["t"], "/guides/" + fn[:-5]])
            calcs = [["/guides/" + c, t] for rx, c, t in CALCS if re.search(rx, slug)]
            srcs = [s if isinstance(s, dict) else {"citation": s, "url": (re.search(r"https?://\S+", s) or [""])[0].rstrip(".")}
                    for s in d.get("sources") or []]
            for s in srcs:
                n_src.add(s.get("citation", ""))
            reviewed.append(d.get("reviewed_date", ""))
            drugs.append({
                "s": slug, "n": d["name"], "grp": group, "basis": basis,
                "bn": d.get("kidney_function_basis", ""), "sum": d.get("summary", ""), "chip": d.get("chip", ""),
                "b": bands, "hd": mod(d.get("hd")), "pd": mod(d.get("pd")), "crrt": mod(d.get("crrt")),
                "pirrt": mod(d.get("pirrt")), "dz": d.get("dialyzable", ""), "mon": d.get("monitoring", ""),
                "src": [{"c": s.get("citation", ""), "u": s.get("url", "")} for s in srcs],
                "rv": d.get("reviewed_date", ""), "by": d.get("reviewed_by", ""), "g": g, "calc": calcs,
            })
    data = {"v": 1, "reviewed": max(reviewed), "oldest": min(reviewed), "sources": len(n_src),
            "groups": [g for g, _ in SELECTION], "notYet": list(NOT_YET), "drugs": drugs}
    data.update(extras())
    return data


def extras():
    """Herbs (tools/drugdb/rx_herbs.json), approved supplement notes and the kidney-injury mechanism actions."""
    hj = json.loads((REPO / "tools" / "drugdb" / "rx_herbs.json").read_text(encoding="utf-8"))
    srcs = hj["sources"]
    herbs = []
    for h in hj["herbs"]:
        for k in h["src"]:
            if k not in srcs:
                raise SystemExit(f"herb {h['id']}: unknown source {k}")
        if h["l"] not in LEVELS:
            raise SystemExit(f"herb {h['id']}: level {h['l']}")
        herbs.append({x: h[x] for x in ("id", "n", "aka", "l", "sh", "t", "src", "ix", "k") if x in h})
    notes = {}
    for f in sorted((REPO / "data" / "drugs" / "supplement-notes").glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        if d.get("review_status") != "approved":
            continue
        notes[d["slug"]] = {"b": d.get("brand", ""), "sum": d.get("summary", ""), "cau": d.get("cautions") or [],
                            "bl": d.get("bottom_line", ""), "rv": d.get("reviewed_date", ""),
                            "src": [{"c": x.get("citation", ""), "u": x.get("url", "")} if isinstance(x, dict) else {"c": x, "u": ""}
                                    for x in d.get("sources") or []]}
    nx = json.loads((REPO / "data" / "drugs" / "nephrotox.json").read_text(encoding="utf-8"))["mechanisms"]
    tj = json.loads((REPO / "data" / "drugs" / "timing.json").read_text(encoding="utf-8"))
    if tj.get("review_status") != "approved":
        raise SystemExit("timing.json not approved")
    tim = {}
    for k, v in tj["rules"].items():
        r = {x: v[x] for x in ("meal", "tod", "hd", "note", "quote", "brand", "url", "practice") if v.get(x)}
        if v.get("evid"):
            r["ev"] = v["evid"]["note"]
            r["evc"] = [c["t"] + (" https://doi.org/" + c["doi"] if c.get("doi") else "") for c in v["evid"].get("cites", [])]
        tim[k.replace(" ", "-")] = r
    sep = {}
    for owner, partner, before, after in tj["separations"]:
        sep.setdefault(owner, []).append([partner, before, after])
    return {"timing": tim, "sep": sep,
            "herbs": herbs, "herbSrc": srcs, "herbRv": hj.get("reviewed", ""), "herbBy": hj.get("reviewed_by", ""),
            "snotes": notes, "nxm": {k: [v["label"], v["action"]] for k, v in nx.items()}}


def label_renal(skip, section="renal_impairment"):
    """Verbatim US-label kidney text for medicines without reviewed Renal Rx Check dosing (public domain, DailyMed)."""
    out = {}
    for f in sorted((REPO / "data" / "drugs" / "labels").glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        slug = d.get("slug") or f.stem
        t = (d.get("sections") or {}).get(section)
        if slug in skip or not t:
            continue
        record = RENAL / f"{slug}.json"
        if record.exists() and pending_kidney_review(json.loads(record.read_text(encoding="utf-8"))):
            continue
        lab = d.get("label") or {}
        sid = lab.get("set_id")
        out[slug] = {"t": re.sub(r"\s+", " ", t).strip()[:2400], "b": lab.get("brand_name", ""),
                     "u": f"https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid={sid}" if sid else ""}
    return out


HEPWARN = re.compile(r"liver enzyme|hepatotoxic|liver injury|hepatic injury|hepatic failure|liver failure|transaminase|aminotransferase|\bALT\b|\bAST\b|hepatitis(?!\s+[BC]\b)|hepatic necrosis", re.I)
# DRESS / multi-organ hypersensitivity sentences list "hepatitis" among other organs: not a liver-injury warning.
HEPNOT = re.compile(r"\bDRESS\b|multi-?organ|other organ|organ system|nephritis|myocarditis|myositis|lymphadenopathy", re.I)
HEPACT = re.compile(r"discontinue|interrupt|withhold|\bstop|liver (?:enzyme|function) test|consider .{0,30}test|measure|obtain .{0,20}(?:liver|hepatic)", re.I)
HEPINC = re.compile(r"\boccurred in\b|\d+(?:\.\d+)?\s?%|were reported|have been reported", re.I)
HEPRULE = re.compile(r"discontinue|interrupt|withhold|stop|monitor|ULN|upper limit|times", re.I)


def label_hepatic():
    """Verbatim US-label liver text: the hepatic impairment section (t) and up to two liver-injury warning sentences
    from the boxed warning or Warnings and Precautions (w), preferring sentences that state a stop or monitoring rule."""
    out = {}
    for f in sorted((REPO / "data" / "drugs" / "labels").glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        slug = d.get("slug") or f.stem
        sec = d.get("sections") or {}
        t = sec.get("hepatic_impairment")
        sents, seen = [], set()
        for k in ("boxed_warning", "warnings_and_cautions"):
            txt = re.sub(r"\s+", " ", sec.get(k) or "")
            for x in re.split(r"(?<=[.!?])\s+(?=[A-Z])|\s*\u2022\s*|\s(?=\d{1,2}\.\d{1,2}\s+[A-Z])|(?<=\d\s\))\s+(?=[A-Z])", txt):
                x = re.sub(r"^\d{1,2}\.\d{1,2}\s+", "", x.strip())
                x = re.sub(r"\s*\(\s*\d+(?:\.\d+)?(?:\s*,\s*\d+(?:\.\d+)?)*\s*\)\s*$", "", x)
                x = re.sub(r"\s*\(\s*\d+(?:\.\d+)?\s*\)(?=\s*\.$)", "", x)   # "LIPITOR ( 5.3 )." -> "LIPITOR."
                key = re.sub(r"\W+", "", x.lower())
                if HEPWARN.search(x) and not HEPNOT.search(x) and 30 < len(x) < 420 and key not in seen:
                    seen.add(key)
                    sents.append(x)
        # action sentences first (stop / withhold / test), then other rule sentences; incidence figures last
        sents.sort(key=lambda x: (0 if HEPACT.search(x) else 1 if HEPRULE.search(x) else 2) + (2 if HEPINC.search(x) else 0))
        w = sents[:2]
        if not t and not w:
            continue
        lab = d.get("label") or {}
        sid = lab.get("set_id")
        r = {"b": lab.get("brand_name", ""),
             "u": f"https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid={sid}" if sid else ""}
        if t:
            r["t"] = re.sub(r"\s+", " ", t).strip()[:2400]
        if w:
            r["w"] = w
        out[slug] = r
    return out


def esc(s):
    return html.escape(str(s), quote=True)


def asset_v(name):
    return hashlib.sha256((REPO / "assets" / name).read_bytes()).hexdigest()[:10]


def hero_grid(data):
    by = {d["s"]: d for d in data["drugs"]}
    head = "".join(f'<span class="rxh-col" role="columnheader">{esc(lab)}</span>' for _, lab in HERO_COLS)
    rows = []
    for r, slug in enumerate(HERO_DRUGS):
        d = by[slug]
        cells = []
        for c, (k, lab) in enumerate(HERO_COLS):
            cell = d["b"][k] if k in d["b"] else d.get(k)
            lv = (cell or {}).get("l", "nodata")
            sh = (cell or {}).get("sh", "")
            cells.append(f'<span class="rxh-cell l-{lv}" role="cell" style="--r:{r};--c:{c}" data-c="{c}" '
                         f'data-sh="{esc(sh)}" aria-label="{esc(d["n"])}, {esc(lab)}: {esc(sh)}"></span>')
        name = d["n"].replace("Sulfamethoxazole/Trimethoprim", "TMP-SMX").replace("Sulfamethoxazole-trimethoprim", "TMP-SMX")
        rows.append(f'<div class="rxh-row" role="row" data-name="{esc(d["n"])}"><span class="rxh-name" role="rowheader">'
                    f'{esc(name)}</span>{"".join(cells)}</div>')
    return (f'<div class="rxh-grid" role="table" aria-label="Kidney dosing levels for eight sample drugs">'
            f'<div class="rxh-row rxh-head" role="row"><span class="rxh-name" role="columnheader">eGFR or CrCl</span>{head}</div>'
            f'{"".join(rows)}<span class="rxh-scan" aria-hidden="true"></span></div>')


def page(data):
    import explainer_embed as xe   # cartoon explainer card + video lightbox (Dec 8 2026); REPO is on sys.path (main)
    xpl = xe.embed("rx-check", "rx-check-explainer")
    from patch_theme_modes import current_block  # noqa: E402
    n = len(data["drugs"])
    title = "Renal Rx Check: renal dose & safety before you prescribe · Renal Care Matters"
    desc = (f"Check a whole prescription against kidney function before you prescribe: reviewed renal dose by eGFR or "
            f"CrCl for {n} drugs, dialysis and CRRT, every graded interaction, kidney injury warnings, and herbs and "
            "supplements. Runs in your browser.")
    url = f"{SITE}/drugs/rx-check"
    jsonld = json.dumps({"@context": "https://schema.org", "@type": "WebApplication", "@id": url, "url": url,
                         "name": "Renal Rx Check: renal dose & safety before you prescribe",
                         "applicationCategory": "HealthApplication", "dateModified": data["reviewed"],
                         "inLanguage": "en", "audience": {"@type": "MedicalAudience", "audienceType": "Clinician"}},
                        ensure_ascii=False)
    css_v, js_v = asset_v("rx-check.css"), asset_v("rx-check.js")
    dv = hashlib.sha256(OUT_JSON.read_bytes()).hexdigest()[:10] if OUT_JSON.exists() else "0"
    hv = hashlib.sha256(OUT_HEP.read_bytes()).hexdigest()[:10] if OUT_HEP.exists() else "0"
    lv = hashlib.sha256(OUT_LABELS.read_bytes()).hexdigest()[:10] if OUT_LABELS.exists() else "0"
    fx_v = asset_v("rcm-hero-effects.js")
    groups = "".join(f"<li><strong>{esc(g)}:</strong> " + ", ".join(
        f'<a href="/drugs/{d["s"]}">{esc(d["n"])}</a>' for d in data["drugs"] if d["grp"] == g) + "</li>"
        for g in data["groups"])
    refs = "".join(f"<li>{c}</li>" for c in GENERAL_SOURCES)
    reviewed = data["reviewed"]
    from datetime import date
    rd = date.fromisoformat(reviewed)
    rd_txt = f"{rd.strftime('%B')} {rd.day}, {rd.year}"
    od = date.fromisoformat(data["oldest"])
    od_txt = f"{od.strftime('%B')} {od.day}, {od.year}"
    boot = current_block(rel="drugs/rx-check.html")
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<meta content="width=device-width, initial-scale=1.0" name="viewport"/>
{boot}
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="index, follow">
<meta name="generator" content="tools/drugdb/rx_check.py">
<link rel="canonical" href="{url}">
<link rel="icon" type="image/x-icon" href="/brand/care-loop-v2/master/favicon.ico">
<link rel="icon" type="image/png" sizes="32x32" href="/brand/care-loop-v2/favicon-32.png">
<link rel="apple-touch-icon" sizes="180x180" href="/brand/care-loop-v2/apps/dosis-180.png">
<meta name="theme-color" content="#0f1e33">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Renal Care Matters">
<meta property="og:title" content="Renal Rx Check: renal dose &amp; safety before you prescribe">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/images/og/rx-check.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Renal Rx Check: a dose heat map showing usual dose, adjust, avoid and no data by kidney function and dialysis for eight high-risk drugs">
<meta property="og:locale" content="en_PH">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Renal Rx Check: renal dose &amp; safety before you prescribe">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{SITE}/images/og/rx-check.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&amp;family=Inter:wght@500;600;700;800&amp;display=swap">
<script type="application/ld+json">{jsonld}</script>
<link rel="stylesheet" href="/assets/drugs-landing.css?v={asset_v('drugs-landing.css')}">
<link rel="stylesheet" href="/assets/rx-check.css?v={css_v}">
<script defer src="/assets/med-scheduler-import.js?v={asset_v("med-scheduler-import.js")}"></script>
<script defer src="/assets/rcm-pdf-kit.js?v={asset_v("rcm-pdf-kit.js")}"></script>
<script defer src="/assets/dosis-clearance.js?v={asset_v('dosis-clearance.js')}"></script>
<script defer src="/assets/rx-check.js?v={js_v}"></script>
<script defer src="/assets/rcm-hero-effects.js?v={fx_v}"></script>
</head>
<body class="physician-mode single-mode rxc-page">
<header class="site-header">
  <a href="https://renalcarematters.com/" class="brand">EXPLORE</a>
  <nav class="header-nav" aria-label="Site"><a href="/academy/">ACADEMY</a><a href="/guides/kidney-physiology">PHYSIOLOGY</a><a href="/atlas/">ATLAS</a><a href="/guides/">GUIDES</a><a href="/drugs/" class="is-current" aria-current="page">DRUGS</a><a href="/guides/calculators">CALCULATORS</a><a href="/about">ABOUT</a></nav>
</header>

<section id="rcm-drugs-landing" class="rxc-landing" aria-label="Renal Rx Check introduction">
<div class="dl-hero"><div class="dl-copy"><p class="dl-eyebrow">ASSESS · FOR HEALTH PROFESSIONALS</p>
<h1>Renal Rx Check.<br><span>Before you prescribe.</span></h1>
<div class="rcm-share-slot" aria-hidden="true"></div>
<p class="rxc-sub">Renal dose &amp; safety in one screen: is this drug, at this dose, safe for this kidney, with these other medicines?</p>
<p class="dl-intro">Enter creatinine, age, sex and weight once. Renal Rx Check calculates eGFR (CKD-EPI 2021) and creatinine clearance (Cockcroft–Gault), picks the number each label doses by, and checks every medicine on the list: a traffic light with the reviewed kidney dose where one exists, every graded interaction across the whole list, kidney injury warnings (including interstitial nephritis), and herbs and supplements.</p>
<div class="dl-actions"><a class="dl-primary" href="#rxc">Start a check</a><a href="#rxc-about">Which number to use</a></div>
{xpl}
<p class="rxc-guard"><strong>Recommendations on kidney suitability only</strong> (kidney clearance and interactions); liver dosing is optional, heart safety is not checked. Nothing you type leaves this device.</p></div>
<div class="dl-visual rxc-visual" aria-label="Animated preview: kidney dosing levels across kidney function bands"><div class="dl-visual-top"><img src="/brand/care-loop-v2/master/rcm-horizontal-reverse.svg" alt="Renal Care Matters" width="190" height="50"><span>DOSE HEAT MAP</span></div>
<div class="rxh">{hero_grid(data)}
<p class="rxh-read" aria-live="off"><span class="rxh-band">Kidney function ≥60</span> <span class="rxh-tally"></span></p>
<p class="rxh-legend"><i class="l-none"></i>Usual <i class="l-adjust"></i>Adjust <i class="l-avoid"></i>Avoid <i class="l-nodata"></i>No data</p></div>
<div class="dl-visual-bottom"><span>Reviewed kidney dosing</span><span>{n} drugs</span></div></div></div>
<div class="dl-counts"><h2>Inside Renal Rx Check</h2><div class="dl-tiles"><a class="dl-tile" href="#rxc-covered"><span class="dl-number">{n}</span><span>Reviewed kidney doses</span></a><a class="dl-tile" href="#rxc-covered"><span class="dl-number">{data['sources']}</span><span>Cited sources</span></a><a class="dl-tile" href="#rxc-herbs-h"><span class="dl-number">{len(data['herbs'])}</span><span>Herbs &amp; remedies</span></a><a class="dl-tile" href="/drugs/interactions"><span class="dl-number">1</span><span>Interaction engine</span></a></div>
<p class="dl-coverage">Every dose line is the physician-reviewed kidney dosing shown in the Drug Reference monographs (reviewed {od_txt} to {rd_txt}), with its sources. Interactions come from the Interaction Analyzer.</p></div>
<nav class="dl-quick" aria-label="Related tools"><a href="/drugs/">Drug Reference</a><a href="/drugs/interactions">Interaction Analyzer</a><a href="/guides/calc-egfr-ckd-epi">eGFR (CKD-EPI 2021)</a><a href="/guides/calc-cockcroft-gault">CrCl (Cockcroft–Gault)</a><a href="/downloads/">Handouts &amp; Booklets</a></nav></section>

<main class="rxc" id="rxc" data-src="/drugs/rx-check-data.json?v={dv}" data-labels="/drugs/rx-check-labels.json?v={lv}" data-hep="/drugs/rx-check-hepatic.json?v={hv}">
<div class="rxc-notice" role="note"><strong>What Renal Rx Check checks, and what it does not.</strong> It checks kidney suitability only: dosing by kidney clearance (eGFR or CrCl) and dialysis, kidney injury warnings, and interactions between the medicines, herbs and supplements on the list. Its results are recommendations for the prescriber, not orders. Liver (hepatic) dosing is shown only if you add liver function (optional), as US label text that is not physician-reviewed. It does not check heart and other organ-specific safety (for example QT prolongation or heart failure), allergies, pregnancy safety, or whether a drug suits the indication. Confirm against the full prescribing information and the patient in front of you. Adults only. Everything runs in your browser; no patient data is sent or saved. See <a href="#rxc-limits">Limits and responsibilities</a>.</div>

<section class="rxc-card rxc-import" id="rxc-import" aria-labelledby="rxc-import-h">
<h3 id="rxc-import-h">Start from a prescription <em>(optional)</em></h3>
<p class="rxc-hint rxc-import-lead">Paste the prescription or medication list, or import a PDF or photo. Renal Rx Check picks out the medicines, their doses, and any age, sex, weight, creatinine, eGFR or dialysis it finds, then fills the form below for you to check.</p>
<div class="rxc-samples"><span>Try a sample prescription:</span> <button type="button" class="rxc-btn rxc-ghost rxc-sample" data-sample="ckd">CKD stage 3b</button> <button type="button" class="rxc-btn rxc-ghost rxc-sample" data-sample="hd">Hemodialysis</button> <button type="button" class="rxc-btn rxc-ghost rxc-sample" data-sample="tx">Kidney transplant</button></div>
<label for="dd-ix-ta" class="rxc-import-l">Prescription text</label>
<textarea id="dd-ix-ta" rows="6" spellcheck="false" placeholder="One medicine per line, as written:&#10;Age/Sex: 68 / M · Weight 62 kg · Creatinine 1.8 mg/dL&#10;Metformin 500 mg 1 tab BID&#10;Neurontin 300 mg 1 cap HS&#10;Losartan 50 mg OD"></textarea>
<div class="rxc-file"><input id="ms-rx-file" class="rxc-fin" type="file" accept=".pdf,.jpg,.jpeg,.png,.webp,application/pdf,image/jpeg,image/png,image/webp">
<label class="rxc-drop" id="ms-rx-drop" for="ms-rx-file"><svg viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5"/><path d="M12 17v-6"/><path d="m9.5 13.5 2.5-2.5 2.5 2.5"/></svg><strong>Drop a PDF or JPG here</strong><span>or click to choose a file (PDF, JPG or PNG)</span></label>
<p class="rxc-hint">You can also paste an image straight into the box. Up to 25 MB and 20 PDF pages. The file is read on this device and nothing is uploaded (the first photo or scanned PDF downloads a text reader of about 7 MB from this site). Typewritten prescriptions only; handwriting is not supported.</p>
<p id="ms-import-status" class="rxc-hint" role="status"></p></div>
<p class="rxc-import-go"><button type="button" class="rxc-btn" id="dd-ix-parse">Read the prescription</button> <label class="rxc-chk rxc-import-to"><input type="checkbox" id="rxc-import-cur"> Mark them as current medicines</label></p>
<div id="rxc-import-msg" class="rxc-import-msg" aria-live="polite"></div>
</section>

<form class="rxc-form" id="rxc-form" autocomplete="off" onsubmit="return false">
<fieldset class="rxc-card"><legend><span>1</span> Kidney function</legend>
<div class="rxc-grid">
<label>Serum creatinine<span class="rxc-unit"><input id="rxc-scr" type="number" inputmode="decimal" min="0" step="0.01" placeholder="e.g. 1.8"><select id="rxc-scru" aria-label="Creatinine unit"><option value="mg">mg/dL</option><option value="umol">µmol/L</option></select></span></label>
<label>Age (years)<input id="rxc-age" type="number" inputmode="numeric" min="18" max="120" placeholder="e.g. 68"></label>
<label>Sex<select id="rxc-sex"><option value="">Choose</option><option value="f">Female</option><option value="m">Male</option></select></label>
<label>Weight (kg)<input id="rxc-wt" type="number" inputmode="decimal" min="20" max="350" step="0.1" placeholder="e.g. 62"></label>
<label>Height (cm, optional)<input id="rxc-ht" type="number" inputmode="decimal" min="100" max="230" step="0.1" placeholder="e.g. 160"></label>
<label>Weight for CrCl<select id="rxc-wuse"><option value="actual">Actual body weight</option><option value="ibw">Ideal body weight</option><option value="adj">Adjusted body weight</option></select></label>
</div>
<details class="rxc-direct"><summary>Or enter eGFR / CrCl directly</summary><div class="rxc-grid">
<label>eGFR (mL/min/1.73 m²)<input id="rxc-egfr-in" step="any" type="number" inputmode="decimal" min="0" max="200" placeholder="e.g. 38"></label>
<label>CrCl (mL/min)<input id="rxc-crcl-in" step="any" type="number" inputmode="decimal" min="0" max="250" placeholder="e.g. 35"></label></div>
<p class="rxc-hint">Direct entries override calculated values. Verify each entered result before matching a band.</p>
<label class="rxc-chk"><input type="checkbox" id="rxc-confirm-method" disabled> I verified each direct entry and its units (CKD-EPI 2021 creatinine eGFR or Cockcroft–Gault CrCl).</label></details>
<div class="rxc-kf" id="rxc-kf" aria-live="polite"></div>
</fieldset>

<fieldset class="rxc-card rxc-liver"><legend><span>2</span> Liver function <em>(optional)</em></legend>
<p class="rxc-hint">Fill the first five to get the Child-Pugh class and each medicine's hepatic-impairment text from its US label (shown word for word, not physician-reviewed).</p>
<div class="rxc-grid">
<label>Total bilirubin<span class="rxc-unit"><input id="rxc-bili" type="number" inputmode="decimal" min="0" step="0.1" placeholder="e.g. 2.4"><select id="rxc-biliu" aria-label="Bilirubin unit"><option value="mg">mg/dL</option><option value="umol">µmol/L</option></select></span></label>
<label>Serum albumin<span class="rxc-unit"><input id="rxc-alb" type="number" inputmode="decimal" min="0" step="0.1" placeholder="e.g. 3.1"><select id="rxc-albu" aria-label="Albumin unit"><option value="gdl">g/dL</option><option value="gl">g/L</option></select></span></label>
<label>INR<input id="rxc-inr" type="number" inputmode="decimal" min="0.5" max="15" step="0.1" placeholder="e.g. 1.5"></label>
<label>Ascites<select id="rxc-asc"><option value="">Choose</option><option value="1">None</option><option value="2">Mild (or controlled with diuretics)</option><option value="3">Moderate to severe</option></select></label>
<label>Hepatic encephalopathy<select id="rxc-enc"><option value="">Choose</option><option value="1">None</option><option value="2">Grade 1–2 (or controlled with treatment)</option><option value="3">Grade 3–4</option></select></label>
</div>
<div class="rxc-grid2">
<label>SGPT (ALT), U/L<input id="rxc-alt" type="number" inputmode="decimal" min="0" placeholder="e.g. 85"></label>
<label>SGPT upper limit of normal, U/L<input id="rxc-altu" type="number" inputmode="decimal" min="1" placeholder="your lab's value"></label>
<label>SGOT (AST), U/L<input id="rxc-ast" type="number" inputmode="decimal" min="0" placeholder="e.g. 60"></label>
<label>SGOT upper limit of normal, U/L<input id="rxc-astu" type="number" inputmode="decimal" min="1" placeholder="your lab's value"></label>
</div>
<details class="rxc-direct"><summary>For cancer drugs graded by NCI criteria (optional)</summary><div class="rxc-grid">
<label>Bilirubin upper limit of normal<input id="rxc-biln" type="number" inputmode="decimal" min="0" step="0.1" placeholder="same unit as above"></label></div>
<p class="rxc-hint">NCI Organ Dysfunction Working Group: mild = bilirubin above the upper limit of normal up to 1.5 times it, or bilirubin normal with AST above normal; moderate = more than 1.5 to 3 times; severe = more than 3 times.</p></details>
<div class="rxc-kf" id="rxc-lf" aria-live="polite"></div>
</fieldset>

<fieldset class="rxc-card"><legend><span>3</span> Setting</legend>
<div class="rxc-seg" role="radiogroup" aria-label="Kidney replacement therapy">
<label><input type="radio" name="rxc-mod" value="none" checked> No dialysis</label>
<label><input type="radio" name="rxc-mod" value="hd"> Hemodialysis</label>
<label><input type="radio" name="rxc-mod" value="pd"> Peritoneal dialysis</label>
<label><input type="radio" name="rxc-mod" value="crrt"> CRRT</label>
<label><input type="radio" name="rxc-mod" value="tx"> Kidney transplant</label></div>
<div class="rxc-grid">
<label class="rxc-chk"><input type="checkbox" id="rxc-aki"> Acute kidney injury or changing creatinine (not steady state)</label>
<label>Serum potassium (optional, mmol/L)<input id="rxc-k" type="number" inputmode="decimal" min="1" max="9" step="0.1" placeholder="e.g. 4.8"></label>
<label class="rxc-chk"><input type="checkbox" id="rxc-preg"> Pregnant or breastfeeding</label>
</div></fieldset>

<fieldset class="rxc-card"><legend><span>4</span> Medicines, herbs and supplements</legend>
<div class="rxc-add"><label for="rxc-q">Add anything the patient takes or will take: a medicine (generic or Philippine brand), including over-the-counter, an herb or remedy, or a registered supplement</label>
<input id="rxc-q" type="search" role="combobox" aria-autocomplete="list" aria-expanded="false" aria-controls="rxc-sug" placeholder="e.g. metformin, Neurontin, ibuprofen, sambong, Renadyl" spellcheck="false">
<ul id="rxc-sug" class="rxc-sug" role="listbox" aria-label="Matching medicines, herbs and supplements" hidden></ul></div>
<p class="rxc-hint">Mark each medicine <strong>New</strong> (about to be prescribed) or <strong>Current</strong> (already taking). Every item is checked against every other. Ask every patient about herbs, teas, juices and supplements.</p>
<div id="rxc-rx" class="rxc-rxlist" aria-live="polite"></div>
<details class="rxc-browse"><summary>Browse the {n} drugs with reviewed kidney dosing</summary><div id="rxc-browse"></div></details>
</fieldset>
</form>

<section class="rxc-out" id="rxc-out" aria-live="polite" aria-label="Renal Rx Check result"><p class="rxc-empty">Add kidney function and at least one drug to see the check.</p></section>
<p class="rxc-actions no-print"><button type="button" class="rxc-btn" id="rxc-send" aria-expanded="false" aria-controls="rxc-sendbox">Send to Med Scheduler</button> <button type="button" class="rxc-btn rxc-ghost" id="rxc-print">Save summary as PDF</button> <button type="button" class="rxc-btn rxc-ghost" id="rxc-copy">Copy summary text</button> <button type="button" class="rxc-btn rxc-ghost" id="rxc-clear">Clear all</button></p>
<p class="rxc-report no-print" data-tool="Renal Rx Check" style="margin:6px 0 18px;font-size:14px;line-height:1.5"><span aria-hidden="true">&#9888;&#65039;</span> Result look wrong, or something not working? <a class="rcm-report" href="/review#improve" style="font-weight:700;display:inline!important">Report a bug or problem</a></p>
<section class="rxc-send no-print" id="rxc-sendbox" aria-labelledby="rxc-send-h" hidden></section>

<details class="rxc-limits" id="rxc-limits">
<summary><h2 id="rxc-limits-h">Limits and responsibilities</h2> <span class="rxc-limits-s">10 points</span></summary>
<ol>
<li><strong>For health professionals.</strong> Renal Rx Check supports a prescriber's decision. Patients and families should not start, stop or change a medicine because of this page; ask the doctor or pharmacist.</li>
<li><strong>Recommendations, not orders.</strong> The prescriber decides, taking in the whole patient: the indication, other illnesses, the trend of the kidney numbers and what the patient can manage.</li>
<li><strong>The product in hand comes first.</strong> Label text here is from US labels, and Philippine products can differ in strength, salt, formulation or approved use. The Philippine FDA package insert of the product dispensed takes precedence.</li>
<li><strong>Drugs with a narrow margin need measured levels.</strong> For vancomycin, aminoglycosides, tacrolimus, cyclosporine, lithium, digoxin and similar drugs, dose by measured levels and the local protocol, not by this page alone.</li>
<li><strong>Dialysis and continuous kidney replacement therapy.</strong> Doses during hemodialysis, peritoneal dialysis or CRRT depend on the prescription (filter, flow rates, session length, residual kidney function); a label band is a starting point only.</li>
<li><strong>Not for emergencies, poisoning or overdose.</strong> In the Philippines, contact the National Poison Management and Control Center at the UP-Philippine General Hospital, or the nearest emergency department.</li>
<li><strong>Known gaps.</strong> Interactions are listed only where a reviewed or label-derived list exists, so some medicines (for example several antiretrovirals, cancer drugs and newer drugs) are covered only through the other medicines' lists. Pharmacogenomic dosing is shown only where the label states it. A missing alert does not mean a combination is safe.</li>
<li><strong>Dates matter.</strong> Labels and the Drug Reference are refreshed weekly; check the date on each source and the current prescribing information before acting on older text.</li>
<li><strong>Not a regulated device and not sponsored.</strong> Renal Rx Check has not been evaluated by the Philippine FDA or any other regulator as a medical device. No company sponsors or reviews it.</li>
<li><strong>Printouts and copies.</strong> A printed or copied summary is a snapshot of the inputs at that moment; the person who uses it is responsible for checking it is still current and for keeping patient details private.</li>
</ol>
</details>

<section class="rxc-about" id="rxc-about" aria-labelledby="rxc-about-h">
<h2 id="rxc-about-h">Which number to use: eGFR or CrCl</h2>
<ul>
<li><strong>Match the estimate to the dosing rule.</strong> Automatic band selection requires a supported method and matching table units. Confirm the equation and units of manually entered results. For other medicines, review the monograph and product label. <a href="/journal-club/ten-myths-egfr">Why equations matter</a></li>
<li><strong>For most people, creatinine-based eGFR is appropriate for drug dosing</strong> (KDIGO 2024, Practice Point 4.2.2). Where more accuracy is needed, for example a drug with a narrow therapeutic range, consider an equation combining creatinine and cystatin C, or a measured GFR (Practice Point 4.2.3).</li>
<li><strong>Extremes of body size:</strong> in people with very high or very low body weight, eGFR not indexed for body surface area may be indicated (Practice Point 4.2.4). Add height and Renal Rx Check also shows the non-indexed eGFR (Du Bois body surface area) and CrCl with ideal and adjusted body weight (Devine), so you can choose.</li>
<li><strong>Acute kidney injury:</strong> creatinine-based estimates assume a steady state. When creatinine is changing, KDIGO advises considering and adapting drug dosing (Practice Point 4.2.5); recheck as function changes.</li>
<li><strong>Older adults and low muscle mass:</strong> both equations rely on creatinine, which runs low when muscle mass is low, so they can overestimate function.</li>
</ul>
<h2>How the traffic light works</h2>
<ul class="rxc-legend">
<li><span class="rxc-tl l-none">Usual dose</span> The reviewed kidney dosing says no change for this band or modality.</li>
<li><span class="rxc-tl l-adjust">Adjust</span> A lower dose, a longer interval, timing around dialysis, or closer monitoring.</li>
<li><span class="rxc-tl l-avoid">Avoid</span> Contraindicated or not recommended for this band or modality in the label or guideline.</li>
<li><span class="rxc-tl l-nodata">No data</span> No label or reviewed data for this setting; specialist input.</li>
</ul>
<p>Each drug's dose lines, dialysis notes and monitoring are copied word for word from its physician-reviewed kidney dosing (the same text as the <a href="/drugs/">Drug Reference</a> monograph), with the sources and review date shown beside it. Interactions are read from the <a href="/drugs/interactions">Interaction Analyzer</a>, with kidney-relevant combinations (potassium-raising stacks, the NSAID + ACE inhibitor or ARB + diuretic "triple whammy", several kidney toxins, calcineurin inhibitor interactions after transplant) listed first. No result does not mean no interaction.</p>
<h2>Every medicine on the list</h2>
<p>Any medicine in the Drug Reference can be added. For the {n} drugs below, Renal Rx Check shows the reviewed kidney dosing as a traffic light; for any other medicine it says the kidney dosing is not reviewed here and links its monograph, and still checks its interactions and kidney injury warnings. Interactions are checked across every pair on the list (new and current medicines, herbs and supplements), kidney-relevant ones first, then by grade.</p>
<h2>Interstitial nephritis and other kidney injury</h2>
<p>Medicines whose US label warns of kidney injury carry a tag by mechanism (the quote is on each monograph). When two or more medicines on the list carry an acute interstitial nephritis warning (for example a proton pump inhibitor, an NSAID and a penicillin or cephalosporin), Renal Rx Check names them together: drug-induced interstitial nephritis can start weeks into therapy, and the usual step when kidney function falls is to stop the likely culprit and evaluate. Loop and thiazide diuretics and ACE inhibitors are not tagged, even where a label mentions nephritis, because their kidney effects are mainly hemodynamic and expected.</p>
<h2 id="rxc-herbs-h">Herbs and supplements</h2>
<p>The herbs step covers {len(data['herbs'])} herbs and traditional remedies used in the Philippines, from the <a href="/guides/herbal-nephropathy">Herbal Nephropathy guide</a> and the PubMed-verified studies it cites (aristolochic acid nephropathy, star fruit toxicity, licorice, vitamin C oxalate nephropathy, chromium, St. John's wort with calcineurin inhibitors). Registered supplement brands are matched by ingredient, and brands with a reviewed kidney note show it. Most herbal products sold in the Philippines carry the "No approved therapeutic claims" label; registration is not proof of safety.</p>
<details class="rxc-covd" id="rxc-covered"><summary><h2>Reviewed kidney dosing ({n})</h2> <span>show the list</span></summary>
<ul class="rxc-cov">{groups}</ul></details>
<p class="rxc-hint">No reviewed kidney dosing yet for: {esc('; '.join(NOT_YET))}. Check these in the full prescribing information.</p>
<h2>References</h2>
<ol class="rxc-refs">{refs}</ol>
<p class="rxc-hint">Drug-specific sources (US FDA labels via DailyMed, European and other product information, and PubMed-verified studies) are listed with each result. Kidney dosing last reviewed: {rd_txt}.</p>
</section>
<!-- RCM-TOOL-NOTE-START -->
<style id="rcm-tool-note-css">.rcm-tool-note{{margin:28px 0 8px;padding:16px 18px;border:1px solid var(--border,#d8dee8);border-left:4px solid var(--teal,#1a6b72);border-radius:12px;background:var(--white,#fff);color:var(--text,#1e2a38);font-size:14.5px;line-height:1.6;text-align:left}}.rcm-tool-note p{{margin:0 0 8px;text-align:left}}.rcm-tool-note p:last-child{{margin:0}}.rcm-tool-note strong{{color:inherit}}.rcm-tool-note a{{display:inline!important;color:var(--teal,#1a6b72);font-weight:700}}html[data-theme~="dark"] .rcm-tool-note{{background:#1a2535;border-color:#33415a;border-left-color:#5ec4c9;color:#e8eaf0}}html[data-theme~="dark"] .rcm-tool-note a{{color:#7fd6da}}@media print{{.rcm-tool-note .rcm-report-line{{display:none}}}}</style>
<aside class="rcm-tool-note" data-tool="Renal Rx Check" aria-label="About this tool">
<p><strong>About this tool.</strong> Built in clinical practice and shared free by Renal Care Matters. For health professionals: it checks kidney suitability only (kidney dosing, kidney injury warnings, interactions), and the prescriber decides. It supports, and does not replace, the judgment of the prescriber and the full prescribing information. Results are estimates, so check them before acting, and never delay urgent care because of anything shown here.</p>
<p class="rcm-report-line">Something wrong or not working? <a class="rcm-report" href="/review#improve">Report a bug or problem</a>. Tell us what you entered, what you expected and what happened, and leave out names and other personal details.</p>
</aside>
<script defer src="/assets/rcm-tool-report.js?v=2"></script>
<!-- RCM-TOOL-NOTE-END -->
</main>

<footer class="guide-footer">
<div class="footer-inner">
<p>Decision support for health professionals, not a substitute for clinical judgment. renalcarematters.com does not sell medicines.</p>
<p>&copy; 2026 renalcarematters.com &middot; <a href="/terms">Terms of use</a></p>
</div>
</footer>
<div class="float-controls no-print">
<button id="darkToggle" class="float-btn" type="button" onclick="toggleDark()" aria-label="Appearance" title="Appearance">
<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg>
</button>
</div>
<script src="/assets/share-buttons.js" defer></script>
</body>
</html>
"""


def write_if_changed(p: Path, text: str, check: bool) -> bool:
    old = p.read_text(encoding="utf-8") if p.exists() else None
    if old == text:
        return False
    if not check:
        p.write_text(text, encoding="utf-8")
    return True


def main():
    check = "--check" in sys.argv
    sys.path.insert(0, str(REPO))
    data = build_data()
    changed = write_if_changed(OUT_JSON, json.dumps(data, ensure_ascii=False, separators=(",", ":")), check)
    changed |= write_if_changed(OUT_HEP, json.dumps(label_hepatic(), ensure_ascii=False,
                                                    separators=(",", ":")), check)
    changed |= write_if_changed(OUT_LABELS, json.dumps(label_renal({d["s"] for d in data["drugs"]}), ensure_ascii=False,
                                                       separators=(",", ":")), check)
    html_text = page(data)
    # keep a page already patched by patch_site_nav / patch_theme_modes stable: compare without their blocks
    if OUT_HTML.exists():
        cur = OUT_HTML.read_text(encoding="utf-8")
        def norm(t):
            t = re.sub(r"<!-- rc-theme-boot -->.*?<!-- /rc-theme-boot -->", "", t, flags=re.S)
            t = re.sub(r'<script src="/assets/site-nav\.[0-9a-f]+\.js"></script>', "", t)
            t = re.sub(r"<nav class=\"header-nav\".*?</nav>", "", t, flags=re.S)
            return t
        if norm(cur) == norm(html_text):
            html_text = cur
    changed |= write_if_changed(OUT_HTML, html_text, check)
    print(f"Renal Rx Check: {len(data['drugs'])} drugs, {data['sources']} sources, reviewed {data['oldest']}..{data['reviewed']}"
          + (" (changes pending)" if check and changed else ""))
    if check and changed:
        sys.exit(1)


if __name__ == "__main__":
    main()
