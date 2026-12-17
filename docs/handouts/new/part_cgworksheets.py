"""Caregiver Worksheets (December 17, 2026; gap handout for the Family caregiver starter pack).

A fillable companion to rcm-caring-for-someone-with-kidney-disease, built with the Care Plan's inline form fields, so it
fills on screen, in Prepare & print (/downloads/prepare?h=<slug>), or by pen. One sheet per page (no reflow), so a family
can print only the sheets it wants. Kept unpublished (data/handouts.json published:false, no NEW-TILES row) until
Dr. Rivero signs off.

Pilot sheets (starter-packs plan, Dec 17 2026: the four with no equivalent on the site): 1 Our week of care, 2 Who does
what, 3 Handover sheet for a relief caregiver, 4 How am I doing? (a weekly self-check that is NOT scored: published burden
scales such as the Zarit interview carry license terms, so none is copied or adapted). Home readings point to the existing
logs instead of a new log page. Medicine timetable, visit planner and fridge emergency page wait for Dr. Rivero's go.

Facts: NCMH crisis hotline 1553 (as the caregiver handout already cites); caregiver quality of life evidence from
Gilbertson et al., AJKD 2019 (already verified for the caregiver handout).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import sec, box, ul, p, two  # noqa: E402
from part_careplan import InlineForm  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'clinical_b'))
import refs_b  # noqa: E402
from refs import doi  # noqa: E402

SLUG = 'rcm-caregiver-worksheets'
ROOT = Path(__file__).resolve().parents[3]

refs_b.RB.setdefault('CG_GILB19', 'Gilbertson, E. L., Krishnasamy, R., Foote, C., Kennard, A. L., Jardine, M. J., &amp; Gray, N. A. (2019). Burden of care and quality of life among caregivers for adults receiving maintenance dialysis: A systematic review. <em>American Journal of Kidney Diseases</em>, <em>73</em>(3), 332–343. ' + doi('10.1053/j.ajkd.2018.09.006'))

DAYS = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']


def _tbl(head, rows, widths, cls='nh-tbl log'):
    th = ''.join('<th%s>%s</th>' % (' style="width:%s"' % w if w else '', h) for h, w in zip(head, widths))
    return '<table class="%s"><tr>%s</tr>%s</table>' % (cls, th, ''.join(
        '<tr%s>%s</tr>' % (' class="alt"' if k % 2 else '', r) for k, r in enumerate(rows)))


def builder():
    f = InlineForm('cw')
    m = dict(slug=SLUG,
             title='Caregiver Worksheets: Our Week, Who Does What, Handover and How Am I Doing?',
             doc_title='Caregiver Worksheets',
             subject='Fillable worksheets for Filipino families caring for a person with kidney disease or on dialysis: a seven-day care calendar, a who-does-what task list with back-ups and phone numbers, a one-page handover sheet for a relief caregiver, and a weekly self-check for the caregiver that is not scored, with where to get help. One sheet per page; fill on screen or by pen.',
             keywords='caregiver worksheet, caregiver planner, family care rota, dialysis schedule, caregiver handover, relief caregiver, respite, caregiver stress, caregiver self-check, tagapag-alaga, kidney disease, dialysis, Philippines',
             guide='guides/caregiver-guide-ckd',
             more_guides=[('downloads/rcm-caring-for-someone-with-kidney-disease', 'Caring for Someone With Kidney Disease (handout)'),
                          ('downloads/rcm-medication-list-wallet-card', 'Medication list and wallet card (handout)'),
                          ('downloads/rcm-emergency-red-flag-card', 'Emergency red-flag card (handout)'),
                          ('downloads/rcm-fluid-weight-log-dialysis', 'Fluid and weight log (handout)'),
                          ('downloads/rcm-home-bp-weight-log', 'Home blood pressure and weight log (handout)'),
                          ('downloads/rcm-pd-exchange-exit-site-log', 'PD exchange and exit-site log (handout)')],
             tools=[('drugs/med-scheduler', 'Med Scheduler (prints a medicine timetable)')],
             reviewed='December 17, 2026', reviewed_iso='2026-12-17',
             tag='Family worksheets · Fill in together', tag_color='teal', emoji='🗂️',
             hero_title='Caregiver<br><em>Worksheets</em>',
             hero_sub='Four sheets that turn “we will all help” into names, days and phone numbers, and one that checks on the person doing the caring.<br><em>Fill them in at a family meeting. Print only the sheets you need.</em>',
             disclaimer='These sheets are filled in by your family and do not replace advice from the care team. Prepare &amp; print on renalcarematters.com fills them on your device; the site keeps no copy.',
             no_reflow=True,
             stats=[('7', 'days on one page: dialysis, rides, visits, labs, refills'),
                    ('1', 'name and one back-up for every job'),
                    ('0', 'scores: the self-check is for you, not a test')])

    # ---- Sheet 1: our week
    rows_def = ['Dialysis or PD (time)', 'Who brings, who fetches', 'Who stays with the patient', 'Clinic visit or lab test',
                'Medicine refill or pharmacy', 'Meals: who cooks', 'Caregiver’s rest time', 'Other']
    rows = ['<td class="lbl">%s</td>%s' % (lab, ''.join('<td>%s%s%s</td>' % (f.i('wk'), '<div style="height:1.2mm"></div>', f.i('wk')) for _ in DAYS)) for lab in rows_def]
    week = (p('Week of ' + f.i('wd', '50mm') + ' &nbsp; Patient ' + f.i('wp', '80mm'))
            + _tbl(['', *DAYS], rows, ['38mm'] + [None] * 7)
            + p('Tip: put this sheet on the refrigerator. Circle the day after the long dialysis gap: that is the day to watch fluid and potassium most closely.', 'nh-small'))
    s1 = sec(1, 'Sheet 1: <em>our week of care</em>', week, 'teal', divider=False)

    # ---- Sheet 2: who does what
    jobs = ['Medicines: pill box each week', 'Medicine refills and pharmacy', 'Shopping and cooking (kidney diet)',
            'Dialysis rides (to and from)', 'Waiting at the unit', 'Access care or PD exchanges help',
            'Daily weight and blood pressure', 'Lab tests and appointments', 'PhilHealth, papers and money',
            'Night watch', 'Household chores', 'Relief for the main caregiver']
    jr = ['<td class="lbl">%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td>' % (j, f.i('who'), f.i('bk'), f.i('ph'), f.i('ho')) for j in jobs]
    s2 = sec(2, 'Sheet 2: <em>who does what</em>',
             _tbl(['Job', 'Who', 'Back-up', 'Phone', 'How often'], jr, ['52mm', None, None, '30mm', '24mm'])
             + p('Main caregiver ' + f.i('mc', '44mm') + ' &nbsp; Family spokesperson for the care team ' + f.i('sp', '34mm'))
             + p('Family meeting on ' + f.i('fm', '40mm') + ' &nbsp; We review this sheet again on ' + f.i('rv', '40mm'))
             + two(box('green', 'Good to agree on', ul([
                       'Every job has <b>one name and one back-up</b>.',
                       'Family abroad can take jobs too: paying for rides, ordering medicines online, calling the unit.',
                       'The main caregiver gets <b>a fixed day or half-day off</b> each week.'])),
                   box('amber', 'Keep the patient in charge', ul([
                       'Ask the patient which jobs they still want to do themselves.',
                       'Doing what they can keeps their strength and dignity.',
                       'Decisions about treatment stay theirs whenever they are able.']))), 'blue', divider=False)

    # ---- Sheet 3: handover
    head = ('<table class="nh-tbl"><tr><td class="lbl" style="width:30mm">Patient</td><td>%s</td><td class="lbl" style="width:26mm">Date</td><td style="width:34mm">%s</td></tr>'
            '<tr class="alt"><td class="lbl">Left by</td><td>%s</td><td class="lbl">Phone</td><td>%s</td></tr>'
            '<tr><td class="lbl">Relief caregiver</td><td>%s</td><td class="lbl">Until</td><td>%s</td></tr></table>'
            % (f.i('hp'), f.i('hd'), f.i('hl'), f.i('hlp'), f.i('hr'), f.i('hu')))
    routine = _tbl(['Time', 'What happens', 'Done'],
                   ['<td>%s</td><td>%s</td><td class="c">%s</td>' % (f.i('rt'), f.i('rw'), f.c('rd')) for _ in range(6)],
                   ['24mm', None, '14mm'])
    medsdue = _tbl(['Time', 'Medicine and dose', 'Given'],
                   ['<td>%s</td><td>%s</td><td class="c">%s</td>' % (f.i('mt'), f.i('mm'), f.c('mg')) for _ in range(5)],
                   ['24mm', None, '14mm'])
    today = ('<table class="nh-tbl"><tr><td class="lbl" style="width:52mm">Dialysis today?</td><td>%s No %s Yes, at %s Ride: %s</td></tr>'
             '<tr class="alt"><td class="lbl">Drinks allowed today (all fluids)</td><td>%s mL, about %s glasses</td></tr>'
             '<tr><td class="lbl">Foods to avoid today</td><td>%s</td></tr>'
             '<tr class="alt"><td class="lbl">Access</td><td>%s Fistula or graft arm: %s (no blood pressure cuff, no tight sleeves, no lifting) %s Catheter: keep dry, do not open %s PD: exchanges at %s</td></tr></table>'
             % (f.c('dn'), f.c('dy'), f.i('dt', '20mm'), f.i('dr', '40mm'), f.i('fa', '22mm'), f.i('fg', '12mm'), f.i('fav'),
                f.c('af'), f.i('aa', '16mm'), f.c('ac'), f.c('ap'), f.i('apt', '40mm')))
    s3 = sec(3, 'Sheet 3: <em>handover for a relief caregiver</em>',
             head + today
             + two('<div class="nh-small" style="margin:1mm 0"><b>Today’s routine</b></div>' + routine,
                   '<div class="nh-small" style="margin:1mm 0"><b>Medicines due while I am away</b></div>' + medsdue)
             + two(box('red', 'Call 911 or go to the ER', ul([
                       'Severe breathlessness or cannot lie flat', 'Chest pain, fainting, a seizure',
                       'New confusion or weakness of the face, arm or leg', 'Bleeding from the access that does not stop with firm pressure'])),
                   box('amber', 'Call me and the unit', ul([
                       'Vomiting, diarrhea, fever', 'A cloudy PD bag, or the fistula buzz is gone',
                       'Very little urine, new swelling', 'A fall, or any new medicine'])))
             + '<table class="nh-tbl"><tr><td class="lbl" style="width:44mm">Dialysis unit</td><td>%s</td><td class="lbl" style="width:24mm">Doctor</td><td>%s</td></tr>'
               '<tr class="alt"><td class="lbl">Nearest emergency room</td><td colspan="3">%s</td></tr>'
               '<tr><td class="lbl">Notes for the next caregiver</td><td colspan="3">%s</td></tr></table>'
             % (f.i('hu1'), f.i('hdr'), f.i('her'), f.i('hn')), 'red', divider=False)

    # ---- Sheet 4: how am I doing
    items = ['I felt tired even after sleeping.', 'I slept badly or too little.', 'I skipped my own meals, medicines or checkups.',
             'I felt irritable, tearful or hopeless.', 'I had no time at all for myself.', 'I felt alone with the caring.',
             'Money worries kept me awake.', 'My back, joints or health suffered from lifting or long hours.']
    chk = _tbl(['This week…', 'Not this week', 'Some days', 'Most days'],
               ['<td class="lbl">%s</td><td class="c">%s</td><td class="c">%s</td><td class="c">%s</td>' % (it, f.c('n'), f.c('s'), f.c('m')) for it in items],
               [None, '24mm', '22mm', '22mm'])
    s4 = sec(4, 'Sheet 4: <em>how am I doing?</em> <span class="nh-small">(for the caregiver)</span>',
             p('My name ' + f.i('sn', '70mm') + ' &nbsp; Week of ' + f.i('sw', '44mm'))
             + chk
             + p('There is no score. Tick honestly; nobody grades this sheet. If you ticked <b>Most days</b> anywhere, or the same box two weeks in a row, it is time to share the load and talk to someone.', 'nh-small')
             + '<table class="nh-tbl"><tr><td class="lbl" style="width:62mm">One thing I need help with this week</td><td>%s</td></tr>'
               '<tr class="alt"><td class="lbl">Whom I will ask</td><td>%s</td></tr>'
               '<tr><td class="lbl">One thing I will do for myself</td><td>%s</td></tr></table>' % (f.i('nh'), f.i('wa'), f.i('me'))
             + two(box('teal', 'Where to get help', ul([
                       'The dialysis unit <b>social worker</b> or nurse: ask about caregiver classes and support groups.',
                       'Your own doctor: your health counts too.',
                       'Family, friends, your parish or community; patient support groups.',
                       'Money help: PhilHealth, the senior citizen or PWD discount, Malasakit Center, PCSO, DSWD.'])),
                   box('red', 'If you have thoughts of harming yourself or the person you care for', ul([
                       '<b>Tell a doctor today</b>, or call the National Center for Mental Health crisis line <b>1553</b>.',
                       'In danger now: call <b>911</b>.',
                       'You are not a bad caregiver for feeling this. You need support, and it exists.']))), 'amber', divider=False)

    s5 = sec(5, 'Readings at home <em>and the other sheets</em>',
             ul(['<b>Weight, blood pressure, drinks:</b> use the Fluid and Weight Log (hemodialysis), the Home Blood Pressure and Weight Log, or the PD Exchange and Exit-Site Log. They are free on renalcarematters.com.',
                 '<b>Medicine timetable:</b> the Med Scheduler on the site prints one from the patient’s own medicine list.',
                 '<b>Emergency card:</b> fill in the card in Caring for Someone With Kidney Disease, or the Emergency Red-Flag Card, and keep one on the refrigerator.',
                 '<b>Privacy:</b> filled in on screen with Prepare &amp; print, these sheets stay on your device. The site does not receive or keep what you type.'])
             + p('Caring for someone on dialysis is real work. Studies across many countries find that dialysis caregivers often have a lower quality of life than other people their age, much like caregivers in other long illnesses (Gilbertson et al., 2019). Sharing the work is part of the treatment.', 'nh-small'),
             'teal', divider=False)
    pages = [('Our Week of Care', s1), ('Who Does What', s2), ('Handover for a Relief Caregiver', s3),
             ('How Am I Doing?', s4), ('Readings at Home and Other Sheets', s5)]
    return m, pages, [refs_b.RB['CG_GILB19']]
