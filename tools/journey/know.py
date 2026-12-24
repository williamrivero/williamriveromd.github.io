"""The folded "Want to know more?" rows on each My Kidney Journey pathway.

Every row starts closed, so the first view of a pathway stays short. Wording
follows the reviewed handouts named in content.SOURCES; anything new needs a
clinical OK before it goes live.

KNOW[pathway] = {"steps": [(when, what)], "qs": [(question, answer, resource or None)]}
"""
from content import C, G, H, K, r

KNOW = {
"creatinine": {
 "steps": [
  ("First", "Your doctor looks at the number beside your older results and asks about recent illness and medicines."),
  ("Then", "The blood test is repeated, usually with a urinalysis and a urine albumin test. If the first rise was large, this is done quickly."),
  ("If it stays high", "You may have a kidney ultrasound to look at size, shape and any blockage."),
  ("After that", "If it settles, you agree on when to check again. If it lasts more than 3 months, your doctor looks for the cause and may refer you to a nephrologist."),
 ],
 "qs": [
  ("Does this mean I need dialysis?", "One high result does not tell you that. Most people with chronic kidney disease never need dialysis. The cause, the trend and your urine albumin say much more than a single number.", None),
  ("Can creatinine come back down?", "Sometimes. If the cause was dehydration, a pain reliever, an infection or a blockage, part or all of the lost function may return once it is treated. Long-standing scarring does not reverse, but it can often be slowed.", None),
  ("Should I drink more water to lower it?", "Drink to thirst unless your doctor gives you a number. Extra water does not wash the kidneys. If you have been vomiting or have diarrhea, call your doctor, because you may need fluids and some medicines may need a pause.", None),
  ("Will a herbal cleanse help?", "No herbal cleanse has been shown to help the kidneys, and some products harm them. Show your doctor the label before you take one.", None),
  ("What if I feel completely well?", "Still repeat the test. Kidneys have a large reserve, so people often feel nothing until much of the function is gone. The tests tell first.", r(G, "/guides/why-kidney-disease-is-silent", "Why kidney disease is silent", "")),
 ]},
"ckd": {
 "steps": [
  ("At the first visits", "Your doctor looks for the cause with urine and blood tests and an ultrasound. A few people need a kidney biopsy."),
  ("Next", "You get your stage, your blood pressure target, and medicines that protect the kidneys. Expect a blood test after some of them are started or changed."),
  ("Through the year", "Your eGFR and urine albumin are checked again, from about once a year when the risk is low to about 4 times a year when it is highest."),
  ("If your risk rises", "Your team starts to plan early, so any later treatment is chosen calmly."),
 ],
 "qs": [
  ("Will I end up on dialysis?", "Most people with CKD never do. In one large study, about 1 in 100 people with stage 3 needed dialysis or a transplant within 5 years. The risk is higher in later stages. Ask your doctor for your own estimate, called the KFRE (Kidney Failure Risk Equation).", r(C, "/guides/calc-kfre", "Kidney failure risk calculator", "")),
  ("Why was I given a heart or diabetes medicine?", "Some blood pressure and diabetes medicines also ease the pressure inside the kidney's filters, so they are used to protect the kidneys and the heart. A small early rise in creatinine can be expected with some of them, which is why your blood is checked. Do not stop them on your own.", None),
  ("Do I have to stop eating meat?", "Usually not. Most adults need a moderate amount of protein, about a palm-size piece of fish, chicken or tokwa at meals. Your dietitian sets the amount that fits you.", None),
  ("Can I still eat fruit?", "For most people, yes. Fruit is limited when your potassium is high, and your blood test decides that. One exception for everyone with CKD: avoid star fruit (balimbing), which can poison people with weak kidneys.", None),
  ("Can I exercise?", "Yes, and it helps your heart, sugar and blood pressure. A common goal is about 150 minutes a week, such as a 30-minute walk on five days. Start with less if you have been inactive, and ask first if you have heart disease or chest pain.", None),
  ("Which vaccines should I ask about?", "Flu every year, pneumococcal and hepatitis B. Hepatitis B takes months to finish, so it is best started well before anyone needs dialysis.", None),
 ]},
"visit": {
 "steps": [
  ("Before the doctor", "Staff check your blood pressure and weight, and collect your results."),
  ("With the doctor", "You talk about your health, your family and everything you take. The doctor examines you and goes through your old results."),
  ("Before you leave", "You should know what the doctor thinks is going on, which tests to do, which medicines changed, and when to return."),
  ("The next visit", "This is often when the picture becomes clear, because the new results are in. It is normal not to have every answer on day one."),
 ],
 "qs": [
  ("Should I stop my medicines before the visit?", "No, unless a doctor told you to. The nephrologist needs to see how you are doing on them. NSAID pain relievers you take on your own are the exception: avoid them, and say that you have been using them.", None),
  ("Does a kidney ultrasound hurt?", "No. A probe with gel slides over your skin, and it uses sound waves, not radiation. Ask the center how to prepare.", None),
  ("Will I need a biopsy?", "Most people do not. It is considered when there is blood or a lot of protein in the urine, or when kidney function falls and the cause is not clear, and the result could change your treatment.", r(H, "/handouts/kidney-biopsy-guide", "Kidney biopsy guide", "")),
  ("How can I lower the cost of tests?", "Ask which tests are needed now and which can wait. A PhilHealth YAKAP clinic can cover some of them on a doctor's request, including creatinine and urinalysis. The urine albumin test was not on the list when we last checked, so ask where it costs least.", None),
  ("What if I do not understand the answer?", "Say so, and ask to hear it again in simpler words. Then say the plan back in your own words: “So I will take this one in the morning and repeat the blood test in two weeks. Is that right?”", None),
 ]},
"soon": {
 "steps": [
  ("Now", "You learn about the four choices, protect the veins in your arm, and start your hepatitis B vaccine if you need it."),
  ("Once you choose", "You are referred for a fistula, a peritoneal dialysis tube, or a transplant work-up. For conservative care, you and your team write a plan for symptoms and comfort."),
  ("While you wait", "You have more frequent visits and blood tests. Your medicines and food plan may change."),
  ("When it is time", "Treatment starts because of how you feel and what your tests show, with your access ready to use."),
 ],
 "qs": [
  ("Is one type of dialysis better?", "For most people, survival on hemodialysis and on peritoneal dialysis is similar, especially in the first years. The better one is the one you can do well and safely in your own life.", None),
  ("What would a normal week look like?", "On hemodialysis, most people go to a center three times a week for about 4 hours, plus travel, with days off in between. On peritoneal dialysis, you do it at home every day: 3 to 4 bag changes by hand, or a machine for 8 to 10 hours while you sleep.", None),
  ("Does dialysis hurt?", "With a fistula, the needles sting for a moment as they go in, and numbing cream can help. Peritoneal dialysis uses no needles. Some people feel cramps or tiredness, and staff can often adjust the treatment.", None),
  ("Can I change my mind later?", "Yes. Many people move from one treatment to another, and you can ask to talk about it again at any visit.", None),
  ("Is choosing no dialysis the same as giving up?", "No. Conservative care is active care. Your team treats itch, breathlessness, pain, anemia and swelling, protects the function you still have, and plans ahead with your family. Kidney failure still progresses, so ask what to expect.", None),
  ("Can I start without a fistula?", "Yes, but it usually means a catheter in a large vein, often in the neck, which carries more risk of infection. This is the main reason to prepare early.", None),
 ]},
"started": {
 "steps": [
  ("Week 1", "On hemodialysis, first sessions are shorter and gentler. A headache or nausea can happen, so tell the nurse. On peritoneal dialysis, go slowly and do each step exactly as you were taught."),
  ("Week 2", "You learn your numbers. Weigh yourself every morning while your team finds your target weight."),
  ("Week 3", "Sessions or exchanges settle into a routine. Ask what your blood results mean for your food and medicines."),
  ("Week 4", "Your team reviews how it is going. If you have a hemodialysis catheter, ask about your plan for a fistula."),
 ],
 "qs": [
  ("Will I always feel this tired?", "Many people feel better after the first weeks, as anemia, extra water and target weight are brought under control. Tell your team if tiredness lasts into the next day.", r(G, "/guides/post-dialysis-fatigue", "Tired after dialysis", "")),
  ("What if I must miss a session?", "Call your unit and ask for another slot, even in a storm. Do not wait for your next regular day. Until then, be strict with salt, fluids and high-potassium food.", None),
  ("Will I stop passing urine?", "Not always, and not right away. Any urine you still make helps clear water and waste. Protect it: avoid NSAIDs, and ask before a scan with contrast dye.", None),
  ("Can I travel or go home to the province?", "Yes, with planning. On hemodialysis, your unit can help book sessions at a center near where you will stay. On peritoneal dialysis, ask your supplier about delivering the bags there.", r(G, "/guides/travel-dialysis-ckd", "Travel with kidney disease", "")),
  ("What if my peritoneal dialysis bag looks cloudy?", "Call your unit right away, even at night, and even if you feel well. Keep the bag so it can be tested. It may be an infection in the belly, and early treatment usually clears it.", None),
  ("Is it normal to feel sad or angry?", "Yes, it is common in the first weeks. Tell your nurse or doctor, especially if you have lost interest in things or are not sleeping. If you think about harming yourself, call the National Center for Mental Health crisis line at 1553 now.", None),
 ]},
"transplant": {
 "steps": [
  ("Referral", "Your nephrologist sends you to a transplant center. This can happen before you start dialysis."),
  ("Work-up", "Tests check that surgery is safe for you. A living donor is tested separately. Without one, you ask to be listed for a deceased donor's kidney."),
  ("Approval", "For a living donor, the hospital's ethics committee reviews the case. The PhilHealth package needs approval before the surgery."),
  ("Surgery and after", "You have many visits and blood tests at first, then regular checks for as long as the kidney works."),
 ],
 "qs": [
  ("Am I too old?", "Age alone does not rule you out. Heart health, other illnesses and fitness for surgery matter more. Ask to be evaluated.", None),
  ("How much does PhilHealth pay?", "For an adult transplant, the package was about ₱865,000 to ₱1,045,000 with a living donor and ₱1,583,000 to ₱2,146,000 with a deceased donor when we last checked in December 2026. It applies at contracted hospitals. There is also a package for medicines and tests afterward.", r(H, "/handouts/kidney-transplant-philippines", "Kidney transplant in the Philippines", "")),
  ("What is life like afterward?", "Most people have no dialysis, more energy and fewer food limits. In exchange, you take medicines at the same times every day, have regular blood tests, and watch closely for infection.", None),
  ("Can the body reject the kidney?", "Yes, even years later. You may feel nothing, so blood tests matter. Call the team the same day for fever, less urine, swelling, or pain over the new kidney. Never skip or stop the medicines on your own.", None),
  ("What happens if the transplant stops working?", "You can go on dialysis, and some people can have another transplant. Your team watches the trend, so there is usually time to plan.", None),
  ("Can I have a baby after a transplant?", "Many people can, with planning. You usually wait at least a year, and some medicines, such as mycophenolate, must be changed before you try. Talk with your team first and use reliable birth control until then.", None),
 ]},
"caregiver": {
 "steps": [
  ("Today", "Put the emergency numbers and the medicine list where everyone can see them."),
  ("This week", "Ask the care team to explain the plan to you, and whom to call at night. Split the jobs with at least one other person."),
  ("This month", "Go to one visit together. Check the home for things that cause falls, and book your own checkup."),
  ("When things are calm", "Talk about what matters most to the person you care for, and who should decide if they cannot."),
 ],
 "qs": [
  ("How do I make the house safer?", "Put a night light on the way to the toilet, clear loose rugs and wires, and place a sturdy chair or grab bar in the bath. Help them stand up in stages. Falls are more likely right after dialysis, when blood pressure can dip.", None),
  ("They refuse to eat, or refuse treatment. What do I do?", "Ask what is hard about it before you push. Nausea, pain, low mood and fear are common reasons, and many can be treated. Tell the care team the same day if they have hardly eaten for a day or want to skip dialysis.", None),
  ("Could this be depression?", "It may be if they have lost interest, sleep badly, stop eating or say they are a burden. It is common in kidney disease and it can be treated, so tell the team. If they talk about ending their life, stay with them and call 1553 now.", None),
  ("Which discounts and help can we ask for?", "Senior citizens and people with a PWD ID get 20% off medicines, with no VAT. Ask the city or municipal disability office if the person qualifies for a PWD ID. For bills, ask about the Malasakit Center, PCSO and DSWD.", r(K, "/kidney-care/map/?show=assist-local", "Assistance offices near you", "")),
  ("How do I take a real break?", "Aim for an hour a day and one half-day a week that belong to you, while someone else takes over. Ask for something exact: “Can you do the Tuesday ride?” is easier to say yes to than “I need help.”", None),
 ]},
"hospital": {
 "steps": [
  ("Day 1", "Match the new medicine list with the bottles at home. Put away anything stopped."),
  ("In the first days", "Weigh yourself each morning, check your blood pressure, and notice how much urine you pass."),
  ("Weeks 1 and 2", "You have your first blood test and visit, on the dates your doctor set. Paused medicines may be restarted, often with another blood test 1 to 2 weeks later."),
  ("By 3 months", "Your kidneys are checked again to see whether they have fully recovered."),
 ],
 "qs": [
  ("Two doctors gave me different advice. Which do I follow?", "Follow the discharge list for now. Call the hospital or your regular doctor the same day, and ask them to agree on one list. Do not mix the two on your own.", None),
  ("When do I restart a paused medicine?", "Only when your doctor says so. The timing depends on your blood pressure, whether you are eating and drinking normally, and your creatinine and potassium.", None),
  ("Why am I so weak?", "A few days in bed can weaken the legs, and illness uses up muscle. Walk a little more each day, sit up for meals, and stand up slowly. Eat small, frequent meals with the protein your plan allows.", None),
  ("What if I vomit or have diarrhea at home?", "Call your doctor the same day. Losing fluid can injure the kidneys again, and some medicines may need a pause. Go to the emergency room if you cannot keep anything down or you feel faint or confused.", None),
  ("Which papers should I keep?", "Keep the discharge summary, the medicine list, the clinical abstract and the statement of account in one folder. You may need them for PhilHealth, the Malasakit Center or insurance, and at every visit.", None),
  ("Can I go back to work or drive?", "Ask your doctor for a date. It depends on why you were admitted, how strong you are, and whether your medicines make you dizzy or sleepy.", None),
 ]},
}
