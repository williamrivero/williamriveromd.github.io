# -*- coding: utf-8 -*-
# Module 22 expansion 2 (Dec 26 2026): three worked cases and the medicine round (bedside checklist).
OBJECTIVES = []
EXTRA = [
    {"after": "standards-medicines", "id": "worked-cases", "nav": "Three worked cases", "tag": "Clinical application", "h2": "Three quiet problems, found by reading and not by an alarm",
     "html": """
<p>A detective in a good story does not find the answer in the loudest clue. She finds it in the train ticket that nobody else read. In these cases the machine never alarms. Work through each one before you read the reasoning. All three are invented, and the values are illustrative.</p>
<p><strong>Case A. The antibiotic that did not work.</strong> Mr. Danilo Ferrer, 55, is treated for a bloodstream infection with an antibiotic three times a week. After two weeks the fever is back. The physician is thinking about a stronger medicine. You open the treatment sheets.</p>
<div class="table-wrap"><table>
<thead><tr><th>Session</th><th>What the sheet says</th></tr></thead>
<tbody>
<tr><td>Monday</td><td>Given 08:10. Dialysis 08:00 to 12:00.</td></tr>
<tr><td>Wednesday</td><td>Given 12:10. Dialysis 08:00 to 12:00.</td></tr>
<tr><td>Friday</td><td>Box empty. &ldquo;Patient in a hurry.&rdquo;</td></tr>
<tr><td>Monday</td><td>Given 08:15. Dialysis 08:00 to 12:00.</td></tr>
</tbody></table></div>
<p><em>Reasoning.</em> The order says &ldquo;after dialysis.&rdquo; Of four doses, one was given correctly. Two were washed out for almost four hours, and one was never given. The medicine did not fail. It was hardly there. &ldquo;Doctor, before we change the antibiotic: of the last four doses, one was after dialysis, two were at the start, and Friday&rsquo;s was missed. He has 38.6 and chills now. I would like orders for new cultures and for today&rsquo;s dose, and I need you to see him.&rdquo; Returning fever also needs a search for a deeper source: catheter, heart valve, spine. Then repair the system. The box on the sheet must say <em>after dialysis</em>, and it must stop the needles from coming out.</p>
<p><strong>Case B. The back pain at 12 minutes.</strong> Mrs. Imelda Santos, 70, receives red cells during dialysis for a hemoglobin of 6.8 g/dL with chest tightness. After 12 minutes she says, &ldquo;Something is wrong,&rdquo; and holds her lower back. Pressure has gone from 144/80 to 98/60. Temperature 36.9 &deg;C; it was 36.1. A colleague says that the fluid removal is too fast and reaches for the saline.</p>
<p><em>Reasoning.</em> Early, with back pain, fear, and falling pressure: an acute hemolytic reaction until shown otherwise. The temperature looks normal, but it has risen by 0.8 &deg;C against cool dialysate. Clamp the blood. Stop fluid removal. Call. Then the name: the wristband says Santos, <em>Imelda</em>, and the bag says Santos, <em>Imelda R.</em>, with a different birth date. The second question is urgent: where is the other Mrs. Santos, and is her bag already hanging? &ldquo;Suspected ABO-incompatible transfusion, about 40 mL given, stopped at 12 minutes. Pressure 98/60. Line plasma looks pink. I have called the blood bank to stop the other unit. I need you here now.&rdquo; Do not return the blood in the circuit. Watch the potassium and the heart rhythm. Keep the bag. The two signatures on the form were made at the desk.</p>
<p><strong>Case C. The good hemoglobin.</strong> Mr. Arnel Bautista, 47, has had these results: 9.4, 10.6, and today 11.9 g/dL. Everyone congratulates him. The ESA dose is unchanged. Blood pressure has gone from 142/84 to 168/98 in a month. He mentions headaches. His fistula feels &ldquo;less strong.&rdquo;</p>
<p><em>Reasoning.</em> The hemoglobin has risen by 2.5 g/dL in two months and has passed the limit of 11.5 g/dL. Pressure is up. A thrill that weakens while the blood thickens can mean a clot on the way. He is well today, and he is on the road to a stroke or a lost access. Do not give today&rsquo;s dose by routine. &ldquo;Mr. Bautista&rsquo;s hemoglobin is 11.9, up from 9.4 two months ago on the same ESA dose. Pressure 168/98 with headaches. His thrill is weaker. I am holding today&rsquo;s dose for your decision. May we have the access checked today?&rdquo; Ask whether he was transfused elsewhere, whether he takes a second product, and whether he is below his target weight, which concentrates the blood.</p>
<p>In all three the answer was already written down. <strong>Someone had to read the sheet as a story and not as a row of boxes.</strong></p>
"""},
    {"after": "worked-cases", "id": "medicine-round", "nav": "The medicine round", "tag": "Bedside tool", "h2": "The medicine round: eight questions, and a list that must be empty",
     "html": """
<p>A shopkeeper closes the cash register only when the count is zero. Do the same with today&rsquo;s medicines. The picture has a limit: money can be counted again tomorrow. Print this and take it to the chair.</p>
<div class="table-wrap"><table>
<thead><tr><th>Moment</th><th>Ask yourself</th></tr></thead>
<tbody>
<tr><td><strong>1. Who?</strong></td><td>Two identifiers, spoken by the patient. Allergies, with the reaction.</td></tr>
<tr><td><strong>2. What is new?</strong></td><td>Hospital, clinic, dentist, new tablets, falls, bleeding, fever since the last session?</td></tr>
<tr><td><strong>3. What was swallowed today?</strong></td><td>Blood pressure, sugar, blood thinner, pain relievers.</td></tr>
<tr><td><strong>4. Which clock?</strong></td><td>Each medicine: before, during, last hour, after.</td></tr>
<tr><td><strong>5. Any red light?</strong></td><td>Infection and iron. High hemoglobin and ESA. High pressure and ESA. Drowsiness and gabapentin.</td></tr>
<tr><td><strong>6. Second pair of eyes?</strong></td><td>High-alert medicine or blood: independent, at the chair.</td></tr>
<tr><td><strong>7. Who is watching?</strong></td><td>First 15 minutes of blood. The time after iron.</td></tr>
<tr><td><strong>8. Is the list empty?</strong></td><td>Before the needles come out: given, held with a reason, or handed over to a named person.</td></tr>
</tbody></table></div>
<p><strong>Call now, do not wait for the end of the session:</strong></p>
<ul>
<li>Any new sign during iron, an antibiotic, or blood: stop it first.</li>
<li>Wheeze, swelling, or collapse. This is an emergency call.</li>
<li>Back pain, fear, or pink plasma during a transfusion.</li>
<li>New confusion, jerking, or a patient who is hard to wake.</li>
<li>Hemoglobin that has fallen or risen quickly, or has passed the limit.</li>
<li>Fever or chills in a patient with a catheter.</li>
<li>A wrong dose or a missed antibiotic, even if the patient feels well.</li>
</ul>
<p><strong>The handover in one breath:</strong> &ldquo;Mrs. Magbanua, back from the hospital, list reconciled today. Iron held for infection until reviewed. ESA given, last hemoglobin 7.9, no blood today, transplant candidate. Antibiotic after dialysis given at 12:10, two doses left, stop date Friday. Baclofen stopped by the physician. Daughter has the new list and explained it back.&rdquo;</p>
<p><strong>Before you go home, look once more at the list. An empty box is a question that you have left for someone who cannot ask you.</strong></p>
"""},
]
QUIZ = []
TERMS = []
FLAGS = [
    "Cases A, B, and C are invented; the values are illustrative and are not targets.",
]
NEW_REFS = {}
