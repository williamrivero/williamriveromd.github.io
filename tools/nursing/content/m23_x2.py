# -*- coding: utf-8 -*-
# Module 23 expansion 2 (Dec 26 2026): three worked cases and the emergency round (bedside checklist).
OBJECTIVES = []
EXTRA = [
    {"after": "standards-emergencies", "id": "worked-cases", "nav": "Three worked cases", "tag": "Clinical application", "h2": "Three sudden changes, and the first answer was wrong in each",
     "html": """
<p>A good mechanic does not trust the first noise. She listens, tests, and listens again. In each case below, somebody gives a quick and reasonable answer that is not enough. Decide before you read the reasoning. All three are invented, and the values are illustrative.</p>
<p><strong>Case A. &ldquo;She is just tired.&rdquo;</strong> Mrs. Teresita Lim, 71, has diabetes and a fistula in the left arm. At two hours and ten minutes she slides to one side in the chair. Her words are thick. A colleague says she slept badly. Blood pressure 172/88, pulse irregular at 104, oxygen saturation 96%. Glucose is 58 mg/dL.</p>
<p><em>Reasoning.</em> The glucose is low, so it is treated at once by the protocol, and not by mouth, because her speech and swallowing are uncertain. Fifteen minutes later it is 126. She is more awake. Her right arm still drifts down. The low glucose was real, and it was not the whole answer. The pulse without a pattern is a clue: atrial fibrillation can send a clot to the brain. But the stroke team was <em>not</em> called after those fifteen minutes. It was called at the start, while the glucose was being treated, because a weak arm has a clock. &ldquo;Last known well 10:05, when she asked me for a blanket. Right arm weak, speech thick. Glucose was 58, now 126, and the weakness has stayed. Heparin at the start, 08:00, amount on the sheet. No blood thinner at home. Pulse irregular, new to us. Fistula in the left arm.&rdquo;</p>
<p><strong>Case B. The cold patient.</strong> Mr. Benjie Navarro, 39, has a tunneled catheter. Forty minutes into the session he asks for a second blanket. Then his teeth chatter. Temperature 36.8 &deg;C; he usually has 36.0. Pressure 124/70, pulse 112, breathing 24. A colleague raises the dialysate temperature.</p>
<p><em>Reasoning.</em> Chattering teeth is a rigor. It began after the catheter was opened, which is typical for bacteria that live on its inner wall. Warm dialysate would make him comfortable and hide the problem. Put the temperature back. Culture as the protocol says, call, and give the first antibiotic without delay once it is ordered. Look around the room: nobody else is shivering. Twenty minutes later his pressure is 92/54, and he answers slowly. That is no longer &ldquo;a catheter infection.&rdquo; That is sepsis, and the plan changes from treatment here to transfer now. &ldquo;Rigors at 40 minutes, catheter. Pressure has fallen from 124 to 92, breathing 28, now confused. Cultures drawn 09:02, first antibiotic started 09:20. UF off since 09:00. I need the ambulance and you here.&rdquo;</p>
<p><strong>Case C. The normal ECG.</strong> Ms. Karen Uy, 28, missed two sessions for a job interview in another city. She feels well and jokes with everyone. Potassium is 7.4 mEq/L, not hemolyzed. Her ECG is normal. She asks to be connected quickly and to leave after two hours.</p>
<p><em>Reasoning.</em> A normal ECG does not make 7.4 safe. She needs a call to the physician now, a monitor during the session, the bath and time that the physician orders, a second potassium at the time ordered, and the defibrillator near the chair. The harder part is the two hours. Do not frighten her, and do not hide it. &ldquo;Karen, your heart looks normal at this minute, and I am glad. But this level can stop a heart without warning, also in young people. Two hours will bring the number down, and then it will climb back tonight. What time is your bus?&rdquo; Then solve the bus. After that comes the real treatment: a plan for the next interview, with a guest session arranged in that city.</p>
<p>In all three cases the first explanation was comfortable. <strong>When an answer makes you relax, check one more time.</strong></p>
"""},
    {"after": "worked-cases", "id": "emergency-round", "nav": "The emergency round", "tag": "Bedside tool", "h2": "The emergency round: before the shift, during it, and after",
     "html": """
<p>A sailor checks the life jackets in the harbor and not in the storm. The picture has a limit: a sailor may decide not to sail. Print this page and take it with you.</p>
<div class="table-wrap"><table>
<thead><tr><th>Moment</th><th>Ask yourself</th></tr></thead>
<tbody>
<tr><td><strong>1. Before the first patient</strong></td><td>Defibrillator ready, pads in date, oxygen full, suction works, glucose strips there?</td></tr>
<tr><td><strong>2. The list</strong></td><td>Who missed a session, came home from a hospital, gained the most, has a catheter?</td></tr>
<tr><td><strong>3. Before you connect</strong></td><td>My fingers on the pulse. Any chills, chest pain, fainting, heavy legs, new tablets?</td></tr>
<tr><td><strong>4. The first 15 minutes</strong></td><td>Reaction, chills, air. I can see the face and the access.</td></tr>
<tr><td><strong>5. Every round</strong></td><td>Speaks normally? Same color? A number that has moved?</td></tr>
<tr><td><strong>6. A sudden change</strong></td><td>Person, breathing, pulse. Call by name. UF off. Lines. Four numbers. Time.</td></tr>
<tr><td><strong>7. The blood</strong></td><td>Could it hurt the patient? Then clamp and keep.</td></tr>
<tr><td><strong>8. After</strong></td><td>Handover repeated back. Other patients seen. Report written. Team asked, &ldquo;How are you?&rdquo;</td></tr>
</tbody></table></div>
<p><strong>Call now, do not wait for the next reading:</strong></p>
<ul>
<li>No response, no normal breathing, or no pulse: start compressions.</li>
<li>Chest pain, sudden breathlessness, or a gray, sweating patient.</li>
<li>A pulse that is very slow, very fast, or new and irregular.</li>
<li>Weakness on one side, new trouble with speech, sight, or balance.</li>
<li>A seizure, or a patient who does not wake up as expected.</li>
<li>Glucose below 54 mg/dL, or a low glucose with confusion.</li>
<li>Chills with a catheter, or chills in two patients.</li>
<li>Heavy or weak legs after a missed session.</li>
</ul>
<p><strong>The handover in one breath:</strong> &ldquo;Mr. Navarro, 39, tunneled catheter. Rigors at 40 minutes, now septic: pressure 92 over 54, breathing 28, confused. Cultures at 09:02, first antibiotic at 09:20. Blood returned, UF 400 mL, no urine output. Potassium this morning 5.4, only 50 minutes of dialysis done, so he will need more within a day. No blood pressure restrictions on the arms. Wife is with him. Please repeat the times back to me.&rdquo;</p>
<p><strong>You will not remember every table in this module. Remember the opening: go, speak, breathing, pulse, call.</strong></p>
"""},
]
QUIZ = []
TERMS = []
FLAGS = [
    "Cases A, B, and C are invented; the values are illustrative and are not targets.",
]
NEW_REFS = {}
