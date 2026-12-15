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

    def route(request):
        url = urlsplit(request.request.url)
        if url.netloc != urlsplit(base).netloc:
            return request.abort()
        if url.path.startswith("/drugs/") and "." not in url.path and not url.path.endswith("/"):
            return request.continue_(url=url._replace(path=url.path + ".html").geturl())
        request.continue_()

    page.route("**/*", route)
    page.goto(base + "/drugs/")
    search = page.locator("#dd-sq")
    first = page.locator("#dd-results li").first
    expect(page.locator(".dv-layout")).to_be_visible()
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    if width < 600:
        page.locator("#dv-cats").click()
        expect(page.locator("#dv-side")).to_be_visible()
        page.keyboard.press("Escape")
    for query, expected in [
        ("Meformin", "Metformin"), ("apixabn", "Possible spelling"),
        ("metformin", "Metformin"), ("Eliqusi", "Possible spelling"), ("Eliquis", "brand: Eliquis")
    ]:
        search.fill(query)
        expect(first).to_contain_text(expected)
        expect(first.locator("a").first).to_have_attribute("href", re.compile(
            ("metformin" if "formin" in query else "apixaban") + r"(\.html)?$"))
    search.press("ArrowDown")
    search.press("Enter")
    expect(page.locator("h1")).to_have_text("Apixaban")
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    page.locator(".dd-favbtn").first.click()
    page.locator('.dosis-links a[href="#kidney-dosing"]').click()
    expect(page.locator("#kidney-dosing")).to_be_in_viewport()
    if width < 600:
        page.locator("#dv-secbtn").click()
        expect(page.locator("#dv-secsheet")).to_be_visible()
        page.keyboard.press("Escape")
    page.goto(base + "/drugs/")
    for tab in ("fav", "rec", "search"):
        page.locator('[data-q="' + tab + '"]').click()
        expect(page.locator("#dv-shelf")).to_contain_text("Apixaban")
    page.get_by_text("Clear searches", exact=True).click()
    expect(page.locator("#dv-shelf")).not_to_contain_text("Apixaban")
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
