"""Handouts 6-10: PD log, home BP log, potassium food swaps, contrast/NSAID card, travel checklist."""
from common import Form, sec, box, ul, p, two, three, steps, steps2, lang4, imgph, card, cardrow
from refs import refs


# ------------------------------------------------------------------ 6. PD exchange and exit-site log
def pd_log():
    f = Form('pd')
    m = dict(slug='wgmr-pd-exchange-exit-site-log',
             title='Peritoneal Dialysis Exchange and Exit-Site Log',
             doc_title='PD Exchange and Exit-Site Log',
             subject='A fillable two-page log for people on peritoneal dialysis: each exchange (bag strength, fill, drain, ultrafiltration, clear or cloudy), daily weight and blood pressure, and daily exit-site checks, with the warning signs of peritonitis and exit-site infection.',
             keywords='peritoneal dialysis, CAPD, APD, exchange log, ultrafiltration, cloudy bag, peritonitis, exit site, Tenckhoff catheter',
             guide='guides/peritoneal-dialysis-ckd',
             more_guides=[('guides/dialysis-access-care', 'Dialysis access care'),
                          ('academy/patients-care-partners-21-recognize-pd-infection-and-contamination-concerns', 'PD infection (Academy)')],
             tools=[('guides/calc-pd-adequacy', 'PD adequacy calculator')],
             tag='Patient log · Peritoneal dialysis', tag_color='teal', emoji='🧴',
             hero_title='My <em>PD Exchange</em> and<br>Exit-Site Log',
             hero_sub='Write down every exchange and check your exit site every day.<br><em>Bring this log to every clinic visit and home-training review.</em>')

    warn = two(box('red', 'Cloudy bag = call now',
                   'A cloudy drain bag, belly pain or fever can mean peritonitis. <b>Call your PD unit now, even at night</b>, keep the cloudy bag and bring it in for testing.'),
               box('amber', 'Exit-site warning signs',
                   'Redness, swelling, pain, crusting or pus where the catheter leaves the skin: <b>call your PD unit within the day</b>. Do not treat it yourself.'))
    setup = two(f.line('Name:', 'n'), f.line('Week starting:', 'w')) + two(f.line('My target weight:', 'tw'), f.line('PD unit phone:', 'ph'))
    rows = ''.join('<tr>%s<td class="c">%s</td><td>%s</td></tr>' % (
        ''.join('<td>%s</td>' % f.i(h) for h in ('date', 'time', 'bag', 'fill', 'drain', 'uf')), f.c('clear'), f.i('in'))
        for _ in range(16))
    log = ('<table class="nh-tbl log"><tr><th style="width:21mm">Date</th><th style="width:16mm">Time</th><th style="width:21mm">Bag strength (%)</th>'
           '<th style="width:21mm">Fill (mL)</th><th style="width:21mm">Drain (mL)</th><th style="width:24mm">UF = drain − fill</th>'
           '<th style="width:17mm" class="c">Clear?</th><th>Initials / note</th></tr>' + rows + '</table>')
    page1 = (
        sec(1, 'Know the warning signs', warn, divider=False)
        + sec(2, 'Exchange record', '<div class="sec" style="padding:0">' + setup + '</div>'
              + p('Ultrafiltration (UF) is the extra fluid removed: drain volume minus fill volume. Tick “Clear?” only if the drained fluid is clear.', 'nh-small') + log, 'blue')
    )
    d_rows = ''.join('<tr><td>%s</td><td>%s</td><td>%s</td>%s<td>%s</td></tr>' % (
        f.i('d'), f.i('wt'), f.i('bp'), ''.join('<td class="c">%s</td>' % f.c(h) for h in ('cl', 'red', 'sw', 'cr', 'pus', 'pain')), f.i('n'))
        for _ in range(14))
    dlog = ('<table class="nh-tbl log"><tr><th style="width:19mm">Date</th><th style="width:18mm">Weight (kg)</th><th style="width:21mm">Blood pressure</th>'
            '<th style="width:13mm" class="c">Site cleaned</th><th style="width:13mm" class="c">Red</th><th style="width:14mm" class="c">Swollen</th>'
            '<th style="width:13mm" class="c">Crust</th><th style="width:12mm" class="c">Pus</th><th style="width:12mm" class="c">Pain</th><th>Note</th></tr>'
            + d_rows + '</table>')
    page2 = (
        sec(3, 'Daily weight, blood pressure and <em>exit-site check</em>', dlog
            + p('A healthy exit site has no redness, swelling, crust, pus or pain. Tick any box that applies today and call your PD unit if you tick red, swollen, crust, pus or pain.', 'nh-small'), divider=False)
        + sec(4, 'Exit-site care, the way your unit taught you', ul([
            'Wash your hands well before every exchange and before touching the exit site.',
            'Clean the exit site with the solution your unit gave you, and apply an exit-site cream or ointment only if your unit prescribed it.',
            'Keep the catheter taped down so it is not pulled or twisted.',
            'Ask your unit about showering, bathing and swimming before you try them.'], cols2=True), 'green')
    )
    pages = [('PD Exchange Record', page1), ('Daily Exit-Site Check', page2)]
    return m, pages, refs('LI', 'CHOW')


# ------------------------------------------------------------------ 7. Home BP and weight log
def bp_log():
    f = Form('bp')
    m = dict(slug='wgmr-home-bp-weight-log',
             title='Home Blood Pressure and Weight Log',
             doc_title='Home Blood Pressure and Weight Log',
             subject='How to measure blood pressure correctly at home and a fillable 14-day log of morning and evening readings, pulse and weight, with the blood pressure target written in by your own doctor.',
             keywords='home blood pressure, BP log, hypertension, CKD, measurement technique, morning and evening readings, weight',
             guide='guides/ckd-blood-pressure-target-standardized',
             more_guides=[('guides/bp-monitoring-log', '7-day BP log (web)')],
             tools=[('guides/calc-bp-map', 'Blood pressure and MAP calculator'), ('drugs/med-scheduler', 'Med Scheduler')],
             tag='Patient log · Blood pressure', tag_color='blue', emoji='🩺',
             hero_title='My <em>Home Blood Pressure</em><br>and Weight Log',
             hero_sub='Correct technique matters as much as the number. Two readings, morning and evening,<br>for 14 days: <em>your doctor sets your target and reads the trend.</em>')

    how = steps2([
        'Use a <b>validated upper-arm</b> machine with the right cuff size for your arm.',
        'No coffee, exercise or smoking for 30 minutes before; empty your bladder.',
        'Sit for 5 minutes, back supported, feet flat, legs uncrossed.',
        'Rest the arm on a table with the cuff at heart level, on bare skin. Do not talk.',
        'Take <b>two readings, 1 minute apart</b>, in the morning before medicines and in the evening.',
        'Write down <b>every</b> reading, even the high or low ones.'])
    page1 = (
        sec(1, 'Measure it the right way', how
            + box('amber', 'On dialysis with a fistula or graft?', 'Never put the cuff on the access arm. Use the other arm, and ask your team which readings they want (for example, on non-dialysis days).'),
            divider=False)
        + sec(2, 'My targets <em>(written by my doctor)</em>',
              two(f.line('Name:', 'n'), f.line('Arm used:', 'arm'))
              + two(f.line('My blood pressure target:', 't'), f.line('Target (dry) weight, if on dialysis:', 'w'))
              + f.line('Call my doctor if my reading is above / below:', 'c'), 'blue')
        + sec(3, 'Days 1 to 7', table(f, 1), 'teal')
    )
    page2 = (
        sec(4, 'Days 8 to 14', table(f, 8), divider=False)
        + box('red', 'Get emergency help now (call 911)',
              'if a high reading comes with chest pain, severe headache, trouble seeing, weakness or numbness, confusion or trouble speaking, or breathlessness. '
              'If a low reading comes with fainting or dizziness, sit or lie down and call your doctor.')
        + sec(5, 'Notes for my doctor', ''.join(f.line('', 'note') for _ in range(4)), 'green')
    )
    pages = [('Home Blood Pressure Log: Days 1–7', page1), ('Days 8–14 and Notes', page2)]
    return m, pages, refs('MUNTNER', 'KDIGOBP', 'KDIGO24')


def table(f, start):
    rows = ''.join('<tr><td class="c"><b>%d</b></td>%s</tr>' % (start + k, ''.join(
        '<td>%s</td>' % f.i(h) for h in ('date', 'am1', 'am2', 'pm1', 'pm2', 'pulse', 'wt'))) for k in range(7))
    return ('<table class="nh-tbl log"><tr><th style="width:11mm" class="c">Day</th><th style="width:22mm">Date</th>'
            '<th>Morning 1st</th><th>Morning 2nd</th><th>Evening 1st</th><th>Evening 2nd</th>'
            '<th style="width:17mm">Pulse</th><th style="width:20mm">Weight (kg)</th></tr>' + rows + '</table>')


# ------------------------------------------------------------------ 8. Hyperkalemia Filipino food swaps
HIGH_LOW = [
    ('Fruits', 'Saging (saba, lakatan, latundan), buko juice, avocado, durian, ripe papaya, melon',
     'Apple, pear, grapes, calamansi juice (no salt)'),
    ('Vegetables', 'Kamote and talbos ng kamote, kalabasa, malunggay, kangkong, patatas, tomato sauce and sinigang mix',
     'Sayote, upo, repolyo, pipino, singkamas, labanos'),
    ('Protein', 'Tuyo, daing and other dried fish; munggo and other dried beans',
     'Egg, chicken, fresh fish: in the portion your team sets'),
    ('Drinks and seasonings', 'Buko juice, tomato juice, fruit shakes; <b>“lite” or low-sodium salt</b> (it is potassium chloride)',
     'Water and plain tea, within your fluid allowance'),
]

SWAP4 = {
 'en': ('Lower-potassium choices', ['Apple, pear, grapes', 'Sayote, upo, repolyo, pipino', 'Egg, chicken, fresh fish (your portion)'],
        'Limit or avoid', ['Saging, buko juice, avocado', 'Kamote, kalabasa, malunggay, kangkong', 'Tuyo, munggo, “lite” salt'],
        'Cut small, boil in plenty of water, throw the water away. Your team sets your limit.'),
 'tl': ('Mas mababa sa potassium', ['Mansanas, peras, ubas', 'Sayote, upo, repolyo, pipino', 'Itlog, manok, sariwang isda (sa tamang dami)'],
        'Bawasan o iwasan', ['Saging, buko juice, abukado', 'Kamote, kalabasa, malunggay, kangkong', 'Tuyo, munggo, “lite” na asin'],
        'Hiwain nang maliit, pakuluan sa maraming tubig, at itapon ang pinaglagaan. Ang iyong doktor ang magtatakda ng limitasyon.'),
 'ceb': ('Ubos og potassium', ['Mansanas, peras, ubas', 'Sayote, upo, repolyo, pipino', 'Itlog, manok, presko nga isda (sakto nga gidaghanon)'],
         'Limitahi o likayi', ['Saging, buko juice, abukado', 'Kamote, kalabasa, malunggay, kangkong', 'Bulad, munggo, “lite” nga asin'],
         'Hiwaa og gagmay, lagaa sa daghang tubig, ug ilabay ang tubig nga gilagaan. Ang imong doktor ang magtakda sa imong limitasyon.'),
 'kap': ('Mababa a potassium', ['Mansanas, peras, ubas', 'Sayote, upo, repolyo, pipinu', 'Ebun, manuk, sariwang asan (king tamang dakal)'],
         'Bawasan o iwasan', ['Saging, buko juice, abukado', 'Kamote, kalabasa, malunggay, kangkong', 'Tuyo, balatung (munggo), “lite” a asin'],
         'Tadtaran yang malati, lagan king dakal a danum, at itapun ing pinaglagan. Ing doktor mu ing mamye limitasyon.'),
}


def potassium_swaps():
    m = dict(slug='wgmr-hyperkalemia-filipino-food-swaps',
             title='High Potassium: Filipino Food Swaps',
             doc_title='High Potassium: Filipino Food Swaps',
             subject='Lower- and higher-potassium Filipino foods for people told to limit potassium, a boil-and-drain cooking tip, hidden potassium in lite salt, and a four-language refrigerator card in English, Tagalog, Cebuano and Kapampangan. Your own team sets your limit.',
             keywords='potassium, hyperkalemia, Filipino food, banana, buko juice, leaching, boiling, lite salt, CKD, dialysis, Tagalog, Cebuano, Kapampangan',
             guide='guides/potassium-hyperkalemia-ckd',
             more_guides=[('academy/patients-care-partners-19-potassium-phosphorus-and-fluid-between-sessions', 'Potassium, phosphorus and fluid (Academy)')],
             tools=[('guides/calc-potassium-load', 'Potassium load calculator')],
             tag='Patient card · Food and potassium', tag_color='green', emoji='🍌',
             hero_title='High Potassium:<br><em>Filipino Food Swaps</em>',
             hero_sub='Simple swaps for the foods most Filipino families eat every day.<br><em>Your kidney team sets your own potassium limit</em>; this card helps you keep to it.')

    rows = ''.join('<tr><td class="cat">%s</td><td class="hi">%s</td><td class="lo">%s</td></tr>' % r for r in HIGH_LOW)
    swap = ('<table class="nh-swap"><tr><th class="cat">Food group</th><th class="hi">Higher potassium: limit or avoid</th>'
            '<th class="lo">Lower potassium: usually better choices</th></tr>' + rows + '</table>')
    page1 = (
        sec(1, 'Why potassium matters', p(
            'Healthy kidneys remove extra potassium. When they cannot, potassium can build up in the blood (hyperkalemia) and disturb the heartbeat, often without warning symptoms. '
            'How much potassium you may eat depends on your blood tests, your medicines and your treatment, so <b>your kidney team sets your own limit</b>. '
            'Not everyone with kidney disease needs to cut potassium: do not cut fruits and vegetables unless your team tells you to.'), divider=False)
        + sec(2, 'Swap this <em>for that</em>', swap
              + p('“Lower” does not mean unlimited: a big serving of a lower-potassium food can still add up. Ripeness and serving size change the amount.', 'nh-small'), 'green')
        + sec(3, 'Boil and drain: the cooking trick', two(
            steps(['Peel and cut root crops and vegetables into <b>small pieces</b>.',
                   '<b>Boil</b> them in plenty of water.',
                   '<b>Throw the cooking water away</b>. Do not use it for sabaw or sauce.']),
            box('teal', 'What the evidence shows', 'In a study of potatoes, boiling small pieces lowered potassium by about half (cubes) to three quarters (shredded). Soaking alone, without boiling, did not lower it.')), 'blue')
        + sec(4, 'Hidden potassium', ul([
            '<b>“Lite” or low-sodium salt</b> replaces sodium with potassium chloride: avoid it unless your team says it is safe for you.',
            'Some powdered soup bases and tomato-based sauces are high in potassium: check with your dietitian.',
            'Some medicines also raise potassium: never stop one on your own, but ask whether yours do.']), 'amber')
    )

    def panel(k):
        a, al, b, bl, tip = SWAP4[k]
        return ('<b style="color:#166534">%s</b><ul>%s</ul><b style="color:#b91c1c">%s</b><ul>%s</ul><div style="margin-top:1mm">%s</div>'
                % (a, ''.join('<li>%s</li>' % x for x in al), b, ''.join('<li>%s</li>' % x for x in bl), tip))
    page2 = (
        sec(5, 'Refrigerator card in <em>four languages</em>',
            '<div class="nh-cutnote">Print, cut out and post it where the family cooks.</div>'
            + lang4(panel('en'), panel('tl'), panel('ceb'), panel('kap')), divider=False)
        + box('red', 'Emergency signs', 'Sudden muscle weakness, a very slow or irregular heartbeat, chest pain or fainting: <b>call 911 or go to the ER now</b>.')
    )
    m['figure'] = dict(file='handout-potassium-filipino-swaps.png', plain_title='Filipino Food Swaps at a Glance',
        title='Filipino Food Swaps <em>at a Glance</em>', sub='Higher-potassium foods on the left, lower-potassium swaps on the right.',
        alt='Side-by-side photo grid of higher-potassium Filipino foods and lower-potassium swaps, with a boil-and-drain cooking strip',
        cap='Lower does not mean unlimited. Your kidney team sets your own potassium limit.')
    pages = [('High Potassium: Filipino Food Swaps', page1), ('Refrigerator Card in Four Languages', page2)]
    import part5
    pages = part5.wire(m, pages, m['slug'], part5.SWAPS, 6)
    return m, pages, refs('IKIZLER', 'KDIGO24', 'BETHKE', 'DRUGINDEX', 'RCM_FOOD')


# ------------------------------------------------------------------ 9. Contrast and NSAID alert card
def contrast_card():
    f = Form('cx')
    m = dict(slug='wgmr-contrast-nsaid-alert-card',
             title='Kidney Alert Card: Contrast Dye and NSAID Pain Relievers',
             doc_title='Kidney Alert Card: Contrast and NSAIDs',
             subject='A card for people with kidney disease to show doctors, dentists and pharmacists: check kidney function before contrast dye, the American College of Radiology and National Kidney Foundation consensus points, and why to avoid NSAID pain relievers.',
             keywords='contrast dye, iodinated contrast, gadolinium, CT scan, MRI, NSAID, ibuprofen, mefenamic acid, triple whammy, acute kidney injury, CKD',
             guide='guides/contrast-nephropathy',
             more_guides=[('guides/nsaid-kidney-injury', 'NSAIDs and the kidney'), ('guides/medicines-and-your-kidneys', 'Medicines and your kidneys')],
             tools=[('drugs/interactions', 'Interaction checker'), ('drugs/ibuprofen', 'Ibuprofen (Drug Index)'),
                    ('drugs/mefenamic-acid', 'Mefenamic acid (Drug Index)')],
             tag='Patient card · Tests and medicines', tag_color='amber', emoji='⚠️',
             hero_title='Kidney Alert: <em>Contrast Dye</em><br>and <em>NSAID</em> Pain Relievers',
             hero_sub='Show this card before any scan with dye, procedure, dental work or new prescription.<br><em>The test you need should not be skipped</em>: it should be planned with your kidneys in mind.')

    page1 = (
        sec(1, 'Before a scan or procedure with <em>contrast dye</em>', ul([
            'Tell the doctor and the imaging staff that you have kidney disease, are on dialysis, or have a transplant, and bring your latest creatinine and estimated glomerular filtration rate (eGFR).',
            'Contrast dye is often needed, and the risk to the kidneys from dye given into a vein is lower than once thought. Do not refuse an important test: ask how it will be made safe.',
            'If you have acute kidney injury (AKI), or your eGFR is below 30 and you are not on dialysis, the radiology and kidney societies advise fluids through a vein around the scan, unless your doctor decides otherwise.',
            'For magnetic resonance imaging (MRI) dye (gadolinium), the newer agents carry a very low risk in advanced kidney disease; your doctor weighs this against the need for the scan. Starting or changing dialysis just because of these agents is likely unnecessary.',
            'Ask whether any of your medicines should be held around the procedure, and drink as your team advises afterward.']), divider=False)
        + sec(2, 'Avoid <em>NSAID</em> pain relievers', two(
            ul(['Nonsteroidal anti-inflammatory drugs (NSAIDs) cut blood flow to the kidneys.',
                'Common ones in the Philippines: <b>ibuprofen, mefenamic acid, naproxen, diclofenac, celecoxib, ketorolac</b>, and many “for pain and fever” or “for flu” combinations.',
                'Check the label of every pain, cold and flu product, and ask the pharmacist.']),
            box('red', 'The “triple whammy”', 'An NSAID taken together with a blood-pressure medicine of the angiotensin-converting enzyme (ACE) inhibitor or angiotensin receptor blocker (ARB) type <b>and</b> a diuretic was linked with a higher risk of acute kidney injury in a large study, highest in the first 30 days. Ask your doctor before taking any pain reliever.')), 'red')
        + sec(3, 'Show this to your doctor, dentist or pharmacist', two(f.line('Name:', 'n'), f.line('Kidney condition:', 'k'))
              + two(f.line('Latest eGFR and date:', 'e'), f.line('Dialysis or transplant:', 'dx'))
              + two(f.line('Nephrologist:', 'd'), f.line('Phone:', 'ph'))
              + f.line('Pain reliever my nephrologist says I may use:', 'pr'), 'blue')
    )
    front = card('<div class="band amber">KIDNEY ALERT</div>'
                 '<div><b>I have kidney disease.</b> Please:</div><ul>'
                 '<li>check my kidney function before contrast dye</li>'
                 '<li>plan the test with my kidneys in mind; do not skip a needed test</li>'
                 '<li><b>no NSAIDs</b> (ibuprofen, mefenamic acid, diclofenac, naproxen, celecoxib, ketorolac) unless my nephrologist agrees</li></ul>'
                 '<div class="cf">renalcarematters.com · Kidney Alert Card</div>', 'fold-l')
    back = card('<div class="band navy">MY KIDNEY DETAILS</div>'
                + ''.join('<div><b>%s</b> %s</div>' % (lab, f.i(h)) for lab, h in [
                    ('Name:', 'cn'), ('Condition / dialysis / transplant:', 'cc'), ('Latest eGFR and date:', 'ce'),
                    ('Nephrologist and phone:', 'cd'), ('Allergy to contrast?', 'ca')]), 'fold-r')
    tl_front = card('<div class="band amber">KIDNEY ALERT · MAY SAKIT AKO SA BATO</div>'
                    '<div><b>Pakiusap:</b></div><ul>'
                    '<li>suriin muna ang kidney function ko bago gamitan ng contrast dye</li>'
                    '<li>huwag laktawan ang kailangang test; planuhin ito nang ligtas para sa bato ko</li>'
                    '<li><b>walang NSAID</b> (ibuprofen, mefenamic acid, diclofenac, naproxen, celecoxib, ketorolac) maliban kung payag ang aking nephrologist</li></ul>'
                    '<div class="cf">renalcarematters.com · Kidney Alert Card</div>', 'fold-l')
    back2 = card('<div class="band navy">MY KIDNEY DETAILS</div>'
                 + ''.join('<div><b>%s</b> %s</div>' % (lab, f.i(h)) for lab, h in [
                     ('Name:', 'cn'), ('Condition / dialysis / transplant:', 'cc'), ('Latest eGFR and date:', 'ce'),
                     ('Nephrologist and phone:', 'cd'), ('Allergy to contrast?', 'ca')]), 'fold-r')
    qs = ul(['Is contrast dye needed for this test, and is there another way to get the answer?',
             'Will I get fluids through a vein before and after? Should I hold any of my medicines?',
             'When will my kidney function be checked again after the test?',
             'On dialysis: does my dialysis schedule need to change?',
             'Which pain reliever is safe for me after the procedure?'])
    page2 = (sec(4, 'Wallet cards <em>(English and Tagalog)</em>',
                 '<div class="nh-cutnote">Fill in, cut out and fold. Keep one in your wallet and give one to a family member.</div>'
                 + cardrow(front, back, fold=True) + cardrow(tl_front, back2, fold=True), divider=False)
             + sec(5, 'Questions to ask before a test or procedure', qs, 'blue'))
    pages = [('Kidney Alert: Contrast Dye and NSAIDs', page1), ('Wallet Cards and Questions to Ask', page2)]
    return m, pages, refs('DAVENPORT', 'WEINREB', 'LAPI', 'KDIGO24')


# ------------------------------------------------------------------ 10. Travel / transient dialysis checklist
def travel():
    f = Form('trv')
    m = dict(slug='wgmr-travel-transient-dialysis-checklist',
             title='Travel and Transient Dialysis Checklist',
             doc_title='Travel and Transient Dialysis Checklist',
             subject='A fillable checklist for dialysis away from home in the Philippines or abroad: planning timeline, PSN Hemodialysis Patient’s Endorsement Form and documents, hepatitis tests, medicines, receiving-unit details, prescription summary and peritoneal dialysis supplies.',
             keywords='travel dialysis, transient dialysis, holiday dialysis, PSN endorsement form, HPEF, hepatitis profile, dialysis prescription, peritoneal dialysis travel',
             guide='guides/travel-dialysis-ckd',
             more_guides=[('guides/hemodialysis-transfer-guide', 'Transferring hemodialysis centers'),
                          ('academy/patients-care-partners-11-plan-for-travel-typhoons-and-interrupted-care', 'Travel and interrupted care (Academy)')],
             tools=[('downloads/psn-hd-endorsement-form.pdf', 'PSN Hemodialysis Patient’s Endorsement Form (PDF)')],
             tag='Patient checklist · Travel', tag_color='blue', emoji='🧳',
             hero_title='Travel and <em>Transient</em><br>Dialysis Checklist',
             hero_sub='Book dialysis first, everything else second. Use this list from the first idea of a trip<br>to your first session back home. <em>Your nephrologist must clear you to travel.</em>',
             stats=[('6–8 weeks', 'before travel: start planning'), ('HPEF', 'PSN endorsement form from your nephrologist'), ('In writing', 'confirm the receiving unit')])

    tl = '''<table class="nh-tbl">
<tr><th style="width:30mm">When</th><th>What to do</th><th style="width:12mm" class="c">Done</th></tr>
<tr><td class="lbl">6–8 weeks before</td><td>Ask your nephrologist whether it is safe to travel. Find a receiving unit and <b>confirm a slot before booking flights or hotels</b>.</td><td class="c">%s</td></tr>
<tr class="alt"><td class="lbl">4 weeks before</td><td>Ask for the documents below. Have the hepatitis and other tests the receiving unit requires done in time (ask how recent they must be).</td><td class="c">%s</td></tr>
<tr><td class="lbl">2 weeks before</td><td>Send the documents to the receiving unit and get written confirmation of dates, times and costs. Check PhilHealth or insurance coverage there.</td><td class="c">%s</td></tr>
<tr class="alt"><td class="lbl">Travel day</td><td>Medicines in your hand luggage, documents in a folder and on your phone. Keep to your fluid allowance: it does not change on holiday.</td><td class="c">%s</td></tr>
<tr><td class="lbl">Back home</td><td>Bring the receiving unit’s treatment sheets and any new results to your home unit.</td><td class="c">%s</td></tr>
</table>''' % tuple(f.c('t') for _ in range(5))
    docs = f.chklist([
        'Philippine Society of Nephrology (PSN) Hemodialysis Patient’s Endorsement Form (HPEF), completed and signed by your nephrologist',
        'Medical abstract', 'Latest dialysis prescription', 'Last 3 hemodialysis treatment sheets',
        'Laboratory flow sheet and latest results', 'Hepatitis profile: HBsAg, anti-HBs, anti-HBc, anti-HCV (with dates)',
        'Other tests the receiving unit asks for (for example, a human immunodeficiency virus, HIV, test)', 'Current medication list and vaccination record',
        'Blood type', 'Access notes: fistula or catheter history',
        'Valid ID, Senior Citizen or PWD (person with disability) ID', 'PhilHealth ID / Member Data Record (MDR)'], cols2=True)
    meds = f.chklist([
        'All medicines in hand luggage, with extra for delays', 'Cool pouch for insulin or epoetin injections',
        'Phosphate binders for every meal', 'Doctor’s letter for injectables and needles'], cols2=True)
    page1 = (
        sec(1, 'Timeline', tl, divider=False)
        + sec(2, 'Documents for the receiving unit', docs, 'blue')
        + sec(3, 'Medicines', meds, 'green')
    )
    ru = (two(f.line('Unit name:', 'u'), f.line('Phone:', 'p')) + f.line('Address:', 'a')
          + two(f.line('Supervising nephrologist:', 'n'), f.line('Confirmed in writing on:', 'c'))
          + two(f.line('Session dates:', 'd'), f.line('Session times:', 't')))
    rx = ('<table class="nh-tbl log"><tr><th style="width:52mm">Item (copy from your unit sheet)</th><th>My prescription</th></tr>'
          + ''.join('<tr><td class="lbl">%s</td><td>%s</td></tr>' % (k, f.i('rx')) for k in [
              'Dialyzer', 'Hours per session', 'Blood flow rate', 'Dialysate', 'Anticoagulation (heparin or heparin-free)',
              'Target (dry) weight', 'Access type and arm', 'Hepatitis status and test date']) + '</table>')
    pd = f.chklist(['PD supplies delivered to where you will stay (arranged weeks ahead with your supplier)',
                    'Cycler, if you use one, cleared with the airline as medical equipment',
                    'Extra exit-site supplies and masks', 'Your PD unit’s 24-hour number saved'], cols2=True)
    page2 = (
        sec(4, 'Receiving unit', ru, divider=False)
        + sec(5, 'My dialysis prescription summary', rx, 'blue')
        + sec(6, 'On peritoneal dialysis (PD)?', pd, 'teal')
        + box('red', 'If dialysis falls through', 'Never skip dialysis to see if you feel fine. Go to the nearest hospital emergency room and show your documents.')
    )
    pages = [('Travel and Transient Dialysis Checklist', page1), ('Receiving Unit and Prescription', page2)]
    return m, pages, refs('PSN', 'PSNFORM')
