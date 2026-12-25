# -*- coding: utf-8 -*-
# Module 25 (Dec 26 2026): patients who need a different plan.
# Module 11 of the independent Hemodialysis Nursing track (Dr. Rivero, Dec 25 2026: comprehensive, international standard).
# Base sections: the difference card, pregnancy, frailty, diabetes, hepatitis B.
# m25_x.py: the pregnant session, the hours after, the ride home, three hepatitis B tests, hepatitis C and HIV, AKI recovery (two sections),
# transfer from PD, failed transplant, two plans in one patient, standards.
# m25_x2.py: worked cases and the difference round.
# Modules 9, 10, 11, 14, and 16 of the original course hold the background on diabetes, PD, pregnancy, frailty, and supportive care.


def _q(pos, stem, good, bad, objective, sources, flag=""):
    """good = (text, reason); bad = three (text, reason); pos = position of the correct option (0-3)."""
    opts = [(t, False, r) for t, r in bad]
    opts.insert(pos, (good[0], True, good[1]))
    return {"stem": stem, "options": opts, "objective": objective, "sources": sources, "flag": flag}


O1 = "Say in one sentence how a patient&rsquo;s plan differs from the usual plan, and what harm follows if it is forgotten."
O2 = "Suspect pregnancy early, and nurse a pregnant patient through longer, gentler, more frequent sessions."
O3 = "Recognize frailty at the chair, and protect the patient in the hours after the session."
O4 = "Prevent low glucose during dialysis, on the way home, and in the night that follows."
O5 = "Read hepatitis B, hepatitis C, and human immunodeficiency virus (HIV) results correctly, and apply the right precautions without excess and without shame."
O6 = "Look for kidney recovery in acute kidney injury, and protect the kidney during every session."
O7 = "Receive a patient from peritoneal dialysis or after transplant failure, and prevent the dangers of the first months."
O8 = "Combine two or more different plans in one patient, and hand them over without losing any."

MODULE = {
    "sub": "Pregnancy, frailty, diabetes, blood-borne viruses, a kidney that may wake up, a patient who comes from peritoneal dialysis, and a transplant that has failed: what changes at the chair, and why.",
    "desc": "Self-study module for hemodialysis nurses on patients who need a different plan: pregnancy, frailty, diabetes, hepatitis B and C, HIV, acute kidney injury with possible recovery, transfer from peritoneal dialysis, and return to dialysis after transplant failure, with worked cases and a question bank.",
    "keywords": "pregnancy hemodialysis nursing, frail dialysis patient, diabetes hemodialysis hypoglycemia, hepatitis B dialysis unit isolation, hepatitis C dialysis, HIV dialysis, acute kidney injury recovery outpatient dialysis, PD to HD transfer, failed kidney transplant dialysis",
    "objectives": [O1, O2, O3, O4, O5, O6, O7, O8],
    "sections": [
        {"id": "model", "nav": "The usual plan fails quietly", "tag": "Mental model", "h2": "The recipe is right. The guest is different.",
         "html": """
<p>A good cook knows her recipe by heart. She has cooked it a thousand times, and it has never failed. Then a guest arrives who cannot eat shrimp. The recipe is still right. For this guest, it is dangerous. A dialysis unit also has a recipe: three sessions, four hours, the same bath, the same lunch, the same goodbye. The picture has a limit: a guest can say, &ldquo;I am allergic.&rdquo; Many of our patients do not know that they are the exception.</p>
<p><strong>Routine is what makes a unit safe.</strong> It is also what hurts the patient for whom routine was not written. Nobody makes a wild mistake. Somebody does the normal thing, carefully and on time, to the wrong person.</p>
<div class="table-wrap"><table>
<thead><tr><th>Patient</th><th>What the usual plan would do</th></tr></thead>
<tbody>
<tr><td><strong>Pregnant woman</strong></td><td>Hold the old target weight, and starve the placenta of blood</td></tr>
<tr><td><strong>Frail patient</strong></td><td>Say goodbye at the chair, and meet him again with a broken hip</td></tr>
<tr><td><strong>Patient with diabetes</strong></td><td>Send her home with a normal glucose that is still falling</td></tr>
<tr><td><strong>Patient with hepatitis B</strong></td><td>Use the next free machine, and infect a stranger</td></tr>
<tr><td><strong>Patient with acute kidney injury (AKI)</strong></td><td>Dialyze three times a week for years a kidney that had already recovered</td></tr>
<tr><td><strong>Patient from peritoneal dialysis (PD)</strong></td><td>Weigh him with two liters in the abdomen, and call it body weight</td></tr>
<tr><td><strong>Patient with a failed transplant</strong></td><td>Wait for a high fever that his medicines will not allow</td></tr>
</tbody></table></div>
<p><strong>One sentence for each patient.</strong> For everyone who is different, the whole team should be able to finish this sentence: <em>&ldquo;Her plan is different because &hellip;, so we always &hellip;, and we never &hellip;&rdquo;</em> If two nurses finish it in two ways, the unit has no plan yet. This module teaches you to write that sentence and to keep it alive from shift to shift.</p>
<p><strong>Different does not mean difficult, and it does not mean separate.</strong> The pregnant woman, the man with HIV, and the grandmother who walks slowly are ordinary people on an ordinary Tuesday. They need another plan. They do not need another tone of voice.</p>
<p><strong>Before every connection, ask yourself, &ldquo;Is there anything about this person for which our routine is wrong?&rdquo;</strong></p>
"""},
        {"id": "pregnancy", "nav": "Pregnancy: suspect it", "tag": "Pathophysiology", "h2": "Two patients in one chair, and one of them has no chart",
         "html": """
<p>Think of a jeepney with one passenger who pays for two. The driver sees one person, but he must carry two. The second passenger is silent. When the road is rough, he feels it first. The picture has a limit: the baby is not a passenger beside the mother. It lives on her blood, and it has no other road.</p>
<p><strong>Why we find it late.</strong> Many women on dialysis have irregular periods or none, so a missed period is not noticed. Nausea is blamed on uremia. A growing weight is blamed on fluid. The patient herself may have been told, wrongly, that pregnancy is impossible. So weeks are lost, and with them the chance to change the dialysis early and to stop medicines that harm the baby.</p>
<p><strong>Think of pregnancy in a woman of reproductive age when you see:</strong></p>
<ul>
<li>New nausea, breast tenderness, or tiredness without another reason</li>
<li>A slow rise of the weight after each session, although the lungs are clear and the ankles are dry</li>
<li>Hemoglobin that falls, although nothing else has changed</li>
<li>Lower blood pressure than usual in the first months</li>
</ul>
<p>Ask in private, never across the aisle: &ldquo;When was your last period? Could you be pregnant?&rdquo; Then tell the physician the same day. The blood test needs care: the pregnancy hormone is cleared by the kidneys, so it can be slightly raised in kidney failure without a pregnancy, and a urine test may be impossible. An ultrasound settles the question and gives the date.</p>
<p><strong>Why more dialysis helps.</strong> Urea crosses the placenta. High urea in the mother means high urea in the baby, whose own kidneys then make more urine, and the extra fluid stretches the womb. Longer and more frequent sessions keep the baby&rsquo;s surroundings cleaner, and they allow fluid to leave slowly.</p>
<p><strong>What the evidence says.</strong> Twenty-two pregnancies in Toronto with intensive dialysis were compared with 70 in a registry in the United States. A live birth followed in 86.4% and 61.4%. Among all women, live births were 48% with 20 hours a week or less and 85% with more than 36 hours, and pregnancies lasted longer.[[hladunewich2014]] A review of 681 pregnancies also found fewer early births when weekly hours were higher.[[piccoli2016]] These studies observed. They did not assign women by chance, and the countries differ in many ways. So we say that more hours are <em>associated with</em> better results. The United Kingdom guideline recommends long, frequent hemodialysis for women who are already on dialysis, with a midweek pre-dialysis urea below 12.5 mmol/L, which is a urea nitrogen of about 35 mg/dL.[[wiles2019]]</p>
<p><strong>What you never say:</strong> &ldquo;You cannot continue this pregnancy.&rdquo; The risks are high, and the decision belongs to the woman, with a nephrologist and an obstetrician who know the numbers. Your part is to open that door quickly. The larger picture, with kidney disease before dialysis and after transplant, is in <a href="nephrology-nursing-11-transplantation-special-populations.html">the module on transplantation and special populations</a>.</p>
<p><strong>Nausea in a woman of thirty is not uremia until somebody has asked the other question.</strong></p>
"""},
        {"id": "frailty", "nav": "Frailty: the thin ice", "tag": "Core skill", "h2": "Two patients are 74 years old. Only one is walking on thin ice.",
         "html": """
<p>Two boys cross a frozen pond in a film. One walks on thick ice, the other on thin ice. From the shore they look the same. Then each of them puts down a heavy bag. One hears nothing. The other falls through. Frailty is thin ice: the person manages, until something small is added. The picture has a limit: ice melts only in one direction, while strength can partly return.</p>
<p><strong>Age is not the same thing.</strong> In a study of 146 patients in one center in Baltimore, half of those aged 65 or older were frail. But so were 35% of the <em>younger</em> ones. After three years, 40% of the frail patients had died, compared with 16% of those who were not frail.[[mcadams2013]] The study was small, and frailty came together with other illnesses, so it marks the risk more than it explains it.</p>
<p><strong>See it before the chair.</strong> The best frailty test in your unit is the distance from the door to the scale:</p>
<div class="table-wrap"><table>
<thead><tr><th>What you see</th><th>What it may tell you</th></tr></thead>
<tbody>
<tr><td><strong>He pushes himself up with both arms</strong></td><td>The thighs are weak. Falls are near.</td></tr>
<tr><td><strong>He holds the wall, then the chair, then your arm</strong></td><td>Balance is failing, and he has a system to hide it.</td></tr>
<tr><td><strong>He stops talking while he walks</strong></td><td>Walking now needs all his attention.</td></tr>
<tr><td><strong>His belt has a new hole</strong></td><td>He is losing flesh. Check food and target weight.</td></tr>
<tr><td><strong>His daughter answers for him</strong></td><td>Hearing, memory, or mood. Each needs a different kind of help.</td></tr>
</tbody></table></div>
<p><strong>What changes in the plan:</strong></p>
<ul>
<li><strong>The session.</strong> A lower fluid removal rate, and more time when the physician agrees. Thin ice does not forgive a fast drop in blood pressure.</li>
<li><strong>The target weight.</strong> Review it early when flesh is lost. The old number now contains water.</li>
<li><strong>The medicines.</strong> Ask for a review when new sleeping, pain, or blood pressure tablets appear.</li>
<li><strong>The skin.</strong> Four hours on one heel can start a wound. Raise the heels, and help him to move.</li>
<li><strong>The words.</strong> One instruction at a time, written large, with the companion present.</li>
<li><strong>The strength.</strong> Ask for physical therapy, and for the dietitian. Rest alone makes the ice thinner.</li>
</ul>
<p><strong>The question that nobody asks.</strong> Among 3,702 nursing home residents in the United States who started dialysis, 58% had died after one year, and only 13% had kept the function that they had before the start.[[kurella2009]] These were very ill people in institutions, so the numbers do not describe your walking patient. But they do teach us that dialysis can clean the blood and still not return the life. So ask, &ldquo;What is most important to you now?&rdquo; and carry the answer to the team. How this conversation continues is in <a href="nephrology-nursing-16-supportive-palliative-kidney-care.html">the module on supportive and palliative care</a>.</p>
<p>Screening tools, home safety, and fall prevention are taught step by step in <a href="nephrology-nursing-14-living-well-hemodialysis.html">Living Well on Hemodialysis</a>.</p>
<p><strong>Do not ask how old the patient is. Ask how heavy a bag the patient can still carry.</strong></p>
"""},
        {"id": "diabetes", "nav": "Diabetes: the long tail", "tag": "Pathophysiology", "h2": "The insulin has not gone home yet",
         "html": """
<p>When a party is over, most guests leave. But without a door, they stay, and they keep eating. The kidney is one of the main doors through which insulin leaves the body. In kidney failure that door is almost closed. The insulin that she injected in the morning is still working in the evening. The picture has a limit: some insulin also leaves through the liver, and every kind of insulin has its own length of stay.</p>
<p>At the same time the kidney has stopped another job. A healthy kidney makes some glucose when we do not eat. So the patient has more brake and less engine. Add a missed lunch, a session, and a long ride home.</p>
<p><strong>What dialysis itself does.</strong> Seventeen patients with type 2 diabetes wore a glucose sensor for 48 hours. On the dialysis day the average glucose was 9.8 mmol/L, about 176 mg/dL. On the day without dialysis it was 12.6 mmol/L, about 227 mg/dL, although they ate a similar amount. In 14 of the 17, the lowest value came within 24 hours of dialysis. Four had low glucose <em>without any symptoms</em>.[[cgm2009]] The study was small. The lesson is large: the low point often comes when you are no longer there.</p>
<p><strong>Why nobody feels it.</strong> After many years of diabetes, the warning nerves are damaged, and beta-blockers hide the fast pulse. Trembling and hunger may never come. The first sign can be silence, a strange answer, or sleep. It looks like tiredness after dialysis.</p>
<p><strong>The number that lies.</strong> The three-month sugar test, hemoglobin A1c (HbA1c), measures sugar that has stuck to red cells. Under dialysis red cells live shorter lives, and anemia medicine sends out many young ones that had no time to collect sugar. So the test reads too low. In a study of 538 hemodialysis patients with diabetes, HbA1c was lower than their true glucose suggested, and lower still with more erythropoietin.[[inaba2007]] A second study found the same.[[peacock2008]] An HbA1c of 6.2% may hide high glucose. It may also hide dangerous lows. So bring the patient&rsquo;s own readings to the round, and write recent transfusions beside the test.</p>
<div class="table-wrap"><table>
<thead><tr><th>Different at the chair</th><th>Because</th></tr></thead>
<tbody>
<tr><td><strong>Ask about the last meal <em>and</em> the last insulin,</strong> with the hour</td><td>Insulin without food is the commonest road to a low glucose.</td></tr>
<tr><td><strong>Check glucose with any strange behavior,</strong> also when she says she is only tired</td><td>Symptoms may be missing.</td></tr>
<tr><td><strong>Treat a low glucose by protocol,</strong> with fast sugar that suits a dialysis patient</td><td>Juice brings potassium and fluid. Glucose tablets or gel, or sugar in a little water, do not bring potassium.</td></tr>
<tr><td><strong>Look at both feet every month,</strong> with shoes and socks off</td><td>She cannot feel the nail in her shoe, and she may not see it.</td></tr>
<tr><td><strong>Report very high glucose with thirst</strong></td><td>High glucose pulls water and potassium out of the cells. She drinks, and she gains weight.</td></tr>
</tbody></table></div>
<p>Never give sugar by mouth to someone who cannot swallow safely. The full table for glucose at the chair is in <a href="nephrology-nursing-09-hd-session-complication-response.html">the module on the hemodialysis session</a>.</p>
<p><strong>A normal glucose at the end of the session is not a discharge ticket. Ask in which direction it is moving.</strong></p>
"""},
        {"id": "hepatitis-b", "nav": "Hepatitis B: a room of its own", "tag": "Must not miss", "h2": "A drop that you cannot see, on a surface that looks clean",
         "html": """
<p>Glitter from a Christmas card is found in February, on a chair that has been wiped ten times. Hepatitis B virus (HBV) behaves like glitter. It lives on dry surfaces for at least a week, and a drop too small to see can carry enough of it to infect. The picture has a limit: glitter shines, and the virus does not.</p>
<p><strong>This is why hepatitis B is different from the other viruses.</strong> The others also travel in blood, but there is far less virus in a drop, and it survives less well outside the body. For hepatitis B, careful hands alone were not enough. In the history of dialysis, outbreaks fell when units separated patients, machines, and staff, and later added the vaccine. The recommendations of the Centers for Disease Control and Prevention (CDC) in the United States still rest on this experience.[[cdc2001]]</p>
<div class="table-wrap"><table>
<thead><tr><th>For a patient with hepatitis B surface antigen (HBsAg)</th><th>What it means today, on your shift</th></tr></thead>
<tbody>
<tr><td><strong>A separate room</strong></td><td>If the building has none, the station farthest from the susceptible patients, by unit policy</td></tr>
<tr><td><strong>A dedicated machine</strong></td><td>Not &ldquo;cleaned well and used once.&rdquo; Dedicated. The Philippine licensing rules also require it.[[doh2012]]</td></tr>
<tr><td><strong>Dedicated supplies</strong></td><td>Clamps, cuff, stethoscope, tourniquet, tape, and medicines do not leave the room.</td></tr>
<tr><td><strong>No dialyzer reuse</strong></td><td>The dialyzer is discarded after each session.</td></tr>
<tr><td><strong>A nurse who does not care for susceptible patients on the same shift</strong></td><td>If you must share, share with patients who are <em>immune</em>. Never with those who are unprotected.</td></tr>
<tr><td><strong>Separate protective clothing</strong></td><td>Gown and gloves stay in the room. The pen in your pocket also travels.</td></tr>
</tbody></table></div>
<p><strong>The assignment sheet is an infection control tool.</strong> When a colleague calls in sick, the charge nurse must fill the gap in five minutes. This is the moment when one nurse receives the room with hepatitis B and, across the hall, a new patient who is not vaccinated. Nobody chose this. The sheet did. So the list of susceptible patients belongs beside the assignment sheet, and not in a folder.</p>
<p><strong>The other half is the vaccine.</strong> A patient who is immune cannot be infected by our mistake. In a large report from dialysis clinics in the United States, about half to two thirds of patients were protected after the first series, depending on the vaccine, and further doses helped more of them.[[manley2023]] So we test after the series, we repeat it when needed, and we do not assume. Doses, schedule, and yearly checks are in <a href="nephrology-nursing-07-hd-vascular-access-infection-prevention.html">the module on vascular access and infection prevention</a>.</p>
<p><strong>And the person.</strong> A room of its own can feel like a punishment. Explain it: &ldquo;This room protects others from a virus that lives on surfaces. You did nothing wrong, and you receive the same care.&rdquo; Then enter the room as often as you pass the other chairs. A patient behind a door is seen less, and his alarm is heard later.</p>
<p><strong>The most dangerous hour for hepatitis B is not the day it arrives. It is the day the unit is short of one nurse.</strong></p>
"""},
    ],
    "case": {
        "title": "the lady who was only tired",
        "html": """
<p><em>This case is invented for teaching. The values are illustrative and are not targets.</em></p>
<p>Mrs. Leonora Santos, 71, has had diabetes for 24 years. She lives alone and comes by tricycle. Today she arrived late and said that she would eat later. She had injected her usual insulin at 6 in the morning. At the start of the session her glucose was 148 mg/dL. The last hour was quiet, and 2.6 liters were removed. At disconnection her blood pressure is 118/64 sitting, and her glucose is 96 mg/dL. &ldquo;Normal,&rdquo; says a colleague. She closes her eyes. &ldquo;I am only tired,&rdquo; she says. The tricycle is waiting, and the next patient is already on the scale. Her lunch box is still full.</p>
""",
        "acte": {
            "Assess": "Two different plans meet in one woman: diabetes and probable frailty. Glucose is normal, but it has fallen from 148 to 96, the morning insulin is still working, and she has not eaten. She has reached the hours in which the low point often comes, and she may feel nothing. Closed eyes are not proof of tiredness. Repeat the glucose now, and ask a question that needs a clear answer. Then take the blood pressure standing, because fluid removal, age, and diabetic nerves can all make it fall. Ask who is at home. Ask how long she needs to recover after a session, and whether she has fallen this month.",
            "Communicate": "&ldquo;Doctor, Mrs. Santos took her usual insulin at six and has eaten nothing. Glucose went from 148 to 96 during the session, and she is drowsy. I am repeating it now and keeping her here. She lives alone and goes home by tricycle. May she eat now, when shall I check again, and may we review the insulin dose for dialysis days?&rdquo;",
            "Teach": "When she is fully awake: &ldquo;Your insulin stays longer because your kidneys no longer clear it. On dialysis days the sugar can fall after you leave, and you may not feel it. Please eat before you come, or tell us that you did not. Keep sugar in your bag. Check your sugar at supper and at bedtime. If you cannot eat, call before you inject.&rdquo; She repeats it in her own words, and her niece hears it by phone.",
            "Escalate": "If she cannot answer clearly or cannot swallow safely, give nothing by mouth. Treat it as severe low glucose under the protocol, with glucose into a vein, and call the physician at once. Look for another cause as well, such as a stroke, if she does not wake up fully. If the standing pressure falls or she sways, she does not leave until it is safe.",
        },
        "task": "Write her difference sentence in three parts: because, always, never. Then decide who must read it before Thursday, and where it will stand so that a reliever nurse finds it.",
    },
    "quiz": [
        _q(2, "What makes a &ldquo;different plan&rdquo; safe in a unit with several shifts?",
           ("One sentence that every nurse can finish in the same way", "It says why the plan differs, what we always do, and what we never do."),
           [("One experienced nurse who always takes care of this patient", "She will be absent one day."),
            ("A longer chart, so that every detail can be found when needed", "Nobody reads a long chart at connection time."),
            ("A quiet reminder to the family to tell us at each visit", "Families help, but the duty belongs to the unit.")],
           O1, []),
        _q(0, "A 32-year-old woman on dialysis has nausea for three weeks. Her weight after sessions is rising, and her lungs are clear. What do you do?",
           ("Ask her in private whether she could be pregnant, and tell the physician today", "Pregnancy is often found late on dialysis, because its signs look like uremia and fluid."),
           [("Ask for a lower target weight, because her weight goes up after every session", "Without signs of fluid, this may lower blood flow to a baby."),
            ("Ask for a higher dialysis dose, since nausea usually means that urea is too high", "It may be so, but the other question comes first."),
            ("Wait for her next period, and ask her again if it does not come this month", "Many women on dialysis have no regular periods.")],
           O2, []),
        _q(3, "How should the results of the Toronto comparison be described to a family?",
           ("More dialysis hours were associated with more live births", "The groups were observed, not assigned by chance, and came from two countries."),
           [("More dialysis hours guarantee a healthy baby in most women", "No study can promise this."),
            ("Twenty hours a week are enough when the food is good", "Live births were fewer with 20 hours or less."),
            ("The number of hours has no relation to the outcome", "A clear relation was seen.")],
           O2, ["hladunewich2014"]),
        _q(1, "In the Baltimore study, how common was frailty in hemodialysis patients younger than 65?",
           ("About one in three", "It was 35%. Half of the older patients were frail."),
           [("It was not found in any of the younger patients", "It was found often."),
            ("About one in fifty, and only in those with cancer", "It was far more common."),
            ("Exactly as common as in the healthy population", "It is much more common on dialysis.")],
           O3, ["mcadams2013"]),
        _q(2, "In the study with glucose sensors, when did most patients reach their lowest glucose?",
           ("Within 24 hours of dialysis", "This was so in 14 of 17 patients, and some had no symptoms."),
           [("In the first ten minutes of each session", "The low point usually came later."),
            ("Two days after dialysis, before the next session", "Glucose was higher on the day without dialysis."),
            ("Only after a very large meal with rice", "A meal raises glucose.")],
           O4, ["cgm2009"]),
        _q(0, "HbA1c is 6.1% in a patient who takes anemia medicine. Her home readings are often above 250 mg/dL. What explains this?",
           ("Her red cells are young and live short lives", "They had less time to collect sugar, so the test reads too low."),
           [("Her home meter must be broken, because HbA1c is the reference test", "On dialysis, the HbA1c is the weaker witness."),
            ("Dialysis removes the sugar that is attached to hemoglobin in red cells", "Dialysis does not remove it from the cells."),
            ("Her glucose is well controlled, and the readings can be ignored", "The readings show high glucose.")],
           O4, ["inaba2007"]),
        _q(3, "The nurse for the hepatitis B room must take a second patient. Whom may she take?",
           ("A patient with proven immunity", "An immune patient cannot be infected if a mistake happens."),
           [("The new patient whose results are still pending", "This patient may be fully unprotected."),
            ("A patient who refused the vaccine last year", "This patient is susceptible."),
            ("Anyone, if she washes her hands and changes gloves", "For hepatitis B, separation of staff is added to hand hygiene.")],
           O5, ["cdc2001"]),
        _q(1, "Why does hepatitis B need a dedicated machine, while hepatitis C does not?",
           ("There is far more virus in a drop, and it survives longer on surfaces", "So clean hands alone did not stop its spread."),
           [("Hepatitis B passes through the dialyzer membrane, and hepatitis C is held back", "This is not the reason. Surfaces, hands, and shared items carry the virus."),
            ("Hepatitis C cannot be passed on in a dialysis unit, so no rule is needed", "It is passed on when infection control is poor."),
            ("Hepatitis B has no vaccine, so machines are the only protection that we have", "There is a vaccine, and it is half of the protection.")],
           O5, ["cdc2001"]),
        _q(2, "Which sentence to a patient in the hepatitis B room is best?",
           ("&ldquo;This room protects others. You did nothing wrong.&rdquo;", "It gives the reason and removes the blame."),
           [("&ldquo;You must stay here because you are dangerous to the other patients.&rdquo;", "It is hurtful, and it explains nothing."),
            ("&ldquo;Please do not tell the others why you are in this room, it would scare them.&rdquo;", "It adds shame."),
            ("&ldquo;It is only a formality, so you do not need to worry about the reason.&rdquo;", "It is not a formality, and the patient deserves the truth.")],
           O5, []),
    ],
    "reflect": "Think of a time when somebody in your unit did the normal thing, correctly, to a patient for whom it was wrong. Where could the difference have been written so that it would have been seen in time?",
    "practice": {
        "intro": "With a preceptor, in your own unit, using its protocols and forms:",
        "items": [
            "Writes the difference sentence for three real patients, and compares it with the sentence of a colleague.",
            "Takes a private history that includes the possibility of pregnancy, with respectful words.",
            "Observes five patients on the way from the door to the scale, and reports what has changed since last month.",
            "Takes sitting and standing blood pressure after a session, and decides with the preceptor who may leave.",
            "Asks two patients how long they need to recover after dialysis, and records the answer.",
            "Reads the hepatitis B results of five patients, and sorts them into infected, immune, and susceptible.",
            "Checks one assignment sheet for unsafe pairs of patients.",
            "Weighs a patient who has come from peritoneal dialysis, and states whether the abdomen was empty.",
        ],
    },
    "readings": [
        ["pregnancy-on-dialysis.html", "Pregnancy on dialysis in patient language, with the questions that women ask."],
        ["transplant-allograft-failure.html", "When a transplanted kidney fails, and what comes next."],
        ["aki-does-not-end-at-discharge.html", "Why follow-up after acute kidney injury matters."],
    ],
    "calcs": ["calc-frailty-assessment.html", "calc-post-aki-followup.html"],
    "external": [
        ("Clinical practice guideline on pregnancy and renal disease, United Kingdom, 2019", "https://doi.org/10.1186/s12882-019-1560-2"),
        ("CDC recommendations for preventing transmission of infections among chronic hemodialysis patients, 2001", "https://www.cdc.gov/mmwr/preview/mmwrhtml/rr5005a1.htm"),
        ("Kidney Disease: Improving Global Outcomes (KDIGO) Controversies Conference on the failing kidney transplant, 2023", "https://doi.org/10.1016/j.kint.2023.05.010"),
    ],
    "terms": [
        ("Frailty", "A state of low reserve, in which a small stress causes a large loss of health or independence."),
        ("Susceptible", "Not infected and not immune, so able to catch the infection."),
        ("Immune", "Protected by vaccination or by a past infection."),
        ("Hepatitis B surface antigen", "A part of the hepatitis B virus in the blood. It shows that the person is infected and can infect others."),
        ("Residual kidney function", "The work that the patient&rsquo;s own kidneys still do after dialysis has started."),
        ("Placenta", "The organ in the womb that carries oxygen and food from the mother&rsquo;s blood to the baby."),
        ("Hemoglobin A1c", "The share of hemoglobin that carries sugar. It reads too low in many dialysis patients."),
        ("Immunosuppression", "Medicines that hold back the immune system, so that a transplant is not rejected."),
    ],
    "image": {"file": "renal-nursing-25-patients-who-need-a-different-plan",
              "alt": "A dialysis nurse reads a small card at the chair of a pregnant woman, while an older man with a cane waits beside the scale.",
              "purpose": "Show that the same unit cares for people who need different plans.",
              "scene": "", "focal": "", "setting": "", "details": "", "exclusions": "", "archetype": "", "reviewer": ""},
    "flags": [
        "New module, not yet signed off. All cases, names, and patient values are invented and illustrative.",
        "No drug doses, dialysis hours, or fluid removal rates are prescribed. Hours and urea figures are quoted from the cited study and guideline.",
        "The pregnancy studies are observational and small. Obstetric nephrology review is recommended for the pregnancy sections.",
        "CDC recommendations of 2001 are the source for hepatitis B separation. Local licensing rules and unit policy apply where they are stricter.",
        "Statements on slightly raised pregnancy hormone in kidney failure and on insulin clearance are standard teaching without a separate citation.",
    ],
    "crosswalk": {
        "ph": "Philippine dialysis nurse training: special populations, infection control, blood-borne viruses, diabetes, and patient safety",
        "anna": "Hemodialysis: special populations, infection control, acute kidney injury, and transitions between treatments",
        "edtna": "Care of patients with special needs, infection prevention, and change of treatment modality",
        "nncc": "Hemodialysis: special populations, infection control, acute kidney injury, and transitions of care",
    },
}
