"""Where Can I Get Financial Help for Kidney Care? (December 17, 2026; second of Dr. Rivero's eleven new handouts).

One builder for build_finhelp_handout.py, plus its clinical-usefulness content (content.C) and references (refs_b.RB).
Unpublished (data/handouts.json published:false) until Dr. Rivero signs off.

Scope: patients and families paying for CKD, dialysis and transplant care in the Philippines: where to ask first, what
PhilHealth already pays (short; the PhilHealth handout has the detail), Malasakit Centers and DOH MAIFIP, PCSO Medical
Access Program, DSWD AICS, senior citizen and PWD discounts, the document folder, a request letter, an application log
and questions. Rule (Dr. Rivero, "just use verifiable data"): a program appears only with a current official page,
issuance or dated report; amounts carry their source and date. Dropped: PAO (legal aid, not a payer), named NGOs and
political offices (no current official eligibility pages found), PCSO amount ceilings (none published).

Facts and where they were checked (December 17, 2026):
- PhilHealth hemodialysis: P6,350 a session, up to 156 sessions a year (up to P990,600), effective October 9, 2024;
  CKD5 registered in the PhilHealth Dialysis Database; includes anemia and anticoagulation drugs, labs, supplies
  (PhilHealth news release, March 27, 2025).
- PD and transplant Z packages: PhilHealth releases January 17 and January 27, 2025; post-transplant adults PC2025-0012.
- YAKAP and GAMOT: GAMOT up to P20,000 a year in outpatient medicines, 75 medicines, prescription from an accredited
  YAKAP physician (PhilHealth news release 2026; Daily Tribune, December 12, 2026). No/zero balance billing in basic
  (ward) accommodation in government and participating private hospitals (Daily Tribune, December 12, 2026).
- Malasakit Centers: RA 11463 and IRR (one-stop shop for PhilHealth, PCSO, DSWD and DOH assistance in DOH and other
  participating government hospitals).
- MAIFIP: DOH AO 2026-0031 (February 25, 2026), amended by AO 2026-0031-A (April 21, 2026), which removed the
  PhilHealth session-count certification requirement for applicants.
- PCSO MAP: pcso-gov.ph Medical Access Program page: covers hemodialysis and erythropoietin for end-stage renal disease,
  post-transplant anti-rejection medicines, labs, confinement; common requirements; online application; daily case limit.
- DSWD AICS: guarantee-letter issuance suspended from November 30, 2026 until the first working day of January 2027;
  outright cash assistance continues (GMA News, November 23, 2026).
- Discounts: RA 9994 (seniors) and RA 10754 (PWD): 20% discount and VAT exemption on medicines, medical and dental
  services, diagnostic and laboratory fees and professional fees. PWD ID for kidney disease is not automatic: it depends
  on substantial functional limitation, with a certificate of disability from a qualified specialist (NCDA, Daily
  Tribune, October 31, 2026; NCDA AO 001 s. 2021).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import Form, sec, box, ul, p, two, steps, lang4, exists  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'clinical_b'))
import content as CT  # noqa: E402
import refs_b  # noqa: E402
from refs import url  # noqa: E402

SLUG = 'rcm-financial-help-kidney-care'
ROOT = Path(__file__).resolve().parents[3]

R = {
 'FH_RA11463': 'Republic of the Philippines. (2019). <em>Republic Act No. 11463: Malasakit Centers Act</em> and its implementing rules and regulations. ' + url('https://ldr.senate.gov.ph/sites/default/files/2021-08/RA%2011463%20IRR.pdf'),
 'FH_MAIFIP26': 'Department of Health. (2026, April 21). <em>Administrative Order No. 2026-0031-A: Amendment to AO No. 2026-0031 (February 25, 2026), implementing guidelines for the Medical Assistance to Indigent and Financially Incapacitated Patients (MAIFIP) Program</em>. ' + url('https://www.divinalaw.com/wp-content/uploads/2026/05/DOH-02-DOH-Administrative-Order-No.-2026-0031-A.pdf'),
 'FH_PCSO': 'Philippine Charity Sweepstakes Office. (n.d.). <em>Medical Access Program</em> [Web page]. Retrieved December 17, 2026, from ' + url('https://pcso-gov.ph/ProgramsAndServices/CAD/MedicalAccessProgram.html'),
 'FH_DSWD26': 'GMA News. (2026, November 23). <em>DSWD suspends AICS guarantee letter release starting Nov. 30; cash aid still available</em>. ' + url('https://www.gmanetwork.com/news/topstories/nation/1010542/dswd-suspends-aics-guarantee-letter-release-starting-nov-30-cash-aid-still-available/story/'),
 'FH_GAMOT26': 'Philippine Health Insurance Corporation. (2026). <em>GAMOT Program launched in Zamboanga City</em> [News release]. ' + url('https://www.philhealth.gov.ph/news/up/article/2026/news_6a193dac651d8.php'),
 'FH_TRIB26': 'Murcia, A. (2026, December 12). DOH, PhilHealth expand primary care, medicine and zero billing coverage. <em>Daily Tribune</em>. ' + url('https://tribune.net.ph/2026/12/12/doh-philhealth-expand-primary-care-medicine-and-zero-billing-coverage'),
 'FH_NCDA26': 'Daily Tribune. (2026, October 31). <em>NCDA warns LGUs against blanket PWD disqualifications</em>. ' + url('https://tribune.net.ph/2026/10/31/ncda-warns-lgus-against-blanket-pwd-disqualifications'),
 'FH_RA9994': 'Republic of the Philippines. (2010). <em>Republic Act No. 9994: Expanded Senior Citizens Act of 2010</em>. ' + url('https://lawphil.net/statutes/repacts/ra2010/ra_9994_2010.html'),
 'FH_RA10754': 'Republic of the Philippines. (2016). <em>Republic Act No. 10754: An act expanding the benefits and privileges of persons with disability</em>. ' + url('https://lawphil.net/statutes/repacts/ra2016/ra_10754_2016.html'),
}
refs_b.RB.update(R)


def fig(name, alt, cap):
    if not (ROOT / 'images' / 'handouts' / 'print' / ('%s-%s.jpg' % (SLUG, name))).is_file():
        return ''
    return ('<figure class="nh-figblk" style="margin:1.5mm 0 2mm"><img src="../images/handouts/print/%s-%s.jpg" alt="%s" '
            'style="display:block;width:164mm;height:auto;margin:0 auto;border-radius:2mm">'
            '<figcaption class="nh-small" style="margin:1mm 2mm 0">%s</figcaption></figure>' % (SLUG, name, alt, cap))


def tbl(head, rows, widths=None):
    w = widths or [None] * len(head)
    th = ''.join('<th%s>%s</th>' % (' style="width:%s"' % x if x else '', h) for h, x in zip(head, w))
    body = ''.join('<tr%s>%s</tr>' % (' class="alt"' if k % 2 else '',
                                      ''.join(('<td class="lbl">%s</td>' if j == 0 else '<td>%s</td>') % c for j, c in enumerate(r)))
                   for k, r in enumerate(rows))
    return '<table class="nh-tbl">%s%s</table>' % ('<tr>%s</tr>' % th, body)


def app_log(f):
    cols = ['Date', 'Office', 'What I asked for', 'Documents given', 'Reference no.', 'Result / follow-up']
    th = ''.join('<th>%s</th>' % c for c in cols)
    rows = ''.join('<tr%s>%s</tr>' % (' class="alt"' if d % 2 else '',
                   ''.join('<td>%s</td>' % f.i('l%d%d' % (d, j), '100%') for j in range(6))) for d in range(1, 9))
    return '<table class="nh-tbl" style="font-size:8.5pt">%s%s</table>' % ('<tr>%s</tr>' % th, rows)


def builder():
    f = Form('fh')
    m = dict(slug=SLUG,
             title='Where Can I Get Financial Help for Kidney Care?',
             doc_title='Financial Help for Kidney Care',
             subject='A plain-language guide for Filipino patients and families on paying for kidney care: where to ask first, what PhilHealth already pays for dialysis, transplant and medicines, Malasakit Centers and DOH MAIFIP, the PCSO Medical Access Program, DSWD assistance, senior citizen and PWD discounts, the documents to prepare, a request letter, an application log and questions to ask. Every program is linked to its official source with a date.',
             keywords='financial help, kidney disease, dialysis cost, PhilHealth, Malasakit Center, MAIFIP, PCSO, Medical Access Program, DSWD, AICS, guarantee letter, senior citizen discount, PWD discount, YAKAP, GAMOT, zero balance billing, Philippines',
             guide='guides/ckd-financial-stress',
             more_guides=[('downloads/rcm-philhealth-dialysis-transplant-benefits', 'PhilHealth dialysis and transplant benefits (handout)'),
                          ('guides/philhealth-z-packages', 'PhilHealth Z packages'),
                          ('guides/zero-balance-billing-philhealth', 'Zero balance billing'),
                          ('kidney-care/map', 'Kidney Care Finder (YAKAP, GAMOT and hospitals near you)')],
             tools=[('guides/calc-philhealth-claims-toolkit', 'PhilHealth claims toolkit')],
             reviewed='December 17, 2026', reviewed_iso='2026-12-17',
             tag='Patient guide · Money', tag_color='teal', emoji='🤝',
             hero_title='Where Can I Get<br><em>Financial Help for Kidney Care?</em>',
             hero_sub='Kidney care is expensive, but you do not have to carry it alone. Here is where to ask, in order, and what to bring.<br><em>Programs and rules change: each one below is dated and linked so you can check.</em>',
             stats=[('₱6,350', 'PhilHealth pays per hemodialysis session, up to 156 sessions a year (PhilHealth, 2025)'),
                    ('20% off', 'plus no VAT on medicines and medical services with a senior citizen or PWD ID'),
                    ('1 desk', 'a Malasakit Center joins PhilHealth, PCSO, DSWD and DOH help in one place')])
    m['more_guides'] = [x for x in m['more_guides'] if exists(x[0])]
    m['tools'] = [x for x in m['tools'] if exists(x[0])]

    s1 = sec(1, 'Start here: <em>where to ask, in order</em>',
             steps(['<b>PhilHealth first.</b> Make sure your membership is active and, if you are on dialysis, that you are registered in the PhilHealth Dialysis Database. Most of the cost of dialysis is already covered.',
                    '<b>The hospital or dialysis unit social worker.</b> Ask for the Medical Social Service office. The social worker assesses your situation and tells you which program fits.',
                    '<b>The Malasakit Center</b> in a DOH or other government hospital: one desk for PhilHealth, PCSO, DSWD and DOH (MAIFIP) help.',
                    '<b>PCSO and DSWD</b> directly, online or at their offices, for what is still left to pay.',
                    '<b>Your city or municipal hall and barangay</b>, for local assistance and certificates.'], 'teal')
             + box('amber', 'Before you go', ul([
                   'Get your <b>quotation, prescription or billing statement</b> first: programs pay for a specific amount, not a general need.',
                   'Prepare the <b>document folder</b> in section 6, with photocopies.',
                   'Ask early in the day: some offices have a <b>daily limit</b> of applications.'])),
             'teal', divider=False)
    s2 = sec(2, 'What PhilHealth <em>already pays</em>',
             tbl(['Benefit', 'What it covers', 'Source'], [
                 ['Hemodialysis', '₱6,350 a session, up to <b>156 sessions a year</b> (up to ₱990,600), since October 9, 2024. Includes anemia and anticoagulation drugs, lab tests and supplies. You must be registered in the PhilHealth Dialysis Database.', 'PhilHealth, March 27, 2025'],
                 ['Peritoneal dialysis (PD) Z package', 'Adults ₱389,640 or ₱510,140 a year, depending on the PD solutions needed; higher for children (up to about ₱1.2 million).', 'PhilHealth, January 2025'],
                 ['Kidney transplant Z package', 'Living donor transplant over ₱1 million; deceased donor about ₱2.14 million. A separate package pays for anti-rejection medicines and tests after the transplant.', 'PhilHealth, January 2025; Circular 2025-0012'],
                 ['YAKAP and GAMOT', 'Free primary care check-ups and some lab tests at your YAKAP clinic; up to <b>₱20,000 a year</b> of outpatient medicines (75 medicines, including some for high blood pressure and diabetes) at accredited GAMOT pharmacies, with a prescription from your YAKAP doctor.', 'PhilHealth, 2026; Daily Tribune, December 12, 2026'],
                 ['No balance billing in the ward', 'If you are admitted to a <b>basic (ward) bed</b> in a government hospital or a participating private hospital, you should not be charged for covered services. Private rooms and extras are paid by you.', 'Daily Tribune, December 12, 2026'],
             ], ['34mm', None, '34mm'])
             + p('The PhilHealth handout has the full rules. No PhilHealth yet? Ask your city or municipal social welfare office about enrollment as an indigent or sponsored member.', 'nh-small'),
             'blue')
    s3 = sec(3, 'Malasakit Centers <em>and DOH MAIFIP</em>',
             two(box('teal', 'Malasakit Center: one desk', ul([
                     'Found in <b>DOH hospitals</b> and other participating government hospitals (Republic Act 11463).',
                     'Brings together <b>PhilHealth, PCSO, DSWD and DOH</b> assistance, so you do not go office to office.',
                     'Go to the desk with your <b>billing statement or quotation</b>, ID and medical certificate or clinical abstract. The social worker assesses you there.'])),
                 box('blue', 'DOH MAIFIP', ul([
                     '<b>Medical Assistance to Indigent and Financially Incapacitated Patients</b>: DOH money that pays the hospital directly for what PhilHealth does not.',
                     'Current rules: DOH Administrative Order <b>2026-0031</b> (February 25, 2026), amended April 21, 2026.',
                     'Since the April amendment, applicants no longer submit a <b>PhilHealth session-count certification</b>.',
                     'Apply through the hospital’s Malasakit Center or Medical Social Service office.']))),
             'teal')
    s4 = sec(4, 'PCSO <em>and DSWD</em>',
             two(box('teal', 'PCSO Medical Access Program', ul([
                     'Covers <b>hemodialysis and erythropoietin (EPO) injections</b> for kidney failure, anti-rejection medicines after a transplant, lab tests, imaging and hospital confinement.',
                     'Common documents: <b>MAP application form</b>, <b>clinical abstract or discharge summary</b> signed by your doctor, patient’s valid ID (and the next of kin’s ID if they apply for you). Each kind of request adds its own items, such as a quotation.',
                     '<b>Online:</b> pcso.gov.ph, E-Services, Online MAP Application. Or apply at a PCSO branch or a Malasakit Center.',
                     'Applications are taken each working day <b>until the daily limit</b> is reached; if you miss it, apply the next working day.'])),
                 box('blue', 'DSWD: Assistance to Individuals in Crisis Situation (AICS)', ul([
                     'Medical help for families in crisis, as a <b>guarantee letter</b> to a hospital, pharmacy or provider, or as cash.',
                     'Apply at a <b>DSWD field or satellite office</b>; bring the documents in section 6.',
                     '<b>Note for December 2026:</b> DSWD paused new guarantee letters from November 30, 2026 until the first working day of January 2027; cash assistance continues (GMA News, November 23, 2026).']))),
             'blue')
    s5 = sec(5, 'Discounts <em>you may already have</em>',
             fig('discounts', 'Discounts you may already have: senior citizen ID and PWD ID give discounts on medicines, medical services and lab tests, and doctor’s fees; ask before you pay.',
                 '<b>Show your ID before you pay</b>, every time: at the pharmacy, the laboratory and the clinic.')
             + two(box('green', 'Senior citizens (60 and older)', ul([
                       '<b>20% discount and no VAT</b> on medicines, medical and dental services, diagnostic and laboratory fees, and doctors’ professional fees (Republic Act 9994).',
                       'Bring your <b>senior citizen ID</b> and, for medicines, your prescription.'])),
                   box('teal', 'Persons with disability (PWD)', ul([
                       'The same <b>20% discount and VAT exemption</b> (Republic Act 10754).',
                       'Kidney disease is <b>not automatically</b> a disability. A PWD ID depends on how much the illness limits daily life; a <b>certificate of disability</b> from a qualified specialist supports the application (NCDA, 2026).',
                       'Apply at your city or municipal PWD affairs office (PDAO).'])))
             ,
             'green')
    s6 = sec(6, 'Your document folder',
             fig('documents', 'Your document folder: valid ID, medical certificate or clinical abstract, prescription or quotation, PhilHealth Member Data Record, barangay certificate, photocopies; keep copies of everything.',
                 '<b>One clear folder, always ready.</b> Ask your doctor for a fresh clinical abstract every 3 months.')
             + two(box('teal', 'Usually asked for', ul([
                       'Valid government ID of the patient (and of the person applying, if different)',
                       '<b>Medical certificate or clinical abstract</b>, signed by your doctor, recent',
                       'Prescription, quotation or billing statement',
                       'PhilHealth Member Data Record (MDR)',
                       'Barangay certificate (some offices ask for a certificate of indigency)',
                       'Photocopies of everything, and a recent photo if asked'])),
                   box('amber', 'Tips that save trips', ul([
                       'Write the <b>exact amount</b> you need and what it is for.',
                       'Keep a <b>log</b> (section 8) of every office, date and reference number.',
                       'Ask your dialysis unit which assistance it <b>accepts directly</b> (guarantee letters) before you apply.',
                       'Never pay anyone who promises to “fast-track” assistance. Government help is free.']))),
             'amber')
    s7 = sec(7, 'A request letter <em>you can fill in</em>',
             p('Some offices ask for a short letter. Fill in the blanks, sign it, and attach your documents.')
             + '<div class="nh-lines">' + f.line('Date') + f.line('To (office and officer)') + '</div>'
             + p('<i>I am writing to ask for financial assistance for the kidney treatment of the patient named below. The details, the amount needed and the reason our family cannot pay it are written here. I attach the clinical abstract, the quotation or billing statement, and our IDs. Thank you for your help.</i>')
             + '<div class="nh-lines">' + f.line('Patient’s name, age and address') + f.line('Diagnosis (from the clinical abstract)')
             + f.line('Treatment needed and where') + f.line('Amount needed (₱) and what it is for') + f.line('What PhilHealth or others already cover')
             + f.line('Why our family cannot pay the balance') + '</div>'
             + '<div class="nh-lines">' + f.line('Name and signature') + f.line('Relationship to patient') + f.line('Mobile number') + '</div>',
             'teal')
    s8 = sec(8, 'My application log', app_log(f), 'blue')
    s9 = sec(9, 'My plan <em>in four languages</em>',
             lang4('I ask PhilHealth first, then the social worker and the Malasakit Center, then PCSO and DSWD. I bring my document folder with copies. I show my senior or PWD ID before I pay. I never pay a fixer.',
                   'Una kong nilalapitan ang PhilHealth, saka ang social worker at ang Malasakit Center, saka ang PCSO at DSWD. Dala ko ang folder ng mga dokumento at mga kopya. Ipinapakita ko ang senior o PWD ID bago magbayad. Hindi ako nagbabayad sa fixer.',
                   'Una kong duolon ang PhilHealth, dayon ang social worker ug ang Malasakit Center, dayon ang PCSO ug DSWD. Dala nako ang folder sa mga dokumento ug mga kopya. Ipakita nako ang senior o PWD ID sa dili pa mobayad. Dili ko mobayad sa fixer.',
                   'Mumuna kung lalapit king PhilHealth, kaibat king social worker at king Malasakit Center, kaibat king PCSO at DSWD. Dala ku ing folder da reng dokumentu at kopya. Ipakit ku ing senior o PWD ID bayu ku mamayad. E ku mamayad king fixer.'),
             'teal')
    s10 = sec(10, 'Questions to ask <em>the social worker</em>',
              f.chklist(['Am I registered in the PhilHealth Dialysis Database, and how many sessions have I used this year?',
                         'Which programs can pay for what PhilHealth does not cover?', 'Can the Malasakit Center here help me today?',
                         'Does this hospital or dialysis unit accept PCSO or DSWD guarantee letters?',
                         'Can I get a PWD ID for my condition? Who signs the certificate?', 'Are there foundations or church groups this unit works with?']),
              'blue')
    page1 = fig('overview', 'Where to ask for help, in order: PhilHealth first, the hospital social worker, the Malasakit Center, PCSO and DSWD, then your LGU.',
                '<b>Ask in this order</b>, and keep a copy of everything you hand in.') + s1
    pages = [('Start Here', page1), ('What PhilHealth Pays; Malasakit and MAIFIP', s2 + s3), ('PCSO, DSWD and Discounts', s4 + s5),
             ('Your Document Folder and Letter', s6 + s7), ('My Log, Plan and Questions', s8 + s9 + s10)]
    return m, pages, [refs_b.RB[k] for k in ('PH_HD_2025', 'PH_PD_2025', 'PH_KT_2025', 'PH_POSTKT', 'FH_GAMOT26', 'FH_TRIB26', 'FH_RA11463', 'FH_MAIFIP26',
                                              'FH_PCSO', 'FH_DSWD26', 'FH_RA9994', 'FH_RA10754', 'FH_NCDA26')]


CT.C[SLUG] = dict(
    example=('A composite story: the Dela Cruz family',
             '<p><i>A composite of several families, with details changed; not a real family.</i> Mang Ely, 55, a tricycle driver in Antipolo, started hemodialysis three times a week. His wife Nena, 52, sells kakanin.</p>'
             '<ul><li>They feared the cost of 13 sessions a month. The unit’s social worker confirmed Ely was in the PhilHealth Dialysis Database, so his sessions, EPO and monthly labs were covered.</li>'
             '<li>What was left: his phosphate binder, blood pressure tablets and transport. Nena registered him at a YAKAP clinic; his amlodipine and losartan now come from a GAMOT pharmacy.</li>'
             '<li>When he was admitted for a fistula operation, the Malasakit Center joined PhilHealth, PCSO and DOH MAIFIP help; they paid nothing in the ward.</li>'
             '<li>Nena keeps a clear folder with Ely’s clinical abstract, IDs and photocopies, and an application log. Each request now takes one trip.</li></ul>'),
    faq=[('Do I need a certificate of indigency?', 'Some offices ask for a barangay certificate or certificate of indigency, others do not. The PCSO Medical Access Program page lists its own documents. Ask the social worker which one your application needs.'),
         ('Can I apply to several programs at once?', 'Yes, but each program pays a different part of the bill. Tell each office what the others have already paid; the Malasakit Center does this for you.'),
         ('Someone offered to fast-track my PCSO request for a fee. Should I pay?', 'No. Government assistance is free. Report fixers to the office concerned.'),
         ('My PhilHealth sessions will run out. What then?', 'Ask the social worker early. MAIFIP, PCSO and DSWD can help with sessions beyond PhilHealth. Track your sessions so it does not catch you by surprise.'),
         ('Is kidney disease a disability for a PWD ID?', 'Not automatically. It depends on how much it limits daily life. A certificate of disability from a qualified specialist supports the application at your local PWD affairs office.')],
    clin=[('Evidence and sources', [
            'PhilHealth hemodialysis: ₱6,350/session, up to 156 sessions/year (₱990,600), effective October 9, 2024; registration in the PhilHealth Dialysis Database (news release, March 27, 2025).',
            'PD and transplant Z benefits (January 2025 releases); post-transplant adult Z package, PhilHealth Circular 2025-0012.',
            'DOH MAIFIP: AO 2026-0031 (February 25, 2026), amended by AO 2026-0031-A (April 21, 2026), which removed the PhilHealth session-count certification for applicants.',
            'PCSO Medical Access Program web page: covered categories (incl. hemodialysis and erythropoietin for ESRD), common requirements, online application; no published ceiling.',
            'RA 9994 and RA 10754: 20% discount and VAT exemption on medicines, medical services, diagnostics and professional fees.']),
          ('Practical points for clinicians', [
            'Keep a clinical abstract template ready; most programs require one signed and recent.',
            'For PWD ID, document functional limitation, not just the diagnosis (NCDA guidance, October 2026).',
            'Programs change often: recheck this page’s dated sources before advising families.'])],
    links=[('guides/ckd-financial-stress', 'CKD and financial stress (long guide)'),
           ('downloads/rcm-philhealth-dialysis-transplant-benefits', 'PhilHealth benefits handout')],
    qr=('guides/ckd-financial-stress', 'Read the Financial Stress guide'),
    refs=[])
