#!/usr/bin/env python3
"""Put the three Taglish injection videos (EPO, insulin pen, semaglutide/tirzepatide pen; Jan 2 2027) on /watch/ and their own
pages WITHOUT a full rebuild: the other watch pages and the Videos page carry later hand-applied parts (Reels, footer, teaching
videos) that build_watch_pages.py would drop. Data: VIDEOS/SHARE in tools/academy/explainers/build_watch_pages.py and
VIDEOS in explainer_embed.py. Idempotent. Then run tools/watch/landing_composition.py and patch_theme_modes.py.
    python3 tools/watch/patch_injection_videos.py   (repo root)"""
import json, re, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(R), str(R / "tools/academy/explainers"), str(R / "tools/watch")]
import build_watch_pages as b
import explainer_embed as xe
NAMES = ["epo-injection", "insulin-injection", "glp1-injection"]
V = {v["name"]: v for v in b.VIDEOS}
E = b.html.escape
NEW_DATE = "2027-01-02T18:00:00+08:00"
b.upload_date = lambda v: NEW_DATE
durs = {}
base = (R / "watch/insulin-injection.html").read_text(encoding="utf-8")
HEAD = re.compile(r"<title>.*?<script type=\"application/ld\+json\">.*?</script>", re.S)
BODY = re.compile(r"<section class=\"w-hero\">.*?</main>", re.S)
for n in NAMES:
    v = V[n]; durs[n] = d = b.duration(R / v["video"].lstrip("/"))
    assert xe.VIDEOS[n][3] == d, (n, d)
    b.card(v, d, R / f"images/og/watch/{n}.jpg"); b.finish_card(n)
    new = b.watch_page(v, d)
    p = R / f"watch/{n}.html"
    old = p.read_text(encoding="utf-8") if p.exists() else base
    for rx in (HEAD, BODY):
        assert len(rx.findall(old)) == 1 and len(rx.findall(new)) == 1, n
        old = rx.sub(lambda m: rx.search(new).group(0), old)
    p.write_text(old, encoding="utf-8"); print(p.name, d)


def vcard(n):
    v, (src, short, _, d, ac, acd) = V[n], xe.VIDEOS[n]
    return (f'<div class="xpl vi-card" style="--xpl-ac:{ac};--xpl-ac-d:{acd}"><a class="xpl-thumb" href="/watch/{n}" data-xpl-src="{xe.media_url(n, src)}" '
            f'data-xpl-captions="{xe.media_url(n, v["captions"])}" data-xpl-title="{E(short)}" aria-label="Play the video: {E(short)}, {d}">'
            f'<img src="{xe.media_url(n, "/" + v["poster"])}" alt="" width="1280" height="720" loading="lazy" decoding="async">'
            f'<span class="xpl-play" aria-hidden="true">{xe.PLAY_SVG}</span><span class="xpl-dur" aria-hidden="true">{d}</span></a>'
            f'<div class="vi-body"><h3>{E(short)}</h3><p class="vi-d">{E(v["desc"])}</p><div class="vi-acts"><a href="{v["tool"]}">{E(v["tool_label"])} &rarr;</a>'
            f'<a href="/watch/{n}">Video page</a><button type="button" class="vi-share" data-url="{b.SITE}/watch/{n}" data-title="{E(v["title"])}" '
            f'data-text="{E(b.share_text(v, d))}" aria-label="Share the link to this video page">{xe.SHARE_SVG}<span>Share link</span></button></div></div></div>')


p = R / "watch/index.html"; s = p.read_text(encoding="utf-8")
CARD = lambda n: re.compile(r'<div class="xpl vi-card"[^>]*><a class="xpl-thumb" href="/watch/' + re.escape(n) + r'" data-xpl-src.*?</button></div></div></div>', re.S)
for n in NAMES:
    c = vcard(n); rx = CARD(n); k = len(rx.findall(s)); assert k <= 1, (n, k)
    if k: s = rx.sub(lambda m: c, s)
    else:
        prev = CARD(NAMES[NAMES.index(n) - 1]).search(s); s = s[:prev.end()] + c + s[prev.end():]
desc = next(g for t, g, ns in b.GROUPS if "epo-injection" in ns)
s = s.replace("and how to inject EPO and insulin at home, step by step.", desc.split("handouts, ", 1)[1])
LI = r'\{"@type": "ListItem", "position": \d+, "url": "([^"]+)"\}'
items = re.findall(LI, s); u = f"{b.SITE}/watch/glp1-injection"
if u not in items:
    items.insert(items.index(f"{b.SITE}/watch/insulin-injection") + 1, u)
    s = re.sub(r'\{"@type": "ListItem", "position": \d+, "url": "[^"]+"\}(, \{"@type": "ListItem", "position": \d+, "url": "[^"]+"\})*',
               lambda m: ", ".join(json.dumps({"@type": "ListItem", "position": i + 1, "url": x}) for i, x in enumerate(items)), s, count=1)
p.write_text(s, encoding="utf-8"); print("watch/index.html", len(items), "listed")
