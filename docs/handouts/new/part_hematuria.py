"""Why Is There Blood in My Urine? (December 17, 2026; eleven new handouts, pair 5).

One builder for build_hematuria_handout.py, plus content.C and refs_b.RB entries.
Unpublished (data/handouts.json published:false) until Dr. Rivero signs off.

Scope: adults told they have blood in the urine (seen or found on a test): red urine that is not blood,
visible vs microscopic blood, kidney (glomerular) vs urinary-tract causes, how it is checked (repeat urinalysis,
urine protein, creatinine, imaging, cystoscopy by risk), red flags, and a results log. Links the site guide
guides/hematuria-blood-in-urine and the PKD handout.
Facts (checked December 17, 2026, PubMed):
- AUA/SUFU 2020 (Barocas, J Urol 204:778-786, doi 10.1097/JU.0000000000001297): microhematuria = >= 3 RBC/hpf on
  microscopy of a single specimen; dipstick alone does not define it; risk-stratified cystoscopy/upper-tract imaging;
  repeat urinalysis after a gynecologic or benign cause resolves.
- AUA/SUFU 2025 amendment (Barocas, J Urol 213:547-557, doi 10.1097/JU.0000000000004490): revised risk strata
  (specific cut-offs not quoted in the handout).
- Glomerular signs (dysmorphic RBC, RBC casts, proteinuria, rising creatinine): KDIGO 2024 CKD / site guide.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import Form, sec, box, ul, p, two, lang4, exists, steps  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'clinical_b'))
import content as CT  # noqa: E402
import refs_b  # noqa: E402
from refs import doi  # noqa: E402

SLUG = 'rcm-blood-in-my-urine'
ROOT = Path(__file__).resolve().parents[3]

R = {
 'HEM_AUA20': 'Barocas, D. A., Boorjian, S. A., Alvarez, R. D., Downs, T. M., Gross, C. P., Hamilton, B. D., Kobashi, K. C., Lipman, R. R., Lotan, Y., Ng, C. K., Nielsen, M. E., Peterson, A. C., Raman, J. D., Smith-Bindman, R., &amp; Souter, L. H. (2020). Microhematuria: AUA/SUFU guideline. <em>The Journal of Urology</em>, <em>204</em>(4), 778–786. ' + doi('10.1097/JU.0000000000001297'),
 'HEM_AUA25': 'Barocas, D. A., Lotan, Y., Matulewicz, R. S., Raman, J. D., Westerman, M. E., Kirkby, E., Pak, L. J., &amp; Souter, L. (2025). Updates to microhematuria: AUA/SUFU guideline (2025). <em>The Journal of Urology</em>, <em>213</em>(5), 547–557. ' + doi('10.1097/JU.0000000000004490'),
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
    f = Form('hem')
    m = dict(slug=SLUG,
             title='Why Is There Blood in My Urine?',
             doc_title='Blood in My Urine',
             subject='A plain-language guide for Filipino adults told they have blood in the urine: red urine that is not blood, visible and microscopic blood, kidney versus bladder causes, the tests your doctor may order and why, warning signs that need the emergency room, and a log for your results.',
             keywords='blood in urine, hematuria, microhematuria, red urine, cystoscopy, IgA nephropathy, glomerulonephritis, kidney stones, Philippines',
             guide='guides/hematuria-blood-in-urine',
             more_guides=[('downloads/rcm-living-with-pkd', 'Living With PKD (handout)'),
                          ('downloads/rcm-financial-help-kidney-care', 'Financial Help for Kidney Care (handout)'),
                          ('downloads/rcm-kidney-biopsy-guide', 'My Kidney Biopsy (handout)'),
                          ('downloads/rcm-recurrent-uti-prevention', 'Recurrent UTI (handout)')],
             tools=[],
             reviewed='December 17, 2026', reviewed_iso='2026-12-17',
             tag='Patient guide · Kidney conditions', tag_color='blue', emoji='🩸',
             hero_title='Why Is There<br><em>Blood in My Urine?</em>',
             hero_sub='Blood in the urine is a sign, not a diagnosis. Most causes are not serious, but some are, so it always deserves a check.<br><em>Seeing it once is enough reason to see a doctor.</em>',
             stats=[('3 or more', 'red blood cells per high-power field under the microscope counts as microscopic blood'),
                    ('1 test', 'is not enough: a dipstick alone can be wrong, so a microscope check confirms it'),
                    ('2 places', 'it can come from: the kidney filters, or the tubes and bladder below them')])
    m['more_guides'] = [x for x in m['more_guides'] if exists(x[0])]

    s1 = sec(1, 'Is it really blood?',
             fig('overview', 'Two glasses of urine: one red from blood, one red from red dragon fruit or a medicine; below, a dipstick and a microscope.',
                 '<b>Red is not always blood.</b> A microscope check tells the difference.')
             + two(box('amber', 'Red urine that is NOT blood', ul([
                       '<b>Food</b>: red dragon fruit, beets.',
                       '<b>Medicines</b>: rifampicin (TB medicine, orange-red), phenazopyridine.',
                       '<b>Muscle breakdown</b> (myoglobin) after very hard exercise, crush injury or heat stroke: the dipstick says “blood” but the microscope shows few red cells. This needs a doctor the same day.',
                       'In women, menstrual blood can mix in: repeat the test after the period.'])),
                   box('blue', 'Two kinds of blood in urine', ul([
                       '<b>Visible</b> (gross): you can see pink, red or cola-colored urine, sometimes with clots.',
                       '<b>Microscopic</b>: the urine looks normal; the lab finds <b>3 or more red cells per high-power field</b> under the microscope.',
                       'A dipstick “blood +” alone is not enough; ask for a urinalysis with microscopy.']))),
             divider=False)
    s2 = sec(2, 'How blood gets into the urine',
             fig('filter', 'A kidney filter (glomerulus) drawn as a sieve: in a healthy filter red cells stay in the blood; in an inflamed filter red cells squeeze through tiny gaps, come out bent and misshapen, and clump into casts in the tubules.',
                 '<b>A leaky sieve bends the cells.</b> Misshapen red cells and casts point to the kidney filters.')
             + p('Each kidney has about a million tiny filters called <b>glomeruli</b>. Their walls let water and waste pass into the urine but hold back red blood cells and protein. '
                 'When a filter is <b>inflamed</b> (for example in IgA nephropathy or lupus), small gaps open. Red cells squeeze through, get bent and wrinkled on the way '
                 '(<b>dysmorphic red cells</b>), and may stick together in the tubules into tube-shaped clumps called <b>red-cell casts</b>. Protein leaks out with them.')
             + p('Below the kidney filters, the urine passes through the kidney&rsquo;s collecting system, the ureters, the bladder and, in men, the prostate. '
                 'Here bleeding comes from small blood vessels in the lining: a stone scrapes it, an infection inflames it, a tumor grows fragile vessels, or an enlarged prostate stretches them. '
                 'These red cells keep their normal round shape, and blood may form <b>clots</b>.')
             + two(box('teal', 'Points to the kidney filters', ul([
                       'Cola- or tea-colored urine, no clots.',
                       'Misshapen red cells, red-cell casts.',
                       'Protein in the urine, swelling, high blood pressure, rising creatinine.'])),
                   box('blue', 'Points to the plumbing below', ul([
                       'Bright red or pink urine, clots.',
                       'Normal-shaped red cells, no casts, little protein.',
                       'Pain on urinating, side pain, trouble passing urine.']))),
             'teal')
    s3 = sec(3, 'Where it comes from',
             fig('sources', 'The urinary tract from kidney filters down to the bladder and prostate, with common causes labeled at each level.',
                 '<b>Kidney filters or the plumbing below.</b> The tests sort out which.')
             + two(box('teal', 'From the kidney filters (glomeruli)', ul([
                       'Urine often <b>cola- or tea-colored</b>, no clots.',
                       'Clues: <b>protein</b> in urine, misshapen red cells or <b>red-cell casts</b>, high blood pressure, swelling, rising creatinine.',
                       'Examples: <b>IgA nephropathy</b> (blood 1 to 3 days after a sore throat or flu), lupus, post-infection glomerulonephritis, thin basement membrane, Alport syndrome.',
                       'These are kidney doctor problems; a biopsy may be needed.'])),
                   box('blue', 'From the tubes, bladder or prostate', ul([
                       'Urine <b>bright red or pink</b>, may have <b>clots</b>.',
                       'Examples: <b>urinary infection</b>, <b>kidney stones</b>, enlarged prostate, kidney cysts (PKD), injury, and less often <b>cancer</b> of the kidney or bladder.',
                       'Bladder cancer risk is higher with <b>smoking</b>, older age, male sex, and past work with dyes, rubber or chemicals.',
                       'These are often checked by a urologist.'])))
             + tbl(['Who', 'Common causes to think of'], [
                   ['Children and teens', 'Post-infection glomerulonephritis, IgA nephropathy, thin basement membrane or Alport syndrome in families, urinary infection.'],
                   ['Young and middle-aged adults', 'Urinary infection, kidney stones, IgA nephropathy, lupus (mostly young women), hard exercise.'],
                   ['Older adults, smokers', 'Enlarged prostate, stones, and bladder or kidney cancer must be ruled out.'],
                   ['People with a family history', 'PKD (kidney cysts), thin basement membrane, Alport syndrome (with hearing loss).']],
                   ['32%', '68%']),
             'teal')
    s4 = sec(4, 'Reading your urine result',
             fig('results', 'A urinalysis report with key lines highlighted: red blood cells per high-power field, protein, red-cell casts, white cells and nitrite, and the urine albumin-to-creatinine ratio.',
                 '<b>Read the whole report, not one line.</b> The pattern tells your doctor where to look.')
             + tbl(['On the report', 'What it may mean'], [
                   ['RBC 0 to 2 /hpf', 'Normal.'],
                   ['RBC 3 or more /hpf', 'Microscopic blood. Repeat and look for the cause.'],
                   ['Dipstick &ldquo;blood&rdquo; positive, few or no RBC', 'Possible muscle breakdown (myoglobin) or red cells bursting in the blood. Your doctor may check CK.'],
                   ['Dysmorphic RBC, RBC casts', 'Bleeding from the kidney filters. See a nephrologist.'],
                   ['Protein, or urine ACR 30 mg/g or more', 'The filters are leaking. Together with blood, this points to the kidney.'],
                   ['WBC, nitrite, bacteria', 'Possible infection. A urine culture confirms it; repeat the test for blood after treatment.'],
                   ['Crystals', 'Can go with stones, but crystals are also common in normal urine.']],
                   ['38%', '62%'])
             + p('One abnormal result is a reason to <b>repeat</b> the test, not to panic. Bring old results: a pattern over months says more than a single day.'),
             'blue')
    s5 = sec(5, 'How your doctor checks it',
             fig('tests', 'The tests side by side: urinalysis cup, blood test for creatinine, kidney and bladder ultrasound, CT urogram scanner, and a thin cystoscope.',
                 '<b>From simple to detailed.</b> Your risk decides how far the tests go.')
             + ul(['<b>Repeat urinalysis with microscopy</b>, and a urine culture if infection is possible.',
                   '<b>Urine protein</b> (urine albumin-to-creatinine ratio), <b>creatinine and eGFR</b>, blood pressure.',
                   '<b>Imaging</b>: kidney and bladder ultrasound; a CT urogram for higher-risk people.',
                   '<b>Cystoscopy</b> (a thin camera into the bladder) for people at higher risk of bladder cancer, decided together with you.',
                   'If the source looks like the kidney filters (protein, casts, rising creatinine), you are referred to a <b>nephrologist</b>, and a kidney biopsy may be needed.'])
             + tbl(['Your risk', 'What usually puts you there', 'Usual next step'], [
                   ['Lower', 'Younger, never or light smoker, small amount of blood found once, no other risk factors.', 'Repeat urinalysis; ultrasound or cystoscopy discussed with you.'],
                   ['Middle', 'Middle-aged, some smoking history, a moderate amount of blood, or blood again on repeat.', 'Cystoscopy and kidney ultrasound.'],
                   ['Higher', 'Older, heavy smoker, a large amount of blood, or <b>any visible blood</b>.', 'Cystoscopy and a CT urogram.']],
                   ['14%', '50%', '36%'])
             + p('<i>The exact cut-offs for age, smoking and red-cell count come from the urology guideline your doctor uses; this table shows the idea, not the numbers.</i>', 'nh-small')
             + box('green', 'Before the test', ul([
                   'Avoid hard exercise for 2 days and avoid sex the day before; collect a <b>clean-catch midstream</b> sample.',
                   'Women: not during the period.',
                   'Bring your list of medicines, including blood thinners, and your old urine results.'])),
             'blue')
    s6 = sec(6, 'Costs and where to go',
             two(box('teal', 'Where the tests are done', ul([
                       '<b>Urinalysis, culture, creatinine</b>: any accredited clinic or hospital laboratory.',
                       '<b>Ultrasound</b>: most hospitals and many diagnostic centers.',
                       '<b>CT urogram and cystoscopy</b>: hospitals with radiology and urology services.',
                       '<b>Kidney biopsy</b>: hospitals with a nephrology service.'])),
                   box('green', 'Help with costs', ul([
                       'Ask for prices before the test; they differ a lot between centers.',
                       'Government hospitals usually cost less. Ask the hospital&rsquo;s <b>PhilHealth desk</b> and the <b>Malasakit Center</b> what is covered.',
                       'Read the <b>Financial Help for Kidney Care</b> handout for PCSO, DSWD and other help.',
                       'Do not skip a needed cystoscopy because of cost: ask your doctor which tests matter most first.']))),
             'green')
    s7 = sec(7, 'Special situations',
             two(box('amber', 'Blood thinners', ul([
                       'Aspirin, clopidogrel, warfarin, apixaban and rivaroxaban make an existing cause bleed more; they rarely cause blood in the urine on their own.',
                       'You are checked the <b>same way</b> as someone not taking them.',
                       '<b>Do not stop</b> a blood thinner on your own: stopping can cause a stroke or heart attack. Call your doctor.'])),
                 box('blue', 'Children', ul([
                       'Cola-colored urine with puffy eyes and high blood pressure 1 to 3 weeks after a sore throat or skin infection can be post-infection glomerulonephritis: see a doctor the same day.',
                       'Blood in the urine with hearing loss in the family suggests Alport syndrome.',
                       'Children usually do not need a cystoscopy.'])))
             + two(box('teal', 'Women', ul([
                       'Repeat the test after your period, and after a vaginal infection or bladder infection is treated.',
                       'Blood that persists still needs a check, even if you are young.'])),
                   box('green', 'Kidney patients and transplant', ul([
                       'New blood with protein can mean the kidney disease is active again.',
                       'In PKD, a bleeding cyst is common; read the Living With PKD handout.',
                       'After a transplant, call your transplant team about any new blood in the urine.']))),
             'amber')
    s8 = sec(8, 'Warning signs and myths',
             fig('warning', 'Emergency warning signs around a toilet: clots, cannot pass urine, fever with side pain, feeling faint, dark urine after heat or a crush injury.',
                 '<b>Some blood cannot wait.</b> These signs mean the emergency room today.')
             + box('red', 'Go to the emergency room now if', ul([
                 'You <b>cannot pass urine</b> or pass <b>clots</b>.',
                 'Blood with <b>fever, chills</b> or severe side pain.',
                 'You feel <b>faint</b>, dizzy or very weak.',
                 'Very dark urine after heat, hard exercise or a crush injury, with muscle pain.',
                 'Blood after a fall, accident or blow to the back.']))
             + two(box('amber', 'Myths', ul([
                       '<b>&ldquo;It stopped, so it is fine.&rdquo;</b> Visible blood that goes away still needs a check; some cancers bleed on and off.',
                       '<b>&ldquo;It is just my blood thinner.&rdquo;</b> Blood thinners make an existing cause bleed; the cause still needs to be found.',
                       '<b>&ldquo;Buko juice will wash it out.&rdquo;</b> It does not treat the cause, and it is high in potassium if your kidneys are weak.',
                       '<b>&ldquo;Only old people get it.&rdquo;</b> Young people get IgA nephropathy, lupus and stones.'])),
                   box('green', 'What helps', ul([
                       '<b>Stop smoking</b>: it is the strongest risk factor for bladder cancer you can change.',
                       'Drink water unless your doctor limits fluids.',
                       'Use protective gear at work with dyes, rubber, paints or chemicals.',
                       'Keep your follow-up: some people need a repeat urinalysis in 6 to 12 months even after a normal checkup.']))),
             'red')
    s9 = sec(9, 'My urine results',
             '<div class="nh-lines">' + f.line('Date ___  Urine RBC ___ /hpf  Protein ___  Casts ___')
             + f.line('Date ___  Urine RBC ___ /hpf  Protein ___  Casts ___')
             + f.line('Date ___  Urine RBC ___ /hpf  Protein ___  Casts ___')
             + f.line('Creatinine ___  eGFR ___  Urine ACR ___  BP ___')
             + f.line('Ultrasound / CT: ___') + f.line('Cystoscopy: ___')
             + f.line('What my doctor thinks the cause is: ___') + f.line('Next urine test date: ___') + '</div>'
             + lang4('I have blood in my urine. I will not ignore it even if it stops. I will go to the emergency room if I pass clots, cannot urinate, have fever or feel faint.',
                     'May dugo ang ihi ko. Hindi ko ito babalewalain kahit tumigil na. Pupunta ako sa emergency room kung may buo-buong dugo, hindi ako makaihi, nilalagnat ako, o nahihilo.',
                     'Naay dugo akong ihi. Dili nako kini ibaliwala bisan mohunong na. Moadto ko sa emergency room kung naay mamuo nga dugo, dili ko makaihi, hilantan ko, o malipong.',
                     'Atin dala ing imi ku. Ali ku ini balewalan nung tinulu ne man. Munta ku king emergency room nung atin buu-buung dala, ali ku makaimi, magsakit ku, o mamuyu.'),
             'teal')
    s10 = sec(10, 'Questions to ask your doctor',
              ul(['Is this really blood, and is it from the kidney filters or lower down?',
                  'Which tests do I need for my risk, and in what order?',
                  'Do I need a cystoscopy or a CT urogram? Where, and how much?',
                  'Is there protein in my urine too? What is my eGFR?',
                  'Should I see a nephrologist or a urologist?',
                  'When should I repeat the urine test if everything is normal?']),
              'blue')
    pages = [('Is It Really Blood?', s1), ('How Blood Gets Into the Urine', s2), ('Where It Comes From', s3), ('Reading Your Result', s4),
             ('How Your Doctor Checks It', s5), ('Costs, Where to Go, Special Situations', s6 + s7), ('Warning Signs and Myths', s8),
             ('My Urine Results and Questions', s9 + s10)]
    return m, pages, [refs_b.RB[k] for k in ('HEM_AUA20', 'HEM_AUA25', 'KDIGO24')]


CT.C[SLUG] = dict(
    example=('A composite story: Tatay Ben, 61',
             '<p><i>A composite of several patients, with details changed; not a real person.</i> Tatay Ben, 61, a retired jeepney driver in Pampanga who smoked for 40 years, saw red urine with small clots one morning. It cleared by afternoon, so he waited.</p>'
             '<ul><li>Two weeks later his daughter brought him in. Urinalysis: 25 red cells/hpf, no protein, normal creatinine.</li>'
             '<li>As a high-risk patient he had a CT urogram and cystoscopy, which found a small bladder tumor.</li>'
             '<li>It was removed through the scope. He stopped smoking and keeps his cystoscopy schedule.</li></ul>'),
    faq=[('Is blood in the urine always serious?', 'No. Many causes are minor, like infection or hard exercise, but cancer and kidney disease must be ruled out, especially if you smoke or are older.'),
         ('My dipstick showed blood but the microscope did not. Now what?', 'Your doctor may repeat the test, and checks for muscle breakdown if you were very active or unwell.'),
         ('Do I need a cystoscopy?', 'It depends on your risk: age, sex, smoking, how much blood and whether it recurs. Low-risk people may only need a repeat urinalysis.'),
         ('Can a kidney stone cause it?', 'Yes, often with colicky side pain. Your doctor still confirms there is no other cause.'),
         ('I am on aspirin or warfarin. Is that the reason?', 'Blood thinners can bring out bleeding, but the guideline advises checking for a cause the same way.')],
    clin=[('Evidence', [
            'AUA/SUFU 2020: microhematuria ≥ 3 RBC/hpf on microscopy of a single specimen; dipstick-positive needs microscopy; risk-stratified cystoscopy and upper-tract imaging with shared decision-making; evaluate regardless of anticoagulation.',
            'AUA/SUFU 2025 amendment: revised risk strata, urine markers/cytology guidance, surveillance after a negative workup.',
            'Glomerular pattern (dysmorphic RBC, casts, proteinuria, eGFR decline): nephrology referral (KDIGO 2024).']),
          ('Practical points', [
            'Heme-positive dipstick with few RBC: think myoglobinuria/hemoglobinuria (check CK).',
            'Synpharyngitic hematuria suggests IgA nephropathy; post-infectious GN follows by 1–3 weeks.',
            'Gross hematuria in a smoker or older adult: CT urography + cystoscopy.'])],
    links=[('guides/hematuria-blood-in-urine', 'Blood in urine guide')],
    qr=('guides/hematuria-blood-in-urine', 'Read the full blood-in-urine guide'),
    refs=[])
