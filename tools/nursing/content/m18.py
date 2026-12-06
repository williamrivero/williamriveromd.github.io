# -*- coding: utf-8 -*-
# Module 18 (Dec 6 2026): reliever, per diem, float, agency, and returning nurses in an unfamiliar unit.
# Base sections: who, why, evidence, layers, confirm. m18_x.py adds the two worked cases (A, B), boundaries, infection prevention,
# handover, fatigue, the reliever program for managers, and the printable checklist; the base "case" below is Case C.
# Scope (Dr. Rivero, Dec 6 2026): clinical safety only. No pay, contracts, agency terms, or labor law.
MODULE = {
    "sub": "What a skilled nurse must confirm before she connects her first patient in a unit she does not know, what she declines until she is signed off there, and what she owes the next shift before she walks out.",
    "desc": "Module 18 of the Nephrology Nursing & Hemodialysis self-study series: orientation for reliever, per diem, float, agency, and returning nurses; the four layers of orientation, the ten pre-connection confirmations, tasks to decline until signed off, handover, incident reporting, and fatigue from stacked shifts, with a printable orientation checklist.",
    "keywords": "reliever nurse dialysis, per diem nurse hemodialysis orientation, float nurse unfamiliar unit, dialysis unit orientation checklist, nurse handover SBAR dialysis, incident report near miss dialysis, nurse fatigue stacked shifts, competency sign-off Philippines",
    "objectives": [
        "Distinguish reliever, per diem, float, agency, and returning nurses, and explain why each needs unit-specific orientation regardless of experience.",
        "Describe the four layers of reliever orientation (credentialing, supervised unit orientation, shift-start briefing, keeping current) and who owns each.",
        "Complete a pre-connection safety confirmation for an unfamiliar unit.",
        "Identify tasks a reliever must decline until validated in this unit, and decline them professionally.",
        "Apply infection-prevention, handover, documentation, and incident-reporting duties that do not end when the shift does.",
        "Recognize fatigue risk from stacked shifts across units and apply the unit&rsquo;s rest rules.",
    ],
    "sections": [
        {"id": "who", "nav": "Who is a reliever?", "tag": "Mental model", "h2": "A good driver in a borrowed car",
         "html": """
<p>Most reliever shifts go smoothly. The ones that go wrong rarely fail because the nurse lacks skill. They fail because one unfamiliar detail meets a gap that nobody noticed: a different machine, a different reuse label, a different number to call at night. Your work is to find those differences before the first patient is connected, and to work only inside what this unit has signed you off to do.</p>
<p><strong>The picture.</strong> Think of a good driver handed the keys to a borrowed car. She can drive. She still checks where the lights, the wipers, and the handbrake are before she pulls out of the garage. A driver who does not check is not a bad driver. She is a driver who has not yet met this car.</p>
<p>The picture has a limit. A dialysis unit is not only a different machine. It is a different set of processes: who signs the water log and when, how dialyzers are labeled, which patients are on dedicated machines, who gives heparin, who answers the phone at 2 a.m. Two units can use the same machine model and still run on different rules.</p>
<p><strong>Who this module is for.</strong> The terms overlap, and units use them loosely. Here they mean the following.</p>
<div class="table-wrap"><table><thead><tr><th>Term</th><th>What it means here</th><th>What stays the same for all of them</th></tr></thead><tbody>
<tr><td>Reliever</td><td>A qualified nurse on the unit&rsquo;s reliever list, called in to cover an open shift</td><td>Each one is new to this unit&rsquo;s system, even if she is experienced</td></tr>
<tr><td>Per diem nurse</td><td>A nurse who works shifts as they are offered, not on a fixed schedule</td><td>The same orientation, sign-offs, and currency rules as any other nurse here</td></tr>
<tr><td>Float nurse</td><td>A nurse moved from another area or another unit of the same organization to cover this one</td><td>She is counted only for the assignments she is signed off to do here</td></tr>
<tr><td>Agency nurse</td><td>A nurse placed by an outside staffing source</td><td>Her license and training are verified, and the unit still owns her orientation</td></tr>
<tr><td>Returning nurse</td><td>A nurse back after long leave, a long gap in shifts, or a change of machine</td><td>Time away counts as unfamiliarity, so she is re-oriented</td></tr>
</tbody></table></div>
<p>The Head Nurse track (<a href="dialysis-head-nurse-13-scheduling-and-attendance.html">Module 13</a>) treats the reliever pool from the manager&rsquo;s side. The Charge Nurse track (<a href="dialysis-charge-nurse-03-building-the-assignment.html">Module 3</a>) shows how a float nurse is counted in the assignment. This module speaks to the reliever herself.</p>
<p><strong>Your skill travels with you. This unit&rsquo;s system does not.</strong></p>
"""},
        {"id": "why", "nav": "Why orientation", "tag": "Mechanism", "h2": "Why a skilled nurse still needs orientation",
         "html": """
<p><strong>How harm happens.</strong> A dialysis shift is protected by many small safeguards. A checked water log. A labeled dialyzer. A named person to call. A treatment sheet in a familiar layout. Each safeguard has holes, and on most days the holes do not line up. Harm usually needs several holes to line up on the same morning. <a href="dialysis-head-nurse-13-scheduling-and-attendance.html">Head Nurse Module 13</a> follows one such Tuesday.</p>
<p>A reliever can widen those holes without meaning to. She does not know which safeguard this unit relies on most. She may assume the water log is signed at six, when this unit signs it at six-thirty. She may assume a labeled dialyzer was checked by the previous nurse, when here each nurse rechecks it. None of this is carelessness. It is missing information, and missing information is exactly what orientation supplies.</p>
<p><strong>What you notice at the bedside.</strong> The warning signs of an unmet gap are small and early: a screen you cannot read at a glance, a drawer you open twice, a name you do not know when you need it, an alarm you have to think about. If you must stop and think about where something is, ask. A pause at six o&rsquo;clock costs a minute. The same pause at the alarm costs more.</p>
<p><strong>Where the system matters most.</strong> Whether a reliever is safe depends on the unit as much as on the reliever. A unit that orients her, pairs her on day one, and matches her assignment to her sign-offs protects her and her patients. A unit that hands her a full assignment and a phone number protects no one. The evidence in the next section points the same way.</p>
<p><strong>Your skill travels with you. This unit&rsquo;s system does not.</strong></p>
"""},
        {"id": "evidence", "nav": "Evidence", "tag": "Evidence", "h2": "What is known about temporary nurses and patient safety",
         "html": """
<p>Studies in United States hospitals are observational and mixed. They suggest that harm comes less from the reliever than from a unit that does not orient or support her. No study has tested a reliever orientation program in dialysis units.</p>
<p><strong>Mortality and failure to rescue.</strong> In a cross-sectional study of 40,356 nurses in 665 hospitals in four states, linked to about 1.3 million patients, hospitals with more agency-employed supplemental nurses appeared to have higher mortality (odds ratio 1.06) and higher failure to rescue (odds ratio 1.05). Those hospitals also had poorer work environments, and once the work environment was taken into account, the relationships were no longer statistically significant.[[aiken2013]] Cross-sectional data cannot show cause. The reading that fits the data is that the environment around the temporary nurse matters more than her employment status.</p>
<p><strong>Falls, back injuries, and medication errors.</strong> A study of 4,954 registered nurses on 277 nursing units in 142 hospitals found that units with more than 15% of hours worked by external temporary registered nurses reported more patient falls and more nurse back injuries. Units with 5% to 15% reported fewer medication errors than units with none.[[bae2010]] These are associations reported by nurses, not measured effects of any practice. They do not tell a unit what share of relievers is safe.</p>
<p><strong>Infections.</strong> In a retrospective study of 12 intensive care units (ICUs), 144 unit-months in all, the use of temporary nursing staff was not significantly associated with central line-associated bloodstream infection or ventilator-associated pneumonia. Nurses&rsquo; perceptions of staffing adequacy were associated with them. The authors call for a systematic approach to helping temporary nurses adjust.[[bae2015]] The study was small and observational.</p>
<p><strong>What this means for you.</strong> None of these studies was done in a dialysis unit, and none tested orientation. They do not show that relievers are safe or unsafe. They show that the unit&rsquo;s support is the variable worth fixing. That is what the rest of this module teaches, and it is reasoning from the evidence, not a proven program.</p>
<p><strong>The risk sits less in the reliever than in an unoriented, unsupported shift. Ask for the orientation; build it where you manage.</strong></p>
"""},
        {"id": "layers", "nav": "Four layers", "tag": "Orientation", "h2": "The four layers of reliever orientation",
         "html": """
<p>Orientation is not one event. It has four layers. Each layer has an owner and a proof on file. If a layer is missing, ask for it before you take an assignment.</p>
<div class="table-wrap"><table><thead><tr><th>Layer</th><th>Who owns it</th><th>What is checked</th><th>Proof on file</th></tr></thead><tbody>
<tr><td>1. Credentialing (once, before the first shift)</td><td>Head nurse, with the unit&rsquo;s compliance staff</td><td>Valid Professional Regulation Commission (PRC) registered nurse license; recognized hemodialysis nurse training; Basic Life Support (BLS) and Advanced Cardiovascular Life Support (ACLS) as the unit&rsquo;s policy requires; hepatitis B status and serologies as current Department of Health (DOH) dialysis-facility licensing standards require; a file opened in the unit&rsquo;s competency record</td><td>Copies and dates in your file</td></tr>
<tr><td>2. Supervised orientation (before you work alone)</td><td>A named preceptor</td><td>Two paired shifts with the preceptor, using a dated checklist, with sign-offs for each skill you will be assigned</td><td>Signed checklist: skill, date, validator</td></tr>
<tr><td>3. Shift-start briefing (every shift)</td><td>The charge nurse</td><td>Your assignment matched to your sign-offs; each patient&rsquo;s specific risks; who is charge; who is the physician on duty</td><td>The day&rsquo;s assignment sheet</td></tr>
<tr><td>4. Keeping current (ongoing)</td><td>Head nurse and you</td><td>At least one shift every 3 months; re-orientation after 3 months with no shift; re-orientation for any new machine model; sign-offs rechecked yearly</td><td>Dated entries in the competency record</td></tr>
</tbody></table></div>
<p><strong>Why two paired shifts.</strong> One shift shows you the unit. The second shows you the part you missed on the first. The paired shift is also when the preceptor sees you work, which is what turns a license on paper into a sign-off.</p>
<p><strong>Staying on the list, and coming back.</strong> Two thresholds govern currency, and they coincide. To stay on the reliever list, you work at least one shift every 3 months. If 3 months pass with no shift, you return with one paired shift before you work alone. They are the same line seen from two sides: at the 3-month mark, either you have worked and are current, or you have not and you are re-oriented. A new machine model triggers re-orientation at any time, whatever your last shift date. Sign-offs are rechecked every year.</p>
<p>Your unit may set stricter rules. Where your unit&rsquo;s protocol or the Attending Nephrologist&rsquo;s guidance differs from this module, follow the unit&rsquo;s protocol and ask.</p>
<p><strong>Credentials get you on the list. Sign-offs decide what you may do on the day.</strong></p>
"""},
        {"id": "confirm", "nav": "Ten confirmations", "tag": "Before you connect", "h2": "Before your first connection: the ten confirmations",
         "html": """
<p>Before you connect your first patient, confirm these ten things. You do not need to memorize the answers. You need to know where to find them and whom to ask. Always follow your unit&rsquo;s protocol and ask the Attending Nephrologist for guidance where an order or a limit is unclear.</p>
<div class="table-wrap"><table><thead><tr><th>#</th><th>Confirm</th><th>What a good answer sounds like</th></tr></thead><tbody>
<tr><td>1</td><td>Machine model, alarm screens, and alarm limits</td><td>&ldquo;This is the model I trained on, and I have seen its alarm screens,&rdquo; or &ldquo;This model is new to me; I need a walk-through and the quick-reference card first.&rdquo; Alarm limits are set per order and protocol, not by you.</td></tr>
<tr><td>2</td><td>Water and disinfection log, signed for today</td><td>You have seen today&rsquo;s entry, who signed it, and where the log is kept.</td></tr>
<tr><td>3</td><td>Crash cart location and your code role</td><td>You can walk to the cart and name the job you would do in a code.</td></tr>
<tr><td>4</td><td>Isolation stations and dedicated hepatitis B (HBV) and hepatitis C (HCV) machines</td><td>You know which stations and machines are dedicated, following DOH rules, and how this unit marks them.</td></tr>
<tr><td>5</td><td>Dialyzer reuse labeling and checks, or single use</td><td>You know whether this unit reuses, how a label reads, and what you check before you connect.</td></tr>
<tr><td>6</td><td>Anticoagulation standing orders</td><td>You know where the orders are and who may give what, per order.</td></tr>
<tr><td>7</td><td>Medication policy: heparin, erythropoiesis-stimulating agent (ESA), iron, and who gives what</td><td>You know which medicines are given at the chair, by whom, and where each is charted.</td></tr>
<tr><td>8</td><td>Charting system and treatment sheet layout</td><td>You can find where each entry goes before the first entry is due.</td></tr>
<tr><td>9</td><td>Escalation chain with working numbers: charge nurse, physician on duty, Attending Nephrologist</td><td>You have the numbers in front of you and know who is called first.</td></tr>
<tr><td>10</td><td>Your assignment matched to what you have been signed off on</td><td>You have read your assignment against your sign-offs and raised any mismatch now.</td></tr>
</tbody></table></div>
<p><strong>How to ask.</strong> Say it plainly at the start of the shift: &ldquo;I am new to this unit. Can you show me the water log, the crash cart, and the isolation stations before I connect?&rdquo; A charge nurse who is asked at six is glad of it. A charge nurse who is told nothing until the alarm sounds has lost the time she could have spent helping you.</p>
<p>A printable checklist with these ten items, credential lines, and sign-off columns is in the last section of this module. Each unit fills it in for its own machines and rules.</p>
<p><strong>If you cannot answer one of the ten, ask before you connect, not during the alarm.</strong></p>
"""},
    ],
    "case": {
        "title": "Case C: leaving for the next job",
        "html": """
<p><em>This case is invented for teaching. The names and values are illustrative and are not targets.</em></p>
<p>Ms. Marites Lim, a reliever, is on her fourth shift at a stand-alone hemodialysis unit near Marilao. Her shift ends at 14:00. She has another shift at a different unit at 14:30. At 13:20, Mrs. Soledad Cruz had a drop in blood pressure to 88/52 (illustrative) in the last hour of treatment. It settled after the nurse followed the unit&rsquo;s protocol and notified the physician on duty. At 13:40, while closing the treatment sheet, Ms. Lim sees that the heparin ordered for Mr. Gil Ramos was not charted as given at the start of his session. At 13:50 the charge nurse, Mr. Paolo Reyes, is on the phone with a supplier, and the oncoming nurse, Ms. Amy Tan, is already on the floor.</p>
""",
        "acte": {
            "Assess": "Assess both patients first. Mrs. Cruz: current blood pressure, symptoms, access site, and what was done and when. Mr. Ramos: check the order and the treatment sheet, look at the circuit, and look for signs the omission matters now. Do not give a dose that was not ordered for this moment; ask for direction.",
            "Communicate": "Give an SBAR (Situation, Background, Assessment, Recommendation) handover to Ms. Tan by name, in person, with the sheet in hand. Tell Mr. Reyes about the missed heparin as soon as he is free, and ask whether the physician on duty needs a call now. Chart the hypotensive episode and the omission in the record, with times, and what you saw.",
            "Teach": "Name the reason, not the person. Tell the oncoming nurse what to watch for in the next hour and what you do not know. If you are unsure how this unit files an incident report, ask Mr. Reyes for the form and the steps now. Do not leave the question for the next shift.",
            "Escalate": "File the incident report for the missed dose before you leave, and report the hypotensive episode through the unit&rsquo;s channel as the protocol requires. If finishing will make you late for the next shift, call that unit now and tell them. Your second employer can wait ten minutes. A patient cannot be left without a handover.",
        },
        "task": "Write the SBAR handover to Ms. Tan in six sentences or fewer, covering both patients, using only what the case gives you. Then write the two lines you would chart.",
    },
    "quiz": [
        {"stem": "A reliever with eight years of dialysis experience is offered a full assignment at a unit she has never worked in, on a machine model she has used before. What should she do first?",
         "options": [
             ("Connect her patients; her experience covers the unit&rsquo;s routines", False, "Experience elsewhere does not tell anyone how this unit does its processes, such as the water log, reuse labels, and escalation numbers."),
             ("Confirm the ten pre-connection items and have her assignment matched to what she has been signed off on here", True, "Her skill travels with her; this unit&rsquo;s system does not. The confirmations and the sign-off match are the first job."),
             ("Ask the patients how this unit usually does things", False, "Patients are not the source of the unit&rsquo;s protocol, and this shifts the unit&rsquo;s job onto them."),
             ("Wait until the first alarm to learn where things are", False, "If you cannot answer one of the ten, you ask before you connect, not during the alarm."),
         ],
         "objective": "Complete a pre-connection safety confirmation for an unfamiliar unit.",
         "sources": ["aiken2013"], "flag": ""},
        {"stem": "Which description of the four layers of reliever orientation is correct?",
         "options": [
             ("Credentialing, supervised unit orientation, a briefing at the start of every shift, and keeping current", True, "These are the four layers, each with an owner and a proof on file."),
             ("A license check, a tour of the unit, a uniform, and a locker", False, "A tour does not check skills or match assignments to sign-offs."),
             ("A written test, a handbook, a login, and a schedule", False, "None of these confirms that the nurse can work safely in this unit."),
             ("One orientation shift, then no further checks", False, "Currency, re-orientation, and yearly rechecks are part of orientation."),
         ],
         "objective": "Describe the four layers of reliever orientation (credentialing, supervised unit orientation, shift-start briefing, keeping current) and who owns each.",
         "sources": ["anna7"], "flag": ""},
        {"stem": "A nurse worked her last shift at this unit four months ago and is called for an open shift today. What is the correct course?",
         "options": [
             ("Work alone; her sign-offs are still on file", False, "After 3 months with no shift she returns with one paired shift first."),
             ("Work alone but ask for extra supervision during the first hour", False, "The unit&rsquo;s rule is a paired shift, not informal supervision."),
             ("Return with one paired shift before working alone", True, "Three months with no shift triggers re-orientation, which on return is one paired shift."),
             ("Complete a written quiz and start the shift", False, "A quiz does not replace a paired shift."),
         ],
         "objective": "Describe the four layers of reliever orientation (credentialing, supervised unit orientation, shift-start briefing, keeping current) and who owns each.",
         "sources": [], "flag": "Thresholds follow the rules stated in this module; confirm against your unit&rsquo;s policy."},
        {"stem": "At 6:15 the charge nurse hands a reliever the assignment for the day. It includes a patient with a tunneled catheter, and the reliever has not been signed off for catheter care in this unit. What is the best response?",
         "options": [
             ("Accept it and ask the nurse beside her for help as needed", False, "Informal help is not a sign-off; a task you are not signed off for is declined."),
             ("Accept it quietly because declining may look like refusing the shift", False, "Staying silent puts the patient at risk and leaves the gap hidden."),
             ("Decline the task, ask who can take it, and ask to be checked on it next shift", True, "The charge nurse reassigns and the head nurse arranges the sign-off."),
             ("Do the part she is comfortable with and leave the rest for the next shift", False, "Splitting a task without agreement leaves it unfinished and unowned."),
         ],
         "objective": "Identify tasks a reliever must decline until validated in this unit, and decline them professionally.",
         "sources": [], "flag": ""},
        {"stem": "A reliever finds at the end of the shift that a hypotensive episode was not charted. She is due at another unit in 40 minutes. What should she do?",
         "options": [
             ("Leave on time and tell the oncoming nurse on the phone tonight", False, "The shift ends when the handover is signed, not when the clock says."),
             ("Complete the charting, hand over to a named nurse, and file the report before leaving, and tell the next unit she may be late", True, "Handover, charting, and incident reporting are owed before leaving."),
             ("Ask a colleague to chart it from her memory after she leaves", False, "Charting by someone who did not see the event is unreliable."),
             ("Wait for the head nurse to ask about it", False, "The report protects the next shift and should not wait to be requested."),
         ],
         "objective": "Apply infection-prevention, handover, documentation, and incident-reporting duties that do not end when the shift does.",
         "sources": [], "flag": ""},
    ],
    "reflect": "Think of the last time you worked in a place that was new to you. What did you have to find out in the first hour that nobody had told you? Which of the ten confirmations would have saved you time?",
    "practice": {
        "intro": "With a preceptor, complete two paired shifts in the unit, working through the unit&rsquo;s own orientation checklist.",
        "items": [
            "Completes the ten pre-connection confirmations aloud with the preceptor before the first connection.",
            "Names the unit&rsquo;s escalation chain with working numbers: charge nurse, physician on duty, Attending Nephrologist.",
            "Locates the crash cart, the water and disinfection log, the isolation stations, and the dedicated HBV and HCV machines.",
            "Reads the assignment against her sign-offs and declines tasks she is not yet signed off for, using a respectful script.",
            "Gives an SBAR handover to a named nurse and completes the treatment sheet before leaving.",
            "Files an incident or near-miss report in the unit&rsquo;s format and explains why it is done before leaving.",
        ],
    },
    "readings": [
        ["code-blue-acls-dialysis-unit.html", "The cardiac arrest response in a dialysis unit, which every reliever must know in this unit&rsquo;s layout."],
        ["hemodialysis-complications.html", "The main complications of a session and why a reliever needs the unit&rsquo;s own response routines."],
    ],
    "calcs": [],
    "external": [],
    "terms": [
        ("Reliever", "A qualified nurse on the unit&rsquo;s list, called in to cover an open shift."),
        ("Per diem nurse", "A nurse who works shifts as they are offered, not on a fixed schedule."),
        ("Float nurse", "A nurse moved from another area or unit to cover this one."),
        ("Preceptor", "An experienced nurse named to work beside a learner and sign off skills."),
        ("Sign-off", "A dated record, signed by a validator, that a nurse has shown a skill in this unit."),
        ("Competency record", "The unit&rsquo;s file of each nurse&rsquo;s credentials, sign-offs, and dates."),
        ("Re-orientation", "A paired shift with a preceptor after a long gap or when a new machine model arrives."),
        ("Near miss", "An event that could have caused harm but did not reach the patient."),
    ],
    "image": {"file": "renal-nursing-18-reliever",
              "alt": "A reliever nurse and the charge nurse stand beside a hemodialysis machine at the start of a shift, reviewing the alarm quick-reference card together.",
              "purpose": "Show the shift-start briefing as a calm, shared check between a reliever and the charge nurse.",
              "scene": "", "focal": "", "setting": "", "details": "", "exclusions": "", "archetype": "", "reviewer": ""},
    "flags": [
        "Placement, title, credential minimum, two paired shifts, 3-month currency and re-orientation thresholds, and clinical-safety-only scope were fixed by the course owner on Dec 6 2026.",
        "The credential line names no specific certifications by design. The hepatitis B and serology requirement is stated as per current DOH dialysis-facility licensing standards; a reviewer should confirm the current text before publication.",
        "The evidence section uses only the three PubMed-verified studies (Aiken 2013; Bae 2010; Bae 2015). All are observational, from United States hospitals, and none tested orientation or involved a dialysis unit.",
        "All cases are invented. Clinical values in cases are illustrative and are not targets. Case names are fictional.",
        "No claim is made about dedicated-machine rules beyond that DOH rules govern them; the unit protocol and the Attending Nephrologist decide details.",
    ],
    "crosswalk": {
        "ph": "Philippine dialysis nurse training: orientation, competency validation, handover, documentation, and reporting within the nurse's scope",
        "anna": "Professional practice, safety, and communication in nephrology nursing",
        "edtna": "Safe practice, teamwork, and continuity of care in kidney care",
        "nncc": "Professional practice, patient safety, and quality in nephrology nursing",
    },
}


# Spread the keyed answers across positions A to D (rotation keeps each rationale with its option).
def _spread(items, start=0):
    for i, q in enumerate(items):
        k = (i + start) % 4
        q["options"] = q["options"][-k:] + q["options"][:-k] if k else q["options"]
_spread(MODULE["quiz"], 1)
