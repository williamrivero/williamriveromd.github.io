# -*- coding: utf-8 -*-
# Module 24 (Dec 26 2026): nutrition, anemia, bone health, and laboratory trends.
# Module 10 of the independent Hemodialysis Nursing track (Dr. Rivero, Dec 25 2026: comprehensive, international standard).
# Base sections: the month as a pattern, the tube, wasting, anemia, bone.
# m24_x.py: three months, timing, albumin, food at the chair, potassium, star fruit, phosphorus, poor response, bone danger, patterns, standards.
# m24_x2.py: worked cases and the monthly round.
# Module 3 holds the diet targets, the food swap table, and the medicine table; Module 4 of the track (monthly laboratory tests) holds the draw rules.


def _q(pos, stem, good, bad, objective, sources, flag=""):
    """good = (text, reason); bad = three (text, reason); pos = position of the correct option (0-3)."""
    opts = [(t, False, r) for t, r in bad]
    opts.insert(pos, (good[0], True, good[1]))
    return {"stem": stem, "options": opts, "objective": objective, "sources": sources, "flag": flag}


O1 = "Read three months of results as one pattern, and separate a real change from ordinary movement."
O2 = "Draw and time each sample so that the number describes the patient and not the tube."
O3 = "Recognize protein-energy wasting early, also when the laboratory numbers seem to improve."
O4 = "Protect food at the chair: who may eat, what to watch, and when a meal is not safe."
O5 = "Teach potassium and phosphorus with the family&rsquo;s own dishes, and name the foods that are truly dangerous."
O6 = "Follow anemia beyond the dose, and look for the cause when treatment stops working."
O7 = "Follow calcium, phosphorus, and parathyroid hormone as one system, and recognize hungry bone and calciphylaxis."
O8 = "Present a month of results as one clear question with a plan, to the physician and to the patient."

MODULE = {
    "sub": "How to read three months of results together, find the patient who is quietly wasting, and turn numbers into food, questions, and action.",
    "desc": "Self-study module for hemodialysis nurses on nutrition, anemia, mineral and bone disorder, correct blood sampling, and laboratory trends, with protein-energy wasting, food during dialysis, potassium and phosphorus in Filipino meals, star fruit poisoning, worked cases, and a question bank.",
    "keywords": "dialysis nutrition nurse, protein-energy wasting hemodialysis, dialysis lab trends, anemia hemodialysis nursing, phosphorus Filipino diet dialysis, star fruit dialysis, calciphylaxis nurse, hungry bone syndrome, blood sampling hemodialysis",
    "objectives": [O1, O2, O3, O4, O5, O6, O7, O8],
    "sections": [
        {"id": "model", "nav": "One patient, one page", "tag": "Mental model", "h2": "The results are one story, told by twelve narrators",
         "html": """
<p>Ask twelve relatives what happened at a wedding. One saw the food, one saw the rain, one saw the quarrel. Each is honest, and none has the whole story. A monthly laboratory sheet is that family. Hemoglobin, phosphorus, albumin, potassium, and creatinine each saw one part of the patient&rsquo;s month. The picture has a limit: relatives may lie, while a result is only as wrong as the tube, the hour, or the question.</p>
<p>Many units read the sheet from top to bottom and mark the abnormal values. This finds the loud problems. It misses the most dangerous one, because <strong>a patient who is slowly starving can have a sheet that looks better every month</strong>. Potassium falls. Phosphorus falls. Even the dialysis dose may rise. Nobody marks good news.</p>
<p>So read in a different order:</p>
<div class="table-wrap"><table>
<thead><tr><th>First ask</th><th>Which numbers answer</th></tr></thead>
<tbody>
<tr><td><strong>1. Can I trust the tube?</strong></td><td>Hemolysis, hour, day of the week, saline in the line</td></tr>
<tr><td><strong>2. Is the patient eating?</strong></td><td>Appetite, body weight without fluid, predialysis creatinine and urea, phosphorus, albumin</td></tr>
<tr><td><strong>3. Is there inflammation?</strong></td><td>C-reactive protein (CRP), ferritin, albumin, the catheter, the feet, the teeth</td></tr>
<tr><td><strong>4. Is blood being made, and kept?</strong></td><td>Hemoglobin, transferrin saturation (TSAT), ferritin, stool color, clotted circuits</td></tr>
<tr><td><strong>5. What are the bones and vessels living in?</strong></td><td>Calcium, phosphorus, parathyroid hormone (PTH), alkaline phosphatase</td></tr>
<tr><td><strong>6. Is the treatment reaching the patient?</strong></td><td>Dialysis dose, minutes delivered, missed sessions, tablets actually swallowed</td></tr>
</tbody></table></div>
<p><strong>Why the nurse reads it best.</strong> The physician may see the sheet once a month. The dietitian may cover several units. You see the lunch box, the loose ring, the new belt hole, and the full binder bottle. A phosphorus of 7.2 is a number. A phosphorus of 7.2 in a man who lost his job and now eats instant noodles twice a day is a diagnosis.</p>
<p><strong>Remember what most of these numbers are.</strong> They are surrogates, which means that they stand in for something else. A better phosphorus is not yet a longer life, and a better hemoglobin is not yet a better day. We follow them because they warn us, not because the patient can feel them.</p>
<p>The targets by stage, the food swap table, and the medicine table are in <a href="nephrology-nursing-03-ckd-complications-nutrition-medicines.html">the module on complications, nutrition, and medicines</a>. The rules for each routine test are in <a href="nephrology-nursing-09-hd-session-complication-response.html">the module on the hemodialysis session</a>. This module teaches you to put them together.</p>
<p><strong>Do not ask only, &ldquo;Which value is abnormal?&rdquo; Ask, &ldquo;What happened to this person in the last month?&rdquo;</strong></p>
"""},
        {"id": "sampling", "nav": "The honest tube", "tag": "Core skill", "h2": "A wrong tube gives a wrong treatment",
         "html": """
<p>A tailor who measures over a thick jacket will cut a coat that does not fit, however good the cloth is. The blood tube is your measuring tape. The picture has a limit: a bad coat can be sewn again, while a false potassium may already have sent someone to the emergency room.</p>
<p>Here are the errors that nurses meet most often, and the treatment mistake that each one can cause:</p>
<div class="table-wrap"><table>
<thead><tr><th>What happened to the tube</th><th>What the number does, and the mistake that follows</th></tr></thead>
<tbody>
<tr><td><strong>Saline or heparin in the needle or line</strong></td><td>Everything is diluted. Hemoglobin and urea look low. Someone may raise the anemia medicine, or miss a poor dialysis dose.</td></tr>
<tr><td><strong>Catheter lock not discarded</strong></td><td>Dilution again, and clotting tests that make no sense.</td></tr>
<tr><td><strong>Hemolysis:</strong> hard pull on a syringe, shaking, a long wait</td><td>Red cells break and spill. Potassium and phosphorus look high. The bath is lowered for a patient who did not need it.</td></tr>
<tr><td><strong>Fist opening and closing under a tight band</strong></td><td>Potassium leaves the working muscle. It looks high.</td></tr>
<tr><td><strong>Tube filled from another tube, or in the wrong order</strong></td><td>Potassium salt in some tubes raises potassium and lowers calcium together. Think of this when both change on the same day.</td></tr>
<tr><td><strong>Bicarbonate tube left open or half full</strong></td><td>The value falls. The patient is treated for an acid problem that happened on the counter.</td></tr>
<tr><td><strong>Post-dialysis urea drawn at full pump speed</strong></td><td>Cleaned blood that has just returned mixes into the sample. Urea looks too low, and the dialysis dose looks better than it is.</td></tr>
<tr><td><strong>Label written later, at the desk</strong></td><td>The result is correct. It belongs to somebody else.</td></tr>
</tbody></table></div>
<p><strong>The post-dialysis sample has one purpose:</strong> to show what is left in the patient, not what is in the line. So fluid removal goes off, and the pump is slowed or the dialysate is stopped, exactly as your unit&rsquo;s method says, before you draw. The method must be the same every month. If the method changes, the trend breaks, although the patient has not changed.</p>
<p><strong>Three habits that cost nothing:</strong></p>
<ul>
<li>Look at the tube after it has settled. Pink or red serum is a message.</li>
<li>Write on the form what the laboratory cannot see: catheter, difficult draw, transfusion yesterday, iron last session.</li>
<li>When a value does not fit the patient, say so, and repeat it. But treat a dangerous potassium as real while you wait.</li>
</ul>
<p><strong>A result that surprises you deserves two questions: &ldquo;Is the patient sick?&rdquo; and &ldquo;Was the tube sick?&rdquo; Ask them in this order.</strong></p>
"""},
        {"id": "wasting", "nav": "Protein-energy wasting", "tag": "Must not miss", "h2": "Protein-energy wasting: the house that is burned for firewood",
         "html": """
<p>In a long, hard winter a family first burns the wood outside. Then the chairs. Then the floor. From the road, the house still stands, and there is smoke from the chimney, so the neighbors think that all is well. This is protein-energy wasting (PEW). The body burns its own muscle to stay alive. The picture has a limit: a family knows that it is burning the floor. Your patient often does not.</p>
<p><strong>It is not only &ldquo;eating too little.&rdquo;</strong> An international expert panel chose this name because food is only one part. The panel looks at three things together: low blood markers such as albumin, reduced body weight or fat with low intake, and reduced muscle.[[pew2008]] In dialysis several fires burn at once:</p>
<ul>
<li>poor appetite, nausea, a dry mouth, bad teeth, food without salt or taste;</li>
<li>amino acids lost into the dialysate at each session;</li>
<li>inflammation, which breaks down muscle <em>even when the patient eats</em>;</li>
<li>acid in the blood, long hours without moving, hospital stays;</li>
<li>old rules that no longer apply: &ldquo;They told me that meat is bad for my kidneys.&rdquo;</li>
<li>money, distance, and grief.</li>
</ul>
<p><strong>How common is it?</strong> A meta-analysis combined 90 studies from 34 countries with 16,434 patients on dialysis. In the middle half of these studies, between 28% and 54% of patients had PEW.[[pew2018]] The studies used screening scores, and results differed widely between regions. For your unit this means that in a room of twelve chairs, three to six people may be burning the floor.</p>
<div class="table-wrap"><table>
<thead><tr><th>What you can see at the chair</th><th>What it may mean</th></tr></thead>
<tbody>
<tr><td><strong>Ring turns, watch slides, belt has a new hole</strong></td><td>Loss that the scale may hide</td></tr>
<tr><td><strong>Hollow temples, sharp shoulder, flat thigh</strong></td><td>Muscle loss. Look at the same places each month.</td></tr>
<tr><td><strong>Pushes with both arms to stand up</strong></td><td>Weak thighs, and a risk of falling</td></tr>
<tr><td><strong>&ldquo;I am full after three spoons&rdquo;</strong></td><td>Slow stomach, constipation, fluid, low mood, too many tablets before the meal</td></tr>
<tr><td><strong>Small weight gain between sessions, month after month</strong></td><td>Praised as discipline. It may be an empty plate.</td></tr>
<tr><td><strong>Pressure rises while weight stays the same</strong></td><td>Muscle has gone, and fluid has taken its place. The target weight is now too high.</td></tr>
</tbody></table></div>
<p><strong>The last line kills.</strong> A scale cannot tell water from muscle. If a patient loses 2 kg of muscle and you keep the old target, you leave 2 kg of fluid behind at every session. The first sign may be breathlessness at night. So a patient who eats badly needs a new look at the target weight, not only a dietitian. The method is in <a href="nephrology-nursing-19-fluid-blood-pressure-target-weight.html">Fluid, Blood Pressure, and Target Weight</a>.</p>
<p><strong>What you do.</strong> Screen as your unit has agreed. Ask the one-minute food question: &ldquo;Tell me everything you ate yesterday, from waking up.&rdquo; Look in the mouth. Report infection, vomiting, constipation, and low mood. Refer to the dietitian <em>with your observations</em>. Then ask again in two weeks, and not in three months.</p>
<p><strong>Weight tells you how heavy the patient is. Only your eyes and hands tell you what the weight is made of.</strong></p>
"""},
        {"id": "anemia", "nav": "Anemia as a balance", "tag": "Pathophysiology", "h2": "Hemoglobin is a bank account, not a grade",
         "html": """
<p>Think of a small bank account. Every day some money comes in, and some goes out. The balance today tells you almost nothing about tomorrow until you know both streams. Hemoglobin is the balance. The bone marrow pays in. Bleeding, clotted circuits, blood tests, and short-lived red cells take out. The picture has a limit: a bank tells you about each payment, while the body sends you only the balance, weeks late.</p>
<p><strong>Why the answer comes so late.</strong> A red cell takes about a week or more to grow in the marrow and then lives for months, although not as long in kidney failure as in health. So a dose changed today is first seen clearly after several weeks. A nurse who understands this delay prevents the most common mistake in anemia care: <strong>changing the dose again before the first change has arrived</strong>. Then hemoglobin swings like a hammock, too low in March and too high in June.</p>
<div class="table-wrap"><table>
<thead><tr><th>Paid in</th><th>Taken out</th></tr></thead>
<tbody>
<tr><td>Erythropoietin, natural or injected as an erythropoiesis-stimulating agent (ESA)</td><td>Blood left in the dialyzer and lines after a poor rinse-back or a clot</td></tr>
<tr><td>Iron that the marrow can reach</td><td>Bleeding from needle sites, gut, uterus, or gums</td></tr>
<tr><td>Vitamin B12, folate, protein, energy</td><td>Blood drawn for tests</td></tr>
<tr><td>A quiet body without inflammation</td><td>Red cells that die early: uremia, hemolysis, some medicines</td></tr>
</tbody></table></div>
<p><strong>What the iron numbers mean together.</strong> Ferritin tells you about the store. TSAT tells you how much iron is on the road to the marrow. Inflammation closes the store from inside: ferritin is high, TSAT is low, and the marrow is hungry in front of a full warehouse.</p>
<p>The KDIGO 2026 guideline gives the numbers at which iron and ESAs are considered and stopped, and they are in the monthly laboratory table.[[anemia2026]] In the largest randomized trial of iron on hemodialysis, 2,141 patients received either regular monthly iron, held when ferritin was above 700 micrograms per liter or TSAT was 40% or higher, or iron only when the values were low. Deaths and serious heart events together occurred in 29.3% against 32.3%, and the regular group needed less ESA.[[pivotal2019]]</p>
<p><strong>Draw iron tests at an honest time.</strong> Iron given at the last session can make the iron tests look rich. Ask your laboratory and physician how long to wait after a dose, and write the date of the last iron on the form.</p>
<p><strong>What the patient feels is also a result.</strong> Hemoglobin 9.6 in a man who climbs his stairs is not the same as 9.6 in a man who now rests on the third step. Ask about stairs, breath, chest pain, sleep, and dizziness, and write the answer beside the number.</p>
<p><strong>A falling hemoglobin asks two questions: &ldquo;Why is less coming in?&rdquo; and &ldquo;Where is it going out?&rdquo; Many teams ask only the first.</strong></p>
"""},
        {"id": "bone", "nav": "Bone and mineral", "tag": "Pathophysiology", "h2": "Calcium, phosphorus, and PTH: three people on one seesaw",
         "html": """
<p>Three children stand on one long board. When one moves, the others must move too. Look at only one child, and the movement makes no sense. The picture has a limit: children fall in a second, while bones and vessels show the fall after years.</p>
<p><strong>The chain, in five steps.</strong> The failing kidney cannot throw out phosphorus. It also makes less active vitamin D, so the gut takes up less calcium. The parathyroid glands, four small organs in the neck, sense this and send more parathyroid hormone (PTH). PTH pulls calcium and phosphorus out of the bone. After years the glands grow, and some no longer listen. The whole picture is called mineral and bone disorder, or CKD-MBD, because it harms bone <em>and</em> blood vessels.</p>
<div class="table-wrap"><table>
<thead><tr><th>You see</th><th>Think, and check</th></tr></thead>
<tbody>
<tr><td><strong>Phosphorus high, PTH rising</strong></td><td>Food additives, binder not with the meal, short sessions. Also bone that is breaking down.</td></tr>
<tr><td><strong>Calcium high</strong></td><td>Calcium tablets, active vitamin D, calcium in the bath, glands that no longer listen. Ask about constipation, thirst, confusion.</td></tr>
<tr><td><strong>Calcium low</strong></td><td>Calcimimetic, recent neck surgery, low vitamin D. Ask about tingling around the mouth, cramps. A low calcium can disturb the heart rhythm.</td></tr>
<tr><td><strong>PTH very low</strong></td><td>Often too much treatment. The bone sleeps, does not repair itself, and cannot take up calcium.</td></tr>
<tr><td><strong>Alkaline phosphatase rising with PTH</strong></td><td>Bone turnover is fast. Report bone pain and fractures.</td></tr>
</tbody></table></div>
<p><strong>One PTH value decides nothing.</strong> PTH moves from day to day, and laboratories use different methods, so results from two laboratories cannot be compared. The KDIGO 2017 guideline suggests keeping PTH at about two to nine times the upper normal limit of the assay, and it asks us to act on a <em>trend</em> in either direction.[[mbd2017]] So the most useful thing that you can bring is not the last value. It is the last four, from the same laboratory.</p>
<p><strong>Calcium and albumin.</strong> Part of the calcium in blood travels on albumin. When albumin is low, total calcium looks low too. Your physician may correct the value or ask for ionized calcium, which is the active part. Draw ionized calcium as the laboratory asks, because air changes it.</p>
<p><strong>How strong is the evidence?</strong> High phosphorus and high calcium are linked to earlier death in many observational studies. That lowering them saves lives has not been shown in a completed large trial. This is why the guideline&rsquo;s wording is careful, and why no nurse should frighten a patient with a single phosphorus value. The section on phosphorus explains what has been tested.</p>
<p><strong>Never report one of the three alone. Say calcium, phosphorus, and PTH in one sentence, each with its direction.</strong></p>
"""},
    ],
    "case": {
        "title": "the patient with the best results",
        "html": """
<p><em>This case is invented for teaching. The values are illustrative and are not targets.</em></p>
<p>At the monthly meeting, a colleague holds up the sheet of Mr. Ernesto Dizon, 68. &ldquo;Look, our star patient!&rdquo; Over three months his phosphorus has fallen from 6.4 to 3.3 mg/dL and his potassium from 5.6 to 4.1 mEq/L. His Kt/V has risen from 1.35 to 1.58 with the same prescription. He gains only 1 kg between sessions. His target weight has been 61 kg all year. In the same three months his predialysis creatinine has fallen from 9.8 to 7.1 mg/dL and his albumin from 3.9 to 3.3 g/dL. His blood pressure before dialysis has risen from 138 to 164. Yesterday you noticed that he used both arms to get out of the chair.</p>
""",
        "acte": {
            "Assess": "Nothing in his treatment has improved, but every number that depends on food has fallen. Lower phosphorus, potassium, and creatinine together suggest that he eats less and is losing muscle. Kt/V rose because the body in which urea is spread has become smaller. The blood pressure and the unchanged weight suggest that fluid has replaced muscle. Ask what he ate yesterday, who cooks, and since when. Look at the temples, thighs, mouth, feet, and access. Ask about mood, vomiting, constipation, pain, and infection. Check ankles, neck veins, and lungs.",
            "Communicate": "&ldquo;Doctor, I am worried about the good results of Mr. Dizon. In three months phosphorus went from 6.4 to 3.3, creatinine from 9.8 to 7.1, albumin from 3.9 to 3.3. Kt/V went up without a new prescription. Pressure is up from 138 to 164 at the same target weight, and he cannot stand without his arms. I think that he is losing muscle and carrying fluid. I am asking for a new target weight, a search for infection, a review of his binder, and the dietitian this week.&rdquo;",
            "Teach": "He is proud of his phosphorus, so begin there: &ldquo;You have worked hard, and I can see it. Now I am worried about something else. Your body is using its own muscles as food. I want you to eat more, not less, and we will show you which foods.&rdquo; Ask his daughter to the next session. Agree on one change for this week, for example an egg at breakfast every day.",
            "Escalate": "Today: fever, chills, a red access, breathlessness when lying down, chest pain, vomiting that does not stop, or thoughts of not wanting to live. Call the physician before the session ends if the pressure stays high and he is breathless at his target weight.",
        },
        "task": "Draw the five trends on one sheet of paper. Then write one sentence that explains all five.",
    },
    "quiz": [
        _q(2, "Phosphorus, potassium, and creatinine have all fallen over three months, and nothing in the treatment has changed. What do you suspect first?",
           ("The patient is eating less", "All three depend on food or muscle. When they fall together, look for wasting."),
           [("The new batch of dialyzers removes much more than before", "A better dialyzer would also be seen in other patients, and it does not empty the muscles."),
            ("The patient has finally learned to take the binders with meals", "Binders lower phosphorus. They do not lower creatinine or potassium."),
            ("The kidneys have begun to recover after years of dialysis", "Recovery after years is very rare. It must not be the first explanation.")],
           O3, ["muscle2010"]),
        _q(0, "Potassium is unexpectedly high and calcium unexpectedly low in the same sample. Which error in drawing explains both?",
           ("Blood came from another tube", "Some tubes contain a potassium salt that binds calcium. A small transfer changes both values."),
           [("The patient had eaten a banana shortly before the session began", "One fruit does not lower calcium."),
            ("The sample was taken from the arterial needle before saline", "This is the correct way to draw."),
            ("The tube was turned over gently several times after filling", "Gentle mixing is correct. Shaking is the error.")],
           O2, []),
        _q(3, "Which finding at the chair fits a target weight that has become too high because of muscle loss?",
           ("Rising pressure at the same weight", "The scale has not moved, but fluid has taken the place of muscle."),
           [("Cramps in the last hour of every session this week", "Cramps suggest that too much fluid is removed, or removed too fast."),
            ("Falling pressure each time the patient stands up to leave", "This suggests a target that is too low, or another cause."),
            ("A larger weight gain after a family celebration on Sunday", "This is fluid gained between sessions, not lost muscle.")],
           O3, []),
        _q(1, "What did the meta-analysis of 90 studies find about protein-energy wasting on dialysis?",
           ("Most studies found 28% to 54%", "This was the middle half of the study results, with wide differences between regions."),
           [("It affects fewer than 5% when the dialysis dose is adequate", "It is far more frequent than this."),
            ("It is found only in patients older than 75 years", "It occurs at all ages."),
            ("It has disappeared since high-flux dialyzers came into use", "It has not disappeared.")],
           O3, ["pew2018"]),
        _q(2, "The ESA dose was raised one week ago. Hemoglobin has not moved. What is the best response?",
           ("Wait, and check iron and bleeding", "New red cells need weeks to appear. A second early change causes swings."),
           [("Ask for another increase today, because the first one has failed", "It is too early to say that it has failed."),
            ("Ask to stop the medicine, because this patient is resistant", "Resistance cannot be judged after a week."),
            ("Repeat hemoglobin at every session until the value rises", "This takes more blood from an anemic patient.")],
           O6, ["anemia2026"]),
        _q(0, "Ferritin is high and transferrin saturation is low. What does this pattern suggest?",
           ("Iron is stored but locked away", "Inflammation holds iron in the stores, so the marrow receives little."),
           [("Iron was never given, so the stores have become empty", "Empty stores give a low ferritin."),
            ("The marrow has more iron than it can possibly use", "A low saturation means that little iron reaches the marrow."),
            ("The two tests always move in opposite directions", "In simple iron deficiency both are low.")],
           O6, []),
        _q(3, "PTH was 480 last month at one laboratory and is 390 today at another. What can you conclude?",
           ("Very little from these two values", "Methods differ between laboratories. A trend needs the same laboratory and more than two points."),
           [("The treatment works, and the dose should stay the same", "The difference may come from the laboratory alone."),
            ("The patient has begun to take the tablets as ordered", "The values cannot show this."),
            ("The parathyroid glands are getting smaller at last", "Two values from two methods cannot show gland size.")],
           O7, ["mbd2017"]),
        _q(1, "A patient&rsquo;s post-dialysis urea was drawn at full pump speed. How does this change the calculated dialysis dose?",
           ("The dose looks higher than it is", "Cleaned blood mixes into the sample, so the urea is falsely low."),
           [("The dose looks lower, because the blood is more concentrated", "The effect goes in the other direction."),
            ("The dose does not change, because urea is the same everywhere", "Urea in the line and in the body differ at this moment."),
            ("The dose cannot be calculated when the pump is running", "It can be calculated, but the answer is wrong.")],
           O2, ["hd2015"]),
        _q(2, "Which sentence presents a result best at the monthly meeting?",
           ("&ldquo;Phosphorus rose since he lost his job; may we review his food?&rdquo;", "It gives a direction, a probable cause, and a request."),
           [("&ldquo;Phosphorus is 7.2, albumin is 3.5, calcium is 9.1, and hemoglobin is 10.1.&rdquo;", "A list leaves all the thinking to others."),
            ("&ldquo;He is noncompliant again, although we have explained the diet many times.&rdquo;", "This blames and gives no new information."),
            ("&ldquo;Most of his results are quite good, so there is nothing to discuss this month.&rdquo;", "It hides the one result that needs a decision.")],
           O8, []),
    ],
    "reflect": "Think of a patient who was praised for good results and later turned out to be very ill. Which small sign was there, and who saw it first?",
    "practice": {
        "intro": "With a preceptor, in your own unit, using its protocols and forms:",
        "items": [
            "Draws the monthly pre-dialysis samples in the correct order without saline or lock solution, and labels them at the chair.",
            "Draws one post-dialysis urea by the unit&rsquo;s method, and explains each step.",
            "Plots three months of six results for one patient on one page, and writes one sentence that connects them.",
            "Takes a one-day food history in five minutes without judging, and finds one useful change.",
            "Looks at temples, shoulders, hands, and thighs, and describes the muscle in words that a colleague could compare next month.",
            "Screens one patient with the nutrition tool that the unit uses, and refers with observations.",
            "Finds three phosphate additives on food labels in a nearby store.",
            "Presents one patient at the monthly round in 60 seconds, ending with a question.",
        ],
    },
    "readings": [
        ["filipino-kidney-foods.html", "Filipino foods, dish by dish, in words that you can use in teaching."],
        ["epo-resistant-renal-anemia.html", "When anemia does not answer to treatment."],
        ["phosphorus-ckd.html", "Phosphorus and additives in patient language."],
    ],
    "calcs": ["calc-dialysis-adequacy-ktv.html", "calc-iron-status-tsat.html", "calc-sarcopenia-sarcf.html"],
    "external": [
        ("Kidney Disease Outcomes Quality Initiative (KDOQI) clinical practice guideline for nutrition in chronic kidney disease, 2020", "https://doi.org/10.1053/j.ajkd.2020.05.006"),
        ("KDIGO clinical practice guideline for anemia in chronic kidney disease, 2026", "https://doi.org/10.1016/j.kint.2025.06.006"),
        ("KDIGO guideline update for mineral and bone disorder, 2017", "https://doi.org/10.1016/j.kisu.2017.04.001"),
    ],
    "terms": [
        ("Protein-energy wasting", "Loss of the body&rsquo;s protein and fuel stores in kidney disease, from low intake, inflammation, and losses together."),
        ("Surrogate", "A measurement that stands in for something the patient feels, such as phosphorus for bone and heart health."),
        ("Transferrin saturation", "The share of the iron carrier in blood that is loaded with iron. It shows how much iron is on the way to the marrow."),
        ("Ferritin", "A protein that stores iron. It also rises with inflammation."),
        ("Parathyroid hormone", "The hormone from four small glands in the neck that raises calcium in the blood by taking it from bone."),
        ("Alkaline phosphatase", "An enzyme that rises when bone is rebuilt quickly. It also comes from the liver."),
        ("Phosphate additive", "Phosphate salt that is added to food to keep it moist, firm, or stable. It is absorbed more fully than natural phosphorus."),
        ("Hungry bone syndrome", "A deep fall in calcium after parathyroid surgery, when bone takes up calcium quickly."),
    ],
    "image": {"file": "renal-nursing-24-nutrition-anemia-bone-laboratory-trends",
              "alt": "A dialysis nurse sits beside a thin older patient and looks at his lunch box and a simple chart with him.",
              "purpose": "Show that the results are read together with the person and the meal.",
              "scene": "", "focal": "", "setting": "", "details": "", "exclusions": "", "archetype": "", "reviewer": ""},
    "flags": [
        "New module, not yet signed off. All cases, names, and patient values are invented and illustrative.",
        "No drug doses are given. Iron, ESA, binder, vitamin D, and calcimimetic decisions are by order only.",
        "Diet targets come from the KDOQI 2020 guideline in Module 3. The dietitian and physician set the individual plan.",
        "Studies of supplements during dialysis are observational. The survival difference may partly reflect which patients received them.",
        "The advice on tubers corrects a common teaching: soaking alone did not remove potassium in the cited laboratory study.",
    ],
    "crosswalk": {
        "ph": "Philippine dialysis nurse training: laboratory monitoring, anemia management, nutrition, mineral and bone disorder, and patient education",
        "anna": "Hemodialysis: laboratory assessment, nutrition, anemia, and bone and mineral management",
        "edtna": "Hemodialysis care: nutrition, anemia, bone disease, and monitoring of treatment",
        "nncc": "Hemodialysis: laboratory data, adequacy, anemia, mineral metabolism, and nutrition",
    },
}
