"""Renal Rx Check: kidney values read from a pasted prescription (Dr. Rivero's report, Dec 16 2026: with creatinine
1.0 mg/dL already in the form, a pasted "eGFR: 22" was silently ignored, the calculated eGFR of 82 was kept, and
metformin showed "Usual dose"). A pasted eGFR, CrCl, creatinine, setting, weight or potassium that disagrees with the
value on screen (typed, calculated from creatinine, or left from an earlier paste) must show both values and hold
dose bands and the Med Scheduler hand-off until the prescriber chooses. Fictional data only.
Run with a static server on :8765:
  python3 -m http.server 8765 &  python3 tests/rx_check_kidney_paste.py
"""
import asyncio, sys
from playwright.async_api import async_playwright

MET = "\n\nRx\n1. Metformin 500 mg tablet, 1 tab BID with meals"
GABA = "\n\nRx\n1. Gabapentin 300 mg capsule, 1 cap HS"
PT = "Sample patient (fictional)\nAge: 68\nSex: M\nWeight: 62 kg\n"
# creatinine 1.0 mg/dL, male, 68 years -> CKD-EPI 2021 eGFR 82; Cockcroft-Gault CrCl at 62 kg = 62

async def main():
    bad = []; n = 0
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="chrome"); ctx = await b.new_context(service_workers='block')
        await ctx.route('**/drugs/med-scheduler?*', lambda r: r.fulfill(body='<p>scheduler</p>', content_type='text/html'))
        pg = await ctx.new_page(); pg.on('dialog', lambda d: asyncio.ensure_future(d.accept()))
        URL = 'http://localhost:8765/drugs/rx-check.html'
        await pg.goto(URL); await pg.wait_for_timeout(2000)
        def check(ok, *why):
            nonlocal n; n += 1
            if not ok: bad.append(why)
        async def clear():
            await pg.evaluate("()=>{document.getElementById('rxc-clear').click();localStorage.removeItem('rcm-ms-handoff');sessionStorage.removeItem('rcm-ms-handoff')}"); await pg.wait_for_timeout(80)
        async def form(age='68', sex='m', wt='62', scr='1.0'):
            if age: await pg.fill('#rxc-age', age)
            if sex: await pg.select_option('#rxc-sex', sex)
            if wt: await pg.fill('#rxc-wt', wt)
            if scr: await pg.fill('#rxc-scr', scr)
            await pg.wait_for_timeout(150)
        async def paste(txt):
            await pg.fill('#dd-ix-ta', txt); await pg.click('#dd-ix-parse'); await pg.wait_for_timeout(500)
        async def tap(sel):
            if await pg.locator(sel).count(): await pg.click(sel); await pg.wait_for_timeout(300); return True
            bad.append(('missing control', sel)); return False
        async def confirm_direct():
            await pg.evaluate("document.querySelectorAll('details.rxc-direct').forEach(d=>d.open=true)")
            if await pg.locator('#rxc-confirm-method').is_enabled(): await pg.check('#rxc-confirm-method'); await pg.wait_for_timeout(300)
        async def st():
            return await pg.evaluate("""()=>({egfr:document.getElementById('rxc-egfr-in').value, crcl:document.getElementById('rxc-crcl-in').value,
              scr:document.getElementById('rxc-scr').value, k:document.getElementById('rxc-k').value,
              mod:(document.querySelector('input[name=rxc-mod]:checked')||{}).value,
              tl:[...document.querySelectorAll('#rxc-out .rxc-act-i .rxc-tl')].map(x=>x.className.replace('rxc-tl','').trim()),
              held:!!document.querySelector('#rxc-out .rxc-gate'),
              pconf:[...document.querySelectorAll('#rxc-pconf li')].map(x=>x.getAttribute('data-f')),
              ptext:(document.getElementById('rxc-pconf')||{innerText:''}).innerText, kf:document.getElementById('rxc-kf').innerText})""")
        def band(s): return [c for c in s['tl'] if any(x in c for x in ('l-none', 'l-adjust', 'l-avoid'))]
        async def send():
            await pg.evaluate("document.getElementById('rxc-sendbox').hidden=true")
            await pg.click('#rxc-send'); await pg.wait_for_timeout(600)
            go = pg.locator('#rxc-send-go')
            if await go.count():
                for inp in await pg.locator('.rxc-slin[aria-required]').all(): await inp.fill('500 mg OD')
                await go.click(); await pg.wait_for_timeout(600)
            u = pg.url; hand = await pg.evaluate("localStorage.getItem('rcm-ms-handoff')")
            if 'med-scheduler' in u: await pg.goto(URL); await pg.wait_for_timeout(1500)
            return ('med-scheduler' in u) or bool(hand)

        # 1. William's path: creatinine 1.0 on screen (eGFR 82), paste says eGFR 22 -> both shown, band + hand-off held
        await clear(); await form(); await paste(PT + "eGFR: 22" + MET); s = await st()
        check('rxc-egfr-in' in s['pconf'], 'pasted eGFR 22 vs calculated 82 not listed', s['pconf'])
        check('22' in s['ptext'] and '82' in s['ptext'], 'both eGFR values should be shown', s['ptext'])
        check(not band(s), 'metformin got a dose band while eGFR 22 vs 82 is unsettled', s['tl'])
        check(not await send(), 'unsettled eGFR was handed to the Med Scheduler')
        # 1b. choose the prescription's 22, verify the entry -> Avoid
        await tap('#rxc-pconf li[data-f="rxc-egfr-in"] [data-usep]'); await confirm_direct(); s = await st()
        check(s['egfr'] == '22' and not s['pconf'], 'choosing pasted eGFR 22 should fill the field', s)
        check('l-avoid' in ' '.join(s['tl']), 'eGFR 22 should give Avoid for metformin', s['tl'])
        # 1c. same paste, keep the calculated 82 -> Usual dose, field stays empty
        await clear(); await form(); await paste(PT + "eGFR: 22" + MET)
        await tap('#rxc-pconf li[data-f="rxc-egfr-in"] [data-keep]'); s = await st()
        check(s['egfr'] == '' and not s['pconf'] and 'l-none' in ' '.join(s['tl']), 'keeping calculated 82 should show Usual dose', s)
        # 2. paste carries both creatinine 1.0 and eGFR 22 into a blank form -> the paste disagrees with itself: ask
        await clear(); await paste(PT + "Creatinine: 1.0 mg/dL\neGFR: 22" + MET); s = await st()
        check('rxc-egfr-in' in s['pconf'] and not band(s), 'pasted creatinine 1.0 + eGFR 22 should be held', s)
        # 3. pasted eGFR that matches the calculated value is not a conflict
        await clear(); await form(); await paste(PT + "eGFR: 82" + MET); s = await st()
        check(not s['pconf'] and 'l-none' in ' '.join(s['tl']), 'eGFR 82 matching the calculation should not be held', s)
        # 4. blank form, eGFR only: still filled as before (needs the verify box)
        await clear(); await paste(PT + "eGFR: 22" + MET); await confirm_direct(); s = await st()
        check(s['egfr'] == '22' and not s['pconf'] and 'l-avoid' in ' '.join(s['tl']), 'blank-form eGFR 22 should fill and give Avoid', s)
        # 5. earlier paste left eGFR 22; a new paste says 45 -> listed
        await paste(PT + "eGFR: 45" + MET); s = await st()
        check(s['egfr'] == '22' and 'rxc-egfr-in' in s['pconf'] and not band(s), 'eGFR 22 (earlier paste) vs 45 should be listed', s)
        # 6. earlier paste left eGFR 22; a new paste brings creatinine 1.0 and no eGFR -> the old 22 must not silently win
        await clear(); await paste(PT + "eGFR: 22" + MET); await paste(PT + "Creatinine: 1.0 mg/dL" + MET); s = await st()
        check('rxc-egfr-in' in s['pconf'] and not band(s), 'eGFR 22 left from an earlier paste silently overrode pasted creatinine', s)
        check('82' in s['ptext'], 'creatinine-based eGFR 82 should be shown next to the old 22', s['ptext'])
        await tap('#rxc-pconf li[data-f="rxc-egfr-in"] [data-clear]'); s = await st()
        check(s['egfr'] == '' and 'l-none' in ' '.join(s['tl']), 'clearing the old eGFR should use the creatinine', s)
        # 7. CrCl: Cockcroft-Gault 62 on screen, paste says CrCl 25 -> listed, gabapentin held
        await clear(); await form(); await paste(PT + "CrCl: 25 mL/min" + GABA); s = await st()
        check('rxc-crcl-in' in s['pconf'] and '25' in s['ptext'] and '62' in s['ptext'] and not band(s), 'pasted CrCl 25 vs calculated 62 should be listed', s)
        # 8. creatinine typed 1.0, paste says 2.4 -> listed (no silent keep)
        await clear(); await form(); await paste(PT + "Creatinine: 2.4 mg/dL" + MET); s = await st()
        check(s['scr'] == '1.0' and 'rxc-scr' in s['pconf'] and not band(s), 'creatinine 1.0 vs pasted 2.4 should be listed', s)
        # 9. creatinine on screen and the new paste has no kidney value at all -> confirm it is this patient's
        await clear(); await form(); await paste(PT + MET); s = await st()
        check('rxc-scr' in s['pconf'] and not band(s), 'creatinine left on screen should need confirming for a new paste', s)
        await tap('#rxc-pconf li[data-f="rxc-scr"] [data-keep]'); s = await st()
        check(not s['pconf'] and 'l-none' in ' '.join(s['tl']), 'confirming the creatinine should show the band', s)
        # 10. potassium 4.0 on screen, paste says 5.9 -> listed
        await clear(); await form(); await pg.fill('#rxc-k', '4.0'); await paste(PT + "Creatinine: 1.0 mg/dL\nPotassium: 5.9 mmol/L" + MET); s = await st()
        check(s['k'] == '4.0' and 'rxc-k' in s['pconf'] and not band(s), 'potassium 4.0 vs pasted 5.9 should be listed', s)
        # 11. setting hemodialysis on screen, paste says peritoneal dialysis -> listed
        await clear(); await form(); await pg.check('input[name=rxc-mod][value=hd]'); await paste(PT + "On peritoneal dialysis (CAPD)" + GABA); s = await st()
        check(s['mod'] == 'hd' and 'rxc-mod' in s['pconf'] and not band(s), 'HD vs pasted PD should be listed', s)
        # 12. typed eGFR with creatinine also on screen: both values shown in the kidney panel
        await clear(); await form(); await confirm_direct(); await pg.fill('#rxc-egfr-in', '22'); await pg.wait_for_timeout(300); s = await st()
        check('82' in s['kf'], 'typed eGFR 22 hides the creatinine-based 82', s['kf'])
        # 13. adult control: matching paste into a blank form gives a band and the hand-off works
        await clear(); await paste(PT + "Creatinine: 1.0 mg/dL" + MET); s = await st()
        check(not s['pconf'] and 'l-none' in ' '.join(s['tl']), 'adult control should show Usual dose', s)
        if await pg.locator('.rxc-decx[data-s="metformin"][value="keep"]').count(): await pg.check('.rxc-decx[data-s="metformin"][value="keep"]'); await pg.wait_for_timeout(200)
        check(await send(), 'adult hand-off to the Med Scheduler failed')
        await b.close()
    for x in bad: print('FAIL', *x)
    print('rx_check_kidney_paste:', n - len(bad), 'of', n, 'checks passed'); sys.exit(1 if bad else 0)
asyncio.run(main())
