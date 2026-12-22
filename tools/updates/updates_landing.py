"""RCM landing composition for What's new (/updates, Dec 7 2026, Dr. Rivero: "apply RCM landing composition on
https://renalcarematters.com/updates").

build_updates.py calls render(cards) for the hero (left: eyebrow, title, lead, actions, meta; right: the release
timeline panel) and counts(cards) for the three count tiles under it. Everything comes from the same grouped cards
as the list below, so the hero never disagrees with it.

Right panel, the release timeline ("scrubber"): the last DAYS days that had updates sit on a horizontal axis, one bar
per day, its height set by how many changes shipped that day. A playhead glides from the oldest day to the newest; on
each day the panel shows that day's update cards (tags and titles, each linking to its card in the list), then moves
on, holding longer on the newest day before starting again. Readers can scrub: click or tap a day, drag along the axis,
or use the arrow keys / Home / End on it. Distinct from the other heroes' motion (ribbon, exploded view, parallax, grid
collage, before/after, book flip, flythrough, stacking cards, imploded Rx).

Motion is CSS transitions on transform and opacity, stepped by a timer. It holds while the pointer is over the panel
or it has keyboard focus, and stops with the panel's Pause button, an off-screen hero, a hidden tab and the shared
"Pause hero effects" button. Reduced motion, Dim/E-paper, data-motion=off, data saver and "Pause hero effects" show it
still on the newest day (scrubbing still works). No JavaScript: the day bars are links to the cards and the newest
day is shown. Print shows the day on screen without the axis and buttons. CSS and JS: assets/updates-landing.css/.js
(content-hashed URLs, written by build_updates.py).
"""
import datetime as dt
import hashlib
import html
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
DAYS = 12          # update days on the axis (fits a 320 px phone at ~23 px a bar)
SHOW = 4           # cards listed per day before "and N more"
TAGC = {"New": "n", "Improved": "i", "Clinical update": "c", "Fix": "f"}
esc = lambda v: html.escape(str(v), quote=True)


def card_id(c: dict, i: int) -> str:
    """Anchor of a card in the list; i is the card's position within its day."""
    return f"u-{c['date']}" + (f"-{i + 1}" if i else "")


def fmt(d: dt.date, weekday=False) -> str:
    return (d.strftime("%a, ") if weekday else "") + f"{d.strftime('%B')} {d.day}"


def days_of(cards: list) -> list:
    out = []
    for c in cards:
        if not out or out[-1]["date"] != c["date"]:
            if len(out) == DAYS:
                break
            out.append({"date": c["date"], "cards": []})
        out[-1]["cards"].append(c)
    out.reverse()   # oldest first, newest last (the axis reads left to right)
    for d in out:
        d["n"] = sum(c["n"] for c in d["cards"])
    return out


def day_html(d: dict, hidden: bool) -> str:
    day = dt.date.fromisoformat(d["date"])
    cs = d["cards"]
    lis = []
    for i, c in enumerate(cs[:SHOW]):
        tags = "".join(f'<span class="ul-dot {TAGC[t]}" title="{esc(t)}"></span>' for t in c["tags"])
        lab = ", ".join(c["tags"])
        lis.append(f'<li style="--i:{i}"><a href="#{card_id(c, i)}"><span class="ul-dots" aria-hidden="true">{tags}</span>'
                   f'<span class="ul-it"><b>{esc(c["title"])}</b><small>{esc(lab)}'
                   + (f' · {c["n"]} changes' if c["n"] > 1 else "") + '</small></span></a></li>')
    more = (f'<a class="ul-more" href="#{card_id(cs[0], 0)}">and {len(cs) - SHOW} more that day →</a>'
            if len(cs) > SHOW else "")
    n_lbl = f'{len(cs)} update{"s" if len(cs) != 1 else ""}' + (f' · {d["n"]} changes' if d["n"] != len(cs) else "")
    return (f'<div class="ul-day" data-date="{d["date"]}"{" hidden" if hidden else ""}>'
            f'<p class="ul-when"><time datetime="{d["date"]}">{fmt(day, True)}</time><span>{n_lbl}</span></p>'
            f'<ol class="ul-items">{"".join(lis)}</ol>{more}</div>')


def panel(cards: list) -> str:
    days = days_of(cards)
    top = max(d["n"] for d in days)
    ticks = []
    for i, d in enumerate(days):
        day = dt.date.fromisoformat(d["date"])
        h = 18 + round(82 * d["n"] / top)
        lab = f'{fmt(day)}: {len(d["cards"])} update{"s" if len(d["cards"]) != 1 else ""}'
        ticks.append(f'<a class="ul-tick" href="#{card_id(d["cards"][0], 0)}" data-i="{i}" style="--h:{h}%" '
                     f'aria-label="{esc(lab)}" title="{esc(lab)}"><span class="ul-bar"></span></a>')
    first, last = (dt.date.fromisoformat(days[k]["date"]) for k in (0, -1))
    return f'''<div class="ul-visual" aria-labelledby="ul-panel-title">
   <div class="ul-ptop"><span id="ul-panel-title">Release timeline</span><span class="ul-pos" aria-hidden="true">Newest</span>
    <button type="button" class="ul-pause" aria-pressed="false" hidden><span aria-hidden="true">Ⅱ</span> <span class="ul-plbl">Pause</span></button></div>
   <div class="ul-days">{"".join(day_html(d, k != len(days) - 1) for k, d in enumerate(days))}</div>
   <div class="ul-axis" role="group" aria-label="Update days, oldest to newest. Arrow keys move between days.">
    <div class="ul-ticks" style="--n:{len(days)}">{"".join(ticks)}<span class="ul-head" aria-hidden="true"></span></div>
    <div class="ul-ends" aria-hidden="true"><span>{fmt(first)}</span><span>{fmt(last)}</span></div>
   </div>
   <span class="ul-status ul-vh" role="status"></span>
  </div>'''


def render(cards: list) -> str:
    latest = dt.date.fromisoformat(cards[0]["date"])
    in_month = sum(1 for c in cards if c["date"][:7] == cards[0]["date"][:7])
    return f'''<section class="ul-hero rcm-fx-hero" aria-labelledby="ul-title">
 <div class="ul-grid">
  <div class="ul-copy">
   <p class="ul-eyebrow">Connect · What's new</p>
   <h1 id="ul-title">See what changed.<br><em>Stay current.</em></h1>
   <p class="ul-latest"><span>Latest</span><a href="#{card_id(cards[0], 0)}">{esc(cards[0]["title"])} →</a></p>
   <p class="ul-desc hero-tagline">New guides, courses and tools, clinical updates and fixes on renalcarematters.com, newest first, one card per project and day.</p>
   <div class="ul-actions"><a class="ul-button ul-primary" href="#updates">Browse all updates</a><a class="ul-button" href="/review">Suggest a fix</a></div>
   <p class="ul-free hero-meta">Free · Last update {fmt(latest)}, {latest.year} · {in_month} update{"s" if in_month != 1 else ""} in {latest.strftime("%B")}</p>
  </div>
  {panel(cards)}
 </div>
</section>'''


def counts(cards: list) -> str:
    latest = cards[0]["date"]
    month = dt.date.fromisoformat(latest).strftime("%B")
    n_month = sum(1 for c in cards if c["date"][:7] == latest[:7])
    n_new = sum(1 for c in cards if "New" in c["tags"])
    tiles = [(len(cards), "Updates", "Browse every update →", "#updates", ""),
             (n_month, f"In {month}", "Jump to this month →", f"#m{latest[:7]}", ""),
             (n_new, "New features", "Show only new →", "#updates", "n")]
    a = "".join(f'<a class="ul-count" href="{h}"{f" data-ul-tag={chr(34)}{t}{chr(34)}" if t else ""} '
                f'aria-label="{n} {esc(lbl.lower())}"><strong aria-hidden="true">{n}</strong><span>{esc(lbl)}</span>'
                f'<small>{s}</small></a>' for n, lbl, s, h, t in tiles)
    return (f'<section class="ul-section" aria-label="Updates at a glance"><div class="ul-counts">{a}</div>'
            f'<p class="ul-source">Counted from the list below. Changes to the same project on the same day share one card.</p></section>')


def head_tags() -> str:
    tags = []
    for ext in ("css", "js"):
        p = REPO / "assets" / f"updates-landing.{ext}"
        v = hashlib.sha256(p.read_bytes()).hexdigest()[:10]
        tags.append(f'<link rel="stylesheet" href="/assets/updates-landing.css?v={v}">' if ext == "css"
                    else f'<script defer src="/assets/updates-landing.js?v={v}"></script>')
    # In the head (not added later by the script) so the hero does not shift while it loads
    tags.append('<link rel="stylesheet" href="/assets/rcm-hero-effects.css?v=5-master">')
    v = hashlib.sha256((REPO / "assets" / "rcm-hero-effects.js").read_bytes()).hexdigest()[:10]
    tags.append(f'<script defer src="/assets/rcm-hero-effects.js?v={v}"></script>')
    return "\n".join(tags)
