"""Run from repo root with Python Playwright and installed Chromium/WebKit."""
import json
from pathlib import Path
from urllib.parse import urlsplit
from tempfile import TemporaryDirectory

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
URL = "https://test.local/health-statistics"
WIDTHS = (320, 375, 390, 430, 768, 1024, 1280, 1440)
QUERIES = {
    "Cebu": "Cebu", "NCR": "National Capital Region", "Metro Manila": "Metro Manila",
    "BARMM": "Bangsamoro", "Sulu": "Sulu", "Batanes": "Batanes", "Iloilo": "Iloilo",
    "Negros Occidental": "Negros Occidental", "Dialysis cost": "Dialysis cost",
    "Kidney doctors": "Listed nephrologists", "CKD": "Chronic kidney disease",
    "Diabetes": "Diabetes", "PhilHealth": "PhilHealth", "Kidney transplant": "Kidney transplant",
    "High blood pressure": "High blood pressure", "region VII": "Central Visayas",
    "PD": "Peritoneal dialysis", "HD": "New HD entries", "KRT": "Kidney replacement",
    "Elevated fasting glucose": "High blood sugar", "NIR": "Regional boundaries",
}


def local(route):
    u = urlsplit(route.request.url)
    path = ROOT / ("health-statistics.html" if u.path == "/health-statistics" else u.path.lstrip("/"))
    if u.hostname == "test.local" and ROOT in path.resolve().parents and path.is_file():
        route.fulfill(path=path)
    else:
        route.abort()


def validate_data(page):
    assert page.locator("#darkToggle").count() == 1, "the Appearance button must be on the page"
    raw = json.loads((ROOT / "data/health-statistics.json").read_text())
    model = json.loads(page.locator("#ob-data").text_content())
    assert len(model["region"]) == len(raw["workforce"]["regions"]) + 1
    assert len(model["province"]) == len(raw["provinces"]["rows"]) + 1
    for r in raw["provinces"]["rows"]:
        row = model["province"][r["name"]]
        assert row["centers"] == r["centers"] and row["pop"] == r["pop"]
        assert row["density"] == round(1e6 * r["centers"] / r["pop"], 1)
    for i, w in enumerate(raw["workforce"]["regions"]):
        name = w["name"].split(" – ")[-1]
        r = model["region"][name]
        a = raw["ages"]["regions"][i]
        h = raw["doh_entries"]["hd_region"][model["facts"]["year"]][model["codes"][name]]
        assert r["older"] == round(100 * a["age60"] / a["hh"], 1)
        assert r["doctors"] == round(1e6 * (w["adult"] + w["peds"]) / w["pop"], 1)
        assert r["children"] == round(1e6 * w["peds"] / a["age0_14"], 1)
        assert r["entries"] == h[-1] and r["hd"] == round(1e6 * h[-1] / w["pop"])
        assert r["diabetic"] == round(100 * h[0] / h[-1])
        death = raw["regional_deaths"]["regions"][i]
        cv = raw["regional_cvd_inf"]["regions"][i]
        for key, n in zip(("gu", "diabetes", "hypertension", "heart", "infection"),
                          (death["genitourinary"], death["diabetes"], death["hypertensive"],
                           cv["circulatory"], sum(cv[x] for x in ("infectious", "influenza", "other_alri", "pneumonia", "covid")))):
            assert r[key] == round(1e5 * n / w["pop"], 1)
    assert model["region"]["Philippines"]["hd"] == 342
    assert model["region"]["Philippines"]["doctors"] == 11.7
    assert model["region"]["Philippines"]["children"] == 5.6



def validate_explorer(page, engine, folder):
    page.goto(URL + "?region=central-visayas&compare=central-luzon#ob-local")
    page.get_by_text("Explore these locations on the map", exact=True).click()
    ex = page.locator("#ob-explore")
    controls = {k: ex.locator(f'select[name="{k}"]') for k in ("level", "series", "place", "peer", "start", "end")}
    pick = lambda k, v: controls[k].select_option(v)
    values = lambda: ex.locator(".ex-table tbody td").evaluate_all("els=>els.map(e=>e.firstChild.textContent)")
    assert values()[-2:] == ["291", "488"]
    assert ex.locator(".ex-map").is_visible()
    assert ex.locator(".ex-all button").count() == 17
    assert ex.locator(".ex-atlas .ex-selected").count() == 4
    geometry = ex.evaluate("""el=>Array.from(el.querySelectorAll('path[data-region]'),p=>[p.dataset.area,p.dataset.region])""")
    assert ["Sulu","19"] in geometry and ["Basilan","9"] in geometry and ["Basilan","19"] in geometry
    assert ["Negros Occidental","6"] in geometry and ["Negros Oriental","7"] in geometry and ["Siquijor","7"] in geometry
    assert all(len(p)==2 for p in geometry)
    assert "2024 census" in ex.locator(".ex-note").inner_text()
    ex.get_by_role("button", name="Count", exact=True).click()
    assert values()[-2:] == ["2,401", "6,337"]
    pick("start","2023")
    pick("end","2024")
    assert values() == ["2,376", "6,161", "2,224", "5,874"]
    page.reload()
    assert values() == ["2,376", "6,161", "2,224", "5,874"]
    page.go_back()
    assert controls["end"].input_value() == "2025"
    page.go_forward()
    assert controls["end"].input_value() == "2024"
    pick("start","2025")
    assert values() == ["2,401","6,337"]
    pick("place","Bangsamoro Autonomous Region")
    assert "BARMM" in ex.locator(".ex-note").inner_text()
    for series in ("older","children","doctors","gu","heart","hypertension","infection","diabetes"):
        pick("series",series)
        assert not controls["start"].is_visible()
        assert not ex.locator(".ex-missing").count()
        assert "NaN" not in ex.inner_text() and "Infinity" not in ex.inner_text()
        if series=="children":
            pick("place","Caraga")
            assert values()[0] == "0"
    pick("level","province")
    assert controls["series"].input_value()=="centers"
    pick("place","Batanes")
    assert values()==["52.8","16.5"]
    assert not ex.locator(".ex-missing").count()
    ex.locator(".ex-all summary").click()
    ex.locator(".ex-all button").filter(has_text="Sulu").click()
    assert values()[0]=="0"
    assert ex.locator(".ex-atlas .s0").count()==5
    pick("level","national")
    assert not ex.locator(".ex-map").is_visible() and not controls["place"].is_visible()
    for key, last in (("total","38,143"), ("hd_total","37,566"), ("pd_total","577"), ("who","31,387"), ("glucose","8.5%")):
        pick("series",key)
        assert values()[-1] == last, (key,values())
        assert not ex.locator(".ex-modes").is_visible()
    assert "percentage points" in ex.locator(".ex-change").inner_text()
    page.goto(URL+"?series=entries&area=central-visayas&against=central-luzon#ob-explore")
    model=json.loads(page.locator("#ob-data").text_content())
    layers=model["explore"]["layers"]
    assert set(model["explore"]["regions"].values()) == set(model["codes"])
    for key, layer in layers.items():
        if layer["level"] == "national":
            continue
        for year, rows in layer["years"].items():
            assert set(rows)==set(model[layer["level"]])
            if year!=max(layer["years"]):
                continue
            for name,(count,base) in rows.items():
                metric={"entries":"hd","centers":"density"}.get(key,key)
                assert round(layer["scale"]*count/base,0 if key in ("entries","all_entries") else 1)==model[layer["level"]][name][metric],(key,name)
    for mode in ("dark","dim","epaper","light"):
        page.evaluate("m=>localStorage.setItem('wgmr-theme-mode',m)",mode)
        page.reload()
        for w in WIDTHS:
            page.set_viewport_size(dict(width=w,height=900))
            assert page.evaluate("document.documentElement.scrollWidth<=innerWidth"), (mode,w)
            assert ex.evaluate("""el=>[...el.querySelectorAll('.ex-layout,.ex-controls,.ex-table,.ex-bars,.ex-table td')].every(x=>x.scrollWidth<=x.clientWidth+1)"""), (engine,mode,w)
            if w in (320,768,1280) and mode in ("dark","light"):
                ex.locator(".ex-layout").evaluate("el=>el.scrollIntoView({behavior:'instant'})")
                page.screenshot(path=folder/f"map-{engine}-{mode}-{w}.png")
    ex.get_by_text("Open location report · latest figures").click()
    assert "Central Luzon" in page.locator(".ob-report thead").inner_text()
    page.goto(URL+"?series=entries&area=cebu&to=2010#ob-explore")
    assert "unavailable" in ex.locator(".ex-notice").inner_text()
    assert not page.evaluate("""()=>Array.from(document.querySelectorAll('[id]'),e=>e.id).filter((id,i,a)=>id.startsWith('ex-')&&a.indexOf(id)!==i)""")
    print(engine, "explorer passed", flush=True)


def validate_charts(page):
    page.goto(URL)
    loc = page.locator
    assert loc("#about-data .hs-how").count() == 5
    assert loc(".ob-navgrid button").count() == 7
    assert loc(".ob-chart").count() == 38
    assert loc(".hs-table").count() == 23  # Provincial table is unwrapped.
    assert not loc(".hs-card > .hs-src,.hs-card > .hs-srcrow").count()
    assert page.evaluate("""()=>Array.from(document.querySelectorAll('.ob-chart')).every(c=>{
        const [title,caption,figure,table,tools]=c.children;
        const footer=c.querySelector('.ob-chart-foot');
        return title.matches('h3') && caption.matches('.cap') && figure.matches('.ob-figure') &&
          table.matches('.ob-chart-table') && table.hidden && table.querySelector('tbody tr') &&
          tools.children.length===4 && footer.querySelectorAll('.ob-source').length===1 &&
          footer.querySelectorAll('.ob-badge').length>=1 && footer.querySelector('.ob-warning') &&
          !footer.querySelector('.ob-source').open;
    })""")
    pair=loc("#causes .ob-chart")
    first,second=pair.nth(0),pair.nth(1)
    first.locator(".ob-chart-tools button").first.press("Enter")
    second.locator(".ob-chart-tools button").nth(1).click()
    assert first.locator(".ob-note").is_visible() and first.locator(".ob-figure").is_visible()
    assert second.locator(".ob-chart-table").is_visible() and second.locator(".ob-figure").is_hidden()
    assert "14,953" in second.locator(".ob-chart-table").inner_text()
    second.locator(".ob-source summary").click()
    assert "GBD" in second.locator(".ob-source p").first.inner_text()
    first.locator(".ob-badge summary").nth(1).click()
    assert first.locator(".ob-badge p").nth(1).is_visible()
    page.evaluate("""()=>document.querySelectorAll('.ob-chart-tools button:nth-child(2)').forEach(b=>{
        if(b.getAttribute('aria-expanded')==='false')b.click()
    })""")
    assert loc(".ob-chart-table:visible").count()==38
    for width in WIDTHS:
        page.set_viewport_size(dict(width=width,height=950))
        assert page.evaluate("document.documentElement.scrollWidth<=innerWidth"),width
    page.set_viewport_size(dict(width=1280,height=950))


def validate_access(page, engine, folder):
    loc = page.locator
    page.goto(URL + "?lang=fil&view=simple#explore-statistics")
    assert loc("#explore-statistics + #about-data").count() == 1
    assert loc(".ob-brief p[lang=fil]").count() == 17
    assert loc(".ob-note p[lang=fil]").count() == 38
    assert loc("#compare .ob-brief").is_visible()
    assert "18.5%" in loc("#compare .ob-brief p").inner_text()
    # Each card's headline figure must agree with the recorded Filipino summary beside it.
    assert loc(".ob-headline").evaluate_all("""els=>els.length===17&&els.every(e=>{
      const text=e.parentElement.querySelector('p').textContent;
      return e.textContent.match(/[\\d.,]+/g).every(n=>text.includes(n));})""")
    assert loc("#diabetes .ob-headline").inner_text() == "3 sa 10" and loc("#diabetes .ob-headlabel").is_hidden()
    loc(".ob-start").click()
    for width in WIDTHS:
        page.set_viewport_size(dict(width=width,height=960))
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    for i, target in enumerate(["questions","local","explore","learn","research"]):
        assert loc("#ob-tour b").inner_text().startswith(f"{i+1} / 5")
        loc("#ob-tour a").click()
        assert loc(f"#ob-{target}[open]").count() == 1
        loc(f"#ob-{target} .ob-return").click()
        loc("#ob-tour button").nth(1).click()
    assert loc("#ob-tour").is_hidden()
    for phrase, key in [("altapresyon", "risk-chart-1"), ("gastos sa dialysis", "economics-chart-2"),
                        ("sakit sa bato", "compare-chart-1")]:
        loc("#explore-statistics input").first.fill(phrase)
        assert loc(".ob-results a").first.get_attribute("href") == "#"+key, phrase
    loc("#ob-clear").click()
    loc(".ob-languages button").first.click()
    assert "lang=fil" not in page.url
    page.go_back()
    assert loc(".ob-languages button").last.get_attribute("aria-pressed") == "true"
    page.goto(URL + "?lang=fil&view=simple#compare-chart-1")
    loc("#compare .ob-chart-tools button:first-child").first.press("Enter")
    assert "Indonesia" in loc("#compare .ob-note p").first.inner_text()
    loc(".ob-audio").click()
    player = loc("#ob-recordings")
    assert player.is_visible()
    assert player.locator("select").last.locator("option").count() == 17
    for voice in ("Blessica", "Angelo"):
        player.locator("select").first.select_option(voice)
        for option in player.locator("select").last.locator("option").all():
            player.locator("select").last.select_option(option.get_attribute("value"))
            path = player.locator("audio").get_attribute("src")
            assert path.startswith("/audio/observatory/taglish-")
            assert path.endswith(voice + ".mp3") and (ROOT / path.lstrip("/")).is_file()
    loc(".ob-languages button").first.click()
    assert player.is_hidden()
    page.goto(URL + "#ob-listen")
    loc(".rcm-tts-launch").wait_for()
    assert loc("#ob-listen section").count() == 17
    sentences = page.evaluate("rcmListenSentences()")
    assert "How common is kidney disease?" in sentences and "Where are dialysis centers?" in sentences
    page.once("dialog", lambda dialog: dialog.dismiss())
    loc(".rcm-tts-launch").click()
    page.wait_for_function("/paused/i.test(document.querySelector('.rcm-tts-status').textContent)")
    assert loc(".rcm-tts-voice option").all_text_contents() == ["Eng · Lessac (female)", "Eng · Ryan (male)"]
    loc(".ob-audio").click()
    assert loc(".rcm-tts-bar").is_hidden()
    print(engine, "access passed", flush=True)


def validate_research(page, engine, folder):
    import csv
    import xml.etree.ElementTree as ET
    loc = page.locator
    page.goto(URL + "?series=entries&area=central-visayas&against=central-luzon#ob-explore")
    box = loc("#ob-explore .ob-export")
    box.locator("summary").click()
    box.locator("select").first.wait_for()
    assert loc("#ob-research > label option").count() == 38
    def export(box, label, name):
        with page.expect_download(timeout=8000) as info:
            box.get_by_role("button", name=label, exact=True).click()
        path = folder / name
        info.value.save_as(path)
        return path
    def read_csv(path):
        with path.open(encoding="utf-8-sig", newline="") as file:
            return list(csv.DictReader(file))
    rows = read_csv(export(box, "CSV", "comparison.csv"))
    assert len(rows)==8 and rows[-2]["Count"]=="2401" and rows[-2]["Value"]=="291"
    assert "central-visayas" in rows[0]["URL"] and "BARMM" in rows[0]["Limitations"]
    svg = ET.parse(export(box, "SVG", "comparison.svg"))
    assert svg.find(".//{http://www.w3.org/2000/svg}path") is not None
    for label,name in [("PNG","comparison.png"),("Download share card","card.png")]:
        path = export(box,label,name)
        assert path.read_bytes().startswith(b"\x89PNG") and path.stat().st_size>10000
    box.locator("select").last.select_option(label="Vancouver")
    assert "[cited " in box.locator(".ob-citation").inner_text()
    box.get_by_text("Add to report",exact=True).click()
    page.get_by_text("Count",exact=True).first.click()
    builder=loc("#ob-research")
    loc('.ob-navgrid [aria-controls="ob-research"]').click()
    builder.get_by_text("Add chart",exact=True).click()
    assert builder.locator("li").count()==2
    for width in WIDTHS:
        page.set_viewport_size(dict(width=width,height=950))
        assert page.evaluate("document.documentElement.scrollWidth<=innerWidth"),width
    page.evaluate("window.print=()=>{}")
    builder.get_by_text("Print report or save as PDF").click()
    assert "291" in loc("#ob-print article").first.text_content()
    if engine=="chromium":
        page.pdf(path=folder / "custom.pdf",format="A4",margin=dict.fromkeys(["top","bottom","left","right"],"14mm"))
    page.evaluate("window.dispatchEvent(new Event('afterprint'))")
    builder.get_by_text("Remove").first.click()
    assert builder.locator("li").count()==1
    prov=loc("#provinces .ob-export").first
    loc('#provinces .ob-chart-tools button:nth-child(3)').first.click()
    export(prov,"PNG","provinces.png")
    areas=read_csv(export(prov,"CSV","areas.csv"))
    assert any(r["Label"]=="Batanes" and r["Population"]=="18937" for r in areas)
    assert len(areas)==len(json.loads(loc("#ob-data").text_content())["province"])-1
    page.evaluate("document.querySelectorAll('.ob-chart-tools button:nth-child(3)').forEach(b=>{if(b.getAttribute('aria-expanded')==='false')b.click()})")
    page.wait_for_function("document.querySelectorAll('.hs-sec .ob-export label:first-of-type select option:checked').length===38")
    assert loc(".hs-sec .ob-export").count()==38
    assert "HemodialysisKidney" not in loc("#philhealth").locator(".ob-export").nth(1).text_content()
    page.goto(URL+"?region=central-visayas&compare=central-luzon#ob-local")
    page.get_by_text("Add location report",exact=True).click()
    page.get_by_text("View report builder",exact=True).click()
    assert "Central Visayas" in builder.locator("li").inner_text()
    print(engine,"research passed",flush=True)


def check(browser, engine, folder):
    errors = []
    page = browser.new_page(reduced_motion="reduce")
    page.set_default_timeout(4500)
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.route("**/*", local)
    page.goto(URL)
    loc = page.locator
    # First visit opens in Simple view; the checks below read the charts, so
    # they run with Detailed remembered as the visitor's choice.
    assert loc("body.ob-simple").count()
    assert loc(".ob-switch button").first.get_attribute("aria-pressed") == "true"
    page.evaluate("localStorage.setItem('rcm-observatory-view','detailed')")
    page.goto(URL)
    assert not loc("body.ob-simple").count()
    validate_data(page)
    validate_access(page, engine, folder)
    validate_research(page, engine, folder)
    validate_explorer(page, engine, folder)
    page.goto(URL)
    assert loc(".ob-note").count() == loc(".hs-card .ob-quality").count() == loc(".hs-sec h3").count() == 38
    validate_charts(page)
    page.goto(URL)
    # Simple view is the default; a Detailed choice is remembered across visits.
    page.evaluate("localStorage.removeItem('rcm-observatory-view')")
    page.goto(URL)
    assert loc(".ob-switch button").first.get_attribute("aria-pressed") == "true"
    assert loc("body.ob-simple").count() and not loc("#risk h3").first.is_visible()
    loc(".ob-switch button").last.click()
    page.goto(URL)
    assert loc(".ob-switch button").last.get_attribute("aria-pressed") == "true"
    assert loc("#risk h3").first.is_visible()
    page.goto(URL + "?view=simple#risk-chart-1")
    assert loc("#risk-chart-1").is_visible()
    loc(".ob-switch button").first.click()
    assert not loc("#risk h3").first.is_visible()
    loc('.ob-navgrid [aria-controls="ob-questions"]').click()
    loc(".ob-questions a").first.click()
    page.wait_for_url("**#compare")
    loc("#compare .ob-brief button").click()
    assert loc("#compare h3").first.is_visible()
    search = loc(".ob-find input")
    loc("#ob-ask").click()
    loc("#ob-examples button").first.click()
    assert "Cebu" in loc(".ob-answer strong").inner_text()
    for query, expected in [
        ("How many kidney doctors in BARMM?", "Zero listed does not prove absence"),
        ("How many dialysis centers are in Sulu?", "0 listed"),
        ("Ilang sentro ng dialysis sa Cebu?", "Cebu"),
        ("How common is CKD in the Philippines?", "GBD"),
        ("How many people were on dialysis in 2024?", "preliminary"),
        ("What is the population of Batanes?", "PSA"),
        ("How much does dialysis cost?", "PIDS"),
    ]:
        search.fill(query)
        assert expected in loc(".ob-answer").inner_text()
        assert loc(".ob-answer .ob-source").count() == 1
        assert loc(loc(".ob-answer a").first.get_attribute("href")).count() == 1
        assert query not in page.url
    for query in ("How many dialysis centers in Cebu City?", "How many dialysis centers in Cebu in 2018?",
                  "How many kidney doctors in Cebu?", "How common is CKD in NCR?"):
        search.fill(query)
        assert "No matching figure" in loc(".ob-answer").inner_text()
    search.fill("Do I have CKD?")
    assert "personal medical" in loc(".ob-answer").inner_text()
    for q, expected in QUERIES.items():
        search.fill(q)
        value = loc(".ob-results a").first.text_content()
        assert value.startswith(expected), (q, value)
    search.fill("zzzzzzz")
    assert "No matches" in loc(".ob-status").text_content()
    search.press("Escape")
    assert not search.input_value()
    search.fill("blood pressure measured")
    search.press("Enter")
    loc("#risk-chart-3").wait_for()
    loc("#risk .ob-chart-tools button:first-child").first.click()
    assert loc("#risk .ob-note p").first.is_visible()
    loc("#risk .ob-badge summary").first.press("Enter")
    assert loc("#risk .ob-badge p").first.is_visible()
    loc("#risk .ob-note a").first.click()
    loc("#why-points p").wait_for()
    search.fill("Cebu")
    search.press("ArrowDown")
    page.keyboard.press("Enter")
    loc(".ob-report table").wait_for()
    assert "province=cebu" in page.url and loc("[data-measure]").count() == 3
    page.goto(URL + "?region=central-visayas&compare=national")
    report = loc(".ob-report")
    assert "4% below" in report.inner_text() and "16% below" in report.inner_text()
    assert "0.5 percentage points above" in report.inner_text()
    assert loc("[data-measure]").count() == 15
    selects = loc("#ob-local select")
    primary, other, metric = [selects.nth(i) for i in (1, 2, 3)]
    primary.select_option("Western Visayas")
    other.select_option("National Capital Region")
    assert loc(".ob-second").count()
    metric.select_option("children")
    saved = page.url
    assert "compare=national-capital-region" in saved and "indicator=children" in saved
    page.reload()
    assert loc("[data-measure]").count() == 1 and primary.input_value() == "Western Visayas"
    primary.select_option("Caraga")
    assert "0 listed" in report.inner_text()
    page.go_back()
    assert primary.input_value() == "Western Visayas"
    page.go_forward()
    assert primary.input_value() == "Caraga"
    other.select_option("Caraga")
    assert other.input_value() == "Philippines" and "different" in loc(".ob-message").text_content()
    primary.select_option("Bangsamoro Autonomous Region")
    assert "gaps in death registration" in report.inner_text()
    page.goto(URL + "?region=negros-island-region")
    assert "unavailable" in loc(".ob-message").text_content()
    page.goto(URL + "?province=batanes")
    assert "52.8" in report.inner_text() and "small population" in report.inner_text()
    primary.select_option("Sulu")
    assert "0 listed" in report.inner_text()
    loc("#ob-reset").click()
    assert not primary.input_value() and not loc(".ob-report table").count()
    loc('.ob-navgrid [aria-controls="ob-visual"]').click()
    loc("#ob-visual select").select_option(index=4)
    assert loc(".ob-grid .filled").count() == 25
    page.reload()
    assert loc(".ob-grid .filled").count() == 25
    page.goto(URL + "?view=simple&region=western-visayas&compare=national-capital-region#ages-chart-1")
    loc("#ages-chart-1").wait_for()
    assert loc("body.ob-simple").count()
    page.goto(URL + "?view=detailed&region=central-visayas&compare=western-visayas#ob-local")
    for mode in ("light", "dark", "dim", "epaper"):
        page.evaluate("m=>localStorage.setItem('wgmr-theme-mode',m)", mode)
        page.reload()
        assert loc("html").get_attribute("data-theme-mode") == mode
        for width in WIDTHS:
            page.set_viewport_size(dict(width=width, height=850))
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), (engine, mode, width)
            assert page.evaluate("""()=>[...document.querySelectorAll('.ob-report table,.ob-report td,.ob-panel,.ob-switch')].every(e=>e.scrollWidth<=e.clientWidth+1)"""), (mode,width)
            if width in (320, 390, 1280):
                loc("#ob-local").evaluate("el=>el.scrollIntoView({behavior:'instant'})")
                page.screenshot(path=folder / f"{engine}-{mode}-{width}.png")
    page.get_by_text("Copy report link", exact=True).click()
    assert loc(".ob-feedback").count()
    page.evaluate("window.print=()=>{}")
    page.get_by_text("Print or save as PDF", exact=True).click()
    page.emulate_media(media="print")
    assert loc("#ob-print").is_visible() and not loc(".hs-main").is_visible()
    assert loc("#ob-print .ob-logo").evaluate("img=>img.naturalWidth>0")
    assert "renalcarematters.com/health-statistics" in loc("#ob-print").inner_text()
    if engine == "chromium":
        page.pdf(path=folder / "report.pdf", format="A4", margin=dict.fromkeys(["top","bottom","left","right"], "14mm"))
    assert not page.evaluate("""()=>[...document.querySelectorAll('a[href^="#"]')].filter(a=>a.hash&&!document.getElementById(a.hash.slice(1))).map(a=>a.hash)""")
    assert not errors, errors
    page.close()
    plain = browser.new_page(java_script_enabled=False)
    plain.route("**/*", local)
    plain.goto(URL)
    assert plain.locator(".hs-sec h3").count() == 38 and plain.locator("#sources").is_visible()
    plain.close()
    print(engine, "passed", flush=True)


if __name__ == "__main__":
    import sys
    with TemporaryDirectory() as tmp, sync_playwright() as pw:
        folder = Path(sys.argv[1] if len(sys.argv) > 1 else tmp)
        folder.mkdir(exist_ok=True, parents=True)
        for engine in ("chromium", "webkit"):
            with getattr(pw, engine).launch() as browser:
                check(browser, engine, folder)
