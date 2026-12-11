"""I Have CKD: What Do I Do Now? A first-visit roadmap (December 11, 2026; Dr. Rivero's priority 1 of six new handouts).

One builder for build_ckdnow_handout.py, plus its clinical-usefulness content and references, registered into
docs/handouts/clinical_b (content.C, refs_b.RB) when this module is imported. Kept unpublished (data/handouts.json
published:false, tile only in NEW-TILES.md) until Dr. Rivero signs off.

Brief (Dr. Rivero): what CKD means, identifying the cause, what can improve, why symptoms may be absent, the next three
actions, a personal follow-up plan, and reassurance that dialysis is not inevitable. Stage tables stay in
rcm-know-your-ckd-stage and visit preparation in guides/first-nephrology-visit-guide; this handout links to both.

Facts and where they were checked (December 11, 2026):
- Definition, eGFR and albuminuria (ACR) categories, risk-based monitoring 1-4 times a year, KFRE, sodium < 2 g/day,
  protein 0.8 g/kg/day in G3-G5 (avoid > 1.3), activity 150 min/week, SGLT2i at eGFR >= 20, RASi with albuminuria,
  avoid NSAIDs: KDIGO 2024 CKD guideline. KRT planning when 2-year KFRE risk is 10-20% or more, multidisciplinary care
  at > 40% (KDIGO 2024).
- Systolic BP < 120 when tolerated, measured in a standardized way: KDIGO 2021 BP guideline (the handout leaves the
  number to the team).
- Kaiser Permanente Northwest cohort, 27,998 people with eGFR < 90 followed 5 years: stage 3, 1.3% reached dialysis or
  transplant and 24.3% died; stage 4, 19.9% and 45.7% (Keith et al., 2004). Most people with CKD never need dialysis;
  heart disease is the larger risk.
- KFRE (4 variables: age, sex, eGFR, ACR) validated in 721,357 people from 31 cohorts in 30 countries (Tangri et al., 2016).
- PhilHealth YAKAP primary care: 13 laboratory tests at an accredited YAKAP clinic on a doctor's request, including
  creatinine, urinalysis, HbA1c, fasting blood sugar and lipid profile (Philstar Life, September 23, 2026). Urine ACR is
  not on the list.
- PH brands of NSAIDs: mefenamic acid (Ponstan, Dolfenal), ibuprofen (Advil, Medicol), naproxen (Flanax), celecoxib
  (Celebrex).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import Form, sec, box, ul, p, two, steps, lang4  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'clinical_b'))
import content as CT  # noqa: E402
import refs_b  # noqa: E402
from refs import doi  # noqa: E402

SLUG = 'rcm-ckd-what-now'
ROOT = Path(__file__).resolve().parents[3]

R = {
 'KDIGO24CKD': 'Kidney Disease: Improving Global Outcomes (KDIGO) CKD Work Group. (2024). KDIGO 2024 clinical practice guideline for the evaluation and management of chronic kidney disease. <em>Kidney International</em>, <em>105</em>(4S), S117–S314. ' + doi('10.1016/j.kint.2023.10.018'),
 'KDIGO21BP': 'Kidney Disease: Improving Global Outcomes (KDIGO) Blood Pressure Work Group. (2021). KDIGO 2021 clinical practice guideline for the management of blood pressure in chronic kidney disease. <em>Kidney International</em>, <em>99</em>(3S), S1–S87. ' + doi('10.1016/j.kint.2020.11.003'),
 'KEITH04': 'Keith, D. S., Nichols, G. A., Gullion, C. M., Brown, J. B., &amp; Smith, D. H. (2004). Longitudinal follow-up and outcomes among a population with chronic kidney disease in a large managed care organization. <em>Archives of Internal Medicine</em>, <em>164</em>(6), 659–663. ' + doi('10.1001/archinte.164.6.659'),
 'TANGRI16': 'Tangri, N., Grams, M. E., Levey, A. S., Coresh, J., Appel, L. J., Astor, B. C., Chodick, G., Collins, A. J., Djurdjev, O., Elley, C. R., Evans, M., Garg, A. X., Hallan, S. I., Inker, L. A., Ito, S., Jee, S. H., Kovesdy, C. P., Kronenberg, F., Heerspink, H. J. L., … CKD Prognosis Consortium. (2016). Multinational assessment of accuracy of equations for predicting risk of kidney failure: A meta-analysis. <em>JAMA</em>, <em>315</em>(2), 164–174. ' + doi('10.1001/jama.2015.18202'),
 'YAKAP26': 'Philstar Life. (2026, September 23). <em>ICYMI: You can avail of these 13 laboratory tests under the YAKAP program</em>. https://philstarlife.com/news-and-views/588891-free-13-lab-tests-under-the-yakap-program',
}
refs_b.RB.update(R)


def _dl(slug):
    return (ROOT / 'downloads' / (slug + '.html')).is_file()


def _more_guides():
    out = [('guides/first-nephrology-visit-guide', 'Preparing for your first nephrologist visit'),
           ('guides/slowing-ckd-progression', 'Slowing CKD progression'),
           ('guides/cardio-kidney-metabolic-syndrome', 'Heart, kidneys and metabolism'),
           ('downloads/rcm-know-your-ckd-stage', 'Know your CKD stage (handout)'),
           ('downloads/rcm-lab-to-action-guide', 'Lab-to-action guide (handout)')]
    # sibling handouts of the Dec 11 2026 series: linked only once they exist
    for s, lab in (('rcm-kidney-heart-protective-medicines', 'Medicines that protect my kidneys and heart (handout)'),
                   ('rcm-choosing-kidney-treatment', 'Choosing my kidney treatment (handout)')):
        if _dl(s):
            out.append(('downloads/' + s, lab))
    return out


def fig(name, alt, cap):
    """A full-width picture block (1536 x 1024 art at 174 mm); floats as one block in the reflow."""
    return ('<figure class="nh-figblk" style="margin:1.5mm 0 2mm"><img src="../images/handouts/print/%s-%s.jpg" alt="%s" '
            'style="display:block;width:164mm;height:auto;margin:0 auto;border-radius:2mm">'
            '<figcaption class="nh-small" style="margin:1mm 2mm 0">%s</figcaption></figure>' % (SLUG, name, alt, cap))


def builder():
    f = Form('cn')
    m = dict(slug=SLUG,
             title='I Have CKD: What Do I Do Now? Your First-Visit Roadmap',
             doc_title='I Have CKD: What Do I Do Now?',
             subject='A plain-language first-visit roadmap for Filipino patients newly told they have chronic kidney disease (CKD) and their families: what CKD means (eGFR and urine albumin), why there are usually no symptoms, how the cause is found, what can still improve, why most people with CKD never need dialysis (KFRE risk), the next three actions, what to avoid (NSAIDs, herbal products), PhilHealth YAKAP laboratory tests, and a fill-in personal follow-up plan.',
             keywords='chronic kidney disease, CKD, newly diagnosed, first visit, eGFR, urine albumin, UACR, albuminuria, KFRE, kidney failure risk, cause of CKD, diabetes, hypertension, slowing CKD, dialysis not inevitable, NSAIDs, mefenamic acid, PhilHealth YAKAP, Philippines',
             guide='guides/understanding-ckd',
             more_guides=_more_guides(),
             tools=[('guides/calc-egfr-ckd-epi', 'eGFR calculator'), ('guides/calc-kfre', 'Kidney failure risk (KFRE) calculator'),
                    ('guides/lab-interpreter-guide', 'Lab Interpreter'), ('drugs/rx-check', 'Rx Check (medicine safety)')],
             reviewed='December 11, 2026', reviewed_iso='2026-12-11',
             tag='Patient guide · Newly diagnosed', tag_color='teal', emoji='🧭',
             hero_title='I Have CKD:<br><em>What Do I Do Now?</em>',
             hero_sub='Your first-visit roadmap. Most people with chronic kidney disease never need dialysis, and what you do from today changes the road.<br><em>Bring this handout to every visit.</em>',
             stats=[('2', 'numbers to know: eGFR and urine albumin'), ('1 in 100', 'about this many people with stage 3 CKD needed dialysis or a transplant within 5 years in one large study (1.3%)'),
                    ('3', 'things to do before your next visit')])

    s1 = sec(1, 'What CKD <em>means</em>',
             p('<b>Chronic kidney disease (CKD)</b> means the kidneys have been damaged, or have been filtering less, for <b>more than 3 months</b>. It is common: about 1 in 10 adults has it. It is not a death sentence and it is not the same as kidney failure.')
             + two(box('teal', 'Number 1: eGFR, the filter speed', ul([
                       'Calculated from your blood <b>creatinine</b>, age and sex.',
                       'Roughly the percent of kidney filtering you still have: an eGFR of 45 is about 45%.',
                       'Below <b>60</b> for 3 months is CKD. It can go up or down a little from test to test.'])),
                   box('blue', 'Number 2: urine albumin, the leak', ul([
                       'Measured as the <b>urine albumin-to-creatinine ratio (UACR)</b> on a urine sample.',
                       'Albumin is a protein that should stay in the blood. A leak means the filters are strained.',
                       '<b>30 mg/g or more</b> is a sign of kidney damage, even when the eGFR is normal.'])))
             + p('Together, the two numbers give your <b>stage</b> (for example G3a A2) and your risk. The <b>Know Your CKD Stage</b> handout explains every stage.', 'nh-small'),
             divider=False)
    s2 = sec(2, 'Why I <em>feel fine</em>',
             p('Healthy kidneys have a large reserve. Many people feel nothing until less than 15 to 20 percent of their kidney function is left. Swelling, tiredness, itching and poor appetite are <b>late</b> signs.')
             + box('amber', 'Feeling fine is good news, not a reason to skip', ul([
                 'Your <b>lab results</b>, not how you feel, show whether the kidneys are stable.',
                 'The medicines that protect the kidneys work best <b>before</b> symptoms start.',
                 'Missed visits are the most common reason CKD is found late.'])), 'amber')
    page1 = (fig('overview', 'Roadmap overview: two numbers, why you feel fine, the cause, what can improve, your risk, three actions.',
                 '<b>Your roadmap at a glance.</b> Each panel is explained in the sections that follow.')
             + s1 + fig('two-numbers', 'The two kidney numbers: eGFR, the filter speed, and urine albumin, the leak.',
                        '<b>Your two numbers.</b> eGFR comes from a blood test; urine albumin (UACR) from a urine sample. Together they give your stage and your risk.')
             + s2)

    cause = ('<table class="nh-tbl"><tr><th style="width:40mm">Possible cause</th><th>Clues</th><th style="width:56mm">How it is checked</th></tr>'
             '<tr><td class="lbl">Diabetes</td><td>The most common cause of kidney failure in the Philippines. Often with albumin in the urine and eye changes.</td><td>Fasting sugar, HbA1c, urine albumin, eye exam</td></tr>'
             '<tr class="alt"><td class="lbl">High blood pressure</td><td>Years of high readings; sometimes both a cause and a result of CKD.</td><td>Home and clinic blood pressure</td></tr>'
             '<tr><td class="lbl">Glomerulonephritis (inflamed filters)</td><td>Blood or a lot of protein in the urine, swelling, sometimes at a young age.</td><td>Urinalysis, immune blood tests, sometimes a kidney biopsy</td></tr>'
             '<tr class="alt"><td class="lbl">Blockage or stones</td><td>Kidney stones, a large prostate, weak urine stream, repeated infections.</td><td>Kidney ultrasound</td></tr>'
             '<tr><td class="lbl">Medicines and herbal products</td><td>Regular painkillers such as mefenamic acid, herbal teas, capsules or “detox” products.</td><td>A full list of everything you take</td></tr>'
             '<tr class="alt"><td class="lbl">Inherited disease</td><td>Parents or siblings with kidney cysts or kidney failure.</td><td>Family history, ultrasound</td></tr>'
             '<tr><td class="lbl">An old injury</td><td>A past severe illness, dehydration or contrast dye that hurt the kidneys (acute kidney injury).</td><td>Old lab results, if you have them</td></tr></table>')
    s3 = sec(3, 'Finding the <em>cause</em>',
             p('The cause decides the treatment. Expect a <b>urinalysis</b>, a <b>urine albumin test</b>, a <b>kidney ultrasound</b> and blood tests; a few people need a <b>kidney biopsy</b>. Bring old lab results: a creatinine from years ago tells your doctor how fast things are changing.')
             + cause, 'blue', divider=False)
    better = two(box('green', 'What can come back', ul([
                     'Kidney function lost to <b>dehydration</b>, a <b>painkiller</b>, an <b>infection</b> or a <b>blockage</b> can partly recover when the cause is fixed.',
                     'Some kinds of <b>glomerulonephritis</b> go into remission with treatment.',
                     'Urine albumin often <b>falls</b> with good blood pressure and sugar control and the right medicines. A falling leak means lower risk.'])),
                 box('teal', 'What slows the loss', ul([
                     '<b>Blood pressure on target</b>, measured at home. Your doctor sets the number.',
                     '<b>Blood sugar on target</b> if you have diabetes.',
                     '<b>Protective medicines</b>, often prescribed while you feel well.',
                     '<b>Less salt</b>: under 2 g sodium a day, about 1 level teaspoon of salt for all cooking and sauces.',
                     '<b>No smoking</b>, a healthy weight, and about <b>150 minutes</b> of activity a week.'])))
    s4 = sec(4, 'What can <em>still improve</em>',
             p('CKD usually cannot be erased, but its speed is not fixed. Many people keep the same eGFR for years.') + better, 'green')
    team = ('<table class="nh-tbl"><tr><th style="width:44mm">Who</th><th>What they do for you</th></tr>'
            '<tr><td class="lbl">Your nephrologist</td><td>Finds the cause, sets your targets, chooses protective medicines, and plans ahead if your risk is high.</td></tr>'
            '<tr class="alt"><td class="lbl">Your family doctor</td><td>Keeps your blood pressure, sugar and cholesterol on target between kidney visits; many are PhilHealth YAKAP providers.</td></tr>'
            '<tr><td class="lbl">A renal dietitian</td><td>Turns “less salt, enough protein” into Filipino meals you can actually cook.</td></tr>'
            '<tr class="alt"><td class="lbl">Your pharmacist</td><td>Checks every new medicine and herbal product against your kidney function.</td></tr>'
            '<tr><td class="lbl">You and your family</td><td>Home blood pressure, the medicine bag, the follow-up dates, and the questions.</td></tr></table>')
    freq = ('<table class="nh-tbl"><tr><th style="width:62mm">Your risk on the stage chart</th><th style="width:40mm">Checks a year</th><th>What is checked</th></tr>'
            '<tr><td class="lbl">Green (low)</td><td>About once</td><td rowspan="5">eGFR (creatinine) and urine albumin, plus blood pressure, sugar, potassium and others your doctor chooses</td></tr>'
            '<tr class="alt"><td class="lbl">Yellow (moderate)</td><td>About once</td></tr>'
            '<tr><td class="lbl">Orange (high)</td><td>About twice</td></tr>'
            '<tr class="alt"><td class="lbl">Red (very high)</td><td>About 3 times</td></tr>'
            '<tr><td class="lbl">Deep red (highest)</td><td>About 4 times</td></tr></table>'
            + p('Based on the KDIGO 2024 guideline. The Know Your CKD Stage handout shows the color chart.', 'nh-small'))
    s3b = sec(5, 'Your <em>care team</em> and how often you are checked', team + freq, 'blue')
    page2 = (s3 + fig('causes', 'Six common causes of CKD: diabetes, high blood pressure, inflamed filters, blockage or stones, medicines and herbs, and family history.',
                     '<b>Finding the cause.</b> Most people need only simple tests: urine, blood, and an ultrasound.')
             + s4 + fig('slow-it', 'Six things that slow CKD: home blood pressure, sugar on target, protective medicines, less salt, no smoking, and walking.',
                        '<b>What slows CKD.</b> Each of these also protects the heart, the bigger risk in CKD.')
             + s3b)

    s5 = sec(6, 'Dialysis is <em>not the destination</em>',
             p('In a study that followed almost 28,000 people with CKD for 5 years, only <b>1.3%</b> of those with stage 3 needed dialysis or a transplant. Heart disease was a much larger risk (Keith et al., 2004). That is why protecting the kidneys and the heart go together.')
             + box('teal', 'Ask for your own risk: the KFRE', ul([
                 'The <b>Kidney Failure Risk Equation (KFRE)</b> uses your age, sex, eGFR and urine albumin to estimate the chance of needing dialysis in <b>2 and 5 years</b>. It was tested in over 700,000 people in 30 countries (Tangri et al., 2016).',
                 '<b>Low risk:</b> the plan is protection and regular checks.',
                 '<b>Higher risk:</b> you and your team start planning early, so any future treatment is chosen calmly, on your terms, and not in an emergency room.'])),
             'teal', divider=False)
    acts = steps([
        '<b>Know your two numbers.</b> Write your eGFR and urine albumin in the plan on the last page. Ask for both at every check, and ask whether they are better, the same or worse.',
        '<b>Bring every medicine.</b> Put all your tablets, vitamins, herbal products and teas in one bag and bring it to your next visit. Some may need a new dose or to be stopped.',
        '<b>Get your blood pressure and sugar on target.</b> Check your blood pressure at home and write it down. Take your medicines every day, even when you feel well.'], 'teal')
    s6 = sec(7, 'My next <em>three actions</em>', acts
             + p('The <b>Preparing for your first nephrologist visit</b> guide lists the questions to ask.', 'nh-small'), 'teal')
    page3 = (s5 + fig('road', 'Pictograph: out of 100 people with stage 3 CKD, about 1 needed dialysis or a transplant in 5 years; ask for your KFRE risk.',
                      '<b>Dialysis is not the destination.</b> Data from Keith et al. (2004). Your own KFRE risk tells you where you stand.')
             + s6)

    avoid = two(ul([
        '<b>Painkillers called NSAIDs:</b> mefenamic acid (Ponstan, Dolfenal), ibuprofen (Advil, Medicol), naproxen (Flanax), celecoxib (Celebrex). Paracetamol at the usual dose is the safer choice.',
        '<b>Herbal products and “kidney cleansers”:</b> many have never been tested, and some harm the kidneys. Show them to your doctor first.']),
        ul([
        '<b>Dehydration:</b> with vomiting, diarrhea or fever, call your doctor. Some medicines need a pause (see the Sick-Day Medicine Card).',
        '<b>Contrast dye:</b> before a CT scan with dye, tell the staff you have CKD.',
        '<b>New medicines from anyone</b> without saying you have CKD, including at the pharmacy.']))
    s7 = sec(8, 'What to <em>avoid</em> from today', avoid
             + box('blue', 'PhilHealth YAKAP can pay for some of your tests', ul([
                 'Register with a <b>YAKAP-accredited clinic</b>. On a doctor’s request, it covers 13 tests, including <b>creatinine</b>, <b>urinalysis</b>, <b>HbA1c</b>, <b>fasting blood sugar</b> and a <b>lipid profile</b> (Philstar Life, 2026).',
                 'The <b>urine albumin (UACR)</b> test is not on the list yet: ask your doctor where to get it at the lowest cost.',
                 'Ask for <b>generic</b> medicines: they work the same and cost less.'])), 'red', divider=False)
    plan = ('<table class="nh-tbl"><tr><th style="width:56mm">My plan</th><th>Written with my doctor</th></tr>'
            + ''.join('<tr%s><td class="lbl">%s</td><td>%s</td></tr>' % (' class="alt"' if k % 2 else '', lab, f.i('pl'))
                      for k, lab in enumerate(['The cause of my CKD (or tests still needed)', 'My stage (G and A)', 'My eGFR today and its date',
                                               'My urine albumin (UACR) today', 'My KFRE risk in 2 years and 5 years', 'My blood pressure target',
                                               'My sugar (HbA1c) target', 'Medicines started or stopped today', 'My next tests and their date',
                                               'My next visit']))
            + '</table>')
    s8 = sec(10, 'My <em>follow-up plan</em>', plan
             + lang4('Kidney disease found early can be slowed. Know your two numbers, bring all your medicines, and keep your blood pressure and sugar on target.',
                     'Ang sakit sa bato na maagang natuklasan ay kayang pabagalin. Alamin ang dalawa mong numero, dalhin ang lahat ng iyong gamot, at panatilihing nasa target ang presyon at asukal.',
                     'Ang sakit sa kidney nga sayo nakita mahimong mahinayan. Hibaloa ang imong duha ka numero, dad-a ang tanan nimong tambal, ug ipabilin sa target ang imong presyon ug asukal.',
                     'Ing sakit king bato a abalu agad, malyari yang pabanayan. Balu mu la ding adwang numero mu, dalan mu ngan ding gamut mu, at panatilan mu ing presyon at asukal mu king target.'),
             'teal')
    food = two(box('green', 'First food steps', ul([
                   '<b>Salt first.</b> Under 2 g of sodium a day is about 1 level teaspoon of salt for everything, <b>including</b> patis, toyo, bagoong, seasoning cubes and instant noodle packets.',
                   '<b>Cook at home more.</b> Fast food, canned goods, processed meat (hotdog, longganisa, tocino, corned beef) and chichirya carry hidden salt and phosphate.',
                   '<b>Enough protein, not too much.</b> A palm-size piece of fish, chicken or tokwa at meals; skip the extra serving.',
                   '<b>Fruits and vegetables are welcome</b> unless your potassium is high. Your blood test decides, not a list from a neighbor.',
                   '<b>Drink to thirst.</b> Extra water does not wash the kidneys.'])),
               box('teal', 'Myths and facts', ul([
                   '<b>Myth:</b> CKD always ends in dialysis. <b>Fact:</b> most people with CKD never need it.',
                   '<b>Myth:</b> blood pressure pills damage the kidneys. <b>Fact:</b> several of them <b>protect</b> the kidneys; a small early rise in creatinine can be expected and is checked.',
                   '<b>Myth:</b> herbal “kidney cleansers” help. <b>Fact:</b> none has been shown to help, and some harm.',
                   '<b>Myth:</b> no symptoms means no problem. <b>Fact:</b> the lab tests tell first.',
                   '<b>Myth:</b> I should stop all meat. <b>Fact:</b> a moderate amount of protein is right for most people.'])))
    vacc = box('blue', 'Vaccines that protect you', ul([
        '<b>Hepatitis B</b> (needed before dialysis, and it takes months to finish), <b>flu</b> every year, and <b>pneumococcal</b> vaccines.',
        'Ask your doctor which ones you still need. The Viral Infections and Vaccinations handout has the schedule.']))
    qs = f.chklist(['What is the most likely cause of my CKD, and what tests are still needed?', 'What are my eGFR and urine albumin today?',
                    'What is my KFRE risk in 2 and 5 years?', 'What is my blood pressure target, and should I check at home?',
                    'Which of my medicines or herbal products should I stop or change?', 'Do I need a protective medicine for my kidneys and heart?',
                    'Should I see a renal dietitian?', 'When are my next tests and my next visit?'])
    s9 = sec(9, 'Food, myths <em>and vaccines</em>', food + vacc, 'green')
    s9b = sec(11, 'Questions to ask <em>at this visit</em>', qs, 'blue')
    page4 = (s7 + fig('avoid', 'Products to ask about before taking: NSAID painkillers, herbal products and contrast dye; safer steps such as paracetamol and asking a pharmacist.',
                      '<b>Ask before you take it.</b> Show your doctor or pharmacist every new medicine, vitamin or herbal product.')
             + s9 + s8 + s9b)
    pages = [('What CKD Means', page1), ('The Cause and What Can Improve', page2), ('Your Risk and Next Three Actions', page3),
             ('What to Avoid, Food and My Plan', page4)]
    return m, pages, refs_b_list('KDIGO24CKD', 'KDIGO21BP', 'KEITH04', 'TANGRI16', 'YAKAP26')


def refs_b_list(*keys):
    return [refs_b.RB[k] for k in keys]


CT.C[SLUG] = dict(
    example=('A worked example: Mang Ben, 58',
             '<p>Ben drives a jeepney in Pampanga and has had diabetes for 12 years. A company check-up showed a creatinine of 1.6 mg/dL. He felt fine and almost ignored it.</p>'
             '<ul><li>At his first visit his <b>eGFR was 48</b> and his <b>urine albumin 420 mg/g</b>: stage G3a A3. His <b>KFRE</b> risk was <b>3% in 2 years</b> and <b>11% in 5 years</b>.</li>'
             '<li>The likely cause was <b>diabetes</b>, with high blood pressure. His bag of medicines held mefenamic acid for back pain, taken almost daily, and a herbal “kidney tea”. Both were stopped.</li>'
             '<li>He started checking his blood pressure at home, cut down on bagoong and instant noodles, and began the protective medicines his doctor prescribed.</li>'
             '<li>Six months later his eGFR was <b>51</b> and his urine albumin <b>160 mg/g</b>. His risk had fallen, and he keeps driving.</li></ul>'),
    faq=[('Will I end up on dialysis?', 'Most people with CKD never do. Ask for your KFRE risk: it tells you your chance in 2 and 5 years, and your actions can lower it.'),
         ('Can my kidneys heal?', 'Damage from dehydration, a painkiller, an infection or a blockage can partly recover. Long-standing scarring does not, but it can be slowed, often for many years.'),
         ('Should I drink a lot of water to flush my kidneys?', 'No. Drink to thirst unless your doctor gives you a number. Too much water does not clean the kidneys, and in later stages it can be harmful.'),
         ('Do I need to stop eating meat?', 'Not completely. Most adults with stage 3 to 5 CKD aim for a moderate amount of protein, about 0.8 g per kg a day. Your dietitian sets your amount.')],
    clin=[('Guideline positions', [
            'KDIGO 2024 CKD: confirm chronicity (> 3 months), stage by GFR and albuminuria (ACR), evaluate cause (urinalysis and sediment, ACR, ultrasound, serologies and biopsy when indicated), use KFRE for risk; monitor 1 to 4 times a year by heat-map risk; refer for KRT planning when 2-year KFRE risk is about 10–20% or more, and for multidisciplinary care at > 40%.',
            'Treatment pillars (KDIGO 2024): RAS inhibitor titrated to maximum tolerated dose with albuminuria (A2–A3), SGLT2 inhibitor for eGFR ≥ 20, nonsteroidal MRA in type 2 diabetes with albuminuria, statin by age and risk; sodium < 2 g/day; protein 0.8 g/kg/day in G3–G5 (avoid > 1.3); 150 min/week activity; avoid NSAIDs. Standardized SBP < 120 mmHg when tolerated (KDIGO 2021).',
            'Prognosis: in 27,998 patients followed 5 years, stage 3 had 1.3% RRT vs 24.3% mortality; stage 4, 19.9% vs 45.7% (Keith et al., 2004). Frame CKD as a cardiovascular risk state as much as a kidney one.']),
          ('Practical points (Philippines)', [
            'PhilHealth YAKAP covers creatinine, urinalysis, HbA1c, FBS and lipid profile on request at accredited clinics; urine ACR is not covered, so steer patients to the lowest-cost ACR (or a urine protein-to-creatinine ratio when ACR is unavailable).',
            'Review NSAID exposure explicitly by local brand (mefenamic acid is commonly used for musculoskeletal pain and dysmenorrhea) and herbal products; document a sick-day plan when starting RASi, SGLT2i, metformin or diuretics.'])],
    links=[('guides/understanding-ckd', 'Understanding CKD'), ('guides/slowing-ckd-progression', 'Slowing CKD progression'),
           ('guides/calc-kfre', 'KFRE calculator'), ('guides/first-nephrology-visit-guide', 'First nephrologist visit')],
    qr=('guides/understanding-ckd', 'Read the Understanding CKD guide'),
    refs=[])
