# -*- coding: utf-8 -*-
# Module 21 (Dec 25 2026): advanced cannulation and the difficult access.
# Module 7 of the independent Hemodialysis Nursing track (Dr. Rivero, Dec 25 2026: comprehensive, international standard).
# Base sections: the model, matching nurse to access, mapping, needles, the first cannulations.
# m21_x.py: ultrasound, techniques, buttonhole, infiltration, aneurysm and skin, monitoring, pressures, pain and fear, skill levels, standards.
# m21_x2.py: worked cases and the access round.
# Builds on Module 7 (exam, maturation, rope-ladder basics, recirculation basics, catheters) and Module 20 (hemostasis, rupture).


def _q(pos, stem, good, bad, objective, sources, flag=""):
    """good = (text, reason); bad = three (text, reason); pos = position of the correct option (0-3)."""
    opts = [(t, False, r) for t, r in bad]
    opts.insert(pos, (good[0], True, good[1]))
    return {"stem": stem, "options": opts, "objective": objective, "sources": sources, "flag": flag}


O1 = "Explain how repeated needling changes the wall of a fistula or graft, and why the pattern of sites matters for years."
O2 = "Judge how difficult an access is before the needle is opened, and match it to the right nurse."
O3 = "Map an access for depth, diameter, direction, and usable length, and plan needle sites from the map."
O4 = "Use ultrasound as a trained operator to assess the vessel and guide the needle, and state what the evidence does and does not show."
O5 = "Compare rope-ladder, area, and buttonhole needling, and carry out the infection steps that buttonhole needling demands."
O6 = "Prevent, recognize, and respond to infiltration according to its size, and plan the next session."
O7 = "Recognize an aneurysm whose skin is failing, and separate routine monitoring from surveillance and from an emergency."
O8 = "Read pressure trends, recirculation, and patient distress as information about the access, and report them clearly."

MODULE = {
    "sub": "How to place two needles in an access that is new, deep, winding, or worn, and how to make it last for the patient who depends on it.",
    "desc": "Self-study module for hemodialysis nurses on advanced cannulation: new, deep and complex fistulas, ultrasound-guided needling, rope-ladder and buttonhole technique, infiltration, aneurysm and skin warning signs, access monitoring and surveillance, needling pain and fear, and cannulator skill levels, with worked cases and a question bank.",
    "keywords": "advanced cannulation hemodialysis nurse, difficult fistula cannulation, ultrasound-guided cannulation fistula, buttonhole infection, rope ladder cannulation, fistula infiltration, fistula aneurysm skin warning signs, vascular access surveillance, cannulation competency levels, needling pain dialysis",
    "objectives": [O1, O2, O3, O4, O5, O6, O7, O8],
    "sections": [
        {"id": "model", "nav": "The road under repair", "tag": "Mental model", "h2": "A road that is dug up 300 times a year",
         "html": """
<p>Picture the only road into a town. Three days a week, a crew must dig two holes in it, use them, and fill them again. If the crew moves along the road, each patch has weeks to harden. If the crew digs in the same few meters because the ground there is easy, the surface sinks, bulges, and one day gives way.</p>
<p>The road is the fistula. The crew is you. Two needles at each session, three sessions a week, make 312 punctures in a year. The picture has a limit: a road is dead material, and a vein wall heals, scars, and stretches under pressure. But the central rule is the same. <strong>Where you put today&rsquo;s needle decides what the wall will look like in five years.</strong></p>
<p><strong>What a needle leaves behind.</strong> The puncture cuts a small channel through skin, tissue, and vein wall. A clot plugs it. Over days to weeks, new tissue replaces the clot, and part of that tissue is scar. A scar holds, but it does not stretch and recoil like the original wall. Many punctures close together replace more and more elastic wall with scar. The pressure inside then pushes the weakened area outward. A wider vessel carries more tension in its wall at the same pressure, so it widens more easily still. This is how a soft, convenient spot becomes a bulge.</p>
<div class="table-wrap"><table>
<thead><tr><th>What changes</th><th>What you see at the chair</th></tr></thead>
<tbody>
<tr><td>Wall replaced by scar</td><td>A firm, less tender area. Needles go in easily, which tempts everyone to use it again.</td></tr>
<tr><td>Wall stretched</td><td>A bulge that grows between photographs.</td></tr>
<tr><td>Skin stretched over the bulge</td><td>Skin that is thin, shiny, or pale, and that no longer moves freely over the vessel.</td></tr>
<tr><td>Vessel narrowed beside the bulge</td><td>Higher venous pressure, longer bleeding, a stronger pulse.</td></tr>
<tr><td>Graft material torn by repeated holes</td><td>A graft does not heal its own wall. Tissue grows into and around the holes, and a pseudoaneurysm can form where they are crowded.</td></tr>
</tbody></table></div>
<p><strong>Does the pattern matter to patients?</strong> A cohort in nine countries followed 7,058 patients with a fistula or graft. New access surgery was needed in 21% of them. Compared with area needling, in which the needles go into the same small zone, the hazard of needing a new access was 11% lower with rope-ladder and 22% lower with buttonhole, although both intervals just touched no difference (0.79 to 1.00 and 0.61 to 1.00).[[parisotto2014]] About two in three patients were being needled in an area pattern. This was an observational study. Nurses may use area needling because an access is already short or deep, and the study could not measure that. It shows an association, not proof that the pattern alone caused the loss.</p>
<p><strong>The easiest place to put a needle is often the place that most needs a rest.</strong></p>
"""},
        {"id": "complexity", "nav": "Match nurse to access", "tag": "Core skill", "h2": "Decide how difficult the access is before you open the needle",
         "html": """
<p>A pilot does not learn to land in a storm by being given one. The airline looks at the weather and then chooses the crew. In many dialysis units the opposite happens: the patient is assigned by chair, and the nurse meets a hard access with the needle already in hand. The picture has a limit, because a pilot can wait for better weather and your patient needs dialysis today. But you can still change the crew.</p>
<p><strong>How often does it go wrong?</strong> A cohort in three units recorded 1,946 cannulations in 149 patients by 63 nurses. The needle was misplaced in 4.4% of attempts. That sounds small. But 47 of the 149 patients, about one in three, had at least one miss during the study.[[coventry2019]] From the nurse&rsquo;s side a miss is rare. From the patient&rsquo;s side it is not.</p>
<p>Success was more likely in a fistula than in a graft, in an older access, and in an access without a stent. It was less likely when ultrasound or a tourniquet was used. Do not read this as proof that ultrasound causes misses. Only 4.1% of cannulations used it, and nurses reach for it when the access is hard. Some features of the nurses also differed in ways that probably reflect who was sent to the difficult patients. The authors asked for a tool that would score the access and match it to the skill of the nurse.[[coventry2019]]</p>
<p>No single validated score is in general use. Until your unit adopts one, sort the access with your eyes and hands.</p>
<div class="table-wrap"><table>
<thead><tr><th>Level</th><th>Features and who should needle</th></tr></thead>
<tbody>
<tr><td><strong>Simple</strong></td><td>Used without trouble for months. Easy to see and feel. Straight, with room to rotate. No recent miss. A competent cannulator, or a learner with a supervisor at the chair.</td></tr>
<tr><td><strong>Moderate</strong></td><td>Any one of these: felt but not seen, a curve, a short usable length, one miss in the past two weeks, a graft, a very anxious patient. An experienced cannulator. Ultrasound assessment if available.</td></tr>
<tr><td><strong>Complex</strong></td><td>First weeks of use, deep or hard to feel, a stent, repeated misses, recent infiltration, a new swelling. An expert cannulator, with ultrasound if trained, and a plan agreed before the needle is opened.</td></tr>
<tr><td><strong>Do not needle yet</strong></td><td>No thrill or bruit. Signs of infection. Thin, shiny, or ulcerated skin, or a scab over a bulge. A hand that is cold, painful, or weak. Call first.</td></tr>
</tbody></table></div>
<p>This table is a teaching tool, not a validated score. Your unit&rsquo;s policy governs.</p>
<p><strong>The two-attempt rule.</strong> Many units set a limit: after two failed attempts by one nurse, stop and hand over. The number is a local rule, not a trial result. The reason is sound. A third attempt is made with a sorer arm, a more frightened patient, and a nurse whose hands have begun to hurry. Agree on the limit before you start, and tell the patient what it is.</p>
<p><strong>Say it without shame.</strong> &ldquo;This access is deeper than I have needled alone. I would like Ate Liza to do it, and I will assist.&rdquo; An expert is not the nurse who always tries. <strong>An expert knows which access should go to someone else today.</strong></p>
"""},
        {"id": "mapping", "nav": "Map the access", "tag": "Core skill", "h2": "Build a map: depth, diameter, direction, and usable length",
         "html": """
<p>A fisherman who has worked one river for twenty years does not see only water. He knows where it runs deep, where it bends, and where a rock sits below the surface. A new fisherman needs a chart. You need a chart too, because next week another nurse will stand at that chair. The picture has a limit: rivers change over years, and a fistula can change between Monday and Wednesday.</p>
<p>You already know how to look, listen, and feel. Now use the same examination to answer four questions that decide where a needle can go.</p>
<div class="table-wrap"><table>
<thead><tr><th>Question</th><th>How you answer it</th></tr></thead>
<tbody>
<tr><td><strong>How deep?</strong></td><td>Roll the vessel gently under two fingertips. A shallow vessel has clear edges. A deep one feels like a rope under a blanket. Ultrasound gives the number in millimeters.</td></tr>
<tr><td><strong>How wide?</strong></td><td>Find both edges with a tourniquet or with the patient&rsquo;s own hand pressing gently above. Mark the center line, not one edge.</td></tr>
<tr><td><strong>Which way does blood flow?</strong></td><td>Press the vessel closed with one finger. The side that keeps its pulse is the arterial side. In a loop graft never guess: the loop can run either way.</td></tr>
<tr><td><strong>How much length is usable?</strong></td><td>Follow the vessel from the anastomosis upward. Leave out curves, branches, stents, bulges, thin skin, and the area next to the anastomosis. Measure what is left in centimeters.</td></tr>
</tbody></table></div>
<p><strong>From depth to angle.</strong> The deeper the vessel, the steeper the needle must be, or its tip will pass above the vessel or enter too far along. As a rule of thumb, a shallow fistula is entered at about 20 to 35 degrees and a graft at about 45 degrees. These are starting points used in training, not trial results, and your unit&rsquo;s procedure governs. A steep needle in a shallow vessel goes through the back wall. United Kingdom needling recommendations note that a shallow angle lowers the risk of infiltration.[[brsneedling]]</p>
<p>Once the tip is inside and blood flashes back, lower the needle toward the skin and advance it along the center of the vessel. Do not lift the hub to look for flow. Lifting the hub pushes the tip down into the back wall.</p>
<p><strong>From length to rotation.</strong> Take an access with 10 cm of usable length for one needle. If each new site is about 1 cm from the last, you have ten sites. At three sessions a week, each site then rests for more than three weeks. With only 3 cm, the same site returns after one week. <strong>This is why a short access wears out, and why finding 2 more centimeters is worth an ultrasound.</strong></p>
<p><strong>Draw it.</strong> The chart needs one drawing that any nurse can use:</p>
<ul>
<li>The arm, the anastomosis, and an arrow for flow.</li>
<li>Usable zones for the arterial and the venous needle, with length, depth, and diameter.</li>
<li>No-needle zones, each with a reason: stent, bulge, branch, thin skin, nerve pain.</li>
<li>Needle length, gauge, and angle that worked.</li>
<li>The last two weeks of sites, numbered.</li>
<li>Date, name, and a photograph if the patient agrees and your policy allows it.</li>
</ul>
<p>Does paper help? In a 2026 survey of 489 dialysis nurses in one Chinese province, 89% of departments had cannulation plans, but only 65% had a matching diagram, and fewer than two in three of those showed both the direction of the vessel and the sites. Nearly half of the nurses (44%) still used area needling, although they knew that guidelines advise against it.[[hu2026]] Knowing the rule was not enough. They lacked a map to follow.</p>
<p><strong>A map in one nurse&rsquo;s head goes home at the end of her shift.</strong></p>
"""},
        {"id": "needles", "nav": "Needle choices", "tag": "Core skill", "h2": "Gauge, length, bevel, and direction are decisions, not habits",
         "html": """
<p>A carpenter does not use one nail for every job. A long nail splits thin wood. A short one does not hold. The choice looks trivial until the wood splits. The picture has a limit, since a nail never has 300 mL of blood a minute pulled through it. The needle must fit the vessel <em>and</em> the flow.</p>
<p><strong>Gauge.</strong> A larger number means a thinner needle. The flow through a tube depends very strongly on its inner width, so a small step in gauge makes a large difference in pressure. If the pump pulls more than the needle can carry, the arterial pressure becomes very negative and red cells can be damaged. The National Kidney Foundation teaching tool pairs gauge with blood flow like this.[[nkfcann]]</p>
<div class="table-wrap"><table>
<thead><tr><th>Needle</th><th>Blood flow it is matched with</th></tr></thead>
<tbody>
<tr><td>17 gauge</td><td>200 to 250 mL/min. Often chosen for the first cannulations.</td></tr>
<tr><td>16 gauge</td><td>250 to 350 mL/min</td></tr>
<tr><td>15 gauge</td><td>350 to 450 mL/min</td></tr>
<tr><td>14 gauge</td><td>Above 450 mL/min</td></tr>
</tbody></table></div>
<p>The same tool advises keeping the pressure before the pump no more negative than &minus;250 mmHg.[[nkfcann]] Blood flow and needle size are ordered. Your task is to notice when the two do not match, and to say so.</p>
<p><strong>Length.</strong> A needle of 1 inch (about 25 mm) is common. A shorter needle may suit a very shallow vessel. A longer one may be needed for a deep vessel, because a needle that only just reaches will slip out when the arm moves. Depth on ultrasound answers the question that the fingertips cannot.</p>
<p><strong>Direction.</strong> The venous needle always points with the flow, toward the heart. The arterial needle may point with the flow (antegrade) or against it (retrograde). In the nine-country cohort, an arterial needle pointing against the flow with the bevel <em>down</em> was associated with an 18% higher hazard of access loss than one pointing with the flow with the bevel up. Pointing against the flow with the bevel up was not associated with a higher hazard.[[parisotto2014]] The United Kingdom recommendations prefer both needles with the flow where possible.[[brsneedling]] A needle pointing with the flow leaves a flap that the blood presses shut. A needle against the flow leaves a flap that the blood can lift. That is a mechanical explanation, and it is plausible, not proven.</p>
<p><strong>Rotating the needle.</strong> Some nurses turn the needle 180 degrees after entry, to move the bevel off the wall. In a survey of 10,807 cannulations, rotating the arterial needle was associated with more acute complications.[[parisotto2017]] In the cohort that followed the patients, rotation made no difference to access survival.[[parisotto2014]] Needles with a back eye let blood in from below, so there is little reason to rotate. Follow your unit&rsquo;s procedure, and do not rotate as a reflex.</p>
<p><strong>Tourniquet, or a hand?</strong> A fistula needs gentle filling to show its edges. In the same cohort, having the patient press gently above the site was associated with better access survival than using a tourniquet (30% higher hazard) or no compression at all (25% higher).[[parisotto2014]] A patient who helps may also have a stronger access and a better memory of it, so do not claim too much. Never use a tourniquet on a graft. It does not stretch, and it can clot.</p>
<p><strong>Every needle has five choices in it: gauge, length, site, angle, direction. Make all five on purpose.</strong></p>
"""},
        {"id": "first-needles", "nav": "The first needles", "tag": "Clinical application", "h2": "The first six sessions decide whether the patient trusts the arm",
         "html": """
<p>New concrete looks solid on the first day. Walk on it and you leave a footprint that stays for good. A new fistula is like this. It buzzes, it is visible, everyone is eager to remove the catheter, and the wall is still thin. The picture has a limit: concrete hardens by the calendar, but a fistula matures by its flow and its wall, and some never do.</p>
<p><strong>What a bad first week costs.</strong> A center in Alabama studied 47 patients whose fistula was infiltrated badly enough to prolong the use of a catheter. This happened at a rate of about 5% a year. The odds were about three times higher in a fistula less than six months old, and they rose with age. Each event led to an average of 2.4 extra tests, visits, or procedures. One in four fistulas (26%) clotted. The patients kept their catheters for a median of 97 more days.[[infil2006]] One needle, three more months with a line in the neck.</p>
<p><strong>Who does it.</strong> The 2019 guideline of the Kidney Disease Outcomes Quality Initiative (KDOQI) considers it reasonable to have a skilled cannulator with a high success rate perform the first cannulations, to avoid an early infiltration.[[va2019]] The first weeks are not a training opportunity for the hands. They are a good one for the eyes: let the learner watch.</p>
<p><strong>Before the first needle.</strong></p>
<ul>
<li>A written statement from the access surgeon or nephrologist that the fistula may be used.</li>
<li>Your own examination: thrill, soft vessel, edges you can feel, and a vessel that empties when the arm is raised.</li>
<li>An ultrasound map if your unit can do one: depth, diameter, flow, branches.</li>
<li>A working catheter, if there is one. It stays until the fistula has proved itself.</li>
<li>The heparin order for that day, reviewed. A leaking hole in a thin wall bleeds more with full heparin.</li>
<li>A quiet slot, not the busiest turn of the day.</li>
</ul>
<div class="table-wrap"><table>
<thead><tr><th>A common way to build up</th><th>What must be true before the next step</th></tr></thead>
<tbody>
<tr><td>Step 1. One 17-gauge needle in the fistula. The other line on the catheter.</td><td>Easy entry, no swelling, normal bleeding time.</td></tr>
<tr><td>Step 2. Two 17-gauge needles, low blood flow as ordered.</td><td>Stable pressures through the whole session.</td></tr>
<tr><td>Step 3. Two 16-gauge needles, flow raised by order.</td><td>No infiltration for a week. The patient is willing.</td></tr>
<tr><td>Step 4. The prescribed needle and flow.</td><td>Reliable for about two weeks. Now ask when the catheter can be removed.</td></tr>
</tbody></table></div>
<p>This sequence is one example of common practice, not a rule from a trial. Your unit&rsquo;s protocol and the physician&rsquo;s order decide the steps. If a step fails, go back one. Do not go forward because the calendar says so.</p>
<p><strong>Plastic cannulas.</strong> A plastic cannula slides over a needle, the needle is withdrawn, and only a soft tube stays in the vessel. The arm can move with less risk of the tip cutting the wall. In a Korean trial of 90 new patients, 17 had a failed start. The risk tended to be higher with metal needles (hazard ratio 2.6, 95% interval 0.95 to 7.41), which is a trend and not a proven difference. Vessel injury was more common and bleeding lasted longer with metal. But pain scores were higher with plastic.[[plasticrct2021]] A pooled analysis of three small trials with 139 patients found fewer complications with plastic (risk ratio 0.60).[[plasticma2025]] The evidence is promising and small. A plastic cannula is a different skill. Nurses need training before they use it on a new fistula.</p>
<p><strong>Tell the patient the truth.</strong> &ldquo;We will use small needles and a slow pump at first. If the arm swells, we stop and rest it. That is not a failure. It is how we protect the fistula.&rdquo;</p>
<p><strong>The catheter is not removed when the fistula works once. It is removed when the fistula has stopped surprising you.</strong></p>
"""},
    ],
    "case": {
        "title": "the easy spot",
        "html": """
<p><em>This case is invented for teaching. The values are illustrative and are not targets.</em></p>
<p>Mr. Ernesto Villanueva, 58, a retired jeepney driver, has used the same forearm fistula for seven years. He tells every nurse, &ldquo;Dito lang po, hindi masakit doon&rdquo; (just here, it does not hurt there), and points to two spots. Both have become bulges the size of a small egg. His chart says, &ldquo;Easy access, cannulated without difficulty.&rdquo; Today the skin over the upper bulge is thin and shiny, and there is a dry black scab 4 mm wide at last Friday&rsquo;s site. His venous pressure at the usual flow has gone from 150 to 185 mmHg in a month. He wants the needle in the usual place, and he wants to go home early for a birthday.</p>
""",
        "acte": {
            "Assess": "Do not needle the bulge, and do not pick at the scab. Look at the skin in good light: thin, shiny, a scab that has not healed since Friday. Ask whether it has bled at home, even a spot on the sleeve. Feel for heat, pus, and tenderness. Raise the arm: a bulge that stays full suggests a narrowing downstream. Feel along the vessel for a sudden change from thrill to pulse. Compare with the last photograph. Check temperature, pulse, and blood pressure. Then look for a length of vessel that has never been used.",
            "Communicate": "Call before cannulation: &ldquo;Mr. Villanueva&rsquo;s upper aneurysm has thin, shiny skin and a scab that has not healed since Friday. No bleeding now. Venous pressure is up from 150 to 185 in a month, and the bulge stays full when the arm is raised. I have not needled it. I need you or the access surgeon to see it today. May I needle the straight segment above, away from the bulge, or do you want another access for this session?&rdquo;",
            "Teach": "Tell him why the painless spot is painless: &ldquo;That skin has been needled so often that it feels less. It is also the thinnest skin on your arm.&rdquo; Teach him and his family the bleeding plan: press with two fingers directly on the spot, raise the arm, call emergency help, and do not drive himself. Ask him to show you. Tell him not to lift the scab, not to wear a tight sleeve, and not to sleep on that arm.",
            "Escalate": "Any bleeding from the scab, a bulge that grows quickly, pus, fever, or skin that looks ready to open is an emergency. Press, call for help, and get surgical review now. He does not go to the birthday first. If nobody can review him today, the physician must decide where he will be watched, and you must say plainly that the danger is sudden bleeding to death.",
        },
        "task": "Draw his access map with no-needle zones and reasons. Then write the call in five sentences or fewer.",
    },
    "quiz": [
        _q(1, "Why does area needling tend to produce a bulge over the years?",
           ("Elastic wall is replaced by scar, which stretches under pressure", "Repeated punctures in one zone leave scar in place of elastic wall. The pressure inside then widens the weak area."),
           [("The needle injects small amounts of air that slowly expand inside the vein wall", "Air is not the cause. A primed line does not inject air into the wall."),
            ("Heparin given near the site dissolves the wall of the vein over time", "Heparin does not dissolve tissue."),
            ("The vein grows new branches at each puncture, and the branches join together", "Bulging comes from a weakened wall, not from new branches.")],
           O1, ["parisotto2014"]),
        _q(2, "In a nine-country cohort, rope-ladder needling was associated with better access survival than area needling. What is the most careful reading?",
           ("The pattern may matter, but a difficult access could explain part of it", "It is an observational study. Nurses may choose area needling because the access is already short or deep, and that was not measured."),
           [("Rope-ladder needling was proved to prevent one in five access losses in all patients", "The study shows an association. It cannot prove prevention."),
            ("The result is worthless, because only randomized trials can inform nursing practice", "Observational evidence can inform practice when its limits are stated."),
            ("Area needling is safe, because the interval for rope-ladder just touched no difference", "Touching no difference means uncertainty. It does not show that area needling is safe.")],
           O1, ["parisotto2014"]),
        _q(0, "A misplaced needle occurred in 4.4% of cannulations, yet about one patient in three had at least one. What does this teach?",
           ("A small rate per needle becomes common for each patient", "Patients are needled again and again, so a rare event for a nurse is a frequent one for the person in the chair."),
           [("The two numbers cannot both be correct, so the study must contain an error", "They measure different things: one counts needles, the other counts people."),
            ("One nurse in three is not competent to needle a fistula", "The study does not show this. Much of the risk lay in the access."),
            ("Missing the vessel is so rare that recording it is a waste of the nurse&rsquo;s time", "One in three patients is not rare. Recording is how a unit learns.")],
           O2, ["coventry2019"]),
        _q(3, "Which access should not be needled until someone has been called?",
           ("A fistula with a scab on shiny skin over a bulge", "Thin skin with a scab over an aneurysm can open without warning. It needs surgical assessment before anything else."),
           [("A graft that has been used for a year and has a clear thrill along its length", "This is an ordinary graft. An experienced cannulator can needle it."),
            ("A fistula that can be felt but not seen, in a patient with a thick forearm", "This is a moderate access. Choose an experienced nurse and use ultrasound if available."),
            ("A curved upper-arm fistula with one straight segment of 6 cm", "Use the straight segment and plan the rotation.")],
           O2, ["va2019"]),
        _q(1, "An access has 9 cm of usable length for the venous needle. Sites are placed 1 cm apart, three sessions a week. About how long does each site rest?",
           ("Three weeks", "Nine sites at three sessions a week give three weeks before the first site is used again."),
           [("About one week", "This would be true for a usable length of about 3 cm."),
            ("Nine weeks", "This would be true if the patient dialyzed only once a week."),
            ("Three days", "This would mean that the same site is used at nearly every session.")],
           O3, []),
        _q(2, "How do you find the direction of flow in a loop graft?",
           ("Press the middle closed and feel which side still pulses", "The side that keeps its pulse is the arterial side. The operation note should agree with what you find."),
           [("Assume that the side nearer the thumb is always the arterial side", "Loops are placed in either direction. An assumption can reverse the lines."),
            ("Place both needles and see which one gives the brighter blood", "Both sides of a graft carry arterial blood. Color does not tell you."),
            ("Ask the patient which side was used for the arterial needle last time", "Useful to know, but last time may have been wrong. Examine the graft.")],
           O3, []),
        _q(0, "The arterial pressure is &minus;270 mmHg at a flow of 380 mL/min through a 17-gauge needle. What is the most likely problem?",
           ("The needle is too small for the flow", "A 17-gauge needle is matched with about 200 to 250 mL/min. Pulling more through it makes the pressure very negative and can damage red cells."),
           [("The fistula has a narrowing downstream, beyond the venous needle", "A downstream narrowing raises venous pressure. It does not make arterial pressure this negative."),
            ("The dialyzer has clotted, and the blood cannot reach the venous chamber", "Clotting after the pump raises the pressures after the pump."),
            ("The patient has too much fluid on board and the pump is working against it", "Fluid overload does not cause this pressure.")],
           O8, ["nkfcann"]),
        _q(3, "In a study of major infiltration, which patients were more often affected?",
           ("Older people and those with a new fistula", "The odds were about three times higher when the fistula was less than six months old, and they rose with each year of age."),
           [("Younger men with a large and visible forearm fistula", "This was not the pattern found."),
            ("People with diabetes, whatever the age of the fistula", "Diabetes was not associated with infiltration in this study."),
            ("People with a high body weight and an upper-arm fistula", "Neither body mass index nor fistula location was associated with it.")],
           O6, ["infil2006"]),
        _q(1, "A new fistula was used without trouble twice with 17-gauge needles. The patient begs to have the catheter removed today. What is the best answer?",
           ("&ldquo;Soon. First it must work reliably with full needles.&rdquo;", "Two easy sessions with small needles do not prove that the fistula can carry the full prescription. The physician decides on removal."),
           [("&ldquo;Yes. Two good sessions prove that the fistula is ready.&rdquo;", "They prove that a small needle and low flow are tolerated, no more."),
            ("&ldquo;No. A catheter must always stay for six months after the first needles.&rdquo;", "There is no such rule. Each extra week of catheter carries infection risk."),
            ("&ldquo;We can remove it today and place a new one if the fistula fails.&rdquo;", "A new catheter is another procedure with its own risks. Plan to avoid it.")],
           O6, ["infil2006"]),
    ],
    "reflect": "Think of a patient whose access you call &ldquo;easy.&rdquo; Where exactly were the last ten needles placed? If you cannot answer, what would the next nurse need in order to answer it?",
    "practice": {
        "intro": "With a preceptor, at the chair, using your unit&rsquo;s forms and procedure:",
        "items": [
            "Sorts five accesses into simple, moderate, complex, or do not needle yet, and defends each choice.",
            "Draws one complete access map with depth, direction, usable length, no-needle zones, and the last two weeks of sites.",
            "Assists an expert at the first cannulation of a new fistula and names the condition for each next step.",
            "Under a trained supervisor, finds the vessel, its depth, its diameter, and one branch on ultrasound.",
            "Performs or observes buttonhole scab removal with both disinfection steps, and explains why each one is there.",
            "Talks through the response to a small, a moderate, and a large infiltration, including the plan for the next session.",
            "Photographs and measures one aneurysm according to policy, and states which changes need same-day review.",
            "Agrees on a needling plan with one fearful patient, writes it in the chart, and checks at the next session that it was followed.",
        ],
    },
    "readings": [
        ["avf-aneurysm-and-changes.html", "When a fistula changes shape: which bulges are expected and which are dangerous."],
        ["hemodialysis-access-lifeline.html", "The access from creation to long-term use, in patient language."],
        ["dialysis-access-infection.html", "How access infection starts and how it is prevented. Read it with the buttonhole section."],
        ["high-flow-fistula-heart.html", "What happens when a fistula carries too much flow."],
    ],
    "calcs": ["calc-av-fistula-maturation.html", "calc-access-infection-rate.html"],
    "external": [
        ("KDOQI vascular access guideline, 2019 update", "https://doi.org/10.1053/j.ajkd.2019.12.001"),
        ("UK Kidney Association vascular access guideline (2025)", "https://doi.org/10.1186/s12882-025-04374-y"),
        ("National Kidney Foundation: how to cannulate and manage complications (PDF)", "https://www.kidney.org/sites/default/files/vait-11b_cannulation-how_cannulate_manage_complications.pdf"),
    ],
    "terms": [
        ("Cannulation", "Placing the dialysis needles, or plastic cannulas, into a fistula or graft. Also called needling."),
        ("Miscannulation", "A needle that misses the vessel or must be placed again."),
        ("Rope-ladder technique", "Moving each new needle site along the whole usable length of the access."),
        ("Area technique", "Placing needles again and again in the same small zone. Guidelines advise against it."),
        ("Buttonhole technique", "Using the exact same site, angle, and depth each time until a scar tunnel forms, then using a blunt needle."),
        ("Antegrade", "Pointing in the direction of blood flow."),
        ("Retrograde", "Pointing against the direction of blood flow."),
        ("Usable length", "The part of an access that is straight, deep enough, healthy, and free of stents, branches, and bulges."),
        ("Plastic cannula", "A soft tube left in the vessel after its metal needle has been withdrawn."),
    ],
    "image": {"file": "renal-nursing-21-advanced-cannulation-difficult-access",
              "alt": "A hemodialysis nurse uses a small ultrasound probe on a patient&rsquo;s forearm fistula while planning where to place the needle.",
              "purpose": "Show advanced cannulation as planning with the patient, not as force.",
              "scene": "", "focal": "", "setting": "", "details": "", "exclusions": "", "archetype": "", "reviewer": ""},
    "flags": [
        "New module, not yet signed off. All cases, names, and patient values are invented and illustrative.",
        "The simple, moderate, complex table is a teaching tool and not a validated complexity score.",
        "The four-step build-up for a new fistula and the needle angles are examples of common practice; the unit protocol and the physician order govern.",
        "Needle gauge and blood flow pairs, and the pressure limit before the pump, are quoted from a National Kidney Foundation teaching tool.",
        "KDOQI 2019 and the UK Kidney Association 2025 guideline differ on buttonhole needling. The module states both.",
    ],
    "crosswalk": {
        "ph": "Philippine dialysis nurse training: vascular access assessment, cannulation, complications, and referral within the nurse's scope",
        "anna": "Hemodialysis: vascular access assessment, cannulation, and complications",
        "edtna": "Hemodialysis care: vascular access management and preservation",
        "nncc": "Hemodialysis: vascular access assessment, cannulation, and monitoring",
    },
}
