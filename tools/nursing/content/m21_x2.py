# -*- coding: utf-8 -*-
# Module 21 expansion 2 (Dec 25 2026): three worked cases and the access round (bedside checklist).
OBJECTIVES = []
EXTRA = [
    {"after": "standards-cannulation", "id": "worked-cases", "nav": "Three worked cases", "tag": "Clinical application", "h2": "Three arms, three different problems behind the same needle",
     "html": """
<p>A knock in an engine can be a loose bolt, bad fuel, or a cracked part. The sound is the same. The repair is not. Work through each patient before you read the reasoning. All three are invented, and the values are illustrative.</p>
<p><strong>Case A. The new graft with the falling dose.</strong> Mrs. Corazon Reyes, 66, has a loop graft in the forearm, first used five weeks ago. Needling is easy. Every session runs the full four hours. Her dialysis dose has dropped for two months in a row. A colleague suggests five hours.</p>
<div class="table-wrap"><table>
<thead><tr><th>What was checked</th><th>Finding</th></tr></thead>
<tbody>
<tr><td>Real time and blood flow</td><td>4 hours. 320 mL/min. No long alarms.</td></tr>
<tr><td>Pressures</td><td>Stable and within the unit&rsquo;s range.</td></tr>
<tr><td>Needles</td><td>17 cm apart, one on each side of the loop.</td></tr>
<tr><td>Chart</td><td>&ldquo;Arterial: thumb side.&rdquo; No drawing. No operation note.</td></tr>
</tbody></table></div>
<p><em>Reasoning.</em> Time, flow, and pressures are fine, and the needles are far apart. One question remains: which way does the blood run? Press the bottom of the loop closed with one finger. The little-finger side keeps its pulse, and the thumb side goes quiet. The arterial side is the little-finger side. For five weeks the lines have been reversed, and she has been washing some of the same blood twice. Correct the needles as the protocol states, obtain the operation note, and draw the loop with an arrow. Report it: &ldquo;Mrs. Reyes&rsquo;s graft runs from the little-finger side to the thumb side. We have been needling it in reverse since first use. I corrected it today. May we repeat the dose at the next session before the time is changed?&rdquo; File an incident report without naming a guilty person, because at least ten nurses copied the same line.</p>
<p><strong>Case B. The buttonhole and the back pain.</strong> Mr. Jaime Ocampo, 49, has used buttonholes for two years and is proud of them. He removes the scabs himself at home &ldquo;to save time.&rdquo; Today he has chills, a temperature of 38.4 &deg;C, and a new pain in the middle of his back. The arterial buttonhole looks a little red. There is no pus.</p>
<p><em>Reasoning.</em> A tunnel with a poorly removed scab is a doorway, and he has been opening it with his fingernail. Fever in a patient with a buttonhole is a bloodstream infection until shown otherwise. New back pain changes the urgency, because bacteria from the blood can settle in the spine. Do not use the buttonhole. Call now, before connection: &ldquo;Mr. Ocampo has chills, 38.4, a red buttonhole, and new back pain since yesterday. I am concerned about bloodstream infection with spread to the spine. I would like orders for blood cultures and antibiotics, and I need you to examine him.&rdquo; Take cultures before the first antibiotic dose if they are ordered, without delaying the dose. Test the strength and feeling in his legs, and ask about urine and stool. Weakness, numbness, or loss of control is an emergency. Later comes the review: who removes scabs, with what, and should these tunnels be closed for good?</p>
<p><strong>Case C. The tight forearm.</strong> Mr. Rodel Cruz, 71, has a fistula made ten weeks ago. This is his fourth session with two needles. At 20 minutes he says that his arm burns. The venous pressure has jumped from 110 to 240. The forearm is firm and growing. Heparin was given at the start. The radial pulse is present.</p>
<p><em>Reasoning.</em> Age and a new fistula put him in the group at highest risk. The venous needle is probably through the wall. Stop the pump and clamp. The dose has been given, so follow the protocol for a needle in a heparinized patient, and call. Ice, pressure, and a line drawn around the swelling with the time. Now the hand: it is cooler than the other, the fingers tingle, and he cries out when you gently straighten them. <strong>That finding outranks the pulse.</strong> Pressure may be rising inside the forearm, and nerves and muscle can die while the pulse is still there. &ldquo;Mr. Cruz has a large infiltration after heparin. The forearm is tense, the fingers tingle, and there is severe pain on passive stretch. Pulse present. I am worried about compartment syndrome. He needs a surgeon now.&rdquo; Loosen anything tight around the arm. Today&rsquo;s dialysis is no longer the first question.</p>
<p>In all three, the needle went in where the last nurse had put it. <strong>Copying the last site is not a plan.</strong></p>
"""},
    {"after": "worked-cases", "id": "access-round", "nav": "The access round", "tag": "Bedside tool", "h2": "The access round: eight questions before the needle, one drawing after it",
     "html": """
<p>Pilots who have flown for thirty years still read the checklist aloud. They do it because memory is best on easy days and worst on the day it is needed. The picture has a limit: a checklist cannot feel a thrill. Print this one and take it to the chair.</p>
<div class="table-wrap"><table>
<thead><tr><th>Moment</th><th>Ask yourself</th></tr></thead>
<tbody>
<tr><td><strong>1. Look</strong></td><td>Skin, scabs, swelling, redness, hand color. Has it bled at home?</td></tr>
<tr><td><strong>2. Feel and listen</strong></td><td>Soft thrill or strong pulse? Low sound or high? Does it soften when the arm is raised?</td></tr>
<tr><td><strong>3. Direction</strong></td><td>Which way does the blood run? Did I test it, or am I copying?</td></tr>
<tr><td><strong>4. Level</strong></td><td>Simple, moderate, complex, or do not needle yet? Am I the right nurse today?</td></tr>
<tr><td><strong>5. Map</strong></td><td>Where were the last sites? Which site is next? Where must no needle go?</td></tr>
<tr><td><strong>6. Needle</strong></td><td>Gauge, length, angle, direction. Does the gauge fit the ordered flow?</td></tr>
<tr><td><strong>7. Patient</strong></td><td>Pain plan, stop signal, attempt limit. Agreed?</td></tr>
<tr><td><strong>8. Test</strong></td><td>Does saline run freely in each needle, without pain or swelling, before the pump starts?</td></tr>
<tr><td><strong>After</strong></td><td>Site number, attempts, pressures at the usual flow, bleeding time, one lesson. Update the drawing.</td></tr>
</tbody></table></div>
<p><strong>Call now, do not wait for the end of the session:</strong></p>
<ul>
<li>No thrill and no sound.</li>
<li>Thin, shiny skin, an ulcer, or a scab over an aneurysm, even without bleeding.</li>
<li>Any bleeding from the access between sessions.</li>
<li>A swelling that grows, or a hand that is cold, numb, weak, or very painful.</li>
<li>Redness, pus, or fever, above all with a buttonhole or a graft.</li>
<li>Two failed attempts, or your unit&rsquo;s limit.</li>
</ul>
<p><strong>The handover in one breath:</strong> &ldquo;Mrs. Reyes, left forearm loop graft, arterial on the little-finger side, tested today. Sites 4 and 11 used, next are 5 and 12. 16-gauge, one inch. One attempt each. Venous pressure 150 at 300. Bled nine minutes. Drawing updated.&rdquo;</p>
<p><strong>Before you put the needle in, imagine this arm ten years from now. Then choose the site.</strong></p>
"""},
]
QUIZ = []
TERMS = [
    ("Compartment syndrome", "Dangerous pressure inside a closed space of a limb. Nerves and muscle can die while the pulse is still present."),
    ("Passive stretch pain", "Severe pain when someone else gently straightens the fingers. An early warning of compartment syndrome."),
]
FLAGS = [
    "Cases A, B, and C are invented; the values are illustrative and are not targets.",
]
NEW_REFS = {}
