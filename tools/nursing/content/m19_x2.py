# -*- coding: utf-8 -*-
# Module 19 expansion 2 (Dec 25 2026): three worked cases and the fluid round (bedside checklist).
OBJECTIVES = []
EXTRA = [
    {"after": "standards", "id": "worked-cases", "nav": "Three worked cases", "tag": "Clinical application", "h2": "Three patients, three different answers",
     "html": """
<p>A map is learned by walking with it. Work through each patient before you read the reasoning. All three are invented, and the values are illustrative.</p>
<p><strong>Case A. The driver after the long weekend.</strong> Mr. Joel Reyes, 49, drives a jeepney. His target is 56 kg. On Monday he weighs 60.2 kg. His pressure is 178/96, his oxygen saturation is 94% on room air, and he slept propped up. He passes no urine. The session is 4 hours, and he will receive about 300 mL during it. He must be back on the road by noon.</p>
<ol>
<li><strong>Total to remove to reach target:</strong> 4,200 + 300 = 4,500 mL.</li>
<li><strong>Rate in 4 hours:</strong> 4,500 &divide; 4 &divide; 56 = about 20 mL/kg per hour.</li>
<li><strong>Rate in 5 hours:</strong> 4,500 &divide; 5 &divide; 56 = about 16 mL/kg per hour.</li>
<li><strong>If the physician limits him to 13 for 5 hours:</strong> 13 &times; 56 &times; 5 = 3,640 mL removed. Subtract the 300 mL given. He loses about 3.3 kg and leaves about 0.9 kg above target.</li>
</ol>
<p><em>Reasoning.</em> He is truly overloaded, so doing little is unsafe. The full amount in one session is fast enough to stun his heart, so doing everything is unsafe too. The answer is time plus steps: a longer session today and an extra one within a day or two, as ordered. Tell the physician about the pillows and the saturation, not only the weight. Ask Mr. Reyes what he ate on the road. If the answer is instant noodles and canned sardines at terminals, that is the teaching. And ask what an extra session costs him in lost income, because that decides whether he comes back.</p>
<p><strong>Case B. The quiet climb.</strong> Mrs. Lourdes Ramos, 58, never complains. She has no edema and gains about 1.5 kg. A new blood pressure tablet was added two months ago. You read across her last six treatment sheets.</p>
<div class="table-wrap"><table>
<thead><tr><th>Session</th><th>Systolic before, then after (mmHg)</th></tr></thead>
<tbody>
<tr><td>1</td><td>138, then 158 (up 20)</td></tr>
<tr><td>2</td><td>142, then 160 (up 18)</td></tr>
<tr><td>3</td><td>136, then 139 (up 3)</td></tr>
<tr><td>4</td><td>140, then 162 (up 22)</td></tr>
<tr><td>5</td><td>144, then 159 (up 15)</td></tr>
<tr><td>6</td><td>138, then 155 (up 17)</td></tr>
</tbody></table></div>
<p><em>Reasoning.</em> Her systolic rose by more than 10 mmHg, into the hypertensive range, in five of six sessions. That meets the pattern that KDIGO conference participants said should prompt a wider review.[[flythe2020]] No single nurse saw it, because each saw one line. Confirm the technique. Ask for home readings over the next one to two weeks. Then call: &ldquo;Her pressure rises during dialysis in five of six sessions, up to 162. She has no edema, but her target has not been reviewed since March. Could she be carrying hidden fluid? May we review the target before adding another tablet?&rdquo; The absence of edema does not answer the question.</p>
<p><strong>Case C. Low pressure that is not about fluid.</strong> Mr. Benito Cruz, 71, dialyzes through a tunneled catheter. His set rate is 6 mL/kg per hour. Twenty minutes after connection his pressure falls from 132/74 to 86/48. He is shaking. His temperature is 38.4&deg;C. About 100 mL has been removed.</p>
<p><em>Reasoning.</em> Read the clock and the rate. One hundred milliliters cannot do this. Early fall, chills, fever, and a catheter mean a <strong>bloodstream infection until proven otherwise</strong>. A dialyzer reaction, bleeding, and a heart event stay on the list. Stop ultrafiltration, call for help, follow the unit&rsquo;s emergency protocol, and tell the physician the words &ldquo;catheter, rigors, and hypotension&rdquo; in the first sentence. Blood cultures and the first antibiotic dose are time-critical and need orders. Calling this &ldquo;another dry weight problem&rdquo; could cost him his life.</p>
<p><strong>The same number, a systolic in the 80s, can mean too fast, too dry, or too sick. The clock, the rate, and the patient&rsquo;s face tell you which.</strong></p>
"""},
    {"after": "worked-cases", "id": "fluid-round", "nav": "The fluid round", "tag": "Bedside tool", "h2": "The fluid round: a routine for every session",
     "html": """
<p>Pilots with thirty years of experience still read a checklist aloud. They do it because skilled people skip steps when they are tired. This is yours. The picture has a limit: a checklist finds what it asks about, and your patient may bring something it does not. With practice, the first part takes about three minutes.</p>
<p><strong>Before connection</strong></p>
<ol>
<li><strong>Look and ask.</strong> Walking pace, breath, color, speech. &ldquo;How did you sleep, and on how many pillows? Any dizziness, cramps, or falls since last time? How have you been eating? How much urine?&rdquo;</li>
<li><strong>Weigh.</strong> Same scale, similar clothing, prosthesis noted. Compare with the last weight after dialysis, the target, and the last month.</li>
<li><strong>Measure.</strong> Seated and rested, correct cuff, access arm avoided. Look at home readings.</li>
<li><strong>Examine from head to toe.</strong> Neck veins, lung bases, sacrum in patients who lie down much of the day, legs. Compare left with right.</li>
<li><strong>Calculate.</strong> Total to remove, including what will be given. Divide by hours, then by target weight. Write the rate.</li>
<li><strong>Decide.</strong> Do the story, the weight, the pressure, and the examination agree? If yes, proceed as prescribed. If no, call before you connect.</li>
</ol>
<p><strong>During treatment</strong></p>
<ol>
<li>Watch the trend of pressure and pulse, not only the alarm limit.</li>
<li>Ask at each check: &ldquo;Any cramp, yawning, nausea, or chest discomfort?&rdquo; Patients often do not volunteer it.</li>
<li>Note the time and the amount removed at any fall, and the lowest reading.</li>
</ol>
<p><strong>Before the patient leaves</strong></p>
<ol>
<li>Sitting, then standing pressure, with you beside the chair.</li>
<li>Weight after dialysis, and the difference from target with the reason.</li>
<li>&ldquo;How long did it take you to feel yourself again last time?&rdquo; A long recovery is a sign to report.</li>
<li>One sentence for the next nurse: what happened, what you want watched, what is waiting for the physician.</li>
</ol>
<p><strong>Call at once, without finishing the list, for:</strong> breathlessness at rest, low oxygen saturation, chest pain, fainting or confusion, seizure, weakness on one side, pressure falling in the first minutes, fever with chills, or bleeding.</p>
<p><strong>What a good record looks like.</strong> &ldquo;60.2 kg before, target 56. Three pillows, crackles at both bases, no edema. 178/96. Goal and time discussed with Dr. Tan at 6:10 AM: 5 hours, 3,640 mL, 13 mL/kg per hour, extra session tomorrow. Lowest 118/70 at 4 h, no symptoms. After: 56.9 kg, 142/84 sitting, 136/80 standing, no dizziness. Ask tomorrow how many pillows he needed.&rdquo; The next nurse can act on every word of that.</p>
<p><strong>Do the round the same way every time, so that the day something is different, you notice.</strong></p>
"""},
]
QUIZ = []
TERMS = []
FLAGS = [
    "Case C mentions cultures and early antibiotics only as orders to expect; no drug or dose is given.",
    "The fluid round is original to this module; reviewer to compare with unit forms.",
]
