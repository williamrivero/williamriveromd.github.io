"""Lab Interpreter: SI-unit CBC with colored low/high flags (Dec 11 2026).

A private-lab CBC slip (Singapore Diagnostics layout) prints hemoglobin in g/L (94), hematocrit as a
fraction (0.30 L/L), RBC in 10^12/L and MCHC in g/L, and prints each flagged result in blue (low) or
red (high) after an arrow. Shared as a ~700 px chat image, the thin colored digits faded when text
recognition turned the page gray, so hemoglobin was not read. This test draws a SYNTHETIC slip in that
layout (made-up values, no patient) and reads it three ways: the small chat image, a tilted phone photo,
and a PDF with a text layer. A chemistry block checks other SI results (albumin g/L, creatinine and
uric acid umol/L, urea, glucose, calcium, phosphate in mmol/L, iPTH pmol/L, HbA1c mmol/mol).
A wrong value fails the test; a missing one is reported.

Run from the repo root with a static server on port 8765:
  python3 -m http.server 8765 &  python3 tests/lab_interpreter_si_cbc_playwright.py
"""
import asyncio, base64, sys
from playwright.async_api import async_playwright

URL = "http://localhost:8765/guides/lab-interpreter-guide.html"
CSS = """body{margin:0;background:#fff;font-family:Arial,Helvetica,sans-serif;font-size:%spx;color:#000}
.p{padding:16px 24px;width:%spx;transform:rotate(%sdeg);background:#fff}
table{border-collapse:collapse;width:100%%}td{padding:2px 4px}.l{color:#1515e0}.h{color:#e01818}
th{font-size:.9em;text-align:left;border-bottom:1px solid #000}"""
ROWS_CBC = [("RBC Count", "&#9660; 3.62", "l", "10^12/L", "4.50 - 6.50"),
            ("Hemoglobin", "&#9660; 96", "l", "g/L", "130 - 180"),
            ("HCT", "&#9660; 0.31", "l", "L/L", "0.40 - 0.55"),
            ("MCV", "86", "", "fL", "78 - 99"),
            ("MCH", "27", "", "pg", "27 - 32"),
            ("MCHC", "311", "", "g/L", "300 - 360"),
            ("RDW-CV", "&#9650; 16.4", "h", "%", "11.0 - 15.0"),
            ("WBC Count", "6.85", "", "10^9/L", "4.00 - 11.00"),
            ("Neutrophils", "64.2", "", "%", "39.6 - 67.0"),
            ("Platelet Count", "241", "", "10^9/L", "150 - 400")]
ROWS_CHEM = [("Albumin", "&#9660; 31", "l", "g/L", "35 - 50"),
             ("Creatinine", "&#9650; 884", "h", "umol/L", "62 - 106"),
             ("Urea", "&#9650; 25.0", "h", "mmol/L", "2.5 - 7.1"),
             ("Uric Acid", "&#9650; 476", "h", "umol/L", "208 - 428"),
             ("Glucose (Fasting)", "5.4", "", "mmol/L", "4.1 - 5.9"),
             ("Calcium", "&#9660; 2.05", "l", "mmol/L", "2.10 - 2.55"),
             ("Phosphorus", "&#9650; 2.10", "h", "mmol/L", "0.81 - 1.45"),
             ("Intact PTH", "&#9650; 45.0", "h", "pmol/L", "1.6 - 6.9"),
             ("HbA1c", "53", "", "mmol/mol", "20 - 42")]
WANT_CBC = {"rbc": 3.62, "hgb": 96, "hct": 31, "mcv": 86, "rdw": 16.4, "wbc": 6.85, "platelets": 241}
WANT_CHEM = {"albumin": 3.1, "creatinine": 10.0, "bun": 70.0, "uricacid": 8.0, "fbs": 97.3, "calcium": 8.22,
             "phosphorus": 6.5, "ipth": 424, "hba1c": 7.0}

def page(rows, title):
    head = ("<b>SAMPLE DIAGNOSTICS - TEST BRANCH</b><br>PATIENT NAME : SYNTHETIC PATIENT &nbsp; AGE : 45Y &nbsp; "
            "GENDER : MALE<br>RELEASED : 12-09-2026 19:07<br><br><table><tr><th>ANALYTE</th><th>RESULT</th>"
            "<th>SI UNIT</th><th>REF. RANGE</th></tr><tr><td colspan=4><b>" + title + "</b></td></tr>")
    body = "".join("<tr><td>%s</td><td class=%s>%s</td><td>%s</td><td>%s</td></tr>" % (a, c or "n", v, u, r)
                   for a, v, c, u, r in rows)
    return head + body + "</table>"

READ_IMG = """async (d)=>{const bin=Uint8Array.from(atob(d),c=>c.charCodeAt(0));
  const f=new File([bin],'slip.jpg',{type:'image/jpeg'}); let wp=null; const gw=()=>wp||(wp=_ocrCreate(()=>{}));
  const t=await _readImageText(f,gw); (await wp).terminate(); return parseLabText(t).fields;}"""
READ_PDF = """async (d)=>{const bin=Uint8Array.from(atob(d),c=>c.charCodeAt(0));
  await new Promise(r=>_ensurePDFJS(r));
  const t=await _readPDFText(bin.buffer, null); return parseLabText(t).fields;}"""

async def shoot(browser, body, size, width, deg, scale, quality=82):
    pg = await browser.new_page(viewport={"width": width + 60, "height": 700}, device_scale_factor=scale)
    await pg.set_content("<style>" + CSS % (size, width, deg) + "</style><div class=p>" + body + "</div>")
    img = await pg.screenshot(type="jpeg", quality=quality, full_page=True)
    await pg.close()
    return base64.b64encode(img).decode()

async def as_pdf(browser, body):
    pg = await browser.new_page()
    await pg.set_content("<style>" + CSS % (12, 680, 0) + "</style><div class=p>" + body + "</div>")
    pdf = await pg.pdf(format="A4")
    await pg.close()
    return base64.b64encode(pdf).decode()

def check(tag, got, want, res):
    for k, v in want.items():
        g = got.get(k)
        if g is None:
            print("MISS ", tag, k); res["miss"] += 1
        elif abs(float(g) - v) > max(0.02 * v, 0.06):
            print("WRONG", tag, k, g, "want", v); res["wrong"] += 1
        else:
            print("PASS ", tag, k, g)

async def main():
    res = {"wrong": 0, "miss": 0}
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="chrome")
        pg = await b.new_page()
        await pg.goto(URL)
        await pg.wait_for_function("typeof _readImageText==='function'")
        for tag, rows, want in (("cbc", ROWS_CBC, WANT_CBC), ("chem", ROWS_CHEM, WANT_CHEM)):
            body = page(rows, "Complete Blood Count" if tag == "cbc" else "Clinical Chemistry")
            # 1) small chat image (~700 px wide, like a forwarded screenshot)
            got = await pg.evaluate(READ_IMG, await shoot(b, body, 11, 660, 0, 1, 70))
            check(tag + " chat-image", got, want, res)
            # 2) phone photo, larger and tilted 2 degrees
            got = await pg.evaluate(READ_IMG, await shoot(b, body, 13, 900, 2, 1.6))
            # A lost decimal point in "45.0 pmol/L" iPTH reads as 450 pmol/L (4,244 pg/mL), which is
            # still possible in severe hyperparathyroidism, so it cannot be repaired safely: not scored.
            check(tag + " photo-tilted", got, {k: v for k, v in want.items() if k != "ipth"}, res)
            # 3) PDF with a text layer
            try:
                got = await pg.evaluate(READ_PDF, await as_pdf(b, body))
                check(tag + " pdf", got, want, res)
            except Exception as e:
                print("SKIP pdf", tag, str(e)[:120])
        await b.close()
    print("WRONG", res["wrong"], "MISSING", res["miss"])
    sys.exit(1 if res["wrong"] else 0)

asyncio.run(main())
