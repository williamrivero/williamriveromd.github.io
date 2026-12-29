"""Watch page, share card and Videos-page card for the Taglish fluid limits Reel (Dec 29 2026), cloned from watch/cibus-reel.html
via ../kidney-kitchen/reels/reel_pages.py. Voice: ElevenLabs Paolo (Creator plan). Content: handout rcm-how-much-can-i-drink-tl.
Usage: python3 tools/academy/explainers/fluid-limits/reel_page.py (repo root as cwd), then tools/watch/landing_composition.py."""
import re, json, html, hashlib, subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont
R = Path('.').resolve(); SITE = 'https://renalcarematters.com'
SRC = (R / 'watch/cibus-reel.html').read_text()
KK = R / 'tools/academy/explainers/fluid-limits'
FONT = str(R / 'assets/fonts/inter-pdf') if False else None
def dur(p): s = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(p)], capture_output=True, text=True).stdout); return int(round(s))
def vhash(p): return hashlib.sha1(p.read_bytes()).hexdigest()[:10]
PAGES = [
 dict(slug='fluid-limits-reel', title='Gaano karami ang puwede kong inumin? (Taglish Reel)',
      desc='A Taglish Reel for people on dialysis with a fluid limit: what counts as fluid (coffee, soup, ice, water for medicines), why salty food makes you thirsty, and the pitcher method. Ask your dialysis team for your own limit.',
      lead='A one-minute Taglish Reel on living with a fluid limit on dialysis, from our handout Gaano Karami ang Puwede Kong Inumin? For education only; your dialysis team sets your limit. The voice is AI-generated. Free.',
      text='May fluid limit ka ba sa dialysis? Binibilang din ang kape, sabaw at yelo. Panoorin ang Reel:'),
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
    P['file'] = P['slug']; P['script'] = 'script.txt'
    mp4 = R / f"videos/handouts/{P['file']}.mp4"; jpg = R / f"videos/handouts/{P['file']}.jpg"; v = vhash(mp4); d = dur(mp4)
    tmp = R / f"images/og/watch/{P['slug']}.jpg"; card(jpg, R / 'videos/handouts/handouts-explainer.jpg', d, tmp)
    oh = hashlib.sha1(tmp.read_bytes()).hexdigest()[:10]; og = f"{P['slug']}.{oh}.jpg"
    for old in tmp.parent.glob(f"{P['slug']}.*"):
        if re.fullmatch(re.escape(P['slug']) + r'\.[0-9a-f]{10}\.(jpg|webp)', old.name) and oh not in old.name: old.unlink()
    tmp.rename(tmp.parent / og); Image.open(tmp.parent / og).save(tmp.parent / f"{P['slug']}.{oh}.webp", 'WEBP', quality=82, method=6)
    url = f"{SITE}/watch/{P['slug']}"; vid = f"/videos/handouts/{P['file']}.mp4?v={v}"; pos = f"/videos/handouts/{P['file']}.jpg?v={v}"
    tr = ' '.join(l.split('|', 1)[1] for l in (KK / P['script']).read_text().strip().split('\n')); s = SRC
    T, D, L = P['title'], P['desc'], P['lead']; full = P['text'] + ' ' + url
    s = s.replace('Cibus in under a minute (Reel)', html.escape(T, quote=False))
    s = s.replace('A one-minute vertical Reel: Cibus, the free Food Label Scanner, reads a food label on your phone and judges it against one patient’s kidney targets for one meal.', html.escape(D, quote=False))
    s = s.replace(f'{SITE}/watch/cibus-reel', url).replace('cibus-reel.196b570420.jpg', og)
    s = s.replace('/videos/tools/cibus-reel-60s.mp4?v=a0d86d61c2', vid).replace('/videos/tools/cibus-reel-60s.jpg?v=a0d86d61c2', pos)
    s = s.replace('renalcarematters-cibus-reel-60s.mp4', f"renalcarematters-{P['file']}.mp4")
    s = s.replace('"duration": "PT58S"', f'"duration": "PT{d // 60}M{d % 60}S"' if d >= 60 else f'"duration": "PT{d}S"')
    s = s.replace('"inLanguage": "en"', '"inLanguage": "fil"')
    s = re.sub(r'"uploadDate": "[^"]*"', '"uploadDate": "2026-12-29T22:50:00+08:00"', s)
    s = re.sub(r'"transcript": "[^"]*"', '"transcript": ' + json.dumps(tr, ensure_ascii=False), s)
    s = s.replace('Reel · 0:58', f'Reel · {d // 60}:{d % 60:02d}')
    s = re.sub(r'<p class="w-lead">.*?</p>', '<p class="w-lead">' + html.escape(L, quote=False) + '</p>', s, count=1)
    s = re.sub(r'data-text="[^"]*"', 'data-text="' + html.escape(full) + '"', s)
    s = re.sub(r'(<textarea id="w-msg-text"[^>]*>).*?(</textarea>)', lambda m: m.group(1) + html.escape(full, quote=False) + m.group(2), s, flags=re.S)
    s = s.replace('<a class="btn btn-main" href="/guides/ckd-label-scanner">Open Cibus &rarr;</a>', '<a class="btn btn-main" href="/handouts/how-much-can-i-drink-tl">Open the handout &rarr;</a>')
    s = re.sub(r'(<details class="w-tr"><summary>Read the transcript</summary><p>).*?(</p>)', lambda m: m.group(1) + html.escape(tr) + m.group(2), s, count=1, flags=re.S)
    left = [l for l in re.findall(r'.{0,60}[Cc]ibus.{0,60}', s)]
    assert not left, left[:5]
    (R / f"watch/{P['slug']}.html").write_text(s); print(P['slug'], d, og, v)
    # Videos page: card at the end of the Handouts group, once, plus the ItemList entry
    p = R / 'watch/index.html'; ix = p.read_text(); mm = f'{d // 60}:{d % 60:02d}'; E = html.escape
    if f'href="/watch/{P["slug"]}"' not in ix:
        b = ix.index('</div></section>', ix.index('data-xpl-src="/videos/handouts/insulin-injection-explainer.mp4'))
        c = (f'<div class="xpl vi-card" style="--xpl-ac:#0e4a50;--xpl-ac-d:#8fd3d8"><a class="xpl-thumb" href="/watch/{P["slug"]}" data-xpl-src="{vid}" data-xpl-title="{E(T)}" '
             f'aria-label="Play the video: {E(T)}, {mm}"><img src="/images/og/watch/{P["slug"]}.{oh}.webp" alt="" width="1200" height="630" loading="lazy" decoding="async">'
             f'<span class="xpl-play" aria-hidden="true"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l11-6.5z"/></svg></span><span class="xpl-dur" aria-hidden="true">{mm}</span></a>'
             f'<div class="vi-body"><h3>{E(T)}</h3><p class="vi-d">{E(D)}</p><div class="vi-acts"><a href="/handouts/how-much-can-i-drink-tl">Open the handout &rarr;</a>'
             f'<a href="/watch/{P["slug"]}">Video page</a><button type="button" class="vi-share" data-url="{url}" data-title="{E(T)}" data-text="{E(P["text"])}" aria-label="Share the link to this video page">'
             '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="M8.6 13.5l6.8 4M15.4 6.5l-6.8 4"/></svg><span>Share link</span></button></div></div></div>')
        ix = ix[:b] + c + ix[b:]
        items = re.findall(r'\{"@type": "ListItem", "position": \d+, "url": "([^"]+)"\}', ix)
        k = next(i for i, u in enumerate(items) if u.endswith('/watch/insulin-injection')); items.insert(k + 1, url)
        ix = re.sub(r'\{"@type": "ListItem", "position": \d+, "url": "[^"]+"\}(, \{"@type": "ListItem", "position": \d+, "url": "[^"]+"\})*',
                    lambda m: ', '.join(json.dumps({'@type': 'ListItem', 'position': i + 1, 'url': u}) for i, u in enumerate(items)), ix, count=1)
        p.write_text(ix); print('index card added', len(items))
