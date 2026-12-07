"""Stacking clue cards for the Journal Club hero (Dec 7 2026, Dr. Rivero: "Add stacking cards to
https://renalcarematters.com/journal-club/ for development and chronological clue reveal. Apply to the right panel of the
hero.").

The right panel tells the library's one case report, the pig-kidney bridge (pig-kidney-xenotransplant-bridge.html), as it
happened: each dated clue lands on top of the earlier ones, which stay as a pile behind it with their dates showing, until
the takeaway and our verdict close the case; then the case starts again. Every fact is taken from that appraisal's
Bottom line and Timeline sections: edit CLUES here if the appraisal changes.

Motion: CSS transitions on transform and opacity only, stepped by a timer. It holds while the mouse is over the stack or
the stack has keyboard focus, and stops with the panel's Pause button, an off-screen hero, a hidden tab and the hero's
"Pause hero effects" button. Reduced motion, Dim/E-paper (low motion), data-motion=off, data saver and "Pause hero effects"
show a still fanned stack with every clue (the takeaway on top). Previous/Next, arrow keys and a sideways swipe step
through the clues in every mode. Print and no-JavaScript show the clues as a plain list.

landing_composition.py calls render() for the panel; the CSS lives in assets/journal-landing.css (JL-CLUE section).
"""
import html

CASE_HREF = "pig-kidney-xenotransplant-bridge.html"

# (when, label, heading, body). The last entry is the takeaway and carries the verdict chip.
CLUES = [
    ("January 25, 2025", "Clue 1 · The transplant", "A gene-edited pig kidney",
     "A patient at Massachusetts General Hospital receives a pig kidney with its main glycan-target genes deleted and "
     "seven human genes added, under a US expanded-access study. It works from day one."),
    ("Day 14", "Clue 2 · The biopsy", "T-cell-mediated rejection",
     "A biopsy shows T-cell-mediated rejection. It resolves with treatment, and kidney function then stays stable for "
     "about six months."),
    ("About month 6", "Clue 3 · The turn", "Less immunosuppression, more injury",
     "Immunosuppression is reduced during a bacterial infection, not a pig organism. Inflammation of the small vessels "
     "progresses to thrombotic microangiopathy, with a negative crossmatch."),
    ("After 271 days", "Clue 4 · The removal", "The pig kidney fails",
     "After 271 days off dialysis the kidney is removed. No pig infection was transmitted, and antibodies against human "
     "leukocyte antigens (HLA) did not change."),
    ("82 days later", "Clue 5 · The bridge", "A human kidney",
     "The patient receives a human kidney that works immediately, with no sign of sensitization over 231 days of "
     "follow-up."),
    ("The takeaway", "Our verdict", "A bridge is possible",
     "One patient shows that a pig kidney can bridge to a human transplant. It cannot show how often, for how long, or "
     "whether patients do better than on dialysis."),
]
VERDICT = ("hyp", "Hypothesis-generating")

JS = r"""<script id="jlcs-js">(function(){var r=document.querySelector('.jlcs');if(!r)return;
var hero=r.closest('.jl-hero')||r,st=r.querySelector('.jlcs-stage'),cards=[].slice.call(r.querySelectorAll('.jlcs-card')),N=cards.length,
pb=r.querySelector('.jlcs-pause'),pl=pb.querySelector('.jlcs-lbl'),cnt=r.querySelector('.jlcs-count'),live=r.querySelector('.jlcs-status'),
de=document.documentElement,rm=matchMedia('(prefers-reduced-motion: reduce)'),cur=0,timer=0,hold=false,kf=false,vis=true,paused=false,wasStill=null,x0=null;
r.classList.add('jlcs-js');
function fx(){return !!hero.querySelector('.rcm-fx-toggle[aria-pressed="true"]')}
function low(){return rm.matches||de.dataset.shade==='dim'||de.dataset.shade==='epaper'||de.dataset.motion==='off'||!!(navigator.connection&&navigator.connection.saveData)}
function still(){return low()||fx()}
function on(){return !still()&&!paused&&!hold&&!kf&&vis&&!document.hidden}
function render(){var s=still(),back=s?N:4;
 cards.forEach(function(c,i){var d=cur-i,k=d<0?'future':d===0?'on':d<=back?'back':'gone';c.setAttribute('data-s',k);c.style.setProperty('--d',String(Math.max(0,Math.min(d,back))));
  if(d===0)c.removeAttribute('aria-hidden');else c.setAttribute('aria-hidden','true')});
 cnt.textContent=cur<0?'':(cur===N-1?'Takeaway':'Clue '+(cur+1)+' of '+(N-1))}
function say(){var c=cards[cur];live.textContent=c.getAttribute('aria-label')+': '+c.querySelector('h3').textContent+'. '+c.querySelector('p').textContent}
function schedule(){clearTimeout(timer);timer=0;if(on())timer=setTimeout(advance,cur===N-1?8000:5200)}
function ensure(){if(!on()){clearTimeout(timer);timer=0;if(cur<0){cur=0;render()}}else if(!timer)schedule()}
function advance(){timer=0;if(cur===N-1){cur=-1;render();timer=setTimeout(function(){cur=0;render();schedule()},650);return}cur++;render();schedule()}
function go(n,manual){clearTimeout(timer);cur=((n%N)+N)%N;render();if(manual)say();schedule()}
function sync(){var s=still();if(s!==wasStill){r.classList.toggle('is-still',s);if(s)cur=N-1;if(cur<0)cur=0;wasStill=s;render()}ensure()}
r.querySelector('.jlcs-prev').addEventListener('click',function(){go(cur-1,true)});
r.querySelector('.jlcs-next').addEventListener('click',function(){go(cur+1,true)});
st.addEventListener('keydown',function(e){if(e.key==='ArrowRight'||e.key==='ArrowDown'){e.preventDefault();go(cur+1,true)}else if(e.key==='ArrowLeft'||e.key==='ArrowUp'){e.preventDefault();go(cur-1,true)}});
st.addEventListener('pointerdown',function(e){x0=e.clientX});
st.addEventListener('pointerup',function(e){if(x0===null)return;var dx=e.clientX-x0;x0=null;if(Math.abs(dx)>40)go(cur+(dx<0?1:-1),true)});
st.addEventListener('pointerenter',function(e){if(e.pointerType==='mouse'){hold=true;ensure()}});
st.addEventListener('pointerleave',function(e){x0=null;if(e.pointerType==='mouse'){hold=false;schedule()}});
st.addEventListener('focusin',function(){kf=true;ensure()});
st.addEventListener('focusout',function(){setTimeout(function(){kf=st.contains(document.activeElement);ensure()},0)});
pb.addEventListener('click',function(){paused=!paused;r.classList.toggle('is-paused',paused);pb.setAttribute('aria-pressed',String(paused));pl.textContent=paused?'Play':'Pause';schedule()});
if('IntersectionObserver' in window)new IntersectionObserver(function(en){vis=en[0].isIntersecting;ensure()},{threshold:.05}).observe(st);
new MutationObserver(sync).observe(hero,{subtree:true,attributes:true,attributeFilter:['aria-pressed']});
new MutationObserver(sync).observe(de,{attributes:true,attributeFilter:['data-shade','data-motion']});
if(rm.addEventListener)rm.addEventListener('change',sync);document.addEventListener('visibilitychange',ensure);
sync();})();</script>"""


def render(tiles):
    esc = lambda v: html.escape(str(v), quote=True)
    import re
    plain = lambda v: html.unescape(re.sub("<[^>]+>", "", v)).strip()
    tile = next((t for t in tiles if t["href"] == CASE_HREF), None)
    if tile is None:
        raise ValueError(f"clue_stack: {CASE_HREF} is not in the library")
    title, meta = plain(tile["title"]), plain(tile["date"]) + " · " + plain(tile["design"])
    n = len(CLUES)
    cards = []
    for i, (when, label, head, body) in enumerate(CLUES):
        last = i == n - 1
        aria = "Takeaway" if last else f"Clue {i + 1} of {n - 1}, {when}"
        chip = f'<span class="jlcs-vd jlcs-vd-{VERDICT[0]}">{esc(VERDICT[1])}</span>' if last else ""
        first, _, rest = label.partition(" · ")
        lab = esc(first) + (f'<span class="jlcs-sub"> · {esc(rest)}</span>' if rest else "")
        state = "on" if i == 0 else "future"
        hidden = "" if i == 0 else ' aria-hidden="true"'
        cards.append(
            f'<article class="jlcs-card{" jlcs-last" if last else ""}" data-s="{state}" style="--d:0" aria-label="{esc(aria)}"{hidden}>'
            f'<div class="jlcs-edge"><span class="jlcs-when">{esc(when)}</span><span class="jlcs-lab">{lab}</span></div>'
            f'<h3>{esc(head)}</h3><p>{esc(body)}</p>{chip}</article>')
    return (
        '<aside class="jl-visual jlcs" aria-label="A case, clue by clue: the pig kidney bridge" aria-roledescription="carousel">\n'
        '   <div class="jl-paper-top"><span>Case file · clue by clue</span><span class="jlcs-topic">Transplantation</span></div>\n'
        f'   <h2 class="jlcs-title">{esc(title)}</h2>\n'
        f'   <p class="jl-preview-meta">{esc(meta)}</p>\n'
        '   <div class="jlcs-stage" tabindex="0" aria-label="Case clues in time order. Use the arrow keys to move between clues.">'
        + "".join(cards) + '</div>\n'
        '   <div class="jlcs-foot">'
        '<button type="button" class="jlcs-btn jlcs-prev" aria-label="Previous clue"><svg viewBox="0 0 12 12" aria-hidden="true"><path d="M8.5 1.5 3 6l5.5 4.5z"/></svg></button>'
        f'<span class="jlcs-count" aria-hidden="true">Clue 1 of {n - 1}</span>'
        '<button type="button" class="jlcs-btn jlcs-next" aria-label="Next clue"><svg viewBox="0 0 12 12" aria-hidden="true"><path d="M3.5 1.5 9 6l-5.5 4.5z"/></svg></button>'
        '<button type="button" class="jlcs-btn jlcs-pause" aria-pressed="false"><svg class="jlcs-i-pause" viewBox="0 0 12 12" aria-hidden="true"><rect x="2" y="1.5" width="3" height="9" rx="1"/><rect x="7" y="1.5" width="3" height="9" rx="1"/></svg>'
        '<svg class="jlcs-i-play" viewBox="0 0 12 12" aria-hidden="true"><path d="M3 1.5v9l7.5-4.5z"/></svg><span class="jlcs-lbl">Pause</span></button>'
        '<span class="jlcs-status jcl-vh" role="status"></span></div>\n'
        f'   <a class="jl-button jlcs-open" href="{esc(CASE_HREF)}">Open this appraisal →</a>\n'
        + JS + '\n  </aside>')
