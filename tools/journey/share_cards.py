#!/usr/bin/env python3
"""Share images for My Kidney Journey: images/og/my-kidney-journey.jpg and one for each pathway (1200 x 630).

    python3 tools/journey/share_cards.py      (after build.py; needs Playwright and Chrome)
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
from content import GROUPS, P  # noqa: E402

LOGO = (ROOT / "brand/care-loop-v2/master/rcm-horizontal-reverse.svg").read_text()
ORDER = [k for _, ks in GROUPS for k in ks]
CSS = """@import url('https://fonts.googleapis.com/css2?family=Manrope:wght@500;600;700;800&display=swap');
*{box-sizing:border-box}body{margin:0;width:1200px;height:630px;overflow:hidden;color:#fff;font-family:Manrope,sans-serif;background:linear-gradient(135deg,#132748,#1F3864 55%,#16525a)}
.logo{position:absolute;left:60px;top:46px}.logo svg{height:62px;width:auto;display:block}
h1{position:absolute;margin:0;left:60px;font-weight:750;letter-spacing:-.045em;line-height:1.08;text-wrap:balance}
p{position:absolute;margin:0;left:60px;font-size:27px;line-height:1.45;font-weight:500;color:#e6eef8}
.u{top:556px;font-size:22px;font-weight:600;color:#e9d9a6}
ol{list-style:none;margin:0;padding:0;position:absolute}
.v{left:640px;top:52px;width:520px}.v li{position:relative;height:66px;padding:14px 0 0 52px;font-size:23px;font-weight:650;letter-spacing:-.02em;white-space:nowrap}
.v li::before,.h li::before{content:"";position:absolute;width:26px;height:26px;border-radius:50%;background:#1b365e;border:5px solid #e9d9a6;z-index:1}
.v li::before{left:0;top:19px}.v li+li::after{content:"";position:absolute;left:10.5px;top:-34px;height:66px;width:5px;background:#e9d9a6}
.h{left:60px;top:452px;width:1080px;display:flex}.h li{position:relative;flex:1;padding-top:38px;font-size:24px;font-weight:650}
.h li::before{left:0;top:0}.h li:not(:last-child)::after{content:"";position:absolute;left:20px;right:0;top:10.5px;height:5px;background:#e9d9a6}
"""


def doc(body):
    return f"<!doctype html><meta charset=utf-8><style>{CSS}</style><div class=logo>{LOGO}</div>{body}"


cards = {"my-kidney-journey": doc(
    '<h1 style="top:172px;font-size:76px;width:540px">My Kidney Journey</h1><p style="top:362px;width:500px">What brings you here today? Choose where you are and get a clear next step.</p>'
    '<p class=u>renalcarematters.com/my-kidney-journey</p><ol class=v>' + "".join(f"<li>{html.escape(P[k]['say'])}</li>" for k in ORDER) + "</ol>")}
for k in ORDER:
    cards[f"my-kidney-journey-{k}"] = doc(
        f'<h1 style="top:160px;font-size:80px;width:1040px">{html.escape(P[k]["say"])}</h1><p style="top:362px;width:1000px">{html.escape(P[k]["line"])}.</p>'
        '<ol class=h><li>Understand today<li>Prepare<li>Questions to ask<li>Take home</ol><p class=u>My Kidney Journey at renalcarematters.com</p>')

with sync_playwright() as pw:
    b = pw.chromium.launch(channel="chrome")
    pg = b.new_page(viewport={"width": 1200, "height": 630})
    for name, h in cards.items():
        pg.set_content(h, wait_until="networkidle")
        pg.evaluate("document.fonts.ready")
        Image.open(io.BytesIO(pg.screenshot())).convert("RGB").save(ROOT / f"images/og/{name}.jpg", quality=88)
    b.close()
print(len(cards), "cards")
