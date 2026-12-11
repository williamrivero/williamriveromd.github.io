"""Lab Interpreter: Lab Flow Sheet trend wave (Dec 11 2026).

William: the trend graphic must be a color-gradient sine wave, green / yellow / red by result.
Loads SYNTHETIC dated sessions (made-up values, no patient) straight into the page, opens the Lab
Flow Sheet, checks every trend cell has a wave whose dots match the statuses, that the curve never
goes past the real highest/lowest value, that blanks are skipped, and that the flow sheet PDF
downloads. Saves screenshots (light + dark) and the PDF to OUT (default /tmp/wave-out).

Run from the repo root with a static server on port 8765:
  python3 -m http.server 8765 &  python3 tests/lab_interpreter_trend_wave_playwright.py [OUT]
"""
import asyncio, os, sys
from playwright.async_api import async_playwright

URL = "http://localhost:8765/guides/lab-interpreter-guide.html"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/wave-out"
DATES = ["2026-03-04", "2026-05-06", "2026-07-08", "2026-09-09", "2026-11-11"]
# Synthetic HD patient, conventional units; '' = not done that visit.
VALS = {
    "potassium":  ["4.6", "5.2", "5.9", "5.4", "4.8"],
    "phosphorus": ["4.2", "5.1", "", "6.8", "5.6"],
    "calcium":    ["9.0", "8.9", "9.1", "9.0", "8.8"],
    "hgb":        ["92", "98", "106", "111", "109"],   # stored as g/L
    "albumin":    ["3.3", "3.6", "3.9", "4.0", "3.8"],
    "creatinine": ["7.9", "8.2", "8.6", "8.4", "8.9"],
    "ipth":       ["250", "420", "610", "880", "540"],
    "ferritin":   ["180", "", "", "", "420"],
    "hba1c":      ["", "", "7.9", "", "7.1"],
    "sodium":     ["138", "137", "", "", ""],
}

JS_SESSIONS = """(args) => {
  const [dates, vals] = args;
  _pdfSessions = dates.map((d, i) => { const f = {}; Object.keys(vals).forEach(k => { if (vals[k][i] !== '') f[k] = vals[k][i]; });
    return { fileName: 'synthetic-' + d + '.pdf', fields: f, unitSys: 'Conventional (US)', name: 'SYNTHETIC, PATIENT', date: d }; });
  const sel = document.getElementById('ctx-diag'); sel.value = 'eskd-hd'; onDiagChange();
  let el = document.getElementById('comparePanel'); while (el && el !== document.body) { if (getComputedStyle(el).display === 'none' && el.id !== 'comparePanel') el.style.display = 'block'; el = el.parentElement; }
  setPDFMode('compare');
  return document.querySelectorAll('#comparePanel svg.lir-wave').length;
}"""

JS_CHECK = """() => {
  const out = [];
  document.querySelectorAll('#comparePanel tbody tr').forEach(tr => {
    const svg = tr.querySelector('svg.lir-wave'); if (!svg) return;
    const st = [...tr.querySelectorAll('td')].slice(1, -1).map(td => td.className.match(/compare-(normal|watch|flag)/) ? RegExp.$1 : 'empty');
    const dots = [...svg.querySelectorAll('circle')];
    const ys = dots.map(c => +c.getAttribute('cy'));
    const path = svg.querySelector('path'); let pmin = null, pmax = null;
    if (path) { const n = path.getTotalLength(); for (let i = 0; i <= 60; i++) { const y = path.getPointAtLength(n * i / 60).y; pmin = pmin == null ? y : Math.min(pmin, y); pmax = pmax == null ? y : Math.max(pmax, y); } }
    out.push({ label: tr.querySelector('td').textContent, st, dots: dots.map(c => c.getAttribute('class')),
      ymin: Math.min(...ys), ymax: Math.max(...ys), pmin, pmax, arrow: tr.querySelector('.lir-wave-arrow').textContent,
      stroke: getComputedStyle(svg.querySelector('stop') || svg).stopColor });
  });
  return out;
}"""

async def main():
    os.makedirs(OUT, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="chrome")
        pg = await b.new_page(viewport={"width": 1280, "height": 900}, accept_downloads=True)
        errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto(URL); await pg.wait_for_timeout(1500)
        n = await pg.evaluate(JS_SESSIONS, [DATES, VALS])
        rows = await pg.evaluate(JS_CHECK)
        fails = []
        if n < 8: fails.append("only %d waves" % n)
        m = {"normal": "lw-g", "watch": "lw-y", "flag": "lw-r"}
        for r in rows:
            want = [m[s] for s in r["st"] if s != "empty"]
            if r["dots"] != want: fails.append("%s dots %s != %s" % (r["label"], r["dots"], want))
            if r["pmin"] is not None and (r["pmin"] < r["ymin"] - 0.2 or r["pmax"] > r["ymax"] + 0.2):
                fails.append("%s overshoot path %.1f-%.1f vs dots %.1f-%.1f" % (r["label"], r["pmin"], r["pmax"], r["ymin"], r["ymax"]))
            print(r["label"].ljust(28), " ".join(s[0].upper() for s in r["st"]), r["dots"], r["arrow"])
        tbl = pg.locator("#comparePanel .compare-scroll")
        await tbl.scroll_into_view_if_needed(); await tbl.screenshot(path=OUT + "/flow-sheet-light.png")
        dk = await b.new_page(viewport={"width": 1280, "height": 900})
        await dk.add_init_script("localStorage.setItem('wgmr-theme-mode','dark')")
        await dk.goto(URL); await dk.wait_for_timeout(1500); await dk.evaluate(JS_SESSIONS, [DATES, VALS])
        if await dk.evaluate("document.documentElement.getAttribute('data-theme')") != "dark": fails.append("dark mode did not apply")
        dfill = await dk.evaluate("getComputedStyle(document.querySelector('#comparePanel svg.lir-wave circle.lw-g')).fill")
        if dfill != "rgb(74, 222, 128)": fails.append("dark wave color %s" % dfill)
        dt = dk.locator("#comparePanel .compare-scroll"); await dt.scroll_into_view_if_needed(); await dk.wait_for_timeout(300)
        await dt.screenshot(path=OUT + "/flow-sheet-dark.png"); await dk.close()
        await pg.set_viewport_size({"width": 390, "height": 844}); await pg.wait_for_timeout(300)
        await tbl.screenshot(path=OUT + "/flow-sheet-phone.png")
        await pg.set_viewport_size({"width": 1280, "height": 900})
        async with pg.expect_download(timeout=60000) as dl:
            await pg.locator("#comparePanel .compare-dl-btn.teal").click()
        d = await dl.value; await d.save_as(OUT + "/sample-lab-flow-sheet.pdf")
        if os.path.getsize(OUT + "/sample-lab-flow-sheet.pdf") < 5000: fails.append("PDF too small")
        if errs: fails.append("page errors: %s" % errs)
        await b.close()
    print("FAIL:\n  " + "\n  ".join(fails) if fails else "PASS (%d waves)" % n)
    sys.exit(1 if fails else 0)

asyncio.run(main())
