# New handout tiles for guides/index.html (December 1, 2026)

Write-up only: `guides/index.html` was not edited. Each tile goes in the **Downloads** section (`data-section="download"`, gold),
using the same markup as the existing download tiles (data-tags use only tags already on the index: `patient` + `caregiver` put them under the Patients & Care Partners role filter). `tile-icon` keeps the class `dl` for consistency with the existing
download tiles; the icon key must exist in the `ICONS` map (all keys below do). Thumbnails for the "Printable handouts"
strip are already built: `images/downloads/<slug>.webp` (240 px wide, first page). After wiring, run
`python3 patch_audience_chips.py`, `python3 generate_search_index.py` and `python3 generate_latest_guides.py`.

| # | File | Tile title | Teaser | Icon | Meta chips / data-tags |
|---|---|---|---|---|---|
| 1 | `downloads/rcm-sick-day-medicine-card.pdf` | Sick-Day Medicine Card: What to Pause When You Are Ill | Printable 6-page card — the SADMANS medicines to ask about, what to do on a sick day, a fillable sick-day plan agreed with your doctor, and a fold-up pocket card. | `pill` | PDF Download · 6 pages · fillable · tags `download patient caregiver pre-dialysis prevention` |
| 2 | `downloads/rcm-emergency-red-flag-card.pdf` | Emergency Red-Flag Card for Kidney Patients | Printable 6-page card — seven signs that need emergency help now, signs specific to CKD, hemodialysis, PD and transplant, the 30-second call, and fillable wallet cards in English and Tagalog; the seven signs in four languages. | `alert` | PDF Download · 6 pages · 4 languages · fillable · tags `download patient caregiver dialysis transplant` |
| 3 | `downloads/rcm-medication-list-wallet-card.pdf` | My Medication List and Wallet Card | Printable 5-page fillable form — every medicine, supplement and herbal product with dose and reason, allergies, medicines to avoid, and a fold-up wallet card. | `clipboard` | PDF Download · 5 pages · fillable · tags `download patient caregiver` |
| 4 | `downloads/rcm-fluid-weight-log-dialysis.pdf` | Fluid and Weight Log for Dialysis | Printable 6-page fillable log — weights before and after hemodialysis, daily home weights, drinks, urine and swelling, built around the allowance and target weight your team sets. | `drop` | PDF Download · 6 pages · fillable · tags `download patient caregiver dialysis` |
| 5 | `downloads/rcm-av-fistula-graft-self-care.pdf` | Caring for Your AV Fistula or Graft | Illustrated 11-page guide — how a fistula, graft or catheter works and why it buzzes, the first weeks of a new fistula, dialysis day, what to do for bleeding at home, warning signs, daily life in the Philippines, saving veins, a daily check log and an English–Tagalog arm-alert wallet card. | `shield` | PDF Download · 11 pages · fillable · tags `download patient caregiver dialysis dialysis-staff` |
| 6 | `downloads/rcm-pd-exchange-exit-site-log.pdf` | PD Exchange and Exit-Site Log | Printable 6-page fillable log — every peritoneal dialysis exchange (bag, fill, drain, UF, clear or cloudy), daily weight and blood pressure, and daily exit-site checks. | `drop` | PDF Download · 6 pages · fillable · tags `download patient caregiver dialysis` |
| 7 | `downloads/rcm-home-bp-weight-log.pdf` | Home Blood Pressure and Weight Log | Printable 10-page fillable log — the correct way to measure blood pressure at home and 14 days of morning and evening readings, pulse and weight, with your doctor’s target. | `heart` | PDF Download · 10 pages · fillable · tags `download patient caregiver hypertension` |
| 8 | `downloads/rcm-hyperkalemia-filipino-food-swaps.pdf` | High Potassium: Filipino Food Swaps | Printable 2-page card — higher- vs lower-potassium Filipino foods, the boil-and-drain cooking tip, hidden potassium in lite salt, and a refrigerator card in English, Tagalog, Cebuano and Kapampangan. | `bowl` | PDF Download · 2 pages · 4 languages · tags `download patient caregiver nutrition electrolytes philippines dietitian` |
| 9 | `downloads/rcm-contrast-nsaid-alert-card.pdf` | Kidney Alert Card: Contrast Dye and NSAID Pain Relievers | Printable 5-page card to show doctors, dentists and pharmacists — contrast dye safety points, NSAIDs to avoid, the “triple whammy”, questions to ask, and English and Tagalog wallet cards. | `warn` | PDF Download · 5 pages · fillable · tags `download patient caregiver pre-dialysis prevention` |
| 10 | `downloads/rcm-travel-transient-dialysis-checklist.pdf` | Travel and Transient Dialysis Checklist | Printable 5-page fillable checklist — planning timeline, PSN endorsement form and documents, hepatitis tests, medicines, receiving-unit details, prescription summary and PD supplies. | `plane` | PDF Download · 5 pages · fillable · tags `download patient caregiver dialysis philippines` |
| 11 | `downloads/rcm-philhealth-dialysis-transplant-benefits.pdf` | PhilHealth Benefits for Dialysis and Transplant (as of December 1, 2026) | Illustrated 10-page guide — PhilHealth hemodialysis (₱6,350 × 156 sessions), peritoneal dialysis and kidney transplant benefits as announced, why the package works the way it does, step-by-step enrollment, GAMOT, zero balance billing, Malasakit and senior/PWD discounts, costs outside the package, mistakes to avoid and a fillable checklist. Confirm with PhilHealth. | `currency` | PDF Download · 10 pages · fillable · tags `download patient caregiver dialysis transplant philippines` |
| 12 | `downloads/rcm-pre-transplant-workup-checklist.pdf` | Getting Ready for a Kidney Transplant: Work-Up Checklist | Printable 5-page fillable checklist — matching, infection tests, heart, cancer screening, general health, vaccines and support, based on the KDIGO candidate-evaluation guideline. | `kidney` | PDF Download · 5 pages · fillable · tags `download patient caregiver transplant` |
| 13 | `downloads/rcm-kidney-stone-prevention.pdf` | Preventing Kidney Stones: Fluids, Food and Follow-Up | Printable 2-page guide — urine volume goal, salt, calcium, oxalate, animal protein, fruits and vegetables, stone analysis and 24-hour urine, Filipino food tips and a fillable weekly check. | `stone` | PDF Download · 2 pages · fillable · tags `download patient caregiver calculus prevention nutrition` |
| 14 | `downloads/rcm-pregnancy-and-ckd.pdf` | Pregnancy and Kidney Disease: Planning Ahead | Illustrated 11-page guide — how pregnancy changes the kidneys, what decides your risk, family planning, pregnancy on dialysis or after a transplant, medicines to stop or switch, preeclampsia warning signs, care after the baby is born, questions for the planning visit and a fillable checklist. | `person` | PDF Download · 11 pages · fillable · tags `download patient caregiver pre-dialysis transplant` |
| 15 | `downloads/rcm-herbal-supplement-safety-card.pdf` | Herbal Remedies and Supplements: A Kidney Safety Card | Printable 4-page card — why “natural” is not always safe (aristolochic acid, star fruit, licorice, St. John’s wort), how to check FDA registration, and a fillable supplements list and wallet card. | `leaf` | PDF Download · 4 pages · fillable · tags `download patient caregiver prevention philippines` |
| 16 | `downloads/rcm-know-your-ckd-stage.pdf` | Know Your CKD Stage: Two Numbers That Tell Your Kidney Story | Illustrated 9-page guide — what eGFR and urine albumin measure, the KDIGO 2024 chart colored by risk, what each stage means, what can throw the numbers off, what slows CKD, the kidney failure risk equation, a worked example and a fillable record of your own stage. | `flask` | PDF Download · 9 pages · fillable · tags `download patient caregiver pre-dialysis prevention` |
| 17 | `downloads/rcm-kidney-donation-philippines.pdf` | Kidney Donation in the Philippines: Living and Deceased Donors | Printable 7-page guide — living and deceased donation under RA 7170 and DOH AO 2021-0059, who may donate, the donor work-up and ethics review, real risks in numbers, costs and PhilHealth, how to pledge with NKTI HOPE, and a fillable decision checklist. | `heart` | PDF Download · 7 pages · fillable · tags `download patient caregiver transplant philippines` |
| 18 | `downloads/rcm-kidney-transplant-philippines.pdf` | Kidney Transplant in the Philippines: From Work-Up to Lifelong Care | Printable 9-page guide — the steps to a transplant, PhilHealth Z Benefit rates and the post-transplant package, closing the cost gap, anti-rejection medicines (and pomelo), warning signs, a fillable transplant record, and the 30 transplant hospitals in the Kidney Care Finder. | `kidney` | PDF Download · 9 pages · fillable · tags `download patient caregiver transplant philippines` |
| 19 | `downloads/rcm-vitamin-d-kidney-disease.pdf` | Vitamin D and Your Kidneys: A Guide for Filipino Patients | Printable 9-page guide: why vitamin D can be low in a sunny country, vitamin D3 vs active vitamin D (calcitriol, alfacalcidol, paricalcitol) with Philippine brands, which test to ask for, KDIGO advice by CKD stage and on dialysis, food and sun, the warning signs of too much vitamin D, and a fillable record. | `sun` | PDF Download · 9 pages · fillable · tags `download patient caregiver nutrition` (Dec 8 2026; published) |
| 20 | `downloads/rcm-ckd-bone-loss-height-loss.pdf` | Stand Tall on Dialysis: Bone Loss, Height Loss and How to Push Back | Printable 9-page guide: why kidney disease thins the bones (CKD-MBD), how people become shorter (silent spine fractures, stooping, muscle loss), six things that push back, the tests (height at every visit, KDIGO labs, DXA, spine X-ray), exercise and protein, bone medicines with Philippine brands and why the CKD-MBD picture comes first, falls prevention and a fillable height tracker. | `bone` | PDF Download · 9 pages · fillable · tags `download patient caregiver dialysis` (Dec 8 2026; published) |
| 21 | `downloads/rcm-intermittent-fasting-kidney.pdf` | Intermittent Fasting: Weight, Longevity and Your Kidneys | Printable 9-page guide: the types of intermittent fasting, what happens in the body during a fast, what the trials show for weight and longevity, who should not fast (dialysis, insulin, SGLT2 inhibitors, transplant), medicines to review, a kidney-safe way to try it, a Filipino plate, Ramadan and when to stop. | `clock` | PDF Download · 9 pages · fillable · tags `download patient caregiver nutrition` (Dec 8 2026; published) |
| 22 | `downloads/rcm-lupus-and-my-kidneys.pdf` | Lupus and My Kidneys | Printable 14-page illustrated guide: how lupus inflames the kidney filters, the tests and biopsy that find it, the treatment plan and time line (KDIGO 2024), each medicine and its safety checks, infection safety, planning a pregnancy, flares and warning signs, and a lupus record. | `shield` | PDF Download · 14 pages · tags `download patient caregiver` (Dec 16 2026; published) |
| 23 | `downloads/rcm-my-kidney-care-plan.pdf` | My Kidney Care Plan | Printable 6-page fillable plan to complete with your doctor or nurse: diagnosis and CKD stage, latest results, blood pressure and weight targets, diet, medicine changes, tests requested, warning signs, next appointment and QR codes to the matching guides. | `clipboard` | PDF Download · 6 pages · fillable · tags `download patient caregiver pre-dialysis` (Dec 16 2026; published) |
| 24 | `downloads/rcm-kidney-biopsy-guide.pdf` | My Kidney Biopsy | Printable 9-page illustrated guide: why a biopsy is done, blood tests and blood thinners before it, the day itself, rest afterwards, honest risk numbers, warning signs at home, how the sample is read, costs, a packing list and questions. | `flask` | PDF Download · 9 pages · tags `download patient caregiver` (Dec 16 2026; published) |
| 25 | `downloads/rcm-how-much-can-i-drink.pdf` | How Much Can I Drink? | Printable 9-page illustrated guide: who needs a fluid limit and who does not, what counts as fluid, salt and thirst, weight gain between dialysis sessions, thirst tricks, a fill-in allowance and cup planner, a 7-day log and warning signs. | `drop` | PDF Download · 9 pages · tags `download patient caregiver dialysis` (Dec 16 2026; published) |
| 26 | `downloads/rcm-caring-for-someone-with-kidney-disease.pdf` | Caring for Someone With Kidney Disease | Printable 11-page illustrated guide for family caregivers: daily tasks, dialysis days step by step, a safer home, cooking for the whole household, access care, emergencies, deciding together, caring for yourself, PhilHealth and discounts, a family task rota and an emergency information card. | `heart` | PDF Download · 11 pages · tags `download patient caregiver dialysis` (Dec 16 2026; expanded Dec 18 2026; published) |
| 27 | `downloads/rcm-kidney-transplant-first-100-days.pdf` | Living With a Kidney Transplant: My First 100 Days | Printable 9-page illustrated guide: the week-by-week clinic and blood-test schedule, anti-rejection medicines on time, a daily self-check and 14-day log, rejection and infection warning signs, food safety, the wound and getting back to normal life. | `kidney` | PDF Download · 9 pages · tags `download patient caregiver transplant` (Dec 16 2026; published) |
| 28 | `downloads/rcm-anemia-why-am-i-tired.pdf` | Anemia and Kidney Disease: Why Am I Always Tired? | Printable 11-page illustrated guide: why the kidneys cause anemia, how the body makes red blood cells, the blood tests to expect, iron tablets and iron by vein, EPO injections and why hemoglobin is not pushed to normal, other causes of tiredness, energy tips and a tiredness tracker. | `drop` | PDF Download · 11 pages · tags `download patient caregiver` (Dec 16 2026; expanded Dec 18 2026; published) |
| 29 | `downloads/rcm-comic-the-leaky-net.pdf` | The Leaky Net: A Bato and Friends Comic | An 11-page illustrated comic for children and families about nephrotic syndrome: why Migo puffs up, how the kidney's filters work like a fishing net, steroids, the morning urine strip, school, and a page for grown-ups. | `kidney` | PDF Download · 11 pages · tags `download patient caregiver` (Dec 16 2026; published) |
| 30 | `downloads/rcm-comic-after-the-baha.pdf` | After the Baha: A Bato and Friends Comic | A 10-page illustrated comic for children and families about staying safe after a flood: why not to play in floodwater (leptospirosis), what grown-ups should do after wading, dengue and drinking enough, and a page for grown-ups. | `drop` | PDF Download · 10 pages · tags `download patient caregiver` (Dec 16 2026; published) |
| 31 | `downloads/rcm-explaining-dialysis-to-your-employer.pdf` | How to Explain Dialysis to Your Employer | Printable 9-page illustrated guide: what your employer needs to know and what stays private, plain words for the talk, your rights at work in the Philippines, what to ask for, a script, a sample letter, a doctor’s fitness-for-work note and where to get help. | `shield` | PDF Download · 9 pages · tags `download patient caregiver dialysis` (Dec 16 2026; published) |
| 32 | `downloads/rcm-back-to-work-on-dialysis.pdf` | Going Back to Work After Starting Dialysis | Printable 8-page illustrated guide: when to go back, a dialysis schedule that fits your job, tiredness after sessions, protecting your fistula or catheter at work, fluids and food on the job, driving and night shifts, leave and the SSS sickness benefit. | `heart` | PDF Download · 8 pages · tags `download patient caregiver dialysis` (Dec 16 2026; published) |
| 33 | `downloads/rcm-comic-the-hidden-fever.pdf` | The Hidden Fever: A Bato and Friends Comic | A 10-page illustrated comic for children and families about urine infections in young children: a fever with no cough, the clean urine test, how germs climb up, reflux, not holding pee, wiping front to back, and a page for grown-ups. | `drop` | PDF Download · 10 pages · tags `download patient caregiver` (Dec 16 2026; published) |
| 34 | `downloads/rcm-comic-bato-goes-to-dialysis.pdf` | Bato Goes to Dialysis: A Bato and Friends Comic | A 10-page illustrated comic for children, classmates and families: a new classmate on peritoneal dialysis, a teen on hemodialysis with a fistula, why kidney disease isn't catching, and how to be a kidney friend, with a page for grown-ups. | `kidney` | PDF Download · 10 pages · tags `download patient caregiver` (Dec 16 2026; published) |
| 35 | `downloads/rcm-high-blood-pressure-and-my-kidneys.pdf` | High Blood Pressure and My Kidneys | Printable 10-page illustrated guide: the two-way street between blood pressure and the kidneys, your target, measuring at home in six steps, where the salt hides in Filipino food, the medicines in plain words, the sick-day rule, emergencies and a 7-day BP log. | `heart` | PDF Download · 10 pages · tags `download patient caregiver` (Dec 17 2026; published) |
| 36 | `downloads/rcm-financial-help-kidney-care.pdf` | Where Can I Get Financial Help for Kidney Care? | Printable 10-page illustrated guide for patients and families: PhilHealth dialysis and transplant benefits, Malasakit Centers, DOH MAIFIP, PCSO, DSWD, YAKAP and GAMOT, senior and PWD discounts, the documents to bring and an application log. | `currency` | PDF Download · 10 pages · tags `download patient caregiver` (Dec 17 2026; published) |
| 37 | `downloads/rcm-household-measures-portion-guide.pdf` | Sandok, Tasa, Kutsara: Measuring Portions at Home | Printable 11-page illustrated guide: your diet plan in the spoons, cups, bowls and hands of a Filipino kitchen, cooked versus uncooked rice, fruit and seasoning sizes, portion tables with protein, potassium, phosphorus and sodium, and a page to measure your own utensils. | `bowl` | PDF Download · 11 pages · tags `download patient caregiver` (Dec 17 2026; published) |
| 38 | `downloads/rcm-carinderia-pocket-guide.pdf` | Carinderia Pocket Guide: What to Point At | Printable 4-page pocket guide for eating out: green, yellow and red carinderia dishes, what to say to the server, one rice, why to skip the sabaw, and a fold-up wallet card. | `bowl` | PDF Download · 4 pages · tags `download patient caregiver` (Dec 17 2026; published) |
| 39 | `downloads/rcm-kidney-meal-plans-on-a-budget.pdf` | Kidney Meals on a Budget: ₱100, ₱150 and ₱200 a Day | Printable 10-page illustrated guide: six one-day meal plans for kidney disease and hemodialysis priced at Department of Agriculture market averages (December 2026), the cheapest protein per gram, swaps when prices change and palengke tips. | `bowl` | PDF Download · 10 pages · tags `download patient caregiver` (Dec 17 2026; published) |
| 40 | `downloads/rcm-family-cooking-kidney-patient.pdf` | One Pot, Two Plates: Cooking for a Family With a Kidney Patient | Printable 8-page illustrated guide for the family cook: one pot for everyone with the patient's bowl taken out before the salt, twelve Filipino dishes adapted, leaching vegetables, seasoning at the table, and food safety for a transplant patient. | `bowl` | PDF Download · 8 pages · tags `download patient caregiver` (Dec 17 2026; published) |
| 41 | `downloads/rcm-conservative-kidney-care.pdf` | When Dialysis Is Not My Choice: Conservative Kidney Care | Printable 11-page illustrated guide: what conservative kidney care is and is not, why kidney failure causes symptoms, the two paths side by side, eating for comfort, who might choose it, medicines that continue, easing itch, breathlessness, appetite and sleep, family talks, a written plan, and changing your mind. | `heart` | PDF Download · 11 pages · tags `download patient caregiver` (Dec 17 2026; expanded Dec 18 2026; published) |
| 42 | `downloads/rcm-living-with-one-kidney.pdf` | Living With One Kidney | Printable 11-page illustrated guide: why people have one kidney, how the remaining kidney adapts, the yearly check (blood pressure, urine albumin, creatinine), food and habits, medicines and tests to watch, sports, pregnancy, children and kidney donors, and a checkup log. | `kidney` | PDF Download · 11 pages · tags `download patient caregiver` (Dec 17 2026; published) |
| 43 | `downloads/rcm-living-with-pkd.pdf` | Living With Polycystic Kidney Disease | Printable 11-page illustrated guide: what ADPKD is and how it runs in families, why the cysts grow, how fast it moves (Mayo class), what slows it (blood pressure, water, salt, weight and tolvaptan for some), food and drink, pain, bleeding, infection and stones, tests and costs in the Philippines, feelings and family, and a PKD log. | `kidney` | PDF Download · 11 pages · tags `download patient caregiver` (Dec 17 2026; published) |
| 44 | `downloads/rcm-blood-in-my-urine.pdf` | Why Is There Blood in My Urine? | Printable 11-page illustrated guide: red urine that is not blood, how blood gets into the urine, kidney versus bladder causes by age, reading your urine result, the tests your doctor may order and why, costs and where to go, special situations, warning signs and myths, and a results log. | `drop` | PDF Download · 11 pages · tags `download patient caregiver` (Dec 17 2026; published) |
| 45 | `downloads/rcm-recurrent-uti-prevention.pdf` | Recurrent UTI: Prevention and Follow-Up | Printable 11-page illustrated guide: what counts as recurrent UTI, why it keeps coming back, a clean urine culture each time, what to do when the burning starts, water and daily habits, vaginal estrogen, cranberry, methenamine and preventive antibiotics, men, pregnancy, catheters and transplant, kidney-disease cautions, myths and a UTI log. | `drop` | PDF Download · 11 pages · tags `download patient caregiver` (Dec 17 2026; published) |
| 46 | `downloads/rcm-ckd-top5-mistakes-checklist.pdf` | Top 5 Mistakes CKD Patients Make, and How to Avoid Them | Printable 4-page checklist: five common, preventable mistakes in chronic kidney disease care (stopping medicines, the wrong protein target, NSAIDs and herbal cleanses, missed dialysis, missed follow-up) and how to avoid them. | `clipboard` | PDF Download · 4 pages · tags `download patient caregiver pre-dialysis prevention` (Dec 16 2026; listed under Start here) |
| 47 | `downloads/rcm-first-month-peritoneal-dialysis.pdf` | My First Month on PD | Printable 12-page illustrated guide for the first weeks of home peritoneal dialysis: setting up the exchange space, the exchange step by step, caring for the exit site, the cloudy-bag rule, weight and fluid checks, low potassium and constipation, and when to call your PD unit. | `drop` | PDF Download · 12 pages · tags `download patient caregiver` (Dec 17 2026; published) |
| 48 | `downloads/rcm-going-home-from-the-hospital.pdf` | Going Home From the Hospital | Printable 12-page fillable guide for the first weeks at home: why the first weeks are risky, reading your discharge papers, which medicines were stopped, paused or started, the first follow-up visit and labs, warning signs, getting back to strength, going back to dialysis, and a medicine and weight log. | `heart` | PDF Download · 12 pages · fillable · tags `download patient caregiver` (Dec 17 2026; expanded Dec 18 2026; published) |
| 49 | `downloads/rcm-caregiver-worksheets.pdf` | Caregiver Worksheets | Printable 6-page fillable worksheets for families caring for someone with kidney disease: our week, who does what, a handover sheet, questions for the next visit, and a caregiver self-check. | `heart` | PDF Download · 6 pages · fillable · tags `download patient caregiver` (Dec 17 2026; published) |
| 50 | `downloads/rcm-kidney-wallet-cards.pdf` | Kidney Wallet Cards: Dialysis and Transplant ID | Printable 3-page fillable kit: a hemodialysis ID card, a PD ID card and a transplant ID card, each with what emergency staff should do first and a back side for your doctors, unit and emergency contact, plus a size ruler and a check before you laminate. | `alert` | PDF Download · 3 pages · fillable · tags `download patient caregiver dialysis transplant` (Dec 18 2026; published) |
| 51 | `downloads/rcm-vascular-access-passport.pdf` | Vascular Access Passport | Printable 9-page fillable passport for your fistula, graft or catheter: a page to show first in the ER, three wallet cards, emergency first steps for staff, a unit handoff sheet, a fistula readiness check, a needle-site map and log, a catheter log and a one-month daily access check. | `alert` | PDF Download · 9 pages · fillable · tags `download patient caregiver dialysis dialysis-staff` (Dec 22 2026; published) |

## Ready-to-paste markup

```html
<a href="../downloads/rcm-sick-day-medicine-card.pdf" class="guide-tile" target="_blank" rel="noopener" data-tags="download patient caregiver pre-dialysis prevention" data-text="sick day rules SADMANS SGLT2 metformin ACE inhibitor ARB diuretic NSAID sulfonylurea vomiting diarrhea fever dehydration acute kidney injury fillable pocket card printable handout download companion">
  <div class="tile-icon dl" data-icon="pill"></div>
  <div class="tile-body">
    <div class="tile-title">Sick-Day Medicine Card: What to Pause When You Are Ill</div>
    <div class="tile-meta"><span class="meta-tag tag-download">PDF Download</span></div>
    <div class="tile-teaser">Printable 5-page card — the SADMANS medicines to ask about, what to do on a sick day, a fillable sick-day plan agreed with your doctor, and a fold-up pocket card.</div>
  </div>
  <span class="tile-arrow">↓</span>
</a>
```
Printable-handouts strip card (optional): `<a class="lib-dl" href="../downloads/rcm-sick-day-medicine-card.pdf" target="_blank" rel="noopener"><img src="../images/downloads/rcm-sick-day-medicine-card.webp" alt="" width="240" height="339" loading="lazy" decoding="async"><strong>Sick-Day Medicine Card</strong><small>6 pages · fillable</small></a>`

```html
<a href="../downloads/rcm-emergency-red-flag-card.pdf" class="guide-tile" target="_blank" rel="noopener" data-tags="download patient caregiver dialysis transplant" data-text="emergency warning signs red flags 911 hemodialysis peritoneal dialysis transplant CKD Tagalog Cebuano Kapampangan wallet card printable handout download companion">
  <div class="tile-icon dl" data-icon="alert"></div>
  <div class="tile-body">
    <div class="tile-title">Emergency Red-Flag Card for Kidney Patients</div>
    <div class="tile-meta"><span class="meta-tag tag-download">PDF Download</span></div>
    <div class="tile-teaser">Printable 5-page card — seven signs that need emergency help now, signs specific to CKD, hemodialysis, PD and transplant, the 30-second call, and fillable wallet cards in English and Tagalog; the seven signs in four languages.</div>
  </div>
  <span class="tile-arrow">↓</span>
</a>
```
Printable-handouts strip card (optional): `<a class="lib-dl" href="../downloads/rcm-emergency-red-flag-card.pdf" target="_blank" rel="noopener"><img src="../images/downloads/rcm-emergency-red-flag-card.webp" alt="" width="240" height="339" loading="lazy" decoding="async"><strong>Emergency Red-Flag Card for Kidney Patients</strong><small>6 pages · 4 languages · fillable</small></a>`

```html
<a href="../downloads/rcm-medication-list-wallet-card.pdf" class="guide-tile" target="_blank" rel="noopener" data-tags="download patient caregiver" data-text="medication list medicine card wallet card allergies supplements polypharmacy fillable printable handout download companion">
  <div class="tile-icon dl" data-icon="clipboard"></div>
  <div class="tile-body">
    <div class="tile-title">My Medication List and Wallet Card</div>
    <div class="tile-meta"><span class="meta-tag tag-download">PDF Download</span></div>
    <div class="tile-teaser">Printable 4-page fillable form — every medicine, supplement and herbal product with dose and reason, allergies, medicines to avoid, and a fold-up wallet card.</div>
  </div>
  <span class="tile-arrow">↓</span>
</a>
```
Printable-handouts strip card (optional): `<a class="lib-dl" href="../downloads/rcm-medication-list-wallet-card.pdf" target="_blank" rel="noopener"><img src="../images/downloads/rcm-medication-list-wallet-card.webp" alt="" width="240" height="339" loading="lazy" decoding="async"><strong>My Medication List and Wallet Card</strong><small>5 pages · fillable</small></a>`

```html
<a href="../downloads/rcm-fluid-weight-log-dialysis.pdf" class="guide-tile" target="_blank" rel="noopener" data-tags="download patient caregiver dialysis" data-text="fluid log interdialytic weight gain dry weight target weight fluid allowance hemodialysis peritoneal dialysis fillable printable handout download companion">
  <div class="tile-icon dl" data-icon="drop"></div>
  <div class="tile-body">
    <div class="tile-title">Fluid and Weight Log for Dialysis</div>
    <div class="tile-meta"><span class="meta-tag tag-download">PDF Download</span></div>
    <div class="tile-teaser">Printable 5-page fillable log — weights before and after hemodialysis, daily home weights, drinks, urine and swelling, built around the allowance and target weight your team sets.</div>
  </div>
  <span class="tile-arrow">↓</span>
</a>
```
Printable-handouts strip card (optional): `<a class="lib-dl" href="../downloads/rcm-fluid-weight-log-dialysis.pdf" target="_blank" rel="noopener"><img src="../images/downloads/rcm-fluid-weight-log-dialysis.webp" alt="" width="240" height="339" loading="lazy" decoding="async"><strong>Fluid and Weight Log for Dialysis</strong><small>6 pages · fillable</small></a>`

```html
<a href="../downloads/rcm-av-fistula-graft-self-care.pdf" class="guide-tile" target="_blank" rel="noopener" data-tags="download patient caregiver dialysis dialysis-staff" data-text="AV fistula graft thrill bruit vascular access hemodialysis access care bleeding infection arm alert wallet card fillable printable handout download companion">
  <div class="tile-icon dl" data-icon="shield"></div>
  <div class="tile-body">
    <div class="tile-title">Caring for Your AV Fistula or Graft</div>
    <div class="tile-meta"><span class="meta-tag tag-download">PDF Download</span></div>
    <div class="tile-teaser">Printable 4-page card — the daily look, listen, feel check, arm-protection rules, warning signs, a daily check log, and an English–Tagalog arm-alert wallet card.</div>
  </div>
  <span class="tile-arrow">↓</span>
</a>
```
Printable-handouts strip card (optional): `<a class="lib-dl" href="../downloads/rcm-av-fistula-graft-self-care.pdf" target="_blank" rel="noopener"><img src="../images/downloads/rcm-av-fistula-graft-self-care.webp" alt="" width="240" height="339" loading="lazy" decoding="async"><strong>Caring for Your AV Fistula or Graft</strong><small>11 pages · fillable</small></a>`

```html
<a href="../downloads/rcm-pd-exchange-exit-site-log.pdf" class="guide-tile" target="_blank" rel="noopener" data-tags="download patient caregiver dialysis" data-text="peritoneal dialysis CAPD APD exchange log ultrafiltration cloudy bag peritonitis exit site Tenckhoff fillable printable handout download companion">
  <div class="tile-icon dl" data-icon="drop"></div>
  <div class="tile-body">
    <div class="tile-title">PD Exchange and Exit-Site Log</div>
    <div class="tile-meta"><span class="meta-tag tag-download">PDF Download</span></div>
    <div class="tile-teaser">Printable 4-page fillable log — every peritoneal dialysis exchange (bag, fill, drain, UF, clear or cloudy), daily weight and blood pressure, and daily exit-site checks.</div>
  </div>
  <span class="tile-arrow">↓</span>
</a>
```
Printable-handouts strip card (optional): `<a class="lib-dl" href="../downloads/rcm-pd-exchange-exit-site-log.pdf" target="_blank" rel="noopener"><img src="../images/downloads/rcm-pd-exchange-exit-site-log.webp" alt="" width="240" height="339" loading="lazy" decoding="async"><strong>PD Exchange and Exit-Site Log</strong><small>6 pages · fillable</small></a>`

```html
<a href="../downloads/rcm-home-bp-weight-log.pdf" class="guide-tile" target="_blank" rel="noopener" data-tags="download patient caregiver hypertension" data-text="home blood pressure BP log hypertension CKD measurement technique morning evening readings weight fillable printable handout download companion">
  <div class="tile-icon dl" data-icon="heart"></div>
  <div class="tile-body">
    <div class="tile-title">Home Blood Pressure and Weight Log</div>
    <div class="tile-meta"><span class="meta-tag tag-download">PDF Download</span></div>
    <div class="tile-teaser">Printable 7-page fillable log — the correct way to measure blood pressure at home and 14 days of morning and evening readings, pulse and weight, with your doctor’s target.</div>
  </div>
  <span class="tile-arrow">↓</span>
</a>
```
Printable-handouts strip card (optional): `<a class="lib-dl" href="../downloads/rcm-home-bp-weight-log.pdf" target="_blank" rel="noopener"><img src="../images/downloads/rcm-home-bp-weight-log.webp" alt="" width="240" height="339" loading="lazy" decoding="async"><strong>Home Blood Pressure and Weight Log</strong><small>10 pages · fillable</small></a>`

```html
<a href="../downloads/rcm-hyperkalemia-filipino-food-swaps.pdf" class="guide-tile" target="_blank" rel="noopener" data-tags="download patient caregiver nutrition electrolytes philippines dietitian" data-text="potassium hyperkalemia Filipino food swaps banana buko juice kamote boiling leaching lite salt Tagalog Cebuano Kapampangan printable handout download companion">
  <div class="tile-icon dl" data-icon="bowl"></div>
  <div class="tile-body">
    <div class="tile-title">High Potassium: Filipino Food Swaps</div>
    <div class="tile-meta"><span class="meta-tag tag-download">PDF Download</span><span class="meta-tag tag-ph">Philippines</span></div>
    <div class="tile-teaser">Printable 2-page card — higher- vs lower-potassium Filipino foods, the boil-and-drain cooking tip, hidden potassium in lite salt, and a refrigerator card in English, Tagalog, Cebuano and Kapampangan.</div>
  </div>
  <span class="tile-arrow">↓</span>
</a>
```
Printable-handouts strip card (optional): `<a class="lib-dl" href="../downloads/rcm-hyperkalemia-filipino-food-swaps.pdf" target="_blank" rel="noopener"><img src="../images/downloads/rcm-hyperkalemia-filipino-food-swaps.webp" alt="" width="240" height="339" loading="lazy" decoding="async"><strong>High Potassium</strong><small>2 pages · 4 languages</small></a>`

```html
<a href="../downloads/rcm-contrast-nsaid-alert-card.pdf" class="guide-tile" target="_blank" rel="noopener" data-tags="download patient caregiver pre-dialysis prevention" data-text="contrast dye CT MRI gadolinium NSAID ibuprofen mefenamic acid triple whammy acute kidney injury wallet card fillable printable handout download companion">
  <div class="tile-icon dl" data-icon="warn"></div>
  <div class="tile-body">
    <div class="tile-title">Kidney Alert Card: Contrast Dye and NSAID Pain Relievers</div>
    <div class="tile-meta"><span class="meta-tag tag-download">PDF Download</span></div>
    <div class="tile-teaser">Printable 4-page card to show doctors, dentists and pharmacists — contrast dye safety points, NSAIDs to avoid, the “triple whammy”, questions to ask, and English and Tagalog wallet cards.</div>
  </div>
  <span class="tile-arrow">↓</span>
</a>
```
Printable-handouts strip card (optional): `<a class="lib-dl" href="../downloads/rcm-contrast-nsaid-alert-card.pdf" target="_blank" rel="noopener"><img src="../images/downloads/rcm-contrast-nsaid-alert-card.webp" alt="" width="240" height="339" loading="lazy" decoding="async"><strong>Kidney Alert Card</strong><small>5 pages · fillable</small></a>`

```html
<a href="../downloads/rcm-travel-transient-dialysis-checklist.pdf" class="guide-tile" target="_blank" rel="noopener" data-tags="download patient caregiver dialysis philippines" data-text="travel dialysis transient holiday PSN endorsement form HPEF hepatitis profile prescription peritoneal dialysis fillable checklist printable handout download companion">
  <div class="tile-icon dl" data-icon="plane"></div>
  <div class="tile-body">
    <div class="tile-title">Travel and Transient Dialysis Checklist</div>
    <div class="tile-meta"><span class="meta-tag tag-download">PDF Download</span><span class="meta-tag tag-ph">Philippines</span></div>
    <div class="tile-teaser">Printable 4-page fillable checklist — planning timeline, PSN endorsement form and documents, hepatitis tests, medicines, receiving-unit details, prescription summary and PD supplies.</div>
  </div>
  <span class="tile-arrow">↓</span>
</a>
```
Printable-handouts strip card (optional): `<a class="lib-dl" href="../downloads/rcm-travel-transient-dialysis-checklist.pdf" target="_blank" rel="noopener"><img src="../images/downloads/rcm-travel-transient-dialysis-checklist.webp" alt="" width="240" height="339" loading="lazy" decoding="async"><strong>Travel and Transient Dialysis Checklist</strong><small>5 pages · fillable</small></a>`

```html
<a href="../downloads/rcm-philhealth-dialysis-transplant-benefits.pdf" class="guide-tile" target="_blank" rel="noopener" data-tags="download patient caregiver dialysis transplant philippines" data-text="PhilHealth hemodialysis benefit 156 sessions 6350 990600 peritoneal dialysis Z benefit kidney transplant PhilHealth Dialysis Database checklist printable handout download companion">
  <div class="tile-icon dl" data-icon="currency"></div>
  <div class="tile-body">
    <div class="tile-title">PhilHealth Benefits for Dialysis and Transplant (as of December 1, 2026)</div>
    <div class="tile-meta"><span class="meta-tag tag-download">PDF Download</span><span class="meta-tag tag-ph">Philippines</span></div>
    <div class="tile-teaser">Printable 4-page guide — PhilHealth hemodialysis (₱6,350 × 156 sessions), peritoneal dialysis and kidney transplant benefits as announced, eligibility, and a fillable checklist. Confirm with PhilHealth.</div>
  </div>
  <span class="tile-arrow">↓</span>
</a>
```
Printable-handouts strip card (optional): `<a class="lib-dl" href="../downloads/rcm-philhealth-dialysis-transplant-benefits.pdf" target="_blank" rel="noopener"><img src="../images/downloads/rcm-philhealth-dialysis-transplant-benefits.webp" alt="" width="240" height="339" loading="lazy" decoding="async"><strong>PhilHealth Benefits for Dialysis and Transplant (as of December 1, 2026)</strong><small>10 pages · fillable</small></a>`

```html
<a href="../downloads/rcm-pre-transplant-workup-checklist.pdf" class="guide-tile" target="_blank" rel="noopener" data-tags="download patient caregiver transplant" data-text="kidney transplant evaluation work-up checklist HLA crossmatch infection screening cancer screening vaccines KDIGO fillable printable handout download companion">
  <div class="tile-icon dl" data-icon="kidney"></div>
  <div class="tile-body">
    <div class="tile-title">Getting Ready for a Kidney Transplant: Work-Up Checklist</div>
    <div class="tile-meta"><span class="meta-tag tag-download">PDF Download</span></div>
    <div class="tile-teaser">Printable 4-page fillable checklist — matching, infection tests, heart, cancer screening, general health, vaccines and support, based on the KDIGO candidate-evaluation guideline.</div>
  </div>
  <span class="tile-arrow">↓</span>
</a>
```
Printable-handouts strip card (optional): `<a class="lib-dl" href="../downloads/rcm-pre-transplant-workup-checklist.pdf" target="_blank" rel="noopener"><img src="../images/downloads/rcm-pre-transplant-workup-checklist.webp" alt="" width="240" height="339" loading="lazy" decoding="async"><strong>Getting Ready for a Kidney Transplant</strong><small>5 pages · fillable</small></a>`

```html
<a href="../downloads/rcm-kidney-stone-prevention.pdf" class="guide-tile" target="_blank" rel="noopener" data-tags="download patient caregiver calculus prevention nutrition" data-text="kidney stones prevention urine volume 2.5 liters oxalate calcium sodium citrate 24-hour urine Filipino diet AUA EAU fillable printable handout download companion">
  <div class="tile-icon dl" data-icon="stone"></div>
  <div class="tile-body">
    <div class="tile-title">Preventing Kidney Stones: Fluids, Food and Follow-Up</div>
    <div class="tile-meta"><span class="meta-tag tag-download">PDF Download</span></div>
    <div class="tile-teaser">Printable 2-page guide — urine volume goal, salt, calcium, oxalate, animal protein, fruits and vegetables, stone analysis and 24-hour urine, Filipino food tips and a fillable weekly check.</div>
  </div>
  <span class="tile-arrow">↓</span>
</a>
```
Printable-handouts strip card (optional): `<a class="lib-dl" href="../downloads/rcm-kidney-stone-prevention.pdf" target="_blank" rel="noopener"><img src="../images/downloads/rcm-kidney-stone-prevention.webp" alt="" width="240" height="339" loading="lazy" decoding="async"><strong>Preventing Kidney Stones</strong><small>2 pages · fillable</small></a>`

```html
<a href="../downloads/rcm-pregnancy-and-ckd.pdf" class="guide-tile" target="_blank" rel="noopener" data-tags="download patient caregiver pre-dialysis transplant" data-text="pregnancy CKD preconception counseling preeclampsia aspirin ACE inhibitor ARB mycophenolate transplant contraception fillable printable handout download companion">
  <div class="tile-icon dl" data-icon="person"></div>
  <div class="tile-body">
    <div class="tile-title">Pregnancy and Kidney Disease: Planning Ahead</div>
    <div class="tile-meta"><span class="meta-tag tag-download">PDF Download</span></div>
    <div class="tile-teaser">Printable 5-page guide — pre-pregnancy counseling, medicines to stop or switch before conception, low-dose aspirin, blood pressure, preeclampsia warning signs, and a fillable planning checklist.</div>
  </div>
  <span class="tile-arrow">↓</span>
</a>
```
Printable-handouts strip card (optional): `<a class="lib-dl" href="../downloads/rcm-pregnancy-and-ckd.pdf" target="_blank" rel="noopener"><img src="../images/downloads/rcm-pregnancy-and-ckd.webp" alt="" width="240" height="339" loading="lazy" decoding="async"><strong>Pregnancy and Kidney Disease</strong><small>11 pages · fillable</small></a>`

```html
<a href="../downloads/rcm-herbal-supplement-safety-card.pdf" class="guide-tile" target="_blank" rel="noopener" data-tags="download patient caregiver prevention philippines" data-text="herbal medicine supplements aristolochic acid star fruit balimbing licorice St John wort FDA Philippines kidney safety wallet card fillable printable handout download companion">
  <div class="tile-icon dl" data-icon="leaf"></div>
  <div class="tile-body">
    <div class="tile-title">Herbal Remedies and Supplements: A Kidney Safety Card</div>
    <div class="tile-meta"><span class="meta-tag tag-download">PDF Download</span></div>
    <div class="tile-teaser">Printable 4-page card — why “natural” is not always safe (aristolochic acid, star fruit, licorice, St. John’s wort), how to check FDA registration, and a fillable supplements list and wallet card.</div>
  </div>
  <span class="tile-arrow">↓</span>
</a>
```
Printable-handouts strip card (optional): `<a class="lib-dl" href="../downloads/rcm-herbal-supplement-safety-card.pdf" target="_blank" rel="noopener"><img src="../images/downloads/rcm-herbal-supplement-safety-card.webp" alt="" width="240" height="339" loading="lazy" decoding="async"><strong>Herbal Remedies and Supplements</strong><small>4 pages · fillable</small></a>`

```html
<a href="../downloads/rcm-holiday-season-ckd-dialysis-diet.pdf" class="guide-tile" target="_blank" rel="noopener" data-tags="download patient caregiver dialysis nutrition philippines" data-text="holiday season Christmas Noche Buena Media Noche New Year Simbang Gabi handaan lechon hamon queso de bola fruit salad potassium sodium phosphorus fluid hemodialysis peritoneal dialysis CKD heat map Tita Taglish printable handout download companion">
  <div class="tile-icon dl" data-icon="drop"></div>
  <div class="tile-body">
    <div class="tile-title">Holiday Season Eating for Kidney Patients: CKD and Dialysis</div>
    <div class="tile-meta"><span class="meta-tag tag-download">PDF Download</span></div>
    <div class="tile-teaser">Printable 9-page guide in two tracks (CKD not on dialysis · on dialysis) — a heat map of 37 Filipino holiday foods, Noche Buena and Media Noche plates, fluid and potassium safety, how to say no to Tita, checklists, red flags and a clinician box.</div>
  </div>
  <span class="tile-arrow">↓</span>
</a>
```
Place it in the Downloads category, and in the Nutrition & Diet section if handouts are mirrored there. Printable-handouts strip card (optional, seasonal): `<a class="lib-dl" href="../downloads/rcm-holiday-season-ckd-dialysis-diet.pdf" target="_blank" rel="noopener"><img src="../images/downloads/rcm-holiday-season-ckd-dialysis-diet.webp" alt="" width="240" height="339" loading="lazy" decoding="async"><strong>Holiday Season Eating</strong><small>9 pages · fillable</small></a>`

Added Dec 1 2026 (agent B): tile 16 markup:

```html
<a href="../downloads/rcm-know-your-ckd-stage.pdf" class="guide-tile" target="_blank" rel="noopener" data-tags="download patient caregiver pre-dialysis prevention" data-text="CKD stage KDIGO 2024 heat map eGFR UACR albuminuria G1 G2 G3a G3b G4 G5 A1 A2 A3 risk color kidney tests fillable printable handout download companion">
  <div class="tile-icon dl" data-icon="flask"></div>
  <div class="tile-body">
    <div class="tile-title">Know Your CKD Stage: Two Numbers That Tell Your Kidney Story</div>
    <div class="tile-meta"><span class="meta-tag tag-download">PDF Download</span></div>
    <div class="tile-teaser">Printable 2-page guide — the KDIGO 2024 chart of eGFR by urine albumin, colored by risk, a fillable record to plot your own stage and color, and a box for your clinician.</div>
  </div>
  <span class="tile-arrow">↓</span>
</a>
```

Added Dec 1 2026 (diet agent): two medicines-at-home tiles. Place them in the Downloads category; the EPO tile may also be mirrored in Nephrology (anemia), the insulin tile in Internal Medicine (diabetes).

```html
<a href="../downloads/rcm-epo-home-injection.pdf" class="guide-tile" target="_blank" rel="noopener" data-tags="download patient caregiver pre-dialysis dialysis medicines" data-text="EPO epoetin erythropoietin ESA anemia home injection prefilled syringe subcutaneous injection sites rotation storage refrigerator cooler travel sharps blood pressure side effects injection log KDIGO 2026 printable fillable handout download companion">
  <div class="tile-icon dl" data-icon="drop"></div>
  <div class="tile-body">
    <div class="tile-title">How to Inject Your Epoetin (EPO) at Home</div>
    <div class="tile-meta"><span class="meta-tag tag-download">PDF Download</span></div>
    <div class="tile-teaser">Printable 6-page guide: the ESAs in the Drug Index, prefilled-syringe steps, sites and rotation, storage and travel by label, a blood pressure check before each dose, when to call, a fillable injection log and a KDIGO 2026 clinician box.</div>
  </div>
  <span class="tile-arrow">↓</span>
</a>

<a href="../downloads/rcm-insulin-injection-guide.pdf" class="guide-tile" target="_blank" rel="noopener" data-tags="download patient caregiver diabetes medicines" data-text="insulin pen syringe vial priming injection sites rotation lipohypertrophy lumps 4 mm pen needle NPH regular glargine aspart lispro premixed 70/30 clear before cloudy storage heat hypoglycemia 15-15 rule sick day dialysis day travel sharps insulin log Taglish printable fillable handout download companion">
  <div class="tile-icon dl" data-icon="drop"></div>
  <div class="tile-body">
    <div class="tile-title">How to Inject Insulin: Pen and Syringe</div>
    <div class="tile-meta"><span class="meta-tag tag-download">PDF Download</span></div>
    <div class="tile-teaser">Printable 6-page guide: when to inject each insulin type (from the labels), pen and vial steps, priming, sites and lumps, storage in Philippine heat, low sugar and the 15-15 rule, sick and dialysis days, a fillable insulin plan and log, and a KDIGO 2022 clinician box.</div>
  </div>
  <span class="tile-arrow">↓</span>
</a>
<a href="../downloads/rcm-kidney-donation-philippines.pdf" class="guide-tile" target="_blank" rel="noopener" data-tags="download patient caregiver transplant philippines" data-text="kidney donation organ donor living donor deceased donor brain death RA 7170 Organ Donation Act DOH AO 2021-0059 HTEC NTEC ethics committee donor advocate NKTI HOPE donor card driver's license pledge PhilHealth Z benefit donor work-up risks preeclampsia kidney failure risk organ trafficking RA 10364 printable fillable handout download companion">
  <div class="tile-icon dl" data-icon="heart"></div>
  <div class="tile-body">
    <div class="tile-title">Kidney Donation in the Philippines: Living and Deceased Donors</div>
    <div class="tile-meta"><span class="meta-tag tag-download">PDF Download</span></div>
    <div class="tile-teaser">Printable 7-page guide: living and deceased donation under RA 7170 and DOH AO 2021-0059, who may donate, the donor work-up and ethics review, real risks in numbers, costs and PhilHealth, how to pledge with NKTI HOPE, and a fillable decision checklist.</div>
  </div>
  <span class="tile-arrow">↓</span>
</a>

<a href="../downloads/rcm-kidney-transplant-philippines.pdf" class="guide-tile" target="_blank" rel="noopener" data-tags="download patient caregiver transplant philippines" data-text="kidney transplant PhilHealth Z Benefit post-transplant package immunosuppression tacrolimus mycophenolate prednisone basiliximab rATG rejection pomelo suha infection warning signs drug levels NKTI transplant hospitals Kidney Care Finder PCSO MAIFIP Malasakit DSWD transplant record printable fillable handout download companion">
  <div class="tile-icon dl" data-icon="kidney"></div>
  <div class="tile-body">
    <div class="tile-title">Kidney Transplant in the Philippines: From Work-Up to Lifelong Care</div>
    <div class="tile-meta"><span class="meta-tag tag-download">PDF Download</span></div>
    <div class="tile-teaser">Printable 9-page guide: the steps to a transplant, PhilHealth Z Benefit rates and the post-transplant package, closing the cost gap, anti-rejection medicines (and pomelo), warning signs, a fillable transplant record, and the 30 transplant hospitals in the Kidney Care Finder.</div>
  </div>
  <span class="tile-arrow">↓</span>
</a>
<a href="../downloads/rcm-vitamin-d-kidney-disease.pdf" class="guide-tile" target="_blank" rel="noopener" data-tags="download patient caregiver nutrition" data-text="vitamin D cholecalciferol D3 calcitriol alfacalcidol paricalcitol calcifediol 25-hydroxyvitamin D 25(OH)D PTH parathyroid hormone CKD-MBD hypercalcemia sunshine paradox UVB sun Filipino foods bangus D-Cure Rocaltrol dialysis KDIGO printable fillable handout download companion">
  <div class="tile-icon dl" data-icon="sun"></div>
  <div class="tile-body">
    <div class="tile-title">Vitamin D and Your Kidneys: A Guide for Filipino Patients</div>
    <div class="tile-meta"><span class="meta-tag tag-download">PDF Download</span></div>
    <div class="tile-teaser">Printable 9-page guide: why vitamin D can be low in a sunny country, vitamin D3 vs active vitamin D with Philippine brands, which test to ask for, KDIGO advice by CKD stage and on dialysis, warning signs of too much, and a fillable record.</div>
  </div>
  <span class="tile-arrow">↓</span>
</a>
<a href="../downloads/rcm-ckd-bone-loss-height-loss.pdf" class="guide-tile" target="_blank" rel="noopener" data-tags="download patient caregiver dialysis" data-text="osteoporosis CKD-associated osteoporosis bone loss height loss getting shorter vertebral compression fracture kyphosis hunch sarcopenia muscle loss CKD-MBD PTH parathyroid renal osteodystrophy adynamic bone DXA spine X-ray denosumab Prolia alendronate falls prevention resistance exercise posture protein dialysis KDIGO printable fillable handout download companion">
  <div class="tile-icon dl" data-icon="bone"></div>
  <div class="tile-body">
    <div class="tile-title">Stand Tall on Dialysis: Bone Loss, Height Loss and How to Push Back</div>
    <div class="tile-meta"><span class="meta-tag tag-download">PDF Download</span></div>
    <div class="tile-teaser">Printable 9-page guide: why bones thin and people get shorter on dialysis, six things that push back, the tests to ask for, exercise and protein, bone medicines with Philippine brands, falls prevention and a fillable height tracker.</div>
  </div>
  <span class="tile-arrow">↓</span>
</a>
<a href="../downloads/rcm-intermittent-fasting-kidney.pdf" class="guide-tile" target="_blank" rel="noopener" data-tags="download patient caregiver nutrition" data-text="intermittent fasting time-restricted eating 16:8 5:2 alternate-day fasting calorie restriction weight loss longevity CALERIE metabolic switch ketones insulin hypoglycemia sulfonylurea gliclazide SGLT2 inhibitor dapagliflozin ketoacidosis potassium hyperkalemia dialysis transplant tacrolimus uric acid gout kidney stones protein sarcopenia Ramadan Lent Filipino food printable fillable handout download">
  <div class="tile-icon dl" data-icon="clock"></div>
  <div class="tile-body">
    <div class="tile-title">Intermittent Fasting: Weight, Longevity and Your Kidneys</div>
    <div class="tile-meta"><span class="meta-tag tag-download">PDF Download</span></div>
    <div class="tile-teaser">Printable 9-page guide: what happens in the body during a fast (with a fuel-by-hour picture), what the trials show for weight and longevity, who should not fast, medicines to review first, a kidney-safe way to try it, a Filipino plate, Ramadan and when to stop.</div>
  </div>
  <span class="tile-arrow">↓</span>
</a>
<a href="../downloads/rcm-ckd-what-now.pdf" class="guide-tile" target="_blank" rel="noopener" data-tags="download patient caregiver" data-text="chronic kidney disease CKD newly diagnosed first visit roadmap eGFR urine albumin UACR albuminuria KFRE kidney failure risk cause diabetes hypertension glomerulonephritis slowing CKD dialysis not inevitable NSAIDs mefenamic acid herbal PhilHealth YAKAP follow-up plan printable fillable handout download companion">
  <div class="tile-icon dl" data-icon="kidney"></div>
  <div class="tile-body">
    <div class="tile-title">I Have CKD: What Do I Do Now? Your First-Visit Roadmap</div>
    <div class="tile-meta"><span class="meta-tag tag-download">PDF Download</span></div>
    <div class="tile-teaser">Printable 12-page illustrated roadmap for the newly diagnosed: your two numbers, why you feel fine, finding the cause, what can still improve, why most people never need dialysis (KFRE), your next three actions, PhilHealth YAKAP tests and a fill-in follow-up plan.</div>
  </div>
  <span class="tile-arrow">↓</span>
</a>
<a href="../downloads/rcm-dialysis-catheter-care.pdf" class="guide-tile" target="_blank" rel="noopener" data-tags="download patient caregiver dialysis" data-text="dialysis catheter permcath tunneled catheter temporary catheter femoral jugular dressing bathing sponge bath shower catheter infection fever chills bleeding cap clamp dislodged catheter fistula plan hemodialysis printable fillable handout download companion">
  <div class="tile-icon dl" data-icon="shield"></div>
  <div class="tile-body">
    <div class="tile-title">Caring for My Dialysis Catheter</div>
    <div class="tile-meta"><span class="meta-tag tag-download">PDF Download</span></div>
    <div class="tile-teaser">Printable 8-page illustrated booklet: tunneled or temporary catheter, keeping the dressing closed, clean and dry, safe bathing, what to do for fever, bleeding, a wet dressing, a loose cap or a catheter that slips out, and a plan to move to a fistula.</div>
  </div>
  <span class="tile-arrow">↓</span>
</a>
<a href="../downloads/rcm-first-month-hemodialysis.pdf" class="guide-tile" target="_blank" rel="noopener" data-tags="download patient caregiver dialysis" data-text="starting hemodialysis first month new dialysis patient session before during after dry weight target weight fluid limit cramps low blood pressure needle site bleeding missed session long weekend gap potassium dialysis day medicines insulin binders PhilHealth whom to call printable fillable handout download companion">
  <div class="tile-icon dl" data-icon="calendar"></div>
  <div class="tile-body">
    <div class="tile-title">My First Month on Hemodialysis</div>
    <div class="tile-meta"><span class="meta-tag tag-download">PDF Download</span></div>
    <div class="tile-teaser">Printable 12-page illustrated guide: the first month week by week, before, during and after a session, your target (dry) weight in plain words, medicines on dialysis days, why every full session matters, and a fill-in whom-to-call page.</div>
  </div>
  <span class="tile-arrow">↓</span>
</a>
<a href="../downloads/rcm-kidney-heart-protective-medicines.pdf" class="guide-tile" target="_blank" rel="noopener" data-tags="download patient caregiver" data-text="kidney protective medicines ACE inhibitor ARB losartan telmisartan SGLT2 inhibitor dapagliflozin empagliflozin finerenone semaglutide GLP-1 statin eGFR dip potassium sick day rules affordability generics CKD diabetes heart printable fillable handout download companion">
  <div class="tile-icon dl" data-icon="pill"></div>
  <div class="tile-body">
    <div class="tile-title">Medicines That Protect My Kidneys and Heart</div>
    <div class="tile-meta"><span class="meta-tag tag-download">PDF Download</span></div>
    <div class="tile-teaser">Printable 12-page illustrated guide: why take them when you feel well, the five protective medicine families with Philippine brands, the benefit in real numbers, the expected early eGFR dip, side effects, sick-day pauses, affordability, and a fill-in medicine table.</div>
  </div>
  <span class="tile-arrow">↓</span>
</a>
<a href="../downloads/rcm-choosing-kidney-treatment.pdf" class="guide-tile" target="_blank" rel="noopener" data-tags="download patient caregiver dialysis transplant" data-text="choosing kidney treatment options kidney failure hemodialysis peritoneal dialysis PD CAPD APD home hemodialysis incremental transplant living donor conservative kidney management supportive care no dialysis values worksheet access fistula PhilHealth PD Z benefit transplant Z benefit decision printable fillable handout download companion">
  <div class="tile-icon dl" data-icon="clipboard"></div>
  <div class="tile-body">
    <div class="tile-title">Choosing My Kidney Treatment</div>
    <div class="tile-meta"><span class="meta-tag tag-download">PDF Download</span></div>
    <div class="tile-teaser">Printable 16-page illustrated guide: in-center hemodialysis, peritoneal dialysis, transplant and conservative care side by side, with home needs, PhilHealth coverage, a values worksheet and questions for your team.</div>
  </div>
  <span class="tile-arrow">↓</span>
</a>
<a href="../downloads/rcm-living-well-kidney-symptoms.pdf" class="guide-tile" target="_blank" rel="noopener" data-tags="download patient caregiver dialysis" data-text="kidney symptoms itch pruritus tiredness fatigue sleep restless legs nausea appetite constipation pain cramps sexual health low mood depression symptom score IPOS-Renal NSAIDs magnesium laxatives star fruit printable fillable handout download companion">
  <div class="tile-icon dl" data-icon="heart"></div>
  <div class="tile-body">
    <div class="tile-title">Living Well With Kidney Symptoms</div>
    <div class="tile-meta"><span class="meta-tag tag-download">PDF Download</span></div>
    <div class="tile-teaser">Printable 16-page illustrated guide: a 0 to 10 symptom score sheet, then itch, tiredness, sleep, restless legs, nausea, constipation, cramps, pain, intimacy and mood, each with what helps, what to ask and what to avoid.</div>
  </div>
  <span class="tile-arrow">↓</span>
</a>
```
Page counts grow by 1–3 when the Codex figures (VISUAL-ABSTRACTS-MEDS.md) land in images/handouts/ and the handouts are rebuilt.
