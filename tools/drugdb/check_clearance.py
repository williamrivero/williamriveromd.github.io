"""Regression tests for adult equation selection. Synthetic inputs only."""
import sys
import json
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

base = sys.argv[1].rstrip('/') + '/drugs/'
with sync_playwright() as pw:
    browser = pw.chromium.launch()
    for width in (390, 1350):
        page = browser.new_page(viewport={'width':width,'height':850}, service_workers='block')
        page.set_default_timeout(4500)
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        for drug, expected in [('meropenem','70.00 mL/min'), ('metformin','81.98 mL/min/1.73 m²'),
                               ('amoxicillin','85.76 mL/min'), ('levetiracetam','66.92 mL/min/1.73 m²')]:
            page.goto(base+drug+'.html#kidney-dosing')
            box = page.locator('#kidney-dosing .dc-clearance')
            expect(box).to_be_visible()
            box.locator('[name=setting]').select_option('stable')
            box.locator('[name=sex]').select_option('m')
            for name,value in [('age','68'),('scr','1'),('weight','70'),('height','170')]:
                field = box.locator(f'[name={name}]')
                if field.count():
                    field.fill(value)
            out = box.locator('output')
            print(width,drug,out.inner_text(),flush=True)
            expect(out).to_contain_text(expected)
            box.locator('[name=unit]').select_option('µmol/L')
            box.locator('[name=scr]').fill('88.4')
            expect(out).to_contain_text(expected)
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
            box.locator('[name=setting]').select_option(index=2)
            expect(out).to_contain_text('withheld')
            box.locator('button').click()
            expect(box.locator('[name=scr]')).to_have_value('')
        page.goto(base+'amlodipine.html#kidney-dosing')
        box = page.locator('#kidney-dosing .dc-clearance')
        picker = box.locator('[name=equation]')
        expect(picker).to_have_value('')
        expect(box.locator('output')).to_have_count(0)
        for equation, expected in [('crcl','70.00 mL/min'), ('egfr','81.98 mL/min/1.73 m²'),
                                   ('absolute','85.76 mL/min'), ('adjusted','66.92 mL/min/1.73 m²')]:
            picker.select_option(equation)
            expect(box.locator('[name=scr]')).to_have_value('')
            box.locator('[name=setting]').select_option('stable')
            box.locator('[name=sex]').select_option('m')
            for name,value in [('age','68'),('scr','1'),('weight','70'),('height','170')]:
                field = box.locator(f'[name={name}]')
                if field.count():
                    field.fill(value)
            expect(box.locator('output')).to_contain_text(expected)
            for i in (2,3,4):
                box.locator('[name=setting]').select_option(index=i)
                expect(box.locator('output')).to_contain_text('withheld')
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
        box.locator('button').click()
        expect(picker).to_have_value('')
        expect(box.locator('output')).to_have_count(0)
        page.goto(base+'apixaban.html#kidney-dosing')
        af = page.locator('#kidney-dosing .dc-clearance')
        expect(af.locator('[name=equation]')).to_have_count(0)
        af.locator('[name=setting]').select_option('stable')
        af.locator('[name=age]').fill('80')
        af.locator('[name=weight]').fill('61')
        for unit,low,high in [('mg/dL','1.49','1.5'), ('µmol/L','132.59','132.6')]:
            af.locator('[name=unit]').select_option(unit)
            af.locator('[name=scr]').fill(low)
            expect(af.locator('output')).to_contain_text('1 of 3')
            af.locator('[name=scr]').fill(high)
            expect(af.locator('output')).to_contain_text('2 of 3')
        af.locator('[name=weight]').fill('60')
        expect(af.locator('output')).to_contain_text('3 of 3')
        af.locator('[name=setting]').select_option(index=2)
        expect(af.locator('output')).not_to_contain_text('of 3')
        page.goto(base+'carboplatin.html#kidney-dosing')
        calvert = page.locator('#kidney-dosing .dc-clearance')
        calvert.locator('[name=setting]').select_option('stable')
        calvert.locator('[name=auc]').fill('5')
        calvert.locator('[name=gfr]').fill('70')
        expect(calvert.locator('output')).to_contain_text('475 mg')
        calvert.locator('[name=gfr]').fill('')
        expect(calvert.locator('output')).not_to_contain_text('475 mg')
        for slug,weight in [('tenofovir-disoproxil','Ideal (lean) weight'),('rivaroxaban','Actual weight')]:
            page.goto(base+slug+'.html#kidney-dosing')
            expect(page.locator('#kidney-dosing .dc-clearance')).to_contain_text(weight)
        page.goto(base+'nirmatrelvir-ritonavir.html#kidney-dosing')
        expect(page.locator('#kidney-dosing .dc-clearance [name=protocol]')).to_be_visible()
        page.goto(base)
        for drug, title in [('edoxaban','Edoxaban'),('Lixiana','Edoxaban'),('dofetilide','Dofetilide')]:
            page.fill('#dd-sq',drug)
            panel = page.locator('#dc-external')
            expect(panel).to_contain_text(title)
            expect(panel).to_contain_text('Cockcroft–Gault')
            expect(page.locator('#dd-results li')).to_have_count(0)
            page.fill('#dd-sq','')
            expect(panel).to_have_count(0)
        page.goto(base+'insulin-glargine.html#kidney-dosing')
        expect(page.locator('#kidney-dosing .dc-clearance')).to_have_count(0)
        page.goto(base)
        page.click('[data-ml=open]')
        page.fill('#ml-query','meropenem')
        page.click('[data-pick=meropenem]')
        page.click('[data-ml=kidney]')
        expect(page.locator('.ml-entry .dc-clearance')).to_be_visible()
        page.goto(base+'rx-check.html')
        for drug in ('meropenem','metformin','apixaban'):
            page.fill('#rxc-q',drug)
            page.locator('#rxc-sug [data-s="'+drug+'"]').click()
        page.fill('#rxc-age','68')
        page.select_option('#rxc-sex','m')
        page.fill('#rxc-scr','1')
        panel=page.locator('#rxc-kf')
        expect(panel).to_contain_text('Missing Cockcroft')
        expect(panel).to_contain_text('Verify the dosing method')
        page.fill('#rxc-wt','70')
        expect(panel).to_contain_text('Cockcroft–Gault CrCl 70')
        page.click('.rxc-direct summary')
        page.fill('#rxc-crcl-in','29.9')
        expect(panel).to_contain_text('Confirm the entered equation')
        page.check('#rxc-confirm-method')
        expect(panel).to_contain_text('Entered CrCl 29.9')
        page.fill('#rxc-crcl-in','31')
        expect(panel).to_contain_text('Confirm the entered equation')
        page.check('#rxc-aki')
        expect(panel).to_contain_text('withheld')
        assert not errors,errors
        page.close()

    # A medicine with a kidney badge must expose an inline calculation on
    # the monograph and in the list, even when no equation can be preselected.
    root = Path(__file__).resolve().parents[2] / 'drugs'
    slugs = [r['s'] for r in json.loads((root/'search-index.json').read_text()) if r.get('k')]
    assert slugs
    page = browser.new_page(viewport={'width':390,'height':850}, service_workers='block')
    page.set_default_timeout(6000)
    page.route('**/*', lambda route: route.continue_() if route.request.url.startswith(base.split('/drugs/')[0]+'/') else route.abort())
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    manual = []
    for slug in slugs:
        page.goto(base+slug+'.html#kidney-dosing',wait_until='domcontentloaded')
        box = page.locator('#kidney-dosing .dc-clearance')
        expect(box).to_be_visible()
        if box.locator('[name=equation]').count():
            manual.append(slug)
            expect(box.locator('[name=equation]')).to_have_value('')
        else:
            expect(box.locator('[name=setting]')).to_be_visible()
    page.goto(base)
    for start in range(0,len(slugs),12):
        batch = slugs[start:start+12]
        page.evaluate("ids=>sessionStorage.setItem('dosis-medication-list-v1',JSON.stringify(ids))",batch)
        page.reload()
        page.click('[data-ml=open]')
        page.click('[data-ml=kidney]')
        expect(page.locator('.ml-entry .dc-clearance')).to_have_count(len(batch))
        expect(page.locator('.ml-entry [name=equation]')).to_have_count(sum(s in manual for s in batch))
    assert not errors, errors
    print(len(slugs), 'badges checked on pages and lists,', len(manual), 'with manual equation choice')
