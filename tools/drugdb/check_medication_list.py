"""Run against the generated site with Python Playwright and a local HTTP server."""
from pathlib import Path
from urllib.parse import urlsplit
import sys

from playwright.sync_api import expect, sync_playwright


def check(browser, base, width, output=None):
    page = browser.new_page(viewport={"width": width, "height": 920}, service_workers="block")
    page.set_default_timeout(6000)
    page.add_init_script("localStorage.setItem('wgmr-theme-mode','light')")
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("dialog", lambda d: d.accept())

    def route(r):
        url = urlsplit(r.request.url)
        if url.netloc != urlsplit(base).netloc:
            return r.abort()
        if url.path.startswith("/drugs/") and "." not in url.path and not url.path.endswith("/"):
            return r.continue_(url=url._replace(path=url.path + ".html").geturl())
        r.continue_()
    page.route("**/*", route)

    def snap(name):
        assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
        assert page.evaluate("Array.from(document.querySelectorAll('.ml-body')).every(x=>x.scrollWidth<=x.clientWidth+1)")
        if output:
            page.screenshot(path=str(output / f"{name}-{width}.png"))

    def click(key):
        page.locator(f'[data-ml="{key}"]').click()

    def add(term, slug):
        page.fill("#ml-query", term)
        page.locator(f'[data-pick="{slug}"]').click()

    page.goto(base + "/drugs/")
    click("open")
    add("Eliquis", "apixaban")
    add("Meformin", "metformin")
    expect(page.locator(".ml-row")).to_have_count(2)
    click("compare")
    expect(page.locator(".ml-comparison")).to_have_count(6)
    expect(page.locator(".ml-comparison").last).to_contain_text("₱")
    snap("Comparison")
    click("kidney")
    expect(page.locator(".ml-entry")).to_have_count(2)
    expect(page.locator('a[href="/drugs/apixaban#kd-hd"]')).to_have_count(1)
    for key in ("pd", "crrt"):
        expect(page.locator(f'a[href="/drugs/apixaban#kd-{key}"]')).to_contain_text("NO DATA")
    snap("Kidney")
    click("list")
    add("amlodipine", "amlodipine")
    add("amlodipine + valsartan", "amlodipine-valsartan")
    expect(page.locator(".ml-alert")).to_contain_text("Shared ingredient · amlodipine")
    snap("List")
    page.evaluate("""() => {
        new MutationObserver(() => {
            const frame=document.querySelector('.ml-print');
            if(frame) frame.contentWindow.print=()=>{window.printed=frame.contentDocument.body.innerText;};
        }).observe(document.body,{childList:true});
    }""")
    click("print")
    page.wait_for_function("window.printed && window.printed.includes('4 medicines')")
    expect(page.frame_locator(".ml-print").locator("body")).to_contain_text("4 medicines")
    assert "Peritoneal dialysis · NO DATA" in page.evaluate("window.printed")
    assert "Kidney guidance available" not in page.evaluate("window.printed")
    click("interactions")
    expect(page.locator("#dd-ix-sel .dd-ix-chip")).to_have_count(4)
    assert "d=" not in page.url
    click("import")
    expect(page.locator("#dd-ix-sel .dd-ix-chip")).to_have_count(4)
    click("open")
    page.locator('[data-remove="amlodipine"]').click()
    click("close")
    click("save")
    expect(page.locator('[data-ml="open"]')).to_contain_text("4")
    click("open")
    click("schedule")
    expect(page.locator("#ms-list tbody tr")).to_have_count(4)
    expect(page.locator('#ms-list [data-k="freq"]').first).to_have_value("")
    page.locator("#ms-build").click()
    expect(page.locator("#ms-out")).to_contain_text("prescribed dose and frequency")
    page.locator('#ms-list [data-k="dose"]').first.fill("Test entry")
    click("import")
    expect(page.locator('#ms-list [data-k="dose"]').first).to_have_value("Test entry")
    expect(page.locator("#ms-list tbody tr")).to_have_count(4)
    page.goto(base + "/drugs/meropenem")
    click("add")
    expect(page.locator('[data-ml="open"]')).to_contain_text("5")
    click("pair")
    expect(page.locator('[data-pair="0"]')).to_have_value("meropenem")
    click("list")
    click("clear")
    expect(page.locator(".ml-row")).to_have_count(0)
    page.reload()
    expect(page.locator('[data-ml="open"]')).to_contain_text("0")
    assert not errors, errors
    print(width, "passed")
    page.close()


if __name__ == "__main__":
    output = Path(sys.argv[2]) if len(sys.argv) > 2 else None
    if output:
        output.mkdir(exist_ok=True)
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for width in [390, 1350]:
            check(browser, sys.argv[1].rstrip("/"), width, output)
        browser.close()
