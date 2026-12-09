"""Physiology-first walkthrough for the Journal Club hero's right panel (Dec 7 2026, Dr. Rivero: "Apply animation to
https://renalcarematters.com/journal-club/ right panel where in you will go to the Physiology first algorithms and reveal
the physiology then the proposed mechanisms being appraised. Do several.").

For each paper in PAPERS the panel rebuilds that appraisal's "Physiology first" flowchart one row at a time: the starting
point, the physiology (the proposed mechanisms, gray dashed), what the study measured (amber), the outcome (teal for a
randomized finding, gray dashed when not established), then our verdict and the flowchart's own limitation line. Then
it moves to the next paper. Under each title the paper's research question (the "short" entry in
research_questions.json, Dec 9 2026, William) slides in first and stays while the flowchart builds. Every word comes from the FLOW v2 configs in tools/journal_club/physiology/<slug>.json
(titles, subtitles, bodies, tiers, rows, limitation; each node is ledgered against its page) and the verdict badge on
the library tile, so the panel can never say more than the appraisal. Edit PAPERS to change the set.

Motion: CSS transitions on transform and opacity only, stepped by a timer. It holds while the mouse is over the flow or
it has keyboard focus, and stops with the panel's Pause button, an off-screen hero, a hidden tab and the hero's
"Pause hero effects" button. Reduced motion, Dim/E-paper (low motion), data-motion=off, data saver and "Pause hero
effects" show each flowchart complete with its verdict; Previous/Next then move between papers (in motion they move
one step). Arrow keys and a sideways swipe work in every mode. Print and no-JavaScript show the first paper complete,
with every step's text as a list.

landing_composition.py calls render(); the CSS lives in assets/journal-landing.css (JL-PHYS section).
"""
import html
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHYS = HERE / "physiology"
RQ = HERE / "research_questions.json"  # each paper's research question ("short"), Dec 9 2026

# Library order is not used: this is a teaching sequence across designs and verdicts.
PAPERS = [
    "confidence-finerenone-empagliflozin",
    "pisces-fish-oil-hemodialysis",
    "lorundrostat-explore-ckd",
    "bicaricu-2-bicarbonate-severe-acidemia",
    "fluconazole-nephrogenic-diabetes-insipidus",
    "gut-nitrate-indole-ckd-progression",
]
STEPS = ["Start", "Physiology", "Measured", "Outcome", "Appraisal"]
STEP_SAY = ["The starting point", "The physiology: proposed mechanisms", "What the study measured",
            "What it showed", "Our appraisal"]
VC = {"inf": "#93c5fd", "pro": "#fde68a", "hyp": "#c4b5fd", "chg": "#86efac", "ew": "#fca5a5"}
TIER = {
    "intervention": ("ex", "Starting point"),
    "proposed": ("pr", "Proposed mechanism"),
    "surrogate": ("me", "Measured surrogate"),
    "observation": ("me", "Observed"),
    "association": ("me", "Association"),
    "trial": ("tr", "Randomized finding"),
    "unresolved": ("un", "Not established"),
}

JS = r"""<script id="jlpf-js">(function(){var r=document.querySelector('.jlpf');if(!r)return;
var hero=r.closest('.jl-hero')||r,st=r.querySelector('.jlpf-stage'),ps=[].slice.call(r.querySelectorAll('.jlpf-paper')),N=ps.length,R=4,
rail=[].slice.call(r.querySelectorAll('.jlpf-rail li')),pb=r.querySelector('.jlpf-pause'),pl=pb.querySelector('.jlpf-lbl'),cnt=r.querySelector('.jlpf-count'),
live=r.querySelector('.jlpf-status'),open=r.querySelector('.jlpf-open'),de=document.documentElement,rm=matchMedia('(prefers-reduced-motion: reduce)'),
p=0,s=0,timer=0,hold=false,kf=false,vis=true,paused=false,wasStill=null,x0=null,
names=['Start','Physiology','Measured','Outcome','Appraisal'];
r.classList.add('jlpf-js');
function fx(){return !!hero.querySelector('.rcm-fx-toggle[aria-pressed="true"]')}
function low(){return rm.matches||de.dataset.shade==='dim'||de.dataset.shade==='epaper'||de.dataset.motion==='off'||!!(navigator.connection&&navigator.connection.saveData)}
function still(){return low()||fx()}
function on(){return !still()&&!paused&&!hold&&!kf&&vis&&!document.hidden}
function render(){var k=still()?R:s;
 ps.forEach(function(e,i){var c=i===p;e.setAttribute('data-on',String(c));e.setAttribute('data-step',String(c?k:R));
  if(c)e.removeAttribute('aria-hidden');else e.setAttribute('aria-hidden','true')});
 rail.forEach(function(li,i){li.className=i===k?'is-on':i<k?'is-done':''});
 cnt.textContent='Paper '+(p+1)+' of '+N+' · '+names[k];open.href=ps[p].getAttribute('data-href')}
function say(){var e=ps[p],k=still()?R:s,c=e.querySelector('.jlpf-cap[data-k="'+k+'"]');
 var q=e.querySelector('.jlpf-qt');live.textContent=e.getAttribute('data-title')+'. '+(k===0&&q?'Research question: '+q.textContent+' ':'')+c.getAttribute('data-say')+': '+[].slice.call(c.children,1).map(function(x){return x.textContent}).join(' ').replace(/\s+/g,' ').trim()}
function schedule(){clearTimeout(timer);timer=0;if(on())timer=setTimeout(advance,s===R?8000:s===0?5600:4600)}
function ensure(){if(!on()){clearTimeout(timer);timer=0}else if(!timer)schedule()}
function advance(){timer=0;if(s<R)s++;else{p=(p+1)%N;s=0}render();schedule()}
function step(d){clearTimeout(timer);if(still()){p=(p+d+N)%N}else{s+=d;if(s>R){s=0;p=(p+1)%N}else if(s<0){p=(p-1+N)%N;s=R}}render();say();schedule()}
function sync(){var v=still();if(v!==wasStill){r.classList.toggle('is-still',v);if(!v)s=0;wasStill=v;render()}ensure()}
r.querySelector('.jlpf-prev').addEventListener('click',function(){step(-1)});
r.querySelector('.jlpf-next').addEventListener('click',function(){step(1)});
st.addEventListener('keydown',function(e){if(e.key==='ArrowRight'||e.key==='ArrowDown'){e.preventDefault();step(1)}else if(e.key==='ArrowLeft'||e.key==='ArrowUp'){e.preventDefault();step(-1)}});
st.addEventListener('pointerdown',function(e){x0=e.clientX});
st.addEventListener('pointerup',function(e){if(x0===null)return;var dx=e.clientX-x0;x0=null;if(Math.abs(dx)>40)step(dx<0?1:-1)});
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


AH = ' aria-hidden="true"'


def _plain(v: str) -> str:
    return html.unescape(re.sub("<[^>]+>", "", v)).strip()


def render(tiles):
    esc = lambda v: html.escape(str(v), quote=True)
    papers = []
    rqs = json.loads(RQ.read_text(encoding="utf-8"))
    for i, slug in enumerate(PAPERS):
        href = slug + ".html"
        tile = next((t for t in tiles if t["href"] == href), None)
        if tile is None:
            raise ValueError(f"physiology_walk: {href} is not in the library")
        cfg = json.loads((PHYS / f"{slug}.json").read_text(encoding="utf-8"))
        nodes = {n["id"]: n for n in cfg["nodes"]}
        rows = cfg["rows"]
        if len(rows) != 4 or any(nodes[n]["tier"] != "proposed" for n in rows[1]):
            raise ValueError(f"physiology_walk: {slug} needs four rows with the proposed mechanisms in row 2")
        rq = rqs.get(slug)
        if not rq or not rq.get("short"):
            raise ValueError(f"physiology_walk: {slug} needs a 'short' research question in research_questions.json")
        title = _plain(tile["title"])
        meta = _plain(tile["date"]) + " · " + _plain(tile["design"])
        flow, caps = [], []
        for k, row in enumerate(rows):
            if k:
                flow.append(f'<div class="jlpf-link" data-k="{k}" aria-hidden="true"></div>')
            cells = []
            for nid in row:
                n = nodes[nid]
                cls, lab = TIER[n["tier"]]
                cells.append(f'<div class="jlpf-node jlpf-{cls}"><span class="jlpf-tier">{esc(lab)}</span>'
                             f'<b>{esc(n["title"])}</b><small>{esc(n["subtitle"])}</small></div>')
            flow.append(f'<div class="jlpf-row" data-k="{k}" data-n="{len(row)}">{"".join(cells)}</div>')
            body = " ".join(f'<span><b>{esc(nodes[nid]["title"])}.</b> {esc(nodes[nid]["body"])}</span>' for nid in row)
            caps.append(f'<p class="jlpf-cap" data-k="{k}" data-say="{esc(STEP_SAY[k])}">'
                        f'<span class="jlpf-capk">{esc(STEPS[k])}</span>{body}</p>')
        caps.append(f'<p class="jlpf-cap jlpf-cap-vd" data-k="4" data-say="{esc(STEP_SAY[4])}">'
                    f'<span class="jlpf-capk">{esc(STEPS[4])}</span>'
                    f'<span class="jlpf-vd jlpf-vd-{esc(tile["vd"])}">{esc(_plain(tile["vdtext"]))}</span> '
                    f'<span>{esc(cfg["limitation"])}</span></p>')
        first = i == 0
        papers.append(
            f'<section class="jlpf-paper" data-on="{str(first).lower()}" data-step="4" style="--vc:{VC.get(tile["vd"], "#93c5fd")}" data-href="{esc(href)}#physiology" '
            f'data-title="{esc(title)}" aria-label="Paper {i + 1} of {len(PAPERS)}: {esc(title)}"'
            f'{"" if first else AH}>'
            f'<h3 class="jlpf-title">{esc(title)}</h3><p class="jl-preview-meta">{esc(meta)}</p>'
            f'<p class="jlpf-q"><span class="jlpf-qk">{esc(rq.get("label", "Research question"))}</span>'
            f'<span class="jlpf-qt">{esc(rq["short"])}</span></p>'
            f'<div class="jlpf-flow">{"".join(flow)}</div>'
            f'<div class="jlpf-read">{"".join(caps)}</div></section>')
    rail = "".join(f'<li>{esc(s)}</li>' for s in STEPS)
    n = len(PAPERS)
    return (
        '<aside class="jl-visual jlpf" aria-label="Physiology first: the mechanisms behind six appraisals, step by step" aria-roledescription="carousel">\n'
        f'   <div class="jl-paper-top"><span>Physiology first</span><span class="jlpf-topn">{n} appraisals</span></div>\n'
        f'   <ol class="jlpf-rail" aria-hidden="true">{rail}</ol>\n'
        '   <div class="jlpf-stage" tabindex="0" aria-label="Physiology-first flowcharts. Use the arrow keys to move step by step.">'
        + "".join(papers) + '</div>\n'
        '   <p class="jlpf-key"><span><i class="jlpf-k-pr"></i>Dashed gray: proposed or not established</span> <span><i class="jlpf-k-me"></i>Amber: measured</span> '
        '<span><i class="jlpf-k-tr"></i>Teal: randomized finding</span> <span>Arrows do not prove cause.</span></p>\n'
        '   <div class="jlpf-foot">'
        '<button type="button" class="jlpf-btn jlpf-prev" aria-label="Previous step"><svg viewBox="0 0 12 12" aria-hidden="true"><path d="M8.5 1.5 3 6l5.5 4.5z"/></svg></button>'
        f'<span class="jlpf-count" aria-hidden="true">Paper 1 of {n} · Appraisal</span>'
        '<button type="button" class="jlpf-btn jlpf-next" aria-label="Next step"><svg viewBox="0 0 12 12" aria-hidden="true"><path d="M3.5 1.5 9 6l-5.5 4.5z"/></svg></button>'
        '<button type="button" class="jlpf-btn jlpf-pause" aria-pressed="false"><svg class="jlpf-i-pause" viewBox="0 0 12 12" aria-hidden="true"><rect x="2" y="1.5" width="3" height="9" rx="1"/><rect x="7" y="1.5" width="3" height="9" rx="1"/></svg>'
        '<svg class="jlpf-i-play" viewBox="0 0 12 12" aria-hidden="true"><path d="M3 1.5v9l7.5-4.5z"/></svg><span class="jlpf-lbl">Pause</span></button>'
        '<span class="jlpf-status jcl-vh" role="status"></span></div>\n'
        f'   <a class="jl-button jlpf-open" href="{esc(PAPERS[0])}.html#physiology">See the full flowchart →</a>\n'
        + JS + '\n  </aside>')
