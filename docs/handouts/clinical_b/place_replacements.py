#!/usr/bin/env python3
"""Place the audited Codex art (Dec 1 2026) into agent B's engine sources at full column width (174 mm).

Makes print copies images/handouts/print/<name>.jpg (2055 px wide = 300 dpi at 174 mm, JPEG q85) and puts a
<figure class="fl-fig w174"> in the source, replacing the old web figure(s) named in REPLACE-OLD.md, or after the
named heading for the art listed in HANDOFF.md. Idempotent (skips a figure already placed).
Then rebuild: python3 docs/handouts/engine/build.py --pdf <slug>"""
import re
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[3]
SRC = ROOT / 'docs/handouts/src'
IMG = ROOT / 'images/handouts'
OUT = IMG / 'print'

P = [  # (slug, art, how, target, alt, caption)
 ('wgmr-typhoon-disaster-preparedness-dialysis', 'handout-typhoon-dialysis-go-bag', 'replace', ['typhoon-signals-prepare.webp', 'typhoon-gobag-during.webp'],
  'Flat-lay of a dialysis go-bag with medicines, papers, flashlight, power bank, water and kidney-friendly food',
  '<b>My dialysis go-bag.</b> Pack it before typhoon season and keep it by the door. Start preparing at Signal 1; do not wait for Signal 3.'),
 ('wgmr-typhoon-disaster-preparedness-dialysis', 'handout-missed-dialysis-plan', 'replace', ['typhoon-missed-dialysis.webp'],
  'Steps to follow when a dialysis session is missed',
  '<b>If a session is missed:</b> call your unit the same day, follow the emergency diet, and go to the emergency room for warning signs.'),
 ('wgmr-typhoon-disaster-preparedness-dialysis', 'handout-after-typhoon-dialysis', 'replace', ['typhoon-recovery.webp'],
  'Steps after the typhoon for people on dialysis',
  '<b>After the typhoon:</b> call your unit before you travel, avoid floodwater, tell the team about missed sessions, weight gain or symptoms, and restock your medicines and go-bag.'),
 ('wgmr-viral-infections-vaccinations-ckd', 'handout-vaccines-work-better-early', 'replace', ['ckd-vaccine-seroconversion-decline.webp'],
  'Vaccines work better when given earlier in kidney disease',
  '<b>Vaccinate early.</b> The response to vaccines falls as kidney disease progresses; get them before dialysis or transplant.'),
 ('wgmr-viral-infections-vaccinations-ckd', 'handout-dialysis-bloodborne-isolation', 'replace', ['dialysis-coinfection-protocol.webp'],
  'How dialysis units keep bloodborne infections from spreading',
  '<b>Bloodborne infection control in the dialysis unit.</b> Hepatitis B surface antigen–positive patients are dialyzed in a separate room with dedicated machines (CDC, 2001); Philippine units also keep a dedicated machine for hepatitis C–positive patients.'),
 ('aki-akd-90-day-recovery-planner', 'handout-aki-90-day-recovery-timeline', 'after', 'My 0–90-Day Recovery Road Map',
  'Timeline of six recovery checkpoints from discharge to the Day-90 decision',
  '<b>After AKI: your 90-day recovery road.</b> Your clinician decides which reviews you need and when.'),
 ('ckd-anemia-kdigo-2026-handout', 'handout-anemia-iron-epo-basics', 'after', 'English · Understanding your anemia',
  'How iron and EPO work together to make red blood cells in kidney disease',
  '<b>Making red blood cells needs two things:</b> EPO, made by the kidneys (less in CKD), and iron (checked with ferritin and TSAT). Your team sets your hemoglobin goal; do not change your EPO or iron dose yourself.'),
 ('wgmr-physical-activity-guide', 'handout-safe-exercise-session', 'after', 'Building a Safe Session',
  'The parts of a safe exercise session from warm-up to cool-down',
  '<b>One safe session:</b> warm up, move for 20–30 minutes at a "somewhat hard" effort (you can speak short sentences but not sing), then cool down and stretch. Stop right away for the warning signs shown.'),
]


def print_copy(name):
    OUT.mkdir(exist_ok=True)
    dst = OUT / (name + '.jpg')
    if not dst.exists():
        im = Image.open(IMG / (name + '.png')).convert('RGB')
        w = 2055
        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        im.save(dst, quality=85, optimize=True, dpi=(300, 300))
    return 'print/' + name + '.jpg'


def fig(rel, alt, cap):
    return ('<figure class="fl-fig w174"><img src="../images/handouts/%s" alt="%s"><figcaption>%s</figcaption></figure>'
            % (rel, alt, cap))


for slug, art, how, target, alt, cap in P:
    p = SRC / (slug + '.html')
    s = p.read_text()
    if art in s:
        print('  already placed', art)
        continue
    rel = print_copy(art)
    new = fig(rel, alt, cap)
    if how == 'replace':
        first = True
        for old in target:
            m = re.search(r'<figure class="fl-fig"><img src="\.\./images/%s".*?</figure>' % re.escape(old), s, re.S)
            if not m:
                raise SystemExit('old figure not found: %s in %s' % (old, slug))
            s = s.replace(m.group(0), new if first else '', 1)
            first = False
    else:
        m = re.search(r'<h2 class="fl-h"[^>]*>[^<]*' + re.escape(target) + r'.*?</h2>', s, re.S)
        if not m:
            raise SystemExit('heading not found: %s in %s' % (target, slug))
        s = s[:m.end()] + '\n' + new + s[m.end():]
    p.write_text(s)
    print('  placed', art, '->', slug)

# headings that named the replaced web figures (renamed to match the new art; the orphan one removed)
HEADS = [('wgmr-typhoon-disaster-preparedness-dialysis', '<h3 class="fl-h3">PAGASA Typhoon Signal Levels and Preparation Actions</h3>', '<h3 class="fl-h3">My Dialysis Go-Bag</h3>'),
         ('wgmr-typhoon-disaster-preparedness-dialysis', '<h3 class="fl-h3">Dialysis Go-Bag Contents and During-Typhoon Protocol</h3>\n', ''),
         ('wgmr-typhoon-disaster-preparedness-dialysis', '<h3 class="fl-h3">Missed Dialysis Decision Tree</h3>', '<h3 class="fl-h3">If You Miss Dialysis</h3>'),
         ('wgmr-viral-infections-vaccinations-ckd', '<h3 class="fl-h3">Vaccine Seroconversion Rates Decline as CKD Progresses</h3>', '<h3 class="fl-h3">Vaccinate Early</h3>'),
         ('wgmr-viral-infections-vaccinations-ckd', '<h3 class="fl-h3">Dialysis Unit Coinfection Protocol</h3>', '<h3 class="fl-h3">Bloodborne Viruses and Machine Assignment</h3>')]
for slug, a, b in HEADS:
    p = SRC / (slug + '.html')
    s = p.read_text()
    if a in s:
        p.write_text(s.replace(a, b, 1))
        print('  heading fixed in', slug)

# keep each figure's own heading with it: fold an <h3> that sits right before one of our 174 mm figures into the
# figure, so the engine never leaves the heading alone at a page bottom (the figure then floats as one block)
for slug in sorted({x[0] for x in P} | {'wgmr-lab-to-action-guide'}):
    p = SRC / (slug + '.html')
    s = p.read_text()
    s2 = re.sub(r'<h3 class="fl-h3">([^<]*)</h3>\s*<figure class="(fl-fig[^"]*)">',
                r'<figure class="\2"><div class="fl-h3" style="margin-top:0">\1</div>', s)
    if s2 != s:
        p.write_text(s2)
        print('  heading folded into figure in', slug)

# figures that left a half-empty page where they stood: move each to just before the next <h2> (end of its section)
DEFER = {'wgmr-typhoon-disaster-preparedness-dialysis': ['handout-typhoon-dialysis-go-bag'],
         'wgmr-viral-infections-vaccinations-ckd': ['handout-vaccines-work-better-early', 'live-vs-nonlive-vaccine-ckd-safety', 'pre-transplant-vaccination-checklist-ckd*2']}
for slug, arts in DEFER.items():
    p = SRC / (slug + '.html')
    s = p.read_text()
    for spec in arts:
      art, times = (spec.split('*') + ['1'])[:2]
      for _pass in range(int(times)):
        done = len(re.findall(r'%s\.(?:jpg|webp|png)[^\n]*</figure>\n<!-- deferred -->' % re.escape(art), s)) + s.count('<!-- deferred:%s:%d -->' % (art, _pass + 1))
        if s.count('<!-- deferred:%s:%d -->' % (art, _pass + 1)):
            continue
        m = re.search(r'<figure class="fl-fig[^"]*">(?:(?!</figure>).)*?/%s\.(?:jpg|webp|png).*?</figure>\n?' % re.escape(art), s, re.S)
        if not m or (int(times) == 1 and s[m.end():].lstrip().startswith('<!-- deferred')):
            continue
        s = s[:m.end()] + re.sub(r'^\s*<!-- deferred[^>]*-->\n?', '', s[m.end():], count=1)
        m = re.search(r'<figure class="fl-fig[^"]*">(?:(?!</figure>).)*?/%s\.(?:jpg|webp|png).*?</figure>\n?' % re.escape(art), s, re.S)
        fig = m.group(0)
        rest = s[m.end():]
        # skip the h2 that may follow directly, then go to the next h2 after some content
        h = [x.start() for x in re.finditer(r'<h2 class="fl-h"', rest)]
        k = next((i for i in h if i > 0 and rest[:i].count('<div class="fl-call') + rest[:i].count('<table') >= 2), None)
        if k is None:
            continue
        s = s[:m.start()] + rest[:k] + fig.rstrip('\n') + ('\n<!-- deferred -->\n' if int(times) == 1 else '\n<!-- deferred:%s:%d -->\n' % (art, _pass + 1)) + rest[k:]
        print('  deferred', art, 'in', slug)
    p.write_text(s)
