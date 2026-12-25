# -*- coding: utf-8 -*-
# Module 22 expansion (Dec 26 2026): reaction readiness, stimulating agents, transfusion, high-alert medicines, errors, reconciliation, standards.
OBJECTIVES = []
EXTRA = [
    {"after": "iv-iron", "id": "iron-reaction", "nav": "Reaction readiness", "tag": "Must not miss", "h2": "The first three minutes of an iron reaction",
     "html": """
<p>Hotels hold fire drills although most of them never burn. The drill is not for the fire that comes every week. It is for the one that comes once in ten years, on a night when the new clerk is alone. The picture has a limit: a hotel can be emptied, while your patient is tied to a machine by two lines.</p>
<p><strong>How rare is it?</strong> In 688,183 American patients <em>not</em> on dialysis, anaphylaxis at the first dose occurred in 24 of every 100,000 people given a non-dextran iron, and in 68 of every 100,000 given iron dextran. The risk was lowest with iron sucrose. But do not relax after the first dose: 170 of the 444 cases came at a later one.[[wang2015]] Your unit may never see a severe reaction. If it does, a colleague who has rehearsed will save the patient.</p>
<p><strong>Not every reaction is anaphylaxis.</strong> An expert review explains that most reactions to iron are probably not classic allergy. The particles seem to switch on complement, a chain of defense proteins in the blood. Risk rises with a fast infusion, a previous reaction, several medicine allergies, and severe eczema or asthma.[[rampton2014]] This is why speed is the risk that you control.</p>
<div class="table-wrap"><table>
<thead><tr><th>What you see</th><th>What you do</th></tr></thead>
<tbody>
<tr><td><strong>Mild</strong><br>Flushing, itching, a tight feeling in the chest or back, joint pain. Pressure and breathing normal.</td><td>Stop the iron. Keep the access open. Check pulse, blood pressure, breathing, oxygen. Call. It often settles in minutes. Restart only if it is ordered, and then slowly.</td></tr>
<tr><td><strong>Moderate</strong><br>The same, plus cough, nausea, fast pulse, a falling pressure.</td><td>Stop. Call for help to the chair. Stop fluid removal and lay the patient flat if breathing allows. Follow the protocol. Do not restart.</td></tr>
<tr><td><strong>Severe</strong><br>Wheeze, noisy breathing, swelling of the face or tongue, collapse.</td><td>This is anaphylaxis. Stop. Emergency call. Epinephrine into the muscle of the outer thigh at once, under the standing emergency protocol. Oxygen, position, fluid as ordered. Be ready for cardiopulmonary resuscitation.</td></tr>
</tbody></table></div>
<p>The levels are a teaching summary. Your unit&rsquo;s emergency protocol governs.</p>
<p><strong>Stop first, think second.</strong> The commonest mistake is to slow the infusion &ldquo;to see what happens.&rdquo; Another is to reach for an antihistamine while the tongue is swelling. An antihistamine helps itching. It does not open an airway, and some of these medicines lower the pressure and make the patient drowsy, which confuses everyone.</p>
<p><strong>Do not blame the iron too quickly.</strong> The patient is on dialysis. A reaction in the first minutes may come from the dialyzer. A falling pressure in the third hour may be fluid. A chill may be the catheter. Write the exact minute at which the iron started and the exact minute at which the signs began. That line in the chart will decide what the physician thinks.</p>
<p><strong>Watching is a task.</strong> KDIGO asks that intravenous iron be given only where a severe reaction can be managed.[[anemia2026]] Many units observe for 30 minutes after the dose. Give the iron early enough in the session that the 30 minutes end while the patient is still in the chair. An iron dose in the last ten minutes sends the reaction home on the bus.</p>
<p><strong>A small first dose without trouble does not promise that the next one is safe. Watch every dose as if it were the first.</strong></p>
"""},
    {"after": "iron-reaction", "id": "esa", "nav": "Stimulating agents", "tag": "Medication safety", "h2": "Stimulating agents: steer the hemoglobin, do not chase it",
     "html": """
<p>A large ship answers the wheel slowly. A new helmsman turns, sees nothing happen, and turns more. A minute later the ship swings too far, and he turns back too hard. Hemoglobin is this ship. A red cell takes days to be made, and lives for weeks. The dose you give today shows itself in two to six weeks. The picture has a limit: a ship has no infection, and no bleeding, to push it off course between two looks at the compass.</p>
<p>An erythropoiesis-stimulating agent (ESA) replaces the hormone that the kidneys no longer make. Module 3 covers the basics. This section is about judgment.</p>
<p><strong>Why not simply make it normal?</strong> It seems obvious that a normal hemoglobin must be better. In 1998 a trial tested this in 1,233 people on hemodialysis who also had heart disease. One group was treated to a hematocrit of 42%, close to normal. The other stayed at 30%. The trial was stopped early. There were 183 deaths and 19 first nonfatal heart attacks in the normal group, against 150 deaths and 14 heart attacks in the other. The interval for the difference still included no difference, but it was going the wrong way, and it could not show the benefit that everyone had expected.[[besarab1998]] Later trials in kidney disease agreed. KDIGO 2026 advises against using an ESA to hold hemoglobin at 115 g/L (11.5 g/dL) or higher.[[anemia2026]]</p>
<p><strong>Read three lines, not one number.</strong></p>
<div class="table-wrap"><table>
<thead><tr><th>Pattern over three months</th><th>What it asks of you</th></tr></thead>
<tbody>
<tr><td>Hemoglobin climbing fast, dose unchanged</td><td>Report before the limit is crossed. A fast rise is linked with high blood pressure and clotting. Ask about a transfusion elsewhere.</td></tr>
<tr><td>Hemoglobin falling, dose unchanged</td><td>Look for blood: stool, access, a clotted circuit, long bleeding after needles. Look for infection. Check whether doses were really given.</td></tr>
<tr><td>Hemoglobin flat, dose rising each month</td><td>Resistance. Ask why before anyone orders more: iron, infection, an old catheter, a failed transplant, too little dialysis, parathyroid disease.</td></tr>
<tr><td>Up and down like a wave</td><td>Late dose changes, missed doses, or samples taken at different points of the week.</td></tr>
</tbody></table></div>
<p><strong>Water changes the number too.</strong> Hemoglobin is a concentration. Three liters of extra fluid dilute it. A sample taken before Monday&rsquo;s session, after the long gap, may be lower than one taken on Wednesday in the same patient with the same blood. Always draw it at the same session of the week, and write the weight above target beside it.</p>
<p><strong>Before each dose:</strong></p>
<ul>
<li>Blood pressure. A pressure that is out of control, or a new severe headache, means that you call before giving it.</li>
<li>The last hemoglobin and its date.</li>
<li>Any new event: stroke, chest pain, a clot, or cancer. Each one needs a decision by the physician.</li>
<li>The product. These agents differ in strength and in interval. A name that sounds alike is not the same medicine.</li>
<li>The cold chain. A vial that was left in a hot car or was frozen is discarded. Never shake it.</li>
</ul>
<p><strong>A dose that was not given must be visible.</strong> If the family could not buy it, or it was out of stock, write &ldquo;not given&rdquo; and the reason. Otherwise the physician sees a falling hemoglobin, believes that the medicine has failed, and orders more. This is how a shortage becomes a dangerous dose two months later.</p>
<p><strong>The best ESA nurse is not the one who gives every dose. It is the one who notices the turn before the ship swings.</strong></p>
"""},
    {"after": "esa", "id": "transfuse-decision", "nav": "Should we transfuse?", "tag": "Clinical application", "h2": "Red cells: a loan with interest, and the interest may be a kidney",
     "html": """
<p>A loan can save a family on the day of a hospital bill. It must also be repaid, and the interest is easy to forget in the emergency. A unit of red cells is such a loan. It works within hours. It also brings fluid, potassium, iron, and foreign tissue markers. The picture has a limit: a bank tells you the interest in advance. The immune system does not.</p>
<p><strong>What the general guideline says.</strong> The Association for the Advancement of Blood and Biotherapies (AABB) reviewed 45 randomized trials with 20,599 adults. For hospital patients who are stable, it recommends considering transfusion when hemoglobin is below 7 g/dL. For those with existing heart disease, 8 g/dL may be chosen.[[aabb2023]] Most of these patients were not on dialysis. For chronic anemia in kidney disease, KDIGO 2026 advises in a practice point, which carries no grade, that the decision rest on symptoms and signs and not on a fixed number.[[anemia2026]]</p>
<div class="table-wrap"><table>
<thead><tr><th>Points toward blood today</th><th>Points toward another way first</th></tr></thead>
<tbody>
<tr><td>Active bleeding</td><td>Slow fall, and the patient has adapted</td></tr>
<tr><td>Chest pain, or a changed electrocardiogram</td><td>Tired, but walks and talks normally</td></tr>
<tr><td>Breathless at rest, fainting, fast pulse without another cause</td><td>Hemoglobin was drawn after a long gap with much extra fluid</td></tr>
<tr><td>Surgery soon, with little reserve</td><td>Iron is low, or doses were missed: treatable within weeks</td></tr>
<tr><td>Falling again although treatment is right</td><td>A transplant is hoped for, and nothing is urgent</td></tr>
</tbody></table></div>
<p><strong>The transplant question.</strong> White cells left in the bag, and markers on platelets and red cells, can teach the immune system to recognize human leukocyte antigens (HLA). These are the same markers that a donated kidney carries. A study of dialysis patients waiting for a first transplant compared 50 who were transfused with 155 who were not. A strong and broad rise in antibodies followed in 10 of the 50 (20%) and in 6 of the 155 (4%).[[yabu2013]] It was a small observational study, and the reason for transfusion may itself matter. But the direction is accepted: each unit can close some doors. Filtering out the white cells lowers the risk and does not remove it.</p>
<p><strong>So ask one question every time:</strong> &ldquo;Is this patient a possible transplant candidate?&rdquo; The answer is not only for those already on a list. A 34-year-old who began dialysis last month may have a sister who has not yet been asked. If blood is needed, the transplant team should know that it was given, because antibodies are tested again afterward.</p>
<p><strong>What this does not mean.</strong> It never means letting a bleeding patient wait. A dead patient cannot receive a kidney. The nurse&rsquo;s part is to make sure that the physician decides with three facts on the table: the symptoms, the trend, and the transplant plan.</p>
<p><strong>&ldquo;Two units&rdquo; is a habit, not a dose.</strong> In a stable patient, many hospitals now give one unit, examine the patient again, and then decide. Fewer units mean less fluid and fewer donors.</p>
<p><strong>Do not ask only &ldquo;What is the hemoglobin?&rdquo; Ask &ldquo;What is the hemoglobin doing to this person, and what will the blood do?&rdquo;</strong></p>
"""},
    {"after": "transfuse-decision", "id": "transfuse-check", "nav": "Right blood, right patient", "tag": "Core skill", "h2": "The last lock on the door is your voice at the chair",
     "html": """
<p>A bank vault has many locks: the guard, the gate, the code, the key. In transfusion the locks are the order, the sample, the laboratory, and the messenger. The last lock is you, reading a name aloud. If you open it out of habit, all the others were useless. The picture has a limit: a thief wants to get in, but the wrong blood arrives through good people who are in a hurry.</p>
<p><strong>The mistake usually begins with the sample.</strong> Red cells of the wrong ABO group can kill within minutes. The laboratory tests what is in the tube. It cannot know whose arm the blood came from. A tube labeled at the desk, or with the neighbor&rsquo;s sticker, is called <em>wrong blood in tube</em>. A systematic review of nine studies found that every program tried, from training to electronic systems, lowered the rate of this error, although the studies were too different to say which program is best.[[cottrell2013]]</p>
<p><strong>Dialysis makes it easier to go wrong.</strong> Patients sit close together. Many wear no wristband, because &ldquo;we all know Mang Tony.&rdquo; Some doze. Some share a surname. And the blood sample is often drawn from the line in the busiest ten minutes of the day.</p>
<ol>
<li><strong>Sample.</strong> Ask the patient to say the full name and birth date. Compare with the wristband and the request. Draw. Label the tube <em>at the chair</em>, before you walk away. One patient at a time.</li>
<li><strong>Consent.</strong> The physician has explained benefit, risk, and alternatives. Ask about faith: some patients refuse blood, and they decide.</li>
<li><strong>Collect one unit at a time.</strong> Bring it when the patient is connected, stable, and has a recent temperature. The blood bank sets how long it may stay out of the refrigerator. Commonly the transfusion must start within 30 minutes and be finished within 4 hours.</li>
<li><strong>Look at the bag.</strong> Expiry date, leaks, clots, an unusual color.</li>
<li><strong>The bedside check.</strong> Two qualified people, each one checking independently, at the chair, not at the desk. Patient states name and birth date. Wristband against bag label against form: name, number, blood group, unit number, special needs such as leukocyte-reduced.</li>
<li><strong>Any difference, however small, stops everything.</strong> One wrong letter is a different person until the blood bank has solved it.</li>
</ol>
<div class="table-wrap"><table>
<thead><tr><th>Shortcut</th><th>What it breaks</th></tr></thead>
<tbody>
<tr><td>&ldquo;Are you Mr. Santos?&rdquo;</td><td>A sleepy or deaf patient says yes to anything. Ask him to tell you his name.</td></tr>
<tr><td>Checking against the chart on the machine</td><td>The chart may be on the wrong machine. The wristband is on the person.</td></tr>
<tr><td>&ldquo;I already checked it, just sign&rdquo;</td><td>One pair of eyes with two signatures.</td></tr>
<tr><td>Two patients, two bags, one trip</td><td>A perfect chance to exchange them.</td></tr>
</tbody></table></div>
<p><strong>The patient is the only one in the room who has never confused himself with somebody else. Let him speak.</strong></p>
"""},
    {"after": "transfuse-check", "id": "transfuse-dialysis", "nav": "Blood during dialysis", "tag": "Clinical application", "h2": "Why dialysis is a good hour for blood, and what it hides",
     "html": """
<p>If you must pour water into a full basin, do it while the plug is out. This is the logic of transfusing during dialysis. The bag brings volume and potassium, and the machine can take both away. The picture has a limit: an open drain can also empty the basin too fast.</p>
<p><strong>Volume.</strong> A unit of red cells holds roughly 300 mL, and the saline used to flush the set adds more. In a patient without urine, all of it stays. Transfusion-associated circulatory overload (TACO) is fluid in the lungs during or within hours of a transfusion. A study of patients around surgery compared 163 who developed it with 726 who did not. Chronic kidney disease and a weak left ventricle were among the independent risk factors, and survival at one year was lower in those who had it (72% against 84%).[[clifford2017]] These were surgical patients, not dialysis patients, but the reason is the same: a heart that cannot deal with one more bag.</p>
<p>So the volume of the blood belongs in the fluid goal. If the plan was to remove 2.5 L, and 350 mL will be given, the machine must be set for 2.85 L to reach the same weight. Ask before you set it. The new rate may be too high for this patient, and then the time must change, or the goal.</p>
<p><strong>Potassium.</strong> Stored red cells leak potassium into the bag, more with each week of storage. How much does one unit matter? In a small randomized trial, 38 hemodialysis patients received a single unit on a day <em>without</em> dialysis. Ordinary blood did not change the potassium level. Washed blood lowered it by about 0.3 to 0.4 mEq/L.[[washed2017]] One slow unit in a stable patient is therefore not a potassium emergency. The danger rises with several units, fast transfusion, old blood, a potassium that is already high, or blood that has been damaged by heat or force.</p>
<div class="table-wrap"><table>
<thead><tr><th>At the machine</th><th>Reason</th></tr></thead>
<tbody>
<tr><td>Only blood and normal saline share the set</td><td>Glucose solutions can burst red cells. Calcium can clot blood in the line. No medicine is added to the bag or the set.</td></tr>
<tr><td>Use the port named in your procedure</td><td>Blood that enters before the dialyzer passes the membrane once before it reaches the patient. Units differ in the port they allow.</td></tr>
<tr><td>Vital signs before, at 15 minutes, then as the policy says</td><td>The most dangerous reactions show themselves early. Stay at the chair for the first 15 minutes.</td></tr>
<tr><td>Start slowly</td><td>In an ABO mismatch the harm grows with the volume given.</td></tr>
<tr><td>Finish well before the end</td><td>You need time to rinse the set, remove the added volume, and watch.</td></tr>
<tr><td>Review the anticoagulant</td><td>A patient who is transfused because of bleeding should not receive routine heparin. Ask.</td></tr>
</tbody></table></div>
<p><strong>What dialysis hides.</strong> Cool dialysate holds down the body temperature, so a fever may look small or come late. A rise of 1 &deg;C matters even if the number is still below 38. A falling pressure is easily blamed on fluid removal. Back pain is blamed on the chair. Dark urine, a classic sign, will not appear in a patient who makes no urine. <strong>Look instead at the blood lines: pink or cherry-colored plasma, or dialysate that turns pink.</strong></p>
<p><strong>When a patient on dialysis feels unwell during a transfusion, it is the transfusion until shown otherwise.</strong></p>
"""},
    {"after": "transfuse-dialysis", "id": "transfuse-reaction", "nav": "Transfusion reaction", "tag": "Must not miss", "h2": "Stop the blood: the first five minutes of a reaction",
     "html": """
<p>When a cook smells gas, he does not first look for the leak. He closes the valve. Then he opens the window, and then he looks. The picture has a limit: you must close the valve without cutting the patient&rsquo;s own lifeline, which is the access.</p>
<ol>
<li><strong>Stop the transfusion.</strong> Clamp the set close to the circuit. Do not flush the blood that is left in the set into the patient.</li>
<li><strong>Keep the access.</strong> Stop fluid removal. Keep the vein open with new saline through a new line, as your procedure says.</li>
<li><strong>Call for help,</strong> and look at airway, breathing, pulse, blood pressure, temperature, oxygen.</li>
<li><strong>Check the identity again:</strong> patient, wristband, bag. If the patient has the wrong bag, <em>another patient</em> may be about to receive the other one. Call the blood bank at once.</li>
<li><strong>Do not return the blood in the circuit</strong> until the physician has decided. If red cells may be bursting, it is not returned.</li>
<li><strong>Keep everything:</strong> bag, set, labels, forms. Send them with the samples that the blood bank asks for.</li>
</ol>
<div class="table-wrap"><table>
<thead><tr><th>Pattern</th><th>Think of</th></tr></thead>
<tbody>
<tr><td>Within minutes: fear, back or flank pain, pain at the access, falling pressure, pink plasma</td><td><strong>Acute hemolytic reaction.</strong> Wrong blood group until shown otherwise. Potassium may rise quickly.</td></tr>
<tr><td>High fever, shaking, shock early in the unit</td><td><strong>Bacteria in the bag.</strong> But remember the patient&rsquo;s own catheter too.</td></tr>
<tr><td>Wheeze, swelling, collapse</td><td><strong>Anaphylaxis.</strong> Epinephrine under the emergency protocol.</td></tr>
<tr><td>Breathless, high blood pressure, full neck veins, crackles</td><td><strong>Overload (TACO).</strong> Sit up, oxygen, and remove fluid as ordered. The machine is the treatment.</td></tr>
<tr><td>Breathless, <em>low</em> blood pressure, fever, within 6 hours</td><td><strong>Lung injury (TRALI).</strong> Taking off more fluid may make it worse.</td></tr>
<tr><td>Temperature up by 1 &deg;C, chills, otherwise well</td><td><strong>Simple febrile reaction,</strong> but only after the dangerous ones have been excluded.</td></tr>
<tr><td>A few hives, nothing else</td><td><strong>Mild allergy.</strong> The one pattern in which the same unit may sometimes be restarted, by order.</td></tr>
</tbody></table></div>
<p><strong>Three look-alikes on a dialysis machine.</strong> Bursting of red cells may come from the wrong blood, or from hot dialysate, chloramine in the water, or a kinked line. If the plasma is pink and <em>two</em> patients feel ill, look at the water, not at the blood bank. Fever may come from the catheter. A falling pressure may be fluid removal. You do not need to know which one it is before you stop. Stopping costs a few minutes. Waiting can cost a life.</p>
<p><strong>After the patient goes home.</strong> A delayed reaction appears 3 to 14 days later: hemoglobin falls again, the skin is slightly yellow, there is a low fever. On dialysis it is often read as &ldquo;ESA resistance.&rdquo; So put the date of every transfusion, including those from another hospital, on the anemia flow sheet. Ask the patient to report fever, yellow eyes, or new breathlessness.</p>
<p><strong>Clamp, call, check the name. The diagnosis comes fourth.</strong></p>
"""},
    {"after": "build-up", "id": "high-alert", "nav": "High-alert medicines", "tag": "Medication safety", "h2": "High-alert medicines and the double check that is worth its name",
     "html": """
<p>Two people count the money in a cash box. If the first says &ldquo;I have five thousand, right?&rdquo; the second will nod. If each counts alone and writes the sum on paper, the paper tells the truth. This is the whole idea of an <em>independent</em> double check. The picture has a limit: a counting error can be paid back.</p>
<p>A high-alert medicine is not one that goes wrong more often. It is one that does more harm when it does. At the chair these are heparin and concentrated catheter locks, insulin, opioids and sedatives, and concentrated electrolytes. Concentrated potassium does not belong in a dialysis unit&rsquo;s medicine cupboard at all.</p>
<div class="table-wrap"><table>
<thead><tr><th>Medicine</th><th>The trap at the chair</th></tr></thead>
<tbody>
<tr><td><strong>Heparin</strong></td><td>Vials of different strength look alike, and the lock solution is far stronger than the flush. Module 6 of this track covers it.</td></tr>
<tr><td><strong>Insulin</strong></td><td>It lasts longer when the kidneys fail. Glucose falls during and after dialysis, and the meal is often missed on dialysis day. Only an insulin syringe or pen is used, and never one pen for two patients.</td></tr>
<tr><td><strong>Opioids, sedatives</strong></td><td>Some have breakdown products that build up. Combined with gabapentin they slow the breathing. The patient then travels home alone.</td></tr>
<tr><td><strong>Concentrated sodium, calcium, magnesium</strong></td><td>The right name with the wrong concentration. Read the total amount in the vial, not only the number per mL.</td></tr>
</tbody></table></div>
<p><strong>What makes the check independent.</strong></p>
<ul>
<li>The second nurse starts from the <em>order</em>, not from your syringe.</li>
<li>She works out the dose alone. You do not tell her your answer.</li>
<li>She checks patient, medicine, concentration, calculation, route, pump rate, and time.</li>
<li>You compare. If you differ, neither of you gives it.</li>
</ul>
<p>A review of 21 years of a national error-reporting program found that wrong dose and wrong medicine were common in infusion errors. Gaps in knowledge, slips, and lapses all played a part. The authors recommend independent double checks for high-risk infusions, together with a culture in which people learn from errors.[[wolf2019]] A double check is not proof against error. It takes time, and it becomes a ritual if it is asked for every vitamin. Keep it for the few medicines that can kill, and then do it properly.</p>
<p><strong>Labels.</strong> A syringe without a label is thrown away, even if you are sure. Label it when you fill it: medicine, strength, time, initials, patient. Prepare one patient&rsquo;s medicines at a time, away from the chair and away from blood. Never carry medicines for several patients in a pocket or on one tray.</p>
<p><strong>Speak up downward and upward.</strong> &ldquo;Doctor, I read ten times the usual amount. Can you read it back to me?&rdquo; is not rude. It is the sentence that the physician will thank you for later.</p>
<p><strong>If the second nurse has never once disagreed, she has probably never checked.</strong></p>
"""},
    {"after": "high-alert", "id": "errors", "nav": "Where errors happen", "tag": "Core skill", "h2": "Errors gather at the two ends of the session",
     "html": """
<p>Aircraft accidents gather around takeoff and landing. The hours in between are calm. So crews keep silent about everything else during those minutes. Dialysis has the same shape. The picture has a limit: an airport handles one landing on a runway at a time, and your unit lands eight patients in twenty minutes.</p>
<p>In the Japanese study of 1,909 incidents, about 70% of the errors happened just before or just after the treatment.[[gu2014]] These are the minutes with the most medicines, the most noise, and the most people. In a survey of 422 American dialysis nurses, those who gave their unit&rsquo;s safety culture a poor rating were more likely to report frequent medication errors.[[thomashawkins2015]] A survey cannot show that culture causes errors. But it fits what nurses know: where people are afraid to ask, they guess.</p>
<div class="table-wrap"><table>
<thead><tr><th>Weak point</th><th>What a good unit does</th></tr></thead>
<tbody>
<tr><td>Interruptions while medicines are prepared</td><td>A quiet place and a rule: nobody speaks to the nurse at the medicine table except in an emergency.</td></tr>
<tr><td>&ldquo;After dialysis&rdquo; doses</td><td>A visible list at the chair. The needles do not come out until the list is empty.</td></tr>
<tr><td>Telephone orders</td><td>Write, read back, confirm. The physician signs it within the time your policy sets.</td></tr>
<tr><td>Medicines brought by the family</td><td>Check name, strength, expiry, and storage. Give nothing that you cannot identify.</td></tr>
<tr><td>Shift change in mid-session</td><td>Hand over at the chair: given, not yet given, held, and why.</td></tr>
</tbody></table></div>
<p><strong>Make the patient part of the check.</strong> A Canadian unit tested a short checklist that nurse and patient completed together at each session. In three months it was used in 556 of 757 treatments (73%). Sixteen of the 22 patients said that it made them feel safer.[[hemopause2016]] The study was small, and did not measure harm. But it shows that a patient can hold one end of the list. Try one sentence: &ldquo;I am going to give you your iron and your antibiotic today. Is that what you expect?&rdquo;</p>
<p><strong>When it goes wrong.</strong></p>
<ol>
<li>Look at the patient first. Vital signs, symptoms, antidote, call.</li>
<li>Tell the physician the plain facts: what, how much, when.</li>
<li>Tell the patient, together with the physician, in simple words.</li>
<li>Write what happened in the chart without blame or excuses. Fill in the incident report.</li>
<li>Ask what made it easy: two vials alike, one nurse for six chairs, a form without a box.</li>
</ol>
<p><strong>The near miss is the cheapest lesson that a unit will ever get. Write it down while it is still free.</strong></p>
"""},
    {"after": "transfuse-reaction", "id": "reconciliation", "nav": "After the hospital", "tag": "Core skill", "h2": "After a hospital stay, the old list is wrong until you prove it right",
     "html": """
<p>Two clocks in one house soon show two different times. Nobody notices until somebody misses a train. A patient on dialysis has many clocks: the kidney unit, the hospital, the heart doctor, the pharmacy, the kitchen drawer. The picture has a limit: with clocks, one of them is usually right. With medicine lists, sometimes none is.</p>
<p><strong>How often do they disagree?</strong></p>
<div class="table-wrap"><table>
<thead><tr><th>Where</th><th>What was found</th></tr></thead>
<tbody>
<tr><td>A Canadian unit, 228 patients</td><td>512 differences. About two in three patients had at least one. Two thirds of the differences were unintended: wrong dose or frequency (43%), a medicine taken that should not be (36%), a medicine left out (21%). About 6% could have caused real harm.[[chan2015]]</td></tr>
<tr><td>American units, 93 patients asked to bring their medicines</td><td>376 differences. A medicine missing from the record was the most common. Records became inaccurate again within 12 months.[[patricia2016]]</td></tr>
<tr><td>Patients moving to a satellite unit in Canada</td><td>Fifteen patients, about four in five, had at least one unintended difference.[[ledger2008]] A very small study, but a familiar story.</td></tr>
</tbody></table></div>
<p>These programs found and corrected differences. They were not designed to prove fewer deaths or admissions.</p>
<p><strong>Five steps.</strong></p>
<ol>
<li><strong>Collect.</strong> The discharge summary, the bottles, the patient, the family, the pharmacy. Ask openly: &ldquo;Show me what you took yesterday, from morning to night.&rdquo; Then ask about herbs, teas, vitamins, pain relievers, eye drops, injections, and medicines shared by a relative.</li>
<li><strong>Compare.</strong> Put the lists side by side. Mark each medicine: same, new, stopped, changed, unclear.</li>
<li><strong>Question.</strong> For each difference: intended, or an accident? For each new medicine: is it safe in kidney failure, does dialysis remove it, when is it given?</li>
<li><strong>Resolve.</strong> One call or one message with all the questions, numbered. The prescriber decides.</li>
<li><strong>Replace.</strong> One new list, dated. Cross out the old ones. The patient carries a copy, and so does the pharmacy.</li>
</ol>
<p><strong>What changes silently during an admission.</strong> The ESA and iron are not given for two weeks. Phosphate binders stop, because the patient was not eating, and never start again. Blood pressure tablets stop for sepsis. A blood thinner is held for a procedure. An antibiotic has no stop date. A stomach tablet for the intensive care unit becomes a tablet for life. And the target weight: a patient who was ill for ten days has lost muscle, so the old target now leaves water in the lungs. Module 5 of this track covers it.</p>
<p><strong>When.</strong> At the first session after any hospital stay, emergency visit, or new specialist. At every transfer between units. And as a routine at an interval that your unit sets, because lists go stale by themselves.</p>
<p><strong>A discharge summary tells you what the hospital believed. The bag of bottles tells you what the patient swallows. You need both.</strong></p>
"""},
    {"after": "reconciliation", "id": "standards-medicines", "nav": "Standards and scope", "tag": "Bedside tool", "h2": "One standard of care, many local rules",
     "html": """
<p>Traffic law differs between countries, but a red light means stop in all of them. Medicine safety is like this. The names, the brands, and the forms change. The stops do not. The picture has a limit: nobody paints your red lights on the road for you.</p>
<div class="table-wrap"><table>
<thead><tr><th>Red light</th><th>What it means everywhere</th></tr></thead>
<tbody>
<tr><td>Patient not identified with two identifiers</td><td>Nothing is given.</td></tr>
<tr><td>Infection that is active and systemic</td><td>Intravenous iron waits.[[anemia2026]]</td></tr>
<tr><td>Hemoglobin at or above the upper limit</td><td>The ESA is not given by routine. Call.[[anemia2026]]</td></tr>
<tr><td>Any mismatch on a blood label</td><td>No transfusion.</td></tr>
<tr><td>Allergy unclear</td><td>Ask before the first dose.</td></tr>
<tr><td>Order without dose, route, time, or reason</td><td>Not an order yet.</td></tr>
</tbody></table></div>
<p><strong>In the Philippines.</strong> The nurse works within the nursing law and the facility&rsquo;s written policy, and gives medicines on a physician&rsquo;s order.[[ra9173]] Check whether your facility requires separate intravenous therapy or transfusion training before you give either one alone. The National Blood Services Act (Republic Act 7719) rests on voluntary donation, and blood is obtained through licensed blood service facilities. Finding compatible blood can take a family days, so report a falling hemoglobin early. Many patients buy their own ESA, iron, and antibiotics. Ask where the medicine was bought and how it traveled. An ESA carried across Manila in a plastic bag in April may be useless, and nothing on the vial will tell you. Look for registration with the Food and Drug Administration, an intact seal, and the generic name. If a medicine is not affordable, say so to the physician <em>today</em>. Silence is recorded as treatment.</p>
<p><strong>If you work abroad.</strong> Learn four things in the first week. Which medicines need a second checker here? May a nurse adjust the ESA or iron under a protocol, or never? Who may collect and check blood, and is the check electronic? What is the local name of every medicine you thought you knew? The unit of hemoglobin changes too: 9.8 g/dL and 98 g/L are the same blood.</p>
<p><strong>What a good unit measures.</strong> Missed after-dialysis doses. Antibiotic courses with a culture, a reason, and a stop date. Hemoglobin above the limit, and the time until someone acted. Transfusions per 100 patient-months, with the share given to transplant candidates. Reactions, with the time from the first sign to the clamp. Hospital returns with a completed reconciliation at the first session. Near misses reported: a unit that reports none is not safe. It is silent.</p>
<p><strong>Know the evidence, follow the local rule, and speak when the two do not agree.</strong></p>
"""},
]
QUIZ = []
TERMS = [
    ("Anaphylaxis", "A sudden, severe reaction that can close the airway and collapse the blood pressure. It is treated with epinephrine."),
    ("Complement", "A chain of defense proteins in the blood. Some reactions to medicines and dialyzers start here."),
    ("Leukocyte-reduced blood", "Blood from which most white cells have been filtered. This lowers the risk of fever and of antibodies against a future transplant."),
    ("Sensitization", "The forming of antibodies against the tissue markers of other people. It makes a compatible kidney harder to find."),
    ("Wrong blood in tube", "A blood sample whose label belongs to a different patient."),
    ("Delayed hemolytic reaction", "Destruction of transfused red cells 3 to 14 days later, seen as falling hemoglobin and mild jaundice."),
    ("Independent double check", "Two qualified people work out the same dose separately and then compare."),
    ("High-alert medicine", "A medicine that causes serious harm when it is used in error."),
]
FLAGS = [
    "The iron reaction levels and the transfusion reaction table are teaching summaries. The unit&rsquo;s emergency protocol governs.",
    "The 30-minute start and 4-hour completion of a transfusion are common practice. The blood bank policy governs.",
    "The figure of 300 mL for a unit of red cells is approximate. Use the volume on the label.",
    "The anaphylaxis rates come from Medicare patients not on dialysis.",
    "The AABB transfusion thresholds come from trials that mostly enrolled patients not on dialysis.",
    "Republic Act 7719 is described in general terms. Confirm current Department of Health rules for blood services.",
]
NEW_REFS = {
    "cefa2019": "30345801", "bbweir2015": "25359874", "bbwu2020": "32719861", "gu2014": "25042480", "snyder2013": "23466906",
    "nyman2018": "29380499", "ghouti2017": "28152540", "pivotal2019": "30365356", "brookhart2013": "23787911",
    "ishida2018": "29871945", "muanda2019": "31705755", "payne2017": "29137682", "wang2015": "26575062", "rampton2014": "25420283",
    "besarab1998": "9718377", "aabb2023": "37824153", "yabu2013": "24009295", "cottrell2013": "24075096", "clifford2017": "28072601",
    "washed2017": "28425272", "wolf2019": "31283660", "thomashawkins2015": "25799696", "hemopause2016": "27274816",
    "chan2015": "25703922", "patricia2016": "27785165", "ledger2008": "19175192",
}
