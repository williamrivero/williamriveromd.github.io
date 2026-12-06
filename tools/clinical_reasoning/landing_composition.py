from tools.clinical_reasoning.evidence import QUESTION_TOTAL
"""RCM landing composition adapted to case settings, never geographic coverage."""
import html,json
import explainer_embed
from .content import CASES
from .visual_data import VISUALS
E=html.escape
CATEGORIES=[
 ('hd','Hemodialysis center','Reason through chair-side instability, missed treatment and access infection.',[1,4,6],6),
 ('ward','Ward consultations','Work through AKI, electrolytes, nutrition and cardiorenal uncertainty.',[0,2,3,5,10,11],11),
 ('transplant-pd','Transplant & PD','Interpret graft dysfunction and the changing course of PD peritonitis.',[7,8],7),
 ('transition','Transitional care','Turn counseling into a pathway with ownership, dates and a fallback.',[9],9),
]
# "How to use Renal Rounds" cartoon explainer (Dec 6 2026, Dr. Rivero): thumbnail card in the hero under the meta line,
# opening the shared video lightbox (explainer_embed.py). The hero is dark in every theme, so the card gets a dark-glass look here.
EXPLAINER=('<style id="rl-xpl-css">.rl-xpl{margin:18px 0 0}.rl-xpl .xpl{margin:0;--xpl-bg:#ffffff0a;--xpl-bd:#a7d8d335;--xpl-tx:#bed0dc;box-shadow:none}'
 '.rl-xpl .xpl-t,html[data-theme~="dark"] .rl-xpl .xpl-t{color:#aedfd1}</style><div class="rl-xpl">'
 + explainer_embed.embed("renal-rounds","renal-rounds-explainer") + '</div>')
CATEGORY_BY_SLUG={CASES[i]['slug']:key for key,_,_,indices,_ in CATEGORIES for i in indices}
def hero():
 key,label,desc,indices,featured=CATEGORIES[0];c=CASES[featured];v=VISUALS[featured]
 data=[dict(key=k,label=l,description=d,count=len(ns),slug=CASES[f]['slug'],title=CASES[f]['title'],facts=VISUALS[f]['facts']) for k,l,d,ns,f in CATEGORIES]
 return f'''<div class="rl-copy"><span class="rl-eyebrow">BROADEN · PHILIPPINE NEPHROLOGY PRACTICE</span><h1 style="font-size:var(--rr-title-size)!important;line-height:1.04!important"><span class="rl-title-word">Renal</span> <em class="rl-title-word">Rounds</em></h1>
<div class="rl-explorer" aria-label="Explore case settings"><div class="rl-reel"><span class="rl-eyebrow">ON ROUNDS</span><strong id="rl-category">{E(label)}</strong><span id="rl-description">{E(desc)}</span></div><div class="rl-controls rr-js-only"><button id="rl-prev" aria-label="Previous case setting">↑</button><button id="rl-next" aria-label="Next case setting">↓</button><button id="rl-pause" aria-pressed="false">Pause</button><span class="rl-progress" aria-hidden="true"><i></i></span></div></div>
<a id="rl-selected-link" class="rl-selected-link" href="/clinical-reasoning/{c['slug']}">Open the featured case →</a>
<p class="rl-intro">A patient. New information. Your next decision.<br>Practice the uncertainty of everyday nephrology rounds.</p><div class="rl-actions"><a class="rl-primary" href="#cases">Choose a case</a><a href="#how">How it works</a></div><p class="rl-free hero-meta">12 fictional cases · {QUESTION_TOTAL} questions · Free, no account</p>{EXPLAINER}</div>
<div class="rl-board" aria-label="Featured fictional case snapshot"><div class="rl-board-top"><span>THE ROUNDS BOARD</span><span id="rl-board-setting">{E(label)}</span></div><h2 id="rl-board-title">{E(c['title'])}</h2><div class="rl-facts">{''.join('<div><span>'+E(a)+'</span><strong>'+E(b)+'</strong></div>' for a,b in v['facts'])}</div><div class="rl-path" aria-label="Case learning sequence"><span>Read the update</span><b aria-hidden="true">→</b><span>1–2 questions</span><b aria-hidden="true">→</b><span>Reassess</span></div><p class="rl-board-note">Fictional observations for discussion. Open the case for the full clinical context, images, algorithm and sources.</p></div><p class="rl-announcement" aria-live="polite" id="rl-status"></p><script id="rl-data" type="application/json">{json.dumps(data,ensure_ascii=False)}</script>'''

def counts_and_roles():
 tiles=''.join(f'<a class="rl-tile {"rl-highlight" if j==0 else ""}" href="#cases" data-category="{key}" aria-label="Explore {len(indices)} {E(label)} cases"><strong class="rl-number" aria-hidden="true" data-total="{len(indices)}">{len(indices)}</strong><span>{E(label)}</span><small>Explore cases →</small></a>' for j,(key,label,_,indices,_) in enumerate(CATEGORIES))
 roles=[('nephrologist','Nephrologists',[(6,'The catheter infection is controlled. What comes next?',['Compare suitability, expected usability and patient preference.','Confirm funding, a bridge, a coordinator and a fallback.']),(7,'The graft creatinine rises after a medicine change.',['Verify exposure and trough timing.','Use tissue and infection context to guide the transplant discussion.']),(8,'The effluent is still cloudy on day five.',['Interpret symptoms, organism and the cell-count trajectory.','Reassess the treatment and catheter plan with the PD team.'])]),
 ('trainee','Trainees',[(0,'The creatinine rose after losartan.',['Form a working problem before assigning causation.','Revisit the diagnosis and the medicine plan as new data arrive.']),(3,'The sodium is correcting faster than expected.',['Track timed results, potassium and urine output together.','Name the trigger that changes monitoring and treatment.']),(11,'Breathing improves while creatinine rises.',['Reassess congestion and perfusion together.','Explain which change would make yesterday’s plan unsafe.'])]),
 ('generalist','GPs & internists',[(9,'“Counseled for dialysis” has not become a plan.',['Identify a preferred, suitable pathway and an accepting team.','Assign dates, result review and a contingency.']),(10,'An edematous patient has barely been eating.',['Look beyond scale weight and albumin.','Reconcile restrictions with supervised nutrition and refeeding assessment.']),(5,'Pneumonia and congestion change the dialysis discussion.',['Separate planning from an uncontrolled present complication.','Document the treatment indication and reassessment plan.'])])]
 tabs=''.join(f'<button role="tab" id="rl-role-{k}" aria-controls="rl-panel-{k}" aria-selected="{str(j==0).lower()}" data-role="{k}">{E(label)}</button>' for j,(k,label,_) in enumerate(roles))
 panels=[]
 for k,label,items in roles:
  cards=''.join(f'<article><p class="rr-kicker">{E(CASES[i]["topic"])}</p><h3>{E(title)}</h3><ol>'+''.join('<li>'+E(x)+'</li>' for x in steps)+f'</ol><a href="/clinical-reasoning/{CASES[i]["slug"]}">Open the case →</a></article>' for i,title,steps in items)
  panels.append(f'<div class="rl-role-panel" id="rl-panel-{k}" role="tabpanel" aria-labelledby="rl-role-{k}">{cards}</div>')
 return f'''<section class="rl-count-section" aria-labelledby="rl-library"><div class="rl-count-heading"><h2 id="rl-library">Start where you see the patient.</h2><p>12 cases across four settings</p></div><div class="rl-counts">{tiles}</div><p class="rl-count-note">Counts describe this library, checked December 6, 2026. Each case is counted once by its primary setting; cases can involve several specialties and care transitions.</p></section>
<section class="rl-roles" aria-labelledby="rl-roles-heading"><p class="rr-kicker">BUILT AROUND YOUR NEXT DECISION</p><h2 id="rl-roles-heading">Bring the discussion to your rounds.</h2><p>Start with a familiar problem, then use the case’s linked tools and evidence to test your reasoning.</p><div class="rl-role-tabs" role="tablist" aria-label="Choose your clinical role">{tabs}</div>{''.join(panels)}</section>'''
