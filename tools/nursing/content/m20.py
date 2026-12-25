# -*- coding: utf-8 -*-
# Module 20 (Dec 25 2026): anticoagulation and bleeding safety at the hemodialysis chair.
# Module 6 of the independent Hemodialysis Nursing track (Dr. Rivero, Dec 25 2026: comprehensive, international standard).
# Base sections: the model, the two risks, bleeding risk before the session, heparin checks, reading the circuit.
# m20_x.py: heparin-free dialysis, HIT, blood thinners, needle removal, prolonged bleeding, access hemorrhage, dislodgement,
# different patients, standards. m20_x2.py: worked cases and the bleeding round.
# Builds on Module 6 (anticoagulation overview), Module 7 (access care), and Module 9 (dislodgement first actions).


def _q(pos, stem, good, bad, objective, sources, flag=""):
    """good = (text, reason); bad = three (text, reason); pos = position of the correct option (0-3)."""
    opts = [(t, False, r) for t, r in bad]
    opts.insert(pos, (good[0], True, good[1]))
    return {"stem": stem, "options": opts, "objective": objective, "sources": sources, "flag": flag}


O1 = "Explain why blood clots in the circuit and why the same patient also bleeds easily."
O2 = "Assess bleeding risk before every session and decide what must be reported before any anticoagulant is given."
O3 = "Prepare, check, and give heparin safely, and name the points where errors happen."
O4 = "Read the circuit for clotting, grade what you see, and act before blood is lost."
O5 = "Carry out dialysis without heparin and explain what it costs and what it protects."
O6 = "Recognize possible heparin-induced thrombocytopenia and remove every source of heparin when it is ordered."
O7 = "Explain what blood thinners change at the chair, and give the physician the facts needed to weigh them."
O8 = "Achieve hemostasis after needle removal, interpret prolonged bleeding, and respond to bleeding that threatens life."

MODULE = {
    "sub": "How to keep blood moving through plastic without making the patient bleed, and how to read the warning when either side starts to lose.",
    "desc": "Self-study module for hemodialysis nurses on bleeding risk assessment, heparin safety checks, heparin-free dialysis, reading a clotting circuit, heparin-induced thrombocytopenia, patients on blood thinners, hemostasis after needle removal, and life-threatening access bleeding, with worked cases and a question bank.",
    "keywords": "hemodialysis anticoagulation nurse, heparin safety dialysis, heparin-free dialysis, clotted dialyzer, heparin-induced thrombocytopenia dialysis, 4Ts score, prolonged bleeding after needle removal, venous needle dislodgement, access hemorrhage, blood thinners dialysis",
    "objectives": [O1, O2, O3, O4, O5, O6, O7, O8],
    "sections": [
        {"id": "model", "nav": "The repair crew", "tag": "Mental model", "h2": "A repair crew that mistakes plastic for a wound",
         "html": """
<p>Imagine a town with a very good road crew. The crew follows one rule: any surface that is not normal road must be a crack, so pour cement. The rule saves the town every day. Now route all the traffic through a long plastic tunnel. The crew looks at the plastic, sees no normal road, and starts to pour.</p>
<p>The crew is the clotting system. The normal road is the endothelium, the living lining of the blood vessels. The tunnel is your circuit: needles, lines, chambers, and thousands of hollow fibers. The picture has a limit. Real clotting is a chain of chemical reactions with its own brakes, and it can start slowly, stop, or run away. But the rule is right. <strong>Blood stays liquid because the vessel lining keeps it liquid. Plastic does not.</strong></p>
<p><strong>What happens on the plastic.</strong> Within moments, plasma proteins coat the surface. Platelets stick to the proteins and release signals that call more platelets. The clotting proteins switch each other on, one after another, until an enzyme called thrombin appears. Thrombin cuts fibrinogen into fibrin, the threads that hold a clot together. Red cells are trapped in the threads. That is the dark material you see in a chamber.</p>
<p>Five conditions speed the chain. They tell you where to look.</p>
<div class="table-wrap"><table>
<thead><tr><th>Condition</th><th>Where you meet it at the chair</th></tr></thead>
<tbody>
<tr><td>Contact with a foreign surface</td><td>The whole circuit, and most of all the dialyzer, because its fibers have by far the largest surface.</td></tr>
<tr><td>Blood that slows or stops</td><td>A stopped pump during an alarm. A low blood flow from a poor access. The still zones at the edges of a chamber.</td></tr>
<tr><td>Contact with air</td><td>The drip chambers, where blood meets air. A low chamber level or foam makes it worse.</td></tr>
<tr><td>Thicker blood</td><td>The end of the dialyzer, and the end of the session, when ultrafiltration has concentrated the blood.</td></tr>
<tr><td>Clotting material from outside</td><td>Red cell or platelet transfusion through the circuit. An infection or recent surgery, which raises clotting proteins.</td></tr>
</tbody></table></div>
<p><strong>What heparin does, and what it does not do.</strong> The body has a natural brake called antithrombin. Heparin attaches to antithrombin and makes it work many times faster. Thrombin is captured before it can make fibrin. Heparin does not thin the blood, and <strong>it does not dissolve a clot that has already formed.</strong> A second dose given to a chamber that is half full of clot will not open it. It will only make the patient bleed more easily afterward.</p>
<p><strong>The price.</strong> The brake is not applied only in the tubing. Unfractionated heparin travels back to the patient with every turn of the pump. For some hours, the needle holes, the stomach lining, a healing wound, and the small vessels of the brain all work with the same weakened repair crew.</p>
<p><strong>You protect the plastic for four hours. The patient has to live with the dose after you have put the plastic away.</strong></p>
"""},
        {"id": "two-risks", "nav": "Bleeds and clots", "tag": "Pathophysiology", "h2": "Why the same patient bleeds easily and clots easily",
         "html": """
<p>Think of a car whose brake pedal and gas pedal both stick. You cannot say that the car is simply fast or simply slow. It can do either, at the wrong moment. The picture has a limit, because blood has many more than two pedals. But it corrects a common mistake at the chair: the belief that a patient whose circuit always clots cannot bleed.</p>
<p>Kidney failure changes both directions at once.[[hemostasis2014]]</p>
<div class="table-wrap"><table>
<thead><tr><th>Toward bleeding</th><th>Why</th></tr></thead>
<tbody>
<tr><td>Platelets that do not stick well</td><td>The count is often normal. The function is not. Retained waste products disturb how platelets hold the vessel wall and each other. A normal platelet count does not prove normal clotting.</td></tr>
<tr><td>Anemia</td><td>In flowing blood, red cells push platelets outward toward the wall, where they are needed. With fewer red cells, fewer platelets reach the wall.</td></tr>
<tr><td>Medicines</td><td>Heparin several times a week. Aspirin, clopidogrel, warfarin, and other tablets for the heart. Pain relievers that also block platelets.</td></tr>
<tr><td>Fragile places</td><td>Needle holes three times a week, stomach and bowel lesions, high blood pressure.</td></tr>
</tbody></table></div>
<div class="table-wrap"><table>
<thead><tr><th>Toward clotting</th><th>Why</th></tr></thead>
<tbody>
<tr><td>Inflammation</td><td>The liver makes more fibrinogen and other clotting proteins during infection and chronic inflammation.</td></tr>
<tr><td>Activated platelets and cell fragments</td><td>Each pass through the circuit irritates platelets. Tiny fragments shed from cells carry signals that favor clotting.</td></tr>
<tr><td>Narrow or slow vessels</td><td>A stenotic fistula, a graft, a catheter tip against a vein wall.</td></tr>
</tbody></table></div>
<p><strong>How often do patients bleed?</strong> A Dutch study followed 1,745 people from the start of dialysis. There were about five bleeding events for every 100 patients in a year.[[ocak2019]] An international study of 48,144 hemodialysis patients found that the rate of major bleeding differed about fourfold between countries. A stomach or bowel bleed in the past year strongly predicted a new major bleed. In patients with that history, bleeding was at least twice as frequent as stroke, whatever their stroke risk.[[dopps2013]] These are observational studies. They show how common bleeding is. They do not tell you which patient will bleed today.</p>
<p>Can a score tell you? The Dutch group tested four published bleeding scores in their dialysis patients. All four performed poorly, only a little better than tossing a coin, and patients scored as low risk bled more often than the scores predicted.[[ocak2019]]</p>
<p><strong>No score can replace your question at the chairside: &ldquo;What has changed since we last saw you?&rdquo;</strong></p>
"""},
        {"id": "risk", "nav": "Risk before the session", "tag": "Core skill", "h2": "Bleeding risk is a new question at every session",
         "html": """
<p>A pilot does not skip the checklist because the plane flew well on Wednesday. The plane has been somewhere since then. So has your patient. The picture has a limit: a plane cannot hide a symptom because it feels embarrassed. Patients often do. Black stool, a fall in the bathroom, and a tablet borrowed from a neighbor are rarely offered. They must be asked for.</p>
<p>The heparin order was written for the patient the physician last examined. Your task is to find out whether that is still the patient in the chair.</p>
<p><strong>Ask seven questions, in plain words.</strong></p>
<ol>
<li>Did your needle sites bleed longer than usual after the last session, or at home?</li>
<li>Have you had bleeding from the nose, gums, or anywhere else? Heavy menstruation?</li>
<li>Was your stool black, sticky, or red? Did you vomit anything that looked like blood or coffee grounds?</li>
<li>Did you fall or hit your head, even lightly?</li>
<li>Do you have a new headache, blurred vision, weakness, or confusion?</li>
<li>Did you have a tooth pulled, an injection, a biopsy, or an operation? Is one planned?</li>
<li>Did anyone start, stop, or change a medicine? Did you take anything for pain, or any herbal product?</li>
</ol>
<p>Iron tablets also darken the stool. Ask about them, but do not use them to explain away a stool that is sticky, foul, or new, or a patient who looks pale.</p>
<p><strong>Then look.</strong> Conjunctiva and palms for new pallor. Skin for fresh bruises and pinpoint red spots. The access for swelling, a thin or shiny area, or a scab. Blood pressure, because a very high reading raises the danger of bleeding in the brain. Pulse, because a rise at rest can be the first sign of blood loss. The latest hemoglobin and platelet count, and the ones before them.</p>
<p><strong>Sort what you find into three groups.</strong></p>
<div class="table-wrap"><table>
<thead><tr><th>Finding</th><th>What you do with the anticoagulant</th></tr></thead>
<tbody>
<tr><td><strong>Nothing new.</strong> Usual hemostasis, no bleeding, no procedure, same medicines.</td><td>Proceed with the current order after the standard checks.</td></tr>
<tr><td><strong>Something changed.</strong> New blood thinner, longer bleeding from needle sites, small fall in hemoglobin, tooth extraction, procedure within days, new bruises.</td><td>Hold the dose. Call the physician with the facts. Continue only on a fresh order.</td></tr>
<tr><td><strong>Possible bleeding now.</strong> Black stool, vomiting blood, head injury, new severe headache or neurological sign, rapidly expanding swelling, unexplained low pressure with a fast pulse.</td><td>Give none. Treat this as an emergency. The physician decides whether dialysis goes ahead at all, where, and how.</td></tr>
</tbody></table></div>
<p><strong>Watch the slow leak.</strong> A hemoglobin that drifts from 11.2 to 10.4 to 9.6 g/dL over two months, with a rising need for an erythropoiesis-stimulating agent (ESA), is often filed under &ldquo;anemia of kidney disease.&rdquo; It may be a bowel lesion losing a spoonful a day. It may also be your own circuit, if a dialyzer clots every week. Bring the trend to the physician with both questions.</p>
<p><strong>How to say it.</strong> &ldquo;Doctor, before I give Mr. Ramos his heparin: his stool has been black for two days, he is on aspirin, and his pulse is 104 when it is usually 78. I am holding the heparin. How would you like to proceed?&rdquo; One sentence of finding, one of context, one of what you have already done.</p>
<p><strong>Holding a dose while you call costs a few minutes. A dose that has been given cannot be taken back by apologizing.</strong></p>
"""},
        {"id": "heparin", "nav": "Heparin checks", "tag": "Medication safety", "h2": "Heparin: one drug, several strengths, many ways to be wrong",
         "html": """
<p>Two identical keys hang on the same hook. One opens the kitchen. The other opens the medicine room. The danger is not that anyone is careless. The danger is that the keys look the same. Heparin vials are like this. The picture has a limit: a wrong key does nothing, but a wrong vial still enters the patient.</p>
<p>Heparin is sold in several concentrations. The same volume can hold ten times the dose. It is used as a loading dose, an infusion, a flush, and, in some units, a catheter lock. All of them look like clear water in a syringe. That is why hospitals treat heparin as a high-alert medicine: errors may not happen more often, but the harm is greater when they do.</p>
<p><strong>The check, in order.</strong></p>
<ol>
<li><strong>Read the order.</strong> Today&rsquo;s order, for this patient: the product, the loading dose, the maintenance rate, and the time to stop. Doses are written in <em>units</em>, spelled out. The letter U can be read as a zero.</li>
<li><strong>Ask the risk questions first.</strong> The dose is drawn up only after you know that nothing has changed.</li>
<li><strong>Read the vial aloud.</strong> Name, units per mL, expiry date. Read it when you take it, when you draw it, and before you put it down.</li>
<li><strong>Do the arithmetic, then have it checked.</strong> Volume = dose ordered &divide; units per mL. The second nurse works it out alone, without being told your answer. Two people reading the same wrong number together is not a check.</li>
<li><strong>Label the syringe at once.</strong> Drug, total units, units per mL, patient, time, initials. An unlabeled syringe is discarded, whoever remembers what is in it.</li>
<li><strong>Follow the line with your finger.</strong> The infusion enters after the blood pump and before the dialyzer on most machines. Confirm that the syringe is seated, the clamp is open, and the size set on the machine matches the syringe in the holder. A wrong syringe size gives a wrong dose while the screen shows the right one.</li>
<li><strong>Set and say the stop time.</strong> Write it where the next nurse will see it.</li>
</ol>
<div class="table-wrap"><table>
<thead><tr><th>Where errors hide</th><th>What prevents them</th></tr></thead>
<tbody>
<tr><td>Two strengths stored side by side</td><td>One strength in the treatment area whenever possible. Separate bins. Ask for this in the unit meeting.</td></tr>
<tr><td>The infusion clamp left closed</td><td>The pump runs, the circuit clots, and someone asks for a larger dose. Trace the line before you blame the dose.</td></tr>
<tr><td>The infusion not stopped on time</td><td>Prolonged bleeding after needle removal. Use a timer, not memory.</td></tr>
<tr><td>A catheter lock flushed into the patient</td><td>The lock can hold thousands of units. Withdraw and discard it before connection, every time, both limbs.</td></tr>
<tr><td>Loading dose given twice</td><td>One nurse gives it and charts it at that moment. &ldquo;Did you give the heparin?&rdquo; is answered by the chart, not by a nod.</td></tr>
<tr><td>Yesterday&rsquo;s order, today&rsquo;s patient</td><td>After a hospital stay, a procedure, or a new blood thinner, ask for the order to be written again.</td></tr>
</tbody></table></div>
<p><strong>Even good checkers miss some.</strong> In one dialysis program, trained pharmacists and pharmacy technicians checked 10,608 prepared syringes, including heparin. Both groups judged more than 99.8% of them correctly.[[syringes1997]] That is excellent. It also means that about one or two in every thousand were judged wrongly, in a calm pharmacy, by people whose whole task was checking. A busy turnover is not a calm pharmacy. Build several barriers, not one perfect person.</p>
<p><strong>Low-molecular-weight heparin</strong> is usually one dose at the start. It needs no pump, and it leaves nothing to stop. It is cleared largely by the kidneys, so in your patients its effect lasts longer than the product leaflet for the general public suggests. Ask what the patient received in the hospital. A dose given on the ward in the morning is still working at your chair in the afternoon. In a United States registry of dialysis patients having a coronary procedure, those given a medicine labeled as not recommended in dialysis (enoxaparin, eptifibatide, or both) bled more often in the hospital, 5.6% against 2.9%.[[pci2009]] The study was observational and the doses were not dialysis-circuit doses, but the lesson is general: a drug cleared by the kidney stays.</p>
<p><strong>Which heparin is better?</strong> A Cochrane review of 113 trials with 4,535 participants could not show that low-molecular-weight heparin was safer or less safe than unfractionated heparin for long-term hemodialysis. The certainty was low or very low.[[hepcochrane2024]] Follow the order, and know the behavior of the one you are holding.</p>
<p><strong>Is a blood test needed?</strong> Not for most patients in long-term dialysis. Laboratory monitoring of circuit heparin has not been shown to improve outcomes, target ranges are not clearly defined, and many units adjust the dose by how the circuit looks and how the patient bleeds. Testing is considered in selected patients, such as those at extremes of body weight or with repeated clotting or bleeding.[[hepmon2023]] This makes your record the main dosing instrument. If you do not write how the dialyzer looked, the physician adjusts the dose blind.</p>
<p><strong>If too much was given.</strong> Say so at once. Stop the infusion. Do not remove the needles. Call the physician. Watch for bleeding, check the vital signs, and keep the vial and the syringe. Protamine can reverse unfractionated heparin and only part of low-molecular-weight heparin. It is given by physician&rsquo;s order, with the emergency tray at hand, because it can cause severe reactions of its own.</p>
<p><strong>Order, vial, arithmetic, second pair of eyes, line, stop time. The same six steps on a quiet Sunday and on the worst Monday of the year.</strong></p>
"""},
        {"id": "circuit", "nav": "Reading the circuit", "tag": "Bedside tool", "h2": "A circuit tells you that it is clotting before the alarm does",
         "html": """
<p>Smoke comes before fire. A person who knows the smell acts early, and nothing burns. The person who waits for the siren loses the kitchen. A clotting circuit also gives off smoke. The picture has a limit: not all smoke means fire, and a dark line may only be concentrated blood. You check by looking again after a flush, as the protocol allows.</p>
<p><strong>Look in the same order every time.</strong> Start where blood leaves the patient and follow it home: arterial chamber, dialyzer header, fibers, venous chamber, venous line. Use a light behind the chamber. Look at each check, and look again after every stop of the pump.</p>
<div class="table-wrap"><table>
<thead><tr><th>Stage</th><th>What you see, and what the pressures do</th></tr></thead>
<tbody>
<tr><td><strong>Clean</strong></td><td>Even red color. The chamber surface moves. No threads on the mesh. Pressures are steady at the same pump speed.</td></tr>
<tr><td><strong>Early</strong></td><td>Darker blood. Foam or a thin ring at the surface line. A few dark streaks in the dialyzer that stay after a flush. Pressures are often still normal.</td></tr>
<tr><td><strong>Established</strong></td><td>Clot you can see on the mesh. Many dark fibers. Venous pressure climbs if the clot is in the venous chamber. Transmembrane pressure and the pressure before the dialyzer climb if the clot is in the fibers.</td></tr>
<tr><td><strong>Lost</strong></td><td>Blood in the lines separates or stops moving. The chamber is solid. Pressure alarms repeat. The pump cannot run.</td></tr>
</tbody></table></div>
<p><strong>Give it a number, so that three nurses mean the same thing.</strong> Researchers in Norway used a simple four-step scale for the bubble trap and for the dialyzer.[[flush2006]] The version below follows it. Use your unit&rsquo;s own scale if it has one.</p>
<div class="table-wrap"><table>
<thead><tr><th>Grade</th><th>Venous chamber, and dialyzer after rinse-back</th></tr></thead>
<tbody>
<tr><td>1</td><td>Chamber clean. Dialyzer clean.</td></tr>
<tr><td>2</td><td>Ring of fibrin in the chamber. A few striped fibers, fewer than 5%.</td></tr>
<tr><td>3</td><td>Clot in the chamber. More than 5% of fibers dark.</td></tr>
<tr><td>4</td><td>Chamber or dialyzer clotted through.</td></tr>
</tbody></table></div>
<p><strong>Before you ask for more heparin, ask why.</strong> A rising clot grade has many causes, and only one of them is too little drug.</p>
<ul>
<li><strong>Delivery.</strong> Was the dose given? Was the clamp open? Was the pump syringe seated and moving?</li>
<li><strong>Flow.</strong> Was the pump stopped for long alarms? Is the access failing, so that the real flow is low? Is there recirculation?</li>
<li><strong>Air.</strong> Was the dialyzer primed fully? Is the chamber level low or foaming?</li>
<li><strong>Blood.</strong> Large fluid removal, a hemoglobin above the usual, a transfusion through the circuit, a new infection.</li>
<li><strong>Drug reaction.</strong> New clotting in a patient whose dose has not changed, together with a falling platelet count, may be heparin-induced thrombocytopenia (HIT). More heparin would then be the wrong answer.</li>
</ul>
<p><strong>What to do at each stage.</strong> At the early stage, correct what you can: flow, chamber level, clamp. Report it, and shorten the time between your checks. At the established stage, call the physician now, while the blood can still be returned. The choice between returning the blood early and carrying on is a clinical decision, and it is a good one only if it is made in time. At the last stage, do not force the blood back. Clot and air can reach the lungs. Clamp, disconnect by protocol, keep the access, and estimate the loss.</p>
<p><strong>Count the lost blood.</strong> A lost circuit holds roughly 150 to 250 mL, depending on the dialyzer and the lines. Look up the volume of the set your unit uses. For a patient with anemia, a full circuit lost each month undoes much of the work of the ESA. Record the volume, tell the physician, and plan the next hemoglobin.</p>
<p><strong>Record the grade at every session, good ones included. One bad dialyzer is an event. Three in a row are a finding.</strong></p>
"""},
    ],
    "case": {
        "title": "the needle site that would not stop",
        "html": """
<p><em>This case is invented for teaching. The values are illustrative and are not targets.</em></p>
<p>Mrs. Rosalinda Aquino, 63, has dialyzed through an upper-arm fistula for five years. Her sites usually seal in about eight minutes. On Monday they took 20 minutes. On Wednesday they took 25, and her daughter says the dressing was soaked in the car. Today is Friday. Her venous pressure at the usual pump speed has risen from about 140 to 190 mmHg over three weeks. Last week a cardiologist started a blood thinner for a new irregular heartbeat. The prescription is in her bag. Her heparin order has not changed. The student nurse has already drawn up the usual loading dose.</p>
""",
        "acte": {
            "Assess": "Do not give the drawn-up dose. Two causes are in front of you, and both may be true. A new blood thinner on top of full heparin weakens clotting. A rising venous pressure with longer bleeding suggests a narrowing downstream of the needles, which raises pressure inside the fistula. Read the tablet&rsquo;s name and dose, and the time of the last one. Look and feel along the fistula: a strong pulse in place of a soft thrill, a swelling that does not empty when the arm is raised, thin or shiny skin, a scab. Ask about black stool, gum bleeding, and falls. Check pulse, pressure, and the last hemoglobin.",
            "Communicate": "Call before connection: &ldquo;Mrs. Aquino&rsquo;s sites bled 20 and 25 minutes this week; her usual is eight. Her venous pressure has climbed from 140 to 190 at the same pump speed. A cardiologist started a blood thinner last week, and her heparin order is unchanged. I am holding the heparin. May I have an order for today, and can we arrange an access study?&rdquo; Tell the cardiologist&rsquo;s team that she receives heparin at dialysis. They may not know.",
            "Teach": "Explain it to her and her daughter: &ldquo;Two things are making you bleed longer. One is the new tablet. The other may be a tight spot in your fistula. Please do not stop the tablet on your own. We are calling both doctors.&rdquo; Show the daughter how to press on the exact spot with two fingers, and have her show you. Give them the emergency plan in writing.",
            "Escalate": "If a site bleeds again after 20 minutes of correct pressure, if blood spurts, if the skin over the fistula is thin with a scab, or if she becomes pale, dizzy, or fast in pulse, this is an emergency. Keep pressing, call for help, and call the physician now. She does not go home until bleeding has stopped and the physician has seen her.",
        },
        "task": "Write the call in five sentences or fewer. Then list what you will record after today&rsquo;s needle removal so that the next nurse can see whether the plan worked.",
    },
    "quiz": [
        _q(1, "A half-filled clot is seen in the venous chamber. A colleague wants to give an extra heparin dose to &ldquo;melt it.&rdquo; Why is this wrong?",
           ("Heparin slows new clotting but does not dissolve clot", "Heparin speeds up antithrombin and limits new fibrin. Clot that has formed stays, and the patient carries the extra bleeding risk home."),
           [("Heparin works only if it is given into the arterial chamber, not the venous one", "Heparin circulates with the blood. The site of the dose is not the problem."),
            ("Heparin needs a full day before it has any effect on clotting", "Intravenous heparin acts within minutes."),
            ("Heparin would close the needle sites too quickly at the end of the session", "It does the opposite. It delays closure of the needle sites.")],
           O1, ["hepmon2023"]),
        _q(0, "Which part of the circuit exposes blood to the largest foreign surface?",
           ("The hollow fibers of the dialyzer", "Thousands of fibers give the dialyzer by far the largest surface, so clotting often begins there."),
           [("The arterial and venous needles together with their tubing", "Needles are narrow and matter for flow, but their surface is small."),
            ("The venous drip chamber and its mesh filter", "The chamber clots because of air contact and slow edges, not because of a large surface."),
            ("The heparin infusion line and its syringe", "This is a small side line that carries drug, not the patient&rsquo;s circulating blood.")],
           O1, []),
        _q(3, "Mr. Dizon&rsquo;s platelet count is normal, but his nose bled for 40 minutes. Which explanation fits kidney failure best?",
           ("His platelets are enough in number but work poorly", "Kidney failure disturbs platelet adhesion and aggregation. The count can be normal while the function is not."),
           [("A normal count proves that his clotting is normal, so the nosebleed is due to dry air", "A count measures number, not function."),
            ("Dialysis removes platelets, so his count must be wrong", "Dialysis does not routinely strip out platelets to this degree. Do not dismiss the bleeding."),
            ("His blood has too many red cells, which thins out the platelets", "Most patients in dialysis have fewer red cells. Anemia itself favors bleeding.")],
           O1, ["hemostasis2014"]),
        _q(2, "Before connection, a patient mentions that she slipped in the bathroom last night and bumped her head. She feels well. What comes first?",
           ("Hold the heparin, assess her, and call the physician", "Bleeding inside the skull can be silent at first. The decision about heparin and dialysis belongs to the physician, and it comes before the dose."),
           [("Give half of the loading dose as a compromise and watch her closely", "A nurse does not choose a dose, and half a dose can still enlarge a bleed."),
            ("Proceed, because she has no headache and her blood pressure is normal", "Early symptoms may be absent. A head injury is reported before any anticoagulant."),
            ("Give the usual dose and write the fall in the notes for the next visit", "The information is needed now, not at the next visit.")],
           O2, []),
        _q(1, "What did testing of four published bleeding scores in dialysis patients show?",
           ("They predicted bleeding poorly", "Discrimination was only slightly better than chance, and low-score patients bled more than predicted. Assessment at each session is still needed."),
           [("They were accurate enough to replace the questions asked at the chairside", "The scores performed poorly in this population."),
            ("They worked well only in patients with a fistula, and not in those with a catheter", "This was not the finding of the study."),
            ("They showed that dialysis patients rarely bleed", "Bleeding occurred at about five events per 100 patient-years.")],
           O2, ["ocak2019"]),
        _q(0, "The order is 2,000 units. The vial reads 5,000 units per mL. What volume is drawn up?",
           ("0.4 mL", "2,000 &divide; 5,000 = 0.4 mL. The numbers are for practice only and are not a suggested dose."),
           [("2.5 mL", "This divides the vial strength by the dose. It would give 12,500 units."),
            ("4 mL", "This is a tenfold error and would give 20,000 units."),
            ("0.04 mL", "This is a tenfold error in the other direction and would give 200 units.")],
           O3, [], "Arithmetic practice only; the values are not a recommended dose."),
        _q(3, "Which of these is a true independent double check?",
           ("The second nurse works out the volume alone, then you compare", "An independent answer can expose an error. A shared answer tends to repeat it."),
           [("You read your calculation aloud and the second nurse nods and signs the sheet", "The second nurse has only heard your answer. The same error passes twice."),
            ("You check the syringe twice yourself, once before and once after the patient is connected", "One person repeating a check tends to repeat the same mistake."),
            ("The second nurse signs at the end of the shift after reviewing all the charts", "A check after the dose has been given cannot prevent harm.")],
           O3, []),
        _q(2, "The circuit clots for the second session in a row. The heparin dose has not changed. What do you check first?",
           ("Whether the heparin truly reached the circuit", "A closed clamp or a badly seated syringe is common and easily corrected. Look there before the dose is questioned."),
           [("Whether the physician will double the maintenance dose for the next session", "More drug does not help if it is not being delivered, and it adds risk if the cause lies elsewhere."),
            ("Whether the patient can shorten each session to avoid clotting", "Shorter sessions reduce the dose of dialysis and leave the cause in place."),
            ("Whether saline can be run continuously into the circuit through the whole session", "This adds a large fluid load and does not answer the question.")],
           O4, []),
        _q(1, "At three hours the venous chamber is solid with clot and the pump cannot run. What is the safest action?",
           ("Clamp, disconnect by protocol, and record the blood loss", "Forcing blood through a clotted circuit can send clot and air to the lungs. The blood is lost, and the loss must be counted and reported."),
           [("Squeeze the saline bag hard to push the remaining blood back to the patient", "Pressure can drive clot into the patient."),
            ("Tap the chamber until the clot breaks up, then restart the pump slowly", "Broken clot can travel to the lungs."),
            ("Give the ordered loading dose again and wait ten minutes before restarting", "Heparin does not dissolve formed clot.")],
           O4, []),
    ],
    "reflect": "Think of the last patient whose dialyzer clotted. Was the grade written down? Did anyone ask why, or was the dose simply raised?",
    "practice": {
        "intro": "With a preceptor, at the chair, using your unit&rsquo;s forms and protocol:",
        "items": [
            "Asks the seven bleeding questions in plain Filipino or the patient&rsquo;s own language, and records the answers.",
            "Sorts three patients into nothing new, something changed, or possible bleeding now, and explains why.",
            "Prepares heparin with an independent second calculation, a labeled syringe, a traced line, and a stated stop time.",
            "Grades the venous chamber and the dialyzer at the end of five sessions, and compares the grades with a second nurse.",
            "Runs one ordered heparin-free session, with every flush added to the fluid goal.",
            "Applies two-finger pressure correctly and records the time to hemostasis at each site.",
            "Tapes needles in the unit&rsquo;s standard pattern and keeps the access visible for the whole session.",
            "Teaches one patient and one family member what to do if the access bleeds at home, and has them show it back.",
        ],
    },
    "readings": [
        ["af-anticoagulation-ckd-dialysis.html", "Atrial fibrillation and blood thinners in kidney disease: why the decision is hard and what the trials found."],
        ["dialysis-access-care.html", "The patient view of access care. Use it for teach-back."],
    ],
    "calcs": ["calc-4ts-hit.html", "calc-af-anticoagulation.html"],
    "external": [
        ("American Society of Hematology guideline on heparin-induced thrombocytopenia (2018)", "https://doi.org/10.1182/bloodadvances.2018024489"),
        ("Kidney Care UK: controlling bleeds from a fistula or graft", "https://www.kidneycareuk.org/about-kidney-health/treatments/dialysis/put-lid-on-it/"),
    ],
    "terms": [
        ("Antithrombin", "A natural blood protein that captures thrombin and other clotting enzymes. Heparin makes it work much faster."),
        ("Thrombin", "The enzyme that turns fibrinogen into fibrin, the threads of a clot."),
        ("Fibrin", "Protein threads that hold a clot together. They appear as pale strands or a ring in a chamber."),
        ("Hemostasis", "The stopping of bleeding. After needle removal, the time until the site stays dry without pressure."),
        ("High-alert medicine", "A medicine that causes serious harm when an error is made, even if errors are not more common."),
        ("Independent double check", "Two people work out the answer separately and only then compare."),
        ("Loading dose", "A first, larger dose given at the start of the session."),
    ],
    "image": {"file": "renal-nursing-20-anticoagulation-bleeding-safety",
              "alt": "A hemodialysis nurse presses gauze with two fingers over a patient&rsquo;s fistula after removing the needle, with the dialysis machine behind them.",
              "purpose": "Show bleeding safety as patient, hands-on work at the end of a session.",
              "scene": "", "focal": "", "setting": "", "details": "", "exclusions": "", "archetype": "", "reviewer": ""},
    "flags": [
        "New module, not yet signed off. All cases, names, and patient values are invented and illustrative.",
        "No heparin dose, infusion rate, or stop time is recommended. The one dose calculation is arithmetic practice.",
        "The circuit volume of 150 to 250 mL is a general figure for adult sets; the unit&rsquo;s own set governs.",
        "The four-step clot scale is adapted from Sagedal and colleagues (2006); it is a description tool, not a validated dosing rule.",
        "Protamine is mentioned only as an ordered treatment; no dose is given.",
    ],
    "crosswalk": {
        "ph": "Philippine dialysis nurse training: anticoagulation, medication safety, bleeding, and emergency response within the nurse's scope",
        "anna": "Hemodialysis: anticoagulation, vascular access, and complications of treatment",
        "edtna": "Hemodialysis care: anticoagulation, access care, and prevention of blood loss",
        "nncc": "Hemodialysis: anticoagulation management and treatment complications",
    },
}
