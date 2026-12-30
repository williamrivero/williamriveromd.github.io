#!/usr/bin/env python3
"""RCM landing composition for the Videos page, /watch/ (Dec 7 2026, Dr. Rivero: "apply RCM Landing composition").

The same family as the Journal Club, Renal Rounds and Atlas landings: a dark hero with an eyebrow, the title, a reel that
walks through the video groups (prev / pause / next), the lead, two actions and a meta line, and a right-hand visual
panel; then count tiles (all videos, the group on the reel, minutes in all) and three "start here" scenarios. The video
library below (the groups of cards in <main>) is unchanged and stays the single source of truth: everything here is read
from those cards, so a rebuild of watch/index.html by build_watch_pages.py and this script always agree.

Right panel = "screening room": one screen that shows each explainer's own poster with a slow Ken Burns push-in while a
progress bar fills, then cross-fades to the next video, with the group, title, length and an "Up next" queue under it.
The screen is an .xpl-thumb, so a tap plays that video in the shared video lightbox (explainer_embed.py); with no
JavaScript it is a link to the video page. Motion is transform/opacity only and is driven by CSS, so it stops for
reduced motion, Dim, E-paper, data saver, "Pause hero effects" (.rcm-fx-still from rcm-hero-effects.js), the panel's
own Pause button, hover and keyboard focus. Print shows the first poster and the queue as a plain list.

    python3 tools/watch/landing_composition.py           # patch watch/index.html in place (idempotent)
    python3 tools/watch/landing_composition.py --check   # exit 1 when the page would change

build_watch_pages.py calls apply() after writing the page, so a rebuild keeps the composition.
"""
import hashlib
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PAGE = ROOT / "watch" / "index.html"
START = "<!-- WL-COMPOSITION-START -->"
END = "<!-- WL-COMPOSITION-END -->"
ASSETS_RE = re.compile(r"<!-- WL-COMPOSITION-ASSETS -->.*?<!-- /WL-COMPOSITION-ASSETS -->", re.S)
E = lambda v: html.escape(str(v), quote=True)

# Reel labels for groups whose full heading is too long for the hero (heading text -> short label).
SHORT = {
    "Guides, the Journal Club, Renal Rounds, Physiology and the Atlas": "Guides, Journal Club, Rounds, Physiology & Atlas",
    "Handouts and medicines at home": "Handouts & medicines at home",
}

# "Start here" scenarios: (question, text, video whose group the link opens, link text).
SCENARIOS = [
    ("New to the site?", "Start with the tour of the Guides, then learn to find listed kidney care near you.",
     "guides", "Start with the Guides tour"),
    ("Training a dialysis team?", "See how Academy modules, study tools, team learning paths and the emergency drills work before you assign them.",
     "study-tools", "Watch the Academy videos"),
    ("Helping someone at home?", "Show the printable handouts and the step-by-step EPO and insulin injection videos to a patient or care partner.",
     "epo-injection", "Watch the at-home videos"),
]

PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l11-6.5z"/></svg>'


def _attr(tag, name):
    m = re.search(r'\s' + name + r'="([^"]*)"', tag)
    return html.unescape(m.group(1)) if m else ""


def parse(s):
    """Groups and their video cards, read from the library in <main>."""
    groups = []
    for m in re.finditer(r'<section class="vi-group" aria-labelledby="(g\d+)"><h2 id="g\d+">(.*?)</h2>(.*?)</section>', s, re.S):
        gid, title, rest = m.group(1), html.unescape(m.group(2)), m.group(3)
        d = re.search(r'<p class="vi-gd">(.*?)</p>', rest, re.S)
        vids = []
        for c in re.finditer(r'<div class="xpl vi-card" style="--xpl-ac:([^;]+);--xpl-ac-d:([^"]+)">(<a class="xpl-thumb"[^>]*>)(.*?)</a>'
                             r'<div class="vi-body"><h3>(.*?)</h3><p class="vi-d">.*?</p><div class="vi-acts"><a href="([^"]+)">(.*?) &rarr;</a>', rest, re.S):
            a = c.group(3)
            vids.append(dict(name=_attr(a, "href").rsplit("/", 1)[-1], href=_attr(a, "href"), src=_attr(a, "data-xpl-src"),
                             captions=_attr(a, "data-xpl-captions"), title=html.unescape(c.group(5)),
                             poster=_attr(re.search(r"<img[^>]*>", c.group(4)).group(0), "src"),
                             dur=re.search(r'<span class="xpl-dur"[^>]*>([\d:]+)</span>', c.group(4)).group(1),
                             tool=html.unescape(c.group(6)), tool_label=html.unescape(c.group(7)),
                             ac=c.group(1), acd=c.group(2), group=gid))
        if vids:
            groups.append(dict(id=gid, title=title, label=SHORT.get(title, title),
                               desc=html.unescape(d.group(1)) if d else "", videos=vids))
    return groups


def secs(dur):
    m, s = dur.split(":")
    return int(m) * 60 + int(s)


def screen(groups):
    vids = [v for g in groups for v in g["videos"]]
    gl = {g["id"]: g["label"] for g in groups}
    v = vids[0]
    cap = f' data-xpl-captions="{E(v["captions"])}"' if v["captions"] else ""
    nxt = "".join(
        f'<li><a class="wlsr-q" href="{E(q["href"])}" data-i="{i}"><span class="wlsr-qn" aria-hidden="true">{i + 1:02}</span>'
        f'<span class="wlsr-qt">{E(q["title"])}</span><span class="wlsr-qd">{E(q["dur"])}</span></a></li>'
        for i, q in enumerate(vids[1:4], start=1))
    n, total = len(vids), round(sum(secs(x["dur"]) for x in vids) / 60)
    return f'''<div class="wl-visual wlsr" role="region" aria-label="Now showing: a preview of all {n} videos">
   <div class="wlsr-top"><span>Now showing</span><span id="wlsr-pos">01 / {n:02}</span></div>
   <a class="xpl-thumb wlsr-screen" href="{E(v["href"])}" data-xpl-src="{E(v["src"])}"{cap} data-xpl-title="{E(v["title"])}" aria-label="Play the video: {E(v["title"])}, {E(v["dur"])}">
    <span class="wlsr-frame"><img class="wlsr-img is-on is-kb" src="{E(v["poster"])}" alt="" width="1280" height="720" decoding="async" fetchpriority="high"><img class="wlsr-img wlsr-in" alt="" width="1280" height="720" decoding="async" hidden></span>
    <span class="wlsr-play" aria-hidden="true">{PLAY}</span><span class="wlsr-len" aria-hidden="true">{E(v["dur"])}</span>
    <span class="wlsr-bar" aria-hidden="true"><i></i></span>
   </a>
   <div class="wlsr-info"><p class="wlsr-group" id="wlsr-group">{E(gl[v["group"]])}</p><p class="wlsr-title" id="wlsr-title">{E(v["title"])}</p>
    <p class="wlsr-meta"><span id="wlsr-dur">{E(v["dur"])}</span> · <a id="wlsr-tool" href="{E(v["tool"])}">{E(v["tool_label"])} →</a></p></div>
   <div class="wlsr-next"><p class="wlsr-nh">Up next</p><ol id="wlsr-queue">{nxt}</ol></div>
   <div class="wlsr-foot"><p class="wlsr-note">{n} videos · {total} minutes. Tap the screen to play one here.</p>
    <button type="button" class="wlsr-pause" aria-pressed="false" hidden><svg class="wlsr-i-pause" viewBox="0 0 12 12" aria-hidden="true"><rect x="2" y="1.5" width="3" height="9" rx="1"/><rect x="7" y="1.5" width="3" height="9" rx="1"/></svg><svg class="wlsr-i-play" viewBox="0 0 12 12" aria-hidden="true"><path d="M3 1.5v9l7.5-4.5z"/></svg><span class="wlsr-lbl">Pause</span></button></div>
  </div>'''


def render(groups):
    vids = [v for g in groups for v in g["videos"]]
    n, minutes = len(vids), round(sum(secs(v["dur"]) for v in vids) / 60)
    g0 = groups[0]
    gof = {v["name"]: g["id"] for g in groups for v in g["videos"]}
    scen = "".join(
        f'<article class="wl-scenario"><h3>{E(q)}</h3><p>{E(t)}</p><a href="#{gof[name]}" data-wl-group="{gof[name]}">{E(link)} →</a></article>'
        for q, t, name, link in SCENARIOS if name in gof)
    data = dict(groups=[dict(id=g["id"], label=g["label"], desc=g["desc"], count=len(g["videos"])) for g in groups],
                videos=[{k: v[k] for k in ("href", "src", "captions", "title", "poster", "dur", "tool", "tool_label", "group")} for v in vids])
    payload = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
    return f'''{START}
<section class="wl-hero" aria-labelledby="wl-title">
 <div class="wl-grid">
  <div class="wl-copy">
   <p class="wl-eyebrow">Review · How-to videos</p>
   <h1 id="wl-title">See it once. <em>Use it with confidence.</em></h1>
   <div class="wl-reel">
    <div class="wl-reel-top"><span>Explore <span id="wl-position">01 / {len(groups):02}</span></span>
     <div class="wl-controls" hidden><button type="button" id="wl-prev" aria-label="Previous video group">‹</button><button type="button" id="wl-pause" aria-label="Pause the preview" aria-pressed="false">Ⅱ</button><button type="button" id="wl-next" aria-label="Next video group">›</button></div>
    </div>
    <h2 id="wl-topic">{E(g0["label"])}</h2>
    <p class="wl-topic-desc" id="wl-topic-desc">{E(g0["desc"])}</p>
    <a class="wl-topic-link" id="wl-topic-link" href="#{g0["id"]}">Browse {len(g0["videos"])} video{"s" if len(g0["videos"]) != 1 else ""} →</a>
   </div>
   <p class="wl-desc hero-tagline">Short cartoon explainers, one to four minutes each, show how to use the free tools on this site. Tap a video to play it here. Each one also has its own page to share and a button that opens the tool.</p>
   <div class="wl-actions"><a class="wl-button wl-primary" href="#{g0["id"]}">Browse all videos</a><a class="wl-button" href="#teaching">Teaching videos</a><a class="wl-button" href="#sharing">How sharing works</a></div>
   <p class="wl-free hero-meta">{n} videos · {minutes} minutes in all · Each with a transcript · Free</p>
   <span id="wl-status" class="wl-vh" role="status"></span>
  </div>
  {screen(groups)}
 </div>
</section>
<section class="wl-section" aria-label="Explore the video library">
 <div class="wl-counts">
  <a class="wl-count" href="#{g0["id"]}" aria-label="{n} videos in the library"><strong aria-hidden="true">{n}</strong><span>Videos</span><small>Browse the full library →</small></a>
  <a class="wl-count is-active" id="wl-topic-count" href="#{g0["id"]}" aria-label="{len(g0["videos"])} videos: {E(g0["label"])}"><strong aria-hidden="true">{len(g0["videos"])}</strong><span>{E(g0["label"])}</span><small>Watch this group →</small></a>
  <a class="wl-count" href="#sharing" aria-label="{minutes} minutes of video in all"><strong aria-hidden="true">{minutes}</strong><span>Minutes in all</span><small>Each with a transcript →</small></a>
 </div>
 <p class="wl-source">Counts and running times are read from the video library below. The group on the reel is part of the total.</p>
</section>
<section class="wl-section" aria-labelledby="wl-scenarios-title">
 <p class="wl-eyebrow">Start with what you need</p><h2 id="wl-scenarios-title">Pick the video for the job in front of you.</h2>
 <div class="wl-scenarios">{scen}</div>
</section>
<script type="application/json" id="wl-data">{payload}</script>
{END}'''


def apply(s):
    groups = parse(s)
    if not groups:
        raise ValueError("No video groups found in watch/index.html")
    block = render(groups)
    if START in s:
        s = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: block, s, count=1, flags=re.S)
    else:
        s, n = re.subn(r'<section class="w-hero vi-anim">.*?</section>', lambda _: block, s, count=1, flags=re.S)
        if n != 1:
            raise ValueError("Original Videos hero not found")
    s = s.replace('<p class="vi-note"><b>Sharing.</b>', '<p class="vi-note" id="sharing"><b>Sharing.</b>')
    tags = []
    for ext in ("css", "js"):
        v = hashlib.sha256((ROOT / "assets" / f"watch-landing.{ext}").read_bytes()).hexdigest()[:10]
        url = f"/assets/watch-landing.{ext}?v={v}"
        tags.append(f'<link rel="stylesheet" href="{url}">' if ext == "css" else f'<script defer src="{url}"></script>')
    v = hashlib.sha256((ROOT / "assets" / "rcm-hero-effects.js").read_bytes()).hexdigest()[:10]
    tags.append(f'<script defer src="/assets/rcm-hero-effects.js?v={v}"></script>')
    block = "<!-- WL-COMPOSITION-ASSETS -->\n" + "\n".join(tags) + "\n<!-- /WL-COMPOSITION-ASSETS -->"
    if ASSETS_RE.search(s):
        s = ASSETS_RE.sub(lambda _: block, s, count=1)
    else:
        s = s.replace("</head>", block + "\n</head>", 1)
    return s


def main():
    old = PAGE.read_text(encoding="utf-8")
    new = apply(old)
    if "--check" in sys.argv:
        print("watch landing:", "stale" if new != old else "current")
        sys.exit(1 if new != old else 0)
    if new != old:
        PAGE.write_text(new, encoding="utf-8")
    print("watch landing:", "updated" if new != old else "unchanged")


if __name__ == "__main__":
    main()
