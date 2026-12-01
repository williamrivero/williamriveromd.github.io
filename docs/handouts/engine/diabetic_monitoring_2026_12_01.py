#!/usr/bin/env python3
"""Diabetes tests, glycemic targets, fingerstick and CGM monitoring, hypoglycemia, and a glucose log for
docs/handouts/src/wgmr-diabetic-diet-guide.html (between <!-- DM-MON-START/END -->, placed after the first section).
Sources: ADA Standards of Care 2026 sections 2, 6, 7; Battelino 2019 (international consensus on time in range);
KDIGO 2022 diabetes in CKD. Idempotent."""
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
P = ROOT / 'docs' / 'handouts' / 'src' / 'wgmr-diabetic-diet-guide.html'


def doi(d):
    return '<a href="https://doi.org/%s">https://doi.org/%s</a>' % (d, d)


ADA = 'American Diabetes Association Professional Practice Committee for Diabetes. (2026). '
REFS = [
 ADA + '2. Diagnosis and classification of diabetes: Standards of Care in Diabetes—2026. <em>Diabetes Care</em>, <em>49</em>(Suppl. 1), S27–S49. ' + doi('10.2337/dc26-S002'),
 ADA + '6. Glycemic goals, hypoglycemia, and hyperglycemic crises: Standards of Care in Diabetes—2026. <em>Diabetes Care</em>, <em>49</em>(Suppl. 1), S132–S149. ' + doi('10.2337/dc26-S006'),
 ADA + '7. Diabetes technology: Standards of Care in Diabetes—2026. <em>Diabetes Care</em>, <em>49</em>(Suppl. 1), S150–S165. ' + doi('10.2337/dc26-S007'),
 'Battelino, T., Danne, T., Bergenstal, R. M., Amiel, S. A., Beck, R., Biester, T., Bosi, E., Buckingham, B. A., Cefalu, W. T., Close, K. L., Cobelli, C., Dassau, E., DeVries, J. H., Donaghue, K. C., Dovc, K., Doyle, F. J., Garg, S., Grunberger, G., Heller, S., … Phillip, M. (2019). Clinical targets for continuous glucose monitoring data interpretation: Recommendations from the international consensus on time in range. <em>Diabetes Care</em>, <em>42</em>(8), 1593–1603. ' + doi('10.2337/dci19-0028'),
]

def inp(n, w='100%'):
    return '<input class="rcm-in" type="text" name="glog%s" style="width:%s">' % (n, w)


def block():
    k = [0]
    def i():
        k[0] += 1; return inp(k[0])
    log_rows = ''.join('<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % tuple(i() for _ in range(7)) for _ in range(10))
    return '\n'.join([
     '<!-- DM-MON-START -->',
     '<h2 class="fl-h">Diabetes tests: what the numbers mean</h2>',
     '<p class="fl-p">These are the levels the American Diabetes Association (ADA) Standards of Care 2026 use to <b>diagnose</b> diabetes and prediabetes. A diagnosis usually needs two abnormal results (two different tests, or the same test repeated), unless symptoms are clear.</p>',
     '<table class="fl-t"><thead><tr><th>Test</th><th>Normal</th><th>Prediabetes</th><th>Diabetes</th></tr></thead><tbody>'
     '<tr><td><b>Fasting plasma glucose</b> (no food for at least 8 hours)</td><td class="dx-n">below 100 mg/dL</td><td class="dx-p">100–125 mg/dL</td><td class="dx-d">126 mg/dL or higher</td></tr>'
     '<tr><td><b>2-hour glucose</b> during a 75 g oral glucose tolerance test (OGTT)</td><td class="dx-n">below 140 mg/dL</td><td class="dx-p">140–199 mg/dL</td><td class="dx-d">200 mg/dL or higher</td></tr>'
     '<tr><td><b>Hemoglobin A1c (HbA1c)</b></td><td class="dx-n">below 5.7%</td><td class="dx-p">5.7–6.4%</td><td class="dx-d">6.5% or higher</td></tr>'
     '<tr><td><b>Random plasma glucose</b>, with classic symptoms (thirst, frequent urination, weight loss) or a hyperglycemic crisis</td><td class="dx-n">—</td><td class="dx-p">—</td><td class="dx-d">200 mg/dL or higher</td></tr>'
     '</tbody></table>',
     '<div class="fl-call mid"><div class="ct">HbA1c is less reliable in advanced kidney disease</div><p>KDIGO 2022 notes that HbA1c becomes less accurate as kidney disease advances (stages 4–5), and especially on dialysis. Anemia, treatment with an erythropoiesis-stimulating agent (ESA, “EPO”) or iron, and blood transfusions can all make HbA1c read falsely low or high. Glycated albumin and fructosamine are alternatives, each with its own limits, and continuous glucose monitoring (CGM) or regular fingerstick checks show your day-to-day sugar directly.</p></div>',
     '<h3 class="fl-h3">Glycemic targets</h3>',
     '<p class="fl-p">KDIGO 2022 advises an <b>individualized HbA1c target from below 6.5% to below 8.0%</b> for people with diabetes and CKD not on dialysis (1C): lower for younger people with few complications, higher for those with many health problems, a short life expectancy, or a high risk of hypoglycemia. Your team writes your own targets here:</p>',
     '<table class="fl-t"><tbody><tr><td><b>My HbA1c target</b></td><td>' + i() + '</td><td><b>My target before meals</b></td><td>' + i() + '</td></tr>'
     '<tr><td><b>My target 1–2 hours after meals</b></td><td>' + i() + '</td><td><b>My CGM time-in-range goal</b></td><td>' + i() + '</td></tr></tbody></table>',
     '<!-- VA-SLOT:glucose-monitoring-fingerstick-cgm.png -->',
     '<h2 class="fl-h">Checking your sugar with a fingerstick meter</h2>',
     '<ol class="fl-ol">'
     '<li><b>Wash your hands with soap and warm water and dry them well.</b> Sugar or food on the fingers gives a falsely high reading. If you use an alcohol swab, let the skin dry completely first.</li>'
     '<li><b>Get ready:</b> a new lancet in the lancing device, a test strip from a closed container, and the meter.</li>'
     '<li><b>Check the strips:</b> before the expiry date (and the “discard after opening” date if the container has one), kept in their original closed container away from heat and humidity. If your meter needs a code, make sure it matches the strip container; most newer meters do not.</li>'
     '<li><b>Prick the side of a fingertip</b>, not the pad: it hurts less. Use a different finger each time.</li>'
     '<li><b>Apply the drop as your meter’s instructions say</b> (some say to wipe away the first drop, others use it); do not squeeze hard.</li>'
     '<li><b>Read and write down the number</b>, the time, and whether it was before or after a meal.</li>'
     '<li><b>Throw the lancet into a hard sharps container</b> (a thick plastic bottle with a screw cap). Never share your lancing device.</li></ol>',
     '<div class="fl-call info"><div class="ct">When to check (as your team advises)</div><ul>'
     '<li>When you wake up, before eating (fasting)</li><li>Before meals, and 2 hours after the first bite of a meal</li><li>At bedtime</li>'
     '<li><b>Any time you feel shaky, sweaty, confused or unwell</b>, and before driving if you use insulin or a sulfonylurea</li>'
     '<li>On dialysis days: before and after the session if you use insulin or a sulfonylurea</li></ul></div>',
     '<h2 class="fl-h">Continuous glucose monitoring (CGM)</h2>',
     '<p class="fl-p">A CGM is a small sensor worn on the skin, usually on the back of the upper arm or the abdomen. A thin flexible filament just under the skin measures sugar in the fluid between the cells every few minutes and sends it to a reader or a phone, with a graph and alarms for highs and lows.</p>',
     '<ul class="fl-ul"><li><b>Applying it:</b> clean and dry the skin, use the applicator as the instructions show, and avoid scars, moles and places where clothing rubs.</li>'
     '<li><b>Warm-up:</b> a new sensor needs a warm-up period before it shows readings; how long depends on the device.</li>'
     '<li><b>Calibration:</b> some sensors need fingerstick calibration, many do not; follow your device’s instructions.</li>'
     '<li><b>Check with a fingerstick</b> when your symptoms do not match the reading, when sugar is changing fast, or when the device asks you to.</li></ul>',
     '<table class="fl-t"><thead><tr><th>CGM measure (international consensus, Battelino 2019)</th><th>Most adults with diabetes</th><th>Older or high-risk adults</th></tr></thead><tbody>'
     '<tr><td><b>Time in range</b>, 70–180 mg/dL</td><td class="dx-n">more than 70%</td><td class="dx-n">more than 50%</td></tr>'
     '<tr><td><b>Time below range</b>, below 70 mg/dL</td><td class="dx-p">less than 4%</td><td class="dx-p">less than 1%</td></tr>'
     '<tr><td><b>Time below range</b>, below 54 mg/dL</td><td class="dx-d">less than 1%</td><td class="dx-d">(included above)</td></tr>'
     '<tr><td><b>Time above range</b>, above 180 mg/dL</td><td class="dx-p">less than 25%</td><td class="dx-p">—</td></tr>'
     '<tr><td><b>Time above range</b>, above 250 mg/dL</td><td class="dx-d">less than 5%</td><td class="dx-d">less than 10%</td></tr></tbody></table>',
     '<div class="fl-call mid"><div class="ct">CGM in kidney disease and dialysis</div><p>CGM accuracy has been studied less in advanced CKD and on dialysis, and fluid shifts during a session can affect readings. Confirm unexpected or alarming readings with a fingerstick, and bring your CGM report to clinic.</p></div>',
     '<h2 class="fl-h">Low blood sugar (hypoglycemia) and the 15-15 rule</h2>',
     '<p class="fl-p"><b>Signs:</b> shaking, sweating, a fast heartbeat, hunger, headache, blurred vision, confusion or unusual behavior. Some people, especially those with long-standing diabetes, feel no warning. A sugar <b>below 70 mg/dL</b> is low; <b>below 54 mg/dL</b> is clinically significant (ADA).</p>',
     '<div class="fl-call bad"><div class="ct">The 15-15 rule (ADA)</div><ol style="padding-left:5mm;margin:1mm 0">'
     '<li>If your sugar is below 70 mg/dL and you can swallow: take <b>15–20 g of fast sugar</b> (glucose tablets are preferred; or a small glass of regular soft drink or juice, or sugar or honey).</li>'
     '<li><b>Recheck after 15 minutes.</b> If it is still low, repeat.</li>'
     '<li>When it is back to normal, eat a meal or snack to keep it from falling again.</li>'
     '<li><b>Unconscious, seizing or cannot swallow:</b> nothing by mouth; family gives glucagon if prescribed and calls 911.</li></ol>'
     '<p>If your potassium is high or you are on dialysis, prefer glucose tablets or sugar in a little water over juice; count drinks in your fluid allowance.</p></div>',
     '<div class="fl-call mid"><div class="ct">Low sugar is more likely with kidney disease</div><p>Insulin and some diabetes pills (sulfonylureas) are cleared partly by the kidneys, so they last longer as kidney function falls (KDIGO 2022). Lows are also more common on dialysis days and when meals are skipped. Never skip a meal on insulin or a sulfonylurea; tell your doctor about any low so the dose can be adjusted.</p></div>',
     '<h3 class="fl-h3">My glucose log</h3>',
     '<table class="fl-t glog"><thead><tr><th>Date</th><th>Fasting</th><th>Before lunch</th><th>2 h after lunch</th><th>Before dinner</th><th>Bedtime</th><th>Notes, lows, dialysis day</th></tr></thead><tbody>' + log_rows + '</tbody></table>',
     '<!-- DM-MON-END -->'])


def main():
    s = P.read_text()
    s = re.sub(r'\n?<!-- DM-MON-START -->.*?<!-- DM-MON-END -->', '', s, flags=re.S)
    hs = [m.start() for m in re.finditer(r'\n<h2 class="fl-h"', s)]
    at = hs[2] if len(hs) > 2 else hs[-1]
    s = s[:at] + '\n' + block() + s[at:]
    m = re.search(r'(?s)<script type="application/json" id="meta">(.*?)</script>', s)
    meta = json.loads(m.group(1))
    for r in REFS:
        d = re.search(r'doi\.org/([^"<]+)', r).group(1)
        if d not in ' '.join(meta['refs']):
            meta['refs'].append(r)
    s = s.replace(m.group(1), '\n' + json.dumps(meta, ensure_ascii=False, indent=1) + '\n')
    P.write_text(s); print('ok')


if __name__ == '__main__':
    main()
