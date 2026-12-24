#!/usr/bin/env python3
"""Share images for Kidney Pathways for Doctors: images/og/kidney-pathways.jpg and one for each pathway (1200 x 630).

    python3 tools/pathways/share_cards.py      (after build.py; needs Playwright and Chrome)
"""
import html
import io
import pathlib
import sys

from PIL import Image
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
from content import ORDER, P  # noqa: E402
from figures import svg  # noqa: E402

LOGO = (ROOT / "brand/care-loop-v2/master/rcm-horizontal-reverse.svg").read_text()
TOKENS = next(l for l in (ROOT / "assets/kidney-pathways.css").read_text().splitlines() if l.startswith(":root{--f-bg"))
CSS = TOKENS + """
*{box-sizing:border-box}body{margin:0;width:1200px;height:630px;overflow:hidden;color:#fff;font-family:Manrope,sans-serif;background:#071B42}
.logo{position:absolute;left:56px;top:48px}.logo svg{height:60px;width:auto;display:block}
h1{position:absolute;margin:0;left:56px;top:176px;font-weight:750;letter-spacing:-.045em;line-height:1.08;text-wrap:balance}
p{position:absolute;margin:0;left:56px;font-size:25px;line-height:1.42;font-weight:500;color:#e6eef8;text-wrap:pretty}
.u{top:552px;font-size:21px;font-weight:600;color:#7fd6cd}
.pic{position:absolute;right:0;top:0;height:630px;background:var(--f-bg);display:grid;align-items:center}
.pic.one{width:630px;padding:20px}.pic.all{width:640px;padding:24px;grid-template-columns:repeat(2,1fr);grid-template-rows:repeat(4,1fr);gap:12px}
.pic svg{width:100%;display:block}.all svg{height:136px;background:var(--f-paper);border-radius:12px;padding:2px}
.kp-mini :is(.t,.n){display:none}
"""


def doc(body):
    return ("<!doctype html><meta charset=utf-8><link rel=stylesheet href='https://fonts.googleapis.com/css2?family=Manrope:wght@500;600;700;800&display=swap'>"
            f"<style>{CSS}</style><div class=logo>{LOGO}</div>{body}")


cards = {"kidney-pathways": doc(
    '<h1 style="font-size:66px;width:480px">Kidney Pathways for Doctors</h1><p style="top:414px;width:460px">Decision points, orders and referral, starting from the patient in front of you.</p>'
    '<p class=u>renalcarematters.com/kidney-pathways</p><div class="pic all">' + "".join(svg(k, True) for k in ORDER) + "</div>")}
for k in ORDER:
    cards[f"kidney-pathways-{k}"] = doc(
        f'<div style="position:absolute;left:56px;top:176px;width:470px"><h1 style="position:static;font-size:{54 if len(P[k]["title"]) > 28 else 60}px">{html.escape(P[k]["title"]).replace("below 30", "below&nbsp;30").replace("follow-up", "follow&#8209;up")}</h1><p style="position:static;margin-top:22px">{html.escape(P[k]["line"])}</p></div>'
        f'<p class=u>Kidney Pathways for Doctors</p><div class="pic one">{svg(k)}</div>')

with sync_playwright() as pw:
    b = pw.chromium.launch(channel="chrome")
    pg = b.new_page(viewport={"width": 1200, "height": 630})
    for name, h in cards.items():
        pg.set_content(h, wait_until="networkidle")
        pg.evaluate("document.fonts.ready")
        Image.open(io.BytesIO(pg.screenshot())).convert("RGB").save(ROOT / f"images/og/{name}.jpg", quality=88)
    b.close()
print(len(cards), "cards")
