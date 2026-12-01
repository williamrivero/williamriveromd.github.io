#!/usr/bin/env python3
"""Clinical and editorial edits applied to the converted sources (December 1, 2026).
Each edit is exact (old -> new) and fails loudly if the text is not found, so the
script documents every change made on top of the converted text. Run after convert.py."""
import re, sys
from pathlib import Path
SRC = Path(__file__).resolve().parents[1] / 'src'

def load(n): return (SRC / (n + '.html')).read_text()
def save(n, s): (SRC / (n + '.html')).write_text(s)
def E(n, old, new, count=1):
    s = load(n)
    if old not in s: raise SystemExit(f'NOT FOUND in {n}: {old[:100]!r}')
    save(n, s.replace(old, new, count))
def R(n, pattern, new, flags=re.S, must=True):
    s = load(n); s2, k = re.subn(pattern, new, s, flags=flags)
    if must and not k: raise SystemExit(f'PATTERN NOT FOUND in {n}: {pattern[:100]!r}')
    save(n, s2)
def meta(n, **kw):
    import json
    s = load(n); m = re.search(r'(?s)<script type="application/json" id="meta">(.*?)</script>', s)
    d = json.loads(m.group(1)); d.update(kw)
    save(n, s.replace(m.group(1), '\n' + json.dumps(d, ensure_ascii=False, indent=1) + '\n'))
def after_heading(n, heading_text, html):
    """Insert html right after the first <h2>/<h3> whose text contains heading_text."""
    s = load(n)
    m = re.search(r'<h([23]) class="fl-h3?"[^>]*>[^<]*?' + re.escape(heading_text) + r'.*?</h\1>', s, re.S)
    if not m: raise SystemExit(f'heading not found in {n}: {heading_text}')
    save(n, s[:m.end()] + '\n' + html + s[m.end():])
def replace_block(n, contains, html):
    """Replace the whole top-level block (one line in <main>) that contains `contains`."""
    s = load(n); lines = s.split('\n'); hit = [i for i, l in enumerate(lines) if contains in l]
    if not hit: raise SystemExit(f'block not found in {n}: {contains[:80]}')
    lines[hit[0]] = html; save(n, '\n'.join(lines))

EDITS = []
def edit(fn): EDITS.append(fn); return fn

# ---------------------------------------------------------------- anemia handout
@edit
def anemia():
    n = 'ckd-anemia-kdigo-2026-handout'
    s = load(n)
    s = s.replace('<h2 class="fl-h">', '<h3 class="fl-h3">').replace('</h2>', '</h3>')
    heads = [('Treatment review', 'English · Understanding your anemia', False),
             ('Pagsusuri ng gamutan', 'Tagalog · Pag-unawa sa iyong anemia', True),
             ('Pagsusi sa pagtambal', 'Cebuano · Pagsabot sa imong anemia', True),
             ('Pamanuri king gamutan', 'Kapampangan · Pamag-intindi king kekang anemia', True)]
    for first, h2, brk in heads:
        tag = f'<h3 class="fl-h3">{first}</h3>'
        if tag not in s: raise SystemExit('anemia: ' + first)
        s = s.replace(tag, ('<div class="fl-pagebreak"></div>\n' if brk else '') + f'<h2 class="fl-h">{h2}</h2>\n' + tag, 1)
    save(n, s)
    meta(n, hero_title='Understanding your <em>anemia</em>',
         hero_sub='For adults with chronic kidney disease · English, Tagalog, Cebuano and Kapampangan')

# ---------------------------------------------------------------- sodium (decision 2)
@edit
def sodium():
    n = 'wgmr-sodium-food-guide'
    s = load(n)
    s = s.replace('"80%",\n   "Filipinos Exceed Limit"', '"~300 mL",\n   "Water held by each extra 1 g of sodium"')
    save(n, s)
    E(n, 'Many Filipinos consume 4,000–6,000 mg of sodium daily — 2–3× the CKD limit — primarily through condiments and processed foods used during cooking.',
      'A single day that uses patis, toyo, bagoong and broth cubes in cooking can easily reach 2–3 times this limit.')

# ---------------------------------------------------------------- potassium (decision 1)
K_TABLE = ('<table class="fl-t"><thead><tr><th>Kidney function</th><th>Usual blood potassium goal</th><th>Key note</th></tr></thead><tbody>'
 '<tr><td>CKD stage 1–3</td><td>3.5–5.0 mEq/L</td><td>Most people need no potassium limit. Limit only if your blood potassium runs high.</td></tr>'
 '<tr><td>CKD stage 4–5, not on dialysis</td><td>3.5–5.0 mEq/L</td><td>Your team decides from your blood test, your medicines and your bowel habits whether to limit potassium.</td></tr>'
 '<tr><td>Hemodialysis</td><td>3.5–5.5 mEq/L before dialysis</td><td>Potassium rises between sessions; the long weekend gap is the riskiest time.</td></tr>'
 '<tr><td>Peritoneal dialysis</td><td>3.5–5.5 mEq/L</td><td>Daily exchanges remove potassium; low potassium is common, so some people need more, not less.</td></tr>'
 '</tbody></table>')
K_CALL = ('<div class="fl-call info"><div class="ct">Your potassium limit is set for you, not by a chart</div>'
 '<p>KDIGO 2024 advises against blanket potassium limits. Your team decides from your blood potassium, your medicines and your kidney function '
 'whether you need a lower-potassium diet. Restrict potassium only when it is high, and keep eating fruits and vegetables if it is not.</p>'
 '<p>My potassium plan from my team: limit? <input type="checkbox" class="rcm-chk" style="width:9px;height:9px"> No '
 '<input type="checkbox" class="rcm-chk" style="width:9px;height:9px"> Yes · last potassium <input class="rcm-in" style="width:22mm"> · '
 'next check <input class="rcm-in" style="width:22mm"></p></div>\n'
 '<h3 class="fl-h3">Lower- and higher-potassium Filipino foods</h3>\n'
 '<table class="fl-t"><thead><tr><th>Food group</th><th>Lower in potassium</th><th>Higher in potassium</th></tr></thead><tbody>'
 '<tr><td>Starches</td><td>White rice, sago, cassava, pandesal</td><td>Kamote, gabi, potato (unless leached)</td></tr>'
 '<tr><td>Vegetables</td><td>Upo, sayote, repolyo, pipino, alugbati (boiled and drained)</td><td>Kamote tops, malunggay, kalabasa, monggo</td></tr>'
 '<tr><td>Protein</td><td>Egg, fish, chicken (boiled)</td><td>Dried fish, processed meats with potassium additives</td></tr>'
 '<tr><td>Fruit</td><td>Apple, pear, pineapple, drained canned fruit</td><td>Banana (lakatan, saba), avocado, langka</td></tr>'
 '<tr><td>Drinks and extras</td><td>Water, plain tea</td><td>Buko water, juices, sports drinks, tomato sauce, chocolate or cocoa drinks, salt substitutes</td></tr>'
 '</tbody></table>')
@edit
def potassium():
    n = 'wgmr-potassium-food-guide'
    replace_block(n, 'Usual Dietary K+ Range*', K_TABLE)
    replace_block(n, '*These are ranges dietitians commonly use', K_CALL)
    E(n, 'Well within 1,500–2,000 mg limit for CKD 4–5', 'A low-potassium day for when your team asks you to limit potassium')
    s = load(n)
    for bad in ['2,000–3,000 mg/day', '1,500–2,000 mg/day', '2,000–2,500 mg/day', '2,500–3,000 mg/day']:
        if bad in s: raise SystemExit('potassium still has ' + bad)

# ---------------------------------------------------------------- phosphorus (decision 3)
PTH_NOND = 'Best level not known; a rising or high PTH is checked for high phosphate, low calcium or low vitamin D'
@edit
def phosphorus():
    n = 'wgmr-phosphorus-food-guide'
    E(n, '<td>Watch the trend; treat if rising</td>', f'<td>{PTH_NOND}</td>', count=2)
    E(n, "<td>About 2–9× the lab&#x27;s upper limit (~150–600 pg/mL)</td>",
      "<td>Dialysis: about 2–9 times the lab&#x27;s upper normal limit. Not on dialysis: as for stage 3–4</td>")
    E(n, 'PTH targets are wider in dialysis — discuss with your nephrologist.',
      'PTH: no target is known before dialysis (a rising or high PTH is checked for high phosphate, low calcium or low vitamin D); on dialysis, about 2–9 times the upper normal limit.')
    E(n, '<td>Dialysis: 2–9× upper normal; CKD 3–5: trend</td>',
      '<td>Dialysis: about 2–9× upper normal. CKD 3–5: no set target; a rising PTH is checked for causes</td>')
    E(n, '<b>Step 3:</b> Calcium × phosphorus product rises → calcium-phosphorus crystals deposit in blood vessels',
      '<b>Step 3:</b> Calcium and phosphate deposit in artery walls')
    E(n, 'Simultaneously, the calcium × phosphorus product rises, driving vascular calcification',
      'At the same time, calcium and phosphate deposit in artery walls (vascular calcification)')
    E(n, 'KDIGO 2017 advises lowering high phosphorus toward the normal range (about 2.5–4.5 mg/dL).</figcaption>',
      'KDIGO 2017 advises lowering high phosphorus toward the normal range (about 2.5–4.5 mg/dL). <b>Correction:</b> the figure&#x27;s banner &quot;every 1 mg/dL above target is linked to about 18% more cardiovascular events&quot; is not supported by a cited source and should be disregarded; this figure is scheduled for replacement.</figcaption>')
    R(n, r'<p class="fl-p"><b>Full references \(APA 7\): see the “Keep learning” box\.</b></p>\n?', '')

# ---------------------------------------------------------------- gout (decision 4)
GOUT_REFS = [
 'Proficient Rx LP. (2022). <em>Colcrys (colchicine) tablets</em> [Prescribing information]. DailyMed, U.S. National Library of Medicine. <a href="https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=d6adc880-5499-4691-93f3-27c87902d5fc">https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=d6adc880-5499-4691-93f3-27c87902d5fc</a>',
 'Rising Pharma Holdings, Inc. (2026). <em>Allopurinol tablets</em> [Prescribing information]. DailyMed, U.S. National Library of Medicine. <a href="https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=30ad5ba2-1cef-4933-b104-0597f6a2aaa2">https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=30ad5ba2-1cef-4933-b104-0597f6a2aaa2</a>']
COLCH_CARD = ('<div class="fl-call mid"><div class="ct">⚠ Colchicine in CKD (US label)</div>'
 '<p><b>Normal kidney function, flare:</b> 1.2 mg, then 0.6 mg one hour later.<br>'
 '<b>Severe kidney disease:</b> the flare course is not repeated more often than every two weeks; prevention starts at 0.3 mg a day.<br>'
 '<b>Dialysis:</b> a single 0.6 mg flare dose, not repeated more often than every two weeks; prevention 0.3 mg twice a week.<br>'
 '<b>Never</b> with clarithromycin or other strong CYP3A4 or P-glycoprotein inhibitors when kidney or liver function is reduced (fatal toxicity has been reported). '
 'Your doctor sets your dose.</p></div>')
@edit
def gout():
    n = 'wgmr-gout-uric-acid-guide'
    E(n, 'In CKD, start low (50 mg/day), titrate slowly, and check creatinine every 4–6 weeks during titration.',
      'Your doctor starts allopurinol low (100 mg a day or less, lower in advanced CKD) and raises it step by step until uric acid reaches the target.')
    E(n, 'If colchicine: 1 mg at first sign of flare, then 0.5 mg after 1 hour (low-dose protocol). Dose-reduce in CKD (see table below).',
      'If colchicine: take exactly the flare dose your doctor prescribed; in CKD and dialysis the dose is lower and is not repeated soon (see the colchicine card).')
    E(n, '<b>Increase water intake to 2–3 L/day</b> — Unless your nephrologist has restricted fluids.',
      '<b>Drink enough water to keep your urine pale</b> — unless your nephrologist has limited your fluids.')
    R(n, r'<ul class="fl-ul">(<li>1<b>Rest the joint.*?)</ul>', lambda m: '<ol class="fl-ol">' + m.group(1) + '</ol>')
    R(n, r'<li>\d(<b>)', r'<li>\1')
    E(n, '(≤0.5 mg/day if eGFR &lt;30)', '(at a lower dose that your doctor sets; the label lowers it in severe kidney disease and dialysis)')
    R(n, r'<div class="fl-call mid"><div class="ct">⚠ Colchicine Dose Reduction in CKD</div>.*?</p></div>', COLCH_CARD)
    E(n, '<td>50–300 mg/day</td>', '<td>Your doctor sets the dose</td>')
    E(n, '<b>Start at 50 mg/day in CKD</b> — titrate by 50 mg every 2–4 weeks to target UA &lt;6 mg/dL.',
      '<b>Start low</b> (100 mg a day or less; lower in CKD stage 4 or worse) and raise step by step to uric acid &lt;6 mg/dL (ACR 2020; US label).')
    E(n, 'HLA-B*58:01 screening recommended in Filipino and Han Chinese patients before starting (higher DRESS risk).',
      'ACR 2020 conditionally recommends HLA-B*58:01 testing before starting in people of Southeast Asian (including Filipino) or Han Chinese descent, who carry this higher-risk gene more often.')
    E(n, '<td>0.5–1 mg/day (prophylaxis);<br>1 mg acute</td>', '<td>Your doctor sets the dose (see the colchicine card)</td>')
    E(n, '<b>Reduce dose in CKD</b> (see Page 7).', '<b>Lower dose in CKD and dialysis</b> (see the colchicine card).')
    E(n, '<td>20–40 mg/day × 3–5 days</td>', '<td>Your doctor sets the dose (short course)</td>')
    E(n, 'In CKD, allopurinol must be started at 50 mg/day and titrated slowly',
      'In CKD, allopurinol is started at a low dose and raised slowly')
    s = load(n); import json
    m = re.search(r'(?s)<script type="application/json" id="meta">(.*?)</script>', s); d = json.loads(m.group(1))
    for r_ in GOUT_REFS:
        if r_ not in d['refs']: d['refs'].append(r_)
    meta(n, refs=d['refs'])

# ---------------------------------------------------------------- fiber (decision 5 + corrected values)
@edit
def fiber():
    n = 'wgmr-fiber-food-guide'
    R(n, r'(<td>Black beans \(itim na beans, boiled\)</td><td>½ cup cooked</td><td[^>]*>)15 g', r'\g<1>7.5 g')
    R(n, r'(<td>Garbanzos / chickpeas \(boiled\)</td><td>½ cup cooked</td><td[^>]*>)12 g', r'\g<1>6 g')
    E(n, 'Whole prunes and psyllium husk contain both types in useful proportions.',
      'Psyllium husk and whole prunes contain both types in useful proportions (prunes are high in potassium; see the prune note below).')
    E(n, 'CKD 4–5: limit to 2–3 pieces (high K).',
      '<b>Prunes are high in potassium:</b> if your potassium is high or you are on dialysis, choose oats, apple or pear with the skin, cabbage or cauliflower instead, and ask your team about a stool softener.')
    E(n, '<b>What actually works:</b> whole prunes (5–6 pieces) or psyllium husk (1 tsp in water)',
      '<b>What actually works:</b> psyllium husk (1 tsp in water) or whole prunes (5–6 pieces; high in potassium, so not if your potassium is high or you are on dialysis)')
    R(n, r'(<td[^>]*>)Psyllium \(C-Lium\), prunes, oats \+ water</td>', r'\1Psyllium (C-Lium), oats + water; prunes only if potassium is not high</td>')

# ---------------------------------------------------------------- LPD / VLPD (decision 6)
KETO_REF = ('Fresenius Kabi. (n.d.). <em>Ketosteril</em> [Product information]. '
 '<a href="https://www.fresenius-kabi.com/hk/products/oral-amino---keto-acids/ketosteril">https://www.fresenius-kabi.com/hk/products/oral-amino---keto-acids/ketosteril</a>')
@edit
def lpd():
    n = 'wgmr-lpd-vlpd-diet-plan-ckd'
    s = load(n)
    s = s.replace('"0.6 g/kg",\n   "LPD Protein Target"', '"0.55–0.6 g/kg",\n   "LPD protein (KDOQI 2020)"')
    s = s.replace('"0.3 g/kg",\n   "VLPD Protein Target"', '"0.28–0.43 g/kg",\n   "VLPD + ketoanalogues"')
    s = s.replace('"1 tab/5 kg",\n   "KA Dose (Ketosteril)"', '"1 tab / 5 kg",\n   "Ketosteril label dose"')
    save(n, s)
    E(n, '<p>CKD Stage 3b–4 · eGFR 15–44 mL/min</p>',
      '<p>KDOQI 2020: 0.55–0.6 g/kg/day for metabolically stable adults with CKD stage 3–5 not on dialysis, under dietitian supervision</p>')
    E(n, '<p>CKD Stage 4–5 · eGFR &lt;30 · Garneata 2016 Protocol</p>',
      '<p>KDOQI 2020: 0.28–0.43 g/kg/day with ketoanalogues, for the same adults, under dietitian supervision (protocol tested by Garneata 2016)</p>')
    E(n, '<b>Who follows LPD?</b> Patients with CKD stage 3b–4 (eGFR 15–44).',
      '<b>Who follows LPD?</b> Metabolically stable adults with CKD stage 3–5 not on dialysis, as their nephrologist and dietitian advise (KDOQI 2020).')
    E(n, '<b>Who follows VLPD?</b> CKD stage 4–5 (eGFR &lt;30).',
      '<b>Who follows VLPD?</b> Selected metabolically stable adults with CKD stage 3–5 not on dialysis, with ketoanalogues and close dietitian supervision (KDOQI 2020).')
    E(n, '<th>KA Tablets<br>(1 tab / 5 kg)</th>', '<th>KA tablets<br>(label: 1 tab / 5 kg / day)</th>')
    # bananas and coconut water out of the meal plans (both are high in potassium)
    E(n, '1 medium kamote (boiled) + ½ cup sago in sugar + 1 saba banana', '1 medium kamote (boiled) + ½ cup sago in sugar + 1 small apple')
    E(n, '1 cup boiled gabi + 1 saba banana + sugarcane juice (1 cup)', '1 cup boiled gabi + 1 small pear + sugarcane juice (1 cup)')
    E(n, '1 cup sago in sugar syrup + 1 ripe banana', '1 cup sago in sugar syrup + ½ cup canned pineapple (drained)')
    E(n, '1 cup boiled gabi + 1 ripe banana + 1 cup sago in buko juice', '1 cup boiled gabi + 1 small apple + 1 cup sago in sugar syrup')
    E(n, '1 cup sweet corn (nilagang mais) + 1 cup sago in sugar + 1 banana', '1 cup sweet corn (nilagang mais) + 1 cup sago in sugar + 1 small pear')
    s = load(n)
    for left in ['saba banana +', 'ripe banana', 'buko juice']:
        i = s.find(left)
        if i != -1 and '<td>Snack' in s[max(0, i-200):i]: raise SystemExit('LPD banana left: ' + s[i-80:i+40])
    E(n, '<td>Buko (coconut water)</td>', '<td>Buko (coconut water) — high in potassium; ask your team first</td>')
    E(n, '<td>Saba banana (boiled)</td>', '<td>Saba banana (boiled) — high in potassium; ask your team first</td>')
    R(n, r'(<div class="fl-call info"><p>)\d(Take KA tablets)', r'\1\2')
    R(n, r'<p>(\d)(?=[A-Z])', '<p>')
    s = load(n); import json
    m = re.search(r'(?s)<script type="application/json" id="meta">(.*?)</script>', s); d = json.loads(m.group(1))
    if KETO_REF not in d['refs']: d['refs'].append(KETO_REF)
    meta(n, refs=d['refs'])

# ---------------------------------------------------------------- typhoon (decision 7)
MISSED = ('<h2 class="fl-h">If a Hemodialysis Session Is Missed</h2>\n'
 '<ol class="fl-ol"><li><b>Never skip a session on your own.</b> Go unless your unit tells you it is closed or the trip is unsafe.</li>'
 '<li><b>Missed a session, or the unit is closed?</b> Call your unit the same day to reschedule, or ask them to find an alternate unit that can dialyze you.</li>'
 '<li><b>Until you are dialyzed,</b> follow the three-day emergency kidney diet: very little salt, potassium and fluid.</li>'
 '<li><b>Go to the nearest ER now</b> for shortness of breath, chest pain, muscle weakness or a pounding or irregular heartbeat, or confusion or unusual sleepiness.</li></ol>')
@edit
def typhoon():
    n = 'wgmr-typhoon-disaster-preparedness-dialysis'
    s = load(n)
    s = s.replace('"48 hrs",\n   "Max Safe Missed HD"', '"Same day",\n   "Call your unit"')
    save(n, s)
    R(n, r'<h2 class="fl-h">Missed Hemodialysis Session — Protocol by Hours</h2>\n<table class="fl-t">.*?</table>', MISSED)
    E(n, 'Missed dialysis decision tree: the critical threshold is 48 hours without hemodialysis. At 24 hours with symptoms, go directly to the ER.',
      'If dialysis is missed: call your unit the same day, follow the emergency diet, and go to the ER for warning signs. (The hour timeline shown in this older figure is outdated; this figure is scheduled for replacement.)')
    s = load(n)
    if re.search(r'48\s*h', s): raise SystemExit('typhoon still mentions 48 h: ' + re.search(r'.{60}48\s*h.{40}', s).group(0))

# ---------------------------------------------------------------- holiday (decision 8)
@edit
def holiday():
    n = 'wgmr-holiday-kidney-syndrome-guide'
    E(n, '&quot;Holiday Kidney Syndrome&quot; refers to the well-documented spike in CKD and dialysis-related hospitalizations during the Philippine Christmas season (November–January), Holy Week, and fiesta season. The pattern is consistent across nephrology centers: emergency admissions rise sharply after major celebrations, driven by a cluster of predictable causes that all converge at the same time.',
      '&quot;Holiday Kidney Syndrome&quot; is the name we use for the cluster of kidney problems that can follow the Philippine Christmas season (November–January), Holy Week and fiesta season: salty party food, high-potassium fruit, extra drinks, missed medicines and skipped or shifted dialysis sessions, all at the same time. One part of it is well studied: in a large U.S. study of people on hemodialysis three times a week, deaths and hospital admissions for heart problems were higher on the day after the longest gap between sessions (Foley et al., 2011). Holidays can stretch that gap even longer.')

# ---------------------------------------------------------------- viral: machine assignment (Dr. Rivero, Philippine local standard)
@edit
def viral():
    n = 'wgmr-viral-infections-vaccinations-ckd'
    E(n, 'Do not wait for the next session.</p></div></td><td></td></tr>',
      'Do not wait for the next session.</p></div></td><td><div class="fl-call "><div class="ct">Hepatitis C and HIV</div>'
      '<p><b>Hepatitis C — Philippine standard:</b> a dedicated hepatitis C machine, never used for other patients, with strict cleaning between sessions. '
      '<b>HIV:</b> standard precautions. International guidelines allow standard precautions for hepatitis C; this unit follows the Philippine local standard.</p></div></td></tr>')

# ---------------------------------------------------------------- anemia reference: restore the page-2 title lost with the page hero
@edit
def anemia_ref():
    n = 'ckd-anemia-kdigo-2026-reference'
    E(n, '<table class="fl-t heat"><thead><tr><th>Decision</th>',
      '<div class="fl-pagebreak"></div>\n<h2 class="fl-h">ESA review and monthly HD checklist</h2>\n'
      '<p class="fl-note">Adult clinical reference · Use clinical judgment and the locally approved product label.</p>\n'
      '<table class="fl-t heat"><thead><tr><th>Decision</th>')

# ---------------------------------------------------------------- holiday syndrome: cross-link the new holiday diet handout
@edit
def holiday_link():
    n = 'wgmr-holiday-kidney-syndrome-guide'
    s = load(n); import json
    m = re.search(r'(?s)<script type="application/json" id="meta">(.*?)</script>', s); d = json.loads(m.group(1))
    t = ['downloads/wgmr-holiday-season-ckd-dialysis-diet.pdf', 'Holiday season eating: CKD and dialysis (PDF)']
    if t not in d['tools']: d['tools'].insert(0, t)
    meta(n, tools=d['tools'])

if __name__ == '__main__':
    only = set(sys.argv[1:])
    for fn in EDITS:
        if not only or fn.__name__ in only:
            fn(); print('ok', fn.__name__)
