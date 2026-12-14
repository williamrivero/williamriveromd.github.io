"""Watch page + share card + Videos-page card for the Med Scheduler Reel (Dec 14 2026), cloned from watch/cibus-reel.html
via ../nutrition-rx/reel_pages.py's pattern. Usage: python3 tools/academy/explainers/med-scheduler/reel_page.py (repo root as cwd)."""
import re, json, html, hashlib, subprocess, importlib.util
from pathlib import Path
from PIL import Image
R = Path('.').resolve(); SITE = 'https://renalcarematters.com'
spec = importlib.util.spec_from_file_location('nrp_card', R / 'tools/academy/explainers/nutrition-rx/reel_pages.py')
src = spec.loader.get_source('nrp_card'); card_src = src[src.index('def card('):src.index('for P in PAGES')]
ns = {'Image': Image}; exec('from PIL import Image, ImageDraw, ImageFilter, ImageFont\n' + card_src, ns); card = ns['card']
SRC = (R / 'watch/cibus-reel.html').read_text()
LINES = [l.split('|', 1)[1] for l in (R / 'tools/academy/explainers/med-scheduler/reel.txt').read_text().strip().split('\n')]
slug, file = 'med-scheduler-reel', 'med-scheduler-reel'
T = 'The Med Scheduler in one minute (Reel)'
D = 'A one-minute vertical Reel: drop in a prescription, check each medicine, get one clear timetable around meals and dialysis days, and phone alarms that last as long as the supply.'
L = 'A one-minute vertical Reel of the Med Scheduler, made for Facebook and Instagram Reels: the prescription PDF or photo, the check step, dialysis days, and the Medication Reminder. Free in Dosis, the Drug Index.'
TXT = 'Six medicines and dialysis three times a week? Turn the prescription into one clear timetable, with phone alarms, in the free Med Scheduler. Watch the 1-minute Reel:'
mp4 = R / f'videos/dosis/{file}.mp4'; jpg = R / f'videos/dosis/{file}.jpg'
v = hashlib.sha1(mp4.read_bytes()).hexdigest()[:10]
d = int(round(float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(mp4)], capture_output=True, text=True).stdout)))
tmp = R / f'images/og/watch/{slug}.jpg'; card(jpg, R / 'videos/dosis/med-scheduler-explainer.jpg', d, tmp)
oh = hashlib.sha1(tmp.read_bytes()).hexdigest()[:10]; og = f'{slug}.{oh}.jpg'
for old in tmp.parent.glob(f'{slug}.*'):
    if re.fullmatch(re.escape(slug) + r'\.[0-9a-f]{10}\.(jpg|webp)', old.name) and oh not in old.name: old.unlink()
tmp.rename(tmp.parent / og); Image.open(tmp.parent / og).save(tmp.parent / f'{slug}.{oh}.webp', 'WEBP', quality=82, method=6)
url = f'{SITE}/watch/{slug}'; vid = f'/videos/dosis/{file}.mp4?v={v}'; pos = f'/videos/dosis/{file}.jpg?v={v}'
tr = ' '.join(LINES); s = SRC; full = TXT + ' ' + url; mm = f'{d // 60}:{d % 60:02d}'
s = s.replace('Cibus in under a minute (Reel)', html.escape(T, quote=False))
s = s.replace('A one-minute vertical Reel: Cibus, the free Food Label Scanner, reads a food label on your phone and judges it against one patient’s kidney targets for one meal.', html.escape(D, quote=False))
s = s.replace(f'{SITE}/watch/cibus-reel', url).replace('cibus-reel.196b570420.jpg', og)
s = s.replace('/videos/tools/cibus-reel-60s.mp4?v=a0d86d61c2', vid).replace('/videos/tools/cibus-reel-60s.jpg?v=a0d86d61c2', pos)
s = s.replace('renalcarematters-cibus-reel-60s.mp4', f'renalcarematters-{file}.mp4')
s = s.replace('"duration": "PT58S"', f'"duration": "PT{d // 60}M{d % 60}S"' if d >= 60 else f'"duration": "PT{d}S"')
s = re.sub(r'"uploadDate": "[^"]*"', '"uploadDate": "2026-12-14T16:30:00+08:00"', s)
s = re.sub(r'"transcript": "[^"]*"', '"transcript": ' + json.dumps(tr, ensure_ascii=False), s)
s = s.replace('Reel · 0:58', f'Reel · {mm}')
s = re.sub(r'<p class="w-lead">.*?</p>', '<p class="w-lead">' + html.escape(L, quote=False) + '</p>', s, count=1)
s = re.sub(r'data-text="[^"]*"', 'data-text="' + html.escape(full) + '"', s)
s = re.sub(r'(<textarea id="w-msg-text"[^>]*>).*?(</textarea>)', lambda m: m.group(1) + html.escape(full, quote=False) + m.group(2), s, flags=re.S)
s = s.replace('<a class="btn btn-main" href="/guides/ckd-label-scanner">Open Cibus &rarr;</a>', '<a class="btn btn-main" href="/drugs/med-scheduler">Open the Med Scheduler &rarr;</a>')
s = re.sub(r'(<details class="w-tr"><summary>Read the transcript</summary><p>).*?(</p>)', lambda m: m.group(1) + html.escape(tr) + m.group(2), s, count=1, flags=re.S)
left = re.findall(r'.{0,60}[Cc]ibus.{0,60}', s); assert not left, left[:5]
(R / f'watch/{slug}.html').write_text(s); print(slug, d, og, v)
# Videos page: a card right after the Med Scheduler explainer card (Drug Index and Dosis group), once
p = R / 'watch/index.html'; ix = p.read_text()
if f'href="/watch/{slug}"' not in ix:
    i = ix.index('data-xpl-src="/videos/dosis/med-scheduler-explainer.mp4'); b = ix.find('<div class="xpl vi-card"', i)
    if b < 0 or b > ix.find('</section>', i): b = ix.find('</div></section>', i)
    c = (f'<div class="xpl vi-card" style="--xpl-ac:#0e4a50;--xpl-ac-d:#8fd3d8"><a class="xpl-thumb" href="/watch/{slug}" data-xpl-src="{vid}" data-xpl-title="{html.escape(T)}" '
         f'aria-label="Play the video: {html.escape(T)}, {mm}"><img src="/images/og/watch/{slug}.{oh}.webp" alt="" width="1200" height="630" loading="lazy" decoding="async">'
         f'<span class="xpl-play" aria-hidden="true"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l11-6.5z"/></svg></span><span class="xpl-dur" aria-hidden="true">{mm}</span></a>'
         f'<div class="vi-body"><h3>{html.escape(T)}</h3><p class="vi-d">{html.escape(D)}</p><div class="vi-acts"><a href="/drugs/med-scheduler">Open the Med Scheduler &rarr;</a>'
         f'<a href="/watch/{slug}">Video page</a><button type="button" class="vi-share" data-url="{url}" data-title="{html.escape(T)}" data-text="{html.escape(TXT)}" aria-label="Share the link to this video page">'
         '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="M8.6 13.5l6.8 4M15.4 6.5l-6.8 4"/></svg><span>Share link</span></button></div></div></div>')
    ix = ix[:b] + c + ix[b:]
    p.write_text(ix); print('index card added')
