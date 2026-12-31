"""My First Month on Hemodialysis (December 11, 2026; Dr. Rivero's priority 3 of six new handouts, built third).

One builder for build_firstmonth_handout.py, plus its clinical-usefulness content, registered into
docs/handouts/clinical_b (content.C, refs_b.RB) when imported. Kept unpublished (data/handouts.json published:false,
tile only in NEW-TILES.md) until Dr. Rivero signs off.

Brief (Dr. Rivero): a week-by-week first month; before, during and after a session; target (dry) weight in plain words;
medicine questions for dialysis days (blood pressure pills, diabetes medicines and low sugar, binders with meals); why
every full session matters (long weekend gap, potassium, fluid); a "Whom to call" box. Diet stays in
rcm-dialysis-not-a-free-pass, fistula care in rcm-av-fistula-graft-self-care, catheter care in rcm-dialysis-catheter-care.

Facts and where they were checked (December 11, 2026):
- KDOQI 2015 HD adequacy update: at least 3 sessions a week for most patients, target spKt/V 1.4 per session (minimum
  delivered 1.2); longer or more frequent sessions considered for hypotension, high weight gains or poor BP control.
- Long interdialytic interval: in 32,065 US patients on thrice-weekly HD, death, cardiac arrest, MI, heart failure
  admission and stroke were all higher on the day after the long (2-day) gap (Foley et al., NEJM 2011).
- Skipping one or more sessions a month was linked to about 30% higher mortality, and shortening sessions by more than
  10 minutes about 11% higher, in DOPPS (Saran et al., Kidney Int 2003). Observational.
- The first months after starting HD carry the highest risk of death and hospitalization (USRDS Annual Data Report).
- First sessions are kept short and gentle to prevent dialysis disequilibrium (headache, nausea, restlessness,
  rarely seizures).
- PhilHealth: hemodialysis benefit of PHP 6,350 per session, up to 156 sessions a year (Dr. Rivero's PhilHealth
  benefits handout, figures as announced; confirm with PhilHealth).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import Form, sec, box, ul, p, two, steps, lang4  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'clinical_b'))
import content as CT  # noqa: E402
import refs_b  # noqa: E402
from refs import doi  # noqa: E402

SLUG = 'rcm-first-month-hemodialysis'
ROOT = Path(__file__).resolve().parents[3]

R = {
 'KDOQI15HD': 'National Kidney Foundation. (2015). KDOQI clinical practice guideline for hemodialysis adequacy: 2015 update. <em>American Journal of Kidney Diseases</em>, <em>66</em>(5), 884–930. ' + doi('10.1053/j.ajkd.2015.07.015'),
 'FOLEY11': 'Foley, R. N., Gilbertson, D. T., Murray, T., &amp; Collins, A. J. (2011). Long interdialytic interval and mortality among patients receiving hemodialysis. <em>New England Journal of Medicine</em>, <em>365</em>(12), 1099–1107. ' + doi('10.1056/NEJMoa1103313'),
 'SARAN03': 'Saran, R., Bragg-Gresham, J. L., Rayner, H. C., Goodkin, D. A., Keen, M. L., Van Dijk, P. C., Kurokawa, K., Piera, L., Saito, A., Fukuhara, S., Young, E. W., Held, P. J., &amp; Port, F. K. (2003). Nonadherence in hemodialysis: Associations with mortality, hospitalization, and practice patterns in the DOPPS. <em>Kidney International</em>, <em>64</em>(1), 254–262. ' + doi('10.1046/j.1523-1755.2003.00064.x'),
 'USRDS25': 'United States Renal Data System. (2025). <em>2025 USRDS annual data report: Epidemiology of kidney disease in the United States</em>. National Institute of Diabetes and Digestive and Kidney Diseases. https://usrds-adr.niddk.nih.gov/',
}
refs_b.RB.update(R)


def _dl(slug):
    return (ROOT / 'downloads' / (slug + '.html')).is_file()


def _more_guides():
    out = [('guides/post-dialysis-fatigue', 'Tired after dialysis'),
           ('guides/dry-weight-determination', 'How your dry weight is set'),
           ('guides/intradialytic-hypotension', 'Low blood pressure during dialysis'),
           ('guides/dialysis-cramps-stasis-pigmentation', 'Cramps during dialysis'),
           ('downloads/rcm-dialysis-not-a-free-pass', 'Dialysis is not a free pass: food (handout)'),
           ('downloads/rcm-fluid-weight-log-dialysis', 'Fluid and weight log (handout)')]
    for s, lab in (('rcm-dialysis-catheter-care', 'Caring for my dialysis catheter (handout)'),
                   ('rcm-kidney-heart-protective-medicines', 'Medicines that protect my kidneys and heart (handout)')):
        if _dl(s):
            out.append(('downloads/' + s, lab))
    return out


def fig(name, alt, cap):
    """A full-width picture block (1536 x 1024 art at 164 mm); floats as one block in the reflow."""
    return ('<figure class="nh-figblk" style="margin:1.5mm 0 2mm"><img src="../images/handouts/print/%s-%s.jpg" alt="%s" '
            'style="display:block;width:164mm;height:auto;margin:0 auto;border-radius:2mm">'
            '<figcaption class="nh-small" style="margin:1mm 2mm 0">%s</figcaption></figure>' % (SLUG, name, alt, cap))


def builder():
    f = Form('fm')
    m = dict(slug=SLUG,
             title='My First Month on Hemodialysis',
             doc_title='My First Month on Hemodialysis',
             subject='A plain-language, week-by-week guide for Filipino patients starting hemodialysis and their families: what happens before, during and after a session, what dry weight means, which medicines to ask about on dialysis days, why every full session matters, the warning signs, and whom to call, with fill-in boxes.',
             keywords='starting hemodialysis, first month dialysis, new dialysis patient, dialysis session, dry weight, target weight, interdialytic weight gain, cramps, low blood pressure, dialysis fatigue, needle site bleeding, missed dialysis, long weekend gap, potassium, PhilHealth dialysis, Philippines',
             guide='guides/starting-dialysis-new-beginning',
             more_guides=_more_guides(),
             tools=[('guides/calc-dry-weight-estimator', 'Dry weight estimator')],
             reviewed='December 11, 2026', reviewed_iso='2026-12-11',
             tag='Patient guide · Hemodialysis', tag_color='teal', emoji='🩺',
             hero_title='My First Month<br><em>on Hemodialysis</em>',
             hero_sub='The first weeks are the hardest and the most important. Know what to expect, what to report, and why every full session counts.<br><em>Bring this booklet to your sessions.</em>',
             stats=[('3', 'sessions a week for most people, about 4 hours each'),
                    ('Full', 'every session, every minute, including before the long weekend gap'),
                    ('1', 'number to watch every day: your weight')])

    weeks = steps([
        '<b>Week 1: getting started.</b> The first sessions are <b>shorter and gentler</b> so your body can adjust. Headache, nausea or feeling “off” can happen; tell the nurse. Learn your unit’s schedule, rules and phone number.',
        '<b>Week 2: learning your numbers.</b> Your team starts to find your <b>target (dry) weight</b> and checks your blood pressure before, during and after. Start writing your weight every morning.',
        '<b>Week 3: settling in.</b> Sessions reach full length. Ask about your <b>blood test results</b> (potassium, phosphorus, hemoglobin) and what each means for your food and medicines.',
        '<b>Week 4: building your routine.</b> Plan transport, meals and rest around your days. Ask about your <b>long-term access</b> (fistula) if you still have a catheter, and about your PhilHealth sessions.'], 'teal')
    s1 = sec(1, 'Your first month, <em>week by week</em>',
             p('Hemodialysis cleans your blood and removes extra water when your kidneys can no longer do it. It takes some weeks for your body, your schedule and your family to adjust. The first 90 days carry the highest risk of problems, so this is the time to learn and to speak up.')
             + weeks, 'teal', divider=False)
    before = two(box('green', 'On a dialysis day, before you go', ul([
                     '<b>Eat a light meal</b> unless your unit tells you otherwise. Do not come hungry.',
                     '<b>Weigh yourself</b> the same way each morning and bring the number.',
                     '<b>Ask your doctor which pills to take or hold</b> on dialysis mornings, especially blood pressure and diabetes medicines.',
                     'Wash the fistula arm with soap and water. Wear loose sleeves or a front-button shirt for the catheter.',
                     'Bring a jacket or blanket, a small snack if allowed, your medicine list and this booklet.'])),
                 box('amber', 'At the unit, before you start', ul([
                     'You are weighed, and your blood pressure, pulse and temperature are checked.',
                     'Tell the nurse if you had <b>fever, chills, chest pain, shortness of breath, vomiting, diarrhea or a fall</b> since the last session.',
                     'Tell them about <b>any new medicine</b> or a change in dose.',
                     'The amount of water to remove today is set from your weight gain and how you feel.']))
             )
    s2 = sec(2, 'Before <em>a session</em>', before, 'green')
    page1 = (s1 + fig('weeks', 'A four-week timeline of the first month on hemodialysis: getting started, learning your numbers, settling in, building your routine.',
                      '<b>Your first month, week by week.</b> Each week adds one skill.')
             + s2 + fig('before', 'Getting ready for a session: light meal, morning weight, asking about pills, clean access arm, loose clothes, and the checks at the unit.',
                        '<b>Before a session.</b> Your weight and how you feel decide how much water is removed.'))

    during = two(ul([
        'Two needles in your fistula, or the two lines of your catheter, connect you to the machine. Blood flows out, through the <b>dialyzer (artificial kidney)</b>, and back.',
        'The dialyzer removes <b>waste, extra potassium and extra water</b>. Only a small amount of blood is outside your body at any time.',
        'A session usually lasts <b>about 4 hours</b>, three times a week. You can rest, sleep, read, watch or listen to something.']),
        ul([
        '<b>Tell the nurse right away</b> if you feel dizzy, sweaty, yawning or sick to your stomach (low blood pressure), have <b>cramps</b>, chest pain, a headache, itching, or the needle site hurts or swells.',
        'Keep the access arm still and visible. Do not cover it with a blanket.',
        'Do not eat a heavy meal during dialysis; a large meal can drop your blood pressure.']))
    s3 = sec(3, 'During a session: <em>what the machine is doing</em>', during, 'blue')
    after = two(box('teal', 'After a session', ul([
                    'Feeling <b>washed out</b> for a few hours is common in the first weeks. Rest, then move gently. Ask your team if it lasts into the next day.',
                    '<b>Stand up slowly.</b> Sit on the edge of the bed or chair first.',
                    '<b>Needle sites:</b> press gently with clean gauze until the bleeding stops (usually about 10 minutes). Keep the bandage on for a few hours.',
                    'Do not drive yourself home in the first weeks. Ask a family member or arrange a ride.'])),
                box('red', 'Go back or call your unit if', ul([
                    'A needle site <b>oozes again</b>: press firmly for 10 minutes. Not stopped, or heavy at any time? <b>Call 911.</b>',
                    'The fistula thrill (buzz) is <b>gone</b>, or the arm becomes cold, pale or very painful.',
                    'You have <b>fever or chills</b>, chest pain, shortness of breath, or you faint.',
                    'You feel very weak, confused, or your heart feels like it is skipping.'])))
    s4 = sec(4, 'After <em>a session</em>', after, 'teal')
    page2 = (s3 + fig('during', 'Schematic of a hemodialysis session: blood flows from the access through the dialyzer and back; the dialyzer removes waste, potassium and water.',
                      '<b>During a session.</b> Speak up early: dizziness and cramps are easier to fix when caught early.')
             + s4 + fig('after', 'After a session: rest, stand up slowly, press needle sites with gauze, get a ride home, and the warning signs to come back.',
                        '<b>After a session.</b> Feeling tired is common at first. Bleeding, a lost thrill or fever are not.'))

    dw = two(ul([
        'Your <b>target (dry) weight</b> is your weight after dialysis when the extra water is gone: no swelling, breathing easily, blood pressure controlled, and not dizzy.',
        'Everything you gain between sessions is mostly <b>water</b>, not food. Your nurse will give you your daily limit for drinks and soup.',
        'Gaining too much means more water must be removed, which causes <b>cramps, low blood pressure</b> and strain on the heart.']),
        ul([
        'Your dry weight is <b>adjusted over the first weeks</b> and again when you gain or lose body weight. It is not fixed for life.',
        'Swelling, breathlessness, or blood pressure higher than usual can mean your dry weight is <b>too high</b>.',
        'Cramps, dizziness after dialysis or feeling drained can mean it is <b>too low</b>. Tell your team either way.']))
    s5 = sec(5, 'Your target weight <em>in plain words</em>', dw, 'blue')
    meds = ('<table class="nh-tbl"><tr><th style="width:44mm">Medicine</th><th>What to ask your doctor</th></tr>'
            '<tr><td class="lbl">Blood pressure pills</td><td>Should I take them before dialysis, or after? Some people need to hold a dose on dialysis mornings to avoid low blood pressure.</td></tr>'
            '<tr class="alt"><td class="lbl">Diabetes medicines and insulin</td><td>Do I lower my dose on dialysis days? Dialysis and a skipped meal can cause <b>low blood sugar</b>. Bring candy or juice and know the signs: shaking, sweating, confusion.</td></tr>'
            '<tr><td class="lbl">Phosphate binders</td><td>Take them <b>with meals</b>, not on an empty stomach, so they catch the phosphorus in food.</td></tr>'
            '<tr class="alt"><td class="lbl">EPO and iron</td><td>These are usually given at the unit to treat anemia. Ask your hemoglobin target.</td></tr>'
            '<tr><td class="lbl">Vitamins</td><td>Use only the kidney vitamins your team gives you. Dialysis removes some water-soluble vitamins.</td></tr>'
            '<tr class="alt"><td class="lbl">Painkillers and laxatives</td><td>Avoid NSAIDs (mefenamic acid, ibuprofen, naproxen) and magnesium or phosphate laxatives and enemas unless your doctor says yes.</td></tr>'
            '<tr><td class="lbl">Anything new</td><td>Antibiotics and many other medicines need a <b>kidney dose</b>. Tell every doctor and pharmacist: “I am on dialysis.”</td></tr></table>')
    s6 = sec(6, 'Medicines on <em>dialysis days</em>', meds, 'amber')
    page3 = (s5 + fig('dry-weight', 'Target weight explained: a bathroom scale, the extra water gained between sessions, and signs that the target is too high or too low.',
                      '<b>Your target (dry) weight.</b> Weigh yourself every morning and write it in your fluid and weight log.')
             + s6)

    every = two(ul([
        'Most people dialyze <b>three times a week</b>. The two-day gap over the weekend (Saturday to Monday, or Sunday to Tuesday) lets the most water and potassium build up.',
        'In a study of over 32,000 people, deaths, heart attacks and strokes were <b>highest on the day after the long gap</b> (Foley et al., 2011). Be extra careful with salt, water and high-potassium foods over the weekend.']),
        ul([
        'People who <b>skipped</b> one or more sessions a month had about <b>30% higher risk of death</b>, and those who often <b>shortened</b> sessions also did worse (Saran et al., 2003).',
        'If you must change a session (illness, travel, a typhoon), <b>call your unit to reschedule</b>. Do not just skip it.',
        'PhilHealth covers up to <b>156 sessions a year</b> as announced; ask your unit’s PhilHealth desk and the Malasakit Center about other help.']))
    s7 = sec(7, 'Why every <em>full session</em> matters', every, 'red')
    feel = two(box('blue', 'Feelings and family', ul([
                   'Sadness, worry or anger in the first weeks is common. Tell your team; help is available.',
                   'Bring a family member to a session so they learn too.',
                   'Many people go back to work or school. Ask your unit about session times that fit.',
                   'Gentle walking on non-dialysis days helps your energy, sleep and mood.'])),
               box('amber', 'Myths and facts', ul([
                   '<b>Myth:</b> once on dialysis I can eat and drink anything. <b>Fact:</b> dialysis three times a week does far less than healthy kidneys; food and fluid still matter.',
                   '<b>Myth:</b> one missed session is harmless. <b>Fact:</b> potassium and water can rise to dangerous levels, especially after the weekend.',
                   '<b>Myth:</b> dialysis makes the kidneys worse. <b>Fact:</b> the kidneys were already failing; dialysis does their job.',
                   '<b>Myth:</b> I will feel this tired forever. <b>Fact:</b> most people feel better after the first weeks, once anemia, fluid and dry weight are adjusted.'])))
    s8 = sec(8, 'Feelings, <em>myths and facts</em>', feel, 'blue')
    page4 = (s7 + fig('every-session', 'A weekly calendar with three dialysis days and the long two-day weekend gap, showing water and potassium building up.',
                      '<b>Every full session counts.</b> The long weekend gap is the riskiest stretch of the week.')
             + s8 + fig('call', 'When to call: 911 for chest pain, severe breathlessness or fainting; call the unit today for fever, a lost fistula thrill or bleeding; tell the nurse at the next session for cramps or itching.',
                        '<b>When to call.</b> Keep this page beside your phone.'))

    call = ('<table class="nh-tbl"><tr><th style="width:62mm">Whom to call</th><th>Name and number</th></tr>'
            + ''.join('<tr%s><td class="lbl">%s</td><td>%s</td></tr>' % (' class="alt"' if k % 2 else '', lab, f.i('wc'))
                      for k, lab in enumerate(['My dialysis unit', 'Charge nurse or after-hours line', 'My nephrologist',
                                               'My session days and time', 'My target (dry) weight', 'My daily fluid limit',
                                               'Nearest emergency room', 'Family member who can bring me']))
            + '</table>')
    s9 = sec(9, 'Whom <em>to call</em>', call
             + box('red', 'Call 911 or go to the emergency room now', ul([
                 '<b>Chest pain</b>, severe shortness of breath, or you cannot lie flat because of breathlessness.',
                 'Fainting, a very slow or irregular heartbeat, or new weakness of the face, arm or leg.',
                 'Bleeding from the access that does not stop with firm pressure.'])), 'red', divider=False)
    qs = f.chklist(['What is my target (dry) weight, and my daily fluid limit?', 'Which pills do I take or hold on dialysis days?',
                    'What were my potassium, phosphorus and hemoglobin this month?', 'What is my access plan, and when is my fistula ready?',
                    'How many PhilHealth sessions do I have left this year?', 'Whom do I call after hours or in a typhoon?'])
    s10 = sec(10, 'Questions to ask <em>this month</em>', qs, 'teal')
    s11 = sec(11, 'Remember', lang4('Go to every full session. Weigh yourself every morning. Tell the nurse early if you feel dizzy or crampy.',
                                    'Pumunta sa bawat buong sesyon. Timbangin ang sarili tuwing umaga. Sabihin agad sa nurse kung nahihilo o pinupulikat.',
                                    'Adto sa matag tibuok sesyon. Timbanga ang imong kaugalingon matag buntag. Sultihi dayon ang nurse kung malipong o kalambrehon.',
                                    'Munta ka king balang buung sesyon. Timbang mu ing sarili mu balang abak. Sabian mu agad ing nurse nung malulu ka o pupulikatan ka.'),
                'blue')
    page5 = s9 + s10 + s11
    pages = [('Week by Week and Before a Session', page1), ('During and After a Session', page2),
             ('Target Weight and Medicines', page3), ('Every Full Session and Feelings', page4), ('Whom to Call', page5)]
    return m, pages, [refs_b.RB[k] for k in ('KDOQI15HD', 'FOLEY11', 'SARAN03', 'USRDS25')]


CT.C[SLUG] = dict(
    example=('A worked example: Lolo Ramon, 67',
             '<p>Ramon, a retired teacher from Batangas with diabetes, started hemodialysis through a neck catheter after a hospital stay for breathlessness.</p>'
             '<ul><li><b>Week 1:</b> two short sessions gave him a headache, which the nurse expected. He learned his unit’s number and his Monday-Wednesday-Friday schedule.</li>'
             '<li><b>Week 2:</b> he gained <b>3.5 kg</b> over the weekend from sabaw and iced tea and had cramps on Monday. His nurse gave him a daily drink limit and he started a weight log.</li>'
             '<li><b>Week 3:</b> his blood sugar dropped during dialysis because he took his full insulin and skipped breakfast. His doctor lowered his dialysis-morning dose.</li>'
             '<li><b>Week 4:</b> his weekend gain fell to <b>2 kg</b>, his cramps stopped, and his fistula operation was scheduled so the catheter could come out.</li></ul>'),
    faq=[('Can I travel or go home to the province?', 'Yes, with planning. Ask your unit to arrange sessions at a dialysis center where you are going, and bring your latest labs, hepatitis results and prescription.'),
         ('Will my urine stop?', 'Not always right away. Tell your team how much you still pass. Protecting what is left helps, so avoid NSAIDs and ask before any contrast dye.'),
         ('Why am I so tired?', 'Anemia, fluid shifts, poor sleep and low mood all play a part, and most improve over the first weeks. Tell your team if tiredness lasts into the next day.'),
         ('Can I stop dialysis if I feel better?', 'Talk with your nephrologist first. A few people recover kidney function after acute kidney injury; most need dialysis long term or a transplant.')],
    clin=[('Guideline positions', [
            'KDOQI 2015 HD adequacy: thrice-weekly HD for most patients; target spKt/V 1.4 per session, minimum delivered 1.2; consider longer or additional sessions for large interdialytic weight gains, hypotension, or poor BP or volume control; consider incremental HD only with meaningful residual function.',
            'Initiation: short, low-efficiency first sessions (reduced blood flow and time) to prevent dialysis disequilibrium in patients with high urea; probe dry weight gradually over weeks.',
            'Risk window: mortality and hospitalization are highest in the first 90 to 120 days (USRDS); the long interdialytic interval carries excess death, MI, HF admission and stroke on the following day (Foley et al., 2011); skipping ≥1 session/month was associated with ~30% higher mortality in DOPPS (Saran et al., 2003).']),
          ('Practical points (Philippines)', [
            'Review dialysis-day dosing explicitly: hold or time antihypertensives for intradialytic hypotension; reduce insulin and sulfonylureas on dialysis days (glucose-containing dialysate and missed meals); binders with meals; renal dosing for antibiotics.',
            'Confirm the PhilHealth session count (up to 156 a year as announced) and Malasakit Center referral early; plan transport and a typhoon back-up unit.'])],
    links=[('guides/starting-dialysis-new-beginning', 'Starting dialysis'), ('guides/post-dialysis-fatigue', 'Post-dialysis fatigue'),
           ('guides/fluid-management-dialysis', 'Fluid management'), ('guides/hemodialysis-complications', 'Hemodialysis complications')],
    qr=('guides/starting-dialysis-new-beginning', 'Read the Starting Dialysis guide'),
    refs=[])
