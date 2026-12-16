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
from common import Form, sec, box, ul, p, two, lang4, exists  # noqa: E402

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
}
refs_b.RB.update(R)


def fig(name, alt, cap, w=164):
    if not (ROOT / 'images' / 'handouts' / 'print' / ('%s-%s.jpg' % (SLUG, name))).is_file():
        return ''
    return ('<figure class="nh-figblk" style="margin:1.5mm 0 2mm"><img src="../images/handouts/print/%s-%s.jpg" alt="%s" '
            'style="display:block;width:%dmm;height:auto;margin:0 auto;border-radius:2mm">'
            '<figcaption class="nh-small" style="margin:1mm 2mm 0">%s</figcaption></figure>' % (SLUG, name, alt, w, cap))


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
             + two(box('teal', 'The basics', ul([
                       '<b>Recurrent UTI</b>: 2 or more infections in 6 months, or 3 or more in 1 year, ideally each confirmed by a urine culture.',
                       'Bladder infection (cystitis): burning, frequent urge, lower belly pain, cloudy or bloody urine.',
                       'Kidney infection (pyelonephritis): <b>fever, chills, side or back pain, vomiting</b>. This is more serious.',
                       'Most are from bowel bacteria (E. coli) that move up the urethra.'])),
                   box('blue', 'Why it keeps coming back', ul([
                       'Sex, spermicides, low water intake, holding urine.',
                       'After menopause: thinner vaginal tissue and fewer protective bacteria.',
                       'Diabetes, kidney stones, an enlarged prostate, a bladder that does not empty, a catheter.',
                       'Kidney transplant medicines lower defenses.']))),
             divider=False)
    s2 = sec(2, 'Get the right test every time',
             ul(['Give a <b>clean-catch midstream urine</b> sample for <b>culture</b> before starting antibiotics, each time if you can.',
                 'Keep the culture results: they show which antibiotics work for <b>your</b> bacteria.',
                 'Do not take leftover or over-the-counter antibiotics; they breed resistant bacteria.',
                 'If you have repeated infections with blood in the urine, stones, or a man with UTI, your doctor may order an ultrasound or refer you to a urologist.'])
             + box('amber', 'Bacteria without symptoms: usually leave them', ul([
                   'Many people (older adults, people with diabetes or catheters) have bacteria in the urine <b>without symptoms</b>.',
                   'Treating these does not prevent infections and causes resistance and side effects.',
                   'Exceptions your doctor decides: <b>pregnancy</b>, before some urology procedures, and the first months after a <b>kidney transplant</b>.',
                   'Cloudy or smelly urine alone is not a UTI.'])),
             'amber')
    s3 = sec(3, 'What helps prevent it',
             fig('prevent', 'Prevention steps: water bottle, urinating after sex, vaginal estrogen cream after menopause, cranberry, and a doctor discussing preventive medicine.',
                 '<b>Habits first, then medicines.</b> Most people need a mix.')
             + two(box('green', 'Daily habits', ul([
                       '<b>Water</b>: if you drink little, adding about 1.5 liters a day cut infections nearly in half in one trial. Ask first if you have heart failure or a fluid limit.',
                       'Urinate when you feel the urge; do not hold it for hours.',
                       'Urinate soon after sex; avoid spermicides.',
                       'Wipe front to back. Treat constipation.',
                       'Keep blood sugar on target if you have diabetes.'])),
                   box('blue', 'Options to ask your doctor about', ul([
                       '<b>Vaginal estrogen</b> cream after menopause: strong evidence, very little enters the blood.',
                       '<b>Cranberry</b> products: modest benefit for women with recurrent UTI; less helpful in nursing-home residents, pregnancy or a bladder that does not empty.',
                       '<b>Methenamine hippurate</b>: a non-antibiotic that worked about as well as daily antibiotics in one trial; ask if it is available.',
                       '<b>Preventive antibiotics</b>: a low dose daily or after sex, for a set time; or a self-start course with a culture.']))),
             'green')
    s4 = sec(4, 'If you have kidney disease',
             two(box('teal', 'Cautions', ul([
                       'Many antibiotics need <b>dose changes</b> when eGFR is low; nitrofurantoin is often avoided in advanced CKD.',
                       '<b>Kidney transplant</b>: fever or burning means calling your transplant team the same day.',
                       '<b>SGLT2 inhibitors</b> (dapagliflozin, empagliflozin) slightly raise genital yeast infections; keep the area clean and report symptoms. Do not stop on your own.',
                       '<b>Dialysis with little urine</b>: infection can hide in the bladder or cysts; tell your team about fever or pelvic pain.'])),
                   box('red', 'Go to the emergency room if', ul([
                       '<b>Fever with chills</b>, side or back pain, or vomiting.',
                       'Confusion, fast breathing, or feeling faint.',
                       'You cannot pass urine, or pass clots.',
                       'You are pregnant or have a transplant and feel unwell.']))),
             'teal')
    s5 = sec(5, 'My UTI log',
             '<div class="nh-lines">' + f.line('Date ___  Symptoms ___  Culture: bacteria ___  Antibiotic ___')
             + f.line('Date ___  Symptoms ___  Culture: bacteria ___  Antibiotic ___')
             + f.line('Date ___  Symptoms ___  Culture: bacteria ___  Antibiotic ___')
             + f.line('Antibiotics that did NOT work for me: ___')
             + f.line('My prevention plan: ___') + f.line('My water goal: ___ liters a day (if allowed)') + '</div>'
             + lang4('I get repeated urinary infections. Please collect a urine culture before giving me antibiotics. My eGFR is ___, so the dose may need adjusting.',
                     'Paulit-ulit akong nagkakaroon ng UTI. Pakikuha po muna ng urine culture bago ako bigyan ng antibiotic. Ang eGFR ko ay ___, kaya baka kailangang i-adjust ang dose.',
                     'Balik-balik ko magka-UTI. Palihug kuhaa una ang urine culture sa dili pa ko hatagan og antibiotic. Ang akong eGFR kay ___, busa basin kinahanglan i-adjust ang dose.',
                     'Malimit ku magkaroon UTI. Pakikuwa yu pa mu ing urine culture bayu yu ku bigyan antibiotic. Ing eGFR ku ___, nung kanita malyaring kailangan i-adjust ing dose.'),
             'teal')
    pages = [('What Counts as Recurrent UTI', s1), ('The Right Test Every Time', s2), ('What Helps Prevent It', s3), ('If You Have Kidney Disease', s4), ('My UTI Log', s5)]
    return m, pages, [refs_b.RB[k] for k in ('UTI_AUA19', 'UTI_HOOTON18', 'UTI_COCHRANE23', 'UTI_ALTAR22', 'KDIGO24')]


CT.C[SLUG] = dict(
    example=('A composite story: Tita Gloria, 63',
             '<p><i>A composite of several patients, with details changed; not a real person.</i> Tita Gloria, 63, a retired teacher in Davao with diabetes and CKD stage 3b (eGFR 38), had four bladder infections in a year, each treated with whatever antibiotic was on hand.</p>'
             '<ul><li>Her next episode was cultured first: E. coli resistant to two antibiotics she had used.</li>'
             '<li>Her plan: vaginal estrogen cream twice a week, a water bottle she finishes by 3 PM, better sugar control, and a culture before every antibiotic.</li>'
             '<li>Her nephrologist chose doses for her eGFR. She had one infection the following year.</li></ul>'),
    faq=[('Is buko juice good for UTI?', 'It does not treat infection, and it is high in potassium if your kidneys are weak. Plain water is better.'),
         ('Can my husband give it to me?', 'UTI is not a sexually transmitted infection, but sex can push bacteria toward the bladder. Urinate after sex.'),
         ('Will cranberry juice cure my UTI?', 'No. Cranberry may help prevent some infections; an active infection needs proper treatment.'),
         ('Why does my doctor not treat bacteria in my urine?', 'Without symptoms, treatment usually does more harm than good, except in pregnancy, some procedures and early after transplant.'),
         ('Is vaginal estrogen safe?', 'It is a low dose applied locally; little reaches the blood. Ask your doctor if you have a history of breast or uterine cancer.')],
    clin=[('Evidence', [
            'AUA/CUA/SUFU 2019 (amended 2022): rUTI ≥ 2/6 months or ≥ 3/12 months; culture before each treatment; vaginal estrogen in peri/postmenopausal women; cranberry may be offered; prophylaxis after counseling; do not screen/treat asymptomatic bacteriuria.',
            'Hooton 2018: +1.5 L/day water in low-intake premenopausal women: 1.7 vs 3.2 episodes/year.',
            'Cochrane 2023 cranberry: RR 0.74 in women with rUTI. ALTAR 2022: methenamine noninferior to daily antibiotics.']),
          ('Practical points', [
            'Renally dose antibiotics; avoid nitrofurantoin at low eGFR; check interactions with tacrolimus in transplant.',
            'Men, upper-tract infections, hematuria or stones: imaging ± urology.',
            'Anuric dialysis patients: pyocystis and cyst infection can present without urinary symptoms.'])],
    links=[('guides/recurrent-uti-ckd', 'Recurrent UTI and kidney disease guide'), ('guides/preventing-uti', 'Preventing UTI guide')],
    qr=('guides/recurrent-uti-ckd', 'Read the full recurrent UTI guide'),
    refs=[])
