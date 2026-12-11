#!/usr/bin/env python3
"""Share cards (og:image / twitter:image) for the four clinical tool pages, 1200 x 630 JPEG <= 300 KB.

    guides/lab-interpreter-guide.html   -> images/og/lab-interpreter.jpg
    guides/calc-ckd-nutrition-rx.html   -> images/og/ckd-nutrition-calculator.jpg
    guides/ckd-recipe-analyzer.html     -> images/og/ckd-recipe-analyzer.jpg
    guides/ckd-label-scanner.html       -> images/og/ckd-label-scanner.jpg

Same family as the Renal Rx Check card (tools/drugdb/rx_check_og.py): navy/teal background, the approved
kidney-in-hand logo (brand/care-loop-v2/master/rcm-horizontal-reverse.svg), a title pill, a headline, a short lead,
the page address, and a right-hand preview of what the tool does.

Every number in the previews is read live from the tool itself: the script opens each page in Chrome (Playwright,
channel="chrome", via a local static server) and copies the first sample from the page's own hero panel (computed by
the tool's engine) or, for the calculator, runs the page's "Hemodialysis sample" and reads Day 1 of its meal plan.
All samples are the tools' own fictional patients. Re-run after a tool's samples, engine or name change:

    python3 tools/og/tool_share_cards.py              # write all four
    python3 tools/og/tool_share_cards.py --only lab   # one card (lab, calc, recipe, label)
    python3 tools/og/tool_share_cards.py --out DIR    # write somewhere else (mock-ups)
"""
import argparse
import functools
import html
import http.server
import io
import json
import pathlib
import threading

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[2]
LOGO = (ROOT / "brand/care-loop-v2/master/rcm-horizontal-reverse.svg").read_text()
E = lambda v: html.escape(str(v), quote=True)

BADGE = {  # same colors as the tools' hero panels
    "ok": ("#d5f2df", "#14532d"), "NORMAL": ("#d5f2df", "#14532d"),
    "min": ("#d3eef0", "#0e4a50"),
    "caution": ("#fdecc8", "#7a4b00"), "WATCH": ("#fdecc8", "#7a4b00"),
    "high": ("#fbd5d5", "#8a1616"), "low": ("#fbd5d5", "#8a1616"), "FLAG": ("#fbd5d5", "#8a1616"),
    "info": ("#e3e8f2", "#33415a"), "unknown": ("#e7e2d5", "#4c5661"),
}

SWATCH = {"unknown": "repeating-linear-gradient(135deg,#ece7da 0 3px,#bdb39c 3px 6px)"}

CARDS = {
    "lab": dict(
        page="guides/lab-interpreter-guide.html", out="lab-interpreter.jpg", kick="LAB INTERPRETER",
        h1="Know what your <em>labs</em> mean",
        lead="Kidney lab results color-coded against KDIGO, ACC/AHA and ADA targets, with derived calculations and a PDF report.",
        url="renalcarematters.com/guides/lab-interpreter-guide",
        legend=[("NORMAL", "At goal"), ("WATCH", "Watch"), ("FLAG", "Flag")]),
    "calc": dict(
        page="guides/calc-ckd-nutrition-rx.html", out="ckd-nutrition-calculator.jpg",
        kick="NUTRITION CALCULATOR &amp; MEAL PLANNER",
        h1="From targets to a <em>Filipino plate</em>",
        lead="Daily protein, energy, sodium, potassium, phosphorus and fluid targets by CKD stage, plus a 7-day meal plan built to fit them.",
        url="renalcarematters.com/guides/calc-ckd-nutrition-rx"),
    "recipe": dict(
        page="guides/ckd-recipe-analyzer.html", out="ckd-recipe-analyzer.jpg", kick="RECIPE ANALYZER",
        h1="What is in <em>one serving</em>?",
        lead="Paste a recipe and see sodium, potassium, phosphorus, protein and fluid per serving, judged against one patient's meal budget.",
        url="renalcarematters.com/guides/ckd-recipe-analyzer",
        legend=[("ok", "Within budget"), ("caution", "Above"), ("high", "Well above")]),
    "label": dict(
        page="guides/ckd-label-scanner.html", out="ckd-label-scanner.jpg", kick="FOOD LABEL SCANNER",
        h1="Scan the label, <em>see the risk</em>",
        lead="Photograph a Nutrition Facts panel. It is read on your phone, judged against one patient's meal budget, with phosphate and potassium additives flagged.",
        url="renalcarematters.com/guides/ckd-label-scanner",
        legend=[("ok", "Within budget"), ("caution", "Above"), ("high", "Well above"), ("unknown", "Not on label")]),
}

CSS = """
*{box-sizing:border-box}
body{margin:0;width:1200px;height:630px;font-family:Inter,sans-serif;color:#fff;overflow:hidden;position:relative;
background:radial-gradient(900px 520px at 88% 18%,#0e5c63 0%,transparent 60%),linear-gradient(135deg,#071B42 0%,#0b2a55 60%,#073a43 100%)}
.l{position:absolute;left:68px;top:60px;width:500px}
.logo svg{width:230px;height:auto;display:block}
.kick{display:inline-block;margin-top:40px;border:1.5px solid #7fd6cd;color:#bdeee8;border-radius:999px;padding:6px 16px;font-weight:700;font-size:16px;letter-spacing:.13em}
h1{font-size:64px;line-height:1.04;font-weight:800;margin:20px 0 16px;letter-spacing:-.02em}
h1 em{font-style:normal;color:#5fd3c6}
p.lead{font-size:24px;line-height:1.38;margin:0;color:#dbe6f2;font-weight:500}
.foot{position:absolute;left:68px;bottom:46px;font-size:19px;color:#9fb3cc;font-weight:600}
.foot b{color:#cfe0f2;font-weight:600}
.r{position:absolute;right:56px;top:56px;width:536px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.16);border-radius:22px;padding:20px 22px 18px}
.r h2{margin:0 0 12px;font-size:13px;letter-spacing:.12em;color:#9fd9d2;font-weight:700;display:flex;justify-content:space-between;gap:14px;white-space:nowrap}
.r h2 span:last-child{color:#f3d58a}
.paper{background:#f8f4ea;border-radius:14px;padding:6px 16px;color:#1d2735}
.row{display:grid;grid-template-columns:minmax(0,1fr) auto auto;align-items:center;gap:12px;padding:10px 0;border-bottom:1px solid #e4ddcc}
.row:last-child{border-bottom:0}
.rn{font-size:19px;font-weight:600;line-height:1.15}
.rn small{display:block;font-size:13px;font-weight:500;color:#5b6676;margin-top:2px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:240px}
.rv{font:700 19px/1 "DejaVu Sans Mono",ui-monospace,monospace;white-space:nowrap;text-align:right}
.rv small{font:500 13px Inter,sans-serif;color:#5b6676;margin-left:3px}
.bd{justify-self:end;max-width:140px;border-radius:999px;padding:6px 10px;font-size:12px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;text-align:center;line-height:1.15}
.key{display:flex;gap:16px;margin-top:12px;font-size:14px;color:#c9d6e6;font-weight:600;flex-wrap:wrap}
.key i{display:inline-block;width:12px;height:12px;border-radius:4px;margin-right:6px;vertical-align:-1px}
.tg{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin-bottom:12px}
.tg div{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.14);border-radius:12px;padding:9px 10px}
.tg b{display:block;font:700 17px/1.1 "DejaVu Sans Mono",ui-monospace,monospace;color:#fff;white-space:nowrap}
.tg span{display:block;font-size:12px;color:#bcd0e4;font-weight:700;letter-spacing:.08em;text-transform:uppercase;margin-bottom:5px}
.meal{display:grid;grid-template-columns:112px minmax(0,1fr) auto;gap:12px;align-items:baseline;padding:9px 0;border-bottom:1px solid #e4ddcc}
.meal:last-child{border-bottom:0}
.meal .s{font-size:12px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#0e4a50}
.meal .s.hd{color:#8a4b00}
.meal .n{font-size:17px;font-weight:600;line-height:1.2}
.meal .v{font:600 14px "DejaVu Sans Mono",ui-monospace,monospace;color:#3b4656;white-space:nowrap}
.tot{display:flex;justify-content:space-between;margin-top:10px;font-size:15px;color:#c9d6e6;font-weight:600}
.tot b{color:#fff}
"""


def badge(state, text):
    bg, fg = BADGE.get(state, BADGE["info"])
    return f'<span class="bd" style="background:{bg};color:{fg}">{E(text)}</span>'


def rows_html(rows):
    out = []
    for r in rows:
        sub = f"<small>{E(r['sub'])}</small>" if r.get("sub") else ""
        unit = f"<small>{E(r['unit'])}</small>" if r.get("unit") else ""
        out.append(f'<div class="row"><div class="rn">{E(r["name"])}{sub}</div><div class="rv">{E(r["val"])}{unit}</div>'
                   f'{badge(r["state"], r["badge"])}</div>')
    return "".join(out)


def legend(items):
    return '<div class="key">' + "".join(
        f'<span><i style="background:{SWATCH.get(s, BADGE[s][0])}"></i>{E(t)}</span>' for s, t in items) + "</div>"


def page(card, right):
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="l"><div class="logo">{LOGO}</div><div class="kick">{card['kick']}</div>
<h1>{card['h1']}</h1><p class="lead">{E(card['lead'])}</p></div>
<div class="foot">{E(card['url'])} · <b>Sample values, fictional patient</b></div>
<div class="r">{right}</div></body></html>"""


# ---- reading the tools ----------------------------------------------------------------------------------------
READ_PANEL = """(p) => {
  const sheets = [...document.querySelectorAll('.' + p + '-sheet')];
  const read = sh => [...sh.querySelectorAll('li')].map(li => {
    const rn = li.querySelector('.' + p + '-rn'), rv = li.querySelector('.' + p + '-rv'), bd = li.querySelector('.' + p + '-badge');
    const sm = rn.querySelector('small'), u = rv.querySelector('small');
    return {name: (sm ? rn.firstChild.textContent : rn.textContent).trim(), sub: sm ? sm.textContent.trim() : '',
            val: (u ? rv.firstChild.textContent : rv.textContent).trim(), unit: u ? u.textContent.trim() : '',
            state: bd.getAttribute('data-s'), badge: bd.textContent.trim()};
  });
  const head = document.querySelector('.' + p + '-phead');
  return {sheets: sheets.map(read), head: head ? [...head.children].map(c => c.textContent.trim()) : [],
          title: (document.querySelector('.' + p + '-pos') || {}).textContent || ''};
}"""


def read_lab(pg):
    d = pg.evaluate(READ_PANEL, "lil")
    rows = d["sheets"][0] + d["sheets"][2]  # kidney function + metabolic (the sample patient's own report)
    who = d["head"][0].replace("SAMPLE PATIENT · ", "")
    right = (f'<h2><span>SAMPLE REPORT</span><span>{E(who)}</span></h2>'
             f'<div class="paper">{rows_html(rows)}</div>')
    return right


def read_nutri(pg, panel_title):
    d = pg.evaluate(READ_PANEL, "cnh")
    rows = d["sheets"][0]
    head = d["head"]
    sub = head[0]
    right = (f'<h2><span>{E(panel_title)}</span><span>{E(head[1] if len(head) > 1 else "")}</span></h2>'
             f'<div class="paper"><div style="font:600 12px/1.5 \'DejaVu Sans Mono\',monospace;letter-spacing:.06em;color:#4c5661;padding:8px 0 4px;border-bottom:1px dashed #cfc6b2">{E(sub)}</div>'
             f'{rows_html(rows)}</div>')
    return right


def read_calc(pg):
    samples = json.loads((ROOT / "data/calculator-samples.json").read_text())["guides/calc-ckd-nutrition-rx"][0]
    hd = [a for a in samples.get("alt", []) if "emodialysis" in a.get("button", "")][0]
    pg.evaluate("""vals => { for (const v of vals) { const e = document.getElementById(v.id); if (!e) continue;
        if (e.type === 'checkbox') e.checked = !!v.value; else e.value = v.value;
        e.dispatchEvent(new Event('change', {bubbles: true})); } }""", hd["values"])
    pg.evaluate("runCalc()")
    pg.wait_for_function("window._mp && window._mp.week && window._mp.week.days && window._mp.week.days.length", timeout=15000)
    d = pg.evaluate("""() => { const s = window._mp, x = s.extra, day = s.week.days[0];
        return {x: x, meals: day.meals.filter(Boolean).map(m => ({slot: m.slotLabel, name: m.name,
            kcal: Math.round(m.nut.kcal || 0), prot: Math.round(m.nut.protein || 0)}))}; }""")
    v = {i["id"]: i["value"] for i in hd["values"]}
    x = d["x"]
    f = lambda n: f"{round(n):,}"
    tiles = [("Protein", f"{f(x['protMin'])}–{f(x['protMax'])} g"), ("Energy (kcal)", f"{f(x['kcalMin'])}–{f(x['kcalMax'])}"),
             ("Potassium", "< " + x["kUL"].split(" mg")[0] + " mg"), ("Fluid", f"{f(x['flMlPerDay'])} mL")]
    meals = "".join(
        f'<div class="meal"><span class="s{" hd" if "dialysis" in m["slot"].lower() else ""}">{E(m["slot"])}</span>'
        f'<span class="n">{E(m["name"])}</span><span class="v">{m["kcal"]} kcal · {m["prot"]} g</span></div>'
        for m in d["meals"])
    kcal = sum(m["kcal"] for m in d["meals"])
    prot = sum(m["prot"] for m in d["meals"])
    who = f"{v['f-wt']} KG · {v['f-sex']} · HEMODIALYSIS · DIABETES"
    right = (f'<h2><span>DAILY TARGETS</span><span>{E(who)}</span></h2>'
             '<div class="tg">' + "".join(f"<div><span>{E(a)}</span><b>{E(b)}</b></div>" for a, b in tiles) + "</div>"
             f'<h2><span>MEAL PLAN · DAY 1 · DIALYSIS DAY</span><span>kcal · protein</span></h2>'
             f'<div class="paper">{meals}</div>'
             f'<div class="tot"><span>Day 1 total</span><span><b>{f(kcal)} kcal</b> · <b>{prot} g</b> protein</span></div>')
    return right


def serve():
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    handler = functools.partial(Quiet, directory=str(ROOT))
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


def save_jpeg(png, out):
    im = Image.open(io.BytesIO(png)).convert("RGB")
    for q in (90, 86, 82, 78, 74, 70):
        buf = io.BytesIO()
        im.save(buf, "JPEG", quality=q, optimize=True, progressive=True)
        if buf.tell() <= 300_000:
            break
    out.write_bytes(buf.getvalue())
    return buf.tell(), q


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", choices=list(CARDS))
    ap.add_argument("--out", default=str(ROOT / "images" / "og"))
    a = ap.parse_args()
    outdir = pathlib.Path(a.out)
    outdir.mkdir(parents=True, exist_ok=True)
    srv = serve()
    base = f"http://127.0.0.1:{srv.server_address[1]}/"
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome")
        for key, card in CARDS.items():
            if a.only and key != a.only:
                continue
            tool = b.new_page(viewport={"width": 1400, "height": 1000}, service_workers="block")
            tool.goto(base + card["page"])
            tool.wait_for_timeout(2500)
            if key == "lab":
                right = read_lab(tool) + legend(card["legend"])
            elif key == "calc":
                right = read_calc(tool)
            elif key == "recipe":
                right = read_nutri(tool, "DISH DECODER · PER SERVING") + legend(card["legend"])
            else:
                right = read_nutri(tool, "LABEL SCAN") + legend(card["legend"])
            tool.close()
            pg = b.new_page(viewport={"width": 1200, "height": 630}, device_scale_factor=1)
            pg.set_content(page(card, right))
            pg.wait_for_timeout(300)
            over = pg.evaluate("document.querySelector('.r').getBoundingClientRect().bottom")
            if over > 610:
                print(f"  warning: {key} preview panel runs to {over:.0f}px")
            size, q = save_jpeg(pg.screenshot(), outdir / card["out"])
            pg.close()
            print(f"wrote {outdir / card['out']} ({size // 1024} KB, q={q})")
        b.close()
    srv.shutdown()


if __name__ == "__main__":
    main()
