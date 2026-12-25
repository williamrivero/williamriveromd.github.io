# -*- coding: utf-8 -*-
# Module 22 (Dec 26 2026): medicines and transfusion at the chair.
# Module 8 of the independent Hemodialysis Nursing track (Dr. Rivero, Dec 25 2026: comprehensive, international standard).
# Base sections: what dialysis removes, timing, antibiotics, intravenous iron, medicines that build up.
# m22_x.py: reaction readiness, stimulating agents, transfusion (decision, identity, on dialysis, reaction), high-alert, errors, reconciliation, standards.
# m22_x2.py: worked cases and the medicine round.
# Builds on Module 3 (anemia treatment basics) and Module 20 (heparin). No doses or rates: per order and protocol.


def _q(pos, stem, good, bad, objective, sources, flag=""):
    """good = (text, reason); bad = three (text, reason); pos = position of the correct option (0-3)."""
    opts = [(t, False, r) for t, r in bad]
    opts.insert(pos, (good[0], True, good[1]))
    return {"stem": stem, "options": opts, "objective": objective, "sources": sources, "flag": flag}


O1 = "Predict which medicines dialysis removes, and explain what this means for the time of a dose."
O2 = "Give antibiotics at the right moment of the session, with cultures, allergy, and purpose checked."
O3 = "Give intravenous iron with the right checks, and recognize and respond to a reaction."
O4 = "Give stimulating agents safely, and read hemoglobin as a trend and not as a single number."
O5 = "Explain when a red-cell transfusion is worth its cost, above all in a patient who hopes for a transplant."
O6 = "Transfuse during dialysis: identity, volume, observation, and the first minutes of a reaction."
O7 = "Recognize medicines that build up when the kidneys fail, and give high-alert medicines with an independent double check."
O8 = "Reconcile the medicine list after a hospital stay, and close every question that it raises."

MODULE = {
    "sub": "How to give the right medicine at the right hour of the session, transfuse safely at the chair, and catch the list that changed in the hospital.",
    "desc": "Self-study module for hemodialysis nurses on medicines and blood at the chair: dialyzable medicines, antibiotic timing, intravenous iron and reaction readiness, erythropoiesis-stimulating agents, red-cell transfusion during dialysis, high-alert medicines, medicines that build up in kidney failure, and medication reconciliation, with worked cases and a question bank.",
    "keywords": "medicines removed by hemodialysis, antibiotic timing dialysis nurse, vancomycin last hour dialysis, intravenous iron reaction nurse, ESA safety hemodialysis, blood transfusion during dialysis, transfusion reaction dialysis, high-alert medicines dialysis, medication reconciliation hemodialysis, gabapentin toxicity dialysis",
    "objectives": [O1, O2, O3, O4, O5, O6, O7, O8],
    "sections": [
        {"id": "model", "nav": "What dialysis removes", "tag": "Mental model", "h2": "The dialyzer cannot tell a poison from a medicine",
         "html": """
<p>Think of a fishing net pulled through a pond. The net does not choose. It takes whatever is small enough, loose in the water, and close to it. Fish that hide in the mud stay. Fish that hold on to a rock stay. The dialyzer is that net. Urea and an antibiotic look the same to it. The picture has a limit: a net keeps what it catches, while a dialyzer lets small things pass <em>out</em> through its pores and keeps the cells and large proteins in.</p>
<p>Four questions tell you whether a medicine will be caught.</p>
<div class="table-wrap"><table>
<thead><tr><th>Question</th><th>Why it matters</th></tr></thead>
<tbody>
<tr><td><strong>How big is it?</strong></td><td>Small molecules cross any membrane. Vancomycin is middle-sized: an older low-flux membrane removed little, and a high-flux membrane removes much more.</td></tr>
<tr><td><strong>How much is stuck to protein?</strong></td><td>Albumin does not cross the membrane. A medicine that rides on albumin, such as warfarin, stays with it.</td></tr>
<tr><td><strong>Where does it live?</strong></td><td>Dialysis cleans the blood. A medicine that has moved into fat or muscle is mostly somewhere else, so little is removed even if the blood level falls. Digoxin is the classic example.</td></tr>
<tr><td><strong>How hard are we washing?</strong></td><td>Membrane, blood flow, dialysate flow, and hours. A longer session or hemodiafiltration removes more.</td></tr>
</tbody></table></div>
<p><strong>See it in one medicine.</strong> Cefazolin leaves the body mainly through the kidneys. In ten patients on short daily hemodialysis, its half-life was about 28 hours between sessions and only 2.3 hours during dialysis. A session removed a median of 41% of it.[[cefa2019]] Half-life is the time needed for the level to fall by half. Now do the arithmetic. If a half-life of 2.3 hours held for a four-hour session, about 70% would be gone. This is why it is given <em>after</em> dialysis. And with a half-life of 28 hours, about one third is still there 44 hours later. This is why one dose can last until the next session, when a patient with healthy kidneys would need several doses a day.</p>
<p><strong>The kidneys&rsquo; failure is the reason the dose can wait. The dialyzer is the reason it must.</strong></p>
<p><strong>The rebound.</strong> After the pump stops, some medicines move back from the tissues into the blood. A level drawn from the line in the last minute may look lower than the level half an hour later. If a drug level is ordered, ask <em>when</em> it must be drawn. Most units draw before the session, from the first blood, before saline or heparin has touched the sample.</p>
<p><strong>A prediction is not an answer.</strong> Two large studies asked whether beta-blockers that dialysis removes protect patients less. In Canada, among older patients, starting the easily removed group was associated with more deaths within 180 days than starting the others (relative risk 1.4).[[bbweir2015]] In Taiwan, among more than 36,000 patients, the removed group was associated with <em>fewer</em> deaths over two years (hazard ratio 0.82).[[bbwu2020]] The two studies did not even agree on where bisoprolol belongs. Both were observational, and the patients who received each medicine differed. So removal is real, but its effect on survival is not settled. Do not tell a patient that his beta-blocker is the wrong one. Ask the physician when he should take it.</p>
<p><strong>Learn the four questions, then look the medicine up. Do not guess at the chair.</strong></p>
"""},
        {"id": "timing", "nav": "Before, during, after", "tag": "Medication safety", "h2": "Every medicine on a dialysis day needs a clock, not only a dose",
         "html": """
<p>A baker who paints a wall and then opens the windows to a rainstorm has wasted the paint. The paint was good. The hour was wrong. A medicine given just before four hours of washing is the same. The picture has a limit, because rain ruins all paint, while dialysis washes away some medicines and leaves others alone.</p>
<div class="table-wrap"><table>
<thead><tr><th>Moment</th><th>What usually belongs here, and why</th></tr></thead>
<tbody>
<tr><td><strong>Before</strong></td><td>What the session needs: numbing cream, the anticoagulant plan, sometimes a medicine for blood pressure that falls. Morning blood pressure tablets are taken or held <em>by order</em>, one patient at a time.</td></tr>
<tr><td><strong>During</strong></td><td>What the membrane does not remove and the circuit makes convenient: intravenous iron, a stimulating agent, blood if ordered.</td></tr>
<tr><td><strong>Last hour</strong></td><td>Medicines for which the prescriber has allowed for the loss. Vancomycin is the best-studied example.</td></tr>
<tr><td><strong>After</strong></td><td>What dialysis removes: many penicillins and cephalosporins, aminoglycosides, gabapentin, water-soluble vitamins.</td></tr>
<tr><td><strong>With food, any day</strong></td><td>Phosphate binders. They work on the meal, not on the session. No meal, no binder, unless the order says otherwise.</td></tr>
</tbody></table></div>
<p>These are patterns. The order, the pharmacist, and the product label decide.</p>
<p><strong>&ldquo;Give after dialysis&rdquo; is a promise that someone must keep.</strong> The needles are out. The bus is waiting. The next patient is standing at the scale. This is the minute when the antibiotic is forgotten, or handed over in a paper bag. A study of 1,909 incident reports from two Japanese dialysis facilities found that about 70% of the errors happened just before or just after the treatment. Omission, a step simply left out, was among the most frequent types, and the nurses&rsquo; share of incidents was mostly about medicines and documents.[[gu2014]] So prepare the after-dialysis dose list <em>before</em> the last hour begins. Read it aloud to a colleague before you take the needles out.</p>
<p><strong>The dose on the home shelf.</strong> Many patients take a once-daily medicine at breakfast and come to the morning shift at eight. If dialysis removes that medicine, they are unprotected until the next day. The fix costs nothing: move the dose to the evening, or to after the session. The change must be ordered, written, and explained to the family.</p>
<p><strong>The blood pressure tablet.</strong> There is no rule that fits everyone. A patient who crashes in the third hour may need to hold it. A patient who arrives at 200/100 may need to take it. Both of them may have been told by a neighbor to &ldquo;skip all medicines on dialysis day.&rdquo; Ask what was actually swallowed this morning, and write it beside the blood pressure. Module 5 of this track explains fluid and pressure in full.</p>
<p><strong>Ask of every medicine: before, during, last hour, after, or any time? If you cannot answer, the order is not finished.</strong></p>
"""},
        {"id": "antibiotics", "nav": "Antibiotics", "tag": "Medication safety", "h2": "Antibiotics: culture first, dose on time, and a reason that is written down",
         "html": """
<p>A guard dog that barks at every visitor is soon ignored. One that sleeps through a burglar is useless. An antibiotic program needs a dog that wakes for the right noise. The picture has a limit: a dog can be trained again, but resistant bacteria do not forget.</p>
<p><strong>How often is it the wrong noise?</strong> In two outpatient dialysis units, reviewers studied 926 antibiotic doses. About three in ten (276 doses) were judged inappropriate. In about half of those, the patient did not meet the criteria for an infection at all.[[snyder2013]] Nobody was careless. A chill, a red spot, and a busy morning were enough.</p>
<p><strong>Five steps before the first dose.</strong></p>
<ol>
<li><strong>See the patient.</strong> Temperature, pulse, blood pressure, access, exit site, lungs, feet. Low blood pressure or confusion makes it an emergency. Module 9 of this track covers sepsis.</li>
<li><strong>Culture.</strong> If blood cultures are ordered, take them before the first dose. One dose can hide the organism. But if the patient is very ill, never let a difficult culture delay the dose.</li>
<li><strong>Allergy.</strong> Ask what happened, when, and how it was treated. &ldquo;Allergic&rdquo; may mean a swollen throat, or it may mean loose stools. Write the reaction, not only the word.</li>
<li><strong>Purpose and stop.</strong> What is being treated, and when will someone review it? Write both.</li>
<li><strong>Clock.</strong> Is this medicine removed by dialysis? When will it be given, and who will give the next dose?</li>
</ol>
<p><strong>Vancomycin in the last hour.</strong> It is slow to infuse. Waiting for the end of dialysis keeps the patient in the chair, or adds another needle. So many units infuse it during the last hour. What does the membrane take?</p>
<div class="table-wrap"><table>
<thead><tr><th>Study</th><th>What was found</th></tr></thead>
<tbody>
<tr><td>Seven patients, each studied both ways</td><td>Dialysis removed about 35% of a last-hour dose. The range was 18% to 56%. With a larger ordered dose, blood levels were similar to a dose after dialysis.[[nyman2018]]</td></tr>
<tr><td>Twenty treated patients</td><td>Exposure was about 25% lower than with a dose after dialysis. The ordered dose was raised to allow for this.[[ghouti2017]]</td></tr>
</tbody></table></div>
<p>Look at the range: 18% to 56%. Two patients in the same row can lose very different amounts. So the last hour is safe only when three things are true: <strong>the prescriber knows that it will be given on dialysis, the dose was chosen for it, and levels are checked.</strong> Moving an after-dialysis dose into the last hour to save time is not a small favor. It is a lower dose that nobody ordered.</p>
<p><strong>The red face.</strong> Vancomycin given too fast can release histamine. The face, neck, and chest become red and itchy, and the blood pressure may fall. This is an infusion reaction, not usually a true allergy. Stop the infusion, assess, and call. Many patients can receive it again more slowly, by order. But do not decide alone at the chair that it is &ldquo;only&rdquo; an infusion reaction. Wheeze, swelling, or shock is treated as anaphylaxis.</p>
<p><strong>The missed session is a missed dose.</strong> When an antibiotic is given only at dialysis, a patient who stays home has no treatment for four or five days, and the fever may be gone just long enough to deceive everyone. Call the patient <em>and</em> the physician on the same day.</p>
<p><strong>Culture, clock, purpose, stop date. If one is missing, the antibiotic is only half ordered.</strong></p>
"""},
        {"id": "iv-iron", "nav": "Intravenous iron", "tag": "Medication safety", "h2": "Intravenous iron: a common medicine that deserves an uncommon pause",
         "html": """
<p>Farmers know that water given at the root makes the rice grow, and that water given during a rat infestation also feeds the rats. Iron is like this. Red cells need it. So do many bacteria. The picture has a limit: a farmer can see the rats, and you must look for the infection. Module 3 explains why iron comes first in anemia. Here is what must happen at the chair.</p>
<p><strong>Four checks before the vial is opened.</strong></p>
<div class="table-wrap"><table>
<thead><tr><th>Check</th><th>What makes you stop and call</th></tr></thead>
<tbody>
<tr><td><strong>Infection</strong></td><td>Fever, chills, a red exit site, pus, an antibiotic that started this week. The Kidney Disease: Improving Global Outcomes (KDIGO) 2026 guideline suspends intravenous iron during an active systemic infection.[[anemia2026]]</td></tr>
<tr><td><strong>Results</strong></td><td>Ferritin shows iron in the storeroom. Transferrin saturation (TSAT) shows iron on the delivery trucks. In hemodialysis KDIGO withholds routine iron when ferritin is above 700 ng/mL or TSAT is 40% or higher.[[anemia2026]] An old result is not a result: check the date.</td></tr>
<tr><td><strong>Past reactions</strong></td><td>A reaction to any iron product, several medicine allergies, severe asthma or eczema.</td></tr>
<tr><td><strong>Readiness</strong></td><td>Emergency medicines within reach, a person who knows how to use them, and time to watch. If the shift is too thin to watch, it is too thin to give iron.</td></tr>
</tbody></table></div>
<p><strong>More iron, or less?</strong> For years units gave iron only when the stores were clearly low. A trial in the United Kingdom tested this in 2,141 people on hemodialysis. One group received iron regularly unless the results were high. The other received it only when the results were low. Death, heart attack, stroke, or hospital stay for heart failure occurred in 29.3% of the regular group and 32.3% of the other. That is 3 fewer in every 100 patients. The regular group needed less stimulating agent, and infection rates were similar.[[pivotal2019]] The treatment was not hidden from staff, although the judges of the events did not know the group.</p>
<p><strong>But the pattern of giving may matter.</strong> In a study of 117,050 American patients, large doses packed into a short period were associated with 25 more hospital stays for infection per 1,000 patient-years than smaller, regular doses. In patients with a catheter the difference was 73.[[brookhart2013]] This was not a randomized trial. Patients who receive a large course may already be sicker. Yet it points the same way as the biology, and it gives you a good question: <em>this patient has a catheter and was in the hospital last week; is today the day for a full course?</em></p>
<p><strong>Give it as the product says.</strong> Iron products are not interchangeable. The dilution, the largest single dose, and the rate differ for each one. A nurse who knows the old product by heart is the one most at risk when the pharmacy changes the brand. Read the label again whenever the box looks different.</p>
<p><strong>Fast iron is the most avoidable risk in this section. The extra minutes cost almost nothing.</strong></p>
"""},
        {"id": "build-up", "nav": "Medicines that build up", "tag": "Must not miss", "h2": "The patient who is &ldquo;just sleepy&rdquo;: medicines that build up when the kidneys fail",
         "html": """
<p>A sink with a blocked drain does not overflow at once. The tap runs at its usual speed, the water rises slowly, and the floor is wet only at the end of the day. A medicine that leaves through the kidneys behaves in the same way. The tablet is ordinary. The drain is closed. The picture has a limit: a sink overflows for everyone to see, while a confused grandmother is called tired.</p>
<p><strong>Three medicines to know by name.</strong></p>
<div class="table-wrap"><table>
<thead><tr><th>Medicine</th><th>What you may see, and what the evidence shows</th></tr></thead>
<tbody>
<tr><td><strong>Gabapentin and pregabalin</strong><br>nerve pain, itch, restless legs</td><td>Sleepiness, confusion, jerking, falls. Among 140,899 American patients on hemodialysis, the higher gabapentin doses were associated with a hazard about 50% higher for altered mental state, 55% for falls, and 38% for fractures. Even lower doses carried a higher hazard of confusion and falls.[[ishida2018]]</td></tr>
<tr><td><strong>Baclofen</strong><br>muscle spasm, sometimes hiccups</td><td>Deep sleepiness or coma, weak breathing. In 15,942 older people with kidney disease <em>not</em> on dialysis, hospital admission for brain effects within 30 days was 1.11% after a higher starting dose and 0.42% after a lower one, and the risk rose as kidney function fell.[[muanda2019]] Many kidney units avoid it in dialysis patients altogether.</td></tr>
<tr><td><strong>Cefepime</strong><br>serious infection</td><td>Confusion, reduced alertness, muscle jerks, silent seizures. In a review of 135 reported cases, 80% had kidney dysfunction, and about one in four had received a dose considered correct. Signs began at a median of 4 days.[[payne2017]]</td></tr>
</tbody></table></div>
<p>The gabapentin and baclofen studies are observational, and the cefepime review collects published cases. They cannot tell you how often harm occurs in your unit. They tell you what to think of when a patient changes.</p>
<p><strong>Others that deserve a second look.</strong> Morphine and meperidine, whose breakdown products leave through the kidneys. Insulin and some sugar tablets, because insulin lasts longer when the kidneys fail. Acyclovir. Digoxin. Magnesium or aluminum in antacids and laxatives. Pain relievers of the ibuprofen type, which raise blood pressure, bleed the stomach, and take away remaining urine.</p>
<p><strong>How to catch it.</strong></p>
<ul>
<li><strong>Notice change, not state.</strong> &ldquo;She joked with me on Monday. Today she sleeps through the alarm.&rdquo;</li>
<li><strong>Look for three signs together:</strong> new sleepiness, new jerking of the hands, new falls.</li>
<li><strong>Ask what is new since the last session.</strong> Another clinic, a dentist, an emergency visit, a neighbor&rsquo;s tablets.</li>
<li><strong>Do not stop at the medicine.</strong> Check blood glucose at once. Then think of stroke, sepsis, low oxygen, bleeding in the head after a fall, and missed dialysis.</li>
</ul>
<p><strong>The call.</strong> &ldquo;Mrs. Lim is newly drowsy, with jerking of both hands. Glucose is 118. She was given gabapentin three times a day at another clinic on Thursday. No fever, no weakness on one side. I am holding the dose until you decide. Please see her.&rdquo;</p>
<p>Do not stop long-term baclofen, gabapentin, or an opioid suddenly on your own. Sudden withdrawal has dangers too. Hold the dose that is due, call, and let the physician decide.</p>
<p><strong>In a dialysis patient, new confusion is a medicine, a glucose, a stroke, or an infection until someone has looked for all four.</strong></p>
"""},
    ],
    "case": {
        "title": "the discharge paper",
        "html": """
<p><em>This case is invented for teaching. The values are illustrative and are not targets.</em></p>
<p>Mrs. Teresita Magbanua, 63, returns to the unit after nine days in the hospital for pneumonia. She has a tunneled catheter while her new fistula matures, and she is on the list for a kidney from her brother. Her daughter hands you a folded discharge paper and a bag of tablets. The paper lists seven medicines. Her unit chart lists eleven. The paper says, &ldquo;Continue antibiotic for 5 more days,&rdquo; with a name but no time. The bag also contains baclofen, &ldquo;for the back.&rdquo; Her hemoglobin before the hospital was 9.8 g/dL. Today it is 7.9. She is tired but talks normally. Blood pressure 138/76, temperature 37.4 &deg;C. The standing orders in your chart say intravenous iron today, and a colleague says, &ldquo;She will need two units of blood.&rdquo;</p>
""",
        "acte": {
            "Assess": "Nothing is given from the old standing orders until the list is settled. Compare three sources: the paper, the bag, and the chart. Mark each medicine: same, new, stopped, changed, or unclear. Ask the daughter what she actually gave yesterday. Look for infection: cough, chills, exit site. Look for bleeding: black stools, bruises, the access. Ask about breathlessness at rest, chest pain, and dizziness. Check when ferritin and TSAT were last measured. Ask whether she was transfused in the hospital.",
            "Communicate": "Make one call with all the questions: &ldquo;Mrs. Magbanua is back after pneumonia. Hemoglobin has fallen from 9.8 to 7.9. No chest pain, not breathless at rest, pressure 138/76. She is waiting for her brother&rsquo;s kidney. I have four questions. The antibiotic: may I have the time, before or after dialysis, and the stop date? Baclofen: it is new, and I have asked the family not to give it until you decide. Iron: she is still on treatment for pneumonia, and I am holding today&rsquo;s dose. Blood: does she need it today, given her symptoms and the transplant plan?&rdquo;",
            "Teach": "Give the daughter <em>one</em> list and take back the old ones. Go through it with the bottles in her hand. &ldquo;This one after dialysis. This one with food. This one, not until the doctor calls.&rdquo; Ask her to explain it back to you. Explain why the blood is being thought about carefully: &ldquo;Blood can help her today. It can also make her body refuse a kidney later. The doctor is weighing both.&rdquo;",
            "Escalate": "Chest pain, breathlessness at rest, fainting, visible bleeding, or a hemoglobin that keeps falling makes transfusion urgent, whatever the transplant plan. A fever with chills in a patient with a catheter needs cultures and a physician now. New sleepiness or jerking means that a baclofen tablet may already have been taken: call, and do not send her home.",
        },
        "task": "Write her single medicine list with five columns: medicine, reason, before or after dialysis, who confirmed it, date. Leave the unanswered boxes empty and visible.",
    },
    "quiz": [
        _q(1, "Which property makes a medicine <em>hard</em> for dialysis to remove?",
           ("Most of it is bound to albumin", "Albumin does not cross the membrane, so a medicine that rides on it stays in the blood."),
           [("It is a small molecule that dissolves easily in water", "Small and water-soluble medicines are the easiest to remove."),
            ("It stays mainly in the blood and not in the tissues", "This makes removal easier, because dialysis cleans the blood."),
            ("It normally leaves the body through healthy kidneys", "Such medicines are often the ones that dialysis removes as well.")],
           O1, []),
        _q(2, "The half-life of cefazolin was about 28 hours between sessions and 2.3 hours on dialysis. What follows for the nurse?",
           ("Give it after the session", "Dialysis clears it quickly. After dialysis it stays, and one dose can last until the next session."),
           [("Give it before the session so that the tissues are filled in time", "Much of it would be washed out within hours."),
            ("Give it every six hours, as in patients with healthy kidneys", "Between sessions it leaves very slowly, so frequent doses would build up."),
            ("The hour does not matter if the daily total is the one ordered", "The hour decides how much is left after the wash.")],
           O1, ["cefa2019"]),
        _q(0, "Two large observational studies disagree about beta-blockers that dialysis removes. What do you tell a patient who has read one of them?",
           ("Do not stop it; I will ask when to take it", "The evidence conflicts. Stopping a beta-blocker suddenly can be dangerous. Timing is a question for the physician."),
           [("Stop it today, because the Canadian study found more deaths with it", "The study was observational, and the Taiwanese one found the opposite."),
            ("Change to a different beta-blocker that the dialyzer cannot remove", "A nurse does not change the prescription, and the evidence does not settle it."),
            ("Take a double dose on dialysis days to replace what is washed out", "This is an unordered and possibly dangerous dose.")],
           O1, ["bbweir2015", "bbwu2020"]),
        _q(3, "An order says &ldquo;vancomycin after dialysis.&rdquo; The unit is late, and a colleague suggests the last hour instead. What is the problem?",
           ("The patient would receive less than was ordered", "Dialysis removed about 35% of a last-hour dose, with a range of 18% to 56%. The dose must be chosen for that."),
           [("Vancomycin damages the dialyzer membrane and causes a blood leak alarm", "This is not a recognized effect."),
            ("Vancomycin cannot be given through a dialysis circuit at any time in the session", "Many units give it in the last hour, when it is ordered that way."),
            ("There is no problem, because high-flux membranes do not remove large medicines", "High-flux membranes remove a meaningful part of it.")],
           O2, ["nyman2018"]),
        _q(1, "A patient with a catheter has chills. Cultures and an antibiotic are ordered. The first culture is difficult to draw, and the blood pressure is falling. What comes first?",
           ("The antibiotic, without waiting longer", "Cultures come first when they can be taken promptly. In a deteriorating patient a difficult culture must not delay treatment."),
           [("The culture, however long it takes, because one dose hides the organism", "The result does not help a patient who has died waiting."),
            ("The end of the session, because dialysis would wash out the antibiotic", "Sepsis does not wait. The physician can order a further dose after dialysis."),
            ("A chest radiograph, because the source must be known before any treatment", "Imaging is useful but must not delay treatment.")],
           O2, []),
        _q(2, "Which finding means that today&rsquo;s intravenous iron should be held and the physician called?",
           ("Chills and pus at the exit site", "KDIGO 2026 suspends intravenous iron during an active systemic infection."),
           [("A hemoglobin of 9.6 g/dL that was 9.9 g/dL last month", "This is a small change and not a reason to hold iron."),
            ("A TSAT of 18% and a ferritin of 210 ng/mL on last week&rsquo;s sample", "These results suggest that iron may be needed."),
            ("Blood pressure of 142/80 mmHg at the start of the session", "This alone is not a reason to hold iron.")],
           O3, ["anemia2026"]),
        _q(0, "In the United Kingdom iron trial, major events occurred in 29.3% with regular iron and 32.3% with iron given only when stores were low. What is the fairest summary?",
           ("About 3 fewer events per 100 patients", "The absolute difference is 3 percentage points, over the length of the trial, in people on hemodialysis."),
           [("Regular iron prevents heart disease in every person with kidney disease", "The trial enrolled people on hemodialysis and lowered a combined outcome modestly."),
            ("Iron can be given without limits, because infection rates were similar", "Iron was withheld in the trial when results were high."),
            ("The trial shows that a single large dose is safer than regular small ones", "It did not compare these two patterns.")],
           O3, ["pivotal2019"]),
        _q(3, "A patient on hemodialysis is newly drowsy, with jerking hands. What do you check first?",
           ("Blood glucose", "Low glucose is quick to find, dangerous, and treatable. Then look at new medicines, stroke, infection, and missed dialysis."),
           [("The ferritin level from last month&rsquo;s laboratory sheet", "It does not explain sudden drowsiness."),
            ("Whether the patient slept badly the night before", "It is a fair question later. It must not end the search."),
            ("The date of the last hepatitis B vaccine dose", "It is not related to this change.")],
           O7, ["ishida2018"]),
        _q(1, "About one in four reported patients with cefepime brain toxicity had received a dose considered correct. What does this teach?",
           ("A correct dose does not rule it out", "Think of the medicine whenever confusion or jerking starts during treatment, usually after a few days."),
           [("One patient in four who receives cefepime will become confused", "The review collected reported cases. It cannot give the risk for all treated patients."),
            ("Dose adjustment for kidney function has no value and can be skipped", "Most cases had kidney dysfunction. Adjustment still matters."),
            ("Confusion during an infection is nearly always caused by the infection itself", "This belief is the reason the toxicity is found late.")],
           O7, ["payne2017"]),
    ],
    "reflect": "Think of the last medicine you gave &ldquo;after dialysis.&rdquo; Who else knew that it was due? If you had been called away at that minute, would the patient have gone home without it?",
    "practice": {
        "intro": "With a preceptor, at the chair, using your unit&rsquo;s forms and procedure:",
        "items": [
            "Takes one patient&rsquo;s list and marks every medicine before, during, last hour, after, or any time, then checks each one in a reference.",
            "Prepares the after-dialysis dose list for one shift and reads it aloud to a colleague before the last hour.",
            "Performs the four checks before intravenous iron, and shows where the emergency medicines are kept.",
            "Talks through the first three minutes of an iron reaction and of a transfusion reaction, naming what is different.",
            "Performs a full bedside identity check for transfusion with a second qualified person, with the patient stating the full name.",
            "Plots hemoglobin, TSAT, ferritin, and the stimulating-agent dose for one patient over three months, and presents the trend.",
            "Reconciles the medicines of one patient who returned from the hospital, and closes every open question within the time your policy sets.",
            "Carries out an independent double check of a high-alert medicine, without telling the second nurse the expected answer.",
        ],
    },
    "readings": [
        ["anemia-management.html", "The full anemia guide, aligned with KDIGO 2026: iron, stimulating agents, and transfusion."],
        ["antibiotic-stewardship-dialysis.html", "How a dialysis unit uses antibiotics well. Read it with the antibiotic section."],
        ["epo-resistant-renal-anemia.html", "What to look for when hemoglobin does not rise."],
        ["medicines-and-your-kidneys.html", "Patient-language help for the talk about pain relievers and other risky medicines."],
    ],
    "calcs": ["calc-iron-status-tsat.html", "calc-transfusion-hgb.html"],
    "external": [
        ("KDIGO anemia guideline, 2026", "https://doi.org/10.1016/j.kint.2025.06.006"),
        ("AABB red blood cell transfusion guideline, 2023", "https://doi.org/10.1001/jama.2023.12914"),
        ("Reducing the risk of reactions to intravenous iron (2014)", "https://doi.org/10.3324/haematol.2014.111492"),
    ],
    "terms": [
        ("Dialyzable medicine", "A medicine that a dialysis session removes in an amount large enough to matter."),
        ("Half-life", "The time needed for the level of a medicine in the blood to fall by half."),
        ("Protein binding", "The part of a medicine that is attached to blood proteins, mainly albumin. This part does not cross the dialyzer."),
        ("Rebound", "The rise of a blood level after dialysis, as a substance moves back from the tissues."),
        ("Infusion reaction", "Flushing, itching, or falling blood pressure caused by giving a medicine too fast. It is not always an allergy."),
        ("Ferritin", "A blood test that reflects stored iron. It also rises with inflammation."),
        ("Transferrin saturation", "The share of the iron-carrying protein that is loaded with iron, ready for use."),
        ("Medication reconciliation", "Comparing every list of a patient&rsquo;s medicines and resolving each difference with the prescriber."),
    ],
    "image": {"file": "renal-nursing-22-medicines-transfusion-at-the-chair",
              "alt": "A hemodialysis nurse compares a medicine label with the chart beside a patient in a dialysis chair.",
              "purpose": "Show medicine safety as a calm, deliberate check with the patient included.",
              "scene": "", "focal": "", "setting": "", "details": "", "exclusions": "", "archetype": "", "reviewer": ""},
    "flags": [
        "New module, not yet signed off. All cases, names, and patient values are invented and illustrative.",
        "No doses, rates, or dilutions are given. The order, the pharmacist, and the product label decide.",
        "The before, during, last hour, after table shows common patterns, not a rule for each medicine.",
        "Beta-blocker studies from Canada and Taiwan disagree. The module states both and draws no prescribing conclusion.",
        "KDIGO 2026 iron limits (ferritin above 700 ng/mL, TSAT 40% or higher) are quoted for people on hemodialysis, as in the site&rsquo;s anemia guide.",
    ],
    "crosswalk": {
        "ph": "Philippine dialysis nurse training: safe administration of medicines and blood products during hemodialysis within the nurse's scope",
        "anna": "Hemodialysis: medication management, anemia management, and transfusion",
        "edtna": "Hemodialysis care: medicines management and anemia care",
        "nncc": "Hemodialysis: pharmacology, anemia management, and complications",
    },
}
