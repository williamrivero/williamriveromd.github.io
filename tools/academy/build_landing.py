#!/usr/bin/env python3
"""Refresh the Academy landing composition from its retained course directory.
The landing is hand-maintained (see generate_tech_courses.py LANDING_MARK).
Counts are links to course homes, not module totals or accreditation claims.
"""
from pathlib import Path
import re, json, html, hashlib, sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import book_flip  # the hero's right panel (Dec 7 2026)
ROOT = Path(__file__).resolve().parents[2]
PAGE = ROOT / 'academy/index.html'
GROUPS = [
 ('nursing','Nursing','track-nursing','Build your practice, from the chairside to leading a shift.','Care begins with confident practice.'),
 ('physicians','Physicians','track-physicians','Follow the learning path for your clinical responsibility.','Reason through your next decision.'),
 ('technicians','Technicians','renal-technician-program','Explore the chairside, water room, workshop, and reprocessing.','Understand the systems behind care.'),
 ('ancillary','Ancillary staff','track-ancillary','Find the track that connects your work to the kidney team.','Every role supports the whole person.'),
 ('administrative','Administrative staff','track-administrative','Study unit operations, claims, and responsible ownership.','Build the knowledge to lead a unit.'),
 ('patients','Patients & care partners','track-patients','Learn about kidney care and prepare questions for your team.','Understand your care, one step at a time.')]

def course_groups(directory):
    """Read the course homes by role from the retained landing directory."""
    cards = re.findall(r'<a\b([^>]*\bclass="acad-track[^>]+)>(.*?)</a>', directory, re.S)
    groups = []
    for key, label, anchor, desc, title in GROUPS:
        links = []
        for attrs, body in cards:
            if f'data-family="{key}"' not in attrs:
                continue
            name = html.unescape(re.sub('<[^>]+>', '', re.search(r'<strong>(.*?)</strong>', body, re.S).group(1)))
            href = re.search(r'href="([^"]+)"', attrs).group(1)
            links.append({'name': name, 'href': href})
        if not links:
            raise ValueError(f"Academy course directory has no course homes for {key}")
        groups.append(dict(key=key, label=label, anchor=anchor, desc=desc, title=title, links=links, count=len(links)))
    return groups


def course_directory(landing):
    match = re.search(r'<nav class="acad-tracks acad-cols".*?</nav>', landing, re.S)
    if not match:
        raise ValueError("Academy course directory missing from the landing page")
    return match.group()


def build():
 s=PAGE.read_text()
 directory=course_directory(s)
 # Blocks other tools keep inside the hero (explainer card, share-row slot styles) are carried over unchanged.
 m=re.search(r'<!-- ACADEMY-HERO-EXPLAINER-START -->.*?<!-- ACADEMY-HERO-EXPLAINER-END -->\n?',s,re.S)
 explainer=m.group() if m else ''
 m=re.search(r'<style id="rcm-share-slot-css">.*?</style>',s,re.S)
 slot_css=m.group() if m else ''
 m=re.search(r'<!-- ACADEMY-SEARCH-HERO-START -->.*?<!-- ACADEMY-SEARCH-HERO-END -->',s,re.S)
 search=m.group() if m else ''  # the search field may live in the sticky section bar instead
 data=course_groups(directory)
 e=html.escape
 first=data[0]
 def course_links(d):return ''.join(f'<a href="{e(x["href"])}">{e(x["name"])}</a>' for x in d['links'][:3])
 tiles=''.join(f'<a class="rca-count" href="#{d["anchor"]}" data-category="{i}" aria-current="{str(i==0).lower()}"><b data-total="{d["count"]}">{d["count"]}</b><span>{e(d["label"])}</span><small>{"track" if d["count"]==1 else "tracks"} ↗</small></a>' for i,d in enumerate(data))
 scenarios=[('Learn on your own','Choose your role, open its track, and follow the modules at your own pace.','#tracks','Find your track'),('Onboard a new hire','Choose the role’s track and pair study with supervised practice and your unit’s checklist.','#onboarding','Plan orientation'),('Step into a new role','Start with the responsibilities of the role you are moving into.','#new-role','Explore your next role'),('Teach your team','Choose modules across tracks and share a focused curriculum with your learners.','/academy/custom-curriculum','Build a curriculum')]
 cards=''.join(f'<article class="rca-scenario"><h3>{e(t)}</h3><p>{e(p)}</p><a class="rca-link" href="{u}">{e(a)} →</a></article>' for t,p,u,a in scenarios)
 payload=json.dumps(data).replace('</', '<' + chr(92) + '/')
 hero=f'''<!-- ACADEMY-LANDING-START -->
<section id="rca-landing" class="hero acad-hero rca-landing" aria-label="Renal Care Academy">
<div class="container"><div class="rca-grid"><div>
<div class="rca-eyebrow">Learn · Renal Care Academy</div>
<h1>Learn your role.<br><em>Grow in kidney care.</em></h1>
<div class="rca-reel"><div class="rca-reel-top"><span class="rca-position">EXPLORE <span id="rca-position">01 / 06</span></span><div class="rca-controls" hidden><button type="button" id="rca-prev" aria-label="Previous role">←</button><button type="button" id="rca-next" aria-label="Next role">→</button><button type="button" id="rca-pause" aria-pressed="false">Pause</button></div></div>
<h2 id="rca-role">{e(first['label'])}</h2><p id="rca-description">{e(first['desc'])}</p><a class="rca-link" id="rca-category-link" href="#{first['anchor']}">Explore nursing →</a></div>
<p class="rca-intro">Free, structured learning for every role in kidney care. Choose a track, study one module at a time, and put your learning into practice.</p>
<div class="rca-actions"><a class="rca-primary" href="#tracks">Choose your track ↗</a><a class="rca-link" href="/academy/custom-curriculum">Teach your team →</a></div>
{explainer}{search}<p class="rca-free hero-meta">Free · No account required · Progress saved on this device</p>
<div class="rcm-share-slot" aria-hidden="true"></div>{slot_css}</div>
{book_flip.render(data)}</div>
<div class="rca-count-head"><h2>Six groups. Find your starting point.</h2><p>{sum(d['count'] for d in data)} tracks in the directory below. Counts are tracks, not modules.</p></div><nav class="rca-counts" aria-label="Tracks by role">{tiles}</nav>
<section class="rca-scenarios" aria-labelledby="rca-scenarios-title"><div class="rca-eyebrow">Built around your next step</div><h2 id="rca-scenarios-title">One Academy. Different ways to learn.</h2><div class="rca-scenario-grid">{cards}</div></section>
<details class="rca-directory"><summary>Browse every track · {sum(d['count'] for d in data)} tracks</summary>{directory}</details>
<p class="rca-live" id="rca-live" role="status" aria-live="polite"></p>
</div></section><script type="application/json" id="rca-data">{payload}</script>
<!-- ACADEMY-LANDING-END -->'''
 if '<!-- ACADEMY-LANDING-START -->' in s:
  s=re.sub(r'<!-- ACADEMY-LANDING-START -->.*?<!-- ACADEMY-LANDING-END -->',lambda _:hero,s,flags=re.S)
 else:
  s=re.sub(r'<section class="hero acad-hero">.*?</section>\s*<script>.*?</script>',lambda _:hero,s,count=1,flags=re.S)
 # A separate stylesheet keeps shared shell and existing clinical content intact. Tags already on the page stay
 # where they are and only get the current version; missing ones are appended to the head.
 for ext,tag in (('css','<link rel="stylesheet" href="{}">'),('js','<script defer src="{}"></script>')):
  version=hashlib.sha256((ROOT/'assets'/f'academy-landing.{ext}').read_bytes()).hexdigest()[:10]
  url=f'/assets/academy-landing.{ext}?v={version}'
  s,n=re.subn(rf'/assets/academy-landing\.{ext}(?:\?v=[0-9a-f]+)?(?=")',lambda _:url,s)
  if not n: s=s.replace('</head>',tag.format(url)+'\n</head>',1)
 og=ROOT/'images/og/academy/academy-landing.jpg'
 if og.exists():
  og_url='https://renalcarematters.com/images/og/academy/academy-landing.jpg?v='+hashlib.sha256(og.read_bytes()).hexdigest()[:10]
  s=re.sub(r'(<meta (?:property|name)="(?:og:image|twitter:image)" content=")[^"]+',lambda m:m.group(1)+og_url,s)
 PAGE.write_text(s)
 print(f'Academy landing: {len(data)} groups, {sum(d["count"] for d in data)} source-derived course homes')
if __name__=='__main__': build()
