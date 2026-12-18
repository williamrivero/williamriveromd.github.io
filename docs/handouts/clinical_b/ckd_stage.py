"""New handout: Know Your CKD Stage (agent B, Dec 1 2026; Dr. Rivero's request).
downloads/rcm-know-your-ckd-stage.html + .pdf, built by docs/handouts/new/build_new_handouts.py through hook.py."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import render as RD  # noqa: E402
from refs_b import refs_b  # noqa: E402

G = '<span class="rcm-cl-grade">%s</span>'

CLIN = dict(
    clin=[('KDIGO 2024 classification', [
            'Classify CKD by cause, GFR category (G1–G5) and albuminuria category (A1–A3); risk rises toward the lower right of the chart (KDIGO CKD Work Group, 2024).',
            'Chronicity: abnormalities of kidney structure or function present for more than 3 months; confirm a raised UACR on a repeat specimen.']),
          ('Estimating GFR', [
            'Creatinine-based eGFR with the race-free CKD-EPI 2021 equation in adults at risk; creatinine–cystatin C when available ' + G % '1B' + '.',
            'Use creatinine–cystatin C eGFR when creatinine-based eGFR is less accurate (for example, very low or high muscle mass, amputation, frailty) and the result affects a clinical decision ' + G % '1C' + '.',
            'Use a validated risk equation such as the Kidney Failure Risk Equation (KFRE) in CKD G3–G5 ' + G % '1A' + '.']),
          ('Referral and planning (KDIGO 2024)', [
            'Refer for eGFR below 30 or persistently A3 albuminuria (UACR 300 mg/g or more), as well as for rapid progression, unexplained hematuria, hereditary disease or refractory hypertension.',
            'KFRE practice points (ungraded), as summarized on the site: 5-year risk 3–5% supports referral; 2-year risk above 10% supports multidisciplinary care; above 40% supports kidney replacement therapy preparation.'])],
    links=[('guides/calc-egfr-ckd-epi', 'eGFR (CKD-EPI 2021)'), ('guides/calc-egfr-cystatin', 'eGFR with cystatin C'), ('guides/calc-kfre', 'Kidney failure risk (KFRE)'),
           ('guides/calc-proteinuria-uacr', 'Urine albumin-to-creatinine'), ('guides/calc-uacr-trend', 'UACR trend')],
    qr=('guides/calc-egfr-ckd-epi', 'eGFR calculator (CKD-EPI 2021)'))


def build():
    from common import Form, sec, box, p, two, ul
    from pfig import pfig, tbl
    f = Form('ckdst')
    m = dict(slug='rcm-know-your-ckd-stage',
             title='Know Your CKD Stage: Two Numbers That Tell Your Kidney Story',
             doc_title='Know Your CKD Stage',
             subject='The KDIGO 2024 chronic kidney disease chart by eGFR and urine albumin, explained in plain language, with a fillable record to find your own stage and risk color, and a box for your clinician.',
             keywords='CKD stage, KDIGO 2024, eGFR, UACR, albuminuria, heat map, G1 G2 G3a G3b G4 G5, A1 A2 A3, kidney risk',
             guide='guides/understanding-ckd',
             more_guides=[('guides/how-to-properly-assess-kidney-function', 'How to properly assess kidney function'),
                          ('guides/proteins-proteinuria', 'Protein in the urine')],
             tools=[('guides/calc-egfr-ckd-epi', 'eGFR calculator'), ('guides/calc-proteinuria-uacr', 'UACR calculator'), ('guides/calc-kfre', 'Kidney failure risk')],
             tag='Patient guide · Kidney tests', tag_color='teal', emoji='📊',
             hero_title='Know Your <em>CKD Stage</em>',
             hero_sub='Two numbers tell your kidney story: <em>eGFR</em> from a blood test and <em>urine albumin</em> from a urine test.<br>Find your box on the chart and talk about it with your team.')
    page1 = (sec(1, 'The KDIGO chart: <em>find your box</em>', RD.heat_map(), 'teal', divider=False)
             + sec(2, 'How to read it', '<ul class="nh-ul">' + ''.join('<li>%s</li>' % x for x in RD.HEAT_EXPLAIN) + '</ul>', 'blue'))
    rows = ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % f.i(h) for h in ('d', 'e', 'u', 'g', 'a', 'c')) for _ in range(5))
    mine = ('<table class="nh-tbl log"><tr><th style="width:24mm">Date</th><th>eGFR</th><th>UACR (mg/g or mg/mmol)</th><th style="width:18mm">G stage</th>'
            '<th style="width:18mm">A stage</th><th style="width:26mm">My color</th></tr>' + rows + '</table>'
            + p('<b>Plot yourself:</b> find your eGFR row (G) on page 1, go across to your UACR column (A), and write the color of that box. '
                'Mark the box on the chart with a pen. Ask your team to confirm your stage: it needs 2 results at least 3 months apart.', 'nh-small'))
    clin = ('<div class="nh-box clin"><span class="rcm-cl-tag">For your clinician</span>' + RD.clin_items(CLIN) + RD.links_row(CLIN) + '</div>')
    S = m['slug']
    kid = (p('Your two kidneys clean about 180 liters of blood plasma a day through about a million tiny filters each. '
             'They remove waste and extra water, keep salt, potassium and acid in balance, help make red blood cells and keep bones strong.')
           + ul(['<b>eGFR</b> (estimated glomerular filtration rate) is a guess, from a blood test, of how much the filters clean each minute. '
                 'It is worked out from <b>creatinine</b>, a waste made by your muscles, plus your age and sex (KDIGO CKD Work Group, 2024).',
                 '<b>Healthy kidneys keep creatinine low.</b> When filtering falls, creatinine builds up and eGFR goes down.',
                 '<b>Muscle matters.</b> A very muscular person can have a high creatinine with healthy kidneys; a frail or thin person can have a '
                 '“normal” creatinine with weak kidneys. That is when your doctor may add a <b>cystatin C</b> blood test, which does not depend on muscle.'])
           + pfig(S, 'muscle', 'A strong farmer and a frail grandmother side by side, each with a creatinine reading, showing that muscle changes creatinine',
                  'Creatinine comes from muscle, so the same kidneys can give different numbers in a strong and a frail person.', 110)
           + pfig(S, 'filter', 'A kidney filter (glomerulus) cleaning blood, with waste passing into the urine and blood cells and protein staying in',
                  'Each kidney filter lets waste through and keeps blood cells and protein in the blood.'))
    alb = (ul(['A healthy filter keeps <b>albumin</b>, a blood protein, in the blood. When the filter is damaged by diabetes, high blood pressure '
               'or kidney inflammation, albumin <b>leaks</b> into the urine.',
               'Leaking albumin is an early warning: it can show up years before eGFR falls, and it also signals a higher risk of heart attack and stroke.',
               '<b>UACR</b> compares albumin with creatinine in one urine sample, so you do not need a 24-hour collection. A first-morning sample is best.'])
           + pfig(S, 'leak', 'Two kidney filters side by side: a healthy one holding protein back and a damaged one letting protein leak into the urine',
                  'Damaged filters leak albumin into the urine: an early sign of kidney damage.'))
    page_why = (sec(3, 'What eGFR measures <em>and why</em>', kid, 'teal', divider=False)
                + sec(4, 'Why albumin in the urine <em>matters</em>', alb, 'blue'))
    stg = tbl(['Stage', 'eGFR', 'What it means', 'What your team usually does'], [
        ['G1', '90 or more', 'Filtering is normal, but there is other kidney damage (such as albumin leak).', 'Finds the cause; treats blood pressure, sugar and albumin leak.'],
        ['G2', '60–89', 'Filtering is slightly lower, with kidney damage.', 'Same as G1; checks your numbers at least once a year.'],
        ['G3a', '45–59', 'Mild to moderate loss of filtering.', 'Checks medicine doses; looks for anemia and bone-mineral changes.'],
        ['G3b', '30–44', 'Moderate to severe loss.', 'Checks more often; reviews every medicine and supplement.'],
        ['G4', '15–29', 'Severe loss.', 'Refers you to a nephrologist; starts planning for the future, protects your arm veins.'],
        ['G5', 'Below 15', 'Kidney failure.', 'Talks with you about dialysis, a transplant, or conservative (non-dialysis) care.']],
        ['14mm', '20mm', None, None])
    page_stg = sec(5, 'What each stage <em>means for you</em>', stg
                   + p('The stage alone does not tell the whole story: your albumin column (A1–A3) and your own health change the plan. '
                       'Many people in G3 never need dialysis, especially when the albumin leak is low and treatment starts early.', 'nh-small')
                   + pfig(S, 'road', 'A road with signposts G1 to G5, with a person walking slowly and taking turns that slow the journey',
                          'CKD is a road, not a cliff. Good care can slow the walk a lot.'), 'amber', divider=False)
    off = two(ul(['<b>Creatinine can rise for a short time</b> after a big meal of cooked meat, creatine supplements, hard exercise, or dehydration.',
                  'Some medicines raise creatinine without hurting the kidneys; your doctor knows which.',
                  '<b>UACR can rise for a short time</b> with fever, a urine infection, heavy exercise, menstruation, or very high sugar or blood pressure.',
                  'That is why one high result is repeated before a stage is set.']),
              box('amber', 'On Philippine lab reports', ul([
                  'Creatinine may be in <b>mg/dL</b> or <b>µmol/L</b> (1 mg/dL = 88.4 µmol/L).',
                  'UACR may be in <b>mg/g</b> or <b>mg/mmol</b>: A1 is below 30 mg/g (below 3 mg/mmol); A3 is above 300 mg/g (above 30 mg/mmol).',
                  'Some labs still use an older eGFR formula. Ask for the <b>CKD-EPI 2021</b> eGFR, which the KDIGO guideline uses.',
                  'Bring all your old results, with dates, to each visit.'])))
    off += pfig(S, 'labs', 'A Philippine lab result sheet with creatinine, eGFR and UACR circled, and the units highlighted',
                'Check the units on your lab sheet before you compare results.', 110)
    slow = ul(['<b>Blood pressure</b> controlled to the target your doctor sets; less salt helps.',
               '<b>Blood sugar</b> controlled if you have diabetes.',
               '<b>Medicines that protect the kidneys</b>, such as an ACE inhibitor or ARB for albumin leak, and an SGLT2 inhibitor (“-gliflozin”), when your doctor advises them (KDIGO CKD Work Group, 2024).',
               '<b>Avoid pain relievers that hurt the kidneys</b>, such as mefenamic acid, ibuprofen, naproxen and diclofenac, unless your doctor says yes.',
               '<b>Ask before herbal products and supplements</b>; “natural” does not mean safe for kidneys.',
               '<b>Stop smoking</b>, keep active, and keep your vaccines up to date.'],
              cols2=True)
    page_off = (sec(6, 'What can throw <em>the numbers off</em>', off, 'teal', divider=False)
                + sec(7, 'What slows <em>CKD down</em>', slow
                      + pfig(S, 'slow', 'Everyday kidney-protecting habits: a blood pressure cuff, less salt, a pill box, walking shoes, and a crossed-out painkiller strip',
                             'Blood pressure, sugar, the right medicines, no harmful painkillers, no smoking.'), 'green'))
    risk = (p('In stages G3 to G5, your doctor can estimate your own chance of reaching kidney failure in the next 2 and 5 years with the '
              '<b>Kidney Failure Risk Equation (KFRE)</b>. It uses your age, sex, eGFR and UACR (KDIGO CKD Work Group, 2024).')
            + ul(['A <b>low</b> risk means your team can keep watching and treating your kidneys where you are.',
                  'A <b>higher</b> risk means it is time to see a nephrologist, and later to plan together for dialysis, a transplant or conservative care.',
                  'The number is an estimate for people like you, not a promise. It can go down when blood pressure, sugar and albumin leak improve.']))
    ex = (p('<b>Mang Lito, 62</b>, has diabetes and high blood pressure. His eGFR was 52 in March and 50 in July: <b>G3a</b>. '
            'His UACR was 120 mg/g both times: <b>A2</b>. On the chart, G3a and A2 meet in an <b>orange</b> box: high risk.')
          + ul(['His doctor added a medicine for the albumin leak and an SGLT2 inhibitor, and stopped the mefenamic acid he took for knee pain.',
                'Six months later his UACR was 60 mg/g and his eGFR was steady. He writes every result in the “My results” table and brings it to each visit.'])
          + p('A composite story based on common cases; names are invented.', 'nh-small'))
    page2 = (sec(8, 'Your risk of kidney failure: <em>the KFRE</em>', risk, 'amber', divider=False)
             + sec(9, 'A worked example: <em>finding your box</em>', ex, 'teal')
             + sec(10, 'My results <em>(write them in)</em>', mine, 'blue')
             + sec(11, 'For your <em>clinician</em>', clin, 'blue'))
    m['reviewed'], m['reviewed_iso'] = 'December 18, 2026', '2026-12-18'
    pages = [('Know Your CKD Stage', page1), ('What the Numbers Measure', page_why), ('What Each Stage Means', page_stg),
             ('What Throws the Numbers Off', page_off), ('My Results and For Your Clinician', page2)]
    refs = refs_b('KDIGO24')
    figs = RD.fig_sections_nh(m['slug'])
    if figs:  # figures flow after page 2 content, filling pages (hook.pack)
        import hook
        pages = hook.pack(m, pages, figs, refs)
    return m, pages, refs
