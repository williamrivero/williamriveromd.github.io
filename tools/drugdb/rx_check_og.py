"""Share card for Renal Rx Check: images/og/rx-check.jpg (1200 x 630, <= 300 KB).

Renders a small HTML card with Playwright (the hero's dose heat map, read from
drugs/rx-check-data.json, plus the Care Loop logo) and saves it as a JPEG.
Run after changing the hero drugs or the reviewed dosing:

    python3 tools/drugdb/rx_check_og.py
"""
import io
import json
import pathlib
import sys

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools" / "drugdb"))
from rx_check import HERO_DRUGS, HERO_COLS  # noqa: E402

OUT = ROOT / "images" / "og" / "rx-check.jpg"
LOGO = (ROOT / "brand/care-loop-v2/master/rcm-horizontal-reverse.svg").read_text()
SHORT = {"sulfamethoxazole-trimethoprim": "Co-trimoxazole"}
COLOR = {"none": "#1f9d6b", "adjust": "#e0a526", "avoid": "#d9534f", "nodata": "#8a94a6"}


def cell(e, k):
    v = e["b"].get(k) if k in e["b"] else e.get(k)
    lv = (v or {}).get("l", "nodata")
    return f'<td><span style="background:{COLOR.get(lv, COLOR["nodata"])}"></span></td>'


def html():
    data = json.loads((ROOT / "drugs/rx-check-data.json").read_text())
    by = {e["s"]: e for e in data["drugs"]}
    head = "".join(f"<th>{lab}</th>" for _, lab in HERO_COLS)
    rows = "".join(
        f'<tr><th class="n">{SHORT.get(s, by[s]["n"])}</th>' + "".join(cell(by[s], k) for k, _ in HERO_COLS) + "</tr>"
        for s in HERO_DRUGS if s in by)
    n = len(data["drugs"])
    return f"""<!doctype html><html><head><style>
body{{margin:0;width:1200px;height:630px;font-family:Inter,sans-serif;color:#fff;
background:radial-gradient(900px 500px at 85% 20%,#0e5c63 0%,transparent 60%),linear-gradient(135deg,#071B42 0%,#0b2a55 60%,#073a43 100%);overflow:hidden}}
.l{{position:absolute;left:72px;top:64px;width:520px}}
.logo svg{{width:230px;height:auto}}
.kick{{display:inline-block;margin-top:44px;border:1.5px solid #7fd6cd;color:#bdeee8;border-radius:999px;padding:6px 16px;font-weight:700;font-size:17px;letter-spacing:.14em}}
h1{{font-size:78px;font-weight:800;margin:20px 0 10px;letter-spacing:-.02em}}
h1 em{{font-style:normal;color:#5fd3c6}}
p{{font-size:27px;line-height:1.35;margin:0;color:#dbe6f2;font-weight:500}}
.foot{{position:absolute;left:72px;bottom:56px;font-size:20px;color:#9fb3cc;font-weight:600}}
.r{{position:absolute;right:64px;top:60px;width:520px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.16);border-radius:22px;padding:22px 24px}}
.r h2{{margin:0 0 12px;font-size:16px;letter-spacing:.14em;color:#9fd9d2;font-weight:700}}
table{{border-collapse:separate;border-spacing:6px 7px;width:100%;table-layout:fixed}}
col.c0{{width:160px}}
th{{font-size:15px;color:#c9d6e6;font-weight:700;white-space:nowrap}}
th.n{{text-align:left;font-size:18px;color:#fff;font-weight:600;white-space:nowrap;max-width:190px;overflow:hidden;text-overflow:ellipsis}}
td span{{display:block;height:30px;border-radius:7px}}
.key{{display:flex;gap:16px;margin-top:10px;font-size:15px;color:#c9d6e6;font-weight:600}}
.key i{{display:inline-block;width:13px;height:13px;border-radius:4px;margin-right:6px;vertical-align:-1px}}
</style></head><body>
<div class="l"><div class="logo">{LOGO}</div><div class="kick">RENAL RX CHECK</div>
<h1>Dose it for the <em>kidney</em></h1>
<p>Reviewed renal dosing, interactions and kidney safety flags for {n} high-risk drugs, before you prescribe.</p></div>
<div class="foot">renalcarematters.com/drugs/rx-check · Decision support, not a substitute for clinical judgment</div>
<div class="r"><h2>KIDNEY FUNCTION (eGFR / CrCl) AND DIALYSIS</h2>
<table><colgroup><col class="c0"></colgroup><tr><th></th>{head}</tr>{rows}</table>
<div class="key"><span><i style="background:{COLOR['none']}"></i>Usual dose</span><span><i style="background:{COLOR['adjust']}"></i>Adjust</span><span><i style="background:{COLOR['avoid']}"></i>Avoid</span><span><i style="background:{COLOR['nodata']}"></i>No data</span></div></div>
</body></html>"""


def main():
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome")
        pg = b.new_page(viewport={"width": 1200, "height": 630}, device_scale_factor=1)
        pg.set_content(html())
        pg.wait_for_timeout(300)
        png = pg.screenshot()
        b.close()
    im = Image.open(io.BytesIO(png)).convert("RGB")
    for q in (90, 85, 80, 75, 70):
        buf = io.BytesIO()
        im.save(buf, "JPEG", quality=q, optimize=True, progressive=True)
        if buf.tell() <= 300_000:
            break
    OUT.write_bytes(buf.getvalue())
    print(f"wrote {OUT.relative_to(ROOT)} ({buf.tell() // 1024} KB, q={q})")


if __name__ == "__main__":
    main()
