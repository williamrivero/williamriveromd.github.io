"""Living Well With Kidney Symptoms (December 11, 2026; Dr. Rivero's priority 6 of six new handouts, built sixth).

One builder for build_symptoms_handout.py, plus its clinical-usefulness content, registered into
docs/handouts/clinical_b (content.C, refs_b.RB) when imported. Kept unpublished (data/handouts.json published:false,
tile only in NEW-TILES.md) until Dr. Rivero signs off.

Brief (plan doc, December 11, 2026): one handout for eight symptoms (itch, fatigue, poor sleep, restless legs, nausea,
constipation, pain, sexual concerns) plus low mood as a ninth (proposed; defaults accepted with "ok start"). Same shape
for each: what it feels like, what helps, what to ask, what to avoid. Opens with a 0-10 symptom score sheet modeled on
the IPOS-Renal symptom list. Each section stays short and points to the full guide.

Facts and where they were checked (December 11, 2026):
- Prevalence in dialysis (systematic review, Murtagh et al., Adv Chronic Kidney Dis 2007): fatigue 71%, itch 55%,
  constipation 53%, poor appetite 49%, pain 47%, sleep problems 44%, restless legs 30%, depression 27%.
- Itch: difelikefalin IV after HD improved itch by >=3 points in 49% vs 28% with placebo (KALM-1, Fishbane et al.,
  NEJM 2020). Not registered in the Philippines as of December 2026 (project PH drug wish list).
- Restless legs (AASM guideline, Winkelman et al., J Clin Sleep Med 2025): in ESRD, suggests gabapentin, IV iron sucrose
  when ferritin < 200 ng/mL and TSAT < 20%, and vitamin C; suggests against standard levodopa and rotigotine; check
  iron and remove aggravating drugs (antihistamines, serotonergic and antidopaminergic drugs), alcohol and caffeine.
- KDIGO Controversies on Supportive Care (Davison et al., Kidney Int 2015): routine symptom assessment with a validated
  tool; symptom management is core kidney care.
- NCMH Crisis Hotline 1553 (Philippine National Center for Mental Health), 24/7.
- Star fruit (balimbing) is neurotoxic in kidney failure (hiccups, confusion, seizures).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import Form, sec, box, ul, p, two, lang4  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'clinical_b'))
import content as CT  # noqa: E402
import refs_b  # noqa: E402
from refs import doi  # noqa: E402

SLUG = 'rcm-living-well-kidney-symptoms'
ROOT = Path(__file__).resolve().parents[3]

R = {
 'MURTAGH07B': 'Murtagh, F. E. M., Addington-Hall, J., &amp; Higginson, I. J. (2007). The prevalence of symptoms in end-stage renal disease: A systematic review. <em>Advances in Chronic Kidney Disease</em>, <em>14</em>(1), 82–99. ' + doi('10.1053/j.ackd.2006.10.001'),
 'DAVISON15': 'Davison, S. N., Levin, A., Moss, A. H., Jha, V., Brown, E. A., Brennan, F., Murtagh, F. E. M., Naicker, S., Germain, M. J., O’Donoghue, D. J., Morton, R. L., Obrador, G. T., &amp; Kidney Disease: Improving Global Outcomes. (2015). Executive summary of the KDIGO Controversies Conference on Supportive Care in Chronic Kidney Disease: Developing a roadmap to improving quality care. <em>Kidney International</em>, <em>88</em>(3), 447–459. ' + doi('10.1038/ki.2015.110'),
 'KALM1': 'Fishbane, S., Jamal, A., Munera, C., Wen, W., Menzaghi, F., &amp; KALM-1 Trial Investigators. (2020). A phase 3 trial of difelikefalin in hemodialysis patients with pruritus. <em>New England Journal of Medicine</em>, <em>382</em>(3), 222–232. ' + doi('10.1056/NEJMoa1912770'),
 'AASM25': 'Winkelman, J. W., Berkowski, J. A., DelRosso, L. M., Koo, B. B., Scharf, M. T., Sharon, D., Zak, R. S., Kazmi, U., Falck-Ytter, Y., Shelgikar, A. V., Trotti, L. M., &amp; Walters, A. S. (2025). Treatment of restless legs syndrome and periodic limb movement disorder: An American Academy of Sleep Medicine clinical practice guideline. <em>Journal of Clinical Sleep Medicine</em>, <em>21</em>(1), 137–152. ' + doi('10.5664/jcsm.11390'),
}
refs_b.RB.update(R)


def _dl(slug):
    return (ROOT / 'downloads' / (slug + '.html')).is_file()


def _more_guides():
    out = [('guides/uremic-pruritus-ckd', 'Kidney itch'),
           ('guides/post-dialysis-fatigue', 'Tired after dialysis'),
           ('guides/ckd-mental-health-sleep', 'Mood and sleep'),
           ('guides/pain-management-ckd', 'Pain relief that is safe for kidneys'),
           ('guides/sexual-health-intimacy-ckd', 'Sexual health and intimacy'),
           ('guides/dialysis-cramps-stasis-pigmentation', 'Cramps and leg skin changes'),
           ('downloads/rcm-fiber-food-guide', 'Fiber food guide (handout)'),
           ('downloads/rcm-herbal-supplement-safety-card', 'Herbal and supplement safety card (handout)'),
           ('downloads/rcm-emergency-red-flag-card', 'Emergency red-flag card (handout)')]
    for s, lab in (('rcm-choosing-kidney-treatment', 'Choosing my kidney treatment (handout)'),
                   ('rcm-first-month-hemodialysis', 'My first month on hemodialysis (handout)')):
        if _dl(s):
            out.append(('downloads/' + s, lab))
    return out


def fig(name, alt, cap):
    """A full-width picture block (1536 x 1024 art at 164 mm); floats as one block in the reflow."""
    return ('<figure class="nh-figblk" style="margin:1.5mm 0 2mm"><img src="../images/handouts/print/%s-%s.jpg" alt="%s" '
            'style="display:block;width:164mm;height:auto;margin:0 auto;border-radius:2mm">'
            '<figcaption class="nh-small" style="margin:1mm 2mm 0">%s</figcaption></figure>' % (SLUG, name, alt, cap))


def sym(num, title, intro, helps, ask, color):
    return sec(num, title, p(intro) + two(box('green', 'What helps', ul(helps)), box('amber', 'Ask your team, and avoid', ul(ask))), color)


SYMPTOMS = ['Itch', 'Tiredness (low energy)', 'Poor sleep', 'Restless legs', 'Nausea or poor appetite',
            'Constipation', 'Pain', 'Sexual concerns', 'Low mood or worry']


def builder():
    f = Form('sy')
    m = dict(slug=SLUG,
             title='Living Well With Kidney Symptoms',
             doc_title='Living Well With Kidney Symptoms',
             subject='A plain-language guide for Filipino patients with advanced CKD or on dialysis and their families on nine common symptoms (itch, tiredness, poor sleep, restless legs, nausea and poor appetite, constipation, pain, sexual concerns and low mood): what helps, what to ask the care team, what to avoid, and when to call, with a 0 to 10 symptom score sheet to bring to every visit.',
             keywords='kidney symptoms, CKD itch, uremic pruritus, dialysis fatigue, sleep problems dialysis, restless legs dialysis, nausea kidney failure, constipation dialysis, pain relief kidney disease, NSAIDs kidney, sexual health dialysis, depression dialysis, symptom score, IPOS-Renal, Philippines',
             guide='guides/symptom-checker',
             more_guides=_more_guides(),
             tools=[('guides/symptom-checker', 'Symptom checker')],
             reviewed='December 11, 2026', reviewed_iso='2026-12-11',
             tag='Patient guide · Symptoms', tag_color='purple', emoji='🎺',
             hero_title='Living Well With<br><em>Kidney Symptoms</em>',
             hero_sub='Itch, tiredness, poor sleep and other symptoms are common, and many can be eased. Score them, bring the score, and ask.<br><em>You hold the baton.</em>',
             stats=[('9', 'common symptoms in this booklet, each with what helps'),
                    ('7 in 10', 'people on dialysis feel tired; more than half have itch (Murtagh et al., 2007)'),
                    ('0–10', 'score each symptom before every visit')])

    s1 = sec(1, 'Symptoms are part of <em>kidney care</em>',
             p('When the kidneys fail, waste, extra water, acid and hormone changes can make you feel unwell in many ways. Dialysis helps, but it does not take every symptom away. Many people never mention them because they think nothing can be done. <b>A lot can be done.</b>')
             + two(ul(['In a large review of people on dialysis, <b>7 in 10</b> felt tired, <b>more than half</b> had itch or constipation, almost half had pain or poor sleep, about <b>1 in 3</b> had restless legs, and about <b>1 in 4</b> had low mood (Murtagh et al., 2007).',
                       'Symptoms are often linked: poor sleep makes tiredness and low mood worse; itch and restless legs ruin sleep.']),
                   ul(['Most symptoms have a <b>cause your team can check</b>: anemia, phosphorus, dialysis dose, dry weight, iron, medicines, mood.',
                       'Treating one symptom often eases others. Start with the one that bothers you most.']))
             + box('blue', 'How to use this booklet', p('Score your symptoms on the next page before every visit. Read the sections for the symptoms you scored 4 or higher. Tick the questions you want to ask, and bring the booklet.')),
             'teal', divider=False)
    page1 = s1 + fig('overview', 'Nine common kidney symptoms around a patient: itch, tiredness, poor sleep, restless legs, nausea, constipation, pain, sexual concerns and low mood.',
                     '<b>Nine common symptoms.</b> Many can be eased once your team knows about them.')

    dates = ['Date:', 'Date:', 'Date:', 'Date:']
    score = ('<table class="nh-tbl"><tr><th>How much did it bother me in the past week? (0 = not at all, 10 = the worst)</th>'
             + ''.join('<th style="width:18mm">%s</th>' % d for d in dates) + '</tr>'
             + ''.join('<tr%s><td class="lbl">%s</td>%s</tr>' % (' class="alt"' if k % 2 else '', s,
                                                                 ''.join('<td>%s</td>' % f.i('sc') for _ in dates))
                       for k, s in enumerate(SYMPTOMS + ['Breathlessness', 'Something else: ']))
             + '</table>')
    s2 = sec(2, 'My symptom <em>score</em>',
             p('Fill in one column before each visit. A score of <b>4 or more</b>, or a score that is climbing, is worth raising. This list is modeled on the IPOS-Renal symptom list that kidney teams use worldwide.')
             + score, 'purple')
    page2 = s2 + fig('score', 'A 0 to 10 symptom score sheet with a pencil, showing how to score and when to tell the team.',
                     '<b>Score it, bring it.</b> Numbers help your team see what is changing.')

    s3 = sym(3, 'Itch', 'Kidney itch is often on the back, arms and legs, worse at night or after dialysis, and can come with dry, scratched skin.',
             ['A fragrance-free <b>moisturizer twice a day</b>, especially right after bathing.',
              'Short, lukewarm baths with mild soap; pat dry. Loose cotton clothes; keep nails short.',
              'A cool, damp cloth on itchy skin instead of scratching.',
              'Take your <b>phosphate binders with meals</b> and go to every full dialysis session.'],
             ['Ask to check <b>phosphorus</b>, PTH and your <b>dialysis dose</b>.',
              'Ask about a <b>low-dose gabapentin or pregabalin</b> (kidney dose, often after dialysis; can cause drowsiness) or UVB light treatment.',
              'Difelikefalin, an injection given after dialysis, eased itch in a trial (Fishbane et al., 2020) but is <b>not yet available</b> in the Philippines.',
              '<b>Avoid</b> creams or herbal rubs with unknown ingredients. Allergy pills rarely help kidney itch and can make older people drowsy or confused.'], 'purple')
    page3 = s3 + fig('itch', 'Kidney itch care: moisturizer after a lukewarm bath, cotton clothes, short nails, binders with meals, and checking phosphorus.',
                     '<b>Itch.</b> Moisturize, cool, and check phosphorus and dialysis dose.')

    s4 = sym(4, 'Tiredness <em>(low energy)</em>', 'Feeling drained, weak, or needing to rest most of the day. It can be worse after dialysis.',
             ['A <b>short walk every day</b>, slowly building up; light exercise on non-dialysis days, or pedaling during dialysis if your unit allows.',
              'Plan the hardest tasks for your best time of day; rest in between.',
              'Eat enough <b>protein</b> as your dietitian advises.',
              'Keep a regular sleep time (see the next section).'],
             ['Ask about your <b>hemoglobin and iron</b> (anemia is a top cause).',
              'Ask if your <b>dry weight</b> or dialysis dose needs adjusting, especially if you feel worst after sessions.',
              'Mention <b>low mood</b>, loud snoring or stopping breathing at night (sleep apnea), and any new medicine.',
              'Tiredness with breathlessness, chest pain or fainting needs to be checked <b>right away</b>.'], 'teal')
    s5 = sym(5, 'Poor <em>sleep</em>', 'Trouble falling asleep, waking often, or feeling unrested. Itch, restless legs, cramps, worry and naps all play a part.',
             ['Wake up at the <b>same time</b> every day. No naps after 3 PM, and keep naps under 30 minutes.',
              'No coffee, tea or softdrinks with caffeine <b>after noon</b>; no alcohol or smoking at night.',
              'A dark, cool, quiet room; phones and TV off 30 minutes before bed.',
              'If you cannot sleep after 20 minutes, get up, do something calm, then try again.'],
             ['Ask your team before taking <b>sleeping pills or “PM” sleep aids</b>; many build up in kidney failure and cause falls and confusion.',
              'Tell them about loud snoring, gasping, or restless legs at night.',
              'Treating itch, cramps and low mood often fixes sleep.'], 'teal')
    page4 = s4 + s5 + fig('tired-sleep', 'Tiredness and sleep: a daily walk, pacing tasks, checking hemoglobin and iron, a regular bedtime, no caffeine after noon.',
                          '<b>Tiredness and sleep.</b> Check anemia and iron, move daily, keep a steady sleep time.')

    s6 = sym(6, 'Restless <em>legs</em>', 'An urge to move the legs, often with a creeping or crawling feeling, worse in the evening or when sitting still (even during dialysis), and better when you move.',
             ['Walk, stretch or massage your legs; a warm bath before bed.',
              'Avoid <b>caffeine, alcohol and smoking</b>, especially in the evening.',
              'Keep your mind busy when sitting: puzzles, prayer beads, conversation.'],
             ['Ask to check <b>iron (ferritin and TSAT)</b>. In dialysis, IV iron helps when iron is low (AASM guideline, 2025).',
              'Ask about a <b>low, kidney-adjusted dose of gabapentin</b>, and whether vitamin C could help.',
              'Some medicines make restless legs worse: certain allergy pills, anti-nausea pills and antidepressants. Bring your list.',
              'Dopamine-type pills can make it <b>worse over time</b>; use only as your doctor advises.'], 'purple')
    page5 = s6 + fig('restless-legs', 'Restless legs: walking, stretching and massage, avoiding caffeine and alcohol, and asking to check iron.',
                     '<b>Restless legs.</b> Check iron first; move, stretch and cut caffeine.')

    s7 = sym(7, 'Nausea or <em>poor appetite</em>', 'Feeling sick, a metallic taste, food not tasting right, or getting full fast. It can be a sign of too much waste in the blood.',
             ['<b>Small meals</b> 5 to 6 times a day; cold or room-temperature foods smell less.',
              'Rinse your mouth before meals; sugar-free candy can help the taste.',
              'Eat protein first (egg, fish, chicken) when your appetite is low.',
              'Sit up for 30 minutes after eating.'],
             ['Tell your team if you are <b>losing weight</b>, skipping meals, or vomiting; your dialysis dose may need to go up.',
              'Ask if a medicine (iron pills, binders, some antibiotics) could be the cause.',
              '<b>Go to the hospital</b> if you cannot keep food, drinks or medicines down, or vomit blood.'], 'amber')
    s8 = sym(8, '<em>Constipation</em>', 'Hard stools, straining, or fewer than three bowel movements a week. Fluid limits, binders, iron pills and less activity all add up.',
             ['Fiber foods that fit your potassium limits (see the Fiber Food Guide), within your fluid allowance.',
              'Move every day, and sit on the toilet at the same time each morning.',
              'Ask about <b>safe laxatives</b>, such as lactulose, senna or bisacodyl.'],
             ['<b>Avoid</b> magnesium laxatives and antacids (milk of magnesia) and <b>phosphate (Fleet) enemas</b>: both build up dangerously in kidney failure.',
              'Avoid herbal teas and “detox” products with unknown contents.',
              'PD patients: constipation can stop the PD fluid from draining; tell your PD nurse.'], 'amber')

    s8b = sym(9, 'Muscle <em>cramps</em>', 'Sudden, painful tightening of the calf, foot or hand muscles, often late in a dialysis session or at night.',
              ['Stretch the muscle gently: pull your toes toward you for a calf cramp.',
               'Keep your <b>weight gain between sessions small</b>, so less water has to be removed at once.',
               'Warm packs and a gentle massage after the cramp.'],
              ['Tell the nurse <b>right away</b> during dialysis; they can slow fluid removal.',
               'Ask whether your <b>dry weight</b> is set too low, and to check potassium, calcium and magnesium.',
               'Do not take quinine pills for cramps; they can cause serious side effects.'], 'amber')
    page6 = s7 + s8 + fig('tummy', 'Nausea and constipation: small cold meals, mouth care, fiber foods within limits, daily movement, safe laxatives, and products to avoid.',
                          '<b>Nausea and constipation.</b> Small meals, daily movement, and only kidney-safe laxatives.') + s8b

    s9 = sym(10, 'Pain', 'Bone and joint pain, burning or numb feet (nerve pain), access pain, headaches and cramps are common.',
             ['Warm packs for stiff joints; cool packs for swelling.',
              'Gentle stretching and walking; a pillow under the knees at night.',
              '<b>Paracetamol</b> is usually the safest pain reliever. Ask your dose; do not take more than your doctor says.'],
             ['<b>Avoid NSAIDs</b>: mefenamic acid, ibuprofen, naproxen, diclofenac, celecoxib, and pain gels in large amounts. They harm remaining kidney function, raise potassium and cause bleeding.',
              'Tramadol, codeine and morphine <b>build up</b> in kidney failure; use only kidney-adjusted doses from your doctor.',
              'For nerve pain, ask about a kidney dose of gabapentin or pregabalin.'], 'red')
    page7 = s9 + fig('pain-safe', 'Pain relief that is safe for the kidneys: warm and cool packs, gentle movement, paracetamol at the right dose, and NSAIDs crossed out.',
                     '<b>Pain.</b> Paracetamol and movement first; never NSAIDs without your nephrologist.')

    s10 = sym(11, 'Sexual <em>concerns</em>', 'Low desire, erection problems, vaginal dryness, irregular periods, or worry about your body or your access. These are common and nothing to be ashamed of.',
              ['Talk with your partner; closeness is more than sex.',
               'A water-based lubricant for dryness.',
               'Treating anemia, tiredness and low mood often helps.'],
              ['Ask if a medicine could be the cause (some blood pressure pills and antidepressants).',
               'Erection pills can be used with care in kidney disease, but <b>never with nitrate</b> chest-pain medicines.',
               'Women: pregnancy is still possible on dialysis and carries high risk. Ask about birth control if you are not planning a pregnancy.'], 'blue')
    s11 = sym(12, 'Low mood <em>or worry</em>', 'Feeling sad, empty or anxious most days for two weeks or more, losing interest in things you enjoyed, or feeling hopeless or a burden.',
              ['Talk to someone you trust: family, a friend, your pastor or priest, a support group.',
               'Keep a small daily routine: a walk, a call, a task you enjoy.',
               'Sleep, activity and treating other symptoms help mood.'],
              ['Tell your team; low mood is <b>common and treatable</b>. Counseling and some antidepressants are safe in kidney failure.',
               'Low mood makes tiredness, pain and sleep worse, so treating it helps everything.',
               'If you think about ending your life, call the <b>NCMH Crisis Hotline 1553</b> (free, 24/7), or go to the nearest emergency room.'], 'blue')
    page8 = s10 + s11 + fig('mood', 'Intimacy and mood: a couple talking, a support group, a daily walk, and the NCMH 1553 crisis hotline.',
                            '<b>Intimacy and mood.</b> Common, treatable, and worth talking about.')

    avoid = ('<table class="nh-tbl"><tr><th style="width:52mm">Avoid or ask first</th><th>Why</th></tr>'
             '<tr><td class="lbl">NSAID pain relievers (mefenamic acid, ibuprofen, naproxen, diclofenac, celecoxib)</td><td>Harm remaining kidney function, raise potassium, cause stomach bleeding.</td></tr>'
             '<tr class="alt"><td class="lbl">Magnesium laxatives and antacids; phosphate (Fleet) enemas</td><td>Magnesium and phosphate build up to dangerous levels.</td></tr>'
             '<tr><td class="lbl">Sleeping pills and “PM” sleep aids, strong allergy pills</td><td>Build up and cause falls, confusion and worse restless legs.</td></tr>'
             '<tr class="alt"><td class="lbl">Tramadol, codeine, morphine without a kidney dose</td><td>Build up and cause drowsiness, slowed breathing and seizures.</td></tr>'
             '<tr><td class="lbl">Star fruit (balimbing)</td><td>A toxin in star fruit can cause hiccups, confusion and seizures when the kidneys fail.</td></tr>'
             '<tr class="alt"><td class="lbl">Herbal teas, “detox” and unregistered supplements</td><td>Unknown contents; some damage kidneys or raise potassium. Check the Herbal Safety Card.</td></tr></table>')
    s12 = sec(13, 'Medicines and products <em>to avoid</em>', avoid, 'red') + fig('avoid', 'Products to avoid in kidney failure: NSAID pain pills, magnesium laxatives, phosphate enemas, sleeping pills, star fruit and unlabeled herbal products, each crossed out.', '<b>Avoid or ask first.</b> Bring every product to your next visit.')
    s13 = sec(14, 'When to <em>call</em>',
              two(box('amber', 'Call your team this week if', ul([
                      'A symptom scores <b>4 or more</b> for two weeks, or keeps climbing.',
                      'You are losing weight or skipping meals.',
                      'You have not had a bowel movement in 4 days.',
                      'A new medicine seems to make you feel worse.'])),
                  box('red', 'Go to the emergency room now if', ul([
                      'Chest pain, severe breathlessness, or you cannot lie flat.',
                      'Confusion, new weakness of the face, arm or leg, or a seizure.',
                      'Vomiting that will not stop, or black or bloody stools.',
                      'Thoughts of ending your life: call <b>1553</b> or go now.']))), 'red', divider=False) + fig('call', 'When to call: emergency room now for chest pain, breathlessness, confusion or thoughts of self-harm; call the team this week for climbing scores or weight loss.', '<b>When to call.</b> Keep this page where your family can see it.')
    page9 = s12 + s13

    qs = f.chklist(['Which of my symptoms could be from anemia, phosphorus, iron or my dialysis dose?',
                    'Which of my medicines could be causing a symptom?',
                    'Which pain reliever and laxative are safe for me, and at what dose?',
                    'Can my iron be checked for restless legs?',
                    'Could I see a counselor, dietitian or physical therapist?',
                    'What can I take for itch that is available here?'])
    s14 = sec(15, 'Questions to ask <em>at my next visit</em>', qs, 'teal')
    s15 = sec(16, 'Remember', lang4('Symptoms are part of kidney care. Score them, bring the score, and ask. Never take NSAIDs or magnesium laxatives without your doctor.',
                                    'Bahagi ng gamutan sa bato ang mga sintomas. Bigyan sila ng iskor, dalhin ito, at magtanong. Huwag uminom ng NSAIDs o laxative na may magnesium nang walang payo ng doktor.',
                                    'Kabahin sa pag-atiman sa kidney ang mga sintomas. Hatagi kini og iskor, dad-a, ug pangutana. Ayaw pag-inom og NSAIDs o laxative nga adunay magnesium kung walay tambag sa doktor.',
                                    'Bage na ning panulu king bato deng sintomas. Bien mu lang iskor, darun me, at magtanung ka. E ka minum NSAIDs o laxative a atin magnesium nung alang pamaglaus ning doktor.'),
              'purple')
    page10 = s14 + s15
    pages = [('Symptoms Are Part of Kidney Care', page1), ('My Symptom Score', page2), ('Itch', page3),
             ('Tiredness and Sleep', page4), ('Restless Legs', page5), ('Nausea and Constipation', page6),
             ('Pain', page7), ('Intimacy and Mood', page8), ('What to Avoid and When to Call', page9),
             ('Questions and Remember', page10)]
    return m, pages, [refs_b.RB[k] for k in ('DAVISON15', 'KALM1', 'MURTAGH07B', 'AASM25')]


CT.C[SLUG] = dict(
    example=('A worked example: Lola Remy, 71',
             '<p>Remy, a retired seamstress from Bulacan, had been on hemodialysis for two years. She thought feeling bad was “just part of dialysis” and never mentioned it.</p>'
             '<ul><li><b>Her first score sheet:</b> itch 8, poor sleep 7, restless legs 6, tiredness 7, constipation 5.</li>'
             '<li><b>What the team found:</b> phosphorus 2.2 mmol/L (high) because she took her binders at bedtime; ferritin 90 ng/mL and TSAT 15% (low iron); she was using milk of magnesia twice a week.</li>'
             '<li><b>What changed:</b> binders moved to meals, a moisturizer after bathing, IV iron at the unit, lactulose instead of milk of magnesia, and no coffee after lunch.</li>'
             '<li><b>Six weeks later:</b> itch 3, sleep 3, restless legs 2, tiredness 4. She sews again in the afternoons.</li></ul>'),
    faq=[('Is itch a sign that my kidneys are getting worse?', 'Not always. It is often from high phosphorus, dry skin, or not enough dialysis. Your team can check each one.'),
         ('Can I take an antihistamine for itch?', 'Ask first. Kidney itch rarely responds, and many antihistamines cause drowsiness and falls in kidney failure.'),
         ('Is it normal to feel sad on dialysis?', 'It is common, but it is not something you must live with. Low mood is treatable, and treating it often improves energy and sleep.'),
         ('Which pain reliever is safest?', 'For most people, paracetamol at the dose your doctor gives. Avoid mefenamic acid, ibuprofen and other NSAIDs.'),
         ('Why do my legs feel restless during dialysis?', 'Sitting still for hours triggers it, and low iron makes it worse. Ask to check your iron and try leg exercises during the session.')],
    clin=[('Guideline positions', [
            'KDIGO Controversies on Supportive Care (Davison et al., 2015): assess symptoms routinely with a validated instrument (for example IPOS-Renal or ESAS-r:Renal) and manage them as core care.',
            'Prevalence in dialysis (Murtagh et al., 2007): fatigue 71%, pruritus 55%, constipation 53%, anorexia 49%, pain 47%, sleep disturbance 44%, restless legs 30%, depression 27%.',
            'CKD-associated pruritus: optimize dialysis dose, phosphate and PTH, emollients; gabapentinoids at renal dose (gabapentin 100–300 mg post-HD); UVB. Difelikefalin 0.5 µg/kg IV post-HD: ≥3-point WI-NRS improvement in 49.1% vs 27.9% (KALM-1); not registered in the Philippines as of December 2026.',
            'RLS in ESRD (AASM 2025): check ferritin and TSAT; IV iron sucrose if ferritin < 200 ng/mL and TSAT < 20%; gabapentin and vitamin C suggested; avoid standard use of levodopa and dopamine agonists (augmentation); remove aggravators (sedating antihistamines, antidopaminergic antiemetics, serotonergic drugs).']),
          ('Practical points (Philippines)', [
            'Prescribe kidney-safe defaults: paracetamol for pain; lactulose, senna or bisacodyl for constipation; avoid NSAIDs (including mefenamic acid), magnesium salts, Fleet enemas, and unadjusted tramadol, codeine and morphine.',
            'Screen mood (PHQ-2 then PHQ-9); sertraline is a reasonable first choice in kidney failure; give the NCMH Crisis Hotline 1553. Warn about star fruit (balimbing) neurotoxicity.'])],
    links=[('guides/uremic-pruritus-ckd', 'Kidney itch'), ('guides/ckd-mental-health-sleep', 'Mood and sleep'),
           ('guides/pain-management-ckd', 'Safe pain relief'), ('guides/symptom-checker', 'Symptom checker')],
    qr=('guides/symptom-checker', 'Open the symptom checker'),
    refs=[])
