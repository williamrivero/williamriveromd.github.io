"""One web page per handout or booklet: /handouts/<name> (Dec 11 2026, William).

William: "Is there a way to share the handouts and booklets that doesn't share the PDF directly? ... I want them to go
to the website first ... They can download the PDF themselves." Then: "Must have captions when sharing", "Or
handout/booklet description".

So every published handout gets a page with its cover, what it is, Download PDF / Print booklet / Prepare & print,
a "Send to a patient" panel (WhatsApp, Viber, Messenger, Facebook, Email, Copy message, QR code) and its own
1200 x 630 link-preview card. Share buttons on the /downloads/ tiles and on these pages share THIS page's URL with a
caption (the title and a one-line description), never the PDF.

Called by tools/handouts/build_handouts_index.py (which owns the catalog). Writes
  handouts/<name>.html                    <name> = the handout slug without its "rcm-" prefix
  images/handouts/pages/<slug>-p1.webp    page 1 at 560 px wide (the page's cover picture)
  images/og/handouts/<slug>.jpg           1200 x 630 link-preview card
  data/handout-pages.json                 PDF hash per slug, so the two images are remade only when the PDF changes
Optional per-slug "share" in data/handouts.json overrides the caption.
"""
import hashlib
import html
import io
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "handouts"
P1_DIR = ROOT / "images" / "handouts" / "pages"
OG_DIR = ROOT / "images" / "og" / "handouts"
STAMP = ROOT / "data" / "handout-pages.json"
SHARE_SRC = ROOT / "assets" / "handout-share.js"
QR_JS = "/assets/vendor/qrcode-generator.js"
P1_W = 560


def esc(s) -> str:
    return html.escape(str(s), quote=True)


def name(slug: str) -> str:
    return re.sub(r"^rcm-", "", slug)


def path(slug: str) -> str:
    return f"/handouts/{name(slug)}"


def share_js() -> str:
    h = hashlib.sha256(SHARE_SRC.read_bytes()).hexdigest()[:10]
    return f"handout-share.{h}.js"


def caption(it) -> str:
    """One line for the share message: the override, else the description up to its first colon or sentence end."""
    if it.get("share"):
        return it["share"].strip()
    d = re.sub(r"\s+", " ", it["desc"]).strip()
    cuts = [i for i in (d.find(": "), d.find(". "), d.find(" (")) if i >= 40]
    if cuts and min(cuts) <= 200:
        d = d[:min(cuts)]
    if len(d) > 170:                                   # last ", " or " and " before 160 that is not inside brackets
        best = 0
        for m in re.finditer(r", | and ", d[:160]):
            if d[:m.start()].count("(") == d[:m.start()].count(")") and m.start() >= 80:
                best = m.start()
        if best:
            d = d[:best]
    return d.rstrip(".") + "."


def share_text(it) -> str:
    return f"{it['title']}\n{caption(it)}"


# ---------------------------------------------------------------- images
def _stamps():
    try:
        return json.loads(STAMP.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def _pdf_hash(it):
    pdf = ROOT / it["pdf"].lstrip("/") if it["pdf"] else None
    return hashlib.sha1(pdf.read_bytes()).hexdigest()[:12] if pdf and pdf.exists() else "thumb"


def _page1(it):
    """Page 1 as an RGB image: rendered from the PDF, else the small tile thumbnail."""
    from PIL import Image
    if it["pdf"]:
        tmp = Path("/tmp") / f"hp-{it['slug']}"
        subprocess.run(["pdftoppm", "-r", "110", "-f", "1", "-l", "1", "-png", "-singlefile",
                        str(ROOT / it["pdf"].lstrip("/")), str(tmp)], check=True)
        return Image.open(str(tmp) + ".png").convert("RGB")
    return Image.open(it["thumb_file"]).convert("RGB")


def _wrap(d, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def og_card(it, p1, cat_label) -> bytes:
    """1200 x 630: navy panel with logo, tag, title, one line and the address; page 1 on the right."""
    from PIL import Image, ImageDraw, ImageFont
    im = Image.new("RGB", (1200, 630), "#0b2236")
    d = ImageDraw.Draw(im)
    for x in range(1200):
        t = x / 1200
        d.line((x, 0, x, 630), fill=(int(11 - 4 * t), int(34 + 16 * t), int(54 - 2 * t)))
    fonts = ROOT / "downloads" / "_fonts"
    f = lambda n, s: ImageFont.truetype(str(fonts / n), s)  # noqa: E731
    logo = Image.open(ROOT / "brand/logo-horizontal-dark.png").convert("RGBA")
    logo.thumbnail((210, 80), Image.Resampling.LANCZOS)
    im.paste(logo, (60, 40), logo)
    kind = "FREE BOOKLET" if it.get("booklet") else "FREE HANDOUT"
    d.text((62, 150), f"{kind} · {cat_label.upper()}", font=f("Inter-SemiBold.ttf", 22), fill="#a4d3ce")
    size = 58
    while True:
        tf = f("Inter-ExtraBold.ttf", size)
        lines = _wrap(d, it["title"], tf, 640)
        if len(lines) <= 4 or size <= 38:
            break
        size -= 4
    lines = lines[:4]
    y = 192
    for ln in lines:
        d.text((58, y), ln, font=tf, fill="#f3f7f7")
        y += int(size * 1.16)
    meta = []
    if it["pages"]:
        meta.append(f"{it['pages']} page{'s' if it['pages'] != 1 else ''}")
    if it["fillable"]:
        meta.append("fillable")
    meta.append("free to print")
    d.text((62, max(y + 18, 470)), " · ".join(meta).capitalize(), font=f("Inter-SemiBold.ttf", 26), fill="#eacd8e")
    addr, us = "renalcarematters.com" + path(it["slug"]), 22
    while d.textlength(addr, font=f("Inter-SemiBold.ttf", us)) > 640 and us > 15:
        us -= 1
    d.text((62, 560), addr, font=f("Inter-SemiBold.ttf", us), fill="#aac7d0")
    # page 1, tilted shadow card
    pg = p1.copy()
    pg.thumbnail((380, 540), Image.Resampling.LANCZOS)
    x0, y0 = 1200 - 60 - pg.width, (630 - pg.height) // 2
    d.rounded_rectangle((x0 + 14, y0 + 14, x0 + pg.width + 14, y0 + pg.height + 14), 8, fill="#06131f")
    im.paste(pg, (x0, y0))
    d.rectangle((x0, y0, x0 + pg.width - 1, y0 + pg.height - 1), outline="#c9d6e2")
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=84, optimize=True, progressive=True)
    return buf.getvalue()


def images(rows, cat_label, check: bool):
    """Make page-1 pictures and preview cards that are missing or older than their PDF. Returns paths it would write."""
    from PIL import Image
    stamps, todo = _stamps(), []
    for it in rows:
        h = _pdf_hash(it)
        p1f, ogf = P1_DIR / f"{it['slug']}-p1.webp", OG_DIR / f"{it['slug']}.jpg"
        key = f"v2:{h}:{it['title']}:{it['pages']}:{int(it['fillable'])}:{int(it.get('booklet', False))}:{it['category']}"
        if p1f.exists() and ogf.exists() and stamps.get(it["slug"]) == key:
            continue
        todo += [p1f, ogf]
        if check:
            continue
        p1 = _page1(it)
        small = p1.resize((P1_W, round(p1.height * P1_W / p1.width)), Image.LANCZOS) if p1.width > P1_W else p1
        P1_DIR.mkdir(parents=True, exist_ok=True)
        OG_DIR.mkdir(parents=True, exist_ok=True)
        small.save(p1f, "WEBP", quality=82, method=6)
        ogf.write_bytes(og_card(it, p1, cat_label[it["category"]]))
        stamps[it["slug"]] = key
    if not check and todo:
        STAMP.write_text(json.dumps(dict(sorted(stamps.items())), indent=1) + "\n", encoding="utf-8")
    return todo


def p1_info(it):
    f = P1_DIR / f"{it['slug']}-p1.webp"
    if not f.exists():
        return it["thumb"], it["thumb_wh"]
    from PIL import Image
    with Image.open(f) as im:
        wh = im.size
    return f"/images/handouts/pages/{f.name}?v={hashlib.sha1(f.read_bytes()).hexdigest()[:8]}", wh


# ---------------------------------------------------------------- page
ICON = {
    "dl": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4v11M7 10l5 5 5-5M5 20h14"/></svg>',
    "share": '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="M8.6 13.5l6.8 4M15.4 6.5l-6.8 4"/></svg>',
    "pen": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 20l4.5-1 10-10a2.1 2.1 0 0 0-3-3l-10 10z"/><path d="M14 6.5l3 3"/></svg>',
    "fold": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5v15"/><path d="M12 5C9.5 3.6 6.5 3.2 3 3.5v15c3.5-.3 6.5.1 9 1.5 2.5-1.4 5.5-1.8 9-1.5v-15c-3.5-.3-6.5.1-9 1.5z"/></svg>',
    "eye": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg>',
}

CSS = r"""<style id="hp-css">
.hp-hero{background:linear-gradient(135deg,#fdf1cf 0%,#fbe7c4 38%,#f7f0e2 68%,#e6f3ee 100%);border-bottom:1px solid var(--border);}
html[data-theme~="dark"] .hp-hero{background:linear-gradient(135deg,#2b210c 0%,#1f1a12 45%,#15212a 78%,#10292b 100%);}
.hp-in{display:grid;grid-template-columns:minmax(0,1fr) minmax(220px,330px);gap:clamp(24px,4vw,56px);align-items:center;padding:36px var(--rc-edge,20px) 40px;}
.hp-crumb{display:flex;flex-wrap:wrap;gap:0 8px;margin:-10px 0 4px;font:700 13.5px/1.3 Inter,system-ui,sans-serif;color:#4a3a14;}
.hp-crumb a{color:#6b4a00;text-decoration:none;display:inline-flex;align-items:center;min-height:44px;} .hp-crumb a:hover{text-decoration:underline;}
.hp-crumb span{display:inline-flex;align-items:center;}
html[data-theme~="dark"] .hp-crumb{color:#d8cfbd;} html[data-theme~="dark"] .hp-crumb a{color:#f3d27a;}
.hp-tag{display:inline-block;font:700 11.5px/1 Inter,system-ui,sans-serif;letter-spacing:.14em;text-transform:uppercase;padding:7px 12px;border-radius:999px;color:#6b4a00;background:rgba(146,113,10,.12);border:1px solid rgba(146,113,10,.3);margin:0 0 16px;}
html[data-theme~="dark"] .hp-tag{color:#f3d27a;background:rgba(243,210,122,.1);border-color:rgba(243,210,122,.32);}
.hp-hero h1{font:800 clamp(28.8px,3.24vw + 3.6px,42px)/1.15 Inter,system-ui,sans-serif;letter-spacing:-.02em;color:var(--navy);margin:0 0 12px;}
html[data-theme~="dark"] .hp-hero h1{color:#fff;}
.hp-lead{font-size:18px;line-height:1.6;color:#3d3426;margin:0 0 14px;max-width:720px;}
html[data-theme~="dark"] .hp-lead{color:#e4dccb;}
.hp-meta{display:flex;flex-wrap:wrap;gap:6px;list-style:none;margin:0 0 20px;padding:0;}
.hp-meta li{font:700 13px/1 Inter,system-ui,sans-serif;padding:8px 11px;border-radius:999px;background:rgba(255,255,255,.82);color:#3d3426;}
html[data-theme~="dark"] .hp-meta li{background:rgba(31,26,18,.85);color:#e4dccb;}
.hp-meta li.f{background:#dcfce7;color:#14532d;} html[data-theme~="dark"] .hp-meta li.f{background:#14532d;color:#bbf7d0;}
.hp-btns{display:flex;flex-wrap:wrap;gap:10px;}
.hp-btn{display:inline-flex;align-items:center;gap:8px;min-height:48px;padding:11px 20px;border-radius:999px;font:700 15.5px/1 Inter,system-ui,sans-serif;text-decoration:none;border:2px solid #92710a;color:#5c3f00;background:rgba(255,255,255,.8);cursor:pointer;}
.hp-btn svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;}
.hp-btn:hover{background:#fff;}
.hp-btn.main{background:#6b4a00;border-color:#6b4a00;color:#fff;} .hp-btn.main:hover{background:#7f5a06;}
.hp-btn.sh{background:#1A6B72;border-color:#1A6B72;color:#fff;} .hp-btn.sh:hover{background:#0e4a50;}
html[data-theme~="dark"] .hp-btn{background:rgba(31,26,18,.7);border-color:#e0a43a;color:#f3d27a;}
html[data-theme~="dark"] .hp-btn.main{background:#f3d27a;border-color:#f3d27a;color:#1f1a12;}
html[data-theme~="dark"] .hp-btn.sh{background:#0e4a50;border-color:#7fd6c4;color:#e6fffb;}
.hp-btn:focus-visible,.hs-b:focus-visible{outline:3px solid #b8860b;outline-offset:2px;}
.hp-links{margin:14px 0 0;font:600 15px/1.5 Manrope,Inter,system-ui,sans-serif;color:#3d3426;}
.hp-links a{color:#6b4a00;font-weight:700;display:inline-block;padding:10px 0;} html[data-theme~="dark"] .hp-links{color:#e4dccb;} html[data-theme~="dark"] .hp-links a{color:#f3d27a;}
.hp-cover{margin:0;justify-self:center;width:100%;max-width:330px;}
.hp-cover a{display:block;border-radius:6px;overflow:hidden;background:#fff;box-shadow:0 18px 40px rgba(60,40,0,.22),0 2px 6px rgba(0,0,0,.12);transform:rotate(1.2deg);transition:transform .2s;}
.hp-cover a:hover{transform:rotate(0) translateY(-3px);}
.hp-cover img{display:block;width:100%;height:auto;}
.hp-cover figcaption{text-align:center;margin:14px 0 0;font:600 13.5px/1.4 Inter,system-ui,sans-serif;color:#4a3a14;}
html[data-theme~="dark"] .hp-cover figcaption{color:#d8cfbd;}
.hp-main{padding:8px var(--rc-edge,20px) 56px;max-width:none;}
.hp-sec{margin:34px 0 0;max-width:980px;}
.hp-sec>h2{font:800 clamp(22px,2.4vw,26px)/1.2 Inter,system-ui,sans-serif;color:var(--navy);margin:0 0 8px;letter-spacing:-.015em;}
html[data-theme~="dark"] .hp-sec>h2{color:#fff;}
.hp-sec>p{color:var(--text-mid);font-size:17px;line-height:1.7;margin:0 0 12px;}
.hp-send{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:22px;align-items:start;background:var(--card);border:1px solid var(--border);border-top:4px solid #1A6B72;border-radius:14px;padding:20px 22px;}
.hp-msg{margin:0 0 14px;padding:12px 14px;border-radius:12px 12px 12px 4px;background:#e7f6ec;color:#173b25;font:500 15px/1.5 Manrope,Inter,system-ui,sans-serif;white-space:pre-line;max-width:560px;}
.hp-msg b{display:block;font-weight:800;} .hp-msg span{display:block;color:#1a6b72;font-weight:700;word-break:break-all;margin-top:6px;}
html[data-theme~="dark"] .hp-msg{background:#173b2b;color:#dff5e7;} html[data-theme~="dark"] .hp-msg span{color:#7fd6c4;}
.hp-msgl{font:800 11.5px/1 Inter,system-ui,sans-serif;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);margin:0 0 8px;}
.hs-row{display:flex;flex-wrap:wrap;gap:8px;}
.hs-b{display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:0 15px;border:0;border-radius:10px;background:var(--hs-c,#475569);color:#fff!important;font:700 14px/1 Inter,system-ui,sans-serif;text-decoration:none;cursor:pointer;}
.hs-b svg{width:18px;height:18px;fill:currentColor;}
.hs-b.o svg{fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;}
.hs-b:hover{filter:brightness(1.1);}
.hp-qr{text-align:center;width:170px;}
.hp-qr .q{width:150px;height:150px;margin:0 auto;padding:8px;background:#fff;border-radius:10px;border:1px solid var(--border);}
.hp-qr .q svg{display:block;width:100%;height:100%;}
.hp-qr p{margin:8px 0 0;font:600 13px/1.4 Inter,system-ui,sans-serif;color:var(--muted);}
.hp-tip{margin:12px 0 0;font-size:14.5px;color:var(--muted);line-height:1.55;}
.hp-inside p{margin:0 0 10px;} .hp-inside p:last-child{margin:0;}
.hp-inside{background:var(--card);border:1px solid var(--border);border-radius:14px;padding:16px 20px;color:var(--text-mid);font-size:16.5px;line-height:1.65;}
.hp-note{margin:14px 0 0;padding:14px 18px;border-radius:14px;background:#fff8e6;border:1px solid #ecd08a;color:#3d3426;font-size:15.5px;line-height:1.6;}
.hp-note b{color:#5c3f00;} html[data-theme~="dark"] .hp-note{background:rgba(146,113,10,.14);border-color:rgba(243,210,122,.35);color:#e4dccb;} html[data-theme~="dark"] .hp-note b{color:#f3d27a;}
.hp-more{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:12px;}
.hp-more a{display:flex;gap:12px;align-items:center;background:var(--card);border:1px solid var(--border);border-radius:14px;padding:10px;text-decoration:none;color:var(--text);font:700 14.5px/1.35 Inter,system-ui,sans-serif;}
.hp-more a:hover{transform:translateY(-2px);box-shadow:0 6px 18px rgba(15,30,46,.1);}
.hp-more img{width:54px;height:76px;object-fit:cover;object-position:50% 0;border-radius:4px;border:1px solid var(--border);background:#fff;flex:none;}
.hp-lsw{display:inline-flex;margin:0 0 14px 10px;border:1.5px solid #1a6b72;border-radius:999px;overflow:hidden;vertical-align:top;}
.hp-lsw a{display:inline-flex;align-items:center;min-height:36px;padding:0 14px;font:800 13px/1 Inter,system-ui,sans-serif;color:#0e4a50;text-decoration:none;background:rgba(255,255,255,.85);position:relative;}
.hp-lsw a::before{content:"";position:absolute;inset:-5px 0;}
.hp-lsw a[aria-current]{background:#0e4a50;color:#fff;}
.hp-lsw-l{display:inline-flex;align-items:center;padding:0 10px 0 14px;font:700 12px/1 Inter,system-ui,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:#0e4a50;background:rgba(255,255,255,.6);}
html[data-theme~="dark"] .hp-lsw-l{color:#7fd6c4;background:transparent;}
.hp-meta li.lc{background:transparent;border:1px solid rgba(61,52,38,.35);font-weight:600;}
html[data-theme~="dark"] .hp-meta li.lc{background:transparent;border-color:rgba(228,220,203,.4);}
.hp-lsw a:focus-visible{outline:3px solid #b8860b;outline-offset:-3px;}
html[data-theme~="dark"] .hp-lsw{border-color:#7fd6c4;} html[data-theme~="dark"] .hp-lsw a{background:rgba(15,21,32,.6);color:#7fd6c4;}
html[data-theme~="dark"] .hp-lsw a[aria-current]{background:#7fd6c4;color:#0f1520;}
.hs-toast{position:fixed;left:50%;bottom:90px;transform:translateX(-50%);background:#1e2a38;color:#fff;font:700 14px/1.3 Inter,system-ui,sans-serif;padding:11px 16px;border-radius:10px;z-index:1000;box-shadow:0 6px 18px rgba(0,0,0,.25);}
@media (max-width:820px){.hp-in{grid-template-columns:1fr;padding-top:24px;}.hp-cover{max-width:250px;}.hp-send{grid-template-columns:1fr;}.hp-qr{width:auto;}}
@media (max-width:640px){.hp-btn{flex:1 1 calc(50% - 10px);justify-content:center;padding:11px 12px;}.hp-btn.main{flex-basis:100%;}}
@media print{.hp-btns,.hp-send,.hp-more,.hp-cover a{box-shadow:none;}.hp-btns,.hs-row{display:none;}}
</style>"""


def page(it, rows, cat_label, langs_name, months, bw, finish, bk_name, pdflib) -> str:
    site = "https://renalcarematters.com"
    url = site + path(it["slug"])
    cap = caption(it)
    img, (w, h) = p1_info(it)
    og = f"{site}/images/og/handouts/{it['slug']}.jpg"
    kind = "booklet" if it.get("booklet") else "handout"
    open_href = it["pdf"] or it["page"]
    blank = ' target="_blank" rel="noopener"' if it["pdf"] else ""
    meta = []
    if it["pages"]:
        meta.append(f'<li>{it["pages"]} page{"s" if it["pages"] != 1 else ""}</li>')
    if it["pdf"]:
        meta.append("<li>PDF · A4</li>")
    if it["fillable"]:
        meta.append('<li class="f">Fillable on screen</li>')
    if len(it["languages"]) > 1:
        other = [langs_name[x] for x in it["languages"] if x != "en"]
        meta.append(f'<li class="lc" title="A small card inside the English PDF is also printed in these languages">'
                    f'Includes a {", ".join(other)} card</li>' if len(other) == 1 else
                    f'<li class="lc" title="A small card inside the English PDF is also printed in these languages">'
                    f'Includes {", ".join(other)} cards</li>')
    if it["reviewed"]:
        r = it["reviewed"]
        meta.append(f"<li>Reviewed {months[r.month - 1]} {r.day}, {r.year}</li>")
    data = (f'data-share-url="{esc(url)}" data-share-title="{esc(it["title"])}" data-share-text="{esc(cap)}"')
    btns = []
    if it["pdf"]:
        btns.append(f'<a class="hp-btn main" href="{esc(it["pdf"])}" download type="application/pdf">{ICON["dl"]}Download the PDF</a>')
    else:
        btns.append(f'<a class="hp-btn main" href="{esc(it["page"])}">{ICON["eye"]}Open the printable form</a>')
    btns.append(f'<button type="button" class="hp-btn sh hs-native" {data}>{ICON["share"]}Share this {kind}</button>')
    if it.get("booklet"):
        btns.append(f'<button type="button" class="hp-btn ho-bk" data-pdf="{esc(it["pdf"])}" data-slug="{esc(it["slug"])}" '
                    f'data-title="{esc(it["title"])}" data-pages="{it["pages"]}" aria-haspopup="dialog">{ICON["fold"]}Print as a booklet</button>')
    if it["pdf"]:
        btns.append(f'<a class="hp-btn" href="/downloads/prepare?h={esc(it["slug"])}">{ICON["pen"]}Prepare &amp; print</a>')
    links = []
    if it["pdf"]:
        links.append(f'<a href="{esc(it["pdf"])}" target="_blank" rel="noopener">Open the PDF in a new tab</a>')
    if it["guide"]:
        links.append(f'<a href="/guides/{esc(it["guide"])}">Read the full guide</a>')
    if it["html"]:
        links.append(f'<a href="{esc(it["html"])}">Read it as a web page</a>')
    cat = it["category"]
    tl_page = bool(it.get("tl_of"))
    if tl_page:   # Dec 16 2026: Taglish copy of a handout; hero buttons in Taglish
        L = dict(dl="I-download ang PDF", sh=f"I-share ang {kind} na ito", bk="I-print bilang booklet", pr="Ihanda at i-print",
                 tag=f"Libreng {kind} · Taglish", tap="I-tap ang cover para buksan ang PDF")
        btns = [b.replace("Download the PDF", L["dl"]).replace(f"Share this {kind}", L["sh"])
                 .replace("Print as a booklet", L["bk"]).replace("Prepare &amp; print", L["pr"]) for b in btns]
    lsw = ""
    other = it.get("tl_of") or (it["tl"]["slug"] if it.get("tl") else None)
    if other:
        en_href, tl_href = (path(other), path(it["slug"])) if tl_page else (path(it["slug"]), path(other))
        lsw = ('<div class="hp-lsw" role="group" aria-label="Language of this handout">'
               '<span class="hp-lsw-l" aria-hidden="true">Read in</span>'
               f'<a href="{en_href}" lang="en" data-ho-lang="en"{" aria-current=\"page\"" if not tl_page else ""}>English</a>'
               f'<a href="{tl_href}" lang="tl" data-ho-lang="tl"{" aria-current=\"page\"" if tl_page else ""}>Taglish</a></div>'
               '<script>document.currentScript.previousElementSibling.addEventListener("click",function(e){var a=e.target.closest("a");'
               'if(a)try{localStorage.setItem("rcm-ho-lang",a.getAttribute("data-ho-lang"));}catch(_){}});</script>')
    hero = f"""<section class="hp-hero"><div class="hp-in"><div class="hp-copy">
<nav class="hp-crumb" aria-label="Breadcrumb"><a href="/downloads/">Handouts &amp; Booklets</a><span aria-hidden="true">›</span><a href="/downloads/?cat={cat}#browse">{esc(cat_label[cat])}</a></nav>
<p class="hp-tag">{L["tag"] if tl_page else f"Free {kind} · {esc(cat_label[cat])}"}</p>
{lsw}<h1{' lang="tl"' if tl_page else ""}>{esc(it["title"])}</h1>
<p class="hp-lead"{' lang="tl"' if tl_page else ""}>{esc(cap)}</p>
<ul class="hp-meta" aria-label="Details">{"".join(meta)}</ul>
<div class="hp-btns">{"".join(btns)}</div>
<p class="hp-links">{" · ".join(links)}</p>
</div>
<figure class="hp-cover"><a href="{esc(open_href)}"{blank} aria-label="Open {esc(it["title"])}"><img src="{esc(img)}" width="{w}" height="{h}" alt="First page of {esc(it["title"])}" fetchpriority="high"></a>
<figcaption>{L["tap"] if tl_page else f"Tap the cover to open the {chr(80)+chr(68)+chr(70) if it[chr(112)+chr(100)+chr(102)] else chr(102)+chr(111)+chr(114)+chr(109)}"}</figcaption></figure>
</div></section>"""

    send = f"""<section class="hp-sec" id="send" aria-labelledby="send-h"><h2 id="send-h">Send it to a patient or family</h2>
<p>Share this page instead of the PDF file. The person sees the cover, the title and what it is for first, then downloads or prints it themselves.</p>
<div class="hp-send"><div>
<p class="hp-msgl">What they will receive</p>
<p class="hp-msg"><b>{esc(it["title"])}</b>{esc(cap)}<span>{esc(url.replace("https://", ""))}</span></p>
<div class="hs-row" data-hs-row {data}></div>
<p class="hp-tip">On a phone, <b>Share this {kind}</b> opens your phone&rsquo;s share menu (WhatsApp, Viber, Messenger, SMS and the rest). <b>Copy message</b> copies the title, the line above and the link, ready to paste.</p>
</div>
<div class="hp-qr"><div class="q" data-hs-qr="{esc(url)}" role="img" aria-label="QR code for this page"></div><p>In clinic: let them scan this with the phone camera.</p></div>
</div></section>"""

    paras = [it["desc"]] + ([it["teaser"]] if it.get("teaser") and it["teaser"] != it["desc"] else [])
    inside = ('<section class="hp-sec" aria-labelledby="in-h"><h2 id="in-h">What is inside</h2><div class="hp-inside">'
              + "".join(f"<p>{esc(x)}</p>" for x in paras) + "</div></section>")

    note = """<section class="hp-sec"><p class="hp-note"><b>Education, not personal medical advice.</b> Your own targets (blood pressure, weight, fluid allowance, potassium, phosphorus and the rest) are left as write-in blanks on purpose: ask your care team for yours. Free to print and share unchanged, with the credit &ldquo;&copy; renalcarematters.com&rdquo; (CC BY-NC-ND 4.0).</p></section>"""

    same = [r for r in rows if r["published"] and r["category"] == cat and r["slug"] != it["slug"] and not r.get("tl_of")
            and r["slug"] != it.get("tl_of")]
    same.sort(key=lambda r: (r.get("added") is None, -(r["added"].toordinal() if r.get("added") else 0), r["title"].lower()))
    more = ""
    if same:
        more = (f'<section class="hp-sec" aria-labelledby="more-h"><h2 id="more-h">More in {esc(cat_label[cat])}</h2><div class="hp-more">'
                + "".join(f'<a href="{path(r["slug"])}"><img src="{esc(r["thumb"])}" alt="" width="54" height="76" loading="lazy" decoding="async"><span>{esc(r["title"])}</span></a>' for r in same[:8])
                + f'</div><p style="margin-top:14px"><a href="/downloads/">See all handouts and booklets →</a></p></section>')

    body = hero + '\n<main class="hp-main">\n' + "\n".join([inside, send, note, more]) + "\n</main>"
    desc = cap if len(cap) > 60 else it["desc"]
    jsonld = json.dumps({"@context": "https://schema.org", "@type": "WebPage", "name": it["title"], "url": url,
                         "description": it["desc"], "inLanguage": "tl" if it.get("tl_of") else "en",
                         "isPartOf": {"@type": "CollectionPage", "name": "Handouts & Booklets", "url": site + "/downloads/"},
                         "breadcrumb": {"@type": "BreadcrumbList", "itemListElement": [
                             {"@type": "ListItem", "position": 1, "name": "Handouts & Booklets", "item": site + "/downloads/"},
                             {"@type": "ListItem", "position": 2, "name": it["title"], "item": url}]},
                         "mainEntity": {"@type": "DigitalDocument", "name": it["title"], "url": site + open_href,
                                        "license": "https://creativecommons.org/licenses/by-nc-nd/4.0/",
                                        **({"encodingFormat": "application/pdf", "numberOfPages": it["pages"]} if it["pdf"] else {}),
                                        **({"dateModified": it["reviewed"].isoformat()} if it["reviewed"] else {})}},
                        ensure_ascii=False).replace("</", "<\\/")
    head = f"""<title>{esc(it["title"])} · Handouts &amp; Booklets · Renal Care Matters</title>
<meta name="description" content="{esc(it["desc"])}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Renal Care Matters">
<meta property="og:title" content="{esc(it["title"])}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og}">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Cover of the free {kind} {esc(it["title"])}">
<meta property="og:locale" content="en_PH">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(it["title"])}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{og}">
<script type="application/ld+json">{jsonld}</script>"""
    tail = (f'<script defer src="{QR_JS}"></script>\n<script defer src="/assets/{share_js()}"></script>'
            + (f'\n<script defer src="/assets/{bk_name}" data-pdflib="{pdflib}"></script>' if it.get("booklet") else ""))
    rel = f"handouts/{name(it['slug'])}.html"
    return finish(bw.shell(rel, head, CSS, body, tail), rel, hero=False)


def build(rows, cat_label, langs_name, months, bw, finish, bk_name, pdflib, check: bool):
    """Returns ({path: bytes}, [stale image paths], [old pages to delete])."""
    pub = [r for r in rows if r["published"]]
    imgs = images(pub, cat_label, check)
    out = {SHARE_SRC.parent / share_js(): SHARE_SRC.read_bytes()}
    for it in pub:
        out[OUT / f"{name(it['slug'])}.html"] = page(it, rows, cat_label, langs_name, months, bw, finish, bk_name, pdflib).encode("utf-8")
    old = [p for p in OUT.glob("*.html") if p not in out] if OUT.exists() else []
    old += [p for p in SHARE_SRC.parent.glob("handout-share.*.js") if p.name != share_js()]
    return out, imgs, old
