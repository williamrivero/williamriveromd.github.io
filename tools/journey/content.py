"""My Kidney Journey: the eight pathways. Edit the words here, then run  python3 tools/journey/build.py

Every link goes to a page that already exists on the site (build.py stops if one does not).
Clinical wording follows the reviewed handouts named in SOURCES; keep the two in step.

r(kind, url, title, why, when)      a resource card; `when` = the "more about you" answer that brings it up
understand = (heading, text, resource)     prepare = (text, resource or None, when)     ask = (question, when)
"""

SOURCES = {
    "creatinine": ["ckd-what-now", "lab-to-action-guide"], "ckd": ["ckd-what-now", "know-your-ckd-stage"],
    "visit": ["ckd-what-now", "my-kidney-care-plan"], "soon": ["choosing-kidney-treatment"],
    "started": ["first-month-hemodialysis", "first-month-peritoneal-dialysis"],
    "transplant": ["kidney-transplant-philippines", "pre-transplant-workup-checklist"],
    "caregiver": ["caring-for-someone-with-kidney-disease"], "hospital": ["going-home-from-the-hospital"],
}


def r(kind, url, title, why="", when=None):
    return dict(kind=kind, url=url, title=title, why=why, when=when)


G, H, T, C, V, K = "Guide", "Handout", "Tool", "Calculator", "Video", "Kitchen"

# The seven signs of the Emergency Red-Flag Card, shortened. Shown on every pathway.
SEVEN = "severe breathlessness or being unable to lie flat, chest pain, fainting, new confusion or unusual drowsiness, new weakness of the face, arm or leg, a seizure, or heavy bleeding from a dialysis access"

GROUPS = [
    ("Finding out", ["creatinine", "ckd", "visit"]),
    ("Planning and starting treatment", ["soon", "started", "transplant"]),
    ("At any point on the road", ["caregiver", "hospital"]),
]

P = {}

P["creatinine"] = dict(
    slug="my-creatinine-is-high", say="My creatinine is high.",
    line="What the number means, and what to do before you worry",
    seo="My creatinine is high: what to do next",
    desc="A step-by-step pathway for a high creatinine result: what it means, what to gather, questions for your doctor, and free handouts to print.",
    lead="A high creatinine is a signal to look closer. It is not yet a diagnosis. The most useful next step is a repeat test and a urine test, read together with your older results.",
    urgent=["You pass very little urine, or none", "Swelling with trouble breathing", "Vomiting, so you cannot keep fluids or medicines down"],
    er=["a potassium result that your laboratory or doctor calls dangerously high"],
    more=[("dm", "I have diabetes"), ("bp", "I have high blood pressure"), ("meds", "I take pain relievers or herbal products"), ("sick", "I was ill or dehydrated recently")],
    understand=[
        ("Why creatinine goes up", "Your muscles make creatinine every day and your kidneys clear it. When the filters slow down, it builds up in the blood. It can also run higher in people with more muscle, after a large meal of cooked meat, with dehydration, or with certain medicines.", r(G, "/guides/understanding-lab-results", "Understanding Your Lab Results")),
        ("Your eGFR says more than creatinine alone", "The eGFR uses your creatinine, age and sex to estimate how well the kidneys filter. An eGFR of 45 is roughly 45% of normal. A urine albumin test (UACR) shows whether the filters are leaking.", r(C, "/guides/calc-egfr-ckd-epi", "eGFR Calculator")),
        ("Sudden or long-standing?", "A rise over days can be an acute kidney injury, and part of it may recover once the cause is fixed. A change that lasts more than 3 months points to chronic kidney disease. An old result is what tells the two apart.", r(G, "/guides/how-to-properly-assess-kidney-function", "How to Properly Assess Your Kidney Function")),
        ("Pain relievers and the kidney", "Mefenamic acid, ibuprofen, naproxen and similar drugs (NSAIDs) narrow the small vessel that feeds the kidney's filter. In a kidney already under strain, filtering drops and creatinine rises.", r(G, "/guides/nsaid-kidney-injury", "Kidney Injury from NSAIDs", when="meds")),
        ("What illness does to the filters", "Vomiting, diarrhea, fever and poor intake lower the blood flow that filtering depends on. That is why creatinine is often repeated after you recover.", r(G, "/guides/strengthening-kidney-resilience-to-aki", "Strengthening Kidney Resilience to AKI", when="sick")),
        ("Sugar and the kidney's filters", "High blood sugar makes the filters overwork, then scar. A urine albumin test often picks this up before the creatinine changes.", r(G, "/guides/diabetes-kidneys", "Diabetes and Your Kidneys", when="dm")),
        ("Blood pressure works both ways", "High pressure scars the kidney's small vessels, and a damaged kidney raises the pressure further.", r(G, "/guides/hypertensive-kidney-disease", "Hypertensive Kidney Disease", when="bp")),
    ],
    prepare=[
        ("Write down your creatinine, the unit and the date of the test.", r(T, "/guides/lab-interpreter-guide", "Lab Interpreter")),
        ("Look for older results, even from years ago. Company check-ups count.", None),
        ("Ask your doctor when to repeat the test, and whether you need a urinalysis and a urine albumin test (UACR).", None),
        ("List everything you take: tablets, vitamins, herbal products and teas.", r(H, "/handouts/medication-list-wallet-card", "My Medication List and Wallet Card")),
        ("Avoid NSAID pain relievers until your doctor has seen the result. Paracetamol at the usual dose is the safer choice for most people.", r(H, "/handouts/contrast-nsaid-alert-card", "Kidney Alert Card")),
        ("Keep taking your prescribed medicines. Ask before you stop any of them, even one you suspect.", None),
        ("Check your blood pressure at home for a week and write it down.", r(H, "/handouts/home-bp-weight-log", "Home Blood Pressure and Weight Log"), "bp"),
        ("Ask for your latest HbA1c and bring it with your kidney results.", r(G, "/guides/diabetes-tests", "Diabetes Tests"), "dm"),
        ("Bring the box or bottle of every pain reliever and herbal product you have used in the last 3 months.", r(H, "/handouts/herbal-supplement-safety-card", "Herbal Remedies: A Kidney Safety Card"), "meds"),
    ],
    ask=[("What is my eGFR, and is there albumin in my urine?",), ("Is this new, or has it been changing slowly?",), ("What could be causing it: dehydration, a medicine, a blockage, diabetes or blood pressure?",), ("When should I repeat the test?",), ("Do I need a kidney ultrasound?",), ("Do any of my medicines need a different dose, or a pause?",), ("Should I see a nephrologist, and how soon?",), ("What can I take for pain?", "meds"), ("When I am sick, which medicines should I pause, and when do I restart them?", "sick")],
    take=[
        r(H, "/handouts/lab-to-action-guide", "The Lab-to-Action Guide", "What each result means and the next step for it."),
        r(H, "/handouts/know-your-ckd-stage", "Know Your CKD Stage", "Find your place on the color chart once you have both numbers."),
        r(H, "/handouts/sick-day-medicine-card", "Sick-Day Medicine Card", "Fill it in with your doctor before the next fever or stomach bug.", "sick"),
        r(H, "/handouts/high-blood-pressure-and-my-kidneys", "High Blood Pressure and My Kidneys", "Home readings, targets and medicines.", "bp"),
        r(H, "/handouts/diabetic-diet-guide", "My Filipino Diabetic Food Guide", "Everyday Filipino food with diabetes in mind.", "dm"),
        r(V, "/watch/lab-interpreter", "How to use the Lab Interpreter", "A short video on reading your lab report from a photo or PDF."),
        r(T, "/kidney-care/map/?show=yakap,laboratories", "Find a YAKAP clinic or laboratory", "On a doctor's request, YAKAP covers some basic tests, including creatinine and urinalysis."),
    ],
    next=[("ckd", "The change has lasted more than 3 months"), ("visit", "You are being sent to a nephrologist")],
)

P["ckd"] = dict(
    slug="told-i-have-kidney-disease", say="I was told I have kidney disease.",
    line="Your two numbers, the cause, and what slows it down",
    seo="I was told I have kidney disease: where to start",
    desc="Newly told you have chronic kidney disease (CKD)? A pathway through what it means, what to prepare, what to ask and what to take home.",
    lead="Take a breath. Most people with chronic kidney disease (CKD) never need dialysis, and what you do from today can change how fast it moves.",
    urgent=["You pass very little urine, or none", "Swelling with trouble breathing", "Vomiting, so you cannot keep fluids or medicines down"],
    more=[("dm", "I have diabetes"), ("bp", "I have high blood pressure"), ("protein", "There is protein in my urine"), ("preg", "I am pregnant or hope to be")],
    understand=[
        ("What CKD means", "The kidneys have been damaged, or have filtered less than they should, for more than 3 months. It is common and it comes in stages. It is not the same as kidney failure.", r(G, "/guides/understanding-ckd", "Taking Charge of CKD")),
        ("Why you may feel fine", "Healthy kidneys have a large reserve, so the parts that still work take on more. Symptoms often come late. Your results, not how you feel, show whether the kidneys are stable.", r(G, "/guides/why-kidney-disease-is-silent", "Why Kidney Disease Is Silent")),
        ("Two numbers to know", "The eGFR is the filter's speed. The urine albumin (UACR) is the leak. Together they give your stage and your risk.", r(C, "/guides/calc-proteinuria-uacr", "UACR and eGFR Calculator")),
        ("What slows it down", "Blood pressure and sugar on target, protective medicines, less salt, no smoking, and staying away from NSAID pain relievers. They ease the pressure inside the filters that are left, and most of them protect the heart too.", r(G, "/guides/slowing-ckd-progression", "Slowing CKD Progression")),
        ("Diabetes and CKD share a road", "Treating one helps the other. Some diabetes medicines also protect the kidneys. Others need a lower dose as the eGFR falls.", r(G, "/guides/sugar-control-kidney-disease", "Blood Sugar and Your Kidneys", when="dm")),
        ("Your blood pressure target", "Your doctor sets the number for you. How it is measured matters as much as the number.", r(G, "/guides/managing-hypertension", "Managing High Blood Pressure", when="bp")),
        ("What protein in the urine tells you", "Albumin should stay in the blood. A leak means the filters are strained, and a falling leak usually means lower risk.", r(G, "/guides/proteins-proteinuria", "Proteins and Proteinuria", when="protein")),
        ("Plan a pregnancy before it starts", "Some protective kidney medicines can harm a baby. Tell your doctor right away if you are pregnant, or before you start trying.", r(G, "/guides/ckd-and-pregnancy", "CKD and Pregnancy", when="preg")),
    ],
    prepare=[
        ("Write down your latest eGFR and urine albumin, with the dates.", r(H, "/handouts/my-kidney-care-plan", "My Kidney Care Plan")),
        ("Put every medicine, vitamin and herbal product in one bag for your next visit.", None),
        ("Do not take NSAID pain relievers (ibuprofen, mefenamic acid, naproxen) unless your doctor says so. Ask what is safe for you.", r(G, "/guides/pain-management-ckd", "Safe Pain Relief in Kidney Disease")),
        ("Start with salt, the change that helps most people. Aim for under 2 g of sodium a day. That is just under 1 level teaspoon of salt in all your food and sauces.", r(H, "/handouts/sodium-food-guide", "Low-Sodium Food Guide")),
        ("Wait for your own results before you limit potassium, phosphorus or protein. Not everyone needs to.", r(G, "/guides/nutrition-kidney-patients", "Nutrition for Kidney Patients")),
        ("Check your blood pressure at home and write it down.", r(H, "/handouts/home-bp-weight-log", "Home Blood Pressure and Weight Log"), "bp"),
        ("Book your yearly eye exam if you have not had one. The small vessels in the eyes and kidneys are often affected together.", None, "dm"),
        ("Ask for a list of your medicines that are not safe in pregnancy.", None, "preg"),
    ],
    ask=[("What is my stage, and what is my risk?",), ("What caused my kidney disease?",), ("What is my chance of needing dialysis in 2 and 5 years (the KFRE)?",), ("What blood pressure should I aim for?",), ("Is there a medicine that would protect my kidneys, and is it right for me?",), ("How often should I repeat my tests?",), ("Do I need to change what I eat, and can I see a dietitian?",), ("Which vaccines do I need?",), ("Which of my diabetes medicines are safe at my eGFR?", "dm"), ("Do I need a kidney biopsy to find the cause?", "protein"), ("What needs to change before I get pregnant?", "preg")],
    take=[
        r(H, "/handouts/ckd-what-now", "I Have CKD: What Do I Do Now?", "The best one to read first."),
        r(H, "/handouts/my-kidney-care-plan", "My Kidney Care Plan", "Fill it in and bring it to every visit."),
        r(H, "/handouts/ckd-top5-mistakes-checklist", "Top 5 Mistakes CKD Patients Make", "A checklist for the refrigerator door."),
        r(H, "/handouts/kidney-heart-protective-medicines", "Medicines That Protect My Kidneys and Heart", "What each one does and what to watch for."),
        r(H, "/handouts/pregnancy-and-ckd", "Pregnancy and Kidney Disease", "Planning ahead with your team.", "preg"),
        r(K, "/kidney-kitchen/#profile", "Kidney Kitchen: find recipes for me", "Filipino recipes with a nutrition label for your plate."),
        r(T, "/guides/ckd-label-scanner", "Food Label Scanner", "Check a packaged food before you buy it."),
        r(C, "/guides/calc-kfre", "Kidney Failure Risk Equation", "Go through the result with your doctor."),
    ],
    next=[("visit", "Get ready for the kidney specialist"), ("soon", "Your team has started to talk about dialysis")],
)

P["visit"] = dict(
    slug="first-nephrologist-visit", say="I am seeing a nephrologist for the first time.",
    line="What to bring, what to expect and what to ask",
    seo="My first nephrologist visit: what to bring and ask",
    desc="Prepare for your first visit to a kidney specialist: what happens, what to bring, a question list you can print, and handouts to take along.",
    lead="A first visit goes better with three things in your bag: your old results, everything you take, and your questions. Build your list here and print it.",
    urgent=["You pass very little urine, or none", "Swelling with trouble breathing", "Vomiting, so you cannot keep fluids or medicines down"],
    more=[("dm", "I have diabetes"), ("bp", "I have high blood pressure"), ("cost", "I am worried about the cost"), ("family", "Kidney disease runs in my family")],
    understand=[
        ("What a nephrologist does", "A nephrologist looks for the cause, works out how fast things are changing, protects the function you still have, and plans ahead if the risk is high. Seeing one does not mean you need dialysis.", r(G, "/guides/first-nephrology-visit-guide", "Preparing for Your First Nephrologist Visit")),
        ("What usually happens", "Expect questions about your health and family, a blood pressure check, and a look for swelling. You may be asked for blood and urine tests and a kidney ultrasound. A few people need a kidney biopsy.", r(H, "/handouts/kidney-biopsy-guide", "My Kidney Biopsy")),
        ("Why old results matter so much", "One result is a photo. Several over time are a film: they show whether your kidneys are steady, slowly changing or suddenly worse.", r(C, "/guides/calc-ckd-progression-slope", "CKD Progression Calculator")),
        ("When it runs in the family", "Some conditions, such as polycystic kidney disease, are inherited. Knowing who was affected, and at what age, can point to the right test.", r(G, "/guides/polycystic-kidney-disease", "Polycystic Kidney Disease", when="family")),
    ],
    prepare=[
        ("Collect your old laboratory and ultrasound results and put them in order by date.", None),
        ("Put all your medicines, vitamins, herbal products and teas in one bag. Bring the boxes.", r(H, "/handouts/medication-list-wallet-card", "My Medication List and Wallet Card")),
        ("Bring your referral letter, and any hospital records you have.", None),
        ("Write down past illnesses, operations, allergies and family history.", r(H, "/handouts/personal-medical-journal-booklet-fillable", "My Personal Medical Journal")),
        ("Ask the clinic if you need to fast, bring a urine sample or have tests done first.", None),
        ("Bring someone who can listen and take notes with you.", None),
        ("Bring a week of home blood pressure readings.", r(H, "/handouts/bp-log-blank", "14-Day Blood Pressure Log"), "bp"),
        ("Bring your blood sugar record and your latest HbA1c.", None, "dm"),
        ("Bring your PhilHealth, HMO, senior citizen or PWD card. Ask the clinic about the fee when you book.", r(G, "/guides/hmo-ckd-coverage", "What Your HMO May Cover"), "cost"),
        ("Ask your relatives who had kidney disease, cysts or dialysis, and at what age.", None, "family"),
    ],
    ask=[("What do my results show, and how sure are you of the cause?",), ("Is my kidney function steady, or is it getting worse?",), ("What are my eGFR and urine albumin today?",), ("What can I do now to protect my kidneys?",), ("Do any of my medicines need to change?",), ("Which tests do I need, and why?",), ("What should make me call you before my next visit?",), ("When do I come back, and who do I call with questions?",), ("Which tests are most important if I cannot afford all of them now?", "cost"), ("Should my children or siblings be checked?", "family"), ("What are my targets for blood sugar and HbA1c?", "dm"), ("What are my targets for blood pressure at home?", "bp")],
    take=[
        r(H, "/handouts/my-kidney-care-plan", "My Kidney Care Plan", "Write your numbers, targets and next visit here."),
        r(H, "/handouts/ckd-what-now", "I Have CKD: What Do I Do Now?", "Your first-visit roadmap."),
        r(H, "/handouts/financial-help-kidney-care", "Where Can I Get Financial Help for Kidney Care?", "Offices to approach and the papers they ask for.", "cost"),
        r(H, "/handouts/living-with-pkd", "Living With Polycystic Kidney Disease", "If cysts run in your family.", "family"),
        r(T, "/kidney-care/", "Kidney Care Finder", "Clinics, laboratories and services near you."),
        r(T, "/drugs/", "Drug Reference", "Read about a medicine before you ask about it. Do not change a dose on your own."),
    ],
    next=[("ckd", "You have been told it is chronic kidney disease"), ("soon", "Your nephrologist says to start planning")],
)

P["soon"] = dict(
    slug="i-may-need-dialysis-soon", say="I may need dialysis soon.",
    line="Four treatment choices, and time to get ready",
    seo="I may need dialysis soon: how to prepare",
    desc="Preparing for dialysis or another kidney failure treatment: your four choices, protecting your arm veins, timing, PhilHealth, and questions to ask.",
    lead="Being told early is an advantage. It gives you time to choose, protect your veins, and start in a planned way instead of in an emergency room.",
    urgent=["You pass very little urine, or none", "Swelling or weight that goes up quickly", "You cannot keep food, drinks or medicines down"],
    er=["a very slow, very fast or irregular heartbeat"],
    more=[("far", "I live far from a dialysis center"), ("work", "I want to keep working"), ("older", "I am older or frail"), ("cost", "I am worried about the cost")],
    understand=[
        ("There are four ways forward", "Hemodialysis at a center, peritoneal dialysis at home, a kidney transplant, and conservative care without dialysis. All four are active treatment with a care team.", r(H, "/handouts/choosing-kidney-treatment", "Choosing My Kidney Treatment")),
        ("When dialysis starts", "It usually starts because of symptoms and what your tests show, not because of one eGFR number. Starting early only because the number is low has not been shown to help people live longer.", r(G, "/guides/when-should-dialysis-start", "When Should Dialysis Start?")),
        ("Why access needs a head start", "A fistula joins an artery to a vein so the vein grows strong enough for needles. That takes weeks to months. A peritoneal dialysis tube is best placed 2 to 4 weeks before it is used.", r(G, "/guides/dialysis-coming-pre-eskd", "Preparing for Dialysis: The 12-Month Window")),
        ("A transplant may not have to wait", "With a living donor, a transplant can sometimes be done before dialysis ever starts. Ask about it now.", r(G, "/guides/kidney-transplant", "Understanding Kidney Transplant")),
        ("Dialysis at home", "Peritoneal dialysis uses the lining of your belly as the filter. You do it at home every day, so you make fewer trips to a center.", r(G, "/guides/peritoneal-dialysis-ckd", "Peritoneal Dialysis: Your Complete Guide", when="far")),
        ("Working on dialysis", "Many people keep their jobs. The type of dialysis and its schedule can make this easier or harder, so tell your team what your work needs.", r(H, "/handouts/back-to-work-on-dialysis", "Going Back to Work After Starting Dialysis", when="work")),
        ("Dialysis later in life", "For some older or frail people, dialysis adds good time. For others it may bring more hospital days and little extra time. It is fair to ask which is more likely for you.", r(G, "/guides/hemodialysis-elderly", "Dialysis in the Elderly", when="older")),
    ],
    prepare=[
        ("Choose which arm to save, usually the one you do not write with. Ask staff to avoid blood draws, IV lines and blood pressure cuffs on that arm.", r(G, "/guides/hemodialysis-access-lifeline", "A Dialysis Access Lifeline")),
        ("Talk with your family about what matters most to you: time at home, work, travel, comfort.", r(H, "/handouts/choosing-kidney-treatment", "The values worksheet is inside")),
        ("Visit a dialysis center, and meet someone on peritoneal dialysis if you can.", r(T, "/kidney-care/map/?show=hd,pd", "Find dialysis centers")),
        ("Ask about your hepatitis B vaccine now. It takes several doses.", r(H, "/handouts/viral-infections-vaccinations-ckd", "CKD Vaccination Guide and Log")),
        ("Check that your PhilHealth record is active and correct.", r(H, "/handouts/philhealth-dialysis-transplant-benefits", "PhilHealth Benefits for Dialysis and Transplant")),
        ("Ask your doctor which symptoms should make you call at once.", None),
        ("Look at your home: a clean room, a sink, and dry space for about a month of supplies.", None, "far"),
        ("Tell your employer what you may need, when you feel ready.", r(H, "/handouts/explaining-dialysis-to-your-employer", "How to Explain Dialysis to Your Employer"), "work"),
        ("Choose someone who can speak for you if you become too ill to decide.", r(G, "/guides/advance-care-planning-dialysis", "Advance Care Planning"), "older"),
        ("Make a list of assistance offices before you need them.", r(T, "/kidney-care/map/?show=assist-local", "Find financial assistance"), "cost"),
    ],
    ask=[("What is my eGFR now, and how fast is it falling?",), ("How long do you think I have before I need treatment?",), ("Which treatments are possible for me, and which would you choose in my place?",), ("Can I have a transplant, and can the work-up start now?",), ("When should my fistula or PD tube be placed?",), ("Which arm should I protect?",), ("Could I start with fewer sessions if I still pass urine?",), ("What will I pay each month after PhilHealth?", "cost"), ("Is peritoneal dialysis available near me, and who will train me?", "far"), ("What would life look like with dialysis, and without it?", "older"), ("Can my sessions fit around my work?", "work")],
    take=[
        r(H, "/handouts/choosing-kidney-treatment", "Choosing My Kidney Treatment", "Compare all four choices side by side."),
        r(H, "/handouts/philhealth-dialysis-transplant-benefits", "PhilHealth Benefits for Dialysis and Transplant", "What is covered and how to use it."),
        r(H, "/handouts/conservative-kidney-care", "When Dialysis Is Not My Choice", "What conservative kidney care gives you.", "older"),
        r(H, "/handouts/financial-help-kidney-care", "Where Can I Get Financial Help?", "Offices and the papers they ask for.", "cost"),
        r(H, "/handouts/first-month-peritoneal-dialysis", "My First Month on PD", "See what home dialysis is like, week by week.", "far"),
        r(H, "/handouts/living-well-kidney-symptoms", "Living Well With Kidney Symptoms", "Itch, nausea, poor sleep and what helps."),
        r(T, "/guides/calc-starting-dialysis-planner", "Starting Dialysis Planner", "Time, transport and goal dates."),
        r(G, "/guides/starting-dialysis-new-beginning", "Starting Dialysis: A New Beginning", "For the day it feels heavy."),
    ],
    next=[("started", "Dialysis has begun"), ("transplant", "You want to explore a transplant first")],
)

P["started"] = dict(
    slug="i-just-started-dialysis", say="I just started dialysis.",
    line="Your first weeks on hemodialysis or peritoneal dialysis",
    seo="I just started dialysis: your first weeks",
    desc="The first weeks on hemodialysis or peritoneal dialysis: what to learn first, what to prepare, questions for your team, and handouts to print.",
    lead="The first three months are the hardest, and the time when problems are most likely. Learn a few things at a time, and speak up early when something feels wrong.",
    urgent=["Fever or shaking chills, above all if you have a dialysis catheter", "The buzz (thrill) in your fistula or graft is gone", "On peritoneal dialysis: a cloudy drain bag or belly pain. Keep the bag and call your PD unit now"],
    er=["access bleeding"],
    more=[("hd", "I am on hemodialysis"), ("pd", "I am on peritoneal dialysis"), ("cath", "I have a catheter in my neck or chest"), ("dm", "I have diabetes"), ("work", "I want to go back to work")],
    pick="Start with your type of dialysis.",
    understand=[
        ("What dialysis does", "It clears waste, extra potassium and extra water. It does not replace everything a kidney does, so you may still need medicines for anemia, bones and blood pressure.", r(G, "/guides/starting-dialysis-new-beginning", "Starting Dialysis: A New Beginning")),
        ("Your target (dry) weight", "This is your weight once the extra water is gone. Most of what you gain between sessions is water. Gain too much, and taking it off can cause cramps, low blood pressure and strain on the heart.", r(G, "/guides/dry-weight-determination", "Finding Your True Dry Weight", when="hd")),
        ("Why every full session matters", "Waste and potassium keep building up between sessions. The longest gap of the week is the riskiest time, so a skipped or shortened session costs more than it seems.", r(G, "/guides/living-with-dialysis", "Staying Well on Dialysis", when="hd")),
        ("How your belly does the work", "The lining of your belly acts as the filter, and sugar in the fluid pulls the water out. Clean hands and clean connections keep germs from getting in.", r(G, "/guides/peritoneal-dialysis-ckd", "Peritoneal Dialysis: Your Complete Guide", when="pd")),
        ("Your food rules have changed", "Dialysis removes some protein, so most people need more of it than before. Salt still matters. Potassium and fluid limits depend on your type of dialysis and your results.", r(H, "/handouts/dialysis-not-a-free-pass", "Dialysis Is Not a Free Pass")),
        ("A catheter is a direct line to your blood", "Germs that enter it reach the heart quickly. Keep it dry and covered, and let only dialysis staff open it.", r(G, "/guides/dialysis-access-infection", "When the Access Gets Infected", when="cath")),
        ("Insulin may last longer now", "Kidneys help clear insulin, so the same dose can drop your sugar lower than before. A missed meal on a dialysis day adds to that risk.", r(G, "/guides/sugar-control-kidney-disease", "Blood Sugar and Your Kidneys", when="dm")),
    ],
    prepare=[
        ("Save your unit's phone number, and the number to call after hours.", None),
        ("Fill in a wallet card that says you are on dialysis, and keep it with you.", r(H, "/handouts/kidney-wallet-cards", "Kidney Wallet Cards")),
        ("Weigh yourself every morning and write it down.", r(H, "/handouts/fluid-weight-log-dialysis", "Fluid and Weight Log for Dialysis")),
        ("Ask which pills to take, and which to hold, on dialysis mornings.", r(T, "/drugs/med-scheduler", "Med Scheduler"), "hd"),
        ("Arrange a ride home for the first weeks. You may feel drained.", None, "hd"),
        ("Feel for the buzz in your fistula every day, if you have one.", r(H, "/handouts/av-fistula-graft-self-care", "Caring for Your AV Fistula or Graft"), "hd"),
        ("Set up a clean corner with your supplies, and write down each exchange.", r(H, "/handouts/pd-exchange-exit-site-log", "PD Exchange and Exit-Site Log"), "pd"),
        ("Keep the dressing dry. Ask how to bathe safely.", r(H, "/handouts/dialysis-catheter-care", "Caring for My Dialysis Catheter"), "cath"),
        ("Carry candy or sugar packets, and know the signs of low sugar: shaking, sweating, confusion.", None, "dm"),
        ("Make a plan for storms, floods and power cuts.", r(H, "/handouts/typhoon-disaster-preparedness-dialysis", "Typhoon and Disaster Preparedness")),
    ],
    ask=[("What is my target weight today, and how will we know if it is right?", "hd"), ("How much can I drink in a day?",), ("Do I still have some kidney function, and how do we protect it?",), ("What are my potassium, phosphorus and hemoglobin?",), ("Which of my medicines changed, and which should I stop?",), ("When will my fistula be ready, so the catheter can come out?", "cath"), ("What do I do if I see a cloudy bag at night?", "pd"), ("What do I do if I miss a session?", "hd"), ("Does my insulin or diabetes medicine need a lower dose?", "dm"), ("How many PhilHealth sessions have I used this year?", "hd"), ("Can I be checked for a transplant?",), ("When can I return to work, and can my schedule fit it?", "work")],
    take=[
        r(H, "/handouts/first-month-hemodialysis", "My First Month on Hemodialysis", "Bring it to your sessions.", "hd"),
        r(H, "/handouts/first-month-peritoneal-dialysis", "My First Month on PD", "Week by week, with room for notes.", "pd"),
        r(H, "/handouts/emergency-red-flag-card", "Emergency Red-Flag Card", "One for your wallet, one for the refrigerator."),
        r(H, "/handouts/how-much-can-i-drink", "How Much Can I Drink?", "Your fluid limit in cups and bowls."),
        r(H, "/handouts/back-to-work-on-dialysis", "Going Back to Work After Starting Dialysis", "Schedules, rights and what to tell your boss.", "work"),
        r(K, "/kidney-kitchen/#profile", "Kidney Kitchen: find recipes for me", "Choose dialysis in your profile. The portions change to match."),
        r(T, "/kidney-care/map/?show=hd,pd", "Find a dialysis center", "Useful for travel and for a backup center too."),
        r(H, "/handouts/philhealth-dialysis-transplant-benefits", "PhilHealth Benefits for Dialysis", "What is covered and how to use it."),
    ],
    next=[("transplant", "You are ready to ask about a transplant"), ("hospital", "You were in the hospital and are now home")],
)

P["transplant"] = dict(
    slug="considering-a-transplant", say="I am considering a transplant.",
    line="Who can have one, donors, the work-up and the cost",
    seo="Considering a kidney transplant: where to start",
    desc="Thinking about a kidney transplant in the Philippines? A pathway through eligibility, donors, the work-up, PhilHealth and life with a new kidney.",
    lead="For many people with kidney failure, a transplant is linked with a longer life than dialysis, and with more freedom. It is a treatment, not a cure, and it is worth asking about early.",
    urgent=["Fever, or feeling suddenly much worse, while you wait", "If you already have a transplant: fever, much less urine, pain over the new kidney, or vomiting your anti-rejection medicines. Call your transplant team the same day"],
    more=[("dial", "I am already on dialysis"), ("donor", "Someone has offered me a kidney"), ("nodonor", "I do not have a donor"), ("cost", "I am worried about the cost")],
    understand=[
        ("How a transplant works", "One healthy kidney is placed low in your belly, and your own kidneys usually stay. Your immune system sees the new kidney as a stranger, so you take anti-rejection medicines every day for as long as it works.", r(G, "/guides/kidney-transplant", "Understanding Kidney Transplant")),
        ("Who can have one", "There is no single age limit. The team checks that your heart, lungs and blood vessels can handle surgery, and looks for hidden infection or cancer that the medicines could make worse.", r(H, "/handouts/pre-transplant-workup-checklist", "Transplant Work-Up Checklist")),
        ("Living and deceased donors", "A relative, spouse or close friend may be able to give a kidney. Without a living donor, you can join the national waiting list through a transplant center.", r(G, "/guides/organ-donation-philippines", "Organ and Kidney Donation in the Philippines")),
        ("Is it safe for the donor?", "Donors are tested first, and many people who offer are turned down to protect them. Most donors do well, but the risks are real, and a donor may change their mind at any time.", r(H, "/handouts/kidney-donation-philippines", "Kidney Donation in the Philippines", when="donor")),
        ("Waiting without a donor", "Being listed means staying ready: keep your tests current, answer your phone, and tell the center if your health or number changes.", r(H, "/handouts/kidney-transplant-philippines", "Kidney Transplant in the Philippines", when="nodonor")),
        ("Every session keeps you ready", "Full dialysis, good nutrition and an active body lower the risks of surgery.", r(G, "/guides/transplant-prehabilitation", "Getting Fit for a Kidney Transplant", when="dial")),
    ],
    prepare=[
        ("Ask your nephrologist to refer you to a transplant center.", r(T, "/kidney-care/map/?show=kt", "Find transplant centers")),
        ("Start the work-up checklist, and keep every result in one folder.", r(H, "/handouts/pre-transplant-workup-checklist", "Transplant Work-Up Checklist")),
        ("See your dentist, and update your vaccines before surgery. Live vaccines are generally not given after a transplant.", r(H, "/handouts/viral-infections-vaccinations-ckd", "CKD Vaccination Guide and Log")),
        ("If you smoke, stop now. Ask for help if you need it.", None),
        ("Walk a little more each day, and build strength as your team allows.", r(H, "/handouts/physical-activity-guide", "Physical Activity Handout")),
        ("Let your donor speak with the transplant team alone, without pressure from the family.", None, "donor"),
        ("Never pay for a kidney, and never deal with a broker. Buying and selling organs is against the law, and it harms both people.", None),
        ("Avoid blood transfusions when there is a safe alternative. They can make a match harder to find. Ask before you agree to one that is not urgent.", None),
        ("Ask the hospital for a written cost estimate, and compare it with the PhilHealth package.", r(H, "/handouts/philhealth-dialysis-transplant-benefits", "PhilHealth Benefits for Dialysis and Transplant"), "cost"),
    ],
    ask=[("Am I a candidate, and if not yet, what would need to change?",), ("Can I have a transplant before I start dialysis?",), ("Which tests do I need first, and how long will they take?",), ("What are this center's results?",), ("What will I pay for surgery, and for medicines each month afterward?",), ("What side effects should I expect from the medicines?",), ("How do we test my donor, and who protects their interests?", "donor"), ("How do I join the waiting list, and how long do people here usually wait?", "nodonor"), ("How often must I give blood samples to stay on the list?", "nodonor"), ("Does my time on dialysis affect my place on the list?", "dial"), ("Which offices help with the part PhilHealth does not cover?", "cost")],
    take=[
        r(H, "/handouts/kidney-transplant-philippines", "Kidney Transplant in the Philippines", "The six steps, coverage and hospitals."),
        r(H, "/handouts/pre-transplant-workup-checklist", "Transplant Work-Up Checklist", "Tick off each test and visit."),
        r(H, "/handouts/kidney-donation-philippines", "Kidney Donation in the Philippines", "To share with someone who may want to give."),
        r(H, "/handouts/kidney-transplant-first-100-days", "My First 100 Days", "What life looks like right after surgery."),
        r(C, "/guides/calc-donor-esrd-risk", "Can I Donate a Kidney?", "For your donor to go through with the team.", "donor"),
        r(H, "/handouts/financial-help-kidney-care", "Where Can I Get Financial Help?", "Offices and the papers they ask for.", "cost"),
        r(T, "/kidney-care/map/?show=assist-local", "Find financial assistance", "Malasakit Centers and other offices near you.", "cost"),
    ],
    next=[("started", "You need dialysis while you wait"), ("hospital", "You are home after your operation")],
)

P["caregiver"] = dict(
    slug="caring-for-someone", say="I am caring for someone with kidney disease.",
    line="Your part in the care, sharing the work, and looking after yourself",
    seo="Caring for someone with kidney disease: a pathway for families",
    desc="A pathway for family caregivers: the daily jobs, emergencies, cooking for the whole family, sharing the work, money help, and your own health.",
    lead="You are part of the care team, and you should not have to do this alone. Start with safety, then share the work, then make room for your own rest.",
    urgent=["On hemodialysis: fever or chills, or no buzz in the fistula", "On peritoneal dialysis: a cloudy drain bag or belly pain", "With a transplant: fever, less urine, or vomited anti-rejection medicines", "Not on dialysis: very little urine", "Anyone: they cannot keep food, drinks or medicines down"],
    er=["access bleeding"],
    more=[("ckd", "They are not on dialysis"), ("hd", "They are on hemodialysis"), ("pd", "They are on peritoneal dialysis"), ("tx", "They have a transplant"), ("older", "They are older or forgetful")],
    pick="Start with the treatment they are on.",
    understand=[
        ("What is happening in their body", "Failing kidneys hold on to waste, salt, water and potassium, and they make less of the hormone that builds red blood cells. That is why the person you love may be tired, itchy, swollen or low in mood. It is not laziness.", r(G, "/guides/caregiver-guide-ckd", "The CKD Family Caregiver Guide")),
        ("The first goal is to slow it down", "Before dialysis, blood pressure, sugar, salt and safe medicines matter most. Your help with these can protect the function that is left.", r(G, "/guides/slowing-ckd-progression", "Slowing CKD Progression", when="ckd")),
        ("What a dialysis day is like", "About 4 hours on the machine, three times a week for most people, plus travel. Feeling washed out afterward is common. Fainting, chest pain or bleeding is not.", r(H, "/handouts/first-month-hemodialysis", "My First Month on Hemodialysis", when="hd")),
        ("Your clean hands matter most", "In peritoneal dialysis, infection usually gets in through hands and connections. If you help with exchanges, train with the PD nurse first.", r(H, "/handouts/first-month-peritoneal-dialysis", "My First Month on PD", when="pd")),
        ("Anti-rejection medicines cannot be missed", "They hold back the immune system so it does not attack the new kidney. The same times every day, for as long as the kidney works.", r(H, "/handouts/kidney-transplant-first-100-days", "My First 100 Days With a Transplant", when="tx")),
        ("Changes in thinking and memory", "Kidney disease can affect memory and attention. New confusion that comes on over hours or days is different, and it is an emergency.", r(G, "/guides/kidney-brain-axis-cognitive-dysfunction-ckd", "Thinking, Memory and CKD", when="older")),
        ("You can wear out too", "Poor sleep, skipped checkups and feeling alone are signs you need more help. They do not mean you are failing.", r(G, "/guides/ckd-mental-health-sleep", "CKD, Mental Health and Sleep")),
    ],
    prepare=[
        ("Put the emergency card on the refrigerator, and show everyone at home where it is.", r(H, "/handouts/emergency-red-flag-card", "Emergency Red-Flag Card")),
        ("Keep one up-to-date medicine list, and take a photo of it.", r(H, "/handouts/medication-list-wallet-card", "My Medication List and Wallet Card")),
        ("Write down who does what this week, and leave gaps for others to fill.", r(H, "/handouts/caregiver-worksheets", "Caregiver Worksheets")),
        ("Cook one pot for everyone, then season the plates separately.", r(H, "/handouts/family-cooking-kidney-patient", "One Pot, Two Plates")),
        ("Ask the person what they want to do for themselves. Doing less for them is sometimes the kinder help.", None),
        ("Learn how to press on a bleeding access, and practice with the nurse.", r(H, "/handouts/av-fistula-graft-self-care", "Caring for Your AV Fistula or Graft"), "hd"),
        ("Set two daily alarms for the anti-rejection medicines.", None, "tx"),
        ("Use a pill box, and keep old bottles out of reach.", r(T, "/drugs/med-scheduler", "Med Scheduler"), "older"),
        ("Book your own checkup. Put it on the same calendar.", None),
    ],
    ask=[("What are the two or three things that matter most for them right now?",), ("Which signs mean the emergency room, and which can wait for a call?",), ("Whom do I call at night or on a Sunday?",), ("What can they eat with the rest of the family?",), ("Is there a social worker who can help us with money and papers?",), ("What help is there so I can rest?",), ("Which medicines are given before dialysis, and which after?", "hd"), ("Can you watch me do an exchange and correct me?", "pd"), ("What do we do if a dose is vomited or missed?", "tx"), ("How do we talk about what they would want if they became very ill?", "older"), ("What is their chance of needing dialysis, and when should we plan?", "ckd")],
    take=[
        r(H, "/handouts/caring-for-someone-with-kidney-disease", "Caring for Someone With Kidney Disease", "Your main handout."),
        r(H, "/handouts/caregiver-worksheets", "Caregiver Worksheets", "Weekly plan, handover sheet and a check on yourself."),
        r(K, "/kidney-kitchen/learn-caregivers", "Learn to cook: for caregivers", "Short lessons in the Kidney Kitchen."),
        r(H, "/handouts/fluid-weight-log-dialysis", "Fluid and Weight Log for Dialysis", "Keep it beside the scale.", "hd"),
        r(H, "/handouts/pd-exchange-exit-site-log", "PD Exchange and Exit-Site Log", "One line for each exchange.", "pd"),
        r(H, "/handouts/financial-help-kidney-care", "Where Can I Get Financial Help?", "Offices and the papers they ask for."),
        r(H, "/handouts/comics", "Bato and Friends comics", "For explaining kidney disease to the children at home."),
        r(T, "/kidney-care/", "Kidney Care Finder", "Centers, laboratories and assistance near you."),
    ],
    next=[("hospital", "They just came home from the hospital"), ("soon", "Dialysis is being discussed")],
)

P["hospital"] = dict(
    slug="home-from-the-hospital", say="I just came home from the hospital.",
    line="Medicines, blood tests and the first two weeks at home",
    seo="Home from the hospital with kidney problems: first two weeks",
    desc="After a hospital stay with a kidney problem: check your medicines, blood tests due, follow-up, daily checks at home and warning signs.",
    lead="The first days at home are when medicine mix-ups and missed tests happen. Get three things right first: the medicine list, the first blood test and the follow-up date.",
    urgent=["You pass much less urine than usual, or none", "Swelling with trouble breathing", "Fever, chills, or a wound that is red, hot or draining", "Vomiting or diarrhea, so you cannot keep fluids or medicines down"],
    more=[("aki", "They said my kidneys were injured (AKI)"), ("dial", "I am on dialysis"), ("cath", "I came home with a dialysis catheter"), ("dm", "I have diabetes")],
    understand=[
        ("Why these weeks are risky", "Your medicines changed, your muscles are weaker, and your kidney numbers may still be moving. Only a blood test shows whether they have recovered.", r(H, "/handouts/going-home-from-the-hospital", "Going Home From the Hospital")),
        ("Paused is not the same as stopped", "Blood pressure pills, water pills and some diabetes medicines are often paused during an illness. Many of them protect your heart and kidneys, so the plan to restart matters as much as the pause.", r(G, "/guides/medicines-and-your-kidneys", "Multiple Medicines and Your Kidneys")),
        ("An injured kidney needs a second look", "The filters can recover fully, partly or not at all, and you cannot feel the difference. A kidney check within about 3 months is usually advised, even if you feel well.", r(G, "/guides/aki-does-not-end-at-discharge", "AKI Does Not End at Discharge", when="aki")),
        ("Your dry weight may be wrong now", "You may have lost muscle or flesh in the hospital. If your target weight stays the same, extra water can hide in its place. Ask your unit to check it again.", r(G, "/guides/dry-weight-determination", "Finding Your True Dry Weight", when="dial")),
        ("A catheter needs daily care", "It is a direct path to your bloodstream. Keep it dry and covered, and treat any fever as urgent.", r(H, "/handouts/dialysis-catheter-care", "Caring for My Dialysis Catheter", when="cath")),
        ("Low sugar is more likely", "Eating less and weaker kidneys both make insulin and some diabetes pills act stronger. Check your sugar as often as your doctor advises.", r(G, "/guides/sugar-control-kidney-disease", "Blood Sugar and Your Kidneys", when="dm")),
    ],
    prepare=[
        ("Find your discharge summary. Write down your last creatinine and potassium.", None),
        ("Compare your new medicine list with what is in the cabinet. Mark each one new, changed, paused or stopped.", r(H, "/handouts/medication-list-wallet-card", "My Medication List and Wallet Card")),
        ("Put away the bottles of anything stopped, so no one gives them by habit.", None),
        ("Write down the date of your first blood test and your first visit. If you have no date, call today.", None),
        ("Weigh yourself and check your blood pressure every morning.", r(H, "/handouts/home-bp-weight-log", "Home Blood Pressure and Weight Log")),
        ("Avoid NSAID pain relievers and herbal products while you recover.", r(H, "/handouts/contrast-nsaid-alert-card", "Kidney Alert Card")),
        ("Ask whether you should limit fluids or drink more. It is different for each person.", r(H, "/handouts/how-much-can-i-drink", "How Much Can I Drink?")),
        ("Plan your kidney check within 3 months.", r(C, "/guides/calc-post-aki-followup", "Post-AKI Follow-Up Planner"), "aki"),
        ("Tell your dialysis unit you were admitted, and send them the discharge summary before your next session.", None, "dial"),
        ("Keep candy or sugar packets within reach, and know the signs of low sugar: shaking, sweating, confusion.", None, "dm"),
    ],
    ask=[("What was my diagnosis, and has it been fully treated?",), ("What is my creatinine now, and what was it before I got sick?",), ("Which medicines are paused, and when exactly do I restart each one?",), ("When is my next blood test, and who will read the result?",), ("Should I limit fluids or drink more?",), ("What should make me call you, and what should make me go back?",), ("What can I take for pain or fever?",), ("Will my kidneys recover, and when will we know?", "aki"), ("Will I need dialysis for a short time, or for good?", "cath"), ("Does my dry weight need to change?", "dial"), ("Is my diabetes medicine dose still right for my kidneys?", "dm")],
    take=[
        r(H, "/handouts/going-home-from-the-hospital", "Going Home From the Hospital", "Fill it in today."),
        r(H, "/handouts/aki-akd-90-day-recovery-planner", "90-Day Recovery Planner", "Tests and visits for the next three months.", "aki"),
        r(H, "/handouts/sick-day-medicine-card", "Sick-Day Medicine Card", "Ask your doctor to fill it in before the next illness."),
        r(H, "/handouts/emergency-red-flag-card", "Emergency Red-Flag Card", "Signs that cannot wait."),
        r(T, "/drugs/med-scheduler", "Med Scheduler", "Turn the new list into a daily timetable, then check it with your doctor or pharmacist."),
        r(H, "/handouts/caregiver-worksheets", "Caregiver Worksheets", "For whoever is helping you at home."),
        r(H, "/handouts/financial-help-kidney-care", "Where Can I Get Financial Help?", "Including help with a hospital bill."),
    ],
    next=[("ckd", "You were told the damage is long-term"), ("started", "You started dialysis in the hospital")],
)
