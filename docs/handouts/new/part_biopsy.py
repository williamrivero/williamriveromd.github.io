"""My Kidney Biopsy: Before, During and After (December 16, 2026; second of Dr. Rivero's seven new handouts).

One builder for build_biopsy_handout.py, plus its clinical-usefulness content (content.C) and references (refs_b.RB).
Unpublished (data/handouts.json published:false) until Dr. Rivero signs off.

Scope: percutaneous, ultrasound-guided kidney biopsy (native and transplant) for patients and families: why it is done,
getting ready (blood tests, blood thinners, blood pressure), what happens on the day, the hours after, honest risk
numbers, warning signs at home, how the sample is read and when results come, costs, a packing list and questions.
No patient biopsy guide existed on the site; the disease guides (glomerulonephritis, nephrotic syndrome, lupus
nephritis) and the Atlas biopsy cases are linked instead of repeated.

Facts and where they were checked (PubMed, December 16, 2026):
- Poggio et al., CJASN 2020;15:1595-1602 (meta-analysis, 87 studies, 118,064 native biopsies with automated devices
  under imaging): pain 4.3%, hematoma 11%, macroscopic hematuria 3.5%, transfusion 1.6%, intervention to stop bleeding
  0.3%, death 0.06% (0.03% for outpatients); higher in hospitalized patients and acute kidney disease.
- Corapi et al., AJKD 2012;60:62-73 (34 studies, 9,474 biopsies): macroscopic hematuria 3.5%, transfusion 0.9%;
  higher with 14-gauge needles, creatinine >= 2.0 mg/dL and AKI.
- Whittier & Korbet, JASN 2004;15:142-147 (750 biopsies, 23-24 h observation): 42% of complications seen by 4 h, 67% by
  8 h, 85% by 12 h, 89% by 24 h; creatinine >= 5.0 mg/dL OR 2.3; observation up to 24 h remains optimal.
- Patel et al., SIR consensus 2019 (JVIR 30:1168-1184): kidney biopsy is a high bleeding-risk procedure; blood thinners
  are held on a drug-specific schedule (wording here: your team gives the exact days; no day counts are stated).
- The lifting/exercise advice after biopsy is common practice, not trial evidence, and is worded as "most centers".
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import Form, sec, box, ul, p, two, steps, lang4, exists  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'clinical_b'))
import content as CT  # noqa: E402
import refs_b  # noqa: E402
from refs import doi  # noqa: E402

SLUG = 'rcm-kidney-biopsy-guide'
ROOT = Path(__file__).resolve().parents[3]

R = {
 'KB_POGGIO20': 'Poggio, E. D., McClelland, R. L., Blank, K. N., Hansen, S., Bansal, S., Bomback, A. S., Canetta, P. A., Khairallah, P., Kiryluk, K., Lecker, S. H., McMahon, G. M., Palevsky, P. M., Parikh, S., Rosas, S. E., Tuttle, K., Vazquez, M. A., Vijayan, A., Rovin, B. H., &amp; Kidney Precision Medicine Project. (2020). Systematic review and meta-analysis of native kidney biopsy complications. <em>Clinical Journal of the American Society of Nephrology</em>, <em>15</em>(11), 1595–1602. ' + doi('10.2215/CJN.04710420'),
 'KB_CORAPI12': 'Corapi, K. M., Chen, J. L. T., Balk, E. M., &amp; Gordon, C. E. (2012). Bleeding complications of native kidney biopsy: A systematic review and meta-analysis. <em>American Journal of Kidney Diseases</em>, <em>60</em>(1), 62–73. ' + doi('10.1053/j.ajkd.2012.02.330'),
 'KB_WHITTIER04': 'Whittier, W. L., &amp; Korbet, S. M. (2004). Timing of complications in percutaneous renal biopsy. <em>Journal of the American Society of Nephrology</em>, <em>15</em>(1), 142–147. ' + doi('10.1097/01.asn.0000102472.37947.14'),
 'KB_SIR19': 'Patel, I. J., Rahim, S., Davidson, J. C., Hanks, S. E., Tam, A. L., Walker, T. G., Wilkins, L. R., Sarode, R., &amp; Weinberg, I. (2019). Society of Interventional Radiology consensus guidelines for the periprocedural management of thrombotic and bleeding risk in patients undergoing percutaneous image-guided interventions, Part II: Recommendations. <em>Journal of Vascular and Interventional Radiology</em>, <em>30</em>(8), 1168–1184.e1. ' + doi('10.1016/j.jvir.2019.04.017'),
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


def builder():
    f = Form('kb')
    m = dict(slug=SLUG,
             title='My Kidney Biopsy: Before, During and After',
             doc_title='My Kidney Biopsy',
             subject='A plain-language guide for Filipino patients and families about a needle kidney biopsy: why it is done, blood tests and blood thinners before it, what happens on the day, rest and observation afterwards, honest risk numbers from large studies, warning signs at home, how the sample is read and when results come, costs, a packing list and questions to ask.',
             keywords='kidney biopsy, renal biopsy, percutaneous kidney biopsy, ultrasound-guided biopsy, transplant biopsy, bleeding risk, hematoma, blood in urine, blood thinners, aspirin, clopidogrel, warfarin, glomerulonephritis, nephrotic syndrome, lupus nephritis, Philippines',
             guide='guides/glomerulonephritis',
             more_guides=[('guides/nephrotic-syndrome', 'Nephrotic syndrome'),
                          ('guides/hematuria-blood-in-urine', 'Blood in the urine'),
                          ('guides/proteins-proteinuria', 'Proteins and proteinuria'),
                          ('guides/lupus-nephritis', 'Lupus nephritis'),
                          ('guides/pain-management-ckd', 'Safe pain relief in kidney disease'),
                          ('guides/nephrology-atlas-pathology', 'Atlas: kidney biopsy cases'),
                          ('downloads/rcm-lupus-and-my-kidneys', 'Lupus and My Kidneys (handout)'),
                          ('downloads/rcm-contrast-nsaid-alert-card', 'Contrast and NSAID alert card (handout)'),
                          ('downloads/rcm-my-kidney-care-plan', 'My Kidney Care Plan (handout)')],
             tools=[('guides/calc-proteinuria-uacr', 'Urine protein and albumin calculator'),
                    ('guides/lab-interpreter-guide', 'Lab Interpreter')],
             reviewed='December 16, 2026', reviewed_iso='2026-12-16',
             tag='Patient guide · Kidney biopsy', tag_color='teal', emoji='🔬',
             hero_title='My Kidney Biopsy:<br><em>Before, During and After</em>',
             hero_sub='Why your doctor wants a tiny piece of kidney, how to get ready, and how to stay safe afterwards.<br><em>Read it with your family before the day.</em>',
             stats=[('30–60 min', 'the procedure itself, with an awake patient and numbing medicine'),
                    ('12–24 h', 'of watching afterwards, because most bleeding shows up within 12 hours'),
                    ('98 in 100', 'people need no blood transfusion and no extra procedure')])
    m['more_guides'] = [x for x in m['more_guides'] if exists(x[0])]

    s1 = sec(1, 'Why your doctor <em>wants a biopsy</em>',
             p('Blood and urine tests can show that the kidneys are <b>leaking protein or blood</b>, or that kidney function is <b>falling</b>, but '
               'they often cannot show <b>why</b>. A <b>kidney biopsy</b> takes two or three thread-thin pieces of kidney, each about 1 to 2 cm long, '
               'through a needle. A kidney pathologist looks at them under three kinds of microscope.')
             + two(box('teal', 'What the biopsy tells your team', ul([
                       '<b>The exact disease</b>, for example IgA nephropathy, lupus nephritis, membranous nephropathy, diabetic kidney disease or an allergic reaction to a medicine.',
                       '<b>How active</b> the inflammation is right now.',
                       '<b>How much scarring</b> there is, which shows how much kidney can still be saved.',
                       'In a <b>transplanted kidney</b>: whether there is rejection, infection or a medicine effect.'])),
                   box('green', 'Why it is worth it', ul([
                       'Many kidney diseases look alike in blood tests but need <b>very different treatment</b>.',
                       'Strong medicines (steroids and other immune medicines) are given only when the biopsy shows they will help.',
                       'It may also show that strong treatment would <b>not</b> help, which spares you the side effects.']))),
             divider=False)
    s2 = sec(2, 'Getting ready: <em>the days before</em>',
             tbl(['What', 'Why', 'What you do'], [
                 ['Blood tests', 'Blood count, platelets, clotting tests and creatinine show whether bleeding risk is low enough', 'Have them done on the day your team asks; bring the results'],
                 ['Blood thinners', 'Kidney biopsy is a <b>high bleeding-risk</b> procedure (SIR 2019), so most blood thinners must be paused', 'Show your team every medicine. Wait for the exact stop and restart days. <b>Never stop on your own</b>'],
                 ['Blood pressure', 'High blood pressure raises the chance of bleeding', 'Take your blood pressure medicines as usual, including on the morning of the biopsy, unless told otherwise'],
                 ['Pain medicines', 'Ibuprofen, mefenamic acid, diclofenac, naproxen and celecoxib affect platelets and the kidneys', 'Avoid them; paracetamol is fine unless your doctor says otherwise'],
                 ['Herbal pills and supplements', 'Some (for example fish oil in high doses, ginkgo, garlic pills) may add to bleeding', 'Stop them only after asking your team; bring the bottles'],
                 ['Food', 'Some centers want an empty stomach in case you need another procedure', 'Follow your hospital’s fasting time; diabetes medicines may need a change'],
             ], ['28mm', None, '62mm'])
             + box('amber', 'Blood thinners your team must know about', ul([
                   'Aspirin', 'Clopidogrel, ticagrelor, prasugrel, cilostazol', 'Warfarin', 'Apixaban, rivaroxaban, dabigatran, edoxaban',
                   'Heparin or enoxaparin injections', 'Any medicine for a heart stent, artificial valve, stroke or clot'], cols2=True)
                   + p('Some of these protect a <b>stent or a heart valve</b>. Your kidney doctor may first ask your heart doctor whether it is safe to pause them.', 'nh-small')),
             'blue')
    s3 = sec(3, 'On the day: <em>what happens</em>',
             steps(['<b>Check-in.</b> A nurse checks your blood pressure, puts in an IV line and asks you to empty your bladder. You sign a consent form; ask any last questions.',
                    '<b>Positioning.</b> For your own kidneys you lie <b>face down</b> with a pillow under your belly. For a transplanted kidney you lie on your back, because it sits in the front of the lower belly.',
                    '<b>Finding the kidney.</b> The doctor uses <b>ultrasound</b> (sometimes CT) to see the lower edge of the kidney and marks the skin.',
                    '<b>Numbing.</b> The skin is cleaned and a local anesthetic is injected. You stay awake; some centers give a mild sedative.',
                    '<b>The samples.</b> You hold your breath when asked. The spring-loaded needle goes in and out in a second with a loud <b>click</b>. This is usually done two or three times.',
                    '<b>Pressure and bandage.</b> The doctor presses on the spot for several minutes and puts on a dressing. The whole procedure usually takes 30 to 60 minutes.'])
             + p('You may feel pressure and a brief deep ache with each sample. Tell the doctor if the pain is more than that.', 'nh-small'),
             'teal')
    s4 = sec(4, 'The hours after: <em>lie still and be watched</em>',
             two(box('teal', 'In the hospital', ul([
                     'Lie <b>flat in bed for several hours</b> (often 4 to 6), then rest with bathroom trips only.',
                     'Nurses check your <b>blood pressure and pulse</b> often, and look at every urine you pass.',
                     'A blood count may be repeated. Many hospitals keep you <b>overnight</b>.',
                     'Why so long? In a study of 750 biopsies, <b>only 67%</b> of problems had shown up by 8 hours and <b>85%</b> by 12 hours (Whittier &amp; Korbet, 2004).'])),
                 box('green', 'The first week or two at home', ul([
                     'Mild soreness for a few days is common. Use <b>paracetamol</b>, not ibuprofen or mefenamic acid.',
                     'Most centers advise <b>no heavy lifting</b> (a full balde of water, a sack of rice, a child), no hard exercise or sports and no long bumpy rides for about <b>1 to 2 weeks</b>.',
                     'Restart blood thinners <b>only</b> on the day your team gives you.',
                     'Pink urine once or twice can happen. Urine that stays red or has clots is a warning sign (below).']))),
             'green')
    s5 = sec(5, 'The risks, <em>in honest numbers</em>',
             p('A large review of <b>118,064 native kidney biopsies</b> done with ultrasound or CT guidance counted what happened afterwards (Poggio et al., 2020). '
               'Out of every <b>1,000 biopsies</b>:')
             + tbl(['What happened', 'About how many in 1,000', 'What it means'], [
                 ['A small collection of blood around the kidney (hematoma)', '110', 'Usually found only on ultrasound and heals by itself'],
                 ['Pain at the biopsy site needing attention', '43', 'Settles with simple pain relief'],
                 ['Visible blood in the urine', '35', 'Usually clears within a day or two with rest'],
                 ['Bleeding needing a blood transfusion', '16', 'One reason you stay to be watched'],
                 ['A procedure to stop bleeding', '3', 'Usually a small catheter procedure (embolization)'],
             ], [None, '30mm', '62mm'])
             + p('Serious problems are rare. The risk is <b>higher</b> in people already in the hospital, in sudden kidney injury, with very high creatinine, '
                 'with high blood pressure, and with low platelets or blood thinners still in the body. Your team weighs these before deciding.', 'nh-small'),
             'amber')
    s6 = sec(6, 'Warning signs <em>after you go home</em>',
             two(box('red', 'Go to the emergency room now', ul([
                     'Urine that is <b>red or has clots</b>, or you <b>cannot pass urine</b>',
                     '<b>Worsening</b> pain in the back, side or belly',
                     'Feeling <b>faint or dizzy</b>, a fast heartbeat, cold sweaty skin',
                     'Bleeding through the bandage that does not stop with pressure'])),
                 box('amber', 'Call your team the same day', ul([
                     'Fever of 38 °C or more',
                     'Redness, swelling or pus at the biopsy site',
                     'Pink urine that has not cleared after 2 days',
                     'Questions about when to restart a medicine']))),
             'red')
    s7 = sec(7, 'Reading the sample: <em>when results come</em>',
             p('The pieces are split three ways: <b>light microscopy</b> (the shape of the filters and scarring), <b>immunofluorescence</b> '
               '(which antibodies and proteins are stuck in the filters) and <b>electron microscopy</b> (the finest details). '
               'A first reading may be ready in a few days; the full report, especially electron microscopy, can take <b>one to two weeks</b>, '
               'and longer if the sample is sent to another laboratory.')
             + box('blue', 'At the results visit', ul([
                   'Ask for the <b>name of the disease</b>, how active it is and how much scarring there is.',
                   'Ask for a <b>copy of the report</b> and keep it with your records; future doctors will need it.',
                   'Ask what the plan is and how you will know it is working.'])),
             'blue')
    s8 = sec(8, 'Costs and <em>practical help</em>',
             ul(['Ask the hospital billing office for a <b>written estimate</b>: the biopsy, the room, the pathology fee and any special stains or electron microscopy.',
                 'Ask how much your <b>PhilHealth</b> benefit covers for the admission and procedure.',
                 'In government hospitals, ask the social worker about <b>Malasakit Center</b> help; the <b>PCSO</b> Medical Access Program may help too.',
                 'Arrange a <b>companion</b> to stay with you and take you home; you should not drive or commute alone that day.']),
             'green')
    s9 = sec(9, 'My biopsy <em>checklist</em>',
             f.chklist(['Blood tests done and results with me', 'Exact stop and restart days for each blood thinner written down',
                        'Blood pressure medicines taken this morning (unless told otherwise)', 'Fasting time followed',
                        'List of all medicines, herbal pills and supplements', 'PhilHealth ID and valid ID, hospital papers',
                        'A companion for the day and the ride home', 'Paracetamol at home; no ibuprofen or mefenamic acid',
                        'Two weeks with no heavy lifting planned at work and at home', 'Results visit date: ' + f.i('d', '32mm')], cols2=True)
             + '<div class="nh-lines">' + f.line('Blood thinner and stop date') + f.line('Restart date') + f.line('Hospital and time to arrive') + '</div>',
             'teal')
    s10 = sec(10, 'My plan <em>in four languages</em>',
              lang4('Show my team every medicine. Stop blood thinners only on the day they give me. Lie still after the biopsy. Go to the emergency room for red urine with clots, worsening pain or feeling faint.',
                    'Ipakita sa aking team ang lahat ng gamot. Itigil lang ang pampalabnaw ng dugo sa araw na sinabi nila. Humiga nang hindi gumagalaw pagkatapos ng biopsy. Pumunta sa emergency room kung pula at may namuong dugo ang ihi, lumalala ang sakit, o nahihilo.',
                    'Ipakita sa akong team ang tanang tambal. Hunonga lang ang pampanipis sa dugo sa adlaw nga ilang gisulti. Higda nga dili molihok human sa biopsy. Adto sa emergency room kung pula ug may mga clot ang ihi, mograbe ang sakit, o malipong.',
                    'Ipakit ke king team ku ing eganagang gamot. Pundan ke mu ing pampalabnaw daya king aldo a sinabi ra. Makaili ku ating e makakilu kaibat ning biopsy. Munta ku king emergency room nung malutu ampong ating clot ing ati, lalala ing sakit, o kaliliyu ku.'),
              'teal')
    s11 = sec(11, 'Questions to ask <em>before the biopsy</em>',
              f.chklist(['Why do I need a biopsy, and what will change because of the result?', 'Is there another way to find the answer?',
                         'Which of my medicines must I stop, on which day, and when do I restart?', 'Will I stay overnight?',
                         'What are my own risks, given my blood pressure, creatinine and platelets?', 'When and how will I get the results?']),
              'blue')
    page1 = fig('overview', 'Kidney biopsy at a glance: getting ready, the day, the hours after, warning signs and results.',
                '<b>Your biopsy at a glance.</b> Each step is explained below.') + s1 + s2
    page2 = fig('day', 'On the day: lying face down, ultrasound finds the kidney, numbing, breath-hold and the spring-loaded needle, pressure afterwards.',
                '<b>The biopsy itself.</b> Most people describe pressure and a click, not sharp pain.') + s3 + s4
    page3 = s5 + fig('warning', 'Warning signs after a kidney biopsy: go now for red urine with clots, worsening pain or fainting; call the same day for fever or redness.',
                     '<b>When to go, when to call.</b>') + s6 + s7
    page4 = s8 + s9 + s10 + s11
    pages = [('Why and How to Get Ready', page1), ('The Day and the Hours After', page2), ('Risks, Warning Signs and Results', page3),
             ('Costs, My Checklist and Questions', page4)]
    return m, pages, [refs_b.RB[k] for k in ('KB_POGGIO20', 'KB_CORAPI12', 'KB_WHITTIER04', 'KB_SIR19')]


CT.C[SLUG] = dict(
    example=('A composite story: Mang Rudy, 52',
             '<p><i>A composite of several patients, with details changed; not a real person.</i> Mang Rudy is a jeepney operator from Pampanga with high blood pressure '
             'and a heart stent placed two years ago.</p>'
             '<ul><li>His legs swelled and his urine turned foamy. His urine protein was <b>6 g a day</b> and his albumin low: nephrotic syndrome.</li>'
             '<li>He takes <b>aspirin and clopidogrel</b> for his stent. His kidney doctor called his cardiologist, who agreed he could stop clopidogrel '
             'for a set number of days and keep aspirin. The biopsy was planned around that.</li>'
             '<li>On the day, his blood pressure was 165/95, so the biopsy waited until it was controlled. It was done the next morning; he stayed overnight.</li>'
             '<li>His urine was pink once, then clear. He restarted clopidogrel on the day his team gave him.</li>'
             '<li>The biopsy showed <b>membranous nephropathy</b>, a disease treated very differently from diabetic kidney disease, which his family had assumed.</li></ul>'),
    faq=[('Will it hurt?', 'You will be numbed. Most people feel pressure and a deep ache for a second with each sample, and soreness for a few days, which paracetamol usually handles.'),
         ('Can a biopsy damage my kidney?', 'The pieces are tiny compared with the whole kidney, which has about a million filters, so kidney function does not drop because of the samples. The main risk is bleeding, which is why you are watched afterwards.'),
         ('Why can’t I just restart my blood thinner when I get home?', 'The biopsy track needs time to seal. Your team picks the restart day by weighing your bleeding risk against your clot risk.'),
         ('Do I need a biopsy if I have diabetes?', 'Not always. Doctors suggest one when the picture does not fit diabetes alone, for example blood in the urine, a fast fall in kidney function or protein that appears without eye changes.'),
         ('Can my transplanted kidney be biopsied?', 'Yes. It sits close to the skin of the lower belly, so you lie on your back. It is the most reliable way to check for rejection.')],
    clin=[('Evidence', [
            'Native biopsy complications (Poggio et al., 2020; 118,064 biopsies, automated devices with imaging): pain 4.3%, hematoma 11%, macroscopic hematuria 3.5%, transfusion 1.6%, intervention 0.3%, death 0.06% (0.03% outpatient); higher in inpatients and acute kidney disease.',
            'Corapi et al., 2012: hematuria 3.5%, transfusion 0.9%; higher transfusion with 14-gauge needles (2.1% vs 0.5%), mean creatinine ≥ 2.0 mg/dL and AKI.',
            'Timing (Whittier & Korbet, 2004; 750 biopsies): 42% of complications by 4 h, 67% by 8 h, 85% by 12 h, 89% by 24 h; creatinine ≥ 5.0 mg/dL OR 2.3. Same-day discharge after ≤ 8 h of observation misses about a third of complications.',
            'SIR 2019 consensus: kidney biopsy is a high bleeding-risk procedure; antiplatelet and anticoagulant holding is drug-specific, with cardiology input for recent stents or mechanical valves.']),
          ('Practical points (Philippines)', [
            'Control blood pressure before the procedure; postpone if markedly elevated.',
            'Request electron microscopy at the outset when glomerular disease is suspected; it may be sent out and drives the turnaround time.',
            'Give the patient the exact stop and restart dates in writing; this handout has a space for them.'])],
    links=[('guides/glomerulonephritis', 'Glomerulonephritis'), ('guides/nephrotic-syndrome', 'Nephrotic syndrome'),
           ('guides/nephrology-atlas-pathology', 'Atlas: kidney biopsy cases')],
    qr=('guides/glomerulonephritis', 'Read the Glomerulonephritis guide'),
    refs=[])
