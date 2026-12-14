"""Compact data for the reading tools, generated with the static charts."""
import hashlib
import json
from pathlib import Path


def rate(n, base, scale=1_000_000, digits=1):
    return round(scale * n / base, digits) if n is not None and base else None


def infections(row):
    return sum(row[k] for k in ("infectious", "influenza", "pneumonia", "other_alri", "covid"))


def model(d):
    wf, ages, deaths, cv, entries, pv = (d[k] for k in (
        "workforce", "ages", "regional_deaths", "regional_cvd_inf", "doh_entries", "provinces"))
    year = max(entries["hd_region"])
    hd = entries["hd_region"][year]
    assert deaths["year"] == cv["year"] and wf["national_pop"] == pv["national_pop"]
    assert entries["hd_region_cols"][0] == "Diabetic nephropathy" and entries["hd_region_cols"][-1] == "Total"
    assert sum(hd[k][-1] for k in entries["hd_region_order"]) == hd["Total"][-1]
    national = wf["national_pop"]
    staff = {k: wf["totals"][k] - wf["abroad"][k] for k in ("adult", "peds")}
    for k in staff:
        assert staff[k] == sum(r[k] for r in wf["regions"]) + wf["unspecified"][k]
    assert sum(r["centers"] for r in pv["rows"]) == d["center_types"]["hd_total"]

    def region(w, a, m, c, h):
        pop = w["pop"]
        assert m["hypertensive"] == c["hypertensive"]
        result = dict(pop=pop, older=rate(a["age60"], a["hh"], 100),
                      adult=w["adult"], pediatric=w["peds"],
                      doctors=rate(w["adult"] + w["peds"], pop),
                      children=rate(w["peds"], a["age0_14"]),
                      entries=h[-1], hd=rate(h[-1], pop, digits=0),
                      diabetic=rate(h[0], h[-1], 100, 0))
        for key, n in dict(gu=m["genitourinary"], diabetes=m["diabetes"],
                           hypertension=c["hypertensive"], heart=c["circulatory"],
                           infection=infections(c)).items():
            result[key] = rate(n, pop, 100_000)
        return result

    regions = {"Philippines": region(dict(staff, pop=national), ages["national"],
                                     deaths["national"], cv["national"], hd["Total"])}
    codes = {}
    for i, w in enumerate(wf["regions"]):
        a, m, c = (obj["regions"][i] for obj in (ages, deaths, cv))
        assert w["name"] == a["region"] == m["region"] == c["region"] == entries["hd_region_names"][i]
        name = w["name"].split(" – ")[-1]
        codes[name] = entries["hd_region_order"][i]
        regions[name] = region(w, a, m, c, hd[codes[name]])
    provinces = {}
    for r in pv["rows"] + [dict(name="Philippines", pop=national, centers=d["center_types"]["hd_total"])]:
        provinces[r["name"]] = dict(pop=r["pop"], centers=r["centers"], density=rate(r["centers"], r["pop"]))

    measures = []

    def add(key, title, source, date, chart, unit="", level="region"):
        measures.append(dict(id=key, title=title, source=source, year=date, chart=chart, unit=unit, level=level))

    add("doctors", "Listed nephrologists per million people", "PSN", wf["year"], "nephrologists-1")
    add("children", "Pediatric nephrologists per million children aged 0–14", "PSN", wf["year"], "ages-1")
    add("older", "Household population aged 60+", "PSA", pv["year"], "ages-2", "%")
    add("pop", "Census population", "PSA", pv["year"], "nephrologists-1", level="both")
    add("adult", "Listed adult nephrologists", "PSN", wf["year"], "nephrologists-1")
    add("pediatric", "Listed pediatric nephrologists", "PSN", wf["year"], "ages-1")
    for k, title in [("entries", "New hemodialysis registry entries"), ("hd", "New HD entries per million people"),
                     ("diabetic", "New HD entries attributed to diabetic kidney disease")]:
        add(k, title, "DOH", year, "new-hd-regions-1", "%" if k == "diabetic" else "")
    for k, title, chart in [("gu", "Genitourinary", "deaths-1"), ("diabetes", "Diabetes", "deaths-2"),
                            ("hypertension", "Hypertensive disease", "heart-2"), ("heart", "Cardiovascular", "heart-1"),
                            ("infection", "Infection", "infections-1")]:
        add(k, title + " deaths per 100,000", "PSA", deaths["year"], "regional-" + chart)
    for k, title in [("centers", "Listed hemodialysis centers"), ("density", "Centers per million people")]:
        add(k, title, "Finder", pv["centers_as_of"], "provinces-1", level="province")

    ph, risk, ec = d["philhealth"], d["risk"], d["economics"]
    session = next(x for x in ph["procedures"] if x["code"] == "90935")
    pr = d["diabetes"]["prdr"]
    bp = risk["hypertension"]
    gbd = {r["name"]: r["prev"] for r in d["compare"]["gbd"]}
    share = next(x["share"] for x in ec["financing"] if x["name"].startswith("Households"))
    stats = [
        ["Adults aged 20+ with CKD · GBD 2023, age-adjusted", gbd["Philippines"], "compare", "adults"],
        [f'Adults aged 30–79 with high blood pressure · WHO {bp["year"]}', bp["prevalence"], "risk", "adults"],
        [f'Blood pressure controlled among adults aged 30–79 with hypertension · WHO {bp["year"]}', bp["controlled"], "risk", "adults with high blood pressure"],
        [f'Diabetic kidney disease among dialysis cases · PRDR {pr["asof"]}', pr["dn"], "causes", "registered dialysis patients"],
        ["Hemodialysis share of PhilHealth benefits · 2025", rate(session["amount"], ph["paid"], 100), "kidney", "pesos paid"],
        [f'Household share of health spending · National Health Accounts {ec["year"]}', share, "economics", "pesos spent"]
    ]
    assert sum(hd[k][0] for k in entries["hd_region_order"]) == hd["Total"][0]
    assert sum(r["pop"] for r in pv["rows"]) == sum(r["pop"] for r in wf["regions"])
    assert all(0 <= item[1] <= 100 for item in stats)
    facts = dict(guDeaths=deaths["national"]["genitourinary"], heartShare=rate(
                     cv["national"]["circulatory"], deaths["national"]["all"], 100),
                 infections=infections(cv["national"]), workforceYear=wf["year"], bpYear=bp["year"], pr=pr, world=gbd["World"], sessions=session["claims"], age=entries["age"][year],
                 year=year, who=d["kidney_causes"]["who_trend"][-1], gbd=d["compare"]["ph_gbd"]["deaths"],
                 high=d["diabetes"]["trend"][-1], dm=risk["diabetes"], cost=d["pids_hd"]["paid_after"],
                 cases=d["children"]["c2025"]["ckd5"], unknown=sum(wf["unspecified"].values()),
                 gap=national - sum(r["pop"] for r in wf["regions"]), transplant=d["center_types"]["kt_contracted"])
    return dict(region=regions, province=provinces, codes=codes, measures=measures, facts=facts,
                stats=stats, checked=d["checked"], sources=d["sources"])


def enhance(page, data):
    payload = json.dumps(model(data), ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c")
    for ext in ("css", "js"):
        path = "assets/observatory." + ext
        digest = hashlib.sha256((Path(__file__).resolve().parents[2] / path).read_bytes()).hexdigest()[:12]
        page = page.replace(path + "?v=1", path + "?v=" + digest)
    return page.replace("</main>", '<script id="ob-data" type="application/json">' + payload + '</script>\n</main>', 1)
