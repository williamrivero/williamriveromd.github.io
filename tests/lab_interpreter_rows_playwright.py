"""Lab Interpreter row reader: dual-unit rows, em-dash reference ranges, decimals dropped by
text recognition, and the automatic hemodialysis setting (Dec 8 2026). Synthetic rows only.

Run from the repo root with a static server on port 8765:
  python3 -m http.server 8765 &  python3 tests/lab_interpreter_rows_playwright.py
"""
import asyncio, json, sys
from playwright.async_api import async_playwright

URL = "http://localhost:8765/guides/lab-interpreter-guide.html"
CHEM = [  # as text recognition returns a traditional + S.I. two-column report
    "Blood Urea Nitrogen (Pre-BUN) | 88.20 | 7.30 — 26.60 mg/dL | 31.50 | 2.60 — 9.50 mmol/L",
    "Blood Urea Nitrogen (Post-BUN) | 26.04 | 7.30 — 26.60 mg/dL | 9.30 | 2.60 — 9.50 mmol/L",
    "Creatinine | 984 | 0.67 — 1.17 mg/dL | 869.86 | 59-104 pmol/L",        # decimal dropped
    "Sodium | 137.20 | 133 — 143 mEq/L | 137.20 | 133 — 143 mmol/L",
    "Potassium | 4.62 | 3.50 — 5.30 mEq/L | 4.62 | 3.50 — 5.30 mmol/L",   # result below the range's top
    "Inorganic Phosphorus | 5.88 | 25-45mg/dL | 1.90 | 0.81 — 1.45 mmol/L",
    "Total Calcium | 8.72 | 8.44 — 10.08 mg/dL | 218 | 2.11 —2.52",        # SI decimal dropped
]
CBC = [
    "Hematocrit | L | 031 | 040-054LL",
    "Hemoglobin | L | 98 | 135-175 g/L",
    "RBC Count | L | 346 | 460-620x10\"/L",
    "WBC Count | 6.80 | 460-10.20 x 10°L",
    "Platelet Count | 212 | 150 — 450 x 10°L",
    "MCV | 896 | 80.0— 100 fL",
]
WANT_CHEM = {"bun_pre": "88.2", "bun_post": "26.04", "creatinine": "9.84", "sodium": "137.2",
             "potassium": "4.62", "phosphorus": "5.88", "calcium": "8.72"}
WANT_CBC = {"hct": "31", "hgb": "98", "rbc": "3.46", "wbc": "6.8", "platelets": "212", "mcv": "89.6"}
# A clean PDF row (not OCR) keeps its value as printed: no decimal guessing.
PDF = ["Glucose (FBS) | 1048 | 70 — 110 mg/dL"]

async def main():
    fails = 0
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="chrome")
        pg = await b.new_page()
        await pg.goto(URL, wait_until="domcontentloaded")
        await pg.wait_for_timeout(800)
        js = """(a)=>{const mk=(t,ocr)=>({text:t,cells:t.split(' | ').map(s=>({s})),ocr,page:0});
                return parseLabRows(a.rows.map(t=>mk(t,a.ocr)));}"""
        for name, rows, want, ocr in (("chem", CHEM, WANT_CHEM, True), ("cbc", CBC, WANT_CBC, True)):
            got = await pg.evaluate(js, {"rows": rows, "ocr": ocr})
            for k, v in want.items():
                ok = got.get(k) == v
                fails += not ok
                print(("PASS" if ok else "FAIL"), name, k, got.get(k), "want", v)
        got = await pg.evaluate(js, {"rows": PDF, "ocr": False})
        ok = got.get("fbs") in (None, "1048")
        fails += not ok
        print(("PASS" if ok else "FAIL"), "pdf fbs untouched", got.get("fbs"))
        st = await pg.evaluate("""()=>{applyExtractedFields({fields:{bun_pre:'88.2',bun_post:'26.04',creatinine:'9.84'},unitSys:'Conventional (US)'});
              return {diag:document.getElementById('ctx-diag').value, stage:document.getElementById('ctx-stage').value, hd:STATE.isHD,
                      note:!!document.querySelector('#uploadResults .ld-done')};}""")
        ok = st == {"diag": "eskd-hd", "stage": "G5", "hd": True, "note": True}
        fails += not ok
        print(("PASS" if ok else "FAIL"), "auto hemodialysis", json.dumps(st))
        st = await pg.evaluate("""()=>{clearAll(); document.getElementById('ctx-diag').value='transplant'; onDiagChange();
              applyExtractedFields({fields:{bun_post:'26'},unitSys:'Conventional (US)'});
              return document.getElementById('ctx-diag').value;}""")
        ok = st == "transplant"
        fails += not ok
        print(("PASS" if ok else "FAIL"), "transplant left alone", st)
        await b.close()
    print("FAILURES", fails)
    sys.exit(1 if fails else 0)

asyncio.run(main())
