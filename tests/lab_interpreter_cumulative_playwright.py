"""Lab Interpreter: cumulative (trend) pages start the Lab Flow Sheet (Dec 11 2026).

Many laboratories add "cumulative results" pages to a report: one row per test and one column per past
date. A patient-submitted report (kept off the repo) had three such pages after the single-date result.
This test draws SYNTHETIC reports (made-up values, no patient) in three layouts and uploads each through
the real file input:
  A. a single-date page plus a cumulative page, day-first dates, newest column on the LEFT, a unit
     column, flags (H) beside results and reference ranges at the right edge;
  B. a cumulative report alone, month-name dates, oldest column on the left, units in the test name;
  C. a plain single-date report whose header row carries two different dates (requested, released):
     it must NOT be read as cumulative.
It checks the dated sets, that the Lab Flow Sheet opens by itself with one column per date, that the
interpretation uses the latest date, and that the flow sheet PDF downloads. A wrong value fails.

Run from the repo root with a static server on port 8765:
  python3 -m http.server 8765 &  python3 tests/lab_interpreter_cumulative_playwright.py
"""
import asyncio, os, sys, tempfile
from playwright.async_api import async_playwright

URL = "http://localhost:8765/guides/lab-interpreter-guide.html"
CSS = """body{margin:0;font-family:Arial,Helvetica,sans-serif;font-size:11px;color:#000}
.pg{padding:28px 34px;page-break-after:always}table{border-collapse:collapse;width:100%}
td,th{padding:3px 6px;text-align:left;white-space:nowrap}th{border-bottom:1px solid #000}"""

HEAD = ("<b>SAMPLE MEDICAL LABORATORY</b><br>Patient : SYNTHETIC, PATIENT &nbsp;&nbsp; Age : 61 &nbsp;&nbsp; Sex : Male<br>")

def single_page(date_line, rows):
    body = "".join("<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>" % r for r in rows)
    return ("<div class=pg>" + HEAD + date_line + "<br><br><table><tr><th>TEST</th><th>RESULT</th><th>UNIT</th>"
            "<th>REFERENCE RANGE</th></tr>" + body + "</table></div>")

def cum_page(title, dates, rows, unit_col=True, ranges=True):
    th = "<th>TEST</th>" + ("<th>UNIT</th>" if unit_col else "") + "".join("<th>%s</th>" % d for d in dates) + \
         ("<th>REFERENCE</th>" if ranges else "")
    body = ""
    for r in rows:
        name, unit, vals, rng = r
        body += "<tr><td>%s</td>" % name + ("<td>%s</td>" % unit if unit_col else "") + \
                "".join("<td>%s</td>" % v for v in vals) + ("<td>%s</td>" % rng if ranges else "") + "</tr>"
    return "<div class=pg>" + HEAD + "<b>" + title + "</b><br><br><table>" + "<tr>" + th + "</tr>" + body + "</table></div>"

# A: single-date page (3 Nov 2026) + cumulative page, newest first, dd/mm/yyyy.
A_SINGLE = [("Creatinine", "4.10", "mg/dL", "0.70 - 1.20"), ("Potassium", "5.6", "mmol/L", "3.5 - 5.1"),
            ("Hemoglobin", "10.2", "g/dL", "13.0 - 17.0"), ("Albumin", "3.6", "g/dL", "3.5 - 5.0")]
A_DATES = ["03/11/2026", "14/08/2026", "20/05/2026"]
A_CUM = [("CHEMISTRY", "", ["", "", ""], ""),
         ("Creatinine", "mg/dL", ["4.10 H", "3.62 H", "3.05 H"], "0.70 - 1.20"),
         ("Potassium", "mmol/L", ["5.6 H", "5.0", "4.6"], "3.5 - 5.1"),
         ("Phosphorus", "mg/dL", ["6.1 H", "", "4.8"], "2.5 - 4.5"),
         ("HEMATOLOGY", "", ["", "", ""], ""),
         ("Hemoglobin", "g/dL", ["10.2 L", "10.9 L", "11.8 L"], "13.0 - 17.0")]
A_WANT = {"2026-05-20": {"creatinine": 3.05, "potassium": 4.6, "phosphorus": 4.8, "hgb": 118},
          "2026-08-14": {"creatinine": 3.62, "potassium": 5.0, "hgb": 109},
          "2026-11-03": {"creatinine": 4.10, "potassium": 5.6, "phosphorus": 6.1, "hgb": 102, "albumin": 3.6}}

# B: cumulative report only, month-name dates, oldest first, unit in the test name.
B_DATES = ["Jun 02, 2026", "Sep 01, 2026", "Dec 01, 2026"]
B_CUM = [("Creatinine (umol/L)", "", ["530", "610", "702"], ""), ("Sodium (mmol/L)", "", ["139", "137", "135"], ""),
         ("Hemoglobin (g/L)", "", ["112", "104", "96"], ""), ("Calcium (mmol/L)", "", ["2.20", "2.15", "2.05"], ""),
         ("Uric Acid (umol/L)", "", ["420", "445", "470"], "")]
B_WANT = {"2026-06-02": {"creatinine": 6.0, "sodium": 139, "hgb": 112, "calcium": 8.82, "uricacid": 7.06},
          "2026-09-01": {"creatinine": 6.9, "sodium": 137, "hgb": 104, "calcium": 8.62},
          "2026-12-01": {"creatinine": 7.94, "sodium": 135, "hgb": 96, "calcium": 8.22, "uricacid": 7.9}}

# D (Jan 1 2027): one-sided reference limits ("<4.5") and a blank or pending month. The limit is never a
# result, a blank month stays blank everywhere, and a real "<0.3" result keeps its "<".
D_DATES = ["2026-10-05", "2026-11-05", "2026-12-05"]
D_CUM = [("Creatinine", "mg/dL", ["6.2", "6.4", "6.6"], "0.70 - 1.20"), ("Potassium", "mmol/L", ["5.0", "Pending", "5.2"], "<5.1"),
         ("Phosphorus", "mg/dL", ["6.1", "", "5.8"], "<4.5"), ("Uric Acid", "mg/dL", ["7.2", "-", "7.0"], "up to 7.0"),
         ("UPCR", "g/g", ["", "<0.1", "0.4"], "<0.2"), ("LDL Cholesterol", "mg/dL", ["", "", ""], "<100"),
         ("Sodium", "mmol/L", ["138", "139", "140"], "135 - 145")]
# E: a single-date report with the result cell blank and a one-sided reference.
E_ROWS = [("Creatinine", "2.3", "mg/dL", "0.7 - 1.2"), ("Phosphorus", "", "mg/dL", "&lt;4.5"),
          ("Potassium", "4.8", "mmol/L", "3.5 - 5.1"), ("Sodium", "139", "mmol/L", "135 - 145")]

# C: single date report; a header row carries two dates (requested / released) as separate cells.
C_HTML = ("<div class=pg>" + HEAD + "<table><tr><td>Requested :</td><td>12/01/2026</td><td>Released :</td>"
          "<td>12/03/2026</td></tr></table><br><table><tr><th>TEST</th><th>RESULT</th><th>UNIT</th><th>RANGE</th></tr>"
          "<tr><td>Creatinine</td><td>2.3</td><td>mg/dL</td><td>0.7 - 1.2</td></tr>"
          "<tr><td>Potassium</td><td>4.8</td><td>mmol/L</td><td>3.5 - 5.1</td></tr>"
          "<tr><td>Hemoglobin</td><td>11.4</td><td>g/dL</td><td>13 - 17</td></tr></table></div>")

STATE = """()=>({mode:_pdfMode, cum:_cumFound.length, ptDate:document.getElementById('pt-date').value,
  sessions:_pdfSessions.map(s=>({d:s.date,f:s.fields})), state:Object.assign({},STATE.fields),
  cols:document.querySelectorAll('#comparePanel thead th').length - 2,
  note:!!document.querySelector('#comparePanel .lir-cum-note')})"""

def close(g, v):
    return g is not None and abs(float(g) - v) <= max(0.02 * abs(v), 0.06)

async def run(b, html, name):
    pg = await b.new_page()
    await pg.set_content("<style>" + CSS + "</style>" + html)
    path = os.path.join(tempfile.gettempdir(), name)
    with open(path, "wb") as fh: fh.write(await pg.pdf(format="A4"))
    await pg.close()
    pg = await b.new_page(viewport={"width": 1280, "height": 900}, accept_downloads=True)
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    await pg.goto(URL)
    await pg.wait_for_function("typeof handlePDFFiles==='function'")
    await pg.set_input_files("#pdfFileInput", path)
    await pg.wait_for_function("_pdfSessions.length && document.getElementById('uploadStatus').style.display==='none'", timeout=60000)
    st = await pg.evaluate(STATE)
    st["errors"] = errs
    return pg, st

async def main():
    bad = 0
    def ok(cond, msg):
        nonlocal bad
        print(("PASS " if cond else "FAIL ") + msg)
        if not cond: bad += 1
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="chrome")
        for tag, html, want, latest in (
            ("A", single_page("Date Collected : 03/11/2026", A_SINGLE) + cum_page("CUMULATIVE REPORT", A_DATES, A_CUM), A_WANT, "2026-11-03"),
            ("B", cum_page("PATIENT CUMULATIVE RESULTS", B_DATES, B_CUM, unit_col=False, ranges=False), B_WANT, "2026-12-01")):
            pg, st = await run(b, html, "cumulative-%s.pdf" % tag)
            ok(not st["errors"], tag + " no page errors " + str(st["errors"][:1]))
            ok(st["cum"] == 1, tag + " cumulative pages found")
            ok(st["mode"] == "compare" and st["note"], tag + " Lab Flow Sheet opened with its note")
            ok(st["cols"] == len(want), tag + " flow sheet has %d date columns (got %d)" % (len(want), st["cols"]))
            ok(st["ptDate"] == latest, tag + " interpretation date is the latest (%s)" % st["ptDate"])
            by = {}
            for s in st["sessions"]:
                for k, v in s["f"].items(): by.setdefault(s["d"], {}).setdefault(k, v)
            for d, fields in want.items():
                for k, v in fields.items():
                    ok(close(by.get(d, {}).get(k), v), "%s %s %s = %s (want %s)" % (tag, d, k, by.get(d, {}).get(k), v))
            for k, v in want[latest].items():
                ok(close(st["state"].get(k), v), "%s interpreted %s = %s (latest %s)" % (tag, k, st["state"].get(k), v))
            # Every value in a date column comes from that date only (no mixing across columns).
            if tag == "A":
                ok("phosphorus" not in by.get("2026-08-14", {}), "A blank cell stays blank (no phosphorus 14 Aug)")
            async with pg.expect_download(timeout=30000) as dl:
                await pg.click("#comparePanel .compare-dl-btn.teal")
            ok((await dl.value).suggested_filename.endswith(".pdf"), tag + " Lab Flow Sheet PDF downloads")
            await pg.close()
        pg, st = await run(b, C_HTML, "cumulative-C.pdf")
        ok(st["cum"] == 0 and st["mode"] == "merge", "C requested/released dates are not a cumulative report")
        ok(close(st["state"].get("creatinine"), 2.3), "C single-date values still read")
        await pg.close()
        import html as H, subprocess
        rows = [(n, u, [H.escape(v) for v in vs], H.escape(r)) for n, u, vs, r in D_CUM]
        pg, st = await run(b, cum_page("CUMULATIVE REPORT", D_DATES, rows), "cumulative-D.pdf")
        by = {s["d"]: s["f"] for s in st["sessions"]}
        nov = by.get("2026-11-05", {})
        ok(close(by.get("2026-10-05", {}).get("phosphorus"), 6.1), "D Oct phosphorus 6.1")
        for k in ("phosphorus", "potassium", "uricacid"): ok(k not in nov, "D Nov %s stays blank (got %s)" % (k, nov.get(k)))
        ok(not any("ldl" in f for f in by.values()), "D an all-blank row takes nothing from its reference")
        cells = await pg.evaluate("""()=>Object.fromEntries([...document.querySelectorAll('#comparePanel tbody tr:not(.compare-domain-row)')]
          .map(r=>[r.cells[0].innerText.trim(),[...r.cells].slice(1,-1).map(c=>(c.querySelector('.compare-val')||c).innerText.trim())]))""")
        ph = [v for k, v in cells.items() if k.startswith("Phosph")]
        ok(ph and ph[0] == ["6.1", "\u2014", "5.8"], "D preview phosphorus row %s" % ph)
        up = [v for k, v in cells.items() if "UPCR" in k or "Protein" in k]
        ok(up and up[0][1] == "<0.1" and up[0][2] == "0.4", "D censored result keeps its < in the preview %s" % up)
        async with pg.expect_download(timeout=30000) as dl:
            await pg.click("#comparePanel .compare-dl-btn.teal")
        out = os.path.join(tempfile.gettempdir(), "cumulative-D-out.pdf"); await (await dl.value).save_as(out)
        txt = subprocess.run(["pdftotext", "-layout", out, "-"], capture_output=True, text=True).stdout
        line = [l for l in txt.splitlines() if "Phosph" in l]
        ok(line and "4.5" not in line[0] and "6.1" in line[0], "D PDF phosphorus row %s" % line[:1])
        ok("<0.1" in txt.replace("< ", "<"), "D censored result keeps its < in the PDF")
        await pg.close()
        pg, st = await run(b, single_page("Date Collected : 12/01/2026", E_ROWS), "cumulative-E.pdf")
        ok(not st["state"].get("phosphorus"), "E blank single-date result stays blank (got %s)" % st["state"].get("phosphorus"))
        ok(close(st["state"].get("creatinine"), 2.3), "E other values still read")
        await pg.close()
        await b.close()
    print("FAILURES", bad)
    sys.exit(1 if bad else 0)

asyncio.run(main())
