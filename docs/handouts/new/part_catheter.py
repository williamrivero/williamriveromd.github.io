"""Caring for My Dialysis Catheter (December 11, 2026; Dr. Rivero's priority 4 of six new handouts, built second).

A short card-style handout (3 pages plus the cover = 4, one folded A4 sheet as a booklet). Not registered in
clinical_b content.C on purpose, so no extra clinical-usefulness pages are added. Kept unpublished (data/handouts.json
published:false) until Dr. Rivero signs off.

Brief (Dr. Rivero): protecting the dressing, bathing precautions, never handling or opening the line, and what to do for
fever, a wet or loose dressing, bleeding, or displacement. Covers both tunneled (cuffed) and temporary (non-tunneled
jugular or femoral) catheters, since temporary lines are common in the Philippines. Fistula care stays in
rcm-av-fistula-graft-self-care; clinician infection detail in guides/dialysis-access-infection.

Facts and where they were checked (December 11, 2026):
- KDOQI 2019 vascular access guideline (Lok et al., 2020): catheter as a bridge with an access plan ("ESKD Life-Plan"),
  catheter care by trained staff, catheter not used for other purposes, vein preservation.
- CDC Core Interventions for Dialysis Bloodstream Infection Prevention: hand hygiene, catheter hub disinfection and
  exit-site care at each connection and dressing change by staff, patient education, catheter reduction.
- Catheter vs fistula (meta-analysis of 62 cohorts, 586,337 people): all-cause death RR 1.53, fatal infection 2.12,
  cardiovascular events 1.38 (Ravani et al., 2013). Observational; stated as "higher risk", with the numbers.
- Air embolism and dislodgement advice follows standard unit instructions: clamp, cover, press, lie flat, emergency.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import Form, sec, box, ul, p, two, steps, lang4  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'clinical_b'))
import refs_b  # noqa: E402
from refs import doi  # noqa: E402

SLUG = 'rcm-dialysis-catheter-care'

R = {
 'KDOQI19VA': 'Lok, C. E., Huber, T. S., Lee, T., Shenoy, S., Yevzlin, A. S., Abreo, K., Allon, M., Asif, A., Astor, B. C., Glickman, M. H., Graham, J., Moist, L. M., Rajan, D. K., Roberts, C., Vachharajani, T. J., &amp; Valentini, R. P. (2020). KDOQI clinical practice guideline for vascular access: 2019 update. <em>American Journal of Kidney Diseases</em>, <em>75</em>(4 Suppl 2), S1–S164. ' + doi('10.1053/j.ajkd.2019.12.001'),
 'CDCCORE': 'Centers for Disease Control and Prevention. (2024). <em>Core interventions for dialysis bloodstream infection prevention</em>. https://www.cdc.gov/dialysis-safety/hcp/core-interventions/',
 'RAVANI13': 'Ravani, P., Palmer, S. C., Oliver, M. J., Quinn, R. R., MacRae, J. M., Tai, D. J., Pannu, N. I., Thomas, C., Hemmelgarn, B. R., Craig, J. C., Manns, B., Tonelli, M., Strippoli, G. F. M., &amp; James, M. T. (2013). Associations between hemodialysis access type and clinical outcomes: A systematic review. <em>Journal of the American Society of Nephrology</em>, <em>24</em>(3), 465–473. ' + doi('10.1681/ASN.2012070643'),
}
refs_b.RB.update(R)


def fig(name, alt, cap):
    """A full-width picture block (1536 x 1024 art at 174 mm); floats as one block in the reflow."""
    return ('<figure class="nh-figblk" style="margin:1.5mm 0 2mm"><img src="../images/handouts/print/%s-%s.jpg" alt="%s" '
            'style="display:block;width:164mm;height:auto;margin:0 auto;border-radius:2mm">'
            '<figcaption class="nh-small" style="margin:1mm 2mm 0">%s</figcaption></figure>' % (SLUG, name, alt, cap))


def builder():
    f = Form('ct')
    m = dict(slug=SLUG,
             title='Caring for My Dialysis Catheter',
             doc_title='Caring for My Dialysis Catheter',
             subject='A plain-language care card for Filipino patients on hemodialysis with a catheter (tunneled or temporary, in the neck, chest or groin) and their families: keeping the dressing clean and dry, safe bathing, why only dialysis staff open the caps and clamps, what to do for fever or chills, a wet or loose dressing, bleeding, a cap that falls off, or a catheter that slips or comes out, and how to plan the move to a fistula, with a fill-in catheter record.',
             keywords='dialysis catheter, permcath, tunneled catheter, temporary dialysis catheter, femoral catheter, jugular catheter, catheter care, dressing, bathing, catheter infection, fever, chills, bleeding, dislodged catheter, air embolism, fistula plan, hemodialysis, Philippines',
             guide='guides/dialysis-access-care',
             more_guides=[('guides/dialysis-access-infection', 'When the access gets infected'),
                          ('guides/hemodialysis-access-lifeline', 'Hemodialysis access: the lifeline'),
                          ('downloads/rcm-av-fistula-graft-self-care', 'AV fistula and graft self-care (handout)'),
                          ('downloads/rcm-emergency-red-flag-card', 'Emergency red-flag card (handout)')],
             tools=[('guides/calc-catheter-exposure', 'Catheter exposure and access journey tracker')],
             reviewed='December 11, 2026', reviewed_iso='2026-12-11',
             tag='Patient card · Dialysis access', tag_color='red', emoji='🩹',
             hero_title='Caring for My<br><em>Dialysis Catheter</em>',
             hero_sub='Your catheter is a door straight to your heart. Keep it closed, keep it dry, and act fast on a fever.<br><em>Only dialysis staff open the caps, clamps and dressing.</em>',
             stats=[('Dry', 'the dressing stays clean, dry and sealed'), ('Closed', 'caps on, clamps shut, hands off'),
                    ('Today', 'fever or chills: go to your unit or the ER')])

    types = two(box('teal', 'Tunneled catheter (“permcath”)', ul([
                    'Comes out on the <b>upper chest</b>, travels under the skin, and enters a large vein in the neck.',
                    'A small <b>cuff under the skin</b> holds it in place and blocks germs.',
                    'For <b>weeks to months</b>, while a fistula is made and grows.'])),
                box('amber', 'Temporary catheter', ul([
                    'Goes straight into a vein in the <b>neck</b> or the <b>groin</b>, held with stitches.',
                    'No cuff, so it moves more easily and <b>infects more easily</b>.',
                    'For <b>days to a few weeks</b> only. Ask when it will be changed or removed.',
                    '<b>Groin catheter:</b> keep the leg as straight as you can and clean the area well after using the toilet.'])))
    s1 = sec(1, 'My catheter <em>at a glance</em>',
             p('A dialysis catheter is a soft tube whose tip sits in a large vein near the heart. It lets the machine reach your blood. It is life-saving, but germs that get in travel straight to the bloodstream.')
             + types, 'teal', divider=False)
    daily = two(box('green', 'Every day, do', ul([
                    'Keep the dressing <b>clean, dry and sealed</b> at the edges.',
                    'Wash your hands before you touch anything near the catheter.',
                    'Keep the <b>caps on and the clamps closed</b>. Tape the ends so they do not dangle or pull.',
                    'Wear loose shirts that button in front.',
                    'Take your temperature when you feel unwell, chilled or weak.',
                    'Protect your arm veins for a future fistula: ask that blood tests and IV lines use the arm your team chooses.'])),
                box('red', 'Never', ul([
                    'Let anyone but your <b>dialysis staff</b> open the caps, clamps or dressing. The catheter is not for IV drips, injections or blood tests outside dialysis unless your dialysis team says so.',
                    'Touch, scratch or pull at the exit site, or put powder, lotion, oil or ointment on it.',
                    'Swim or soak: no bathtub, pool, sea, river or batya.',
                    'Use scissors, pins or a blade near the catheter.',
                    'Let a bag strap, bra strap or seatbelt rub across it.'])))
    s2 = sec(2, 'Everyday care: <em>closed, clean, dry</em>', daily, 'green')
    page1 = (s1 + fig('types', 'Schematic: a tunneled catheter exits on the upper chest, runs under the skin with a cuff, and enters the neck vein to a tip near the heart; a temporary catheter enters straight at the neck.',
                      '<b>Two kinds of dialysis catheter.</b> Ask your nurse which one you have and write it in your record (section 9).')
             + s2 + fig('daily', 'Six daily habits: wash hands, check the dressing, caps on and clamps closed, tape the ends, loose front-button shirts, take your temperature.',
                        '<b>Every day: closed, clean, dry.</b>')
             + fig('hands-off', 'Six things never to do: open the caps, use the line for IV drips, use scissors near it, scratch or put powder on it, swim or soak, let straps rub it.',
                   '<b>Hands off.</b> Only your dialysis staff open the caps, clamps and dressing.'))

    bath = two(ul([
        '<b>Sponge bath (punas)</b> is the safest. Keep the dressing out of the water.',
        'Wash your hair bending forward over a sink or batya, with someone pouring the water.',
        '<b>Shower only if your dialysis unit allows it</b>, with the waterproof cover they give you. Keep your back to the water and keep it short.']),
        ul([
        'If the dressing gets <b>wet, dirty or loose</b>, cover it with clean dry gauze and have it changed at your unit <b>today</b>.',
        'Your nurse cleans the exit site and changes the dressing at dialysis, using sterile gloves and an antiseptic.',
        'During connection and disconnection, your team may ask you to <b>wear a mask</b> and turn your face away. This keeps germs from your nose and mouth out of the line.']))
    s3 = sec(3, 'Bathing and <em>the dressing</em>', bath, 'blue', divider=False)
    act = ('<table class="nh-tbl"><tr><th style="width:42mm">If this happens</th><th>Do this now</th><th style="width:52mm">Then</th></tr>'
           '<tr><td class="lbl">Fever (38 °C or more), chills or shaking, even during or after dialysis</td><td>Go to your dialysis unit or the emergency room <b>today</b>. Say “I have a dialysis catheter.” Do not take leftover antibiotics.</td><td>Blood cultures are taken <b>before</b> antibiotics start.</td></tr>'
           '<tr class="alt"><td class="lbl">Redness, pus, pain or swelling at the exit site or along the tunnel</td><td>Do not press or squeeze. Cover with clean dry gauze.</td><td>Call your unit today.</td></tr>'
           '<tr><td class="lbl">Dressing wet, dirty or loose</td><td>Cover with clean dry gauze and tape. Do not touch the site.</td><td>Dressing change at your unit today.</td></tr>'
           '<tr class="alt"><td class="lbl">Bleeding at the exit site</td><td><b>Pouring or soaking through: call 911 now</b> and keep pressing until help arrives. Only slight oozing: sit up and press firmly with clean gauze <b>beside</b> the exit site for 10 minutes.</td><td>Still oozing after 10 minutes: emergency room.</td></tr>'
           '<tr><td class="lbl">A cap falls off or a clamp is open</td><td>Close the clamp if you were taught how. Cover the end with clean gauze. Lie down.</td><td>Go to your unit or the emergency room <b>now</b>.</td></tr>'
           '<tr class="alt"><td class="lbl">Catheter looks longer, the cuff shows, or it slipped out a little</td><td><b>Do not push it back in.</b> Tape it flat where it is.</td><td>Go to your unit today. It may not be safe to use.</td></tr>'
           '<tr><td class="lbl">Catheter comes all the way out</td><td><b>Call 911 now.</b> Lie flat and press firmly where the tube came out of the skin (<b>chest, neck or groin</b>). Keep pressing until help arrives. Press on a second spot only if your unit showed you where.</td><td>Do not put it back in. <b>Before it ever happens,</b> ask your unit exactly where to press for your catheter.</td></tr>'
           '<tr><td class="lbl">Sudden shortness of breath, chest pain or fainting</td><td>Lie down. If a cap is off, close the clamp and cover the end.</td><td>Call 911 or go to the emergency room <b>now</b>.</td></tr>'
           '<tr class="alt"><td class="lbl">Swelling of the arm, neck or face on the catheter side</td><td>Do not use that arm for heavy lifting.</td><td>Call your unit today: a clot or a narrowed vein needs a check.</td></tr></table>')
    s4 = sec(5, 'What to do <em>when something happens</em>', act, 'red')
    unit = two(ul([
        'Your nurse <b>cleans their hands and puts on new gloves</b> before touching the catheter.',
        'You may be asked to <b>wear a mask</b> and turn your head away while the caps are open.',
        'Each catheter end is <b>scrubbed with an antiseptic</b> before it is connected, and new caps go on after.']),
        ul([
        'The exit site is <b>cleaned and the dressing changed</b> as your unit schedules it, and whenever it is wet, loose or dirty.',
        'The clamps are closed and the ends <b>taped flat</b> before you go home.',
        'It is fine to ask, kindly: <b>“Did you clean your hands?”</b> Good units welcome the question.']))
    s3u = sec(4, 'At the dialysis unit: <em>what to expect</em>', unit, 'teal')
    page2 = (s3 + fig('bathing', 'Bathing safely: sponge bath, washing hair bent forward, shower only with the unit\'s waterproof cover, and what to do if the dressing gets wet.',
                      '<b>Bathing safely.</b> When in doubt, choose the sponge bath.')
             + s3u + fig('unit', 'At the dialysis unit: clean hands and gloves, masks on, caps scrubbed, site cleaned and new dressing, clamps closed and ends taped.',
                         '<b>Done right at every connection.</b> These steps follow the CDC core interventions for preventing bloodstream infections.')
             + s4 + fig('warning', 'Warning signs in three bands: go now for fever, a catheter that came out or breathlessness; call today for a wet dressing, redness, a longer catheter or swelling; every day habits.',
                        '<b>Warning signs and what to do.</b> Keep this page on the refrigerator.'))

    plan = steps([
        '<b>Ask at every visit: “When can my catheter come out?”</b> A catheter carries a higher risk of infection and death than a fistula (Ravani et al., 2013).',
        '<b>Get your fistula made early.</b> A fistula needs about 6 to 12 weeks to grow before it can be used. The AV Fistula handout explains how to care for it.',
        '<b>Ask about costs.</b> Ask your PhilHealth desk and your surgeon what is covered for the fistula operation and for catheter care.'], 'teal')
    s5 = sec(6, 'Plan your way <em>off the catheter</em>', plan, 'teal', divider=False)
    rec = ('<table class="nh-tbl"><tr><th style="width:60mm">My catheter record</th><th>Details</th></tr>'
           + ''.join('<tr%s><td class="lbl">%s</td><td>%s</td></tr>' % (' class="alt"' if k % 2 else '', lab, f.i('cr'))
                     for k, lab in enumerate(['Type: tunneled or temporary', 'Where: right or left; neck, chest or groin', 'Date inserted, and where',
                                              'My dialysis unit phone', 'After-hours or emergency number', 'My fistula plan and date', 'Showering allowed? (yes or no)']))
           + '</table>')
    s6 = sec(9, 'My <em>catheter record</em>', rec
             + lang4('Only dialysis staff touch the caps, clamps and dressing. Keep the dressing dry. Fever or chills: go to your unit or the ER today.',
                     'Ang dialysis staff lamang ang hahawak sa takip, clamp at dressing. Panatilihing tuyo ang dressing. May lagnat o ginaw: pumunta sa dialysis unit o ER ngayon din.',
                     'Ang dialysis staff lang ang mohikap sa takob, clamp ug dressing. Ipabilin nga uga ang dressing. Kung hilantan o kurog: adto sa dialysis unit o ER karon dayon.',
                     'Ding dialysis staff mu ing malyaring mamaus king takip, clamp at dressing. Ali mu pabasan ing dressing. Nung atin kang lagnat o mangatal ka: munta ka king dialysis unit o ER ngeni mismu.'),
             'blue')
    emer = box('red', 'Call 911 or go to the emergency room now', ul([
        'Sudden <b>shortness of breath, chest pain</b> or feeling faint, especially if a cap was off or the catheter came out. Lie down while help comes.',
        '<b>High fever with shaking chills</b>, confusion or very low blood pressure.',
        'Bleeding that does not stop after 10 minutes of firm pressure.']))
    life = two(box('blue', 'Living with a catheter', ul([
                   '<b>Sleep</b> on your back or on the side away from the catheter; keep the ends taped so they cannot catch.',
                   '<b>Clothes:</b> loose cotton shirts that button in front; no tight collars or straps over the site.',
                   '<b>Work and chores:</b> most light work is fine. Avoid heavy lifting with the catheter-side arm and anything that soaks your shirt with sweat or water.',
                   '<b>Hugs and grandchildren:</b> yes, but keep little hands and pets away from the ends.',
                   '<b>Travel:</b> carry your catheter record and your unit’s number; arrange dialysis at your destination ahead of time.',
                   '<b>Typhoon or flood:</b> keep the dressing dry, keep clean gauze and tape in your go-bag, and know your back-up dialysis unit.'])),
               box('amber', 'Myths and facts', ul([
                   '<b>Myth:</b> a little water on the dressing is fine. <b>Fact:</b> a wet dressing lets germs travel in; have it changed today.',
                   '<b>Myth:</b> the catheter is easier, so I can keep it. <b>Fact:</b> a catheter has a higher risk of infection and death than a fistula.',
                   '<b>Myth:</b> fever after dialysis is just tiredness. <b>Fact:</b> it can be a bloodstream infection; get checked the same day.',
                   '<b>Myth:</b> a relative who is a nurse can flush it at home. <b>Fact:</b> only your dialysis unit should open it.'])))
    s8 = sec(7, 'Daily life, <em>myths and facts</em>', life, 'blue')
    qs = f.chklist(['Which kind of catheter do I have, and where does it enter the vein?', 'May I shower, and with what cover?',
                    'How often is my dressing changed?', 'When is my fistula operation, and who will do it?',
                    'When can my catheter come out?', 'Whom do I call after hours?'])
    s10 = sec(8, 'Questions to ask <em>your team</em>', qs, 'teal')
    page3 = s5 + s8 + s10 + s6
    pages = [('My Catheter and Everyday Care', page1), ('Bathing and What to Do', page2), ('Plan, Daily Life and My Record', page3)]
    return m, pages, [refs_b.RB[k] for k in ('KDOQI19VA', 'CDCCORE', 'RAVANI13')]
