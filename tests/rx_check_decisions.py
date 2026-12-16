"""Rx Check: decisions follow the check, and bands use the unrounded number (Dr. Rivero's tests, Dec 8 2026).
Fictional data only. Run with a static server on :8765:
  python3 -m http.server 8765 &  python3 tests/rx_check_decisions.py
"""
import asyncio, sys
from playwright.async_api import async_playwright

async def main():
    bad = []
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="chrome"); ctx = await b.new_context(service_workers='block')
        await ctx.route('**/drugs/med-scheduler?*', lambda r: r.fulfill(body='<p>scheduler</p>', content_type='text/html'))
        pg = await ctx.new_page()
        await pg.goto('http://localhost:8765/drugs/rx-check.html'); await pg.wait_for_timeout(1500)
        await pg.fill('#dd-ix-ta', 'metformin 500 mg BID'); await pg.click('#dd-ix-parse'); await pg.wait_for_timeout(1500)
        await pg.evaluate("document.querySelectorAll('details.rxc-direct').forEach(d=>d.open=true)")
        await pg.fill('#rxc-age', '60')  # bands need an adult age on screen (Dec 16 2026)
        async def egfr(v):
            await pg.fill('#rxc-egfr-in', v); await pg.press('#rxc-egfr-in', 'Tab'); await pg.check('#rxc-confirm-method'); await pg.wait_for_timeout(500)
            return await pg.evaluate("[(document.querySelector('.rxc-tl')||{}).className, (document.querySelector('.rxc-kfv b')||{}).innerText]")
        r = await egfr('29.9')
        if 'l-avoid' not in r[0] or r[1] != '29.9': bad.append(('29.9 should be Avoid and shown as 29.9', r))
        r = await egfr('30')
        if 'l-adjust' not in r[0] or r[1] != '30': bad.append(('30 should be Adjust', r))
        await pg.check('.rxc-decx[data-s="metformin"][value="keep"]'); await pg.wait_for_timeout(300)
        await egfr('29.4')
        if await pg.evaluate("document.querySelectorAll('.rxc-decx:checked').length") or not await pg.evaluate("!!document.querySelector('.rxc-stale')"):
            bad.append(('Keep made at eGFR 30 should be cleared at 29.4', ''))
        await pg.click('#rxc-send'); await pg.wait_for_timeout(1500)
        if 'med-scheduler' in pg.url: bad.append(('stale decision was sent to the Med Scheduler', pg.url))
        await b.close()
    for x in bad: print('FAIL', *x)
    print('rx_check_decisions:', 4 - len(bad), 'of 4 passed'); sys.exit(1 if bad else 0)
asyncio.run(main())
