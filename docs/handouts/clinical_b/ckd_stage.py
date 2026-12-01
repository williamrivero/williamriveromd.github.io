"""New handout: Know Your CKD Stage (agent B, Dec 1 2026; Dr. Rivero's request).
downloads/wgmr-know-your-ckd-stage.html + .pdf, built by docs/handouts/new/build_new_handouts.py through hook.py."""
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
    from common import Form, sec, box, p, two
    f = Form('ckdst')
    m = dict(slug='wgmr-know-your-ckd-stage',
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
    page2 = (sec(3, 'My results <em>(write them in)</em>', mine, 'blue', divider=False)
             + sec(4, 'For your <em>clinician</em>', clin, 'blue'))
    pages = [('Know Your CKD Stage', page1), ('My Results and For Your Clinician', page2)]
    refs = refs_b('KDIGO24')
    figs = RD.fig_sections_nh(m['slug'])
    if figs:  # figures flow after page 2 content, filling pages (hook.pack)
        import hook
        pages = hook.pack(m, pages, figs, refs)
    return m, pages, refs
