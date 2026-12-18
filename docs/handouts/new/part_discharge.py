"""Going Home From the Hospital: My Kidney Checklist (December 17, 2026; gap handout for the Hospital discharge pack).

One builder for build_discharge_handout.py, plus content.C and refs_b.RB. Kept unpublished (data/handouts.json
published:false, no NEW-TILES row) until Dr. Rivero signs off.

Brief (starter-packs plan, Dec 17 2026): nothing covered a non-AKI discharge for a person with kidney disease. Cover:
papers to ask for before leaving, which medicines were started, stopped, changed or paused (fillable), when paused kidney
and heart medicines restart, labs due within days, follow-up visits, the first two weeks at home, warning signs, avoiding
a second kidney hit, PhilHealth papers, whom to call. The AKI/AKD 90-day planner, the medication list, the sick-day card,
the red-flag card and the contrast/NSAID card hold their own detail and are linked, not repeated.

Facts and where they were checked (December 17, 2026):
- Forster et al., Ann Intern Med 2003;138:161-167 (PubMed 12558354): 19% of 400 medical patients had an adverse event
  after discharge; two-thirds of those were adverse drug events; many were preventable or could have been lessened.
- KDIGO 2012 AKI guideline: evaluate patients 3 months after AKI for resolution, new onset or worsening of CKD.
- KDIGO 2026 AKI/AKD public review draft (as summarized on the site's AKI Does Not End at Discharge guide): restart
  RAS blockers when indicated and check creatinine and potassium about 1 to 2 weeks after restarting; follow-up kidney
  check within the AKD window (up to 3 months). Stated as "your doctor sets the date", no fixed day for every patient.
- PhilHealth: the hospital files the claim; the handout only tells patients to keep their papers (no amounts).
Dec 18 2026 expansion (thin-handout audit, set 3): why the first weeks are risky, getting your strength back,
going back to dialysis after a stay (dry weight often needs a new number after muscle loss), the family role.
No new numbers. 4 new figure slots.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import Form, sec, box, ul, p, two, steps, lang4  # noqa: E402
from part_careplan import InlineForm  # noqa: E402
from pfig import tbl  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'clinical_b'))
import content as CT  # noqa: E402
import refs_b  # noqa: E402
from refs import doi  # noqa: E402

SLUG = 'rcm-going-home-from-the-hospital'
ROOT = Path(__file__).resolve().parents[3]

R = {
 'DC_FORSTER03': 'Forster, A. J., Murff, H. J., Peterson, J. F., Gandhi, T. K., &amp; Bates, D. W. (2003). The incidence and severity of adverse events affecting patients after discharge from the hospital. <em>Annals of Internal Medicine</em>, <em>138</em>(3), 161–167. ' + doi('10.7326/0003-4819-138-3-200302040-00007'),
 'DC_KDIGOAKI12': 'Kidney Disease: Improving Global Outcomes (KDIGO) Acute Kidney Injury Work Group. (2012). KDIGO clinical practice guideline for acute kidney injury. <em>Kidney International Supplements</em>, <em>2</em>(1), 1–138. ' + doi('10.1038/kisup.2012.1'),
}
refs_b.RB.update(R)


def fig(name, alt, cap, w=164):
    if not (ROOT / 'images' / 'handouts' / 'print' / ('%s-%s.jpg' % (SLUG, name))).is_file():
        return ''
    return ('<figure class="nh-figblk" style="margin:1.5mm 0 2mm"><img src="../images/handouts/print/%s-%s.jpg" alt="%s" '
            'style="display:block;width:%dmm;height:auto;margin:0 auto;border-radius:2mm">'
            '<figcaption class="nh-small" style="margin:1mm 2mm 0">%s</figcaption></figure>' % (SLUG, name, alt, w, cap))


def builder():
    f = InlineForm('gh')
    m = dict(slug=SLUG,
             title='Going Home From the Hospital: My Kidney Checklist',
             doc_title='Going Home From the Hospital',
             subject='A fillable discharge checklist for Filipino patients with kidney disease and their families: the papers to ask for before leaving, which medicines were started, stopped, changed or paused and when to restart them, laboratory tests due within days, follow-up visits, the first two weeks at home, warning signs, how to avoid a second kidney injury, PhilHealth papers, and whom to call.',
             keywords='hospital discharge, going home from the hospital, discharge checklist, discharge summary, medication changes, medicines paused, restart ACE inhibitor ARB, follow-up labs, creatinine, potassium, acute kidney injury, AKI recovery, readmission warning signs, kidney disease, PhilHealth, Malasakit, Philippines',
             guide='guides/aki-does-not-end-at-discharge',
             more_guides=[('downloads/aki-akd-90-day-recovery-planner', 'AKI/AKD 90-day recovery planner (handout)'),
                          ('downloads/rcm-medication-list-wallet-card', 'Medication list and wallet card (handout)'),
                          ('downloads/rcm-sick-day-medicine-card', 'Sick-day medicine card (handout)'),
                          ('downloads/rcm-emergency-red-flag-card', 'Emergency red-flag card (handout)'),
                          ('downloads/rcm-contrast-nsaid-alert-card', 'Contrast and NSAID alert card (handout)'),
                          ('downloads/rcm-home-bp-weight-log', 'Home blood pressure and weight log (handout)')],
             tools=[('guides/lab-interpreter-guide', 'Lab Interpreter')],
             reviewed='December 18, 2026', reviewed_iso='2026-12-18',
             tag='Patient checklist · After a hospital stay', tag_color='teal', emoji='🏡',
             hero_title='Going Home<br><em>From the Hospital</em>',
             hero_sub='The days after discharge are when medicine mix-ups and missed tests happen. Leave with the right papers, the right list and the right dates.<br><em>Fill it in before you leave the ward.</em>',
             stats=[('1 in 5', 'patients had a problem after discharge in one study, mostly from medicines'),
                    ('Days', 'not months: when your first blood test is often due'),
                    ('1', 'up-to-date medicine list, shown to every doctor')])

    papers = f.chklist(['Discharge summary (diagnosis, what was done, final lab results)',
                        'My new medicine list, with what was started, stopped, changed or paused',
                        'Prescriptions for every new medicine, with the generic name',
                        'Lab request for my first blood test after discharge',
                        'Date and place of my follow-up visit',
                        'Clinical abstract and statement of account (keep for PhilHealth, Malasakit or insurance)',
                        'A number to call if something goes wrong at home',
                        'My last creatinine and potassium, written below'], cols2=False)
    last = ('<table class="nh-tbl"><tr><td class="lbl" style="width:52mm">Last creatinine before going home</td><td>%s</td><td class="lbl" style="width:22mm">Date</td><td style="width:30mm">%s</td></tr>'
            '<tr class="alt"><td class="lbl">My usual (baseline) creatinine</td><td>%s</td><td class="lbl">Date</td><td>%s</td></tr>'
            '<tr><td class="lbl">Last potassium</td><td>%s</td><td class="lbl">Weight</td><td>%s</td></tr></table>'
            % (f.i('cr'), f.i('crd'), f.i('cb'), f.i('cbd'), f.i('k'), f.i('wt')))
    s1 = sec(1, 'Before you leave the ward, <em>ask for these</em>',
             p('A hospital stay often changes your medicines and your kidney numbers. Before you go home, ask the nurse or doctor for each item below and tick it.')
             + papers + last, 'teal', divider=False)
    s1b = sec(2, 'Why the first weeks <em>are risky</em>',
             p('An illness and a hospital stay strain the body and the kidneys in several ways at once. Knowing them helps you see why the checklist matters.')
             + tbl(['What changed', 'Why it matters at home'], [
                 ['Your kidney numbers', 'Creatinine may still be coming down, or may not have recovered. Only a blood test shows which.'],
                 ['Your medicines', 'New ones, new doses and paused ones. Old bottles and old habits at home can undo the plan.'],
                 ['Your fluid balance', 'You may have lost weight from not eating, or kept extra water. Your fluid limit or dry weight may need a new number.'],
                 ['Your muscles', 'A few days in bed weakens the legs. Dizziness and falls are more likely.'],
                 ['Healing', 'Infections, wounds and line sites are still healing and need watching.'],
             ], ['40mm', None])
             + fig('risky', 'A person walking out of the hospital with a family member, with five small signposts along the path: kidney numbers, medicines, fluids, muscles and healing.',
                   '<b>Five things changed in the hospital.</b> The checklist covers each one.', w=120),
             'amber')
    page1 = s1 + fig('papers', 'A family at the nurses’ station on discharge day, holding a folder with the discharge summary, medicine list, prescriptions, lab request and follow-up date.',
                     '<b>Leave with the papers.</b> A folder now saves a wrong pill later.')

    rows = ''.join('<tr%s><td>%s</td><td class="c">%s</td><td class="c">%s</td><td class="c">%s</td><td class="c">%s</td><td>%s</td></tr>'
                   % (' class="alt"' if k % 2 else '', f.i('mn'), f.c('mnew'), f.c('mstop'), f.c('mchg'), f.c('mpau'), f.i('mw')) for k in range(9))
    medtbl = ('<table class="nh-tbl log"><tr><th style="width:50mm">Medicine (generic and brand) and dose</th><th class="c" style="width:13mm">New</th>'
              '<th class="c" style="width:16mm">Stopped</th><th class="c" style="width:18mm">Changed</th><th class="c" style="width:16mm">Paused</th>'
              '<th>Why, and when to restart</th></tr>' + rows + '</table>')
    s2 = sec(3, 'My medicines <em>changed in the hospital</em>',
             medtbl + two(box('amber', 'At home', ul([
                 'Put away the old bottles of anything <b>stopped</b>, so no one gives them by habit.',
                 'Check the strength on new boxes: the same medicine can come in different doses.',
                 'Update your <b>medicine list and wallet card</b> today and show it at every visit and pharmacy.'])),
                 box('blue', 'Why this matters', ul([
                     'In one study, about <b>1 in 5</b> people had a problem in the weeks after discharge, and two out of three of those problems came from medicines (Forster et al., 2003).',
                     'Many could have been prevented with a clear list and an early check.'])))
             + fig('bottles', 'At the kitchen table, a daughter sorting medicine bottles into two groups: the new list in one pile, and stopped medicines put away in a labeled bag.',
                   '<b>Put away what was stopped.</b> Old bottles are the most common mix-up.', w=110), 'blue')
    page2 = s1b + s2

    paused = ('<table class="nh-tbl"><tr><th style="width:56mm">Often paused during an illness</th><th>Ask your doctor</th></tr>'
              '<tr><td class="lbl">Blood pressure and kidney protectors (losartan, telmisartan, enalapril and similar)</td><td>When do I restart, and when is my blood test after restarting? It is often 1 to 2 weeks later, to check creatinine and potassium.</td></tr>'
              '<tr class="alt"><td class="lbl">Water pills (furosemide and similar)</td><td>Do I restart now, at a lower dose, or only if I swell? What weight should make me call?</td></tr>'
              '<tr><td class="lbl">SGLT2 inhibitors (dapagliflozin, empagliflozin)</td><td>When do I restart? Usually once I am eating and drinking normally again.</td></tr>'
              '<tr class="alt"><td class="lbl">Metformin and other diabetes medicines</td><td>Is it safe for my kidney function now? What dose? What sugar level should make me call?</td></tr>'
              '<tr><td class="lbl">Blood thinners</td><td>Was the dose changed for my kidneys? When is my next check?</td></tr>'
              '<tr class="alt"><td class="lbl">Pain relievers</td><td>Which one is safe for me? (Avoid NSAIDs such as mefenamic acid, ibuprofen and naproxen.)</td></tr></table>')
    s3 = sec(4, 'Paused medicines: <em>do not restart on your own</em>',
             paused + p('A paused medicine is not a stopped one. Many of these protect your heart and kidneys long term, so the plan to restart matters as much as the pause.', 'nh-small'), 'amber')
    labs = ('<table class="nh-tbl"><tr><th style="width:52mm">Test</th><th>Date due</th><th>Where</th><th>Result</th></tr>'
            + ''.join('<tr%s><td class="lbl">%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (' class="alt"' if k % 2 else '', lab, f.i('ld'), f.i('lw'), f.i('lr'))
                      for k, lab in enumerate(['Creatinine and eGFR', 'Potassium and sodium', 'Complete blood count (CBC)',
                                               'Urine albumin (UACR)', 'Blood sugar or HbA1c', 'Other: ' + f.i('lo', '30mm')]))
            + '</table>')
    s4 = sec(5, 'Blood tests <em>due soon</em>',
             labs + p('Your doctor sets the dates. After a kidney injury, a kidney check is usually advised within about 3 months even if you feel well, because some kidneys do not fully recover (KDIGO).', 'nh-small'), 'teal')
    page3 = s3 + s4

    visits = ('<table class="nh-tbl"><tr><th style="width:44mm">Follow-up with</th><th>Date and time</th><th>Where</th><th class="c" style="width:16mm">Done</th></tr>'
              + ''.join('<tr%s><td class="lbl">%s</td><td>%s</td><td>%s</td><td class="c">%s</td></tr>' % (' class="alt"' if k % 2 else '', lab, f.i('vd'), f.i('vw'), f.c('vx'))
                        for k, lab in enumerate(['My nephrologist', 'My main doctor', 'Another specialist: ' + f.i('vs', '20mm'), 'Wound, line or catheter check']))
              + '</table>')
    s5 = sec(6, 'My <em>follow-up visits</em>',
             visits + p('<b>Bring:</b> this checklist, your discharge summary, all your medicine boxes, your blood pressure and weight log, and your new lab results.', 'nh-small'), 'blue')
    home = two(box('green', 'Each day at home', ul([
                   '<b>Weigh yourself</b> every morning and check your blood pressure; write both down.',
                   'Notice how much urine you pass. Tell your doctor if it drops.',
                   'Drink and eat the way you were told. Some people need a <b>fluid limit</b>; others need to drink enough. Ask which you are: ' + f.i('fl', '34mm'),
                   'Walk a little more each day. Rest when tired.'])),
               box('teal', 'Protect your kidneys from a second hit', ul([
                   '<b>No NSAIDs</b> for pain or fever unless your doctor says yes; paracetamol is usually the safer choice.',
                   'Tell any doctor about your recent stay before <b>contrast dye</b>, a new antibiotic or surgery.',
                   'No herbal “cleanses” or new supplements for now.',
                   'With vomiting, diarrhea or fever, follow your <b>sick-day plan</b> and call.'])))
    s6 = sec(7, 'The first <em>two weeks at home</em>', home, 'green')
    page4 = s5 + fig('home', 'The first two weeks at home: morning weight, blood pressure, a calendar with the lab date circled, a short walk, and a medicine organizer.',
                     '<b>The first two weeks.</b> Small daily checks catch problems early.') + s6

    strength = two(box('green', 'Getting your strength back', ul([
                   'Eat the <b>protein</b> your plan allows (fish, chicken, egg) in small, frequent meals; appetite returns slowly.',
                   'Walk a little <b>more each day</b>: around the house, then outside. Sit up for meals instead of eating in bed.',
                   'Stand up slowly; hold a rail or a family member for the first days.',
                   'Sleep at regular times; short naps are fine.',
                   'Ask your doctor before going back to work or driving.'])),
                   box('teal', 'For the family', ul([
                   'Choose <b>one person</b> to attend the discharge teaching and keep the folder.',
                   'Take a photo of the medicine list and the follow-up dates.',
                   'Help with the first blood test and the first visit; these are the ones most often missed.',
                   'Watch for the warning signs below, especially at night.'])))
    s8 = sec(8, 'Back <em>to strength</em>', strength
             + fig('recovery', 'A man recovering at home: walking along the house with his grandchild, a small plate of fish and rice, a chair to rest on.',
                   '<b>A little more each day.</b>', w=110), 'green')
    hd = ul(['Call your <b>dialysis unit</b> before your next session: tell them you were admitted, and bring the discharge summary.',
             'Your <b>dry weight</b> may need a new number. Many people lose muscle and fat in the hospital, so the old target can leave too much water in the body.',
             'Ask which hospital treatments continue at the unit: <b>antibiotics, iron, EPO</b> or a change in the blood thinner used during dialysis.',
             'Have your <b>access</b> checked if a catheter was placed or your fistula was not used during the stay.',
             '<b>Do not skip</b> the first session after discharge, even if you feel weak.',
             'On peritoneal dialysis: ask whether your bag strengths or exchange times changed, and check your exit site daily.'])
    s9 = sec(9, 'If you are <em>on dialysis</em>', hd
             + fig('back-to-unit', 'A patient arriving back at the dialysis unit with a family member, handing the discharge summary to the nurse at the weighing scale.',
                   '<b>Bring the summary back to your unit.</b> Your dry weight and medicines may have changed.', w=110), 'blue')
    warn = two(box('red', 'Call 911 or go to the emergency room now', ul([
                   'Severe or worsening breathlessness, or you cannot lie flat.',
                   'Chest pain or pressure; fainting.',
                   'New confusion, severe drowsiness, or new weakness of the face, arm or leg.',
                   'Vomiting blood, black stools, or heavy bleeding (especially on a blood thinner).',
                   'A seizure.'])),
               box('amber', 'Call your doctor the same day', ul([
                   'Passing much less urine, or none.',
                   'Weight up by ' + f.i('wu', '12mm') + ' kg or more, or new swelling.',
                   'Vomiting or diarrhea so you cannot keep fluids or medicines down.',
                   'Fever of 38 °C or higher, or a red, painful wound or line site.',
                   'Dizziness on standing, or blood pressure below ' + f.i('bpl', '14mm') + ' or above ' + f.i('bph', '14mm') + '.',
                   'Blood sugar below 70 or above ' + f.i('bs', '12mm') + ' mg/dL (if you have diabetes).'])))
    s7 = sec(10, 'Warning signs <em>after discharge</em>',
             warn + p('No website or chat is watched in real time: never wait for an online reply in an emergency.', 'nh-small'), 'red')
    money = ul(['The hospital files your <b>PhilHealth</b> claim; keep copies of the statement of account, the discharge summary and the clinical abstract in one folder.',
                'Ask the hospital’s social service or <b>Malasakit Center</b> desk about help with the balance and with medicines.',
                'Senior citizens and persons with disability: show your ID at the pharmacy for the 20% discount and VAT exemption.'])
    s8b = sec(11, 'Papers <em>and costs</em>', money, 'teal')
    page4b = s8 + s9
    page5 = s7 + s8b

    call = ('<table class="nh-tbl"><tr><th style="width:62mm">Whom to call</th><th>Name and number</th></tr>'
            + ''.join('<tr%s><td class="lbl">%s</td><td>%s</td></tr>' % (' class="alt"' if k % 2 else '', lab, f.i('wc'))
                      for k, lab in enumerate(['Ward or hospital number', 'My nephrologist', 'My main doctor', 'Clinic nurse or Viber line',
                                               'Pharmacy', 'Nearest emergency room', 'Family member who keeps my papers']))
            + '</table>')
    s9 = sec(12, 'Whom <em>to call</em>', call, 'blue', divider=False)
    qs = f.chklist(['Why was I admitted, and what was my final diagnosis?', 'Did my kidneys get worse during this stay? Have they recovered?',
                    'Which of my medicines were stopped or paused, and when do I restart them?', 'When and where is my first blood test?',
                    'Do I have a fluid limit now?', 'Which signs mean I should come back?', 'When should my kidney function be checked again?'])
    s10 = sec(13, 'Questions to ask <em>before you go</em>', qs, 'teal')
    s11 = sec(14, 'Remember', lang4('Leave with your papers, your new medicine list and your lab date. Do not restart a paused medicine on your own.',
                                    'Umuwi nang dala ang mga papel, ang bagong listahan ng gamot at ang petsa ng lab. Huwag ituloy ang naka-pause na gamot nang kusa.',
                                    'Pauli nga dala ang mga papeles, ang bag-ong lista sa tambal ug ang petsa sa lab. Ayaw ipadayon ang gi-pause nga tambal nga ikaw ra.',
                                    'Mulawi ka a dala mu reng papeles, ing bayung listahan da reng gamut ampo ing petsa ning lab. E mu ituloy ing pinause a gamut nang sarili mu.'),
                'blue')
    page6 = s9 + s10 + s11
    pages = [('Before You Leave', page1), ('My Medicines Changed', page2), ('Paused Medicines and Blood Tests', page3),
             ('Follow-Up and the First Two Weeks', page4), ('Back to Strength; On Dialysis', page4b), ('Warning Signs and Papers', page5), ('Whom to Call', page6)]
    return m, pages, [refs_b.RB['DC_FORSTER03'], refs_b.RB['DC_KDIGOAKI12'], refs_b.RB['KDIGO_AKI26']]


CT.C[SLUG] = dict(
    example=('A worked example: Mang Ben, 69',
             '<p>Ben, a retired jeepney driver from Pampanga with diabetes and CKD stage 3, spent five days in the hospital for pneumonia. His creatinine rose during the stay. Names and details are invented.</p>'
             '<ul><li><b>Discharge day:</b> his daughter asked for the papers on this checklist. The list showed losartan and metformin <b>paused</b>, furosemide <b>stopped</b>, and an antibiotic <b>new</b> for five more days at a kidney dose.</li>'
             '<li><b>Day 3 at home:</b> his old furosemide bottle was still on the table. She put it away before anyone gave it to him by habit.</li>'
             '<li><b>Day 7:</b> blood tests showed his creatinine coming down. His doctor restarted losartan at a lower dose and asked for potassium and creatinine one week later.</li>'
             '<li><b>Week 6:</b> creatinine was back near his usual number. A kidney check with urine albumin was set for three months after the stay.</li></ul>'),
    faq=[('My doctor in the hospital and my regular doctor gave different advice. What do I follow?', 'Bring the discharge summary to your regular doctor or nephrologist and ask them to reconcile the list. Until then, follow the discharge list and call if you are unsure.'),
         ('I feel fine. Do I still need the blood test?', 'Yes. Kidney numbers and potassium can be off without symptoms, especially after restarting a medicine.'),
         ('Can I buy my old medicines from the pharmacy again?', 'Only those still on your new list, at the dose on the list.'),
         ('Who keeps my papers?', 'Choose one family member and one folder. Bring the folder to every visit.')],
    clin=[('Guideline positions', [
            'KDIGO 2012 AKI: evaluate patients 3 months after AKI for resolution, new onset or worsening of CKD; the 2026 public-review draft frames this window as acute kidney disease (up to 3 months).',
            'KDIGO 2026 draft: resume renin-angiotensin system blockers when indicated and recheck creatinine and potassium about 1 to 2 weeks after restarting; SGLT2 inhibitors once eating and volume stable.',
            'Forster et al., 2003: 19% of medical patients had an adverse event after discharge, two-thirds adverse drug events; many preventable or ameliorable.']),
          ('Practical points (Philippines)', [
            'Write explicit start/stop/change/pause entries with restart criteria; patients often keep old bottles at home.',
            'Hand over the clinical abstract and statement of account for PhilHealth, Malasakit or HMO follow-up; set the first lab date before discharge.'])],
    links=[('guides/aki-does-not-end-at-discharge', 'AKI does not end at discharge'), ('downloads/aki-akd-90-day-recovery-planner', 'AKI/AKD 90-day planner'),
           ('downloads/rcm-medication-list-wallet-card', 'Medication list and wallet card'), ('guides/lab-interpreter-guide', 'Lab Interpreter')],
    qr=('guides/aki-does-not-end-at-discharge', 'Read the AKI Does Not End at Discharge guide'),
    refs=[])
