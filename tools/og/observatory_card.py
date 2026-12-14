#!/usr/bin/env python3
"""Share card (og:image / twitter:image) for the Kidney Health Observatory, /health-statistics.
    health-statistics.html -> images/og/health-statistics.jpg (1200 x 630 JPEG <= 300 KB)

Same family as tools/og/tool_share_cards.py (navy/teal background, the approved logo
brand/care-loop-v2/master/rcm-horizontal-reverse.svg, title pill, headline, page address). The right side
repeats the page hero's "Four levels at a glance" rows: every number is read from the built page itself
(#hs-layers), so the card always matches the page. Re-run after tools/health_stats/build.py:
    python3 tools/og/observatory_card.py
    python3 tools/og/observatory_card.py --out DIR    # write somewhere else (mock-ups)
"""
import argparse
import pathlib
import sys

from playwright.sync_api import sync_playwright

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from tool_share_cards import CSS as BASE_CSS, LOGO, E, ROOT, serve, save_jpeg  # noqa: E402

CSS = BASE_CSS + """
.l{width:520px}
.kick{border-color:#e9d9a6;color:#f3e3b0}
h1{font-size:66px}
h1 em{color:#9edbd5}
p.lead{font-size:23px}
.r{top:50px;width:540px;padding:18px 20px 16px;background:none;border:0}
.r h2{color:#e9d9a6;font-size:14px;margin:0 0 12px 2px}
.ly{display:grid;grid-template-columns:42px minmax(0,1fr);gap:0 16px;align-items:start;padding:15px 18px 15px 14px;border-radius:16px;
  border:1px solid rgba(255,255,255,.22);box-shadow:0 8px 22px rgba(2,8,22,.35);margin-bottom:11px}
.ly:nth-child(2){background:#1a3158}.ly:nth-child(3){background:#193760}.ly:nth-child(4){background:#183c5f}.ly:nth-child(5){background:#17435e}
.n{display:grid;place-items:center;width:42px;height:42px;border-radius:11px;background:#e9d9a6;color:#132748;font-weight:800;font-size:20px}
.t{font-size:13px;font-weight:700;letter-spacing:.13em;text-transform:uppercase;color:#cfe0f5;margin-bottom:3px}
.b{display:flex;gap:14px;align-items:baseline}
.v{font-size:33px;font-weight:800;line-height:1.05;color:#9edbd5;white-space:nowrap;font-variant-numeric:tabular-nums}
.v i{font-style:normal;font-size:17px;font-weight:600;color:#cfe0f5;margin:0 3px}
.d{font-size:16.5px;line-height:1.3;color:#e6eef8;font-weight:500}
"""

READ = """() => [...document.querySelectorAll('#hs-layers .hs-ly')].map(li => ({
  t: li.querySelector('.hs-lyt').textContent.trim(),
  v: li.querySelector('.hs-lyv').innerHTML.trim(),
  d: li.querySelector('.hs-lyd').textContent.trim()}))"""

SHORT = {  # shorter wording for the card, same figures as the page row
    "World and Asia": lambda d: d.replace("chronic kidney disease", "kidney disease"),
    "Philippines": lambda d: d.split(", from")[0],
    "Regions": lambda d: d.replace("per million people in Metro Manila, against", "per million in Metro Manila,"),
}


def card(rows):
    lys = "".join(
        f'<div class="ly"><span class="n">{i + 1}</span><div><div class="t">{E(r["t"])}</div>'
        f'<div class="b"><span class="v">{r["v"]}</span><span class="d">{E(SHORT.get(r["t"], lambda d: d)(r["d"]))}</span></div></div></div>'
        for i, r in enumerate(rows))
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="l"><div class="logo">{LOGO}</div><div class="kick">KIDNEY HEALTH OBSERVATORY</div>
<h1>The numbers behind <em>kidney care</em></h1>
<p class="lead">Four levels, from the world to the provinces: where the Philippines stands on kidney disease, dialysis and specialists.</p></div>
<div class="foot">renalcarematters.com/health-statistics</div>
<div class="r"><h2>FOUR LEVELS AT A GLANCE</h2>{lys}</div></body></html>"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(ROOT / "images" / "og"))
    a = ap.parse_args()
    out = pathlib.Path(a.out) / "health-statistics.jpg"
    out.parent.mkdir(parents=True, exist_ok=True)
    srv = serve()
    base = f"http://127.0.0.1:{srv.server_address[1]}/"
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome")
        pg = b.new_page(viewport={"width": 1200, "height": 630})
        pg.goto(base + "health-statistics.html", wait_until="load")
        rows = pg.evaluate(READ)
        assert len(rows) == 4, rows
        pg.set_content(card(rows), wait_until="load")
        size, q = save_jpeg(pg.screenshot(), out)
        b.close()
    srv.shutdown()
    print(f"wrote {out.relative_to(ROOT) if out.is_relative_to(ROOT) else out} ({size // 1024} KB, q{q})")


if __name__ == "__main__":
    main()
