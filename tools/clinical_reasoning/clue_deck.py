"""Clue-by-clue case deck for the Renal Rounds hero (Dec 7 2026, Dr. Rivero: the stacking clue-card idea "was meant for
https://renalcarematters.com/clinical-reasoning/", and it should be different from the Journal Club version).

The hero's right panel deals one fictional Renal Rounds case a card at a time: a face-down deck sits at the right, each
new clue flips over into view, and a numbered rail above it fills in as the case develops. On the second card the reader
commits to an answer (the case's own "Interpret the presentation" question) before the deck will turn; on later cards
"Your call" asks the case's next question to think through before turning, and the following card shows the team's
call. The last card reopens the working diagnosis and ends with the case pearl. All wording comes from
tools/clinical_reasoning/content.py and primers.py (case 2, "Diabetes, a foot infection, and rapidly worsening kidney
function"); the clue lines below are its own facts, shortened.

Motion: CSS transitions on transform and opacity only. The deck deals itself every 8 s (it waits at the commit card for
an answer), holds while the pointer is over the panel or it has keyboard focus, and stops with the panel's Pause button,
Back or the rail, an off-screen hero, a hidden tab and "Pause hero effects". Reduced motion, Dim/E-paper, data-motion=off
and data saver deal nothing on their own and turn cards without the flip. Turn / Back buttons, the rail and the arrow keys
work in every mode. Print and no-JavaScript show every card as a list.

landing_composition.py calls render(); the CSS lives in assets/renal-rounds-landing.css (RR-DECK section).
"""
import html
import re

from .content import CASES
from .primers import PRIMERS

CASE = 2


def _sentences(text, picks):
    parts = re.split(r'(?<=[.!?])\s+', text.strip())
    return ' '.join(parts[i] for i in picks)


def cards():
    c = CASES[CASE]
    st = c['stages']
    best = lambda j: st[j][2][st[j][3]][0]
    primer_q, primer_opts, primer_best = PRIMERS[CASE]
    return [
        dict(time='Admission', label='The referral', head='Fever, a foot ulcer and a rising creatinine',
             facts=[('Patient', '61-year-old man; type 2 diabetes for 15 years, with retinopathy'),
                    ('Admitted with', 'A draining foot ulcer and fever'),
                    ('Creatinine', '1.4 mg/dL three months ago → 2.2 on admission → 3.1 on day 3'),
                    ('So far', 'Fluids, antibiotics and one contrast-enhanced foot study')],
             note='The ward list reads “diabetic nephropathy plus contrast AKI.”',
             call='Is that list the whole story? Turn the card for the urine and the ultrasound.'),
        dict(time='Day 3', label='Urine and ultrasound', head='A nephritic sediment',
             facts=[('Protein-to-creatinine', '3.8 g/g'),
                    ('Microscopy', 'Dysmorphic red cells and red cell casts'),
                    ('Ultrasound', 'Normal-sized kidneys, no obstruction')],
             call=primer_q, options=primer_opts, best=primer_best),
        dict(time='Cultures back', label='Cultures and complement', head='Staphylococcus aureus, and a low C3',
             text=_sentences(st[0][4], [0, 1, 3, 4]), reading=_sentences(st[0][4], [5]),
             call=st[1][1]),
        dict(time='48 hours later', label='The course', head='Infection controlled, kidneys worse',
             team=best(1),
             text=_sentences(st[1][4], [0]) + ' Antinuclear antibody, anti-GBM and ANCA tests are sent; the results will not be available today.',
             call=st[2][1]),
        dict(time='Before transfer', label='The tempo changes', head='New hypoxemia and blood-streaked sputum',
             team=best(2), text='Before transfer he develops new hypoxemia and blood-streaked sputum.',
             call='What now?'),
        dict(time='Discussion', label='Reopen the diagnosis', head='Escalate, and think again',
             team=best(3), text=_sentences(st[3][4], [2]), pearl=c['pearl']),
    ]


JS = r"""<script id="rrd-js">(function(){var r=document.querySelector('.rrd');if(!r)return;
var hero=r.closest('.rr-hero')||r,st=r.querySelector('.rrd-stage'),cards=[].slice.call(r.querySelectorAll('.rrd-card')),N=cards.length,
rail=[].slice.call(r.querySelectorAll('.rrd-rail button')),turn=r.querySelector('.rrd-turn'),back=r.querySelector('.rrd-back'),pb=r.querySelector('.rrd-pause'),
pl=pb.querySelector('.rrd-lbl'),hint=r.querySelector('.rrd-hint'),left=r.querySelector('.rrd-left'),live=r.querySelector('.rrd-status'),
de=document.documentElement,rm=matchMedia('(prefers-reduced-motion: reduce)'),cur=0,seen=0,answered=false,timer=0,hold=false,kf=false,vis=true,paused=false,wasStill=null,selected=false,masterRunning=false;
r.classList.add('rrd-js');
function fx(){return !!hero.querySelector('.rcm-fx-toggle[aria-pressed="true"]')}
function low(){return rm.matches||de.dataset.shade==='dim'||de.dataset.shade==='epaper'||de.dataset.motion==='off'||!!(navigator.connection&&navigator.connection.saveData)}
function still(){return low()||fx()}
function gate(i){return cards[i].hasAttribute('data-gate')&&!answered}
function on(){return selected&&masterRunning&&!still()&&!paused&&!hold&&!kf&&vis&&!document.hidden}
function render(){cards.forEach(function(c,i){c.setAttribute('data-s',i<cur?'past':i===cur?'on':'next');if(i===cur)c.removeAttribute('aria-hidden');else c.setAttribute('aria-hidden','true');
  c.querySelectorAll('button').forEach(function(b){b.tabIndex=i===cur?0:-1})});
 rail.forEach(function(b,i){b.classList.toggle('is-on',i===cur);b.classList.toggle('is-seen',i<=seen);b.disabled=i>seen;if(i===cur)b.setAttribute('aria-current','step');else b.removeAttribute('aria-current')});
 var g=gate(cur);turn.setAttribute('aria-disabled',String(g));turn.querySelector('.rrd-tl').textContent=cur===N-1?'Start again':(g?'Make your call first':'Turn the next card');
 back.disabled=cur===0;hint.hidden=!g;var n=N-1-cur;left.textContent=n?n+(n===1?' clue left':' clues left'):'Case closed';r.classList.toggle('is-end',cur===N-1)}
function say(){var c=cards[cur];live.textContent=c.getAttribute('aria-label')+': '+c.querySelector('h3').textContent}
function schedule(){clearTimeout(timer);timer=0;if(on()&&!gate(cur))timer=setTimeout(auto,cur===N-1?14000:8000)}
function ensure(){if(!on()){clearTimeout(timer);timer=0}else if(!timer)schedule()}
function reset(){answered=false;seen=0;cards.forEach(function(c){c.classList.remove('is-answered');c.querySelectorAll('.rrd-opt').forEach(function(o){o.setAttribute('aria-pressed','false');o.classList.remove('is-best','is-picked')});
 var f=c.querySelector('.rrd-fb');if(f){f.hidden=true;f.textContent=''}})}
function go(n,manual){clearTimeout(timer);timer=0;if(n>=N){reset();n=0}cur=Math.max(0,n);seen=Math.max(seen,cur);render();if(manual)say();schedule()}
function auto(){timer=0;go(cur+1,false)}
turn.addEventListener('click',function(){if(gate(cur)){var o=cards[cur].querySelector('.rrd-opt');if(o)o.focus();return}go(cur+1,true)});
back.addEventListener('click',function(){paused=true;sp();go(cur-1,true)});
rail.forEach(function(b,i){b.addEventListener('click',function(){paused=true;sp();go(i,true)})});
cards.forEach(function(c){c.querySelectorAll('.rrd-opt').forEach(function(o){o.addEventListener('click',function(){
 c.querySelectorAll('.rrd-opt').forEach(function(x){x.setAttribute('aria-pressed',String(x===o));x.classList.toggle('is-picked',x===o);x.classList.toggle('is-best',x.hasAttribute('data-best'))});
 var f=c.querySelector('.rrd-fb');f.textContent=(o.hasAttribute('data-best')?'The case’s reading: ':'Not quite: ')+o.getAttribute('data-fb');f.hidden=false;
 answered=true;c.classList.add('is-answered');render();schedule()})})});
st.addEventListener('keydown',function(e){if(e.target.closest('.rrd-opt'))return;if(e.key==='ArrowRight'){e.preventDefault();turn.click()}else if(e.key==='ArrowLeft'&&cur>0){e.preventDefault();back.click()}});
function sp(){r.classList.toggle('is-paused',paused);pb.setAttribute('aria-pressed',String(paused));pl.textContent=paused?'Play':'Pause'}
pb.addEventListener('click',function(){document.dispatchEvent(new Event('rl-toggle'))});
document.addEventListener('rl-setting',function(e){selected=e.detail==='ward';ensure()});
document.addEventListener('rl-motion',function(e){paused=e.detail.paused;masterRunning=e.detail.running;sp();ensure()});
r.addEventListener('pointerenter',function(e){if(e.pointerType==='mouse'){hold=true;ensure()}});
r.addEventListener('pointerleave',function(e){if(e.pointerType==='mouse'){hold=false;schedule()}});
r.addEventListener('focusin',function(){kf=true;ensure()});
r.addEventListener('focusout',function(){setTimeout(function(){kf=r.contains(document.activeElement);ensure()},0)});
function sync(){var s=still();if(s!==wasStill){r.classList.toggle('is-still',s);wasStill=s}ensure()}
if('IntersectionObserver' in window)new IntersectionObserver(function(en){vis=en[0].isIntersecting;ensure()},{threshold:.05}).observe(st);
new MutationObserver(sync).observe(hero,{subtree:true,attributes:true,attributeFilter:['aria-pressed']});
new MutationObserver(sync).observe(de,{attributes:true,attributeFilter:['data-shade','data-motion']});
if(rm.addEventListener)rm.addEventListener('change',sync);document.addEventListener('visibilitychange',ensure);
render();sync();})();</script>"""


def render(setting_label):
    E = lambda v: html.escape(str(v), quote=True)
    c = CASES[CASE]
    deck = cards()
    n = len(deck)
    out = []
    for i, d in enumerate(deck):
        num = f'Clue {i + 1}' if i < n - 1 else 'Close'
        body = []
        if d.get('team'):
            body.append(f'<p class="rrd-team"><b>The team’s call</b>{E(d["team"])}</p>')
        if d.get('facts'):
            body.append('<dl class="rrd-facts">' + ''.join(f'<div><dt>{E(a)}</dt><dd>{E(b)}</dd></div>' for a, b in d['facts']) + '</dl>')
        if d.get('text'):
            body.append(f'<p class="rrd-text">{E(d["text"])}</p>')
        if d.get('note'):
            body.append(f'<p class="rrd-note">{E(d["note"])}</p>')
        if d.get('reading'):
            body.append(f'<p class="rrd-reading">{E(d["reading"])}</p>')
        if d.get('options'):
            opts = ''.join(
                f'<li><button type="button" class="rrd-opt" aria-pressed="false" data-fb="{E(fb)}"{" data-best" if k == d["best"] else ""}>{E(t)}</button></li>'
                for k, (t, fb) in enumerate(d['options']))
            body.append('<span class="rrd-gap"></span>')
            body.append(f'<div class="rrd-call rrd-commit"><b>Your call</b><p>{E(d["call"])}</p><ul class="rrd-opts">{opts}</ul>'
                        '<p class="rrd-fb" role="status" hidden></p></div>')
        elif d.get('call'):
            body.append('<span class="rrd-gap"></span>')
            body.append(f'<div class="rrd-call"><b>Your call</b><p>{E(d["call"])}</p></div>')
        if d.get('pearl'):
            body.append(f'<p class="rrd-pearl">{E(d["pearl"])}</p><a class="rrd-open" href="/clinical-reasoning/{c["slug"]}">Open the full case →</a>')
        gate = ' data-gate' if d.get('options') else ''
        out.append(
            f'<article class="rrd-card" data-s="{"on" if i == 0 else "next"}"{gate} aria-label="{E(f"Clue {i + 1} of {n - 1}, {d['time']}" if i < n - 1 else "Case close")}"'
            f'{"" if i == 0 else " aria-hidden=\"true\""}><div class="rrd-face">'
            f'<div class="rrd-head"><span class="rrd-num">{E(num)}</span><span class="rrd-time">{E(d["time"])}</span></div>'
            f'<h3>{E(d["head"])}</h3>{"".join(body)}</div></article>')
    rail = ''.join(f'<li><button type="button"{" disabled" if i else ""} title="{E(d['label'])}" aria-label="{E((f"Clue {i + 1}" if i < n - 1 else "Close") + ": " + d["label"])}">'
                   f'<span>{i + 1 if i < n - 1 else "✓"}</span><i>{E(d["label"])}</i></button></li>' for i, d in enumerate(deck))
    return (
        f'<div class="rl-board rrd" role="region" aria-label="A fictional case, clue by clue" aria-roledescription="carousel">'
        f'<div class="rl-board-top"><span>THE ROUNDS BOARD · CLUE BY CLUE</span><span>WARD CONSULTATIONS</span></div>'
        f'<h2 class="rrd-title">{E(c["title"])}</h2>'
        f'<ol class="rrd-rail" aria-label="Case so far">{rail}</ol>'
        f'<div class="rrd-stage" tabindex="-1"><div class="rrd-deck" aria-hidden="true"><span></span><span></span></div>{"".join(out)}</div>'
        '<div class="rrd-foot">'
        '<button type="button" class="rrd-btn rrd-back" disabled aria-label="Previous clue"><svg viewBox="0 0 12 12" aria-hidden="true"><path d="M8.5 1.5 3 6l5.5 4.5z"/></svg></button>'
        '<button type="button" class="rrd-btn rrd-turn" aria-disabled="false"><span class="rrd-tl">Turn the next card</span><svg viewBox="0 0 12 12" aria-hidden="true"><path d="M3.5 1.5 9 6l-5.5 4.5z"/></svg></button>'
        '<button type="button" class="rrd-btn rrd-pause" aria-pressed="false"><svg class="rrd-i-pause" viewBox="0 0 12 12" aria-hidden="true"><rect x="2" y="1.5" width="3" height="9" rx="1"/><rect x="7" y="1.5" width="3" height="9" rx="1"/></svg>'
        '<svg class="rrd-i-play" viewBox="0 0 12 12" aria-hidden="true"><path d="M3 1.5v9l7.5-4.5z"/></svg><span class="rrd-lbl">Pause</span></button></div>'
        f'<p class="rrd-sub"><span class="rrd-hint" hidden>Choose an answer on the card to turn the next one.</span> <span class="rrd-left">{n - 1} clues left</span></p>'
        '<p class="rl-board-note">Fictional observations for discussion. Open the case for the full clinical context, images, algorithm and sources.</p>'
        '<span class="rrd-status rrd-vh" role="status"></span>'
        + JS + '</div>')
