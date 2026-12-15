"""Run from repo root with Playwright and path to axe-core 4.10.3 axe.min.js."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
from pathlib import Path
from urllib.parse import urlsplit
import sys
from playwright.sync_api import sync_playwright

DRUGS = 'apixaban metformin meropenem vancomycin insulin-glargine tacrolimus empagliflozin amlodipine-valsartan'.split()


class Site(SimpleHTTPRequestHandler):
    def translate_path(self, path):
        p = super().translate_path(path)
        return p + '.html' if Path(p + '.html').is_file() else p

    def log_message(self, *args):
        pass


def run(browser, base, axe):
    ctx = browser.new_context(viewport=dict(width=390, height=844))
    page = ctx.new_page()
    page.set_default_timeout(10000)
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.add_init_script("localStorage.setItem('wgmr-theme-mode', " + repr(sys.argv[2] if len(sys.argv)>2 else 'dark') + ")")
    for slug in ['', *DRUGS]:
        page.goto(base+'/drugs/'+slug, wait_until='domcontentloaded')
        if slug:
            page.wait_for_selector('#clinical-overview')
        page.add_script_tag(path=axe)
        issues = page.evaluate("""async()=> (await axe.run(document,{runOnly:{type:'tag',
          values:['wcag2a','wcag2aa','wcag21aa']}})).violations.map(v=>
          [v.id,v.nodes.length,v.nodes[0].target,v.nodes[0].failureSummary.slice(0,160)])""")
        if issues:
            errors.append((slug, issues))
        print(slug or 'index', page.evaluate('performance.getEntriesByType("navigation")[0].domContentLoadedEventEnd'),issues,flush=True)
    page.wait_for_function('!!navigator.serviceWorker.controller')
    page.wait_for_function("async()=>!!(await caches.match('/drugs/apixaban'))")
    ctx.set_offline(True)
    for slug in ['', *DRUGS]:
        page.goto(base+'/drugs/'+slug)
        page.wait_for_selector('#clinical-overview' if slug else '[data-ml=open]')
        print('offline',slug,flush=True)
    page.locator('[data-dr=list]:visible, [data-ml=open]:visible').first.click()
    page.fill('#ml-query','Eliquis')
    page.locator('[data-pick=apixaban]').click()
    page.wait_for_selector('.ml-row')
    page.click('[data-ml=kidney]')
    page.wait_for_selector('.ml-entry')
    page.evaluate("""async()=> {
        const cache=await caches.open('legacy-test');
        await cache.put('/drugs/old-entry',new Response('<section id="kidney-dosing">delegated to Claude</section>',
          {headers:{'Content-Type':'text/html'}}));
    }""")
    page.goto(base+'/drugs/old-entry')
    page.wait_for_selector('h1:text("Refresh this monograph")')
    ctx.close()
    assert not errors, errors

    # Simulate a rejected dataset request separately from service worker caching.
    page = browser.new_page(service_workers='block')
    page.set_default_timeout(8000)
    requests = []
    def reject(route):
        requests.append(route.request.url)
        route.fulfill(status=403, body='Unavailable')
    page.route('**/medication-review*.json', reject)
    page.goto(base+'/drugs/')
    page.click('[data-ml=open]')
    page.fill('#ml-query','Eliquis')
    page.click('[data-pick=apixaban]')
    assert not requests
    page.click('[data-ml=kidney]')
    page.wait_for_selector('.ml-body [role=alert]')
    assert requests
    page.unroute('**/medication-review*.json')
    page.get_by_role('button', name='Retry').click()
    page.wait_for_selector('.ml-entry')
    print('Review recovery passed')
    page.close()


if __name__ == '__main__':
    with ThreadingHTTPServer(('127.0.0.1',0),Site) as server, sync_playwright() as pw:
        Thread(target=server.serve_forever,daemon=True).start()
        run(pw.chromium.launch(),f'http://127.0.0.1:{server.server_port}',sys.argv[1])
