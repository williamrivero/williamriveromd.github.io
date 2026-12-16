"""Renal Rx Check: patient details read from a pasted prescription (Dr. Rivero's report, Dec 16 2026: a pasted
"Age: 16" left the age blank, or kept 68, and an adult dose band was shown). Fictional data only.
Run with a static server on :8765:
  python3 -m http.server 8765 &  python3 tests/rx_check_patient_paste.py
"""
import asyncio, sys
from playwright.async_api import async_playwright

MED = "\n\nRx\n1. Metformin 500 mg tablet, 1 tab BID with meals"
# (patient lines, expected age field value)
AGES = [
    ("Age: 16", "16"), ("AGE: 16 years", "16"), ("Age/Sex: 16/F", "16"), ("Age/Sex: 16 / M", "16"), ("Sex/Age: F/16", "16"),
    ("Juan Dela Cruz, 16 y/o", "16"), ("16yo female", "16"), ("16 yrs old", "16"), ("Patient is 16 years", "16"),
    ("a 16-year-old girl", "16"), ("Pt: 16/F", "16"), ("Age: 9", "9"), ("Age: 8 months", "0"), ("Age: 1 yr 6 mos", "1"),
    ("Age: 68", "68"), ("68 y.o. male", "68"),
]
ADULT = "Sample patient (fictional)\nAge: 68\nSex: M\nWeight: 62 kg\nCreatinine: 1.8 mg/dL" + MED
CHILD = "Sample patient (fictional)\nAge: 16\nSex: F\nWeight: 48 kg\nCreatinine: 1.6 mg/dL" + MED
CHILD_EGFR = "Sample patient (fictional)\nAge: 16\nSex: F\nWeight: 48 kg\neGFR: 45" + MED
NO_AGE = "Sample patient (fictional)\nSex: M\nWeight: 62 kg\nCreatinine: 1.8 mg/dL" + MED

async def main():
    bad = []
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="chrome"); ctx = await b.new_context(service_workers='block')
        await ctx.route('**/drugs/med-scheduler?*', lambda r: r.fulfill(body='<p>scheduler</p>', content_type='text/html'))
        pg = await ctx.new_page(); pg.on('dialog', lambda d: asyncio.ensure_future(d.accept()))
        URL = 'http://localhost:8765/drugs/rx-check.html'
        await pg.goto(URL); await pg.wait_for_timeout(2000)
        async def clear():
            await pg.evaluate("()=>{document.getElementById('rxc-clear').click();localStorage.removeItem('rcm-ms-handoff');sessionStorage.removeItem('rcm-ms-handoff')}"); await pg.wait_for_timeout(80)
        async def paste(txt):
            await pg.fill('#dd-ix-ta', txt); await pg.click('#dd-ix-parse'); await pg.wait_for_timeout(500)
        async def tap(sel):
            if await pg.locator(sel).count(): await pg.click(sel); await pg.wait_for_timeout(300); return True
            bad.append(('missing control', sel)); return False
        async def st():
            return await pg.evaluate("""()=>({age:document.getElementById('rxc-age').value, wt:document.getElementById('rxc-wt').value,
              tl:[...document.querySelectorAll('#rxc-out .rxc-act-i .rxc-tl')].map(x=>x.className),
              held:!!document.querySelector('#rxc-out .rxc-gate'), pconf:[...document.querySelectorAll('#rxc-pconf li')].map(x=>x.getAttribute('data-f')),
              msg:document.getElementById('rxc-import-msg').innerText})""")
        def adult_band(s): return any(c for c in s['tl'] if any(x in c for x in ('l-none', 'l-adjust', 'l-avoid')))
        async def send():
            await pg.click('#rxc-send'); await pg.wait_for_timeout(600)
            go = pg.locator('#rxc-send-go')
            if await go.count():
                for inp in await pg.locator('.rxc-slin[aria-required]').all(): await inp.fill('500 mg OD')
                await go.click(); await pg.wait_for_timeout(600)
            u = pg.url; hand = await pg.evaluate("localStorage.getItem('rcm-ms-handoff')")
            if 'med-scheduler' in u: await pg.goto(URL); await pg.wait_for_timeout(1500)
            return ('med-scheduler' in u) or bool(hand)

        # 1. every age format is read, children included
        for line, want in AGES:
            await clear(); await paste(line + MED); s = await st()
            if s['age'] != want: bad.append(('age format', line, 'got', s['age']))
        # 2. not ages: Sig and dose wording
        for line in ("1. Alendronate 70 mg tablet weekly for 2 years", "1. Aspirin 80 mg tablet OD (for patients over 65 years old)"):
            await clear(); await paste(line); s = await st()
            if s['age'] != '' or s['pconf']: bad.append(('Sig wording read as an age', line, s['age'], s['pconf']))
        # 3. blank form + pasted age 16 + creatinine: no adult band, held banner, no hand-off
        await clear(); await paste(CHILD); s = await st()
        if s['age'] != '16' or adult_band(s) or not s['held']: bad.append(('pasted age 16 should block the adult band', s))
        if await send(): bad.append(('age 16 was handed to the Med Scheduler',))
        # 4. William's exact path: pasted age 16 + eGFR, then tick the equation-and-units box
        await clear(); await paste(CHILD_EGFR)
        await pg.evaluate("document.querySelectorAll('details.rxc-direct').forEach(d=>d.open=true)")
        if await pg.locator('#rxc-confirm-method').is_enabled(): await pg.check('#rxc-confirm-method'); await pg.wait_for_timeout(300)
        s = await st()
        if adult_band(s) or not s['held']: bad.append(('typed eGFR + confirm box gave an adult band for age 16', s))
        # 5. age 68 on screen, paste says 16: field kept, difference listed, everything held until chosen
        await clear(); await pg.fill('#rxc-age', '68'); await paste(CHILD); s = await st()
        if s['age'] != '68' or 'rxc-age' not in s['pconf'] or adult_band(s): bad.append(('68 vs pasted 16 should be held as a difference', s))
        if await send(): bad.append(('unsettled age difference was handed to the Med Scheduler',))
        await tap('#rxc-pconf li[data-f="rxc-age"] [data-usep]'); s = await st()
        if s['age'] != '16' or s['pconf'] or adult_band(s): bad.append(('choosing the pasted 16 should hold as under 18', s))
        # 6. age on screen, new paste has no age: never silently kept
        await clear(); await pg.fill('#rxc-age', '68'); await paste(NO_AGE); s = await st()
        if 'rxc-age' not in s['pconf'] or adult_band(s): bad.append(('stale age should need confirming', s))
        await tap('#rxc-pconf [data-keep]'); s = await st()
        if s['pconf'] or not adult_band(s): bad.append(('confirming 68 should show the band', s))
        # 7. two different ages in one paste
        await clear(); await paste("Age: 16\nPt: Ana, 61 y/o" + MED); s = await st()
        if s['age'] != '' or 'rxc-age' not in s['pconf'] or adult_band(s): bad.append(('two ages should be a listed choice', s))
        # 8. weight difference; typing the field settles it
        await clear(); await pg.fill('#rxc-wt', '70'); await paste(ADULT); s = await st()
        if s['wt'] != '70' or 'rxc-wt' not in s['pconf'] or adult_band(s): bad.append(('weight 70 vs pasted 62 should be listed', s))
        await pg.fill('#rxc-wt', '62'); await pg.wait_for_timeout(300); s = await st()
        if s['pconf'] or not adult_band(s): bad.append(('typing the weight should settle it', s))
        # 9. same creatinine in other units is not a difference
        await clear(); await pg.fill('#rxc-scr', '159'); await pg.select_option('#rxc-scru', 'umol'); await paste(ADULT); s = await st()
        if 'rxc-scr' in s['pconf']: bad.append(('1.8 mg/dL vs 159 umol/L flagged as different', s))
        # 10. child weight is reported, not silently dropped
        await clear(); await paste("Age: 4\nWeight: 15 kg" + MED); s = await st()
        if 'weight 15 kg' not in s['msg']: bad.append(('15 kg weight not reported', s['msg']))
        # 11. hemodialysis setting does not bypass the age block
        await clear(); await paste("Age: 16\nOn hemodialysis, Mon-Wed-Fri\n\nRx\n1. Gabapentin 100 mg capsule, 1 cap after each HD"); s = await st()
        if adult_band(s): bad.append(('age 16 on HD got an adult band', s))
        # 12. typed eGFR without any age: held
        await clear(); await paste("metformin 500 mg BID")
        await pg.evaluate("document.querySelectorAll('details.rxc-direct').forEach(d=>d.open=true)")
        await pg.fill('#rxc-egfr-in', '45'); await pg.check('#rxc-confirm-method'); await pg.wait_for_timeout(300); s = await st()
        if adult_band(s): bad.append(('typed eGFR with no age got an adult band', s))
        # 13. adult control: band shows and the hand-off works
        await clear(); await paste(ADULT); s = await st()
        if s['age'] != '68' or s['pconf'] or not adult_band(s): bad.append(('adult sample should show a band', s))
        await pg.check('.rxc-decx[data-s="metformin"][value="keep"]'); await pg.wait_for_timeout(200)
        if not await send(): bad.append(('adult hand-off to the Med Scheduler failed',))
        await b.close()
    n = len(AGES) + 2 + 18
    for x in bad: print('FAIL', *x)
    print('rx_check_patient_paste:', n - len(bad), 'of', n, 'checks passed'); sys.exit(1 if bad else 0)
asyncio.run(main())
