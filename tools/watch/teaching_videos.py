#!/usr/bin/env python3
"""Teaching videos: the long YouTube videos (youtube.com/@RenalCareMatters) on /watch/ and on their matching guides.

The picture is our own copy; YouTube is contacted only after a tap (assets/teaching-videos.js, youtube-nocookie.com).
On a guide the card sits in the hero, like every explainer card. To add a video: one VIDEOS row, an 800x450 picture in
images/teaching/<key>.webp, then run this script. A Short is one SHORTS row and images/teaching/short-<key>.webp.

    python3 tools/watch/teaching_videos.py           # patch watch/index.html and the guides (idempotent)
    python3 tools/watch/teaching_videos.py --check   # exit 1 when a page would change

build_watch_pages.py calls apply_watch() after writing the Videos page.
"""
import hashlib
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CHANNEL = "https://www.youtube.com/@RenalCareMatters"
START, END = "<!-- TEACHING-VIDEO-START -->", "<!-- TEACHING-VIDEO-END -->"
BLOCK = re.compile(re.escape(START) + ".*?" + re.escape(END) + r"\n?", re.S)
E = lambda v: html.escape(str(v), quote=True)

VIDEOS = [
    dict(key="diabetes", id="_23AFgiv2us", dur="5:51", title="May Diabetes Ka? Hindi Mo Kailangang Iwan ang Kanin",
         desc="How to eat with diabetes without giving up rice: what your sugar numbers mean, how to divide the plate, and what to do when sugar drops too low.",
         guide="filipino-diabetic-diet", guide_label="Read the food guide"),
    dict(key="high-blood", id="nN89gy52lSo", dur="6:41", title="High Blood: Bakit Wala Kang Nararamdaman?",
         desc="Why high blood pressure is silent, what the two numbers mean, how to measure it correctly at home, and when medicine is needed.",
         guide="managing-hypertension", guide_label="Read the BP guide"),
    dict(key="cholesterol", id="nWs0PW3MHxM", dur="6:16", title="Cholesterol: Ang Tahimik na Bara sa Ugat",
         desc="How arteries narrow, how to read a lipid panel, what to swap in Filipino cooking, and who needs a statin.",
         guide="cholesterol-diet-guide", guide_label="Read the cholesterol guide"),
    dict(key="dialysis-options", id="RSCdtfVZXEM", dur="6:14", title="Dialysis Na Ba? May 4 Options Ka",
         desc="When dialysis is really needed, the four options (hemodialysis, peritoneal dialysis, transplant and conservative kidney care), and what to ask your doctor.",
         guide="dialysis-coming-pre-eskd", guide_label="Read the preparing guide"),
    dict(key="kidney-tests", id="9hLhhghXIQ0", dur="5:51", title="Kidney Test: 2 Resultang Dapat Mong Alam (eGFR at UACR)",
         desc="Why a normal creatinine may not be enough: the two kidney tests to ask for, how to read them, and what to do when a result is not normal.",
         guide="understanding-ckd", guide_label="Read the CKD guide"),
    dict(key="potassium", id="Y1mUIPJ97Ck", dur="5:46", title="Potassium: Bawal Ba Talaga ang Saging sa May Sakit sa Kidney?",
         desc="What potassium does, who needs to limit it and who probably does not, how to cook to lower it, and when it is an emergency.",
         guide="potassium-hyperkalemia-ckd", guide_label="Read the potassium guide"),
    dict(key="pain-relievers", id="pmSh_dkh948", dur="6:29", title="Pain Reliever at Herbal: Ligtas Ba sa Kidney Mo?",
         desc="How common pain relievers can hurt the kidneys, who is most at risk, what to use instead, and three questions to ask before taking an herbal.",
         guide="nsaid-kidney-injury", guide_label="Read the NSAID guide"),
]

# hidden=True keeps a row off the page. catheter + fistula: hidden Jan 2 2027 (videos private); put in the corrected id and remove it.
# YouTube Shorts, on /watch/ only, newest first. Picture: images/teaching/short-<key>.webp, 360x512, the top of a frame.
# link: the free handout or guide on the same subject.
SHORTS = [
    dict(key="options", id="_uRzrX4lKhc", dur="0:57", title="Dialysis Na Raw? May 4 Options Ka", link="/handouts/choosing-kidney-treatment"),
    dict(key="foamy", id="Q0JUEHZzFto", dur="0:51", title="Mabula ang Ihi Mo? Kailan Dapat Magpa-test", link="/guides/proteins-proteinuria"),
    dict(key="fluid", id="KyzGq6mxf74", dur="1:06", title="Gaano Karami ang Puwede Kong Inumin? (Dialysis)", link="/handouts/how-much-can-i-drink"),
    dict(key="diabetes", id="Icj-sWNfxq4", dur="1:13", title="May Diabetes? Hindi Mo Kailangang Iwan ang Kanin", link="/handouts/diabetic-diet-guide"),
    dict(key="catheter", hidden=True, id="f0XvPLKtXAg", dur="0:47", title="Nabasa ang Dialysis Catheter Mo? Gawin Ito", link="/handouts/dialysis-catheter-care"),
    dict(key="first", id="fYImv_qNEFg", dur="0:53", title="First Dialysis Mo Bukas? Ito ang Aasahan", link="/handouts/first-month-hemodialysis"),
    dict(key="albumin", id="lo_a1F2s3pQ", dur="0:51", title="Kumakain Ka Naman, Bakit Mababa ang Albumin?", link="/handouts/low-albumin-dialysis"),
    dict(key="cramps", id="IIUW6Y7sjB4", dur="0:50", title="Pinupulikat sa Dialysis? Huwag Mong Tiisin", link="/guides/dialysis-cramps-stasis-pigmentation"),
    dict(key="missed", id="HjxIdqFiI_g", dur="0:52", title="Na-miss ang Dialysis? Gawin Ito Agad", link="/handouts/three-day-emergency-kidney-diet"),
    dict(key="fistula", hidden=True, id="AOCT-zzqMKc", dur="0:50", title="Walang Masakit, Pero Humihina na Pala ang Fistula?", link="/handouts/av-fistula-graft-self-care"),
]

CSS = """.ytl{display:grid;grid-template-columns:176px minmax(0,1fr);gap:14px;align-items:center;max-width:540px;margin:16px 0;padding:10px;box-sizing:border-box;text-align:left;background:#fff;border:1px solid #d9e1ea;border-radius:14px;box-shadow:0 4px 14px rgba(15,30,51,.07);color:#3d4a5c}
.ytl-thumb{position:relative;display:block;aspect-ratio:16/9;border-radius:9px;overflow:hidden;background:#fff}
.ytl-thumb img{display:block;width:100%;height:100%;object-fit:cover}
.ytl-play{position:absolute;right:6px;bottom:6px;display:flex;align-items:center;gap:5px;padding:6px 11px 6px 8px;border-radius:999px;background:#0e4a50;color:#fff;font:700 13px/1 Inter,system-ui,sans-serif;box-shadow:0 0 0 2px #fff,0 4px 12px rgba(0,0,0,.35)}
.ytl-play svg{width:16px;height:16px;fill:#fff}
.ytl-grid .ytl-play{right:10px;bottom:10px;font-size:15px;padding:9px 15px 9px 11px}.ytl-grid .ytl-play svg{width:20px;height:20px}
.ytl .ytl-t{margin:0;font:700 15.5px/1.3 Inter,system-ui,sans-serif;color:#0e4a50;text-align:left}
.ytl .ytl-s{margin:4px 0 0;font:500 13.5px/1.45 Manrope,system-ui,sans-serif;color:#475569;text-align:left}
.ytl-acts{display:flex;flex-wrap:wrap;gap:8px;margin-top:9px}
.ytl-acts a,.ytl-links a{display:inline-flex;align-items:center;min-height:36px;box-sizing:border-box;padding:0 14px;border:1.5px solid #8fb3b7;border-radius:999px;font:700 13.5px/1.2 Inter,system-ui,sans-serif;color:#0e4a50;text-decoration:none}
.ytl-acts a:hover{background:#eaf4f3}
.ytl-acts a.ytl-sub,.ytl-links a.ytl-sub{background:#b91c1c;border-color:#b91c1c;color:#fff}
.ytl a:focus-visible,.ytl-head a:focus-visible,#ytl-dlg :focus-visible{outline:3px solid #b8860b;outline-offset:2px}
.ytl-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,272px),1fr));gap:16px}
.ytl-grid .ytl{display:flex;flex-direction:column;align-items:stretch;gap:0;max-width:none;margin:0;padding:0;overflow:hidden}
.ytl-grid .ytl-thumb{border-radius:0;border-bottom:1px solid #d9e1ea}
.ytl-grid .ytl-body{display:flex;flex-direction:column;flex:1;padding:14px 16px 16px}
.ytl-grid .ytl-t{font-size:17px}.ytl-grid .ytl-s{font-size:14.5px;line-height:1.55}.ytl-grid .ytl-acts{margin-top:auto;padding-top:12px}
.ytl-head{display:flex;flex-wrap:wrap;align-items:center;gap:10px 18px;margin:0 0 14px}.ytl-head .vi-gd{flex:1 1 380px;margin:0}
.ytl-sh-h{margin:28px 0 12px;font:700 20px/1.3 Inter,system-ui,sans-serif}
.ytl-shorts{display:grid;grid-template-columns:repeat(auto-fill,minmax(172px,1fr));gap:16px}
.ytl-shorts .ytl{display:flex;flex-direction:column;align-items:stretch;gap:0;max-width:none;margin:0;padding:0;overflow:hidden}
.ytl-shorts .ytl-thumb{aspect-ratio:360/512;border-radius:0}.ytl-shorts .ytl-body{display:flex;flex-direction:column;flex:1;padding:12px 12px 14px}
.ytl-shorts .ytl-acts{margin-top:auto;padding-top:10px}
#ytl-dlg.ytl-v{width:min(94vw,440px,calc((100vh - 170px)*9/16))}#ytl-dlg.ytl-v .ytl-frame{aspect-ratio:9/16}
html[data-theme~="dark"] .ytl{background:#161d2b;border-color:#2b3647;box-shadow:none}
html[data-theme~="dark"] .ytl .ytl-t{color:#8fd3d8}html[data-theme~="dark"] .ytl .ytl-s{color:#c3ccd9}
html[data-theme~="dark"] .ytl-acts a:not(.ytl-sub){color:#8fd3d8;border-color:#4a7f84}html[data-theme~="dark"] .ytl-acts a:not(.ytl-sub):hover{background:#1d2a40}
#ytl-dlg{margin:auto;width:min(96vw,1100px,calc((100vh - 170px)*16/9));max-width:none;max-height:none;padding:0;border:0;border-radius:12px;background:#0b1220;color:#fff}
#ytl-dlg::backdrop{background:rgba(0,0,0,.88)}
.ytl-bar{display:flex;align-items:center;gap:12px;padding:8px 8px 8px 16px}#ytl-dlg-t{flex:1;margin:0;font:700 15px/1.35 Inter,system-ui,sans-serif;color:#fff}
.ytl-close{flex:none;width:44px;height:44px;border:0;border-radius:10px;background:rgba(255,255,255,.14);color:#fff;font-size:26px;line-height:1;cursor:pointer}
.ytl-frame{aspect-ratio:16/9;background:#000}.ytl-frame iframe{display:block;width:100%;height:100%;border:0}
.ytl-links{display:flex;flex-wrap:wrap;gap:10px;padding:12px 16px}.ytl-links a.ytl-open{color:#fff;border-color:rgba(255,255,255,.5)}
@media (max-width:520px){.ytl{grid-template-columns:1fr}.ytl-shorts{grid-template-columns:1fr 1fr;gap:12px}#ytl-dlg.ytl-v{width:min(94vw,calc((100vh - 170px)*9/16))}}
@media print{.ytl,#teaching,#ytl-dlg{display:none!important}}"""

PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l11-6.5z"/></svg>'


def digest(rel):
    return hashlib.sha1((ROOT / rel).read_bytes()).hexdigest()[:10]


def assets():
    return (f'<style id="ytl-css">{CSS}</style>'
            f'<script defer src="/assets/teaching-videos.js?v={digest("assets/teaching-videos.js")}"></script>')


def thumb(v, lazy):
    src = f'images/teaching/{v["key"]}.webp'
    return (f'<a class="ytl-thumb" href="https://www.youtube.com/watch?v={v["id"]}" data-ytl="{v["id"]}" data-ytl-title="{E(v["title"])}" '
            f'aria-label="Play the video: {E(v["title"])}, {v["dur"]}"><img src="/{src}?v={digest(src)}" alt="" width="800" height="450"'
            f'{" loading=" + chr(34) + "lazy" + chr(34) if lazy else ""} decoding="async"><span class="ytl-play" aria-hidden="true">{PLAY}{v["dur"]}</span></a>')


def short(v):
    src = f'images/teaching/short-{v["key"]}.webp'
    label = "Free handout" if v["link"].startswith("/handouts/") else "Read the guide"
    return (f'<div class="ytl"><a class="ytl-thumb" href="https://www.youtube.com/shorts/{v["id"]}" data-ytl="{v["id"]}" data-ytl-short data-ytl-title="{E(v["title"])}" '
            f'aria-label="Play the Short: {E(v["title"])}, {v["dur"]}"><img src="/{src}?v={digest(src)}" alt="" width="360" height="512" loading="lazy" decoding="async">'
            f'<span class="ytl-play" aria-hidden="true">{PLAY}{v["dur"]}</span></a><div class="ytl-body"><h4 class="ytl-t" lang="tl">{E(v["title"])}</h4>'
            f'<div class="ytl-acts"><a href="{v["link"]}" aria-label="{label}: {E(v["title"])}">{label}</a></div></div></div>')


def subscribe(label="Subscribe on YouTube"):
    return f'<a class="ytl-sub" href="{CHANNEL}?sub_confirmation=1" target="_blank" rel="noopener">{label}</a>'


def section():
    cards = "\n".join(
        f'<div class="ytl">{thumb(v, True)}<div class="ytl-body"><h3 class="ytl-t" lang="tl">{E(v["title"])}</h3><p class="ytl-s">{E(v["desc"])}</p>'
        f'<div class="ytl-acts"><a href="/guides/{v["guide"]}">{E(v["guide_label"])} &rarr;</a></div></div></div>' for v in VIDEOS)
    shorts = "\n".join(short(v) for v in SHORTS if not v.get("hidden"))
    return f'''{START}
<section class="vi-group" id="teaching" aria-labelledby="teaching-title">{assets()}
<h2 id="teaching-title">Teaching videos</h2>
<div class="ytl-head"><p class="vi-gd">Longer lessons for patients and families, about six minutes each, in Filipino with English subtitles. They play from YouTube when you tap.</p><div class="ytl-acts" style="margin:0">{subscribe()}</div></div>
<div class="ytl-grid">
{cards}
</div>
<h3 class="ytl-sh-h" id="shorts">Shorts: one question, about a minute</h3>
<div class="ytl-shorts">
{shorts}
</div>
</section>
{END}
'''


def card(v, dual):
    def langs(en, tl, ceb, kap):
        return (f'<span lang="en" data-lang="en">{en}</span><span lang="tl" data-lang="tl" class="lang-hidden">{tl}</span>'
                f'<span lang="ceb" data-lang="ceb" class="lang-hidden">{ceb}</span><span lang="pam" data-lang="kap" class="lang-hidden">{kap}</span>')
    sub = langs("Video in Filipino, with English subtitles", "Video sa Filipino, may subtitles", "Video sa Filipino, naay English subtitles", "Video king Filipino, atin yang English subtitles")
    return (f'{START}{assets()}<div class="ytl{" mode-patient" if dual else ""}">{thumb(v, False)}<div class="ytl-body"><p class="ytl-t" lang="tl">{E(v["title"])}</p>'
            f'<p class="ytl-s">{sub}</p><div class="ytl-acts">{subscribe("Subscribe")}</div></div></div>{END}\n')


def apply_watch(page):
    """After the site introduction, before the first group of how-to videos."""
    page = BLOCK.sub("", page)
    mark = '<section class="vi-group" aria-labelledby="g0">'
    assert page.count(mark) == 1, "first video group missing on the Videos page"
    return page.replace(mark, section() + mark, 1)


def apply_guide(page, v):
    """In the hero, right after the share-row slot (which must stay next to .hero-meta)."""
    page = BLOCK.sub("", page)
    m = re.search(r'<div class="rcm-share-slot" aria-hidden="true"></div><style id="rcm-share-slot-css">.*?</style>\n', page, re.S)
    assert m, f"share slot missing in {v['guide']}"
    return page[:m.end()] + card(v, 'id="tab-md"' in page) + page[m.end():]


def main():
    stale = []
    jobs = [("watch/index.html", apply_watch)] + [(f'guides/{v["guide"]}.html', lambda s, v=v: apply_guide(s, v)) for v in VIDEOS]
    for rel, fn in jobs:
        p = ROOT / rel
        old = p.read_text(encoding="utf-8")
        new = fn(old)
        if new != old:
            stale.append(rel)
            if "--check" not in sys.argv:
                p.write_text(new, encoding="utf-8")
    print("changed:" if stale else "current", *stale)
    return 1 if stale and "--check" in sys.argv else 0


if __name__ == "__main__":
    sys.exit(main())
