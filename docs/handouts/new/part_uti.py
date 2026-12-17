"""Recurrent UTI: Prevention and Follow-Up (December 17, 2026; eleven new handouts, last single).

One builder for build_uti_handout.py, plus content.C and refs_b.RB entries.
Unpublished (data/handouts.json published:false) until Dr. Rivero signs off.

Scope: adults (mostly women; kidney patients included) with repeated bladder infections: what counts as
recurrent, confirming with a urine culture, habits that help, water, vaginal estrogen after menopause,
cranberry, methenamine, antibiotic prophylaxis, not treating bacteria without symptoms, kidney-specific
cautions (CKD dose changes, transplant, diabetes/SGLT2, stones, catheters), red flags, and an episode log.
Facts (checked December 17, 2026, PubMed):
- AUA/CUA/SUFU 2019 (Anger, J Urol 202:282-289, doi 10.1097/JU.0000000000000296; amended 2022): rUTI = >= 2 in
  6 months or >= 3 in 1 year, culture-documented; urine culture before each treatment; vaginal estrogen for peri/
  postmenopausal women; cranberry may be offered; antibiotic prophylaxis after counseling; omit surveillance
  cultures/treatment of asymptomatic bacteriuria.
- Hooton 2018 JAMA Intern Med (doi 10.1001/jamainternmed.2018.4204): +1.5 L water/day in premenopausal women
  drinking < 1.5 L: cystitis 1.7 vs 3.2 episodes/year.
- Cochrane 2023 cranberry (Williams, CD001321.pub7): RR 0.74 in women with recurrent UTI; no benefit shown in
  elderly institutionalized, pregnancy, neurogenic bladder.
- ALTAR (Harding, BMJ 2022;376:e068229, doi 10.1136/bmj-2021-068229): methenamine hippurate noninferior to daily
  antibiotic prophylaxis (1.38 vs 0.89 episodes/person-year). PH availability not verified: "ask".
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import Form, sec, box, ul, p, two, lang4, exists, steps, steps2  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'clinical_b'))
import content as CT  # noqa: E402
import refs_b  # noqa: E402
from refs import doi  # noqa: E402

SLUG = 'rcm-recurrent-uti-prevention'
ROOT = Path(__file__).resolve().parents[3]

R = {
 'UTI_AUA19': 'Anger, J., Lee, U., Ackerman, A. L., Chou, R., Chughtai, B., Clemens, J. Q., Hickling, D., Kapoor, A., Kenton, K. S., Kaufman, M. R., Rondanina, M. A., Stapleton, A., Stothers, L., &amp; Chai, T. C. (2019). Recurrent uncomplicated urinary tract infections in women: AUA/CUA/SUFU guideline. <em>The Journal of Urology</em>, <em>202</em>(2), 282–289. ' + doi('10.1097/JU.0000000000000296'),
 'UTI_HOOTON18': 'Hooton, T. M., Vecchio, M., Iroz, A., Tack, I., Dornic, Q., Seksek, I., &amp; Lotan, Y. (2018). Effect of increased daily water intake in premenopausal women with recurrent urinary tract infections: A randomized clinical trial. <em>JAMA Internal Medicine</em>, <em>178</em>(11), 1509–1515. ' + doi('10.1001/jamainternmed.2018.4204'),
 'UTI_COCHRANE23': 'Williams, G., Stothart, C. I., Hahn, D., Stephens, J. H., Craig, J. C., &amp; Hodson, E. M. (2023). Cranberries for preventing urinary tract infections. <em>Cochrane Database of Systematic Reviews</em>, <em>11</em>, CD001321. ' + doi('10.1002/14651858.CD001321.pub7'),
 'UTI_ALTAR22': 'Harding, C., Mossop, H., Homer, T., Chadwick, T., King, W., Carnell, S., Lecouturier, J., Abouhajar, A., Vale, L., Watson, G., Forbes, R., Currer, S., Pickard, R., Eardley, I., Pearce, I., Thiruchelvam, N., Guerrero, K., Walton, K., Hussain, Z., … Ali, A. (2022). Alternative to prophylactic antibiotics for the treatment of recurrent urinary tract infections in women: Multicentre, open label, randomised, non-inferiority trial. <em>BMJ</em>, <em>376</em>, e068229. ' + doi('10.1136/bmj-2021-068229'),
 'UTI_MERIT24': 'Hayward, G., Mort, S., Hay, A. D., Moore, M., Thomas, N. P. B., Cook, J., Robinson, J., Williams, N., Maeder, N., Edeson, R., Franssen, M., Grabey, J., Glogowska, M., Yang, Y., Allen, J., &amp; Butler, C. C. (2024). d-Mannose for prevention of recurrent urinary tract infection among women: A randomized clinical trial. <em>JAMA Internal Medicine</em>, <em>184</em>(6), 619–628. ' + doi('10.1001/jamainternmed.2024.0264'),
 'UTI_IDSA19': 'Nicolle, L. E., Gupta, K., Bradley, S. F., Colgan, R., DeMuri, G. P., Drekonja, D., Eckert, L. O., Geerlings, S. E., Köves, B., Hooton, T. M., Juthani-Mehta, M., Knight, S. L., Saint, S., Schaeffer, A. J., Trautner, B., Wullt, B., &amp; Siemieniuk, R. (2019). Clinical practice guideline for the management of asymptomatic bacteriuria: 2019 update by the Infectious Diseases Society of America. <em>Clinical Infectious Diseases</em>, <em>68</em>(10), e83–e110. ' + doi('10.1093/cid/ciy1121'),
}
refs_b.RB.update(R)


def fig(name, alt, cap, w=164):
    if not (ROOT / 'images' / 'handouts' / 'print' / ('%s-%s.jpg' % (SLUG, name))).is_file():
        return ''
    return ('<figure class="nh-figblk" style="margin:1.5mm 0 2mm"><img src="../images/handouts/print/%s-%s.jpg" alt="%s" '
            'style="display:block;width:%dmm;height:auto;margin:0 auto;border-radius:2mm">'
            '<figcaption class="nh-small" style="margin:1mm 2mm 0">%s</figcaption></figure>' % (SLUG, name, alt, w, cap))



def tbl(head, rows, widths=None):
    w = widths or [None] * len(head)
    th = ''.join('<th%s>%s</th>' % (' style="width:%s"' % x if x else '', h) for h, x in zip(head, w))
    body = ''.join('<tr%s>%s</tr>' % (' class="alt"' if k % 2 else '',
                                      ''.join(('<td class="lbl">%s</td>' if j == 0 else '<td>%s</td>') % c for j, c in enumerate(r)))
                   for k, r in enumerate(rows))
    return '<table class="nh-tbl">%s%s</table>' % ('<tr>%s</tr>' % th, body)


def builder():
    f = Form('uti')
    m = dict(slug=SLUG,
             title='Recurrent UTI: Prevention and Follow-Up',
             doc_title='Recurrent UTI',
             subject='A plain-language guide for Filipino adults with repeated urinary tract infections, including people with kidney disease, diabetes or a kidney transplant: what counts as recurrent, why a urine culture matters, daily habits and water, vaginal estrogen after menopause, cranberry, methenamine and preventive antibiotics, why bacteria without symptoms are not treated, warning signs, and an episode log.',
             keywords='recurrent UTI, urinary tract infection, cystitis, urine culture, cranberry, vaginal estrogen, methenamine, antibiotic prophylaxis, asymptomatic bacteriuria, Philippines',
             guide='guides/recurrent-uti-ckd',
             more_guides=[('guides/preventing-uti', 'Preventing UTI (guide)'),
                          ('guides/anuric-native-kidney-uti-stones-cysts', 'UTI, stones and cysts when you no longer pass urine (guide)'),
                          ('downloads/rcm-blood-in-my-urine', 'Why Is There Blood in My Urine? (handout)')],
             tools=[],
             reviewed='December 17, 2026', reviewed_iso='2026-12-17',
             tag='Patient guide · Kidney conditions', tag_color='blue', emoji='🚰',
             hero_title='Recurrent UTI:<br><em>Prevention and Follow-Up</em>',
             hero_sub='Getting a bladder infection again and again is common and fixable. The goal is fewer infections and fewer antibiotics.<br><em>A urine culture each time points to the right medicine.</em>',
             stats=[('2 in 6 months', 'or 3 in a year: what doctors call recurrent UTI'),
                    ('1.7 vs 3.2', 'infections a year in women who drank 1.5 liters more water versus their usual (Hooton 2018)'),
                    ('1 culture', 'before each antibiotic, so the next one is the right one')])
    m['more_guides'] = [x for x in m['more_guides'] if exists(x[0])]

    s1 = sec(1, 'What counts as recurrent UTI',
             fig('overview', 'A woman with a calendar marking three bladder infections in a year; a urine culture cup and a water bottle beside her.',
                 '<b>Count them, culture them.</b> A pattern needs a plan, not another random antibiotic.')
             + p('A urinary tract infection (UTI) is called <b>recurrent</b> when it comes back <b>2 or more times in 6 months</b>, or <b>3 or more times in 1 year</b>. '
                 'Each episode should ideally be confirmed by a urine culture, because burning and frequent urination can also come from vaginal irritation, '
                 'stones or an overactive bladder. Recurrent UTI is very common, especially in women, and it is usually not a sign of a hidden disease. '
                 'It is a pattern, and patterns can be broken.')
             + box('teal', 'Bladder or kidney?', ul([
                       '<b>Bladder infection (cystitis)</b>: burning, a frequent and urgent need to urinate, lower belly pain, cloudy or bloody urine. No fever.',
                       '<b>Kidney infection (pyelonephritis)</b>: <b>fever, chills, side or back pain, nausea or vomiting</b>. This is more serious and needs a doctor the same day.',
                       'Older adults may show only <b>confusion, weakness or falls</b>.'])),
             divider=False)
    s2 = sec(2, 'Why it keeps coming back',
             fig('why', 'Simple drawing of the female urinary tract: bacteria from the bowel moving up a short urethra into the bladder, sticking to the bladder wall, and hiding inside wall cells.',
                 '<b>Short path, sticky bacteria.</b> Most UTIs start with bowel bacteria climbing a short urethra.')
             + p('Most infections are caused by <b>E. coli</b>, a bacterium that lives harmlessly in the bowel. It reaches the skin around the urethra, climbs into the bladder and '
                 'sticks to the bladder lining with tiny hair-like hooks. Some bacteria slip <b>inside</b> the lining cells and rest there, out of reach of antibiotics, '
                 'and can start a new infection weeks later. Normally, emptying the bladder fully and often washes bacteria out before they can settle. '
                 'Anything that breaks this flushing or weakens the lining tips the balance toward infection.')
             + tbl(['What raises the risk', 'Why it matters'], [
                   ['Sex and spermicides', 'Sex pushes bacteria toward the bladder; spermicides kill the protective vaginal bacteria (lactobacilli).'],
                   ['Menopause', 'Less estrogen means fewer lactobacilli and a thinner lining, so E. coli settles more easily.'],
                   ['Drinking little water, holding urine', 'Less flushing gives bacteria time to multiply.'],
                   ['Diabetes', 'Sugar in the urine feeds bacteria; high blood sugar weakens white cells.'],
                   ['A bladder that does not empty', 'Leftover urine (enlarged prostate, nerve damage, prolapse) is a pool for bacteria.'],
                   ['Kidney stones', 'Bacteria hide inside stones where antibiotics cannot reach.'],
                   ['Catheters', 'Bacteria form a slimy film (biofilm) on the tube within days.'],
                   ['Kidney transplant medicines', 'They lower the body&rsquo;s defenses on purpose, to protect the new kidney.']],
                   ['38%', '62%']),
             'blue')
    s3 = sec(3, 'Get the right test every time',
             fig('culture', 'Four simple steps for a clean-catch midstream urine sample: wash hands, clean front to back, pass the first part into the toilet, collect the middle part in a sterile cup.',
                 '<b>The middle of the stream.</b> A clean sample gives a culture you can trust.')
             + steps2([
                   'Wash your hands with soap and water.',
                   'Women: spread the labia and clean front to back once with a clean wet cloth. Men: pull back the foreskin and clean the tip.',
                   'Pass the <b>first part</b> of the urine into the toilet.',
                   'Catch the <b>middle part</b> in the sterile cup without touching the inside. Close it right away.',
                   'Bring it to the lab within <b>1 hour</b>, or keep it in the refrigerator for up to 24 hours.',
                   'Give the sample <b>before</b> the first antibiotic dose. Once antibiotics start, the culture may grow nothing.'], 'teal')
             + box('blue', 'Not every burning is a UTI', ul([
                       'Vaginal yeast or other vaginal infections.',
                       'Sexually transmitted infections (chlamydia, gonorrhea).',
                       'Dryness and thinning after menopause.',
                       'A kidney stone passing, or bladder irritation from too little water.']))
             + p('A <b>urine culture</b> grows the bacteria and tests which antibiotics still work against them (the &ldquo;sensitivity&rdquo;). '
                 'A urinalysis or dipstick only suggests infection. Keep every culture result in one folder: after two or three episodes, '
                 'your doctor can see which bacteria you get and which medicines no longer work for you.'),
             'amber')
    s4 = sec(4, 'When the burning starts: what to do',
             fig('plan', 'A simple action plan: burning starts, collect a urine sample, call the doctor, start the agreed antibiotic, check for fever or back pain, and feel better within 48 hours.',
                 '<b>Have the plan before you need it.</b> Agree on each step with your doctor in advance.')
             + steps([
                   '<b>Collect a clean-catch sample</b> first, even before you see a doctor, and keep it in the refrigerator.',
                   '<b>Call or message your doctor.</b> Some patients are given a written self-start plan: a culture, then a set antibiotic course.',
                   '<b>Drink water</b> as allowed. Paracetamol can ease pain. Phenazopyridine turns urine orange; it masks symptoms but does not treat infection.',
                   '<b>Take the full course</b> at the dose for your kidney function, even if you feel better on day 2.',
                   '<b>Expect improvement within 48 hours.</b> If not, or if fever, chills or back pain appear, go back the same day: the bacteria may be resistant or the kidney may be involved.',
                   '<b>Write it in your log</b>: date, culture result, antibiotic and whether it worked.'], 'green')
             + box('red', 'Do not', ul([
                   'Take leftover antibiotics, or antibiotics bought without a prescription.',
                   'Use the same antibiotic again if the culture showed resistance.',
                   'Stop early because the burning is gone.']))
             + box('amber', 'Bacteria without symptoms: usually leave them', ul([
                   'Many people (older adults, people with diabetes or catheters) have bacteria in the urine <b>without symptoms</b>. This is called asymptomatic bacteriuria.',
                   'Treating it does not prevent infections. It breeds resistant bacteria and causes side effects such as diarrhea.',
                   'Exceptions your doctor decides: <b>pregnancy</b>, before some urology procedures, and the first weeks after a <b>kidney transplant</b>.',
                   'Cloudy or smelly urine alone is not a UTI.'])),
             'green')
    s5 = sec(5, 'What helps prevent it',
             fig('prevent', 'Prevention steps: water bottle, urinating after sex, vaginal estrogen cream after menopause, cranberry, and a doctor discussing preventive medicine.',
                 '<b>Habits first, then medicines.</b> Most people need a mix.')
             + two(box('green', 'Daily habits', ul([
                       '<b>Water</b>: in a trial of women who drank little, adding about 1.5 liters a day cut bladder infections from 3.2 to 1.7 a year. Ask first if you have heart failure or a fluid limit.',
                       'Urinate when you feel the urge; do not hold it for hours, even at work or while traveling.',
                       'Urinate soon after sex; avoid spermicides and spermicide-coated condoms.',
                       'Wipe front to back. Treat constipation.',
                       'Keep blood sugar on target if you have diabetes.'])),
                   box('blue', 'Options to ask your doctor about', ul([
                       '<b>Vaginal estrogen</b> cream after menopause: strong evidence; very little enters the blood.',
                       '<b>Cranberry</b> products: about a quarter fewer infections in women with recurrent UTI; less helpful in nursing-home residents, pregnancy or a bladder that does not empty.',
                       '<b>Methenamine hippurate</b>: a non-antibiotic that worked about as well as daily antibiotics in one trial; ask if it is available to you.',
                       '<b>Preventive antibiotics</b>: a low dose daily or after sex, for a set time (often 6 to 12 months), or a self-start course with a culture.']))),
             'green')
    s6 = sec(6, 'Men, pregnancy, catheters and transplant',
             fig('special', 'Four tiles: an older Filipino man, a pregnant woman, a urinary catheter bag, and a person with a kidney transplant holding medicines.',
                 '<b>Not one size fits all.</b> These groups need a different plan.')
             + two(box('teal', 'Men', ul([
                       'A UTI in a man is never &ldquo;simple&rdquo;. The prostate may be involved.',
                       'Treatment usually lasts longer (often 7 days or more), and a culture is a must.',
                       'Repeated infections need a check for an enlarged prostate, a bladder that does not empty, or stones.'])),
                 box('amber', 'Pregnancy', ul([
                       'A urine culture is checked early in pregnancy, even without symptoms; bacteria found then <b>are</b> treated.',
                       'Untreated bladder bacteria can climb to the kidneys and raise the risk of early labor.',
                       'Some antibiotics are avoided in pregnancy: never self-treat.'])))
             + two(box('blue', 'Catheters', ul([
                       'Every day a catheter stays in raises the chance of infection. Ask daily if it is still needed.',
                       'Keep the bag below the bladder and off the floor; empty it before it is full.',
                       'Bacteria in the urine of a catheter user are expected. Treat only symptoms: fever, back pain, confusion.'])),
                   box('red', 'Kidney transplant', ul([
                       'Fever or burning means calling your transplant team <b>the same day</b>.',
                       'A kidney infection can harm the new kidney and change tacrolimus levels.',
                       'Many units give a preventive antibiotic (often co-trimoxazole) for the first months.'])))
             + p('<b>Dialysis with little or no urine</b>: infection can hide in the bladder or in kidney cysts. Tell your team about fever, pelvic pain or a foul discharge from the urethra.'),
             'teal')
    s7 = sec(7, 'If you have kidney disease',
             two(box('teal', 'Medicine cautions', ul([
                       'Many antibiotics need <b>dose changes</b> when eGFR is low. Show your latest eGFR to every doctor and pharmacist.',
                       '<b>Nitrofurantoin</b> works poorly and causes more side effects when kidney function is low; it is often avoided in advanced CKD.',
                       'Some antibiotics raise potassium (co-trimoxazole) or interact with transplant and heart medicines.',
                       '<b>SGLT2 inhibitors</b> (dapagliflozin, empagliflozin) slightly raise genital yeast infections; keep the area clean and report symptoms. Do not stop them on your own.'])),
                   box('blue', 'Protect your kidneys', ul([
                       'A kidney infection with fever and dehydration can cause a sudden drop in kidney function. Drink, and get treated early.',
                       'During a fever with vomiting, ask about pausing metformin, diuretics, ACE inhibitors or ARBs (your sick-day plan).',
                       'Avoid NSAIDs (ibuprofen, mefenamic acid) for UTI pain; use paracetamol.']))),
             'teal')
    s8 = sec(8, 'Myths and facts',
             tbl(['Myth', 'Fact'], [
                 ['&ldquo;Cloudy or smelly urine means infection.&rdquo;', 'Not by itself. Without burning, fever or pain, it is usually concentrated urine or diet.'],
                 ['&ldquo;Buko juice flushes out a UTI.&rdquo;', 'It does not treat infection, and it is high in potassium if your kidneys are weak. Plain water is better.'],
                 ['&ldquo;D-mannose prevents UTI.&rdquo;', 'In a large 2024 trial in women with recurrent UTI, D-mannose did no better than a dummy powder.'],
                 ['&ldquo;Cranberry juice cures a UTI.&rdquo;', 'No. Cranberry may help prevent some infections; an active infection needs proper treatment.'],
                 ['&ldquo;A UTI is a sexually transmitted infection.&rdquo;', 'No. Sex can push bacteria toward the bladder, but your partner does not need treatment.'],
                 ['&ldquo;Tight underwear or bathing habits cause it.&rdquo;', 'There is little evidence for this. Water, emptying the bladder and the measures above matter more.']],
                 ['42%', '58%'])
             + box('red', 'Go to the emergency room if', ul([
                   '<b>Fever with chills</b>, side or back pain, or vomiting so you cannot keep medicines down.',
                   'Confusion, fast breathing, or feeling faint.',
                   'You cannot pass urine, or pass clots.',
                   'You are pregnant or have a transplant and feel unwell.'])),
             'red')
    s9 = sec(9, 'My UTI log',
             '<div class="nh-lines">' + f.line('Date ___  Symptoms ___  Culture: bacteria ___  Antibiotic ___  Worked? ___')
             + f.line('Date ___  Symptoms ___  Culture: bacteria ___  Antibiotic ___  Worked? ___')
             + f.line('Date ___  Symptoms ___  Culture: bacteria ___  Antibiotic ___  Worked? ___')
             + f.line('Date ___  Symptoms ___  Culture: bacteria ___  Antibiotic ___  Worked? ___')
             + f.line('Antibiotics that did NOT work for me: ___')
             + f.line('My latest eGFR: ___  Date: ___')
             + f.line('My prevention plan: ___') + f.line('My water goal: ___ liters a day (if allowed)') + '</div>'
             + lang4('I get repeated urinary infections. Please collect a urine culture before giving me antibiotics. My eGFR is ___, so the dose may need adjusting.',
                     'Paulit-ulit akong nagkakaroon ng UTI. Pakikuha po muna ng urine culture bago ako bigyan ng antibiotic. Ang eGFR ko ay ___, kaya baka kailangang i-adjust ang dose.',
                     'Balik-balik ko magka-UTI. Palihug kuhaa una ang urine culture sa dili pa ko hatagan og antibiotic. Ang akong eGFR kay ___, busa basin kinahanglan i-adjust ang dose.',
                     'Malimit ku magkaroon UTI. Pakikuwa yu pa mu ing urine culture bayu yu ku bigyan antibiotic. Ing eGFR ku ___, nung kanita malyaring kailangan i-adjust ing dose.'),
             'teal')
    s10 = sec(10, 'Questions to ask your doctor',
              ul(['Do my infections meet the definition of recurrent UTI?',
                  'Which bacteria grew in my cultures, and which antibiotics still work?',
                  'Do I need an ultrasound, or to see a urologist?',
                  'Is vaginal estrogen right for me?',
                  'Should I try cranberry, methenamine or a preventive antibiotic, and for how long?',
                  'Can I have a written self-start plan for the next episode?',
                  'What antibiotic doses are safe for my kidney function?']),
              'blue')
    pages = [('What Counts as Recurrent UTI', s1), ('Why It Keeps Coming Back', s2), ('The Right Test Every Time', s3),
             ('When the Burning Starts', s4), ('What Helps Prevent It', s5), ('Men, Pregnancy, Catheters, Transplant', s6),
             ('If You Have Kidney Disease', s7), ('Myths and Warning Signs', s8), ('My UTI Log and Questions', s9 + s10)]
    return m, pages, [refs_b.RB[k] for k in ('UTI_AUA19', 'UTI_HOOTON18', 'UTI_COCHRANE23', 'UTI_ALTAR22', 'UTI_MERIT24', 'UTI_IDSA19', 'KDIGO24')]


CT.C[SLUG] = dict(
    example=('A composite story: Tita Gloria, 63',
             '<p><i>A composite of several patients, with details changed; not a real person.</i> Tita Gloria, 63, a retired teacher in Davao with diabetes and CKD stage 3b (eGFR 38), had four bladder infections in a year, each treated with whatever antibiotic was on hand.</p>'
             '<ul><li>Her next episode was cultured first: E. coli resistant to two antibiotics she had used.</li>'
             '<li>Her plan: vaginal estrogen cream twice a week, a water bottle she finishes by 3 PM, better sugar control, and a culture before every antibiotic.</li>'
             '<li>Her nephrologist chose doses for her eGFR. She had one infection the following year.</li></ul>'),
    faq=[('Can I use the antibiotics left over from last time?', 'No. They may be the wrong drug for these bacteria, the wrong dose for your kidneys, or too few tablets for a full course. Leftovers breed resistant bacteria.'),
         ('How soon should I feel better?', 'Most people improve within 48 hours. If you do not, or a fever starts, go back the same day: the culture may show the bacteria are resistant.'),
         ('Do I need to see a urologist?', 'Usually only if you are a man, you have blood in the urine between infections, stones, a bladder that does not empty, or infections that keep coming despite prevention.'),
         ('Is vaginal estrogen safe?', 'It is a low dose applied locally, and little reaches the blood. Ask your doctor if you have had breast or uterine cancer.'),
         ('Does my partner need treatment?', 'No. A UTI is not a sexually transmitted infection. Urinating after sex is the step that helps.')],
    clin=[('Evidence', [
            'AUA/CUA/SUFU 2019 (amended 2022): rUTI ≥ 2/6 months or ≥ 3/12 months; culture before each treatment; vaginal estrogen in peri/postmenopausal women; cranberry may be offered; prophylaxis after counseling; do not screen/treat asymptomatic bacteriuria.',
            'Hooton 2018: +1.5 L/day water in low-intake premenopausal women: 1.7 vs 3.2 episodes/year.',
            'Cochrane 2023 cranberry: RR 0.74 in women with rUTI. ALTAR 2022: methenamine noninferior to daily antibiotics.',
            'MERIT 2024 (Hayward, JAMA Intern Med): D-mannose 2 g/day did not reduce medically attended UTI (51.0% vs 55.7%). IDSA 2019: screen/treat ASB only in pregnancy and before mucosa-breaching urologic procedures; not in renal transplant recipients beyond 1 month.']),
          ('Practical points', [
            'Renally dose antibiotics; avoid nitrofurantoin at low eGFR; check interactions with tacrolimus in transplant.',
            'Men, upper-tract infections, hematuria or stones: imaging ± urology.',
            'Anuric dialysis patients: pyocystis and cyst infection can present without urinary symptoms.'])],
    links=[('guides/recurrent-uti-ckd', 'Recurrent UTI and kidney disease guide'), ('guides/preventing-uti', 'Preventing UTI guide')],
    qr=('guides/recurrent-uti-ckd', 'Read the full recurrent UTI guide'),
    refs=[])
