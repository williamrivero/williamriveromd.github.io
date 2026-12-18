"""Living With a Kidney Transplant: My First 100 Days (December 16, 2026; fifth of Dr. Rivero's seven new handouts).

One builder for build_tx100_handout.py, plus its clinical-usefulness content (content.C) and references (refs_b.RB).
Unpublished (data/handouts.json published:false) until Dr. Rivero signs off.

Scope: the first 100 days after a kidney transplant, week by week, for recipients and families: the visit and blood-test
schedule, taking anti-rejection medicines on time, a daily self-check and a 14-day log, warning signs of rejection and
infection, the infection window and food safety, the wound and getting back to normal life, and feelings. The full
medicine list, PhilHealth Z Benefit amounts and transplant hospitals are in rcm-kidney-transplant-philippines and the
kidney-transplant guide; this handout links them instead of repeating them.

Facts and where they were checked (PubMed, December 16, 2026):
- KDIGO 2009 transplant recipient guideline (Am J Transplant 9 Suppl 3), Rec 8.1.1 (2C): creatinine daily for 7 days or
  until discharge, 2-3 times a week in weeks 2-4, weekly in months 2-3, every 2 weeks in months 4-6, monthly in months 7-12.
  No live vaccines after transplant; pregnancy planning (in rcm-kidney-transplant-philippines).
- Fishman, NEJM 2007;357:2601-14: infection timeline: first month mostly surgical/hospital infections; months 1-6
  opportunistic infections (CMV, Pneumocystis) when immunosuppression is strongest, reduced by prophylaxis.
- Butler et al., Transplantation 2004;77:769-76 (systematic review): median 22% of recipients nonadherent; odds of graft
  failure about 7 times higher with nonadherence; 36% of graft losses followed nonadherence.
- Egashira et al., 2003: pomelo raised tacrolimus (already cited in the Philippines transplant handout).
- Lifting limits, driving and return-to-work timing vary by center and surgery: worded as "most centers" / "ask".
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import Form, sec, box, ul, p, two, steps, lang4, exists  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'clinical_b'))
import content as CT  # noqa: E402
import refs_b  # noqa: E402
from refs import doi  # noqa: E402

SLUG = 'rcm-kidney-transplant-first-100-days'
ROOT = Path(__file__).resolve().parents[3]

R = {
 'TX_KDIGO09': 'Kidney Disease: Improving Global Outcomes (KDIGO) Transplant Work Group. (2009). KDIGO clinical practice guideline for the care of kidney transplant recipients. <em>American Journal of Transplantation</em>, <em>9</em>(Suppl 3), S1–S155. ' + doi('10.1111/j.1600-6143.2009.02834.x'),
 'TX_FISHMAN07': 'Fishman, J. A. (2007). Infection in solid-organ transplant recipients. <em>The New England Journal of Medicine</em>, <em>357</em>(25), 2601–2614. ' + doi('10.1056/NEJMra064928'),
 'TX_BUTLER04': 'Butler, J. A., Roderick, P., Mullee, M., Mason, J. C., &amp; Peveler, R. C. (2004). Frequency and impact of nonadherence to immunosuppressants after renal transplantation: A systematic review. <em>Transplantation</em>, <em>77</em>(5), 769–776. ' + doi('10.1097/01.tp.0000110408.83054.88'),
 'TX_EGASHIRA03': 'Egashira, K., Fukuda, E., Onga, T., Yogi, Y., Matsuya, F., Koyabu, N., Ohtani, H., &amp; Sawada, Y. (2003). Pomelo-induced increase in the blood level of tacrolimus in a renal transplant patient. <em>Transplantation</em>, <em>75</em>(7), 1057. ' + doi('10.1097/01.TP.0000058545.35041.BE'),
}
refs_b.RB.update(R)


def fig(name, alt, cap):
    if not (ROOT / 'images' / 'handouts' / 'print' / ('%s-%s.jpg' % (SLUG, name))).is_file():
        return ''
    return ('<figure class="nh-figblk" style="margin:1.5mm 0 2mm"><img src="../images/handouts/print/%s-%s.jpg" alt="%s" '
            'style="display:block;width:164mm;height:auto;margin:0 auto;border-radius:2mm">'
            '<figcaption class="nh-small" style="margin:1mm 2mm 0">%s</figcaption></figure>' % (SLUG, name, alt, cap))


def tbl(head, rows, widths=None):
    w = widths or [None] * len(head)
    th = ''.join('<th%s>%s</th>' % (' style="width:%s"' % x if x else '', h) for h, x in zip(head, w))
    body = ''.join('<tr%s>%s</tr>' % (' class="alt"' if k % 2 else '',
                                      ''.join(('<td class="lbl">%s</td>' if j == 0 else '<td>%s</td>') % c for j, c in enumerate(r)))
                   for k, r in enumerate(rows))
    return '<table class="nh-tbl">%s%s</table>' % ('<tr>%s</tr>' % th, body)


def log14(f):
    cols = ['Day', 'Weight (kg)', 'BP', 'Temp (°C)', 'Urine out', 'Fluid in', 'Meds on time']
    th = ''.join('<th>%s</th>' % c for c in cols)
    rows = ''.join('<tr%s><td class="lbl">%d</td>%s</tr>' % (' class="alt"' if d % 2 == 0 else '', d,
                   ''.join('<td>%s</td>' % f.i('l%d%d' % (d, j), '100%') for j in range(6))) for d in range(1, 15))
    return '<table class="nh-tbl" style="font-size:8pt">%s%s</table>' % ('<tr>%s</tr>' % th, rows)


def builder():
    f = Form('tx')
    m = dict(slug=SLUG,
             title='Living With a Kidney Transplant: My First 100 Days',
             doc_title='My First 100 Days With a Kidney Transplant',
             subject='A week-by-week guide for Filipino kidney transplant recipients and families: the blood-test and clinic schedule, taking anti-rejection medicines on time, a daily self-check and 14-day log, warning signs of rejection and infection, food safety, the wound, getting back to work and normal life, and feelings.',
             keywords='kidney transplant, first 100 days, after kidney transplant, tacrolimus, mycophenolate, prednisone, rejection, infection, CMV, co-trimoxazole, creatinine, clinic visits, food safety, kinilaw, pomelo, Philippines',
             guide='guides/kidney-transplant',
             more_guides=[('downloads/rcm-kidney-transplant-philippines', 'Kidney Transplant in the Philippines (handout)'),
                          ('downloads/rcm-medication-list-wallet-card', 'Medication wallet card (handout)'),
                          ('downloads/rcm-my-kidney-care-plan', 'My Kidney Care Plan (handout)'),
                          ('guides/vaccines-ckd', 'Vaccines in kidney disease'),
                          ('guides/transplant-allograft-failure', 'When a transplant starts to fail'),
                          ('guides/ckd-mental-health-sleep', 'Mental health and sleep in kidney disease')],
             tools=[('guides/calc-transplant-prom', 'Transplant check-in questionnaire'),
                    ('guides/lab-interpreter-guide', 'Lab Interpreter')],
             reviewed='December 16, 2026', reviewed_iso='2026-12-16',
             tag='Patient guide · Kidney transplant', tag_color='teal', emoji='🌱',
             hero_title='Living With a Kidney Transplant:<br><em>My First 100 Days</em>',
             hero_sub='The busiest, most important months for your new kidney, week by week.<br><em>Keep this handout with your medicines and bring it to every visit.</em>',
             stats=[('Every day', 'anti-rejection medicines, at the same times, for as long as the kidney works'),
                    ('2–3 a week', 'blood tests in weeks 2 to 4, then fewer as the kidney settles (KDIGO)'),
                    ('7 times', 'higher odds of losing the kidney when medicines are missed (Butler et al., 2004)')])
    m['more_guides'] = [x for x in m['more_guides'] if exists(x[0])]
    m['tools'] = [x for x in m['tools'] if exists(x[0])]

    s1 = sec(1, 'Your first 100 days <em>at a glance</em>',
             p('The first three months are when your body is most likely to try to <b>reject</b> the kidney, when your medicine doses change most often, '
               'and when infections are most likely. That is why the visits are so frequent. It gets easier every month.')
             + tbl(['When', 'What usually happens', 'Blood tests (KDIGO 2009)'], [
                 ['Week 1', 'In the hospital. The kidney starts working, sometimes slowly. Drains and the urine catheter come out. You learn your medicines.', 'Every day'],
                 ['Weeks 2–4', 'Home, close to the transplant center. Frequent clinic visits; doses change often. A small inner tube (stent) between the kidney and bladder may be removed.', '2 to 3 times a week'],
                 ['Months 2–3', 'Energy returns. Walking every day. Infection-prevention medicines continue.', 'Every week'],
                 ['Day 100 and on', 'Fewer visits and steadier doses. Many people return to light work, as their team advises.', 'Every 2 weeks, then monthly'],
             ], ['24mm', None, '38mm'])
             + p('Your center may follow a slightly different schedule. Keep every appointment, even when you feel well: rejection often causes <b>no symptoms</b> at first and shows only as a rise in creatinine.', 'nh-small'),
             divider=False)
    s2 = sec(2, 'Medicines: <em>on time, every time</em>',
             two(box('teal', 'The rules that protect your kidney', ul([
                     'Take anti-rejection medicines at the <b>same times every day</b>, usually 12 hours apart (for example 7 AM and 7 PM). Use two phone alarms.',
                     'On blood-test days, have the blood taken <b>before</b> the morning tacrolimus dose, then take it.',
                     '<b>Never stop, skip or change a dose</b> on your own, even if you feel well or the medicine is expensive. Call your team first.',
                     'If you vomit within an hour of a dose or miss one, <b>call your team</b> for what to do; do not double up on your own.',
                     'Keep a <b>2-week supply</b> on hand. Do not wait until the last tablet to refill.'])),
                 box('amber', 'Things that change your medicine levels', ul([
                     '<b>Pomelo (suha) and grapefruit</b>, including juice: avoid them (Egashira et al., 2003).',
                     'New antibiotics, antifungals, seizure or TB medicines: ask your transplant team before starting any.',
                     '<b>Herbal products</b> and supplements: ask first. Many change tacrolimus levels.',
                     'A <b>different brand</b> of tacrolimus: never switch without your team.',
                     'Pain: <b>paracetamol</b> is usually safe; avoid ibuprofen, mefenamic acid and other NSAIDs.']))),
             'blue')
    s3 = sec(3, 'My daily <em>self-check</em>',
             p('Every morning, after passing urine and before breakfast, check and write down the following. A change from your usual is often the <b>first sign</b> of a problem.')
             + ul(['<b>Weight</b>, on the same scale, in light clothes', '<b>Blood pressure</b> and pulse, sitting, after 5 minutes of rest',
                   '<b>Temperature</b>, and again if you feel unwell', '<b>Urine</b>: how much you passed in 24 hours, if your team asks you to measure it',
                   '<b>Fluid</b>: how much you drank, against the target your team gave you', '<b>Medicines</b>: all doses taken on time'], cols2=True)
             + log14(f)
             + p('Bring this log to every visit. Make more copies for the following weeks.', 'nh-small'),
             'teal')
    s4 = sec(4, 'Warning signs: <em>rejection and infection</em>',
             two(box('amber', 'Call your transplant team today', ul([
                     'Fever of <b>38 °C or higher</b>, or chills',
                     '<b>Less urine</b> than usual, new swelling, or weight up by more than 1 kg in a day',
                     '<b>Pain or tenderness</b> over the new kidney',
                     'Blood pressure much higher than your usual',
                     'Vomiting or diarrhea, so you cannot keep your medicines down',
                     'Burning or cloudy urine, a new cough, mouth sores or a rash'])),
                 box('red', 'Go to the emergency room now', ul([
                     'Trouble breathing or chest pain',
                     'Fainting, confusion or a seizure',
                     'Very little or no urine with swelling and breathlessness',
                     'The wound opens, or bleeds and does not stop with pressure',
                     'Tell the emergency staff: <b>“I have a kidney transplant.”</b> Bring your medicine list.']))),
             'red')
    s5 = sec(5, 'The infection window and <em>food safety</em>',
             p('Anti-rejection medicines are strongest in the first months, so germs that rarely trouble other people can cause serious illness, '
               'such as cytomegalovirus (CMV) and Pneumocystis pneumonia (Fishman, 2007). That is why you take <b>infection-prevention medicines</b> '
               '(often co-trimoxazole and an antiviral) for the first months, usually 3 to 6, as your team prescribes.')
             + two(box('teal', 'Every day', ul([
                       'Wash hands with soap before eating, after the toilet and after coming home.',
                       'Wear a <b>mask</b> in crowds, hospitals and public transport in the first months.',
                       'Stay away from anyone with fever, cough, chickenpox or diarrhea.',
                       'Let someone else clean the <b>litter box, bird cage and chicken coop</b>; no gardening without gloves.',
                       'Brush teeth twice a day; see a dentist only after asking your team.'])),
                   box('green', 'Food and water', ul([
                       '<b>No raw or half-cooked</b> fish, meat, shellfish or eggs: no kinilaw, sashimi, oysters, half-cooked balut or soft-boiled eggs.',
                       'Cook meat until no pink remains; reheat leftovers until steaming hot.',
                       'Drink <b>boiled or safe bottled water</b>; skip street ice and unpasteurized milk.',
                       'Wash fruits and vegetables in safe water; peel when you can.',
                       'Fiesta food that sat out for hours: skip it.']))),
             'green')
    s6 = sec(6, 'The wound and <em>getting back to life</em>',
             tbl(['Activity', 'What most centers advise'], [
                 ['Walking', 'Start in the hospital and walk a little more every day.'],
                 ['Lifting', 'Nothing heavy (a full balde, a sack of rice, a child) for about <b>6 to 8 weeks</b>, so the wound heals without a hernia. Ask your surgeon.'],
                 ['Bathing', 'Showers are fine once the team allows; keep the wound clean and dry. No swimming or soaking until it is fully healed.'],
                 ['Driving and riding', 'No driving while on strong pain medicine or until you can move quickly without pain. Wear the seatbelt away from the new kidney.'],
                 ['Work and school', 'Desk work or school often after about 2 to 3 months; heavy or dusty work later. Your team decides.'],
                 ['Sex', 'Usually once the wound has healed and you feel ready. Use contraception: pregnancy needs planning with your team.'],
                 ['Travel', 'Stay near your transplant center for the first months. Carry medicines in your hand luggage.'],
             ], ['32mm', None]),
             'blue')
    s7 = sec(7, 'Feelings in <em>the first months</em>',
             two(box('teal', 'What is common', ul([
                     'Relief and joy, and also <b>worry</b> about every blood result.',
                     'Mood swings, poor sleep and a big appetite from <b>prednisone</b>; these usually ease as the dose comes down.',
                     'Feeling you owe your donor; a donor may also feel low after the surgery. Talk about it.'])),
                 box('amber', 'Ask for help if', ul([
                     'You feel hopeless or sad most days for 2 weeks or more.',
                     'You are tempted to skip medicines because of cost or side effects.',
                     'You have thoughts of harming yourself: tell your team today, or call the National Center for Mental Health crisis line <b>1553</b>.']))),
             'teal')
    s8 = sec(8, 'My transplant <em>contacts and targets</em>',
             '<div class="nh-lines">' + f.line('Transplant coordinator (24-hour phone)') + f.line('Transplant hospital and clinic') + f.line('Transplant date and donor')
             + f.line('My usual creatinine') + f.line('My tacrolimus target range') + f.line('My daily fluid target') + f.line('Next blood test and visit') + '</div>',
             'teal')
    s9 = sec(9, 'My plan <em>in four languages</em>',
             lang4('I take my transplant medicines at the same times every day. I keep every blood test and visit. I call my team the same day for fever, less urine or pain over the new kidney.',
                   'Iniinom ko ang gamot sa transplant sa parehong oras araw-araw. Hindi ako lumiliban sa blood test at check-up. Tumatawag ako sa aking team sa araw ding iyon kung may lagnat, kumonti ang ihi, o masakit sa bagong kidney.',
                   'Moinom ko sa akong tambal sa transplant sa parehas nga oras adlaw-adlaw. Dili ko molaktaw sa blood test ug check-up. Motawag ko sa akong team sa mao ra nga adlaw kung naay hilanat, mikunhod ang ihi, o sakit sa bag-ong kidney.',
                   'Inumen ku ing gamot ku king transplant king pareu oras aldo-aldo. Ali ku malyari mag-absent king blood test ampong check-up. Tawagan ku ing team ku king aldo mismu nung atin kung lagnat, kakaunti ing ati, o masakit ing bayung kidney.'),
             'teal')
    s10 = sec(10, 'Questions to ask <em>before you go home</em>',
              f.chklist(['What is my clinic and blood-test schedule for the next month?', 'What are my medicine times, and what do I do if I miss or vomit a dose?',
                         'How much should I drink each day, and should I measure my urine?', 'Which infection-prevention medicines do I take, and until when?',
                         'When can I lift, drive, go back to work and have sex?', 'Who do I call at night or on a weekend?']),
              'blue')
    page1 = fig('overview', 'The first 100 days after a kidney transplant: hospital week, frequent visits in weeks 2 to 4, steady months 2 and 3, fewer visits after day 100.',
                '<b>Your first 100 days at a glance.</b>') + s1 + s2
    page2 = s3
    page3 = s4 + fig('food', 'Food safety after a transplant: no kinilaw, raw oysters or soft eggs; well-cooked food, boiled water and washed fruit are safe.',
                     '<b>Safe food in the infection window.</b>') + s5
    page4 = s6 + s7 + s8
    page5 = s9 + s10
    pages = [('The First 100 Days and My Medicines', page1), ('My Daily Self-Check', page2), ('Warning Signs and Infections', page3),
             ('Getting Back to Life', page4), ('My Plan and Questions', page5)]
    return m, pages, [refs_b.RB[k] for k in ('TX_KDIGO09', 'TX_FISHMAN07', 'TX_BUTLER04', 'TX_EGASHIRA03')]


CT.C[SLUG] = dict(
    example=('A composite story: Sir Joel, 34',
             '<p><i>A composite of several patients, with details changed; not a real person.</i> Sir Joel is a public school teacher from Batangas. '
             'His older sister gave him a kidney after three years of hemodialysis.</p>'
             '<ul><li>In the hospital his creatinine fell from 9 to 1.4 mg/dL in a week. He went home on day 8 to a boarding house near the transplant center.</li>'
             '<li>In week 3 his creatinine rose to 1.9 with no symptoms. His tacrolimus level was low: he had been taking the evening dose at 11 PM after grading papers. '
             'With phone alarms at 7 and 7, the level and his creatinine came back to target.</li>'
             '<li>In month 2 a neighbor brought kinilaw to celebrate. His sister reminded him of the infection window; he had the grilled fish instead.</li>'
             '<li>At day 100 he was walking 30 minutes a day and went back to teaching part-time after his team agreed.</li></ul>'),
    faq=[('Will I take these medicines forever?', 'Yes, for as long as the kidney works. Doses usually come down after the first months, but stopping them can lead to rejection at any time.'),
         ('Why is my creatinine checked so often?', 'A rise is often the first and only early sign of rejection or a medicine problem, and catching it early gives the best chance of fixing it.'),
         ('Can I eat Filipino food?', 'Yes. Cook it well, use less salt, avoid pomelo and grapefruit, and skip raw dishes like kinilaw in the first months. Your team will tell you about any special diet.'),
         ('What if the kidney is slow to start?', 'Some kidneys, more often from deceased donors, need days or weeks to work fully. You may need dialysis for a short time; it does not mean the transplant failed.'),
         ('When can I get vaccinated?', 'Your team will tell you. Inactivated vaccines such as flu are usually given once your doses are steady; live vaccines are not given after transplant.')],
    clin=[('Evidence', [
            'KDIGO 2009 Rec 8.1.1 (2C): creatinine daily for 7 days or until discharge, 2–3 times weekly weeks 2–4, weekly months 2–3, every 2 weeks months 4–6, monthly months 7–12, every 2–3 months thereafter.',
            'Infection timeline (Fishman, 2007): month 1 mostly nosocomial and surgical; months 1–6 opportunistic (CMV, Pneumocystis, reactivated latent infection) when net immunosuppression is highest; prophylaxis shifts the window.',
            'Nonadherence (Butler et al., 2004; systematic review): median 22% nonadherent; odds of graft failure about sevenfold higher; 36% of graft losses preceded by nonadherence.',
            'Pomelo raised tacrolimus in a recipient (Egashira et al., 2003; case report): CYP3A4 inhibition, as with grapefruit.']),
          ('Practical points (Philippines)', [
            'Write the tacrolimus target range, fluid target and coordinator number into section 8 before discharge.',
            'Review cost barriers at every visit; PhilHealth post-transplant Z Benefit covers medicines and drug levels (details in the Philippines transplant handout).',
            'Screen for low mood and steroid-related insomnia in the first months.'])],
    links=[('guides/kidney-transplant', 'Kidney transplant'), ('downloads/rcm-kidney-transplant-philippines', 'Kidney Transplant in the Philippines')],
    qr=('guides/kidney-transplant', 'Read the Kidney Transplant guide'),
    refs=[])
