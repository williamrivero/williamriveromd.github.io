# -*- coding: utf-8 -*-
# Module 18 expansion: Cases A and B, boundaries, infection prevention across units, handover and incidents, fatigue,
# the reliever program for managers, and the printable checklist. Ten more quiz items (bank total 15).
OBJECTIVES = []
EXTRA = [
    {"after": "confirm", "id": "case-a", "nav": "Case A", "tag": "Worked case", "h2": "Case A: the alarm she did not recognize",
     "html": """
<p><em>This case is invented for teaching. The names and values are illustrative and are not targets.</em></p>
<p>Ms. Joanna Dizon is a reliever on her second shift at a unit near Angeles City. Her usual unit uses a different machine model. At 6:00 she was shown her stations and told the charge nurse, Ms. Tess Manalo, that she had worked on &ldquo;a similar machine.&rdquo; She did not ask for the alarm quick-reference card, and nobody offered it. At hour two, one of her machines shows a red banner and a message she does not recognize. The pump has not stopped. The patient, Mang Delfin Ocampo, says he feels fine.</p>
<p><strong>What she should have confirmed at 6:00.</strong> Confirmation 1 of the ten: the machine model, its alarm screens, and who sets the limits. A &ldquo;similar&rdquo; machine is not the same machine. At 6:00 the right sentence was &ldquo;This model is new to me. Can someone walk me through its alarm screens first?&rdquo;</p>
<p><strong>What she does now.</strong> She does not silence the alarm and guess. She looks at the patient first: color, symptoms, the access site, and the lines from patient to machine. If the screen or her assessment shows a danger of the kinds the unit&rsquo;s protocol names, such as blood in the line, air, or a patient in distress, she stops the blood pump and clamps as the unit&rsquo;s protocol directs. Then she calls the charge nurse. If the message does not indicate danger, she still calls before she acts on a screen she cannot read. She reads the message aloud to the charge nurse in the words on the screen.</p>
<p><strong>How the unit closes the gap afterward.</strong> The charge nurse documents the event. The unit puts a quick-reference card for each machine model at the station and adds &ldquo;show the alarm screens for this model&rdquo; to the shift-start briefing for any nurse new to it. The head nurse books a paired shift for Ms. Dizon on this model and records the sign-off.</p>
<p><strong>The best time to read an alarm screen is before it alarms.</strong></p>
"""},
    {"after": "case-a", "id": "boundaries", "nav": "What to decline", "tag": "Boundaries", "h2": "What you decline until you are signed off here",
     "html": """
<p>Your license says what you may do in the Philippines. Your sign-offs say what you may do in this unit. Until a validator has signed you off here, you decline five kinds of task. Declining is not refusing the shift. It is saying exactly which part of the assignment you cannot yet do safely.</p>
<div class="table-wrap"><table><thead><tr><th>Decline until signed off</th><th>Why it needs a unit sign-off</th></tr></thead><tbody>
<tr><td>Catheter care and exit-site care</td><td>Each unit sets its own connection and care routine; the catheter is a direct line to the bloodstream</td></tr>
<tr><td>First cannulation of a new arteriovenous fistula (AVF) or graft (AVG)</td><td>A new access is fragile; a failed first needling can lose it, and the unit decides who attempts it</td></tr>
<tr><td>Isolation patients</td><td>Isolation stations and dedicated machines differ by unit, and DOH rules govern dedicated HBV and HCV machines</td></tr>
<tr><td>Charge duty</td><td>The charge nurse knows the unit&rsquo;s people, escalation chain, and exceptions, and a reliever does not yet</td></tr>
<tr><td>Unfamiliar modalities: hemodiafiltration (HDF), continuous renal replacement therapy (CRRT), sustained low-efficiency dialysis (SLED)</td><td>Each has its own circuit, alarms, and orders, and your experience of another unit&rsquo;s setup does not transfer</td></tr>
</tbody></table></div>
<p><strong>How to decline without conflict.</strong> Use a plain script and a plan: &ldquo;I am not yet signed off for catheter care in this unit. Can it go to ___, and can I be checked on it next shift?&rdquo; You are not asking to be excused. You are asking for the assignment to match what the unit has verified.</p>
<p><strong>Who decides.</strong> The charge nurse reassigns the task. The head nurse arranges the sign-off. You do not make the reassignment yourself, and you do not ask a patient or a colleague to cover quietly. If a reassignment cannot be made and the patient needs the task now, call the charge nurse and the physician on duty, and follow the unit&rsquo;s protocol. Ask the Attending Nephrologist for guidance where an order or a limit is unclear.</p>
<p><strong>Only what you have been signed off for goes on your assignment; the rest goes back to the charge nurse, with a plan.</strong></p>
"""},
    {"after": "boundaries", "id": "case-b", "nav": "Case B", "tag": "Worked case", "h2": "Case B: the six-week-old fistula",
     "html": """
<p><em>This case is invented for teaching. The names and values are illustrative and are not targets.</em></p>
<p>Ms. Aileen Navarro, a per diem nurse, finishes her paired shifts and is on her first shift alone. At the briefing, the charge nurse, Mr. Rey Bautista, assigns her a patient with an AVF created six weeks ago. The sheet says it is to be needled today for the first time. Ms. Navarro has cannulated fistulas for years in another unit. She has not been signed off for first cannulation of a new access here.</p>
<p><strong>What she says.</strong> She speaks before she walks to the chair: &ldquo;I am not yet signed off for first cannulation of a new fistula in this unit. Can this one go to a nurse who is, and can I watch and be checked on it next shift?&rdquo; She says it politely, to the charge nurse, at the briefing, and offers to take another patient in exchange.</p>
<p><strong>What happens.</strong> Mr. Bautista reassigns the patient to a nurse who is signed off. He gives Ms. Navarro a patient with a mature access instead. The head nurse, Ms. Corazon Villanueva, books a shift for Ms. Navarro to be observed on a first cannulation with a preceptor, and records the date on her checklist.</p>
<p><strong>What would have gone wrong.</strong> Had she accepted the assignment, she would have been guessing at the unit&rsquo;s routine for a fragile access that cannot easily be redone. The patient would have borne the cost of her learning.</p>
<p><strong>Declining a task you are not signed off for is part of the job, not a refusal of it.</strong></p>
"""},
    {"after": "case-b", "id": "ipc", "nav": "Infection prevention", "tag": "Infection prevention", "h2": "Infection prevention when you move between units",
     "html": """
<p>You may work in more than one unit in a week. What you carry from one to another is a route for infection. This section covers what you carry and what you follow.</p>
<p><strong>Carry nothing between units.</strong> Do not bring supplies, tapes, personal scissors, or a stethoscope that has not been cleaned from one unit to the next. Follow this unit&rsquo;s uniform and footwear rules. Change as the unit requires, and do not wear one unit&rsquo;s protective equipment into another.</p>
<p><strong>Your own protection.</strong> Your hepatitis B status and serology documentation are part of your credential file, kept as current DOH dialysis-facility licensing standards require. Bring your records, update them as the unit asks, and report any exposure at once through the unit&rsquo;s channel.</p>
<p><strong>Follow this unit&rsquo;s isolation logic.</strong> The unit you worked in yesterday may handle isolation differently: different stations, different markings, different machines. DOH rules govern dedicated HBV and HCV machines, and each unit applies them in its own layout. Do not assume. Ask where the isolation stations are and how a dedicated machine is marked before you set up.</p>
<p><strong>Hand hygiene at the station.</strong> The moments are the same in every unit: before touching a patient, before a clean or aseptic task, after body fluid exposure, after touching a patient, and after touching the patient&rsquo;s surroundings. Do them here as you do them anywhere.</p>
<p><strong>Your hands and your bag travel with you. Keep both clean, and follow this unit&rsquo;s isolation map, not your memory of the last one.</strong></p>
"""},
    {"after": "ipc", "id": "handover", "nav": "Handover", "tag": "Handover", "h2": "Handover, documentation, and incidents before you leave",
     "html": """
<p>You work for the patients of this shift until the next nurse has taken over. Three duties do not end when the clock says the shift is over: handover, charting, and reporting.</p>
<p><strong>Handover.</strong> Give an SBAR handover to a named nurse, in person, with the sheet in hand. Situation: what is happening now. Background: what led to it. Assessment: what you think and what you do not know. Recommendation: what the next nurse should watch for and do. Name the nurse, and wait until she has understood and accepted it.</p>
<p><strong>Documentation.</strong> Finish charting before you leave. Write what you saw, what you did, the time, and whom you told. Do not leave entries for a colleague to complete from memory, and do not alter an entry after the fact. If you need to correct something, follow the unit&rsquo;s method and date it.</p>
<p><strong>Incidents and near misses.</strong> A missed dose, a mislabeled dialyzer, a wrong station, a fall that was caught, an alarm that was silenced: report each in the unit&rsquo;s format before you leave for another job. Your report protects the next shift because it tells them what to look for and gives the unit a chance to fix the gap. A near miss is a gift of information, because nobody was harmed. Reporting it is not a confession; it is how the unit learns.</p>
<div class="table-wrap"><table><thead><tr><th>If you leave without</th><th>What can follow</th></tr></thead><tbody>
<tr><td>A named handover</td><td>The next nurse learns of a hypotensive episode when the patient cramps in hour two</td></tr>
<tr><td>Finished charting</td><td>A dose or a time cannot be reconstructed, and the next decision rests on a guess</td></tr>
<tr><td>An incident report</td><td>The gap stays open, and the same event waits for the next reliever</td></tr>
</tbody></table></div>
<p>If a handover will make you late for the next job, call the next unit and say so. That call is part of working in more than one place.</p>
<p><strong>The shift ends when the handover is signed, not when the clock says.</strong></p>
"""},
    {"after": "handover", "id": "fatigue", "nav": "Stacked shifts", "tag": "Fatigue", "h2": "Stacked shifts and rest",
     "html": """
<p>Some relievers string shifts across two or three units to keep up their hours. Each shift can be safe on its own. Stacked, they leave a nurse who is tired, learning a new unit each day, and carrying the handover of the last one in her head. This module offers no figures on safe rest, because none of the studies above tested it. Follow your unit&rsquo;s rest rules.</p>
<p><strong>What fatigue does at the bedside.</strong> Attention narrows. Small steps get skipped: a check of the label, a second look at the order, a clamp. Errors become likelier in a place where you already lack the routines to catch them. A tired reliever in a new unit has fewer safeguards than a tired nurse in her own.</p>
<p><strong>Quick returns.</strong> A quick return is a short rest between the end of one shift and the start of the next. <a href="dialysis-head-nurse-13-scheduling-and-attendance.html">Head Nurse Module 13</a> explains why a head nurse declines to add a shift on top of one. As a reliever, you are the one who knows how many shifts you have stacked, and you are the only one who can say so. The head nurse cannot see your other units.</p>
<p><strong>Declare fatigue early.</strong> Say &ldquo;I have worked ___ and I am too tired to take this safely&rdquo; before the shift, not during it. Declaring fatigue is a safety act, not a weakness. A unit that penalizes it will, over time, receive only silence.</p>
<p><strong>You are the only one who sees your whole week. Tell the charge nurse or head nurse when it is too much.</strong></p>
"""},
    {"after": "fatigue", "id": "unit", "nav": "For managers", "tag": "For head and charge nurses", "h2": "For head nurses and charge nurses: a reliever program that works",
     "html": """
<p>If you manage a unit, the studies above point at your side of the table. A reliever program that works has six parts.</p>
<ul>
<li><strong>Keep a live reliever list.</strong> Names, dates of last shift, machine models each nurse is signed off on, and who is due for a paired shift. <a href="dialysis-head-nurse-13-scheduling-and-attendance.html">Head Nurse Module 13</a> shows how the list is built and called in order.</li>
<li><strong>Use an orientation checklist your unit fills in.</strong> The printable one in this module is blank on purpose: your machines, your water log, your numbers.</li>
<li><strong>Pair on day one.</strong> Two paired shifts with a named preceptor before a reliever works alone. <a href="dialysis-charge-nurse-03-building-the-assignment.html">Charge Nurse Module 3</a> shows how a float nurse counts in the assignment only for what she is signed off on.</li>
<li><strong>Keep sign-offs on file, and recheck them yearly.</strong> Record the validator and the date for each skill.</li>
<li><strong>Brief every shift.</strong> Match the assignment to the sign-offs, name the patients&rsquo; specific risks, and say who is charge and who is the physician on duty.</li>
<li><strong>Debrief after the first shifts.</strong> Ask what was hard to find. The answer is the next line on your checklist. The <a href="special-dialysis-nurse-roles-04-educator-and-preceptor.html">Educator and Preceptor module</a> in the Special Dialysis Nurse Roles track covers how to run an orientation program.</li>
</ul>
<p>Work from your own unit&rsquo;s protocol and ask the Attending Nephrologist for guidance on clinical limits. This module does not cover pay, contracts, or agency terms.</p>
<p><strong>A reliever program is a set of habits the unit keeps, not a form the nurse fills.</strong></p>
"""},
    {"after": "unit", "id": "checklist", "nav": "Printable checklist", "tag": "Printable", "h2": "The Reliever Orientation Checklist",
     "html": """
<p>Print the checklist on A4 and give each reliever a copy. Every field is blank for your unit to fill in: the ten confirmations, the credential items, sign-off columns for skill, date, and validator, and a box for the date by which the next shift is due.</p>
<ul class="nc-read">
<li><a href="/downloads/reliever-orientation-checklist.pdf">Reliever Orientation Checklist (PDF, A4)</a><span>Blank, for your unit to complete; credit renalcarematters.com.</span></li>
<li><a href="/downloads/reliever-orientation-checklist.html">Reliever Orientation Checklist (web page, prints on A4)</a><span>The same checklist as a page you can print from the browser.</span></li>
</ul>
<p>For emergencies in the unit, see the <a href="emergency-cards.html">Emergency quick cards</a>, including the cards for a code during dialysis and a blood leak.</p>
"""},
]
QUIZ = [
    {"stem": "At 6:00 a reliever is told, &ldquo;This is the same type of machine you know.&rdquo; At hour two a red banner shows a message she does not recognize. The pump is still running and the patient feels well. What should she do?",
     "options": [
         ("Silence the alarm and watch for a minute to see whether it clears", False, "Silencing and guessing hides the problem; she looks at the patient, follows the protocol, and calls."),
         ("Assess the patient and the lines, stop the pump if the screen or her assessment shows danger per protocol, and call the charge nurse with the message in the screen&rsquo;s own words", True, "She acts on the patient first, then calls before acting on a screen she cannot read."),
         ("Change the alarm limits until the message stops", False, "Limits are set per order and protocol, never changed to quiet an alarm."),
         ("Ask the patient whether the alarm sounded yesterday", False, "The patient is not the source for the machine&rsquo;s alarm meaning."),
     ],
     "objective": "Complete a pre-connection safety confirmation for an unfamiliar unit.",
     "sources": [], "flag": ""},
    {"stem": "A per diem nurse is assigned a patient whose fistula was created six weeks ago and is to be needled for the first time today. She is not signed off for this in the unit. What is the best response?",
     "options": [
         ("Take the patient and cannulate carefully, because she has done it elsewhere", False, "A first cannulation of a new access is declined until she is signed off here."),
         ("Decline politely at the briefing, ask for the patient to go to a signed-off nurse, and ask to be checked on it next shift", True, "The charge nurse reassigns and the head nurse arranges the sign-off."),
         ("Ask the patient to wait until a doctor comes by", False, "The patient should not wait for a doctor when a signed-off nurse can be assigned."),
         ("Cannulate a different site so the new fistula is spared", False, "Choosing a different needle site is a clinical decision the nurse does not make alone."),
     ],
     "objective": "Identify tasks a reliever must decline until validated in this unit, and decline them professionally.",
     "sources": [], "flag": ""},
    {"stem": "Which of the following lists the tasks a reliever declines until signed off in the unit?",
     "options": [
         ("Hand hygiene, vital signs, and charting", False, "These are routine tasks done in every unit."),
         ("Catheter and exit-site care, first cannulation of a new AVF or AVG, isolation patients, charge duty, and unfamiliar modalities", True, "These five are declined until a validator signs her off here."),
         ("Weighing patients and cleaning stations", False, "Neither is a boundary task."),
         ("Giving handover and filing incident reports", False, "These are duties, not tasks to decline."),
     ],
     "objective": "Identify tasks a reliever must decline until validated in this unit, and decline them professionally.",
     "sources": [], "flag": ""},
    {"stem": "A reliever works one shift a month in each of two units. Which statement about keeping current is correct?",
     "options": [
         ("One shift every 3 months at this unit keeps her on the list; one shift a month meets that", True, "At least one shift every 3 months keeps her on the reliever list."),
         ("She must work one shift every year to stay on the list", False, "The yearly step is the recheck of sign-offs, not the shift minimum."),
         ("She need only work a shift when a new machine arrives", False, "A new machine triggers re-orientation, which is separate from keeping current."),
         ("She stays on the list no matter how long she has been away", False, "Three months with no shift triggers re-orientation on return."),
     ],
     "objective": "Describe the four layers of reliever orientation (credentialing, supervised unit orientation, shift-start briefing, keeping current) and who owns each.",
     "sources": [], "flag": ""},
    {"stem": "The unit buys a new dialysis machine model. A reliever who last worked there six weeks ago is called for a shift on it. What is correct?",
     "options": [
         ("Re-orientation is not needed; her last shift was within 3 months", False, "A new machine model triggers re-orientation at any time."),
         ("She is re-oriented on the new model before working it alone, whatever her last shift date", True, "A new machine model triggers re-orientation regardless of when she last worked."),
         ("She may work it alone if she has used a similar model elsewhere", False, "A similar machine is not the same machine."),
         ("She may work it alone if the head nurse agrees by phone", False, "Agreement by phone is not a sign-off on the new model."),
     ],
     "objective": "Describe the four layers of reliever orientation (credentialing, supervised unit orientation, shift-start briefing, keeping current) and who owns each.",
     "sources": [], "flag": ""},
    {"stem": "Which is the best use of the printed checklist on a reliever&rsquo;s first paired shift?",
     "options": [
         ("The reliever fills in the unit&rsquo;s answers herself from memory of her last unit", False, "The checklist is blank for the unit to fill in; the answers belong to this unit."),
         ("The unit fills the blanks with its own machines and numbers, and the preceptor signs each skill with a date", True, "Sign-off needs a skill, a date, and a validator from this unit."),
         ("The checklist is kept by the reliever and never shown to the head nurse", False, "The proof belongs in the unit&rsquo;s competency record."),
         ("The checklist is signed once and never rechecked", False, "Sign-offs are rechecked yearly."),
     ],
     "objective": "Complete a pre-connection safety confirmation for an unfamiliar unit.",
     "sources": [], "flag": ""},
    {"stem": "At the end of her shift a reliever has a 14:30 shift at another unit. She has an unfinished incident report for a missed dose. What should she do?",
     "options": [
         ("Leave at 14:00 and file the report tomorrow", False, "Reporting is done before leaving for another job."),
         ("File the report, hand over to a named nurse, and call the next unit if she will be late", True, "Duties that do not end with the shift come before the next job, and the call is part of it."),
         ("Ask the next nurse to write the report because she knows the details", False, "The person who saw the event files the report."),
         ("Write the report at the next unit between patients", False, "Writing it elsewhere delays the unit that needs it."),
     ],
     "objective": "Apply infection-prevention, handover, documentation, and incident-reporting duties that do not end when the shift does.",
     "sources": [], "flag": ""},
    {"stem": "A nurse works at two units during the week. Which is the best practice for supplies and protective equipment?",
     "options": [
         ("Bring her own tape and scissors from the other unit for convenience", False, "Carrying supplies between units is a route for infection."),
         ("Carry nothing between units, change as the unit requires, and follow this unit&rsquo;s isolation map", True, "Nothing travels between units, and this unit&rsquo;s isolation rules apply here."),
         ("Wear the same gown all day, since both units are dialysis units", False, "Protective equipment is not carried from one unit into another."),
         ("Follow the isolation map of the unit she works in most often", False, "She follows the map of the unit she is in today."),
     ],
     "objective": "Apply infection-prevention, handover, documentation, and incident-reporting duties that do not end when the shift does.",
     "sources": [], "flag": ""},
    {"stem": "A reliever has worked two shifts today at different units and is asked to cover a third. She feels her attention slipping. What is the safest response?",
     "options": [
         ("Accept it; the unit is short and one more shift will not matter", False, "Fatigue narrows attention and small checks are skipped, especially in an unfamiliar unit."),
         ("Accept it and drink coffee to stay alert", False, "This hides the problem and does not remove the risk."),
         ("Decline the third shift, explaining that she is too tired to work it safely", True, "Declaring fatigue is a safety act, and only she sees her whole week."),
         ("Accept it but skip the shift-start briefing to save time", False, "The briefing is a safeguard and is never skipped."),
     ],
     "objective": "Recognize fatigue risk from stacked shifts across units and apply the unit&rsquo;s rest rules.",
     "sources": [], "flag": ""},
    {"stem": "Studies of temporary nurses in United States hospitals found that the link to higher mortality disappeared once the work environment was taken into account. What is the most careful conclusion for a dialysis unit?",
     "options": [
         ("Relievers are proven unsafe in dialysis units", False, "No study was done in dialysis units, and the link to mortality disappeared after accounting for the work environment."),
         ("Relievers are proven safe in dialysis units", False, "The studies were observational and did not test dialysis units."),
         ("The studies suggest that the unit&rsquo;s support matters, but no study has tested a reliever orientation program in dialysis units", True, "This is what the observational evidence supports, with its limits stated."),
         ("Orientation programs are proven to reduce deaths", False, "No study has tested a reliever orientation program, so nothing about deaths is proven."),
     ],
     "objective": "Distinguish reliever, per diem, float, agency, and returning nurses, and explain why each needs unit-specific orientation regardless of experience.",
     "sources": ["aiken2013", "bae2010", "bae2015"], "flag": ""},
]
FLAGS = [
    "Case A and Case B are invented; the machine model, the alarm message, and the patients are fictional. Sections do not state alarm limits, doses, or targets.",
    "The fatigue section gives no hour limits because none of the cited studies tested rest rules; it defers to the unit&rsquo;s rules and to Head Nurse Module 13.",
    "The printable checklist is a downloads companion (HTML and PDF) credited to renalcarematters.com only; each unit fills in its own machine models, numbers, and sign-offs.",
]


# Spread the keyed answers across positions A to D (rotation keeps each rationale with its option).
def _spread(items, start=0):
    for i, q in enumerate(items):
        k = (i + start) % 4
        q["options"] = q["options"][-k:] + q["options"][:-k] if k else q["options"]
_spread(QUIZ, 3)
