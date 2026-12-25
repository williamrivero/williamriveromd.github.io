# -*- coding: utf-8 -*-
# Module 19 (Dec 25 2026): fluid, blood pressure, and target weight at the hemodialysis chair.
# Module 5 of the independent Hemodialysis Nursing track (Dr. Rivero, Dec 25 2026: comprehensive, international standard).
# Base sections: the model, why it matters, the organs, the examination, the rate. m19_x.py: weight gain, measuring pressure,
# falling and rising pressure, the review, the tools, special situations, standards. m19_x2.py: worked cases and the fluid round.
# Builds on Module 6 (target weight basics) and Module 9 (first actions in a hypotensive episode); does not repeat them.
MODULE = {
    "sub": "How to read the fluid in a patient you see three times a week, remove it at a speed the body can follow, and know when the number on the chart is wrong.",
    "desc": "Self-study module for hemodialysis nurses on fluid assessment, ultrafiltration rate, interdialytic weight gain, blood pressure measurement, intradialytic hypotension and hypertension, lung ultrasound and bioimpedance, and when to ask for a target weight review, with worked cases and a question bank.",
    "keywords": "target weight hemodialysis nurse, dry weight assessment, ultrafiltration rate calculation, interdialytic weight gain, intradialytic hypotension, intradialytic hypertension, lung ultrasound B-lines dialysis, bioimpedance dialysis, fluid assessment nursing, plasma refill",
    "objectives": [
        "Explain plasma refill and why ultrafiltration can drop the blood pressure of a patient who is still overloaded.",
        "Carry out a structured fluid assessment and state the limits of each finding.",
        "Calculate the ultrafiltration rate per kilogram, interpret it, and name the three ways to lower it.",
        "Teach the link between sodium, thirst, and weight gain, and recognize a weight gain that is too small.",
        "Measure blood pressure correctly around dialysis and explain why home readings add information.",
        "Interpret blood pressure that falls or rises during dialysis from its timing and pattern.",
        "Describe what lung ultrasound, bioimpedance, and blood volume monitoring can and cannot show.",
        "Recognize when a target weight needs review and present the evidence to the physician.",
    ],
    "sections": [
        {"id": "model", "nav": "The refill model", "tag": "Mental model", "h2": "A small tank fed by a large one",
         "html": """
<p>Picture a small kitchen sink standing beside a large rain barrel, joined by a narrow pipe. The dialysis machine can drain only the sink. As the sink empties, water seeps in from the barrel. Drain slowly and the sink stays nearly full while the barrel goes down. Drain fast and the sink runs dry, even though the barrel beside it is still full.</p>
<p>The sink is the plasma. The barrel is the interstitial fluid, the water that sits between the cells and shows itself as edema. The pipe is the capillary wall. The picture has a limit: a sink is rigid, but veins can tighten around a smaller volume and the heart can beat faster. Those reflexes buy time. They do not replace the missing water.</p>
<p>The sizes explain the danger. A lean 70 kg adult holds roughly 42 liters of water. About two thirds is inside the cells. Of the remaining 14 liters outside the cells, only about 3 liters is plasma. Yet a common fluid goal is 2 to 3 liters. <strong>The machine is asked to remove a volume about as large as the whole plasma space, and to do it in four hours.</strong> It is possible only because the plasma is refilled while it is being drained.</p>
<p><strong>What drives the refill.</strong> When water leaves the blood through the dialyzer, the proteins stay behind. Albumin becomes more concentrated and pulls harder on water in the tissues. At the same time the pressure inside the capillaries falls, so less water is pushed out. Both changes draw interstitial fluid into the blood. Nephrology calls this <strong>plasma refill</strong>.</p>
<div class="table-wrap"><table>
<thead><tr><th>What changes the refill</th><th>What you may see at the chair</th></tr></thead>
<tbody>
<tr><td>The patient carries plenty of extra interstitial fluid</td><td>Refill is quick. Early in the session the pressure often holds.</td></tr>
<tr><td>The patient is close to target weight</td><td>The barrel is nearly empty. Refill slows, and the last hour is the hardest.</td></tr>
<tr><td>Low albumin, inflammation, or sepsis</td><td>Less pull on tissue water, or leaky capillaries. Edema stays while the pressure drops.</td></tr>
<tr><td>Plasma sodium falls during treatment because the dialysate sodium is low for that patient</td><td>Water shifts into cells and away from the blood. Cramps and low pressure are more likely.</td></tr>
<tr><td>Ultrafiltration is faster than refill</td><td>Blood volume shrinks. Pulse rises first, if the patient can raise it. Pressure falls later.</td></tr>
</tbody></table></div>
<p><strong>Why pressure falls late.</strong> A healthy body can lose a good part of its blood volume before the pressure drops. The veins squeeze, the arteries narrow, and the heart speeds up. In many of your patients those reflexes are blunted: autonomic neuropathy from diabetes, a stiff left ventricle that cannot fill, a beta-blocker that holds the pulse at 60. For them the warning period is short. A normal reading at 14:00 does not mean the sink is full. It may mean the reflexes are still holding.</p>
<p><strong>The sentence to remember.</strong> Edema tells you about the barrel. Blood pressure during ultrafiltration tells you mostly about the sink. A swollen patient whose pressure crashes is not a contradiction. The pipe could not keep up.</p>
<p><strong>Low blood pressure during dialysis usually asks &ldquo;how fast?&rdquo; before it asks &ldquo;how much?&rdquo;</strong></p>
"""},
        {"id": "why", "nav": "Why it matters", "tag": "Pathophysiology", "h2": "Too much, too little, and the long weekend",
         "html": """
<p>Healthy kidneys adjust salt and water every minute. Dialysis does it in three bursts a week. Between bursts, everything the patient drinks beyond what still leaves as urine, stool, and sweat stays inside. So your patient lives on a saw-tooth: a slow climb, then a sudden drop.</p>
<p><strong>Too much fluid.</strong> Extra sodium and water stretch the blood vessels and the heart. Pressure rises. The left ventricle works against that load, thickens, and grows stiff. A stiff ventricle needs a higher filling pressure, and that pressure is passed back to the lungs. The patient first loses breath on the stairs, then lying flat, then sitting in your chair.</p>
<p>In 39,566 patients starting hemodialysis in 26 countries, those with fluid overload that persisted through the first year had a higher risk of death than those without it. The association held at every level of blood pressure. With a predialysis systolic below 130 mmHg the hazard ratio was 1.94.[[fo2017]] This was an observational study, and sicker patients gather more fluid, so it does not prove that the fluid caused the deaths. It does teach one thing you can use today: <strong>a normal blood pressure does not rule out fluid overload.</strong> In a failing heart it may be the reason the pressure is &ldquo;normal.&rdquo;</p>
<p><strong>Too little fluid.</strong> Below the true target the sink cannot refill. The patient cramps, yawns, vomits, or faints. Repeated drops reduce flow to the heart, brain, and gut, and to any kidney function that remains. The access can clot when pressure is low. And the patient learns to fear the treatment, comes late, and asks to finish early. That shortens the session, and a shorter session must run faster.</p>
<p><strong>The long gap.</strong> On a three-times-weekly schedule one gap lasts two days. In 32,065 United States patients, deaths were more frequent on the day after that long gap than on other days: 22.1 against 18.0 per 100 person-years. Admissions for heart failure showed a wider difference, 29.9 against 16.9.[[interval2011]] Fluid, potassium, and acid all build up over those days, so fluid is one plausible contributor and not the only one.</p>
<p>What this changes on your floor:</p>
<ul>
<li>Treat the first session after the long gap as the highest-risk session of the week. Look at the patient before you look at the machine.</li>
<li>Expect the largest gain that day. Plan the time and the rate before connection, not in the third hour.</li>
<li>When a patient misses that session, do not wait for the next scheduled slot. Call, ask about breathing, and tell the nephrologist.</li>
</ul>
<p>The KDIGO conference on volume in dialysis described the target weight as a narrow window. Set too low, it can bring hypotension and faster loss of the patient&rsquo;s own remaining kidney function. Set too high, it leaves chronic overload.[[flythe2020]] Neither side is the safe side.</p>
<p><strong>&ldquo;Leave a little extra to be safe&rdquo; is not a neutral choice. It is a decision that needs a reason, an owner, and a date for review.</strong></p>
"""},
        {"id": "organs", "nav": "Heart, brain, gut", "tag": "Pathophysiology", "h2": "What rapid fluid removal does to the organs",
         "html": """
<p>Think of a town whose water pressure drops every Monday, Wednesday, and Friday afternoon. The taps still run. But the houses at the end of the line go short, and after enough afternoons their pipes suffer. In the body, the houses at the end of the line are the inner wall of the heart, the deep white matter of the brain, the lining of the bowel, and the remaining nephrons. The picture has a limit: organs can adjust their own flow for a while, and houses cannot.</p>
<p><strong>The heart.</strong> The left ventricle feeds itself mainly while it relaxes. When filling falls and the pulse rises, relaxation time shortens and coronary flow drops, even with open coronary arteries. Parts of the wall then move poorly for a time. This is called <strong>myocardial stunning</strong>. In a study of 70 hemodialysis patients using heart ultrasound before and during treatment, 64% had it. Larger ultrafiltration volume and falls in blood pressure during dialysis were associated with it, and patients who had it were more likely to die over the next year.[[stunning2009]] The study was small and observational. It shows a link and a believable path. It does not prove that changing the rate prevents the deaths.</p>
<div class="table-wrap"><table>
<thead><tr><th>Organ under low flow</th><th>What the patient may tell you or show</th></tr></thead>
<tbody>
<tr><td>Heart</td><td>Chest tightness, new irregular pulse, breathlessness that worsens instead of easing as fluid comes off</td></tr>
<tr><td>Brain</td><td>Yawning, blurred vision, slowed answers, &ldquo;I feel far away,&rdquo; fainting; a foggy evening after dialysis</td></tr>
<tr><td>Gut</td><td>Nausea, belly cramps, an urgent need to pass stool. Severe or lasting pain can be bowel ischemia.</td></tr>
<tr><td>Muscle</td><td>Cramps in the calves, feet, or hands, most often near the end</td></tr>
<tr><td>Remaining kidney</td><td>Nothing on the day. Over months, the urine volume shrinks.</td></tr>
<tr><td>Access</td><td>Weaker thrill; clotting after a long low-pressure spell</td></tr>
</tbody></table></div>
<p><strong>Listen for the early words.</strong> Patients often feel a drop before the cuff shows it. A quiet patient who begins to yawn, asks for the fan, or stops talking is giving you a reading. Take the pressure then, not at the next half-hour.</p>
<p><strong>Ask about the evening.</strong> &ldquo;How long after dialysis until you feel like yourself again?&rdquo; An answer that lengthens over several weeks is a finding. It may point to a rate that is too fast, a target that is too low, or something else such as poor sleep, anemia, or low mood. Write it down and report the change.</p>
<p><strong>Chest pain, fainting, new confusion, a new irregular rhythm, or severe belly pain is not &ldquo;just the fluid.&rdquo; Stop ultrafiltration as your protocol directs, call for help, and stay with the patient.</strong></p>
"""},
        {"id": "finding", "nav": "Fluid assessment", "tag": "Core skill", "h2": "Finding the fluid: history, trend, then hands",
         "html": """
<p>A detective does not hang a case on one witness. One may be mistaken, and another arrives late. The case is made when separate witnesses agree. Fluid assessment works the same way. The picture has a limit: a detective may take weeks. You have about three minutes, so you need an order you can repeat.</p>
<p><strong>First, the story.</strong> Ask the same six questions at the start of each session:</p>
<ol>
<li><strong>Breathing.</strong> &ldquo;How many pillows did you use last night? Did you wake up short of breath?&rdquo;</li>
<li><strong>Swelling.</strong> &ldquo;Are your slippers, ring, or waistband tighter or looser?&rdquo;</li>
<li><strong>After the last session.</strong> &ldquo;Any cramps, dizziness, or fall when you got home? How long before you felt normal?&rdquo;</li>
<li><strong>Appetite.</strong> &ldquo;Are you eating as much as last month?&rdquo;</li>
<li><strong>Losses and illness.</strong> &ldquo;Any vomiting, diarrhea, fever, or hospital stay? How much urine do you still pass?&rdquo;</li>
<li><strong>Medicines.</strong> &ldquo;Which blood pressure medicines did you take today, and at what time?&rdquo;</li>
</ol>
<p><strong>Second, the trend.</strong> Open the last six to twelve treatment sheets. One session is a photograph. Twelve are a film. Look at the weight before and after, the gap from target, the pressure before, lowest, and after, and every cramp or stopped ultrafiltration.</p>
<p><strong>Third, your hands.</strong> Work from the neck down, in the same order each time.</p>
<div class="table-wrap"><table>
<thead><tr><th>Look for</th><th>How to read it, and how it can fool you</th></tr></thead>
<tbody>
<tr><td><strong>Breathing at rest and when flat.</strong> Count for a full minute. Check oxygen saturation.</td><td>Breathlessness that eases on sitting up suggests lung congestion. Pneumonia, anemia, acidosis, and a pleural or pericardial effusion can look alike.</td></tr>
<tr><td><strong>Neck veins.</strong> Trunk raised to about 45 degrees, head turned slightly away, good light.</td><td>Filling well above the collarbone suggests high right-sided pressure. A central vein narrowed by an old catheter, or right heart failure, gives the same picture at a normal fluid level. In a thick neck you may see nothing.</td></tr>
<tr><td><strong>Lung bases.</strong> Listen at the back, both sides, after a cough.</td><td>Crackles that stay after a cough raise suspicion. Clear lungs do not rule out lung water.</td></tr>
<tr><td><strong>Edema.</strong> Press over the shin for at least five seconds. In a patient who has been lying down, check the sacrum and the back of the thighs.</td><td>Edema on both sides suggests sodium and water excess, but amlodipine and similar medicines, low albumin, and vein disease also cause it. One swollen leg is a clot until shown otherwise. One swollen access arm suggests a central vein problem.</td></tr>
<tr><td><strong>Pressure and pulse,</strong> sitting, then standing when it is safe.</td><td>A fall on standing after dialysis can mean too much was removed. It can also be nerve damage from diabetes or a medicine taken that morning.</td></tr>
<tr><td><strong>The belly and the face.</strong></td><td>A growing abdomen or puffy lids may be fluid. Ascites from liver or heart disease will not leave quickly through the dialyzer.</td></tr>
</tbody></table></div>
<p><strong>How far to trust your hands.</strong> In a European trial of high-risk hemodialysis patients, 1,106 lung ultrasound studies were paired with listening to the chest and checking for edema. The two bedside signs, alone or together, matched the ultrasound picture very poorly. Crackles separated severe lung congestion from the rest only modestly, with an area under the curve of 0.68, where 0.5 is a coin toss and 1.0 is perfect. Edema scored 0.56 or lower.[[auscult2016]]</p>
<p>That is not a reason to stop examining. It is a reason to stop saying &ldquo;no edema, so dry.&rdquo; A positive finding deserves action. A negative one deserves humility. KDIGO conference participants still called the examination the mainstay, asked for edema, neck veins, and lung sounds to be included, and advised pairing it with trends in weight, pressure, and symptoms at least once a month.[[flythe2020]]</p>
<p><strong>No single sign decides. When story, trend, and hands point the same way, speak up. When they disagree, that disagreement is itself worth reporting.</strong></p>
"""},
        {"id": "rate", "nav": "Ultrafiltration rate", "tag": "Calculation", "h2": "Ultrafiltration rate: the same liters at a different speed",
         "html": """
<p>Three liters of water poured over a stair in four hours is a trickle. Poured in one hour, it can sweep someone off balance. Volume alone does not tell you which one your patient will meet. You need the time and the size of the person. The picture has a limit: patients of equal size do not tolerate the same rate. A weak heart lowers the limit.</p>
<p><strong>The calculation.</strong></p>
<p><strong>Ultrafiltration rate (mL/kg per hour) = total fluid to remove (mL) &divide; target weight (kg) &divide; treatment time (hours)</strong></p>
<p>Count everything that will be removed: the weight above target, plus the fluid you will give during treatment. That includes the saline used at connection and return, intravenous medicines, blood, food, and drinks.</p>
<p><strong>Worked example.</strong> Mrs. Reyes has a target weight of 50 kg. She arrives at 52.6 kg. Her unit counts 400 mL for saline, medicines, and a small drink. The numbers are illustrative.</p>
<div class="table-wrap"><table>
<thead><tr><th>Plan</th><th>What she would meet</th></tr></thead>
<tbody>
<tr><td>3,000 mL in 4 hours</td><td>3,000 &divide; 50 &divide; 4 = <strong>15 mL/kg per hour</strong></td></tr>
<tr><td>3,000 mL in 5 hours</td><td>3,000 &divide; 50 &divide; 5 = <strong>12 mL/kg per hour</strong></td></tr>
<tr><td>3,000 mL in 4 hours, but she asks to leave after 3 hours 30 minutes</td><td>If the machine is reset to finish on time, the rate for the whole session becomes about <strong>17 mL/kg per hour</strong>. If the change comes in the last hour, the rate for that hour is far higher.</td></tr>
<tr><td>The same 3,000 mL in 4 hours for an 80 kg patient</td><td>3,000 &divide; 80 &divide; 4 = <strong>about 9 mL/kg per hour</strong></td></tr>
</tbody></table></div>
<p>The same three liters is a different treatment in a small person. Many Filipino patients, and many older women anywhere, weigh 45 to 55 kg. In them an ordinary-looking goal can be a fast one.</p>
<p><strong>What the evidence shows.</strong></p>
<ul>
<li>In 1,846 patients from a United States trial, a rate above 13 mL/kg per hour was associated with a higher risk of death than a rate of 10 or below (hazard ratio 1.59).[[flythe2011]]</li>
<li>In 118,394 United States patients, a rate above 13 was associated with a 31% higher relative risk of death, and a rate above 10 with a 22% higher risk. In that group, 18.4% ran above 13.[[ufrassimon2016]]</li>
<li>Both studies are observational. Patients with fast rates differ in many ways, such as smaller size, shorter sessions, and larger gains. No randomized trial has shown that lowering the rate prevents death.</li>
</ul>
<p>For that reason international bodies differ in wording. The United Kingdom guideline recommends avoiding excessive rates by dealing with fluid gains, by reaching target in stages, or by adding treatment time, graded 1B.[[ukhd2019]] KDIGO conference participants wrote that a single limit for all patients at all times is likely inappropriate, and asked that the rate be considered often and weighed against symptoms, heart disease, and the harm of leaving fluid behind.[[flythe2020]] So <strong>13 is a flag, not a cliff, and 9 is not a guarantee.</strong></p>
<p><strong>Three ways to slow the rate.</strong></p>
<ol>
<li><strong>More time.</strong> A longer session today, or an extra one, as ordered. This is the only lever that lowers the rate without leaving fluid behind or asking the patient to drink less.</li>
<li><strong>Less to remove next time.</strong> Salt teaching works here. It cannot help the session in front of you.</li>
<li><strong>Less today, on purpose.</strong> The physician accepts a finish above target and sets a plan to reach it in stages. Without the plan, this is just untreated overload.</li>
</ol>
<p><strong>What you do.</strong> Calculate the rate before connecting. Compare it with the unit&rsquo;s limit and with this patient&rsquo;s last tolerated rate. If it is high, tell the physician and offer the options. Do not enter a high rate silently, and do not quietly remove less either.</p>
<p><strong>Write the rate per kilogram beside the fluid goal every session. A number nobody calculates is a risk nobody sees.</strong></p>
"""},
    ],
    "case": {
        "title": "the same target after a hospital stay",
        "html": """
<p><em>This case is invented for teaching. The values are illustrative and are not targets.</em></p>
<p>Mr. Ernesto Villanueva, 67, has had hemodialysis for four years. His target weight is 62 kg. He returns after 12 days in the hospital for pneumonia. The discharge note lists his antibiotics and says &ldquo;continue hemodialysis, same prescription.&rdquo; He arrives at 63.1 kg. His pressure is 172/94, when it used to be about 140/80. He says he feels weak, his trousers are loose, and he slept on three pillows. His ankles show only a trace of edema. The machine is ready with a fluid goal of 1.1 liters.</p>
""",
        "acte": {
            "Assess": "Put the pieces side by side. Loose trousers, 12 days of illness, and weakness suggest he has lost muscle and fat. Three pillows, a pressure far above his usual, and a weight still near the old number suggest fluid has taken the place of that lost tissue. Count his breathing rate, check oxygen saturation, look at the neck veins, listen to the lung bases, and check the sacrum, since he has been in bed. Trace ankle edema does not reassure you.",
            "Communicate": "Before connection, call the physician: &ldquo;Mr. Villanueva is back after 12 days with pneumonia. He is 1.1 kilograms above his old target, but his trousers are loose, he sleeps on three pillows, and his pressure is 172/94. I think he has lost real weight and that 62 is now too high. Can you see him before I set the goal?&rdquo; Report the exact findings, not only your conclusion.",
            "Teach": "Tell him why the number may change: &ldquo;You lost some muscle while you were sick. The scale cannot tell muscle from water. We may lower your target in small steps, so you breathe better without cramping.&rdquo; Ask him to report dizziness, cramps, or trouble breathing at once. Ask who cooks at home and how he is eating, and request a dietitian review.",
            "Escalate": "If he is breathless at rest, has low oxygen saturation, or cannot lie back in the chair, this is urgent. Keep him upright, start the unit&rsquo;s response, and call the physician now. Do not set a larger fluid goal on your own. If the new target is ordered in steps, write down what it is, who set it, and when it will be checked again.",
        },
        "task": "Write the call to the physician in five sentences or fewer. Then list the four findings you will record at each of his next three sessions to show whether the new target is right.",
    },
    "quiz": [
        {"stem": "A patient with pitting edema to the knees has a blood pressure of 86/50 two hours into treatment. A new nurse says, &ldquo;He can&rsquo;t be low. He is full of water.&rdquo; Which explanation is best?",
         "options": [
             ("Fluid was removed from the plasma faster than it could refill from the swollen tissues", True, "Ultrafiltration drains only the plasma. If refill cannot keep pace, blood volume falls although the tissues still hold excess fluid."),
             ("The edema proves there is plenty of fluid in his blood vessels, so the cuff reading must be wrong", False, "Recheck an unexpected reading, but edema and intradialytic hypotension often occur together."),
             ("He has already passed below his true target weight", False, "This is possible in a patient with no edema and late symptoms. With edema to the knees, speed is the likelier problem."),
             ("The dialysate has moved into the bloodstream and diluted his blood", False, "This does not explain the drop. The net movement of water in ultrafiltration is out of the blood."),
         ],
         "objective": "Explain plasma refill and why ultrafiltration can drop the blood pressure of a patient who is still overloaded.", "sources": ["flythe2020"], "flag": ""},
        {"stem": "What pulls fluid from the tissues into the blood during ultrafiltration?",
         "options": [
             ("The blood pump, which creates suction in the tissues", False, "The pump moves blood through the circuit. It does not act on the interstitial space."),
             ("Urea moving out of the blood", False, "Loss of urea from the plasma tends to move water into cells, which works against refill."),
             ("A higher concentration of plasma protein and a lower pressure inside the capillaries", True, "Proteins stay behind as water leaves, so their pull rises while the pressure pushing water out falls. Both favor refill."),
             ("A lower concentration of plasma protein and a higher pressure inside the capillaries", False, "A higher capillary pressure would push water out of the blood, not draw it in."),
         ],
         "objective": "Explain plasma refill and why ultrafiltration can drop the blood pressure of a patient who is still overloaded.", "sources": ["flythe2020"], "flag": ""},
        {"stem": "A patient&rsquo;s target weight is 48 kg. The total to be removed, including fluid given during treatment, is 2,400 mL over 4 hours. What is the ultrafiltration rate?",
         "options": [
             ("10 mL/kg per hour", False, "This would need about 1,920 mL over 4 hours."),
             ("12.5 mL/kg per hour", True, "2,400 divided by 48 is 50 mL/kg. Divided by 4 hours, it is 12.5 mL/kg per hour."),
             ("50 mL/kg per hour", False, "This is the volume per kilogram for the whole session. Divide by the hours."),
             ("600 mL/kg per hour", False, "600 is the hourly volume in mL. It has not been divided by body weight."),
         ],
         "objective": "Calculate the ultrafiltration rate per kilogram, interpret it, and name the three ways to lower it.", "sources": ["ufrassimon2016"], "flag": "Illustrative values."},
        {"stem": "The calculated rate is 15 mL/kg per hour in a 50 kg patient with heart failure who is breathless when lying flat. Which response is best?",
         "options": [
             ("Run it as calculated, because she needs the fluid off", False, "The need is real, but a fast rate in heart failure carries a risk that the physician should weigh first."),
             ("Enter a lower fluid goal yourself so that the rate falls below 13, start treatment, and mention it in the handover at the end of the shift", False, "Quietly leaving fluid in a breathless patient is unsafe, and changing the goal alone is outside your role."),
             ("Tell her to drink less and start treatment", False, "Teaching helps later sessions. It does not change today&rsquo;s rate."),
             ("Tell the physician the rate, her heart failure, and her breathlessness, and ask about a longer or an extra session", True, "More time removes the same fluid at a lower rate. The choice between options needs an order."),
         ],
         "objective": "Calculate the ultrafiltration rate per kilogram, interpret it, and name the three ways to lower it.", "sources": ["ufrassimon2016", "flythe2020", "ukhd2019"], "flag": "Rate limits and extra time are by unit protocol and physician order."},
        {"stem": "A colleague says, &ldquo;Studies prove that keeping the rate under 13 saves lives.&rdquo; Which reply is accurate?",
         "options": [
             ("Yes, randomized trials that assigned patients to rates above or below 13 showed fewer deaths and heart admissions in the slower group", False, "No randomized trial has shown that lowering the rate prevents death."),
             ("No, the rate has no relationship with outcomes", False, "Large studies do find an association between faster rates and death."),
             ("Large observational studies link rates above 13 with more deaths, but that is not proof, and risk does not start at exactly 13", True, "The association is consistent, but patients with fast rates differ in other ways. In one large study risk was also higher above 10."),
             ("Yes, but only in patients heavier than 80 kg", False, "The rate is already adjusted for weight. Smaller patients reach high rates more easily."),
         ],
         "objective": "Calculate the ultrafiltration rate per kilogram, interpret it, and name the three ways to lower it.", "sources": ["flythe2011", "ufrassimon2016", "flythe2020"], "flag": ""},
        {"stem": "A patient has clear lungs and no ankle edema. He sleeps on three pillows, and his blood pressure has climbed over two weeks. What should you conclude?",
         "options": [
             ("He is at his target weight, because clear lungs and dry ankles rule out overload", False, "Normal lung sounds and absent edema miss much of the lung congestion seen on ultrasound."),
             ("Fluid overload is still possible, and the pattern should be reported", True, "Crackles and edema match ultrasound lung water poorly. The history and the trend point the other way and deserve attention."),
             ("His breathlessness must be anxiety", False, "New need for extra pillows is a warning sign of congestion until assessed."),
             ("Wait for edema to appear before calling", False, "Waiting for a late and unreliable sign delays care."),
         ],
         "objective": "Carry out a structured fluid assessment and state the limits of each finding.", "sources": ["auscult2016", "flythe2020"], "flag": ""},
        {"stem": "You find raised neck veins and swelling of only the right arm in a patient with a right arm fistula and a past right neck catheter. What does this suggest first?",
         "options": [
             ("General fluid overload; increase the fluid goal for today&rsquo;s session", False, "Fluid overload swells both sides. One arm points to a local cause."),
             ("Low albumin", False, "Low albumin causes general edema, not swelling of one arm."),
             ("Normal swelling of a fistula arm", False, "A mature fistula arm should not stay swollen. This needs review."),
             ("A narrowed central vein on that side; report it for assessment", True, "Past catheters can narrow the central veins. High flow from the fistula then backs up into the arm and neck."),
         ],
         "objective": "Carry out a structured fluid assessment and state the limits of each finding.", "sources": ["flythe2020"], "flag": ""},
        {"stem": "Why does the first session after the two-day gap deserve extra care?",
         "options": [
             ("The machines are less reliable after a weekend", False, "Machine checks matter daily, but this is not what the studies describe."),
             ("Deaths and heart failure admissions are more frequent that day, and the fluid gain is often the largest", True, "In a large United States cohort both were more frequent on the day after the long gap. Fluid, potassium, and acid all build up over it."),
             ("Patients have usually fallen below target weight by then, so low pressure is expected as soon as treatment starts", False, "The opposite is usual. The gain is larger after a longer gap."),
             ("It matters only for patients who still pass urine", False, "Patients without urine output gather more fluid, not less."),
         ],
         "objective": "Explain plasma refill and why ultrafiltration can drop the blood pressure of a patient who is still overloaded.", "sources": ["interval2011"], "flag": ""},
        {"stem": "In the hospital-return case, Mr. Villanueva&rsquo;s weight is only 1.1 kg above his old target, yet he looks overloaded. Why?",
         "options": [
             ("The scale is certainly broken", False, "Check the scale if in doubt, but illness offers a better explanation."),
             ("His blood pressure medicines have made his muscles heavier than they were before admission", False, "Medicines do not explain loose trousers together with breathlessness lying flat."),
             ("He lost muscle and fat during the illness, and fluid filled the difference", True, "The scale adds flesh and water together. After an illness an unchanged weight can hide several liters of fluid."),
             ("One kilogram is always enough to cause breathlessness", False, "Most patients carry one kilogram above target without breathlessness. The true excess here is larger."),
         ],
         "objective": "Recognize when a target weight needs review and present the evidence to the physician.", "sources": ["flythe2020"], "flag": ""},
    ],
    "reflect": "Think of one patient whose target weight has not changed in six months. What has changed in that patient&rsquo;s body in the same time: appetite, muscle, illness, medicines, urine? Whose job was it to notice?",
    "practice": {
        "intro": "With a preceptor, at the chair, using your unit&rsquo;s forms and limits:",
        "items": [
            "Asks the six opening questions and records the answers in the patient&rsquo;s own words where they matter.",
            "Reviews the last six to twelve treatment sheets and states the trend in one sentence.",
            "Examines breathing, neck veins, lung bases, sacrum, shins, and standing pressure in a fixed order.",
            "Calculates the ultrafiltration rate per kilogram before connection and compares it with the unit limit.",
            "Prepares the patient correctly for a blood pressure reading and uses the right cuff size.",
            "Recognizes three patients who meet a trigger for target weight review and reports one of them in SBAR (Situation, Background, Assessment, Recommendation) format.",
            "Teaches one patient the salt and thirst link, and has the patient teach it back.",
            "Records what happened after a target weight change over the next three sessions.",
        ],
    },
    "readings": [
        ["fluid-management-dialysis.html", "The patient view of fluid and salt between sessions. Use it for teach-back."],
        ["intradialytic-hypotension.html", "Patterns of low blood pressure during dialysis in more depth."],
        ["iso-uf-sodium-uf-ramping.html", "Isolated ultrafiltration, sodium and fluid removal profiles: what they are and what the evidence supports."],
        ["sodium-salt-reduction-ckd.html", "Where salt hides in Filipino food, and how to cut it without losing flavor."],
    ],
    "calcs": ["calc-ufr-ceiling.html", "calc-idwg-fluid.html", "calc-dry-weight-estimator.html"],
    "external": [
        ("KDIGO Controversies Conference on blood pressure and volume management in dialysis (2020)", "https://doi.org/10.1016/j.kint.2020.01.046"),
        ("United Kingdom clinical practice guideline on hemodialysis (2019)", "https://doi.org/10.1186/s12882-019-1527-3"),
    ],
    "terms": [
        ("Plasma refill", "Movement of water from the tissues into the bloodstream while the dialyzer removes water from the blood."),
        ("Interstitial fluid", "The water between the cells, outside the blood vessels. Excess shows as edema."),
        ("Target weight", "The weight the team aims for at the end of a session. It is an estimate and can change from one treatment to another."),
        ("Ultrafiltration rate", "The speed of fluid removal, written in mL per kilogram of body weight per hour."),
        ("Myocardial stunning", "A temporary weakness in the movement of part of the heart wall after its blood supply falls."),
        ("Saw-tooth pattern", "The repeated climb and drop of fluid and waste between and during dialysis sessions."),
        ("Autonomic neuropathy", "Damage to the nerves that control pulse, blood vessels, and digestion. Common in long-standing diabetes."),
        ("Hazard ratio", "How often an event happens over time in one group compared with another. A value of 1 means no difference."),
    ],
    "image": {"file": "renal-nursing-19-fluid-blood-pressure",
              "alt": "A hemodialysis nurse kneels beside a seated patient and presses a thumb gently over the shin to check for edema, with the dialysis machine beside them.",
              "purpose": "Show fluid assessment as hands-on bedside work done at the patient&rsquo;s level.",
              "scene": "", "focal": "", "setting": "", "details": "", "exclusions": "", "archetype": "", "reviewer": ""},
    "flags": [
        "New module, not yet signed off. All cases, names, and patient values are invented and illustrative.",
        "Body water figures (about 42 liters total, 14 liters extracellular, 3 liters plasma for a lean 70 kg adult) are standard physiology teaching values and carry no citation.",
        "Ultrafiltration rate limits are not set here. 10 and 13 mL/kg per hour are reported as study cut-points; the unit limit and the physician&rsquo;s order govern.",
        "The United Kingdom guideline statements are paraphrased with their own grades. Reviewer to check the wording against the published text.",
    ],
    "crosswalk": {
        "ph": "Philippine dialysis nurse training: fluid assessment, target weight, intradialytic monitoring, and patient teaching within the nurse's scope",
        "anna": "Hemodialysis: fluid management, assessment, and complications of treatment",
        "edtna": "Hemodialysis care: fluid status, blood pressure, and patient education",
        "nncc": "Hemodialysis: adequacy of fluid removal and management of intradialytic problems",
    },
}


# Spread the keyed answers across positions A to D (rotation keeps each rationale with its option).
def _spread(items, start=0):
    for i, q in enumerate(items):
        k = (i + start) % 4
        q["options"] = q["options"][-k:] + q["options"][:-k] if k else q["options"]
_spread(MODULE["quiz"], 1)
