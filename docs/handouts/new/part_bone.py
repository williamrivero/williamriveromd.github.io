"""Bone loss and height loss in kidney disease: how to push back (December 8, 2026; Dr. Rivero asked for "CKD-associated
osteoporosis and becoming short while on dialysis", then: "Emphasize the pushback against growing short").

One builder for build_bone_handout.py, plus its clinical-usefulness content and references, registered into
docs/handouts/clinical_b (content.C, refs_b.RB) when this module is imported. Kept unpublished (no tile, data/handouts.json
published:false) until Dr. Rivero signs off. Core message: height loss is not "just aging"; patients and teams can push
back (measure height every visit, CKD-MBD labs on target, resistance and posture exercise, enough protein, falls
prevention, timely fracture treatment).

Facts and where they were checked (December 8, 2026, PubMed and the site's own guides):
- KDIGO 2017 CKD-MBD update (Ketteler et al., 2017): BMD testing in G3a-G5D with CKD-MBD and/or osteoporosis risk factors
  when results will change treatment (2B); G5D Ca and P every 1-3 months, PTH every 3-6 months, ALP every 12 months or
  more often when PTH is high; G5D PTH about 2-9x the upper normal limit (2C). Same monitoring as the vitamin D handout.
- Vertebral fractures in hemodialysis: 55.3% of 387 Italian HD patients on quantitative morphometry (Fusaro et al., 2013).
- Height loss as a signal: BHOF Clinician's Guide (LeBoff et al., 2022): vertebral imaging for historical height loss
  of 4 cm (1.5 in) or more, or prospective (measured) loss of 2 cm (0.8 in) or more. Mikula et al. (2017): measured
  height loss of 2, 3, 4 cm had specificity 82, 92, 95% for vertebral fracture.
- Falls: 162 HD patients aged 65+; 47% fell, 1.60 falls per person-year, injuries in 19% of falls (Cook et al., 2006).
- Exercise: Cochrane review, 45 RCTs, 1,863 adults with CKD: better fitness, walking, BP, quality of life
  (Heiwe & Jacobson, 2011). KDIGO 2024 CKD guideline: moderate activity, 150 min/week, as tolerated.
- Protein on dialysis 1.0-1.2 g/kg/day (KDOQI 2020, Ikizler et al.); before dialysis, the dietitian sets a lower amount.
- Denosumab: severe hypocalcemia 41.1% in dialysis women vs 2.0% on oral bisphosphonates (Bird et al., 2024); FDA boxed
  warning January 2024; calcium checks days 3, 7 and 10 and a follow-on plan before stopping (site guide
  ckd-associated-osteoporosis). Oral bisphosphonates generally not started below eGFR about 30-35. Evidence for
  osteoporosis drugs in CKD 3-5D is limited (Cochrane, Hara et al., 2022); European consensus for G4-G5D (Evenepoel
  et al., 2021): treat after the CKD-MBD picture is known.
- Vitamin D positions follow the vitamin D handout (wgmr-vitamin-d-kidney-disease): 25(OH)D is the test, steady D3 doses,
  active vitamin D is a prescription for high PTH, no numeric calcium cap; count calcium from tablets and binders.
- PH brands from the Drug Index (FDA PH registrations): alendronic acid (Aldren 70, Osteomax, Maxlen), risedronate
  (Residron), zoledronic acid (Zologet, Osteomet), denosumab (Prolia, Osenvelt), teriparatide (Forteo, Terijack),
  raloxifene (Anserm), calcitriol (Rocaltrol, Rentrol), alfacalcidol (Medi-Alpha, Philvita Alfa D), cinacalcet
  (Calcipar, Cinacred), sevelamer (Renvela, Fosfamer), calcium carbonate (Calcernate, Calcimate), D3 (D-Cure, Forti-D).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import Form, sec, box, ul, p, two, steps  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'clinical_b'))
import content as CT  # noqa: E402
import refs_b  # noqa: E402
from refs import doi  # noqa: E402

BONE = 'wgmr-ckd-bone-loss-height-loss'
VD = 'wgmr-vitamin-d-kidney-disease'

R = {
 'KDIGO17MBD': 'Ketteler, M., Block, G. A., Evenepoel, P., Fukagawa, M., Herzog, C. A., McCann, L., Moe, S. M., Shroff, R., Tonelli, M. A., Toussaint, N. D., Vervloet, M. G., &amp; Leonard, M. B. (2017). Executive summary of the 2017 KDIGO chronic kidney disease–mineral and bone disorder (CKD-MBD) guideline update: What’s changed and why it matters. <em>Kidney International</em>, <em>92</em>(1), 26–36. ' + doi('10.1016/j.kint.2017.04.006'),
 'FUSARO13': 'Fusaro, M., Tripepi, G., Noale, M., Vajente, N., Plebani, M., Zaninotto, M., Guglielmi, G., Miotto, D., Dalle Carbonare, L., D’Angelo, A., Ciurlino, D., Puggia, R., Miozzo, D., Giannini, S., &amp; Gallieni, M. (2013). High prevalence of vertebral fractures assessed by quantitative morphometry in hemodialysis patients, strongly associated with vascular calcifications. <em>Calcified Tissue International</em>, <em>93</em>(1), 39–47. ' + doi('10.1007/s00223-013-9722-x'),
 'LEBOFF22': 'LeBoff, M. S., Greenspan, S. L., Insogna, K. L., Lewiecki, E. M., Saag, K. G., Singer, A. J., &amp; Siris, E. S. (2022). The clinician’s guide to prevention and treatment of osteoporosis. <em>Osteoporosis International</em>, <em>33</em>(10), 2049–2102. ' + doi('10.1007/s00198-021-05900-y'),
 'MIKULA17': 'Mikula, A. L., Hetzel, S. J., Binkley, N., &amp; Anderson, P. A. (2017). Validity of height loss as a predictor for prevalent vertebral fractures, low bone mineral density, and vitamin D deficiency. <em>Osteoporosis International</em>, <em>28</em>(5), 1659–1665. ' + doi('10.1007/s00198-017-3937-z'),
 'COOK06': 'Cook, W. L., Tomlinson, G., Donaldson, M., Markowitz, S. N., Naglie, G., Sobolev, B., &amp; Jassal, S. V. (2006). Falls and fall-related injuries in older dialysis patients. <em>Clinical Journal of the American Society of Nephrology</em>, <em>1</em>(6), 1197–1204. ' + doi('10.2215/CJN.01650506'),
 'HEIWE11': 'Heiwe, S., &amp; Jacobson, S. H. (2011). Exercise training for adults with chronic kidney disease. <em>Cochrane Database of Systematic Reviews</em>, <em>2011</em>(10), CD003236. ' + doi('10.1002/14651858.CD003236.pub2'),
 'KDIGO24CKD': 'Kidney Disease: Improving Global Outcomes (KDIGO) CKD Work Group. (2024). KDIGO 2024 clinical practice guideline for the evaluation and management of chronic kidney disease. <em>Kidney International</em>, <em>105</em>(4S), S117–S314. ' + doi('10.1016/j.kint.2023.10.018'),
 'IKIZLER20': 'Ikizler, T. A., Burrowes, J. D., Byham-Gray, L. D., Campbell, K. L., Carrero, J.-J., Chan, W., Fouque, D., Friedman, A. N., Ghaddar, S., Goldstein-Fuchs, D. J., Kaysen, G. A., Kopple, J. D., Teta, D., Yee-Moon Wang, A., &amp; Cuppari, L. (2020). KDOQI clinical practice guideline for nutrition in CKD: 2020 update. <em>American Journal of Kidney Diseases</em>, <em>76</em>(3 Suppl 1), S1–S107. ' + doi('10.1053/j.ajkd.2020.05.006'),
 'BIRD24': 'Bird, S. T., Smith, E. R., Gelperin, K., Jung, T. H., Thompson, A., Kambhampati, R., Lyu, H., Zhao, H., Zhao, Y., Zhu, Y., Easley, O., Niak, A., Wernecke, M., Chillarige, Y., Zemskova, M., Kelman, J. A., &amp; Graham, D. J. (2024). Severe hypocalcemia with denosumab among older female dialysis-dependent patients. <em>JAMA</em>, <em>331</em>(6), 491–499. ' + doi('10.1001/jama.2023.28239'),
 'EVENEPOEL21': 'Evenepoel, P., Cunningham, J., Ferrari, S., Haarhaus, M., Javaid, M. K., Lafage-Proust, M.-H., Prieto-Alhambra, D., Torres, P. U., &amp; Cannata-Andia, J. (2021). European consensus statement on the diagnosis and management of osteoporosis in chronic kidney disease stages G4–G5D. <em>Nephrology Dialysis Transplantation</em>, <em>36</em>(1), 42–59. ' + doi('10.1093/ndt/gfaa192'),
 'HARA22': 'Hara, T., Hijikata, Y., &amp; Matsubara, Y. (2022). Effectiveness of pharmacological interventions versus placebo or no treatment for osteoporosis in patients with CKD stages 3–5D: Editorial summary of a Cochrane review. <em>American Journal of Kidney Diseases</em>, <em>80</em>(6), 794–796. ' + doi('10.1053/j.ajkd.2022.05.020'),
}
refs_b.RB.update(R)


def refs(*keys):
    return [refs_b.RB[k] for k in keys]


def _more_guides():
    out = [('guides/ckd-mbd', 'CKD-MBD guide (bone and minerals)'), ('guides/exercise-guide-ckd', 'Exercise guide for CKD'),
           ('guides/physical-activity-sports-ckd', 'Physical activity and sports in CKD'), ('guides/phosphorus-ckd', 'Phosphorus in CKD'),
           ('downloads/wgmr-physical-activity-guide', 'Physical activity handout'), ('downloads/wgmr-phosphorus-food-guide', 'Phosphorus food guide (handout)')]
    if (Path(__file__).resolve().parents[3] / 'downloads' / (VD + '.html')).is_file():  # sibling handout (vitamin D thread, Dec 8 2026)
        out.insert(0, ('downloads/' + VD, 'Vitamin D handout'))
    return out


def builder():
    f = Form('bn')
    m = dict(slug=BONE,
             title='Stand Tall on Dialysis: Bone Loss, Height Loss and How to Push Back',
             doc_title='Bone Loss and Height Loss in Kidney Disease',
             subject='A plain-language guide for Filipino patients with kidney disease and their families on CKD-associated osteoporosis and becoming shorter on dialysis: why bones thin (CKD-MBD: phosphate, FGF23, vitamin D, parathyroid hormone, high- and low-turnover bone), why height is lost (spine compression fractures, stooping, muscle loss), the tests (height at every visit, calcium, phosphate, PTH, alkaline phosphatase, DXA per KDIGO 2017), six things that push back (labs on target, resistance and posture exercise, protein, falls prevention, fast fracture care), and why bone medicines such as denosumab need the CKD-MBD picture first, with Philippine brands and a height tracker.',
             keywords='osteoporosis, CKD-associated osteoporosis, CKD-MBD, renal osteodystrophy, height loss, vertebral fracture, kyphosis, sarcopenia, dialysis, hemodialysis, PTH, secondary hyperparathyroidism, adynamic bone, DXA, denosumab, Prolia, alendronate, falls prevention, resistance exercise, protein, Philippines',
             guide='guides/ckd-associated-osteoporosis',
             more_guides=_more_guides(),
             tools=[('guides/calc-mineral-metabolism-workbench', 'Mineral metabolism workbench (for clinicians)'), ('guides/lab-interpreter-guide', 'Lab Interpreter'),
                    ('drugs/denosumab', 'Denosumab (Drug Index)'), ('drugs/alendronic-acid', 'Alendronic acid (Drug Index)'), ('drugs/calcitriol', 'Calcitriol (Drug Index)')],
             reviewed='December 8, 2026', reviewed_iso='2026-12-08',
             tag='Patient guide · Bone and minerals', tag_color='teal', emoji='🦴',
             hero_title='Stand Tall on Dialysis:<br><em>Bone Loss, Height Loss and How to Push Back</em>',
             hero_sub='Getting shorter is not “just age”. It is often a quiet spine fracture, and most of it can be slowed.<br><em>Ask to have your height measured at every visit.</em>',
             stats=[('1 in 2', 'people on hemodialysis had a spine fracture on X-ray in one study'), ('2 cm', 'measured height loss: ask for a spine X-ray'),
                    ('6', 'things you and your team can do to push back')])

    why = steps([
        '<b>Phosphate builds up.</b> Weak kidneys cannot remove the phosphate from food. The bones release a hormone, <b>FGF23</b> (fibroblast growth factor 23), to push it out.',
        '<b>Active vitamin D falls.</b> FGF23 and the damaged kidney make less <b>calcitriol</b>, so the gut absorbs less calcium.',
        '<b>The parathyroid glands overwork.</b> Low calcium and high phosphate drive up <b>parathyroid hormone (PTH)</b>: this is <b>secondary hyperparathyroidism</b>. High PTH pulls calcium out of bone, and bone turns over too fast.',
        '<b>Too low is also bad.</b> When PTH is pushed down too far, bone stops renewing (<b>low-turnover or adynamic bone</b>) and old, brittle bone cracks easily.',
        '<b>Add the usual risks:</b> age, menopause, steroid medicines, diabetes, smoking, sitting all day, and eating too little protein.'])
    page1 = (sec(1, 'Why kidney disease <em>thins the bones</em>',
                 p('Doctors call it <b>CKD-MBD</b> (chronic kidney disease–mineral and bone disorder). The kidneys, bones, parathyroid glands and blood vessels are one system; when the kidneys fail, the others are pulled out of balance:') + why
                 + p('The calcium that leaves the bone can settle in the blood vessels instead. Keeping phosphate and PTH on target protects <b>both</b> the bones and the heart.', 'nh-small'), divider=False))

    shrink = ('<table class="nh-tbl"><tr><th style="width:40mm">Why height is lost</th><th>What happens</th><th style="width:52mm">What pushes back</th></tr>'
              '<tr><td class="lbl">Spine compression fractures</td><td>A weak vertebra (spine bone) slowly collapses, often after a cough, a lift or a small fall. Many feel like ordinary <b>“lumbago”</b>; some cause no pain at all.</td><td>Height checks, spine X-ray, a bone plan after the first fracture</td></tr>'
              '<tr class="alt"><td class="lbl">Stooping (kyphosis)</td><td>Several collapsed vertebrae tilt the upper back forward: the “hunch”. Breathing and balance get harder.</td><td>Posture and back-extension exercises</td></tr>'
              '<tr><td class="lbl">Muscle loss (sarcopenia)</td><td>Low protein, inflammation and sitting through dialysis shrink the back and leg muscles that hold the body upright.</td><td>Resistance exercise and enough protein</td></tr>'
              '<tr class="alt"><td class="lbl">Soft, poorly built bone</td><td>Uncontrolled PTH, low vitamin D or very low bone turnover (renal osteodystrophy) make the bone itself weak.</td><td>CKD-MBD labs on target</td></tr></table>')
    signal = box('amber', 'When height loss is a warning sign', ul([
        'You have lost <b>4 cm (about 1½ inches)</b> or more from your tallest adult height, <b>or</b>',
        'Your clinic measures a loss of <b>2 cm (about ¾ inch)</b> or more (LeBoff et al., 2022).',
        'Then ask for a <b>side X-ray of the spine</b>. A hidden spine fracture means a high risk of the next one, and treatment can lower it.']))
    page1 += sec(2, 'How people <em>become shorter</em>',
                 p('In one study of 387 people on hemodialysis, <b>55%</b> had at least one spine fracture on X-ray (Fusaro et al., 2013). Most did not know it.') + shrink + signal, 'amber')

    plan = steps([
        '<b>Measure your height at every visit.</b> Shoes and slippers off, heels, back and head against the wall, eyes straight ahead. Write it in the tracker (section 9).',
        '<b>Keep your CKD-MBD labs on target.</b> Take phosphate binders <b>with meals</b>, keep dialysis sessions full, and bring your calcium, phosphate and PTH results to every visit.',
        '<b>Lift something, 2 to 3 times a week.</b> Resistance and posture exercise keep the spine muscles strong (section 5).',
        '<b>Eat enough protein.</b> On dialysis, protein is lost with every session. Muscle needs it, and so does bone (section 6).',
        '<b>Prevent falls.</b> Most hip and wrist fractures start with a fall (section 8).',
        '<b>Treat a fracture fast, then prevent the next.</b> Sudden back pain or a new hunch needs a check, not just pain relievers. After any fracture, ask: <b>“What is my bone plan?”</b>'], 'teal')
    page2 = sec(3, 'The pushback plan: <em>6 things that keep you tall</em>', plan
                + p('None of these needs a new medicine. They work best together, and they protect the heart and muscles too.', 'nh-small'), 'teal', divider=False)

    tests = ('<table class="nh-tbl"><tr><th style="width:46mm">Test</th><th>Why</th><th style="width:44mm">How often on dialysis*</th></tr>'
             '<tr><td class="lbl">Height</td><td>The cheapest early warning of spine fractures.</td><td>Every visit</td></tr>'
             '<tr class="alt"><td class="lbl">Calcium and phosphate</td><td>The two minerals that build bone and that the kidneys no longer balance.</td><td>Every 1 to 3 months</td></tr>'
             '<tr><td class="lbl">PTH (parathyroid hormone)</td><td>Too high wears bone out; too low makes it brittle. Your doctor aims for a middle range, about 2 to 9 times the upper normal limit on dialysis.</td><td>Every 3 to 6 months</td></tr>'
             '<tr class="alt"><td class="lbl">Alkaline phosphatase (ALP)</td><td>Rises when bone turns over fast.</td><td>Yearly, or more often if PTH is high</td></tr>'
             '<tr><td class="lbl">25(OH)D (vitamin D stores)</td><td>Low stores are corrected with vitamin D3 (see the vitamin D handout).</td><td>As your doctor advises</td></tr>'
             '<tr class="alt"><td class="lbl">DXA bone density scan</td><td>Measures bone strength risk; done when the result will change your treatment.</td><td>When advised</td></tr>'
             '<tr><td class="lbl">Side X-ray of the spine</td><td>Finds silent compression fractures.</td><td>Height loss or new back pain</td></tr></table>'
             + p('*Kidney guideline schedule for stage 5 and dialysis (KDIGO, Ketteler et al., 2017). Before dialysis, the labs are checked less often.', 'nh-small'))
    page2 += sec(4, 'The tests that <em>catch it early</em>', tests, 'blue')

    move = two(box('green', 'Do, as your team allows', ul([
                   '<b>Sit-to-stand</b> from a monobloc chair, 10 times, arms crossed.',
                   '<b>Wall stand:</b> heels, back and head on the wall for 1 minute, chin tucked.',
                   '<b>Shoulder-blade squeeze</b> and <b>chin tucks</b>, 10 each, a few times a day.',
                   '<b>Light weights or water bottles</b>, or a resistance band, 2 to 3 days a week.',
                   '<b>Balance:</b> heel-to-toe walk along the kitchen counter; stand on one foot holding on.',
                   '<b>Walk</b> most days, working up to about 150 minutes a week (KDIGO, 2024).',
                   'Ask about <b>pedaling or leg exercises during dialysis</b>.'])),
               box('amber', 'Avoid if your bones are weak', ul([
                   '<b>Sit-ups, toe touches</b> and deep forward bends: they squeeze the front of the spine bones.',
                   '<b>Bending and twisting</b> to lift a heavy pail or sack: bend the knees, keep the load close.',
                   '<b>Jumping</b> or high-impact moves after a spine fracture.',
                   'No weights strapped on, or pressure over, your <b>fistula arm</b>.',
                   'Exercise on the day after dialysis, or before your session, not when dizzy after it.'])))
    page3 = sec(5, 'Exercise for a <em>straight back</em>',
                p('Regular exercise improves fitness, walking and quality of life in kidney disease (Heiwe &amp; Jacobson, 2011). For height, the goal is <b>strong back extensor muscles</b> that hold the spine upright, plus balance so you do not fall.') + move, 'green', divider=False)

    food = ul([
        '<b>Protein on dialysis:</b> about <b>1.0 to 1.2 g per kg</b> of body weight a day (KDOQI, Ikizler et al., 2020). A 60 kg person needs about 60 to 72 g: for example, 2 eggs, a palm-size piece of fish or chicken at lunch and at dinner, and the rest from rice and vegetables.',
        '<b>Before dialysis</b>, protein is usually limited to protect the kidneys. Your dietitian sets the amount; do not cut or add on your own.',
        '<b>Choose fresh over processed:</b> fish (bangus, galunggong, tilapia), chicken, egg whites. Hotdog, longganisa, corned beef, cheese spreads, instant noodles and dark cola carry phosphate additives that weaken bone.',
        '<b>Take your phosphate binder with the meal</b>, not after.',
        '<b>Calcium:</b> do not add calcium tablets on your own. Count every tablet: calcium carbonate binders (Calcernate, Calcimate) and calcium plus D3 products all add calcium, and too much ends up in the blood vessels.',
        '<b>Vitamin D:</b> vitamin D3 (cholecalciferol, such as D-Cure or Forti-D) refills low stores; <b>active vitamin D</b> (calcitriol such as Rocaltrol or Rentrol; alfacalcidol such as Medi-Alpha) is a prescription to control PTH, not a supplement. The vitamin D handout explains both.'])
    page3 += sec(6, 'Food for bones <em>and muscles</em>', food, 'green')

    meds = ('<table class="nh-tbl"><tr><th style="width:42mm">Medicine (PH brands)</th><th>What it does</th><th style="width:62mm">With advanced CKD or dialysis</th></tr>'
            '<tr><td class="lbl">Alendronic acid (Aldren 70, Osteomax), risedronate (Residron)</td><td>Slows bone breakdown (bisphosphonate tablets).</td><td>Usually <b>not started</b> when kidney function (eGFR) is below about 30 to 35. May worsen low-turnover bone.</td></tr>'
            '<tr class="alt"><td class="lbl">Zoledronic acid (Zologet, Osteomet)</td><td>Yearly bisphosphonate drip.</td><td>Usually avoided: can injure the kidneys and drop calcium.</td></tr>'
            '<tr><td class="lbl">Denosumab (Prolia, Osenvelt)</td><td>Injection every 6 months that stops bone breakdown.</td><td><b>Boxed warning:</b> in women on dialysis, <b>41%</b> had severe low calcium, versus 2% on bisphosphonate tablets (Bird et al., 2024). Only after the CKD-MBD picture is known, with calcium checks after each dose. <b>Never stop it without a plan</b>: spine fractures can rebound.</td></tr>'
            '<tr class="alt"><td class="lbl">Teriparatide (Forteo, Terijack)</td><td>Daily injection that builds new bone.</td><td>Specialist use, sometimes for low-turnover bone.</td></tr>'
            '<tr><td class="lbl">Raloxifene (Anserm)</td><td>Tablet for women after menopause.</td><td>Occasionally used; raises the risk of blood clots.</td></tr></table>')
    first = box('teal', 'Get the CKD-MBD picture first', ul([
        'Before any bone medicine, your team checks <b>calcium, phosphate, PTH, ALP and vitamin D</b>, and gets PTH into range with binders, vitamin D3, active vitamin D or <b>cinacalcet (Calcipar, Cinacred)</b>.',
        'Whether bone turnover is too fast or too slow decides <b>which</b> medicine helps and which harms. Rarely, a small bone biopsy is needed to know.',
        'Studies of these medicines in advanced CKD are few (Hara et al., 2022), so the choice is made with you, one person at a time (Evenepoel et al., 2021).']))
    page4 = sec(7, 'Bone medicines: <em>picture first, then the drug</em>', meds + first, 'red', divider=False)

    falls = two(ul([
        '<b>After dialysis:</b> sit up, then sit on the edge, then stand. Wait for the dizziness to pass; have someone walk with you.',
        '<b>At home:</b> a night light on the way to the CR, a grab bar and a rubber mat in the shower, no loose rugs or cords, things you use often at waist height.',
        '<b>Footwear:</b> closed-back shoes or rubber-soled slippers; no worn, slippery tsinelas on wet floors.']),
        ul([
        '<b>Eyes:</b> have your glasses checked once a year.',
        '<b>Medicines:</b> sleeping pills, some antihistamines and too much blood pressure medicine cause falls. Ask your doctor to review them.',
        '<b>Use a cane or walker</b> if you were told to; it is not a sign of weakness.',
        '<b>Tell your team about every fall</b>, even without injury.']))
    page4 += sec(8, 'Prevent the fall, <em>prevent the fracture</em>',
                 p('In a study of people 65 and older on hemodialysis, <b>almost half fell within a year</b>, and 1 in 5 falls caused an injury (Cook et al., 2006).') + falls, 'amber')

    rows = ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % f.i('t') for _ in range(7)) for _ in range(6))
    tracker = (f.line('My tallest adult height (cm):', 'tall')
               + p('<b>My goal:</b> stay within 2 cm of my height today. Bring this page to every visit.', 'nh-small')
               + '<table class="nh-tbl"><tr><th>Date</th><th>Height (cm)</th><th>Calcium</th><th>Phosphate</th><th>PTH</th><th>ALP</th><th>Falls since last visit</th></tr>'
               + rows + '</table>')
    page5 = (sec(9, 'My height and <em>bone tracker</em>', tracker, 'green', divider=False)
             + box('red', 'See your doctor the same day, or go to the emergency room', ul([
                 '<b>Sudden back pain</b> after a fall, a lift or even a cough, or a <b>new hunch</b>.',
                 '<b>Hip or groin pain after a fall</b>, or you cannot stand or walk: go to the emergency room.',
                 'After a denosumab injection: <b>tingling around the mouth or fingers, muscle cramps or spasms</b>, or a seizure. These are signs of low calcium: go to the emergency room.'])))
    pages = [('Why Bones Thin and Height Is Lost', page1), ('The Pushback Plan and Tests', page2),
             ('Exercise and Food', page3), ('Bone Medicines and Falls', page4), ('My Tracker and Warning Signs', page5)]
    return m, pages, refs('KDIGO17MBD', 'FUSARO13', 'LEBOFF22', 'MIKULA17', 'COOK06', 'HEIWE11', 'KDIGO24CKD', 'IKIZLER20',
                          'BIRD24', 'EVENEPOEL21', 'HARA22')


CT.C[BONE] = dict(
    example=('A worked example: Aling Nena, 66',
             '<p>Nena, a retired market vendor from Bulacan, has been on hemodialysis for four years. Her daughter noticed her blouses were getting longer. At clinic she measured <b>3 cm shorter</b> than a year ago, and her PTH had been high for months because she often skipped her binder.</p>'
             '<ul><li>A <b>side X-ray of the spine</b> showed two old compression fractures she had called “lumbago”.</li>'
             '<li>Her team took the binder with every meal seriously, refilled low vitamin D with D3, and used <b>cinacalcet</b> to bring PTH into range before talking about a bone medicine.</li>'
             '<li>She started <b>sit-to-stands, wall stands and a resistance band</b> three times a week, added an egg and a piece of fish a day, and put a night light and a grab bar in the CR.</li>'
             '<li>A year later her height had not changed, and she had not fallen.</li></ul>'),
    numbers=[('My tallest adult height and my height today', 'cm'), ('My calcium and phosphate', 'value and date'), ('My PTH', 'value and target range'), ('My last spine X-ray or DXA', 'date and result')],
    teach=['Why do kidney problems weaken the bones?', 'Why is getting shorter a warning sign?', 'Which two exercises can I do at home for my back?',
           'Why should I not add calcium tablets on my own?', 'Why does my doctor check my labs before a bone medicine?'],
    faq=[('Is getting shorter just part of aging?', 'A little height is lost with age, but 2 cm measured at clinic or 4 cm from your tallest height is a reason to look for a spine fracture.'),
         ('Should I take calcium tablets for my bones?', 'Not on your own. On dialysis, extra calcium can end up in the blood vessels. Your team counts the calcium in your binders and vitamins.'),
         ('Is exercise safe if my bones are weak?', 'Yes, the right kind: posture, resistance and balance exercises. Avoid sit-ups, toe touches and lifting with a twist.'),
         ('Can I take Prolia (denosumab) like my friend?', 'Only if your nephrologist plans it: on dialysis it can drop calcium dangerously, and the CKD-MBD labs must be on target first.')],
    clin=[('Guideline positions', [
            'KDIGO 2017 CKD-MBD (Ketteler et al., 2017): BMD testing in CKD G3a–G5D with evidence of CKD-MBD and/or osteoporosis risk factors when results will affect treatment (2B); bone biopsy is reasonable when turnover would change management; G5D calcium and phosphate every 1–3 months, PTH every 3–6 months, ALP every 12 months or more often with high PTH; G5D PTH approximately 2–9 times the upper normal limit (2C).',
            'Height: BHOF Clinician’s Guide (LeBoff et al., 2022): vertebral imaging for historical height loss of 4 cm or more, or prospective loss of 2 cm or more. Measured loss of 2, 3 and 4 cm had specificity 82%, 92% and 95% for vertebral fracture (Mikula et al., 2017). Prevalent vertebral fracture 55.3% in 387 HD patients by quantitative morphometry (Fusaro et al., 2013).',
            'Denosumab: severe hypocalcemia 41.1% vs 2.0% with oral bisphosphonates in older dialysis-dependent women (Bird et al., 2024); FDA boxed warning, January 2024. Correct CKD-MBD first, cover with calcium and active vitamin D, check calcium around days 3, 7 and 10, and document a follow-on antiresorptive before stopping.']),
          ('Practical points', [
            'Sequence (European consensus G4–G5D, Evenepoel et al., 2021): stage, define turnover (PTH trend, bone-specific ALP), correct mineral metabolism and SHPT, then choose antiresorptive for high turnover or anabolic for low turnover; avoid potent antiresorptives in suspected adynamic bone. Fracture evidence in CKD 3–5D is limited (Cochrane; Hara et al., 2022).',
            'Oral bisphosphonates are generally not started below eGFR about 30–35 mL/min/1.73 m²; zoledronate is avoided in advanced CKD.',
            'Non-drug measures: resistance, back-extension and balance training (Heiwe &amp; Jacobson, 2011; KDIGO 2024, 150 min/week as tolerated), protein 1.0–1.2 g/kg/day on dialysis (KDOQI 2020), falls review (1.60 falls per person-year in HD patients 65+, Cook et al., 2006), including sedatives and post-dialysis hypotension.'])],
    links=[('guides/ckd-associated-osteoporosis', 'CKD-associated osteoporosis (clinician guide)'), ('guides/ckd-mbd', 'CKD-MBD guide'),
           ('guides/vitamin-d-philippines-kidney-disease', 'Vitamin D guide'), ('guides/exercise-guide-ckd', 'Exercise guide for CKD'),
           ('drugs/denosumab', 'Drug Index: denosumab')],
    qr=('guides/ckd-associated-osteoporosis', 'Read the CKD-associated osteoporosis guide'),
    refs=[])
