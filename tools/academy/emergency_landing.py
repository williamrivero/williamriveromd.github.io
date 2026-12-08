"""Emergency landing composition; counts come from the Academy generator."""
import hashlib
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def render(ncards, nresus, ndisaster, xpl=""):
    categories = [
        ('Act', 'Emergency quick cards', 'Find the card for the event at the chair.', 'emergency-cards.html', ncards, 'quick cards', 'emergency-readiness-card.webp', ['One screen per event', 'Roles and ordered actions', 'Printable cards']),
        ('Learn', 'Resuscitation Lab', 'Build readiness for the arrest at the chair.', 'resuscitation-lab.html', nresus, 'resuscitation modules', 'resuscitation-lab-card.webp', ['Basic algorithms', 'Arrest on the machine', 'Teamwork and debrief']),
        ('Prepare', 'Disaster preparedness', 'Prepare the team for disruption across the unit.', 'disaster-preparedness.html', ndisaster, 'disaster modules', 'disaster-preparedness-card.webp', ['Unit plan and command', 'Power, water and evacuation', 'Dialysis continuity']),
        ('Practice', 'Megacode Practice Lab', 'Rehearse a timed scenario with your team.', 'resuscitation-lab-practice.html', 1, 'megacode practice lab', 'resuscitation-lab-practice-card.webp', ['Algorithm recognition', 'Timed megacodes', 'Shared monitor display']),
        ('Rehearse', 'Disaster drills', 'Run a tabletop exercise before disruption arrives.', 'disaster-preparedness-practice.html', 1, 'disaster practice lab', 'disaster-preparedness-practice-card.webp', ['Timed scenario injects', 'Call-down timer', 'Evacuation sheet']),
    ]
    panels, tiles = [], []
    for i, (verb, title, desc, href, count, label, img, steps) in enumerate(categories):
        panels.append(f'''<article class="er-preview" data-preview="{i}" {'hidden' if i else ''}>
        <img src="../images/{img}" alt="" width="640" height="360" {'loading="lazy"' if i else 'fetchpriority="high"'}>
        <div class="er-preview-copy"><span class="er-kicker">{verb} · Dialysis team readiness</span><h2>{title}</h2>
        <ol>{''.join(f'<li>{s}</li>' for s in steps)}</ol><a href="{href}">Open {title} <span aria-hidden="true">↗</span></a></div></article>''')
        tiles.append(f'''<a class="er-count {'is-active' if i == 0 else ''}" data-count-tile="{i}" href="{href}"><span class="er-number" data-total="{count}">{count}</span><span>{label}</span><small>Explore ↗</small></a>''')
    data = [dict(verb=c[0], title=c[1], desc=c[2], href=c[3]) for c in categories]
    def asset(name):
        return f'/assets/{name}?v={hashlib.sha256((ROOT / "assets" / name).read_bytes()).hexdigest()[:10]}'
    return f'''<!-- EMERGENCY-LANDING -->
<link rel="stylesheet" href="{asset('emergency-landing.css')}">
<section class="er-hero" aria-labelledby="er-title">
<div class="er-wrap"><nav class="er-crumb" aria-label="Breadcrumb"><a href="./">Renal Care Academy</a><span aria-hidden="true"> / </span>Emergency Readiness</nav>
<div class="er-grid"><div class="er-copy"><p class="er-kicker">Prepare together · Respond together</p>
<h1 id="er-title">Emergency<br><em>readiness.</em></h1>
<div class="er-selector" aria-label="Explore emergency readiness">
<div class="er-selector-top"><span id="er-verb">Act</span><span id="er-position">01 / 05</span></div>
<p class="er-current" id="er-current">Emergency quick cards</p><p id="er-desc">Find the card for the event at the chair.</p>
<div class="er-controls" hidden><button type="button" data-er-prev aria-label="Previous readiness category">↑</button><button type="button" data-er-next aria-label="Next readiness category">↓</button><button type="button" data-er-pause aria-pressed="false">Pause categories</button></div>
<a class="er-selected-link" id="er-selected-link" href="emergency-cards.html">Open Emergency quick cards ↗</a>
<span class="er-sr" id="er-status" role="status"></span></div>
<p class="er-intro hero-meta">Act, learn and practice for emergencies and disasters on the dialysis floor.</p>
<div class="rcm-share-slot" aria-hidden="true"></div>
<div class="er-actions"><a class="er-primary" href="emergency-cards.html">Open quick cards <span aria-hidden="true">↗</span></a><a href="#readiness">Find your role →</a></div>{xpl}
<p class="er-note">Free · No account required · Save for offline use in <a href="/paratus/">Paratus</a></p>
</div><div class="er-visual">{''.join(panels)}<div class="er-visual-foot"><span class="er-dot"></span>Act. Learn. Practice.<span>One team.</span></div></div></div>
<p class="er-protocol">In a real event, follow your unit protocol and ask the Attending Nephrologist for guidance.</p>
</div></section>
<section class="er-library" aria-labelledby="er-library-title"><div class="er-wrap"><div class="er-section-heading"><div><p class="er-kicker">Your readiness library</p><h2 id="er-library-title">From first response to the next drill.</h2></div><a href="#modules">Browse all modules →</a></div>
<nav class="er-counts" aria-label="Readiness resources">{''.join(tiles)}</nav><p class="er-count-note">Counts from the published quick cards and course modules; two separate practice tools. Learning resources do not replace required certification.</p></div></section>
<section class="er-scenarios" aria-labelledby="er-scenarios-title"><div class="er-wrap"><p class="er-kicker">Built around your next step</p><h2 id="er-scenarios-title">Every role. Ready together.</h2><div class="er-scenario-grid">
<article><span>01 / At the chair</span><h3>Find the event card.</h3><p>Open the quick cards, choose the event, and read the role assignments alongside your unit protocol.</p><a href="emergency-cards.html">For the responding team →</a></article>
<article><span>02 / Before the shift</span><h3>Know your learning path.</h3><p>Use the readiness tables to find your role, then open the resuscitation and disaster modules that apply.</p><a href="#readiness">For staff and team leads →</a></article>
<article><span>03 / For the next drill</span><h3>Bring the team together.</h3><p>Choose a facilitator kit, run the practice scenario, and record the debrief and follow-up actions.</p><a href="resuscitation-lab-trainer.html">Resuscitation facilitator kit →</a><a href="disaster-preparedness-trainer.html">Disaster facilitator kit →</a></article>
</div></div></section>
<script type="application/json" id="er-categories">{json.dumps(data)}</script>
<script src="{asset('emergency-landing.js')}" defer></script>
<!-- /EMERGENCY-LANDING -->'''
