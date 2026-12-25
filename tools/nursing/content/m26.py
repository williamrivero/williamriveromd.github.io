# -*- coding: utf-8 -*-
# Module 26 (Dec 26 2026): incremental, expanded, and home hemodialysis.
# Advanced Module 2 of the independent Hemodialysis Nursing track (Dr. Rivero, Dec 25 2026: comprehensive, international standard).
# Base sections: four ways to change a treatment, the last urine, the timed collection, who may start with less, when less is not enough.
# m26_x.py: protecting the kidney, evidence, more dialysis, medium cut-off dialyzers (two sections), home hemodialysis (four sections),
# the conversation, standards.
# m26_x2.py: worked cases and the monthly review.
# Module 10 of the original course holds selection, training, and the Philippine situation for home hemodialysis. Module 13 holds hemodiafiltration.


def _q(pos, stem, good, bad, objective, sources, flag=""):
    """good = (text, reason); bad = three (text, reason); pos = position of the correct option (0-3)."""
    opts = [(t, False, r) for t, r in bad]
    opts.insert(pos, (good[0], True, good[1]))
    return {"stem": stem, "options": opts, "objective": objective, "sources": sources, "flag": flag}


O1 = "Explain that number of sessions, length, membrane, and place are four separate choices, each with its own benefit and price."
O2 = "Explain what the last urine still does for a patient, and protect it in every session."
O3 = "Teach and check a timed urine collection between two sessions, and know why an old result is a danger."
O4 = "State who may start with fewer sessions, and recognize the signs that fewer sessions are no longer enough."
O5 = "Report the evidence for incremental and for more frequent hemodialysis honestly, with its limits."
O6 = "Nurse a patient on a medium cut-off dialyzer, and explain what it removes, what it also takes, and what is not proven."
O7 = "Support a patient on home hemodialysis: needle dislodgement, air, the emergency call, retraining, and the tired care partner."
O8 = "Give every patient a fair and timely conversation about where and how often dialysis can be done."

MODULE = {
    "sub": "Fewer sessions while the kidneys still help, more sessions when the heart needs them, a dialyzer with larger pores, and a treatment that happens in the patient&rsquo;s own home: what the nurse measures, watches, and says.",
    "desc": "Advanced self-study module for hemodialysis nurses on incremental hemodialysis and residual kidney function, frequent and long hemodialysis, expanded hemodialysis with medium cut-off dialyzers, and nursing support for home hemodialysis, with worked cases and a question bank.",
    "keywords": "incremental hemodialysis nursing, twice weekly hemodialysis, residual kidney function, interdialytic urine collection, expanded hemodialysis, medium cut-off dialyzer nurse, home hemodialysis nurse, needle dislodgement at home, frequent hemodialysis, nocturnal hemodialysis",
    "objectives": [O1, O2, O3, O4, O5, O6, O7, O8],
    "sections": [
        {"id": "model", "nav": "Four things that can change", "tag": "Mental model", "h2": "Three times a week is a habit, not a law of nature",
         "html": """
<p>A tailor who sells only one size will tell you that the jacket fits. Short men roll up the sleeves, and tall men leave the buttons open. In dialysis, our one size is three sessions, four hours, one kind of dialyzer, and one place. It was chosen because it works for many people and because a unit can plan it. The picture has a limit: a bad jacket is only ugly. A bad dialysis plan can kill, so nobody cuts the cloth alone.</p>
<p><strong>Four things can change,</strong> and they are four different decisions:</p>
<div class="table-wrap"><table>
<thead><tr><th>What changes</th><th>What it is called, and what it asks from you</th></tr></thead>
<tbody>
<tr><td><strong>Fewer sessions, for now</strong></td><td><em>Incremental</em> hemodialysis. The patient&rsquo;s own kidneys do the rest. You measure them, and you notice when they stop.</td></tr>
<tr><td><strong>More hours or more days</strong></td><td><em>Intensive</em> hemodialysis, short daily or long at night. You protect an access that is used more often, and a family that is tired.</td></tr>
<tr><td><strong>Another membrane</strong></td><td><em>Expanded</em> hemodialysis, with a medium cut-off dialyzer. You check the box, the mode of the machine, and the albumin.</td></tr>
<tr><td><strong>Another place</strong></td><td><em>Home</em> hemodialysis. You become a teacher, a voice on the telephone, and a pair of eyes that is not in the room.</td></tr>
</tbody></table></div>
<p><strong>They can be combined.</strong> A man can dialyze at home, five short sessions a week. A woman can start in the unit with two sessions, and later have three. So when somebody says, &ldquo;He is on a special dialysis,&rdquo; ask which of the four things is special.</p>
<p><strong>The word that decides everything is <em>because</em>.</strong> &ldquo;Twice a week, because her kidneys still clear urea, and we measured it last month&rdquo; is a plan. &ldquo;Twice a week, because that is what the family can pay&rdquo; is <em>not</em> incremental dialysis. It is too little dialysis with a kind name. Many patients in our country live in this second sentence. They deserve the same watching, and a social worker, and an honest word in the chart.</p>
<p><strong>Before you ask how often a patient comes, ask who does the work on the other days.</strong></p>
"""},
        {"id": "last-urine", "nav": "What the last urine still does", "tag": "Pathophysiology", "h2": "The old night guard who never sleeps",
         "html": """
<p>A factory has strong machines that run for twelve hours a week. It also has one old guard. He is slow and he forgets names, but he is there every hour of every night. When he retires, the owner finally learns how much he did. The machine is dialysis. The guard is the last bit of kidney function, called <strong>residual kidney function</strong>. The picture has a limit: a guard can be replaced, and this one cannot.</p>
<p><strong>Dialysis is strong and rare. The kidney is weak and constant.</strong> There are 168 hours in a week. Three sessions of four hours fill twelve of them. Even a kidney that clears only 3 mL each minute works through all 168. Between two sessions, it is the only one at work.</p>
<div class="table-wrap"><table>
<thead><tr><th>What it still does</th><th>What you see at the chair</th></tr></thead>
<tbody>
<tr><td><strong>It removes water and salt every hour</strong></td><td>Smaller weight gain, a gentler session, fewer cramps, fewer falls in pressure</td></tr>
<tr><td><strong>It removes potassium and acid</strong></td><td>A safer long weekend</td></tr>
<tr><td><strong>It removes larger and protein-bound poisons</strong></td><td>These are things that a dialyzer removes poorly, however long it runs.</td></tr>
<tr><td><strong>It still sends some hormones</strong></td><td>Often less anemia medicine</td></tr>
</tbody></table></div>
<p><strong>What the evidence says.</strong> In 734 people who were new to hemodialysis in the United States, those who still passed at least one cup of urine a day after one year had a 30% lower risk of death, and needed less anemia medicine.[[shafi2010]] In a later study of 39,623 new patients, a lower kidney clearance, and a faster loss of it, went together with more deaths of several causes.[[okazaki2023]] These studies observed. People who keep their urine may be healthier for other reasons. But no treatment that we have can bring it back once it is gone, so we act as if every cup counts.</p>
<p><strong>Urine is not the same as clearance.</strong> A patient may pass a liter that is almost pure water with salt. That helps with weight, and it does not clean the blood. Another passes less, but it is full of urea. So we ask two questions: how <em>much</em>, and how much <em>work</em> is in it. The first needs a cup. The second needs a laboratory.</p>
<p><strong>How it is lost.</strong> Partly the disease takes it. Partly we do: a fall in blood pressure on dialysis, too much fluid removed, a painkiller, a contrast scan, an infection.</p>
<p><strong>In many units nobody has asked about urine since the first day. Ask today. It is a vital sign.</strong></p>
"""},
        {"id": "timed-urine", "nav": "The timed collection", "tag": "Core skill", "h2": "A plan that hangs on one plastic container",
         "html": """
<p>A shopkeeper who wants to know what he earned must count the whole drawer, and he must know when he opened and when he closed. If one bill is missing, the sum is wrong, and no calculator repairs it. A timed urine collection is this drawer. The picture has a limit: a missing bill makes him poorer on paper only. A missing portion makes the kidney look weaker than it is, and an extra hour makes it look stronger.</p>
<p><strong>What is measured.</strong> The laboratory finds out how much urea the kidneys cleared from the blood in each minute. This is the <strong>residual urea clearance</strong>, written Kru, in mL/min. For it we need three things: all the urine, the exact time, and the urea in the blood <em>during that time</em>. In hemodialysis, blood urea is low after a session and climbs until the next one. One blood sample does not describe the road between. So most units use the end of one session and the start of the next. Follow your laboratory&rsquo;s method, the same one each time.</p>
<div class="table-wrap"><table>
<thead><tr><th>Step</th><th>The way it goes wrong</th></tr></thead>
<tbody>
<tr><td><strong>At the end of a session,</strong> or at the hour that your unit has chosen, she empties the bladder and <em>throws this urine away</em>. Write the time.</td><td>She keeps the first portion. It belongs to the time before.</td></tr>
<tr><td><strong>From then on, every drop</strong> goes into the container, day and night.</td><td>The bathroom at church, at work, at a wedding. Give her a small bottle for her bag.</td></tr>
<tr><td><strong>The container stays cool and closed,</strong> as the laboratory says.</td><td>Bacteria eat urea in the heat.</td></tr>
<tr><td><strong>Just before the next session,</strong> she empties the bladder one last time, <em>into</em> the container. Write the time.</td><td>The last portion goes into the toilet of the unit. This happens every week somewhere.</td></tr>
<tr><td><strong>The blood is drawn</strong> before the session starts, by your sampling protocol.</td><td>It is drawn after the start, so the urea is already falling.</td></tr>
<tr><td><strong>You write</strong> volume, start, end, and weight on the request.</td><td>&ldquo;24 hours&rdquo; is written by habit, and it was 41.</td></tr>
</tbody></table></div>
<p><strong>Check it like a detective.</strong> Ask, &ldquo;Was there any time when you could not use the container?&rdquo; Say it kindly. If a portion was lost, a repeat is better than a wrong number. Compare the volume with last month and with the weight gain. Eight hundred milliliters of urine a day and a gain of four kilograms do not tell the same story.</p>
<p><strong>A result has an expiry date.</strong> Kidney function can fall within weeks. In one trial of twice-weekly treatment, patients who had to move to three sessions did so after about 193 days on average.[[fernandez2025]] So the date beside the number is as important as the number. A plan for two sessions that rests on a collection from last year rests on nothing.</p>
<p><strong>When you hand over the container, you hand over the prescription. Explain it as if you were explaining a medicine.</strong></p>
"""},
        {"id": "who-may", "nav": "Who may start with less", "tag": "Clinical application", "h2": "Stepping into the river slowly",
         "html": """
<p>A careful father does not throw his child into deep water. They walk in together, first to the knees, then to the waist, as the child is ready. He never lets go, and he watches the current. Incremental hemodialysis begins this way: fewer or shorter sessions while the kidneys still help, and more as they fade. The picture has a limit: the child usually learns to swim. The kidneys do not. The dose will go up, and the patient must know this from the first day.</p>
<p><strong>Three things must be true at the same time:</strong></p>
<div class="table-wrap"><table>
<thead><tr><th>Question</th><th>What the team looks for</th></tr></thead>
<tbody>
<tr><td><strong>Do the kidneys still do enough?</strong></td><td>A <em>measured</em> clearance. The trials used a urea clearance of at least 2, 2.5, or 3 mL/min, and some also asked for 500 mL of urine a day.[[twoplus2025]] The physician sets the limit.</td></tr>
<tr><td><strong>Is the body stable between sessions?</strong></td><td>Potassium, acid, fluid, blood pressure, and food are under control without a third session.</td></tr>
<tr><td><strong>Will somebody notice the change?</strong></td><td>The patient collects urine, weighs daily, calls, and accepts more sessions when the time comes. The unit has a date for the next test.</td></tr>
</tbody></table></div>
<p><strong>The danger when the first answer is no.</strong> In a study of 23,645 new patients in the United States, 351 had started with two sessions a week. Where the kidney clearance was above 3 mL/min, their risk of death was no different from similar patients with three sessions. Where it was 3 or below, it was 61% higher.[[obi2016]] This was an observation, with a small group and with reasons that we cannot see. But the direction makes sense: two sessions plus a kidney can be enough. Two sessions plus <em>nothing</em> are not.</p>
<p><strong>Usually not a candidate:</strong> a patient who passes almost no urine, who arrives with four kilograms every time, whose potassium is often high, whose heart fails, who is losing flesh, or who cannot come quickly when something changes. A typhoon that closes the bridge is a medical fact.</p>
<p><strong>The dose is a sum.</strong> For schedules other than three times a week, the 2015 guideline of the Kidney Disease Outcomes Quality Initiative (KDOQI) counts the whole week, and it allows the kidney&rsquo;s part to be added, <em>if</em> that part is measured regularly.[[hd2015]] So a Kt/V of 1.4 per session looks fine on paper with three sessions, and it says very little when there are two. Tell the physician if the monthly report uses the wrong ruler.</p>
<p><strong>What to say on the first day:</strong> &ldquo;Your kidneys still work a little, so we can begin with two sessions. This is not a discount, and it is not forever. Each month we will check whether your kidneys keep their part of the agreement. When they cannot, we add a session. That will not be your fault.&rdquo;</p>
<p><strong>Incremental means that it will grow. If nobody has planned the next step, it is only less.</strong></p>
"""},
        {"id": "not-enough", "nav": "When less is no longer enough", "tag": "Must not miss", "h2": "The guard has left, and nobody told the owner",
         "html": """
<p>A bridge does not fall on the day when the last bolt breaks. It complains for weeks: a sound, a crack, a door that does not close. Those who cross it every day stop hearing it. The nurse crosses this bridge twice a week. The picture has a limit: a bridge can be closed for repair, and our patient goes home over it tonight.</p>
<div class="table-wrap"><table>
<thead><tr><th>Sign</th><th>What it may mean</th></tr></thead>
<tbody>
<tr><td><strong>She gains more weight, with the same drinking</strong></td><td>The urine has fallen. Often this is the first sign.</td></tr>
<tr><td><strong>&ldquo;I no longer get up at night to pass urine&rdquo;</strong></td><td>She thinks that this is good news. Ask how much there is by day.</td></tr>
<tr><td><strong>Blood pressure rises, or a new tablet is needed</strong></td><td>Fluid that no one removes</td></tr>
<tr><td><strong>Potassium or phosphorus goes up, bicarbonate goes down</strong></td><td>In a feasibility trial in the United Kingdom, bicarbonate was lower with fewer sessions.[[vilar2022]]</td></tr>
<tr><td><strong>Less appetite, nausea in the morning, itching, less flesh</strong></td><td>Uremia comes back softly. The scale hides it, because water takes the place of muscle.</td></tr>
<tr><td><strong>Breathless when lying flat</strong></td><td>This is not for the monthly meeting. Call now.</td></tr>
</tbody></table></div>
<p><strong>Two kinds of alarms.</strong> The <em>loud</em> ones need dialysis or a call today: breathlessness, high potassium, a very high pressure with symptoms, confusion, chest pain with a rubbing sound. The <em>quiet</em> ones need a new collection and a talk with the physician this week. Write both lists on the patient&rsquo;s card, in her language.</p>
<p><strong>Events that should start a new test at once,</strong> even when the last one is only two weeks old: a hospital stay, sepsis, an operation, a scan with contrast, a time of low pressure or of diarrhea, a new painkiller. A kidney that has little left can lose it in one bad week.</p>
<p><strong>The hardest part is not the laboratory.</strong> It is the sentence. A patient who was free on Fridays hears, &ldquo;three times.&rdquo; Some patients begin to hide what they notice, because they know what it will cost them. Make it easy to be honest: &ldquo;If you see less urine, please tell me first. You will not be punished with a session. You will be protected by one.&rdquo;</p>
<p><strong>And the reliever.</strong> She sees a patient who comes on Monday and Thursday, and assumes that Saturday was missed. Or she sees a patient who did miss Saturday, and assumes that he is on two sessions. The reason must stand on the first page: <em>two sessions a week, planned, because of kidney clearance; last measured on this date; next on that date.</em></p>
<p><strong>Do not ask only, &ldquo;How do you feel?&rdquo; Ask, &ldquo;How much urine was there yesterday, compared with last month?&rdquo;</strong></p>
"""},
    ],
    "case": {
        "title": "the man who slept better",
        "html": """
<p><em>This case is invented for teaching. The values are illustrative and are not targets.</em></p>
<p>Mr. Ernesto Dizon, 63, started hemodialysis seven months ago, twice a week, by plan. In the first month his residual urea clearance was 3.8 mL/min, with 1,100 mL of urine a day. A second test after three months was 3.1. The next was due last month. He forgot the container, and nobody asked. Three weeks ago he was in the hospital for pneumonia. Today he is in good spirits. &ldquo;I sleep through the night now,&rdquo; he says. &ldquo;I do not need to get up anymore.&rdquo; His weight gain is 3.4 kg. It used to be 1.5 kg. Blood pressure is 168/92. He coughs a little when you lower the chair.</p>
""",
        "acte": {
            "Assess": "The good news is the warning. A man who no longer gets up at night may have stopped making urine. The gain has doubled, the pressure is up, and he coughs when he lies flat, which can be fluid in the lungs. A serious infection three weeks ago is a common reason for a sudden loss of the last kidney function. His plan still rests on a number that is four months old. Look at his breathing, oxygen, neck veins, and legs, and ask how much urine there was yesterday.",
            "Communicate": "&ldquo;Doctor, Mr. Dizon is on two planned sessions a week because of a clearance of 3.1 that was measured four months ago. The last test was missed. Since his pneumonia he passes almost no urine. He gained 3.4 kilograms, his pressure is 168 over 92, and he coughs when flat. I think his kidneys no longer carry their part. May we review fluid removal today, blood tests before we start, a new collection, and a third session this week?&rdquo;",
            "Teach": "&ldquo;You sleep better because your kidneys make less urine, and this is important. It is not your fault. The infection may have hurt them. For now we need to do more of the work here. Please measure your urine once a week, and weigh yourself each morning. If you must sit up to breathe, do not wait for Thursday. Call, or go to the emergency room.&rdquo; He repeats the last part.",
            "Escalate": "If oxygen falls, if he cannot lie back at all, or if potassium is high, this is an emergency, and the physician comes now. After the session, he does not simply return to two sessions until somebody has decided it in writing. The missed collection is reported as a gap in the system: a date passed, and no one was responsible for it.",
        },
        "task": "Write the first line of his chart again, so that a reliever nurse understands it in five seconds: how many sessions, why, measured when, next test when, and what must make her call.",
    },
    "quiz": [
        _q(1, "Which sentence describes incremental hemodialysis?",
           ("Two sessions a week, because a recent test showed enough kidney clearance", "It rests on a measurement, and it will grow when the kidneys fade."),
           [("Two sessions a week for as long as the family cannot pay for a third one each week", "This is too little dialysis for lack of money. It needs help, not a kind name."),
            ("Three sessions a week, in which the blood pump is turned a little higher each month", "This changes the pump, and not the plan."),
            ("Two sessions a week for all patients older than 75, because they tolerate dialysis badly", "Age alone says nothing about kidney clearance.")],
           O1, []),
        _q(3, "Why can a kidney that clears only 3 mL/min still matter?",
           ("It works in all 168 hours of the week", "Dialysis is strong, but three sessions fill only about 12 hours."),
           [("It clears the blood faster than a modern dialyzer does during the session", "The dialyzer is far faster while it runs."),
            ("It makes all the hormones that the body needs, so no medicine is required", "Some hormone may remain, but most patients still need treatment."),
            ("It protects the fistula, because urine lowers the pressure inside the access", "There is no such direct effect.")],
           O2, []),
        _q(0, "In the study of 734 new hemodialysis patients, what went together with a lower risk of death?",
           ("Urine of at least one cup a day after one year", "The risk of death was 30% lower. The study observed, so other reasons are possible."),
           [("A larger dialyzer from the first week of treatment", "This was not the finding of the study."),
            ("A higher dose of anemia medicine in the first year", "Those with urine needed less of it."),
            ("A stable weight without any change for a full year", "This was not the predictor.")],
           O2, ["shafi2010"]),
        _q(2, "A patient starts a timed collection. What does she do with the first urine at the start time?",
           ("She throws it away and writes the time", "It was made before the collection began."),
           [("She keeps it, because every drop belongs in the container", "The first one belongs to the time before."),
            ("She sends it to the laboratory in a separate small tube", "It is not needed for the clearance."),
            ("She divides it, half in the container and half in the toilet", "This makes the result wrong.")],
           O3, []),
        _q(1, "Her kidney clearance was good eleven months ago. Is this enough to continue with two sessions?",
           ("No, a new measurement is needed", "Kidney function can fall in weeks. An old number protects nobody."),
           [("Yes, if she feels well and still passes a little urine", "Feeling well and some urine do not show clearance."),
            ("Yes, because clearance changes only with age", "It changes with the disease, infections, and low pressure."),
            ("No, because two sessions are never allowed", "They can be right for measured, selected patients.")],
           O3, []),
        _q(3, "In the large United States study, who had a higher risk of death with two sessions a week?",
           ("Patients with a kidney clearance of 3 mL/min or less", "Their risk was 61% higher than in similar patients with three sessions."),
           [("All patients with two sessions, whatever their kidney clearance was", "With a clearance above 3, there was no difference."),
            ("Patients whose clearance was higher than 3 mL/min at the start", "In this group the risk was about the same."),
            ("Only patients who had a catheter instead of a fistula at the start", "This was not the reported finding.")],
           O4, ["obi2016"]),
        _q(2, "A man on two planned sessions says happily that he no longer gets up at night to pass urine. What do you think of first?",
           ("His kidneys may have stopped helping", "Ask how much urine there is by day, and look at weight gain and breathing."),
           [("His sleeping has improved because his uremia is better controlled", "It is possible, but the dangerous reason comes first."),
            ("His prostate has become smaller since dialysis started", "Dialysis does not do this."),
            ("His fluid restriction is finally working as we hoped", "Then his weight gain would be smaller.")],
           O4, []),
        _q(0, "Which event should lead to a new clearance test, even if the last one is recent?",
           ("A hospital stay with sepsis", "Infection and low pressure can end the last kidney function quickly."),
           [("A birthday party with friends", "Fluid and food matter, but the kidneys are not injured by it."),
            ("A change of the dialysis chair", "It does not affect the kidneys."),
            ("A normal hepatitis B result", "It has no relation to kidney clearance.")],
           O4, []),
        _q(1, "A reliever sees a patient who comes only on Monday and Thursday. What must the first page of the chart tell her?",
           ("That it is planned, why, and when it was last measured", "Then a missed session and a planned one are not confused."),
           [("That the patient is reliable and has never complained about it", "This does not explain the schedule."),
            ("That the third session was refused at the start of treatment", "Then it would not be a planned schedule."),
            ("That she should offer him a third session whenever a chair is free", "The schedule is changed by the physician, with a reason.")],
           O4, []),
    ],
    "reflect": "Think of a patient in your unit who comes twice a week. Is it because of the kidneys, because of money, or because of the road? How would you know, and is the reason written where a new nurse can see it?",
    "practice": {
        "intro": "With a preceptor, in your own unit, using its protocols and forms:",
        "items": [
            "Asks five patients how much urine they pass, and compares the answers with their charts.",
            "Teaches one patient a timed collection between two sessions, and checks the result for lost portions.",
            "Finds every patient with fewer than three sessions a week, and writes the reason and the date of the last clearance test.",
            "Explains to a patient, in three sentences, why the number of sessions will grow.",
            "Checks the label of a medium cut-off dialyzer with the order and with the mode of the machine.",
            "Practices the answer to a home call about a bleeding needle site, with a colleague who plays the partner.",
            "Watches one patient or partner prepare and tape needles, and gives one point of praise and one correction.",
            "Offers one patient a conversation about other places and schedules for dialysis, and records the wishes.",
        ],
    },
    "readings": [
        ["incremental-dialysis.html", "How a gentle start works, for patients and for clinicians."],
        ["expanded-hemodialysis-hdx.html", "Medium cut-off dialyzers and the evidence in more detail."],
        ["home-hemodialysis-philippines.html", "What home hemodialysis asks of a family and a house in the Philippines."],
    ],
    "calcs": ["calc-dialysis-adequacy-ktv.html"],
    "external": [
        ("KDOQI clinical practice guideline for hemodialysis adequacy, 2015 update", "https://doi.org/10.1053/j.ajkd.2015.07.015"),
        ("KDIGO Controversies Conference on home dialysis, 2023", "https://doi.org/10.1016/j.kint.2023.01.006"),
        ("KDIGO Controversies Conference on dialysis initiation, modality choice, access, and prescription, 2019", "https://doi.org/10.1016/j.kint.2019.01.017"),
    ],
    "terms": [
        ("Residual kidney function", "The work that the patient&rsquo;s own kidneys still do after dialysis has started."),
        ("Residual urea clearance", "The amount of blood that the patient&rsquo;s own kidneys clear of urea in one minute. It is written Kru."),
        ("Incremental hemodialysis", "A start with fewer or shorter sessions, which grows as the kidneys do less."),
        ("Intensive hemodialysis", "More hours or more sessions a week than usual."),
        ("Expanded hemodialysis", "Hemodialysis with a medium cut-off dialyzer, which lets larger molecules pass."),
        ("Middle molecules", "Poisons larger than urea, such as beta-2 microglobulin, which ordinary dialysis removes slowly."),
        ("Care partner", "The person at home who helps with the treatment."),
    ],
    "image": {"file": "renal-nursing-26-incremental-expanded-home-hemodialysis",
              "alt": "A nurse sits at a kitchen table with a patient and his wife, a calendar, and a urine container, with a small dialysis machine in the room behind them.",
              "purpose": "Show that dose and place are chosen with the patient.",
              "scene": "", "focal": "", "setting": "", "details": "", "exclusions": "", "archetype": "", "reviewer": ""},
    "flags": [
        "New module, not yet signed off. All cases, names, and patient values are invented and illustrative.",
        "No number of sessions, session length, or limit for kidney clearance is prescribed. Values are quoted from the cited trials and guideline.",
        "Most evidence for incremental hemodialysis is observational. The randomized trials so far are small, and larger ones are running.",
        "Statements on the handling of a urine container and on the functions of the remaining kidney are standard teaching without a separate citation.",
    ],
    "crosswalk": {
        "ph": "Philippine dialysis nurse training: dialysis prescription and adequacy, patient education, home therapies, and patient safety",
        "anna": "Hemodialysis: adequacy, residual kidney function, home therapies, and patient education",
        "edtna": "Individualized dialysis prescription, home dialysis training and support, and patient involvement",
        "nncc": "Hemodialysis: adequacy, home hemodialysis, patient education, and safety",
    },
}
