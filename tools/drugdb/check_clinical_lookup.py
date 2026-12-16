"""Exercise clinical landing search and label-only / protocol-specific estimates."""
from pathlib import Path
import sys
from playwright.sync_api import sync_playwright, expect

base=sys.argv[1].rstrip('/')+'/drugs/'
with sync_playwright() as pw:
    browser=pw.chromium.launch()
    for width in (390,768,1024,1350):
        p=browser.new_page(viewport={'width':width,'height':900},service_workers='block')
        p.set_default_timeout(5000)
        errors=[]
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.goto(base)
        field=p.locator('#dd-sq')
        for q,word,match,exclude in [
            ('analgesics ckd','No safety ranking','paracetamol','amoxicillin'),
            ('what can i give for pain in ckd?','No safety ranking','ibuprofen','amoxicillin'),
            ('antibiotics hd','Hemodialysis','amoxicillin','bleomycin'),
            ('pneumonia egfr 25','eGFR 25','azithromycin','fosfomycin'),
            ('diabetes ckd 4','CKD 4','metformin','amlodipine'),
            ('amoxicillin 70kg','70kg','amoxicillin','ibuprofen'),
            ('antibiotics for UTI','Label matches','fosfomycin','mesna'),
            ('complicated UTI','Label matches','ertapenem','fosfomycin'),
            ('antibiotics for pyelonephritis','Label matches','cefepime','nitrofurantoin'),
            ('anti-inflammatory Kidney-safe','No kidney safety ranking','ibuprofen','fosfomycin'),
            ('drugs for hypertension','Selected label','amlodipine','ibuprofen'),
            ('type 2 diabetes','Selected label','metformin','amlodipine'),
            ('antibiotics for pneumonia','Label matches','azithromycin','fosfomycin')]:
            field.fill(q)
            note=p.locator('#dd-sinfo .dd-topic')
            expect(note).to_contain_text(word)
            expect(note).to_be_visible()
            expect(note).to_be_in_viewport()
            assert note.bounding_box()["y"] >= field.bounding_box()["y"] + field.bounding_box()["height"]
            expect(p.locator('#dd-results a[href^="'+match+'."]')).to_have_count(1)
            expect(p.locator('#dd-results a[href^="'+exclude+'."]')).to_have_count(0)
            assert p.evaluate("document.documentElement.scrollWidth<=innerWidth")
            if len(sys.argv)>2 and q in ('antibiotics for UTI','anti-inflammatory Kidney-safe'):
                p.wait_for_timeout(300)
                p.screenshot(path=str(Path(sys.argv[2])/f'{match}-{width}.png'))
        field.fill('analgesics ckd')
        p.locator('#dd-sinfo [data-kidney]').click()
        expect(p.locator('#dd-f-k')).to_be_checked()
        expect(p.locator('#dd-results a[href^="ibuprofen."]')).to_have_count(1)
        p.locator('#dd-sinfo [data-kidney]').click()
        p.get_by_role('button',name='Remove CKD').click()
        expect(field).to_have_value('analgesics')
        field.fill('Eliquis')
        expect(p.locator('#dd-results li').first).to_contain_text('Apixaban')
        expect(p.locator('.dd-topic')).to_have_count(0)
        for slug in ('capecitabine','levofloxacin','canagliflozin'):
            p.goto(base+slug+'.html#kidney-dosing')
            box=p.locator('#kidney-dosing .dc-clearance')
            expect(box).to_be_visible()
            box.locator('[name=setting]').select_option('stable')
            box.locator('[name=sex]').select_option('f')
            box.locator('[name=age]').fill('65')
            box.locator('[name=scr]').fill('1')
            if slug!='canagliflozin':
                box.locator('[name=weight]').fill('72')
            if slug!='capecitabine':
                expect(box.locator('output')).to_contain_text('Verify')
                box.locator('[name=protocol]').select_option('yes')
            expect(box.locator('output')).to_contain_text('mL/min/1.73' if slug=='canagliflozin' else '63.75 mL/min')
        assert not errors,errors
        print(width,'passed',flush=True)
        p.close()
