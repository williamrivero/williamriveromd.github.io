"""Rx Check prescription reader: synthetic cases built from failures seen on real
Philippine prescriptions (SeriousMD layout, combination products, supplements,
glucose supplies). No patient data. Run with a static server on :8765:
  python3 -m http.server 8765 &  python3 tests/rx_check_import.py
"""
import asyncio, sys
from playwright.async_api import async_playwright

LINES = [  # (line, names that must be added, names that must NOT be added)
    ("1 Telmisartan, Amlodipine Besilate (TWYNSTA) 40mg/5mg / Tablet #90", ["Amlodipine", "Telmisartan"], []),
    ("1 Telmisartan, Hydrochlorothiazide (MICARDIS PLUS) 80mg/12.5mg / #90 Tablet", ["Hydrochlorothiazide", "Telmisartan"], []),
    ("11 Atorvastatin Calcium (AVATOR) 40mg / Tablet #90", ["Atorvastatin"], ["Calcium"]),
    ("14 Losartan Potassium (ANZAR) 50mg / Tablet #90", ["Losartan"], ["Natrasol"]),
    ("6 Fluticasone Furoate, Umeclidinium Bromide, Vilanterol Trifenatate #1", ["Fluticasone + Umeclidinium + Vilanterol"], []),
    ("11 Cetirizine + Montelukast (Co-Altria) 10/5 mg tablet, 30 tablets", ["Cetirizine + Montelukast"], ["Levocetirizine"]),
    ("20 Co-Amoxiclav (Amoxicillin, Clavulanic Acid) (AUGMENTIN) #14", ["Amoxicillin + clavulanic acid"], ["Co - amoxiclav"]),
    ("2 Acetylsalicylic Acid (Aspen) 80 mg tablet, 30 tablets", ["Aspirin"], []),
    ("5 Epoetin (EPOSINO) 4000IU/mL / Solution for Injection #36", ["Epoetin alfa"], []),
    ("7 Coenzyme Q10 (COQ10) 100mg / Capsule #90", ["Ubidecarenone"], []),
    ("10 Probiotic (RENADYL) 45bn units / Capsule #90", ["RENADYL"], []),
    ("5 Alpha-Lipoic Acid, Gamma-Linolenic Acid, Vitamins, Selenium, Zinc #90 (VENAMAX) Multiple / Capsule", ["VENAMAX"], ["Zinc"]),
    ("3 S-Adenosylmethionine (Amso PR) 200 mg capsule, 30 capsules", ["Not recognized"], ["Tamsulosin"]),
    ("14 Blood glucose test strips #100", [], ["Glucose"]),
    ("metformin\nlosartan", ["Metformin", "Losartan"], []),
    ("metformin 500 mg\nlosartan 50 mg", ["Metformin", "Losartan"], []),
    ("metformin\nlosartn", ["Metformin", "Not recognized"], []),
    ("Metformin 500 mg\nonce daily\nafter dinner", ["Metformin"], []),
    # Jan 1 2027: every apparent medicine line after a recognized one is accounted for, Sig lines are not
    ("Metformin 500 mg OD\nLosartan 50 mg OD\nfictionaldemodrug 10 mg", ["Metformin", "Losartan", "fictionaldemodrug 10 mg"], []),
    ("Metformin 500 mg OD\nLosartan 50 mg OD\nfictionaldemodrug", ["fictionaldemodrug"], []),
    ("Metformin 500 mg OD\nLosartan 50 mg OD\nFictionaldemodrug 10 mg", ["Fictionaldemodrug 10 mg"], []),
    ("Metformin 500 mg OD\nLosartan 50 mg OD\nFictionaldemodrug", ["Not recognized", "Fictionaldemodrug"], []),
    ("Metformin 500 mg OD\nFictionaldemodrug 1 tab OD", ["Fictionaldemodrug 1 tab OD"], []),
    ("Metformin 500 mg OD\nfictional demodrug forte 10mg/5ml twice daily", ["fictional demodrug forte"], []),
    ("Metformin 500 mg OD\ntake fictionaldemodrug 10 mg at night", ["take fictionaldemodrug"], []),
    ("Metformin 500 mg OD\nfictionaldemodrug bid\nLosartan 50 mg OD", ["fictionaldemodrug bid", "Losartan"], []),
    ("Metformin 500 mg\ntake 1 tablet twice daily\nwith food, then 1000 mg after dinner\nincrease to 850 mg after 2 weeks\nmaximum 2 g daily\numinom ng 1 tablet tuwing umaga\navoid alcohol\nfor diabetes 30 days", ["Metformin"], ["Not recognized"]),
    ("12 Continuous glucose monitoring sensors (OTTAI) Up to 14 days per #7 sensor", [], ["Glucose"]),
]
SMD = """Age/Sex: 64 / M   Weight: 70 kg   Creatinine: 2.1 mg/dL
1   Febuxostat    (FURIC)   40mg / Tablet                                          #90
    Sig: Take one 40
    mg tablet orally each morning with or without food for 90 days.
2   Insulin Glargine   (LANTUS)       100IU/mL / Solution for        #6
    Injection (SC)
    Sig: Inject 15 units subcutaneously once daily.
    2026. Treat glucose <70 mg/dL and contact clinic.
3   Spironolactone (ALDACTONE) 25mg / Tablet #30
    Sig: Take 1 tablet every morning."""

async def main():
    bad = 0
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="chrome"); ctx = await b.new_context(service_workers='block')
        pg = await ctx.new_page(); pg.on('dialog', lambda d: asyncio.ensure_future(d.accept()))
        await pg.goto('http://localhost:8765/drugs/rx-check.html'); await pg.wait_for_timeout(2000)
        async def run(txt):
            await pg.evaluate("()=>document.getElementById('rxc-clear').click()"); await pg.wait_for_timeout(80)
            await pg.fill('#dd-ix-ta', txt); await pg.click('#dd-ix-parse'); await pg.wait_for_timeout(400)
            return '\n'.join(x for x in (await pg.inner_text('#rxc-import-msg')).split('\n') if x.startswith(('Added', 'Not recognized')))
        for line, want, nope in LINES:
            m = await run(line)
            ok = all(w in m for w in want) and not any((', ' + n + '.') in m or (': ' + n + '.') in m or (': ' + n + ',') in m or (', ' + n + ',') in m for n in nope)
            if not ok: bad += 1; print('FAIL', line, '=>', m)
        m = await run(SMD)
        if 'Glucose' in m or 'Not recognized' in m or not all(x in m for x in ('Febuxostat', 'Insulin glargine', 'Spironolactone')):
            bad += 1; print('FAIL SeriousMD layout =>', m)
        await b.close()
    print('rx_check_import:', len(LINES) + 1 - bad, 'of', len(LINES) + 1, 'passed'); sys.exit(1 if bad else 0)
asyncio.run(main())
