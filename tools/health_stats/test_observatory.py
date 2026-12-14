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


def check(browser, engine, folder):
    errors = []
    page = browser.new_page(reduced_motion="reduce")
    page.set_default_timeout(4500)
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.route("**/*", local)
    page.goto(URL)
    loc = page.locator
    validate_data(page)
    assert loc(".ob-note").count() == loc(".hs-card .ob-quality").count() == loc(".hs-sec h3").count() == 37
    assert page.evaluate("""()=>Array.from(document.querySelectorAll('.hs-sec h3')).every(h=>{
        const after = h.nextElementSibling;
        return (after.matches('.cap')?after.nextElementSibling:after).matches('.ob-note')
    })""")
    assert loc(".ob-switch button").last.get_attribute("aria-pressed") == "true"
    loc(".ob-switch button").first.click()
    assert not loc("#risk h3").first.is_visible()
    loc(".ob-questions summary").click()
    loc(".ob-questions a").first.click()
    page.wait_for_url("**#compare")
    loc("#compare .ob-brief button").click()
    assert loc("#compare h3").first.is_visible()
    search = loc(".ob-find input")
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
    loc("#risk .ob-note summary").first.click()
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
    assert loc("[data-measure]").count() == 14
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
    loc("#ob-visual summary").click()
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
    assert plain.locator(".hs-sec h3").count() == 37 and plain.locator("#sources").is_visible()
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
