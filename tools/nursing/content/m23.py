# -*- coding: utf-8 -*-
# Module 23 (Dec 26 2026): heart, brain, and sepsis emergencies on dialysis.
# Module 9 of the independent Hemodialysis Nursing track (Dr. Rivero, Dec 25 2026: comprehensive, international standard).
# Base sections: the first minute, chest pain, dangerous potassium, cardiac arrest, sepsis.
# m23_x.py: the long gap, the circuit decision, rhythm, brain map, stroke, seizure, glucose, transfer, readiness, standards.
# m23_x2.py: worked cases and the emergency round.
# Wording and order follow the signed emergency quick cards (academy/emergency-cards.html). No drug doses: per protocol and order.


def _q(pos, stem, good, bad, objective, sources, flag=""):
    """good = (text, reason); bad = three (text, reason); pos = position of the correct option (0-3)."""
    opts = [(t, False, r) for t, r in bad]
    opts.insert(pos, (good[0], True, good[1]))
    return {"stem": stem, "options": opts, "objective": objective, "sources": sources, "flag": flag}


O1 = "Run the same first minute for every sudden change, and find the emergency before you name it."
O2 = "Decide what happens to the circuit: pause fluid removal, stop, return the blood, or clamp and keep it."
O3 = "Recognize a heart attack that does not look like one, and get a 12-lead electrocardiogram (ECG) within 10 minutes."
O4 = "Respond to a dangerous rhythm or a dangerous potassium, and explain why a normal ECG does not make the patient safe."
O5 = "Start resuscitation in the dialysis chair without waiting for the machine or the ambulance."
O6 = "Separate stroke, seizure, low glucose, and medicine toxicity, starting with a glucose and a clock."
O7 = "Recognize sepsis early, draw cultures without delaying treatment, and look for a second sick patient."
O8 = "Hand over a dialysis emergency so that the receiving team can act on it at once."

MODULE = {
    "sub": "What to do in the first minute when a patient on dialysis suddenly changes, and how to find the heart, the brain, or the infection behind it.",
    "desc": "Self-study module for hemodialysis nurses on emergencies at the chair: chest pain, dangerous rhythms, high potassium, cardiac arrest, stroke, seizure, low blood glucose, and sepsis, with the circuit decision, transfer handover, drills, worked cases, and a question bank.",
    "keywords": "dialysis emergency nurse, chest pain during hemodialysis, cardiac arrest dialysis unit, hyperkalemia ECG dialysis, stroke during dialysis, seizure during hemodialysis, hypoglycemia dialysis, sepsis dialysis catheter, SBAR transfer handover",
    "objectives": [O1, O2, O3, O4, O5, O6, O7, O8],
    "sections": [
        {"id": "model", "nav": "The first minute", "tag": "Mental model", "h2": "One opening for every emergency",
         "html": """
<p>A pianist who must play twenty songs from memory does not begin by choosing the song. Her hands find the same first position every time, and the music follows. Do the same at the chair. You will not know in the first second whether this is a heart, a brain, or an infection. You do not need to know. You need the first position. The picture has a limit: a pianist may stop and start again, and you may not.</p>
<p>A patient on dialysis is unusual among sick people. Part of the blood is outside the body. The potassium, the fluid, and the temperature are all being changed at the same time. So every sudden change has two possible homes: <strong>the patient</strong> or <strong>the circuit</strong>. Look at both in the same minute.</p>
<div class="table-wrap"><table>
<thead><tr><th>In the first minute</th><th>What you look for</th></tr></thead>
<tbody>
<tr><td><strong>1. Go, and speak.</strong></td><td>Say the name and touch the shoulder. An answer in a full sentence tells you that air, blood, and brain are working for now.</td></tr>
<tr><td><strong>2. Breathing and pulse.</strong></td><td>No response, and no normal breathing: this is a code. Gasping is not breathing. Go to the arrest section.</td></tr>
<tr><td><strong>3. Call out loud.</strong></td><td>Use a name. &ldquo;Joy, monitor and defibrillator to chair 6.&rdquo; A shout to nobody reaches nobody.</td></tr>
<tr><td><strong>4. Stop taking fluid.</strong></td><td>If the pressure is low or the patient looks ill, turn ultrafiltration (UF), the fluid removal, to its minimum. This is quick and can be reversed.</td></tr>
<tr><td><strong>5. Look at the lines.</strong></td><td>Air? Blood that is dark, clear, or cherry-colored? A needle out under the blanket? Itching, wheeze?</td></tr>
<tr><td><strong>6. Four numbers.</strong></td><td>Blood pressure, pulse, oxygen saturation, and <strong>glucose</strong>. Then temperature.</td></tr>
<tr><td><strong>7. Note the time.</strong></td><td>When it began, and when the patient was last seen well. For the brain, this number decides the treatment.</td></tr>
</tbody></table></div>
<p><strong>Why glucose belongs with the vital signs.</strong> Low glucose can look like a stroke, a seizure, a panic attack, or bad behavior. It takes one drop of blood to find and is one of the few emergencies you can end in minutes.</p>
<p><strong>Name the danger, not the diagnosis.</strong> You do not have to call a physician with an answer. &ldquo;He is gray and sweating, pressure 82 over 50, and it began four minutes ago&rdquo; is a complete reason to call. &ldquo;I am not sure, but I am worried&rdquo; is also a reason. In many events the first person to notice was a nurse who could not yet explain it.</p>
<p>The site keeps one-page cards for the wall: the <a href="emergency-cards.html">emergency quick cards</a>. This module teaches the reasons behind them. When a card, this module, and your unit&rsquo;s protocol differ, the protocol wins.</p>
<p><strong>First the person, then the lines, then the name of the disease.</strong></p>
"""},
        {"id": "chest-pain", "nav": "Chest pain", "tag": "Must not miss", "h2": "The heart attack that forgets to hurt",
         "html": """
<p>A smoke alarm with a weak battery may only click. The fire is the same size. In many people with kidney failure and diabetes, the nerves that carry heart pain are that alarm. The picture has a limit: you can change a battery, but you cannot give the patient a new nerve. You can only learn to listen for the click.</p>
<p><strong>What the largest comparison found.</strong> A study compared 3,049 patients on dialysis with more than 500,000 other patients in a national register of heart attacks in the United States. Only 44% of them had chest pain on arrival, against 68% of other patients. Only 19% had the classic ST elevation on the electrocardiogram (ECG), against 36%. On admission, 45% were thought <em>not</em> to have a heart attack, against 21%. In the hospital 21% died, against 12%.[[herzog2007]] The study looked back at records from 1998 to 2000, and treatment has improved since then. But the lesson about symptoms still stands.</p>
<p><strong>So these count as chest pain until an ECG says otherwise:</strong></p>
<ul>
<li>new breathlessness, above all when lying back;</li>
<li>sweating or a gray color without heat or fever;</li>
<li>a fall in pressure that comes earlier or lasts longer than usual;</li>
<li>pain in the jaw, the back, the upper belly, or the arm;</li>
<li>&ldquo;I feel something bad&rdquo; from a patient who does not complain.</li>
</ul>
<p><strong>Why dialysis itself can bring it on.</strong> The heart muscle is fed between beats. When fluid is removed fast, pressure falls and the heart beats faster, so there is less pressure and less time to feed it. Anemia and thick muscle add to the debt. The pain that comes in hour three may be a narrow artery that was silent at home.</p>
<div class="table-wrap"><table>
<thead><tr><th>Do</th><th>Because</th></tr></thead>
<tbody>
<tr><td><strong>Go. Monitor on.</strong> Pressure, pulse, oxygen saturation.</td><td>Numbers from now, not from half an hour ago.</td></tr>
<tr><td><strong>Check the circuit.</strong></td><td>Air embolism, hemolysis, and a dialyzer reaction also cause chest pain. Each one forbids returning the blood.</td></tr>
<tr><td><strong>12-lead ECG within 10 minutes.</strong></td><td>The American chest pain guideline sets this time.[[chestpain2021]] Compare it with the last one. Many patients on dialysis have an old abnormal tracing.</td></tr>
<tr><td><strong>Follow the chest pain protocol.</strong></td><td>Usually fluid removal is stopped, and oxygen is given <em>if saturation is low</em>. Aspirin and nitrate only by order: check allergy, bleeding, and pressure first.</td></tr>
<tr><td><strong>Bring the defibrillator to the chair. Then call.</strong></td><td>Cardiac arrest was twice as common in the dialysis group of that study: 11% against 5%.[[herzog2007]]</td></tr>
</tbody></table></div>
<p><strong>The troponin trap.</strong> Troponin is a protein that leaks from injured heart muscle. In 670 patients on hemodialysis who had chest pain or breathlessness, 12% were having a heart attack. Of all the others, 97% still had a troponin T above the usual limit. One value separated the two groups poorly. The <em>change</em> after three hours separated them well.[[huang2016]] So never say &ldquo;his troponin is always high.&rdquo; That sentence is often true, and it can hide a heart attack. Say, &ldquo;His usual value is 60. Today it is 210. A second sample is due at eleven.&rdquo;</p>
<p><strong>A normal first ECG does not end the search.</strong> If the pain continues, the ECG is repeated and the patient goes to a hospital.</p>
<p><strong>In dialysis, ask less often &ldquo;Where does it hurt?&rdquo; and more often &ldquo;What is different today?&rdquo;</strong></p>
"""},
        {"id": "potassium", "nav": "Dangerous potassium", "tag": "Must not miss", "h2": "Potassium: the quiet emergency, and the ECG that may lie",
         "html": """
<p>Each heart cell is a small spring that must be pulled back before it can fire again. Potassium sets the pull. When potassium in the blood climbs, the spring is only half pulled. The signal moves slowly, then badly, then not at all. The picture has a limit: a spring wears out over years, while a heart can go from &ldquo;a little weak&rdquo; to silent within an hour.</p>
<p><strong>Who is at risk today?</strong> The patient who missed a session or cut it short. The first session after the long gap. A poorly working access. A recent transfusion, surgery, a crush injury, or bleeding in the gut. New tablets: some blood pressure medicines, trimethoprim, salt substitutes. The one who says that the legs feel heavy.</p>
<p><strong>What the ECG may show</strong>, often in this order but not always: tall pointed T waves, a long PR interval, a flat or absent P wave, a wide QRS, a slow rhythm, then a wave without shape, and arrest.</p>
<p><strong>Now the warning.</strong> In a study of 145 patients with kidney failure, tall T waves were as common with a normal potassium (33%) as with a high one (31%).[[green2013]] In another, of 90 hospital patients with a potassium of 6 or higher, the ECG was too insensitive to guide the treatment of stable patients.[[montague2008]] Both were small and looked back at records, but they agree. An abnormal ECG makes the danger greater. <strong>A normal ECG does not make a high potassium safe.</strong></p>
<div class="table-wrap"><table>
<thead><tr><th>Step</th><th>What it does, and what it does not do</th></tr></thead>
<tbody>
<tr><td><strong>Monitor and 12-lead ECG</strong></td><td>Shows danger if it is there. Cannot rule it out.</td></tr>
<tr><td><strong>Repeat the sample</strong></td><td>If the blood was hemolyzed, the value may be false. Never wait for the repeat when the ECG is abnormal.</td></tr>
<tr><td><strong>Intravenous calcium</strong>, by order set</td><td>Steadies the heart within minutes. <em>It does not lower potassium.</em> It wears off, and the ECG is repeated.</td></tr>
<tr><td><strong>Insulin with glucose, and inhaled salbutamol</strong>, by order set</td><td>Move potassium into the cells for some hours. Nothing has left the body.</td></tr>
<tr><td><strong>Dialysis</strong></td><td>Removes it. In a stable patient do not stop the session because the value is high.</td></tr>
</tbody></table></div>
<p><strong>The debt after insulin.</strong> In 221 treatments of high potassium with insulin, all in hospital patients on hemodialysis, glucose fell below 60 mg/dL in 29, or 13%. The fall came at a median of two hours and lasted about two more. The risk was higher in patients <em>without</em> diabetes and in those who started with a lower glucose.[[apel2014]] The kidneys help to clear insulin, so in kidney failure it stays longer. Check glucose for several hours, as your protocol states, and hand this job over by name if the patient moves.</p>
<p><strong>Dialysis is medicine with a dose.</strong> A very low potassium bath pulls quickly. In a large American review, patients who arrested were almost twice as likely to have been on a bath of 0 or 1 mEq/L (17.1% against 8.8%).[[karnik2001]] A later case-control study of 502 arrests found the same direction for a bath below 2 mEq/L.[[pun2011]] Both show an association; sicker patients may have been given the lower bath. So never change the bath on your own to &ldquo;pull harder.&rdquo; Ask which bath, for how long, and when to repeat the potassium.</p>
<p><strong>After dialysis</strong> the value rises again as potassium returns from the cells. A sample taken at the last minute looks better than the patient is. Ask when to repeat it.</p>
<p><strong>Three verbs: steady the heart, shift the potassium, remove it. Only the last one ends the emergency.</strong></p>
"""},
        {"id": "arrest", "nav": "Cardiac arrest", "tag": "Emergency", "h2": "Cardiac arrest in the chair: your hands are the first treatment",
         "html": """
<p>When a village house burns, the neighbors with buckets save more than the fire truck that comes from the city in twenty minutes. You are the neighbor. The ambulance is the truck. The picture has a limit: buckets may not be enough for a house, but good compressions truly keep a brain alive.</p>
<p><strong>The evidence for your hands.</strong> Researchers studied 398 cardiac arrests inside American dialysis clinics. Staff began compressions in 81% before the ambulance came, and put on a defibrillator in 52%. When staff started, the odds of leaving the hospital alive were three times higher, and so were the odds of leaving with a brain that worked well.[[pun2019]] This was an observational study. Staff may have started more often in people who were already more likely to live. But no other act in this module carries a stronger signal, and it needs no order.</p>
<p>In the same study two of every three first rhythms could <em>not</em> be shocked. This explains why compressions matter so much here. The defibrillator still goes on at once, because in the remaining third a shock is the treatment.</p>
<div class="table-wrap"><table>
<thead><tr><th>Order</th><th>In the dialysis chair</th></tr></thead>
<tbody>
<tr><td><strong>1. Recognize</strong></td><td>No response, no normal breathing, no pulse found within 10 seconds. If in doubt, start.</td></tr>
<tr><td><strong>2. Call and note the time</strong></td><td>Code, cart, defibrillator, oxygen.</td></tr>
<tr><td><strong>3. Flat, and compress</strong></td><td>Chair fully down and locked, with support under the back as your drill has shown. 100 to 120 a minute, 5 to 6 cm deep, full release. 30 compressions to 2 breaths with a bag and mask.</td></tr>
<tr><td><strong>4. Pads on</strong></td><td>Keep compressing while they go on. Hands off everything for the shock: patient, chair, lines, machine. Compress again immediately.</td></tr>
<tr><td><strong>5. One nurse for the circuit</strong></td><td>Fluid removal off. If air, hemolysis, or a dialyzer reaction is possible, clamp and do not return the blood. Otherwise return it quickly, or clamp and disconnect. <strong>Compressions do not wait for this.</strong></td></tr>
<tr><td><strong>6. Keep the needles in</strong></td><td>They are your fastest way into a vein. The team gives medicines by protocol.</td></tr>
<tr><td><strong>7. Say the likely causes aloud</strong></td><td>Potassium. Too much fluid removed. Bleeding under the blanket. Air. Heart attack. Low glucose.</td></tr>
</tbody></table></div>
<p><strong>Pauses kill quietly.</strong> Every stop lets the pressure in the heart&rsquo;s own arteries fall to nothing, and it takes several compressions to build it again. Keep each pause under 10 seconds. Change the person who compresses every two minutes, before that person asks.</p>
<p><strong>Pictures of a bad code:</strong> five people at the machine and none on the chest. A leader who is also compressing. Three nurses who all went for the cart. Eleven other patients with nobody watching. Give names to jobs: leader, chest, airway, defibrillator and medicines, circuit, recorder, <em>and one person for everyone else in the room</em>.</p>
<p><strong>If the pulse returns:</strong> 12-lead ECG, glucose, potassium, blood gas if you have it, and transfer. Do not restart dialysis unless the attending nephrologist decides. The family is told by someone who was there, in a chair, in a quiet place.</p>
<p><strong>What about a patient who has refused resuscitation?</strong> Follow a valid written decision and your country&rsquo;s law. It must be known before the emergency, visible to the team, and reviewed with the patient. If nobody can show it, start.</p>
<p>The numbers for compressions follow the American Heart Association guideline of 2025.[[aha2025bls]] Practice them on the chair that you really use: the site&rsquo;s <a href="resuscitation-lab.html">Resuscitation Lab</a> has the full course.</p>
<p><strong>Do not look for someone more qualified. For the first three minutes, it is you.</strong></p>
"""},
        {"id": "sepsis", "nav": "Sepsis", "tag": "Must not miss", "h2": "Sepsis: the shiver is the alarm, not the temperature",
         "html": """
<p>One termite on a table means a nest behind the wall. A single shiver in a patient with a catheter deserves the same respect. The picture has a limit: termites work for months, while bacteria in the blood can bring a patient down between lunch and dinner.</p>
<p><strong>What sepsis is.</strong> An infection makes the body&rsquo;s own defense harm its organs. Vessels open and leak, pressure falls, and blood no longer reaches the brain, the gut, and the skin. The germ starts it. The response does much of the damage. This is why a patient can be dying with a temperature of 36.8 &deg;C.</p>
<p><strong>How large is the risk?</strong> In American surveillance from 2017 to 2020, bloodstream infection with <em>Staphylococcus aureus</em> was about 100 times more common in people on hemodialysis than in other adults: 4,248 against 42 per 100,000 person-years. A catheter carried about six times the rate of a fistula.[[rha2023]] The catheter is a road through the skin into the heart, and three times a week we open its gate.</p>
<div class="table-wrap"><table>
<thead><tr><th>Easy to miss in dialysis</th><th>Why</th></tr></thead>
<tbody>
<tr><td><strong>Normal temperature</strong></td><td>Many patients are cool at baseline, and cool dialysate lowers it further. Compare with <em>this</em> patient&rsquo;s own number.</td></tr>
<tr><td><strong>Low pressure</strong></td><td>It is blamed on fluid removal. Fluid removal does not cause shivering.</td></tr>
<tr><td><strong>Fast breathing</strong></td><td>It is blamed on fluid in the lungs or on anxiety. Count it for 30 seconds.</td></tr>
<tr><td><strong>&ldquo;Not himself&rdquo;</strong></td><td>Confusion may be the first organ to speak.</td></tr>
<tr><td><strong>No urine to watch</strong></td><td>A classic sign is missing in most of your patients. Look at the skin, the mind, and the breathing.</td></tr>
</tbody></table></div>
<p><strong>What you do.</strong> Airway, breathing, circulation. Stop fluid removal if the pressure is low. Look at the access: redness, pus, pain, swelling, a cuff that shows. Draw the ordered cultures before the first antibiotic, from the sites your protocol names, usually the catheter hub or the circuit. Protect the arm veins. Call. The first antibiotic follows without delay, and within the hour when the patient looks septic. If a culture is difficult and the patient is failing, treatment does not wait for it.</p>
<p><strong>End dialysis and transfer</strong> when pressure is low, thinking is changed, or breathing is fast. Fluid, antibiotics, oxygen, and a search for the source belong together. Ask the physician how much fluid may be given. A patient without urine can be both dry in the vessels and full in the lungs, so fluid is given in portions with a look after each one, and not refused by habit.</p>
<p><strong>Then lift your head and look around the room.</strong> Is anyone else shivering? Two patients with chills in one shift is not bad luck. It may be the water, the concentrate, a multi-dose vial, or the dialyzers. Follow the cluster protocol: stop the affected treatments, hold new starts, do not return the blood until the attending nephrologist advises, keep the samples and the dialyzers, and call the medical director.</p>
<p><strong>What dialysis does to lactate.</strong> Lactate is a blood test used to judge sepsis. It is read together with the time of the last session and the whole patient. One normal value after dialysis does not cancel a sick face.</p>
<p><strong>In your unit, say &ldquo;chills with a catheter&rdquo; in the same tone in which you would say &ldquo;chest pain.&rdquo;</strong></p>
"""},
    ],
    "case": {
        "title": "the quiet Monday",
        "html": """
<p><em>This case is invented for teaching. The values are illustrative and are not targets.</em></p>
<p>It is Monday, first shift. Mr. Rogelio Aquino, 64, has diabetes and a tunneled catheter. He missed Friday because of a flooded road, so his last dialysis was Wednesday. He is 5.1 kg above his target weight. He walks in slowly and sits down without his usual joke. &ldquo;My legs are heavy,&rdquo; he says. Blood pressure 158/86, pulse 46 and regular, oxygen saturation 95%, temperature 36.6 &deg;C. He is not in pain. The unit is full, and the next patient is already waiting. A colleague says, &ldquo;Just connect him. Dialysis will fix it.&rdquo;</p>
""",
        "acte": {
            "Assess": "Three signs point the same way: five days without dialysis, heavy legs, and a slow pulse. Treat this as high potassium until proven otherwise. Do it at the same time: monitor on, 12-lead ECG, defibrillator beside the chair, glucose, blood for potassium. Look at the P waves and the width of the QRS. Ask about chest pain, breathlessness, new tablets, and salt substitutes. Look at the catheter, and ask about chills. A slow pulse has other causes too: beta-blockers, digoxin, a heart attack.",
            "Communicate": "&ldquo;Mr. Aquino, 64, last dialysis Wednesday. Heavy legs, pulse 46. The ECG shows wide QRS and I cannot see P waves; his last one was narrow. Pressure 158 over 86, awake, glucose 142. Potassium is on its way to the laboratory, and I am not waiting for it. I am asking for the high potassium order set now, for you to come, and for the bath and time you want.&rdquo;",
            "Teach": "During the event use short, true sentences: &ldquo;Your potassium is probably too high. It makes the heart slow. We are giving a medicine that protects the heart, and dialysis will take the potassium out. I am staying here.&rdquo; Days later, make a storm plan with him: whom to call when the road floods, which foods to stop on the first missed day, and which signs mean a hospital and not a wait.",
            "Escalate": "No pulse or no response: start compressions. Pressure falling, fainting, chest pain, or a pulse still slower: emergency team and pacing or arrest protocol, by the physician. After insulin: a named person checks glucose for hours. He is not sent home after a good session until the ECG has been repeated and the physician has decided about observation.",
        },
        "task": "Write what each of four nurses does in the first three minutes. Then find the job that nobody has.",
    },
    "quiz": [
        _q(2, "A patient suddenly looks gray and stops talking in mid-sentence. What is the first thing you do?",
           ("Go to the patient and check the response", "Response, breathing, and pulse decide everything that follows. All else can be done by others."),
           [("Silence the machine alarm and read the venous pressure", "The machine is checked in the same minute, but after the person."),
            ("Telephone the physician with the last recorded blood pressure", "An old value does not describe a patient who has just changed."),
            ("Open the chart to look for a history of fainting spells", "The history is useful later. It delays the first check.")],
           O1, []),
        _q(0, "Why is glucose checked together with the vital signs in any sudden change?",
           ("Low glucose can imitate many emergencies", "It can look like a stroke, a seizure, or agitation, and it is found with one drop of blood."),
           [("High glucose is the most frequent cause of sudden death on dialysis", "This is not supported by evidence."),
            ("The dialysis machine needs the glucose value to adjust fluid removal", "The machine does not use a glucose value."),
            ("A normal result proves that the brain is healthy and nothing more is needed", "A normal glucose with confusion means that you must look for a stroke, seizure, toxicity, or infection.")],
           O1, []),
        _q(3, "In the American register study, what share of dialysis patients with a heart attack arrived <em>without</em> chest pain?",
           ("More than half", "Only 44% had chest pain, against 68% of patients not on dialysis."),
           [("Fewer than one in twenty, as in other adults", "Absent pain was far more frequent than this."),
            ("About one in ten, nearly all of them with diabetes", "The share was much higher and was not limited to diabetes."),
            ("None, because pain was needed to enter the register", "Entry did not depend on pain.")],
           O3, ["herzog2007"]),
        _q(1, "A patient on hemodialysis has jaw pain. The first troponin is above the laboratory limit. What is the best reading?",
           ("Compare it with a second sample", "In dialysis one value is often high. The change over hours, with the ECG and the symptoms, separates a new injury from an old pattern."),
           [("It proves a heart attack, so an ECG is not needed any more", "Most patients without a heart attack in the study were also above the limit."),
            ("It means nothing, because troponin is always high on dialysis", "A rise from the patient&rsquo;s own usual value means a great deal."),
            ("It should be repeated next month with the routine laboratory tests", "The second sample is due within hours, by the receiving team.")],
           O3, ["huang2016"]),
        _q(2, "Potassium is 7.1 mEq/L in a non-hemolyzed sample. The ECG is normal and the patient feels well. What do you conclude?",
           ("The patient is still in danger", "The ECG misses many high values. The value, the trend, and the patient decide."),
           [("The laboratory result must be wrong, because the T waves are flat", "A normal ECG does not disprove a high potassium."),
            ("Treatment can wait until the usual session on Wednesday", "A value like this needs a physician now."),
            ("Calcium is needed first in order to lower the potassium", "Calcium protects the heart. It does not lower potassium.")],
           O4, ["montague2008", "green2013"]),
        _q(0, "A patient received insulin with glucose for high potassium at 08:00. When is low glucose most likely to be found?",
           ("Around 10:00", "In 221 treatments, glucose fell at a median of two hours after insulin and stayed low for about two more."),
           [("Within the first five minutes only", "Early checks alone would miss most of the episodes."),
            ("Only after the next meal is delayed to the evening", "Most episodes come much earlier."),
            ("Never, if the patient does not have diabetes", "Patients without diabetes had a higher risk.")],
           O4, ["apel2014"]),
        _q(3, "What did staff-started compressions show in 398 arrests inside dialysis clinics?",
           ("About three times the odds of survival", "Odds of leaving the hospital, and of a good brain outcome, were about three times higher. The study was observational."),
           [("No benefit, because most rhythms could not be shocked", "Compressions matter most when a shock is not possible."),
            ("Benefit only when a physician was present in the clinic", "The benefit was linked to staff starting before the ambulance arrived."),
            ("Harm, because the blood was not returned before compressions", "This was not found. Compressions do not wait for the circuit.")],
           O5, ["pun2019"]),
        _q(1, "Two patients on the same shift begin to shiver within twenty minutes. What does this suggest?",
           ("A shared source", "Water, concentrate, a shared vial, or dialyzers. Follow the cluster protocol and call the medical director."),
           [("A room that is too cold for older patients", "A cold room is easy to check and must not end the search."),
            ("Two unrelated catheter infections that happened together", "This is possible, but a shared cause must be excluded first because others may be at risk."),
            ("Anxiety in the second patient after watching the first", "This is a dangerous assumption.")],
           O7, []),
        _q(2, "A patient with a catheter has chills and a temperature of 36.9 &deg;C. Usual temperature is 35.9 &deg;C. What is correct?",
           ("Act as for a bloodstream infection", "It is one degree above this patient&rsquo;s own baseline, on cool dialysate, with chills and a catheter."),
           [("There is no fever, so continue and record the chills at the end", "Fever can be hidden in dialysis. Chills with a catheter are enough to act."),
            ("Raise the dialysate temperature and look again in an hour", "This may hide the sign and lose an hour."),
            ("Give a tablet for fever first and draw cultures if the chills return", "This hides the sign and delays the cultures.")],
           O7, ["rha2023"]),
    ],
    "reflect": "Think of the last emergency in your unit. Who was the first to notice, and how long did it take before that person said it aloud? What would have made it easier to speak one minute earlier?",
    "practice": {
        "intro": "With a preceptor, in your own unit, using its protocol and equipment:",
        "items": [
            "Performs the seven steps of the first minute on a colleague in a dialysis chair, aloud, in 60 seconds.",
            "Brings the defibrillator from its place to the farthest chair, and records the time.",
            "Lowers the chair that is really used, places the back support, and gives two minutes of compressions with feedback.",
            "Records a 12-lead ECG within 10 minutes of a simulated complaint, and finds the previous tracing for comparison.",
            "States for six emergencies whether the blood is returned or clamped, with the reason.",
            "Performs a face, arm, and speech check, and finds the time when the patient was last known to be well.",
            "Draws blood cultures from the sites named in the unit&rsquo;s protocol in a skills station.",
            "Gives a transfer handover in 60 seconds, and asks the listener to repeat the three most important points.",
        ],
    },
    "readings": [
        ["potassium-hyperkalemia-ckd.html", "Potassium from the kitchen to the emergency, with patient language you can use."],
        ["cardiac-rehab-ckd-post-mi.html", "What comes after a heart attack in a person with kidney disease."],
        ["heart-kidney-connection.html", "Why the heart and the kidneys fail together."],
    ],
    "calcs": ["calc-qsofa-sofa.html", "calc-nihss.html", "calc-gcs.html"],
    "external": [
        ("American Heart Association basic life support guideline, 2025", "https://doi.org/10.1161/CIR.0000000000001369"),
        ("American Heart Association and American Stroke Association acute ischemic stroke guideline, 2026", "https://doi.org/10.1161/STR.0000000000000513"),
        ("Surviving Sepsis Campaign guideline, 2026", "https://doi.org/10.1097/CCM.0000000000007075"),
    ],
    "terms": [
        ("Shockable rhythm", "A heart rhythm that a defibrillator can treat: ventricular fibrillation, or ventricular tachycardia without a pulse."),
        ("Pulseless electrical activity", "The monitor shows a rhythm, but there is no pulse. Compressions and the cause are the treatment. A shock does not help."),
        ("Troponin", "A heart muscle protein in the blood. In dialysis the change over hours says more than one value."),
        ("Last known well", "The last time that someone saw the patient without the new problem. It is not the time when the problem was found."),
        ("Status epilepticus", "A seizure that lasts more than five minutes, or seizures without waking between them."),
        ("Sepsis", "Organ damage caused by the body&rsquo;s own response to an infection."),
        ("Rigor", "Hard shivering that the patient cannot stop. In a patient with a catheter it suggests bacteria in the blood."),
        ("Cluster", "Two or more patients with the same sign, close in time or place."),
    ],
    "image": {"file": "renal-nursing-23-heart-brain-sepsis-emergencies",
              "alt": "A dialysis nurse checks the pulse and speaks to a pale patient in a dialysis chair while a colleague brings the defibrillator.",
              "purpose": "Show the first minute as calm teamwork: one nurse with the patient, one with the equipment.",
              "scene": "", "focal": "", "setting": "", "details": "", "exclusions": "", "archetype": "", "reviewer": ""},
    "flags": [
        "New module, not yet signed off. All cases, names, and patient values are invented and illustrative.",
        "The order of actions follows the signed emergency quick cards. The unit&rsquo;s own protocol comes first.",
        "No drug doses are given. Calcium, insulin, aspirin, nitrate, and seizure medicines are by order set only.",
        "Studies of dialysate potassium and arrest are observational. Sicker patients may have been given the lower bath.",
        "The survival result for staff-started compressions is an association from a registry, not a trial.",
    ],
    "crosswalk": {
        "ph": "Philippine dialysis nurse training: recognition and first response to intradialytic emergencies, basic life support, and referral",
        "anna": "Hemodialysis: complications and emergencies, cardiovascular and neurologic care, infection",
        "edtna": "Hemodialysis care: acute complications and emergency response",
        "nncc": "Hemodialysis: complications, emergency management, and infection control",
    },
}
