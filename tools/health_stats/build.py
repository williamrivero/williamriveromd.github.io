#!/usr/bin/env python3
"""Build /health-statistics (health-statistics.html) from data/health-statistics.json.

Health Statistics landing page under the Explore menu (Dr. Rivero, Dec 14 2026): Philippine numbers behind
kidney care, from PSA causes of death, PhilHealth claims, WHO Global Health Observatory estimates and the
Philippine National Health Accounts.

    python3 tools/health_stats/build.py            # write health-statistics.html
    python3 tools/health_stats/build.py --check    # exit 1 if the page is stale

After building for the first time, run patch_theme_modes.py and patch_site_nav.py --page health-statistics.html.
The theme bootstrap block and the site-nav script tag already in the page are kept as they are on rebuilds.
"""
import math
import argparse
import datetime
import html
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import catalog
import observatory
import provmap  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "health-statistics.json"
OUT = ROOT / "health-statistics.html"
URL = "https://renalcarematters.com/health-statistics"
OG = "https://renalcarematters.com/images/og/health-statistics.jpg?v=20261220"

esc = html.escape


def n(v):
    return f"{v:,}"


def peso_b(v):
    return f"₱{v / 1e9:,.1f} billion"


def pct(a, b, d=1):
    return round(100 * a / b, d)


def src_link(d, key, text="Source"):
    s = d["sources"][key]
    if not s.get("url"):
        return f'<span class="hs-src">{text}: {esc(s["label"].split(". ")[0])}</span>'
    return f'<a class="hs-src" href="{esc(s["url"])}" rel="noopener" target="_blank">{text}: {esc(s["label"].split(".")[0])}</a>'


def src_named(d, key, shown):
    """Source link with a short display name (the full citation stays in References)."""
    s = d["sources"][key]
    return f'<a class="hs-src" href="{esc(s["url"])}" rel="noopener" target="_blank">Source: {esc(shown)}</a>'


TAGS = {
    "kidney": '<span class="hs-tag hs-tag-k">Kidney</span>',
    "driver": '<span class="hs-tag hs-tag-d">Kidney risk</span>',
}


def bars(rows, value_key, fmt, label_fn, sub_fn, tip_fn, aria, top=None, detail_attrs=None):
    top = top or max(r[value_key] for r in rows)
    out = [f'<div class="hs-bars" role="list" aria-label="{esc(aria)}">']
    for r in rows:
        w = max(1.5, 100 * r[value_key] / top)
        tag = r.get("tag")
        cls = f" is-{tag}" if tag else ""
        attrs = detail_attrs(r) if detail_attrs else ""
        out.append(
            f'<div class="hs-row{cls}"{attrs} role="listitem" tabindex="0" data-tip="{esc(tip_fn(r))}">'
            f'<div class="hs-lab"><span class="hs-name">{label_fn(r)}{TAGS.get(tag, "")}</span>'
            f'<span class="hs-sub">{sub_fn(r)}</span></div>'
            f'<div class="hs-track"><span class="hs-bar" style="--w:{w / 100:.3f}"></span>'
            f'<span class="hs-val">{fmt(r[value_key])}</span></div></div>')
    out.append("</div>")
    return "\n".join(out)


def table(caption, head, body):
    th = "".join(f"<th scope=\"col\">{h}</th>" for h in head)
    trs = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in body)
    return (f'<details class="hs-table"><summary>Show as a table</summary><div class="hs-tw"><table>'
            f'<caption>{caption}</caption><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div></details>')


PERSON = ('<svg class="hs-ic" viewBox="0 0 24 32" aria-hidden="true"><circle cx="12" cy="6.5" r="5.5"/>'
          '<path d="M3 31V19.5C3 15.4 6.4 13 12 13s9 2.4 9 6.5V31z"/></svg>')
COIN = ('<svg class="hs-ic hs-coin" viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="16" r="14.5"/>'
        '<text x="16" y="22" text-anchor="middle">₱</text></svg>')


def picto(groups, icon=PERSON, cls=""):
    """groups: list of (count, css class). Returns a row of icons."""
    out = []
    for count, c in groups:
        out.extend(f'<span class="hs-pi {c}">{icon}</span>' for _ in range(count))
    return f'<div class="hs-picto {cls}" aria-hidden="true">{"".join(out)}</div>'


def or_list(items):
    """Caraga; Caraga or BARMM; A, B or C."""
    items = list(items)
    return items[0] if len(items) < 2 else ", ".join(items[:-1]) + " or " + items[-1]


def story(big, text, graphic, legend="", aria=""):
    return (f'<figure class="hs-story" role="img" aria-label="{esc(aria or text)}">{graphic}'
            f'<figcaption><b>{big}</b><span>{text}</span>{legend}</figcaption></figure>')


def waffle(parts):
    """parts: list of (whole-number share, css class) summing to 100."""
    cells = "".join(f'<i class="{c}"></i>' for n_, c in parts for _ in range(n_))
    return f'<div class="hs-waffle" aria-hidden="true">{cells}</div>'


GLOSSARY = {
    "Abbreviations": [
        ("CKD", "Chronic kidney disease: kidney damage or reduced kidney function lasting more than 3 months."),
        ("FNRI", "Food and Nutrition Research Institute of the Department of Science and Technology, which runs the National Nutrition Survey."),
        ("GBD", "Global Burden of Disease study, run by the Institute for Health Metrics and Evaluation; it models deaths and illness the same way in every country."),
        ("GDP", "Gross domestic product, the value of everything the country produces in a year."),
        ("HbA1c", "Glycated hemoglobin, a blood test that reflects average blood sugar over about 3 months."),
        ("HDL", "High-density lipoprotein, the \"good\" cholesterol; low levels raise heart risk."),
        ("HMO", "Health maintenance organization, a private prepaid health plan."),
        ("ICD-10", "International Classification of Diseases, 10th revision; the codes used on death certificates and claims."),
        ("IMRT", "Intensity-modulated radiation therapy."),
        ("IDF", "International Diabetes Federation, which publishes the IDF Diabetes Atlas."),
        ("ISN", "International Society of Nephrology, which publishes the Global Kidney Health Atlas."),
        ("BARMM", "Bangsamoro Autonomous Region in Muslim Mindanao."),
        ("NCR", "National Capital Region, or Metro Manila."),
        ("LDL", "Low-density lipoprotein, the cholesterol that builds up in artery walls."),
        ("NCD", "Noncommunicable disease, such as heart disease, cancer, diabetes and chronic kidney disease."),
        ("NCD-RisC", "NCD Risk Factor Collaboration, a worldwide network of health scientists that pools population surveys of blood pressure, diabetes and weight."),
        ("PNHA", "Philippine National Health Accounts, the yearly count of health spending."),
        ("PRDR", "Philippine Renal Disease Registry, the Department of Health's registry of people on dialysis, kept by the National Kidney and Transplant Institute."),
        ("PSA", "Philippine Statistics Authority."),
        ("PSN", "Philippine Society of Nephrology, the professional society of kidney specialists."),
        ("RVS", "Relative value scale; the code PhilHealth uses for procedures."),
        ("WHO", "World Health Organization."),
    ],
    "Terms": [
        ("Age-standardized", "Adjusted to one standard age mix, so a country with more older people does not look sicker only because it is older."),
        ("Contributing cause", "A condition listed on the death certificate that helped cause the death but was not the underlying cause."),
        ("Hemodialysis", "Cleaning the blood with a machine, usually 3 times a week. PhilHealth counts the claims it paid for it, not the patients."),
        ("Ill-defined cause", "A death certified only by symptoms or signs (ICD-10 R00–R99), so the disease behind it is unknown."),
        ("Nephrologist", "A doctor who specializes in kidney disease, dialysis and kidney transplant care; pediatric nephrologists care for children."),
        ("Out-of-pocket spending", "Money families pay at the point of care, not covered by PhilHealth, the government or insurance."),
        ("Per million population (pmp)", "Number of people per 1,000,000 people in the country, used to compare countries of different sizes."),
        ("Impaired fasting glucose", "A borderline fasting blood sugar, 100–125 mg/dL, above normal but below the diabetes range."),
        ("Prevalence", "Share of people who have a condition at one time."),
        ("Provisional", "Early figures that may change when late registrations are added."),
        ("Treated kidney failure", "Kidney failure managed with long-term dialysis or a kidney transplant."),
        ("Uncertainty interval", "The range within which a modeled estimate probably lies."),
        ("Underlying cause of death", "The disease that started the chain of events leading to death; official statistics count each death once, under this cause."),
    ],
}

BOOK = ('<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
        'stroke-linejoin="round" style="flex:none;color:var(--teal);">')


def glossary_html():
    body = "".join(
        f'<h4 class="hs-acc-h">{esc(h)}</h4><dl class="hs-dl">'
        + "".join(f"<dt>{esc(t)}</dt><dd>{esc(dsc)}</dd>" for t, dsc in items) + "</dl>"
        for h, items in GLOSSARY.items())
    return ('<section class="glossary-section"><details class="glossary-acc hs-acc"><summary>'
            + BOOK + '<path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/></svg>'
            '<span>Glossary &amp; abbreviations</span><span class="hs-acc-n">terms used on this page</span></summary>'
            f'<div class="hs-acc-b">{body}</div></details></section>')


def refs_html(d):
    items = "".join(f'<li>{esc(s["label"])}' + (f' <a href="{esc(s["url"])}" rel="noopener" target="_blank">{esc(s["url"])}</a>' if s.get("url") else "") + '</li>'
                    for s in d["sources"].values())
    return ('<section class="ref-section"><details class="ref-acc hs-acc"><summary>'
            + BOOK + '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/></svg>'
            f'<span>References</span><span class="hs-acc-n">{len(d["sources"])} sources</span></summary>'
            f'<ol class="hs-refs">{items}</ol></details></section>')


def rail_js():
    import glob
    c = sorted(glob.glob(str(ROOT / "assets" / "guide-rail.*.js")))
    if len(c) != 1:
        raise SystemExit(f"expected one fingerprinted guide-rail script, found {c}")
    return Path(c[0]).name


def build(d):
    de, ph, rk, ec = d["deaths"], d["philhealth"], d["risk"], d["economics"]
    hd = ph["procedures"][0]
    hd_amount_share = pct(hd["amount"], ph["paid"])
    hd_claim_share = pct(hd["claims"], ph["claims"])
    ckd5 = [r for r in ph["medical"] if r["code"] == "N18.5"][0]
    gu = de["rows"][9]
    glom = de["glomerular"]
    kid_deaths = gu["y2025"] + glom["y2025"]
    kid_share = pct(kid_deaths, de["total_2025"])
    hd_next = sorted(ph["procedures"][1:], key=lambda r: -r["amount"])[0]
    hd_ratio = round(hd["amount"] / hd_next["amount"])
    ht = rk["hypertension"]
    kidney_cluster = pct(de["rows"][4]["y2025"] + de["rows"][5]["y2025"] + gu["y2025"], de["total_2025"])

    # ---- charts
    deaths_chart = bars(
        de["rows"], "y2025", n,
        lambda r: f'{r["rank"]}. {esc(r["cause"])}',
        lambda r: f'{r["p2025"]}% of deaths · ICD-10 {r["icd"]}',
        lambda r: f'{r["cause"]}: {n(r["y2025"])} deaths in 2025 ({r["p2025"]}%), {n(r["y2024"])} in 2024',
        "Top 10 causes of death in the Philippines, 2025")
    deaths_table = table(
        "Top 10 causes of death, Philippines, 2025 (provisional) and 2024",
        ["Rank", "Cause (ICD-10)", "Deaths 2025", "Share 2025", "Deaths 2024"],
        [[r["rank"], f'{esc(r["cause"])} ({r["icd"]})', n(r["y2025"]), f'{r["p2025"]}%', n(r["y2024"])]
         for r in de["rows"]] + [[glom["rank"], f'{esc(glom["cause"])} ({glom["icd"]})', n(glom["y2025"]),
                                  f'{glom["p2025"]}%', n(glom["y2024"])]])

    med_chart = bars(
        ph["medical"], "claims", n,
        lambda r: esc(r["name"]),
        lambda r: f'ICD-10 {r["code"]} · {peso_b(r["amount"])} paid',
        lambda r: f'{r["name"]}: {n(r["claims"])} claims, {peso_b(r["amount"])} paid in 2025',
        "PhilHealth top 10 medical cases by number of claims, 2025")
    proc_chart = bars(
        ph["procedures"], "claims", n,
        lambda r: esc(r["name"]),
        lambda r: f'{"RVS " + r["code"] if r["code"][0].isdigit() else r["code"]} · {peso_b(r["amount"])} paid',
        lambda r: f'{r["name"]}: {n(r["claims"])} claims, {peso_b(r["amount"])} paid in 2025',
        "PhilHealth top 10 procedures and packages by number of claims, 2025")
    money_rows = sorted(ph["procedures"], key=lambda r: -r["amount"])
    money_chart = bars(
        money_rows, "amount", lambda v: f"₱{v / 1e9:,.1f}B",
        lambda r: esc(r["name"]),
        lambda r: f'{n(r["claims"])} claims',
        lambda r: f'{r["name"]}: {peso_b(r["amount"])} for {n(r["claims"])} claims in 2025',
        "Amount PhilHealth paid for its top 10 procedures and packages, 2025")
    ph_table = table(
        "PhilHealth top 10 medical cases and top 10 procedures by number of claims, 2025",
        ["Group", "Case or procedure", "Code", "Claims", "Amount paid"],
        [["Medical case", esc(r["name"]), r["code"], n(r["claims"]), f'₱{n(r["amount"])}'] for r in ph["medical"]] +
        [["Procedure", esc(r["name"]), r["code"], n(r["claims"]), f'₱{n(r["amount"])}'] for r in ph["procedures"]])

    cascade = [("Have high blood pressure", ht["prevalence"], "of adults aged 30–79"),
               ("Know they have it", ht["diagnosed"], "of those with high blood pressure"),
               ("Take treatment", ht["treated"], "of those with high blood pressure"),
               ("Have it under control", ht["controlled"], "of those with high blood pressure")]
    casc_html = "".join(
        f'<div class="hs-casc-step{" is-last" if i == 3 else ""}"><span class="hs-casc-n">{v}%</span>'
        f'<span class="hs-casc-l">{esc(l)}</span><span class="hs-casc-s">{esc(s)}</span>'
        f'<span class="hs-casc-bar"><i style="width:{v}%"></i></span></div>'
        for i, (l, v, s) in enumerate(cascade))

    # ---- diabetes and the kidney (Dec 14 2026): FNRI surveys, NCD-RisC, IDF, PRDR; each figure keeps its own source
    dmd, lp = d["diabetes"], d["lipids"]
    dmr, nns, idf, prdr = rk["diabetes"], dmd["nns2023"], dmd["idf"], dmd["prdr"]
    dm_row = de["rows"][4]
    dm_trend_rows = [dict(r, tag="dm") for r in dmd["trend"]]
    dm_trend_chart = bars(
        dm_trend_rows, "high", lambda v: f"{v}%",
        lambda r: esc(r["year"]),
        lambda r: (f'Borderline (impaired fasting glucose): {r["ifg"]}%' if r["ifg"] is not None else "Borderline: not reported on the same cutoff"),
        lambda r: f'{r["year"]}: {r["high"]}% of adults 20 and older had high fasting blood sugar'
                  + (f', {r["ifg"]}% borderline' if r["ifg"] is not None else ""),
        "Adults aged 20 and older with high fasting blood sugar, Philippines, 1998 to 2023", top=10)
    dm_trend_table = table(
        "Adults aged 20 and older with high fasting blood sugar (126 mg/dL or more) and borderline fasting blood sugar, National Nutrition Surveys",
        ["Survey year", "High fasting blood sugar", "Borderline (100–125 mg/dL)"],
        [[esc(r["year"]), f'{r["high"]}%', (f'{r["ifg"]}%' if r["ifg"] is not None else "not reported")] for r in dmd["trend"]])
    a, o = nns["a2059"], nns["a60"]
    who_rows = [
        {"name": "Ages 20–59, all", "v": a["high"], "s": f'n = {n(a["n"])} · borderline {a["ifg"]}%'},
        {"name": "Ages 20–59, urban", "v": a["urban"], "s": f'rural {a["rural"]}%'},
        {"name": "Ages 20–59, richest fifth", "v": a["richest"], "s": f'poorest fifth {a["poorest"]}%'},
        {"name": "Ages 60 and older, all", "v": o["high"], "s": f'n = {n(o["n"])} · borderline {o["ifg"]}%'},
        {"name": "Ages 60 and older, urban", "v": o["urban"], "s": f'rural {o["rural"]}%'},
        {"name": "Ages 60 and older, richest fifth", "v": o["richest"], "s": f'poorest fifth {o["poorest"]}%'},
    ]
    dm_who_chart = bars(
        [dict(r, tag="dm") for r in who_rows], "v", lambda v: f"{v}%",
        lambda r: esc(r["name"]), lambda r: esc(r["s"]),
        lambda r: f'{r["name"]}: {r["v"]}% had high fasting blood sugar in 2023 ({r["s"]})',
        "High fasting blood sugar by age, place and household wealth, 2023", top=25)
    dm_who_table = table(
        "High fasting blood sugar (126 mg/dL or more), 2023 National Nutrition Survey",
        ["Group", "Ages 20–59", "Ages 60 and older"],
        [["All", f'{a["high"]}% (95% CI {a["ci"]})', f'{o["high"]}% (95% CI {o["ci"]})'],
         ["Men / women", f'{a["men"]}% / {a["women"]}%', "—"],
         ["Urban / rural", f'{a["urban"]}% / {a["rural"]}%', f'{o["urban"]}% / {o["rural"]}%'],
         ["Poorest / richest fifth", f'{a["poorest"]}% / {a["richest"]}%', f'{o["poorest"]}% / {o["richest"]}%'],
         ["Borderline (100–125 mg/dL)", f'{a["ifg"]}%', f'{o["ifg"]}%']])
    dx = round(100 - idf["undiagnosed"], 1)
    dm_casc = [
        (f'{dmr["prev18"]}%', "Have diabetes", f'of adults 18 and older, {dmr["year"]}', "NCD-RisC", dmr["prev18"]),
        (f'{dx}%', "Know they have it", f'of adults 20–79 with diabetes, {idf["year"]}', "IDF Diabetes Atlas", dx),
        (f'{dmr["treated30"]}%', "Take diabetes medicine", f'of adults 30 and older with diabetes, {dmr["year"]}', "NCD-RisC", dmr["treated30"]),
        ("No data", "Have blood sugar under control", "no national survey has measured it", "Gap", 0)]
    dm_casc_html = "".join(
        f'<div class="hs-casc-step{" is-gap" if i == 3 else ""}"><span class="hs-casc-n">{v}</span>'
        f'<span class="hs-casc-l">{esc(l)}</span><span class="hs-casc-s">{esc(s)}</span>'
        f'<span class="hs-casc-who">{esc(w)}</span>'
        f'<span class="hs-casc-bar"><i style="width:{b}%"></i></span></div>'
        for i, (v, l, s, w, b) in enumerate(dm_casc))
    dn10 = round(prdr["dn"] / 10)
    g_dn = story(f"{dn10} in 10",
        f'people in the Philippine Renal Disease Registry have kidney failure from diabetes ({prdr["dn"]}%, as of {prdr["asof"]})',
        picto([(dn10, "on"), (10 - dn10, "")]))
    untr = round(100 - dmr["treated30"], 1)
    untr10 = round(untr / 10)
    g_untr = story(f"About {untr10} in 10",
        f'adults 30 and older with diabetes take no diabetes medicine ({untr}%, NCD-RisC {dmr["year"]})',
        picto([(untr10, "on"), (10 - untr10, "")]))
    dm_pts_up = round(100 * (prdr["pts2024"] - prdr["pts2023"]) / prdr["pts2023"])
    dm_pts_dn = n(int(round(prdr["pts2024"] * prdr["dn"] / 100, -2)))
    hot = dmd["enns2018"]
    dm_hot = ", ".join(hot["highest"][:-1]) + " and " + hot["highest"][-1]

    lp_rows = []
    for key, name, cut in [("tc", "High total cholesterol", "240 mg/dL or more"), ("ldl", "High LDL (low-density lipoprotein) cholesterol", "160 mg/dL or more"),
                           ("tg", "High triglycerides", "200 mg/dL or more"), ("hdl", "Low HDL (high-density lipoprotein) cholesterol", "below 40 mg/dL in men, 50 in women")]:
        A = lp["a2059"]
        sx = f'women {A[key + "_w"]}%, men {A[key + "_m"]}%'
        lp_rows.append({"name": name, "v": A[key], "s": f'{cut} · {sx}', "older": lp["a60"].get(key)})
    lp_chart = bars(
        lp_rows, "v", lambda v: f"{v}%",
        lambda r: esc(r["name"]), lambda r: esc(r["s"]),
        lambda r: f'{r["name"]}: {r["v"]}% of adults 20–59 in 2023' + (f', {r["older"]}% of adults 60 and older' if r["older"] else ""),
        "Abnormal blood fats among adults aged 20 to 59, 2023", top=100)
    lp_table = table(
        "Abnormal blood fats, 2023 National Nutrition Survey, with adults aged 20 and older in 2013 for comparison",
        ["Measure", "Ages 20–59, 2023", "Ages 60+, 2023", "Ages 20+, 2023", "Ages 20+, 2013"],
        [[esc(r["name"]), f'{r["v"]}%', (f'{r["older"]}%' if r["older"] else "—"),
          f'{lp["a20_2023"][k]}%', f'{lp["a20_2013"][k]}%'] for r, k in zip(lp_rows, ["tc", "ldl", "tg", "hdl"])])

    na, ph_hd, hc = d["nns_adults"], d["pids_hd"], d["pids_highcost"]
    A, O = na["a2059"], na["a60"]
    bp_rows = [{"name": f"Ages {a}", "v": v} for a, v in A["bp_age"]] + [{"name": f"Ages {a}", "v": v, "tag": "dm"} for a, v in O["bp_age"]]
    bp_chart = bars(
        bp_rows, "v", lambda v: f"{v}%", lambda r: esc(r["name"]),
        lambda r: "Older persons survey" if r.get("tag") else "Adults survey",
        lambda r: f'{r["name"]}: {r["v"]}% had elevated blood pressure when measured in 2023',
        "Adults with elevated measured blood pressure by age, 2023", top=50)
    bp_table = table(
        "Elevated measured blood pressure, 2023 National Nutrition Survey",
        ["Group", "2023", "2021 (ENNS)"],
        [["Adults 20–59", f'{A["bp"]}% ({A["bp_ci"]})', f'{A["bp_2021"]}%'],
         ["Adults 60 and older", f'{O["bp"]}% ({O["bp_ci"]})', f'{O["bp_2021"]}%']]
        + [[f"Ages {a}", f"{v}%", "—"] for a, v in A["bp_age"] + O["bp_age"]]
        + [["Men 20–59", f'{A["bp_m"]}%', "—"], ["Women 20–59", f'{A["bp_w"]}%', "—"],
           ["Urban / rural 20–59", f'{A["bp_urban"]}% / {A["bp_rural"]}%', "—"],
           ["Poorest / richest fifth 20–59", f'{A["bp_poorest"]}% / {A["bp_richest"]}%', "—"]])
    wt_rows = [
        {"name": "Overweight or obese", "v": A["owob_ap"], "s": f'body mass index 23 or more (Asia-Pacific cutoff) · poorest fifth {A["owob_poorest"]}%, richest {A["owob_richest"]}%', "o": O["owob_ap"]},
        {"name": "Obese, Asia-Pacific cutoff", "v": A["ob_ap"], "s": f'body mass index 25 or more · women {A["ob_ap_w"]}%, men {A["ob_ap_m"]}%', "o": O["ob_ap"]},
        {"name": "Obese, WHO cutoff", "v": A["ob_who"], "s": f'body mass index 30 or more · women {A["ob_who_w"]}%, men {A["ob_who_m"]}%', "o": O["ob_who"]},
        {"name": "Large waist", "v": A["waist"], "s": f'women {A["waist_w"]}%, men {A["waist_m"]}%', "o": O["waist"]},
    ]
    wt_chart = bars(
        wt_rows, "v", lambda v: f"{v}%", lambda r: esc(r["name"]), lambda r: esc(r["s"]),
        lambda r: f'{r["name"]}: {r["v"]}% of adults 20–59, {r["o"]}% of adults 60 and older (2023)',
        "Excess weight among adults aged 20 to 59, 2023", top=100)
    wt_table = table(
        "Excess weight, 2023 National Nutrition Survey",
        ["Measure", "Ages 20–59", "Ages 60+"],
        [[esc(r["name"]), f'{r["v"]}%', f'{r["o"]}%'] for r in wt_rows])
    hd_rate_chart = bars(
        [{"name": a, "v": v, "s": s} for a, v, s in ph_hd["rate"]], "v", lambda v: f"₱{v:,}",
        lambda r: esc(r["name"]), lambda r: esc(r["s"]),
        lambda r: f'{r["name"]}: PhilHealth paid ₱{r["v"]:,} per hemodialysis session',
        "PhilHealth hemodialysis case rate per session")
    pids_paid_dn = round(100 * (ph_hd["paid_before"] - ph_hd["paid_after"]) / ph_hd["paid_before"])

    fin = ec["financing"]
    fin_bar = "".join(f'<span class="hs-fin-seg hs-fin-{i}" style="width:{f["share"]}%" '
                      f'title="{esc(f["name"])}: {f["share"]}%"></span>' for i, f in enumerate(fin))
    fin_leg = "".join(f'<li><span class="hs-sw hs-fin-{i}" aria-hidden="true"></span><b>{f["share"]}%</b> '
                      f'{esc(f["name"])}</li>' for i, f in enumerate(fin))

    cp = d["compare"]
    def group_tag(r):
        """World and regional averages get their own color; elsewhere "region" marks rates well above the national one."""
        return "group" if r["kind"] == "region" else r["kind"]
    def kindrows(rows, key):
        return [dict(r, tag=group_tag(r)) for r in sorted(rows, key=lambda r: -r[key])]
    gbd_prev_chart = bars(
        kindrows(cp["gbd"], "prev"), "prev", lambda v: f"{v}%",
        lambda r: esc(r["name"]), lambda r: f'{r["death"]} CKD deaths per 100,000',
        lambda r: f'{r["name"]}: {r["prev"]}% of adults have CKD; {r["death"]} CKD deaths per 100,000 (2023, age-standardized)',
        "Adults with chronic kidney disease, age-standardized, 2023")
    gbd_death_chart = bars(
        kindrows(cp["gbd"], "death"), "death", lambda v: f"{v}",
        lambda r: esc(r["name"]), lambda r: f'{r["prev"]}% of adults have CKD',
        lambda r: f'{r["name"]}: {r["death"]} CKD deaths per 100,000 adults (2023, age-standardized)',
        "Chronic kidney disease deaths per 100,000 adults, age-standardized, 2023")
    gbd_table = table(
        "Chronic kidney disease in adults aged 20 and older, 2023 (GBD 2023, age-standardized)",
        ["Place", "Adults with CKD", "CKD deaths per 100,000"],
        [[esc(r["name"]), f'{r["prev"]}%', r["death"]] for r in sorted(cp["gbd"], key=lambda r: -r["prev"])])
    isn_chart = bars(
        [dict(r, tag=group_tag(r)) for r in cp["isn"]], "pmp", n,
        lambda r: esc(r["name"]), lambda r: "",
        lambda r: f'{r["name"]}: {n(r["pmp"])} people per million treated for kidney failure',
        "People treated for kidney failure per million population, ISN Global Kidney Health Atlas 2023")
    isn_table = table(
        "Treated kidney failure (dialysis or transplant) per million population, ISN Global Kidney Health Atlas 2023",
        ["Place", "Per million people"], [[esc(r["name"]), n(r["pmp"])] for r in cp["isn"]])
    ph_g, w_g = cp["ph_gbd"], cp["world_gbd"]
    ph_row = [r for r in cp["gbd"] if r["kind"] == "ph"][0]
    w_row = [r for r in cp["gbd"] if r["name"] == "World"][0]
    ph_isn = [r for r in cp["isn"] if r["kind"] == "ph"][0]["pmp"]
    w_isn = [r for r in cp["isn"] if r["name"].startswith("World")][0]["pmp"]
    death_x = round(ph_row["death"] / w_row["death"], 1)
    isn_frac = round(100 * ph_isn / w_isn)

    # ---- picture graphics (rounded from the same numbers as the charts)
    coins_on = round(hd_amount_share / 25)
    g_money = story("₱1 in every ₱4",
        f"that PhilHealth paid in 2025 went to hemodialysis ({hd_amount_share}%)",
        picto([(coins_on, "on"), (4 - coins_on, "")], COIN, "hs-coins"))
    ckd_ph = [r for r in d["compare"]["gbd"] if r["kind"] == "ph"][0]["prev"]
    g_ckd = story(f"{ckd_ph}%",
        "age-standardized CKD prevalence among adults aged 20+ in the Philippines (GBD 2023)",
        picto([(1, "on"), (4, "")]))
    clus7 = round(100 / kidney_cluster)
    g_cluster = story(f"About 1 in {clus7}",
        f"deaths in 2025 was from diabetes, hypertensive disease or kidney and urinary disease ({kidney_cluster}%)",
        picto([(1, "on"), (clus7 - 1, "")]))
    # One in N, the same wording as the cascade note ("about 1 in 6"); the
    # pictogram uses N people so the icons match the headline.
    bp_n = round(100 / ht["controlled"])
    c_ctrl = 1
    c_trt = round(ht["treated"] * bp_n / 100) - c_ctrl
    c_know = round(ht["diagnosed"] * bp_n / 100) - c_ctrl - c_trt
    c_unaware = bp_n - c_ctrl - c_trt - c_know
    def frac(p):
        k = round(p * bp_n / 100)
        g = math.gcd(k, bp_n)
        return "about half" if 2 * k == bp_n else f"about {k // g} in {bp_n // g}"
    bp_text = (f"adults with high blood pressure have it under control ({ht['controlled']:g}%). "
               f"{frac(ht['diagnosed']).capitalize()} know they have it ({ht['diagnosed']:g}%), and "
               f"{frac(ht['treated'])} take treatment ({ht['treated']:g}%)")
    g_bp = story(f"Only about 1 in {bp_n}", bp_text,
        picto([(c_ctrl, "on"), (c_trt, "mid"), (c_know, "lo"), (c_unaware, "")]),
        '<ul class="hs-legend sm"><li><span class="hs-sw k"></span>Controlled</li><li><span class="hs-sw m"></span>Treated, not controlled</li>'
        '<li><span class="hs-sw l"></span>Knows, not treated</li><li><span class="hs-sw o"></span>Does not know</li></ul>',
        aria=f"Only about 1 in {bp_n} {bp_text}")
    tr10 = round(10 * ph_isn / w_isn)
    g_treat = story(f"About {tr10} in 10",
        f"is all the Philippines treats for kidney failure, for every 10 people treated in a typical country ({ph_isn} against a world median of {w_isn} per million, about {isn_frac}%)",
        picto([(tr10, "on"), (10 - tr10, "")]))
    g_die = story(f"{death_x}×",
        f"the world's death rate from chronic kidney disease ({ph_row['death']} against {w_row['death']} per 100,000 adults), or an estimated {n(ph_g["deaths"])} Filipino deaths in 2023",
        '<div class="hs-duo" aria-hidden="true"><span class="w"><i style="height:%.0f%%"></i><em>World</em></span>'
        '<span class="p"><i style="height:100%%"></i><em>Philippines</em></span></div>' % (100 * w_row["death"] / ph_row["death"]))
    fin_r = [round(f["share"]) for f in fin]
    fin_r[0] += 100 - sum(fin_r)
    g_waffle = story(f"{fin_r[1]} of every 100 pesos",
        "spent on health in 2025 came straight from families' pockets",
        waffle([(fin_r[0], "f0"), (fin_r[1], "f1"), (fin_r[2], "f2")]),
        '<ul class="hs-legend sm"><li><span class="hs-sw hs-fin-0"></span>Government and PhilHealth</li>'
        '<li><span class="hs-sw hs-fin-1"></span>Out of pocket</li><li><span class="hs-sw hs-fin-2"></span>Voluntary</li></ul>',
        f"100 squares: {fin_r[0]} government and compulsory, {fin_r[1]} out of pocket, {fin_r[2]} voluntary")

    srcs = "".join((f'<li><a href="{esc(s["url"])}" rel="noopener" target="_blank">{esc(s["label"])}</a></li>' if s.get("url") else f'<li>{esc(s["label"])}</li>')
                   for s in d["sources"].values())

    # ---- nephrologists by region (PSN 2026) against the 2024 census
    wf = d["workforce"]
    wrows = []
    for r in wf["regions"]:
        tot = r["adult"] + r["peds"]
        wrows.append(dict(r, total=tot, pm=round(1e6 * tot / r["pop"], 1)))
    wf_total = wf["totals"]["adult"] + wf["totals"]["peds"]
    wf_unknown = wf["unspecified"]["adult"] + wf["unspecified"]["peds"]
    wf_abroad = wf["abroad"]["adult"] + wf["abroad"]["peds"]
    wf_in_ph = wf_total - wf_abroad
    wf_nat_pm = round(1e6 * wf_in_ph / wf["national_pop"], 1)
    ncr = wrows[0]
    rest_n = sum(r["total"] for r in wrows[1:])
    rest_pop = sum(r["pop"] for r in wrows[1:])
    rest_pm = round(1e6 * rest_n / rest_pop, 1)
    ncr_x = round(ncr["pm"] / rest_pm)
    ncr_share_n = round(100 * ncr["total"] / wf_total)
    ncr_share_pop = round(100 * ncr["pop"] / wf["national_pop"])
    barmm = [r for r in wrows if r["name"].startswith("BARMM")][0]
    peds_none = [r for r in wrows if r["peds"] == 0]
    def short(nm):
        return nm.split(" – ")[-1] if " – " in nm else nm
    def wf_tag(r):
        return "ph" if r is ncr else ("zero" if r["total"] == 0 else None)
    wf_chart = bars(
        [dict(r, tag=wf_tag(r)) for r in sorted(wrows, key=lambda r: -r["pm"])], "pm", lambda v: f"{v:g}",
        lambda r: esc(short(r["name"])),
        lambda r: f'{r["adult"]} adult, {r["peds"]} pediatric · {r["pop"] / 1e6:,.1f} million people',
        lambda r: f'{short(r["name"])}: {r["total"]} nephrologists ({r["adult"]} adult, {r["peds"]} pediatric) for {n(r["pop"])} people, {r["pm"]:g} per million',
        "Nephrologists per million people by region, PSN 2026 and 2024 census")
    wf_table = table(
        "Nephrologists by region (Philippine Society of Nephrology, 2026) and population (2024 Census of Population)",
        ["Region", "Adult", "Pediatric", "Total", "Population, 2024", "Per million people"],
        [[esc(r["name"]), r["adult"], r["peds"], r["total"], n(r["pop"]), f'{r["pm"]:g}'] for r in wrows]
        + [["Abroad", wf["abroad"]["adult"], wf["abroad"]["peds"], wf_abroad, "", ""],
           ["Region not stated", wf["unspecified"]["adult"], wf["unspecified"]["peds"], wf_unknown, "", ""],
           ["<b>Philippines (excluding abroad)</b>", f'<b>{wf["totals"]["adult"] - wf["abroad"]["adult"]}</b>', f'<b>{wf["totals"]["peds"] - wf["abroad"]["peds"]}</b>', f'<b>{n(wf_in_ph)}</b>',
            f'<b>{n(wf["national_pop"])}</b>', f'<b>{wf_nat_pm:g}</b>']])
    g_ncr = story(f"{ncr_x}×",
        f"as many nephrologists per million people in Metro Manila ({ncr['pm']:g}) as in the rest of the country ({rest_pm:g})",
        '<div class="hs-duo" aria-hidden="true"><span class="w"><i style="height:%.0f%%"></i><em>Rest of PH</em></span>'
        '<span class="p"><i style="height:100%%"></i><em>NCR</em></span></div>' % (100 * rest_pm / ncr["pm"]))
    g_share = story(f"1 in {round(wf_total / ncr['total'])}",
        f"nephrologists practice in Metro Manila ({ncr_share_n}%), home to about 1 in {round(100 / ncr_share_pop)} Filipinos ({ncr_share_pop}%)",
        picto([(1, "on"), (round(wf_total / ncr['total']) - 1, "")]))
    neg = wf["negros_note"]


    # ---- children, older adults and nephrologists by region (PSA 2024 household population by age) ----
    ag = d["ages"]
    arows = []
    for r, a in zip(wrows, ag["regions"]):
        assert a["region"] == r["name"]
        arows.append(dict(r, kids=a["age0_14"], kid_sh=round(100 * a["age0_14"] / a["hh"], 1),
                          old_sh=round(100 * a["age60"] / a["hh"], 1), old=a["age60"],
                          ppm=round(1e6 * r["peds"] / a["age0_14"], 1)))
    agn = ag["national"]
    nat_old = round(100 * agn["age60"] / agn["hh"], 1)
    nat_kid = round(100 * agn["age0_14"] / agn["hh"], 1)
    peds_in_ph = wf["totals"]["peds"] - wf["abroad"]["peds"]
    nat_ppm = round(1e6 * peds_in_ph / agn["age0_14"], 1)
    peds_unknown = wf["unspecified"]["peds"]
    ppm_chart = bars(
        [dict(r, tag=("ph" if r is arows[0] else ("zero" if r["peds"] == 0 else None))) for r in sorted(arows, key=lambda r: -r["ppm"])],
        "ppm", lambda v: f"{v:g}", lambda r: esc(short(r["name"])),
        lambda r: f'{r["peds"]} pediatric nephrologists · {r["kids"] / 1e6:,.2f} million children ({r["kid_sh"]:g}%)',
        lambda r: f'{short(r["name"])}: {r["peds"]} pediatric nephrologists for {n(r["kids"])} children aged 0–14, {r["ppm"]:g} per million children',
        "Pediatric nephrologists per million children aged 0 to 14, by region")
    old_chart = bars(
        [dict(r, tag=("region" if r["old_sh"] >= nat_old + 1 else None)) for r in sorted(arows, key=lambda r: -r["old_sh"])],
        "old_sh", lambda v: f"{v:g}%", lambda r: esc(short(r["name"])),
        lambda r: f'{r["pm"]:g} nephrologists per million people',
        lambda r: f'{short(r["name"])}: {r["old_sh"]:g}% of people are 60 or older ({n(r["old"])}); {r["pm"]:g} nephrologists per million',
        "Share of people aged 60 and older, by region, with nephrologists per million", top=14)
    ages_table = table(
        "Children, older adults and nephrologists by region (PSA 2024 household population by age; PSN 2026)",
        ["Region", "Children 0–14", "Share 0–14", "Pediatric nephrologists", "Per million children", "Share 60+", "Nephrologists per million people"],
        [[esc(r["name"]), n(r["kids"]), f'{r["kid_sh"]:g}%', r["peds"], f'{r["ppm"]:g}', f'{r["old_sh"]:g}%', f'{r["pm"]:g}'] for r in arows]
        + [["<b>Philippines</b>", f'<b>{n(agn["age0_14"])}</b>', f'<b>{nat_kid:g}%</b>', f'<b>{peds_in_ph}</b>', f'<b>{nat_ppm:g}</b>', f'<b>{nat_old:g}%</b>', f'<b>{wf_nat_pm:g}</b>']])
    oldest = sorted(arows, key=lambda r: -r["old_sh"])[0]
    youngest = sorted(arows, key=lambda r: -r["kid_sh"])[0]
    ncr_ppm = arows[0]["ppm"]
    rest_kids = sum(r["kids"] for r in arows[1:]); rest_peds = sum(r["peds"] for r in arows[1:])
    rest_ppm = round(1e6 * rest_peds / rest_kids, 1)
    g_peds = story(f"{round(ncr_ppm / rest_ppm)}×",
        f"as many pediatric nephrologists per million children in Metro Manila ({ncr_ppm:g}) as in the rest of the country ({rest_ppm:g})",
        '<div class="hs-duo" aria-hidden="true"><span class="w"><i style="height:%.0f%%"></i><em>Rest of PH</em></span>'
        '<span class="p"><i style="height:100%%"></i><em>NCR</em></span></div>' % (100 * rest_ppm / ncr_ppm))


    # ---- kidney deaths by region (PSA registered deaths 2023, region of usual residence) ----
    rd = d["regional_deaths"]
    rdrows = []
    for r, x in zip(wrows, rd["regions"]):
        assert x["region"] == r["name"]
        rdrows.append(dict(r, gu=x["genitourinary"], gl=x["glomerular"], dm=x["diabetes"], htn=x["hypertensive"], alld=x["all"],
                           gu_r=round(1e5 * x["genitourinary"] / r["pop"], 1), dm_r=round(1e5 * x["diabetes"] / r["pop"], 1),
                           htn_r=round(1e5 * x["hypertensive"] / r["pop"], 1), all_r=round(1e5 * x["all"] / r["pop"]),
                           gu_sh=round(100 * x["genitourinary"] / x["all"], 1)))
    rdn = rd["national"]; rd24 = rd["national_2024"]
    rd_pop = wf["national_pop"]
    rd_nat = round(1e5 * rdn["genitourinary"] / rd_pop, 1)
    rd_nat_dm = round(1e5 * rdn["diabetes"] / rd_pop, 1)
    rd_nat_all = round(1e5 * rdn["all"] / rd_pop)
    rd_sorted = sorted(rdrows, key=lambda r: -r["gu_r"])
    rd_hi = rd_sorted[0]
    rd_barmm = rdrows[-1]
    rd_old_pct = round(100 * rdn["gu_age60plus"] / rdn["genitourinary"])
    rd_chart = bars(
        [dict(r, tag=("low" if r is rd_barmm else ("region" if r["gu_r"] >= rd_nat * 1.2 else None))) for r in rd_sorted],
        "gu_r", lambda v: f"{v:.1f}", lambda r: esc(short(r["name"])),
        lambda r: f'{n(r["gu"])} deaths · {r["gl"]} from glomerular disease · {r["gu_sh"]:g}% of all registered deaths',
        lambda r: f'{short(r["name"])}: {n(r["gu"])} registered deaths from genitourinary diseases in 2023, {r["gu_r"]:g} per 100,000 people; {r["gl"]} from glomerular and tubulo-interstitial disease',
        "Registered deaths from genitourinary diseases (ICD-10 N00 to N98) per 100,000 people, by region, 2023")
    rd_dm_chart = bars(
        [dict(r, tag=("low" if r is rd_barmm else ("dm" if r["dm_r"] >= rd_nat_dm * 1.15 else None))) for r in sorted(rdrows, key=lambda r: -r["dm_r"])],
        "dm_r", lambda v: f"{v:.1f}", lambda r: esc(short(r["name"])),
        lambda r: f'{n(r["dm"])} diabetes deaths · hypertensive diseases {r["htn_r"]:g} per 100,000',
        lambda r: f'{short(r["name"])}: {n(r["dm"])} registered diabetes deaths in 2023, {r["dm_r"]:g} per 100,000; hypertensive diseases {r["htn_r"]:g} per 100,000',
        "Registered deaths from diabetes per 100,000 people, by region, 2023, with hypertensive diseases")
    rd_table = table(
        "Registered deaths by region of usual residence, 2023 (PSA OpenSTAT 0481A1ADEB2); rates per 100,000 against the 2024 census",
        ["Region", "Genitourinary deaths (N00–N98)", "of which glomerular (N00–N15)", "Per 100,000", "Share of all deaths", "Diabetes per 100,000", "Hypertensive per 100,000", "All causes per 100,000"],
        [[esc(r["name"]), n(r["gu"]), n(r["gl"]), f'{r["gu_r"]:g}', f'{r["gu_sh"]:g}%', f'{r["dm_r"]:g}', f'{r["htn_r"]:g}', n(r["all_r"])] for r in rdrows]
        + [["<b>Philippines</b>", f'<b>{n(rdn["genitourinary"])}</b>', f'<b>{n(rdn["glomerular"])}</b>', f'<b>{rd_nat:g}</b>', f'<b>{round(100 * rdn["genitourinary"] / rdn["all"], 1):g}%</b>', f'<b>{rd_nat_dm:g}</b>', f'<b>{round(1e5 * rdn["hypertensive"] / rd_pop, 1):g}</b>', f'<b>{n(rd_nat_all)}</b>']])
    rd_ratio = round(rd_hi["gu_r"] / rd_nat, 1)
    rd_barmm_share = round(100 * rd_barmm["all_r"] / rd_nat_all)

    # ---- heart, stroke, blood pressure and infection deaths by region (same PSA table, 2023) ----
    ci = d["regional_cvd_inf"]
    cin = ci["national"]; ci24 = ci["national_2024"]
    def infx(x):
        return observatory.infections(x)
    cirows = []
    for r, x in zip(rdrows, ci["regions"]):
        assert x["region"] == r["name"]
        rate = lambda k: round(1e5 * k / r["pop"], 1)
        tb = x["tb_resp"] + x["tb_other"]
        cirows.append(dict(r, cv=x["circulatory"], cv_r=rate(x["circulatory"]), cv_sh=round(100 * x["circulatory"] / r["alld"], 1),
                           ihd_r=rate(x["ihd"]), str_r=rate(x["cerebrovascular"]), oh_r=rate(x["other_heart"]), cv_u60=round(100 * x["circulatory_u60"] / x["circulatory"]),
                           inf=infx(x), inf_r=rate(infx(x)), inf_sh=round(100 * infx(x) / r["alld"], 1), pn=x["pneumonia"], pn_r=rate(x["pneumonia"]),
                           tb=tb, tb_r=rate(tb), sep=x["sepsis"], cov=x["covid"], hiv=x["hiv"], inf_u60=round(100 * x["infections_u60"] / infx(x))))
    nr = lambda k: round(1e5 * k / rd_pop, 1)
    cv_nat = nr(cin["circulatory"]); htn_nat = nr(cin["hypertensive"]); ihd_nat = nr(cin["ihd"]); str_nat = nr(cin["cerebrovascular"])
    cv_sh_nat = round(100 * cin["circulatory"] / rdn["all"], 1)
    cv_u60_nat = round(100 * cin["circulatory_u60"] / cin["circulatory"])
    inf_n = infx(cin); inf_nat = nr(inf_n); inf_sh_nat = round(100 * inf_n / rdn["all"], 1)
    tb_n = cin["tb_resp"] + cin["tb_other"]; tb_nat = nr(tb_n); pn_nat = nr(cin["pneumonia"])
    inf_u60_nat = round(100 * cin["infections_u60"] / inf_n)
    inf24 = ci24["infectious"] + ci24["influenza"] + ci24["pneumonia"] + ci24["other_alri"] + ci24["covid"]
    ci_barmm = cirows[-1]
    cv_sorted = sorted(cirows, key=lambda r: -r["cv_r"]); cv_hi = cv_sorted[0]
    cv_chart = bars(
        [dict(r, tag=("low" if r is ci_barmm else ("region" if r["cv_r"] >= cv_nat * 1.15 else None))) for r in cv_sorted],
        "cv_r", lambda v: f"{v:.1f}", lambda r: esc(short(r["name"])),
        lambda r: f'{n(r["cv"])} deaths · ischemic heart {r["ihd_r"]:g} · stroke {r["str_r"]:g}',
        lambda r: f'{short(r["name"])}: {n(r["cv"])} registered deaths from heart and blood vessel diseases in 2023, {r["cv_r"]:g} per 100,000 people ({r["cv_sh"]:g}% of all registered deaths); ischemic heart disease {r["ihd_r"]:g}, stroke {r["str_r"]:g} per 100,000',
        "Registered deaths from diseases of the circulatory system (ICD-10 I00 to I99) per 100,000 people, by region, 2023")
    htn_sorted = sorted(cirows, key=lambda r: -r["htn_r"]); htn_hi = htn_sorted[0]
    htn_chart = bars(
        [dict(r, tag=("low" if r is ci_barmm else ("dm" if r["htn_r"] >= htn_nat * 1.15 else None))) for r in htn_sorted],
        "htn_r", lambda v: f"{v:.1f}", lambda r: esc(short(r["name"])),
        lambda r: f'{n(r["htn"])} deaths · {round(100 * r["htn"] / r["cv"], 1):g}% of the region’s circulatory deaths',
        lambda r: f'{short(r["name"])}: {n(r["htn"])} registered deaths from hypertensive diseases in 2023, {r["htn_r"]:g} per 100,000 people',
        "Registered deaths from hypertensive diseases (ICD-10 I10 to I13) per 100,000 people, by region, 2023")
    cv_table = table(
        "Registered deaths from heart and blood vessel diseases by region of usual residence, 2023 (PSA OpenSTAT 0481A1ADEB2); rates per 100,000 against the 2024 census",
        ["Region", "Circulatory deaths (I00–I99)", "Per 100,000", "Share of all deaths", "Ischemic heart (I20–I25) per 100,000", "Stroke (I60–I69) per 100,000", "Hypertensive (I10–I13) per 100,000", "Other heart (I26–I51) per 100,000", "Under age 60"],
        [[esc(r["name"]), n(r["cv"]), f'{r["cv_r"]:g}', f'{r["cv_sh"]:g}%', f'{r["ihd_r"]:g}', f'{r["str_r"]:g}', f'{r["htn_r"]:g}', f'{r["oh_r"]:g}', f'{r["cv_u60"]}%'] for r in cirows]
        + [["<b>Philippines</b>", f'<b>{n(cin["circulatory"])}</b>', f'<b>{cv_nat:g}</b>', f'<b>{cv_sh_nat:g}%</b>', f'<b>{ihd_nat:g}</b>', f'<b>{str_nat:g}</b>', f'<b>{htn_nat:g}</b>', f'<b>{nr(cin["other_heart"]):g}</b>', f'<b>{cv_u60_nat}%</b>']])
    inf_sorted = sorted(cirows, key=lambda r: -r["inf_r"]); inf_hi = inf_sorted[0]
    inf_chart = bars(
        [dict(r, tag=("low" if r is ci_barmm else ("region" if r["inf_r"] >= inf_nat * 1.15 else None))) for r in inf_sorted],
        "inf_r", lambda v: f"{v:.1f}", lambda r: esc(short(r["name"])),
        lambda r: f'{n(r["inf"])} deaths · pneumonia {r["pn_r"]:g} · {r["inf_sh"]:g}% of all deaths',
        lambda r: f'{short(r["name"])}: {n(r["inf"])} registered deaths from infections in 2023, {r["inf_r"]:g} per 100,000 people; pneumonia {r["pn_r"]:g} per 100,000',
        "Registered deaths from infections (ICD-10 A00 to B99, J09 to J22 and COVID-19) per 100,000 people, by region, 2023")
    tb_sorted = sorted(cirows, key=lambda r: -r["tb_r"])
    tb_chart = bars(
        [dict(r, tag=("low" if r is ci_barmm else ("dm" if r["tb_r"] >= tb_nat * 1.15 else None))) for r in tb_sorted],
        "tb_r", lambda v: f"{v:.1f}", lambda r: esc(short(r["name"])),
        lambda r: f'{n(r["tb"])} tuberculosis deaths · sepsis {n(r["sep"])} · COVID-19 {n(r["cov"])}',
        lambda r: f'{short(r["name"])}: {n(r["tb"])} registered tuberculosis deaths in 2023, {r["tb_r"]:g} per 100,000 people; sepsis {n(r["sep"])}, COVID-19 {n(r["cov"])}',
        "Registered deaths from tuberculosis (ICD-10 A15 to A19) per 100,000 people, by region, 2023")
    inf_table = table(
        "Registered deaths from infections by region of usual residence, 2023 (PSA OpenSTAT 0481A1ADEB2); rates per 100,000 against the 2024 census",
        ["Region", "Infection deaths", "Per 100,000", "Share of all deaths", "Pneumonia (J12–J18)", "Tuberculosis (A15–A19)", "Sepsis (A40–A41)", "COVID-19 (U07)", "HIV (B20–B24)", "Under age 60"],
        [[esc(r["name"]), n(r["inf"]), f'{r["inf_r"]:g}', f'{r["inf_sh"]:g}%', n(r["pn"]), n(r["tb"]), n(r["sep"]), n(r["cov"]), n(r["hiv"]), f'{r["inf_u60"]}%'] for r in cirows]
        + [["<b>Philippines</b>", f'<b>{n(inf_n)}</b>', f'<b>{inf_nat:g}</b>', f'<b>{inf_sh_nat:g}%</b>', f'<b>{n(cin["pneumonia"])}</b>', f'<b>{n(tb_n)}</b>', f'<b>{n(cin["sepsis"])}</b>', f'<b>{n(cin["covid"])}</b>', f'<b>{n(cin["hiv"])}</b>', f'<b>{inf_u60_nat}%</b>']])
    cv_vs_gu = round(cin["circulatory"] / rdn["genitourinary"])

    # ---- new hemodialysis entries by region (DOH registry tables, by date of entry), against the 2024 census
    ner = d["doh_entries"]
    assert ner["hd_region_names"] == [r["name"] for r in wrows]
    nyrs = sorted(ner["hd_region"]); nly = nyrs[-1]
    nerows = []
    for code, r in zip(ner["hd_region_order"], wrows):
        cur = ner["hd_region"][nly][code]
        nerows.append(dict(r, code=code, by={y: ner["hd_region"][y][code][7] for y in nyrs}, e=cur[7],
                           e_pm=round(1e6 * cur[7] / r["pop"]), dn_sh=round(100 * cur[0] / cur[7]), htn_sh=round(100 * cur[1] / cur[7])))
    ne_tot = ner["hd_region"][nly]["Total"]
    ne_pop = wf["national_pop"]
    ne_nat_pm = round(1e6 * ne_tot[7] / ne_pop)
    ne_r_sorted = sorted(nerows, key=lambda r: -r["e_pm"])
    ne_barmm = nerows[-1]
    ner_chart = bars(
        [dict(r, tag=("low" if r is ne_barmm else ("region" if r["e_pm"] >= ne_nat_pm * 1.2 else None))) for r in ne_r_sorted],
        "e_pm", lambda v: f"{v:,}", lambda r: esc(short(r["name"])),
        lambda r: f'{n(r["e"])} entries · diabetic kidney disease {r["dn_sh"]}%',
        lambda r: f'{short(r["name"])}: {n(r["e"])} new hemodialysis patients entered in {nly}, {r["e_pm"]:,} per million people; diabetic nephropathy {r["dn_sh"]}%, hypertensive nephrosclerosis {r["htn_sh"]}%',
        f"New hemodialysis patients entered in the DOH renal registry per million people, by region, {nly}")
    ner_table = table(
        f"New hemodialysis patients by region and year of entry, DOH renal registry tables (primary renal disease by region); {nly} rate against the 2024 census",
        ["Region"] + nyrs + [f"Per million, {nly}", f"Diabetic nephropathy, {nly}", f"Hypertensive nephrosclerosis, {nly}"],
        [[esc(r["name"])] + [n(r["by"][y]) for y in nyrs] + [f'{r["e_pm"]:,}', f'{r["dn_sh"]}%', f'{r["htn_sh"]}%'] for r in nerows]
        + [["<b>Philippines</b>"] + [f'<b>{n(ner["hd_region"][y]["Total"][7])}</b>' for y in nyrs]
           + [f'<b>{ne_nat_pm:,}</b>', f'<b>{round(100 * ne_tot[0] / ne_tot[7])}%</b>', f'<b>{round(100 * ne_tot[1] / ne_tot[7])}%</b>']])
    ne_vi = [r for r in nerows if r["code"] == "VI"][0]
    ne_vi_sh = [f'{100 * ne_vi["by"][y] / ner["hd_region"][y]["Total"][7]:.1f}%' for y in nyrs]
    ne_vi_pop = f'{100 * ne_vi["pop"] / ne_pop:.1f}%'
    ne_vi_txt = (f'<b>Western Visayas.</b> Its share of the country\'s new hemodialysis entries was '
                 + ", ".join(f"{v} in {y}" for v, y in zip(ne_vi_sh, nyrs))
                 + f', against {ne_vi_pop} of the population (2024 census, with Negros Occidental and Bacolod counted in Western Visayas as in these tables). '
                 'So the region looks under-counted in 2022 and close to its population share from 2023 on. The DOH tables give no reason for the 2022 gap.')
    ne_ncr = nerows[0]
    ne_ncr_sh = round(100 * ne_ncr["e"] / ne_tot[7]); ne_ncr_pop = round(100 * ne_ncr["pop"] / ne_pop)
    ne_hi = ne_r_sorted[0]
    ne_dn_hi = sorted(nerows, key=lambda r: -r["dn_sh"])[0]

    # ---- all new dialysis patients by region and age: DOH reply to FOI-REQ-2026-17248 (Dec 17 2026)
    fo = d["doh_foi"]
    assert fo["region_order"] == ner["hd_region_order"]
    fo_years = sorted(fo["years"]); fo_part = fo["partial_year"]
    fo_full = [y for y in fo_years if y != fo_part]; fl = fo_full[-1]
    for y in fo_years:
        tb = fo["years"][y]
        for code in fo["region_order"] + ["Total"]:
            assert sum(tb[code][:10]) == tb[code][10], (y, code)
        assert all(sum(tb[c][j] for c in fo["region_order"]) == tb["Total"][j] for j in range(11)), y
    fo_tot = fo["years"][fl]["Total"]
    fo_nat_pm = round(1e6 * fo_tot[10] / ne_pop)
    forows = []
    for code, r in zip(fo["region_order"], wrows):
        cur = fo["years"][fl][code]
        forows.append(dict(r, code=code, by={y: fo["years"][y][code][10] for y in fo_years}, e=cur[10],
                           e_pm=round(1e6 * cur[10] / r["pop"]), old_sh=round(100 * sum(cur[6:10]) / cur[10]),
                           young_sh=round(100 * sum(cur[0:2]) / cur[10])))
    fo_sorted = sorted(forows, key=lambda r: -r["e_pm"])
    fo_barmm = forows[-1]
    fo_chart = bars(
        [dict(r, tag=("low" if r is fo_barmm else ("region" if r["e_pm"] >= fo_nat_pm * 1.2 else None))) for r in fo_sorted],
        "e_pm", lambda v: f"{v:,}", lambda r: esc(short(r["name"])),
        lambda r: f'{n(r["e"])} new patients · {r["old_sh"]}% aged 61 or older',
        lambda r: f'{short(r["name"])}: {n(r["e"])} new dialysis patients (all types) in {fl}, {r["e_pm"]:,} per million people; {r["old_sh"]}% aged 61 or older, {r["young_sh"]}% aged 20 or younger',
        f"New dialysis patients of all types per million people, by region, {fl}")
    fo_old_nat = round(100 * sum(fo_tot[6:10]) / fo_tot[10]); fo_young_nat = round(100 * sum(fo_tot[0:2]) / fo_tot[10])
    fo_table = table(
        f"New dialysis patients (hemodialysis and peritoneal dialysis together) by region and year, DOH reply to FOI request FOI-REQ-2026-17248; {fo_part} is a partial year; {fl} rate against the 2024 census",
        ["Region"] + fo_full + [f"{fo_part}, partial year", f"Per million, {fl}", f"Aged 61 or older, {fl}", f"Aged 20 or younger, {fl}"],
        [[esc(r["name"])] + [n(r["by"][y]) for y in fo_full] + [n(r["by"][fo_part]), f'{r["e_pm"]:,}', f'{r["old_sh"]}%', f'{r["young_sh"]}%'] for r in forows]
        + [["<b>Philippines</b>"] + [f'<b>{n(fo["years"][y]["Total"][10])}</b>' for y in fo_full]
           + [f'<b>{n(fo["years"][fo_part]["Total"][10])}</b>', f'<b>{fo_nat_pm:,}</b>', f'<b>{fo_old_nat}%</b>', f'<b>{fo_young_nat}%</b>']])
    fo_ncr = forows[0]
    fo_ncr_sh = round(100 * fo_ncr["e"] / fo_tot[10])
    fo_hi = fo_sorted[0]
    fo_old_hi = sorted(forows, key=lambda r: -r["old_sh"])[0]
    fo_cmp = [(y, fo["years"][y]["Total"][10], ner["age"][y]["total"] if y in ner["age"] else None) for y in fo_full]
    fo_cmp_txt = "; ".join(f'{y}: {n(a)} here, {n(b)} in the age table' for y, a, b in fo_cmp if b is not None)
    fo_cmp_max = max(abs(a - b) / b for y, a, b in fo_cmp[:-1] if b is not None)

    # ---- what kind of dialysis centers (Kidney Care Finder, Dec 7 2026) ----
    ct = d["center_types"]
    ct_rows = [{"name": "Hemodialysis centers", "v": ct["hd_total"], "s": f'{n(ct["philhealth_fdc"])} PhilHealth-accredited freestanding clinics + {ct["doh_only"]} more licensed by the DOH + {ct["doh2025_hospital"]} hospital units from the DOH 2025 licensed-hospitals list', "tag": "ph"},
               {"name": "Peritoneal dialysis (PD) providers", "v": ct["pd_contracted"], "s": "contracted for PhilHealth's PD benefit package (Z Benefit)", "tag": "kidney"},
               {"name": "Kidney transplant centers", "v": ct["kt_contracted"], "s": "contracted for PhilHealth's kidney transplant package", "tag": "kidney"}]
    ct_chart = bars(ct_rows, "v", n, lambda r: esc(r["name"]), lambda r: esc(r["s"]),
        lambda r: f'{r["name"]}: {n(r["v"])} ({r["s"]})', "Kidney replacement therapy providers on the Kidney Care Finder, December 2026")
    ct_priv = round(100 * ct["private"] / ct["hd_total"])
    ct_hd_per_pd = round(ct["hd_total"] / ct["pd_contracted"])

    # ---- Dialysis access by province (Kidney Care Finder centers, 2024 census) ----
    pv = d["provinces"]
    prows = [dict(r, pm=round(1e6 * r["centers"] / r["pop"], 1)) for r in pv["rows"]]
    pv_centers = sum(r["centers"] for r in prows)
    pv_nat = round(1e6 * pv_centers / pv["national_pop"], 1)
    pv_asof = datetime.date.fromisoformat(pv["centers_as_of"]).strftime("%B %-d, %Y")
    pv_none = sorted([r for r in prows if r["centers"] == 0], key=lambda r: -r["pop"])
    pv_none_pop = sum(r["pop"] for r in pv_none)
    pv_mm = [r for r in prows if r["name"] == "Metro Manila"][0]
    pv_half = pv_centers / pv["national_pop"] / 2  # compare unrounded rates, so rounding never moves a province across the line
    pv_below = [r for r in prows if 0 < r["centers"] / r["pop"] < pv_half]
    pv_below_pop = sum(r["pop"] for r in pv_below)
    def pname(r):
        return "Special Geographic Area (BARMM)" if r["name"] == "Special Geographic Area" else r["name"]
    def ptip(r):
        return f'{pname(r)}: {r["centers"]} dialysis center{"s" if r["centers"] != 1 else ""} for {n(r["pop"])} people, {r["pm"]:g} per million'
    def psub(r):
        return f'{r["centers"]} center{"s" if r["centers"] != 1 else ""} · {r["pop"] / 1e6:,.2f} million people'
    ranked = sorted(prows, key=lambda r: (-r["pm"], r["name"]))
    pv_top = bars([dict(r, tag="ph" if r is pv_mm else None) for r in ranked[:10]], "pm", lambda v: f"{v:g}",
                  lambda r: esc(pname(r)), psub, ptip, "Ten provinces with the most dialysis centers per million people")
    low = [r for r in ranked if r["centers"] > 0][-10:]
    pv_low = bars([dict(r) for r in low], "pm", lambda v: f"{v:g}", lambda r: esc(pname(r)), psub, ptip,
                  "Ten provinces with the fewest dialysis centers per million people, among those with at least one", top=ranked[0]["pm"])
    pv_table = table(
        "Dialysis centers by province (Kidney Care Finder, December 2026) and population (2024 Census of Population)",
        ["Province", "Dialysis centers", "Population, 2024", "Per million people"],
        [[esc(pname(r)), r["centers"], n(r["pop"]), f'{r["pm"]:g}'] for r in sorted(prows, key=lambda r: r["name"])]
        + [["<b>Philippines</b>", f"<b>{n(pv_centers)}</b>", f'<b>{n(pv["national_pop"])}</b>', f"<b>{pv_nat:g}</b>"]])
    pv_map = provmap.svg(prows, pv_nat)
    pv_key = provmap.legend_html()
    pv_none_list = ", ".join(pname(r) for r in pv_none)
    pv_nat_old = round(1e6 * (pv_centers - pv["doh2025"]) / pv["national_pop"], 1)
    pv_none_old = sum(1 for r in prows if r["centers"] - r["doh2025"] == 0)
    src_popcen_l = src_link(d, "psa_popcen_2024")
    src_dohhosp = src_named(d, "doh_licensed_hospitals_2025", "DOH licensed hospitals, 2025 (eFOI)")
    mtp = [r for r in prows if r["name"] == "Mountain Province"][0]
    src_finder = src_link(d, "rcm_finder_hd").replace(">Source: Renal Care Matters<", ">Source: Kidney Care Finder, December 2026<")
    prov_html = f"""<p class="sub">How many dialysis centers each province has for its people. The {n(pv_centers)} centers are the hemodialysis list in our <a href="/kidney-care/">Kidney Care Finder</a> as of {pv_asof}, the same count the Finder shows: {n(pv["philhealth"])} PhilHealth-accredited freestanding clinics, {n(pv["doh_only"])} other DOH-licensed dialysis facilities and {n(pv["doh2025"])} hospital dialysis units from the DOH 2025 licensed-hospitals list. The population is the 2024 census. Cities are counted in the province around them, and Metro Manila is shown as one area.</p>
    <div class="hs-kpis">
      <div class="hs-kpi"><b>{pv_nat:g}</b><span>dialysis centers per million Filipinos ({n(pv_centers)} centers)</span></div>
      <div class="hs-kpi"><b>{len(pv_none)}</b><span>provinces and areas with no center on the list, home to {pv_none_pop / 1e6:,.1f} million people</span></div>
      <div class="hs-kpi"><b>{round(100 * pv_mm["centers"] / pv_centers)}%</b><span>of all centers are in Metro Manila ({pv_mm["centers"]}), home to {round(100 * pv_mm["pop"] / pv["national_pop"])}% of Filipinos</span></div>
      <div class="hs-kpi"><b>{pv_below_pop / 1e6:,.1f} million</b><span>people live in {len(pv_below)} provinces with fewer than half the national rate ({round(1e6 * pv_half, 1):g} per million)</span></div>
    </div>
    <div class="hs-card hs-mapcard">
      <h3>Dialysis centers per million people, by province</h3>
      <p class="cap">Tap or point at a province for its numbers. Hatched provinces have no center on the list.</p>
      <div class="hs-mapgrid">
        <div class="hs-mapwrap">{pv_map}{pv_key}<p class="cap"><b>No center on the list is not proof of no service.</b> New and hospital units can be missing. Sulu Provincial Hospital, for one, <a href="https://bangsamoro.gov.ph/news/latest-news/sulu-opens-first-hemodialysis-unit-gets-p33-m-medical-aid-5-dialysis-machines-from-barmm/" target="_blank" rel="noopener">inaugurated a dialysis unit in August 2025</a>; we have not confirmed that it takes outpatients. Call the provincial hospital first.</p></div>
        <div class="hs-maplists">
          <h4>None on the list</h4>
          <p class="hs-none">{pv_none_list}</p>
          <h4>Most centers per million</h4>
          {pv_top}
        </div>
      </div>
      <div class="hs-maplists is-low">
        <h4>Fewest centers per million, among provinces with at least one</h4>
        {pv_low}
      </div>
      {pv_table}
      <p class="hs-srcrow">{src_finder} · {src_dohhosp} · {src_popcen_l} · Map: faeldon/philippines-json-maps (PSGC, MIT license)</p>
    </div>
    <div class="hs-card" style="margin-top:16px">
      <h3>What kind of kidney care is on the map</h3>
      <p class="cap">Providers on the Kidney Care Finder, December 2026. Lists overlap: one hospital may appear in more than one row.</p>
      {ct_chart}
      <div class="hs-kpis" style="margin-top:12px">
        <div class="hs-kpi"><b>{ct_priv}%</b><span>of hemodialysis centers are privately owned ({n(ct['private'])} of {n(ct['hd_total'])}); {ct['government']} are government</span></div>
        <div class="hs-kpi"><b>{ct_hd_per_pd} to 1</b><span>hemodialysis centers for every PhilHealth-contracted peritoneal dialysis provider</span></div>
      </div>
      <p class="hs-srcrow">{src_finder} · {src_dohhosp}</p>
      <p class="hs-note">PhilHealth's list covers freestanding clinics only. The {ct['doh2025_hospital']} hospital units come from the DOH list of licensed hospitals as of December 31, 2025 (public eFOI release): hospitals whose license shows a dialysis add-on service or a number of dialysis stations. They are not PhilHealth-accredited freestanding clinics, their licenses ran from January 1 to December 31, 2025, and {pv['doh2025_stations_only']} of them are included only because the list gives a station count without naming a dialysis service ({ct['doh2025_named']} name one), so confirm before visiting. Of the {ct['doh2025_hospital']}, {ct['doh2025_government']} are government hospitals, which is why the government share rose. Peritoneal dialysis is done at home, so its number of providers is small by design; the low count still reflects how few patients start on PD in the Philippines.</p>
    </div>
    <p class="hs-note">Read this as a map of supply, not of need. The list combines {n(pv["philhealth"])} PhilHealth-accredited freestanding dialysis clinics, {n(pv["doh_only"])} dialysis facilities licensed by the Department of Health (DOH) that are not on the PhilHealth list, and, since December 14, 2026, {n(pv["doh2025"])} hospital dialysis units from the DOH list of hospitals licensed for 2025 ({pv["doh2025_stations_only"]} of them listed by station count only, without a named dialysis service; see the card above). Before those hospital units were added the map had {n(pv_centers - pv["doh2025"])} centers, {pv_nat_old:g} per million, and {pv_none_old} provinces and areas with none. A center is counted once whatever its size, so a 40-machine unit and a 5-machine unit weigh the same: the number of machines and of patients per province is not published as open data. Patients also cross provincial lines, especially from island provinces to the nearest city with more units. In small provinces a single center moves the rate a lot (Mountain Province has {mtp["centers"]} centers for about {round(mtp["pop"], -4):,} people).</p>"""

    # ---- causes of kidney failure and kidney deaths (Dec 14 2026): PRDR, GBD Results 2023, WHO GHE 2023
    kc = d["kidney_causes"]
    kc_gt = kc["gbd_total"]
    kc_gbd_rows = [dict(r, p=round(100 * r["n"] / kc_gt, 1)) for r in kc["gbd_deaths"]]
    # Keep the paired percentage bars on the same scale.
    kc_scale = max(50, max(r["v"] for r in kc["prdr"]), max(r["p"] for r in kc_gbd_rows))
    kc_prdr_chart = bars(
        kc["prdr"], "v", lambda v: f"{v:.1f}%",
        lambda r: esc(r["name"]), lambda r: "Share of registered dialysis patients",
        lambda r: f'{r["name"]}: {r["v"]}% of patients in the Philippine Renal Disease Registry (as of March 2025)',
        "Causes of kidney failure among Filipinos on dialysis, Philippine Renal Disease Registry, March 2025", top=kc_scale,
        detail_attrs=lambda r: f' data-precise="{r["v"]:.2f}%"')
    kc_gbd_chart = bars(
        kc_gbd_rows, "p", lambda v: f"{v:.1f}%",
        lambda r: esc(r["name"]),
        lambda r: f'{n(r["n"])} deaths' + (f' (type 2 {n(r["t2"])}, type 1 {n(r["t1"])})' if r.get("t2") else ""),
        lambda r: f'{r["name"]}: {n(r["n"])} of {n(kc_gt)} chronic kidney disease deaths in {kc["gbd_year"]} ({r["p"]}%)',
        f'Chronic kidney disease deaths by underlying cause, Philippines, {kc["gbd_year"]}, GBD estimate', top=kc_scale,
        detail_attrs=lambda r: f' data-count="{r["n"]}"')
    kc_tab = table(
        "Causes of kidney failure on dialysis (registry) and of chronic kidney disease deaths (GBD 2023 estimate), Philippines",
        ["Cause", "Dialysis patients, PRDR March 2025", "CKD deaths, GBD 2023"],
        [["Diabetes", "30.04%", f'{kc_gbd_rows[0]["p"]}% ({n(kc_gbd_rows[0]["n"])})'],
         ["High blood pressure", "33.07%", f'{kc_gbd_rows[1]["p"]}% ({n(kc_gbd_rows[1]["n"])})'],
         ["Glomerulonephritis", "12.20%", f'{kc_gbd_rows[3]["p"]}% ({n(kc_gbd_rows[3]["n"])})'],
         ["Other and unknown", "24.69%", f'{kc_gbd_rows[2]["p"]}% ({n(kc_gbd_rows[2]["n"])})']])
    kc_trend_rows = [{"y": str(y), "v": v, "tag": "ph"} for y, v in kc["who_trend"]]
    kc_trend_chart = bars(
        kc_trend_rows, "v", n,
        lambda r: r["y"], lambda r: ("COVID-19 year" if r["y"] == "2021" else ""),
        lambda r: f'{r["y"]}: {n(r["v"])} deaths from kidney diseases (WHO estimate)',
        "Deaths from kidney diseases in the Philippines, 2000 to 2023, WHO Global Health Estimates")
    kc_trend_table = table(
        "Deaths from kidney diseases, Philippines, WHO Global Health Estimates (all ages, both sexes)",
        ["Year", "Deaths"], [[y, n(v)] for y, v in kc["who_trend"]])
    kc_up = round(kc["who_trend"][-1][1] / kc["who_trend"][0][1], 1)
    kc_dm_x = round(kc["who_dm_ckd"]["2023"] / kc["who_dm_ckd"]["2000"], 1)
    kc_g_dm = story("About half",
        f'Filipino deaths from chronic kidney disease are due to diabetes ({kc_gbd_rows[0]["p"]}%, GBD {kc["gbd_year"]} estimate)',
        picto([(round(kc_gbd_rows[0]["p"] / 10), "on"), (10 - round(kc_gbd_rows[0]["p"] / 10), "")]))
    kc_g_rank = story(f"{kc_up:g}×",
        f'as many Filipinos died of kidney disease in 2023 as in 2000 ({n(kc["who_trend"][0][1])} to {n(kc["who_trend"][-1][1])}, WHO estimate)',
        picto([(1, "lo"), (1, "on")]),
        '<ul class="hs-legend sm"><li><span class="hs-sw l"></span>2000</li><li><span class="hs-sw k"></span>Added by 2023</li></ul>')
    gr_up = round(100 * (prdr["pts2024"] - prdr["pts2023"]) / prdr["pts2023"], 1)
    gr_rows = [{"name": "2023", "v": prdr["pts2023"], "tag": "ph"}, {"name": "2024", "v": prdr["pts2024"], "tag": "ph"}]
    gr_chart = bars(gr_rows, "v", n, lambda r: r["name"], lambda r: "",
        lambda r: f'{r["name"]}: {n(r["v"])} people on dialysis (Philippine Renal Disease Registry, via NKTI)',
        "Filipinos on dialysis, 2023 and 2024")

    # ---- DOH renal registry tables (eFOI release): new patients by date of entry, 2022-2025 (Dec 14 2026)
    ne = d["doh_entries"]
    ne_years = sorted(ne["age"])
    ne_last = ne_years[-1]
    ne_rows = [{"name": y, "v": ne["age"][y]["total"], "hd": ne["age"][y]["hd_total"], "pd": ne["age"][y]["pd_total"], "tag": "ph"} for y in ne_years]
    ne_chart = bars(ne_rows, "v", n, lambda r: r["name"],
        lambda r: f'hemodialysis {n(r["hd"])} · peritoneal dialysis {n(r["pd"])}',
        lambda r: f'{r["name"]}: {n(r["v"])} new dialysis patients entered in the DOH renal registry ({n(r["hd"])} hemodialysis, {n(r["pd"])} peritoneal dialysis), counted by date of entry',
        "New dialysis patients entered in the DOH renal registry each year, by date of entry, 2022 to 2025")
    na_ = ne["age"][ne_last]
    ne_age_rows = [{"name": b, "v": na_["hd"][i] + na_["pd"][i], "hd": na_["hd"][i], "pd": na_["pd"][i]} for i, b in enumerate(ne["age_bands"])]
    ne_age_chart = bars(ne_age_rows, "v", n, lambda r: esc(r["name"]),
        lambda r: f'{(str(round(100 * r["v"] / na_["total"])) + "%") if r["v"] * 200 >= na_["total"] else "under 1%"} · hemodialysis {n(r["hd"])} · peritoneal {n(r["pd"])}',
        lambda r: f'Age {r["name"]}: {n(r["v"])} new dialysis patients entered in {ne_last} ({n(r["hd"])} hemodialysis, {n(r["pd"])} peritoneal dialysis)',
        f"New dialysis patients entered in {ne_last}, by age group")
    ne_table = table(
        "New dialysis patients by age group and year of entry, DOH renal registry tables (age and mode of dialysis), 2022 to 2025",
        ["Age"] + ne_years,
        [[esc(b)] + [n(ne["age"][y]["hd"][i] + ne["age"][y]["pd"][i]) for y in ne_years] for i, b in enumerate(ne["age_bands"])]
        + [["Hemodialysis"] + [n(ne["age"][y]["hd_total"]) for y in ne_years],
           ["Peritoneal dialysis"] + [n(ne["age"][y]["pd_total"]) for y in ne_years],
           ["<b>Total</b>"] + [f'<b>{n(ne["age"][y]["total"])}</b>' for y in ne_years],
           ["Hemodialysis, regional and hepatitis tables"] + [n(ne["hd_region"][y]["Total"][7]) for y in ne_years]])
    def _rec(label, vals, use):
        return [label] + [n(v) for v in vals] + [use]
    ne_rec_rows = [
        _rec("Age and mode of dialysis: all dialysis", [ne["age"][y]["total"] for y in ne_years], "<b>Used</b> for all new dialysis patients, by year and age"),
        _rec("Age and mode of dialysis: hemodialysis only", [ne["age"][y]["hd_total"] for y in ne_years], "Shown in the age table only"),
        _rec("Primary renal disease by region: hemodialysis", [ne["hd_region"][y]["Total"][7] for y in ne_years], "<b>Used</b> for hemodialysis by region and as the hemodialysis total"),
        _rec("Hepatitis B status: hemodialysis", [ne["hbv"][y][1] for y in ne_years], "<b>Used</b> for the hepatitis B share"),
        _rec("Hepatitis C status: hemodialysis", [ne["hcv"][y][1] for y in ne_years], "<b>Used</b> for the hepatitis C share"),
        _rec("Primary renal disease and mode of dialysis", [ne["cause_mode_totals"][y] for y in ne_years], "Not used: lists no peritoneal dialysis, totals match no other table"),
        _rec("Region and age, DOH reply to FOI request (December 2026)", [fo["years"][y]["Total"][10] for y in ne_years], '<b>Used</b> for all new dialysis patients by region (<a href="#new-dialysis-regions">see chart</a>); 2022 to 2024 within 0.1% of the age table; 2025 higher, unexplained by the DOH'),
    ]
    ne_rec = ('<details class="hs-table"><summary>How we handled disagreeing tables</summary><div class="hs-tw"><table>'
              '<caption>Total new patients for the same year in each DOH table (the March 2026 eFOI release, and the December 2026 reply to our FOI request in the last row), and which one this page uses</caption><thead><tr>'
              + "".join(f'<th scope="col">{h}</th>' for h in ["DOH table"] + ne_years + ["On this page"]) + '</tr></thead><tbody>'
              + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in ne_rec_rows) + '</tbody></table></div>'
              '<p class="hs-note">Our rule: when tables disagree, use the table that answers the question directly and agrees with the most other tables, and show the others here. '
              'For all dialysis, only the age table counts both hemodialysis and peritoneal dialysis, and its rows add up to its totals. '
              'For hemodialysis, the regional table and the two hepatitis tables agree (the same totals in 2024 and 2025, within 3 patients in 2022 and 2023), so they outvote the age table’s hemodialysis count, which is lower by 1% to 3%. '
              'The primary renal disease and mode table is left out because it reports no peritoneal dialysis at all and its totals differ from the age table by 13% to 23%, sometimes higher and sometimes lower. '
              'We did not adjust, average or correct any DOH number; every figure on the page is copied from one named table. '
              'The causes of kidney failure in <a href="#causes">Why kidneys fail</a> come from the Philippine Renal Disease Registry as reported by NKTI, not from these tables.</p></details>')
    ne_51_70 = round(100 * (na_["hd"][5] + na_["pd"][5] + na_["hd"][6] + na_["pd"][6]) / na_["total"])
    ne_kids = na_["hd"][0] + na_["pd"][0]
    ne_1120 = na_["hd"][1] + na_["pd"][1]
    ne_pd_sh = {y: round(100 * ne["age"][y]["pd_total"] / ne["age"][y]["total"], 1) for y in ne_years}
    ne_pd_1120 = round(100 * na_["pd"][1] / na_["pd_total"])
    ne_hd_1120 = round(100 * na_["hd"][1] / na_["hd_total"], 1)
    hbv = ne["hbv"][ne_last]; hcv = ne["hcv"][ne_last]
    def _hp(v):
        pos, neg, nd = v; return round(100 * pos / (pos + neg), 1)
    hep_rows = [{"name": y, "v": _hp(ne["hbv_full"][y]), "c": _hp(ne["hcv_full"][y]), "b": ne["hbv_full"][y], "h": ne["hcv_full"][y]} for y in ne_years]
    hep_chart = bars(hep_rows, "v", lambda v: f"{v:.1f}%", lambda r: r["name"],
        lambda r: f'hepatitis B {n(r["b"][0])} of {n(r["b"][0] + r["b"][1])} tested · hepatitis C {r["c"]:.1f}% ({n(r["h"][0])} of {n(r["h"][0] + r["h"][1])})',
        lambda r: f'{r["name"]}: {r["v"]:g}% of new hemodialysis patients tested were hepatitis B surface antigen positive ({n(r["b"][0])} of {n(r["b"][0] + r["b"][1])}); {r["c"]:g}% anti-HCV positive ({n(r["h"][0])} of {n(r["h"][0] + r["h"][1])})',
        "Hepatitis B surface antigen positive among new hemodialysis patients tested, by year of entry", top=5)
    hep_table = table(
        "Hepatitis B and C status of new hemodialysis patients by year of entry, DOH renal registry tables",
        ["Year", "HBsAg positive", "HBsAg negative", "HBsAg not done or no data", "HBsAg positive, % of tested", "Anti-HCV positive", "Anti-HCV negative", "Anti-HCV not done or no data", "Anti-HCV positive, % of tested"],
        [[y] + [n(v) for v in ne["hbv_full"][y]] + [f'{_hp(ne["hbv_full"][y]):g}%'] + [n(v) for v in ne["hcv_full"][y]] + [f'{_hp(ne["hcv_full"][y]):g}%'] for y in ne_years])
    ne_hbv = _hp(ne["hbv_full"][ne_last]); ne_hcv = _hp(ne["hcv_full"][ne_last])
    y24 = "2024"
    oop = d["ncd_oop"]
    oop_rows = [{"name": "Outpatient care for NCDs", "v": oop["outpatient"], "s": "consultations, medicines, laboratory tests"},
                {"name": "Hospital care for NCDs", "v": oop["inpatient"], "s": "confinement, after PhilHealth and other payers"}]
    oop_chart = bars(oop_rows, "v", lambda v: f"{v}%", lambda r: esc(r["name"]), lambda r: esc(r["s"]),
        lambda r: f'{r["name"]}: about {r["v"]}% paid by households from income or savings ({oop["year"]})',
        "Share of noncommunicable disease spending paid by households, 2018", top=100)
    ch = d["children"]
    ch_ip, ch25, ch24, ch22 = ch["ipna"], ch["c2025"], ch["c2024"], ch["registry2022"]
    ch_rows = [{"name": nm, "v": c} for nm, c in ch22["causes"]]
    ch_cause_chart = bars(ch_rows, "v", lambda v: f"{v}", lambda r: esc(r["name"]), lambda r: "",
        lambda r: f'{r["name"]}: {r["v"]} of {ch22["n"]} children, PNSP pediatric CKD registry 2022',
        "Primary cause of chronic kidney disease in children, PNSP registry 2022")
    ch_tx_rows = [{"name": str(y), "v": v} for y, v in ch22["tx_by_year"]]
    ch_tx_chart = bars(ch_tx_rows, "v", n, lambda r: r["name"], lambda r: "",
        lambda r: f'{r["name"]}: {r["v"]} pediatric kidney transplants at the reporting PNSP hospitals',
        "Pediatric kidney transplants per year at the reporting PNSP hospitals, 2012 to 2022")
    ch_tx_table = table("Pediatric kidney transplants per year at the reporting PNSP hospitals (PNSP 2022 renal registry)",
        ["Year", "Transplants"], [[y, v] for y, v in ch22["tx_by_year"]])
    ch_cause_table = table("Primary cause of chronic kidney disease in children, PNSP pediatric CKD registry 2022",
        ["Cause", "Children"], [[esc(nm), c] for nm, c in ch22["causes"]])
    ch_tx_total = sum(v for _, v in ch22["tx_by_year"])
    src_ipna = src_named(d, "ipna_registry_2021", "IPNA Global Registry for KRT in Children, 2021 report")
    src_pnsp25 = src_named(d, "pnsp_census_2025", "PNSP census 2025")
    src_pnsp24 = src_named(d, "pnsp_census_2024", "PNSP census 2024")
    src_pnsp22 = src_named(d, "pnsp_registry_2022", "PNSP renal registry 2022")
    layers_html = layers(hd_amount_share, hd_claim_share, gu["rank"], ph_row, w_row,
                         ncr, barmm, len(pv_none), pv_none_pop, d["checked"])
    layers_css = LAYERS_CSS
    desc = ("Explore Philippine CKD prevalence, dialysis patients by region, kidney deaths, nephrologists and dialysis centers by province. Download tables and cite sources.")

    return TEMPLATE.format(**{**locals(), **{
        "URL": URL, "OG": OG, "checked": d["checked"], "desc_e": esc(desc),
        "hd_claims": n(hd["claims"]), "hd_amount": peso_b(hd["amount"]), "paid": peso_b(ph["paid"]),
        "claims_total": n(ph["claims"]), "benef": f'{ph["beneficiaries"] / 1e6:,.1f} million',
        "ckd5_claims": n(ckd5["claims"]), "ckd5_amount": peso_b(ckd5["amount"]),
        "gu_deaths": n(gu["y2025"]), "gu_pct": gu["p2025"], "glom_deaths": n(glom["y2025"]),
        "kid_deaths": n(kid_deaths), "total_deaths": n(de["total_2025"]),
        "dm_deaths": n(de["rows"][4]["y2025"]), "htn_deaths": n(de["rows"][5]["y2025"]),
        "hd_next_name": esc(hd_next["name"].lower()), "hd_next_amount": peso_b(hd_next["amount"]),
        "dm": rk["diabetes"], "ob": rk["obesity"], "tb": rk["tobacco"], "ncd": rk["ncd_premature"],
        "doc": rk["doctors"], "pc": n(ec["per_capita"]), "pc24": n(ec["per_capita_2024"]),
        "src_deaths": src_link(d, "psa_cod_2025"), "src_ph": src_link(d, "philhealth_snc_2025"),
        "src_who": src_link(d, "who_gho"), "src_pnha": src_link(d, "psa_pnha_2025"),
        "src_gbd": src_link(d, "gbd_ckd_2023"),
        "src_ncdrisc": src_named(d, "ncdrisc_dm_2024", "NCD-RisC, The Lancet 2024"),
        "src_idf": src_named(d, "idf_atlas_2025", "IDF Diabetes Atlas 2025"),
        "src_fnri_ar": src_named(d, "fnri_ar_2023", "FNRI Annual Report 2023"),
        "src_fnri_nns": src_named(d, "fnri_nns_2023", "FNRI 2023 National Nutrition Survey"),
        "src_prdr": src_named(d, "prdr_2025", "Philippine Renal Disease Registry, March 2025"),
        "src_fnri_p1": src_named(d, "fnri_nns_2023_p1", "FNRI 2023 National Nutrition Survey (2024 Summit, Part 1)"),
        "src_pids_hd": src_named(d, "pids_hefp_hd_2026", "PIDS-HEFP, preliminary, December 12, 2026"),
        "src_pids_hc": f'<a href="{esc(d["sources"]["pids_highcost_2026"]["url"])}" rel="noopener" target="_blank">PIDS press release, March 3, 2026</a>',
        "na": na, "A": A, "O": O, "ph_hd": ph_hd, "hc": hc, "pids_paid_dn": pids_paid_dn,
        "bp_chart": bp_chart, "bp_table": bp_table, "wt_chart": wt_chart, "wt_table": wt_table, "hd_rate_chart": hd_rate_chart,
        "dm_rank": dm_row["rank"], "dm_pct": dm_row["p2025"], "idf_people": f'{idf["people"] / 1e6:,.1f} million',
        "lp_n": n(lp["a2059"]["n"]), "fnri23": dmd["trend"][-1]["high"],
        "prdr_pts": n(prdr["pts2024"]), "prdr_pts23": n(prdr["pts2023"]),
        "src_ghe": src_named(d, "who_ghe_2023", "WHO Global Health Estimates 2023"),
        "src_gbdtool": src_named(d, "gbd_results_2023", "IHME GBD Results tool, GBD 2023"),
        "src_pids_oop": src_named(d, "pids_dp_2023_01", "Tolin and Ulep, PIDS DP 2023-01 (2018 NHES)"),
        "kc_gbd_total": n(kc_gt), "ncd_oop": oop, "kc_gbd_1990": n(kc["gbd_total_1990"]), "kc_asr_90": kc["gbd_asr"]["1990"], "kc_asr_10": kc["gbd_asr"]["2010"], "kc_asr_23": kc["gbd_asr"]["2023"],
        "gu_rank_psa": gu["rank"], "kc_who_23": n(kc["who_trend"][-1][1]), "kc_who_00": n(kc["who_trend"][0][1]),
        "kc_dm00": n(kc["who_dm_ckd"]["2000"]), "kc_dm23": n(kc["who_dm_ckd"]["2023"]),
        "kc_gdm": kc_gbd_rows[0], "kc_ghtn": kc_gbd_rows[1],
        "hd_claims_m": f'{hd["claims"] / 1e6:,.1f} million',
        "ch24_aki": n(ch24["aki"]), "ch24_ckd": n(ch24["ckd"]),
        "src_rd23": src_named(d, "psa_deaths_region_2023", "PSA registered deaths by region and cause, 2023"),
        "src_rd24": src_named(d, "psa_deaths_region_2024", "PSA registered deaths, 2024"),
        "rd_gu_s": n(rdn["genitourinary"]), "rd24_gu_s": n(rd24["genitourinary"]), "rd_dm_s": n(rdn["diabetes"]),
        "cv_chart": cv_chart, "htn_chart": htn_chart, "cv_table": cv_table, "inf_chart": inf_chart, "tb_chart": tb_chart, "inf_table": inf_table,
        "cv_n": n(cin["circulatory"]), "cv24_n": n(ci24["circulatory"]), "cv_nat": cv_nat, "cv_sh_nat": cv_sh_nat, "cv_u60_nat": cv_u60_nat,
        "ihd_n": n(cin["ihd"]), "ihd_nat": ihd_nat, "str_n": n(cin["cerebrovascular"]), "str_nat": str_nat, "htn_n": n(cin["hypertensive"]), "htn_nat": htn_nat,
        "htn24_n": n(ci24["hypertensive"]), "cv_hi_name": short(cv_hi["name"]), "cv_hi_r": cv_hi["cv_r"], "htn_hi_name": short(htn_hi["name"]), "htn_hi_r": htn_hi["htn_r"],
        "cv_vs_gu": cv_vs_gu, "inf_n": n(inf_n), "inf24_n": n(inf24), "inf_nat": inf_nat, "inf_sh_nat": inf_sh_nat, "inf_u60_nat": inf_u60_nat,
        "pn_n": n(cin["pneumonia"]), "pn_nat": pn_nat, "tb_n": n(tb_n), "tb_nat": tb_nat, "sep_n": n(cin["sepsis"]), "cov_n": n(cin["covid"]),
        "inf_hi_name": short(inf_hi["name"]), "inf_hi_r": inf_hi["inf_r"], "ci_abroad_cv": cin["abroad"]["circulatory"],
        "src_go": src_named(d, "go_2004", "Go et al., NEJM 2004"), "src_ravani": src_named(d, "ravani_2013", "Ravani et al., JASN 2013"),
        "rd_hi_name": short(rd_hi["name"]), "rd_barmm_all": rd_barmm["all_r"], "rd_unk": rdn["not_stated_region"],
        "src_age": src_named(d, "psa_popcen_2024_age", "PSA 2024 Census, household population by age"),
        "ct": ct, "ct_priv": ct_priv, "ct_hd_per_pd": ct_hd_per_pd, "peds_unknown": peds_unknown, "kids_m": f'{agn["age0_14"] / 1e6:,.1f} million', "old_m": f'{agn["age60"] / 1e6:,.1f} million', "oldest_sh": oldest["old_sh"], "oldest_name": esc(short(oldest["name"])), "youngest_kid": [r for r in arows if r["name"].startswith("BARMM")][0]["kid_sh"],
        "gloss_html": glossary_html(), "refs_html": refs_html(d), "rail_js": rail_js(),
        "src_gbdres": src_link(d, "gbd_kidney_resource").replace(">Source: Duncan, B<", ">Source: Duncan, Thomé &amp; Vos, 2024<"), "src_crvs": src_link(d, "psa_cod_crvs_2025"),
        "src_isn": src_link(d, "isn_gkha_osea_2023").replace(">Source: Francis, A<", ">Source: ISN Global Kidney Health Atlas 2023 (Francis et al., 2024)<"),
        "ph_cases": f'{ph_g["cases"] / 1e6:,.1f} million', "ph_ckd_deaths": n(ph_g["deaths"]),
        "w_cases": f'{w_g["cases"] / 1e6:,.0f} million', "w_deaths": f'{w_g["deaths"] / 1e6:,.2f} million',
        "w_kfrt": f'{w_g["kfrt"] / 1e6:,.1f} million',
        "nat_pop_m": f'{wf["national_pop"] / 1e6:,.1f} million',
        "src_psn": src_link(d, "psn_nephrologists_2026").replace(">Source: Philippine Society of Nephrology<", ">Source: Philippine Society of Nephrology, 2026<"),
        "src_popcen": src_link(d, "psa_popcen_2024"),
        "src_chd12": src_named(d, "doh_chd12_prdr_2024", "DOH-CHD SOCCSKSARGEN, May 6, 2024"),
        "hbv_nd": n(ne["hbv_full"][ne_last][2]), "hcv_nd": n(ne["hcv_full"][ne_last][2]), "og_none": len(pv_none),
        "src_doh_reg": src_named(d, "doh_registry_tables", "DOH renal registry tables, eFOI release (2022 to 2025, by date of entry)"),
        "ne_last_total": n(ne["age"][ne_last]["total"]), "ne_y24_total": n(ne["age"]["2024"]["total"]), "ne_y23_total": n(ne["age"]["2023"]["total"]),
        "ne_y22_total": n(ne["age"]["2022"]["total"]), "ne_y24_hd": n(ne["age"]["2024"]["hd_total"]),
        "ne_y24_reg": n(ne["hd_region"]["2024"]["Total"][7]), "ne_y24_cm": n(ne["cause_mode_totals"]["2024"]),
        "ne_pd_last": ne_pd_sh[ne_last], "ne_pd_y24": ne_pd_sh["2024"],
        "ne_reg_total": n(ne_tot[7]), "ne_hi_name": esc(short(ne_hi["name"])), "ne_dn_hi_name": esc(short(ne_dn_hi["name"])),
        "ne_dn_nat": round(100 * ne_tot[0] / ne_tot[7]),
        "ne_vi_txt": ne_vi_txt, "ne_vi_22": n(ne_vi["by"]["2022"]), "ne_vi_23": n(ne_vi["by"]["2023"]),
        "ne_barmm_23": n(ne_barmm["by"]["2023"]), "ne_barmm_24": n(ne_barmm["by"]["2024"]),
        "src_doh_foi": src_named(d, "doh_foi_2026_17248", "DOH reply to FOI request FOI-REQ-2026-17248, December 17, 2026"),
        "fo_fl": fl, "fo_part": fo_part, "fo_first": fo_years[0], "fo_last_total": n(fo_tot[10]), "fo_part_total": n(fo["years"][fo_part]["Total"][10]),
        "fo_nat_pm_s": f"{fo_nat_pm:,}", "fo_hi_pm": f'{fo_hi["e_pm"]:,}', "fo_hi_name": esc(short(fo_hi["name"])),
        "fo_ncr_sh": fo_ncr_sh, "fo_old_nat": fo_old_nat, "fo_old_hi": fo_old_hi["old_sh"], "fo_old_hi_name": esc(short(fo_old_hi["name"])),
        "fo_cmp_txt": fo_cmp_txt, "fo_cmp_max": f"{100 * fo_cmp_max:.1f}", "fo_barmm_e": n(fo_barmm["e"]),
        "fo_ncr_24_gap": n(fo["years"]["2024"]["NCR"][10] - ner["hd_region"]["2024"]["NCR"][7]),
        "wf_total_s": n(wf_total), "wf_in_ph_s": n(wf_in_ph), "wf_adult": n(wf["totals"]["adult"]), "wf_peds": wf["totals"]["peds"],
        "barmm_pop": f'{barmm["pop"] / 1e6:,.1f} million', "neg_vi": n(neg["to_vi"]), "neg_vii": n(neg["to_vii"]),
        "peds_none_s": or_list(["BARMM" if "BARMM" in r["name"] else short(r["name"]) for r in peds_none]),
        "wf_unknown_pct": round(100 * wf_unknown / wf_total),
    }})


# Hero right panel: "Four Layers of the Observatory" (Dec 14 2026, William's pick from Codex's proposals).
# Four cards start as a stacked deck and slide apart ONCE into one row per level, then stay still.
# transform + opacity only; no canvas, no loop. No-JS, reduced motion, Dim, E-paper, data-motion=off and
# Save-Data all get the finished layout at first paint.
def layers(hd_amt, hd_claims, gu_rank, ph_row, w_row, ncr, barmm, n_none, none_pop, checked):
    rows = [
        ("level-world", "World and Asia", f'{ph_row["prev"]:g}%',
         f'of Filipino adults have chronic kidney disease, against {w_row["prev"]:g}% worldwide', ""),
        ("level-ph", "Philippines", f"{hd_amt:g}%",
         f"of PhilHealth benefit payments went to hemodialysis, from {hd_claims:g}% of all claims",
         f"Kidney failure and other urinary diseases rank #{gu_rank} among registered causes of death (PSA, 2025)"),
        ("level-regions", "Regions", f'{ncr["pm"]:g} <i>vs</i> {barmm["pm"]:g}',
         "nephrologists per million people: Metro Manila against BARMM, where none are listed", ""),
        ("level-provinces", "Provinces", f"{n_none}",
         f"provinces and areas with no dialysis center listed, home to {none_pop / 1e6:,.1f} million people", ""),
    ]
    li = []
    for i, (href, name, big, text, extra) in enumerate(rows):
        x = f'<span class="hs-lyx">{extra}</span>' if extra else ""
        li.append(f'<li class="hs-ly" style="--i:{i}"><a href="#{href}"><span class="hs-lyn" aria-hidden="true">{i + 1}</span>'
                  f'<span class="hs-lyb"><span class="hs-lyt">{name}</span><b class="hs-lyv">{big}</b>'
                  f'<span class="hs-lyd">{text}</span>{x}</span></a></li>')
    return ('    <aside class="hs-layers" id="hs-layers" aria-labelledby="hs-ly-h">\n'
            '      <h2 id="hs-ly-h">Four levels at a glance</h2>\n'
            '      <ol class="hs-lys">\n        ' + "\n        ".join(li) + '\n      </ol>\n'
            f'      <small>Tap a level to jump to it. Figures checked {checked}; 2025 death data are provisional.</small>\n'
            '      <script>' + LAYERS_JS + '</script>\n'
            '    </aside>')


LAYERS_JS = ("(function(){var a=document.getElementById('hs-layers'),d=document.documentElement,"
    "sh=d.getAttribute('data-shade'),c=navigator.connection;"
    "if(!a||!('IntersectionObserver' in window)||sh==='dim'||sh==='epaper'||d.getAttribute('data-motion')==='off'"
    "||(c&&c.saveData)||matchMedia('(prefers-reduced-motion: reduce)').matches)return;"
    "var L=a.querySelectorAll('.hs-ly'),done=0;a.classList.add('ly-pre');"
    "function go(){if(done)return;done=1;io.disconnect();clearTimeout(t);"
    "if(document.hidden){a.classList.remove('ly-pre');return;}"
    "var y0=L[0].offsetTop,h0=L[0].offsetHeight;for(var i=1;i<L.length;i++){L[i].style.setProperty('--dy',(y0-L[i].offsetTop+i*8)+'px');L[i].style.setProperty('--sy',(h0/L[i].offsetHeight).toFixed(3));}"
    "a.classList.add('ly-stack');a.classList.remove('ly-pre');void a.offsetWidth;"
    "requestAnimationFrame(function(){requestAnimationFrame(function(){a.classList.add('ly-open');a.classList.remove('ly-stack');"
    "setTimeout(function(){a.classList.remove('ly-open');for(var j=1;j<L.length;j++){L[j].style.removeProperty('--dy');L[j].style.removeProperty('--sy');}},2200);});});}"
    "var io=new IntersectionObserver(function(e){if(e[0].isIntersecting)setTimeout(go,350);},{threshold:.35});"
    "io.observe(a);var t=setTimeout(function(){if(!done){done=1;io.disconnect();a.classList.remove('ly-pre');}},6000);"
    "document.addEventListener('visibilitychange',function(){if(document.hidden&&!done){done=1;io.disconnect();a.classList.remove('ly-pre');}});"
    "})();")


LAYERS_CSS = """  .hs-layers { position:relative; }
  .hs-layers h2 { font:700 12px/1 Inter, sans-serif; letter-spacing:.14em; text-transform:uppercase; color:#e9d9a6; margin:0 0 12px; }
  .hs-lys { list-style:none; margin:0; padding:0; display:grid; gap:10px; }
  .hs-ly { position:relative; z-index:calc(10 - var(--i)); }
  .hs-ly a { display:grid; grid-template-columns:34px minmax(0,1fr); gap:0 14px; align-items:start; padding:13px 16px 13px 12px; border-radius:14px;
    background:#1a3158; border:1px solid rgba(255,255,255,.2); box-shadow:0 6px 18px rgba(4,12,28,.28); color:#fff; text-decoration:none;
    transition:transform .18s ease, border-color .18s ease; }
  .hs-ly:nth-child(2) a { background:#193760; } .hs-ly:nth-child(3) a { background:#183c5f; } .hs-ly:nth-child(4) a { background:#17435e; }
  .hs-ly a:hover { transform:translateX(4px); border-color:rgba(233,217,166,.7); }
  .hs-ly a:focus-visible { outline:3px solid #e9d9a6; outline-offset:2px; }
  .hs-lyn { display:grid; place-items:center; width:34px; height:34px; border-radius:10px; background:#e9d9a6; color:#132748; font:800 16px/1 Inter, sans-serif; margin-top:2px; }
  .hs-lyb { display:grid; grid-template-columns:auto minmax(0,1fr); gap:2px 12px; align-items:baseline; min-width:0; }
  .hs-lyt { grid-column:1 / -1; font:700 11.5px/1.3 Inter, sans-serif; letter-spacing:.12em; text-transform:uppercase; color:#cfe0f5; }
  .hs-lyv { font:800 26px/1.1 Inter, sans-serif; color:#9edbd5; font-variant-numeric:tabular-nums; white-space:nowrap; }
  .hs-lyv i { font:600 14px/1 Inter, sans-serif; font-style:normal; color:#cfe0f5; margin:0 2px; }
  .hs-lyd { font:500 14.5px/1.4 Manrope, sans-serif; color:rgba(255,255,255,.92); }
  .hs-lyx { grid-column:1 / -1; margin-top:6px; font:600 13px/1.35 Inter, sans-serif; color:#f3dfa2; }
  .hs-lyx::before { content:""; display:inline-block; width:7px; height:7px; border-radius:50%; background:#f3dfa2; margin-right:7px; vertical-align:1px; }
  .hs-layers small { display:block; margin-top:10px; color:rgba(255,255,255,.78); font-size:12.5px; }
  /* one-time entrance: deck -> rows (transform + opacity only) */
  .hs-layers.ly-pre .hs-ly + .hs-ly { opacity:0; }
  .hs-layers.ly-stack .hs-ly { transform:translateY(var(--dy,0)) scale(calc(1 - var(--i) * .035), var(--sy,1)); transform-origin:50% 0; transition:none; }
  .hs-layers.ly-stack .hs-ly + .hs-ly .hs-lyb { opacity:0; }
  .hs-layers.ly-open .hs-ly { transform:none; transform-origin:50% 0; transition:transform 1.05s cubic-bezier(.2,.75,.2,1) calc(var(--i) * 90ms); }
  .hs-layers.ly-open .hs-lyb { transition:opacity .45s ease calc(.45s + var(--i) * 90ms); }
  @media (max-width:520px) { .hs-ly a { padding:12px 13px 12px 10px; gap:0 11px; grid-template-columns:30px minmax(0,1fr); } .hs-lyn { width:30px; height:30px; font-size:15px; } .hs-lyv { font-size:23px; } .hs-lyd { font-size:14px; } }
  /* E-paper: flat outlines, no depth */
  html[data-shade="epaper"] .hs-ly a { background:transparent; box-shadow:none; border:1.5px solid rgba(255,255,255,.9); }
  html[data-shade="epaper"] .hs-ly a:hover { transform:none; }
  @media print { .hs-ly a { background:none !important; border:1px solid #000; box-shadow:none; color:#000; } .hs-lyt, .hs-lyd, .hs-lyx, .hs-lyv, .hs-lyv i, .hs-layers h2, .hs-layers small { color:#000 !important; } .hs-lyn { background:none; border:1px solid #000; color:#000; } .hs-lyx::before { background:#000; } }
"""


TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<!-- rc-theme-boot -->
<!-- /rc-theme-boot -->
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Philippine Kidney Health Statistics | Kidney Health Observatory</title>
<meta name="description" content="{desc_e}">
<link rel="canonical" href="{URL}">
<meta property="og:type" content="website">
<meta property="og:title" content="Philippine Kidney Health Statistics | Kidney Health Observatory">
<meta property="og:description" content="{desc_e}">
<meta property="og:url" content="{URL}">
<meta property="og:image" content="{OG}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Renal Care Matters Kidney Health Observatory, four levels at a glance: 18.5% of Filipino adults have kidney disease (14.2% worldwide); 24.8% of PhilHealth payments go to hemodialysis; 32.4 nephrologists per million in Metro Manila, none listed in BARMM; {og_none} provinces and areas with no dialysis center listed.">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{OG}">
<link rel="icon" type="image/x-icon" href="/brand/care-loop-v2/master/favicon.ico">
<link rel="icon" type="image/svg+xml" href="/brand/care-loop-v2/favicon.svg">
<link rel="apple-touch-icon" sizes="180x180" href="/brand/care-loop-v2/master/rcm-icon-180.png">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preload" as="style" href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&amp;family=Inter:wght@500;600;700;800&amp;display=swap" onload="this.onload=null;this.rel='stylesheet'">
<noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&amp;family=Inter:wght@500;600;700;800&amp;display=swap"></noscript>
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"WebPage","name":"Kidney Health Observatory","url":"{URL}","description":"{desc_e}","publisher":{{"@type":"Organization","name":"Renal Care Matters","url":"https://renalcarematters.com/","logo":"https://renalcarematters.com/brand/care-loop-v2/master/rcm-icon-512.png"}}}}</script>
<style>
  :root {{ --navy:#1F3864; --teal:#1A6B72; --gold:#d4af4f; --bg:#f4f6f9; --card:#fff; --text:#1e2a38; --text-mid:#3d4a5c; --muted:#5b6678; --border:#dde3ec; --soft:#eef2f7;
    --bar:#8a97ab; --bar-k:#1a6b72; --bar-d:#b45309; --bar-r:#7c4dbd; --track:#eef2f7; }}
  html[data-theme="dark"] {{ --bg:#0f1520; --card:#172235; --text:#e6ebf2; --text-mid:#c3cbd8; --muted:#9ba6b8; --border:#2c3a52; --soft:#1d2a40; --teal:#4fb3b8;
    --bar:#6b7a90; --bar-k:#4fb3b8; --bar-d:#f0a24a; --bar-r:#b79cf0; --track:#1d2a40; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; background:var(--bg); color:var(--text); font:400 16px/1.6 Manrope, Inter, system-ui, -apple-system, "Segoe UI", sans-serif; }}
  a {{ color:var(--teal); }}
  .site-header {{ background:#1F3864; padding:0 24px; display:flex; align-items:center; justify-content:center; gap:22px; height:56px; position:sticky; top:0; z-index:100; box-shadow:0 2px 8px rgba(0,0,0,.2); }}
  .site-header .brand, .header-nav a {{ color:rgba(255,255,255,.75); text-decoration:none; font:600 .78rem/1 Inter, system-ui, sans-serif; letter-spacing:.06em; text-transform:uppercase; white-space:nowrap; }}
  .header-nav {{ display:flex; gap:22px; align-items:center; min-width:0; overflow-x:auto; scrollbar-width:none; }}

  /* Hero */
  .hs-hero {{ background:linear-gradient(135deg,#132748 0%,#1F3864 55%,#16525a 100%); color:#fff; padding:44px var(--rc-edge,20px) 40px; }}
  .hs-hero-in {{ display:grid; grid-template-columns:minmax(0,1.25fr) minmax(280px,.85fr); gap:36px; align-items:center; max-width:1180px; }}
  .hs-eyebrow {{ display:inline-block; font:700 11.5px/1 Inter, sans-serif; letter-spacing:.14em; text-transform:uppercase; color:#e9d9a6; border:1px solid rgba(233,217,166,.55); border-radius:999px; padding:7px 12px; margin-bottom:18px; }}
  .hs-hero h1 {{ font:750 clamp(36px,4.68vw,57.6px)/1.08 Manrope, Inter, sans-serif; letter-spacing:-.045em; text-wrap:balance; margin:0 0 14px; color:#fff; }}
  .hs-lead {{ font:400 18px/1.6 Manrope, sans-serif; color:rgba(255,255,255,.86); max-width:620px; margin:0 0 22px; }}
  .hs-jump {{ display:flex; flex-wrap:wrap; gap:8px; margin:14px 0 0; padding:0; list-style:none; }}
  .hs-jump a {{ display:inline-flex; align-items:center; min-height:40px; padding:8px 14px; border-radius:999px; background:rgba(255,255,255,.1); border:1px solid rgba(255,255,255,.22); color:#fff; text-decoration:none; font:600 14px/1 Inter, sans-serif; }}
  .hs-jump a:hover, .hs-jump a:focus-visible {{ background:rgba(255,255,255,.2); outline:none; }}
  .hs-hero h1 em {{ font-style:normal; }}
  /* Appearance button, same markup and look as the other pages; theme.js opens the panel and site-nav.js stacks it with Back to top. */
  .float-controls{{position:fixed;bottom:24px;right:24px;display:flex;flex-direction:column;gap:10px;z-index:9999;}}
  .float-btn{{width:44px;height:44px;border-radius:50%;border:1px solid rgba(31,56,100,.18);background:#fff;color:#1f3864;display:flex;align-items:center;justify-content:center;cursor:pointer;box-shadow:0 6px 20px rgba(15,30,46,.18);transition:transform .2s,box-shadow .2s;position:relative;}}
  .float-btn:hover{{transform:translateY(-2px);box-shadow:0 10px 28px rgba(15,30,46,.24);}}
  .float-btn svg{{width:20px;height:20px;}}
  .float-tooltip{{position:absolute;right:54px;top:50%;transform:translateY(-50%);white-space:nowrap;background:rgba(20,28,42,.92);color:#fff;font:600 12px/1 Inter,system-ui,sans-serif;padding:7px 10px;border-radius:8px;opacity:0;pointer-events:none;transition:opacity .2s;}}
  .float-btn:hover .float-tooltip{{opacity:1;}}
  html[data-theme~="dark"] .float-btn{{background:#1a2535;color:#e2b95f;border-color:rgba(255,255,255,.18);box-shadow:0 6px 20px rgba(0,0,0,.5);}}
  @media print{{.float-controls{{display:none!important;}}}}
{layers_css}
  @media (max-width:860px) {{ .hs-hero-in {{ grid-template-columns:1fr; gap:24px; }} .hs-hero h1 {{ font-size:clamp(28.8px,8.55vw,39.6px); }} }}

  /* Sections */
  .hs-main {{ padding:32px var(--rc-edge,20px) 56px; max-width:calc(1040px + 2 * var(--rc-edge,20px)); }}
  .hs-sec {{ margin:0 0 48px; scroll-margin-top:72px; }}
  .hs-sec > h2 {{ font:800 clamp(26px,1.6vw + 14px,32px)/1.2 Inter, sans-serif; letter-spacing:-.01em; margin:0 0 8px; color:var(--text); }}
  .hs-sec > .sub {{ margin:0 0 18px; color:var(--text-mid); font-size:17px; line-height:1.7; max-width:760px; }}
  .hs-card {{ background:var(--card); border:1px solid var(--border); border-radius:14px; padding:20px 22px; }}
  .hs-card h3 {{ font:800 18px/1.3 Inter, sans-serif; margin:0 0 4px; color:var(--text); }}
  .hs-card .cap {{ margin:0 0 16px; color:var(--muted); font-size:14.5px; }}
  .hs-about-folds {{ display:grid; gap:0; }} .hs-about-folds .hs-how {{ margin:0 0 10px; }} .hs-intro .hs-how {{ margin:0 0 10px; }}
  .hs-about {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr)); gap:16px; margin-top:8px; }}
  .hs-about-c {{ background:var(--card); border:1px solid var(--border); border-radius:14px; padding:16px 20px; }}
  .hs-about-c h3 {{ display:flex; align-items:center; gap:10px; margin:0 0 8px; font:700 17px/1.3 Inter, sans-serif; color:var(--text); }}
  .hs-ab-n {{ flex:none; display:inline-grid; place-items:center; width:28px; height:28px; border-radius:50%; background:var(--bar-k); color:#fff; font:800 14px/1 Inter, sans-serif; }}
  .hs-about-c ul {{ margin:0; padding-left:18px; display:grid; gap:7px; }}
  .hs-about-c li {{ color:var(--text-mid); font-size:15px; line-height:1.55; }}
  .hs-about-c li b {{ color:var(--text); }}
  .hs-lk {{ list-style:none; margin:8px 0 0; padding:0; display:grid; gap:10px; }}
  .hs-lk li {{ display:grid; grid-template-columns:minmax(0,1fr) auto minmax(0,1.25fr); gap:12px; align-items:center; padding:12px 14px; border:1px solid var(--border); border-radius:12px; background:color-mix(in srgb, var(--bar-k) 5%, var(--card)); }}
  .hs-lk-s {{ display:flex; flex-wrap:wrap; align-items:center; gap:6px; }}
  .hs-lk-s i {{ font-style:normal; font:600 13.5px/1.3 Inter, sans-serif; padding:4px 10px; border-radius:999px; border:1px solid var(--bar-k); color:var(--text); background:var(--card); }}
  .hs-lk-s b {{ color:var(--text-mid); font-size:13px; }}
  .hs-lk-a {{ font:800 22px/1 Inter, sans-serif; color:var(--bar-k); }}
  .hs-lk-r {{ color:var(--text-mid); font-size:15px; line-height:1.5; }}
  .hs-lk-r b {{ color:var(--text); }}
  .hs-lk-r a {{ color:var(--teal, #0f766e); font-weight:600; white-space:nowrap; }}
  @media (max-width:980px) {{ .hs-lk li {{ grid-template-columns:1fr; gap:6px; }} .hs-lk-a {{ transform:rotate(90deg); justify-self:start; margin-left:8px; }} }}
  .hs-grid2 {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(min(100%,440px),1fr)); gap:16px; }}
  /* Stat tiles: one style everywhere; rows always fill (4 across on wide screens, 2 across below, an odd last tile spans the row). */
  .hs-kpis {{ display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:14px; margin:0 0 16px; }}
  .hs-kpis > .hs-kpi:last-child:nth-child(odd) {{ grid-column:1 / -1; }}
  @media (min-width:1000px) {{ .hs-kpis:has(> .hs-kpi:nth-child(4)) {{ grid-template-columns:repeat(4,minmax(0,1fr)); }} .hs-kpis:has(> .hs-kpi:nth-child(3):last-child) {{ grid-template-columns:repeat(3,minmax(0,1fr)); }} .hs-kpis:has(> .hs-kpi:nth-child(3)) > .hs-kpi:last-child {{ grid-column:auto; }} }}
  .hs-kpi {{ background:var(--card); border:1px solid var(--border); border-radius:14px; padding:16px 18px; container-type:inline-size; }}
  .hs-kpi b {{ display:block; font:800 clamp(18px,12.5cqi,30px)/1.1 Inter, sans-serif; color:var(--text); font-variant-numeric:tabular-nums; margin-bottom:6px; }}
  .hs-kpi span {{ display:block; color:var(--text-mid); font-size:15px; line-height:1.5; }}
  .hs-note {{ color:var(--muted); font-size:14px; line-height:1.6; margin:12px 0 0; }}
  .hs-src {{ display:inline-block; margin-top:10px; font-size:13.5px; font-weight:600; }}

  /* Bar charts */
  .hs-bars {{ display:grid; gap:6px; }}
  .hs-row {{ display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1.1fr); gap:6px 16px; align-items:center; padding:7px 8px; border-radius:10px; outline:none; }}
  .hs-row:hover, .hs-row:focus-visible {{ background:var(--soft); }}
  .hs-row:focus-visible {{ box-shadow:0 0 0 2px var(--teal); }}
  .hs-lab {{ min-width:0; }}
  .hs-name {{ display:block; font:700 14.5px/1.35 Inter, sans-serif; color:var(--text); }}
  .hs-sub {{ display:block; font-size:12.5px; color:var(--muted); line-height:1.4; }}
  .hs-track {{ display:flex; align-items:center; gap:10px; min-width:0; }}
  .hs-bar {{ display:block; height:14px; border-radius:0 4px 4px 0; background:var(--bar); flex:0 0 auto; width:calc((100% - 92px) * var(--w)); }}
  .hs-row.is-kidney .hs-bar {{ background:var(--bar-k); }}
  .hs-row.is-driver .hs-bar {{ background:var(--bar-d); }}
  .hs-row.is-ph .hs-bar, .hs-sw.k {{ background:var(--bar-k); }}
  .hs-row.is-region .hs-bar, .hs-sw.r {{ background:var(--bar-r); }}
  .hs-row.is-ph .hs-name {{ font-weight:800; }}
  .hs-row.is-zero .hs-bar {{ opacity:0; }}
  .hs-row.is-dm .hs-bar {{ background:var(--bar-d); }}
  .hs-row.is-low .hs-bar {{ opacity:.35; }}
  .hs-row.is-zero .hs-val {{ font-weight:800; }}
  .hs-val {{ font:700 13.5px/1 Inter, sans-serif; color:var(--text); font-variant-numeric:tabular-nums; white-space:nowrap; }}
  .hs-tag {{ display:inline-block; margin-left:8px; padding:2px 7px; border-radius:999px; font:700 10.5px/1.3 Inter, sans-serif; letter-spacing:.04em; text-transform:uppercase; vertical-align:2px; }}
  .hs-tag-k {{ background:color-mix(in srgb, var(--bar-k) 16%, transparent); color:#0e4a50; }}
  .hs-tag-d {{ background:color-mix(in srgb, var(--bar-d) 16%, transparent); color:#7c3a06; }}
  html[data-theme="dark"] .hs-tag-k {{ color:#9edbd5; }}
  html[data-theme="dark"] .hs-tag-d {{ color:#f6c58a; }}
  .hs-legend {{ display:flex; flex-wrap:wrap; gap:6px 18px; margin:0 0 12px; padding:0; list-style:none; font-size:13.5px; color:var(--text-mid); }}
  .hs-legend li {{ display:flex; align-items:center; gap:7px; }}
  .hs-sw {{ display:inline-block; width:14px; height:14px; border-radius:4px; background:var(--bar); }}
  .hs-sw.k {{ background:var(--bar-k); }} .hs-sw.d {{ background:var(--bar-d); }}
  @media (max-width:640px) {{ .hs-row {{ grid-template-columns:1fr; }} .hs-kpis {{ gap:10px; }} .hs-kpi {{ padding:13px 14px; }} .hs-kpi span {{ font-size:13.5px; }} }}
  .hs-tip {{ position:fixed; z-index:9999; max-width:280px; padding:8px 11px; border-radius:10px; background:#0f1724; color:#fff; font:600 13px/1.45 Manrope, Inter, sans-serif; pointer-events:none; box-shadow:0 6px 20px rgba(0,0,0,.25); opacity:0; transition:opacity .12s; }}
  .hs-tip.on {{ opacity:1; }}
  html[data-theme="dark"] .hs-tip {{ background:#e6ebf2; color:#0f1724; }}

  /* Tables */
  .hs-table {{ margin-top:12px; }}
  .hs-table summary {{ cursor:pointer; font:700 14px/1 Inter, sans-serif; color:var(--teal); min-height:40px; display:flex; align-items:center; }}
  .hs-tw {{ overflow-x:auto; }}
  .hs-table table {{ border-collapse:collapse; width:100%; font-size:14px; }}
  .hs-table caption {{ text-align:left; color:var(--muted); font-size:13px; padding:4px 0 8px; }}
  .hs-table th, .hs-table td {{ border-bottom:1px solid var(--border); padding:7px 8px; text-align:left; vertical-align:top; }}
  .hs-table td:nth-child(n+3) {{ font-variant-numeric:tabular-nums; }}

  /* Hypertension cascade */

  .hs-stories {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr)); gap:14px; margin:0 0 16px; }}
  .hs-story {{ margin:0; background:var(--card); border:1px solid var(--border); border-radius:14px; padding:18px 20px; display:grid; gap:14px; align-content:start; }}
  .hs-story figcaption b {{ display:block; font:800 26px/1.15 Inter, sans-serif; color:var(--text); margin-bottom:4px; }}
  .hs-story figcaption span {{ display:block; color:var(--text-mid); font-size:15px; line-height:1.5; }}
  .hs-picto {{ display:flex; flex-wrap:wrap; gap:6px; align-items:flex-end; }}
  .hs-ic {{ display:block; width:26px; height:35px; fill:var(--track); stroke:var(--bar); stroke-width:1.2; }}
  .hs-coins .hs-ic {{ width:44px; height:44px; }}
  .hs-coin text {{ font:800 17px Inter, sans-serif; fill:var(--bar); stroke:none; }}
  .hs-pi.on .hs-ic {{ fill:var(--bar-k); stroke:var(--bar-k); }}
  .hs-pi.on .hs-coin text {{ fill:#fff; }}
  .hs-pi.mid .hs-ic {{ fill:var(--bar-d); stroke:var(--bar-d); }}
  .hs-pi.lo .hs-ic {{ fill:color-mix(in srgb, var(--bar-d) 35%, var(--card)); stroke:var(--bar-d); }}
  .hs-sw.m {{ background:var(--bar-d); }} .hs-sw.l {{ background:color-mix(in srgb, var(--bar-d) 35%, var(--card)); border:1px solid var(--bar-d); }}
  .hs-sw.o {{ background:var(--track); border:1px solid var(--bar); }}
  .hs-legend.sm {{ margin:10px 0 0; font-size:13px; }}
  .hs-waffle {{ display:grid; min-width:200px; grid-template-columns:repeat(10,1fr); gap:3px; width:min(100%,230px); }}
  .hs-waffle i {{ display:block; aspect-ratio:1; border-radius:3px; }}
  .hs-waffle .f0 {{ background:#1a6b72; }} .hs-waffle .f1 {{ background:#b45309; }} .hs-waffle .f2 {{ background:#6b46c1; }}
  html[data-theme="dark"] .hs-waffle .f0 {{ background:#4fb3b8; }} html[data-theme="dark"] .hs-waffle .f1 {{ background:#f0a24a; }} html[data-theme="dark"] .hs-waffle .f2 {{ background:#a78bfa; }}
  .hs-duo {{ display:flex; gap:22px; align-items:flex-end; height:110px; }}
  .hs-duo span {{ display:flex; flex-direction:column; justify-content:flex-end; align-items:center; height:100%; width:70px; gap:6px; }}
  .hs-duo i {{ display:block; width:100%; border-radius:6px 6px 0 0; background:var(--bar-r); }}
  .hs-duo .p i {{ background:var(--bar-k); }}
  .hs-duo em {{ font:600 12.5px/1 Inter, sans-serif; font-style:normal; color:var(--text-mid); }}
  @media (min-width:700px) {{ .hs-story:only-child {{ grid-template-columns:auto 1fr; align-items:center; gap:28px; }} .hs-story:only-child figcaption {{ max-width:60ch; }} }}
  @media (max-width:640px) {{ .hs-story figcaption b {{ font-size:22px; }} .hs-ic {{ width:22px; height:30px; }} }}
  @media print {{ .hs-story {{ break-inside:avoid; }} }}
  .hs-how {{ margin:16px 0; background:var(--card); border:1px solid var(--border); border-left:4px solid var(--bar-k); border-radius:14px; padding:4px 20px; }}
  .hs-how summary {{ cursor:pointer; min-height:44px; display:flex; align-items:center; font:700 16px/1.35 Inter, sans-serif; color:var(--text); }}
  .hs-how[open] {{ padding-bottom:16px; }}
  .hs-how-d {{ border-left-color:var(--bar-d); }}
  .hs-row.is-dm .hs-bar {{ background:var(--bar-d); }}
  .hs-casc-who {{ font:700 11px/1.3 Inter, sans-serif; letter-spacing:.04em; text-transform:uppercase; color:var(--muted); }}
  .hs-casc-step.is-gap {{ background:transparent; border:2px dashed var(--border); }}
  .hs-prelim {{ display:inline-block; vertical-align:middle; margin-left:8px; padding:2px 9px; border-radius:999px; border:1px solid #c27a1a; background:#fff4e2; color:#7a4300; font:700 12px/1.5 Inter, sans-serif; letter-spacing:.04em; text-transform:uppercase; }}
  .hs-prelim-card {{ border-style:dashed; }}
  html[data-theme="dark"] .hs-prelim {{ background:#3a2810; color:#ffd59a; border-color:#b8782a; }}
  .hs-casc-step.is-gap .hs-casc-n {{ font-size:22px; color:var(--text-mid); }}
  .hs-casc-step.is-gap .hs-casc-bar {{ visibility:hidden; }}
  .hs-how p, .hs-how li {{ color:var(--text-mid); font-size:15.5px; line-height:1.6; }}
  .hs-how ul {{ padding-left:20px; margin:8px 0; display:grid; gap:8px; }}
  .hs-srcrow {{ font-size:13.5px !important; }}
  @media print {{ .hs-how {{ display:block; }} }}
  .hs-acc {{ border:1px solid var(--border); border-radius:12px; background:var(--card); overflow:hidden; margin:0 0 12px; }}
  .hs-acc summary {{ cursor:pointer; list-style:none; padding:15px 20px; font:600 15px Inter, sans-serif; color:var(--text); display:flex; align-items:center; gap:10px; min-height:44px; }}
  .hs-acc summary::-webkit-details-marker {{ display:none; }}
  .hs-acc-n {{ margin-left:auto; font-weight:500; font-size:12.5px; color:var(--muted); }}
  .hs-acc-b {{ padding:4px 24px 18px; font-size:14px; line-height:1.65; color:var(--text-mid); }}
  .hs-acc-h {{ font:700 12.5px Inter, sans-serif; letter-spacing:.05em; text-transform:uppercase; color:var(--muted); margin:10px 0 6px; }}
  .hs-dl {{ display:grid; grid-template-columns:max-content 1fr; gap:5px 14px; margin:0 0 12px; }}
  .hs-dl dt {{ font-weight:700; color:var(--text); }} .hs-dl dd {{ margin:0; }}
  .hs-refs {{ margin:0; padding:4px 24px 18px 44px; font-size:14px; line-height:1.7; color:var(--text-mid); display:grid; gap:6px; }}
  .hs-refs a {{ color:var(--teal); word-break:break-word; }}
  @media (max-width:640px) {{ .hs-dl {{ grid-template-columns:1fr; }} .hs-dl dd {{ margin-bottom:6px; }} }}
  .hs-casc {{ display:grid; grid-template-columns:repeat(4,minmax(0,1fr)); gap:12px; }}
  .hs-casc-step {{ background:var(--soft); border-radius:12px; padding:14px; display:flex; flex-direction:column; gap:4px; }}
  .hs-casc-n {{ font:800 30px/1 Inter, sans-serif; color:var(--text); font-variant-numeric:tabular-nums; }}
  .hs-casc-step.is-last .hs-casc-n {{ color:var(--bar-d); }}
  .hs-casc-l {{ font:700 14.5px/1.3 Inter, sans-serif; color:var(--text); }}
  .hs-casc-s {{ font-size:12.5px; color:var(--muted); line-height:1.4; }}
  .hs-casc-bar {{ display:block; height:8px; border-radius:4px; background:var(--card); margin-top:auto; overflow:hidden; }}
  .hs-casc-bar i {{ display:block; height:100%; background:var(--bar-d); border-radius:0 4px 4px 0; }}
  @media (max-width:760px) {{ .hs-casc {{ grid-template-columns:repeat(2,minmax(0,1fr)); }} }}

  /* Financing bar */
  .hs-fin {{ display:flex; height:28px; border-radius:8px; overflow:hidden; gap:2px; background:var(--card); margin:6px 0 12px; }}
  .hs-fin-seg {{ display:block; height:100%; }}
  .hs-fin-0 {{ background:#1a6b72; }} .hs-fin-1 {{ background:#b45309; }} .hs-fin-2 {{ background:#6b46c1; }}
  html[data-theme="dark"] .hs-fin-0 {{ background:#4fb3b8; }} html[data-theme="dark"] .hs-fin-1 {{ background:#f0a24a; }} html[data-theme="dark"] .hs-fin-2 {{ background:#a78bfa; }}
  .hs-finleg {{ list-style:none; margin:0; padding:0; display:grid; gap:8px; font-size:15px; color:var(--text-mid); }}
  .hs-finleg li {{ display:flex; align-items:baseline; gap:8px; }}
  .hs-finleg .hs-sw {{ flex:0 0 14px; transform:translateY(2px); }}
  .hs-finleg b {{ color:var(--text); font-family:Inter, sans-serif; }}

  /* Sources */
  .hs-srcs {{ margin:0; padding-left:20px; display:grid; gap:8px; font-size:15px; color:var(--text-mid); }}
  .hs-fine {{ font-size:14px; color:var(--muted); line-height:1.65; }}
  footer.hs-foot {{ text-align:center; color:var(--muted); font-size:13.5px; padding:26px 16px 40px; border-top:1px solid var(--border); }}
  .hs-level {{ display:flex; align-items:flex-start; gap:14px; margin:48px 0 6px; padding:14px 0 12px; border-top:2px solid var(--navy); scroll-margin-top:80px; }}
  .hs-level:first-child {{ margin-top:8px; }}
  .hs-lnum {{ flex:none; display:grid; place-items:center; width:40px; height:40px; border-radius:12px; background:var(--navy); color:#fff; font:800 19px/1 Inter, sans-serif; }}
  .hs-lt {{ margin:0; font:800 13px/1.2 Inter, sans-serif; letter-spacing:.12em; text-transform:uppercase; color:var(--navy); }}
  .hs-level > div {{ min-width:0; }}
  .hs-ls {{ margin:3px 0 0; color:var(--muted); font-size:14.5px; line-height:1.45; }}
  .hs-toc {{ display:none; }}
  .rcm-pane ol.rcm-toc {{ position:static; width:auto; max-height:none; overflow:visible; opacity:1; visibility:visible; padding:0; }}
  .hs-snum {{ display:inline-block; margin-right:10px; padding:2px 8px; border-radius:8px; background:var(--soft); color:var(--navy); font:800 .62em/1.4 Inter, sans-serif; vertical-align:.18em; font-variant-numeric:tabular-nums; white-space:nowrap; }}
  .hs-level > div {{ flex:1; }}
  .hs-lvtoc {{ display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); column-gap:24px; margin:16px 0 0; padding:0; list-style:none; }}
  .hs-lvtoc li {{ border-top:1px solid var(--border); }}
  .hs-lvtoc a {{ display:flex; align-items:center; gap:10px; height:100%; min-height:48px; padding:8px 4px; color:var(--text); text-decoration:none; font:700 14px/1.4 Manrope,sans-serif; }}
  .hs-lvtoc a::after {{ content:""; flex:none; width:6px; height:6px; margin:0 4px 0 auto; border:solid var(--teal); border-width:1.5px 1.5px 0 0; transform:rotate(45deg); }}
  .hs-lvtoc a:hover,.hs-lvtoc a:focus-visible {{ color:var(--teal); background:var(--card); }}
  .hs-lvtoc a:focus-visible {{ outline:2px solid var(--teal); outline-offset:1px; }}
  .hs-lvtoc .hs-snum {{ background:none; color:var(--teal); font-size:13px; padding:0; margin:0; min-width:2em; }}
  @media (max-width:960px) {{ .hs-lvtoc {{ column-gap:16px; margin-left:-54px; }} }}
  @media (max-width:640px) {{ .hs-lvtoc {{ grid-template-columns:1fr; }} .hs-lvtoc a {{ min-height:44px; }} }}
  @media print {{ .hs-lvtoc {{ display:none; }} }}
  html[data-theme="dark"] .hs-snum {{ color:#b9c9ea; }}
  html[data-theme="dark"] .hs-level {{ border-top-color:#8fa7d6; }}
  html[data-theme="dark"] .hs-lnum {{ background:#2c4677; }}
  html[data-theme="dark"] .hs-lt {{ color:#b9c9ea; }}
  .hs-mapgrid {{ display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1.15fr); gap:26px; align-items:start; margin:6px 0 14px; }}
  .hs-mapwrap {{ min-width:0; }}
  .hs-map {{ display:block; width:100%; max-width:430px; height:auto; margin:0 auto; }}
  .hs-map-g path {{ stroke:var(--card); stroke-width:.7; stroke-linejoin:round; cursor:pointer; }}
  .hs-map-g path:hover, .hs-map-g path.is-hot {{ stroke:var(--text); stroke-width:1.6; }}
  .hs-map .s0 {{ fill:url(#hs-hatch); }} .hs-hb {{ fill:#e7eaef; }} .hs-hl {{ stroke:#97a2b2; stroke-width:1.6; }}
  .hs-map .s1, .hs-mapkey .s1 {{ fill:#d3ecec; background:#d3ecec; }}
  .hs-map .s2, .hs-mapkey .s2 {{ fill:#9fd3d3; background:#9fd3d3; }}
  .hs-map .s3, .hs-mapkey .s3 {{ fill:#5fb0b3; background:#5fb0b3; }}
  .hs-map .s4, .hs-mapkey .s4 {{ fill:#2a7f86; background:#2a7f86; }}
  .hs-map .s5, .hs-mapkey .s5 {{ fill:#0f4f56; background:#0f4f56; }}
  .hs-mapkey .s0 {{ background:repeating-linear-gradient(45deg,#e7eaef 0 3px,#97a2b2 3px 4.5px); }}
  .hs-map-lab path {{ stroke:var(--muted); stroke-width:.8; fill:none; }}
  .hs-map-lab text {{ fill:var(--text-mid); font:700 13px Inter, sans-serif; }}
  .hs-mapkey {{ display:flex; flex-wrap:wrap; justify-content:center; gap:6px 14px; list-style:none; margin:10px 0 0; padding:0; font-size:13px; color:var(--text-mid); }}
  .hs-mapkey li {{ display:inline-flex; align-items:center; gap:6px; }}
  .hs-mapkey i {{ width:16px; height:12px; border-radius:3px; border:1px solid var(--border); }}
  .hs-maplists h4 {{ margin:4px 0 8px; font:700 14px/1.3 Inter, sans-serif; color:var(--text); }}
  .hs-maplists h4 ~ h4 {{ margin-top:22px; }}
  .hs-none {{ margin:0; color:var(--text-mid); font-size:14.5px; line-height:1.6; }}
  html[data-theme="dark"] .hs-hb {{ fill:#1d2a40; }} html[data-theme="dark"] .hs-hl {{ stroke:#5d6d86; }}
  html[data-theme="dark"] .hs-mapkey .s0 {{ background:repeating-linear-gradient(45deg,#1d2a40 0 3px,#5d6d86 3px 4.5px); }}
  html[data-theme="dark"] .hs-map .s1, html[data-theme="dark"] .hs-mapkey .s1 {{ fill:#1f4a52; background:#1f4a52; }}
  html[data-theme="dark"] .hs-map .s2, html[data-theme="dark"] .hs-mapkey .s2 {{ fill:#2b6c74; background:#2b6c74; }}
  html[data-theme="dark"] .hs-map .s3, html[data-theme="dark"] .hs-mapkey .s3 {{ fill:#3b9298; background:#3b9298; }}
  html[data-theme="dark"] .hs-map .s4, html[data-theme="dark"] .hs-mapkey .s4 {{ fill:#6cc0c4; background:#6cc0c4; }}
  html[data-theme="dark"] .hs-map .s5, html[data-theme="dark"] .hs-mapkey .s5 {{ fill:#b5e6e6; background:#b5e6e6; }}
  @media (max-width:860px) {{ .hs-mapgrid {{ grid-template-columns:1fr; }} .hs-map {{ max-width:380px; }} }}
  @media print {{ .site-header, .hs-jump, .hs-tip {{ display:none !important; }} .hs-hero {{ background:none; color:#000; }} .hs-hero h1, .hs-lead {{ color:#000; }} .hs-table[open] summary, .hs-table summary {{ display:none; }} .hs-card, .hs-kpi {{ break-inside:avoid; }} }}
  @media (prefers-reduced-motion:reduce) {{ .hs-tip {{ transition:none; }} }}
</style>
<link rel="stylesheet" href="/assets/title-gradient.css?v=3">
<script defer src="/assets/title-gradient.js?v=3"></script>
<link rel="stylesheet" href="/assets/observatory.css?v=1">
<script defer src="/assets/observatory.js?v=2"></script>
</head>
<body>
<header class="site-header">
  <a href="https://renalcarematters.com" class="brand">EXPLORE</a>
  <nav class="header-nav"><a href="/academy/">ACADEMY</a><a href="/guides/kidney-physiology">PHYSIOLOGY</a><a href="/atlas/">ATLAS</a><a href="/guides/">GUIDES</a><a href="/drugs/">DRUGS</a><a href="/guides/calculators">CALCULATORS</a><a href="/about">ABOUT</a></nav>
</header>

<section class="hs-hero" aria-labelledby="hs-title">
  <div class="hs-hero-in">
    <div>
      <span class="hs-eyebrow">Explore · Kidney Health Observatory</span>
      <h1 id="hs-title">Philippine <em>kidney health statistics</em></h1>
      <p class="hs-lead hero-tagline">The numbers behind kidney care. Compare chronic kidney disease (CKD) prevalence, new dialysis patients, deaths and access to care across the Philippines. Explore regional trends and find dialysis centers by province.</p>
      <ul class="hs-jump" aria-label="Jump to a section">
        <li><a href="#explore-statistics">Search the statistics</a></li>
        <li><a href="#about-data">About the data</a></li>
        <li><a href="#sources">Sources</a></li>
      </ul>
    </div>
{layers_html}
  </div>
</section>

<main id="main" class="hs-main">

  <section class="hs-sec hs-intro" id="about-data" aria-labelledby="h-about">
    <div class="ob-intro">
      <h2 id="h-about">About the Observatory</h2>
      <p>How common is kidney disease in the Philippines, and where can people find care?</p>
      <p>We bring together national surveys, registries, health records and estimates. See <a href="#compare">adult CKD prevalence</a>, <a href="#new-hd-regions">new dialysis patients by region</a> and <a href="#provinces">dialysis centers by province</a>. <a href="#dataset-downloads">Download full tables (CSV)</a> or use Export and cite on a chart.</p>
    </div>
    <div class="hs-about-folds">
      <details class="hs-how">
        <summary>Where the numbers come from</summary>
        <ul>
          <li><b>Official counts:</b> registered deaths and the 2024 census (Philippine Statistics Authority), PhilHealth claims paid, health spending (National Health Accounts).</li>
          <li><b>Registries and rosters:</b> the Philippine Renal Disease Registry and the Philippine Society of Nephrology member list.</li>
          <li><b>Surveys:</b> blood pressure, blood sugar, blood fats and weight measured by the Food and Nutrition Research Institute; household health spending.</li>
          <li><b>Modeled estimates:</b> WHO Global Health Estimates, the Global Burden of Disease study, NCD-RisC and the IDF Diabetes Atlas, which fill gaps and allow fair comparisons between countries.</li>
          <li><b>Our own list:</b> dialysis centers from the Kidney Care Finder, built from PhilHealth and Department of Health facility lists.</li>
        </ul>
      </details>
      <details class="hs-how" id="how-gathered">
        <summary>How the data are collected</summary>
        <ul>
          <li><b>Registered deaths (PSA).</b> Every death certificate filed with a local civil registrar is coded to one underlying cause (ICD-10) and compiled nationally. Recent years are provisional until late registrations are added.</li>
          <li><b>PhilHealth claims.</b> One record for each claim PhilHealth paid in the year. One person can have many claims in a year, so counts are of claims, not of patients.</li>
          <li><b>Philippine Renal Disease Registry.</b> Dialysis units report their patients to the Department of Health registry kept by the National Kidney and Transplant Institute. Only summary figures released to the press are public, so they are marked preliminary.</li>
          <li><b>National Nutrition Survey (FNRI).</b> Trained teams visit a random sample of households, measure weight and blood pressure and draw fasting blood. Results describe the whole population, but one reading on one day is not a diagnosis.</li>
          <li><b>Census (PSA).</b> A count of every person, done in 2024; we use it as the denominator for every rate per million.</li>
          <li><b>Specialist roster (PSN).</b> The society's 2026 member list with each nephrologist's region of practice; members with no region stated are counted nationally only.</li>
          <li><b>Modeled estimates (WHO, GBD, NCD-RisC, IDF).</b> Statistical models that combine death records, surveys and studies from many countries, adjust for gaps and biases, and report a best estimate with an uncertainty range. Age-standardized rates remove the effect of a country's age mix.</li>
          <li><b>Kidney Care Finder.</b> We merge PhilHealth's list of accredited freestanding dialysis clinics with the DOH National Health Facility Registry, remove duplicates and map each center. A center counts once whatever its size.</li>
        </ul>
      </details>
    <details class="hs-how hs-links">
      <summary>How the sources connect</summary>
      <p class="cap">No single source answers a kidney question on its own. Each row shows which sources we put side by side, and what the pairing tells us. Tap a section name to jump to it.</p>
      <ol class="hs-lk">
        <li><span class="hs-lk-s"><i>Census 2024</i><b>+</b><i>PSN roster</i><b>+</b><i>Kidney Care Finder</i></span><span class="hs-lk-a" aria-hidden="true">→</span><span class="hs-lk-r">Specialists and dialysis centers <b>per million people</b>, per million children and by age group, region by region. <a href="#nephrologists">Regions</a> · <a href="#provinces">Provinces</a></span></li>
        <li><span class="hs-lk-s"><i>PSA death certificates</i><b>vs</b><i>WHO and GBD estimates</i></span><span class="hs-lk-a" aria-hidden="true">→</span><span class="hs-lk-r">A check on each other: the gap between counted and modeled kidney deaths shows <b>how much is under-counted</b>. <a href="#how-counted">Why the counts differ</a></span></li>
        <li><span class="hs-lk-s"><i>Renal Disease Registry</i><b>+</b><i>PhilHealth claims</i></span><span class="hs-lk-a" aria-hidden="true">→</span><span class="hs-lk-r">People on dialysis beside the claims PhilHealth paid: <b>how big dialysis is, and how fast it grows</b>. <a href="#dialysis">Dialysis growth</a></span></li>
        <li><span class="hs-lk-s"><i>Nutrition surveys (FNRI)</i><b>+</b><i>NCD-RisC and IDF</i><b>→</b><i>Registry causes</i></span><span class="hs-lk-a" aria-hidden="true">→</span><span class="hs-lk-r">The road to kidney failure: <b>how many have high blood sugar or blood pressure, how few are treated</b>, and how many end up on dialysis because of it. <a href="#diabetes">Diabetes</a> · <a href="#risk">Risk factors</a></span></li>
        <li><span class="hs-lk-s"><i>Health Accounts</i><b>+</b><i>PhilHealth claims</i><b>+</b><i>PIDS studies</i></span><span class="hs-lk-a" aria-hidden="true">→</span><span class="hs-lk-r">Who pays: <b>the national bill, the share for dialysis, and what families still pay</b> themselves. <a href="#economics">Health economics</a></span></li>
        <li><span class="hs-lk-s"><i>GBD and ISN atlas</i></span><span class="hs-lk-a" aria-hidden="true">→</span><span class="hs-lk-r">The same yardstick for every country, so the Philippines can be <b>compared fairly with Asia and the world</b>. <a href="#compare">World and Asia</a></span></li>
      </ol>
    </details>
    <details class="hs-how" id="how-interpreted">
      <summary>How we interpret the numbers</summary>
      <ul>
        <li><b>Rates before counts.</b> A region with more people will have more of everything, so we divide by the 2024 census and show rates per million people, per million children or per 100,000. Counts appear beside them for scale.</li>
        <li><b>Like with like.</b> Countries are compared only on age-standardized rates from one source (GBD or the ISN atlas), never by mixing a Philippine count with another country's estimate.</li>
        <li><b>Estimates keep their uncertainty.</b> Modeled figures are best estimates within a range; we round them and avoid ranking places whose ranges overlap closely.</li>
        <li><b>When two sources disagree, we show both</b> and explain the reason (who is counted, how the cause is coded, which year) instead of picking the one that tells a better story.</li>
        <li><b>Supply is not need.</b> Centers and specialists per million show what exists, not how many people need care; a low rate may mean patients travel or go untreated.</li>
        <li><b>Links, not proof.</b> Two numbers moving together (for example, diabetes and dialysis) suggest a link; we say "linked to" or "feeds into," not "caused," unless a study measured it.</li>
        <li><b>Plain words and pictures.</b> Each section opens with the main finding in one sentence, then a picture (people or coins out of 10), then key figures, then the full chart with a table and source. Kidney items are teal and their main risks orange on every chart.</li>
        <li><b>Status is labeled.</b> Provisional official figures, preliminary findings and our own derived numbers (such as rates per million people) are named as such in the text.</li>
        <li><b>Four levels,</b> from the world down to provinces, so each number sits beside its closest comparison.</li>
        <li><b>Every figure carries its source and year</b> under its chart, with the full citation in References.</li>
        <li><b>Each chart has a table</b> ("Show as a table"), and rates use the latest official population.</li>
        <li><b>Early figures are marked <span class="hs-prelim">Preliminary</span></b> and kept apart from final ones.</li>
      </ul>
    </details>
    <details class="hs-how">
        <summary>How to read the charts</summary>
        <ul>
          <li><b>Counts and estimates differ.</b> A registered death count and a modeled estimate for the same year will not match; where sources disagree we show both and explain why.</li>
          <li><b>Kidney deaths are under-counted</b> on death certificates, because kidney failure is often written as a contributing cause.</li>
          <li><b>Some data do not exist yet in open form:</b> dialysis patients and machines by province, and blood sugar control. We say so rather than guess.</li>
          <li><b>We recheck sources</b> when new releases come out; the date checked is at the foot of the page.</li>
        </ul>
    </details>
    </div>
  </section>


  <div class="hs-level" id="level-world"><span class="hs-lnum" aria-hidden="true">1</span><div><p class="hs-lt">World and Asia</p><p class="hs-ls">How the Philippines compares with its neighbors and the world</p></div></div>

  <section class="hs-sec" id="compare" aria-labelledby="h-cmp">
    <h2 id="h-cmp">CKD prevalence in the Philippines, Asia and worldwide</h2>
    <p class="sub">The Global Burden of Disease (GBD) study models chronic kidney disease (CKD) the same way in every country, so its figures can be set side by side. Filipino adults have CKD about as often as their neighbors in Southeast Asia, but die of it more often, and far fewer reach dialysis or a transplant.</p>
    <div class="hs-stories">{g_die}{g_treat}</div>
    <div class="hs-kpis">
      <div class="hs-kpi"><b>{ph_cases}</b><span>Filipino adults estimated to have CKD in 2023 (age-standardized prevalence {ph_row[prev]}% vs {w_row[prev]}% worldwide)</span></div>
      <div class="hs-kpi"><b>{w_cases}</b><span>adults with CKD worldwide; {w_deaths} CKD deaths in 2023, the 9th leading cause of death; {w_kfrt} people on dialysis or with a transplant</span></div>
    </div>
    <ul class="hs-legend"><li><span class="hs-sw k"></span>Philippines</li><li><span class="hs-sw w"></span>World and regions</li><li><span class="hs-sw"></span>Other countries</li></ul>
    <div class="hs-grid2">
      <div class="hs-card">
        <h3>How common is CKD?</h3>
        <p class="cap">Adults aged 20 and older with CKD, age-standardized, 2023</p>
        {gbd_prev_chart}
      </div>
      <div class="hs-card">
        <h3>How many die of it?</h3>
        <p class="cap">CKD deaths per 100,000 adults, age-standardized, 2023</p>
        {gbd_death_chart}
      </div>
    </div>
    <div class="hs-card" style="margin-top:16px">
      {gbd_table}
      {src_gbd}
    </div>
    <div class="hs-card" style="margin-top:16px">
      <h3>Who gets treated for kidney failure?</h3>
      <p class="cap">People on dialysis or living with a kidney transplant, per million population (ISN Global Kidney Health Atlas 2023, Oceania and South East Asia)</p>
      {isn_chart}
      {isn_table}
      {src_isn}
    </div>
    <details class="hs-how" id="how-counted">
      <summary>How kidney deaths are counted, and why the numbers differ</summary>
      <p><b>Two different counts.</b> The Philippine Statistics Authority (PSA) counts each death once, under the underlying cause written on the death certificate. The GBD study starts from those same certificates and then rebuilds the kidney count, which is why it estimates {ph_ckd_deaths} CKD deaths in 2023, while the PSA lists {kid_deaths} deaths from kidney and other urinary diseases in 2025.</p>
      <ul>
        <li><b>Diabetes and high blood pressure.</b> When diabetes or hypertension led to kidney failure, ICD-10 rules usually make the underlying cause diabetic kidney disease (E11.2) or hypertensive kidney disease (I12). The PSA files these under "diabetes" and "hypertensive diseases"; the GBD counts them as CKD deaths. The rules are the same in every country, so this is a difference in grouping, not a Philippine error.</li>
        <li><b>Vague causes.</b> Some deaths are certified only as hypertension, heart failure or anemia. The GBD reassigns a share of these to CKD; worldwide, about a third of its CKD deaths in 2020 came from such reassignment. Countries where many deaths are certified as hypertension gain more.</li>
        <li><b>Quality of the death records.</b> About 88 to 89% of Philippine deaths are registered and 3 to 4% are coded to ill-defined causes. The PSA itself names handwritten certificates and doctors not trained in cause-of-death certification as weaknesses.</li>
        <li><b>Access to dialysis.</b> Where dialysis is widely available, people with kidney failure live for years and many later die of heart disease, which is what the certificate records. With few Filipinos treated, more die of kidney failure itself, and earlier. This is the likeliest reason the Philippine rate is high, though the GBD range around {ph_row[death]} is wide (48.0 to 69.5 per 100,000).</li>
      </ul>
      <p><b>Bottom line.</b> The Philippines is not over-reporting kidney deaths. Death certificates here, as in most countries, probably under-count them, because CKD is more often written as a contributing cause than as the underlying one. Counts of every death that mentions CKD anywhere on the certificate, and outcome data from the Philippine Renal Disease Registry, would settle the question; neither is published yet.</p>
      <p class="hs-srcrow">{src_gbdres} · {src_crvs}</p>
    </details>
    <p class="hs-note">GBD figures are modeled estimates with uncertainty ranges, age-standardized so that countries with older or younger populations can be compared; they will not match the Philippine Statistics Authority's registered death counts in <a href="#deaths">Deaths: the kidney toll</a>. A low number treated for kidney failure means, in the main, that many Filipinos with kidney failure never start dialysis or are not counted, not that kidney failure is rare. The atlas figures come from national registries and surveys reported to the International Society of Nephrology (ISN), and the world value is the median across countries.</p>
  </section>

  <div class="hs-level" id="level-ph"><span class="hs-lnum" aria-hidden="true">2</span><div><p class="hs-lt">Philippines</p><p class="hs-ls">Explore national figures on kidney disease, treatment and the cost of care.</p></div></div>

  <section class="hs-sec" id="kidney" aria-labelledby="h-kidney">
    <h2 id="h-kidney">Kidney disease at a glance</h2>
    <p class="hs-note"><a href="/guides/ckd-statistics-philippines">How many Filipinos have CKD?</a> Read the patient guide to understand why national estimates, new dialysis patients and paid claims differ.</p>
    <p class="sub">Dialysis is the single largest item PhilHealth pays for. Kidney failure sits in the top 10 causes of death, and the two conditions that cause most kidney failure, diabetes and high blood pressure, sit at numbers 5 and 6.</p>
    <div class="hs-stories">{g_money}{g_ckd}</div>
    <div class="hs-kpis">
      <div class="hs-kpi"><b>{hd_claims}</b><span>hemodialysis claims paid by PhilHealth in 2025, worth {hd_amount}</span></div>
      <div class="hs-kpi"><b>{hd_ratio}×</b><span>more money than the next-largest procedure ({hd_next_name}, {hd_next_amount})</span></div>
      <div class="hs-kpi"><b>{kid_deaths}</b><span>deaths from kidney and other urinary diseases in 2025 ({kid_share}% of {total_deaths} deaths)</span></div>
      <div class="hs-kpi"><b>{dm_deaths}</b><span>deaths from diabetes, plus {htn_deaths} from hypertensive diseases, the main causes of kidney failure</span></div>
    </div>
    <p class="hs-note">The kidney death count adds two Philippine Statistics Authority (PSA) groups: "other diseases of the genitourinary system" (ICD-10 N17–N98, rank 10, {gu_deaths} deaths), which holds acute and chronic kidney failure (N17–N19) along with other urinary and genital diseases, and "glomerular and renal tubulo-interstitial diseases" (N00–N15, rank 31, {glom_deaths} deaths). Many people with kidney failure are recorded under diabetes or hypertension instead, so the true kidney toll is larger. Chronic kidney disease stage 5 was also PhilHealth's 10th most common medical case ({ckd5_claims} claims, {ckd5_amount}).</p>
  </section>

  <section class="hs-sec" id="diabetes" aria-labelledby="h-dm">
    <h2 id="h-dm">Diabetes and the kidney</h2>
    <p class="sub">Diabetes is the cause of kidney failure in about 3 of every 10 Filipinos on dialysis. Blood sugar tests in national surveys have more than doubled the share of adults with high readings since 1998, and most adults with diabetes are not on treatment.</p>
    <div class="hs-stories">{g_dn}{g_untr}</div>
    <div class="hs-kpis">
      <div class="hs-kpi"><b>{dm[prev18]}%</b><span>of adults 18 and older have diabetes ({dm[year]}, age-standardized); {dm[prev30]}% of those 30 and older</span></div>
      <div class="hs-kpi"><b>{idf[undiagnosed]}%</b><span>of the {idf_people} adults aged 20–79 with diabetes do not know they have it ({idf[year]} estimate)</span></div>
      <div class="hs-kpi"><b>#{dm_rank}</b><span>cause of death in 2025: {dm_deaths} deaths from diabetes ({dm_pct}% of all deaths)</span></div>
      <div class="hs-kpi"><b>{prdr_pts}</b><span>Filipinos on dialysis in 2024, up {dm_pts_up}% from {prdr_pts23} in 2023; about {dm_pts_dn} of them have diabetic kidney disease</span></div>
    </div>
    <div class="hs-card">
      <h3>High blood sugar is rising</h3>
      <p class="cap">Adults aged 20 and older with a fasting blood sugar of 126 mg/dL or more on the survey day, National Nutrition Surveys, 1998 to 2023. Hover or tap a row for the borderline share.</p>
      {dm_trend_chart}
      {dm_trend_table}
      <p class="hs-srcrow">{src_fnri_ar} · {src_fnri_nns}</p>
    </div>
    <div class="hs-card" style="margin-top:16px">
      <h3>Who has high blood sugar, 2023</h3>
      <p class="cap">Share with a fasting blood sugar of 126 mg/dL or more, by age, place and household wealth</p>
      {dm_who_chart}
      {dm_who_table}
      {src_fnri_nns}
      <p class="hs-note">High readings rise with age and with household wealth: 1 in 6 adults aged 60 and older, and more in cities. Another {nns[a2059][ifg]}% of adults aged 20–59 and {nns[a60][ifg]}% of those 60 and older had borderline readings (100–125 mg/dL), the group in which prevention works best.</p>
    </div>
    <div class="hs-card" style="margin-top:16px">
      <h3>Diabetes: the care gap</h3>
      <p class="cap">Each step comes from a different source and age group, so read it as a sketch, not one cohort followed through care</p>
      <div class="hs-casc">{dm_casc_html}</div>
      <p class="hs-note">The "know they have it" step is the share the International Diabetes Federation (IDF) does not count as undiagnosed. No Philippine survey has published how many people with diabetes reach their blood sugar target (glycated hemoglobin, HbA1c), so the last and most important step for the kidney is still unknown.</p>
      <p class="hs-srcrow">{src_ncdrisc} · {src_idf}</p>
    </div>
    <details class="hs-how hs-how-d" id="dm-numbers">
      <summary>Why the diabetes numbers differ: {dm[prev18]}%, {fnri23}% or {idf[agestd]}%?</summary>
      <ul>
        <li><b>{dm[prev18]}%, NCD Risk Factor Collaboration (NCD-RisC), {dm[year]}.</b> Adults 18 and older, age-standardized. Counts a fasting glucose of 7.0 mmol/L (126 mg/dL) or more, an HbA1c of 6.5% or more, or taking diabetes medicine, so people whose sugar is controlled on treatment are included.</li>
        <li><b>{fnri23}%, Food and Nutrition Research Institute (FNRI), 2023.</b> Adults 20 and older with a single fasting blood sugar of 126 mg/dL or more on the survey day. One reading is not a diagnosis, and it is not age-standardized.</li>
        <li><b>{idf[agestd]}%, IDF Diabetes Atlas, {idf[year]}.</b> Adults 20–79, age-standardized, modeled from older Philippine surveys, so it does not yet reflect the rise seen in 2018–19 and 2023.</li>
      </ul>
      <p><b>Bottom line.</b> All three agree on the direction: diabetes is common, growing and undertreated. Use NCD-RisC to compare countries, FNRI to follow the Philippine trend, and IDF for counts of people and costs.</p>
    </details>
    <p class="hs-note">Where it is highest: the 2018–19 Expanded National Nutrition Survey covered {dmd[enns2018][areas]} provinces and highly urbanized cities; {dmd[enns2018][areas_5to10]} of them had diabetes in 5.0–9.9% of adults, and the highest rates were in {dm_hot}. FNRI has not published the value for each province, so these are not mapped here. The registry shares (diabetic nephropathy {prdr[dn]}%, hypertensive nephrosclerosis {prdr[htn]}%, chronic glomerulonephritis {prdr[cgn]}%) describe patients reported to the Philippine Renal Disease Registry as of {prdr[asof]}. {src_prdr}</p>
  </section>

  <section class="hs-sec" id="risk" aria-labelledby="h-risk">
    <h2 id="h-risk">High blood pressure and other risk factors</h2>
    <p class="sub">High blood pressure is the other main road to kidney failure, and weight, smoking and blood fats add to the damage. WHO estimates show how many Filipino adults have high blood pressure and how few have it under control; the 2023 National Nutrition Survey measured their blood pressure, weight and blood fats.</p>
    <div class="hs-stories">{g_bp}</div>
    <div class="hs-card">
      <h3>High blood pressure: the care gap</h3>
      <p class="cap">Adults aged 30–79, Philippines, {ht[year]} (WHO / NCD Risk Factor Collaboration estimates)</p>
      <div class="hs-casc">{casc_html}</div>
      <p class="hs-note">About 1 in 3 adults has high blood pressure, and only about 1 in 6 of them has it controlled. In the Healthy Hearts Philippines pilot in Iloilo, 80% of enrolled patients reached control, so the gap can close in primary care.</p>
    </div>
    <div class="hs-card" style="margin-top:16px">
      <h3>Blood fats, 2023</h3>
      <p class="cap">Adults aged 20–59 with abnormal fasting blood fats, 2023 National Nutrition Survey (n = {lp_n}). Hover or tap a row for the share among adults 60 and older.</p>
      {lp_chart}
      {lp_table}
      {src_fnri_nns}
      <p class="hs-note">More than half of adults have low HDL ("good") cholesterol, and about 1 in 5 have high triglycerides, the pattern that travels with excess weight, diabetes and insulin resistance. Among adults 20 and older, high total cholesterol ({lp[a20_2023][tc]}%), high LDL ({lp[a20_2023][ldl]}%) and low HDL ({lp[a20_2023][hdl]}%) were all lower in 2023 than in 2013 ({lp[a20_2013][tc]}%, {lp[a20_2013][ldl]}% and {lp[a20_2013][hdl]}%), while high triglycerides were unchanged.</p>
    </div>
    <div class="hs-card" style="margin-top:16px">
      <h3>Blood pressure measured in 2023</h3>
      <p class="cap">Share with elevated blood pressure at the survey visit, {na[def_bp]}. Adults 20–59: {A[bp]}%; adults 60 and older: {O[bp]}%. 2023 National Nutrition Survey.</p>
      {bp_chart}
      {bp_table}
      <p class="hs-note">One reading on one day overstates true hypertension in some people and misses it in those already treated to normal, so these survey shares are lower than the WHO estimate above, which counts anyone with high blood pressure or on treatment. Both point the same way: the share rises steeply after 40, which is when screening for kidney damage matters most.</p>
    </div>
    <div class="hs-card" style="margin-top:16px">
      <h3>Weight, 2023</h3>
      <p class="cap">Adults aged 20–59, 2023 National Nutrition Survey. Hover or tap a row for adults 60 and older.</p>
      {wt_chart}
      {wt_table}
      {src_fnri_p1}
      <p class="hs-note">Asian adults develop diabetes and high blood pressure at a lower body mass index, so FNRI also reports the Asia-Pacific cutoffs: by that measure {A[owob_ap]}% of adults 20–59 carry excess weight ({A[owob_ap_2021]}% in 2021). In the same survey, {A[smoke]}% of adults 20–59 smoked (men {A[smoke_m]}%, women {A[smoke_w]}%) and {A[inactive]}% were not active enough ({A[inactive_2021]}% in 2021).</p>
    </div>
    <div class="hs-kpis" style="margin-top:16px">
      <div class="hs-kpi"><b>{ob[value]}%</b><span>of adults live with obesity, body mass index 30 or more ({ob[year]}, WHO)</span></div>
      <div class="hs-kpi"><b>{tb[men]}%</b><span>of men smoke, against {tb[women]}% of women ({tb[year]} WHO projection)</span></div>
      <div class="hs-kpi"><b>{ncd[value]}%</b><span>chance of dying between 30 and 70 from heart disease, cancer, diabetes or chronic lung disease ({ncd[year]}, WHO)</span></div>
      <div class="hs-kpi"><b>{doc[value]}</b><span>medical doctors per 10,000 people ({doc[year]}, WHO)</span></div>
    </div>
    {src_who}
    <p class="hs-note">WHO figures are modeled, age-standardized estimates with wide uncertainty ranges; they are made for comparing countries and trends, not for counting patients. The tobacco figure is a projection from the 2021 Global Adult Tobacco Survey, so it differs from the 2023 survey count above. WHO's 9.6% obesity estimate and FNRI's {A[ob_who]}% use the same cutoff (body mass index 30 or more) and agree.</p>
  </section>

  <section class="hs-sec" id="causes" aria-labelledby="h-causes">
    <h2 id="h-causes">Causes of kidney failure in the Philippines</h2>
    <p class="sub">High blood pressure and diabetes cause about 6 in 10 cases of kidney failure among Filipinos on dialysis. The registry and the Global Burden of Disease model rank the two in a different order, for reasons explained below the charts.</p>
    <div class="hs-stories">{kc_g_dm}</div>
    <div class="hs-grid2">
      <div class="hs-card">
        <h3>Causes of kidney failure in dialysis patients</h3>
        <p class="cap">Registered patients in the Philippines · March 2025</p>
        <ul class="hs-legend"><li><span class="hs-sw d"></span>Kidney risk</li><li><span class="hs-sw k"></span>Kidney disease</li><li><span class="hs-sw"></span>Other</li></ul>
        {kc_prdr_chart}
        {src_prdr}
      </div>
      <div class="hs-card">
        <h3>Causes of chronic kidney disease deaths</h3>
        <p class="cap">Share of {kc_gbd_total} deaths in the Philippines, all ages · {kc[gbd_year]}</p>
        <ul class="hs-legend"><li><span class="hs-sw d"></span>Kidney risk</li><li><span class="hs-sw k"></span>Kidney disease</li><li><span class="hs-sw"></span>Other</li></ul>
        {kc_gbd_chart}
        {src_gbdtool}
      </div>
    </div>
    {kc_tab}
    <p class="hs-note">The two lists answer different questions. The registry counts people who reached dialysis, and there hypertension edges out diabetes ({prdr[htn]}% to {prdr[dn]}%). The Global Burden of Disease (GBD) model counts everyone who dies of chronic kidney disease, most of whom never start dialysis, and there diabetes leads ({kc_gdm[p]}% to {kc_ghtn[p]}%). People with diabetic kidney disease often die of heart disease or infection before or soon after kidney failure, and in many patients both conditions are present, so the label on the form depends on who fills it in.</p>
  </section>

  <section class="hs-sec" id="dialysis" aria-labelledby="h-dialysis">
    <h2 id="h-dialysis">Dialysis patients in the Philippines by year</h2>
    <p class="sub">The number of Filipinos on dialysis grew by about a fifth in a single year. Two registry releases show it: the Philippine Renal Disease Registry total reported by the National Kidney and Transplant Institute in 2025, and the Department of Health tables of new patients entered each year from 2022 to 2025.</p>
    <div class="hs-kpis">
      <div class="hs-kpi"><b>+{gr_up}%</b><span>people on dialysis in one year: {prdr_pts23} in 2023 to {prdr_pts} in 2024</span></div>
    </div>
    <div class="hs-card hs-prelim-card" >
      <h3>Dialysis is growing fast <span class="hs-prelim">Preliminary</span></h3>
      <p class="cap">People on dialysis, Philippine Renal Disease Registry, as reported by the National Kidney and Transplant Institute (NKTI) in 2025. The full registry report is not published; figures may change.</p>
      {gr_chart}
      {src_prdr}
      <p class="hs-note">PhilHealth paid {hd_claims} hemodialysis claims in 2025, worth {hd_amount}. That counts claims, not patients: one person can have many claims in a year, and the PhilHealth table does not say how many people they belong to. It cannot be compared directly with the registry count above, and neither one is the number of Filipinos who need dialysis.</p>
    </div>
    <div class="hs-card hs-prelim-card" id="new-entries" style="margin-top:16px">
      <h3>New patients entered in the registry <span class="hs-prelim">Entries, not totals</span></h3>
      <p class="cap">New dialysis patients counted by the date they were entered in the Department of Health (DOH) renal disease registry, {ne_years[0]} to {ne_last}. These are registry entries in a year. They are not the number of people on dialysis, and not a rate of new kidney failure.</p>
      <div class="hs-kpis">
        <div class="hs-kpi"><b>{ne_last_total}</b><span>new dialysis patients entered in {ne_last}; {ne_y24_total} in 2024 and {ne_y23_total} in 2023</span></div>
        <div class="hs-kpi"><b>{ne_51_70}%</b><span>were aged 51 to 70 at entry in {ne_last}</span></div>
        <div class="hs-kpi"><b>{ne_pd_last}%</b><span>started on peritoneal dialysis in {ne_last} ({ne_pd_y24}% in 2024); the rest on hemodialysis</span></div>
        <div class="hs-kpi"><b>{ne_hbv}%</b><span>of new hemodialysis patients tested in {ne_last} were positive for hepatitis B surface antigen; {ne_hcv}% for hepatitis C antibody</span></div>
      </div>
      <div class="hs-grid2">
        <div><p class="cap"><b>By year of entry</b></p>{ne_chart}</div>
        <div><p class="cap"><b>By age, {ne_last}</b></p>{ne_age_chart}</div>
      </div>
      {ne_table}
      {ne_rec}
      <p class="hs-srcrow">{src_doh_reg}</p>
      <h3 style="margin-top:22px">Hepatitis B and C at registry entry</h3>
      <p class="cap">Share testing positive among new hemodialysis patients who were tested, by year of entry. The bar is hepatitis B surface antigen (HBsAg); hepatitis C antibody (anti-HCV) is on the line below each year.</p>
      {hep_chart}
      {hep_table}
      <p class="hs-note">Shares are of patients with a result; those marked "not done or data not available" (for {ne_last}: {hbv_nd} for hepatitis B, {hcv_nd} for hepatitis C) are left out of the denominator and listed in the table. The DOH tables give these results for the country only, not by region, and only for hemodialysis. A positive test at entry decides isolation and machine assignment in the unit; it does not show where or when the infection was acquired.</p>
      <p class="hs-note"><b>How to read these numbers.</b> A patient is counted in the year they were entered in the registry, which may be later than the year they started dialysis, so a catch-up of late entries can make one year look bigger than the next. That is the likely reason {ne_y22_total} entries in 2022 became {ne_y23_total} in 2023; the tables do not say. Keep them apart from the {prdr_pts} people on dialysis above: that is everyone in the registry at one time, while these are only the people added in each year. <b>Which table we use.</b> The tables in this release give slightly different totals for the same year. For all dialysis we use the age table, the only one that counts both hemodialysis and peritoneal dialysis and whose rows add up to its totals. For hemodialysis alone we use the regional table, because the hepatitis B and C tables agree with it (the same totals in 2024 and 2025, within 3 patients in 2022 and 2023; for 2024, {ne_y24_reg} in all three, against {ne_y24_hd} in the age table), so the hepatitis shares and <a href="#new-hd-regions">New hemodialysis patients by region</a> share one denominator. We left out the cause and mode table: it lists no peritoneal dialysis patients at all, and its totals ({ne_y24_cm} for 2024) match none of the others. The age group 11 to 20 mixes children and young adults, so these tables cannot give a count of children; only the {ne_kids} entries aged 1 to 10 in {ne_last} are certainly children. Peritoneal dialysis patients were younger: {ne_pd_1120}% were aged 11 to 20, against {ne_hd_1120}% of hemodialysis patients.</p>
    </div>
  </section>

  <section class="hs-sec" id="deaths" aria-labelledby="h-deaths">
    <h2 id="h-deaths">Kidney disease deaths in the Philippines</h2>
    <p class="sub">Registered deaths in the Philippines, January to December 2025, then WHO estimates of kidney deaths since 2000. Heart disease, cancer and stroke lead. Diabetes, hypertensive diseases and kidney failure, which feed into one another, together account for {kidney_cluster}% of deaths. Deaths from kidney disease have doubled since 2000.</p>
    <div class="hs-stories">{g_cluster}{kc_g_rank}</div>
    <div class="hs-kpis">
      <div class="hs-kpi"><b>#{kc[who_rank_2023]}</b><span>cause of death in 2023: {kc_who_23} deaths from kidney diseases, between hypertensive heart disease (#5) and diabetes (#7), WHO estimate</span></div>
      <div class="hs-kpi"><b>{kc_dm_x}×</b><span>more deaths from chronic kidney disease due to diabetes than in 2000 ({kc_dm00} to {kc_dm23})</span></div>
    </div>
    <div class="hs-card">
      <h3>Top 10 causes of death, 2025</h3>
      <p class="cap">Number of deaths, 2025 (provisional). Hover or tap a row for the 2024 count.</p>
      <ul class="hs-legend"><li><span class="hs-sw k"></span>Kidney</li><li><span class="hs-sw d"></span>Leading cause of kidney failure</li><li><span class="hs-sw"></span>Other causes</li></ul>
      {deaths_chart}
      {deaths_table}
      {src_deaths}
    </div>
    <p class="hs-note">Provisional as of April 30, 2026; the PSA final report is due January 2027. Deaths with ill-defined causes (R00–R99) are left out of the ranking. Registered deaths fell 11.4% from 2024, and late registrations for 2025 are still being added, so compare ranks and shares rather than counts.</p>
    <div class="hs-card" style="margin-top:16px">
      <h3>Deaths from kidney diseases, 2000 to 2023</h3>
      <p class="cap">All ages, both sexes, WHO modeled estimates. Kidney diseases ranked #{kc[who_rank_2000]} among causes of death in 2000 and #{kc[who_rank_2023]} in 2023. The two ranks count differently: WHO’s modeled kidney deaths include chronic kidney disease due to diabetes, while the PSA ranks registered deaths by the cause written on the record (#{gu_rank_psa} in 2025, above).</p>
      {kc_trend_chart}
      {kc_trend_table}
      {src_ghe}
      <p class="hs-note">Counts rise partly because the population grew and aged. The GBD age-standardized death rate, which removes that effect, went from {kc_asr_90} per 100,000 in 1990 to {kc_asr_10} in 2010 and {kc_asr_23} in 2023: still higher than in 1990, but no longer climbing. GBD counts {kc_gbd_1990} chronic kidney disease deaths in 1990 and {kc_gbd_total} in {kc[gbd_year]}. These modeled estimates are higher than the Philippine Statistics Authority's registered count above, which assigns many kidney deaths to diabetes or hypertension.</p>
    </div>
  </section>

  <section class="hs-sec" id="philhealth" aria-labelledby="h-ph">
    <h2 id="h-ph">PhilHealth claims, 2025</h2>
    <p class="sub">In 2025 PhilHealth covered {benef} members and dependents and paid {claims_total} claims worth {paid}. Hemodialysis leads the procedures by count and by amount, by a wide margin, and high blood pressure, urinary tract infection and chronic kidney disease all make the top 10 medical cases.</p>
    <div class="hs-grid2">
      <div class="hs-card">
        <h3>Top 10 medical cases</h3>
        <p class="cap">Number of claims paid, 2025</p>
        <ul class="hs-legend"><li><span class="hs-sw k"></span>Kidney</li><li><span class="hs-sw d"></span>Kidney risk</li></ul>
        {med_chart}
      </div>
      <div class="hs-card">
        <h3>Top 10 procedures and packages</h3>
        <p class="cap">Number of claims paid, 2025</p>
        <ul class="hs-legend"><li><span class="hs-sw k"></span>Kidney</li><li><span class="hs-sw"></span>Other</li></ul>
        {proc_chart}
      </div>
    </div>
    <div class="hs-card" style="margin-top:16px">
      <h3>Where the money went</h3>
      <p class="cap">Amount paid for the top 10 procedures and packages, 2025, in billions of pesos</p>
      {money_chart}
      {ph_table}
      {src_ph}
    </div>
    <p class="hs-note">PhilHealth ranks both lists by number of claims and does not publish a top 10 by amount; the money chart re-sorts the same 10 procedures. Dialysis is repeated through the year, so one patient can have many claims. The tables do not report the number of patients.</p>
  </section>

  <section class="hs-sec" id="economics" aria-labelledby="h-econ">
    <h2 id="h-econ">Health economics</h2>
    <p class="sub">How much the country spends on health, and who pays for it, from the 2025 Philippine National Health Accounts.</p>
    <div class="hs-kpis">
      <div class="hs-kpi"><b>₱{ec[the_trillion]} trillion</b><span>total health spending in {ec[year]}, up {ec[growth]}% from ₱{ec[the_2024_trillion]} trillion in 2024</span></div>
      <div class="hs-kpi"><b>{ec[gdp_share]}%</b><span>of gross domestic product (GDP) went to health</span></div>
      <div class="hs-kpi"><b>₱{pc}</b><span>spent on health per Filipino, up from ₱{pc24} in 2024</span></div>
      <div class="hs-kpi"><b>{paid}</b><span>paid by PhilHealth in benefit claims in 2025; {hd_amount_share}% of it for hemodialysis</span></div>
    </div>
    <div class="hs-stories">{g_waffle}</div>
    <div class="hs-card">
      <h3>Who pays for health care</h3>
      <p class="cap">Share of current health spending by financing scheme, {ec[year]}</p>
      <div class="hs-fin" role="img" aria-label="Government and compulsory schemes 46.5%, households out of pocket 41.2%, voluntary schemes 12.3%">{fin_bar}</div>
      <ul class="hs-finleg">{fin_leg}</ul>
      {src_pnha}
    </div>
    <div class="hs-card hs-prelim-card" style="margin-top:16px">
      <h3>Dialysis benefit and what patients pay <span class="hs-prelim">Preliminary</span></h3>
      <p class="cap">PIDS Health Economics and Finance Program analysis of PhilHealth hemodialysis claims, draft discussion paper (as of {ph_hd[asof]}). Not yet peer-reviewed or published; figures may change.</p>
      {hd_rate_chart}
      <div class="hs-kpis" style="margin-top:12px">
        <div class="hs-kpi"><b>₱{ph_hd[charge_after]:,}</b><span>average provider charge per session after the increases, from ₱{ph_hd[charge_before]:,} before (2025 pesos)</span></div>
        <div class="hs-kpi"><b>₱{ph_hd[paid_after]:,}</b><span>average a patient still paid per session after the benefit, down {pids_paid_dn}% from ₱{ph_hd[paid_before]:,}</span></div>
        <div class="hs-kpi"><b>{ph_hd[zero_bal]} in 100</b><span>claims had no uncovered charges (October 2024 to December 2025)</span></div>
        <div class="hs-kpi"><b>{ph_hd[fdc_after]}</b><span>accredited freestanding dialysis centers, up from {ph_hd[fdc_before]}</span></div>
      </div>
      {src_pids_hd}
      <p class="hs-note">PhilHealth raised the case rate by about 2.4 times, but most of the increase went into higher charges, so the average amount patients paid fell only modestly. The charge and the amount paid come from the paper's own definitions; do not subtract one from the other. Hemodialysis took about {ph_hd[payout_share]}% of PhilHealth benefit payouts by 2025.</p>
    </div>
    <div class="hs-card" style="margin-top:16px">
      <h3>Who pays for noncommunicable disease care</h3>
      <p class="cap">Share of spending on noncommunicable diseases (NCDs) paid by households from their own income or savings, 2018 National Health Expenditure Survey</p>
      {oop_chart}
      {src_pids_oop}
      <p class="hs-note">In 2018, families paid about {ncd_oop[outpatient]}% of outpatient spending on noncommunicable diseases, which is where most care for chronic kidney disease, diabetes and high blood pressure happens. Even for hospital care, households paid about {ncd_oop[inpatient]}%. These shares come from a household survey and predate PhilHealth's 2024–25 benefit increases, so treat them as a baseline, not today's figure.</p>
    </div>
    <p class="hs-note">Spending is concentrated: in {hc[year]}, the costliest 5% of PhilHealth inpatients accounted for {hc[top5_share]}% of inpatient reimbursements, and nearly {hc[ncd_share]}% of those high-cost cases were linked to noncommunicable diseases ({hc[claims_m]} million claims; {src_pids_hc}).</p>
    <p class="hs-note">Out-of-pocket payments are money families pay at the point of care: pharmacy bills, laboratory fees and the part of a hospital or dialysis bill that PhilHealth and other schemes do not cover. At 41%, the Philippine share is still about twice the 15–20% range that the WHO has linked to few families facing catastrophic health costs.</p>
  </section>

  <section class="hs-sec" id="children" aria-labelledby="h-children">
    <h2 id="h-children">Children with kidney disease</h2>
    <p class="sub">About {ch_ip[pmarp]} in every million Filipino children and teenagers start dialysis or get a kidney transplant each year, the only national figure published. Most of what else is known comes from six referral hospitals that report to the Pediatric Nephrology Society of the Philippines (PNSP).</p>
    <div class="hs-kpis">
      <div class="hs-kpi"><b>{ch_ip[pmarp]}</b><span>per million people under 20 started kidney replacement therapy in {ch_ip[year]} ({ch_ip[incident]} children; median age {ch_ip[median_age]} years)</span></div>
      <div class="hs-kpi"><b>{ch25[ckd5]}</b><span>children with stage 5 chronic kidney disease at the six PNSP hospitals in 2025: {ch25[hd]} on hemodialysis, {ch25[pd]} on peritoneal dialysis, {ch25[supportive]} on supportive care</span></div>
      <div class="hs-kpi"><b>{ch25[tx]}</b><span>kidney transplants in children at those hospitals in 2025</span></div>
      <div class="hs-kpi"><b>{ch24[aki_mort]}%</b><span>of {ch24_aki} children admitted with acute kidney injury in 2024 died ({ch24[aki_deaths]} deaths)</span></div>
    </div>
    <div class="hs-grid2">
      <div class="hs-card">
        <h3>Why children's kidneys fail</h3>
        <p class="cap">Number of children by primary cause of chronic kidney disease ({ch22[n]} in all), PNSP pediatric CKD registry, 2022</p>
        {ch_cause_chart}
        {ch_cause_table}
        <p class="hs-srcrow">{src_pnsp22}</p>
      </div>
      <div class="hs-card">
        <h3>Kidney transplants in children</h3>
        <p class="cap">Per year at the reporting PNSP hospitals, 2012 to 2022 ({ch_tx_total} in all)</p>
        {ch_tx_chart}
        {ch_tx_table}
        <p class="hs-srcrow">{src_pnsp22}</p>
      </div>
    </div>
    <p class="hs-note">Unlike adults, whose kidneys fail mostly from diabetes and high blood pressure, children's kidneys fail mostly from glomerular disease and from conditions they are born with. In 2025 the six hospitals also saw {ch25[ns]} children with primary nephrotic syndrome and {ch25[cakut]} with congenital anomalies of the kidney and urinary tract (CAKUT). In 2024 they cared for {ch24_ckd} children with chronic kidney disease, {ch24[glom_pct]}% of them from glomerular disease, and recorded {ch24[hd_new]} children on hemodialysis and {ch24[pd_new]} on peritoneal dialysis.</p>
    <p class="hs-srcrow">{src_ipna} · {src_pnsp25} · {src_pnsp24}</p>
    <p class="hs-note">The PNSP counts come from six referral hospitals (NKTI, PCMC, PGH and UST in Metro Manila, SPMC in Davao and VSMMC in Cebu), so they show who reaches these centers, not how common kidney disease is in children nationwide, and they are not turned into regional rates here. Some totals differ between tables in the 2025 report (acute kidney injury, all chronic kidney disease, hemodialysis starts and biopsies); those figures are left out. The children's data in the Philippine Renal Disease Registry have not been released.</p>
  </section>

  <div class="hs-level" id="level-regions"><span class="hs-lnum" aria-hidden="true">3</span><div><p class="hs-lt">Philippine regions</p><p class="hs-ls">Compare dialysis registry entries, specialist availability and registered deaths across 17 regions.</p></div></div>

  <section class="hs-sec" id="new-hd-regions" aria-labelledby="h-newhd">
    <h2 id="h-newhd">New dialysis patients by region</h2>
    <p class="sub">New hemodialysis patients entered in the DOH renal disease registry in {nly}, by region. These are registry entries, not every person on dialysis, and they depend on how fully each region's units report to the registry.</p>
    <div class="hs-kpis">
      <div class="hs-kpi"><b>{ne_reg_total}</b><span>new hemodialysis registry entries in the {nly} regional table, {ne_nat_pm} per million people</span></div>
      <div class="hs-kpi"><b>{ne_hi[e_pm]}</b><span>per million in {ne_hi_name}, the highest</span></div>
      <div class="hs-kpi"><b>{ne_ncr_sh}%</b><span>of entries were in Metro Manila, home to {ne_ncr_pop}% of Filipinos</span></div>
      <div class="hs-kpi"><b>{ne_dn_hi[dn_sh]}%</b><span>of new HD entries in {ne_dn_hi_name} recorded diabetic kidney disease, the highest reported share ({ne_dn_nat}% nationally)</span></div>
    </div>
    <div class="hs-card">
      <h3>New hemodialysis registry entries per million people, {nly}</h3>
      <p class="cap">Registry entries by date of entry, against the 2024 census; the line under each region gives the count and the share with diabetic nephropathy</p>
      <ul class="hs-legend"><li><span class="hs-sw r"></span>At least 20% above the national {ne_nat_pm}</li><li><span class="hs-sw"></span>Other regions</li><li><span class="hs-sw o"></span>BARMM: uneven reporting</li></ul>
      {ner_chart}
      {ner_table}
    </div>
    <p class="hs-srcrow">{src_doh_reg} · {src_popcen}</p>
    <p class="hs-note"><b>These counts follow reporting, not only disease.</b> A region's count rises when more of its dialysis units enter their patients. Western Visayas went from {ne_vi_22} entries in 2022 to {ne_vi_23} in 2023, and BARMM from {ne_barmm_23} in 2023 to {ne_barmm_24} in 2024, changes far too large to be new disease. <b>Context:</b> under DOH Department Memorandum No. 2022-0326, the implementing guidelines of the Philippine Renal Disease Registry, the registry is an automated national system developed and maintained by the DOH Knowledge Management and Information Technology Service, and every dialysis facility is to register in it; DOH regional offices were still orienting dialysis units to the system in 2024 ({src_chd12}). Uneven start-up between regions would explain jumps like these, but the DOH tables do not confirm it for any region. The DOH tables do not say whether a patient is counted in the region where they live or where their dialysis unit is, so a region whose units also treat patients from neighboring regions may look higher for that reason. The tables list the older regions (no Negros Island Region), so the rates use the same 2024 census populations as the nephrologist chart, with Negros split back into Western and Central Visayas and Sulu counted in BARMM. The national rate in this chart uses the regional table's total ({ne_reg_total}), which differs from the age table above.</p>
    <p class="hs-note">{ne_vi_txt}</p>
    <div class="hs-card" id="new-dialysis-regions" style="margin-top:16px">
      <h3>All new dialysis patients by region, {fo_first} to {fo_part}</h3>
      <p class="cap">A second DOH table, sent in reply to a Freedom of Information request from this site, counts every new dialysis patient (hemodialysis and peritoneal dialysis together) by region and age group, into {fo_part}. It does not split hemodialysis from peritoneal dialysis or give causes, so the hemodialysis chart above stays the source for causes.</p>
      <div class="hs-kpis">
        <div class="hs-kpi"><b>{fo_last_total}</b><span>new dialysis patients of all types in {fo_fl}, {fo_nat_pm_s} per million people</span></div>
        <div class="hs-kpi"><b>{fo_part_total}</b><span>new patients so far in {fo_part}, a partial year (the reply does not give the cut-off date)</span></div>
        <div class="hs-kpi"><b>{fo_ncr_sh}%</b><span>of {fo_fl}'s new patients were in Metro Manila</span></div>
        <div class="hs-kpi"><b>{fo_old_nat}%</b><span>were aged 61 or older in {fo_fl}; the highest share was {fo_old_hi}% in {fo_old_hi_name}</span></div>
      </div>
      <p class="cap"><b>Per million people, {fo_fl}</b> (the latest full year), against the 2024 census; the line under each region gives the count and the share aged 61 or older</p>
      <ul class="hs-legend"><li><span class="hs-sw r"></span>At least 20% above the national {fo_nat_pm_s}</li><li><span class="hs-sw"></span>Other regions</li><li><span class="hs-sw o"></span>BARMM: uneven reporting</li></ul>
      {fo_chart}
      {fo_table}
    </div>
    <p class="hs-srcrow">{src_doh_foi} · {src_popcen}</p>
    <p class="hs-note"><b>How this table fits with the others.</b> Its yearly totals are within {fo_cmp_max}% of the DOH age table used in <a href="#new-entries">New patients on the registry</a> for {fo_first} to 2024 and a little higher for {fo_fl} ({fo_cmp_txt}), a difference the reply does not explain: it does not say when the data were drawn, and a later extraction would add late entries. It counts peritoneal dialysis too, so a region can show more patients here than in the hemodialysis chart above (Metro Manila, for example, has {fo_ncr_24_gap} more in 2024), but the table does not say which patients were on peritoneal dialysis. The same cautions apply: patients are counted by year of entry, the reply does not say whether a patient is counted where they live or where they are treated, the regions are the older ones (no Negros Island Region), and BARMM's {fo_barmm_e} entries in {fo_fl} reflect reporting as much as disease. The reply gives regions only, not provinces, and only new patients, not everyone on dialysis. The page shows counts, never individual records; the full table, including small counts for some age groups, is in the <a href="/sources/doh/foi-req-2026-17248-new-dialysis-patients-2022-2026.pdf">DOH reply</a>.</p>
  </section>

  <section class="hs-sec" id="nephrologists" aria-labelledby="h-neph">
    <h2 id="h-neph">Nephrologists by region</h2>
    <p class="sub">The Philippine Society of Nephrology (PSN) counts {wf_total_s} nephrologists in 2026: {wf_adult} adult and {wf_peds} pediatric. Set against each region's population, they are concentrated in Metro Manila, and some regions have very few or none listed.</p>
    <div class="hs-stories">{g_ncr}{g_share}</div>
    <div class="hs-kpis">
      <div class="hs-kpi"><b>{wf_nat_pm}</b><span>nephrologists per million Filipinos ({wf_in_ph_s} practicing in the country, for {nat_pop_m} people)</span></div>
      <div class="hs-kpi"><b>{ncr[pm]}</b><span>per million in Metro Manila, against {rest_pm} per million everywhere else</span></div>
      <div class="hs-kpi"><b>0</b><span>nephrologists listed in BARMM, home to {barmm_pop} people</span></div>
      <div class="hs-kpi"><b>{wf_peds}</b><span>pediatric nephrologists on the full PSN list, including those abroad. None listed in {peds_none_s}</span></div>
    </div>
    <div class="hs-card">
      <h3>Nephrologists per million people</h3>
      <p class="cap">Adult and pediatric nephrologists per million population, by region (PSN 2026; population from the 2024 census)</p>
      {wf_chart}
      {wf_table}
      <p class="hs-srcrow">{src_psn} · {src_popcen}</p>
    </div>
    <p class="hs-note">These rates are a floor. {wf_unknown} nephrologists ({wf_unknown_pct}%) have no region on the PSN list, and {wf_abroad} practice abroad. The counts are from 2026 and the population from the 2024 census, the latest official count; with growth of about 0.8% a year the rates would be roughly 1.6% lower against a 2026 population. The PSN list uses the older regions, so the 2024 population of the Negros Island Region was added back to Western Visayas ({neg_vi}, Negros Occidental with Bacolod) and Central Visayas ({neg_vii}, Negros Oriental and Siquijor), using the 2024 census counts for those provinces. A doctor may also serve patients in a neighboring region.</p>
  </section>

  <section class="hs-sec" id="ages" aria-labelledby="h-ages">
    <h2 id="h-ages">Children, older adults and kidney specialists</h2>
    <p class="sub">Kidney care needs follow age: children need pediatric nephrologists, and kidney failure rises steeply after 60. The 2024 census shows where the children and the older adults live, and the specialists are not spread the same way.</p>
    <div class="hs-stories">{g_peds}</div>
    <div class="hs-kpis">
      <div class="hs-kpi"><b>{nat_ppm}</b><span>pediatric nephrologists per million children aged 0–14 ({peds_in_ph} for {kids_m} children)</span></div>
      <div class="hs-kpi"><b>0</b><span>pediatric nephrologists listed in Caraga and BARMM, where {youngest_kid}% of BARMM's people are children</span></div>
      <div class="hs-kpi"><b>{oldest_sh}%</b><span>of people in {oldest_name} are 60 or older, the oldest region; the national share is {nat_old}%</span></div>
      <div class="hs-kpi"><b>{old_m}</b><span>Filipinos aged 60 and older in 2024, the age group with the most chronic kidney disease</span></div>
    </div>
    <div class="hs-grid2">
      <div class="hs-card">
        <h3>Pediatric nephrologists per million children</h3>
        <p class="cap">Children aged 0–14, 2024 census household population; PSN 2026</p>
        {ppm_chart}
      </div>
      <div class="hs-card">
        <h3>Where the older adults are</h3>
        <p class="cap">Share of people aged 60 and older, 2024; the line below each region gives nephrologists per million people</p>
        <ul class="hs-legend"><li><span class="hs-sw r"></span>At least 1 point above the national {nat_old}%</li><li><span class="hs-sw"></span>Other regions</li></ul>
        {old_chart}
      </div>
    </div>
    {ages_table}
    <p class="hs-srcrow">{src_psn} · {src_age}</p>
    <p class="hs-note">The age shares are from the census household population, which leaves out people living in institutions such as barracks and prisons; that changes the shares by a fraction of a point. As in the chart above, the Negros Island Region is split back into Western and Central Visayas, and Sulu is counted in BARMM. {peds_unknown} pediatric nephrologists have no region on the PSN list, so the regional rates are a floor. Where there is no pediatric nephrologist, children with kidney disease are cared for by adult nephrologists or pediatricians, or their families travel to another region.</p>
  </section>

  <section class="hs-sec" id="regional-deaths" aria-labelledby="h-rdeaths">
    <h2 id="h-rdeaths">Kidney and urinary deaths by region</h2>
    <p class="sub">Registered deaths by region of usual residence, from the Philippine Statistics Authority (PSA). The PSA's regional tables group kidney deaths with the rest of the genitourinary chapter (ICD-10 N00–N98): kidney failure and glomerular disease, but also urinary infections and prostate disease. Diabetes, the leading cause of kidney failure, is shown beside it.</p>
    <div class="hs-kpis">
      <div class="hs-kpi"><b>{rd_gu_s}</b><span>registered deaths from genitourinary diseases in 2023 ({rd_nat} per 100,000 people); {rd24_gu_s} in 2024</span></div>
      <div class="hs-kpi"><b>{rd_hi[gu_r]}</b><span>per 100,000 in {rd_hi_name}, the highest rate, {rd_ratio} times the national rate</span></div>
      <div class="hs-kpi"><b>{rd_old_pct}%</b><span>of these deaths were in people aged 60 and older (2023)</span></div>
      <div class="hs-kpi"><b>{rd_nat_dm}</b><span>diabetes deaths per 100,000 people in 2023 ({rd_dm_s} registered)</span></div>
    </div>
    <div class="hs-grid2">
      <div class="hs-card">
        <h3>Genitourinary deaths per 100,000 people</h3>
        <p class="cap">Registered deaths, ICD-10 N00–N98, by region of usual residence, 2023; rates against the 2024 census</p>
        <ul class="hs-legend"><li><span class="hs-sw r"></span>At least 20% above the national {rd_nat}</li><li><span class="hs-sw"></span>Other regions</li><li><span class="hs-sw o"></span>BARMM: incomplete registration</li></ul>
        {rd_chart}
      </div>
      <div class="hs-card">
        <h3>Diabetes deaths per 100,000 people</h3>
        <p class="cap">Registered deaths from diabetes (E10–E14), 2023; the line below each region gives hypertensive diseases (I10–I13)</p>
        <ul class="hs-legend"><li><span class="hs-sw d"></span>At least 15% above the national {rd_nat_dm}</li><li><span class="hs-sw"></span>Other regions</li><li><span class="hs-sw o"></span>BARMM: incomplete registration</li></ul>
        {rd_dm_chart}
      </div>
    </div>
    {rd_table}
    <p class="hs-srcrow">{src_rd23} · {src_rd24} · {src_popcen}</p>
    <p class="hs-note"><b>Registration is not complete.</b> BARMM registered {rd_barmm_all} deaths per 100,000 people in 2023, about {rd_barmm_share}% of the national {rd_nat_all}. This gap raises concern about missing registrations. The crude rates alone cannot tell us how many deaths went unregistered or whether kidney health is better. Other regions may miss some deaths too, and a death is coded to the underlying cause on the certificate, so kidney failure listed after diabetes or high blood pressure is counted under those causes. That is why these numbers sit below the estimates in <a href="#how-counted">How kidney deaths are counted</a>. These are crude rates, not adjusted for age, so a region with more older people, such as Ilocos (see <a href="#ages">Children, older adults and kidney specialists</a>), has a higher rate partly for that reason alone. The 2024 regional table lists the new Negros Island Region separately, which cannot be split back into Western and Central Visayas, so the regions use 2023, when Negros was still counted in Regions VI and VII and Sulu in BARMM; 2024 is shown for the national total only. Rates use the 2024 census as the denominator. {rd_unk} deaths in 2023 were of people whose usual residence was abroad and are in the national total only. The tables carry no provisional label (updated July 20, 2026) and may still be revised.</p>
  </section>

  <section class="hs-sec" id="regional-heart" aria-labelledby="h-rheart">
    <h2 id="h-rheart">Heart, stroke and blood pressure deaths by region</h2>
    <p class="sub">The same PSA death records, for diseases of the heart and blood vessels (ICD-10 I00–I99). They kill about {cv_vs_gu} times as many Filipinos as the whole genitourinary chapter, and {cv_u60_nat}% of these deaths in 2023 were in people younger than 60.</p>
    <div class="hs-kpis">
      <div class="hs-kpi"><b>{cv_n}</b><span>registered deaths from heart and blood vessel diseases in 2023, {cv_sh_nat}% of all deaths ({cv24_n} in 2024)</span></div>
      <div class="hs-kpi"><b>{ihd_n}</b><span>from heart attack and other ischemic heart disease ({ihd_nat} per 100,000), the leading single cause of death</span></div>
      <div class="hs-kpi"><b>{str_n}</b><span>from stroke ({str_nat} per 100,000 people)</span></div>
      <div class="hs-kpi"><b>{htn_n}</b><span>from hypertensive diseases ({htn_nat} per 100,000); {htn24_n} in 2024</span></div>
    </div>
    <div class="hs-grid2">
      <div class="hs-card">
        <h3>Heart and blood vessel deaths per 100,000 people</h3>
        <p class="cap">Registered deaths, ICD-10 I00–I99, by region of usual residence, 2023; the line below each region gives ischemic heart disease and stroke, per 100,000</p>
        <ul class="hs-legend"><li><span class="hs-sw r"></span>At least 15% above the national {cv_nat}</li><li><span class="hs-sw"></span>Other regions</li><li><span class="hs-sw o"></span>BARMM: incomplete registration</li></ul>
        {cv_chart}
      </div>
      <div class="hs-card">
        <h3>Hypertensive disease deaths per 100,000 people</h3>
        <p class="cap">Registered deaths from hypertensive diseases (I10–I13: high blood pressure and its damage to the heart and kidneys), 2023</p>
        <ul class="hs-legend"><li><span class="hs-sw d"></span>At least 15% above the national {htn_nat}</li><li><span class="hs-sw"></span>Other regions</li><li><span class="hs-sw o"></span>BARMM: incomplete registration</li></ul>
        {htn_chart}
      </div>
    </div>
    {cv_table}
    <details class="hs-how" open><summary>Why heart deaths belong on a kidney page</summary>
      <p>High blood pressure is both a cause and a result of kidney disease. It scars the small arteries of the kidneys, and failing kidneys raise blood pressure by holding on to salt and water and by switching on the renin–angiotensin system. Hypertensive disease codes I12 and I13 are, by definition, high blood pressure with kidney damage. Kidney disease in turn speeds up hardening of the arteries, heart muscle thickening and heart failure: in a cohort of more than one million adults in California, the lower the kidney function, the higher the risk of death and of heart attack, stroke and heart failure, independent of other risk factors (Go et al., 2004). A death certificate usually names the heart attack or stroke, not the kidney disease behind it, so many kidney-related deaths are counted in these charts rather than in <a href="#regional-deaths">Kidney deaths by region</a>.</p>
    </details>
    <p class="hs-srcrow">{src_rd23} · {src_rd24} · {src_popcen} · {src_go}</p>
    <p class="hs-note">Crude rates, not adjusted for age: heart and stroke deaths rise steeply with age, so older regions such as Ilocos rank higher partly for that reason alone (see <a href="#ages">Children, older adults and kidney specialists</a>). Missing death registrations can lower BARMM's rates, as explained under <a href="#regional-deaths">Kidney deaths by region</a>. Regions use 2023 for the same reason given there (the 2024 table splits out the Negros Island Region); 2024 is shown for national totals only. {ci_abroad_cv} heart and blood vessel deaths in 2023 were of people whose usual residence was abroad and are in the national total only.</p>
  </section>

  <section class="hs-sec" id="regional-infections" aria-labelledby="h-rinf">
    <h2 id="h-rinf">Infection deaths by region</h2>
    <p class="sub">Registered deaths from infections: the PSA's infectious and parasitic diseases chapter (A00–B99, including tuberculosis, sepsis and HIV), pneumonia, influenza and other acute lower respiratory infections (J09–J22), and COVID-19. Infections that start in the kidneys or urinary tract are coded in the genitourinary chapter and are counted under <a href="#regional-deaths">Kidney deaths by region</a> instead.</p>
    <div class="hs-kpis">
      <div class="hs-kpi"><b>{inf_n}</b><span>registered deaths from infections in 2023, {inf_sh_nat}% of all deaths ({inf24_n} in 2024)</span></div>
      <div class="hs-kpi"><b>{pn_n}</b><span>from pneumonia ({pn_nat} per 100,000 people)</span></div>
      <div class="hs-kpi"><b>{tb_n}</b><span>from tuberculosis ({tb_nat} per 100,000 people)</span></div>
      <div class="hs-kpi"><b>{inf_u60_nat}%</b><span>of infection deaths were in people younger than 60, against {cv_u60_nat}% of heart and blood vessel deaths</span></div>
    </div>
    <div class="hs-grid2">
      <div class="hs-card">
        <h3>Infection deaths per 100,000 people</h3>
        <p class="cap">Registered deaths from infections (A00–B99, J09–J22, COVID-19), by region of usual residence, 2023; the line below each region gives pneumonia per 100,000</p>
        <ul class="hs-legend"><li><span class="hs-sw r"></span>At least 15% above the national {inf_nat}</li><li><span class="hs-sw"></span>Other regions</li><li><span class="hs-sw o"></span>BARMM: incomplete registration</li></ul>
        {inf_chart}
      </div>
      <div class="hs-card">
        <h3>Tuberculosis deaths per 100,000 people</h3>
        <p class="cap">Registered deaths from tuberculosis of the lungs and other organs (A15–A19), 2023; the line below each region gives sepsis and COVID-19 deaths</p>
        <ul class="hs-legend"><li><span class="hs-sw d"></span>At least 15% above the national {tb_nat}</li><li><span class="hs-sw"></span>Other regions</li><li><span class="hs-sw o"></span>BARMM: incomplete registration</li></ul>
        {tb_chart}
      </div>
    </div>
    {inf_table}
    <details class="hs-how" open><summary>Why infections matter in kidney disease</summary>
      <p>Kidney failure weakens the body's defenses against infection, and dialysis adds routes in: a hemodialysis catheter opens a direct path into the bloodstream, and peritoneal dialysis can lead to peritonitis. In a systematic review of 62 cohort studies, people who dialyzed through a catheter had about twice the risk of dying of an infection as those with an arteriovenous fistula (risk ratio 2.12; Ravani et al., 2013). Tuberculosis is common in the Philippines and is a known risk for people on dialysis and after a kidney transplant. Sepsis is usually written on the certificate as the final event, with the illness that started it as the underlying cause, which is why only {sep_n} deaths in 2023 were coded to sepsis itself.</p>
    </details>
    <p class="hs-srcrow">{src_rd23} · {src_rd24} · {src_popcen} · {src_ravani}</p>
    <p class="hs-note">Crude rates against the 2024 census. Pneumonia deaths are concentrated in older people, tuberculosis and HIV deaths in working-age adults, so regional rankings partly reflect age. BARMM's low rates reflect missing registrations. COVID-19 deaths ({cov_n} in 2023) are included in the totals. Regions use 2023; 2024 is shown for national totals only.</p>
  </section>

  <div class="hs-level" id="level-provinces"><span class="hs-lnum" aria-hidden="true">4</span><div><p class="hs-lt">Provinces</p><p class="hs-ls">Dialysis access province by province</p></div></div>

  <section class="hs-sec" id="provinces" aria-labelledby="h-prov">
    <h2 id="h-prov">Dialysis centers and access by province</h2>
    {prov_html}
  </section>

  <section class="hs-sec" id="sources" aria-labelledby="h-src">
    <h2 id="h-src">Sources and notes</h2>
    {gloss_html}
    {refs_html}
    <p class="hs-fine">WHO data are used under the WHO terms for datasets: WHO, Global Health Observatory, accessed December 13, 2026, with acknowledgment of the Philippines as the country providing the underlying data. WHO does not endorse this page. Philippine government figures are reproduced from the agencies' own public releases. All figures were checked on {checked}; we update this page when a new release comes out.</p>
    <p class="hs-fine">The <a href="#dialysis">preliminary dialysis totals</a> cover people reported on treatment. New registry entries count records by entry date. Neither provides a complete, current count of people on dialysis or living with a kidney transplant. We also lack an open national series for leading causes of illness. If you know of a public source, tell us through <a href="/review">Feedback</a>.</p>
  </section>

</main>

<footer class="hs-foot guide-footer">© 2026 renalcarematters.com · <a href="/terms">Terms of use</a></footer>
<div class="float-controls">
  <button type="button" class="float-btn" id="darkToggle" onclick="toggleDark()" aria-label="Change the appearance"><span class="float-tooltip">Appearance</span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg></button>
</div>
<script src="/assets/share-buttons.js" defer></script>
<script src="/assets/{rail_js}" defer></script>
<div class="hs-tip" id="hs-tip" role="tooltip" aria-hidden="true"></div>
<script>
(function(){{
  var tip=document.getElementById('hs-tip'),cur=null;
  function show(el,x,y){{tip.textContent=el.getAttribute('data-tip');tip.classList.add('on');
    var r=tip.getBoundingClientRect(),w=innerWidth,h=innerHeight;
    var L=Math.min(Math.max(8,x+14),w-r.width-8),T=y+16; if(T+r.height>h-8)T=y-r.height-12;
    tip.style.left=L+'px';tip.style.top=T+'px';cur=el;}}
  function hide(){{tip.classList.remove('on');cur=null;}}
  document.addEventListener('pointermove',function(e){{var el=e.target.closest&&e.target.closest('.hs-row,.hs-map-g path');
    if(el&&e.pointerType==='mouse')show(el,e.clientX,e.clientY);else if(!el&&cur)hide();}},{{passive:true}});
  document.addEventListener('click',function(e){{var el=e.target.closest&&e.target.closest('.hs-row,.hs-map-g path');
    if(el&&el!==cur){{var r=el.getBoundingClientRect();show(el,r.left+20,r.bottom-8);}}else hide();}});
  document.addEventListener('focusin',function(e){{var el=e.target.closest&&e.target.closest('.hs-row,.hs-map-g path');
    if(el){{var r=el.getBoundingClientRect();show(el,r.left+20,r.bottom-8);}}else hide();}});
  document.addEventListener('keydown',function(e){{if(e.key==='Escape')hide();}});
  addEventListener('scroll',function(){{if(cur)hide();}},{{passive:true}});
}})();
</script>
</body>
</html>
"""


def keep_generated(new, old):
    """Keep the theme bootstrap and the site-nav script tag that the site-wide patchers wrote."""
    m = re.search(r"<!-- rc-theme-boot -->.*?<!-- /rc-theme-boot -->", old, re.S)
    if m:
        new = re.sub(r"<!-- rc-theme-boot -->.*?<!-- /rc-theme-boot -->", lambda _: m.group(0), new, count=1, flags=re.S)
    m = re.search(r"</nav>(<script src=\"/assets/site-nav\.[0-9a-f]+\.js\"></script>)", old)
    if m:
        new = new.replace("</nav>\n</header>", "</nav>" + m.group(1) + "\n</header>", 1)
    return new


LEVEL_RE = re.compile(r'(<div class="hs-level" id="(level-[a-z]+)"><span class="hs-lnum" aria-hidden="true">(\d+)</span><div>.*?<p class="hs-ls">.*?</p>)(</div></div>)')
SEC_RE = re.compile(r'(<section class="hs-sec" id="([a-z0-9-]+)" aria-labelledby="[^"]+">\s*<h2 id="[^"]+">)(.*?)(</h2>)', re.S)


def number_sections(page):
    """Number each section by its level (2.1, 2.2 ...), list a level's sections as chips under its band,
    and give the side rail an "On this page" list. Runs on the built page, so new sections are numbered
    by where they sit in the template."""
    a = page.index('<div class="hs-level" id="level-world"')
    b = page.index('<section class="hs-sec" id="sources"')
    body = page[a:b]
    marks = sorted([(m.start(), "L", m) for m in LEVEL_RE.finditer(body)] +
                   [(m.start(), "S", m) for m in SEC_RE.finditer(body)], key=lambda t: t[0])
    levels, cur = [], None
    for _, kind, m in marks:
        if kind == "L":
            cur = {"m": m, "num": m.group(3), "title": re.sub(r"<[^>]+>", "", m.group(0).split('class="hs-lt">')[1].split("</p>")[0]), "secs": []}
            levels.append(cur)
        elif cur:
            cur["secs"].append((m, f'{cur["num"]}.{len(cur["secs"]) + 1}', re.sub(r"<[^>]+>", "", m.group(3)).strip()))
    short_titles = {
        "risk": "Blood pressure and other risks",
        "dialysis": "Dialysis numbers and trends",
        "deaths": "Kidney-related deaths",
        "children": "Kidney disease in children",
        "new-hd-regions": "New dialysis patients",
        "nephrologists": "Kidney specialists",
        "ages": "Age and specialist access",
        "regional-deaths": "Kidney and urinary deaths by region",
        "regional-heart": "Heart, stroke and hypertension deaths",
        "regional-infections": "Infection deaths",
    }
    out, pos = [], 0
    for lv in levels:
        m = lv["m"]
        out.append(body[pos:m.start()])
        chips = ""
        if len(lv["secs"]) > 1:
            chips = ('<ol class="hs-lvtoc" aria-label="Sections in level ' + lv["num"] + '">' +
                     "".join(f'<li><a href="#{sm.group(2)}"><span class="hs-snum">{no}</span>{esc(short_titles.get(sm.group(2), t))}</a></li>' for sm, no, t in lv["secs"]) +
                     '</ol>')
        out.append(m.group(1) + chips + m.group(4))
        pos = m.end()
        for sm, no, t in lv["secs"]:
            out.append(body[pos:sm.start()])
            out.append(sm.group(1) + f'<span class="hs-snum">{no}</span>' + sm.group(3) + sm.group(4))
            pos = sm.end()
    out.append(body[pos:])
    toc = ['<li><a href="#about-data">About the Observatory</a></li>']
    for lv in levels:
        toc.append(f'<li><a href="#{lv["m"].group(2)}">{lv["num"]}. {esc(lv["title"])}</a></li>')
        toc += [f'<li><a href="#{sm.group(2)}">{no} {esc(t)}</a></li>' for sm, no, t in lv["secs"]]
    toc.append('<li><a href="#sources">Sources and notes</a></li>')
    nav = '<nav class="dd-toc hs-toc" aria-label="On this page"><ol>' + "".join(toc) + '</ol></nav>\n'
    page = page[:a] + "".join(out) + page[b:]
    k = page.index('<main id="main" class="hs-main">') + len('<main id="main" class="hs-main">\n')
    return page[:k] + nav + page[k:]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    d = json.loads(DATA.read_text(encoding="utf-8"))
    page = observatory.enhance(number_sections(build(d)), d)
    old = OUT.read_text(encoding="utf-8") if OUT.exists() else ""
    page = keep_generated(page, old)
    page = catalog.publish(page, ROOT, URL, a.check)
    if a.check:
        sys.exit(0 if page == old else 1)
    if page != old:
        OUT.write_text(page, encoding="utf-8")
        print("wrote", OUT.relative_to(ROOT))
    else:
        print("unchanged")


if __name__ == "__main__":
    main()
