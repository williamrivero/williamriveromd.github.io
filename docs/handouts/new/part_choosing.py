"""Choosing My Kidney Treatment (December 11, 2026; Dr. Rivero's priority 2 of six new handouts, built fifth).

One builder for build_choosing_handout.py, plus its clinical-usefulness content, registered into
docs/handouts/clinical_b (content.C, refs_b.RB) when imported. Kept unpublished (data/handouts.json published:false,
tile only in NEW-TILES.md) until Dr. Rivero signs off.

Brief (plan doc, December 11, 2026): the site's first balanced side-by-side of in-center HD, PD, transplant and
conservative kidney management (CKM). Same rows for each option: routine, hours a week, home needs, caregiver role,
work, travel, diet, PhilHealth, who it suits. A values worksheet, questions for the team. CKM is active treatment with a
care plan, not "doing nothing". Each option points to its own guide; transplant detail stays in the transplant and
donation handouts.

Facts and where they were checked (December 11, 2026):
- PhilHealth (Dr. Rivero's live PhilHealth benefits handout, as of December 1, 2026): HD PHP 6,350 per session, up to
  156 sessions a year (up to PHP 990,600); PD Z benefit for adults (CAPD) PHP 389,640 or 510,140 a year depending on
  bags a day; living-donor transplant Z benefit raised to over PHP 1 million, deceased-donor about PHP 2.14 million
  (January 2025 announcements); post-transplant services covered by Circular 2025-0012. Always confirm with PhilHealth.
- Transplant: long-term mortality 48-82% lower among transplant recipients than among comparable wait-listed patients on
  dialysis; risk is higher in the first weeks after surgery and equalizes within months (Wolfe et al., NEJM 1999).
- CKM: in people over 75 with CKD 5, dialysis gave longer survival overall, but the advantage was lost in those with
  high comorbidity, especially ischemic heart disease (Murtagh et al., NDT 2007). KDIGO Controversies Conference on
  Supportive Care (Davison et al., Kidney Int 2015): conservative care is a planned, active pathway.
- PD: ISPD 2020 practice recommendations (Brown et al.): goal-directed PD, prescription shaped around the person's
  goals and life. CAPD is usually 3 to 4 exchanges a day of about 30 to 40 minutes; APD runs 8 to 10 hours at night.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import Form, sec, box, ul, p, two, steps, lang4  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'clinical_b'))
import content as CT  # noqa: E402
import refs_b  # noqa: E402
from refs import doi  # noqa: E402

SLUG = 'rcm-choosing-kidney-treatment'
ROOT = Path(__file__).resolve().parents[3]

R = {
 'DAVISON15': 'Davison, S. N., Levin, A., Moss, A. H., Jha, V., Brown, E. A., Brennan, F., Murtagh, F. E. M., Naicker, S., Germain, M. J., O’Donoghue, D. J., Morton, R. L., Obrador, G. T., &amp; Kidney Disease: Improving Global Outcomes. (2015). Executive summary of the KDIGO Controversies Conference on Supportive Care in Chronic Kidney Disease: Developing a roadmap to improving quality care. <em>Kidney International</em>, <em>88</em>(3), 447–459. ' + doi('10.1038/ki.2015.110'),
 'MURTAGH07': 'Murtagh, F. E. M., Marsh, J. E., Donohoe, P., Ekbal, N. J., Sheerin, N. S., &amp; Harris, F. E. (2007). Dialysis or not? A comparative survival study of patients over 75 years with chronic kidney disease stage 5. <em>Nephrology Dialysis Transplantation</em>, <em>22</em>(7), 1955–1962. ' + doi('10.1093/ndt/gfm153'),
 'ISPD20': 'Brown, E. A., Blake, P. G., Boudville, N., Davies, S., de Arteaga, J., Dong, J., Finkelstein, F., Foo, M., Hurst, H., Johnson, D. W., Johnson, M., Liew, A., Moraes, T., Perl, J., Shroff, R., Teitelbaum, I., Wang, A. Y., &amp; Warady, B. (2020). International Society for Peritoneal Dialysis practice recommendations: Prescribing high-quality goal-directed peritoneal dialysis. <em>Peritoneal Dialysis International</em>, <em>40</em>(3), 244–253. ' + doi('10.1177/0896860819895364'),
 'WOLFE99': 'Wolfe, R. A., Ashby, V. B., Milford, E. L., Ojo, A. O., Ettenger, R. E., Agodoa, L. Y., Held, P. J., &amp; Port, F. K. (1999). Comparison of mortality in all patients on dialysis, patients on dialysis awaiting transplantation, and recipients of a first cadaveric transplant. <em>New England Journal of Medicine</em>, <em>341</em>(23), 1725–1730. ' + doi('10.1056/NEJM199912023412303'),
 'PHIC26': 'Philippine Health Insurance Corporation. (2024–2025). <em>Hemodialysis package rate (effective October 9, 2024), peritoneal dialysis Z benefit (effective January 1, 2025), and kidney transplant Z benefit announcements</em>. https://www.philhealth.gov.ph/',
}
refs_b.RB.update(R)


def _dl(slug):
    return (ROOT / 'downloads' / (slug + '.html')).is_file()


def _more_guides():
    out = [('guides/hemodialysis-modalities', 'Kinds of hemodialysis'),
           ('guides/peritoneal-dialysis-ckd', 'Peritoneal dialysis'),
           ('guides/home-hemodialysis-philippines', 'Home hemodialysis in the Philippines'),
           ('guides/incremental-dialysis', 'Incremental dialysis'),
           ('guides/kidney-transplant', 'Kidney transplant'),
           ('guides/advance-care-planning-dialysis', 'Advance care planning'),
           ('guides/caregiver-guide-ckd', 'For caregivers'),
           ('guides/when-should-dialysis-start', 'When should dialysis start?'),
           ('downloads/rcm-kidney-transplant-philippines', 'Kidney transplant in the Philippines (handout)'),
           ('downloads/rcm-kidney-donation-philippines', 'Kidney donation (handout)'),
           ('downloads/rcm-philhealth-dialysis-transplant-benefits', 'PhilHealth benefits (handout)')]
    for s, lab in (('rcm-ckd-what-now', 'I have CKD: what do I do now? (handout)'),
                   ('rcm-first-month-hemodialysis', 'My first month on hemodialysis (handout)')):
        if _dl(s):
            out.append(('downloads/' + s, lab))
    return out


def fig(name, alt, cap):
    """A full-width picture block (1536 x 1024 art at 164 mm); floats as one block in the reflow."""
    return ('<figure class="nh-figblk" style="margin:1.5mm 0 2mm"><img src="../images/handouts/print/%s-%s.jpg" alt="%s" '
            'style="display:block;width:164mm;height:auto;margin:0 auto;border-radius:2mm">'
            '<figcaption class="nh-small" style="margin:1mm 2mm 0">%s</figcaption></figure>' % (SLUG, name, alt, cap))


def _opt(color, good, hard, suits):
    return two(box('green', 'What many people like', ul(good)),
               box('amber', 'What can be hard', ul(hard))) + box(color, 'It may suit you if', ul(suits))


def builder():
    f = Form('ck')
    m = dict(slug=SLUG,
             title='Choosing My Kidney Treatment',
             doc_title='Choosing My Kidney Treatment',
             subject='A balanced, plain-language guide for Filipino patients with kidney failure and their families comparing in-center hemodialysis, peritoneal dialysis, kidney transplant and conservative kidney management side by side: daily routine, hours, home needs, caregiver role, work, travel, diet, PhilHealth coverage and who each suits, with a values worksheet and questions for the care team.',
             keywords='choosing dialysis, kidney failure treatment options, hemodialysis vs peritoneal dialysis, PD, CAPD, APD, kidney transplant, conservative kidney management, supportive care, no dialysis, shared decision making, PhilHealth dialysis, PD Z benefit, transplant Z benefit, Philippines',
             guide='guides/hemodialysis-modalities',
             more_guides=_more_guides(),
             tools=[('guides/calc-starting-dialysis-planner', 'Starting dialysis planner')],
             reviewed='December 11, 2026', reviewed_iso='2026-12-11',
             tag='Patient guide · Treatment choices', tag_color='blue', emoji='🧭',
             hero_title='Choosing My<br><em>Kidney Treatment</em>',
             hero_sub='Four ways forward when the kidneys fail. Each one is a real treatment. The best one is the one that fits your body, your home and what matters most to you.<br><em>Read it with your family, then bring it to your team.</em>',
             stats=[('4', 'options: hemodialysis, peritoneal dialysis, transplant, and conservative care'),
                    ('0', 'wrong answers, as long as the choice is informed and yours'),
                    ('1', 'conversation to start early, before you feel sick')])

    s1 = sec(1, 'Four ways <em>forward</em>',
             p('When kidney function falls to about 10 to 15% of normal (eGFR under 15), the body starts to hold waste, acid, potassium and water. There are four ways to care for you from here. All four are <b>active treatment with a care team</b>. None of them is “giving up”.')
             + steps([
                 '<b>In-center hemodialysis (HD).</b> A machine cleans your blood at a dialysis unit, usually three times a week for about 4 hours.',
                 '<b>Peritoneal dialysis (PD).</b> Cleaning fluid goes into your belly through a soft tube and draws out waste and water. You do it yourself at home, every day.',
                 '<b>Kidney transplant.</b> A healthy kidney from a living or deceased donor does the work. It needs an operation and medicines every day for as long as the kidney works.',
                 '<b>Conservative kidney management (CKM).</b> No dialysis. Your team treats symptoms, anemia, fluid and diet, protects the kidney function you still have, and plans care with you and your family.'], 'blue')
             + box('blue', 'Before you choose', p('Choose <b>early</b>, while you feel well enough to think, learn and visit. People who plan ahead start treatment more safely, with a ready access (fistula or PD tube) instead of an emergency neck catheter. You can change your choice later, and many people do.')),
             'blue', divider=False)

    start = sec(2, 'When is it <em>time to start?</em>',
                two(ul(['Dialysis is usually started for <b>how you feel and what your body shows</b>, not for one number alone.',
                        'Common reasons: poor appetite, nausea or vomiting, itch that will not stop, breathlessness from fluid, swelling that pills no longer control, confusion, or a very high potassium or acid level.',
                        'Starting early “just because” the eGFR is low does not make people live longer; starting <b>planned</b>, with an access ready, is what keeps people safer.']),
                    box('red', 'Go to the emergency room now if', ul([
                        'You are very short of breath or cannot lie flat.',
                        'You are confused, very drowsy, or have a seizure.',
                        'Your heartbeat is very slow, fast or irregular, or you have chest pain.',
                        'You cannot keep food, drinks or medicines down.']))),
                'red')
    page1 = s1 + start + fig('four-options', 'Four paths when the kidneys fail: in-center hemodialysis, peritoneal dialysis at home, kidney transplant, and conservative kidney management.',
                     '<b>Four ways forward.</b> Each is real treatment with a care team.')

    s2 = sec(3, 'In-center <em>hemodialysis</em>',
             p('Two needles in a fistula (or a catheter) connect you to a machine. Your blood passes through a filter (the dialyzer) and comes back clean. Nurses and technicians run the machine; you rest, read or sleep.')
             + _opt('blue',
                    ['Trained staff do the treatment; you have <b>days off</b> in between.',
                     'You see your nurses, doctor and other patients often; many find support there.',
                     'Units are in most provinces; PhilHealth covers up to <b>156 sessions a year</b>.'],
                    ['About <b>12 hours a week</b> at the unit, plus travel and waiting. Fixed days and times.',
                     'Stricter limits on drinks, salt and potassium, because water builds up between sessions.',
                     'Needles each session; feeling washed out after; the long weekend gap is the riskiest time.'],
                    ['You prefer staff to do the treatment, or have no space or helper at home.',
                     'You can get to a unit three times a week.',
                     'You want regular contact with a team.']), 'blue')
    page2 = s2 + fig('hd-week', 'A week of in-center hemodialysis: three sessions of about four hours at the unit, travel time, and days off in between.',
                     '<b>In-center hemodialysis.</b> Fixed days at the unit, free days in between.')

    s3 = sec(4, 'Peritoneal dialysis <em>at home</em>',
             p('A soft tube (PD catheter) is placed in your belly in a small operation, ideally 2 to 4 weeks before you start. Your belly lining (peritoneum) works as the filter. There are two ways to do it:')
             + two(box('teal', 'CAPD: by hand, in the day', ul([
                       'Usually <b>3 to 4 exchanges a day</b>, about 30 to 40 minutes each.',
                       'Drain the used fluid, fill with fresh fluid, then go about your day.',
                       'No machine and no electricity needed.'])),
                   box('teal', 'APD: by machine, at night', ul([
                       'A machine (cycler) does the exchanges while you sleep, <b>8 to 10 hours</b>.',
                       'Days are mostly free.',
                       'Needs steady electricity; ask about power cuts and typhoons.']))
                   )
             + _opt('teal',
                    ['Treatment at home, on your own schedule; <b>fewer trips</b> to a unit.',
                     'Gentler and continuous, so often <b>fewer food and drink limits</b> than HD.',
                     'No needles. Easier to keep working, farming or going to school.',
                     'Often protects the urine you still make for longer.'],
                    ['It is <b>every day</b>, with no days off. You or a helper must learn it (training takes about 1 to 2 weeks).',
                     'Infection of the belly (peritonitis) if hands or connections are not clean.',
                     'Boxes of fluid need storage space; some weight gain from the sugar in the fluid.'],
                    ['You want independence and time at home, or live far from a unit.',
                     'You (or a family member) can learn clean steps and do them every day.',
                     'You have a clean, dry space and room for supplies.']), 'teal')
    home = box('teal', 'Is my home ready for PD?',
               f.chklist(['A clean, well-lit room or corner with a door I can close, away from pets, fans and dust',
                          'A table to work on, a sink or alcohol rub for hand cleaning, and a hook or stand for the bag',
                          'Dry space for about a month of fluid boxes (delivery is arranged by the PD center)',
                          'For APD: steady electricity, and a plan for brownouts and typhoons',
                          'Someone who can help if I am sick, and a phone to reach the PD nurse any time'], cols2=False))
    page3 = (s3 + fig('pd-day', 'A day on peritoneal dialysis: CAPD exchanges by hand during the day, or APD by machine at night, with the tube in the belly.',
                      '<b>Peritoneal dialysis.</b> Every day at home, by hand in the day or by machine at night.')
             + home + fig('home-ready', 'A home set up for peritoneal dialysis: clean room, table, hand washing, a hook for the bag, stored boxes, and power for the machine.',
                          '<b>A PD-ready home.</b> Clean, dry, and with space for supplies.'))

    s4 = sec(5, 'Other ways to do <em>hemodialysis</em>',
             two(box('blue', 'Home hemodialysis', ul([
                     'You and a trained helper run a hemodialysis machine at home, often more often and longer than in a unit.',
                     'Needs water treatment, power and a lot of training. It is <b>available in very few places</b> in the Philippines; ask your nephrologist.'])),
                 box('blue', 'Incremental (step-up) hemodialysis', ul([
                     'Some people who still make a good amount of urine <b>start with two sessions a week</b> and add the third when needed.',
                     'It needs close checks of urine output, potassium, fluid and symptoms. Ask if it fits you.']))),
             'blue')

    acc = sec(6, 'Getting ready: <em>your access</em>',
              p('Every option except conservative care needs a way in. Plan it <b>months ahead</b>, so you do not start with an emergency catheter in the neck.')
              + ('<table class="nh-tbl"><tr><th style="width:36mm">Access</th><th>For</th><th>When to place it</th><th>Good to know</th></tr>'
                 '<tr><td class="lbl">AV fistula</td><td>Hemodialysis</td><td>3 to 6 months before you need it</td><td>Your own vein joined to an artery in the arm; lowest infection risk; protect that arm from needles and blood pressure cuffs.</td></tr>'
                 '<tr class="alt"><td class="lbl">AV graft</td><td>Hemodialysis</td><td>2 to 4 weeks before</td><td>A soft tube under the skin when veins are too small for a fistula.</td></tr>'
                 '<tr><td class="lbl">PD catheter</td><td>Peritoneal dialysis</td><td>2 to 4 weeks before</td><td>A soft tube in the belly; keep the exit site clean and dry.</td></tr>'
                 '<tr class="alt"><td class="lbl">Neck catheter</td><td>Hemodialysis</td><td>When dialysis must start now</td><td>A bridge only: highest infection risk. Ask when your fistula will be ready.</td></tr></table>')
              + box('green', 'Protect your veins now', ul([
                  'Ask for blood tests and IV lines on the hand, not the arm planned for a fistula.',
                  'Say no to PICC lines unless your nephrologist agrees.'])), 'green')
    s5 = sec(7, 'Kidney <em>transplant</em>',
             p('A new kidney from a <b>living donor</b> (often a family member) or a <b>deceased donor</b> is placed low in the belly. Your own kidneys usually stay. For people who are healthy enough, a transplant offers the longest life and the most freedom.')
             + _opt('green',
                    ['No dialysis while the kidney works; <b>freer diet</b> and drinks.',
                     'Most people feel stronger and return to work, school and travel.',
                     'In a large study, people who got a transplant had <b>about half to four-fifths lower long-term risk of death</b> than similar people who stayed on the waiting list (Wolfe et al., 1999).'],
                    ['Many tests first (heart, infections, cancer screening, teeth). It can take months.',
                     '<b>Anti-rejection medicines every day</b>, on time, for as long as the kidney works; higher risk of infection.',
                     'Surgery risk in the first weeks; a kidney may not last forever, and some people return to dialysis later.'],
                    ['You are fit for surgery and can take medicines exactly as prescribed.',
                     'You have a willing, healthy donor, or can wait for a deceased-donor kidney.',
                     'You can reach a transplant center for frequent early follow-up.']), 'green')
    page4 = (s4 + acc + fig('access', 'Kinds of dialysis access: an arm fistula, an arm graft, a PD tube in the belly, and a neck catheter as a short-term bridge.', '<b>Your access.</b> Plan it early so it is ready when you need it.') + s5 + fig('transplant-path', 'The steps to a kidney transplant: evaluation tests, a donor, the operation, and anti-rejection medicines every day afterward.',
                           '<b>The transplant path.</b> Ask early: a transplant before dialysis is possible for some people.'))

    s6 = sec(8, 'Conservative kidney <em>management</em>',
             p('Some people, especially older people with serious heart disease or other illnesses, choose <b>not to start dialysis</b>. This is a real treatment plan, not “doing nothing”. The team keeps working to help you live as well as possible, at home, for as long as possible.')
             + two(box('navy', 'What the team does', ul([
                       'Treats <b>symptoms</b>: itch, breathlessness, poor appetite, nausea, poor sleep, pain.',
                       'Treats <b>anemia</b>, <b>fluid</b> and <b>potassium</b> with medicines and diet; protects the kidney function you still have.',
                       'Regular visits or calls; home care when needed.',
                       'Helps you and your family plan ahead: wishes, place of care, and who speaks for you.'])),
                   box('amber', 'What we know', ul([
                       'In one study of people over 75, dialysis gave longer life overall, but for those with <b>several serious illnesses, especially heart disease, the extra time was small or none</b> (Murtagh et al., 2007).',
                       'People on CKM spend less time in units and hospitals, and more at home.',
                       'You can <b>change your mind</b> and start dialysis later if it is still safe and possible.'])))
             + box('navy', 'It may suit you if', ul([
                 'You are older or frail, with other serious illnesses, and dialysis may add more burden than time.',
                 'Time at home with family and comfort matter most to you.',
                 'You have talked it through with your nephrologist and family.'])),
             'teal')
    page5 = s6 + fig('ckm', 'Conservative kidney management: a care team treating symptoms, anemia and fluid at home, with family and a written care plan.',
                     '<b>Conservative kidney management.</b> Active care at home, with a plan you make together.')

    cmp_rows = [
        ('Where', 'Dialysis unit', 'Home', 'Hospital for surgery, then home', 'Home and clinic'),
        ('Time it takes', 'About 12 hours a week at the unit, plus travel', 'Every day: 4 exchanges (CAPD) or 8 to 10 hours at night (APD)', 'Many tests first; frequent visits the first months', 'Clinic visits every few weeks or months'),
        ('Needles or surgery', 'Fistula operation; needles each session', 'Small operation for the PD tube', 'Major operation', 'None for dialysis'),
        ('Food and drinks', 'Strictest limits on drinks, salt, potassium', 'Fewer limits; often more protein', 'Freest diet once stable', 'Gentle limits to ease symptoms'),
        ('Work and travel', 'Fixed schedule; book units when traveling', 'Flexible; supplies travel with you', 'Most freedom once stable', 'As able; plan with your team'),
        ('Family helper', 'Rides to and from the unit', 'Often learns PD; helps when you are sick', 'Donor (if living); helps with medicines', 'Helps with care at home'),
        ('PhilHealth (as announced)', '₱6,350 a session, up to 156 a year', 'PD Z benefit: ₱389,640 or ₱510,140 a year (adults)', 'Z benefit: over ₱1 million (living donor)', 'Consults, labs and medicines; ask your center'),
    ]
    tbl = ('<table class="nh-tbl" style="font-size:8.6pt"><tr><th style="width:26mm"></th><th>In-center HD</th><th>Peritoneal dialysis</th><th>Transplant</th><th>Conservative care</th></tr>'
           + ''.join('<tr%s><td class="lbl">%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (((' class="alt"' if k % 2 else ''),) + r)
                     for k, r in enumerate(cmp_rows)) + '</table>')
    s7 = sec(9, 'Side by side', tbl
             + p('<span class="nh-small">PhilHealth amounts are as announced (hemodialysis rate effective October 9, 2024; PD Z benefit January 1, 2025; transplant Z benefit January 2025). Rules change: always confirm with PhilHealth and your center’s PhilHealth desk.</span>'),
             'amber')

    four = box('blue', 'Four people, four choices (composite stories; names are invented)', ul([
        '<b>Mang Ben, 64, tricycle driver, Tarlac: in-center HD.</b> He lives five minutes from a unit and likes that the nurses do everything. He drives in the morning and dialyzes Monday, Wednesday and Friday afternoons.',
        '<b>Jenny, 34, teacher, Cebu: PD by machine at night.</b> She connects at 10 PM and is free by 7 AM, so she still teaches full days. Her husband learned the steps too.',
        '<b>Rodel, 41, OFW back home, Davao: living-donor transplant.</b> His sister donated a kidney after six months of tests. He takes his medicines at 8 AM and 8 PM, on the dot, every day.',
        '<b>Lola Pacing, 86, Iloilo: conservative care.</b> With heart failure and poor mobility, she chose to stay home. Her nephrologist and a home-care nurse treat her itch, fluid and anemia, and her family knows her wishes.']))
    page6 = s7 + four + fig('compare', 'A side-by-side comparison of hemodialysis, peritoneal dialysis, transplant and conservative care: time, place, diet, freedom and helper.',
                     '<b>Side by side.</b> No option is best for everyone.')


    fam = sec(10, 'Talking it over <em>with your family</em>',
              two(box('teal', 'Questions to talk through at home', ul([
                      'Who can bring me to the unit, or learn PD with me?',
                      'Who will help if I am sick or in the hospital?',
                      'Can we change the house for PD supplies, or move closer to a unit?',
                      'If I become too sick to decide, who will speak for me, and do they know my wishes?'])),
                  box('amber', 'Costs beyond PhilHealth', ul([
                      '<b>Transport</b> three times a week for HD, or delivery and storage for PD.',
                      '<b>Medicines</b> not in the package: blood pressure pills, binders, vitamins; anti-rejection medicines after a transplant.',
                      '<b>Lost work</b> for you and your helper.',
                      'Ask about the <b>Malasakit Center</b>, PCSO, LGU help, and your company or SSS benefits.'])))
              + p('It is normal for family members to disagree. Ask your team for a <b>family meeting</b>, so everyone hears the same information and your voice comes first.'), 'teal')
    vals = ('<table class="nh-tbl"><tr><th>What matters to me</th><th style="width:16mm">Not much</th><th style="width:16mm">Some</th><th style="width:16mm">A lot</th></tr>'
            + ''.join('<tr%s><td>%s</td><td style="text-align:center">%s</td><td style="text-align:center">%s</td><td style="text-align:center">%s</td></tr>'
                      % (' class="alt"' if k % 2 else '', t, f.c('v'), f.c('v'), f.c('v'))
                      for k, t in enumerate(['Time at home with my family', 'Keeping my job, farm, business or school',
                                             'Traveling or going home to the province', 'Living as long as possible',
                                             'Fewer trips to hospitals and units', 'Not having needles or operations',
                                             'Eating and drinking more freely', 'Not depending on others for my care',
                                             'Not being a burden on my family’s money', 'Comfort and fewer symptoms']))
            + '</table>')
    s8 = sec(11, 'What matters <em>most to me</em>',
             p('Tick one box for each line. Then look at which options give you more of what you ticked “A lot”. Share this page with your family and your team.') + vals,
             'green')
    page7 = fam + fig('family', 'A Filipino family at the kitchen table talking through kidney treatment choices with a booklet: rides, helping with PD, costs and wishes.', '<b>Decide together.</b> Your voice comes first; your family helps carry it.') + s8 + fig('values', 'A balance of personal values: time at home, work, travel, living longer, fewer hospital trips, comfort, with the four treatment options.',
                     '<b>What matters most to you?</b> Your values help choose the path.')

    myths = box('amber', 'Myths and facts', ul([
        '<b>Myth:</b> once you start dialysis you can never stop or switch. <b>Fact:</b> many people move from HD to PD or the reverse, or get a transplant later.',
        '<b>Myth:</b> choosing no dialysis means the doctors stop caring for you. <b>Fact:</b> conservative care is active treatment with regular visits and home support.',
        '<b>Myth:</b> PD is only for young people. <b>Fact:</b> many older people do PD with a family member’s help.',
        '<b>Myth:</b> a transplant is only for the rich. <b>Fact:</b> PhilHealth has a transplant Z benefit; ask the transplant center’s coordinator about your share.',
        '<b>Myth:</b> herbal medicine can replace dialysis. <b>Fact:</b> no herb removes waste and water the way dialysis does, and some harm the kidneys more.']))
    s9 = sec(12, 'Myths, facts and <em>questions</em>', myths
             + f.chklist(['Which options are possible for me, and which do you recommend? Why?',
                          'How much time do I likely have to decide? What would make it urgent?',
                          'Can I visit a dialysis unit and a PD patient before I choose?',
                          'Am I a possible transplant candidate? Can my relative be tested as a donor?',
                          'What would conservative care look like for me, month by month?',
                          'What access do I need (fistula or PD tube), and when should it be placed?',
                          'What will each option cost my family after PhilHealth?',
                          'If I choose one option, how and when can I change?'], hint='q'), 'amber')
    notes = ('<table class="nh-tbl"><tr><th style="width:58mm">My decision notes</th><th></th></tr>'
             + ''.join('<tr%s><td class="lbl">%s</td><td>%s</td></tr>' % (' class="alt"' if k % 2 else '', lab, f.i('dn'))
                       for k, lab in enumerate(['The option I am leaning toward', 'Why it fits me', 'My biggest worry',
                                                'Who will help me', 'My next step and date', 'Talked with (family, team)']))
             + '</table>')
    s10 = sec(13, 'My <em>decision notes</em>', notes, 'blue', divider=False)
    s11 = sec(14, 'Remember', lang4('There are four ways forward, and each is real care. Choose early, choose with your family, and you can change later.',
                                    'May apat na daan, at bawat isa ay tunay na gamutan. Pumili nang maaga, kasama ang pamilya, at puwede kang magbago mamaya.',
                                    'Adunay upat ka dalan, ug ang matag usa tinuod nga pagtambal. Pagpili og sayo, uban sa imong pamilya, ug mahimo ka pang mausab unya.',
                                    'Atin apat a dalan, at balang metung tutung panulu. Mamili ka agad, kayabe ing pamilya mu, at malyari kang mamalit isip kaibat.'),
              'blue')
    page8 = s9 + s10 + s11
    pages = [('Four Ways Forward', page1), ('In-Center Hemodialysis', page2), ('Peritoneal Dialysis at Home', page3),
             ('Other Hemodialysis and Transplant', page4), ('Conservative Kidney Management', page5),
             ('Side by Side', page6), ('What Matters Most to Me', page7), ('Questions and Decision Notes', page8)]
    return m, pages, [refs_b.RB[k] for k in ('DAVISON15', 'ISPD20', 'MURTAGH07', 'PHIC26', 'WOLFE99')]


CT.C[SLUG] = dict(
    example=('A worked example: Aling Cora, 58',
             '<p>Cora sells vegetables at the public market in Pampanga. Her eGFR fell to 12, and her nephrologist asked her to choose before she felt sick.</p>'
             '<ul><li><b>What mattered most:</b> keeping her stall, helping with her apo, and not depending on her children for rides three times a week.</li>'
             '<li><b>What she learned:</b> her brother wanted to be tested as a donor, but the tests would take months. Her home had a clean back room and her daughter could learn PD with her.</li>'
             '<li><b>Her choice:</b> PD (CAPD) first, with her name on the transplant list and her brother’s tests started at the same time. Her PD tube was placed four weeks before she started, so she never needed a neck catheter.</li>'
             '<li><b>One year later:</b> still at her stall, doing exchanges at 6 AM, noon, 5 PM and bedtime, and her brother’s tests are nearly done.</li></ul>'),
    faq=[('Is PD less effective than hemodialysis?', 'For most people, survival on PD and on hemodialysis is similar, especially in the first years. The better choice is the one you can do well and safely.'),
         ('Can I start with no fistula?', 'Yes, but then you usually start with a catheter in the neck, which carries more infection risk. Planning early lets a fistula or PD tube be ready on time.'),
         ('Who decides?', 'You do, with your family and your team. Your doctor should explain each option, recommend what fits you, and respect your choice.'),
         ('Can I work while on dialysis?', 'Many people do. PD and night-time machine PD fit work hours best; some units offer early-morning or evening hemodialysis shifts. Tell your employer what you need.'),
         ('Can older people get a transplant?', 'Age alone does not rule it out. What matters is heart health, other illnesses and fitness for surgery. Ask to be evaluated.'),
         ('Does dialysis hurt?', 'The fistula needles sting for a moment; numbing cream can help. PD exchanges do not hurt, though a full belly can feel heavy at first.'),
         ('What if I choose conservative care and change my mind?', 'Tell your team. If dialysis is still safe for you, they can plan an access and start it.')],
    clin=[('Guideline positions', [
            'KDIGO Controversies on Supportive Care (Davison et al., 2015): offer conservative kidney management as a planned, active pathway with symptom control, advance care planning and family support; use shared decision-making for all modality choices.',
            'ISPD 2020: goal-directed PD, prescription shaped around the patient’s goals, residual function and life; avoid a “one-size” clearance target that drives burden without benefit.',
            'Transplant: refer early (eGFR under 20 in progressive CKD in KDIGO 2020 candidate guidance); pre-emptive living-donor transplant gives the best outcomes. Long-term mortality is 48–82% lower in recipients than in comparable wait-listed patients (Wolfe et al., 1999).',
            'Elderly with high comorbidity: the survival advantage of dialysis over CKM can be small or absent, especially with ischemic heart disease (Murtagh et al., 2007); discuss expected trajectory honestly.']),
          ('Practical points (Philippines)', [
            'PhilHealth as announced: HD ₱6,350/session up to 156/yr; PD Z benefit ₱389,640 or ₱510,140/yr for adults on CAPD; living-donor transplant Z benefit over ₱1 million. Confirm current circulars; register the patient in the PhilHealth Dialysis Database early.',
            'Offer a unit visit and a PD patient meeting before the decision; plan access 3–6 months ahead (fistula) or 2–4 weeks (PD catheter); document the CKM plan and advance directive in the chart.'])],
    links=[('guides/hemodialysis-modalities', 'Kinds of hemodialysis'), ('guides/peritoneal-dialysis-ckd', 'Peritoneal dialysis'),
           ('guides/kidney-transplant', 'Kidney transplant'), ('guides/advance-care-planning-dialysis', 'Advance care planning')],
    qr=('guides/hemodialysis-modalities', 'Read the dialysis options guide'),
    refs=[])
