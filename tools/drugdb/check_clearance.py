"""Regression tests for adult equation selection. Synthetic inputs only."""
import sys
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
        page.goto(base+'apixaban.html#kidney-dosing')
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
