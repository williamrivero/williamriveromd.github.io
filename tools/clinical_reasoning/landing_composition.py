from tools.clinical_reasoning.evidence import QUESTION_TOTAL
"""RCM landing composition adapted to case settings, never geographic coverage."""
import html,json
import explainer_embed
from .content import CASES
from .visual_data import VISUALS
from .clue_deck import render as clue_deck
E=html.escape
CATEGORIES=[
 ('hd','Hemodialysis center','Reason through chair-side instability, water and circuit safety, access infection, dosing and wasting.',[1,4,6,13,15,16,19],6),
 ('ward','Ward consultations','Work through AKI, electrolytes, drug interactions, nutrition and cardiorenal uncertainty.',[0,2,3,5,10,11,20],11),
 ('transplant-pd','Transplant & PD','Interpret graft dysfunction, PD infections, ultrafiltration and weight gain on PD.',[7,8,14,17,18],7),
 ('transition','Clinic & transitions','Plan nutrition, pathways and ownership before kidney failure.',[9,12],9),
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
<p class="rl-intro">A patient. New information. Your next decision.<br>Practice the uncertainty of everyday nephrology rounds.</p><div class="rl-actions"><a class="rl-primary" href="#cases">Choose a case</a><a href="#how">How it works</a></div><p class="rl-free hero-meta">{len(CASES)} fictional cases · {QUESTION_TOTAL} questions · Free, no account</p>{EXPLAINER}</div>
{clue_deck(label)}<p class="rl-announcement" aria-live="polite" id="rl-status"></p><script id="rl-data" type="application/json">{json.dumps(data,ensure_ascii=False)}</script>'''

def counts_and_roles():
 from .roles import ROLES
 tiles=''.join(f'<a class="rl-tile {"rl-highlight" if j==0 else ""}" href="#cases" data-category="{key}" aria-label="Explore {len(indices)} {E(label)} cases"><strong class="rl-number" aria-hidden="true" data-total="{len(indices)}">{len(indices)}</strong><span>{E(label)}</span><small>Explore cases →</small></a>' for j,(key,label,_,indices,_) in enumerate(CATEGORIES))
 # Cases by role (Dec 10 2026, Dr. Rivero): every case appears under each role it is tagged for.
 tabs=''.join(f'<button role="tab" id="rl-role-{k}" aria-controls="rl-panel-{k}" aria-selected="{str(j==0).lower()}" data-role="{k}">{E(label)} <span class="rl-role-n">{sum(k in c["roles"] for c in CASES)}</span></button>' for j,(k,label,_) in enumerate(ROLES))
 panels=[]
 for k,label,desc in ROLES:
  mine=[c for c in CASES if k in c['roles']]
  cards=''.join(f'<article><p class="rr-kicker">{E(c["topic"])}{" · <span class=rl-new-tag>New</span>" if (c.get("published") or "")[:10]>="2026-12-10" else ""}</p><h3>{E(c["title"])}</h3><p class="rl-role-skill">{E(c["skill"])}</p><a href="/clinical-reasoning/{c["slug"]}">Open the case →</a></article>' for c in mine)
  panels.append(f'<div class="rl-role-panel-wrap" id="rl-panel-{k}" role="tabpanel" aria-labelledby="rl-role-{k}"><p class="rl-role-desc"><strong>{E(label)}:</strong> {E(desc)} {len(mine)} {"case" if len(mine)==1 else "cases"}. <a href="?for={k}#cases">Show only these in the case list</a></p><div class="rl-role-panel">{cards}</div></div>')
 return f'''<section class="rl-count-section" aria-labelledby="rl-library"><div class="rl-count-heading"><h2 id="rl-library">Start where you see the patient.</h2><p>{len(CASES)} cases across four settings</p></div><div class="rl-counts">{tiles}</div><p class="rl-count-note">Counts describe this library, checked December 10, 2026. Each case is counted once by its primary setting; cases can involve several specialties and care transitions.</p></section>
<section class="rl-roles" id="roles" aria-labelledby="rl-roles-heading"><p class="rr-kicker">CASES BY ROLE</p><h2 id="rl-roles-heading">Bring the discussion to your team.</h2><p>Kidney care is a team decision. Choose your role to see every case that exercises a decision you own or share. A case can appear under several roles.</p><div class="rl-role-tabs" role="tablist" aria-label="Choose your role">{tabs}</div>{''.join(panels)}</section>'''
