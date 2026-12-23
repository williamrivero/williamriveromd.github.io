"""Compact data for the reading tools, generated with the static charts."""
import hashlib
import json
from pathlib import Path


def rate(n, base, scale=1_000_000, digits=1):
    return round(scale * n / base, digits) if n is not None and base else None


def infections(row):
    return sum(row[k] for k in ("infectious", "influenza", "pneumonia", "other_alri", "covid"))



def exploration(d, codes):
    """Pair only observations from the same source table and geographic series."""
    wf, ages = d["workforce"], d["ages"]
    reg, cv = d["regional_deaths"], d["regional_cvd_inf"]
    registry = d["doh_entries"]
    out = {}

    def layer(key, title, level, source, anchor, note, unit="", scale=None):
        out[key] = dict(title=title, level=level, source=source, anchor=anchor,
                        note=note, unit=unit, scale=scale, years={})

    def point(key, year, name, count, denominator=None):
        item = out[key]
        values = item["years"].setdefault(str(year), {})
        assert name not in values and (count is None or count >= 0)
        if item["scale"]:
            assert denominator and denominator > 0
            if item["scale"] == 100:
                assert count <= denominator
        values[name] = [count, denominator]

    ph = "Philippines"
    legacy = "Historical regions include Sulu in BARMM, Negros Occidental in Western Visayas and Negros Oriental and Siquijor in Central Visayas."
    layer("entries", "New hemodialysis registry entries", "region", "doh_registry_tables",
          "new-hd-regions-chart-1", "Entry can follow the start of treatment. Reporting changed sharply in Western Visayas and BARMM. Residence versus treatment site is unspecified. Changes cannot establish incidence.", "per million residents", 1_000_000)
    foi = d["doh_foi"]
    layer("all_entries", "New dialysis patients, all types", "region", "doh_foi_2026_17248",
          "new-hd-regions-chart-2", "DOH reply to an FOI request: hemodialysis and peritoneal dialysis together, by year of entry. Full years only; the partial current year is left out. Residence versus treatment site is unspecified. Changes cannot establish incidence.", "per million residents", 1_000_000)
    layer("doctors", "Listed nephrologists", "region", "psn_nephrologists_2026",
          "nephrologists-chart-1", "The national list excludes doctors abroad and includes those without a region. Zero listed does not establish absence.", "per million residents", 1_000_000)
    layer("children", "Listed pediatric nephrologists", "region", "psn_nephrologists_2026",
          "ages-chart-1", "The denominator includes household children aged 0–14. Families may cross regional boundaries. Zero means none listed.", "per million children", 1_000_000)
    layer("older", "Household residents aged 60+", "region", "psa_popcen_2024_age",
          "ages-chart-2", "The household census excludes people living in institutions.", "% of household residents", 100)
    mortality = [("gu", "Genitourinary", "deaths-chart-1"), ("diabetes", "Diabetes", "deaths-chart-2"),
                 ("heart", "Cardiovascular", "heart-chart-1"), ("hypertension", "Hypertensive disease", "heart-chart-2"),
                 ("infection", "Infection", "infections-chart-1")]
    for key, title, anchor in mortality:
        layer(key, title + " deaths registered", "region", "psa_deaths_region_2023", "regional-" + anchor,
              "Incomplete registration, especially in BARMM, can lower these crude rates. Ages differ across regions. National totals include residents abroad." +
              {"gu": " Genitourinary diseases extend beyond kidney failure.",
               "hypertension": " These deaths also count toward cardiovascular deaths.",
               "infection": " Includes pneumonia, tuberculosis and COVID-19."}.get(key, ""),
              "per 100,000 residents", 100_000)
    for i, name in enumerate([*codes, ph]):
        if name == ph:
            w = dict(pop=wf["national_pop"], **{k: wf["totals"][k]-wf["abroad"][k] for k in ("adult","peds")})
            a, r, c = (t["national"] for t in (ages, reg, cv))
            code = "Total"
        else:
            w, a, r, c = (t["regions"][i] for t in (wf, ages, reg, cv))
            code = codes[name]
        for year, table in sorted(registry["hd_region"].items()):
            point("entries", year, name, table[code][-1], w["pop"])
        for year, table in sorted(foi["years"].items()):
            if year != foi["partial_year"]:
                point("all_entries", year, name, table[code][-1], w["pop"])
        point("doctors", wf["year"], name, w["adult"] + w["peds"], w["pop"])
        point("children", wf["year"], name, w["peds"], a["age0_14"])
        point("older", d["provinces"]["year"], name, a["age60"], a["hh"])
        counts = (r["genitourinary"], r["diabetes"], c["circulatory"], c["hypertensive"], infections(c))
        for (key, _, _), count in zip(mortality, counts):
            point(key, reg["year"], name, count, w["pop"])

    pv = d["provinces"]
    layer("centers", "Listed hemodialysis centers", "province", "rcm_finder_hd", "provinces-chart-1",
          "Cities count with surrounding provinces. Small populations can magnify rates. Listings do not confirm capacity, operation or access across boundaries.", "per million residents", 1_000_000)
    for r in pv["rows"]:
        point("centers", pv["centers_as_of"], r["name"], r["centers"], r["pop"])
    point("centers", pv["centers_as_of"], ph, d["center_types"]["hd_total"], pv["national_pop"])

    for key, title in (("total", "Dialysis"), ("hd_total", "Hemodialysis"), ("pd_total", "Peritoneal dialysis")):
        layer(key, title + " entries · age table", "national", "doh_registry_tables", "dialysis-chart-2",
              "The DOH age table counts entries by registration date. The separate regional HD table gives different totals. Do not combine them.")
        for year, row in sorted(registry["age"].items()):
            assert row["hd_total"] + row["pd_total"] == row["total"]
            point(key, year, ph, row[key])
    layer("who", "Estimated kidney disease deaths", "national", "who_ghe_2023", "deaths-chart-2",
          "WHO modeled counts across all ages. Intervals vary. Population growth and aging affect counts.")
    for year, count in d["kidney_causes"]["who_trend"]:
        point("who", year, ph, count)
    layer("glucose", "High fasting blood sugar", "national", "fnri_ar_2023", "diabetes-chart-1",
          "National survey readings for adults aged 20+. A high reading alone cannot confirm diabetes. Survey intervals vary.", "% of adults")
    for row in d["diabetes"]["trend"]:
        point("glucose", row["year"], ph, row["high"])
    return dict(layers=out, boundaries=legacy, census=pv["year"],
                regions={str(int(r["psa_code"]) // 100_000_000): r["region"].split(" – ")[-1] for r in reg["regions"]})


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

    foi = d["doh_foi"]
    foi_year = max(y for y in foi["years"] if y != foi["partial_year"])

    def region(w, a, m, c, h, f):
        pop = w["pop"]
        assert m["hypertensive"] == c["hypertensive"]
        result = dict(pop=pop, older=rate(a["age60"], a["hh"], 100),
                      adult=w["adult"], pediatric=w["peds"],
                      doctors=rate(w["adult"] + w["peds"], pop),
                      children=rate(w["peds"], a["age0_14"]),
                      entries=h[-1], hd=rate(h[-1], pop, digits=0),
                      diabetic=rate(h[0], h[-1], 100, 0),
                      all_entries=rate(f[-1], pop, digits=0))
        for key, n in dict(gu=m["genitourinary"], diabetes=m["diabetes"],
                           hypertension=c["hypertensive"], heart=c["circulatory"],
                           infection=infections(c)).items():
            result[key] = rate(n, pop, 100_000)
        return result

    regions = {"Philippines": region(dict(staff, pop=national), ages["national"],
                                     deaths["national"], cv["national"], hd["Total"],
                                     foi["years"][foi_year]["Total"])}
    codes = {}
    for i, w in enumerate(wf["regions"]):
        a, m, c = (obj["regions"][i] for obj in (ages, deaths, cv))
        assert w["name"] == a["region"] == m["region"] == c["region"] == entries["hd_region_names"][i]
        name = w["name"].split(" – ")[-1]
        codes[name] = entries["hd_region_order"][i]
        regions[name] = region(w, a, m, c, hd[codes[name]], foi["years"][foi_year][codes[name]])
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
    add("all_entries", "New dialysis patients of all types per million people", "DOH", foi_year, "new-hd-regions-2")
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
    # Same two PSA groups as the "Kidney disease at a glance" tile.
    kidney_deaths = sum(x["y2025"] for x in (d["deaths"]["rows"][9], d["deaths"]["glomerular"]))
    facts = dict(kidneyDeaths=kidney_deaths, guDeaths=deaths["national"]["genitourinary"], heartShare=rate(
                     cv["national"]["circulatory"], deaths["national"]["all"], 100),
                 infections=infections(cv["national"]), workforceYear=wf["year"], bpYear=bp["year"], pr=pr, world=gbd["World"], sessions=session["claims"], age=entries["age"][year],
                 year=year, who=d["kidney_causes"]["who_trend"][-1], gbd=d["compare"]["ph_gbd"]["deaths"],
                 high=d["diabetes"]["trend"][-1], dm=risk["diabetes"], cost=d["pids_hd"]["paid_after"],
                 cases=d["children"]["c2025"]["ckd5"], unknown=sum(wf["unspecified"].values()),
                 gap=national - sum(r["pop"] for r in wf["regions"]), transplant=d["center_types"]["kt_contracted"])
    return dict(explore=exploration(d, codes), region=regions, province=provinces, codes=codes, measures=measures, facts=facts,
                stats=stats, checked=d["checked"], sources=d["sources"])


def enhance(page, data):
    export = model(data)
    symbol = Path(__file__).resolve().parents[2] / "brand/care-loop-v2/master/rcm-symbol-color.svg"
    export.update(symbol=symbol.read_text(), history=data["history"])
    payload = json.dumps(export, ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c")
    for ext in ("css", "js"):
        path = "assets/observatory." + ext
        digest = hashlib.sha256((Path(__file__).resolve().parents[2] / path).read_bytes()).hexdigest()[:12]
        page = page.replace(path + "?v=1", path + "?v=" + digest)
    return page.replace("</main>", '<script id="ob-data" type="application/json">' + payload + '</script>\n</main>', 1)
