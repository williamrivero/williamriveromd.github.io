"""Run with Python Playwright against a locally served generated site."""
import re
import sys
from urllib.parse import urlsplit

from playwright.sync_api import expect, sync_playwright


def check(browser, base, width):
    page = browser.new_page(viewport={"width": width, "height": 850}, service_workers="block")
    page.set_default_timeout(5000)
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("console", lambda msg: errors.append(msg.text) if msg.type == "error"
            and msg.text.startswith(("drug-v2", "Dosis clinical navigation", "Dosis reading view")) else None)

    def route(request):
        url = urlsplit(request.request.url)
        if url.netloc != urlsplit(base).netloc:
            return request.abort()
        if url.path.startswith("/drugs/") and "." not in url.path and not url.path.endswith("/"):
            return request.continue_(url=url._replace(path=url.path + ".html").geturl())
        request.continue_()

    page.route("**/*", route)
    page.goto(base + "/drugs/")
    def sticky_search(selector):
        page.evaluate("window.scrollTo({top:2400,behavior:'instant'})")
        page.wait_for_function("scrollY>1000")
        field = page.locator(selector)
        expect(field).to_be_in_viewport()
        box = field.bounding_box()
        header = page.locator("header.site-header").bounding_box()
        assert header["height"] <= box["y"] <= header["height"] + 18, box
        return field

    search = page.locator("#dd-sq")
    first = page.locator("#dd-results li").first
    expect(page.locator(".dv-layout")).to_be_hidden()
    tiles = page.locator(".dr-resource-grid > *")
    expect(tiles).to_have_count(24)
    expect(tiles.last).to_be_visible()
    grids = page.locator(".dr-resource-grid")
    assert grids.evaluate_all("rows => rows.map(row => row.childElementCount)") == [12, 6, 3, 3]
    assert grids.first.evaluate("row => getComputedStyle(row).gridTemplateColumns.split(' ').length") == (2 if width <= 1024 else 3)
    picker = page.locator(".dr-picker")
    for title, term, destination in [
        ("Dialysis", "meropenem", "/drugs/meropenem#kd-hd"),
        ("Drug prices", "metformin", "/drugs/metformin#formulary"),
        ("Kidney dosing", "apixaban", "/drugs/apixaban#kidney-dosing"),
        ("Philippine products", "Eliquis", "/drugs/apixaban#products"),
    ]:
        grids.get_by_text(title, exact=True).click()
        if title == "Dialysis":
            picker.get_by_text("Hemodialysis", exact=True).click()
        picker.locator("input").fill(term)
        link = picker.locator(f'a[href="{destination}"]')
        expect(link).to_be_visible()
        if title == "Dialysis":
            expect(link).to_contain_text("NO DATA")
            picker.locator("input").fill("metformin")
            expect(picker.locator('a[href="/drugs/metformin#kd-hd"]')).to_contain_text("Avoid")
        picker.get_by_label("Close").click()
    grids.get_by_text("Conditions", exact=True).click()
    picker.get_by_text("CKD anemia", exact=True).click()
    expect(page.locator("#dd-results")).to_contain_text("Epogen")
    search.fill("apixaban")
    expect(tiles.first).to_be_hidden()
    expect(first).to_contain_text("Apixaban")
    search.fill("")
    expect(page.locator(".dv-layout")).to_be_hidden()
    expect(tiles.first).to_be_visible()
    page.locator(".dr-browse").click()
    expect(page.locator(".tile").first).to_be_visible()
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    # A variant and its brand must remain discoverable via their primary group.
    for query in ("Aceite alcamforado", "Camphor", "DRHR-200"):
        page.locator("header input").fill(query)
        page.locator('[data-id="aceite-de-alcamporado"]').click()
        expect(page.locator('.preview a[href="/drugs/aceite-alcamforado.html#products"]')).to_be_visible()
    page.get_by_role("link", name="All filters").click()
    expect(tiles.first).to_be_hidden()
    expect(page.locator(".dv-layout")).to_be_visible()
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    if width < 600:
        page.locator("#dv-cats").click()
        expect(page.locator("#dv-side")).to_be_visible()
        page.keyboard.press("Escape")
    page.wait_for_function("document.documentElement.scrollHeight > innerHeight + 1000")
    sticky_search("#dd-sq")
    for query, expected in [
        ("Meformin", "Metformin"), ("apixabn", "Possible spelling"),
        ("metformin", "Metformin"), ("Eliqusi", "Possible spelling"), ("Eliquis", "brand: Eliquis")
    ]:
        search.fill(query)
        expect(first).to_contain_text(expected)
        expect(first.locator("a").first).to_have_attribute("href", re.compile(
            ("metformin" if "formin" in query else "apixaban") + r"(\.html)?$"))
    expect(first).to_be_in_viewport()
    assert first.bounding_box()["y"] >= search.bounding_box()["y"] + search.bounding_box()["height"]
    search.press("ArrowDown")
    search.press("Enter")
    expect(page.locator("h1")).to_have_text("Apixaban")
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    field = sticky_search("#dn-q")
    field.fill("metformin")
    option = page.locator("#dn-res li").first
    expect(option).to_contain_text("Metformin")
    expect(option).to_be_in_viewport()
    assert option.bounding_box()["y"] >= field.bounding_box()["y"] + field.bounding_box()["height"]
    field.press("Escape")
    expect(option).not_to_be_visible()
    expect(page.locator("#boxed-warning")).to_be_visible()
    expect(page.locator(".dc-overview")).to_be_visible()
    expect(page.locator(".dc-regimens > li")).to_have_count(4)
    page.locator(".dc-choices a").first.click()
    expect(page.locator('.dc-overview [aria-live="polite"]')).to_contain_text("5 mg twice daily")
    page.get_by_text("Full dosing context", exact=True).click()
    expect(page.locator("#adult-regimen-1")).to_be_in_viewport()
    page.locator("#dosing-adult > .dc-picker").select_option(index=2)
    expect(page.locator("#adult-regimen-2")).to_be_in_viewport()
    expect(page.locator("#label-dosage-and-administration")).to_be_hidden()
    page.locator("#dosing-adult .dr-original").click()
    page.locator("#label-dosage-and-administration .dc-picker").select_option(index=1)
    expect(page.locator("#label-dosage-and-administration details").first).to_have_attribute("open", "")
    page.locator('.dosis-links a[href="#kidney-dosing"]').click()
    page.locator('.dc-settings a[href="#kd-hd"]').click()
    expect(page.locator("#kd-hd")).to_be_in_viewport()
    page.locator("#kd-hd .dc-evidence summary").click()
    expect(page.locator("#kd-hd .dc-evidence p").first).to_be_visible()
    page.locator('.dosis-links a[href="#products"]').click()
    expect(page.locator("#dd-product-maker")).to_be_visible()
    rows = page.locator("#dd-products tbody tr:visible")
    total = rows.count()
    page.select_option("#dd-product-maker", index=1)
    assert 0 < rows.count() < total
    page.fill("#dd-q", "ZZZ-no-brand-matches")
    expect(page.locator("#dd-empty")).to_be_visible()
    page.locator("#products").get_by_role("button", name="Clear filters").click()
    expect(rows).to_have_count(total)
    page.select_option("#dd-product-form", index=1)
    assert 0 < rows.count() < total
    page.locator(".dd-favbtn").first.click()
    page.locator('.dosis-links a[href="#kidney-dosing"]').click()
    expect(page.locator("#kidney-dosing")).to_be_in_viewport()
    if width < 600:
        page.locator("#dv-secbtn").click()
        expect(page.locator("#dv-secsheet")).to_be_visible()
        page.keyboard.press("Escape")
    page.goto(base + "/drugs/")
    page.locator(".dr-browse").click()
    expect(page.locator(".tile").first).to_be_visible()
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    page.get_by_role("link", name="All filters").click()
    for tab in ("fav", "rec", "search"):
        page.locator('[data-q="' + tab + '"]').click()
        expect(page.locator("#dv-shelf")).to_contain_text("Apixaban")
    page.get_by_text("Clear searches", exact=True).click()
    expect(page.locator("#dv-shelf")).not_to_contain_text("Apixaban")
    page.goto(base + "/drugs/metformin.html")
    expect(page.locator(".dr-mode")).to_be_visible()
    expect(page.locator("#clinical-overview")).not_to_contain_text("P.T merck")
    expect(page.locator("#formulations .dd-formulation:visible")).to_have_count(0)
    row = page.locator("#formulations > .dr-row")
    expect(row).to_have_attribute("aria-expanded", "false")
    row.click()
    expect(row).to_have_attribute("aria-expanded", "true")
    page.locator(".dr-form").select_option(index=1)
    expect(page.locator("#formulations .dd-formulation:visible")).to_have_count(1)
    page.get_by_role("button", name="Full monograph", exact=True).click()
    assert page.locator("#formulations .dd-formulation:visible").count() > 1
    expect(page.locator("#clinical-overview")).to_contain_text("Kidney dosing")
    page.goto(base + "/drugs/4-dichlorobenzyl-alcohol-amylmetacresol.html")
    expect(page.locator("#clinical-overview")).to_contain_text("No reviewed RCM regimen")
    expect(page.locator("#clinical-overview")).to_contain_text("PH products")
    page.goto(base + "/drugs/aceclofenac.html")
    expect(page.locator(".dd-retail").first).to_contain_text("Retail listing range")
    assert not errors, errors
    page.close()
    print(width, "passed")


if __name__ == "__main__":
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for width in [390, 1350]:
            check(browser, sys.argv[1].rstrip("/"), width)
        browser.close()
