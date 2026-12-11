"""Lab Interpreter: ruled hospital lab slips read from a phone photo (Dec 11 2026).

The RLMMC (Ospital Ning Angeles) chemistry and hematology slips are ruled grids on colored paper,
with traditional and SI results side by side, hemoglobin in g/L, hematocrit as a fraction, and
test names that a fold can cut off. Whole-page text recognition read them as noise ("No lab values
could be read"). This test draws SYNTHETIC slips in that layout (made-up values, no patient, no
staff names), photographs them tilted and shrunk the way a chat app forwards them, and checks
every value the reader returns. A wrong value fails the test; a missing one is reported.

Run from the repo root with a static server on port 8765:
  python3 -m http.server 8765 &  python3 tests/lab_interpreter_ruled_slip_playwright.py
"""
import asyncio, base64, json, sys
from playwright.async_api import async_playwright

URL = "http://localhost:8765/guides/lab-interpreter-guide.html"
CSS = """body{margin:0;background:#8a8478;font-family:'Century Gothic','URW Gothic',Futura,Arial,sans-serif}
.p{background:#fbfaf4;margin:30px;padding:14px 18px;transform:rotate(%sdeg);width:1180px}
table{border-collapse:collapse;width:100%%}td{border:2px solid #222;padding:3px 6px;font-size:15px;height:22px}
.b{font-weight:700;text-align:center;font-size:17px}.h{background:%s;text-align:center;font-weight:700;letter-spacing:4px;font-size:20px}
.cut{padding-left:0;text-indent:-46px;overflow:hidden;white-space:nowrap}.c{text-align:center}"""
HEAD = """<table><tr><td rowspan=4 style="width:38%%;font-weight:700">SAMPLE MEMORIAL MEDICAL CENTER<br><small>(test slip, synthetic)</small></td>
<td>Ward / O.R. #:</td><td></td></tr><tr><td>Name:</td><td>SYNTHETIC PATIENT</td></tr><tr><td>Age / Sex:</td><td></td></tr>
<tr><td>Date Requested:</td><td class=c>December 3, 2026</td></tr></table>"""
CHEM = HEAD + """<table><tr><td colspan=9 class=h>CLINICAL CHEMISTRY</td></tr>
<tr><td>ANALYTE</td><td class=c>Traditional</td><td class=c>S.I.</td><td colspan=2 class=c>Traditional</td><td class=c>S.I.</td><td>ANALYTE</td><td class=c>RESULT</td><td class=c>NORMAL RANGE</td></tr>
<tr><td>Glucose (FBS)</td><td></td><td></td><td colspan=2 class=c>74-106 mg/dl</td><td class=c>4.1-5.9 mmol/L</td><td rowspan=2>SGOT</td><td rowspan=2 class=b>31.0</td><td>M: 17-59 u/L</td></tr>
<tr><td rowspan=2 class=cut>BUN</td><td rowspan=2 class=b>21.0</td><td rowspan=2 class=b>7.5</td><td>M:</td><td>9-20 mg/dl</td><td class=c>3.2-7.1 mmol/L</td><td>F: 14-36 u/L</td></tr>
<tr><td>F:</td><td>7-17 mg/dl</td><td class=c>2.5-6.1 mmol/L</td><td rowspan=2>SGPT</td><td rowspan=2 class=b>24.0</td><td>M: 21-72 u/L</td></tr>
<tr><td rowspan=2 class=cut>Creatinine</td><td rowspan=2 class=b>1.3</td><td rowspan=2 class=b>114.9</td><td>M:</td><td>0.8-1.5 mg/dl</td><td class=c>71-133 umol/L</td><td>F: 9-52 u/L</td></tr>
<tr><td>F:</td><td>0.7-1.2 mg/dl</td><td class=c>62-106 umol/L</td><td>Amylase</td><td></td><td>30-110 U/L</td></tr>
<tr><td rowspan=2 class=cut>Uric Acid</td><td rowspan=2 class=b>6.1</td><td rowspan=2 class=b>362.8</td><td>M:</td><td>3.5-8.5 mg/dl</td><td class=c>208-506 umol/L</td><td>Alkaline Phosphatase</td><td></td><td>38-126 U/L</td></tr>
<tr><td>F:</td><td>2.5-6.2 mg/dl</td><td class=c>149-369 umol/L</td><td colspan=3 class=c><b>ELECTROLYTES</b></td></tr>
<tr><td>Cholesterol</td><td></td><td></td><td colspan=2 class=c>&lt; 200 mg/dl</td><td class=c>&lt; 5.2 mmol/L</td><td>Sodium</td><td class=b>139.2</td><td>135-145 mmol/L</td></tr>
<tr><td>Triglyceride</td><td></td><td></td><td colspan=2 class=c>&lt; 150 mg/dl</td><td class=c>&lt; 1.7 mmol/L</td><td>Potassium</td><td class=b>4.6</td><td>3.5-5.1 mmol/L</td></tr>
<tr><td>Calcium</td><td></td><td></td><td colspan=2 class=c>8.4-10.2 mg/dl</td><td class=c>2.1-2.54 mmol/L</td><td>Chloride</td><td></td><td>98-107 mmol/L</td></tr>
</table>"""
HEMA = HEAD + """<table><tr><td colspan=10 class=h>HEMATOLOGY</td></tr>
<tr><td>TEST</td><td class=c>RESULT</td><td colspan=2 class=c>NORMAL RANGE</td><td>SI Units</td><td>TEST</td><td class=c>RESULT</td><td colspan=2 class=c>NORMAL RANGE</td><td>SI Units</td></tr>
<tr><td rowspan=2>WBC ct.</td><td rowspan=2 class=b>7.2</td><td>Newborn: 10-20</td><td>Children: 4-11</td><td rowspan=2>x 10^9/L</td><td rowspan=2>Hemoglobin</td><td rowspan=2 class=b>132</td><td>Newborn: 136-196</td><td>F: 120-160</td><td rowspan=2>g/L</td></tr>
<tr><td>Infants: 4-15</td><td>Adult: 4-10</td><td>Children: 115-148</td><td>M: 130-180</td></tr>
<tr><td rowspan=2>RBC ct.</td><td rowspan=2 class=b>4.61</td><td>Newborn: 5.0-7.0</td><td>F: 4.0-5.4</td><td rowspan=2>x 10^12/L</td><td rowspan=2>Hematocrit</td><td rowspan=2 class=b>0.41</td><td>Newborn: 0.50-0.58</td><td>F: 0.37-0.43</td><td rowspan=2>L/L</td></tr>
<tr><td>Children: 3.8-5.4</td><td>M: 4.5-6.2</td><td>Children: 0.38-0.44</td><td>M: 0.40-0.50</td></tr>
<tr><td>Platelet ct.</td><td class=b>238</td><td colspan=2 class=c>170-400</td><td>x 10^9/L</td><td>MCV</td><td class=b>88.4</td><td colspan=2 class=c>80-100</td><td>fL</td></tr>
<tr><td>ESR</td><td></td><td colspan=2 class=c>M: 0-15</td><td>mm/hr</td><td>MCHC</td><td class=b>331</td><td colspan=2 class=c>320-360</td><td>g/L</td></tr>
</table>"""
WANT_CHEM = {"bun": "21", "creatinine": "1.3", "uricacid": "6.1", "ast": "31", "alt": "24", "sodium": "139.2", "potassium": "4.6"}
WANT_HEMA = {"wbc": "7.2", "rbc": "4.61", "platelets": "238", "hgb": "132", "hct": "41", "mcv": "88.4"}
READ = """async (d)=>{const bin=Uint8Array.from(atob(d),c=>c.charCodeAt(0));
  const f=new File([bin],'slip.jpg',{type:'image/jpeg'}); let wp=null; const gw=()=>wp||(wp=_ocrCreate(()=>{}));
  const t=await _readImageText(f,gw); (await wp).terminate(); const p=parseLabText(t);
  return {fields:p.fields, date:p.date};}"""

async def shoot(browser, body, deg, band):
    pg = await browser.new_page(viewport={"width": 1320, "height": 760})
    await pg.set_content("<style>" + CSS % (deg, band) + "</style><div class=p>" + body + "</div>")
    png = await pg.screenshot(type="jpeg", quality=70, full_page=True)
    await pg.close()
    return base64.b64encode(png).decode()

async def main():
    wrong = missing = 0
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="chrome")
        reader = await b.new_page()
        await reader.goto(URL, wait_until="domcontentloaded")
        await reader.wait_for_timeout(800)
        for name, body, want, band in (("chemistry", CHEM, WANT_CHEM, "#9fd0e6"), ("hematology", HEMA, WANT_HEMA, "#f2a9de")):
            for deg in (0, 1.8, -2.4):
                got = await reader.evaluate(READ, await shoot(b, body, deg, band))
                f = got["fields"]
                for k, v in want.items():
                    if f.get(k) is None: missing += 1; print("MISS ", name, deg, k, "want", v)
                    elif f[k] != v: wrong += 1; print("WRONG", name, deg, k, f[k], "want", v)
                    else: print("PASS ", name, deg, k, v)
                extra = {k: v for k, v in f.items() if k not in want}
                if extra: wrong += len(extra); print("WRONG", name, deg, "values not on the slip:", json.dumps(extra))
                if got["date"] != "2026-12-03": print("NOTE ", name, deg, "date", got["date"])
        await b.close()
    print("WRONG", wrong, "MISSING", missing)
    sys.exit(1 if wrong or missing > 4 else 0)

asyncio.run(main())
