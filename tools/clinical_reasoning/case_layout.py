"""Development-led case presentation with shared study-tool anchors."""
import html,re,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
from .content import CASES
from .primers import PRIMERS
from .resources import RES
from .visual_data import VISUALS
from .study_tools import glossary
from .evidence import EVIDENCE, update_for, visual
E=html.escape

def question(heading,prompt,options,best,number,key,resources='',opened=False,review=''):
    choices=''.join(f'<label class="rr-option"><input type="radio" name="{key}" value="{k}" data-explanation="{E(expl,quote=True)}"><span>{E(text)}</span></label>' for k,(text,expl) in enumerate(options))
    explanations=''.join(f'<li><strong>{E(text)}</strong> {E(expl)}</li>' for text,expl in options)
    return f'<details class="rr-step" data-best="{best}" id="question-{number}" {"open" if opened else ""}><summary>Question {number} · {E(heading)}</summary><div class="rr-step-body">{resources}<fieldset><legend>{E(prompt)}</legend>{choices}</fieldset><button class="rr-check rr-js-only" type="button">Check my reasoning</button><p class="rr-feedback" role="status" aria-live="polite" hidden></p><details class="rr-answer"><summary>Interpretation and explanation</summary><h3>Why each option matters</h3><ol class="rr-explanations">{explanations}</ol>{review}</details></div></details>'

def figures(c,i):
    slug=c['slug'];v=VISUALS[i];prefix='/images/clinical-reasoning/'+slug
    markup = f'''<section class="section rr-box rr-visuals" id="figures"><h2>Case images and decision algorithm</h2>
<p>Review aids for this fictional teaching course. The images summarize the case, and the algorithm is an educational synthesis of the discussion and cited sources; it is not a validated patient-specific decision rule.</p>
<figure id="case-image"><picture><source media="(max-width:640px)" srcset="{prefix}-phone.png"><img src="{prefix}-case.png" width="1200" height="1500" loading="lazy" alt="{E(v['title'])}. Case-data teaching image."></picture><figcaption><p class="fig-desc">{E(v['caption'])}</p><dl class="fig-abbrevs"><dt>AKI</dt><dd>Acute kidney injury.</dd><dt>CKD</dt><dd>Chronic kidney disease.</dd><dt>HD</dt><dd>Hemodialysis.</dd><dt>PD</dt><dd>Peritoneal dialysis.</dd><dt>APD</dt><dd>Automated peritoneal dialysis.</dd><dt>ECG</dt><dd>Electrocardiogram.</dd><dt>eGFR</dt><dd>Estimated glomerular filtration rate.</dd><dt>BP</dt><dd>Blood pressure.</dd><dt>TB</dt><dd>Tuberculosis.</dd><dt>QRS</dt><dd>Ventricular depolarization complex on an ECG.</dd></dl></figcaption></figure>
<p class="rr-downloads"><a href="{prefix}-case.png" download>Download case image (PNG)</a><a href="{prefix}-phone.png" download>Phone image (PNG)</a></p>
<figure id="algorithm"><img src="{prefix}-algorithm.svg" width="900" height="1800" loading="lazy" alt="Case decision algorithm: assess immediate danger, evaluate the working problem, and reassess the next plan."><figcaption><p class="fig-desc">{E(v['condition'])} If yes: {E(v['urgent'])} If no: {E(v['assess'])} Then: {E(v['integrate'])} {E(v['decide'])} If yes: {E(v['proceed'])} If no: {E(v['revise'])} Read the complete case and its primary sources before applying a principle to a real patient.</p></figcaption></figure>
<p class="rr-downloads"><a href="{prefix}-algorithm.svg" download>Download algorithm (SVG)</a><a href="{prefix}-algorithm.png" download>Download algorithm (PNG)</a></p>
<p class="rr-figure-source">Source: the fictional scenario and discussion on this page. Clinical principles: <a href="#sources">the case’s primary references</a>. Numeric observations are teaching values, not research outcomes. © 2026 renalcarematters.com.</p></section>'''
    for suffix in ['case.png','phone.png','algorithm.svg','algorithm.png']:
        url=prefix+'-'+suffix
        digest=hashlib.sha256((ROOT/url.lstrip('/')).read_bytes()).hexdigest()[:10]
        markup=markup.replace(url,url+'?v='+digest)
    return markup

def anatomy_review():
    url='/images/clinical-reasoning/evidence/catheter-anatomy.svg'
    url+='?v='+hashlib.sha256((ROOT/url.lstrip('/')).read_bytes()).hexdigest()[:10]
    return f'<figure><img src="{url}" alt="Anterior anatomical illustration: right chest exit, cuff buried in the superficial tunnel anterior to the clavicle, one low right internal jugular entry curve, then right brachiocephalic vein, superior vena cava and right atrial tip."><figcaption>AI-generated anatomical teaching illustration, reviewed for the depicted catheter route. The cutaway exposes structures normally beneath the skin; it is not an insertion guide or confirmation of this patient’s tip position. A dry exit site does not exclude tunnel or bloodstream infection. <a href="{url}" target="_blank" rel="noopener">Open anatomy at full size</a>.</figcaption></figure>'

def published_label(c):
    import datetime
    d=datetime.date.fromisoformat((c.get('published') or '2026-12-06')[:10])
    return d.strftime('%B ')+str(d.day)+d.strftime(', %Y')

def render(c,i,shell,reference,decision_resources,access_discussion):
    primer,primer_options,primer_best=PRIMERS[i]
    groups=[];number=1
    for j,(heading,prompt,options,best,reveal) in enumerate(c['stages']):
        initial=j==0
        update=update_for(c,i,j)
        ev=EVIDENCE.get((i,j))
        label='Initial presentation' if initial else 'Clinical development'
        title='The patient on rounds' if initial else heading
        q=[]
        if ev:
            q.append(question('Interpret the evidence',ev['prompt'],ev['options'],ev['best'],number,'evidence-'+str(j),opened=True,review=anatomy_review() if i==6 and j==0 else ''));number+=1
        elif initial:
            q.append(question('Interpret the presentation',primer,primer_options,primer_best,number,'primer',opened=True));number+=1
        q.append(question(heading,ev.get('decision_prompt',prompt) if ev else prompt,options,best,number,'decision-'+str(j),decision_resources(i,j),opened=initial));number+=1
        groups.append(f'<section class="section rr-development" id="development-{j+1}" data-question-count="{len(q)}"><span class="rr-kicker">{label} · {j+1}</span><h2>{E(title)}</h2><p class="rr-case-update">{E(update)}</p>'+visual(i,j)+''.join(q)+'</section>')
    citations=' '.join(f'<a class="rr-cite" href="#ref-{n+1}">[{n+1}]</a>' for n in range(len(c['sources'])))
    refs=''.join(reference(key).replace('<li>',f'<li id="ref-{n+1}">',1) for n,key in enumerate(c['sources']))
    resource_links=''.join(f'<li><a href="{RES[k][1]}">{E(RES[k][2])}</a></li>' for k in c['links'])
    abstract=f'<p><strong>Working problem:</strong> {E(c["skill"])}</p><p><strong>Reasoning:</strong> {E(c["reasoning"])}</p><p><strong>Reassess if:</strong> {E(c["reconsider"])}</p>'
    hero=f'''<span class="hero-tag"><a href="/clinical-reasoning/">Renal Rounds</a></span><h1>{E(c['title'])}</h1><p class="rr-dek hero-tagline">{E(c['skill'])}</p><div class="rr-meta hero-meta"><span>Fictional teaching case</span><span>{len(c['stages'])} developments · {number-1} questions</span><span>Published {published_label(c)}</span></div><details class="hero-abstract rr-summary"><summary>Clinical summary · includes case discussion</summary>{abstract}</details><template class="clinical-abstract">{abstract}</template>'''
    links=[(f'development-{j+1}',f'Development {j+1}') for j in range(len(c['stages']))]+[('outcome','Follow-up'),('case-review','Discussion'),('figures','Images & algorithm'),('handover','Handover'),('sources','References'),('glossary','Glossary')]
    toc='<nav class="dd-toc rr-toc" aria-label="On this case">'+''.join(f'<a href="#{k}">{E(label)}</a>' for k,label in links)+'</nav>'
    gtext=' '.join([c['title'],c['opening'],str(c['stages']),c['reasoning'],c['evidence'],c['judgment'],c['reconsider'],c['handover']])
    gl=glossary(gtext)
    nxt=CASES[(i+1)%len(CASES)]
    main=f'''<div class="rr-tools"><button id="rr-read-all" class="rr-secondary rr-js-only">Read all explanations</button><button id="rr-restart" class="rr-secondary rr-js-only">Restart case</button><button id="rr-print" class="rr-secondary rr-js-only">Print teaching copy</button></div>
<p id="rr-reading-status" class="rr-count" role="status" aria-live="polite">Inspect the evidence, answer one or two questions, then reveal the interpretation. Text alternatives provide the observations without the interpretation. Case updates follow the described teaching course, rather than simulating a different patient response for each choice.</p>{toc}
<div class="rr-case-layout"><article>{''.join(groups)}
<section class="section rr-box" id="outcome"><h2>Follow-up in this teaching course</h2><p>{E(c['stages'][-1][4])}</p></section>
<section class="section rr-box" id="case-review"><h2>Put the reasoning together</h2><p>{E(c['reasoning'])}</p><h3>Guideline support</h3><p>{E(c['evidence'])} {citations}</p><h3>Where judgment enters</h3><p>{E(c['judgment'])}</p><h3>What would change the plan?</h3><p>{E(c['reconsider'])}</p></section>
{figures(c,i)}{access_discussion(c)}<section class="section rr-box" id="handover"><h2>The rounds handover</h2><p>{E(c['handover'])}</p></section>
<div class="rr-verdict"><span class="rr-kicker">Take into the next consultation</span><p>{E(c['pearl'])}</p></div>
<section class="ref-section" id="sources"><details class="ref-acc"><summary>References and evidence limits</summary><p>Sources checked {published_label(c)}. Patients, observations and outcomes are fictional. Algorithms are teaching syntheses rather than validated clinical prediction or prescribing tools. Apply current protocols and individualized specialist assessment.</p><ol>{refs}</ol></details></section>{gl}
<div class="rr-pager"><a href="/clinical-reasoning/">All cases</a><a href="/clinical-reasoning/{nxt['slug']}">Next case: {E(nxt['title'])}</a></div></article>
<aside class="rr-aside"><p class="rr-kicker">On rounds</p><h3>Setting</h3><p>{E(c['context'])}</p><h3>Before each question group</h3><p>Inspect the available record, tracing or image before naming the finding. Commit to an interpretation, then compare it with the explanation. A visual is included only when it adds an interpretation task.</p><h3>Keep exploring</h3><ul>{resource_links}</ul><p>Answers clear on reload. Your notes, bookmarks and reading position use this device’s storage; do not enter real patient identifiers.</p><p class="rr-notice">Fictional teaching material for clinicians. Use actual findings, local protocols and the responsible team for real care.</p></aside></div>'''
    return shell(f"clinical-reasoning/{c['slug']}.html",c['title'],c['skill']+' A development-led Philippine nephrology teaching case with images, an algorithm and linked resources.',hero,main,published=c.get('published'))
