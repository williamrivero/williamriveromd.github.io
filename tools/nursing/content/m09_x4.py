# -*- coding: utf-8 -*-
# Module 9 expansion, part 4: the hands-on procedure, step by step (Dr. Rivero, Dec 25 2026).
# Steps are numbered straight through the module (1 to 36) across four sections.
OBJECTIVES = [
    "Prepare the station, machine, and circuit, prime without leaving air or residue, and state what must be true before the circuit is offered to a patient.",
    "Connect a patient in the correct order, from identity check and access preparation to the first set of readings on treatment.",
    "Return the blood and disconnect a fistula, graft, or catheter in the correct order, and explain the hazard each step controls.",
    "Turn the station over after the patient leaves, and state what must be complete before the next patient&rsquo;s supplies arrive.",
]
EXTRA = [
    {"after": "physiology", "id": "procedure", "nav": "Full procedure", "tag": "The procedure", "h2": "The whole procedure in seven stages, and the gate at the end of each",
     "html": """
<p>Think of an airport turnaround. The aircraft lands, empties, is cleaned, is checked, and only then boards again. Each crew finishes before the next begins, and nobody boards a plane that is still being cleaned. A dialysis station works the same way. The picture has a limit: a late flight is an inconvenience, but a skipped step at a station can put air, disinfectant, or another patient&rsquo;s virus into someone&rsquo;s blood.</p>
<p>So every stage ends at a <strong>gate</strong>, a condition you can see and record. If the gate is not met, you stop there. The steps are numbered straight through this module, from 1 to 36, so you can follow one treatment from a clean, empty station to the next clean, empty station.</p>
<div class="table-wrap"><table>
<thead><tr><th>Stage and steps</th><th>Gate: do not go on until</th></tr></thead>
<tbody>
<tr><td><strong>1. Prepare</strong> the station and machine<br><a href="#setup-prime">Steps 1 to 5</a></td><td>The station is released as clean, self-tests have passed, and the dialysate is verified against the prescription</td></tr>
<tr><td><strong>2. Set up and prime</strong> the circuit<br><a href="#setup-prime">Steps 6 to 13</a></td><td>There is no visible air, the alarm tests have passed, any residual disinfectant test is negative, and fresh saline fills the circuit</td></tr>
<tr><td><strong>3. Assess</strong> the patient<br><a href="#predialysis">Before connecting</a></td><td>You have decided: connect, or call first</td></tr>
<tr><td><strong>4. Connect</strong> and start<br><a href="#connecting">Steps 14 to 22</a></td><td>Pressures are steady, the access is visible, and the first readings are recorded</td></tr>
<tr><td><strong>5. Monitor</strong> the treatment<br><a href="#monitoring">Every round</a></td><td>The prescribed time has been delivered</td></tr>
<tr><td><strong>6. Return the blood and disconnect</strong><br><a href="#disconnecting">Steps 23 to 29</a></td><td>Bleeding has stopped or the catheter is locked and capped, and the patient meets the <a href="#ending">discharge checks</a></td></tr>
<tr><td><strong>7. Turn the station over</strong><br><a href="#turnover">Steps 30 to 36</a></td><td>Surfaces are disinfected and dry, the machine is cleared, and the station is released</td></tr>
</tbody></table></div>
<p><strong>Who does what.</strong> In many Philippine units a technician prepares the machine and primes the circuit. The Philippine Society of Nephrology (PSN) guideline lists rinsing and priming dialyzers, and disinfecting the machine before and after every procedure, among the technician&rsquo;s duties. It gives the nurse the assessment, the access, the settings, and the monitoring.[[psn2024]] Sharing the work does not share out the responsibility for checking it. You verify the machine and the primed circuit yourself before you connect a patient to them.</p>
<p><strong>How firm are these steps?</strong> The infection-control steps follow Centers for Disease Control and Prevention (CDC) recommendations and checklists.[[cdc2001]][[cdc_station]] The circuit steps follow manufacturers&rsquo; instructions and the physics of air and pressure. No trial has tested the whole sequence, and none is likely to. Machines, bloodlines, and dialyzers also differ. When your manufacturer&rsquo;s instructions or your unit&rsquo;s written procedure give a different order, follow them, and know the reason for the difference.</p>
<p><strong>A step can move. A gate cannot.</strong></p>
"""},
    {"after": "procedure", "id": "setup-prime", "nav": "Set up and prime", "tag": "The procedure", "h2": "Steps 1 to 13: prepare the machine, then set up and prime the circuit",
     "html": """
<p>Priming does four jobs. It pushes out the air, washes out residues from manufacture or reprocessing, wets the membrane, and tests the circuit with saline before it is tested with blood. Air matters twice. A bubble that reaches the patient can block blood flow to the lung or brain. A bubble trapped inside the dialyzer blocks fibers, so less blood is cleaned and more of it clots.</p>
<p><strong>Stage 1. Prepare the station and the machine</strong></p>
<ol>
<li><strong>Confirm the station is released.</strong> Surfaces are disinfected and dry, the priming bucket is empty and clean, and nothing from the last patient remains. The log shows that the machine completed its required rinse or disinfection. After a chemical disinfection, the residual disinfectant test is negative and recorded. A display that says &ldquo;ready&rdquo; is not a record.</li>
<li><strong>Clean your hands and read the prescription.</strong> Note the patient&rsquo;s name, dialyzer, treatment time, blood and dialysate flow, dialysate composition and temperature, anticoagulant, target weight, access, allergies, and hepatitis B status. A patient with hepatitis B goes to the dedicated machine.[[cdc2001]][[psn2024]] Bring only this patient&rsquo;s supplies to the station.</li>
<li><strong>Switch on and let the machine finish its self-tests.</strong> A failed test is never skipped or overridden. The machine is held and reported.</li>
<li><strong>Connect the acid and bicarbonate concentrates.</strong> Read both labels against the prescription. Do not go by the color of the cap or the container.</li>
<li><strong>Wait for conductivity and temperature to settle, then verify.</strong> Check conductivity, and pH where your procedure requires it, with an independent meter. The machine&rsquo;s own display cannot be its own witness (Module 8).</li>
</ol>
<p><strong>Stage 2. Set up and prime</strong></p>
<ol start="6">
<li><strong>Check the dialyzer and bloodlines.</strong> Type, size, expiry date, and an intact package. For a reprocessed dialyzer, two people match the name on the label to the patient, and the disinfectant <em>presence</em> test is done before rinsing (Module 8).</li>
<li><strong>Mount the circuit with clean technique.</strong> Hold the dialyzer upright with the arterial (red) end down. Seat the arterial line in the blood pump. Connect it to the bottom blood port, and the venous (blue) line to the top. Fit new, dry transducer protectors on the pressure lines; these are changed for every patient.[[cdc2001]] Clamp the heparin and spare lines. Keep every open end capped until the moment you connect it, and never let a line end touch the bucket or the fluid in it.</li>
<li><strong>Spike the saline bag aseptically and fill the arterial end by gravity.</strong> Let saline run from the bag down to the patient end of the arterial line, then clamp that end.</li>
<li><strong>Run the pump slowly and let saline climb through the dialyzer.</strong> Air rises, so filling from the bottom pushes it out at the top. Use the priming speed in your procedure. A pump run too fast leaves air locked in the fibers, seen as pale streaks. Tap and turn the dialyzer gently to free bubbles. Set the levels in the drip chambers without wetting the transducer protectors.</li>
<li><strong>Flush the full volume in the dialyzer&rsquo;s instructions.</strong> Measure it from the bag; do not judge by eye. As one example, the instructions for a widely used single-use dialyzer call for 300 mL before recirculation.[[fmc_optiflux]] Yours may differ.</li>
<li><strong>Connect the dialysate and recirculate.</strong> Attach the dialysate lines only when the machine is out of bypass and its values are verified. Dialysate runs opposite to blood: it enters at the venous (top) end and leaves at the arterial (bottom) end. Join the two patient ends with a sterile connector and recirculate until no air is seen.</li>
<li><strong>Test the safeguards.</strong> Press the venous line fully into the air detector and clamp. Complete the pressure and alarm tests. For a reprocessed dialyzer, the residual disinfectant <em>absence</em> test must now be negative, recorded with the tester&rsquo;s name.</li>
<li><strong>Discard the recirculated saline and refill with fresh saline.</strong> Recirculated saline holds what was washed out of the dialyzer. The same manufacturer states that it must not be infused into the patient.[[fmc_optiflux]] Check once more for air, kinks, leaks, and open clamps. Leave enough saline hanging to treat a drop in pressure and to return the blood later. Label the circuit with the patient&rsquo;s name and the time it was primed.</li>
</ol>
<div class="table-wrap"><table>
<thead><tr><th>What you see, and what it means</th><th>What to do</th></tr></thead>
<tbody>
<tr><td><strong>Pale streaks along the dialyzer</strong><br>Air locked in the fibers</td><td>Keep priming: slow the pump, tap and turn. If the streaks stay, replace the dialyzer</td></tr>
<tr><td><strong>A wet transducer protector</strong><br>The pressure reading is unreliable, and fluid may be moving toward the machine</td><td>Replace the protector. If fluid has passed to the machine side, hold the machine for inspection</td></tr>
<tr><td><strong>A line end touches the bucket, the floor, or a glove</strong><br>The blood path is contaminated</td><td>Replace the contaminated part. Wiping it does not make it sterile</td></tr>
<tr><td><strong>The residual disinfectant test is still positive</strong><br>Disinfectant would enter the patient&rsquo;s blood</td><td>Continue the rinse procedure and test again. Do not connect until it is negative</td></tr>
<tr><td><strong>The patient is late and the primed circuit is waiting</strong><br>Bacteria can grow in standing fluid</td><td>Follow your unit&rsquo;s time limit. When it is passed, discard and set up again</td></tr>
</tbody></table></div>
<p><strong>A circuit is ready when it is full of fresh saline, free of air, tested, and labeled. Until all four are true, it is not offered to a patient.</strong></p>
"""},
    {"after": "predialysis", "id": "connecting", "nav": "Connecting", "tag": "The procedure", "h2": "Steps 14 to 22: connect the patient and start treatment",
     "html": """
<p>You have assessed the patient and decided to connect. From here on, the blood leaves the body, so the order of the steps matters more than speed.</p>
<ol start="14">
<li><strong>Stop and match.</strong> Ask the patient to state their full name and a second identifier. With a second staff member where your unit requires it, read the prescription against the machine: patient, dialyzer, dialysate, treatment time, target weight, anticoagulant, and allergies. Patients change chairs, and a familiar face is not an identity check.</li>
<li><strong>Set the fluid goal.</strong> Start from today&rsquo;s weight minus the target weight. Add the fluid the patient will receive or drink during the session, including the saline used at the start and at blood return. Then work out the hourly rate, as in the example below. If it is above your unit&rsquo;s limit, call before you start.</li>
<li><strong>Prepare the access.</strong>
<ul>
<li><strong>Fistula or graft.</strong> The patient washes the access arm with soap and water. Look, listen, and feel (Module 7). Clean your hands, wear new clean gloves and face protection, and apply the skin antiseptic. Let it dry. Do not touch the site again. Insert the needles aseptically, confirm good flow, and tape them in your unit&rsquo;s standard pattern.[[cdc_av]]</li>
<li><strong>Catheter.</strong> Put masks on yourself and the patient as your unit requires. Clean your hands and wear new clean gloves. Check that both limbs are clamped before you remove a cap. Scrub each open hub with its own new antiseptic pad, threads and end, and let it dry. Never leave an open hub unattended. Attach a sterile syringe, unclamp, withdraw the locking solution, and check the flow in each limb as your procedure states.[[cdc_hub]] The withdrawn lock is discarded, never pushed back.</li>
</ul></li>
<li><strong>Draw the ordered blood samples,</strong> before any saline or heparin enters the access. Either one dilutes or alters the result.</li>
<li><strong>Give the starting dose of anticoagulant as ordered,</strong> and allow the time your procedure gives for it to spread through the blood before the pump starts.</li>
<li><strong>Connect the lines.</strong> Stop the pump. Clamp the saline line and both bloodlines. Join the arterial (red) line to the arterial needle or limb, and the venous (blue) line to the venous one, without touching the open ends. Tighten each connection by hand. Whether the saline prime is given to the patient or drained is an order, and it changes the fluid goal.</li>
<li><strong>Trace, then start slowly.</strong> Run your eyes and a finger from the patient to the machine and back. The line sits in the air detector, the clamps on the blood path are open, and the saline line is clamped. Start the pump at a low speed. Watch the patient&rsquo;s face, the venous needle site, and both pressures. A swelling site or a sharply rising venous pressure means stop. If all is steady, raise the flow in steps to the prescribed rate.</li>
<li><strong>Start the treatment and the safeguards.</strong> Begin dialysis and ultrafiltration. Start the heparin infusion if ordered, and check that its clamp is open. Set the pressure alarm limits around the working pressures as your procedure states. Secure the lines with enough slack to move, and leave the access uncovered. Place the call bell in reach. Remove your gloves and clean your hands.</li>
<li><strong>Stay for the first minutes.</strong> Severe dialyzer reactions usually show themselves early. Take the first blood pressure and pulse on treatment. Record the start time, the pressures, the flows, and the checks you made. Then begin your monitoring rounds.</li>
</ol>
<p><strong>Worked example (illustrative numbers).</strong> Mr. Ernesto Dizon arrives at 63.0 kg. His target weight is 60.5 kg and his prescription is 4 hours.</p>
<ul>
<li>Fluid to lose: 63.0 &minus; 60.5 = 2.5 kg, or about 2.5 liters.</li>
<li>Fluid he will gain in the chair: 0.3 liter of saline and 0.2 liter of drinks. The goal is 2.5 + 0.5 = <strong>3.0 liters</strong>.</li>
<li>Hourly removal: 3,000 mL &divide; 4 hours = 750 mL per hour. Divided by 60.5 kg, that is <strong>12.4 mL per kg per hour</strong>.</li>
</ul>
<p>That is close to the 13 mL per kg per hour above which mortality was higher in an observational analysis.[[flythe2011]] If he loses half an hour to alarms and the goal is left unchanged, the rate climbs to about 14. This is why lost time is reported and not made up by pulling faster.</p>
<p><strong>Match, prepare, connect, trace, start slowly, stay. Most connection errors are caught by the trace.</strong></p>
"""},
    {"after": "bedside", "id": "disconnecting", "nav": "Disconnecting", "tag": "The procedure", "h2": "Steps 23 to 29: return the blood and disconnect",
     "html": """
<p>At the end of treatment the circuit still holds the patient&rsquo;s blood. For someone who is already anemic, leaving it behind at every session adds up. Saline returns it in two parts, because the saline enters the circuit partway along the arterial line. The short stretch between the patient and the saline port is cleared first. The pump then clears everything beyond the port.</p>
<p><strong>First, ask whether this blood should go back at all.</strong> Do not return it when you suspect hemolysis or a severe reaction, when there is air in the venous line, or when the circuit is clotted.</p>
<ol start="23">
<li><strong>Confirm the end and get ready.</strong> The prescribed time has been delivered, and heparin was stopped when ordered. Tell the patient what you are about to do. Check the blood pressure. Have gauze, dressings, a sharps container, and enough saline within reach. Clean your hands, and wear new clean gloves and face protection.</li>
<li><strong>Draw the after-dialysis sample if one is due,</strong> by your unit&rsquo;s slow-flow method, before any saline is given.</li>
<li><strong>Set ultrafiltration to its minimum and stop the blood pump.</strong> Fluid removal has to end before you give fluid back.</li>
<li><strong>Clear the arterial end.</strong> Clamp the arterial line between the saline port and the pump, and open the saline. It runs back toward the patient and clears the short arterial segment. When that segment is clear, clamp the arterial line on the patient&rsquo;s side of the saline port, and clamp the arterial needle or limb.</li>
<li><strong>Clear the rest with the pump.</strong> Remove the clamp between the saline port and the pump. Run the pump at the low return speed in your procedure. Saline pushes the blood through the dialyzer and up the venous line to the patient. Stay at the station with your eyes on the venous line. The line stays in the air detector the whole time. <strong>Never use air to push blood back,</strong> because nothing then stands between the air and the patient.</li>
<li><strong>Stop when the venous line is acceptably clear.</strong> Stop the pump. Clamp the venous line, then the venous needle or limb. Count the saline given in the fluid balance. Look at the dialyzer and chambers, and record any clotting. It tells the physician whether the anticoagulant was enough.</li>
<li><strong>Disconnect and care for the access.</strong>
<ul>
<li><strong>Fistula or graft.</strong> Clean your hands and change to new gloves. Disconnect the bloodlines aseptically. Take out one needle at a time. Withdraw it completely, at the angle it went in, <em>before</em> you apply pressure. Pressing while the needle is still in the vessel cuts the wall. Activate the needle&rsquo;s safety device and drop it straight into the sharps container. Press with two fingers over clean gauze, at the skin puncture and just above it where the vessel was entered. Press firmly enough to stop bleeding, and lightly enough that you can still feel the thrill beyond your fingers. Hold without lifting to look, for the time your unit procedure states. A patient who holds their own site wears a clean glove and washes the hand afterward.[[cdc_av]] Use clamps only where policy allows, and never on an access with a weak thrill. Dress the site, then confirm the thrill and bruit. Report bleeding that takes much longer than this patient&rsquo;s usual. The causes include too much anticoagulant, a narrowing downstream that raises pressure in the access, and a needle site used too often.</li>
<li><strong>Catheter.</strong> Clean your hands and change to new gloves. Check that both limbs are clamped before you disconnect. Scrub each hub with its own new antiseptic pad and let it dry.[[cdc_hub]] Flush each lumen, then fill it with the locking solution, in the volume printed on that lumen, as ordered. Close the clamp before you remove the syringe. Attach new sterile caps, and check again that both clamps are closed. Check the exit-site dressing, and change it if it is wet, loose, or soiled.</li>
</ul></li>
</ol>
<p>Remove your gloves and clean your hands. The patient is now off the machine, but not yet ready to leave. The next section covers the discharge checks. The station waits until they are complete.</p>
<p><strong>Clear the short end, then the long end, with saline and never air. Needle fully out, then pressure.</strong></p>
"""},
    {"after": "ending", "id": "turnover", "nav": "Next patient", "tag": "The procedure", "h2": "Steps 30 to 36: turn the station over for the next patient",
     "html": """
<p>Hepatitis B virus can survive on a dry surface for at least a week, and the surface may look perfectly clean.[[cdc2001]] The chair arm, the machine&rsquo;s front panel, and the priming bucket are touched by gloved hands at every session. What was left by the last patient travels to the next one on those hands. Turnover is the step that breaks the chain.</p>
<ol start="30">
<li><strong>Strip the circuit.</strong> Wear gloves, a gown, and face protection. Clamp all line ends so that nothing drips. Return the dialysate connectors to their rinse ports. Look at the transducer protectors. If blood or fluid has crossed to the machine side, hold the machine for inspection before anyone else uses it.</li>
<li><strong>Discard at the station.</strong> Place the dialyzer and bloodlines in a leak-proof infectious-waste container brought to the station; do not carry a dripping circuit across the room. A dialyzer that will be reprocessed is capped, labeled with the patient&rsquo;s name, and sent by your unit&rsquo;s route. Dialyzers from patients with hepatitis B are not reused.[[cdc2001]] Empty the priming bucket.</li>
<li><strong>Wait until the patient has left the station.</strong> Disinfection does not begin around a person who is still in the chair.[[cdc_station]] If the patient is not well enough to move, the turnover waits, and the next start time moves with it.</li>
<li><strong>Clear everything that came to the station.</strong> Unused gauze, syringes, tape, and medicines do not go back to the common stock. Discard them, or keep them for this patient only. Clamps, the blood pressure cuff, and the stethoscope are cleaned and disinfected before they touch anyone else.[[cdc2001]] Then remove your gloves, clean your hands, and put on new gloves.</li>
<li><strong>Clean, then disinfect.</strong> Wipe away visible blood first, using the stronger disinfectant your unit keeps for blood, because disinfectant does not work well through soil. Then wipe every surface with friction: the chair and both arms, the table, the outside of the machine and its controls, the pole, the blood pressure cuff, the call bell, and the priming bucket inside and out. Leave the surfaces visibly wet for the contact time on the product label, and let them air-dry. Wiping them dry early undoes the step.[[cdc_station]]</li>
<li><strong>Clear the machine&rsquo;s inside.</strong> Run the rinse or disinfection that the manufacturer and your unit require between patients, and always the full disinfection your procedure requires after a blood leak. The United Kingdom guideline on blood-borne viruses recommends cleaning the machine between patients by a local protocol that follows the manufacturer&rsquo;s instructions (grade 1C).[[bbv2019]] Philippine licensing rules require the machine to be prepared, rinsed, and disinfected before each treatment.[[doh2012]] After a chemical program, test for residual disinfectant and record the result.</li>
<li><strong>Record and release.</strong> Remove your gloves and clean your hands. Log the disinfection, the residual test, and your name. Mark the station ready. Only now do clean supplies and the next patient come in, and you are back at step 1.</li>
</ol>
<div class="table-wrap"><table>
<thead><tr><th>The shortcut, and why it is tempting</th><th>What it risks</th></tr></thead>
<tbody>
<tr><td><strong>Setting up the next circuit while the last patient is still in the chair</strong><br>It saves minutes between shifts</td><td>Clean supplies are handled beside blood-exposed surfaces</td></tr>
<tr><td><strong>Wiping the chair but not the machine panel or the bucket</strong><br>They look clean</td><td>These are touched by gloved hands at every session</td></tr>
<tr><td><strong>Drying the surface at once</strong><br>The next patient is waiting</td><td>The contact time is cut, so the disinfectant has not done its work</td></tr>
<tr><td><strong>Returning unopened supplies to the shelf</strong><br>It feels wasteful to discard them</td><td>Contamination spreads to the common stock and to every station</td></tr>
<tr><td><strong>Counting a rinse as a disinfection</strong><br>The machine says &ldquo;complete&rdquo;</td><td>A rinse clears used fluid; it does not kill organisms</td></tr>
</tbody></table></div>
<p>If there is not enough time between shifts to do all seven steps, that is a scheduling problem to report. It is not a reason to shorten the contact time. In units with support staff, agree in writing who disinfects which surface, so that none is left to the other person.</p>
<p><strong>The treatment is finished when the station is safe for the next patient, not when this patient has gone home.</strong></p>
"""},
]
QUIZ = [
    {"stem": "You are about to connect a patient. The circuit was primed and recirculated, there is no visible air, and the alarm tests have passed. The saline now in the circuit is the same saline that was recirculated. The dialyzer&rsquo;s instructions say recirculated saline must not be infused. What do you do?",
     "options": [
         ("Connect the patient, because the circuit holds no visible air", False, "Air is only one hazard. Recirculated saline holds residues washed out of the dialyzer."),
         ("Discard the recirculated saline and refill with fresh saline first", True, "Recirculation washes residues out of the dialyzer into the saline, so it is replaced with fresh saline before the patient is connected."),
         ("Recirculate for longer, so that the residues become more dilute", False, "Recirculating the same fluid does not remove the residues from it."),
         ("Connect the patient and lower the blood flow for ten minutes", False, "The saline prime would still enter the patient, only more slowly."),
     ],
     "objective": OBJECTIVES[0], "sources": ["fmc_optiflux"], "flag": "Priming and recirculation volumes, and handling of the prime, follow the dialyzer&rsquo;s instructions for use."},
    {"stem": "While priming, you see pale streaks running the length of the dialyzer. What do they mean, and what do you do?",
     "options": [
         ("Fibers are leaking; clamp the lines and send the dialyzer for testing", False, "A leak shows as fluid or, during treatment, as blood in the dialysate. Pale streaks are trapped air."),
         ("The membrane is still dry; raise the pump speed to fill it sooner", False, "A faster pump traps more air inside the fibers."),
         ("Air is locked in the fibers; slow the pump, then tap and turn the dialyzer", True, "Trapped air blocks fibers, which lowers clearance and promotes clotting. Slow filling from below with gentle tapping frees it; if it persists, the dialyzer is replaced."),
         ("Streaks are normal in a new dialyzer; carry on with the connection", False, "Air-locked fibers reduce the working surface and clot. The circuit is not ready."),
     ],
     "objective": OBJECTIVES[0], "sources": ["fmc_optiflux", "anna7"], "flag": "Priming speed is set by the unit procedure and the manufacturer."},
    {"stem": "A patient weighs 63.0 kg before treatment and has a target weight of 60.5 kg. He will receive 0.3 liter of saline and drink 0.2 liter during a 4-hour session. What is the fluid goal, and about how fast is it per hour?",
     "options": [
         ("2.0 liters, or about 8 mL per kg per hour", False, "Fluid taken in during the session is added to the goal, not subtracted from it."),
         ("2.5 liters, or about 10 mL per kg per hour", False, "This leaves out the 0.5 liter he will receive and drink in the chair."),
         ("3.0 liters, or about 12 mL per kg per hour", True, "2.5 liters to lose plus 0.5 liter gained is 3.0 liters. Over 4 hours that is 750 mL per hour, or about 12.4 mL per kg per hour at 60.5 kg."),
         ("3.5 liters, or about 15 mL per kg per hour", False, "This counts the 0.5 liter twice."),
     ],
     "objective": OBJECTIVES[1], "sources": ["flythe2011"], "flag": "The limit on hourly fluid removal is set by unit policy and the physician&rsquo;s order."},
    {"stem": "You have just started the blood pump at low speed. The skin around the venous needle begins to swell, and the venous pressure climbs sharply. What do you do first?",
     "options": [
         ("Stop the blood pump and assess the needle site", True, "Swelling with rising venous pressure suggests that blood is entering the tissue and not the vessel. Stopping the pump stops the injury."),
         ("Raise the venous alarm limit and observe the site", False, "Widening the limit silences the warning while blood continues to enter the tissue."),
         ("Raise the blood flow to push past the resistance", False, "Higher flow forces more blood into the tissue."),
         ("Give the heparin now, because the line is clotting", False, "Swelling points to an infiltrated needle, and heparin would worsen the bleeding into the tissue."),
     ],
     "objective": OBJECTIVES[1], "sources": ["anna7"], "flag": "Management of an infiltrated access after the pump is stopped follows the unit protocol."},
    {"stem": "Which order is correct when you take out a fistula needle at the end of treatment?",
     "options": [
         ("Press firmly over the needle, then withdraw it slowly while pressing", False, "Pressing while the needle is in the vessel cuts the wall."),
         ("Withdraw the needle completely, activate its safety device, then press", True, "Pressure is applied only when the needle is out, over the skin puncture and the point where the vessel was entered, light enough to feel the thrill beyond."),
         ("Withdraw it halfway, press until the bleeding stops, then remove it", False, "The tip is still inside or against the vessel wall and can tear it."),
         ("Remove both needles together, then press both sites with one hand", False, "Needles are removed one at a time so that each site is properly controlled."),
     ],
     "objective": OBJECTIVES[2], "sources": ["cdc_av", "anna7"], "flag": "Holding time and use of clamps follow unit procedure."},
    {"stem": "The first shift is running late. The last patient is off the machine but still in the chair with gauze on his arm. A colleague begins wiping the machine and opens the next patient&rsquo;s bloodlines on the side table. What is the best response?",
     "options": [
         ("Help her finish, since the patient is no longer connected", False, "Disconnection does not clear the station. The patient and used surfaces are still a source of contamination."),
         ("Let her set up, but ask her to skip the chair until later", False, "Clean supplies would still be opened beside surfaces that have not been disinfected."),
         ("Ask her to use twice the usual amount of disinfectant", False, "More product does not make it safe to disinfect around a patient or to open clean supplies there."),
         ("Ask her to stop until he has left and disinfection is complete", True, "Disinfection starts after the patient has left, and no clean supplies come to the station until surfaces have been disinfected and are dry. The delay is reported as a scheduling problem."),
     ],
     "objective": OBJECTIVES[3], "sources": ["cdc_station", "cdc2001"], "flag": "Disinfectant product and contact time follow the product label and unit policy."},
]
TERMS = [
    ("Priming", "Filling the bloodlines and dialyzer with saline to remove air and residues before blood enters."),
    ("Recirculation (of the prime)", "Running saline around the closed circuit before the patient is connected, to clear remaining air and residues."),
    ("Transducer protector", "A small filter on each pressure line that keeps blood and fluid out of the machine. Changed for every patient."),
    ("Bypass", "A machine state in which dialysate is sent to the drain and not to the dialyzer, because it is not yet within limits."),
    ("Contact time", "How long a surface must stay visibly wet for the disinfectant to work, as printed on the product label."),
    ("Residual disinfectant test", "A test that shows no disinfectant is left in a machine or dialyzer before a patient is connected."),
    ("Station turnover", "Clearing, cleaning, and disinfecting a dialysis station between one patient and the next."),
]
FLAGS = [
    "The 36 steps are a general teaching sequence. Pump speeds, alarm limits, anticoagulant doses, waiting times, holding times, and lock volumes are left to orders, unit procedure, and manufacturers&rsquo; instructions.",
    "The 300 mL priming volume and the rule not to infuse recirculated saline come from one manufacturer&rsquo;s instructions (Fresenius Optiflux high-flux E-beam, single use) and are labeled as an example in the text. Units using other dialyzers must check their own instructions.",
    "Division of work between nurse and technician follows the PSN 2024 guideline; units assign tasks by their own written policy.",
    "The United Kingdom blood-borne virus guideline grade (1C, machine cleaning between patients) is quoted in its own grading system.",
    "Whether the saline prime is given to the patient or drained is by order. Mask use during catheter connection follows unit policy.",
]
