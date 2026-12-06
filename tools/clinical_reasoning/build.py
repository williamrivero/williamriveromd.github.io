#!/usr/bin/env python3
"""Build Renal Rounds from the editorial source. Run from any directory; --check is read-only."""
import argparse
import hashlib
import html
import json
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from tools.clinical_reasoning.content import CASES
from tools.clinical_reasoning.resources import RES, STAGE_LINKS
from tools.clinical_reasoning.sources import EXTRA_REFS
from patch_theme_modes import current_block
from patch_site_nav import patch_text, script_tag
from patch_share_slot import patch as share_slot
from build_theme_dim import refresh_dimg
from tools.brand.identity import version_identity_links
import hero_title

SITE = 'https://renalcarematters.com'
DATE = '2026-12-06'
STAMP = '2026-12-06T13:27:28+08:00'
E = html.escape
LINKS = {
'prescriber':('/guides/medication-operational-guide','CKD Prescriber’s Playbook'),
'egfr':('/guides/calc-egfr-ckd-epi','eGFR calculator'),
'losartan':('/drugs/losartan','Losartan prescribing information'),
'pocus':('/guides/pocus-nephrology','Point-of-care ultrasound field guide'),
'loop':('/guides/loop-diuretics','Loop diuretics'),
'nephrotic':('/guides/nephrotic-syndrome','Nephrotic syndrome'),
'diabetes-mismatch':('/guides/diabetes-kidney-disease-not-always-diabetic','When kidney disease in diabetes is not diabetic kidney disease'),
'nephritic':('/guides/nephritic-syndromes','Nephritic syndrome'),
'biopsy':('/atlas/','Nephrology Visual Atlas'),
'sodium':('/guides/dysnatremia','Dysnatremia'),
'urine':('/guides/unlocking-urine-electrolytes-clinician','Unlocking urine electrolytes'),
'financial':('/guides/ckd-financial-stress','CKD and financial stress'),
'finder':('/kidney-care/','Kidney Care Finder'),
'drugs':('/drugs/','Drug Index'),
'dialysis':('/guides/when-should-dialysis-start','When should dialysis start?'),
'kfre':('/guides/calc-kfre','Kidney Failure Risk Equation'),
'access':('/guides/hemodialysis-access-lifeline','Hemodialysis access: a lifeline that lasts')}
REFS = {
'ckd': ('Kidney Disease: Improving Global Outcomes (KDIGO) CKD Work Group. (2024). KDIGO 2024 clinical practice guideline for the evaluation and management of chronic kidney disease. <em>Kidney International</em>, <em>105</em>(4S), S117–S314.', '10.1016/j.kint.2023.10.018'),
'glomerular': ('Kidney Disease: Improving Global Outcomes (KDIGO) Glomerular Diseases Work Group. (2021). KDIGO 2021 clinical practice guideline for the management of glomerular diseases. <em>Kidney International</em>, <em>100</em>(4S), S1–S276.', '10.1016/j.kint.2021.05.021'),
'ada': ('American Diabetes Association Professional Practice Committee for Diabetes. (2026). 11. Chronic kidney disease and risk management: Standards of Care in Diabetes—2026. <em>Diabetes Care</em>, <em>49</em>(Supplement 1), S246–S260.', '10.2337/dc26-S011'),
'sodium': ('Spasovski, G., Vanholder, R., Allolio, B., Annane, D., Ball, S., Bichet, D., Decaux, G., Fenske, W., Hoorn, E. J., Ichai, C., Joannidis, M., Soupart, A., Zietse, R., Haller, M., van der Veer, S., Van Biesen, W., & Nagler, E. (2014). Clinical practice guideline on diagnosis and treatment of hyponatraemia. <em>European Journal of Endocrinology</em>, <em>170</em>(3), G1–G47.', '10.1530/EJE-13-1020')}


LINKS.update({k: (v[1], v[2]) for k,v in RES.items()})
REFS.update(EXTRA_REFS)

def decision_resources(case_index, stage_index):
    items = []
    for key, why in STAGE_LINKS[case_index][stage_index]:
        kind, url, title = RES[key]
        items.append(f'<li><span class="rr-resource-kind">{E(kind)}</span> <a href="{url}">{E(title)}</a><p>{E(why)}</p></li>')
    return '<details class="rr-resources"><summary>Resources for this decision</summary><ul>' + ''.join(items) + '</ul></details>'

def reference(key):
    text, destination = REFS[key]
    url = destination if destination.startswith("https://") else "https://doi.org/" + destination
    return f'<li>{text} <a href="{E(url, quote=True)}">Read primary source</a></li>'

def access_discussion(c):
    if not c.get('access_options'):
        return ''
    rows = ''.join(f'<tr><th scope="row">{E(option)}</th><td data-label="Clinical questions">{E(clinical)}</td><td data-label="Confirm before proceeding">{E(practical)}</td></tr>' for option,clinical,practical in c['access_options'])
    roles = ''.join(f'<li><strong>{E(role)}:</strong> {E(task)}</li>' for role,task in c['team_plan'])
    return '<section class="rr-box"><h2>The access case conference</h2><p>Compare pathways after stabilization. This is a discussion framework, not a validated scoring system or a promise of funding.</p><div class="rr-table-wrap"><table><caption>Clinical suitability and deliverability both matter</caption><thead><tr><th>Pathway</th><th>Clinical questions</th><th>What must be confirmed</th></tr></thead><tbody>'+rows+'</tbody></table></div><h3>Who owns each part?</h3><ul>'+roles+'</ul><p>Close the conference with a provisional recommendation, why it fits this patient, what remains uncertain, the confirmed next appointment, and the event or date that triggers the fallback.</p></section>'


def theme_block(rel):
    # Authoring this family must not prune unrelated shared assets or require
    # their full addition history. Resolve the shared bootstrap read-only.
    block = current_block(dry=True, rel=rel, write=False)
    for name, placeholder in [('theme.js', '/assets/theme.HASH.js'), ('theme-epaper.css', '/assets/theme-epaper.HASH.css')]:
        source = ROOT / 'assets' / name
        stem, extension = name.rsplit('.', 1)
        fingerprint = hashlib.sha256(source.read_bytes()).hexdigest()[:10]
        resolved = f'/assets/{stem}.{fingerprint}.{extension}'
        if not (ROOT / resolved.lstrip('/')).is_file():
            raise RuntimeError(f'Missing shared asset: {resolved}')
        block = block.replace(placeholder, resolved)
    return block


def asset(name):
    p = ROOT / 'assets' / name
    return '/assets/' + name + '?v=' + hashlib.sha256(p.read_bytes()).hexdigest()[:10]


def shell(rel, title, description, hero, main, landing=False, published=STAMP):
    url = SITE + ('/clinical-reasoning/' if landing else '/' + rel.removesuffix('.html'))
    schema = {'@context':'https://schema.org','@type':'CollectionPage' if landing else 'LearningResource','name':title,
              'description':description,'url':url,'inLanguage':'en','datePublished':published,'dateModified':DATE,
              'publisher':{'@type':'Organization','name':'Renal Care Matters','url':SITE,
                'logo':SITE+'/brand/care-loop-v2/master/rcm-horizontal-color.svg'}}
    if not landing:
        schema.update({'learningResourceType':'Clinical reasoning case','educationalUse':'Self-study and case discussion','isAccessibleForFree':True})
    body = f'''<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
{theme_block(rel)}
<title>{E(title)} · Renal Care Matters</title>
<meta name="description" content="{E(description, quote=True)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{'website' if landing else 'article'}">
<meta property="og:title" content="{E(title, quote=True)}">
<meta property="og:description" content="{E(description, quote=True)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/images/og/clinical-reasoning.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Renal Rounds: clinical reasoning, one decision at a time. Renal Care Matters.">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{E(title, quote=True)}"><meta name="twitter:description" content="{E(description, quote=True)}">
<meta name="twitter:image" content="{SITE}/images/og/clinical-reasoning.jpg">
<meta property="article:published_time" content="{published}">
<link rel="icon" type="image/svg+xml" href="/brand/care-loop-v2/favicon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;650;700;750;800&family=Manrope:wght@500;600;700&display=swap" media="print" onload="this.media='all'">
<link rel="stylesheet" href="{asset('clinical-reasoning.css')}">
<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>
</head><body class="rr-page {'rr-landing' if landing else 'rr-case'}">
<a class="skip" href="#main">Skip to content</a>
<header class="site-header"><a class="brand" href="/">EXPLORE</a><nav class="header-nav"><a href="/academy/">ACADEMY</a><a href="/guides/normal-kidney-physiology">PHYSIOLOGY</a><a href="/atlas/">ATLAS</a><a href="/guides/">GUIDES</a><a href="/drugs/">DRUGS</a><a href="/guides/calculators">CALCULATORS</a><a href="/about">ABOUT</a></nav></header>
<section class="w-hero rr-hero"><div class="in">{hero}</div></section>
<main class="rr-main" id="main" data-rc-main>{main}</main>
<footer class="rr-footer"><img src="/brand/care-loop-v2/master/rcm-horizontal-color.svg" width="170" height="32" alt="Renal Care Matters"><p>Educational cases for clinicians. These fictional patients do not represent individual medical advice.</p><p>© 2026 renalcarematters.com · <a href="/terms">Terms of use</a> · <a href="/review">Feedback</a></p></footer>
<div class="float-controls"><button class="float-btn" id="darkToggle" onclick="toggleDark()" aria-label="Change appearance"><span class="float-tooltip">Appearance</span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg></button></div>
<script src="{asset('clinical-reasoning.js')}" defer></script>
<script src="/assets/share-buttons.js" defer></script>
</body></html>'''
    if landing:
        body = body.replace('</head>', f'<style id="hx-title-css">{hero_title.css(rel)}</style>\n</head>')
    body = patch_text(body, script_tag())
    body, _ = share_slot(body)
    return refresh_dimg(ROOT / rel, version_identity_links(body))


def landing():
    hero = f'''<span class="hero-tag">Broaden · Clinical Reasoning</span><h1>Renal <em>Rounds</em></h1>
<p class="rr-dek hero-tagline">Work through the case. Make the decision. See the reasoning.</p>
<div class="rr-meta"><span>{len(CASES)} cases</span><span>4–6 decisions per case</span><span>Free · no account</span></div>'''
    topics = ''.join(f'<option>{E(t)}</option>' for t in sorted({c['topic'] for c in CASES}))
    cards = ''.join(f'''<article class="rr-card" data-topic="{E(c['topic'])}" data-roles="{E('|'.join(c['roles']))}"><span class="rr-kicker">{E(c['topic'])}</span><h3><a href="/clinical-reasoning/{c['slug']}">{E(c['title'])}</a></h3><p>{E(c['skill'])}</p><p class="rr-role">{' · '.join(c['roles'])}</p><a class="rr-link" href="/clinical-reasoning/{c['slug']}" aria-label="Open case: {E(c['title'])}">Open case</a></article>''' for c in CASES)
    main = f'''<section class="rr-intro"><p class="rr-kicker">Reason through uncertainty</p><h2>What would change your next decision?</h2><p>Real clinical work rarely arrives as a tidy diagnosis. A medicine helps one problem and complicates another. A familiar diagnosis no longer explains the results. A good plan fails because the patient cannot obtain it.</p><p>These detailed, fictional Philippine ward, dialysis-center, transplant and PD cases make that uncertainty visible. Commit to a next step, uncover new information, and compare your reasoning with the discussion.</p></section>
<section id="cases"><h2>Choose a case</h2><div class="rr-layout"><aside class="rr-filters rr-js-only" aria-label="Filter cases"><h3>Find your next case</h3><label for="rr-search">Search cases</label><input type="search" id="rr-search" placeholder="Try creatinine or sodium"><label for="rr-topic">Presenting problem</label><select id="rr-topic"><option value="">All problems</option>{topics}</select><label for="rr-role">Suggested audience</label><select id="rr-role"><option value="">All clinicians</option><option>GP / Internist</option><option>Trainee</option><option>Nephrologist</option></select><p class="rr-count" id="rr-count" role="status" aria-live="polite">{len(CASES)} cases</p><button class="rr-reset" id="rr-reset">Clear filters</button></aside><div><div class="rr-grid">{cards}</div><p id="rr-empty" hidden>No cases match these filters. Try another term or clear the filters.</p></div></div></section>
<section id="how"><p class="rr-kicker">Deliberate practice for nephrology rounds</p><h2>Pause. Decide. Reconsider.</h2><div class="rr-workflow"><div class="rr-box"><h3>Read the presentation</h3><p>Identify the immediate concern and the information you still need. Resist naming the diagnosis too early.</p></div><div class="rr-box"><h3>Choose your next step</h3><p>Check the reasoning behind each option. Reveal the next information when you are ready, or open all explanations for teaching.</p></div><div class="rr-box"><h3>Take it into practice</h3><p>Leave with one transferable principle, the conditions that would change the plan, and links to the relevant site resources.</p></div></div></section>
<section id="method" class="rr-method rr-readable"><h2>How these cases are built</h2><p>All patients, results, and follow-up events are fictional teaching scenarios. A described recovery illustrates the case; it is not an estimate of treatment benefit.</p><p>Each discussion separates <strong>guideline support</strong> from <strong>clinical judgment</strong>, includes alternative explanations and escalation triggers, and names its sources. Choices are educational prompts, not a validated decision rule or a competency examination.</p><p>Use <a href="/guides/">Guides</a> to explore a topic, <a href="/academy/">Academy</a> for structured role-based training, and <a href="/journal-club/">Journal Club</a> to appraise a study. Renal Rounds brings those resources into a patient-shaped decision.</p><p>Your selections stay in this page’s memory and clear on reload. There is no score, sign-in, or submission of your choices. Cases remain readable without JavaScript.</p><p>Published December 6, 2026. Source check: December 6, 2026. <a href="/review">Suggest a correction or a future case</a>.</p></section>'''
    return shell('clinical-reasoning/index.html','Renal Rounds: Clinical Reasoning','Unfolding Philippine nephrology rounds cases for clinicians. Practice decisions, compare reasoning, and connect evidence to the patient in front of you.',hero,main,True)


def case_page(c, i):
    hero = f'''<span class="hero-tag"><a href="/clinical-reasoning/">Clinical Reasoning</a> · Renal Rounds</span><h1>{E(c['title'])}</h1><p class="rr-dek hero-tagline">{E(c['skill'])}</p><div class="rr-meta"><span>{E(c['topic'])}</span><span>Fictional teaching case</span><span>{len(c['stages'])} decisions</span><span>Published December 6, 2026</span></div>'''
    steps = []
    for j, (heading, question, choices, best, reveal) in enumerate(c['stages']):
        options = ''.join(f'<label class="rr-option"><input type="radio" name="decision-{j}" value="{k}" data-explanation="{E(explanation,quote=True)}"><span>{E(text)}</span></label>' for k,(text,explanation) in enumerate(choices))
        explanations = ''.join(f'<li><strong>{E(text)}</strong> {E(explanation)}</li>' for text,explanation in choices)
        steps.append(f'''<details class="rr-step" data-best="{best}" {'open' if j == 0 else ''}><summary>Decision {j+1} · {E(heading)}</summary><div class="rr-step-body">{decision_resources(i,j)}<fieldset><legend>{E(question)}</legend>{options}</fieldset><button class="rr-check rr-js-only" type="button">Check my reasoning</button><p class="rr-feedback" role="status" aria-live="polite" hidden></p><div class="rr-answer"><h3>Why each option matters</h3><ol class="rr-explanations">{explanations}</ol><h3>{'New information' if j < len(c['stages']) - 1 else 'Follow-up in this fictional case'}</h3><p>{E(reveal)}</p></div></div></details>''')
    refs = ''.join(reference(key) for key in c['sources'])
    links = ''.join(f'<li><a href="{LINKS[key][0]}">{E(LINKS[key][1])}</a></li>' for key in c['links'])
    nxt = CASES[(i+1) % len(CASES)]
    main = f'''<div class="rr-tools"><button id="rr-read-all" class="rr-secondary rr-js-only">Read all explanations</button><button id="rr-restart" class="rr-secondary rr-js-only">Restart case</button><button id="rr-print" class="rr-secondary rr-js-only">Print teaching copy</button></div><p id="rr-reading-status" class="rr-count" role="status" aria-live="polite">Open each decision when you are ready. Choices are not saved.</p><div class="rr-case-layout"><article><section aria-labelledby="presentation"><div class="rr-box"><p class="rr-kicker">{E(c['context'])}</p><h2 id="presentation">Start with the patient</h2><p>{E(c['opening'])}</p></div></section>{''.join(steps)}<section class="rr-box" aria-labelledby="reasoning"><h2 id="reasoning">Put the reasoning together</h2><p>{E(c['reasoning'])}</p><h3>Guideline support</h3><p>{E(c['evidence'])} <a href="#sources">See source</a>.</p><h3>Where judgment enters</h3><p>{E(c['judgment'])}</p><h3>What would change the plan?</h3><p>{E(c['reconsider'])}</p></section>{access_discussion(c)}<section class="rr-box"><h2>The rounds handover</h2><p>{E(c['handover'])}</p></section><div class="rr-verdict"><span class="rr-kicker">Take into the next consultation</span><p>{E(c['pearl'])}</p></div><details class="ref-acc" id="sources"><summary>Sources and evidence limits</summary><p>Source check: December 6, 2026. Recommendations support the discussion; the scenario and outcomes are invented for teaching. This is not a validated clinical decision tool.</p><ol>{refs}</ol></details><div class="rr-pager"><a href="/clinical-reasoning/">All cases</a><a href="/clinical-reasoning/{nxt['slug']}">Next case: {E(nxt['title'])}</a></div></article><aside class="rr-aside"><p class="rr-kicker">For the discussion</p><h3>Before you reveal</h3><p>What do you know? What are you assuming? Which result could change your next action?</p><h3>Suggested audience</h3><p>{E(' · '.join(c['roles']))}</p><h3>Keep exploring</h3><ul>{links}</ul><p><a href="/journal-club/">Appraise the evidence in Journal Club</a></p><p class="rr-notice">Teaching cases support reflection. Real patients require examination, current local protocols, and an individualized plan.</p></aside></div>'''
    return shell(f"clinical-reasoning/{c['slug']}.html",c['title'],c['skill']+' A fictional Philippine nephrology rounds case with staged clinical decisions and linked site resources.',hero,main,published=c.get("published",STAMP))


def main():
    check = '--check' in sys.argv
    pages = {'clinical-reasoning/index.html':landing()}
    pages.update({f"clinical-reasoning/{c['slug']}.html":case_page(c,i) for i,c in enumerate(CASES)})
    changed = []
    for rel, text in pages.items():
        p = ROOT / rel
        if not p.exists() or p.read_text() != text:
            changed.append(rel)
            if not check:
                p.parent.mkdir(exist_ok=True)
                p.write_text(text)
    print(('Stale' if check else 'Wrote')+f': {len(changed)} of {len(pages)} pages')
    if check and changed:
        print('\n'.join(changed)); return 1
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
