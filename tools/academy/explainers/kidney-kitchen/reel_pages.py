"""Watch pages + share cards for the two Kidney Kitchen Reels (Dec 21 2026; cloned from nutrition-rx/reel_pages.py), cloned from watch/cibus-reel.html (the Reel
page pattern; Reels are not in build_watch_pages.py). Usage: python3 reel_pages.py (repo root as cwd)."""
import re, json, html, hashlib, subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont
R = Path('.').resolve(); SITE = 'https://renalcarematters.com'
SRC = (R / 'watch/cibus-reel.html').read_text()
KK = R / 'tools/academy/explainers/kidney-kitchen'
FONT = str(R / 'assets/fonts/inter-pdf') if False else None
def dur(p): s = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(p)], capture_output=True, text=True).stdout); return int(round(s))
def vhash(p): return hashlib.sha1(p.read_bytes()).hexdigest()[:10]
PAGES = [
 dict(slug='kidney-kitchen-reel', file='kidney-kitchen-reel', script='script-reel.txt', title='The Kidney Kitchen in under a minute (Reel)',
      desc='A vertical Reel: the free Kidney Kitchen has 200 kidney-friendly Filipino and international recipes, a label for your own plate, a weekly plan and a grocery list.',
      lead='A short vertical cut of the Kidney Kitchen explainer, made for Facebook and Instagram Reels: your kidney profile, the My Kidney-fit Score (our own estimate), the plate label, Cook mode and Plan my week. Free.',
      text='200 kidney-friendly recipes with a label for your own plate, a weekly plan and a grocery list, free. Watch the Reel:'),
 dict(slug='kidney-kitchen-reel-captions', file='kidney-kitchen-reel-captions', script='script-reel2.txt', title='The Kidney Kitchen: a captioned Reel',
      desc='A captioned vertical Reel with voice and music: 200 kidney-friendly recipes, the label for your plate, rice swaps, Cook mode, Plan my week and the grocery list.',
      lead='A screen-led vertical Reel with voice, large captions and original music, for Facebook and Instagram: the Kidney Kitchen from the kidney profile to the grocery list. Free.',
      text='Cooking for kidney disease? 200 recipes, a label for your plate, rice swaps and a weekly grocery list, free. Watch the Reel:'),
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
    s = re.sub(r'"uploadDate": "[^"]*"', '"uploadDate": "2026-12-21T09:00:00+08:00"', s)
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
