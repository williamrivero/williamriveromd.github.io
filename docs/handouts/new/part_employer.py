"""How to Explain Dialysis to Your Employer (December 17, 2026; first of Dr. Rivero's two work-and-dialysis handouts).

One builder for build_employer_handout.py, plus content.C and refs_b.RB. Unpublished until Dr. Rivero signs off.

Scope: deciding what to tell an employer, what the employer needs to know and what stays private, Philippine work rights
(with the law named), what to ask for, a conversation script, a sample letter, a fillable doctor's work-fitness note
and where to go if things go wrong. The companion handout rcm-back-to-work-on-dialysis covers schedules, fatigue,
access care, fluids and food at work; this one links to it and does not repeat it.
Overlap: guides/starting-dialysis-new-beginning (one paragraph on work), guides/pwd-card-ckd (PWD ID),
guides/ckd-financial-stress (money); linked, not repeated.

Facts and where they were checked (December 16-17, 2026):
- RA 7277 Magna Carta for Disabled Persons (lawphil PDF): Sec. 4(h) reasonable accommodation includes modified work
  schedules, reassignment to a vacant position, changes to equipment and policies; Sec. 5 equal opportunity; Sec. 8(b)
  employers get an additional deduction of 25% of wages paid to disabled workers, 8(c) 50% of the direct cost of
  reasonable-accommodation changes to facilities; Sec. 32(g) no dismissal for disability unless it impairs satisfactory
  work performance and the employer first tried reasonable accommodation. PWD status for kidney failure is not stated
  as automatic: "if you qualify", and ask the PDAO (as in the caregiver handout).
- Labor Code Art. 299 [284] disease as a ground: only when continued work is prohibited by law or prejudicial to the
  worker's or co-workers' health; Omnibus Rules Book VI Rule I Sec. 8: needs a certification by a competent public
  health authority that the disease cannot be cured within six months even with proper treatment; separation pay at
  least one month or half a month per year of service, whichever is greater (laborlaw.ph text of the article).
- Labor Code Art. 95 service incentive leave: 5 days with pay after 1 year of service, usable for sick or vacation leave,
  unused converts to cash (DOLE BWC FAQ). Private-sector sick leave beyond that is by company policy or CBA.
- CSC MC 41 s. 1998 Rule XVI Sec. 1: government employees earn 15 days vacation + 15 days sick leave a year, cumulative.
- RA 11165 Telecommuting Act (lawphil): employer may offer telecommuting, voluntary, by mutual agreement; same treatment.
- RA 10173 Data Privacy Act (privacy.gov.ph): health information is sensitive personal information (Sec. 3(l)); its
  processing is prohibited except with specific consent or as allowed by law (Sec. 13).
- SSS sickness benefit (sss.gov.ph): 90% of average daily salary credit, at least 4 days of confinement, 3 months of
  contributions in the 12 months before the semester of sickness, notify the employer within 5 calendar days for home
  confinement, company sick leave used first, maximum 120 days a year (details in the back-to-work handout).
- DOLE hotline 1349 (Philstar, Feb 27 2019); SEnA = Single Entry Approach (RA 10396).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import Form, sec, box, ul, p, two, steps, exists  # noqa: E402
from refs import R as REFS  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'clinical_b'))
import content as CT  # noqa: E402
import refs_b  # noqa: E402
from refs import doi, url  # noqa: E402

SLUG = 'rcm-explaining-dialysis-to-your-employer'
ROOT = Path(__file__).resolve().parents[3]

R = {
 'W_RA7277': 'Republic Act No. 7277. (1992). <em>Magna Carta for Disabled Persons</em> [Sections 4(h), 5, 8 and 32]. Official Gazette of the Republic of the Philippines. ' + url('https://lawphil.net/statutes/repacts/ra1992/pdf/ra_7277_1992.pdf'),
 'W_LC299': 'Presidential Decree No. 442. (1974, renumbered 2015). <em>Labor Code of the Philippines</em>, Article 299 [284] (Disease as ground for termination), with Omnibus Rules Implementing the Labor Code, Book VI, Rule I, Section 8. ' + url('https://laborlaw.ph/disease-authorized-cause/'),
 'W_LC95': 'Department of Labor and Employment, Bureau of Working Conditions. (2019). <em>Frequently asked questions on labor standards</em> [Article 95, service incentive leave]. ' + url('https://cda.gov.ph/wp-content/uploads/2019/07/coopsday-DOLE-BWC-FAQs-on-Labor-Standards.pdf'),
 'W_CSC': 'Civil Service Commission. (1998). <em>Memorandum Circular No. 41, s. 1998: Revised omnibus rules on leave</em> [Rule XVI, Section 1]. ' + url('https://legal.uplb.edu.ph/wp-content/uploads/2023/07/1998-CSC-MC-41-Revised-Omnibus-Rules-on-Leave.pdf'),
 'W_RA11165': 'Republic Act No. 11165. (2018). <em>Telecommuting Act</em>. ' + url('https://lawphil.net/statutes/repacts/ra2018/ra_11165_2018.html'),
 'W_DPA': 'Republic Act No. 10173. (2012). <em>Data Privacy Act of 2012</em> [Sections 3(l) and 13]. National Privacy Commission. ' + url('https://www.privacy.gov.ph/data-privacy-act/'),
 'W_SSS': 'Social Security System. (2026). <em>Sickness benefit</em>. Retrieved December 16, 2026, from ' + url('https://www.sss.gov.ph/sickness-benefit/'),
 'W_MUEHRER': 'Muehrer, R. J., Schatell, D., Witten, B., Gangnon, R., Becker, B. N., &amp; Hofmann, R. M. (2011). Factors affecting employment at initiation of dialysis. <em>Clinical Journal of the American Society of Nephrology</em>, <em>6</em>(3), 489–496. ' + doi('10.2215/CJN.02550310'),
 'W_CARLSEN': 'Carlsen, R. K., Kirkeskov, L., Riis, M. S., Jacobsen, R. K., Gronemann, F. H., Osler, M., Petersen, J., &amp; Buus, N. H. (2025). Employment before and after initiation of dialysis or kidney transplantation: A Danish nationwide registry-based cohort study. <em>BMC Nephrology</em>, <em>26</em>(1), 48. ' + doi('10.1186/s12882-025-03969-9'),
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


def builder():
    f = Form('emp')
    m = dict(slug=SLUG,
             title='How to Explain Dialysis to Your Employer',
             doc_title='How to Explain Dialysis to Your Employer',
             subject='A practical guide for Filipino workers on dialysis: deciding what to tell your employer and what stays private, your rights at work under Philippine law (Magna Carta for Disabled Persons, Labor Code, Data Privacy Act, Telecommuting Act, leave rules), what adjustments to ask for, a conversation script, a sample letter, a doctor’s work-fitness note and where to get help if things go wrong.',
             keywords='dialysis and work, employer, HR, disclosure, reasonable accommodation, Magna Carta for Disabled Persons, RA 7277, Labor Code Article 299, Data Privacy Act, sensitive personal information, telecommuting, work from home, service incentive leave, SSS sickness benefit, PWD ID, fit to work, medical certificate, DOLE, Philippines',
             guide='guides/starting-dialysis-new-beginning',
             more_guides=[('downloads/rcm-back-to-work-on-dialysis', 'Going Back to Work After Starting Dialysis (handout)'),
                          ('guides/pwd-card-ckd', 'PWD card for CKD patients'),
                          ('guides/ckd-financial-stress', 'Money stress and kidney disease'),
                          ('guides/home-hemodialysis-philippines', 'Home hemodialysis in the Philippines'),
                          ('guides/peritoneal-dialysis-ckd', 'Peritoneal dialysis'),
                          ('downloads/rcm-philhealth-dialysis-transplant-benefits', 'PhilHealth dialysis and transplant benefits (handout)')],
             tools=[],
             reviewed='December 17, 2026', reviewed_iso='2026-12-17',
             tag='Work guide · Dialysis', tag_color='teal', emoji='💼',
             hero_title='How to Explain Dialysis<br><em>to Your Employer</em>',
             hero_sub='What to say, what stays private, what to ask for, and the laws behind you.<br><em>With a script, a sample letter and a doctor’s note.</em>',
             stats=[('3', 'things your employer needs: your schedule, your limits, your doctor’s note'),
                    ('0', 'lab results or diagnosis details you must hand over to keep your job'),
                    ('1 letter', 'that turns a worried talk into a plan')])
    m['more_guides'] = [x for x in m['more_guides'] if exists(x[0])]

    s1 = sec(1, 'Before you talk: <em>decide what to share</em>',
             p('Many people on dialysis keep working, and work is good for body, money and mood. Telling your employer is '
               '<b>your choice</b>, but if dialysis changes your hours, your leave or what you can lift, a short, planned talk '
               'usually protects your job better than absences nobody understands.')
             + two(box('teal', 'Your employer needs to know', ul([
                     '<b>When</b> you will be away: dialysis days and times, clinic visits, the first weeks of adjustment.',
                     '<b>What changes</b> at work: a schedule shift, a rest break, no heavy lifting with one arm.',
                     '<b>That you are fit to work</b>, in a note from your doctor.',
                     '<b>How long</b> the plan is for, and when you will review it together.'])),
                   box('green', 'You do not have to share', ul([
                     'Your lab results, creatinine, potassium or hemoglobin.',
                     'The cause of your kidney failure, or other illnesses.',
                     'Your medicines, unless one affects safety in your job.',
                     'Your transplant plans or how long you expect to be on dialysis.']))),
             'teal', divider=False)
    s2 = sec(2, 'Plain words that <em>work at the office</em>',
             p('Short and calm is best. Say what it is, what it means for work, and what you will do.')
             + tbl(['Instead of…', 'Try saying…'], [
                 ['“I am very sick and I do not know what will happen.”', '“My kidneys no longer work well, so I have a treatment called dialysis. It does the kidneys’ job and lets me keep working.”'],
                 ['“I need to leave whenever I feel bad.”', '“I have dialysis every Monday, Wednesday and Friday from 6 to 10 a.m. I can start work at 12 noon on those days.”'],
                 ['“Please don’t give me anything hard.”', '“My doctor asks me not to carry heavy loads with my left arm. Everything else I can do.”'],
                 ['“I might miss a lot of work.”', '“The first month is an adjustment. After that my schedule is fixed, and I will tell you ahead of any change.”'],
             ], ['76mm', None]),
             'blue')
    s3 = sec(3, 'Your rights at work <em>in the Philippines</em>',
             tbl(['Law', 'What it says, in plain words'], [
                 ['<b>Data Privacy Act</b> (RA 10173)', 'Your health information is <b>sensitive personal information</b>. Your employer may keep and use it only with your specific consent or where a law allows, and must keep it confidential.'],
                 ['<b>Labor Code</b>, Art. 299', 'Illness is a ground for dismissal <b>only</b> if continued work is prohibited by law or harmful to your health or your co-workers’, <b>and</b> a public health authority certifies it cannot be cured within six months even with treatment. If so, separation pay is due.'],
                 ['<b>Magna Carta for Disabled Persons</b> (RA 7277)', 'If you qualify as a person with disability: equal pay and opportunity; no dismissal for disability unless it affects satisfactory work <b>and</b> the employer first tried <b>reasonable accommodation</b> (modified schedules, reassignment to a vacant post, changed equipment or policies).'],
                 ['<b>Telecommuting Act</b> (RA 11165)', 'Work from home can be offered by agreement, with the same pay, rest days and treatment as on-site workers.'],
                 ['<b>Leave</b>', 'Private sector: at least <b>5 days</b> of paid service incentive leave a year after one year of service (Labor Code Art. 95); more only if your company or union agreement gives it. Government: <b>15 days</b> sick leave a year that adds up.'],
                 ['<b>SSS sickness benefit</b>', 'Daily pay of 90% of your average daily salary credit when you are confined at home or in hospital for at least 4 days, after company sick leave is used. Tell your employer within 5 days.'],
             ], ['40mm', None])
             + p('Laws change and every case is different. For a dispute, ask DOLE or a lawyer (section 7). This handout is not legal advice.', 'nh-small'),
             'amber')
    s4 = sec(4, 'What to <em>ask for</em>',
             two(box('teal', 'Common, low-cost adjustments', ul([
                     '<b>Flexible start</b> on dialysis days, or a fixed late shift.',
                     '<b>Compressed week</b> or a day off on a dialysis day, with hours made up on other days.',
                     '<b>Work from home</b> on dialysis days if your job allows it.',
                     'A <b>short rest break</b> and water at your desk within your fluid limit.',
                     'No heavy lifting with the <b>fistula arm</b>; another task for that part of the job.'])),
                 box('blue', 'Why it helps your employer too', ul([
                     'A planned schedule is easier to cover than sudden absences.',
                     'You keep your skills and experience on the team.',
                     'If you qualify as a person with disability, the employer gets an <b>extra tax deduction of 25%</b> of your wages, and 50% of the cost of changes to facilities (RA 7277, Sec. 8).',
                     'Changes are reviewed together, so nothing is forever.']))),
             'green')
    script = steps([
        '<b>Ask for a private meeting</b> with your supervisor or HR, not in the hallway. Bring your schedule and your doctor’s note.',
        '<b>Say what it is in one line.</b> “My kidneys don’t work well, so I need dialysis three times a week. It lets me keep working.”',
        '<b>Say what changes.</b> Your days, your times, any limits. Keep it to work facts.',
        '<b>Offer your plan.</b> “I can start at 12 on dialysis days and stay until 9 on the other days.”',
        '<b>Ask for privacy.</b> “I would like this kept between us and HR. I will tell my team myself what they need to know.”',
        '<b>Agree on a review date</b>, for example after one month, and confirm it in writing (an email is enough).'], 'teal')
    s5 = sec(5, 'A script for <em>the conversation</em>', script, 'teal')
    letter = ('<div class="nh-box blue"><div class="nh-bh">Sample letter (copy, change the parts in brackets)</div>'
              '<p class="nh-small" style="margin:0 0 1.2mm">[Date]<br>To: [Name], [Supervisor or HR Manager]<br>Subject: Request for work schedule adjustment</p>'
              '<p class="nh-small" style="margin:0 0 1.2mm">Dear [Name],</p>'
              '<p class="nh-small" style="margin:0 0 1.2mm">I am writing to let you know that I have started a regular medical treatment, '
              'hemodialysis, every [Monday, Wednesday and Friday] from [6:00 to 10:00 a.m.] at [dialysis center]. My doctor has confirmed that I am fit to '
              'continue my work as [position], with the adjustments below (doctor’s note attached).</p>'
              '<p class="nh-small" style="margin:0 0 1.2mm">I respectfully request: (1) to start work at [12:00 noon] on my dialysis days and make up the hours on '
              '[Tuesday and Thursday]; (2) [any other adjustment, for example, no lifting of heavy loads with my left arm]. I will tell you ahead of time of any '
              'change in my schedule. I propose that we review this arrangement on [date].</p>'
              '<p class="nh-small" style="margin:0 0 1.2mm">I ask that my health information be kept confidential and shared only with those who need it to '
              'arrange my schedule, in line with the Data Privacy Act of 2012.</p>'
              '<p class="nh-small" style="margin:0">Thank you for your understanding. I remain committed to my work.<br>Respectfully,<br>[Your name, position, contact number]</p></div>')
    s6 = sec(6, 'A sample letter to <em>your employer</em>', letter, 'blue')
    note = ('<div class="nh-lines">' + ''.join(f.line(x) for x in [
        'Patient’s name', 'Position and type of work', 'Treatment (e.g., hemodialysis 3×/week; peritoneal dialysis)',
        'Treatment days and times', 'Expected period of adjustment (weeks)']) + '</div>'
        + f.chklist(['Fit for usual duties', 'Fit for duty with the adjustments below',
                     'Adjusted start or end time on treatment days', 'Avoid lifting over ___ kg with the access arm',
                     'Short rest break and access to drinking water within a fluid limit', 'No work at heights or driving within ___ hours after a session',
                     'Work from home on treatment days, if the job allows', 'Temporarily unfit for work until ___ (date)'], cols2=True)
        + '<div class="nh-lines">' + ''.join(f.line(x) for x in [
            'Other remarks', 'Review date', 'Physician’s name, PRC no. and signature', 'Clinic and date']) + '</div>'
        + p('The note states <b>work capacity and limits only</b>. It does not need the diagnosis details or lab results.', 'nh-small'))
    s7 = sec(7, 'Doctor’s note: <em>fitness for work</em>', note, 'red')
    s8 = sec(8, 'If things <em>go wrong</em>',
             two(box('amber', 'First steps', ul([
                     'Keep <b>copies</b>: your letter, emails, the doctor’s note, any memo or notice.',
                     'Ask HR to put any decision <b>in writing</b>, with the reason.',
                     'Ask your doctor for an updated note if your duties or schedule changed.',
                     'Do not sign a resignation letter you did not write or do not agree with.'])),
                 box('red', 'Where to get help', ul([
                     '<b>DOLE</b> hotline <b>1349</b>, or the regional office: ask for SEnA (Single Entry Approach), a free 30-day settlement talk.',
                     'Your city or municipal <b>PWD Affairs Office (PDAO)</b>: PWD ID and disability rights.',
                     'The <b>National Privacy Commission</b> if your health information was shared without your consent.',
                     'Your union, the dialysis unit social worker, or the Public Attorney’s Office (PAO).']))),
             'amber')
    s9 = sec(9, 'Questions to ask <em>your care team</em>',
             f.chklist(['Which dialysis shift best fits my work hours, and is an evening or home option possible?',
                        'Can you write a note on my work limits and fitness for work?',
                        'Is there any part of my job I should stop or change?',
                        'Do I qualify for a PWD ID, and can you fill in the medical part?',
                        'Whom can I talk to about money and paperwork (social worker)?']),
             'blue')
    page1 = fig('overview', 'What to share with an employer (schedule, limits, a doctor’s note) and what stays private (lab results, diagnosis details, medicines).',
                '<b>Share the schedule, keep the chart.</b>') + s1 + s2
    page2 = s3 + s4
    page3 = fig('steps', 'Four steps for the talk with your employer: a private meeting, plain words about the schedule, a doctor’s note on work limits, and a review date.',
                '<b>One calm meeting, one plan, one review date.</b>') + s5 + s6
    page4 = s7 + s8 + s9
    pages = [('What to Share and How to Say It', page1), ('Your Rights and What to Ask For', page2),
             ('The Conversation and the Letter', page3), ('Doctor’s Note and Getting Help', page4)]
    return m, pages, [refs_b.RB[k] for k in ('W_RA7277', 'W_LC299', 'W_LC95', 'W_CSC', 'W_RA11165', 'W_DPA', 'W_SSS', 'W_MUEHRER', 'W_CARLSEN')]


CT.C[SLUG] = dict(
    example=('A composite story: Rowena and the payroll office',
             '<p><i>A composite of several patients, with details changed; not a real person.</i> Rowena, 38, a payroll officer at a garment factory in Cavite, '
             'started hemodialysis on Monday, Wednesday and Friday mornings. For two weeks she called in sick on dialysis days, and her supervisor began to worry.</p>'
             '<ul><li>She asked her nephrologist for a fitness-for-work note listing only her schedule and limits.</li>'
             '<li>She met HR privately with the sample letter: start at noon on dialysis days, make up the hours on Tuesday and Thursday, no lifting the payroll boxes with her fistula arm.</li>'
             '<li>She did not hand over her lab results, and asked that the details stay with HR.</li>'
             '<li>HR agreed for one month and then made it her regular schedule. She now tells her team only that she “has treatment three mornings a week.”</li></ul>'),
    faq=[('Do I have to tell my employer that I am on dialysis?', 'No law forces you to name your diagnosis. But if dialysis changes your schedule or duties, your employer needs to know that, and a doctor’s note on work capacity is usually enough.'),
         ('Can my employer fire me because I am on dialysis?', 'Illness alone is not enough. The Labor Code allows dismissal for disease only when continued work is prohibited by law or harmful to health, with a public health authority’s certification, and with separation pay. Ask DOLE if this happens.'),
         ('Can HR tell my co-workers?', 'Your health information is sensitive personal information under the Data Privacy Act. It should be shared only with those who need it to arrange your work, and with your consent.'),
         ('I am applying for a new job. Do I mention dialysis?', 'Decide based on whether the schedule affects the job. Many people mention it after the offer, when discussing the schedule, with a doctor’s note on fitness for work.'),
         ('What if my job is physical?', 'Ask your doctor exactly which tasks are safe. Often only the fistula arm and the hours right after dialysis need care; see the back-to-work handout.')],
    clin=[('Evidence and context', [
            'Muehrer et al., 2011 (USRDS, 102,104 working-age patients employed 6 months before dialysis): keeping employment was more likely with peritoneal dialysis as first modality and with predialysis erythropoietin; authors advise education on work-friendly home dialysis.',
            'Carlsen et al., 2025 (Danish registry): 11% of 18 to 65-year-olds employed at dialysis start versus 61% of matched references; employment is a modifiable outcome worth planning before dialysis.']),
          ('Practical points (Philippines)', [
            'Write work-capacity notes (schedule, limits, review date), not diagnoses or labs; the patient decides what to disclose (RA 10173 Sec. 13).',
            'Labor Code Art. 299 [284] with Omnibus Rules Book VI Rule I Sec. 8: dismissal for disease requires a competent public health authority’s certification of incurability within 6 months even with treatment; a fitness-for-work note helps the patient.',
            'RA 7277 Sec. 32(g): dismissal of a disabled employee requires prior reasonable accommodation; certify PWD eligibility case by case (see the PWD card guide).',
            'Offer shift options (early, late, PD, home HD where available) at the modality discussion; involve the unit social worker.'])],
    links=[('guides/starting-dialysis-new-beginning', 'Starting dialysis'), ('guides/pwd-card-ckd', 'PWD card for CKD')],
    qr=('guides/starting-dialysis-new-beginning', 'Read the starting-dialysis guide'),
    refs=[])
