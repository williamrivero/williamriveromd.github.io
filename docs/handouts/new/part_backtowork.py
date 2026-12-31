"""Going Back to Work After Starting Dialysis (December 17, 2026; second of Dr. Rivero's two work-and-dialysis handouts).

One builder for build_backtowork_handout.py, plus content.C and refs_b.RB. Unpublished until Dr. Rivero signs off.

Scope: when to go back, choosing a dialysis schedule that fits the job (in-center shifts, PD by day or night, home HD),
tiredness after dialysis and how to shorten it, protecting a fistula, catheter or PD catheter at work, fluids and
food at work (heat, canteen, baon), medicines at work, jobs that need extra care (driving, heights, heavy work, night
shift), money while adjusting (leave, SSS sickness benefit), a first-month plan, stop-and-call signs and questions.
Talking to the employer, rights and the letter are in rcm-explaining-dialysis-to-your-employer (linked, not repeated).
Overlap: guides/post-dialysis-fatigue, guides/intradialytic-hypotension, guides/dialysis-access-care, guides/home-
hemodialysis-philippines, guides/peritoneal-dialysis-ckd; handouts how-much-can-i-drink, catheter care, fistula
self-care, sodium food guide, first-month HD. All linked, not repeated.

Facts and where they were checked (December 16-17, 2026):
- Rayner et al., AJKD 2014;64:86-94 (DOPPS, 6,040 patients): recovery time < 2 h 32%, 2-6 h 41%, 7-12 h 17%, > 12 h 10%;
  shorter with full-time employment; longer with greater intradialytic weight loss and longer sessions; > 12 h linked
  to more hospitalization and death (not used under a reassurance line).
- Muehrer et al., CJASN 2011;6:489-496: keeping employment more likely with PD as first modality and predialysis EPO.
- KDOQI vascular access 2019 (Lok 2020): protect the access arm (no BP cuffs or needle sticks for blood tests), check
  the thrill; heavy-lifting limits are unit advice, so the handout says "ask your access team for a weight limit".
- ISPD 2023 catheter-related infection (Chow) / 2022 peritonitis (Li): hand hygiene and clean exchanges; exchange
  place at work = clean, private, well lit.
- SSS sickness benefit (sss.gov.ph, read Dec 16 2026), Labor Code Art. 95 SIL, CSC MC 41 s. 1998: see part_employer.py.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import Form, sec, box, ul, p, two, exists  # noqa: E402
from refs import R as REFS  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'clinical_b'))
import content as CT  # noqa: E402
import refs_b  # noqa: E402
from refs import doi  # noqa: E402
import part_employer as PE  # noqa: E402,F401  (registers the W_* references)

SLUG = 'rcm-back-to-work-on-dialysis'
ROOT = Path(__file__).resolve().parents[3]

R = {
 'W_RAYNER': 'Rayner, H. C., Zepel, L., Fuller, D. S., Morgenstern, H., Karaboyas, A., Culleton, B. F., Mapes, D. L., Lopes, A. A., Gillespie, B. W., Hasegawa, T., Saran, R., Tentori, F., Hecking, M., Pisoni, R. L., &amp; Robinson, B. M. (2014). Recovery time, quality of life, and mortality in hemodialysis patients: The Dialysis Outcomes and Practice Patterns Study (DOPPS). <em>American Journal of Kidney Diseases</em>, <em>64</em>(1), 86–94. ' + doi('10.1053/j.ajkd.2014.01.014'),
}
refs_b.RB.update(R)


def fig(name, alt, cap):
    if not (ROOT / 'images' / 'handouts' / 'print' / ('%s-%s.jpg' % (SLUG, name))).is_file():
        return ''
    return ('<figure class="nh-figblk" style="margin:1.5mm 0 2mm"><img src="../images/handouts/print/%s-%s.jpg" alt="%s" '
            'style="display:block;width:164mm;height:auto;margin:0 auto;border-radius:2mm">'
            '<figcaption class="nh-small" style="margin:1mm 2mm 0">%s</figcaption></figure>' % (SLUG, name, alt, cap))


tbl = PE.tbl


def builder():
    f = Form('btw')
    m = dict(slug=SLUG,
             title='Going Back to Work After Starting Dialysis',
             doc_title='Going Back to Work After Starting Dialysis',
             subject='A practical guide for Filipinos returning to work on dialysis: when to go back, choosing a dialysis schedule that fits your job (morning, afternoon or evening hemodialysis, peritoneal dialysis by day or night, home hemodialysis), tiredness after dialysis and how to shorten it, protecting your fistula, catheter or PD catheter at work, fluids and food at work, medicines, driving, heights, heavy and night-shift work, leave and the SSS sickness benefit, a first-month plan, warning signs and questions.',
             keywords='return to work, dialysis and work, hemodialysis schedule, dialysis shift, peritoneal dialysis at work, APD, home hemodialysis, post-dialysis fatigue, recovery time, fistula care at work, catheter care, fluid limit at work, baon, heat, driving after dialysis, night shift, SSS sickness benefit, service incentive leave, Philippines',
             guide='guides/post-dialysis-fatigue',
             more_guides=[('downloads/rcm-explaining-dialysis-to-your-employer', 'How to Explain Dialysis to Your Employer (handout)'),
                          ('guides/intradialytic-hypotension', 'Low blood pressure during dialysis'),
                          ('guides/dialysis-access-care', 'Dialysis access care'),
                          ('guides/peritoneal-dialysis-ckd', 'Peritoneal dialysis'),
                          ('guides/home-hemodialysis-philippines', 'Home hemodialysis in the Philippines'),
                          ('downloads/rcm-how-much-can-i-drink', 'How Much Can I Drink? (handout)'),
                          ('downloads/rcm-av-fistula-graft-self-care', 'Fistula and graft self-care (handout)'),
                          ('downloads/rcm-dialysis-catheter-care', 'Dialysis catheter care (handout)'),
                          ('downloads/rcm-sodium-food-guide', 'Sodium food guide (handout)')],
             tools=[],
             reviewed='December 17, 2026', reviewed_iso='2026-12-17',
             tag='Work guide · Dialysis', tag_color='teal', emoji='🧰',
             hero_title='Going Back to Work<br><em>After Starting Dialysis</em>',
             hero_sub='Fit dialysis around your job, beat the after-dialysis slump, and keep your access safe at work.<br><em>For office, field and self-employed workers.</em>',
             stats=[('3 in 4', 'people on hemodialysis recover from a session within 6 hours (DOPPS)'),
                    ('1 arm', 'to protect at work if you have a fistula: no heavy loads, no tight straps'),
                    ('120 days', 'a year of SSS sickness benefit if you qualify')])
    m['more_guides'] = [x for x in m['more_guides'] if exists(x[0])]

    s1 = sec(1, 'When can I <em>go back?</em>',
             p('Dialysis takes over the cleaning your kidneys can no longer do. As waste and extra fluid come down and anemia is treated, '
               'most people get back energy they had lost for months. Work can be part of getting well.')
             + two(box('teal', 'Usually ready when', ul([
                     'Your dialysis schedule is <b>fixed</b> and sessions run without problems.',
                     'Your weight gain between sessions is <b>within your limit</b>.',
                     'You can walk, climb stairs and think clearly through a normal day.',
                     'Your team says your access is ready for the work you do.'])),
                   box('amber', 'Wait or start lighter if', ul([
                     'You still have a <b>neck or chest catheter</b> and your job is wet, dusty or physical.',
                     'Your <b>new fistula</b> is still maturing and your job uses that arm hard.',
                     'You feel dizzy or faint after sessions.',
                     'You were in hospital recently: start with half days.']))),
             'teal', divider=False)
    s2 = sec(2, 'Pick a dialysis schedule <em>that fits your job</em>',
             tbl(['Option', 'Fits well with', 'Ask about'], [
                 ['<b>Early-morning</b> hemodialysis', 'Afternoon or evening jobs; jobs with a late start', 'Whether you can work after; most people need a short rest first'],
                 ['<b>Afternoon or evening</b> hemodialysis', 'Day jobs, office and school schedules', 'Whether your unit runs a late shift and has a free slot; transport home at night'],
                 ['<b>Peritoneal dialysis</b> (CAPD)', 'People who can do a clean exchange at work in about 30 to 40 minutes', 'A clean, private, well-lit room at work; where to keep bags'],
                 ['<b>Automated PD</b> (machine at night)', 'Full-time day work: dialysis happens while you sleep', 'Cost, PhilHealth coverage and training'],
                 ['<b>Home hemodialysis</b>', 'Flexible, longer or more frequent sessions', 'Whether a program near you offers it; see the home hemodialysis guide'],
             ], ['40mm', None, '62mm'])
             + p('Studies from the United States found that people who started on peritoneal dialysis were more likely to keep their jobs. '
                 'Ask about every option early; switching later is possible.', 'nh-small'),
             'blue')
    s3 = sec(3, 'Tired after dialysis? <em>You are not alone</em>',
             two(box('blue', 'What is normal', ul([
                     'In a study of 6,040 people on hemodialysis, about <b>1 in 3</b> felt recovered in under 2 hours and <b>4 in 10</b> within 2 to 6 hours.',
                     'Recovery took <b>longer</b> when more fluid had to be removed in one session.',
                     'Plan <b>light tasks</b> right after a session and harder work for non-dialysis days.'])),
                 box('green', 'What shortens it', ul([
                     'Keep your <b>weight gain small</b> between sessions, so less fluid is pulled off at once.',
                     'Eat a <b>protein-rich meal</b> on dialysis days, as your diet plan allows.',
                     'A short walk or stretch, then a <b>20 to 30 minute rest</b>, not a long nap.',
                     'If recovery takes <b>more than half a day</b>, tell your team: your dry weight, dialysis settings, blood count or blood pressure medicines may need a change.']))),
             'blue')
    s4 = sec(4, 'Protect your access <em>at work</em>',
             tbl(['Access', 'Do', 'Avoid'], [
                 ['<b>Fistula or graft</b>', 'Feel the buzz (thrill) every morning; wear gloves for rough work; carry bags on the other arm', 'Heavy loads on that arm (ask your team for a weight limit), tight straps, watches or ID bands; blood pressure cuffs or blood tests on that arm; sleeping on it'],
                 ['<b>Neck or chest catheter</b>', 'Keep the dressing dry and covered; wear a clean shirt; tape the lines so they cannot catch', 'Swimming, wading or hosing down; work that pulls on the lines; dusty work without a cover'],
                 ['<b>PD catheter</b>', 'Wash hands before touching it; keep the exit site dry and the tube secured under a belt', 'Straining and heavy lifting without asking your team (it can cause a hernia or leak); exchanges in a dusty or open place'],
             ], ['32mm', None, '70mm']),
             'red')
    s5 = sec(5, 'Fluids and food <em>at work</em>',
             two(box('teal', 'Fluids', ul([
                     'Bring <b>one marked bottle</b> with your share of the day’s fluid limit, and sip from a small cup.',
                     'Working in the <b>heat</b>? Sweat does not cancel your limit. Stay in the shade, wet your face and neck, and suck a slice of lemon or chew gum for thirst.',
                     'Weigh yourself in the morning: if you are far above your limit, call the unit.'])),
                 box('green', 'Food', ul([
                     '<b>Baon</b> beats the canteen: you control the salt (toyo, patis, bagoong, instant noodles) that makes you thirsty.',
                     'Ask for no sabaw and no extra sauce; skip bananas and other high-potassium snacks if you were told to limit potassium.',
                     'Take your <b>phosphate binder with the meal</b> you eat at work; keep a few at your desk or in your bag.']))),
             'green')
    s6 = sec(6, 'Jobs that need <em>extra care</em>',
             ul(['<b>Driving</b> (jeepney, tricycle, delivery, company car): do not drive right after a session if you feel dizzy, weak or sleepy. Blood pressure can drop after dialysis. Rest first, or have someone else drive you home.',
                 '<b>Heights and machines</b>: no ladders, scaffolds or power tools on dialysis days until you feel fully steady.',
                 '<b>Heavy or outdoor work</b> (farming, fishing, construction, warehouse): protect the access arm, shade and rest breaks, and ask your doctor exactly which tasks are safe.',
                 '<b>Night shift</b> (BPO, security, nursing): match your dialysis shift to your sleep. A session straight after a night shift with no sleep makes recovery slower.',
                 '<b>Self-employed</b> (sari-sari store, tricycle, online seller): set your work days around dialysis days, and ask a family member to cover the first hours after a session.']),
             'amber')
    s7 = sec(7, 'Money while you <em>adjust</em>',
             ul(['<b>Leave</b>: private-sector workers get at least <b>5 days</b> of paid service incentive leave a year after one year of service; your company may give more. Government workers earn <b>15 days</b> of sick leave a year.',
                 '<b>SSS sickness benefit</b>: <b>90%</b> of your average daily salary credit for each day off work, if you were confined at home or in hospital for <b>at least 4 days</b>, paid at least 3 months of contributions in the 12 months before the semester you got sick, and used your company sick leave first. Up to <b>120 days</b> a year. Notify your employer within <b>5 days</b> (self-employed and voluntary members notify SSS).',
                 '<b>PhilHealth</b> covers dialysis sessions; ask the unit about your benefit this year. A <b>PWD ID</b> may give 20% off medicines: ask your city or municipal PWD office (PDAO) whether you qualify.',
                 'Talking to HR, your rights and a sample letter are in the companion handout, <b>How to Explain Dialysis to Your Employer</b>.']),
             'blue')
    s8 = sec(8, 'My first month <em>back at work</em>',
             f.chklist(['My dialysis days and times are fixed, and work knows them',
                        'I have a doctor’s note on my fitness for work and any limits',
                        'I know my fluid limit and have a marked bottle for work',
                        'I pack baon on most work days',
                        'My binders and medicine list are in my bag',
                        'I know which tasks to avoid with my access',
                        'I planned light tasks for the hours after dialysis',
                        'I booked a review with my team after 4 weeks'], cols2=True),
             'teal')
    s9 = sec(9, 'Stop work and <em>get help</em>',
             two(box('red', 'Go to the emergency room now', ul([
                     'Chest pain, or breathless lying flat',
                     'Fainting, new confusion or weakness of one side',
                     'Heavy fistula bleeding (call 911 at once), or oozing that does not stop after 10 minutes of firm pressure',
                     'Fever or chills with a dialysis catheter',
                     'Very weak, or a slow or irregular pulse, after a missed session'])),
                 box('amber', 'Call your dialysis unit today', ul([
                     'No buzz in your fistula',
                     'A wet, loose or dirty catheter dressing',
                     'Cloudy PD fluid or belly pain',
                     'Weight far above your limit, or swollen legs',
                     'You will miss or shorten a session because of work']))),
             'red')
    s10 = sec(10, 'Questions to ask <em>your care team</em>',
              f.chklist(['Is my access ready for the work I do? What weight limit for that arm?',
                         'Is there a dialysis shift or a home option that fits my job better?',
                         'Why am I so tired after sessions, and what can we change?',
                         'Is it safe for me to drive home after dialysis?',
                         'Can you write a note on my fitness for work and my limits?']),
              'blue')
    page1 = fig('overview', 'A work week planned around dialysis: dialysis days with light tasks after the session, full work on the other days, rest and meals built in.',
                '<b>Plan the week around dialysis, not the other way around.</b>') + s1 + s2
    page2 = s3 + s4 + fig('access', 'Protecting a fistula, a neck catheter and a PD catheter at work: gloves and loads on the other arm, a dry covered dressing, a belt over the PD tube.',
                          '<b>Your access is your lifeline at work, too.</b>')
    page3 = s5 + s6 + s7
    page4 = s8 + s9 + s10
    pages = [('When to Go Back and Choosing Your Schedule', page1), ('Tiredness and Protecting Your Access', page2),
             ('Fluids, Food, Special Jobs and Money', page3), ('First Month, Warning Signs and Questions', page4)]
    return m, pages, [refs_b.RB[k] for k in ('W_RAYNER', 'W_MUEHRER')] + [REFS['LOK'], REFS['CHOW'], refs_b.RB['W_SSS'], refs_b.RB['W_LC95'], refs_b.RB['W_CSC']]


CT.C[SLUG] = dict(
    example=('A composite story: Mang Dado goes back to sea',
             '<p><i>A composite of several patients, with details changed; not a real person.</i> Mang Dado, 52, a fisherman from Quezon province, '
             'stopped fishing when his kidneys failed and started hemodialysis with a left-arm fistula.</p>'
             '<ul><li>He moved to the Monday, Wednesday and Friday afternoon shift, so he could fish at dawn on the other days.</li>'
             '<li>His nephew now hauls the nets on the left side of the bangka; Mang Dado steers and sorts the catch with his right arm, wearing gloves.</li>'
             '<li>He brings one marked bottle and his baon of rice, fish and vegetables, and no instant noodles.</li>'
             '<li>When he felt washed out for a whole day after sessions, his team found he was gaining too much fluid between sessions. With less salt and smaller sips, he now feels steady by evening.</li></ul>'),
    faq=[('Is it safe to work while on dialysis?', 'For most people, yes. Many jobs need no change except the schedule. Ask your team which tasks to avoid with your access.'),
         ('Can I work on my dialysis days?', 'Many people do, especially with a morning session and light work after. Some need the rest of the day; plan around how you feel after sessions.'),
         ('Will heavy work damage my fistula?', 'Pressure and heavy loads on the fistula arm can harm it. Use the other arm, avoid tight straps, and ask your team for your weight limit.'),
         ('I work at night. Which dialysis shift is best?', 'One that lets you sleep before or after, not one straight after a sleepless shift. Ask your unit what is available, or about peritoneal dialysis at home.'),
         ('What if I cannot work at all?', 'Tell your doctor and the unit social worker. Ask SSS about the sickness benefit and, for long illness, the disability benefit; ask your PDAO about a PWD ID.')],
    clin=[('Evidence', [
            'Rayner et al., 2014 (DOPPS, 6,040 HD patients): recovery time < 2 h 32%, 2-6 h 41%, 7-12 h 17%, > 12 h 10%; shorter with full-time employment and higher albumin; longer with greater intradialytic weight loss, longer sessions and lower dialysate sodium. Recovery time is a useful bedside question.',
            'Muehrer et al., 2011 (USRDS): PD as first modality and predialysis ESA associated with keeping employment.']),
          ('Practical points', [
            'Ask the recovery-time question at each review; if > 6 to 12 h, check IDWG and UF rate, dry weight, intradialytic hypotension, anemia, depression and sleep.',
            'Write a work-capacity note with the access-arm limit, post-session driving/heights advice and a review date; certify SSS sickness claims when confinement criteria are met.',
            'Match the shift to the job and offer PD/APD or home HD where feasible; involve the social worker early.'])],
    links=[('guides/post-dialysis-fatigue', 'Post-dialysis fatigue'), ('guides/dialysis-access-care', 'Dialysis access care')],
    qr=('guides/post-dialysis-fatigue', 'Read the post-dialysis fatigue guide'),
    refs=[])
