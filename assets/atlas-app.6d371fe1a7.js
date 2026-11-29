/* Nephrology Visual Atlas: reading tools and the offline Atlas app (Dr. Rivero, Nov 29 2026).
   Source: assets/atlas-app.js (edit this). tools/atlas/build_atlas.py injects the per-plate data, writes the
   fingerprinted copy assets/atlas-app.<hash>.js and tags guides/nephrology-atlas.html with it.
   - Search covers the whole Atlas (every category) while you type; clearing it returns to the category you were in.
   - Each plate has its own address (#id): opening a plate updates the address bar, Back closes it, and a link to a
     plate in any category opens it.
   - Plate view: Share (the plate's own link) and Copy link; tap the picture for a full-screen viewer with pinch,
     wheel and double-tap zoom (the old double-click to a new tab is replaced; "Open original" stays in the viewer).
   - Under each plate: "In plain words" for patients and families, related guides (whose References sections are
     the sources for the topic), and the date the plate was added.
   - The Atlas app: a left drawer (plum "Imago" tab) to install it and save every plate for use without signal. */
(function () {
  'use strict';
  if (window.__rcmAtlas || typeof TABS === 'undefined') return;
  window.__rcmAtlas = true;
  var X = {"dates":{"a1":"2026-05-23","a10":"2026-05-23","a11":"2026-05-24","a12":"2026-05-24","a13":"2026-05-24","a14":"2026-05-24","a15":"2026-05-24","a16":"2026-05-24","a17":"2026-05-24","a18":"2026-05-24","a19":"2026-05-24","a2":"2026-05-23","a20":"2026-05-24","a21":"2026-05-24","a22":"2026-05-24","a23":"2026-06-18","a24":"2026-06-19","a25":"2026-06-19","a26":"2026-06-19","a27":"2026-06-19","a28":"2026-06-19","a29":"2026-06-19","a3":"2026-05-23","a30":"2026-06-19","a31":"2026-06-19","a32":"2026-06-19","a33":"2026-06-19","a34":"2026-06-19","a35":"2026-06-19","a36":"2026-06-19","a37":"2026-06-19","a38":"2026-06-19","a39":"2026-11-18","a4":"2026-05-23","a5":"2026-05-23","a6":"2026-05-23","a7":"2026-05-23","a8":"2026-05-23","a9":"2026-05-23","al1":"2026-06-04","al10":"2026-06-18","al11":"2026-06-18","al12":"2026-06-18","al2":"2026-06-04","al3":"2026-06-04","al4":"2026-06-04","al5":"2026-06-04","al6":"2026-06-04","al7":"2026-06-04","al8":"2026-06-18","al9":"2026-05-13","c1":"2026-05-23","c10":"2026-05-23","c11":"2026-05-23","c12":"2026-05-23","c13":"2026-05-24","c14":"2026-05-24","c15":"2026-05-24","c16":"2026-06-04","c17":"2026-06-04","c18":"2026-06-04","c19":"2026-06-04","c2":"2026-05-23","c20":"2026-06-18","c21":"2026-05-09","c22":"2026-06-18","c23":"2026-05-13","c24":"2026-05-12","c25":"2026-06-18","c26":"2026-06-18","c27":"2026-06-18","c28":"2026-06-18","c29":"2026-11-18","c3":"2026-05-23","c30":"2026-11-18","c31":"2026-11-18","c4":"2026-05-23","c5":"2026-05-23","c6":"2026-05-23","c7":"2026-05-23","c8":"2026-05-23","c9":"2026-05-23","e1":"2026-05-23","e2":"2026-05-23","e3":"2026-05-23","e4":"2026-05-23","e5":"2026-05-23","e6":"2026-05-23","e7":"2026-05-23","e8":"2026-05-23","lm1":"2026-06-04","lm10":"2026-06-04","lm11":"2026-06-04","lm2":"2026-06-04","lm3":"2026-06-04","lm4":"2026-06-04","lm5":"2026-06-04","lm6":"2026-06-04","lm7":"2026-06-04","lm8":"2026-06-04","lm9":"2026-06-04","p1":"2026-05-23","p10":"2026-05-23","p11":"2026-05-23","p12":"2026-05-23","p13":"2026-11-18","p14":"2026-05-23","p15":"2026-05-23","p16":"2026-05-23","p17":"2026-05-23","p18":"2026-05-23","p19":"2026-05-24","p2":"2026-05-23","p20":"2026-05-24","p21":"2026-05-24","p22":"2026-05-24","p23":"2026-11-18","p24":"2026-11-18","p3":"2026-05-23","p4":"2026-05-23","p5":"2026-05-23","p6":"2026-05-23","p7":"2026-05-23","p8":"2026-05-23","p9":"2026-05-23","rx1":"2026-06-18","rx10":"2026-06-18","rx11":"2026-06-18","rx12":"2026-06-18","rx13":"2026-06-18","rx14":"2026-06-18","rx2":"2026-06-18","rx3":"2026-06-18","rx4":"2026-06-18","rx5":"2026-06-18","rx6":"2026-06-18","rx7":"2026-06-18","rx8":"2026-06-18","rx9":"2026-06-18"},"plates":{"a1":{"guides":[["kidney-functions","Your Kidneys: The Master Regulators of Your Body"],["understanding-ckd","Taking Charge of CKD: Understanding Your Kidney Disease"]],"plain":"A slice through the kidney: the outer layer holds the tiny filters, the inner part collects the urine, and the urine drains into a funnel that leads to the ureter."},"a10":{"guides":[["managing-kidney-stones","Managing Kidney Stones"]],"plain":"The path urine takes inside the kidney and down to the bladder, and the narrow spots where kidney stones tend to get stuck."},"a11":{"guides":[["kidney-functions","Your Kidneys: The Master Regulators of Your Body"],["kidney-physiology","How Your Kidneys Work — Kidney Physiology"]],"plain":"The whole urinary system on one page: two kidneys make urine, two tubes carry it to the bladder, and the urethra empties it."},"a12":{"guides":[["understanding-lab-results","Understanding Your Lab Results"],["hematuria-blood-in-urine","Red Alert: Blood in Your Urine — When to Worry, When to Wait"]],"plain":"How the urinary system looks on a CT scan, with each part labeled."},"a13":{"guides":[["preventing-uti","Why UTIs Keep Coming Back — And How to Finally Stop Them"],["prostate-enlargement","When Your Prostate Blocks the Flow: A Guide to BPH"]],"plain":"How the lower urinary tract differs between men and women; the shorter urethra in women is one reason bladder infections are more common in women."},"a14":{"guides":[["nervous-system-of-the-kidney","The Nervous System of the Kidney — Renal Nerves Explained"],["managing-kidney-stones","Managing Kidney Stones"]],"plain":"Where the kidney's lymph drains, how its nerves are wired, and why kidney pain can be felt in the back, side or groin."},"a15":{"guides":[["managing-hypertension","Managing High Blood Pressure"],["kidney-physiology","How Your Kidneys Work — Kidney Physiology"]],"plain":"A small sensor next to each filter checks blood pressure and salt and releases renin, the hormone that starts the body's blood pressure system."},"a16":{"guides":[["prostate-enlargement","When Your Prostate Blocks the Flow: A Guide to BPH"],["sexual-health-intimacy-ckd","Sexual Health &amp; Intimacy in CKD / ESRD"]],"plain":"The male urinary and reproductive organs together, and where they matter for kidney care."},"a17":{"guides":[["ckd-and-pregnancy","CKD and Pregnancy — A Comprehensive Guide"],["preventing-uti","Why UTIs Keep Coming Back — And How to Finally Stop Them"]],"plain":"The female urinary and reproductive organs together, and where they matter for kidney care, including the short urethra and pregnancy."},"a18":{"guides":[["kidney-physiology","How Your Kidneys Work — Kidney Physiology"],["kidney-functions","Your Kidneys: The Master Regulators of Your Body"]],"plain":"How urine is made in three steps: the kidney filters the blood, takes back what the body needs, and adds what it must get rid of."},"a19":{"guides":[["metabolic-acidosis-ckd","Metabolic Acidosis in CKD — The Silent Bicarbonate Drop Linked to Faster Kidney Loss"]],"plain":"How the kidneys keep the blood from becoming too acidic, by saving bicarbonate and removing acid in the urine."},"a2":{"guides":[["kidney-functions","Your Kidneys: The Master Regulators of Your Body"]],"plain":"What a kidney looks like from the outside: a bean-shaped organ with a smooth covering and a notch where the blood vessels and the ureter enter and leave."},"a20":{"guides":[["contrast-nephropathy","Contrast and the Kidneys: Understanding Contrast-Associated AKI Without Delaying Needed Care"],["hematuria-blood-in-urine","Red Alert: Blood in Your Urine — When to Worry, When to Wait"]],"plain":"A CT urogram takes pictures before and after contrast dye to look at the kidneys, ureters and bladder."},"a21":{"guides":[["contrast-nephropathy","Contrast and the Kidneys: Understanding Contrast-Associated AKI Without Delaying Needed Care"]],"plain":"An MRI of the urinary tract, used when radiation or iodine contrast is best avoided."},"a22":{"guides":[["how-to-properly-assess-kidney-function","How to Properly Assess Your Kidney Function: Creatinine, eGFR, Cystatin C &amp; Urine ACR"]],"plain":"Nuclear kidney scans use a small tracer to show how well each kidney works and drains."},"a23":{"guides":[["managing-hypertension","Managing High Blood Pressure"],["slowing-ckd-progression","Slowing CKD Progression"]],"plain":"The hormone system that raises blood pressure and holds on to salt, and how common kidney-protecting medicines block it."},"a24":{"guides":[["anemia-management","Anemia Management"],["epo-resistant-renal-anemia","EPO-Resistant Renal Anemia: ESA Hyporesponsiveness in CKD"]],"plain":"The kidneys sense oxygen and make erythropoietin, the hormone that tells the bone marrow to make red blood cells. Damaged kidneys make less, which causes anemia."},"a25":{"guides":[["anemia-management","Anemia Management"]],"plain":"The cell switch that senses oxygen and controls how much erythropoietin is made."},"a26":{"guides":[["vitamin-d-philippines-kidney-disease","Vitamin D in the Philippines: The Sunshine Paradox and the Kidney Connection"],["ckd-mbd","CKD-MBD: Kidney, Bone &amp; Heart"]],"plain":"Vitamin D from the sun and food is switched on to its active form in the kidneys. Damaged kidneys do this less well."},"a27":{"guides":[["phosphorus-ckd","Phosphorus: The Silent Threat in CKD"],["novel-regulators-mineral-metabolism","Novel Regulators and Functions in Mineral Metabolism"]],"plain":"Klotho and FGF23 are partners that help the kidneys get rid of phosphate and protect blood vessels."},"a28":{"guides":[["ckd-mbd","CKD-MBD: Kidney, Bone &amp; Heart"],["phosphorus-ckd","Phosphorus: The Silent Threat in CKD"]],"plain":"How the kidneys, bones, gut and hormones keep calcium and phosphate in balance."},"a29":{"guides":[["ckd-associated-osteoporosis","CKD-Associated Osteoporosis — Bringing Skeletal Fragility &amp; CKD-MBD Under One Clinical Umbrella"],["ckd-mbd","CKD-MBD: Kidney, Bone &amp; Heart"]],"plain":"Bone and kidney talk to each other through hormones, and kidney disease can weaken bones."},"a3":{"guides":[["kidney-physiology","How Your Kidneys Work — Kidney Physiology"],["kidney-functions","Your Kidneys: The Master Regulators of Your Body"]],"plain":"How blood reaches every part of the kidney: one main artery splits into smaller and smaller branches until it reaches each tiny filter."},"a30":{"guides":[["kidney-glucose-homeostasis","Your Kidneys and Blood Sugar: How the Kidney Controls Glucose"]],"plain":"Besides the liver, the kidneys also make sugar for the body, especially between meals."},"a31":{"guides":[["magnesium-supplements-ckd","Magnesium Supplements and Kidney Disease: What the Different Forms Really Do"]],"plain":"How the kidneys keep magnesium at the right level."},"a32":{"guides":[["potassium-hyperkalemia-ckd","Potassium & Hyperkalemia in CKD"]],"plain":"How the kidneys remove extra potassium, which keeps the heartbeat steady."},"a33":{"guides":[["dysnatremia","Dysnatremia: When Blood Sodium Is Too Low or Too High"]],"plain":"How a brain hormone tells the kidneys to keep or release water, which controls the body's water balance."},"a34":{"guides":[["kidney-physiology","How Your Kidneys Work — Kidney Physiology"]],"plain":"How the kidney makes urine strong when the body needs to save water."},"a35":{"guides":[["medicines-and-your-kidneys","Multiple Medicines and Your Kidneys"],["medication-operational-guide","The CKD Prescriber's Playbook"]],"plain":"How the kidneys push many medicines and toxins into the urine, which is why some medicine doses change in kidney disease."},"a36":{"guides":[["inflammation-in-dialysis","Inflammation in Dialysis: From Biology to Bedside Decisions"],["interorgan-crosstalk-kidney-health-disease","Interorgan Crosstalk in Kidney Health and Disease: How the Kidneys Talk to the Heart, Lungs, Liver, Gut, Bone, Blood, Brain and Muscle"]],"plain":"The kidney is not only a target of the immune system; its own cells help sense and steer inflammation."},"a37":{"guides":[["heart-kidney-connection","Heart & Kidney Connection — When Protecting One Saves Both"],["cardio-kidney-metabolic-syndrome","Cardiovascular-Kidney-Metabolic Syndrome: Your Heart, Kidneys and Metabolism Are Connected"]],"plain":"The many ways healthy kidneys protect the heart and blood vessels."},"a38":{"guides":[["kidney-functions","Your Kidneys: The Master Regulators of Your Body"]],"plain":"The kidney balances water, salt, acid, minerals and blood pressure at the same time, more than any other organ."},"a39":{"guides":[["pocus-nephrology","Point-of-Care Ultrasound in Nephrology — A Bedside Field Guide for Clinicians &amp; Trainees"]],"plain":"How a doctor uses a bedside ultrasound to look at the kidneys and bladder, and how to avoid common look-alikes."},"a4":{"guides":[["kidney-physiology","How Your Kidneys Work — Kidney Physiology"]],"plain":"A 3D view of the kidney's blood vessels, showing how they arch and branch through the kidney."},"a5":{"guides":[["kidney-physiology","How Your Kidneys Work — Kidney Physiology"],["kidney-energy","Kidney Energy: How Your Kidneys Power Filtration, Reabsorption, Repair, and Survival"]],"plain":"The nephron is the kidney's working unit. This shows each part of it and what it does as it turns filtered blood into urine."},"a6":{"guides":[["kidney-physiology","How Your Kidneys Work — Kidney Physiology"]],"plain":"A 3D view of a nephron with a long loop that dips deep into the kidney; these long loops help the kidney make concentrated urine."},"a7":{"guides":[["proteins-proteinuria","Proteins & Proteinuria"],["nephrotic-syndrome","Nephrotic Syndrome: When the Kidney Filter Leaks Protein"]],"plain":"The kidney's filter up close: three layers that let water and waste through but hold back blood cells and protein."},"a8":{"guides":[["nephrotic-syndrome","Nephrotic Syndrome: When the Kidney Filter Leaks Protein"],["proteins-proteinuria","Proteins & Proteinuria"]],"plain":"The special cells that wrap the kidney's filters. When they are damaged, protein leaks into the urine."},"a9":{"guides":[["kidney-functions","Your Kidneys: The Master Regulators of Your Body"],["pocus-nephrology","Point-of-Care Ultrasound in Nephrology — A Bedside Field Guide for Clinicians &amp; Trainees"]],"plain":"Where the kidneys sit in the body: at the back of the belly, under the lower ribs, on either side of the spine, with the right kidney a little lower."},"al1":{"guides":[["understanding-ckd","Taking Charge of CKD: Understanding Your Kidney Disease"],["slowing-ckd-progression","Slowing CKD Progression"]],"plain":"The CKD heat map: kidney function and urine protein together show the risk, from green (low) to red (very high)."},"al10":{"guides":[["heart-failure-ckd","Heart Failure &amp; Chronic Kidney Disease"],["heart-kidney-connection","Heart & Kidney Connection — When Protecting One Saves Both"]],"plain":"How a weak heart and weak kidneys can drag each other down in a spiral."},"al11":{"guides":[["potassium-hyperkalemia-ckd","Potassium & Hyperkalemia in CKD"]],"plain":"Why potassium builds up when the kidneys are weak, and why that is a risk to the heart."},"al12":{"guides":[["metabolic-acidosis-ckd","Metabolic Acidosis in CKD — The Silent Bicarbonate Drop Linked to Faster Kidney Loss"]],"plain":"Why the blood becomes too acidic when the kidneys are weak."},"al2":{"guides":[["ckd-mbd","CKD-MBD: Kidney, Bone &amp; Heart"]],"plain":"How kidney disease upsets calcium, phosphate, vitamin D and parathyroid hormone, and how that harms bones and blood vessels."},"al3":{"guides":[["diabetes-kidneys","Diabetes & Your Kidneys"]],"plain":"The stages of diabetic kidney disease over time, and where treatment can make a difference at each stage."},"al4":{"guides":[["heart-failure-ckd","Heart Failure &amp; Chronic Kidney Disease"],["heart-kidney-connection","Heart & Kidney Connection — When Protecting One Saves Both"]],"plain":"Heart and kidney problems feed each other. This shows the five types of cardiorenal syndrome."},"al5":{"guides":[["potassium-hyperkalemia-ckd","Potassium & Hyperkalemia in CKD"]],"plain":"A step-by-step plan doctors use to treat high potassium, depending on how high it is and the heart tracing."},"al6":{"guides":[["metabolic-acidosis-ckd","Metabolic Acidosis in CKD — The Silent Bicarbonate Drop Linked to Faster Kidney Loss"]],"plain":"A map doctors use to work out acid-base problems in the blood."},"al7":{"guides":[["dysnatremia","Dysnatremia: When Blood Sodium Is Too Low or Too High"]],"plain":"How doctors work out the cause of low blood sodium and correct it safely."},"al8":{"guides":[["ckd-mbd","CKD-MBD: Kidney, Bone &amp; Heart"],["phosphorus-ckd","Phosphorus: The Silent Threat in CKD"]],"plain":"Why failing kidneys raise phosphate and parathyroid hormone, and how that can stiffen blood vessels."},"al9":{"guides":[["anemia-management","Anemia Management"],["understanding-iron","Iron — Fueling Every Red Cell in Your Blood"]],"plain":"Why kidney disease causes anemia: less erythropoietin and less available iron."},"c1":{"guides":[["polycystic-kidney-disease","Polycystic Kidney Disease (PKD)"],["kidney-cancers","Kidney Cancers"]],"plain":"Most kidney cysts are simple and harmless. This shows how doctors grade cysts on a scan to decide which need a closer look."},"c10":{"guides":[["calcium-disorders-and-kidney-stones","Calcium in the Blood, Calcium in the Urine, and Kidney Stones"]],"plain":"Nephrocalcinosis is calcium deposited in the kidney tissue itself. This shows where it forms and its causes."},"c11":{"guides":[["managing-kidney-stones","Managing Kidney Stones"],["prostate-enlargement","When Your Prostate Blocks the Flow: A Guide to BPH"]],"plain":"Hydronephrosis is swelling of the kidney when urine cannot drain. This shows its grades, causes and treatment."},"c12":{"guides":[["prostate-enlargement","When Your Prostate Blocks the Flow: A Guide to BPH"]],"plain":"An enlarged prostate can block urine flow, and the back-pressure can harm the bladder and kidneys."},"c13":{"guides":[["preventing-uti","Why UTIs Keep Coming Back — And How to Finally Stop Them"],["recurrent-uti-ckd","Recurrent UTI as a CKD Peril"]],"plain":"Vesicoureteral reflux means urine flows back up from the bladder toward the kidney. This shows its grades and how it is managed."},"c14":{"guides":[["nsaid-kidney-injury","NSAID-Induced Kidney Injury"]],"plain":"The tips of the kidney's inner pyramids can be damaged by poor blood flow, some medicines or infection; this shows the causes and how it looks on scans."},"c15":{"guides":[["preventing-uti","Why UTIs Keep Coming Back — And How to Finally Stop Them"],["recurrent-uti-ckd","Recurrent UTI as a CKD Peril"]],"plain":"Why urinary tract infections happen, and why women get them more often than men."},"c16":{"guides":[["glomerulonephritis","Glomerulonephritis: When Kidney Filters Become Inflamed"]],"plain":"How different kinds of glomerulonephritis look under special immune staining of a kidney biopsy."},"c17":{"guides":[["nephrotic-syndrome","Nephrotic Syndrome: When the Kidney Filter Leaks Protein"],["nephritic-syndromes","Nephritic Syndrome: Recognize It, Act Fast, Find the Cause"]],"plain":"Nephrotic syndrome leaks protein and causes swelling; nephritic syndrome shows blood in the urine and high blood pressure. This compares the two."},"c18":{"guides":[["acute-kidney-injury-on-ckd","Acute Kidney Injury on Top of CKD (AKI-on-CKD)"],["aki-does-not-end-at-discharge","AKI Does Not End at Discharge: 90-Day Recovery Guide"]],"plain":"Acute kidney injury can come from poor blood flow to the kidney, damage inside it, or a blockage after it."},"c19":{"guides":[["strengthening-kidney-resilience-to-aki","Strengthening Kidney Resilience to AKI"],["acute-kidney-injury-on-ckd","Acute Kidney Injury on Top of CKD (AKI-on-CKD)"]],"plain":"Acute tubular necrosis: the kidney's tubules are injured by low blood flow or by toxins, and this compares the two."},"c2":{"guides":[["born-small-kidneys-for-life","Born Small, Kidneys for Life: Birth History and Kidney Health"]],"plain":"A horseshoe kidney: the two kidneys are joined at the bottom, a difference people are born with."},"c20":{"guides":[["diabetes-kidneys","Diabetes & Your Kidneys"],["metabolic-reprogramming-dkd","Metabolic Reprogramming in Diabetic Kidney Disease: From Fuel Selection to Ferroptosis"]],"plain":"How high blood sugar strains the kidney's filters over years, and how that leads to lost kidney function."},"c21":{"guides":[["hypertensive-kidney-disease","Hypertensive Kidney Disease (Non-Diabetic)"],["managing-hypertension","Managing High Blood Pressure"]],"plain":"How long-term high blood pressure damages the kidney's small blood vessels and filters."},"c22":{"guides":[["igan-guide","IgA Nephropathy — The Kidney Disease You Didn't Know You Had"]],"plain":"In IgA nephropathy, abnormal antibodies collect in the kidney's filters and inflame them."},"c23":{"guides":[["nsaid-kidney-injury","NSAID-Induced Kidney Injury"],["pain-management-ckd","Hurt Without Harm: A Guide to Safe Pain Relief in Kidney Disease"]],"plain":"How pain relievers like ibuprofen can harm the kidneys, especially when the body is dry or on certain blood pressure medicines."},"c24":{"guides":[["contrast-nephropathy","Contrast and the Kidneys: Understanding Contrast-Associated AKI Without Delaying Needed Care"]],"plain":"How the contrast dye used in some scans can stress the kidneys."},"c25":{"guides":[["lupus-nephritis","Lupus Nephritis — When Your Immune System Attacks Your Kidneys"]],"plain":"In lupus nephritis, the immune system's antibodies deposit in the kidney's filters and inflame them."},"c26":{"guides":[["nephrotic-syndrome","Nephrotic Syndrome: When the Kidney Filter Leaks Protein"]],"plain":"In FSGS, damage to the cells that wrap the filters causes scarring in parts of some filters and protein in the urine."},"c27":{"guides":[["nephrotic-syndrome","Nephrotic Syndrome: When the Kidney Filter Leaks Protein"],["glomerulonephritis","Glomerulonephritis: When Kidney Filters Become Inflamed"]],"plain":"In membranous nephropathy, antibodies attack the filter's outer cells and cause heavy protein loss."},"c28":{"guides":[["aki-icu-dialysis-decisions","Dialysis Decisions in the ICU: AKI, Prognosis &amp; Time-Limited Trials"],["tropical-infection-aki","Fever and Kidney Injury in the Tropics: Scrub Typhus, Malaria, Leptospirosis and Dengue"]],"plain":"How a severe infection throughout the body can injure the kidneys."},"c29":{"guides":[["understanding-lab-results","Understanding Your Lab Results"],["hematuria-blood-in-urine","Red Alert: Blood in Your Urine — When to Worry, When to Wait"]],"plain":"What a urine microscope test can show, and how each finding points to where the kidney is injured."},"c3":{"guides":[["born-small-kidneys-for-life","Born Small, Kidneys for Life: Birth History and Kidney Health"],["renal-plasticity-clinician","The Silent Kidney: Compensation, Concealment and Renal Plasticity"]],"plain":"Some people are born with one kidney. The single kidney grows larger and does extra work."},"c30":{"guides":[["understanding-lab-results","Understanding Your Lab Results"],["unlocking-urine-electrolytes-clinician","Unlocking Urine Electrolytes: A Practical Clinician Guide"]],"plain":"More urine microscope findings, such as white cell casts, fat and crystals, and what each suggests."},"c31":{"guides":[["glomerulonephritis","Glomerulonephritis: When Kidney Filters Become Inflamed"]],"plain":"Where immune deposits sit in the kidney's filter, and how a biopsy shows them."},"c4":{"guides":[["polycystic-kidney-disease","Polycystic Kidney Disease (PKD)"]],"plain":"In polycystic kidney disease, many fluid-filled cysts grow and enlarge both kidneys over time."},"c5":{"guides":[["born-small-kidneys-for-life","Born Small, Kidneys for Life: Birth History and Kidney Health"]],"plain":"A duplex kidney has two drainage tubes instead of one, a difference people are born with."},"c6":{"guides":[["kidney-cancers","Kidney Cancers"]],"plain":"Renal cell carcinoma is the most common kidney cancer. This shows how it looks and how its stage is set."},"c7":{"guides":[["difficult-to-control-hypertension","When Blood Pressure Stays High: Difficult-to-Control and Resistant Hypertension"]],"plain":"Narrowing of the kidney artery reduces blood flow to the kidney and can raise blood pressure."},"c8":{"guides":[["pocus-nephrology","Point-of-Care Ultrasound in Nephrology — A Bedside Field Guide for Clinicians &amp; Trainees"],["understanding-ckd","Taking Charge of CKD: Understanding Your Kidney Disease"]],"plain":"How kidney diseases that affect both kidneys look on ultrasound."},"c9":{"guides":[["understanding-ckd","Taking Charge of CKD: Understanding Your Kidney Disease"],["glomerulonephritis","Glomerulonephritis: When Kidney Filters Become Inflamed"]],"plain":"How seven common diseases change the kidney, side by side, from diabetes to lupus."},"e1":{"guides":[["born-small-kidneys-for-life","Born Small, Kidneys for Life: Birth History and Kidney Health"]],"plain":"The kidney develops in stages before birth. The first, simplest stage appears very early in pregnancy and disappears."},"e2":{"guides":[["born-small-kidneys-for-life","Born Small, Kidneys for Life: Birth History and Kidney Health"]],"plain":"The second stage of kidney development before birth, which works briefly and then gives way to the permanent kidney."},"e3":{"guides":[["born-small-kidneys-for-life","Born Small, Kidneys for Life: Birth History and Kidney Health"]],"plain":"How the permanent kidney begins: a small bud meets nearby tissue, and each signals the other to grow."},"e4":{"guides":[["born-small-kidneys-for-life","Born Small, Kidneys for Life: Birth History and Kidney Health"]],"plain":"The bud branches again and again to form the kidney's drainage system."},"e5":{"guides":[["born-small-kidneys-for-life","Born Small, Kidneys for Life: Birth History and Kidney Health"]],"plain":"How new nephrons, the kidney's working units, form before birth."},"e6":{"guides":[["born-small-kidneys-for-life","Born Small, Kidneys for Life: Birth History and Kidney Health"]],"plain":"Before birth, the kidneys move up from the pelvis to their place under the ribs and turn as they go."},"e7":{"guides":[["born-small-kidneys-for-life","Born Small, Kidneys for Life: Birth History and Kidney Health"],["ckd-and-pregnancy","CKD and Pregnancy — A Comprehensive Guide"]],"plain":"From early pregnancy, the baby's kidneys make urine, which becomes most of the fluid around the baby."},"e8":{"guides":[["born-small-kidneys-for-life","Born Small, Kidneys for Life: Birth History and Kidney Health"],["ckd-children-young-adults","CKD in Children &amp; Young Adults"]],"plain":"Which birth differences of the kidney happen when each step of development goes wrong."},"lm1":{"guides":[["ckd-blood-pressure-target-standardized","KDIGO Blood Pressure Target in CKD: What &ldquo;Below 120&rdquo; Really Means | RenalCareMatters"],["slowing-ckd-progression","Slowing CKD Progression"]],"plain":"Major studies on blood pressure and diet in kidney disease, which shaped today's targets."},"lm10":{"guides":[["kidney-transplant","Beyond Dialysis: Understanding Kidney Transplant"]],"plain":"Major studies that shaped the anti-rejection medicines used after a kidney transplant."},"lm11":{"guides":[["hemodiafiltration-new-standard","Is Hemodiafiltration the New Standard? High-Volume HDF vs High-Flux Hemodialysis"],["hemodiafiltration-deep-dive","Hemodiafiltration Deep Dive: What the Evidence Has Taught Us"]],"plain":"The studies comparing hemodiafiltration with standard hemodialysis."},"lm2":{"guides":[["slowing-ckd-progression","Slowing CKD Progression"]],"plain":"The studies that showed blood pressure medicines like ACE inhibitors and ARBs protect the kidneys."},"lm3":{"guides":[["diabetes-kidneys","Diabetes & Your Kidneys"],["sugar-control-kidney-disease","Blood Sugar and Your Kidneys: Breaking the Glycemic-Renal Cycle"]],"plain":"The studies that showed good blood sugar control protects the kidneys in diabetes."},"lm4":{"guides":[["slowing-ckd-progression","Slowing CKD Progression"],["new-therapeutic-agents-ckd","New Therapeutic Agents for CKD"]],"plain":"The studies that made SGLT2 inhibitor medicines a cornerstone of protecting the kidneys and heart."},"lm5":{"guides":[["cardio-kidney-metabolic-syndrome","Cardiovascular-Kidney-Metabolic Syndrome: Your Heart, Kidneys and Metabolism Are Connected"],["slowing-ckd-progression","Slowing CKD Progression"]],"plain":"The four groups of medicines that now protect the heart and kidneys in diabetes and kidney disease."},"lm6":{"guides":[["new-therapeutic-agents-ckd","New Therapeutic Agents for CKD"]],"plain":"The studies of finerenone, a newer medicine that protects the kidneys and heart in diabetic kidney disease."},"lm7":{"guides":[["glp1-ozempic-ckd","GLP-1 Drugs & Your Kidneys"]],"plain":"The FLOW study, which showed a GLP-1 medicine (semaglutide) protects the kidneys in diabetes."},"lm8":{"guides":[["esa-dose-cancer-risk","More EPO Is Not Better: ESA Dose, Hemoglobin Targets &amp; Cancer Risk in Dialysis"],["anemia-management","Anemia Management"]],"plain":"The studies that showed aiming too high with anemia medicines can do harm."},"lm9":{"guides":[["dialysis-adequacy","Dialysis Adequacy — Is Your Dialysis Really Working?"]],"plain":"Major studies on how much dialysis is enough and how to improve dialysis outcomes."},"p1":{"guides":[["glomerulonephritis","Glomerulonephritis: When Kidney Filters Become Inflamed"],["nephrotic-syndrome","Nephrotic Syndrome: When the Kidney Filter Leaks Protein"]],"plain":"A kidney biopsy takes a tiny piece of kidney with a needle, guided by ultrasound, to find the cause of kidney disease."},"p10":{"guides":[["hemodialysis-access-lifeline","Transforming the Achilles Heel of Hemodialysis Access into a &quot;Lifeline That Lasts for a Lifetime&quot;"],["dialysis-access-care","Dialysis Access Care: Your Lifeline — Protect It Every Day"]],"plain":"An AV fistula joins an artery to a vein in the arm so the vein grows strong enough for dialysis needles. This shows how it is made, how it matures, and how it is used."},"p11":{"guides":[["hemodialysis-access-lifeline","Transforming the Achilles Heel of Hemodialysis Access into a &quot;Lifeline That Lasts for a Lifetime&quot;"],["dialysis-access-care","Dialysis Access Care: Your Lifeline — Protect It Every Day"]],"plain":"An AV graft is a soft tube placed under the skin between an artery and a vein, used for dialysis when a fistula is not possible."},"p12":{"guides":[["hemodialysis-access-lifeline","Transforming the Achilles Heel of Hemodialysis Access into a &quot;Lifeline That Lasts for a Lifetime&quot;"]],"plain":"How a blocked or narrowed dialysis access is checked with dye and opened again."},"p13":{"guides":[["crrt-continuous-renal-replacement-therapy","Continuous Renal Replacement Therapy (CRRT): A Clinical Reference — Basics to Advanced"]],"plain":"CRRT is slow, round-the-clock dialysis used in intensive care for very sick patients."},"p14":{"guides":[["anti-gbm-disease","Anti-GBM Disease (Goodpasture Disease): A Kidney and Lung Emergency"]],"plain":"Plasma exchange removes the liquid part of the blood, with harmful antibodies in it, and replaces it."},"p15":{"guides":[["kidney-transplant","Beyond Dialysis: Understanding Kidney Transplant"]],"plain":"Where a transplanted kidney is placed, low in the belly, and how it is connected to the blood vessels and bladder."},"p16":{"guides":[["polycystic-kidney-disease","Polycystic Kidney Disease (PKD)"]],"plain":"Keyhole surgery to remove the top of a kidney cyst, or to repair a narrowing where the kidney drains into the ureter."},"p17":{"guides":[["hematuria-blood-in-urine","Red Alert: Blood in Your Urine — When to Worry, When to Wait"]],"plain":"Removing a bladder tumor through the urethra with a scope, without an open cut."},"p18":{"guides":[["prostate-cancer-ckd","Prostate Cancer and CKD: What Every Patient Should Know"]],"plain":"Robot-assisted surgery to remove the prostate for prostate cancer."},"p19":{"guides":[["managing-kidney-stones","Managing Kidney Stones"]],"plain":"The safest paths into the kidney for a drainage tube or for removing large stones through the back."},"p2":{"guides":[["managing-kidney-stones","Managing Kidney Stones"]],"plain":"A nephrostomy tube is placed through the back into the kidney to drain urine when it is blocked."},"p20":{"guides":[["peritoneal-dialysis-ckd","Peritoneal Dialysis: Your Complete Guide"]],"plain":"The lining of the belly works as the filter in peritoneal dialysis. This shows its layers and how waste and water pass through it."},"p21":{"guides":[["hemodialysis-access-lifeline","Transforming the Achilles Heel of Hemodialysis Access into a &quot;Lifeline That Lasts for a Lifetime&quot;"],["avf-aneurysm-and-changes","Understanding Your Fistula After Years on Dialysis"]],"plain":"Balloon angioplasty widens a narrowed spot in a fistula so dialysis can continue."},"p22":{"guides":[["avf-aneurysm-and-changes","Understanding Your Fistula After Years on Dialysis"]],"plain":"How to recognize a bulge in a fistula or graft, when it is risky, and how it is repaired."},"p23":{"guides":[["hemodialysis-modalities","Hemodialysis Modalities Explained"],["living-with-dialysis","Staying Well on Dialysis — What Every HD Patient Must Know"]],"plain":"Hemodialysis step by step: blood goes out to the machine's filter, is cleaned by the dialysis fluid, and comes back to the body."},"p24":{"guides":[["kidney-transplant","Beyond Dialysis: Understanding Kidney Transplant"],["transplant-allograft-failure","Kidney Transplant Failure — Understanding Rejection &amp; What Comes Next"]],"plain":"How a doctor checks a transplanted kidney with ultrasound."},"p3":{"guides":[["managing-kidney-stones","Managing Kidney Stones"]],"plain":"Shock wave lithotripsy breaks kidney stones into small pieces from outside the body, so they can pass in the urine."},"p4":{"guides":[["managing-kidney-stones","Managing Kidney Stones"]],"plain":"A double-J stent is a thin tube placed inside the ureter to keep urine draining from the kidney to the bladder."},"p5":{"guides":[["kidney-cancers","Kidney Cancers"]],"plain":"The types of kidney removal surgery: all of the kidney, the kidney with the tissue around it, or only part of it."},"p6":{"guides":[["peritoneal-dialysis-ckd","Peritoneal Dialysis: Your Complete Guide"]],"plain":"How the soft tube for peritoneal dialysis is placed in the belly."},"p7":{"guides":[["peritoneal-dialysis-ckd","Peritoneal Dialysis: Your Complete Guide"]],"plain":"Peritoneal dialysis: fluid goes into the belly, draws out waste and extra water through the belly lining, then is drained out."},"p8":{"guides":[["dialysis-access-care","Dialysis Access Care: Your Lifeline — Protect It Every Day"]],"plain":"A temporary dialysis catheter is placed in a large neck vein, guided by ultrasound."},"p9":{"guides":[["dialysis-access-care","Dialysis Access Care: Your Lifeline — Protect It Every Day"],["dialysis-access-infection","When the Access Gets Infected"]],"plain":"A tunneled dialysis catheter (permcath) runs under the skin of the chest into a large neck vein, for longer use."},"rx1":{"guides":[["code-blue-acls-dialysis-unit","Efficient Handling of Code Blues &amp; ACLS in a Dialysis Unit"]],"plain":"The steps of basic life support for health workers: check, call, push hard and fast, and use the defibrillator (AED) early."},"rx10":{"guides":[["code-blue-acls-dialysis-unit","Efficient Handling of Code Blues &amp; ACLS in a Dialysis Unit"]],"plain":"What hospital teams do when a child's heartbeat is too slow."},"rx11":{"guides":[["code-blue-acls-dialysis-unit","Efficient Handling of Code Blues &amp; ACLS in a Dialysis Unit"]],"plain":"What hospital teams do when a child's heartbeat is too fast."},"rx12":{"guides":[["code-blue-acls-dialysis-unit","Efficient Handling of Code Blues &amp; ACLS in a Dialysis Unit"]],"plain":"The care a child needs after the heart has been restarted."},"rx13":{"guides":[["code-blue-acls-dialysis-unit","Efficient Handling of Code Blues &amp; ACLS in a Dialysis Unit"]],"plain":"The backup plans an anesthesia or emergency team follows when a breathing tube is hard to place."},"rx14":{"guides":[["code-blue-acls-dialysis-unit","Efficient Handling of Code Blues &amp; ACLS in a Dialysis Unit"],["hemodialysis-complications","Managing Complications of Hemodialysis"]],"plain":"What changes when a heart stops during dialysis: stop the fluid removal, return the blood, and follow the usual resuscitation steps without delaying CPR."},"rx2":{"guides":[["code-blue-acls-dialysis-unit","Efficient Handling of Code Blues &amp; ACLS in a Dialysis Unit"]],"plain":"The algorithm hospital teams follow when an adult's heart stops."},"rx3":{"guides":[["code-blue-acls-dialysis-unit","Efficient Handling of Code Blues &amp; ACLS in a Dialysis Unit"]],"plain":"What hospital teams do when an adult's heartbeat is too slow and causing symptoms."},"rx4":{"guides":[["code-blue-acls-dialysis-unit","Efficient Handling of Code Blues &amp; ACLS in a Dialysis Unit"]],"plain":"What hospital teams do when an adult's heartbeat is too fast and causing symptoms."},"rx5":{"guides":[["code-blue-acls-dialysis-unit","Efficient Handling of Code Blues &amp; ACLS in a Dialysis Unit"]],"plain":"The care an adult needs after the heart has been restarted."},"rx6":{"guides":[["code-blue-acls-dialysis-unit","Efficient Handling of Code Blues &amp; ACLS in a Dialysis Unit"]],"plain":"Hands-only CPR for anyone: call for help, then push hard and fast in the center of the chest until help arrives."},"rx7":{"guides":[["substance-abuse-ckd","Substance Use &amp; Chronic Kidney Disease: Drugs, Tobacco &amp; Recovery"]],"plain":"What to do when someone may have overdosed on opioids: give naloxone if available, support breathing, and start CPR if needed."},"rx8":{"guides":[["code-blue-acls-dialysis-unit","Efficient Handling of Code Blues &amp; ACLS in a Dialysis Unit"]],"plain":"Basic life support steps for infants and children."},"rx9":{"guides":[["code-blue-acls-dialysis-unit","Efficient Handling of Code Blues &amp; ACLS in a Dialysis Unit"]],"plain":"The algorithm hospital teams follow when a child's heart stops."}}};
  var PLUM = '#3b1f4a';
  function $(id) { return document.getElementById(id); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function unent(s) { var t = document.createElement('textarea'); t.innerHTML = s; return t.value; }
  var TAB_LABEL = { anatomy: 'Anatomy & Physiology', conditions: 'Pathology', procedures: 'Interventions', embryology: 'Embryology',
    algorithms: 'Algorithms & Maps', landmarks: 'Landmark Trials', resuscitation: 'Resuscitation & Emergencies' };

  /* ── whole-Atlas search ───────────────────────────────────────────────── */
  var ALL = '__all', savedTab = null;
  TABS[ALL] = { sections: [] };
  Object.keys(TABS).forEach(function (k) {
    if (k === ALL) return;
    TABS[k].sections.forEach(function (s) {
      TABS[ALL].sections.push(Object.assign({}, s, { title: (TAB_LABEL[k] || k) + ' · ' + s.title }));
    });
  });
  var origRender = window.renderCards;
  var input = $('search-input');
  var n = 0; Object.keys(TABS).forEach(function (k) { if (k !== ALL) TABS[k].sections.forEach(function (s) { n += s.items.length; }); });
  if (input) input.setAttribute('placeholder', 'Search all ' + n + ' plates');
  window.renderCards = function () {
    var q = input ? input.value.trim() : '';
    if (q) {
      if (currentTab !== ALL) { savedTab = currentTab; currentTab = ALL; currentFilter = 'All'; }
    } else if (currentTab === ALL) {
      currentTab = savedTab || 'anatomy'; currentFilter = 'All';
      if (typeof buildFilters === 'function') buildFilters();
    }
    document.documentElement.classList.toggle('ax-searching', !!q);
    origRender();
    var lbl = $('count-lbl');
    if (q && lbl) lbl.textContent = lbl.textContent + ' in all categories';
  };

  /* ── plate addresses ──────────────────────────────────────────────────── */
  function cur() { return currentItems[detailIdx]; }
  function setHash(id, push) {
    var url = location.pathname + location.search + (id ? '#' + id : '');
    try { if (push) history.pushState({ atlas: id }, '', url); else history.replaceState({ atlas: id }, '', url); } catch (e) {}
  }
  var origOpen = window.openDetail, origClose = window.closeDetail, origNav = window.navDetail, origPop = window.populateDetail;
  var opening = false;
  window.openDetail = function (idx) {
    var wasOpen = $('detail-view').classList.contains('visible');
    origOpen(idx);
    var it = cur(); if (it && !opening) setHash(it.id, !wasOpen);
  };
  window.navDetail = function (dir) { origNav(dir); var it = cur(); if (it) setHash(it.id, false); };
  window.closeDetail = function () { origClose(); if (location.hash && !opening) setHash('', false); };
  function findTab(id) {
    var ks = Object.keys(TABS);
    for (var i = 0; i < ks.length; i++) {
      if (ks[i] === ALL) continue;
      var secs = TABS[ks[i]].sections;
      for (var j = 0; j < secs.length; j++) for (var m = 0; m < secs[j].items.length; m++) if (secs[j].items[m].id === id) return ks[i];
    }
    return null;
  }
  function openId(id) {
    if (!id) return false;
    var k = findTab(id); if (!k) return false;
    opening = true;
    try { return openIn(k, id); } finally { opening = false; }
  }
  function openIn(k, id) {
    if (input && input.value) { input.value = ''; }
    if (currentTab !== k) {
      var btn = document.querySelector('.tab-btn[onclick*="\'' + k + '\'"]');
      if (btn && typeof switchTab === 'function') switchTab(k, btn); else { currentTab = k; renderCards(); }
    }
    var idx = currentItems.findIndex(function (it) { return it.id === id; });
    if (idx < 0) { currentFilter = 'All'; renderCards(); idx = currentItems.findIndex(function (it) { return it.id === id; }); }
    if (idx < 0) return false;
    window.openDetail(idx);
    return true;
  }
  window.addEventListener('popstate', function () {
    var id = (location.hash || '').slice(1);
    if (!id || id === 'atlas-app') { if ($('detail-view').classList.contains('visible')) { opening = true; window.closeDetail(); opening = false; } }
    else openId(id);
  });
  window.addEventListener('hashchange', function () { var id = (location.hash || '').slice(1); if (id && id !== 'atlas-app') openId(id); });
  var startId = (location.hash || '').slice(1);
  if (startId && startId !== 'atlas-app') openId(startId);

  /* ── plate extras: share, plain words, related guides, date ───────────── */
  var zone = $('detail-img-zone');
  if (zone) zone.setAttribute('title', 'Tap to view full screen and zoom');
  var bar = document.createElement('div'); bar.className = 'ax-actions';
  bar.innerHTML = '<button type="button" class="ax-btn" data-ax="zoom"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/></svg>Full screen</button>'
    + '<button type="button" class="ax-btn" data-ax="share"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="M8.6 13.5l6.8 4M15.4 6.5l-6.8 4"/></svg>Share</button>'
    + '<button type="button" class="ax-btn" data-ax="copy"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10 13a5 5 0 0 0 7.1 0l3-3a5 5 0 0 0-7.1-7.1l-1.2 1.2"/><path d="M14 11a5 5 0 0 0-7.1 0l-3 3a5 5 0 0 0 7.1 7.1l1.2-1.2"/></svg>Copy link</button>'
    + '<span class="ax-toast" aria-live="polite"></span>';
  var meta = document.querySelector('.detail-meta-row');
  if (meta) meta.parentNode.insertBefore(bar, meta);
  var extra = document.createElement('div'); extra.className = 'ax-extra';
  var tagsEl = $('detail-tags'); if (tagsEl) tagsEl.parentNode.insertBefore(extra, tagsEl.nextSibling);
  function plateUrl(it) { return 'https://renalcarematters.com/guides/nephrology-atlas#' + it.id; }
  function toast(t) { var s = bar.querySelector('.ax-toast'); s.textContent = t; clearTimeout(toast.t); toast.t = setTimeout(function () { s.textContent = ''; }, 2400); }
  function copy(text) {
    if (navigator.clipboard && navigator.clipboard.writeText) return navigator.clipboard.writeText(text);
    return new Promise(function (ok, no) { var ta = document.createElement('textarea'); ta.value = text; document.body.appendChild(ta); ta.select(); try { document.execCommand('copy'); ok(); } catch (e) { no(e); } ta.remove(); });
  }
  bar.addEventListener('click', function (e) {
    var b = e.target.closest('[data-ax]'); if (!b) return; var it = cur(); if (!it) return;
    var a = b.getAttribute('data-ax');
    if (a === 'zoom') return viewer();
    if (a === 'share' && navigator.share) { navigator.share({ title: 'Plate ' + it.num + ': ' + it.title, url: plateUrl(it) }).catch(function () {}); return; }
    copy(plateUrl(it)).then(function () { toast('Link copied'); }, function () { toast(plateUrl(it)); });
  });
  function fmtMonth(d) { try { var p = d.split('-'); return new Date(+p[0], +p[1] - 1, 1).toLocaleDateString('en-US', { month: 'long', year: 'numeric' }); } catch (e) { return d; } }
  window.populateDetail = function () {
    origPop();
    var it = cur(); if (!it) return;
    var x = X.plates[it.id] || {}, h = '';
    if (x.plain) h += '<div class="ax-plain"><div class="ax-lab">In plain words</div><p>' + esc(x.plain) + '</p></div>';
    if (x.guides && x.guides.length) {
      h += '<div class="ax-rel"><div class="ax-lab">Read more in the guides</div>' + x.guides.map(function (g) {
        var t = unent(g[1]).replace(/\s*[|·–-]\s*(Renal Care Matters|W\.? ?Rivero.*)$/i, '');
        return '<a class="ax-guide" href="' + esc(g[0]) + '.html">' + esc(t) + '<span aria-hidden="true">›</span></a>';
      }).join('') + '<p class="ax-src">Sources: the References section of the linked guide' + (x.guides.length > 1 ? 's' : '') + '. Atlas standard: KDIGO 2024, Brenner &amp; Rector, Netter.</p></div>';
    }
    var d = X.dates[it.id]; if (d) h += '<p class="ax-date">Plate ' + esc(it.num) + ' · added to the Atlas ' + esc(fmtMonth(d)) + '</p>';
    extra.innerHTML = h;
  };
  if ($('detail-view').classList.contains('visible')) window.populateDetail();

  /* ── full-screen viewer ───────────────────────────────────────────────── */
  // the page's own double-click / double-tap opened the raw file in a new tab; the viewer replaces it
  ['dblclick', 'touchend'].forEach(function (ev) {
    document.addEventListener(ev, function (e) { if (zone && zone.contains(e.target) && !e.target.closest('.ax-v')) e.stopPropagation(); }, true);
  });
  if (zone) zone.addEventListener('click', function () { viewer(); });
  var V = null;
  function viewer() {
    var it = cur(); if (!it) return;
    if (!V) {
      V = document.createElement('div'); V.className = 'ax-v'; V.setAttribute('role', 'dialog'); V.setAttribute('aria-modal', 'true');
      V.innerHTML = '<div class="ax-v-stage"><img class="ax-v-img" alt=""></div>'
        + '<div class="ax-v-top"><span class="ax-v-t"></span><a class="ax-v-orig" target="_blank" rel="noopener">Open original</a><button type="button" class="ax-v-x" aria-label="Close">&times;</button></div>'
        + '<div class="ax-v-hint">Pinch, scroll or double-tap to zoom · drag to move</div>';
      document.body.appendChild(V);
      var img = V.querySelector('.ax-v-img'), stage = V.querySelector('.ax-v-stage'), s = 1, tx = 0, ty = 0, pts = {}, start = null, lastTap = 0;
      function apply() { img.style.transform = 'translate(' + tx + 'px,' + ty + 'px) scale(' + s + ')'; }
      function zoomAt(ns, cx, cy) { ns = Math.max(1, Math.min(6, ns)); var r = stage.getBoundingClientRect(), ox = cx - r.left - r.width / 2, oy = cy - r.top - r.height / 2;
        tx = ox - (ox - tx) * ns / s; ty = oy - (oy - ty) * ns / s; s = ns; if (s === 1) { tx = 0; ty = 0; } apply(); }
      V.reset = function () { s = 1; tx = 0; ty = 0; apply(); };
      stage.addEventListener('wheel', function (e) { e.preventDefault(); zoomAt(s * (e.deltaY < 0 ? 1.15 : 1 / 1.15), e.clientX, e.clientY); }, { passive: false });
      stage.addEventListener('pointerdown', function (e) { stage.setPointerCapture(e.pointerId); pts[e.pointerId] = { x: e.clientX, y: e.clientY };
        var ids = Object.keys(pts); if (ids.length === 2) { var a = pts[ids[0]], b = pts[ids[1]]; start = { d: Math.hypot(a.x - b.x, a.y - b.y), s: s }; }
        var now = Date.now(); if (ids.length === 1 && now - lastTap < 300) { zoomAt(s > 1.05 ? 1 : 2.5, e.clientX, e.clientY); lastTap = 0; } else lastTap = now; });
      stage.addEventListener('pointermove', function (e) { if (!pts[e.pointerId]) return; var p = pts[e.pointerId], ids = Object.keys(pts);
        if (ids.length === 2 && start) { pts[e.pointerId] = { x: e.clientX, y: e.clientY }; var a = pts[ids[0]], b = pts[ids[1]]; zoomAt(start.s * Math.hypot(a.x - b.x, a.y - b.y) / start.d, (a.x + b.x) / 2, (a.y + b.y) / 2); }
        else if (s > 1) { tx += e.clientX - p.x; ty += e.clientY - p.y; pts[e.pointerId] = { x: e.clientX, y: e.clientY }; apply(); } });
      function up(e) { delete pts[e.pointerId]; if (Object.keys(pts).length < 2) start = null; }
      stage.addEventListener('pointerup', up); stage.addEventListener('pointercancel', up);
      V.querySelector('.ax-v-x').addEventListener('click', closeV);
      stage.addEventListener('click', function (e) { if (e.target === stage && s === 1) closeV(); });
    }
    var src = ($('detail-source-webp') && $('detail-source-webp').srcset) || $('detail-img').src;
    var im = V.querySelector('.ax-v-img'); im.src = src; im.alt = it.alt || it.title; V.reset();
    V.querySelector('.ax-v-t').textContent = 'Plate ' + it.num + ' · ' + it.title;
    V.querySelector('.ax-v-orig').href = src;
    V.classList.add('ax-v-on'); document.documentElement.classList.add('ax-v-lock');
    V.querySelector('.ax-v-x').focus();
  }
  function closeV() { if (!V) return; V.classList.remove('ax-v-on'); document.documentElement.classList.remove('ax-v-lock'); if (zone) zone.focus && zone.focus(); }
  window.addEventListener('keydown', function (e) {
    if (!V || !V.classList.contains('ax-v-on')) return;
    if (e.key === 'Escape') { e.stopPropagation(); e.preventDefault(); closeV(); }
    else if (/^Arrow/.test(e.key)) e.stopPropagation();
  }, true);

  /* ── styles ───────────────────────────────────────────────────────────── */
  var css = ''
    + 'html.ax-searching #filter-group{display:none}'
    + '.atlas-footer .footer-right,.atlas-footer .footer-right a{color:#d6dbe8!important}.atlas-footer>div:first-child{color:#c3c9d8!important}'
    + '.ax-actions{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin:12px 0 4px}'
    + '.ax-btn{display:inline-flex;align-items:center;gap:7px;min-height:36px;padding:0 14px;border:1px solid var(--border,#d8dee8);border-radius:999px;background:var(--surface,#fff);color:var(--navy,#1f3864);font:700 13px/1 Inter,system-ui,sans-serif;cursor:pointer}'
    + '.ax-btn:hover{border-color:' + PLUM + ';color:' + PLUM + '}.ax-btn svg{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}'
    + '.ax-btn:focus-visible{outline:3px solid #b8860b;outline-offset:2px}'
    + '.ax-toast{font:600 13px Inter,system-ui,sans-serif;color:#2e6b3e}'
    + '.detail-img-zone{cursor:zoom-in}'
    + '.ax-extra{margin-top:18px}'
    + '.ax-lab{font:800 11px/1 Inter,system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#2e6b3e;margin:0 0 8px}'
    + '.ax-plain{background:#eef7f1;border:1px solid #cfe5d7;border-left:4px solid #2e6b3e;border-radius:10px;padding:12px 14px;margin:0 0 14px}'
    + '.ax-plain p{margin:0;font:500 15.5px/1.6 Manrope,system-ui,sans-serif;color:#1e2a38}'
    + '.ax-rel .ax-lab{color:#1a6b72}'
    + '.ax-guide{display:flex;justify-content:space-between;align-items:center;gap:10px;padding:10px 12px;margin:0 0 8px;border:1px solid var(--border,#d8dee8);border-radius:10px;background:var(--surface,#fff);color:var(--navy,#1f3864)!important;text-decoration:none!important;font:700 14px/1.35 Inter,system-ui,sans-serif}'
    + '.ax-guide:hover{border-color:#1a6b72}.ax-guide span{font-size:20px;color:#1a6b72}'
    + '.ax-src,.ax-date{font:500 12.5px/1.5 Manrope,system-ui,sans-serif;color:#5b6678;margin:6px 0 0}'
    + 'html[data-theme="dark"] .ax-plain{background:#132a1f;border-color:#2f5b43;border-left-color:#5fbf86}html[data-theme="dark"] .ax-plain p{color:#e6edf6}'
    + 'html[data-theme="dark"] .ax-lab{color:#7fd3a0}html[data-theme="dark"] .ax-rel .ax-lab{color:#7fd1d6}'
    + 'html[data-theme="dark"] .ax-guide{background:#1a2535;border-color:#334155;color:#e6edf6!important}html[data-theme="dark"] .ax-guide span{color:#7fd1d6}'
    + 'html[data-theme="dark"] .ax-src,html[data-theme="dark"] .ax-date{color:#9ba6b8}'
    + 'html[data-theme="dark"] .ax-btn{background:#1a2535;border-color:#334155;color:#e6edf6}html[data-theme="dark"] .ax-toast{color:#7fd3a0}'
    + '.ax-v{position:fixed;inset:0;z-index:100005;background:rgba(0,0,0,.94);display:none;touch-action:none}.ax-v.ax-v-on{display:block}'
    + 'html.ax-v-lock,html.ax-v-lock body{overflow:hidden}'
    + '.ax-v-stage{position:absolute;inset:56px 0 40px;display:flex;align-items:center;justify-content:center;overflow:hidden;touch-action:none;cursor:grab}'
    + '.ax-v-img{max-width:100%;max-height:100%;object-fit:contain;transform-origin:center center;user-select:none;-webkit-user-drag:none;transition:transform .05s linear}'
    + '.ax-v-top{position:absolute;left:0;right:0;top:0;height:56px;display:flex;align-items:center;gap:12px;padding:0 14px;color:#fff;font:600 14px/1.3 Inter,system-ui,sans-serif}'
    + '.ax-v-t{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}'
    + '.ax-v-orig{color:#fde68a!important;font-weight:700;white-space:nowrap}'
    + '.ax-v-x{width:44px;height:44px;border-radius:50%;border:0;background:rgba(255,255,255,.14);color:#fff;font-size:28px;line-height:1;cursor:pointer}'
    + '.ax-v-hint{position:absolute;left:0;right:0;bottom:10px;text-align:center;color:rgba(255,255,255,.7);font:500 12.5px Inter,system-ui,sans-serif;pointer-events:none}'
    + '@media print{.ax-actions,.ax-v{display:none!important}}';
  var st = document.createElement('style'); st.id = 'atlas-app-css'; st.textContent = css; document.head.appendChild(st);

  /* ── the Atlas app: install + one complete offline download ───────────── */
  var SAVED = 'atlas-saved', KEY = 'rcm-atlas-offline', MAN = '/guides/atlas-offline.json', SCOPE = '/guides/nephrology-atlas';
  if ('serviceWorker' in navigator) window.addEventListener('load', function () { navigator.serviceWorker.register('/guides/atlas-sw.js', { scope: SCOPE }).catch(function () {}); });
  function standalone() { return (window.matchMedia && matchMedia('(display-mode: standalone)').matches) || navigator.standalone === true; }
  function ios() { return /iphone|ipad|ipod/i.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1); }
  function rec() { try { var r = JSON.parse(localStorage.getItem(KEY) || 'null'); return r && r.v === 1 ? r : null; } catch (e) { return null; } }
  function setRec(r) { try { localStorage.setItem(KEY, JSON.stringify(r)); } catch (e) {} }
  function num(n) { return Number(n).toLocaleString('en-US'); }
  function fmtDate(ms) { try { return new Date(ms).toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric' }); } catch (e) { return ''; } }
  var acss = ''
    + '.at-panel{position:fixed;z-index:100001;top:0;left:0;bottom:0;margin:0;width:min(440px,94vw);box-sizing:border-box;overflow-y:auto;overscroll-behavior:contain;padding:20px 22px calc(24px + env(safe-area-inset-bottom,0px));border-right:1px solid #dccbe6;border-radius:0 16px 16px 0;background:linear-gradient(180deg,#f8f3fb,#fff);color:#1e2a38;box-shadow:6px 0 28px rgba(15,30,46,.18);transform:translateX(-105%);visibility:hidden;transition:transform .22s ease,visibility 0s linear .22s}'
    + '.at-panel.at-open{transform:none;visibility:visible;transition:transform .22s ease}'
    + '.at-scrim{position:fixed;inset:0;z-index:100000;background:rgba(10,18,32,.45);opacity:0;pointer-events:none;transition:opacity .2s}.at-scrim.at-open{opacity:1;pointer-events:auto}'
    + '.at-tab{position:fixed;z-index:9996;left:0;top:50%;transform:translateY(-50%);display:flex;flex-direction:column;align-items:center;gap:8px;padding:12px 7px;border:0;border-radius:0 12px 12px 0;background:' + PLUM + ';color:#fff;cursor:pointer;box-shadow:4px 6px 20px rgba(15,30,46,.25)}'
    + '.at-tab img{border-radius:6px}.at-tab span{writing-mode:vertical-rl;transform:rotate(180deg);font:700 13px Inter,system-ui,sans-serif;letter-spacing:.04em}.at-tab:hover{background:#52306a}'
    + '@media (max-width:640px){.at-tab{top:auto;left:24px;bottom:calc(24px + env(safe-area-inset-bottom,0px));transform:none;width:44px;height:44px;padding:0;border-radius:50%;justify-content:center}.at-tab span{display:none}.at-tab img{width:30px;height:30px;border-radius:8px}}'
    + '.at-panel h2{display:flex;align-items:center;gap:10px;font:800 21px/1.25 Inter,system-ui,sans-serif;margin:0 0 6px;color:' + PLUM + '}.at-panel h2 img{width:34px;height:34px;border-radius:9px}'
    + '.at-x{margin-left:auto;align-self:flex-start;border:0;background:none;font-size:28px;line-height:1;color:' + PLUM + ';cursor:pointer;padding:0 4px}'
    + '.at-lead{font-size:15px;line-height:1.6;margin:0 0 14px;color:#34455f}'
    + '.at-card{border:1px solid #e2d6ea;border-radius:12px;padding:14px 16px;background:#fff;margin:0 0 14px}.at-card h3{font:700 15.5px/1.3 Inter,system-ui,sans-serif;margin:0 0 8px;color:#1e2a38}'
    + '.at-card p,.at-card li{font-size:14px;line-height:1.6;color:#34455f;margin:0 0 8px}.at-card ol{margin:4px 0 6px 20px;padding:0}'
    + '.at-btn{display:inline-flex;align-items:center;font:700 14px/1 Inter,system-ui,sans-serif;color:#fff;background:' + PLUM + ';border:1px solid ' + PLUM + ';border-radius:9px;padding:11px 15px;margin:2px 8px 8px 0;cursor:pointer}'
    + '.at-btn:hover{background:#52306a}.at-btn[disabled]{opacity:.6;cursor:progress}.at-btn.at-ghost{color:' + PLUM + ';background:transparent;border-color:rgba(59,31,74,.45)}'
    + '.at-card progress{width:100%;height:8px;margin:2px 0 10px;accent-color:' + PLUM + '}.at-note{font-size:13px!important;color:#5b6b82!important}'
    + '[hidden].at-h,.at-h[hidden]{display:none!important}'
    + 'html[data-theme="dark"] .at-panel{background:#1c1622;border-color:#3d2e48;color:#eef2fb}html[data-theme="dark"] .at-panel h2,html[data-theme="dark"] .at-x{color:#d9c2e8}'
    + 'html[data-theme="dark"] .at-lead{color:#c9d2e0}html[data-theme="dark"] .at-card{background:#1a2535;border-color:#3a2d46}html[data-theme="dark"] .at-card h3{color:#eef2fb}'
    + 'html[data-theme="dark"] .at-card p,html[data-theme="dark"] .at-card li{color:#c9d2e0}html[data-theme="dark"] .at-note{color:#b4bfcf!important}html[data-theme="dark"] .at-btn.at-ghost{color:#d9c2e8;border-color:#8a6aa0}'
    + 'html.at-offline body::after{content:"Offline · Imago is showing saved plates";position:fixed;left:50%;top:10px;transform:translateX(-50%);z-index:9999;font:600 12.5px/1 Inter,system-ui,sans-serif;color:#fff;background:#7a4b00;padding:8px 14px;border-radius:20px;pointer-events:none}'
    + '@media print{.at-tab,.at-scrim,.at-panel{display:none!important}html.at-offline body::after{display:none}}';
  var ast = document.createElement('style'); ast.id = 'atlas-app-drawer-css'; ast.textContent = acss; document.head.appendChild(ast);
  function net() { document.documentElement.classList.toggle('at-offline', navigator.onLine === false); }
  window.addEventListener('online', net); window.addEventListener('offline', net); net();
  var box = document.createElement('aside'); box.className = 'at-panel no-print'; box.id = 'atlas-app'; box.setAttribute('aria-label', 'Imago, the Atlas app: install and download'); box.setAttribute('aria-hidden', 'true');
  box.innerHTML = '<h2><img src="/images/app/atlas-192.png" alt="">Imago: every plate, with no signal<button type="button" class="at-x" aria-label="Close">&times;</button></h2>'
    + '<p class="at-lead">Imago (Latin for &ldquo;image&rdquo;) is the Nephrology Visual Atlas as an app. Install it and save all 139 plates on this device, for the ward, the clinic or the dialysis unit when there is no signal.</p>'
    + '<div class="at-card"><h3>1. Install</h3><p data-at="hint"></p><button type="button" class="at-btn at-h" data-at="install" hidden>Install Imago</button>'
    + '<ol class="at-h" data-at="ios" hidden><li>Tap the <b>Share</b> button in Safari.</li><li>Choose <b>Add to Home Screen</b>, then <b>Add</b>.</li><li>Open Imago from the Home Screen and download it there (the Home Screen app and Safari keep separate storage).</li></ol></div>'
    + '<div class="at-card" data-at="off"><h3>2. Download for use without signal</h3><p>Every plate in one download, so nothing is missing when you need it.</p>'
    + '<button type="button" class="at-btn" data-at="dl">Download Imago</button><button type="button" class="at-btn at-ghost at-h" data-at="rm" hidden>Remove download</button>'
    + '<progress class="at-h" data-at="bar" hidden></progress><p class="at-note" data-at="status" aria-live="polite"></p></div>';
  var scrim = document.createElement('div'); scrim.className = 'at-scrim no-print';
  var tab = document.createElement('button'); tab.type = 'button'; tab.className = 'at-tab no-print';
  tab.setAttribute('aria-label', 'Open Imago, the Atlas app: install it and save every plate for use without signal'); tab.setAttribute('aria-controls', 'atlas-app'); tab.setAttribute('aria-expanded', 'false');
  tab.innerHTML = '<img src="/images/app/atlas-192.png" alt="" width="26" height="26"><span>Imago</span>';
  document.body.appendChild(scrim); document.body.appendChild(box); document.body.appendChild(tab);
  function openP() { box.classList.add('at-open'); scrim.classList.add('at-open'); box.setAttribute('aria-hidden', 'false'); tab.setAttribute('aria-expanded', 'true'); box.querySelector('.at-x').focus(); }
  function closeP() { box.classList.remove('at-open'); scrim.classList.remove('at-open'); box.setAttribute('aria-hidden', 'true'); tab.setAttribute('aria-expanded', 'false');
    if (location.hash === '#atlas-app') try { history.replaceState(null, '', location.pathname + location.search); } catch (e) {} }
  tab.addEventListener('click', function () { box.classList.contains('at-open') ? closeP() : openP(); });
  box.querySelector('.at-x').addEventListener('click', function () { closeP(); tab.focus(); });
  scrim.addEventListener('click', closeP);
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && box.classList.contains('at-open')) { closeP(); tab.focus(); } });
  if (location.hash === '#atlas-app') setTimeout(openP, 300);
  function q(n) { return box.querySelector('[data-at="' + n + '"]'); }
  var deferred = null;
  function showInstall() {
    var hint = q('hint'), btn = q('install'), steps = q('ios');
    if (standalone()) { btn.hidden = true; steps.hidden = true; hint.textContent = 'You are using the installed Imago app.'; return; }
    if (ios()) { btn.hidden = true; steps.hidden = false; hint.textContent = 'On iPhone or iPad, add Imago to your Home Screen:'; return; }
    if (deferred) { btn.hidden = false; hint.textContent = 'Adds an Imago icon to your home screen or desktop. It opens full screen and works offline.'; }
    else hint.textContent = 'Use your browser menu: Install app, or Add to Home screen. On a computer, look for the install icon in the address bar.';
  }
  window.addEventListener('beforeinstallprompt', function (e) { e.preventDefault(); deferred = e; showInstall(); });
  window.addEventListener('appinstalled', function () { deferred = null; showInstall(); });
  showInstall();
  q('install').addEventListener('click', function () { if (!deferred) return; deferred.prompt(); (deferred.userChoice || Promise.resolve()).then(function () { deferred = null; showInstall(); }); });
  var dl = q('dl'), rm = q('rm'), stx = q('status'), pbar = q('bar');
  if (!('caches' in window) || !('serviceWorker' in navigator)) { q('off').hidden = true; return; }
  var busy = false, curM = null, LABEL = 'Download Imago';
  function manifest() { return fetch(MAN, { cache: 'no-cache' }).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); }); }
  function status() {
    var r = rec(); dl.disabled = busy; rm.disabled = busy; dl.textContent = LABEL;
    if (!r) { stx.textContent = 'Not downloaded on this device yet' + (curM ? ' (about ' + num(Math.max(1, Math.round(curM.all_bytes / 1e6))) + ' MB).' : '.'); rm.hidden = true; return; }
    rm.hidden = false;
    var msg = r.done ? 'Imago is saved on this device (' + num(r.n) + ' files, ' + fmtDate(r.at) + ').' : 'Download interrupted at ' + num(r.n) + ' of ' + num(r.total) + ' files. Tap the button again to resume.';
    if (!r.done) dl.textContent = 'Resume download';
    else if (curM && curM.h !== r.h) { msg += ' Updates are available.'; dl.textContent = 'Update Imago'; }
    else if (curM) dl.textContent = 'Up to date · check again';
    stx.textContent = msg;
  }
  status();
  if (navigator.onLine !== false) manifest().then(function (m) { curM = m; if (!busy) status(); var r0 = rec(); if (r0 && r0.done && r0.h && m.h !== r0.h && !busy) run(); }, function () {});
  function run() {
    if (busy) return;
    if (navigator.onLine === false) { stx.textContent = 'You are offline. Connect to the internet to download.'; return; }
    busy = true; status(); pbar.hidden = false; pbar.value = 0; stx.textContent = 'Checking what needs downloading…';
    var lock = null; try { if (navigator.wakeLock) navigator.wakeLock.request('screen').then(function (l) { lock = l; }, function () {}); } catch (e) {}
    if (navigator.storage && navigator.storage.persist) navigator.storage.persist().catch(function () {});
    var m, c, want = {}, have = {}, todo = [], ok = 0, failed = 0, total = 0;
    manifest().then(function (x) { m = x; curM = x; m.files.forEach(function (p) { want[location.origin + p[0]] = p; }); return caches.open(SAVED); })
    .then(function (cache) { c = cache; return c.keys(); }).then(function (keys) {
      return Promise.all(keys.map(function (k) { if (!want[k.url]) return c.delete(k); return c.match(k).then(function (res) { have[k.url] = res && res.headers.get('X-RCM-Hash'); }); }));
    }).then(function () {
      Object.keys(want).forEach(function (u) { if (have[u] !== want[u][1]) todo.push(u); });
      total = Object.keys(want).length; ok = total - todo.length; pbar.max = total; pbar.value = ok;
      var i = 0;
      function save() { setRec({ v: 1, n: ok, total: total, at: Date.now(), h: m.h, done: false }); }
      function next() {
        if (i >= todo.length) return Promise.resolve();
        var u = todo[i++], p = want[u];
        return fetch(u, { credentials: 'same-origin', cache: 'no-cache' }).then(function (res) {
          if (!res.ok) throw new Error(res.status);
          var ct = res.headers.get('content-type') || 'application/octet-stream';
          return res.blob().then(function (bl) { return c.put(u, new Response(bl, { headers: { 'Content-Type': ct, 'X-RCM-Hash': p[1] } })); });
        }).then(function () { ok++; if (ok % 20 === 0) save(); }, function () { failed++; })
          .then(function () { pbar.value = ok; stx.textContent = 'Saving ' + num(ok) + ' of ' + num(total) + ' files… keep this page open.'; tab.querySelector('span').textContent = 'Saving ' + Math.floor(ok * 100 / total) + '%'; return next(); });
      }
      save();
      return Promise.all([next(), next(), next(), next(), next(), next()]);
    }).then(function () {
      setRec({ v: 1, n: ok, total: total, at: Date.now(), h: failed ? '' : m.h, done: !failed });
      busy = false; pbar.hidden = true; status(); tab.querySelector('span').textContent = 'Imago';
      if (failed) stx.textContent = num(failed) + ' files could not be saved. Tap the button again on a better connection to finish.';
    }).catch(function () {
      busy = false; pbar.hidden = true; status(); tab.querySelector('span').textContent = 'Imago';
      stx.textContent = 'The download stopped. Check your connection and tap the button again; files already saved are kept.';
    }).then(function () { try { if (lock) lock.release(); } catch (e) {} });
  }
  dl.addEventListener('click', run);
  rm.addEventListener('click', function () { if (busy) return; caches.delete(SAVED).then(function () { try { localStorage.removeItem(KEY); } catch (e) {} status(); }); });
})();
