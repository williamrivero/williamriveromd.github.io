"""Watch pages + share cards for the five Taglish Kidney Kitchen Reels (Dec 23 2026; replaced the two Dec 21 Reels; cloned from nutrition-rx/reel_pages.py), cloned from watch/cibus-reel.html (the Reel
page pattern; Reels are not in build_watch_pages.py). Usage: python3 reel_pages.py (repo root as cwd)."""
import re, json, html, hashlib, subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont
R = Path('.').resolve(); SITE = 'https://renalcarematters.com'
SRC = (R / 'watch/cibus-reel.html').read_text()
KK = R / 'tools/academy/explainers/kidney-kitchen/reels'
FONT = str(R / 'assets/fonts/inter-pdf') if False else None
def dur(p): s = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(p)], capture_output=True, text=True).stdout); return int(round(s))
def vhash(p): return hashlib.sha1(p.read_bytes()).hexdigest()[:10]
PAGES = [
 dict(slug='kidney-kitchen-reel-sinigang', title='Puwede pa ang sinigang (Kidney Kitchen Reel)',
      desc='A Taglish Reel: sinigang for kidney disease, with fresh sampalok instead of a salty mix, about 100 g of vegetables per plate and 2 to 3 tablespoons of broth on dialysis.',
      lead='A 24-second Taglish Reel from the Kidney Kitchen: how to keep sinigang on the table with CKD. Every number comes from our sinigang recipe. Free.',
      text='May CKD ka? Puwede pa ang sinigang. Watch the Reel:'),
 dict(slug='kidney-kitchen-reel-patis', title='1 kutsarang patis = 1,413 mg sodium (Kidney Kitchen Reel)',
      desc='A Taglish Reel: one tablespoon of patis has 1,413 mg of sodium, and one reduced-sodium soy sauce has about 7 times the potassium. Read the label and ask your doctor.',
      lead='A Taglish Reel from the Kidney Kitchen lesson Flavor without the salt: patis, low-sodium soy sauce and potassium chloride. Free.',
      text='Isang kutsarang patis = 1,413 mg sodium. Watch the Reel:'),
 dict(slug='kidney-kitchen-reel-ulam365', title='365 ulam, isa bawat araw (Kidney Kitchen Reel)',
      desc='A Taglish Reel: 365 kidney-friendly Filipino and international dishes, one pot with three plate sizes, market prices, Cook mode and a grocery list. Free, in English and Tagalog.',
      lead='A Taglish Reel tour of the Kidney Kitchen: 365 recipes for people with kidney disease, before dialysis and on dialysis. Free.',
      text='365 ulam para sa may sakit sa bato, libre. Watch the Reel:'),
 dict(slug='kidney-kitchen-reel-palad', title='Palad mo ang sukatan (Kidney Kitchen Reel)',
      desc='A Taglish Reel: one palm is about 85 g of cooked meat, chicken or fish; our steamed fish uses 35 g on the pre-dialysis plate and 80 g on the dialysis plate. Ask your doctor and dietitian for your amount.',
      lead='A Taglish Reel from the Kidney Kitchen lesson Portions and protein. Free.',
      text='Palad mo ang sukatan. Watch the Reel:'),
 dict(slug='kidney-kitchen-reel-score', title='Anong score ng ulam mo? (Kidney Kitchen Reel)',
      desc='A Taglish Reel: the My Kidney-fit Score grades each recipe A to E for your kidney profile (our own estimate, not a clinical test), with sugar and carb flags for diabetes.',
      lead='A Taglish Reel about the My Kidney-fit Score in the Kidney Kitchen, shown with a made-up sample profile. Free.',
      text='Anong score ng ulam mo? Watch the Reel:'),
 dict(slug='kidney-kitchen-reel-bagoong', title='Love your bagoong? Try this (Kidney Kitchen Reel)',
      desc='A Taglish Reel: one tablespoon of bagoong alamang has 703 mg of sodium. Try dried alamang soaked, boiled and sauteed without patis or salt: about 75 mg or less per tablespoon, about 90% less sodium.',
      lead='A Taglish Reel from the Kidney Kitchen lesson Flavor without the salt. Every number comes from the lesson (DOST-FNRI food composition tables). Free.',
      text='Love your bagoong? Try this. Watch the Reel:'),
]
def card(poster, bgposter, d, out):
    w, h = 1200, 630
    bg = Image.open(bgposter).convert('RGB').resize((w, round(w * 9 / 16)), Image.LANCZOS).crop((0, 0, w, h)).filter(ImageFilter.GaussianBlur(18))
    bg = Image.blend(bg, Image.new('RGB', (w, h), (8, 16, 30)), 0.45)
    p = Image.open(poster).convert('RGB'); ph = 590; p = p.resize((round(p.width * ph / p.height), ph), Image.LANCZOS)
    x0 = (w - p.width) // 2; bg.paste(p, (x0, 20))
    d0 = ImageDraw.Draw(bg, 'RGBA'); d0.rounded_rectangle((x0 - 2, 18, x0 + p.width + 2, 20 + ph + 2), radius=8, outline=(255, 255, 255, 200), width=3)
    cx, cy, r = w // 2, h // 2, 70
    d0.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(255, 255, 255, 235)); t = r * .62
    d0.polygon([(cx - t * .45, cy - t * .75), (cx - t * .45, cy + t * .75), (cx + t * .85, cy)], fill=(14, 74, 80, 255))
    f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 30)
    lab = f'Reel · {d // 60}:{d % 60:02d}'; tw = d0.textlength(lab, font=f)
    d0.rounded_rectangle((w - tw - 64, h - 74, w - 24, h - 24), radius=14, fill=(15, 23, 42, 225)); d0.text((w - tw - 44, h - 68), lab, font=f, fill='white')
    f2 = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 24); lab2 = 'Watch on renalcarematters.com'
    d0.rounded_rectangle((24, h - 74, 24 + d0.textlength(lab2, font=f2) + 32, h - 24), radius=14, fill=(14, 74, 80, 235)); d0.text((40, h - 66), lab2, font=f2, fill='white')
    bg.save(out, 'JPEG', quality=86, optimize=True, progressive=True)
for P in PAGES:
    P['file'] = P['slug']; P['script'] = 'script-' + P['slug'].rsplit('-', 1)[1] + '.txt'
    mp4 = R / f"videos/tools/{P['file']}.mp4"; jpg = R / f"videos/tools/{P['file']}.jpg"; v = vhash(mp4); d = dur(mp4)
    tmp = R / f"images/og/watch/{P['slug']}.jpg"; card(jpg, R / 'videos/tools/kidney-kitchen-explainer.jpg', d, tmp)
    oh = hashlib.sha1(tmp.read_bytes()).hexdigest()[:10]; og = f"{P['slug']}.{oh}.jpg"
    for old in tmp.parent.glob(f"{P['slug']}.*"):
        if re.fullmatch(re.escape(P['slug']) + r'\.[0-9a-f]{10}\.(jpg|webp)', old.name) and oh not in old.name: old.unlink()
    tmp.rename(tmp.parent / og); Image.open(tmp.parent / og).save(tmp.parent / f"{P['slug']}.{oh}.webp", 'WEBP', quality=82, method=6)
    url = f"{SITE}/watch/{P['slug']}"; vid = f"/videos/tools/{P['file']}.mp4?v={v}"; pos = f"/videos/tools/{P['file']}.jpg?v={v}"
    tr = ' '.join((KK / P['script']).read_text().split()); s = SRC
    T, D, L = P['title'], P['desc'], P['lead']; full = P['text'] + ' ' + url
    s = s.replace('Cibus in under a minute (Reel)', html.escape(T, quote=False))
    s = s.replace('A one-minute vertical Reel: Cibus, the free Food Label Scanner, reads a food label on your phone and judges it against one patient’s kidney targets for one meal.', html.escape(D, quote=False))
    s = s.replace(f'{SITE}/watch/cibus-reel', url).replace('cibus-reel.196b570420.jpg', og)
    s = s.replace('/videos/tools/cibus-reel-60s.mp4?v=a0d86d61c2', vid).replace('/videos/tools/cibus-reel-60s.jpg?v=a0d86d61c2', pos)
    s = s.replace('renalcarematters-cibus-reel-60s.mp4', f"renalcarematters-{P['file']}.mp4")
    s = s.replace('"duration": "PT58S"', f'"duration": "PT{d // 60}M{d % 60}S"' if d >= 60 else f'"duration": "PT{d}S"')
    s = s.replace('"inLanguage": "en"', '"inLanguage": "fil"')
    s = re.sub(r'"uploadDate": "[^"]*"', '"uploadDate": "2026-12-23T09:30:00+08:00"', s)
    s = re.sub(r'"transcript": "[^"]*"', '"transcript": ' + json.dumps(tr, ensure_ascii=False), s)
    s = s.replace('Reel · 0:58', f'Reel · {d // 60}:{d % 60:02d}')
    s = re.sub(r'<p class="w-lead">.*?</p>', '<p class="w-lead">' + html.escape(L, quote=False) + '</p>', s, count=1)
    s = re.sub(r'data-text="[^"]*"', 'data-text="' + html.escape(full) + '"', s)
    s = re.sub(r'(<textarea id="w-msg-text"[^>]*>).*?(</textarea>)', lambda m: m.group(1) + html.escape(full, quote=False) + m.group(2), s, flags=re.S)
    s = s.replace('<a class="btn btn-main" href="/guides/ckd-label-scanner">Open Cibus &rarr;</a>', '<a class="btn btn-main" href="/kidney-kitchen/">Open the Kidney Kitchen &rarr;</a>')
    s = re.sub(r'(<details class="w-tr"><summary>Read the transcript</summary><p>).*?(</p>)', lambda m: m.group(1) + html.escape(tr) + m.group(2), s, count=1, flags=re.S)
    left = [l for l in re.findall(r'.{0,60}[Cc]ibus.{0,60}', s)]
    assert not left, left[:5]
    (R / f"watch/{P['slug']}.html").write_text(s); print(P['slug'], d, og, v)
