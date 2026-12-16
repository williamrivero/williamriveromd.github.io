"""Living With One Kidney (December 17, 2026; eleven new handouts, pair 4).

One builder for build_onekidney_handout.py, plus its clinical-usefulness content (content.C) and references (refs_b.RB).
Unpublished (data/handouts.json published:false) until Dr. Rivero signs off.

Scope: adults and parents of children with one working kidney (born with one, one removed for donation, cancer,
injury or a non-working kidney): what it means, the remaining kidney grows, yearly checks (BP, urine albumin,
creatinine/eGFR), kidney-safe habits, medicines, sports, pregnancy, children, and when to call.
Facts checked (PubMed, December 17, 2026):
- KDIGO 2017 living donor guideline (Lentine et al.): lifelong annual follow-up incl. BP, eGFR, albuminuria.
- Muzaale et al., 2014 JAMA: 15-year ESKD risk 30.8/10,000 donors vs 3.9/10,000 matched healthy nondonors;
  lifetime 90/10,000 donors vs 326/10,000 general population vs 14/10,000 healthy nondonors.
- Garg et al., 2015 NEJM: gestational hypertension/preeclampsia 11% of donor pregnancies vs 5%; no difference in
  preterm birth or low birth weight; most pregnancies uncomplicated.
- Westland et al., 2014 CJASN: children with a solitary functioning kidney: a fraction progress to CKD
  (hyperfiltration, associated urinary tract anomalies); recommend follow-up of BP, proteinuria, kidney function.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import Form, sec, box, ul, p, two, lang4, exists  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'clinical_b'))
import content as CT  # noqa: E402
import refs_b  # noqa: E402
from refs import doi  # noqa: E402

SLUG = 'rcm-living-with-one-kidney'
ROOT = Path(__file__).resolve().parents[3]

R = {
 'OK_LENTINE17': 'Lentine, K. L., Kasiske, B. L., Levey, A. S., Adams, P. L., Alberú, J., Bakr, M. A., Gallon, L., Garvey, C. A., Guleria, S., Li, P. K., Segev, D. L., Taler, S. J., Tanabe, K., Wright, L., Zeier, M. G., Cheung, M., &amp; Garg, A. X. (2017). KDIGO clinical practice guideline on the evaluation and care of living kidney donors. <em>Transplantation</em>, <em>101</em>(8S Suppl 1), S1–S109. ' + doi('10.1097/TP.0000000000001769'),
 'OK_MUZAALE14': 'Muzaale, A. D., Massie, A. B., Wang, M. C., Montgomery, R. A., McBride, M. A., Wainright, J. L., &amp; Segev, D. L. (2014). Risk of end-stage renal disease following live kidney donation. <em>JAMA</em>, <em>311</em>(6), 579–586. ' + doi('10.1001/jama.2013.285141'),
 'OK_GARG15': 'Garg, A. X., Nevis, I. F., McArthur, E., Sontrop, J. M., Koval, J. J., Lam, N. N., Hildebrand, A. M., Reese, P. P., Storsley, L., Gill, J. S., Segev, D. L., Habbous, S., Bugeja, A., Knoll, G. A., Dipchand, C., Monroy-Cuadros, M., Lentine, K. L., &amp; DONOR Network. (2015). Gestational hypertension and preeclampsia in living kidney donors. <em>The New England Journal of Medicine</em>, <em>372</em>(2), 124–133. ' + doi('10.1056/NEJMoa1408932'),
 'OK_WESTLAND14': 'Westland, R., Schreuder, M. F., van Goudoever, J. B., Sanna-Cherchi, S., &amp; van Wijk, J. A. E. (2014). Clinical implications of the solitary functioning kidney. <em>Clinical Journal of the American Society of Nephrology</em>, <em>9</em>(5), 978–986. ' + doi('10.2215/CJN.08900813'),
}
refs_b.RB.update(R)


def fig(name, alt, cap, w=164):
    if not (ROOT / 'images' / 'handouts' / 'print' / ('%s-%s.jpg' % (SLUG, name))).is_file():
        return ''
    return ('<figure class="nh-figblk" style="margin:1.5mm 0 2mm"><img src="../images/handouts/print/%s-%s.jpg" alt="%s" '
            'style="display:block;width:%dmm;height:auto;margin:0 auto;border-radius:2mm">'
            '<figcaption class="nh-small" style="margin:1mm 2mm 0">%s</figcaption></figure>' % (SLUG, name, alt, w, cap))


def tbl(head, rows, widths=None, small=False):
    w = widths or [None] * len(head)
    th = ''.join('<th%s>%s</th>' % (' style="width:%s"' % x if x else '', h) for h, x in zip(head, w))
    body = ''.join('<tr%s>%s</tr>' % (' class="alt"' if k % 2 else '',
                                      ''.join(('<td class="lbl">%s</td>' if j == 0 else '<td>%s</td>') % c for j, c in enumerate(r)))
                   for k, r in enumerate(rows))
    st = ' style="font-size:8.5pt"' if small else ''
    return '<table class="nh-tbl"%s>%s%s</table>' % (st, '<tr>%s</tr>' % th, body)


def builder():
    f = Form('ok')
    m = dict(slug=SLUG,
             title='Living With One Kidney',
             doc_title='Living With One Kidney',
             subject='A plain-language guide for Filipino adults and parents of children with one working kidney (born with one, or after kidney donation, cancer, injury or a non-working kidney): what it means, how the remaining kidney adapts, the yearly checks (blood pressure, urine albumin, creatinine and eGFR), kidney-safe habits and medicines, sports, pregnancy, children, warning signs, and a checkup log.',
             keywords='one kidney, solitary kidney, single kidney, kidney donor after donation, nephrectomy, solitary functioning kidney child, kidney checkup, Philippines',
             guide='guides/organ-donation-philippines',
             more_guides=[('downloads/rcm-kidney-donation-philippines', 'Kidney Donation in the Philippines (handout)'),
                          ('downloads/rcm-high-blood-pressure-and-my-kidneys', 'High Blood Pressure and My Kidneys (handout)'),
                          ('downloads/rcm-medication-wallet-card', 'Medication wallet card')],
             tools=[],
             reviewed='December 17, 2026', reviewed_iso='2026-12-17',
             tag='Patient guide · Kidney health', tag_color='teal', emoji='🫘',
             hero_title='Living With<br><em>One Kidney</em>',
             hero_sub='Most people with one healthy kidney live full, normal lives. One kidney simply needs a yearly check and a few good habits.<br><em>Blood pressure, urine and one blood test, every year.</em>',
             stats=[('1 check', 'a year: blood pressure, urine albumin and creatinine'),
                    ('31 in 10,000', 'kidney donors had kidney failure within 15 years in a large U.S. study: small, but higher than similar non-donors (4 in 10,000)'),
                    ('11% vs 5%', 'high blood pressure in pregnancy after donation versus non-donors; most pregnancies went well')])
    m['more_guides'] = [x for x in m['more_guides'] if exists(x[0])]

    s1 = sec(1, 'One kidney: <em>what it means</em>',
             fig('overview', 'The remaining kidney grows and works harder after the other is gone; four reasons people have one kidney: born with one, kidney donation, removed for cancer or injury, a kidney that does not work.',
                 '<b>The kidney that remains takes on more of the work.</b>')
             + two(box('teal', 'Why people have one kidney', ul([
                       '<b>Born with one</b> (often found on an ultrasound by chance).',
                       '<b>Donated</b> a kidney to a family member or friend.',
                       '<b>Removed</b> for cancer, a stone-damaged kidney, injury or infection.',
                       'One kidney that is there but <b>does not work</b>.'])),
                   box('green', 'What happens next', ul([
                       'The remaining kidney grows and filters more within months.',
                       'Kidney function (eGFR) is often a bit lower than with two kidneys, and stays steady in most people.',
                       'A few people develop high blood pressure or protein in the urine over the years: the yearly check finds it early.']))),
             divider=False)
    s2 = sec(2, 'The yearly check',
             tbl(['Check', 'What it shows', 'Write your result'], [
                 ['Blood pressure', 'High pressure strains a single kidney', '___ / ___'],
                 ['Urine albumin (urine ACR)', 'Early sign of strain or damage', '___ mg/g'],
                 ['Creatinine and eGFR', 'How well the kidney filters', 'eGFR ___'],
                 ['Weight, sugar and cholesterol', 'Diabetes, obesity and heart risk harm kidneys', '___'],
             ], ['42mm', None, '36mm'], small=True)
             + p('Kidney donors: KDIGO advises a check <b>every year for life</b> (Lentine et al., 2017). The same plan suits most adults with one kidney.', 'nh-small')
             + box('blue', 'What the numbers from a large study mean', ul([
                   'Among U.S. living donors, <b>about 31 in 10,000</b> had kidney failure within 15 years, versus <b>about 4 in 10,000</b> similar healthy people who did not donate (Muzaale et al., 2014).',
                   'The risk is higher than for non-donors but <b>small</b>; most donors never develop kidney failure.',
                   'Keeping a healthy weight and blood pressure, and not smoking, protect the kidney most.'])),
             'teal')
    s3 = sec(3, 'Kidney-safe habits',
             fig('habits', 'Kidney-safe habits with one kidney: check blood pressure, drink water through the day, eat less salt, keep a healthy weight, avoid pain relievers like mefenamic acid and ibuprofen, tell every doctor you have one kidney.',
                 '<b>Simple habits, every day.</b>')
             + two(box('green', 'Do', ul([
                       'Keep your blood pressure at the target your doctor sets.',
                       'Drink water through the day; more in hot weather and when working outdoors.',
                       'Eat less salt and fewer processed foods; keep a healthy weight; stay active.',
                       '<b>Tell every doctor, dentist and pharmacist</b> that you have one kidney.'])),
                   box('red', 'Avoid or ask first', ul([
                       '<b>Pain relievers like ibuprofen, mefenamic acid, naproxen and diclofenac</b> for more than a few days; paracetamol is usually safer.',
                       'High-protein powders, “detox” and herbal products: ask first.',
                       'Contrast dye scans: remind the doctor you have one kidney.',
                       'Smoking.']))),
             'green')
    s4 = sec(4, 'Sports, pregnancy and children',
             two(box('blue', 'Sports and work', ul([
                       'Most sports are fine. For hard-contact sports (boxing, martial arts, football tackles), discuss the risk and protective padding with your doctor.',
                       'Seat belt always; wear the lap belt low across the hips.',
                       'Heavy outdoor work: drink water regularly and rest in the shade.'])),
                 box('amber', 'Pregnancy', ul([
                       'Most women with one kidney have healthy pregnancies.',
                       'After donation, high blood pressure or preeclampsia in pregnancy was more common: <b>11% versus 5%</b> of pregnancies; preterm birth and low birth weight were not more common (Garg et al., 2015).',
                       'Tell your obstetrician early; check blood pressure and urine protein at every visit.'])))
             + box('teal', 'For parents of a child born with one kidney', ul([
                   'Most children grow and play normally.',
                   'Some have other urinary tract differences or later show high blood pressure or protein in the urine, so <b>regular checks</b> of blood pressure, urine and kidney function are advised (Westland et al., 2014).',
                   'Treat fevers with urinary symptoms promptly: bring the child to the doctor the same day.'])),
             'blue')
    s5 = sec(5, 'When to call your doctor',
             ul(['Blood pressure above your target on most readings for a week.',
                 'Foamy or bloody urine, swelling of the feet or face.',
                 'Pain in the side of your kidney, fever with burning urination, or much less urine.',
                 'A hard blow to the back or side (sports, fall, accident): go to the emergency room if there is blood in the urine or severe pain.'])
             + '<div class="nh-lines">' + f.line('Why I have one kidney: ___   Since (year): ___')
             + f.line('Year ___  BP ___  urine ACR ___  eGFR ___') + f.line('Year ___  BP ___  urine ACR ___  eGFR ___')
             + f.line('Year ___  BP ___  urine ACR ___  eGFR ___') + f.line('My doctor and clinic: ___') + '</div>',
             'red')
    s6 = sec(6, 'My card <em>in four languages</em>',
             lang4('I have one kidney. Please check my blood pressure, urine and kidney function every year. Avoid pain relievers like ibuprofen and mefenamic acid for me unless needed. Remind me before any contrast scan.',
                   'Isa lang ang aking kidney. Pakisuri ang aking blood pressure, ihi at kidney function taon-taon. Iwasan ang pain reliever tulad ng ibuprofen at mefenamic acid para sa akin maliban kung kailangan. Paalalahanan ako bago ang anumang scan na may contrast.',
                   'Usa ra ang akong kidney. Palihug susiha ang akong blood pressure, ihi ug kidney function matag tuig. Likayi ang pain reliever sama sa ibuprofen ug mefenamic acid para nako gawas kung kinahanglan. Pahinumdumi ko sa dili pa ang bisan unsang scan nga adunay contrast.',
                   'Metung ya mu ing kidney ku. Pakisuri yu ing blood pressure, imi at kidney function ku balang banwa. Iwasan ing pain reliever anti king ibuprofen at mefenamic acid para kanaku nung e kailangan. Paganaka ku bayu ing anumang scan a atin contrast.'),
             'teal')
    pages = [('What It Means', s1), ('The Yearly Check', s2), ('Habits; Sports, Pregnancy, Children', s3 + s4), ('When to Call; My Card', s5 + s6)]
    return m, pages, [refs_b.RB[k] for k in ('OK_LENTINE17', 'OK_MUZAALE14', 'OK_GARG15', 'OK_WESTLAND14')]


CT.C[SLUG] = dict(
    example=('A composite story: Kuya Jun, 38',
             '<p><i>A composite of several people, with details changed; not a real person.</i> Kuya Jun, 38, a jeepney dispatcher in Quezon City, gave a kidney to his younger sister six years ago.</p>'
             '<ul><li>He stopped follow-up after the first year because he felt well. A barangay health check found 152/96.</li>'
             '<li>His urine ACR was 45 mg/g and eGFR 68; he had gained 9 kg and was taking mefenamic acid most days for back pain.</li>'
             '<li>His doctor started an ARB, stopped the mefenamic acid, and he cut down on instant noodles and soft drinks.</li>'
             '<li>A year later his BP was 124/80, ACR 18 mg/g and eGFR steady at 70. He now books his check every December, with his sister.</li></ul>'),
    faq=[('Can I live normally with one kidney?', 'Yes. Most people with one healthy kidney live full lives. The yearly check is what keeps it that way.'),
         ('Do I need a special diet?', 'Not usually. Eat less salt, avoid very high protein supplements, and keep a healthy weight.'),
         ('Can I donate blood?', 'Ask your doctor; having one kidney by itself does not usually stop you.'),
         ('Will my child with one kidney need dialysis?', 'Most will not. Regular checks find the few who need treatment early.'),
         ('Can I take paracetamol?', 'Usually yes at normal doses. Avoid regular NSAIDs such as ibuprofen and mefenamic acid unless your doctor says so.')],
    clin=[('Evidence', [
            'KDIGO 2017 living donor guideline: lifelong annual BP, eGFR and albuminuria; counsel on healthy lifestyle.',
            'Muzaale 2014: 15-year ESKD 30.8 vs 3.9/10,000 (matched healthy nondonors); lifetime 90 vs 14/10,000 (326 in unscreened general population).',
            'Garg 2015: gestational hypertension/preeclampsia 11% vs 5% (OR 2.4); no difference in preterm or low birth weight.',
            'Westland 2014: solitary functioning kidney in children: risk from hyperfiltration and ipsilateral CAKUT; follow BP, proteinuria, function.']),
          ('Practical points', [
            'Add “single kidney” to the problem list; dose drugs by eGFR; minimize NSAIDs and nephrotoxins.',
            'Treat BP and albuminuria early (RAAS blockade when albuminuria is present).',
            'Contact sports: shared decision, no blanket ban.'])],
    links=[('downloads/rcm-kidney-donation-philippines', 'Kidney Donation in the Philippines'), ('downloads/rcm-high-blood-pressure-and-my-kidneys', 'High Blood Pressure and My Kidneys')],
    qr=('guides/organ-donation-philippines', 'Read the organ donation guide'),
    refs=[])
