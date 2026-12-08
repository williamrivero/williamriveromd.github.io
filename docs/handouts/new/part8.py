"""Kidney donation and kidney transplant handouts, Philippine practice (December 8, 2026; Dr. Rivero asked).

Two builders for build_new_handouts.py, plus their clinical-usefulness content, references and figures, which are
registered into docs/handouts/clinical_b (content.C, refs_b.RB, va_specs.ALL_FIGS) when this module is imported.

Facts and where they were checked (December 8, 2026):
- PhilHealth kidney transplant (KT) Z Benefit rates: PhilHealth Circular (PC) 2024-0035 (effective January 1, 2025), the
  eight rates as reported by the Philippine Daily Inquirer; unchanged in PC 2026-0019 (Revision 1, published November 21,
  2026; legacy cases stay under PC 2024-0035), per academy/transplant-coordinator-02 (PhilHealth index checked Nov 25).
- Post-KT adult package rates: PC 2025-0012 text (Z027A-H). Children: PC 2025-0011.
- RA 7170 sections 3, 4, 8, 9 (lawphil.net). DOH AO 2021-0059 (living donors 21+, related to the 4th degree or emotionally
  related, donor advocate, HTEC, foreigners cannot receive from living non-related Filipino donors, lifelong donor
  follow-up). AO 2008-0004 was superseded by AO 2010-0018 and then AO 2021-0059.
- Transplant centers: the Kidney Care Finder transplant layer (kidney-care/data/kidney-kt.*.json), PhilHealth list of
  contracted Z Benefit facilities as of September 30, 2026, plus DOH-licensed (NHFR) transplant facilities.
- Journal references verified on PubMed (DOIs below).
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import Form, sec, box, ul, p, two, steps, ROOT  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'clinical_b'))
import content as CT  # noqa: E402
import refs_b  # noqa: E402
import va_specs  # noqa: E402
from refs import doi, url  # noqa: E402

DON = 'wgmr-kidney-donation-philippines'
TX = 'wgmr-kidney-transplant-philippines'
FINDER_KT = 'kidney-care/map/?show=kt'
FINDER_FA = 'kidney-care/map/?show=assist-local'

# ------------------------------------------------------------------ references (APA 7)
R = {
 'RA7170': 'Republic Act No. 7170. (1992). <em>Organ Donation Act of 1991</em>. ' + url('https://lawphil.net/statutes/repacts/ra1992/ra_7170_1992.html'),
 'RA10364': 'Republic Act No. 10364. (2013). <em>Expanded Anti-Trafficking in Persons Act of 2012</em>, amending Republic Act No. 9208; further amended by Republic Act No. 11862 (2022). ' + url('https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/52337'),
 'AO2021': 'Department of Health. (2021). <em>Guidelines on ethical organ donation and transplantation from living donors</em> (Administrative Order No. 2021-0059). ' + url('https://drive.google.com/file/d/1h1_yZ80SVrozcnLo4BvGgQhlDPzSn81f/view'),
 'DM2023': 'Department of Health. (2023). <em>Department Memorandum No. 2023-0175</em> [National waiting list for organ transplantation]. ' + url('https://sites.google.com/view/doh-hfdb/2023-updates/dm-2023-0175'),
 'PC2024': 'Philippine Health Insurance Corporation. (2024). <em>Z Benefits Package for Kidney Transplantation</em> (PhilHealth Circular No. 2024-0035). ' + url('https://www.philhealth.gov.ph/circulars/2024/PC2024-0035.pdf'),
 'PC2026': 'Philippine Health Insurance Corporation. (2026). <em>Z Benefits Package for Kidney Transplantation (Revision 1)</em> (PhilHealth Circular No. 2026-0019; published November 21, 2026). ' + url('https://www.philhealth.gov.ph/circulars/2026/PC2026-0019.pdf'),
 'PC2025A': 'Philippine Health Insurance Corporation. (2025). <em>Z Benefits Package for Post-Kidney Transplantation Services in Adults</em> (PhilHealth Circular No. 2025-0012). ' + url('https://www.philhealth.gov.ph/circulars/2025/PC2025-0012.pdf'),
 'PC2025C': 'Philippine Health Insurance Corporation. (2025). <em>Z Benefits Package for Post-Kidney Transplantation Services in Children</em> (PhilHealth Circular No. 2025-0011). ' + url('https://www.philhealth.gov.ph/circulars/2025/PC2025-0011.pdf'),
 'INQ2025': 'Philippine Daily Inquirer. (2025). <em>PhilHealth hikes benefits package for kidney patients</em> [News report on PhilHealth Circulars 2024-0035 and 2024-0036]. ' + url('https://newsinfo.inquirer.net/2021965/philhealth-hikes-benefits-package-for-kidney-patients'),
 'PHZLIST': 'Philippine Health Insurance Corporation. (2026). <em>Contracted health facilities for Z Benefit packages</em> [List as of September 30, 2026]. ' + url('https://www.philhealth.gov.ph/partners/providers/facilities/contracted/20260930_ContractedZBen.pdf'),
 'MB2024': 'Manila Bulletin. (2024, February 19). <em>Philippines leads Asia in ‘living organ’ donation: NKTI</em>. ' + url('https://mb.com.ph/2024/2/19/philippines-leads-asia-in-living-organ-donation-nkti'),
 'PNA2024': 'Philippine News Agency. (2024, March 15). <em>Be kidney donors, Filipinos urged</em>. ' + url('https://www.pna.gov.ph/articles/1220900'),
 'WHO2010': 'World Health Organization. (2010). <em>WHO guiding principles on human cell, tissue and organ transplantation</em>. ' + url('https://www.who.int/publications/i/item/WHO-HTP-EHT-CPR-2010.01'),
 'LENTINE17': 'Lentine, K. L., Kasiske, B. L., Levey, A. S., Adams, P. L., Alberú, J., Bakr, M. A., Gallon, L., Garvey, C. A., Guleria, S., Li, P. K., Segev, D. L., Taler, S. J., Tanabe, K., Wright, L., Zeier, M. G., Cheung, M., &amp; Garg, A. X. (2017). KDIGO clinical practice guideline on the evaluation and care of living kidney donors. <em>Transplantation</em>, <em>101</em>(8S Suppl 1), S1–S109. ' + doi('10.1097/TP.0000000000001769'),
 'SEGEV10': 'Segev, D. L., Muzaale, A. D., Caffo, B. S., Mehta, S. H., Singer, A. L., Taranto, S. E., McBride, M. A., &amp; Montgomery, R. A. (2010). Perioperative mortality and long-term survival following live kidney donation. <em>JAMA</em>, <em>303</em>(10), 959–966. ' + doi('10.1001/jama.2010.237'),
 'MUZAALE14': 'Muzaale, A. D., Massie, A. B., Wang, M. C., Montgomery, R. A., McBride, M. A., Wainright, J. L., &amp; Segev, D. L. (2014). Risk of end-stage renal disease following live kidney donation. <em>JAMA</em>, <em>311</em>(6), 579–586. ' + doi('10.1001/jama.2013.285141'),
 'GARG15': 'Garg, A. X., Nevis, I. F., McArthur, E., Sontrop, J. M., Koval, J. J., Lam, N. N., Hildebrand, A. M., Reese, P. P., Storsley, L., Gill, J. S., Segev, D. L., Habbous, S., Bugeja, A., Knoll, G. A., Dipchand, C., Monroy-Cuadros, M., Lentine, K. L., &amp; DONOR Network. (2015). Gestational hypertension and preeclampsia in living kidney donors. <em>The New England Journal of Medicine</em>, <em>372</em>(2), 124–133. ' + doi('10.1056/NEJMoa1408932'),
 'GRAMS16': 'Grams, M. E., Sang, Y., Levey, A. S., Matsushita, K., Ballew, S., Chang, A. R., Chow, E. K., Kasiske, B. L., Kovesdy, C. P., Nadkarni, G. N., Shalev, V., Segev, D. L., Coresh, J., Lentine, K. L., &amp; Garg, A. X. (2016). Kidney-failure risk projection for the living kidney-donor candidate. <em>The New England Journal of Medicine</em>, <em>374</em>(5), 411–421. ' + doi('10.1056/NEJMoa1510491'),
 'WOLFE99': 'Wolfe, R. A., Ashby, V. B., Milford, E. L., Ojo, A. O., Ettenger, R. E., Agodoa, L. Y., Held, P. J., &amp; Port, F. K. (1999). Comparison of mortality in all patients on dialysis, patients on dialysis awaiting transplantation, and recipients of a first cadaveric transplant. <em>The New England Journal of Medicine</em>, <em>341</em>(23), 1725–1730. ' + doi('10.1056/NEJM199912023412303'),
 'KDIGOTX09': 'Kidney Disease: Improving Global Outcomes (KDIGO) Transplant Work Group. (2009). KDIGO clinical practice guideline for the care of kidney transplant recipients. <em>American Journal of Transplantation</em>, <em>9</em>(Suppl 3), S1–S155. ' + doi('10.1111/j.1600-6143.2009.02834.x'),
 'EGASHIRA03': 'Egashira, K., Fukuda, E., Onga, T., Yogi, Y., Matsuya, F., Koyabu, N., Ohtani, H., &amp; Sawada, Y. (2003). Pomelo-induced increase in the blood level of tacrolimus in a renal transplant patient. <em>Transplantation</em>, <em>75</em>(7), 1057. ' + doi('10.1097/01.TP.0000058545.35041.BE'),
}
refs_b.RB.update(R)
CHADBAN = refs_b.RB['CHADBAN']
PROGRAF = refs_b.RB['PROGRAF']


def refs(*keys):
    return [refs_b.RB[k] for k in keys]


# ------------------------------------------------------------------ transplant centers (Kidney Care Finder data)
SMALL = {'of', 'and', 'the', 'de', 'del', 'la', 'ng'}
KEEP = {'UP', 'II', 'III', 'NKTI', 'UERM', 'AUF', 'DOH'}


def _title(s):
    s = s.replace('NENORIAL', 'MEMORIAL').replace('INCORPORATED', 'INC.')
    out = []
    for k, w in enumerate(s.split()):
        lw = w.lower()
        if w.strip(',.()') in KEEP:
            out.append(w)
        elif k and lw in SMALL:
            out.append(lw)
        elif w.startswith('('):
            out.append('(' + w[1:].capitalize())
        elif "'" in w:
            out.append(w.capitalize())
        elif '-' in w:
            out.append('-'.join(x.capitalize() for x in w.split('-')))
        else:
            out.append(w.capitalize())
    t = ' '.join(out)
    for a, b in ((', Inc.', ''), (' Inc.', ''), (', Inc', ''), ('St. Luke\'s', 'St. Luke’s'), ('Dr. Paulino J. Garcia', 'Dr. Paulino J. Garcia'),
                 ('Up-Philippine', 'UP-Philippine'), ('Davao Doctors Hospital (Clinica Hilario)', 'Davao Doctors Hospital')):
        t = t.replace(a, b)
    return t.rstrip(',').strip()


def _city(r):
    c = (r.get('m') or r.get('c') or r.get('p') or '').title().replace('City Of ', '').replace('Of ', 'of ')
    if c.lower() in ('quezon', 'quezon city'):
        c = 'Quezon City'
    return c.replace(' City', '') if c not in ('Quezon City',) else c


REGION_ORDER = ['NCR', 'CAR', 'Region I ', 'Region II ', 'Region III', 'Region IV-A', 'Region IV-B', 'Region V ', 'Region VI ', 'Negros',
                'Region VII ', 'Region VIII', 'Region IX', 'Region X ', 'Region XI ', 'Region XII', 'Caraga', 'BARMM']


def kt_centers():
    """PhilHealth-contracted KT hospitals (as of the list date) grouped by region, and the count of other transplant facilities."""
    man = json.loads((ROOT / 'kidney-care' / 'data' / 'kidney-lazy-manifest.json').read_text())
    d = json.loads((ROOT / 'kidney-care' / 'data' / man['layers']['kt']['file']).read_text())
    z = d['meta']['z']
    contracted, other = {}, []
    for r in d['z']:
        if 'kt' not in (r.get('zp') or []):
            continue
        if r.get('source_kind') == 'nhfr':
            other.append(r)
            continue
        reg = r['r'].split(' (')[0]
        post = any(x.startswith('kt_post') for x in r['zp'])
        city = _city(r)
        city = {'San Fernando': 'San Fernando, %s' % r.get('p', '').title(), 'Batangas': 'Batangas City', 'Cagayan De Oro': 'Cagayan de Oro'}.get(city, city)
        name = _title(r['n']).replace("'", '’')
        contracted.setdefault(reg, []).append('%s (%s)%s' % (name, city, ' ★' if post else ''))
    def key(reg):
        for k, pre in enumerate(REGION_ORDER):
            if (reg + ' ').upper().startswith(pre.upper()):
                return k
        return 99
    regs = sorted(contracted, key=key)
    return regs, contracted, len(other), z['as_of'], sum(len(v) for v in contracted.values())


def centers_table():
    regs, c, n_other, as_of, n = kt_centers()
    rows = ''.join('<tr%s><td class="lbl" style="width:24mm">%s</td><td>%s</td></tr>' % (' class="alt"' if k % 2 else '', reg, '; '.join(sorted(c[reg])))
                   for k, reg in enumerate(regs))
    return n, n_other, as_of, ('<table class="nh-tbl" style="font-size:8.6pt"><tr><th>Region</th><th>Hospitals contracted by PhilHealth for the kidney transplant Z Benefit</th></tr>'
                               + rows + '</table>')


def fig(fname, alt, cap):
    return ('<figure style="margin:1.5mm 0 1mm"><img src="../images/handouts/print/%s.jpg" alt="%s" '
            'style="display:block;width:174mm;max-width:100%%;height:auto;margin:0 auto">'
            '<figcaption class="nh-small" style="margin-top:1mm">%s</figcaption></figure>' % (fname, alt, cap))


# ================================================================== 1. KIDNEY DONATION
def donation():
    f = Form('kd')
    m = dict(slug=DON,
             title='Giving a Kidney: Living and Deceased Kidney Donation in the Philippines',
             doc_title='Kidney Donation in the Philippines',
             subject='A plain-language guide to kidney donation in the Philippines: who may be a living donor under DOH Administrative Order 2021-0059, the donor work-up, donor advocate and ethics committee, risks in numbers, lifelong donor follow-up and PhilHealth donor monitoring, and how to pledge your organs after death under RA 7170 (donor card, NKTI HOPE, driver’s license), with a family conversation guide.',
             keywords='kidney donation, living kidney donor, deceased organ donation, organ donor card, RA 7170, AO 2021-0059, NKTI HOPE, PhilNOS, donor advocate, Hospital Transplant Ethics Committee, Philippines',
             guide='guides/organ-donation-philippines',
             more_guides=[('guides/kidney-transplant', 'Kidney transplant guide'),
                          ('downloads/wgmr-kidney-transplant-philippines', 'Kidney transplant handout')],
             tools=[('guides/calc-donor-esrd-risk', 'Can I donate a kidney? (screen)'), ('guides/calc-egfr-ckd-epi', 'eGFR calculator'),
                    (FINDER_KT, 'Transplant centers near you (Kidney Care Finder)')],
             reviewed='December 8, 2026', reviewed_iso='2026-12-08',
             tag='Patient guide · Donation', tag_color='green', emoji='🎁',
             hero_title='Giving a Kidney:<br><em>Living and After Death</em>',
             hero_sub='Who may donate in the Philippines, what the work-up involves, the real risks, and how to pledge your organs.<br><em>Donation is always your free choice</em>: you may say no at any step.',
             stats=[('21+', 'years old: the youngest age for a living donor (DOH)'), ('18+', 'years old: to pledge your organs after death (RA 7170)'),
                    ('3 in 10,000', 'donors died within 90 days of surgery in a large U.S. study')])

    two_ways = two(
        box('teal', 'Living donation', ul([
            'A healthy adult gives <b>one of two kidneys</b> to a relative, spouse or close friend.',
            'It is <b>planned</b>, so the surgery can happen before the recipient needs dialysis.',
            'A kidney from a living donor usually works sooner and lasts longer than one from a deceased donor.',
            'In the Philippines, most kidney donors are living donors, according to the National Kidney and Transplant Institute (NKTI) (Manila Bulletin, 2024).'])),
        box('blue', 'Deceased donation', ul([
            'After death, a person can give <b>both kidneys</b> and other organs and tissues to people on the waiting list.',
            'It starts with <b>your pledge</b> while you are alive, and <b>your family’s consent</b> at the time of death.',
            'Deceased donors are still rare in the Philippines, so every pledge counts.'])))
    who = ul([
        'At least <b>21 years old</b> and able to decide for yourself.',
        'Related to the recipient by blood or marriage <b>within the fourth degree</b> (for example a parent, child, brother or sister, grandparent, aunt, uncle, first cousin, or an in-law of the same degree), <b>or emotionally related</b>: a spouse or a friend whose close tie can be shown.',
        'Healthy enough to live well with one kidney, as shown by the work-up.',
        'Giving <b>freely</b>: no payment, no pressure, no promise of a job, house or money.',
        'Foreigners may have a transplant in the Philippines, but they <b>cannot receive a kidney from a living Filipino donor who is not related</b> to them.'])
    page1 = (sec(1, 'Two ways to <em>give a kidney</em>', two_ways, divider=False)
             + sec(2, 'Who may be a <em>living donor</em> in the Philippines', who
                   + p('Rules from the Department of Health (DOH) Administrative Order (AO) 2021-0059 on living donors. Your transplant center checks the current rules for your case.', 'nh-small'), 'teal')
             + box('red', 'Never for sale', 'Buying, selling or brokering a kidney is organ trafficking under Republic Act (RA) 9208, as amended by RA 10364 and RA 11862, with long prison terms. '
                   'If anyone offers or asks for money for a kidney, tell the transplant team or the ethics committee.'))

    workup = steps([
        '<b>A private first talk.</b> The team meets you without the recipient or family, so you can speak freely.',
        '<b>Blood type and crossmatch.</b> Checks that your kidney suits the recipient.',
        '<b>Health checks.</b> Kidney function, urine protein, blood sugar, blood pressure, infections, heart tests and cancer screening for your age.',
        '<b>A scan of your kidneys and their blood vessels</b>, so the surgeon knows which kidney to take.',
        '<b>Mind and home.</b> A psychologist or psychiatrist, and a social worker who visits your home.',
        '<b>Your donor advocate</b>: a doctor or team with no tie to the recipient, who looks after only you.',
        '<b>The Hospital Transplant Ethics Committee (HTEC)</b> reviews the papers and approves or does not approve.',
        '<b>Consent</b>, taken by the surgeon with an independent witness. You may still withdraw until the operation.'], 'teal')
    page2 = (sec(3, 'The donor <em>work-up</em>, step by step', workup, divider=False)
             + box('amber', 'Saying no is safe', 'If you decide not to donate, at any step and for any reason, the team tells the recipient only that you are “not suitable”. They do not share your reasons.')
             + fig('fig-kidney-donation-two-ways', 'Two ways to give a kidney: the living donor path and the deceased donor path',
                   '<b>Two ways to give.</b> The six steps of living donation and of deceased donation in the Philippines.'))

    risks = ('<table class="nh-tbl"><tr><th style="width:56mm">Question</th><th>What the studies show</th></tr>'
             '<tr><td class="lbl">Is the surgery safe?</td><td>Serious problems are uncommon. In more than 80,000 U.S. donors, <b>3 in every 10,000</b> died within 90 days of surgery (Segev et al., 2010). Risk was higher with high blood pressure.</td></tr>'
             '<tr class="alt"><td class="lbl">Will I live as long?</td><td>Over about 6 years, donors lived as long as similar healthy people who did not donate (Segev et al., 2010).</td></tr>'
             '<tr><td class="lbl">Could I get kidney failure later?</td><td>The chance is small but higher than if you had not donated: <b>31 in 10,000</b> donors at 15 years, compared with <b>4 in 10,000</b> similar healthy non-donors (Muzaale et al., 2014).</td></tr>'
             '<tr class="alt"><td class="lbl">Can I still have a baby?</td><td>Yes. Most pregnancies after donation are healthy, but high blood pressure in pregnancy or preeclampsia was more common: <b>11%</b> of pregnancies in donors compared with <b>5%</b> in non-donors (Garg et al., 2015). Tell your obstetrician you are a donor.</td></tr>'
             '</table>')
    after = ul([
        'Most donors have <b>keyhole (laparoscopic)</b> surgery; some have open surgery. Your surgeon tells you how long you will stay in the hospital and when you can lift, drive and go back to work.',
        'Your remaining kidney takes over much of the work. Have a <b>checkup at least once a year for life</b>: blood pressure, weight, a blood test for kidney function (eGFR) and a urine test for protein (KDIGO, Lentine et al., 2017).',
        'The DOH order asks the transplant hospital to <b>follow up donors for life</b>. The PhilHealth post-transplant package includes <b>donor monitoring every 6 months</b> (₱1,900 a visit, plus ₱3,800 a year for blood sugar and urine protein tests).',
        'Protect your one kidney: keep a healthy weight, do not smoke, control blood pressure and sugar, and <b>avoid pain relievers such as ibuprofen and mefenamic acid</b> unless a doctor says they are safe for you.',
        'Tell every doctor, dentist and pharmacist that you have one kidney.'])
    money = ul([
        'The PhilHealth kidney transplant package is filed under the recipient, and its rate already includes the donor’s operation, open or keyhole. Ask the coordinator in writing which of your tests and costs it covers.',
        'The DOH order says the transplant hospital does not charge the donor for donor care and follow-up. Ask your hospital how this is handled.',
        'Lost wages, travel and caregiving at home are usually not covered. Plan these with your family and the social worker.'])
    page3 = (sec(4, 'Risks in <em>real numbers</em>', risks, divider=False)
             + sec(5, 'Surgery and <em>life after donating</em>', after, 'green')
             + sec(6, 'Costs and <em>protections</em>', money, 'amber'))

    pledge = ul([
        'Any adult <b>18 years or older</b> and of sound mind may give organs after death (RA 7170, the Organ Donation Act of 1991).',
        '<b>Write it down.</b> A donor card or any paper you sign in front of <b>2 witnesses</b> who sign too. You can name the organs you wish to give.',
        '<b>Ask for a donor card</b> from the NKTI Human Organ Preservation Effort (HOPE), or tick the organ donor box when you apply for or renew your driver’s license.',
        '<b>Tell your family.</b> At the time of death they are asked for consent. If there is no written gift, the law lets the spouse, then an adult son or daughter, then a parent, then an adult brother or sister, give consent.'])
    happens = ul([
        'Death is diagnosed and certified by <b>2 doctors who are not part of the transplant team</b> (RA 7170). The doctors caring for you work only to save you.',
        'The organ procurement team talks with your family, checks which organs can be used, and recovers them with care.',
        'Organs go to patients on the <b>national waiting list</b>, matched by blood type, tissue match, waiting time and medical urgency, not by wealth.',
        'The body is closed and returned to the family for the wake and burial. The Catholic Church and other major faiths support donation as an act of love.'])
    talk = f.chklist([
        'I have decided whether I want to donate my organs after death.',
        'I filled in a donor card, or a paper signed before 2 witnesses.',
        'I told my spouse, children, parents or siblings what I want.',
        'My family knows where I keep my donor card.',
        'If I am thinking of being a living donor, I asked for a private talk with the transplant team.'])
    page4 = (sec(7, 'Pledging your organs <em>after death</em>', pledge, divider=False)
             + sec(8, 'What happens at the time of <em>death</em>', happens, 'blue')
             + sec(9, 'My donation decisions <em>(tick when done)</em>', talk
                   + two(f.line('Witness 1 (name):', 'w1'), f.line('Witness 2 (name):', 'w2'))
                   + two(f.line('Organs I wish to give:', 'org'), f.line('Date:', 'dt')), 'green'))
    pages = [('Two Ways to Give a Kidney', page1), ('The Donor Work-Up', page2), ('Risks, Recovery and Costs', page3), ('Pledging Your Organs After Death', page4)]
    return m, pages, refs('AO2021', 'RA7170', 'RA10364', 'LENTINE17', 'SEGEV10', 'MUZAALE14', 'GARG15', 'GRAMS16', 'PC2025A', 'DM2023', 'MB2024', 'PNA2024', 'WHO2010')


# ================================================================== 2. KIDNEY TRANSPLANT
def transplant():
    f = Form('ktp')
    n_kt, n_other, as_of, ctab = centers_table()
    m = dict(slug=TX,
             title='Kidney Transplant in the Philippines: From Referral to Lifelong Care',
             doc_title='Kidney Transplant in the Philippines',
             subject='A plain-language guide to kidney transplantation in the Philippines: the steps from referral to surgery, PhilHealth Z Benefit amounts for the transplant and post-transplant care, other financial help, the PhilHealth-contracted transplant hospitals by region (Kidney Care Finder), anti-rejection medicines, follow-up, warning signs and healthy living after transplant, with a fillable record.',
             keywords='kidney transplant, Philippines, PhilHealth Z Benefit, kidney transplant package, post-transplant package, NKTI, transplant centers, tacrolimus, mycophenolate, rejection, pomelo, Kidney Care Finder',
             guide='guides/kidney-transplant',
             more_guides=[('guides/organ-donation-philippines', 'Organ donation in the Philippines'), ('guides/transplant-allograft-failure', 'When a transplant fails'),
                          ('downloads/wgmr-pre-transplant-workup-checklist', 'Pre-transplant work-up checklist'), ('downloads/wgmr-kidney-donation-philippines', 'Kidney donation handout')],
             tools=[(FINDER_KT, 'Transplant centers (Kidney Care Finder)'), (FINDER_FA, 'Financial assistance offices'),
                    ('guides/calc-tacrolimus-level-check', 'Tacrolimus level check'), ('guides/calc-allograft-egfr-trend', 'Transplant kidney eGFR trend'),
                    ('guides/lab-interpreter-guide', 'Lab Interpreter'), ('drugs/interactions', 'Interaction Analyzer')],
             reviewed='December 8, 2026', reviewed_iso='2026-12-08',
             tag='Patient guide · Transplant', tag_color='green', emoji='🫘',
             hero_title='Kidney Transplant<br><em>in the Philippines</em>',
             hero_sub='The steps, the PhilHealth coverage, where to go, and how to care for a new kidney for life.<br><em>Amounts as published by PhilHealth, checked December 8, 2026</em>: confirm with your center.',
             stats=[('₱0.87–1.05M', 'PhilHealth package, living donor'), ('₱1.58–2.15M', 'PhilHealth package, deceased donor'),
                    (str(n_kt), 'hospitals contracted for the package'), ('For life', 'anti-rejection medicines, every day')])

    why = two(
        ul(['For many people with kidney failure, a transplant means <b>a longer life</b> and more freedom than dialysis. In a large U.S. study, people who received a transplant had a 48% to 82% lower long-term death rate than similar people still waiting (Wolfe et al., 1999).',
            'A transplant is <b>a treatment, not a cure</b>. You take anti-rejection medicines every day for as long as the kidney works.']),
        ul(['<b>Living donor:</b> a relative, spouse or close friend gives a kidney. This is how most Filipinos get a transplant, and it can be done before dialysis starts.',
            '<b>Deceased donor:</b> you join the national waiting list through a transplant center and wait for a matching kidney.',
            '<b>Ask early.</b> Talk to your nephrologist about a transplant as soon as your kidneys are failing, even before dialysis.']))
    page1 = (sec(1, 'Why a <em>transplant</em>?', why, divider=False)
             + sec(2, 'The steps', steps([
                 '<b>Referral</b> by your nephrologist to a transplant center.',
                 '<b>Evaluation</b>: tests to check that surgery is safe and nothing hidden could flare (use our work-up checklist).',
                 '<b>Donor work-up</b> for a living donor, or <b>listing</b> for a deceased-donor kidney.',
                 '<b>Approvals</b>: the Hospital Transplant Ethics Committee for a living donor, and <b>PhilHealth pre-authorization</b> before surgery.',
                 '<b>Surgery.</b> The new kidney is placed low in the belly; your own kidneys usually stay.',
                 '<b>Recovery and lifelong care</b>: frequent visits and blood tests at first, then regular checks for life.'], 'teal'), 'teal')
             + fig('fig-kidney-transplant-journey', 'Your kidney transplant journey and how often blood tests are done after transplant',
                   '<b>Your transplant journey.</b> The six steps, and a common blood test schedule after transplant based on the KDIGO guideline.'))

    rates = ('<table class="nh-tbl"><tr><th style="width:44mm">Donor and donor surgery</th><th>With basiliximab induction</th><th>With rabbit antithymocyte globulin (rATG)</th></tr>'
             '<tr><td class="lbl">Living donor, keyhole (laparoscopic)</td><td class="c">₱993,000</td><td class="c">₱1,045,000</td></tr>'
             '<tr class="alt"><td class="lbl">Living donor, open</td><td class="c">₱865,000</td><td class="c">₱918,000</td></tr>'
             '<tr><td class="lbl">Deceased donor, machine perfusion</td><td class="c">₱2,093,000</td><td class="c">₱2,146,000</td></tr>'
             '<tr class="alt"><td class="lbl">Deceased donor, cold storage</td><td class="c">₱1,583,000</td><td class="c">₱1,636,000</td></tr></table>'
             + p('Kidney transplant Z Benefit, PhilHealth Circular 2024-0035 (effective January 1, 2025). Revision 1 (Circular 2026-0019, published November 21, 2026) keeps the same rates. '
                 '<b>Induction</b> is the strong anti-rejection medicine given at the time of surgery; your team chooses it.', 'nh-small'))
    post = ('<table class="nh-tbl"><tr><th>After the transplant (adults, Circular 2025-0012)</th><th style="width:62mm">PhilHealth pays up to</th></tr>'
            '<tr><td>Anti-rejection medicines</td><td>₱40,725 per 30-day prescription</td></tr>'
            '<tr class="alt"><td>Infection-prevention medicines</td><td>₱18,932 per 6-month prescription</td></tr>'
            '<tr><td>Drug level tests (such as tacrolimus)</td><td>₱3,100 each: up to 10 in year 1, 4 a year after</td></tr>'
            '<tr class="alt"><td>Laboratory tests</td><td>₱11,242 every 3 months in year 1; ₱8,125 every 3 months after</td></tr>'
            '<tr><td>Kidney biopsy, if needed</td><td>₱77,000, once a year</td></tr>'
            '<tr class="alt"><td>Chest X-ray and abdominal ultrasound; kidney Doppler if needed</td><td>₱4,000 and ₱3,400, once a year</td></tr></table>'
            + p('Children have their own post-transplant package (Circular 2025-0011). Pre-authorization is needed; it lapses if you miss follow-up for 60 days.', 'nh-small'))
    page2 = (sec(3, 'What PhilHealth pays for <em>the transplant</em>', rates, divider=False)
             + sec(4, 'What PhilHealth pays <em>after the transplant</em>', post, 'teal')
             + box('amber', 'Closing the gap', 'Ask the hospital for a <b>written cost estimate</b> and compare it with the package. For the difference, ask the social worker about the Philippine Charity Sweepstakes Office (PCSO), the DOH Medical Assistance for Indigent and Financially Incapacitated Patients (MAIFIP) at Malasakit Centers, your local government, and the Department of Social Welfare and Development (DSWD). '
                   'The Kidney Care Finder maps these offices: <b>renalcarematters.com/kidney-care/map/?show=assist-local</b>.'))

    where = (p('These hospitals were contracted by PhilHealth for the kidney transplant package as of %s. ★ = also contracted for post-transplant care. '
               'The Kidney Care Finder lists %d more DOH-licensed transplant facilities, with maps, phone numbers and directions: '
               '<b>renalcarematters.com/kidney-care/map/?show=kt</b>.' % ('September 30, 2026' if as_of == '2026-09-30' else as_of, n_other))
             + ctab + p('Source: PhilHealth list of contracted Z Benefit facilities. Lists change: call the hospital’s transplant coordinator and PhilHealth desk to confirm.', 'nh-small'))
    page3 = sec(9, 'Where to go: <em>transplant hospitals</em>', where, divider=False)

    meds = ul([
        '<b>Every day, at the same times</b>, usually 12 hours apart. Use alarms. Never stop or change a dose on your own.',
        '<b>The usual three:</b> tacrolimus (or cyclosporine), mycophenolate (or azathioprine) and prednisone. Your team adjusts them over time.',
        '<b>Tacrolimus blood level:</b> have the blood taken <b>before</b> your morning dose, on the day your team asks.',
        '<b>Infection prevention</b> in the first months: co-trimoxazole, valganciclovir or valacyclovir, and isoniazid for tuberculosis, as your team prescribes.',
        '<b>Do not switch brands</b> of tacrolimus without your team: the forms are not interchangeable.',
        '<b>Avoid pomelo (suha) and grapefruit</b>: pomelo raised tacrolimus to a high level in a transplant patient (Egashira et al., 2003). Ask before any herbal product or new medicine; check it in the Drug Index and Interaction Analyzer.',
        '<b>Mycophenolate harms an unborn baby.</b> Plan pregnancy with your team, usually at least 1 year after transplant (KDIGO, 2009).'])
    page4 = (sec(5, 'Anti-rejection <em>medicines</em>', meds, divider=False)
             + sec(6, 'Warning signs: <em>call the same day</em>', two(
                 box('amber', 'Call your transplant team today', ul(['Fever of 38 °C or higher, or chills', 'Passing less urine, swelling or sudden weight gain', 'Pain or tenderness over the new kidney',
                                                                    'Vomiting or diarrhea, so you cannot keep your medicines down', 'Burning urine, cough or a new rash'])),
                 box('red', 'Go to the emergency room now', ul(['Trouble breathing or chest pain', 'Fainting, confusion or a seizure', 'Very little or no urine with swelling and breathlessness']))), 'red'))

    living = ul([
        '<b>Infections:</b> wash hands, avoid sick contacts in the first months, keep food safe (no raw or half-cooked fish, meat or eggs, such as kinilaw), and drink safe water.',
        '<b>Vaccines:</b> flu and others as advised; <b>no live vaccines</b> after transplant. Household members should be vaccinated too.',
        '<b>Skin and cancer checks:</b> use sunscreen, cover up in the sun, and keep up cancer screening for your age.',
        '<b>Heart and sugar:</b> control blood pressure, cholesterol and weight. Some anti-rejection medicines raise blood sugar, so get it checked.',
        '<b>Food:</b> healthy portions, less salt; your team tells you if you need a special diet.',
        '<b>Move every day</b> once your surgeon allows it.'])
    rec = ('<table class="nh-tbl"><tr><th style="width:60mm">My transplant record</th><th>Write here</th></tr>'
           + ''.join('<tr><td class="lbl">%s</td><td>%s</td></tr>' % (lab, f.i(h)) for lab, h in [
               ('Transplant center and coordinator', 'ctr'), ('Coordinator phone (24 hours)', 'ph'), ('Transplant date and donor type', 'dt'),
               ('My tacrolimus target range', 'tac'), ('My usual creatinine (baseline)', 'cr'), ('My medicines and times', 'med'), ('Next blood test and visit', 'nx')])
           + '</table>')
    page5 = (sec(7, 'Living well with a <em>new kidney</em>', living, divider=False)
             + sec(8, 'My transplant <em>record</em>', rec, 'blue'))
    pages = [('Why a Transplant and the Steps', page1), ('What PhilHealth Pays', page2), ('Medicines and Warning Signs', page4),
             ('Living Well and My Record', page5), ('Transplant Hospitals', page3)]
    return m, pages, refs('CHADBAN', 'KDIGOTX09', 'WOLFE99', 'PC2024', 'PC2026', 'INQ2025', 'PC2025A', 'PC2025C', 'PHZLIST', 'AO2021', 'EGASHIRA03', 'PROGRAF')


# ------------------------------------------------------------------ clinical-usefulness content (clinical_b)
CT.C[DON] = dict(
    example=('A worked example: Ate Liza thinks about donating',
             '<p>Liza, 34, wants to give a kidney to her younger brother, who started hemodialysis this year. Her mother says she “has to”, because she is the eldest.</p>'
             '<ul><li>At the private first talk, Liza says she is worried about her job and about having another baby.</li>'
             '<li>Her donor advocate explains the risks in numbers, including pregnancy, and the social worker helps her plan time off.</li>'
             '<li>She decides for herself, with time to think. If she had said no, the team would tell her brother only that she is “not suitable”.</li></ul>'),
    numbers=[('My blood type', ''), ('My blood pressure', 'at the work-up'), ('My eGFR', 'value and date'), ('My urine protein (UACR)', 'value and date')],
    teach=['Who may be a living donor in the Philippines?', 'What does my donor advocate do?', 'Can I change my mind, and what will the recipient be told?',
           'How often will I need a checkup after donating?', 'How do I pledge my organs after death, and who must I tell?'],
    faq=[('Will donating shorten my life?', 'In large studies, donors lived as long as similar healthy people who did not donate.'),
         ('Can I be paid or get help with costs?', 'Payment for an organ is illegal. Ask the team which donor costs are covered; the hospital should not charge you for donor care and follow-up.'),
         ('Am I too old to pledge after death?', 'There is no upper age to pledge. Doctors check which organs can be used at the time of death.')],
    clin=[('Guidelines and rules', [
            'KDIGO 2017 living donor guideline (Lentine et al., 2017): individualized, risk-based acceptance; informed consent includes the 15-year and lifetime ESKD projections; post-donation care includes at least annual BP, BMI, eGFR and albuminuria. Grades are in the guideline and are not reproduced here.',
            'DOH AO 2021-0059: donor ≥ 21 years, related within the fourth degree of consanguinity or affinity or emotionally related; designated donor advocate; psychiatric or psychological evaluation; social-work assessment with home visit; HTEC review; surgeon-obtained, independently witnessed consent; lifelong donor follow-up. AO 2008-0004 (and its 2008-0004-A amendment) was superseded by AO 2010-0018 and then AO 2021-0059.',
            'RA 7170: deceased donation by legacy at 18 years or older (signed before 2 witnesses); death certified by 2 physicians not on the transplant team; family consent hierarchy. Organ sale and brokerage fall under RA 9208 as amended by RA 10364 and RA 11862.']),
          ('Practical points', [
            'Counsel with absolute numbers: perioperative mortality 3.1/10,000 (Segev et al., 2010); 15-year ESKD 30.8 vs 3.9/10,000 in matched healthy non-donors (Muzaale et al., 2014); gestational hypertension or preeclampsia 11% vs 5% (Garg et al., 2015).',
            'The site’s donor eligibility screen starts the conversation; for the 15-year and lifetime ESKD projection use the OPTN/UNOS tool based on Grams et al. (2016). Document the advocate’s separate assessment.',
            'PhilHealth post-KT adult package (Circular 2025-0012) includes living donor monitoring (Z027H): ₱1,900 every 6 months, plus ₱3,800 a year for fasting blood sugar and urine protein or albumin.',
            'After donation: avoid NSAIDs, keep BP and weight controlled, and screen for hypertension and albuminuria yearly.'])],
    links=[('guides/organ-donation-philippines', 'Organ donation guide'), ('guides/calc-donor-esrd-risk', 'Donor eligibility screen'), ('guides/calc-egfr-ckd-epi', 'eGFR (CKD-EPI 2021)'),
           ('academy/transplant-coordinator-06-donor-intake-and-protection', 'Donor intake and protection (Academy)'), (FINDER_KT, 'Transplant centers (Finder)')],
    qr=('guides/calc-donor-esrd-risk', 'Can I donate a kidney?'),
    refs=[])

CT.C[TX] = dict(
    example=('A worked example: Mang Ben’s first year',
             '<p>Ben, 48, got a kidney from his wife at a PhilHealth-contracted hospital in Cebu. His team gives him a written schedule.</p>'
             '<ul><li>He sets two phone alarms for his tacrolimus, 12 hours apart, and has his blood taken before the morning dose.</li>'
             '<li>At a fiesta he skips the pomelo and the kinilaw.</li>'
             '<li>In month 4 he has a fever of 38.4 °C. He calls his coordinator the same day instead of waiting.</li></ul>'),
    numbers=[('My tacrolimus level', 'value and date'), ('My creatinine', 'value and date'), ('My blood pressure', 'home average'), ('My blood sugar', 'value and date')],
    teach=['Why must I never miss or change my anti-rejection medicines?', 'When do I have my tacrolimus blood test?', 'Which fruit must I avoid, and why?',
           'Which signs mean I call my team the same day?', 'Why should I not get live vaccines?'],
    faq=[('Can I switch to a cheaper generic?', 'Only with your transplant team. Tacrolimus forms are not interchangeable, and levels must be checked after any change.'),
         ('Will PhilHealth pay for my medicines after the transplant?', 'The post-transplant package pays up to ₱40,725 per 30-day prescription of anti-rejection medicines at contracted facilities, with pre-authorization.'),
         ('Can I travel abroad?', 'Yes, once your team agrees. Carry enough medicine, a summary letter and your coordinator’s number.')],
    clin=[('Guidelines', [
            'KDIGO 2020 candidate guideline (Chadban et al., 2020): refer early, before dialysis when possible, to enable preemptive living-donor transplantation; do not exclude on age alone.',
            'KDIGO 2009 recipient guideline: tacrolimus as first-line calcineurin inhibitor and mycophenolate as first-line antiproliferative; IL-2 receptor antagonist induction first line, lymphocyte-depleting agent for high immunologic risk; PJP prophylaxis with TMP-SMX for 3 to 6 months; CMV prophylaxis by serostatus; no live vaccines; delay pregnancy about 1 year. Creatinine schedule: 2 to 3 times weekly weeks 2 to 4, weekly months 2 to 3, every 2 weeks months 4 to 6, monthly months 7 to 12, then every 2 to 3 months.']),
          ('PhilHealth (as published)', [
            'KT Z Benefit (PC 2024-0035; Revision 1 PC 2026-0019, same rates, legacy pre-authorizations stay under 2024-0035): living donor ₱865,000 to ₱1,045,000; deceased donor ₱1,583,000 to ₱2,146,000, by donor surgery and induction agent.',
            'Post-KT adults (PC 2025-0012): immunosuppressants ₱40,725/30 days; prophylaxis ₱18,932/6 months (nystatin, valacyclovir or valganciclovir, isoniazid, co-trimoxazole); drug levels ₱3,100 each; labs, biopsy, imaging and donor monitoring. Children: PC 2025-0011.']),
          ('Drug considerations', [
            '<b>Tacrolimus</b>: CYP3A4 and P-glycoprotein substrate; trough-guided dosing; azoles, macrolides, diltiazem and verapamil raise levels, rifampicin and some antiepileptics lower them (Prograf label). Pomelo raised tacrolimus in a case report (Egashira et al., 2003).',
            '<b>Mycophenolate</b>: embryofetal toxicity; contraception counseling and a switch before planned pregnancy.'])],
    links=[('guides/kidney-transplant', 'Kidney transplant guide'), ('guides/calc-tacrolimus-level-check', 'Tacrolimus level check'), ('guides/calc-tacrolimus-dosing', 'Tacrolimus dosing'),
           ('guides/calc-allograft-egfr-trend', 'Allograft eGFR trend'), ('guides/calc-transplant-coordinator-toolkit', 'Transplant coordinator toolkit'),
           ('drugs/tacrolimus', 'Tacrolimus (Drug Index)'), ('drugs/mycophenolate-mofetil', 'Mycophenolate (Drug Index)'), (FINDER_KT, 'Transplant centers (Finder)')],
    qr=(FINDER_KT, 'Transplant centers near you'),
    refs=[])

# ------------------------------------------------------------------ figures: code-drawn (exact words) + Codex visual abstracts
OWN = [dict(slug=DON, kind='col', file='fig-kidney-donation-two-ways.png', title='Two Ways to Give a Kidney', figtype='custom', custom='code-drawn (transplant_figs.py)'),
       dict(slug=TX, kind='col', file='fig-kidney-transplant-journey.png', title='Your Kidney Transplant Journey', figtype='custom', custom='code-drawn (transplant_figs.py)')]
VA_NEW = [
    dict(slug=DON, kind='col', title='Giving a Kidney in the Philippines',
         key='Donation is always a free choice, and you may say no at any step.',
         blocks=[('Living donor: 21 or older, related or emotionally related', 'two people'), ('Donor advocate looks after only you', 'shield'),
                 ('Ethics committee reviews every living donation', 'clipboard'), ('Pledge after death at 18 or older', 'donor card'), ('Tell your family your wish', 'family')],
         do='Have a checkup every year after donating', avoid='Never accept money for a kidney', ask='Ask for a private talk with the transplant team',
         bottom='One donor can give a new life'),
    dict(slug=TX, kind='col', title='Kidney Transplant in the Philippines',
         key='A transplant is a treatment, not a cure: medicines every day, checkups for life.',
         blocks=[('Ask your nephrologist early', 'stethoscope'), ('PhilHealth package covers the transplant', 'peso shield'), ('Medicines at the same times every day', 'clock and pill'),
                 ('Blood test before the morning dose', 'test tube'), ('Avoid pomelo and grapefruit', 'citrus with cross')],
         do='Call the same day for fever or less urine', avoid='Do not stop or switch medicines on your own', ask='Ask which hospitals near you do transplants',
         bottom='Find transplant centers in the Kidney Care Finder'),
]
for v in VA_NEW:
    va_specs.VA.append(v)
va_specs.ALL_FIGS.extend([dict(v, file=va_specs.fname(v['slug']), figtype='va') for v in VA_NEW])
