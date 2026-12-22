"""Intermittent fasting for weight loss and longevity, with a kidney lens (December 8, 2026; Dr. Rivero asked: "Add a
handout discussing about intermittent fasting for weight loss and longevity").

One builder for build_if_handout.py, plus its clinical-usefulness content and references, registered into
docs/handouts/clinical_b (content.C, refs_b.RB) when this module is imported. Kept unpublished (data/handouts.json
published:false) until Dr. Rivero signs off. Core message: fasting is a tool for eating less, not magic; for kidney
patients it needs a plan first, and some people need a "pass" (cover: "The Kitchen Curfew").

Facts and where they were checked (December 8, 2026, PubMed):
- Weight: Liu et al. 2022 NEJM (139 adults with obesity, TRE 8 am-4 pm + calorie restriction vs calorie restriction
  alone, 12 months: -8.0 vs -6.3 kg, difference -1.8 kg, P = 0.11). Lin et al. 2023 Ann Intern Med (90 adults, noon-8 pm
  TRE without counting vs 25% calorie restriction vs control, 12 months: -4.61 and -5.42 kg vs control, TRE vs CR
  not different; both cut about 400 kcal/day). Lowe et al. 2020 TREAT (116 adults, 16:8 for 12 weeks: -0.94 vs -0.68 kg,
  no difference; more appendicular lean mass lost). Trepanowski et al. 2017 (100 adults, alternate-day fasting vs daily
  calorie restriction 1 year: -6.0% vs -5.3%; dropout 38% vs 29%; LDL +11.5 mg/dL with ADF). Semnani-Azad et al. 2025 BMJ
  network meta-analysis (99 RCTs, 6,582 adults): all IF and CER beat ad libitum; only ADF beat CER (-1.29 kg, moderate
  certainty); in trials of 24 weeks or more, no IF strategy beat CER.
- Longevity: CALERIE (Kraus et al. 2019): 2 years, 11.9% calorie reduction achieved (25% prescribed), -7.5 kg, 71% fat;
  lower LDL, BP, CRP, better insulin sensitivity. Waziry et al. 2023: slower DunedinPACE (small effect), no change in
  PhenoAge/GrimAge clocks. Mattison et al. 2017: calorie restriction improved health and survival in rhesus monkeys
  (NIA + Wisconsin reconciled). de Cabo &amp; Mattson 2019 NEJM review (metabolic switching). No human lifespan trial.
- Kidney/diabetes safety: Corley et al. 2018 (5:2 in type 2 diabetes on glucose-lowering drugs: hypoglycemia RR 2.05
  despite dose reduction). Gifford et al. 1989 (ESRD: hyperkalemia after 16 h fasting, from low insulin). Nowicki &amp;
  Miszczak-Kuban 2002 (anuric HD, 18-h fast: K +0.6 mmol/L placebo, +1.2 with nadolol). Boobes et al. 2024 RaK consensus
  (Ramadan and kidney disease: individual risk assessment; advanced CKD, dialysis and recent transplant high risk).
  Hassanein et al. 2022 IDF-DAR guidelines (break the fast if glucose < 70 mg/dL or > 300 mg/dL; pre-Ramadan review).
- Protein: KDOQI 2020 (Ikizler et al.): 0.55-0.6 g/kg/day (or 0.28-0.43 with keto-analogs) in CKD 3-5 not on dialysis,
  metabolically stable; 1.0-1.2 g/kg/day on dialysis.
- PH brands from the Drug Index (FDA PH registrations, checked in drugs/*.html Dec 8 2026): dapagliflozin (Forxiga),
  empagliflozin (Jardiance), gliclazide (Diamicron MR), glimepiride (Solosa), tacrolimus (Prograf, Advagraf),
  semaglutide (Ozempic, Wegovy, Rybelsus), tirzepatide (Mounjaro).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import Form, sec, box, ul, p, two, steps  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'clinical_b'))
import content as CT  # noqa: E402
import refs_b  # noqa: E402
from refs import doi  # noqa: E402
import if_figure  # noqa: E402

IF = 'rcm-intermittent-fasting-kidney'

R = {
 'IF_LIU22': 'Liu, D., Huang, Y., Huang, C., Yang, S., Wei, X., Zhang, P., Guo, D., Lin, J., Xu, B., Li, C., He, H., He, J., Liu, S., Shi, L., Xue, Y., &amp; Zhang, H. (2022). Calorie restriction with or without time-restricted eating in weight loss. <em>New England Journal of Medicine</em>, <em>386</em>(16), 1495–1504. ' + doi('10.1056/NEJMoa2114833'),
 'IF_LIN23': 'Lin, S., Cienfuegos, S., Ezpeleta, M., Gabel, K., Pavlou, V., Mulas, A., Chakos, K., McStay, M., Wu, J., Tussing-Humphreys, L., Alexandria, S. J., Sanchez, J., Unterman, T., &amp; Varady, K. A. (2023). Time-restricted eating without calorie counting for weight loss in a racially diverse population: A randomized controlled trial. <em>Annals of Internal Medicine</em>, <em>176</em>(7), 885–895. ' + doi('10.7326/M23-0052'),
 'IF_LOWE20': 'Lowe, D. A., Wu, N., Rohdin-Bibby, L., Moore, A. H., Kelly, N., Liu, Y. E., Philip, E., Vittinghoff, E., Heymsfield, S. B., Olgin, J. E., Shepherd, J. A., &amp; Weiss, E. J. (2020). Effects of time-restricted eating on weight loss and other metabolic parameters in women and men with overweight and obesity: The TREAT randomized clinical trial. <em>JAMA Internal Medicine</em>, <em>180</em>(11), 1491–1499. ' + doi('10.1001/jamainternmed.2020.4153'),
 'IF_TREP17': 'Trepanowski, J. F., Kroeger, C. M., Barnosky, A., Klempel, M. C., Bhutani, S., Hoddy, K. K., Gabel, K., Freels, S., Rigdon, J., Rood, J., Ravussin, E., &amp; Varady, K. A. (2017). Effect of alternate-day fasting on weight loss, weight maintenance, and cardioprotection among metabolically healthy obese adults: A randomized clinical trial. <em>JAMA Internal Medicine</em>, <em>177</em>(7), 930–938. ' + doi('10.1001/jamainternmed.2017.0936'),
 'IF_SEMNANI25': 'Semnani-Azad, Z., Khan, T. A., Chiavaroli, L., Chen, V., Bhatt, H. A., Chen, A., Chiang, N., Oguntala, J., Kabisch, S., Lau, D. C. W., Wharton, S., Sharma, A. M., Harris, L., Leiter, L. A., Hill, J. O., Hu, F. B., Lean, M. E. J., Kahleová, H., Rahelic, D., … Sievenpiper, J. L. (2025). Intermittent fasting strategies and their effects on body weight and other cardiometabolic risk factors: Systematic review and network meta-analysis of randomised clinical trials. <em>BMJ</em>, <em>389</em>, e082007. ' + doi('10.1136/bmj-2024-082007'),
 'IF_KRAUS19': 'Kraus, W. E., Bhapkar, M., Huffman, K. M., Pieper, C. F., Krupa Das, S., Redman, L. M., Villareal, D. T., Rochon, J., Roberts, S. B., Ravussin, E., Holloszy, J. O., Fontana, L., &amp; CALERIE Investigators. (2019). 2 years of calorie restriction and cardiometabolic risk (CALERIE): Exploratory outcomes of a multicentre, phase 2, randomised controlled trial. <em>The Lancet Diabetes &amp; Endocrinology</em>, <em>7</em>(9), 673–683. ' + doi('10.1016/S2213-8587(19)30151-2'),
 'IF_WAZIRY23': 'Waziry, R., Ryan, C. P., Corcoran, D. L., Huffman, K. M., Kobor, M. S., Kothari, M., Graf, G. H., Kraus, V. B., Kraus, W. E., Lin, D. T. S., Pieper, C. F., Ramaker, M. E., Bhapkar, M., Das, S. K., Ferrucci, L., Hastings, W. J., Kebbe, M., Parker, D. C., Racette, S. B., … Belsky, D. W. (2023). Effect of long-term caloric restriction on DNA methylation measures of biological aging in healthy adults from the CALERIE trial. <em>Nature Aging</em>, <em>3</em>(3), 248–257. ' + doi('10.1038/s43587-022-00357-y'),
 'IF_MATTISON17': 'Mattison, J. A., Colman, R. J., Beasley, T. M., Allison, D. B., Kemnitz, J. W., Roth, G. S., Ingram, D. K., Weindruch, R., de Cabo, R., &amp; Anderson, R. M. (2017). Caloric restriction improves health and survival of rhesus monkeys. <em>Nature Communications</em>, <em>8</em>, 14063. ' + doi('10.1038/ncomms14063'),
 'IF_DECABO19': 'de Cabo, R., &amp; Mattson, M. P. (2019). Effects of intermittent fasting on health, aging, and disease. <em>New England Journal of Medicine</em>, <em>381</em>(26), 2541–2551. ' + doi('10.1056/NEJMra1905136'),
 'IF_CORLEY18': 'Corley, B. T., Carroll, R. W., Hall, R. M., Weatherall, M., Parry-Strong, A., &amp; Krebs, J. D. (2018). Intermittent fasting in type 2 diabetes mellitus and the risk of hypoglycaemia: A randomized controlled trial. <em>Diabetic Medicine</em>, <em>35</em>(5), 588–594. ' + doi('10.1111/dme.13595'),
 'IF_GIFFORD89': 'Gifford, J. D., Rutsky, E. A., Kirk, K. A., &amp; McDaniel, H. G. (1989). Control of serum potassium during fasting in patients with end-stage renal disease. <em>Kidney International</em>, <em>35</em>(1), 90–94. ' + doi('10.1038/ki.1989.12'),
 'IF_NOWICKI02': 'Nowicki, M., &amp; Miszczak-Kuban, J. (2002). Nonselective beta-adrenergic blockade augments fasting hyperkalemia in hemodialysis patients. <em>Nephron</em>, <em>91</em>(2), 222–227. ' + doi('10.1159/000058396'),
 'IF_BOOBES24': 'Boobes, Y., Afandi, B., AlKindi, F., Tarakji, A., Al Ghamdi, S. M., Alrukhaimi, M., Hassanein, M., AlSahow, A., Said, R., Alsaid, J., Alsuwaida, A. O., Al Obaidli, A. A. K., Alketbi, L. B., Boubes, K., Attallah, N., Al Salmi, I. S., Abdelhamid, Y. M., Bashir, N. M., Aburahma, R. M. Y., … Al-Hakim, M. R. (2024). Consensus recommendations on fasting during Ramadan for patients with kidney disease: Review of available evidence and a call for action (RaK Initiative). <em>BMC Nephrology</em>, <em>25</em>(1), 84. ' + doi('10.1186/s12882-024-03516-y'),
 'IF_IDFDAR22': 'Hassanein, M., Afandi, B., Yakoob Ahmedani, M., Mohammad Alamoudi, R., Alawadi, F., Bajaj, H. S., Basit, A., Bennakhi, A., El Sayed, A. A., Hamdy, O., Hanif, W., Jabbar, A., Kleinebreil, L., Lessan, N., Shaltout, I., Mohamad Wan Bebakar, W., Abdelgadir, E., Abdo, S., Al Ozairi, E., … Binte Zainudin, S. (2022). Diabetes and Ramadan: Practical guidelines 2021. <em>Diabetes Research and Clinical Practice</em>, <em>185</em>, 109185. ' + doi('10.1016/j.diabres.2021.109185'),
 'KDIGO24CKD': 'Kidney Disease: Improving Global Outcomes (KDIGO) CKD Work Group. (2024). KDIGO 2024 clinical practice guideline for the evaluation and management of chronic kidney disease. <em>Kidney International</em>, <em>105</em>(4S), S117–S314. ' + doi('10.1016/j.kint.2023.10.018'),
 'IKIZLER20': 'Ikizler, T. A., Burrowes, J. D., Byham-Gray, L. D., Campbell, K. L., Carrero, J.-J., Chan, W., Fouque, D., Friedman, A. N., Ghaddar, S., Goldstein-Fuchs, D. J., Kaysen, G. A., Kopple, J. D., Teta, D., Yee-Moon Wang, A., &amp; Cuppari, L. (2020). KDOQI clinical practice guideline for nutrition in CKD: 2020 update. <em>American Journal of Kidney Diseases</em>, <em>76</em>(3 Suppl 1), S1–S107. ' + doi('10.1053/j.ajkd.2020.05.006'),
}
refs_b.RB.update(R)


def refs(*keys):
    return [refs_b.RB[k] for k in keys]


def builder():
    f = Form('if')
    m = dict(slug=IF,
             title='Intermittent Fasting: Weight, Longevity and Your Kidneys',
             doc_title='Intermittent Fasting and Kidney Disease',
             subject='A plain-language guide for Filipino patients and families on intermittent fasting (16:8 time-restricted eating, 5:2, alternate-day fasting, Ramadan and Lenten fasts) for weight loss and longevity: what happens in the body during a fast, what the trials show (it works about as well as eating less every day; longevity gains are proven in animals, not people), who should not fast or needs a plan first (dialysis, advanced CKD, insulin and sulfonylureas, SGLT2 inhibitors, transplant medicines, pregnancy, frailty), a kidney-safe way to try it, a Filipino plate for the eating window, and when to stop a fast.',
             keywords='intermittent fasting, time-restricted eating, 16:8, 5:2 diet, alternate-day fasting, calorie restriction, weight loss, longevity, CALERIE, chronic kidney disease, CKD, dialysis, kidney transplant, hypoglycemia, sulfonylurea, insulin, SGLT2 inhibitor, ketoacidosis, hyperkalemia, potassium, dehydration, uric acid, gout, kidney stones, protein, sarcopenia, Ramadan, Philippines, Filipino food',
             guide='guides/ketogenic-chrononutrition-ckd',
             more_guides=[('guides/obesity-ckd', 'Obesity and CKD'), ('guides/glp1-ozempic-ckd', 'GLP-1 medicines (Ozempic) and CKD'),
                          ('guides/filipino-diabetic-diet', 'Filipino diabetic diet'), ('guides/gout-uric-acid', 'Gout and uric acid'),
                          ('downloads/rcm-sick-day-medicine-card', 'Sick-day medicine card (handout)'),
                          ('downloads/rcm-potassium-food-guide', 'Potassium food guide (handout)'),
                          ('downloads/rcm-physical-activity-guide', 'Physical activity handout')],
             tools=[('guides/calc-ckd-nutrition-rx', 'Nutrition Rx calculator'), ('guides/calc-sarcopenia-sarcf', 'Sarcopenia (SARC-F) check'),
                    ('drugs/dapagliflozin', 'Dapagliflozin (Drug Index)'), ('drugs/gliclazide', 'Gliclazide (Drug Index)')],
             reviewed='December 8, 2026', reviewed_iso='2026-12-08',
             tag='Patient guide · Nutrition', tag_color='green', emoji='⏰',
             hero_title='Intermittent Fasting:<br><em>Weight, Longevity and Your Kidneys</em>',
             hero_sub='Fasting can help you eat less. It is not magic, and with kidney disease it needs a plan.<br><em>Talk to your doctor before your first fast.</em>',
             stats=[('≈ same', 'weight loss as eating less every day, in year-long trials'), ('2×', 'more low-sugar episodes in fasting people on diabetes pills or insulin'),
                    ('0', 'human trials proving fasting makes you live longer')])

    kinds = ('<table class="nh-tbl"><tr><th style="width:44mm">Type</th><th>What you do</th><th style="width:52mm">Filipino example</th></tr>'
             '<tr><td class="lbl">Overnight fast (12:12)</td><td>Eat within 12 hours, fast 12, mostly while asleep.</td><td>Hapunan by 7 pm, almusal at 7 am, no midnight merienda</td></tr>'
             '<tr class="alt"><td class="lbl">Time-restricted eating (14:10, 16:8)</td><td>Eat only within 8 to 10 hours of the day; water during the rest.</td><td>Eat from 8 am to 4 pm, or from 10 am to 6 pm</td></tr>'
             '<tr><td class="lbl">5:2</td><td>Eat normally 5 days; on 2 days eat about 500 to 600 kcal.</td><td>Two light days a week: egg, fish, vegetables, little rice</td></tr>'
             '<tr class="alt"><td class="lbl">Alternate-day fasting</td><td>Very little food every other day.</td><td>The hardest to keep; many people quit</td></tr>'
             '<tr><td class="lbl">Religious fasting</td><td>No food or drink from dawn to sunset (Ramadan), or smaller meals on set days.</td><td>Ramadan for Filipino Muslims; Ash Wednesday and Good Friday</td></tr></table>')
    page1 = sec(1, 'What intermittent fasting <em>is</em>',
                p('Intermittent fasting means you change <b>when</b> you eat: long gaps without food, and a shorter time for meals. Many Filipinos already do a version of it, by skipping almusal or eating a late hapunan. What matters for your health is <b>what and how much</b> you eat in the window, and whether your medicines and kidneys can handle the gaps.') + kinds, divider=False)

    body = steps([
        '<b>After a meal (0 to 4 hours):</b> insulin rises. It moves sugar <b>and potassium</b> into the cells and tells the body to store fat.',
        '<b>Between meals (4 to 12 hours):</b> insulin falls; the liver releases its stored sugar (glycogen).',
        '<b>Longer fasts (12 to 18 hours or more):</b> the glycogen runs low and the body switches to <b>burning stored fat</b>, which makes <b>ketones</b>. This “metabolic switch” is why fasting gets attention (de Cabo &amp; Mattson, 2019).',
        '<b>Very long fasts (days):</b> the body starts breaking down <b>muscle</b> for fuel, unless protein is eaten in the window.'])
    kid = ul([
        '<b>Potassium:</b> low insulin lets potassium leak out of the cells. Healthy kidneys remove it; failed kidneys cannot. People on dialysis developed <b>high potassium after about 16 hours of fasting</b> (Gifford et al., 1989).',
        '<b>Uric acid:</b> ketones compete with uric acid for the kidney’s exit door, so long fasts can raise uric acid and trigger <b>gout</b>.',
        '<b>Water:</b> fasting days are often “no water” days by mistake. Dry, concentrated urine strains the kidneys and helps <b>stones</b> form.'])
    page1 += sec(2, 'What happens <em>inside your body</em> during a fast', body, 'blue')

    ev = ('<table class="nh-tbl"><tr><th style="width:40mm">Question</th><th>What the studies found</th><th style="width:28mm">How sure</th></tr>'
          '<tr><td class="lbl">Does it help me lose weight?</td><td>Yes, about <b>as much as eating less every day</b>. In a year-long trial, eating only from 8 am to 4 pm plus a calorie target lost 8.0 kg vs 6.3 kg with the calorie target alone: not a real difference (Liu et al., 2022). Eating from noon to 8 pm without counting worked because people ate about <b>400 fewer calories</b> a day (Lin et al., 2023). A review of 99 trials agreed (Semnani-Azad et al., 2025).</td><td><b>Strong</b>: many good trials</td></tr>'
          '<tr class="alt"><td class="lbl">Blood sugar, pressure, cholesterol?</td><td>Improve about as much as with daily calorie cutting, mostly through the weight lost. Alternate-day fasting raised LDL cholesterol in one trial (Trepanowski et al., 2017).</td><td><b>Moderate</b></td></tr>'
          '<tr><td class="lbl">Does it cost muscle?</td><td>It can. In a 12-week 16:8 trial, people lost more arm and leg muscle than those eating 3 meals (Lowe et al., 2020). Protein and exercise protect it.</td><td><b>Moderate</b></td></tr>'
          '<tr class="alt"><td class="lbl">Will I live longer?</td><td><b>Proven only in animals.</b> Eating less lengthened life in worms, mice and monkeys (Mattison et al., 2017). In people, 2 years of eating about 12% less (CALERIE) improved cholesterol, blood pressure and insulin, and slightly slowed one blood marker of the “pace of aging” (Kraus et al., 2019; Waziry et al., 2023). No study has shown that people live longer.</td><td><b>Early</b>: animal and marker data</td></tr>'
          '<tr><td class="lbl">Does it protect the kidneys?</td><td>Not shown. Losing excess weight helps blood pressure, sugar and protein in the urine, by any method.</td><td><b>Very little</b> human data</td></tr></table>')
    bottom = box('teal', 'The honest bottom line', ul([
        'Fasting is <b>a way to eat less</b> that some people find easier than counting. If you feast in the window, it does not work.',
        'The best plan is the one you can keep for years, with enough protein, vegetables and movement.',
        'For longevity, the proven habits are still: no smoking, daily activity, healthy weight, blood pressure and sugar on target.']))
    fig = '<div class="if-fig" style="margin:1mm 0 1mm">%s</div>' % if_figure.svg(kidney=True)
    page2 = sec(3, 'The fast, hour by hour, <em>and your kidneys</em>', fig + p('People on dialysis developed high potassium after about 16 hours of fasting (Gifford et al., 1989). Fuel shares are simplified for teaching (de Cabo &amp; Mattson, 2019).', 'nh-small'), 'amber', divider=False)
    page3 = sec(5, 'What the evidence <em>really shows</em>', ev + bottom, 'teal', divider=False)

    who = ('<table class="nh-tbl"><tr><th style="width:34mm"></th><th>Who</th><th style="width:56mm">What to do</th></tr>'
           '<tr><td class="lbl" style="color:#b91c1c">Do not fast, unless your nephrologist plans it</td><td>On <b>dialysis</b> or CKD stage 5; type 1 diabetes; a low-sugar episode in the last 3 months; pregnant or breastfeeding; under 18; underweight, frail or losing weight without trying; a past eating disorder; a kidney transplant in the past year.</td><td>Ask about other ways to reach your goal. Regular meals are safer for you.</td></tr>'
           '<tr class="alt"><td class="lbl" style="color:#b45309">Only with a written plan</td><td>CKD stage 3b to 4; diabetes on <b>insulin or sulfonylureas</b>; on <b>SGLT2 inhibitors</b> or water pills; gout or kidney stones; heart failure; a working kidney transplant; age 70 and above.</td><td>Review your medicines first (section 6). Start with an overnight 12-hour fast only.</td></tr>'
           '<tr><td class="lbl" style="color:#2e6b3e">Can usually try</td><td>CKD stage 1 to 3a or high risk only, overweight, no diabetes or on metformin alone, eating well.</td><td>Start gently (section 7) and tell your doctor.</td></tr></table>')
    page2 += sec(4, 'Is fasting <em>safe for me?</em>', who, 'red')

    meds = ('<table class="nh-tbl"><tr><th style="width:52mm">Medicine (PH brands)</th><th>Risk during a fast</th><th style="width:52mm">Ask your doctor about</th></tr>'
            '<tr><td class="lbl">Insulin; sulfonylureas: gliclazide (Diamicron MR), glimepiride (Solosa)</td><td><b>Low blood sugar.</b> In people with type 2 diabetes on these, fasting days doubled the low-sugar episodes even after the doses were cut (Corley et al., 2018).</td><td>A lower dose on fasting days, and checking your sugar</td></tr>'
            '<tr class="alt"><td class="lbl">SGLT2 inhibitors: dapagliflozin (Forxiga), empagliflozin (Jardiance)</td><td>Long fasts or very-low-carb eating can cause <b>ketoacidosis</b> even when the sugar looks normal, plus dehydration.</td><td>Whether to pause it before long or religious fasts; never fast while sick</td></tr>'
            '<tr><td class="lbl">Water pills (furosemide), blood pressure pills</td><td>Dizziness and dehydration, especially in hot weather.</td><td>Timing and dose changes; your fluid limit</td></tr>'
            '<tr class="alt"><td class="lbl">Tacrolimus (Prograf, Advagraf) and other transplant medicines</td><td>They must be taken on time; dehydration can raise tacrolimus levels and hurt the new kidney.</td><td>Keeping the exact dose times; a level check</td></tr>'
            '<tr><td class="lbl">Phosphate binders, potassium binders</td><td>They only work <b>with food</b>.</td><td>Moving them into your eating window</td></tr>'
            '<tr class="alt"><td class="lbl">GLP-1 medicines: semaglutide (Ozempic, Wegovy, Rybelsus), tirzepatide (Mounjaro)</td><td>They already cut appetite; adding fasting can mean too little protein and water.</td><td>Protein and fluid goals instead of fasting</td></tr></table>')
    page3 += sec(6, 'Medicines to talk about <em>before you fast</em>',
                 meds + p('<b>Never skip or change a dose on your own.</b> Bring this page and all your medicines to your next visit.', 'nh-small'), 'amber')

    plan = steps([
        '<b>Get the go-signal.</b> Show your doctor this guide; agree on your window and your medicine changes.',
        '<b>Start with 12 hours overnight</b> for 2 weeks (for example, 7 pm to 7 am). If it goes well and you are in the “can usually try” group, move to 14:10.',
        '<b>Eat earlier, not later.</b> A window that ends by 6 or 7 pm fits the body clock better than late-night eating.',
        '<b>Drink water during the fast</b>, unless you have a fluid limit. Plain water, salabat or unsweetened tea; no 3-in-1 coffee or softdrinks.',
        '<b>Protein at every meal</b> in the window, and <b>lift or stand up</b> from a chair 2 to 3 times a week to keep your muscle.',
        '<b>Weigh yourself weekly</b> and check your sugar if you take diabetes medicines. Stop and call if the warning signs in section 9 appear.'], 'green')
    page4 = sec(7, 'A kidney-safe way <em>to try it</em>', plan, 'green', divider=False)

    plate = two(box('green', 'In your eating window', ul([
                    '<b>Almusal:</b> 1 egg or tokwa, 1 pandesal or ½ cup rice, sliced cucumber or sayote.',
                    '<b>Tanghalian:</b> palm-size inihaw na isda or chicken, ginisang sayote or upo, 1 cup rice.',
                    '<b>Early hapunan:</b> tinola with chicken and malunggay (go light on the broth if you limit fluid), ½ to 1 cup rice.',
                    '<b>Protein guide:</b> on dialysis about <b>1.0 to 1.2 g per kg</b> a day; before dialysis, often <b>0.55 to 0.6 g per kg</b>, or <b>0.6 to 0.8</b> if you have diabetes (KDOQI, Ikizler et al., 2020). Your dietitian sets your number.'])),
                box('amber', 'Breaking the fast with weak kidneys', ul([
                    'Do not break a fast with a big serving of <b>saging, mangga, dates, buko juice</b> or dried fruit if you were told to limit potassium.',
                    'Avoid “reward” meals: lechon, chicharon, instant noodles, processed meats (salt and phosphate additives).',
                    'Kakanin, champorado and sweet drinks spike the sugar after a fast.',
                    'Take your binders with the first meal.'])))
    page4 += sec(8, 'The Filipino plate <em>for the eating window</em>', plate, 'green')

    ram = ul([
        '<b>Ramadan:</b> see your doctor <b>6 to 8 weeks before</b>. Kidney experts decide case by case; advanced CKD, dialysis and a recent transplant carry high risk, and many are advised not to fast (Boobes et al., 2024). If you fast: take sahur as late as allowed, drink your allowed fluids between iftar and sahur, and break the fast if the warning signs below appear (Hassanein et al., 2022).',
        '<b>Ash Wednesday and Good Friday:</b> one full meal and two small ones is usually safe, but on insulin or sulfonylureas ask how to adjust the dose for that day.',
        '<b>Fasting before blood tests or procedures:</b> follow the instructions given for that test; ask which morning medicines to take.'])
    page5 = sec(9, 'Religious fasts and <em>when to stop any fast</em>',
                 ram + box('red', 'Stop the fast and eat, drink or get help if', ul([
                     'Blood sugar is <b>below 70 mg/dL (3.9 mmol/L)</b>, or you feel shaky, sweaty, confused: take sugar now. Above <b>300 mg/dL (16.7 mmol/L)</b>: stop and call.',
                     '<b>Vomiting, belly pain, fast breathing</b> or unusual sleepiness, especially on Forxiga or Jardiance: go to the emergency room, even if your sugar is normal.',
                     '<b>Muscle weakness, a racing or irregular heartbeat</b> (high potassium), <b>fainting</b>, very little urine, or a hot, swollen joint.'])), 'red', divider=False)

    rows = ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % f.i('t') for _ in range(6)) for _ in range(5))
    tracker = (f.line('My eating window (agreed with my doctor):', 'win')
               + f.line('Medicine changes on fasting days:', 'meds')
               + '<table class="nh-tbl"><tr><th>Week</th><th>Weight (kg)</th><th>Waist (cm)</th><th>Sugar checks (lowest)</th><th>Dizzy or weak?</th><th>Notes</th></tr>'
               + rows + '</table>')
    page5 += sec(10, 'My fasting <em>plan and tracker</em>', tracker, 'teal')
    pages = [('What Fasting Is and What It Does', page1), ('Your Kidneys, and Is It Safe for Me', page2),
             ('The Evidence and My Medicines', page3), ('How to Try It, and the Filipino Plate', page4),
             ('When to Stop, and My Tracker', page5)]
    return m, pages, refs('IF_LIU22', 'IF_LIN23', 'IF_LOWE20', 'IF_TREP17', 'IF_SEMNANI25', 'IF_KRAUS19', 'IF_WAZIRY23',
                          'IF_MATTISON17', 'IF_DECABO19', 'IF_CORLEY18', 'IF_GIFFORD89', 'IF_NOWICKI02', 'IF_BOOBES24',
                          'IF_IDFDAR22', 'IKIZLER20', 'KDIGO24CKD')


CT.C[IF] = dict(
    example=('A worked example: Mang Rudy, 54',
             '<p>Rudy, a jeepney operator from Pampanga, weighs 92 kg, has type 2 diabetes on metformin and <b>gliclazide</b>, takes <b>dapagliflozin</b>, and has CKD stage 3a. His nephew told him to try 16:8 fasting from a video.</p>'
             '<ul><li>At clinic, his doctor stopped the gliclazide on light days and taught him to check his sugar; he agreed <b>not</b> to do long fasts on dapagliflozin and to stop if he felt sick or was vomiting.</li>'
             '<li>He started with a 12-hour overnight fast (hapunan by 7 pm), then moved to 14:10, drinking water during the fast.</li>'
             '<li>He kept fish or egg at every meal and did chair stands three times a week.</li>'
             '<li>Six months later he was 6 kg lighter, his HbA1c had dropped, and he had no low-sugar episodes.</li></ul>'),
    numbers=[('My eating window', 'start and end time'), ('My weight and waist', 'kg and cm, weekly'), ('My protein goal', 'g a day, from my dietitian'), ('My sugar target on fasting days', 'mg/dL')],
    teach=['Why does fasting help some people lose weight?', 'Which of my medicines can cause trouble during a fast?',
           'Why can fasting raise potassium when the kidneys are weak?', 'What should I eat first when I break a fast?', 'Which signs mean I must stop the fast?'],
    faq=[('Is 16:8 better than just eating less?', 'In year-long trials, no: the weight loss is about the same. Pick the plan you can keep.'),
         ('Will fasting make me live longer?', 'That is proven in animals, not in people. Fasting can improve weight, sugar and blood pressure, which matter for a long life.'),
         ('Can I fast on dialysis?', 'Usually not. Fasting can raise potassium and cause low blood pressure. Your nephrologist decides, case by case.'),
         ('Can I drink water while fasting?', 'Yes, unless you have a fluid limit. Water is not breaking the fast, and it protects your kidneys.')],
    clin=[('Evidence summary', [
            'Weight: TRE ≈ CER at 12 months (Liu et al., 2022: −8.0 vs −6.3 kg, P = 0.11; Lin et al., 2023: TRE −4.61 and CR −5.42 kg vs control, TRE vs CR NS); TREAT 16:8 no between-group difference, more appendicular lean mass lost (Lowe et al., 2020). ADF ≈ CER with 38% dropout and LDL +11.5 mg/dL (Trepanowski et al., 2017). NMA of 99 RCTs (Semnani-Azad et al., 2025): only ADF beat CER (−1.29 kg, moderate certainty), and not in trials ≥ 24 weeks.',
            'Longevity: CALERIE (Kraus et al., 2019): 11.9% CR achieved, −7.5 kg, lower LDL, BP, CRP, better insulin sensitivity; slower DunedinPACE but no change in PhenoAge/GrimAge (Waziry et al., 2023). Survival benefit of CR in rhesus monkeys (Mattison et al., 2017). No human lifespan or hard-outcome RCT of IF.']),
          ('Kidney and drug safety', [
            'Hypoglycemia: 5:2 in T2DM on glucose-lowering drugs, RR 2.05 despite dose reduction (Corley et al., 2018). Reduce or hold SU/insulin on fasting days; IDF-DAR thresholds to break a fast: < 70 or > 300 mg/dL (Hassanein et al., 2022).',
            'SGLT2i: euglycemic DKA with prolonged fasting, ketogenic intake or intercurrent illness; consider holding before prolonged or religious fasts and on sick days. Fasting hyperkalemia in ESKD from insulinopenia after about 16 h (Gifford et al., 1989), larger with nonselective β-blockers (Nowicki &amp; Miszczak-Kuban, 2002).',
            'Ramadan: stratify individually; CKD 4–5, dialysis and recent transplant are high risk (RaK consensus, Boobes et al., 2024). Protein if metabolically stable (KDOQI 2020): non-dialysis CKD 3–5, 0.55–0.6 g/kg/day without diabetes, 0.6–0.8 with diabetes; dialysis 1.0–1.2. KDIGO 2024: 0.8 for CKD G3–G5. Prioritize protein and resistance exercise in any energy deficit.'])],
    links=[('guides/ketogenic-chrononutrition-ckd', 'Keto and meal timing in CKD (guide)'), ('guides/obesity-ckd', 'Obesity and CKD'),
           ('guides/glp1-ozempic-ckd', 'GLP-1 medicines and CKD'), ('guides/filipino-diabetic-diet', 'Filipino diabetic diet'),
           ('drugs/dapagliflozin', 'Drug Index: dapagliflozin')],
    qr=('guides/ketogenic-chrononutrition-ckd', 'Read the keto and meal-timing guide'),
    refs=[])
