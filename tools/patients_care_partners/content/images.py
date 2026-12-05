# -*- coding: utf-8 -*-
"""Images for the Renal Patients and Care Partners track: version 2 house-style set (November 28, 2026).

Plan and prompts: tools/patients_care_partners/image_plan.py -> docs/tech-courses/patients-care-partners-image-prompts.md.
All 147 images were generated, audited and placed on November 28, 2026.

FIGURES   teaching figures, images/<stem>.png + .webp (1672 x 941), placed in the named section of their module
          ("picture", "lesson-1", "lesson-2", "lesson-3"). alt = what the figure shows; caption = its title.
HERO      one circular vignette hero per page: images/<module page>-vignette-hero.png + .webp (1536 x 1536);
          the course home and its extra pages use images/patients-care-partners-vignette-hero.
HERO_ALT  alt text for each hero, by module code ("hub" for the course home).
Tiles     images/<hub>-NN-card.webp (640 x 360) on the course-home module cards; images/patients-care-partners-card.webp
          and images/academy/landing/patients-care-partners.webp for the Academy landing tile.
OG        images/og/<page>-og.jpg (1200 x 630) for every page; the toolkit uses calc-patient-care-partner-toolkit-og.jpg.
"""

HUB_HERO = "patients-care-partners-vignette-hero"

F = lambda code, key, section, caption, alt: dict(id=f"{code}-{key}", key=key, code=code, section=section, caption=caption, alt=alt)

FIGURES = [
    F("C01", "care-team-map", "lesson-2", "Who helps with what",
      "A patient and the care partner he chose sit at the center of six role cards: kidney doctor, nurse, pharmacist, dietitian, social worker or benefits officer, and care partner. A blank care team card lists medicines, food, treatment, money and after hours. You decide what your care partner helps with."),
    F("C02", "two-tests", "lesson-2", "Two tests, two stories",
      "Left: a nephron, with the glomerulus filtering blood into the tubule, and a gauge for eGFR, how much your filters clean. Right: a magnified filter wall with albumin leaking into urine, shown by urine albumin (uACR). A normal eGFR can still leak albumin; both tests together show risk."),
    F("C02", "trend", "lesson-3", "One result is a snapshot; the trend is the story",
      "A nurse shows a couple a simple line of five dated results. One high dot after a big meat meal or dehydration stands out. Use the same units every time, keep a dated list, and ask whether the trend is stable, improving or getting worse."),
    F("C03", "options", "lesson-1", "Options worth discussing",
      "Five equal cards: protect the kidneys you have, hemodialysis in a unit about three times a week, peritoneal dialysis at home, kidney transplant, and conservative kidney management focused on comfort and quality of life. A doctor holds \"what is medically suitable\" and a patient holds \"what matters to me\". A decision can be revisited."),
    F("C04", "two-exits", "picture", "Why the same dose can build up",
      "Medicines shown as cars on a road with two exits, the liver and the kidney. With healthy kidneys both exits flow; with weak kidneys the kidney exit narrows and medicine builds up. A dose that was right for healthy kidneys may need changing."),
    F("C04", "ask-first", "lesson-2", "Ask before adding a product",
      "Three warning cards: pain relievers called NSAIDs (ibuprofen, mefenamic acid, naproxen) reduce blood flow into the filters; herbal kidney cleansers and detox teas are not tested for kidney disease; imported supplements may hide potassium, metals or drugs. A patient asks the pharmacist, \"I have kidney disease. Is this safe for me?\""),
    F("C05", "less-salt", "lesson-2", "Use the meals you already eat",
      "Sinigang, tinola and rice with fried fish, cooked with calamansi, garlic, onion, ginger, pepper and herbs instead of patis, toyo, bagoong and seasoning cubes. A food label with sodium per serving marked, and a reminder that one pack of instant noodles is often two servings. A dietitian helps write your plan; no single kidney food list fits everyone."),
    F("C05", "too-strict", "lesson-3", "When a food list becomes too strict",
      "Left: after three months of only rice, egg and canned meat loaf, a woman feels weak, is constipated and has higher blood pressure. Right: the same woman with tinola, vegetables and fruit on a plan made with a dietitian: salt cut first, other limits only if results call for them, and the plan changes when treatment changes."),
    F("C06", "closing-drain", "picture", "The closing drain",
      "Three sinks above three seated people: with kidneys working the drain is open; with less urine it is half closed and the ankles swell; with very little urine on dialysis it is nearly closed and fluid can reach the lungs. Your fluid amount, if any, comes from your team. If you cannot breathe lying flat, get help now."),
    F("C07", "hands", "lesson-1", "Clean hands protect your doorway",
      "Clean your hands with soap and water or a hand rub before touching your access, before handling your dressing or supplies, after the toilet, and after pets or garbage. Wear a mask when you have a cough, and tell staff about fever, cough, diarrhea or a skin wound before your session."),
    F("C07", "doorways", "lesson-2", "Know your doorway",
      "Four accesses side by side, each with a not-to-scale inset: a fistula (your own artery joined to a vein in the forearm), a graft (a soft tube joining them), a hemodialysis catheter in a large vein of the right upper chest, and a peritoneal dialysis catheter into the lower belly. Hemodialysis bloodstream infection risk is lowest with a fistula and highest with a catheter. Never open a cap or remove a dressing yourself; report redness, pus, fever or chills the same day."),
    F("C08", "help-now", "lesson-1", "Get emergency help now",
      "Seven signs that need emergency help now: severe breathlessness or cannot lie flat, chest pain or pressure, fainting or collapse, new confusion or trouble speaking, new weakness of the face, arm or leg, heavy or spurting bleeding from an access, and seizure. In the dialysis unit, call staff at once; at home, call the local emergency service or go to the nearest emergency department. No website or chat is watched in real time."),
    F("C08", "the-call", "lesson-2", "The 30-second call",
      "Four things to say on an emergency call: where you are, with a landmark; what is happening and when it started; the kidney treatment (hemodialysis, peritoneal dialysis or transplant); and whether there is bleeding. A contact card and medicine list sit on the refrigerator. Tell staff: no blood pressure or drips on the fistula arm."),
    F("C09", "tired", "lesson-1", "Tired is information",
      "A man who can no longer climb the stairs without stopping. Causes the team can look for: anemia, poor sleep, depression, and dialysis that needs review. Actions you can take: describe how it affects your day, start small with walking with your team's OK, and ask for a counselor or social worker. About one in four people with kidney disease has depression; it is treatable."),
    F("C10", "benefit-flow", "lesson-1", "A benefit, not cash",
      "PhilHealth pays an accredited facility for covered services; the patient receives treatment and keeps the itemized bill and copies of documents. The benefit is not cash paid to you. Up to 156 hemodialysis sessions per calendar year for eligible, registered members (PhilHealth Circular 2024-0023, checked November 28, 2026)."),
    F("C11", "spare-tire", "lesson-2", "The spare tire plan",
      "A sealed waterproof pouch holding a treatment summary, medicine and allergy list, latest results, PhilHealth details, unit and backup unit card, a few days of medicines and a charged power bank. A timeline: storm signal raised, the unit announces a schedule change, go early or to the backup unit, and if you cannot reach anyone, follow your written plan and get emergency help for severe symptoms. Peritoneal dialysis supplies stored off the floor, away from floodwater."),
    F("C12", "teach-back", "lesson-1", "Ask until the plan is clear",
      "A loop: the nurse explains, you explain it back, the nurse corrects one detail, and you leave with a written plan. Useful phrases: \"Please show me,\" \"Can you write that down?\" and \"Let me explain it back.\" A card for who may know about your health: health information is sensitive personal information under the Data Privacy Act."),
    F("K01", "drips", "picture", "Many small drips",
      "Clay pots labeled kidney filters under a dripping nipa roof; the drips are high blood pressure, high blood sugar, smoking, some pain relievers and dehydration, and a man repairs the roof with treatment and daily habits. An inset shows pressure inside a glomerulus. Lost filters do not grow back; protect the ones you have."),
    F("K01", "sick-day", "lesson-3", "When you are sick",
      "A path for vomiting, diarrhea, fever or not eating: find the written sick-day card from your clinician, pause the medicines the card says to pause and keep the ones it says to keep, call your clinic, and restart as the card says when you are eating and drinking. Do not use a generic online list."),
    F("K02", "two-starts", "picture", "Two ways to start dialysis",
      "A planned start: clinic visits, meeting the peritoneal dialysis nurse and visiting a unit, a fistula made months before, and a planned first session with home the same day. A crisis start: skipped visits, the emergency department while breathless, an urgent catheter in the chest, and a hospital stay. People who plan ahead are more likely to start with a ready access and a treatment they chose."),
    F("K03", "three-gears", "picture", "The heart, kidney and sugar connection",
      "Three interlocking gears labeled heart, kidneys, and sugar and fat handling, steadied by four hands labeled ACE inhibitor or ARB, SGLT2 inhibitor, finerenone, and GLP-1 medicine for some people. Ask whether one is right for you."),
    F("K03", "early-dip", "lesson-3", "A small early dip, then slower decline",
      "A line chart: with protection, eGFR dips a little at the start, then declines more slowly than without protection; the team checks the early dip. Trial bars: DAPA-CKD 14.5% to 9.2% over about 2.4 years and EMPA-KIDNEY 16.9% to 13.1% over 2 years for kidney decline, kidney failure or death from kidney or heart causes. Do not stop on your own; ask about sick-day pauses, low blood pressure symptoms and genital hygiene with SGLT2 inhibitors."),
    F("H01", "dialyzer", "picture", "Inside the dialyzer",
      "Blood leaves a left forearm fistula, passes the blood pump and flows through the dialyzer, then returns to the arm. Dialysis fluid flows the opposite way outside thousands of hollow fibers; waste moves to the side with less and extra fluid is removed. Cramps or dizziness? Tell the nurse early."),
    F("H02", "daily-check", "lesson-1", "Know and protect your access",
      "Feel the thrill of a fistula with your fingertips, and listen if you were taught. Protect the access arm: no blood pressure, blood draws or drips; no tight sleeves, watches or bracelets; do not sleep on it; no heavy bags hanging from it. A catheter dressing on the right upper chest stays dry and covered, and the caps are never opened. If the buzz is weak, pulse-like or gone, contact your unit promptly; clots are easier to clear early."),
    F("H02", "bleeding", "lesson-3", "If a needle site bleeds at home",
      "Press firmly with clean gauze, as your nurse showed you. If it stops, keep watching and tell the unit at your next contact. If the bleeding is heavy or spurting, keep pressing while someone calls emergency help now. Keep clean gauze and your contact card where you can find them."),
    F("H03", "review", "lesson-1", "A review looks beyond one number",
      "Dials for waste removal (Kt/V, URR), hemoglobin, potassium, phosphorus and calcium, albumin, and blood pressure and weight, next to three only you can report: recovery time after a session; sleep, appetite and itch; and activities you miss. A four-hour session bar shows that leaving early removes less."),
    F("H04", "long-gap", "picture", "Rising behind the dam",
      "Potassium and fluid rise between dialysis sessions on Monday, Wednesday and Friday and fall on dialysis days, highest after the weekend gap. Never skip the session after a long gap."),
    F("H04", "binders", "lesson-2", "Why binders go with meals",
      "Phosphorus from food, including processed foods and some soft drinks, is caught by binder medicine in the stomach and intestine and leaves in the stool. Too much phosphorus pulls calcium from bones and stiffens blood vessels. Take binders with meals, as your team instructs."),
    F("P01", "fill-dwell-drain", "picture", "How peritoneal dialysis works",
      "Fill: sterile fluid flows into the belly through the catheter. Dwell: waste and water move from tiny vessels in the peritoneum into the fluid, and sugar in the fluid draws out water. Drain: used fluid flows into a drain bag. CAPD exchanges happen by day; APD uses a cycler at night. Only supervised training makes you ready."),
    F("P02", "cloudy", "picture", "Clear or cloudy",
      "Newsprint is readable through a clear drained bag but not through a cloudy one, which holds white blood cells. Call your peritoneal dialysis team now, day or night; keep the cloudy bag; and if you cannot reach them, go to the emergency department with the bag. Check the exit site too for redness, swelling, crust or pus, and pain."),
    F("P02", "contamination", "lesson-2", "If a connection may be contaminated",
      "If a tip touched something, a cap fell off or a line cracked: stop and follow the step your trainer taught you, call the peritoneal dialysis team promptly, and let the team decide about preventive treatment. Never repair it yourself and never add medicine to a bag."),
    F("P03", "home-station", "lesson-2", "A safe home routine",
      "A clean home exchange table with mask and hand rub, supply boxes off the floor with the oldest first, a bag checked for damage and expiry, and a record sheet for the home team. Ask for a skills review after an infection, after a hospital stay, with a new helper, with new equipment, when eyesight, hands or memory change, or whenever you feel unsure."),
    F("T01", "where-it-goes", "picture", "Where a new kidney goes",
      "A front view of the abdomen: your own kidneys usually stay in place, and the new kidney sits in the right lower abdomen with its artery and vein joined to the leg vessels and its ureter to the bladder. Anti-rejection medicines keep the immune system calm for as long as the kidney works. A living donor has their own team and can say no at any time. Buying or selling organs is illegal."),
    F("T02", "steady-guard", "picture", "The steady guard",
      "Anti-rejection medicines work like a guard that needs a steady level in the blood. A missed dose on day 4 lets the level fall, and rejection can start quietly. Habits: alarms at the same times, a weekly pill organizer, refills two weeks early, and asking before pomelo, grapefruit or herbal products."),
    F("T03", "dates", "lesson-2", "Published is not the same as effective",
      "Transplant coverage comes in chapters: evaluation, surgery for the recipient and donor, and life after transplant. PhilHealth published the new circular on November 21, 2026, with an expected effective date of December 6, 2026, fifteen days later (calculated, not yet confirmed). If you were pre-authorized under the earlier rules, ask which policy applies, and get a dated written estimate."),
    F("S01", "active-care", "lesson-1", "Conservative care is active care",
      "An older woman at home with her family, surrounded by six parts of care: symptom relief for itch, breathlessness and sleep; protecting remaining kidney function; anemia and fluid care; emotional and spiritual support; family meetings; and planning for the future. Your team stays with you."),
    F("S02", "future-care", "lesson-2", "Talking about future care",
      "An older woman speaks with her family at the kitchen table while a doctor and nurse listen. A card reads \"What matters to me\": being at home, free of pain, with family, or trying every treatment, and who should speak for me if I cannot. Ask your clinician how to record it; formal documents need your care team."),
    F("A01", "co-pilot", "picture", "A co-pilot, not the driver",
      "An older man drives a jeepney while his daughter reads the map beside him: he keeps the wheel, she reads the map, and they agree on the route. In the clinic inset, he speaks to the doctor first while she takes notes."),
    F("A02", "roster", "lesson-1", "Make tasks visible, share carefully",
      "A weekly roster on the refrigerator assigns transport, meals, refills and paperwork, with a backup for each task. A large family group chat is crossed out for records, prescriptions and PhilHealth numbers; a small private chat is for helpers only."),
    F("A03", "empty-cup", "picture", "An empty cup cannot pour",
      "A care partner's cup is refilled by four streams: sleep, shared tasks, a support group and time for herself. \"Can you drive Tatay to dialysis every Wednesday this month?\" works better than \"Can someone help?\" Backup helpers need training for clinical tasks."),
    F("F01", "steps", "lesson-3", "Growing independence, step by step",
      "A young person climbs four steps with a nurse beside him: learns the names of his medicines, speaks first in visits, books his own refill while a parent checks, and has a first joint visit with adult services. Children are not small adults."),
    F("F02", "reconcile", "lesson-1", "Two lists, one plan",
      "A hospital discharge list and a home list, with one medicine stopped in hospital and one that is the same medicine under a different name, are combined into one reconciled list by a pharmacist and the patient's daughter, then sent to the dialysis unit, kidney doctor and primary care doctor. Bring both lists and your medicine box."),
]

HERO_ALT = {
    "hub": "A Filipino man, his adult daughter and a nurse educator reading a printed booklet together in a bright dialysis unit lounge.",
    "C01": "Mang Ramon, a tricycle driver, and his daughter Liza receive a blank care-team card from a health worker at a community health station.",
    "C02": "Aling Cora reads her laboratory report while her doctor points to the urine albumin line further down the page.",
    "C03": "A kidney doctor talks with a security guard and his wife and with an older man and his grandchild in a barangay hall.",
    "C04": "Tito Boy, his hand on his aching back, listens as a pharmacist shows him the label of a pain reliever.",
    "C05": "Aling Nena and a renal dietitian look at a bowl of tinola and a plate of fruit at her kitchen table.",
    "C06": "Kuya Jun sits on the edge of his bed pressing his swollen ankle, a bathroom scale on the floor beside him.",
    "C07": "A dialysis nurse checks the dressing over Ate Grace's chest catheter on a rainy day.",
    "C08": "Paolo calls for help at night while his grandmother Lola Fe sits upright, short of breath.",
    "C09": "Manong Ben, a retired teacher, walks to the parish church with his wife, a choir folder under his arm.",
    "C10": "Mang Celso listens as a benefits officer explains a form at the dialysis unit desk before he signs.",
    "C11": "Aling Rosa leaves for an extra dialysis session before a typhoon, holding a waterproof folder and a power bank.",
    "C12": "Ate Mylene, a market vendor, explains her new medicine plan back to a nurse.",
    "K01": "Sir Arnel, a teacher with a stomach flu, reads his written sick-day card at his kitchen table.",
    "K02": "Nanay Lourdes and her husband walk out of a dialysis unit after a planned start.",
    "K03": "Ma'am Lyn reviews her results with her nephrologist on a video call.",
    "H01": "Tatay Lito raises his hand to tell the dialysis nurse about cramps during his session.",
    "H02": "Kuya Dodong rests his fingertips on his left forearm to check his fistula on a Sunday morning.",
    "H03": "Ate Joy reviews her monthly results with a dialysis nurse.",
    "H04": "A Noche Buena table with ham, fruit salad, buko juice and a soft drink, with a cup of binder tablets beside the plate.",
    "P01": "Bong practices a peritoneal dialysis connection on a training model while a nurse watches and his wife takes notes.",
    "P02": "Aling Merly holds a drained peritoneal dialysis bag up to the lamp while her daughter phones the team.",
    "P03": "Tatay Nestor watches his grandson Kevin practice a peritoneal dialysis connection under a nurse's supervision.",
    "T01": "Paolo, a possible kidney donor, talks privately with a transplant donor coordinator.",
    "T02": "A weekly pill organizer, a phone and a travel pouch of spare medicine on a table in Baguio.",
    "T03": "Mrs. Dela Cruz and her son meet a transplant benefits coordinator who holds a written estimate.",
    "S01": "Lola Iska sits with her daughter on a shaded porch while a home-visit nurse kneels beside them.",
    "S02": "Manang Elsa speaks with her adult children at the kitchen table while a doctor and nurse listen.",
    "A01": "Mang Andoy speaks to his doctor while his daughter Marites takes notes beside him.",
    "A02": "A weekly care roster on a refrigerator door beside a phone with a private chat.",
    "A03": "Ate Rowena, a care partner, shares a cup of coffee with a support-group member outside a parish hall.",
    "F01": "JM, a teenager with a kidney transplant, fills his own pill organizer while his mother and a nurse look on.",
    "F02": "A discharge folder, two medicine lists with circled lines, a medicine box and a highlighter on a dialysis unit counter.",
}

TOOLKIT_CARD = "patients-care-partners-toolkit-card"

# --- self-care hero alts (D01-D08; images pending, Nov 29 2026)
HERO_ALT["D01"] = "Aling Pacing sorts her kidney care papers into a labeled folder at the kitchen table while her son Migo photographs a page with his phone."
HERO_ALT["D02"] = "Rey, a delivery rider, sets a labeled medicine alarm on his phone beside his motorcycle, a small pill case open on the seat."
HERO_ALT["D03"] = "Mang Tonyo shows his medicine list to a pharmacist at a drugstore counter while she points to the ingredients on a cold-medicine box."
HERO_ALT["D04"] = "Tess checks the calendar on her phone in a clinic waiting area, a folder and a short list of questions on her lap."
HERO_ALT["D05"] = "Lolo Pido rests under a blanket during hemodialysis with his access arm left uncovered on the armrest while a nurse checks the lines."
HERO_ALT["D06"] = "Carlo serves himself small portions at a family Christmas table while his sister pours him a small cup of water."
HERO_ALT["D07"] = "Aling Dolor walks along a barangay street in the morning with her granddaughter, wearing walking shoes and a sun hat."
HERO_ALT["D08"] = "Mang Isko checks the sole of his foot with a hand mirror at night while his wife holds a flashlight."
FIGURES += [
    F("D01", "health-folder", "lesson-1", "One folder, in this order",
      "A clear expanding folder with seven dividers from front to back: one-page summary, medicine list, laboratory results (newest in front), treatment and access details, hospital papers, vaccines, and PhilHealth and HMO. Beside it, a grab-and-go envelope and a phone emergency screen set to show when locked. Add each new page the day you get it."),
    F("D02", "reminder-steps", "lesson-3", "Set one labeled alarm for each time of day",
      "Four phone screens: open Clock, then Alarm; tap +; pick the time and the days; type a label such as \"Blood pressure tablet after breakfast.\" Below, a weekly pill organizer with morning, noon, evening and bedtime rows. Never double a missed dose; ask your team what to do."),
    F("D03", "ask-first", "lesson-3", "Ask before you take it",
      "Five cards: NSAID pain relievers (ibuprofen, mefenamic acid, naproxen); cold and flu tablets with decongestants; magnesium antacids, laxatives and phosphate bowel preparations; herbal cleansers, detox teas and salt substitutes; and, in red, star fruit (balimbing), to avoid completely. A patient asks the pharmacist, \"I have kidney disease. Is this safe for my kidneys?\""),
    F("D04", "visit-cycle", "lesson-2", "Before, during and after every visit",
      "A loop of three steps. Before: labs done early, top three concerns, medicine list, logs, folder and cards. During: first concern first, say what other doctors changed, write the plan, teach-back. After: update the list the same day, add the next visit and tests to the calendar, file new papers. Missed a visit? Call early to rebook."),
    F("D04", "clinic-manners", "lesson-3", "Good manners make a better visit",
      "A clinic waiting area with five habits: arrive on time and wait to be called, because one late patient pushes back everyone after; wait your turn; come clean and cover coughs, with a mask for a cold; phone on silent and children close; papers ready and a thank-you. A real reason to be seen sooner is told calmly to the staff."),
    F("D05", "chair-safety", "lesson-2", "Safe in the chair",
      "Left: a patient in a dialysis chair with a blanket over his body and legs and the access arm uncovered, with the labels arm and needles visible, keep the arm still, speak up early and stay seated. Right: the same chair with a jacket over the arm, crossed out: never cover the access. See blood? Press with your free hand and call loudly."),
    F("D05", "unit-courtesy", "lesson-3", "Courtesy and hygiene in the unit",
      "A dialysis unit with six habits: come clean and fresh with no strong perfume; arrive on time, because a late start delays the next patient in your chair; keep your voice low and use headphones; no photos of other patients; if your unit allows food, bring something small and mild-smelling and take wrappers home; and wait your turn, with real needs taken to the head nurse."),
    F("D06", "thirst-tips", "lesson-2", "Less salt, less thirst",
      "Salt drives thirst: a salt shaker leads to a glass of water. Five tips: small cup, small sips; soup, ice and coffee count; an ice chip or gum; rinse and spit; medicines with meals. Breathless or cannot lie flat? Get help now."),
    F("D07", "start-small", "lesson-3", "Start small, build slowly",
      "An older woman climbs three steps: walk 5 to 10 minutes; add sit-to-stand twice a week, if your team agrees; add a few minutes each week. A talk-test bubble: you can talk, but not sing. Stop and get help for chest pressure, fainting, a racing heartbeat or severe breathlessness."),
    F("D08", "body-check", "picture", "Kidney care is whole-body care",
      "A standing man with six callouts: heart (blood pressure, no smoking), eyes (yearly exam with diabetes), mouth (dentist; tell them about dialysis), bones (binders and bone tests), feet (check every day), and mood and sleep (tell your team). A side card lists vaccines: hepatitis B, flu and pneumonia."),
    # --- expansion Dec 2026 figures
    F("K04", "home-bp-steps", "picture", "Measuring blood pressure at home",
      "A person sits upright in a chair with feet flat, back supported and an upper-arm cuff at heart level on a table, with a simple log notebook beside the device."),
    F("K04", "white-coat-masked", "lesson-1", "Clinic reading versus home readings",
      "Two simple panels: a nervous person in a clinic with a higher reading, and the same person relaxed at home with a lower reading, with a notebook of daily readings."),
    F("K05", "dry-pump", "picture", "When fluids drop, the kidney pump runs dry",
      "A water pump labeled as the kidney with a thin water supply from a sick person, a hot day and some tablets that add pressure, shown beside a card labeled sick-day plan."),
    F("K05", "sick-day-card", "lesson-2", "Your sick-day card",
      "A wallet card on a table beside a phone and a medicine organizer, with blank lines for medicines to pause, who to call and when to restart."),
    F("K06", "three-quiet-jobs", "picture", "The kidney's three quiet jobs",
      "A small factory building with three conveyor belts: a red blood cell signal, a bone with calcium and phosphate, and an acid and bicarbonate balance."),
    F("K06", "mineral-bone-loop", "lesson-2", "Phosphate, vitamin D and PTH",
      "A simple loop diagram showing weak kidneys, rising phosphate, lower active vitamin D and the parathyroid gland pulling calcium out of bone."),
    F("K07", "protect-the-arm", "picture", "Protect the arm for a future access",
      "A person at a lab desk offering one arm for a blood draw while the other arm wears a small reminder wristband and is kept free of needles."),
    F("K07", "fistula-maturation", "lesson-3", "A fistula grows stronger over months",
      "Three simple arm drawings in sequence showing an artery joined to a vein, the vein enlarging over weeks, and a mature vein ready for use."),
    F("K08", "insulin-stays-longer", "picture", "Slower kidneys, longer-acting insulin",
      "Two side-by-side clocks showing insulin leaving the body quickly with healthy kidneys and slowly with weak kidneys, with a low blood sugar symptom shown as shakiness."),
    F("K08", "rule-of-15", "lesson-2", "Treat a low: the rule of 15",
      "A step-by-step card with a glucose meter, glucose tablets, a clock showing a short wait and a small snack, with a note to call help if the person cannot swallow."),
    F("H05", "symptom-diary", "lesson-4", "A one-page symptom diary",
      "A patient at a kitchen table fills in a simple weekly diary with columns for the symptom, the time, how bad it was and what helped, while a care partner looks on. A nurse's clipboard in the corner shows the same page being used at a review."),
    F("H05", "between-sessions-swing", "picture", "The swing between sessions",
      "A kitchen sink drawn as a gauge that is emptied at each dialysis session and slowly fills again over the next days, with small icons for skin, legs, sleep and muscles that react as it fills."),
    F("H06", "epo-cold-chain", "lesson-2", "Carry your EPO cold",
      "An insulated bag with a cloth-wrapped ice pack and a boxed injection travels in a tricycle from a pharmacy to a dialysis unit. A refrigerator beside it shows the product on a middle shelf, with the freezer crossed out."),
    F("H06", "red-cell-factory", "picture", "The red blood cell factory",
      "A bone marrow factory makes red blood cells. A missing order slip from the kidney, a low iron supply and small blood losses to the dialyzer are drawn as three problems, with injection and iron as the fixes."),
    F("H07", "three-layer-safety-net", "picture", "Three layers of protection in a shared room",
      "A dialysis room is drawn with three layers of protection: a vaccine shield, a regular blood-test checkpoint, and separate machines and cleaning routines for patients with hepatitis."),
    F("H07", "vaccine-card", "lesson-2", "Your vaccine and antibody record",
      "A hand holds a vaccination card with a timeline of vaccine doses, an antibody check after the last dose, and a booster box, beside a nurse explaining the dates."),
    F("H08", "say-it-first", "lesson-1", "Say it first",
      "A patient at a clinic desk points to a wallet card that shows the dialysis days, the access arm and a no-cuff, no-needle symbol, while a nurse reaches for the other arm."),
    F("H08", "hospital-handoff", "lesson-4", "The handoff back to your unit",
      "A patient and daughter hand a folder of discharge papers and medicine boxes to a dialysis nurse, who compares the lists side by side at a desk."),
    F("H09", "weekend-gap", "picture", "Why the long gap matters",
      "A week calendar shows three dialysis days with a boat-and-water level drawn beneath it, rising in the long weekend gap. A skipped session shows the water rising still higher."),
    F("H09", "travel-folder", "lesson-4", "A transient dialysis folder",
      "An open folder on a suitcase holds a clinical abstract, recent hepatitis results, a medicine list, a vaccine card and a PhilHealth session count, beside an airplane ticket and a phone showing the destination unit."),
    # --- end expansion figures
]
# --- end self-care hero alts
# --- expansion hero alts (K04-K08, H05-H09; images pending, Dec 5 2026)
HERO_ALT["K04"] = "Mang Dindo, a retired jeepney driver, sits at his kitchen table with an upper-arm blood pressure cuff on, feet flat and back supported, writing in a small logbook."
HERO_ALT["K05"] = "Ate Lorna, a market vendor, rests on a bench in the shade while her daughter shows a pharmacist her medicine list and a box of pain relievers."
HERO_ALT["K06"] = "Tita Baby pauses on a flight of stairs at home, one hand on the railing, while her nephrologist later reviews her laboratory results with her."
HERO_ALT["K07"] = "Kuya Ramon, in a hospital bed, gently raises his hand to stop a ward nurse from placing an IV in his protected left arm."
HERO_ALT["K08"] = "Aling Cora sits on the edge of her bed before dawn checking her blood sugar with a meter while her husband brings a glass of juice."
HERO_ALT["H05"] = "Aling Nena talks with a dialysis nurse during her session, pointing to the dry skin on her forearm, a small symptom diary on her lap."
HERO_ALT["H06"] = "Mang Dodong opens an insulated cooler bag at the dialysis unit counter to hand his boxed injection to a nurse."
HERO_ALT["H07"] = "Kuya Ben hands a folder with his hepatitis B vaccine record to a nurse at a new dialysis unit's reception desk."
HERO_ALT["H08"] = "Lolo Pido, at a dental clinic, points to his fistula arm and offers his other arm as the dental assistant prepares a blood pressure cuff."
HERO_ALT["H09"] = "Ate Rhea calls her dialysis unit from her living room, a wedding invitation and a calendar on the table beside her."
# --- end expansion hero alts
