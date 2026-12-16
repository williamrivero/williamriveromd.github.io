"""Lupus and My Kidneys (December 16, 2026; Dr. Rivero asked for seven new handouts; this is the pilot clinical one).

One builder for build_lupus_handout.py, plus its clinical-usefulness content (content.C) and references (refs_b.RB),
registered when this module is imported. Unpublished (data/handouts.json published:false) until Dr. Rivero signs off.

Scope: lupus nephritis for patients and families: what lupus does to the kidney filter, how it is found (urine tests,
biopsy, classes), the treatment plan and its time line, each medicine and its safety checks, staying safe on
immunosuppression, pregnancy planning, flares and warning signs, daily life, costs, a lupus record and questions.
The clinician detail stays in guides/lupus-nephritis; this handout links to it.

Facts and where they were checked (December 16, 2026):
- KDIGO 2024 lupus nephritis guideline (Kidney Int 105(1S):S1-S69; Top 10 takeaways PDF read): hydroxychloroquine for
  all patients with LN unless contraindicated; class III/IV initial therapy = glucocorticoids plus one of MPAA,
  low-dose IV cyclophosphamide, belimumab with MPAA or cyclophosphamide, or MPAA with a CNI when kidney function is not
  severely impaired; lower glucocorticoid doses may work as well with fewer harms; MPAA preferred afterwards, total
  immunosuppression for at least 36 months; class V: RAS blockade, BP control, HCQ, immunosuppression if nephrotic;
  kidney transplant preferred if kidney failure; pregnancy planned, avoided while LN is active or on teratogens.
  Complete response = proteinuria < 0.5 g/g within 6 to 12 months with stable kidney function (KDIGO 2024 definitions).
- ACR 2024 LN guideline (Sammaritano et al., Arthritis Rheumatol 2025;77:1115-1135; PubMed abstract read): therapy is
  continuous; pulse glucocorticoids, oral taper and two other immunosuppressives ("triple therapy") for 3 to 5 years
  in those reaching complete renal response.
- EULAR 2023 SLE recommendations (Fanouriakis et al., Ann Rheum Dis 2024;83:15-29; abstract read): HCQ for all at a
  target 5 mg/kg real body weight a day; glucocorticoids as bridging therapy, maintenance <= 5 mg/day prednisone and
  withdrawn when possible; for active LN: glucocorticoids, mycophenolate or low-dose IV cyclophosphamide as anchor
  drugs, add-on belimumab or a CNI (voclosporin or tacrolimus) considered.
- LN occurred in 38.3% of 1,827 people in the SLICC inception cohort, often as the first sign, more often in Asian,
  African and Hispanic people (Hanly et al., Rheumatology 2016;55:252-262).
- HCQ retinal screening (Marmor et al., AAO 2016): baseline exam, yearly from year 5, or yearly from the start with
  major risk factors, which include kidney disease.
- Mycophenolate: stop at least 6 weeks before trying to conceive (ACR 2020 reproductive health guideline, Sammaritano
  et al., Arthritis Rheumatol 2020;72:529-556).
- Philippine FDA registrations from the site's Drug Reference registry (data/drugs/registry, checked Dec 16 2026):
  hydroxychloroquine (Plaquenil, HCQS and others), mycophenolate mofetil (CellCept and generics), mycophenolic acid
  (Myfortic and generics), tacrolimus (several), cyclophosphamide (several), belimumab (Benlysta). Voclosporin: no
  Philippine registration found.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import Form, sec, box, ul, p, two, steps, lang4  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'clinical_b'))
import content as CT  # noqa: E402
import refs_b  # noqa: E402
from refs import doi  # noqa: E402

SLUG = 'rcm-lupus-and-my-kidneys'
ROOT = Path(__file__).resolve().parents[3]

R = {
 'LN_KDIGO24': 'Kidney Disease: Improving Global Outcomes (KDIGO) Lupus Nephritis Work Group. (2024). KDIGO 2024 clinical practice guideline for the management of lupus nephritis. <em>Kidney International</em>, <em>105</em>(1S), S1–S69. ' + doi('10.1016/j.kint.2023.09.002'),
 'LN_ACR24': 'Sammaritano, L. R., Askanase, A., Bermas, B. L., Dall’Era, M., Duarte-García, A., Hiraki, L. T., Rovin, B. H., Son, M. B. F., Alvarado, A., Aranow, C., Barnado, A., Broder, A., Brunner, H. I., Chowdhary, V., Contreras, G., Felix, C., Ferucci, E. D., Gibson, K. L., Hersh, A. O., … Mustafa, R. A. (2025). 2024 American College of Rheumatology (ACR) guideline for the screening, treatment, and management of lupus nephritis. <em>Arthritis &amp; Rheumatology</em>, <em>77</em>(9), 1115–1135. ' + doi('10.1002/art.43212'),
 'LN_EULAR23': 'Fanouriakis, A., Kostopoulou, M., Andersen, J., Aringer, M., Arnaud, L., Bae, S.-C., Boletis, J., Bruce, I. N., Cervera, R., Doria, A., Dörner, T., Furie, R. A., Gladman, D. D., Houssiau, F. A., Inês, L. S., Jayne, D., Kouloumas, M., Kovács, L., Mok, C. C., … Boumpas, D. T. (2024). EULAR recommendations for the management of systemic lupus erythematosus: 2023 update. <em>Annals of the Rheumatic Diseases</em>, <em>83</em>(1), 15–29. ' + doi('10.1136/ard-2023-224762'),
 'LN_HANLY16': 'Hanly, J. G., O’Keeffe, A. G., Su, L., Urowitz, M. B., Romero-Diaz, J., Gordon, C., Bae, S.-C., Bernatsky, S., Clarke, A. E., Wallace, D. J., Merrill, J. T., Isenberg, D. A., Rahman, A., Ginzler, E. M., Fortin, P., Gladman, D. D., Sanchez-Guerrero, J., Petri, M., Bruce, I. N., … Farewell, V. (2016). The frequency and outcome of lupus nephritis: Results from an international inception cohort study. <em>Rheumatology</em>, <em>55</em>(2), 252–262. ' + doi('10.1093/rheumatology/kev311'),
 'LN_MARMOR16': 'Marmor, M. F., Kellner, U., Lai, T. Y. Y., Melles, R. B., &amp; Mieler, W. F. (2016). Recommendations on screening for chloroquine and hydroxychloroquine retinopathy (2016 revision). <em>Ophthalmology</em>, <em>123</em>(6), 1386–1394. ' + doi('10.1016/j.ophtha.2016.01.058'),
 'LN_ACRREPRO20': 'Sammaritano, L. R., Bermas, B. L., Chakravarty, E. E., Chambers, C., Clowse, M. E. B., Lockshin, M. D., Marder, W., Guyatt, G., Branch, D. W., Buyon, J., Christopher-Stine, L., Crow-Hercher, R., Cush, J., Druzin, M., Kavanaugh, A., Laskin, C. A., Plante, L., Salmon, J., Simard, J., … D’Anci, K. E. (2020). 2020 American College of Rheumatology guideline for the management of reproductive health in rheumatic and musculoskeletal diseases. <em>Arthritis &amp; Rheumatology</em>, <em>72</em>(4), 529–556. ' + doi('10.1002/art.41191'),
}
refs_b.RB.update(R)


def fig(name, alt, cap):
    """A full-width picture block, only once its art exists (images/handouts/print/<slug>-<name>.jpg)."""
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
    f = Form('ln')
    m = dict(slug=SLUG,
             title='Lupus and My Kidneys: A Guide for Patients and Families',
             doc_title='Lupus and My Kidneys',
             subject='A plain-language guide for Filipino patients with lupus (systemic lupus erythematosus, SLE) and their families about lupus nephritis: how lupus inflames the kidney filters, the urine tests and kidney biopsy that find it, the six biopsy classes, the treatment plan and its time line (KDIGO 2024, ACR 2024, EULAR 2023), hydroxychloroquine, steroids, mycophenolate, cyclophosphamide, belimumab and tacrolimus with their safety checks, staying safe from infection, planning a pregnancy, flares and warning signs, daily life, costs, a lupus record and questions to ask.',
             keywords='lupus nephritis, lupus, SLE, systemic lupus erythematosus, kidney biopsy, proteinuria, hydroxychloroquine, Plaquenil, mycophenolate, CellCept, Myfortic, cyclophosphamide, belimumab, Benlysta, tacrolimus, prednisone, KDIGO 2024, ACR 2024, EULAR 2023, pregnancy, Philippines',
             guide='guides/lupus-nephritis',
             more_guides=[('guides/glomerulonephritis', 'Glomerulonephritis'),
                          ('guides/proteins-proteinuria', 'Proteins and proteinuria'),
                          ('guides/ckd-blood-pressure-target-standardized', 'Your blood pressure target'),
                          ('guides/ckd-and-pregnancy', 'CKD and pregnancy'),
                          ('downloads/rcm-pregnancy-and-ckd', 'Pregnancy and CKD (handout)'),
                          ('downloads/rcm-viral-infections-vaccinations-ckd', 'Infections and vaccines (handout)'),
                          ('downloads/rcm-herbal-supplement-safety-card', 'Herbal and supplement safety card (handout)'),
                          ('downloads/rcm-kidney-biopsy-guide', 'My Kidney Biopsy (handout)'),
                          ('downloads/rcm-my-kidney-care-plan', 'My Kidney Care Plan (handout)')],
             tools=[('guides/calc-sledai', 'SLEDAI lupus activity score'),
                    ('guides/calc-proteinuria-uacr', 'Urine protein and albumin calculator'),
                    ('guides/lab-interpreter-guide', 'Lab Interpreter')],
             reviewed='December 16, 2026', reviewed_iso='2026-12-16',
             tag='Patient guide · Lupus and the kidneys', tag_color='teal', emoji='🦋',
             hero_title='Lupus and<br><em>My Kidneys</em>',
             hero_sub='How lupus reaches the kidneys, how it is found early, and how treatment keeps them working for life.<br><em>Bring this handout to your next visit.</em>',
             stats=[('4 in 10', 'people with lupus develop kidney involvement, often in the first years'),
                    ('0.5', 'the urine protein goal (g/g) your team aims for within 6 to 12 months'),
                    ('3+ years', 'how long treatment usually continues, even when you feel well')])
    # drop "also read" links to handouts that are not built yet (the biopsy handout comes in a later batch)
    from common import exists
    m['more_guides'] = [x for x in m['more_guides'] if exists(x[0])]

    s1 = sec(1, 'What lupus <em>does to the kidneys</em>',
             p('<b>Lupus</b> (systemic lupus erythematosus, or SLE) is a condition in which the immune system, the body’s own army against germs, '
               'mistakes your own cells for enemies. It makes <b>antibodies</b> against the material inside your cell nuclei. These antibodies '
               'join with that material into tiny clumps called <b>immune complexes</b>, which travel in the blood.')
             + p('Each kidney has about a million tiny filters called <b>glomeruli</b>. Blood passes through them all day, so the clumps get '
                 'stuck there. The immune system then attacks the stuck clumps, and the filter becomes inflamed. This is <b>lupus nephritis</b>. '
                 'An inflamed filter leaks <b>protein</b> and sometimes <b>blood</b> into the urine, and if the inflammation goes on for months, '
                 'it leaves <b>scars</b> that do not heal.')
             + two(box('teal', 'Who gets it', ul([
                       'In a large international study of 1,827 people with newly diagnosed lupus, <b>38% (about 4 in 10)</b> developed lupus nephritis, '
                       'most of them at or near the time lupus was diagnosed (Hanly et al., 2016).',
                       'It was more common in <b>Asian</b> people, in younger people and in men with lupus.',
                       'It is often <b>silent</b>: no pain, and the urine can look normal.'])),
                   box('green', 'The good news', ul([
                       'Found early and treated fully, most people <b>keep their kidney function</b>.',
                       'Treatment today uses <b>lower steroid doses</b> than before, with fewer side effects (KDIGO 2024).',
                       'Scars cannot be undone, so the goal is to <b>put the fire out before it scars</b>.']))),
             divider=False)
    s2 = sec(2, 'How lupus nephritis <em>is found</em>',
             p('Because it is often silent, your doctor checks your <b>urine and blood regularly</b> for as long as you have lupus, even when you feel well.')
             + tbl(['Test', 'What it shows', 'What your team looks for'], [
                 ['Urinalysis', 'Blood cells, casts (tiny cell “molds” from the filters) and protein in the urine', 'New red cells or casts can mean active inflammation'],
                 ['Urine protein-to-creatinine ratio (UPCR) or 24-hour urine', 'How much protein leaks out each day', '0.5 g a day or more is a reason to look closer'],
                 ['Creatinine and eGFR', 'How well the kidneys filter', 'A rise in creatinine (a fall in eGFR) needs attention'],
                 ['Complement (C3, C4) and anti-dsDNA', 'How active lupus is in the blood', 'Low C3/C4 and a rising anti-dsDNA often go with a flare'],
                 ['Blood pressure and weight', 'Fluid and salt held by the body', 'New high blood pressure or swelling'],
             ], ['46mm', None, '58mm'])
             + box('amber', 'Signs you may notice', ul([
                   '<b>Foamy or bubbly urine</b> that does not clear (protein).',
                   '<b>Swelling</b> around the eyes in the morning, or of the feet and legs by evening.',
                   '<b>Dark, tea- or cola-colored urine</b>, or passing much less urine.',
                   'Weight gain from water, or a new <b>high blood pressure</b> reading at home.'], cols2=True)),
             'blue')
    s3 = sec(3, 'Why a <em>kidney biopsy</em> matters',
             p('A <b>kidney biopsy</b> takes a few thread-thin pieces of kidney through a needle in the back, usually guided by ultrasound. '
               'Doctors recommend it when urine protein stays at about <b>0.5 g a day or more</b>, when the urine shows active inflammation, '
               'or when kidney function drops without another cause. It is the only way to know <b>which type</b> of lupus nephritis you have, '
               'how <b>active</b> it is and how much <b>scarring</b> there already is, and these decide your treatment.')
             + tbl(['Class', 'What the biopsy shows', 'What it usually means for treatment'], [
                 ['I and II', 'Mild changes in the central part of the filter (mesangium)', 'Treatment depends on lupus elsewhere in the body; protect the kidneys'],
                 ['III and IV', 'Inflammation spreading through part (III) or most (IV) of the filters', 'Needs strong treatment soon: the most important classes to catch early'],
                 ['V', 'Thickened filter walls that leak a lot of protein (membranous)', 'Blood pressure and anti-protein medicines; stronger treatment if protein is very high'],
                 ['VI', 'Most filters already scarred', 'Strong treatment cannot restore them; prepare for kidney replacement care'],
             ], ['18mm', None, '70mm'])
             + p('Classes can mix (for example, <b>IV plus V</b>) and can change over time, so a second biopsy is sometimes needed.', 'nh-small'),
             'teal')
    page1 = (fig('overview', 'Overview of lupus nephritis: immune clumps in the kidney filters, urine tests, biopsy classes, the treatment time line, medicine safety and warning signs.',
                 '<b>Lupus and the kidneys at a glance.</b> Each panel is explained in the sections that follow.')
             + s1 + fig('filter', 'How lupus inflames the kidney filter: antibodies and nuclear material form clumps that lodge in the glomerulus, which becomes inflamed and leaks protein and blood.',
                        '<b>Why the filter leaks.</b> The clumps are made in the blood; the kidney filter is where they get stuck.')
             + s2 + s3)

    s4 = sec(4, 'The treatment plan <em>and its time line</em>',
             p('Think of lupus nephritis as a <b>fire inside the filters</b>. Treatment has two jobs: put the fire out quickly, then keep it from '
               'starting again. Doctors used to call these “induction” and “maintenance”. The 2024 American College of Rheumatology guideline '
               'now treats them as <b>one continuous plan</b>.')
             + steps(['<b>First weeks:</b> steroids (often a few days of methylprednisolone into a vein, then prednisone by mouth) to cool the inflammation fast, '
                      'plus a second medicine that calms the immune system for longer. Many people now start with a <b>third</b> medicine as well.',
                      '<b>Months 1 to 6:</b> the steroid dose is lowered step by step. Your team checks urine protein, creatinine and blood counts often.',
                      '<b>By 6 to 12 months:</b> the goal is urine protein <b>below 0.5 g/g</b> with steady kidney function. This is called a <b>complete response</b>.',
                      '<b>Then at least 3 years in all:</b> lower doses keep the fire out (KDIGO 2024). The ACR suggests 3 to 5 years after a complete response. '
                      'Stopping early is the most common reason for a flare.'], 'teal')
             + two(box('green', 'Medicines that protect every kidney', ul([
                       '<b>Hydroxychloroquine</b> for everyone with lupus nephritis, unless there is a reason not to (KDIGO 2024).',
                       '<b>Blood pressure medicines</b> called ACE inhibitors or ARBs (for example losartan) lower protein leak and pressure.',
                       'A <b>statin</b> if cholesterol is high, and calcium and vitamin D while on steroids.'])),
                   box('amber', 'Why it takes so long', ul([
                       'Inflammation can stay active <b>inside</b> the kidney after the blood tests improve.',
                       'Protein in the urine falls <b>slowly</b>, often over a year.',
                       'Feeling well does <b>not</b> mean the fire is out. Only the urine and blood tests can tell.']))),
             'teal', divider=False)
    page2 = (fig('timeline', 'Treatment time line: a few weeks of strong treatment, months of steroid taper, complete response by 6 to 12 months, then at least 3 years of lower-dose treatment.',
                 '<b>One plan, several years.</b> The doses go down; the plan does not stop when you feel well.') + s4)

    meds = tbl(['Medicine (examples sold in the Philippines)', 'What it does', 'What to watch'], [
        ['<b>Hydroxychloroquine</b> (Plaquenil, HCQS and generics)', 'Calms lupus everywhere, lowers flares and blood clots, and helps people live longer. Takes 2 to 3 months to work fully.',
         'Eye checks: a baseline eye exam, then yearly. Kidney disease raises the risk, so yearly checks may start early. The dose is set by your weight.'],
        ['<b>Steroids</b>: prednisone; methylprednisolone into a vein', 'Puts out inflammation fast.',
         '<b>Never stop suddenly.</b> Raises blood sugar, blood pressure, weight and infection risk; thins bones. Goal: 5 mg a day or less, then off if possible (EULAR 2023).'],
        ['<b>Mycophenolate</b> (CellCept, Myfortic and generics)', 'The main long-term medicine for classes III, IV and V.',
         'Upset stomach, low blood counts, infections. <b>Causes birth defects:</b> use reliable family planning, and stop at least 6 weeks before trying to get pregnant, only with your doctor.'],
        ['<b>Cyclophosphamide</b> into a vein, low dose (several local brands)', 'A strong option for severe disease, often 6 doses over 3 months.',
         'Low blood counts, infection, nausea; can affect fertility, so ask about protecting it. Drink water on the day.'],
        ['<b>Belimumab</b> (Benlysta)', 'An add-on that lowers flares when given with mycophenolate or cyclophosphamide.',
         'Given by drip or under the skin. Costly; ask your team about access programs.'],
        ['<b>Tacrolimus</b> (several brands)', 'An add-on (a “calcineurin inhibitor”) that lowers protein leak, given with mycophenolate.',
         'Blood levels are checked. Can raise blood pressure, sugar and potassium. Many medicines and pomelo or grapefruit change its level.'],
    ], ['46mm', None, '64mm'])
    s5 = sec(5, 'Your <em>medicines</em>', meds
             + p('Voclosporin, another add-on used abroad, had no Philippine FDA registration when we checked in December 2026. Rituximab or other medicines '
                 'may be used when the first plan does not work.', 'nh-small'), 'blue', divider=False)
    s6 = sec(6, 'Staying <em>safe</em> on treatment',
             two(box('red', 'Infection is the main danger', ul([
                     'Medicines that calm lupus also weaken defense against germs. <b>Fever of 38 °C or higher</b>, chills, cough with fever, or pain on urination: call your team the same day.',
                     'Before strong treatment you may be tested for <b>TB</b> and <b>hepatitis B and C</b>.',
                     'Take the <b>antibiotic for pneumonia prevention</b> if it is prescribed with high-dose steroids.'])),
                 box('green', 'Vaccines', ul([
                     'Flu vaccine <b>every year</b>; pneumonia (pneumococcal) and hepatitis B vaccines as advised.',
                     '<b>No live vaccines</b> (for example, MMR, chickenpox, yellow fever) while on strong immunosuppression. Ask first.',
                     'Household members should be vaccinated too.'])))
             + two(box('teal', 'Sun, bones and heart', ul([
                       'Sunlight can trigger flares. Use <b>sunscreen</b>, a payong or hat, and long sleeves, and avoid the midday sun.',
                       'On steroids: <b>calcium and vitamin D</b> as prescribed, and walk or exercise most days.',
                       'Lupus raises heart risk: no smoking, keep blood pressure and cholesterol on target.'])),
                   box('amber', 'Medicines to avoid without asking', ul([
                       '<b>Pain relievers called NSAIDs</b>: ibuprofen, mefenamic acid, naproxen, diclofenac, celecoxib. Paracetamol is the safer choice.',
                       '<b>Herbal remedies and supplements</b>, including “immune boosters”. Some stimulate the immune system or harm the kidneys.',
                       'Any new antibiotic or medicine: tell the doctor you take mycophenolate or tacrolimus.']))),
             'red')
    page3 = (s5 + fig('medicines', 'Medicine safety: hydroxychloroquine eye checks, steroid taper never stopped suddenly, mycophenolate and pregnancy, infection and vaccines.',
                      '<b>Every medicine has a safety check.</b> Ask which ones apply to you.') + s6)

    s7 = sec(7, 'Planning a <em>pregnancy</em>',
             p('Many women with lupus nephritis have healthy babies, but the pregnancy has to be <b>planned</b>. Pregnancy while lupus is active, or while '
               'taking mycophenolate, cyclophosphamide or ACE inhibitors or ARBs, is risky for both mother and baby (KDIGO 2024).')
             + steps(['<b>Wait until lupus is quiet</b>: most experts advise at least 6 months of quiet disease before trying.',
                      '<b>Switch medicines first</b>: mycophenolate is stopped at least 6 weeks before trying and replaced by pregnancy-safe options '
                      '(for example azathioprine or tacrolimus), only with your doctor (ACR 2020).',
                      '<b>Keep hydroxychloroquine</b>: it is safe in pregnancy and lowers the chance of a flare.',
                      'Ask about <b>low-dose aspirin</b> to lower the risk of preeclampsia, and about antiphospholipid antibody tests.',
                      'Be seen by both your <b>kidney or lupus doctor and an obstetrician</b> who cares for high-risk pregnancies.'], 'teal')
             + box('amber', 'Family planning until then', ul([
                   'Talk with your doctor about reliable methods. If you have <b>antiphospholipid antibodies</b>, pills with estrogen raise the risk of blood clots; '
                   'an IUD or a progestin-only method is usually preferred.',
                   'Men taking cyclophosphamide should ask about fertility before starting.'])),
             'teal', divider=False)
    s8 = sec(8, 'Flares <em>and warning signs</em>',
             p('A <b>flare</b> is lupus becoming active again. Kidney flares happen in a good share of people, most often when medicines are stopped early '
               'or missed. Caught early, they usually respond well.')
             + two(box('amber', 'Call your team within 1 to 2 days', ul([
                       'Foamy urine again, or swelling of the eyes or legs.',
                       'Home blood pressure above the limit your doctor gave you.',
                       'New rash, joint pains, mouth sores or hair loss.',
                       'You ran out of, missed or cannot afford a medicine.'])),
                   box('red', 'Go the same day or to the ER', ul([
                       '<b>Fever of 38 °C or higher</b> or chills while on lupus medicines.',
                       'Passing very little urine, or dark or bloody urine.',
                       'Shortness of breath, chest pain, or swelling with weight gain over a few days.',
                       'Severe headache, confusion, seizure or weakness of one side.']))),
             'red')
    page4 = (s7 + fig('pregnancy', 'Planning a pregnancy with lupus nephritis: quiet disease for 6 months, switch mycophenolate to pregnancy-safe medicines, keep hydroxychloroquine, see both specialists.',
                      '<b>A planned pregnancy is a safer pregnancy.</b> Start the talk with your doctor a year ahead.') + s8)

    s9 = sec(9, 'Living <em>well</em> with lupus nephritis',
             two(box('green', 'Food', ul([
                     'Cut down on <b>salt</b>: less than 2 g of sodium a day (about 1 teaspoon of salt in all, including patis, toyo, bagoong and instant noodles).',
                     'Protein: ordinary amounts, not extra. Do not cut protein sharply without a dietitian.',
                     'On steroids: fewer sweets, sweet drinks and white bread; more vegetables and fish.',
                     'Ask about potassium if your blood test says it is high.'])),
                 box('teal', 'Body and mind', ul([
                     'Walk or exercise most days; rest when tired. Fatigue is common and real.',
                     'Sleep 7 to 9 hours. Tell your doctor about low mood or worry; they are common with lupus and treatable.',
                     'School and work: ask for sick-leave papers early; most people keep studying and working.',
                     'Bring a family member to visits; this handout is for them too.'])))
             + box('blue', 'Paying for treatment', ul([
                   'Ask your doctor about <b>generic</b> mycophenolate, tacrolimus and hydroxychloroquine, which cost less than the original brands.',
                   'Ask the hospital social worker about <b>Malasakit Center</b> assistance in government hospitals, the <b>PCSO</b> Medical Access Program and '
                   'your <b>PhilHealth</b> benefits for admissions and procedures.',
                   'Never stretch doses to save money. Tell your team; there is usually a safer way.'])),
             'green', divider=False)
    rows = ''.join('<tr%s><td>%s</td>%s</tr>' % (' class="alt"' if k % 2 else '', f.i('d'), ''.join('<td>%s</td>' % f.i('v') for _ in range(6)))
                   for k in range(10))
    s10 = sec(10, 'My <em>lupus kidney record</em>',
              '<table class="nh-tbl log"><tr><th style="width:24mm">Date</th><th>Urine protein (UPCR)</th><th>Creatinine / eGFR</th><th>C3 / C4</th>'
              '<th>Anti-dsDNA</th><th>Blood pressure</th><th>Prednisone dose</th></tr>' + rows + '</table>'
              + p('Copy these from your results at each visit. A falling urine protein with a steady creatinine is the goal.', 'nh-small'), 'blue')
    qs = f.chklist(['Which class of lupus nephritis do I have, and how much scarring is there?', 'What is my urine protein now, and what is my goal by 6 and 12 months?',
                    'Which medicines am I on, for how long, and which have safety checks?', 'When will my steroid dose go down, and what is the plan to stop it?',
                    'When is my next eye check for hydroxychloroquine?', 'Which vaccines do I need, and which must I avoid?',
                    'What family planning method is safe for me, and when could I plan a pregnancy?', 'Whom do I call for a fever or a flare, and how?'])
    s11 = sec(11, 'My plan <em>in four languages</em>',
              lang4('Take every medicine every day, even when I feel well. Never stop steroids suddenly. Call my team the same day for a fever. Check my urine and blood as scheduled.',
                    'Inumin ang lahat ng gamot araw-araw, kahit maganda ang pakiramdam. Huwag biglang itigil ang steroid. Tawagan agad ang aking team sa araw na magkalagnat. Magpa-check ng ihi at dugo ayon sa iskedyul.',
                    'Imna ang tanan nga tambal matag adlaw, bisan maayo ang pamati. Ayaw kalit hunonga ang steroid. Tawagi dayon ang akong team sa adlaw nga hilantan. Pa-check sa ihi ug dugo sumala sa iskedyul.',
                    'Inuman ke ing eganagang gamot aldo-aldo, uli na man masanting ing pamakiramdam ku. E ke bigla-biglang pundan ing steroid. Tawagan ke ing team ku king aldo a lalagnatan ku. Pa-check ke ing pamanimpan ampong daya ku king iskedyul.'),
              'teal')
    s12 = sec(12, 'Questions to ask <em>at your next visit</em>', qs, 'blue')
    page5 = (s9 + fig('warning', 'Warning signs: call within 1 to 2 days for foamy urine, swelling or high blood pressure; go the same day for fever, little or dark urine, breathlessness or chest pain.',
                      '<b>When to call.</b> Fever on lupus medicines is never “just a cold”.') + s10 + s11 + s12)
    pages = [('What Lupus Does to the Kidneys', page1), ('The Treatment Plan', page2), ('Medicines and Safety', page3),
             ('Pregnancy, Flares and Warning Signs', page4), ('Living Well, My Record and Questions', page5)]
    return m, pages, [refs_b.RB[k] for k in ('LN_KDIGO24', 'LN_ACR24', 'LN_EULAR23', 'LN_HANLY16', 'LN_MARMOR16', 'LN_ACRREPRO20')]


CT.C[SLUG] = dict(
    example=('A composite story: Joy, 23',
             '<p><i>A composite of several patients, with details changed; not a real person.</i> Joy is a call-center agent from Batangas who was diagnosed '
             'with lupus at 21 after months of joint pains and a rash on her cheeks.</p>'
             '<ul><li>She felt fine, but a routine urine test showed <b>protein and red cells</b>, and her urine protein-to-creatinine ratio was <b>2.1 g/g</b>. '
             'Her C3 was low and her anti-dsDNA high.</li>'
             '<li>A <b>kidney biopsy</b> showed <b>class IV</b> lupus nephritis with little scarring: active, but caught early.</li>'
             '<li>She received three days of methylprednisolone, then prednisone tapered over months, with <b>mycophenolate</b>, and continued '
             '<b>hydroxychloroquine</b> and losartan. Her team gave her a family-planning plan and her flu and pneumonia vaccines.</li>'
             '<li>At 6 months her urine protein was 0.9; at 12 months, <b>0.3</b>, with a normal creatinine. Prednisone was down to 5 mg.</li>'
             '<li>When money ran short she almost stopped mycophenolate. She told her doctor instead, switched to a generic, and stayed on plan.</li></ul>'),
    faq=[('I feel well. Why do I still need all these medicines?', 'Inflammation inside the kidney can stay active without symptoms, and stopping early is the most common cause of a flare. Your team lowers doses step by step and will tell you when it is safe to stop each one.'),
         ('Will I need dialysis?', 'Most people who are treated early and stay on their plan keep their kidney function. If the kidneys do fail, dialysis and kidney transplant work well in lupus, and transplant is the preferred choice.'),
         ('Is hydroxychloroquine dangerous for my eyes?', 'Eye damage is uncommon and is found early with yearly eye checks. The benefits for lupus are large, so it is kept unless a real problem is found.'),
         ('Can I get pregnant?', 'Yes, with planning: lupus quiet for at least 6 months, mycophenolate switched to safer medicines first, and care by both your kidney or lupus doctor and an obstetrician.'),
         ('Can herbal medicine or “immune boosters” help?', 'They can stimulate the immune system or harm the kidneys, and some interact with your medicines. Ask your team before taking any.')],
    clin=[('Guideline positions', [
            'KDIGO 2024 LN: HCQ for all unless contraindicated; class III/IV initial therapy = glucocorticoids plus MPAA, low-dose IV CYC, belimumab with MPAA or CYC, or MPAA with a CNI when eGFR is not severely reduced; reduced-dose glucocorticoid regimens favored; MPAA preferred for subsequent therapy; total immunosuppression ≥ 36 months; class V: RASi, BP control, HCQ, immunosuppression for nephrotic-range proteinuria; transplant preferred for kidney failure.',
            'ACR 2024 LN (Sammaritano et al., 2025): therapy framed as continuous; pulse then tapered glucocorticoids plus two additional immunosuppressives (“triple therapy”: MPAA with belimumab or a CNI, or low-dose CYC with belimumab) for 3–5 years in those reaching complete renal response; 28 graded recommendations and 13 good practice statements.',
            'EULAR 2023 SLE: HCQ target 5 mg/kg real body weight/day; maintenance glucocorticoid ≤ 5 mg/day prednisone equivalent and withdrawn when possible; for LN, glucocorticoids with mycophenolate or low-dose IV CYC as anchors, add-on belimumab or a CNI considered.',
            'Response (KDIGO 2024): complete = UPCR < 0.5 g/g within 6–12 months with stable eGFR; partial = ≥ 50% fall in proteinuria (to < 3 g/g if nephrotic) within 6–12 months. Biopsy for persistent proteinuria ≥ 0.5 g/day, active sediment, or unexplained eGFR decline.']),
          ('Practical points (Philippines)', [
            'Registered locally (Philippine FDA, per the site registry, Dec 2026): HCQ (Plaquenil and generics), MMF (CellCept and generics), mycophenolic acid (Myfortic and generics), tacrolimus, cyclophosphamide, belimumab (Benlysta). No local registration found for voclosporin.',
            'Before intensifying: IGRA or TST for latent TB, hepatitis B serology, PJP prophylaxis with high-dose glucocorticoids per local practice, inactivated vaccines (influenza, pneumococcal, hepatitis B), and baseline fundus exam for HCQ (AAO 2016; CKD is a major risk factor for retinopathy, so annual screening may start early).',
            'Cost-driven nonadherence is the most fixable cause of “refractory” disease: check generics, Malasakit Center and PCSO assistance before escalating. Contraception: avoid estrogen-containing methods if aPL positive; stop MPAA ≥ 6 weeks before conception (ACR 2020).'])],
    links=[('guides/lupus-nephritis', 'Lupus nephritis (full guide)'), ('guides/glomerulonephritis', 'Glomerulonephritis'),
           ('guides/calc-sledai', 'SLEDAI calculator'), ('guides/ckd-and-pregnancy', 'CKD and pregnancy')],
    qr=('guides/lupus-nephritis', 'Read the Lupus Nephritis guide'),
    refs=[])
