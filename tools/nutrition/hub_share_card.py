#!/usr/bin/env python3
"""Share card of /nutrition-tools: images/og/nutrition-tools.jpg, 1200 x 630, same family as tools/og/tool_share_cards.py.

    python3 tools/nutrition/hub_share_card.py

One sample patient's limits for one meal, and what a bowl of sinigang and a pack of instant noodles use of them. The numbers come
from hub_panel.cjs, the same as the page's panel. Re-run when build_hub.py's panel changes.
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path[:0] = [str(HERE), str(ROOT / "tools/og")]
import build_hub as hub  # noqa: E402
import tool_share_cards as T  # noqa: E402

CSS = T.CSS + """
.n{padding:11px 0 12px;border-bottom:1px solid #e4ddcc}.n:last-child{border:0}
.n h3{margin:0 0 7px;font-size:20px;display:flex;justify-content:space-between;align-items:baseline}.n h3 small{font-size:15px;font-weight:600;color:#4c5661}
.b{display:grid;grid-template-columns:82px 1fr 92px;gap:10px;align-items:center;font-size:15px;font-weight:600;height:23px}
.b em{font-style:normal;text-align:right;font-weight:700}
.t{position:relative;height:11px;border-radius:6px;background:#e4ddcc}.t i{position:absolute;left:0;top:0;bottom:0;border-radius:6px}
.t u{position:absolute;left:40%;top:-6px;bottom:-6px;width:3px;background:#1d2735}
.key i{width:3px!important;height:15px!important;border-radius:0!important;background:#fff;vertical-align:-3px!important}
"""
COLOR = {"ok": "#3f8f5c", "caution": "#d28a14", "high": "#c23b3b"}


def bar(name, v, least):
    if v["v"] is None:
        return (f'<div class="b"><span>{name}</span><span class="t" style="background:repeating-linear-gradient(135deg,#ece7da 0 5px,#b9b09a 5px 7px)"><u></u></span>'
                '<em style="color:#4c5661">not on label</em></div>')
    w = max(1.5, min(100, v["pct"] / hub.SCALE * 100))
    return (f'<div class="b"><span>{name}</span><span class="t"><i style="width:{w:.1f}%;background:{COLOR.get(v["level"], "#6f83a6")}"></i><u></u></span>'
            f'<em>{"≥ " if least else ""}{round(v["pct"])}%</em></div>')


def main():
    p = hub.panel()
    rows = "".join(
        f'<div class="n"><h3>{n}<small>limit {hub.num(p["meal"][k])} mg</small></h3>'
        f'{bar("Sinigang", p["dish"]["values"][k], p["dish"]["unknown"][k])}{bar("Noodles", p["pack"]["values"][k], 0)}</div>'
        for k, n in hub.NUTRIENTS if k != "protein")
    right = ('<h2><span>ONE PATIENT, ONE MEAL</span><span>SHARE OF THE LIMIT</span></h2>'
             f'<div class="paper">{rows}</div><div class="key"><span><i></i>Limit for one meal</span></div>')
    T.CSS = CSS
    page = T.page(dict(kick="NUTRITION TOOLS", h1="One set of limits, <em>every meal</em>",
                       lead="Set the targets, check a recipe, read a label. Free kidney nutrition tools built on Filipino food.",
                       url="renalcarematters.com/nutrition-tools"), right)
    with T.sync_playwright() as pw:
        b = pw.chromium.launch(channel="chrome")
        g = b.new_page(viewport={"width": 1200, "height": 630})
        g.set_content(page)
        g.wait_for_timeout(300)
        size, q = T.save_jpeg(g.screenshot(), ROOT / "images/og/nutrition-tools.jpg")
        b.close()
    print(f"images/og/nutrition-tools.jpg ({size // 1024} KB, q={q})")


if __name__ == "__main__":
    main()
