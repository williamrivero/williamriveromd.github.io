"""When Dialysis Is Not My Choice: Conservative Kidney Care (December 17, 2026; eleven new handouts, pair 4).

One builder for build_ckm_handout.py, plus its clinical-usefulness content (content.C) and references (refs_b.RB).
Unpublished (data/handouts.json published:false) until Dr. Rivero signs off.

Scope: patients with kidney failure (CKD G5) and families considering or choosing conservative kidney management (CKM):
what it is (active care without dialysis), who it may suit, what care continues, symptom care, planning ahead
(advance care plan, surrogate, place of care), the last weeks, the family's role, changing your mind, worksheet.
Links Choosing Kidney Treatment, Living Well With Kidney Symptoms, My Kidney Care Plan and the ACP guide.
Facts checked (PubMed, December 17, 2026):
- Davison et al., 2015 (KDIGO Controversies Conference on Supportive Care in CKD), Kidney Int 88:447-459,
  doi 10.1038/ki.2015.110: high symptom burden; conservative and palliative care quality is suboptimal; roadmap.
- Verberne et al., 2018, BMC Nephrol 19:205, doi 10.1186/s12882-018-1004-4: 366 patients >= 70 y in the
  Netherlands; dialysis survival benefit diminished or lost at >= 80 y or with severe comorbidity; quality-of-life
  scores similar; hospital-free days 352.7 vs 282.7 per year (CKM vs dialysis pathway).
- KDIGO 2024 CKD guideline: conservative management is one of the kidney failure options to discuss.
Dec 18 2026 expansion (thin-handout audit, set 3): why symptoms happen (physiology table), the two paths side by side,
eating for comfort, faith and meaning, 4 new figure slots. No new numbers; dialysis schedule stated as about three
sessions a week of about four hours (standard in-center hemodialysis).
NOT used: the ACP guide's "83% vs 69%" figure (source unchecked). No named local hospices (none verified).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import Form, sec, box, ul, p, two, steps, lang4, exists  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'clinical_b'))
import content as CT  # noqa: E402
import refs_b  # noqa: E402
from refs import doi  # noqa: E402

SLUG = 'rcm-conservative-kidney-care'
ROOT = Path(__file__).resolve().parents[3]

R = {
 'CKM_DAVISON15': 'Davison, S. N., Levin, A., Moss, A. H., Jha, V., Brown, E. A., Brennan, F., Murtagh, F. E. M., Naicker, S., Germain, M. J., O’Donoghue, D. J., Morton, R. L., Obrador, G. T., &amp; Kidney Disease: Improving Global Outcomes. (2015). Executive summary of the KDIGO Controversies Conference on Supportive Care in Chronic Kidney Disease: Developing a roadmap to improving quality care. <em>Kidney International</em>, <em>88</em>(3), 447–459. ' + doi('10.1038/ki.2015.110'),
 'CKM_VERBERNE18': 'Verberne, W. R., Dijkers, J., Kelder, J. C., Geers, A. B. M., Jellema, W. T., Vincent, H. H., van Delden, J. J. M., &amp; Bos, W. J. W. (2018). Value-based evaluation of dialysis versus conservative care in older patients with advanced chronic kidney disease: A cohort study. <em>BMC Nephrology</em>, <em>19</em>(1), 205. ' + doi('10.1186/s12882-018-1004-4'),
}
refs_b.RB.update(R)


def fig(name, alt, cap, w=164):
    if not (ROOT / 'images' / 'handouts' / 'print' / ('%s-%s.jpg' % (SLUG, name))).is_file():
        return ''
    return ('<figure class="nh-figblk" style="margin:1.5mm 0 2mm"><img src="../images/handouts/print/%s-%s.jpg" alt="%s" '
            'style="display:block;width:%dmm;height:auto;margin:0 auto;border-radius:2mm">'
            '<figcaption class="nh-small" style="margin:1mm 2mm 0">%s</figcaption></figure>' % (SLUG, name, alt, w, cap))


def tbl(head, rows, widths=None, small=False):
    w = widths or [None] * len(head)
    th = ''.join('<th%s>%s</th>' % (' style="width:%s"' % x if x else '', h) for h, x in zip(head, w))
    body = ''.join('<tr%s>%s</tr>' % (' class="alt"' if k % 2 else '',
                                      ''.join(('<td class="lbl">%s</td>' if j == 0 else '<td>%s</td>') % c for j, c in enumerate(r)))
                   for k, r in enumerate(rows))
    st = ' style="font-size:8.5pt"' if small else ''
    return '<table class="nh-tbl"%s>%s%s</table>' % (st, '<tr>%s</tr>' % th, body)


def builder():
    f = Form('ckm')
    m = dict(slug=SLUG,
             title='When Dialysis Is Not My Choice: Conservative Kidney Care',
             doc_title='Conservative Kidney Care',
             subject='A plain-language booklet for Filipino patients with kidney failure and their families about conservative kidney management, care without dialysis: what it is and is not, who it may suit, what the evidence shows for older people with many illnesses, the medicines and checkups that continue, caring for symptoms, planning ahead and choosing who decides, the last weeks, the family’s role, changing your mind, and a worksheet of what matters most.',
             keywords='conservative kidney management, CKM, no dialysis, kidney failure elderly, supportive care, palliative care kidney, advance care planning, Philippines, family caregiver',
             guide='guides/advance-care-planning-dialysis',
             more_guides=[('downloads/rcm-choosing-kidney-treatment', 'Choosing Kidney Treatment (handout)'),
                          ('downloads/rcm-living-well-kidney-symptoms', 'Living Well With Kidney Symptoms (handout)'),
                          ('downloads/rcm-my-kidney-care-plan', 'My Kidney Care Plan (fillable)'),
                          ('downloads/rcm-caring-for-someone-with-kidney-disease', 'Caring for Someone With Kidney Disease (handout)'),
                          ('downloads/rcm-financial-help-kidney-care', 'Financial help for kidney care (handout)')],
             tools=[],
             reviewed='December 18, 2026', reviewed_iso='2026-12-18',
             tag='Patient guide · Treatment choices', tag_color='blue', emoji='🕯️',
             hero_title='When Dialysis Is Not My Choice:<br><em>Conservative Kidney Care</em>',
             hero_sub='Choosing not to start dialysis is not giving up and not being abandoned. It is a different kind of care, with your doctors, your family and a plan.<br><em>You can change your mind at any time.</em>',
             stats=[('Active care', 'medicines, checkups and symptom care continue without dialysis'),
                    ('≥ 80 years', 'or many serious illnesses: the survival gain from dialysis may shrink or disappear'),
                    ('70 more days', 'a year at home, not in hospital, in one study of older people on conservative care')])
    m['more_guides'] = [x for x in m['more_guides'] if exists(x[0])]
    m['tools'] = [x for x in m['tools'] if exists(x[0])]

    s1 = sec(1, 'What conservative kidney care is',
             fig('overview', 'Conservative kidney care: protect the kidneys that remain, treat symptoms, support the family, and plan ahead, with the doctor, nurse and family around the patient at home.',
                 '<b>Care without dialysis is still care.</b> The team stays with you.')
             + two(box('teal', 'It is', ul([
                       'Planned, <b>active</b> care for kidney failure <b>without dialysis</b>.',
                       'Protecting the kidney function you still have, for as long as possible.',
                       'Treating symptoms such as tiredness, itch, breathlessness and poor appetite.',
                       'Planning ahead, so your wishes guide your care.'])),
                   box('amber', 'It is not', ul([
                       '“Doing nothing” or being sent home without a doctor.',
                       'A choice made for you by others. It is yours, made with your family and team.',
                       'Final: you can ask for dialysis later if you change your mind and it can still help.',
                       'Only for the last days of life; many people live months to years with it.']))),
             divider=False)
    s1b = sec(2, 'Why kidney failure <em>causes symptoms</em>',
             p('Healthy kidneys clean the blood all day and keep its salt, water and acid in balance. When they work at about a tenth of normal or less, '
               'several things build up at once. Knowing <b>why</b> a symptom happens helps you and your family see that most of them can be eased.')
             + tbl(['What builds up or runs low', 'What you may feel', 'What helps'], [
                 ['Waste products such as urea', 'Poor appetite, a metallic taste, nausea, itch, poor sleep', 'Small meals, anti-nausea and anti-itch medicines, a gentler protein plan from your team'],
                 ['Salt and water', 'Swollen legs, breathlessness, a cough at night', 'Water pills, less salt, sleeping propped up'],
                 ['Acid', 'Tiredness, muscle loss, faster breathing', 'Sodium bicarbonate tablets'],
                 ['Potassium', 'Usually nothing until it is high; then weakness or an irregular heartbeat', 'Food choices, a medicine review, potassium binders when needed'],
                 ['Less of the EPO hormone (fewer red cells)', 'Tiredness, feeling cold, breathless on stairs', 'Iron, and EPO injections when they help'],
             ], ['44mm', None, None], small=True)
             + fig('why', 'What builds up when the kidneys fail: waste, salt and water, acid and potassium, and less EPO, each linked to the symptom it causes.',
                   '<b>Each symptom has a reason,</b> and most reasons have a treatment.', w=120),
             'teal')
    s1c = sec(3, 'Two paths, <em>side by side</em>',
             tbl(['', 'Dialysis', 'Conservative kidney care'], [
                 ['Where care happens', 'At a dialysis unit, usually three sessions a week of about four hours each, plus travel; or daily peritoneal dialysis at home', 'At home, with clinic visits every few weeks to months'],
                 ['Procedures', 'An operation for a fistula or a catheter, then needles or connections at every session', 'No dialysis access; blood tests now and then'],
                 ['What it does', 'Removes waste and water the kidneys cannot. For many people it adds time; for the very old or very ill, the gain may be small', 'Treats symptoms and protects the kidney function that is left. It does not remove waste'],
                 ['Symptoms', 'Some improve; others, such as tiredness after sessions, cramps and low blood pressure, can appear', 'Treated as they come; they usually build slowly over months'],
                 ['Changing your mind', 'You can stop dialysis; the team then focuses on comfort', 'You can ask for dialysis if it can still help; tell the team early'],
             ], ['30mm', None, None], small=True)
             + fig('two-paths', 'Two paths from the same clinic visit: one toward the dialysis unit with its schedule, the other toward home care with the family, both with the care team alongside.',
                   '<b>Both paths are care.</b> The right one is the one that fits your life and your wishes.', w=120),
             'blue')
    s2 = sec(4, 'Who may choose it',
             two(box('blue', 'People who often consider it', ul([
                       'Older people, especially <b>80 years and above</b>.',
                       'People with <b>many serious illnesses</b>, such as heart failure, advanced dementia, severe frailty or cancer.',
                       'People who feel the trips, needles and hours of dialysis would take away the life they want.',
                       'Anyone, at any age, after an honest talk about what dialysis can and cannot give them.'])),
                 box('green', 'What one study found', ul([
                       'In 366 people aged 70 and above in the Netherlands, the survival gain from dialysis <b>shrank or disappeared at 80 and above or with severe illnesses</b>.',
                       'Quality-of-life scores were <b>similar</b> in both groups.',
                       'People on conservative care spent about <b>353 days a year out of hospital</b>, versus about 283 on the dialysis path (Verberne et al., 2018).',
                       'Every person is different: ask your doctor what these mean <b>for you</b>.'])))
             + box('teal', 'Questions that help you decide', ul([
                   'What matters most to me now: time, comfort, being at home, family, work, faith?',
                   'What would dialysis mean for my days: trips, hours, needles, costs, who brings me?',
                   'How long might I live with dialysis, and without it, given my other illnesses?',
                   'What would make me want to change my plan?'])),
             'blue')
    s3 = sec(5, 'The care that continues',
             tbl(['Care', 'Why it still matters'], [
                 ['Blood pressure and water pills', 'Less swelling and breathlessness; protect the kidney function left.'],
                 ['Anemia care (iron, EPO when needed)', 'More energy, less breathlessness.'],
                 ['Acid and potassium control (bicarbonate, diet, binders)', 'Prevents dangerous heart rhythms and muscle loss.'],
                 ['A kinder diet', 'Usually less strict than on dialysis: eat for strength and enjoyment, with your team’s limits.'],
                 ['Medicine review', 'Stop tablets that no longer help; adjust doses for weak kidneys; avoid NSAIDs such as mefenamic acid and ibuprofen.'],
                 ['Checkups and blood tests', 'Fewer, timed to answer a question that changes care.'],
             ], ['58mm', None], small=True),
             'teal')
    s4 = sec(6, 'Caring for symptoms',
             fig('symptoms', 'Common kidney failure symptoms and help for each: tiredness, itch, breathlessness, poor appetite and nausea, trouble sleeping, pain and cramps.',
                 '<b>Tell the team about every symptom.</b> Most can be eased.')
             + ul(['<b>Itch</b>: moisturizer twice a day, short cool baths, and medicines your doctor chooses for kidney failure.',
                   '<b>Breathlessness and swelling</b>: water pills, less salt and fluid, sitting up, a fan on the face.',
                   '<b>Poor appetite and nausea</b>: small frequent meals, favorite foods, anti-nausea medicine.',
                   '<b>Pain and cramps</b>: ask before any pain reliever; some common ones build up or harm the kidneys.',
                   '<b>Low mood and worry</b>: talk about it; counseling, faith support and medicine can help.'])
             + p('The Living Well With Kidney Symptoms handout explains each symptom in more detail.', 'nh-small'),
             'green')
    s4b = sec(7, 'Eating <em>for comfort and strength</em>',
             two(box('green', 'Food can be a pleasure again', ul([
                       'Without dialysis, the diet is usually <b>less strict</b>. Eat the foods you enjoy, in small portions, more often.',
                       'Eat when you feel best, often in the morning.',
                       'Family meals matter: sit together even when the patient eats only a little.',
                       'Ask your team before taking vitamins, herbal teas or supplements.'])),
                 box('amber', 'Limits that still help', ul([
                       '<b>Salt</b> (patis, toyo, bagoong, seasoning cubes, instant noodles): less salt means less swelling and breathlessness.',
                       '<b>Potassium</b>: only if your blood tests are high; your team will tell you which fruits and vegetables to limit.',
                       '<b>Star fruit (balimbing)</b>: avoid it completely; it can poison people with weak kidneys.',
                       'If you have a fluid limit, count soup and ice as drinks.'])))
             + ul(['<b>Dry mouth</b>: rinse often, suck on ice chips (counted in your fluids) or sugar-free candy, and keep lips moist.',
                   '<b>Constipation</b>: common with iron, low fluids and less walking; ask for a safe laxative.'])
             + fig('meals', 'A grandmother at the family table with a small plate of her favorite food, the family around her, a salt bottle set aside.',
                   '<b>Small, favorite, shared.</b> Comfort comes first.', w=120),
             'green')
    s5 = sec(8, 'Planning ahead',
             steps(['<b>Talk</b> with your family about what matters most and what you fear.',
                    '<b>Choose one person</b> to speak for you if you cannot speak for yourself.',
                    '<b>Write it down</b>: where you want to be cared for, what treatments you want or do not want in an emergency (such as a breathing tube or CPR), and your faith wishes.',
                    '<b>Share it</b>: give copies to your doctor, your family and the person who will speak for you; keep one at home where it can be found.',
                    '<b>Review it</b> when your health changes. My Kidney Care Plan has space for this.'], 'blue')
             + box('amber', 'Ask your team', ul([
                   'Is there a <b>palliative care</b> team at this hospital, and can they see me early, not only at the end?',
                   'Who do we call at night or on weekends?',
                   'Which hospital do I go to if I get worse, and what should we bring?'])),
             'blue')
    s5b = sec(9, 'Faith, family <em>and meaning</em>',
             ul(['Many Filipino families draw strength from <b>faith</b>. Ask your priest, pastor, imam or faith leader to visit early, not only at the end. Sacraments such as the anointing of the sick can be received more than once.',
                 'Hold a <b>family meeting</b> with the doctor or nurse, so everyone hears the same plan. Include the family members abroad by video call.',
                 'Talk with children and grandchildren in simple, honest words. They cope better when they are included.',
                 'Some people write letters, record messages, finish a project or visit a place that matters. Your team can help you plan around good days.',
                 'Feeling sad, afraid or angry is normal. Counseling and support groups help patients and families alike.'])
             + fig('family-meeting', 'A family meeting at home: the patient, spouse, children, a relative on a video call, the nurse and a priest, with a written care plan on the table.',
                   '<b>Everyone hears the same plan.</b>', w=120),
             'teal')
    s6 = sec(10, 'The last weeks, and the family',
             two(box('teal', 'What families may notice', ul([
                       'More sleep, less appetite, less urine.',
                       'Swelling, breathlessness or confusion that comes and goes.',
                       'These are expected as the kidneys stop; the team can ease them.',
                       'Comfort, mouth care, turning, and being present matter most.'])),
                 box('red', 'Call the team or go to hospital', ul([
                       'Sudden severe breathlessness or chest pain.',
                       'Seizure, new severe confusion, or a fall with injury.',
                       'Pain or distress that the medicines at home do not relieve.',
                       'Follow the written plan for whether to go to hospital.'])))
             + box('green', 'For the family', ul([
                   'Share the care: make a rota so one person does not carry everything.',
                   'Rest, eat and ask for help; caring for yourself is part of caring for them.',
                   'See the Caring for Someone With Kidney Disease handout.'])),
             'teal')
    s7 = sec(11, 'What matters most to me',
             p('Fill this in with your family. Bring it to your next visit.')
             + '<div class="nh-lines">' + f.line('What matters most to me now: ___') + f.line('What I worry about: ___')
             + f.line('Where I want to be cared for: ___') + f.line('The person who speaks for me: ___   Mobile: ___')
             + f.line('In an emergency I want / do not want: ___') + f.line('My faith or cultural wishes: ___')
             + f.line('What would make me reconsider dialysis: ___') + '</div>',
             'teal')
    s8 = sec(12, 'My choice <em>in four languages</em>',
             lang4('I have chosen conservative kidney care, without dialysis. My doctors, nurses and family will keep caring for me. I will still take my medicines and tell the team about every symptom. My wishes are written down. I can change my mind.',
                   'Pinili ko ang conservative kidney care, nang walang dialysis. Patuloy akong aalagaan ng aking mga doktor, nars at pamilya. Iinumin ko pa rin ang aking mga gamot at sasabihin sa team ang bawat sintomas. Nakasulat ang aking mga kagustuhan. Maaari akong magbago ng isip.',
                   'Gipili nako ang conservative kidney care, nga walay dialysis. Padayon kong atimanon sa akong mga doktor, nars ug pamilya. Imnon gihapon nako ang akong mga tambal ug isulti sa team ang matag sintomas. Nakasulat ang akong mga gusto. Mahimo kong mausab ang akong hunahuna.',
                   'Pinili ku ing conservative kidney care, ilang dialysis. Patuloy nakung alagan da reng doktor, nars at pamilya ku. Inuman ku pa murin deng gamut ku at sabian ku king team ing balang sintomas. Makasulat la reng buri ku. Malyari kung magbayu isip.'),
             'teal')
    pages = [('What It Is; Why Symptoms Happen', s1 + s1b), ('Two Paths; Who May Choose It', s1c + s2),
             ('Care That Continues; Symptoms', s3 + s4), ('Eating for Comfort', s4b), ('Planning Ahead; Faith and Family', s5 + s5b),
             ('The Last Weeks; What Matters Most to Me', s6 + s7 + s8)]
    return m, pages, [refs_b.RB[k] for k in ('CKM_DAVISON15', 'CKM_VERBERNE18', 'KDIGO24')]


CT.C[SLUG] = dict(
    example=('A composite story: Lola Remedios, 84',
             '<p><i>A composite of several patients, with details changed; not a real person.</i> Lola Remedios, 84, a retired seamstress in Naga with heart failure and diabetes, reached an eGFR of 9.</p>'
             '<ul><li>She used a walker and slept most afternoons. Dialysis would mean three trips a week, two hours each way by tricycle and van.</li>'
             '<li>After two family meetings she chose conservative care. Her nephrologist kept her water pill, iron and bicarbonate, stopped two tablets she no longer needed, and treated her itch.</li>'
             '<li>Her daughter wrote her wishes in the Care Plan: home, no breathing tube, a priest when the time comes.</li>'
             '<li>She lived 14 months more at home, finished a wedding gown for her granddaughter, and died at home with her family.</li></ul>'),
    faq=[('Is choosing no dialysis the same as giving up?', 'No. It is choosing a different kind of care, focused on comfort and on the life you want, with your team still caring for you.'),
         ('Can I change my mind?', 'Yes. Tell your doctor early; dialysis needs some preparation, and it helps most when started before a crisis.'),
         ('How long will I live?', 'No one can say exactly. It depends on your age, other illnesses and how fast your kidneys are failing. Ask your doctor for an honest estimate for you.'),
         ('Will I still see my nephrologist?', 'Yes. Checkups, medicines and symptom care continue, usually with fewer blood tests.'),
         ('Does PhilHealth or anyone help with costs?', 'Hospital stays and some medicines may be covered. The Financial Help handout lists where to ask.')],
    clin=[('Evidence', [
            'KDIGO 2015 Controversies Conference on Supportive Care (Davison et al.): high symptom burden in advanced CKD; conservative/palliative care quality suboptimal; roadmap for integrated supportive care.',
            'Verberne et al., 2018 (n = 366, ≥ 70 y): dialysis survival benefit diminished or lost at ≥ 80 y or with severe comorbidity; similar KDQOL summary scores; hospital-free days 352.7 vs 282.7/yr; costs lower.',
            'KDIGO 2024: discuss conservative management alongside dialysis and transplant for kidney failure.']),
          ('Practical points', [
            'Offer CKM explicitly, not as a last resort; document a surrogate and code status.',
            'Continue nephroprotection, anemia, acidosis and fluid management; deprescribe; avoid NSAIDs.',
            'Refer early to palliative care where available; plan night/weekend contacts and place of death.'])],
    links=[('downloads/rcm-choosing-kidney-treatment', 'Choosing Kidney Treatment'), ('downloads/rcm-my-kidney-care-plan', 'My Kidney Care Plan')],
    qr=('guides/advance-care-planning-dialysis', 'Read the advance care planning guide'),
    refs=[])
