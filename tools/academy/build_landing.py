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
GROUP_PAGES = {g['key']: g for g in json.loads((ROOT / 'data/academy-groups.json').read_text(encoding='utf-8'))['groups']}
PAGE = ROOT / 'academy/index.html'
GROUPS = [
 ('nursing','Nursing','track-nursing','Build your practice, from the chairside to leading a shift.','Care begins with confident practice.'),
 ('physicians','Physicians','track-physicians','Follow the learning path for your clinical responsibility.','Reason through your next decision.'),
 ('technicians','Technicians','renal-technician-program','Explore the chairside, water room, workshop, and reprocessing.','Understand the systems behind care.'),
 ('ancillary','Ancillary staff','track-ancillary','Find the track that connects your work to the kidney team.','Every role supports the whole person.'),
 ('administrative','Administrative staff','track-administrative','Study unit operations, claims, and responsible ownership.','Build the knowledge to lead a unit.'),
 ('patients','Patients & care partners','track-patients','Learn about kidney care and prepare questions for your team.','Understand your care, one step at a time.')]

# "Which one is you?" picture (Dec 26 2026, Dr. Rivero: "Use a different visual for the attached section").
# The team photo; each person is one link. box = the person (left, top, width, height), pill = the label's left and top
# edge (or center, when negative), all in percent of the picture.
PHOTO = '/images/academy/landing/academy-team-teaching'
SPOTS = {
 'nursing': ((26, 29, 45, 71), (-48, 86)),
 'physicians': ((5.5, 10, 11.8, 78), (2, 3)),
 'technicians': ((52, 8, 11, 17), (-57, 2)),
 'ancillary': ((17.3, 13.5, 11, 68), (17.6, 3)),
 'administrative': ((71, 12, 12.5, 22), (-77, 4)),
 'patients': ((29.5, 20, 10, 12.5), (-35.5, 12.5)),
}

# Old addresses of sections that moved to the group pages.
MOVED = {'track-nursing': 'nephrology-nursing', 'nursing-role': 'nephrology-nursing', 'track-physicians': 'physicians',
 'renal-technician-program': 'technicians', 'track-ancillary': 'ancillary-staff', 'track-administrative': 'administrative-staff',
 'track-patients': 'patients-care-partners'}


def who(data):
 e=html.escape
 links=''
 for i,d in enumerate(data):
  g=GROUP_PAGES[d['key']]; (x,y,w,h),(px,py)=SPOTS[d['key']]
  unit='track' if d['count']==1 else 'tracks'
  # label position relative to the person's box
  left=(abs(px)-x)/w*100; top=(py-y)/h*100
  links+=(f'<a class="rcw-p{" is-mid" if px<0 else ""}" href="{g["slug"]}.html" style="--x:{x}%;--y:{y}%;--w:{w}%;--h:{h}%;--lx:{left:.1f}%;--ly:{top:.1f}%;--i:{i}">'
   f'<i class="rcw-face" aria-hidden="true"></i><span class="rcw-tag"><b>{e(g["label"])}</b> <small>{d["count"]} {unit}</small></span><span class="rcw-line">{e(g["line"])}</span></a>')
 return (f'<section class="rcw" id="tracks" aria-labelledby="rcw-title"><h2 id="rcw-title">Which one is you?</h2>'
  '<p>Choose the person who does your work. Each one opens a page with the tracks for that role.</p>'
  f'<nav class="rcw-scene" aria-label="Tracks by role"><img src="{PHOTO}.webp" srcset="{PHOTO}.webp 960w, {PHOTO}-1792.webp 1792w" sizes="(max-width: 1180px) 100vw, 1180px" width="1792" height="1024" loading="lazy" decoding="async" '
  'alt="A dialysis unit at work: two nurses at a hemodialysis machine, a physician and a dietitian reading a chart, a technician at the water system, a manager at the desk, and a patient reading in a dialysis chair">'
  f'{links}</nav></section>')


def forward():
 return ('<script>(function(){var m='+json.dumps(MOVED,separators=(',',':'))+',q={qualifications:1,onboarding:1,"new-role":1};'
  'function f(){var h=location.hash.slice(1);if(m[h])location.replace("/academy/"+m[h]);else if(q[h])location.replace("/academy/staff-requirements#"+h);}'
  'f();addEventListener("hashchange",f);})();</script>')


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
        groups.append(dict(key=key, label=label, anchor=anchor, desc=desc, title=title, links=links, count=len(links), href=GROUP_PAGES[key]['slug'] + '.html'))
    return groups


def course_directory(landing):
    match = re.search(r'<nav class="acad-tracks acad-cols".*?</nav>', landing, re.S)
    if not match:
        raise ValueError("Academy course directory missing from the landing page")
    return re.sub(r'<a class="acad-col-go".*?</a>', '', match.group(), flags=re.S)


def link_headings(directory):
    """Each column heading opens that group's page. The link covers the heading, so its markup stays as the track tools expect."""
    return re.sub(r'(<div class="acad-col" data-family="([^"]+)"><div class="acad-col-h">([^<]+)<small>\d+</small>)',
                  lambda m: f'{m.group(1)}<a class="acad-col-go" href="{GROUP_PAGES[m.group(2)]["slug"]}.html" aria-label="{m.group(3)}: open the page for this group"></a>', directory)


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
 tracks=sum(d['count'] for d in data)
 payload=json.dumps(data).replace('</', '<' + chr(92) + '/')
 hero=f'''<!-- ACADEMY-LANDING-START -->
{forward()}
<section id="rca-landing" class="hero acad-hero rca-landing" aria-label="Renal Care Academy">
<div class="container"><div class="rca-grid"><div>
<div class="rca-eyebrow">Learn · Renal Care Academy</div>
<h1>Learn your role.<br><em>Grow in kidney care.</em></h1>
<p class="rca-intro">Free, structured learning for every role in kidney care. Find your role, choose a track, and study one module at a time.</p>
<div class="rca-actions"><a class="rca-primary" href="#tracks">Find your role</a><a class="rca-link" href="/academy/custom-curriculum">Teach your team →</a></div>
{explainer}{search}<p class="rca-free hero-meta">Free · No account required · Progress saved on this device</p>
<div class="rcm-share-slot" aria-hidden="true"></div>{slot_css}</div>
{book_flip.render(data)}</div>
{who(data)}
<p class="rca-live" id="rca-live" role="status" aria-live="polite"></p>
</div></section><script type="application/json" id="rca-data">{payload}</script>
<!-- ACADEMY-LANDING-END -->'''
 if '<!-- ACADEMY-LANDING-START -->' in s:
  s=re.sub(r'<!-- ACADEMY-LANDING-START -->.*?<!-- ACADEMY-LANDING-END -->',lambda _:hero,s,flags=re.S)
 else:
  s=re.sub(r'<section class="hero acad-hero">.*?</section>\s*<script>.*?</script>',lambda _:hero,s,count=1,flags=re.S)
 # Every track, always open, as the first section of the page body (never folded: Dr. Rivero, Dec 26 2026).
 body=f'''<!-- ACADEMY-ALL-TRACKS-START -->
<section class="section" id="all-tracks">
  <div class="section-tag">All tracks</div>
  <h2>All {tracks} tracks, by role</h2>
  {link_headings(directory)}
  <p class="at-staff"><a href="staff-requirements.html">Hiring or onboarding? See the Philippine requirements for every role</a></p>
  <p class="at-staff"><a href="dialysis-regulations.html">Running a unit? See Dialysis Rules and Laws: the orders, circulars, and laws to keep at hand</a></p>
</section>
<!-- ACADEMY-ALL-TRACKS-END -->
'''
 s=re.sub(r'<!-- ACADEMY-ALL-TRACKS-START -->.*?<!-- ACADEMY-ALL-TRACKS-END -->\n','',s,flags=re.S)
 s=s.replace('<main class="container">\n','<main class="container">\n'+body,1)
 if 'href="#all-tracks"' not in s:
  s=s.replace('<a class="nav-pill" href="#tools">','<a class="nav-pill" href="#all-tracks">All tracks</a>\n<a class="nav-pill" href="#tools">',1)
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
