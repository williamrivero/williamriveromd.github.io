"""Exercise clinical landing search and label-only / protocol-specific estimates."""
from pathlib import Path
import sys
import re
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
            ('secondary hyperparathyroidism CKD','different populations','calcifediol','metformin'),
            ('analgesics','Includes NSAIDs','ibuprofen','amoxicillin'),
            ('CKD anemia','Anemia due to CKD','epoetin-alfa','iron-sucrose'),
            ('iron deficiency anaemia in CKD','Iron deficiency anemia','iron-sucrose','epoetin-alfa'),
            ('diabetic nephropathy','Diabetic nephropathy','irbesartan','amlodipine'),
            ('renal oedema','Edema associated','furosemide','losartan'),
            ('SHPT HD','Secondary hyperparathyroidism','cinacalcet','calcifediol'),
            ('SHPT PD','Secondary hyperparathyroidism','paricalcitol','calcitriol'),
            ('SHPT PD','Secondary hyperparathyroidism','paricalcitol','calcifediol'),
            ('secondary hyperparathyroidism CKD stage 3','Secondary hyperparathyroidism','calcifediol','cinacalcet'),
            ('GERD','Selected label','famotidine','pantoprazole'),
            ('osteoporosis','Selected label','denosumab','metformin'),
            ('phosphate binders','CKD on dialysis','sevelamer','omeprazole'),
            ('heart failure','Selected label','empagliflozin','metformin'),
            ('AFib','Nonvalvular','apixaban','amlodipine'),
            ('gout','chronic management','allopurinol','colchicine'),
            ('gout flares','acute treatment','colchicine','allopurinol'),
            ('nephrotic syndrome','Nephrotic syndrome','prednisone','furosemide'),
            ('DVT','Venous thromboembolism','enoxaparin','clopidogrel'),
            ('dyslipidaemia','Dyslipidemia','rosuvastatin','amlodipine-valsartan'),
            ('angina','Angina','ranolazine','losartan'),
            ('diabetic neuropathy','neuropathic pain','pregabalin','gabapentin'),
            ('SHPT CKD stage 3','Secondary hyperparathyroidism','calcitriol','cinacalcet'),
            ('cystitis','Cystitis','nitrofurantoin','amikacin'),
            ('pyelonephritis','Pyelonephritis','ciprofloxacin','nitrofurantoin'),
            ('complicated UTI','Complicated UTI','amikacin','nitrofurantoin'),
            ('pneumonia','Pneumonia','cefotaxime','nitrofurantoin'),
            ('pneumonia','Guideline-listed','ampicillin-sulbactam','fosfomycin'),
            ('complicated UTI','Guideline-listed','piperacillin-tazobactam','nitrofurantoin'),
            ('CKD','Selected label','dapagliflozin','lisinopril'),
            ('sglt2 inhibitors','Indexed class','empagliflozin','metformin-sitagliptin'),
            ('acei','Indexed class','lisinopril','losartan'),
            ('DPP4','Indexed class','sitagliptin','empagliflozin'),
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
            note=p.locator('#dd-sinfo .dd-topic:not(.dd-suggest)')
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
        for query in ('SHPT CKD stage 5','SHPT CRRT','diabetic nephropathy PD'):
            field.fill(query)
            expect(p.locator('#dd-sinfo')).to_contain_text('no verified search mapping')
            expect(p.locator('#dd-results li')).to_have_count(0)
        for query, message in [('SHPT CKD 4a','no verified search mapping'),
                               ('phosphate binders CKD 3','requires dialysis'),
                               ('phosphate binders CRRT','requires dialysis'),
                               ('UTI HD PD','one dialysis setting'),
                               ('metformin 0kg','positive weight'),
                               ('safe ibuprofen CKD','cannot establish kidney safety')]:
            field.fill(query)
            expect(p.locator('#dd-sinfo')).to_contain_text(message)
            expect(p.locator('#dd-results li')).to_have_count(0)
            expect(p.locator('.dd-suggest')).to_have_count(0)
        for query, detail in [('GERD','weight 40 kg or more'),('osteoporosis','Prolia only'),
                              ('renal edema','Furosemide injection')]:
            field.fill(query)
            expect(p.locator('#dd-results')).to_contain_text(detail)
        field.fill('analgesics')
        alternate=p.locator('#dd-results .dd-sub a[role=option]').first
        expect(alternate).to_be_visible()
        expect(p.locator('#dd-results [role=option] a')).to_have_count(0)
        pos=alternate.evaluate("el=>[...document.querySelectorAll('#dd-results [role=option]')].indexOf(el)")
        for _ in range(pos+1):
            field.press('ArrowDown')
        expect(field).to_have_attribute('aria-activedescendant',alternate.get_attribute('id'))
        field.fill('CKD anaemia HD')
        expect(p.locator('#dd-results')).to_contain_text('conversion after hemoglobin stabilization')
        field.fill('renal edema')
        expect(p.locator('#dd-results')).to_contain_text('Intramuscular / Intravenous')
        expect(p.locator('#dd-results')).to_contain_text('Oral')
        suggestions=p.locator('.dd-suggest button')
        field.fill('antibiotics')
        expect(suggestions).to_have_count(3)
        suggestions.first.focus()
        p.keyboard.press('ArrowRight')
        expect(suggestions.nth(1)).to_be_focused()
        p.keyboard.press('Escape')
        expect(field).to_be_focused()
        expect(field).to_have_value('antibiotics')
        suggestions.first.press('Enter')
        expect(field).to_have_value('Antibiotics for UTI')
        expect(suggestions).to_have_count(2)
        suggestions.nth(1).click()
        expect(field).to_have_value('Complicated UTI')
        expect(p.locator('#dd-results')).not_to_contain_text('Fosfomycin')
        for term in ('antibiotics for UTI in pregnancy','anti-inflammatory for CKD in pregnancy','CKD stage 4'):
            field.fill(term)
            expect(p.locator('#dd-sinfo')).to_contain_text(re.compile('No match|Unmatched|Include a medicine'))
            expect(suggestions).to_have_count(0)
            expect(p.locator('#dd-results li')).to_have_count(0)
        field.fill('osteo')
        expect(suggestions.first).to_have_text('Osteoporosis')
        suggestions.first.press('Enter')
        expect(p.locator('.dd-scope')).to_have_count(8)
        field.fill('Phos')
        expect(p.locator('#dd-results')).to_contain_text('Phospholipids')
        expect(suggestions).to_have_count(0)
        field.fill('ARB')
        expect(p.locator('#dd-results')).to_contain_text('Telmisartan')
        p.get_by_role('button',name='Angiotensin receptor blockers',exact=True).click()
        expect(p.locator('#dd-results')).to_contain_text('Losartan')
        field.fill('antibiotics for UTI')
        p.get_by_role('button',name='Show HD status').click()
        expect(field).to_have_value('antibiotics for UTI HD')
        expect(p.locator('#dd-results [data-setting]').first).to_be_visible()
        p.get_by_role('button',name='Remove Hemodialysis').click()
        expect(field).to_have_value('antibiotics for uti')
        for query, status in [('meropenem HD','HD · NO DATA'),('metformin PD','PD · Avoid'),
                              ('apixaban CRRT','CRRT · NO DATA'),('morphine HD','Review pending')]:
            field.fill(query)
            expect(p.locator('#dd-results [data-setting]').first).to_contain_text(status)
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
