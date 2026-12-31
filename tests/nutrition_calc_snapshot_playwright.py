"""Nutrition Prescription Calculator: the PDF, meal plan and saved profile come from one valid calculation (Jan 1 2027).
Fictional patients only. Run from the repo root with a static server on port 8765:
  python3 -m http.server 8765 &  python3 tests/nutrition_calc_snapshot_playwright.py [output folder]
"""
import asyncio, os, subprocess, sys, tempfile
from playwright.async_api import async_playwright
URL = "http://localhost:8765/guides/calc-ckd-nutrition-rx.html"
OUT = sys.argv[1] if len(sys.argv) > 1 else tempfile.mkdtemp()
bad = 0
def ok(c, m):
    global bad
    print(("PASS " if c else "FAIL ") + m); bad += not c
SET = """([o])=>{for(const [k,v] of Object.entries(o)){const e=document.getElementById(k); if(typeof v==='boolean')e.checked=v; else e.value=v;
  e.dispatchEvent(new Event('input',{bubbles:true})); e.dispatchEvent(new Event('change',{bubbles:true}));}}"""
ST = """()=>({shown:document.getElementById('results-panel').classList.contains('show'), meta:document.getElementById('rx-meta').textContent,
  dis:[...document.querySelectorAll('.rx-pdf-btn')].every(b=>b.disabled), saved:localStorage.getItem('rcm-ckd-nutri-profile'), calc:!!window._rxCalc,
  err:document.getElementById('err-msg').style.display!=='none', stale:!document.getElementById('rx-stale').hidden})"""
async def pdf(pg, name):
    async with pg.expect_download(timeout=40000) as d: await pg.evaluate("document.querySelector('.rx-sign-pdf').click()")
    f = os.path.join(OUT, name); await (await d.value).save_as(f)
    return subprocess.run(["pdftotext", "-layout", f, "-"], capture_output=True, text=True).stdout
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="chrome")
        c = await b.new_context(viewport={"width": 1280, "height": 1000}, accept_downloads=True, service_workers="block")
        pg = await c.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("dialog", lambda d: asyncio.ensure_future(d.dismiss()))
        await pg.goto(URL, wait_until="load"); await pg.wait_for_function("window.RCMNutri&&window.RCMMealPlan&&window.RCMPdf")
        base = {"f-name": "Sample Patient", "f-age": "58", "f-sex": "F", "f-stage": "HD", "f-act": "light", "f-sk": "5.0"}
        for unit, vals, wt in (("metric", {"f-wt": "70", "f-ht": "175.3"}, "70 kg"), ("imperial", {"f-wt": "154.3", "f-ht-ft": "5", "f-ht-in": "9"}, "70 kg"),
                               ("hybrid", {"f-wt": "70", "f-ht-ft": "5", "f-ht-in": "9"}, "70 kg")):
            await pg.evaluate("localStorage.clear()")
            if unit == "hybrid": await pg.evaluate("document.getElementById('f-ht').value='150'")   # a leftover metric height, hidden in this mode
            await pg.evaluate("u=>_setUnit(u)", unit); await pg.evaluate(SET, [dict(base, **vals)])
            await pg.evaluate("runCalc()"); st = await pg.evaluate(ST)
            ok(st["shown"] and wt in st["meta"] and "BMI 22.8" in st["meta"], unit + " page: " + st["meta"])
            ok('"weight":70,' in (st["saved"] or "").replace(" ", "") and '"height":175.3' in st["saved"].replace(" ", ""), unit + " saved profile is kg and cm")
            t = await pdf(pg, unit + ".pdf")
            ok("70 kg · 175 cm" in t and "22.8 kg/m" in t and "154.3" not in t, unit + " PDF: " + " ".join([l.strip() for l in t.splitlines() if "kg/m" in l][:1]))
        # switching units keeps the results and the same kilograms
        await pg.evaluate("_setUnit('imperial')"); st = await pg.evaluate(ST); ok(st["shown"], "a unit switch keeps the results")
        t = await pdf(pg, "switched.pdf"); ok("70 kg · 175 cm" in t, "PDF after a unit switch still 70 kg")
        # a changed value blocks export and hides the results; the old PDF cannot be made
        await pg.evaluate("localStorage.clear()"); await pg.evaluate(SET, [{"f-age": "61"}]); st = await pg.evaluate(ST)
        ok(not st["shown"] and st["dis"] and st["stale"] and not st["meta"], "a changed value clears results and blocks the PDF")
        await pg.evaluate("exportDietPDF()"); ok((await pg.evaluate(ST))["err"], "export asks for a calculation first")
        await pg.evaluate(SET, [{"f-wt": ""}]); await pg.evaluate("runCalc()"); st = await pg.evaluate(ST)
        ok(st["err"] and not st["shown"] and st["dis"] and not st["saved"], "a failed calculation shows nothing and saves no profile")
        await pg.evaluate("_setUnit('metric')"); await pg.evaluate(SET, [{"f-wt": "500", "f-ht": "160"}]); await pg.evaluate("runCalc()"); st = await pg.evaluate(ST)
        ok(st["err"] and not st["shown"] and not st["saved"], "an out-of-range weight saves no profile")
        await pg.evaluate(SET, [{"f-wt": "62", "a-fish": True}]); await pg.evaluate("runCalc()"); st = await pg.evaluate(ST)
        ok(st["shown"] and st["saved"] and not st["dis"], "a corrected value calculates again")
        body = await pg.inner_text("#meal-plan-content"); import re
        ok(not re.search(r"patis|fish", " ".join(l for l in body.splitlines() if "🧂" in l), re.I), "fish excluded: the daily cards name no patis")
        t = await pdf(pg, "fish-free.pdf"); ok("On the tightest day" in t and not re.search(r"(tsp|tbsp)\s+(patis|fish sauce)", t), "fish excluded: the PDF offers no patis")
        # Clear, new patient
        await pg.reload(wait_until="load"); await pg.wait_for_function("window.RCMNutri&&window.RCMMealPlan&&!document.getElementById('cnr-filled').hidden")
        await pg.evaluate(SET, [{"f-name": "Sample One", "f-age": "58"}]); await pg.evaluate("runCalc()"); ok((await pg.evaluate(ST))["shown"], "restored profile calculates")
        await pg.click("#cnr-filled button"); st = await pg.evaluate(ST)
        ok(not st["shown"] and st["dis"] and not st["saved"] and not st["meta"], "Clear removes results, PDF and profile")
        left = await pg.evaluate("[...document.querySelectorAll('#f-name,#f-wt,#f-ht,#f-age,#f-sk,#f-sp,#f-stage,#f-sex,#f-remarks')].filter(e=>e.value).map(e=>e.id)")
        ok(not left, "Clear empties the patient fields " + str(left))
        ok(not errs, "no page errors " + str(errs[:2])); await b.close()
    print("FAILURES", bad); sys.exit(1 if bad else 0)
asyncio.run(main())
