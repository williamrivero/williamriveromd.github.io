"""Patient education packet builder, /downloads/packet (Dec 23 2026, William: "Let clinicians assemble multiple handouts into
one printable, shareable PDF"). Called by build_handouts_index.py; the behavior is in assets/handout-packet.js (edit that,
then run the builder, which writes the fingerprinted copy)."""
import hashlib
import html
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SRC = REPO / "assets" / "handout-packet.js"
SITE = "https://renalcarematters.com"
QR_JS = "/assets/vendor/qrcode-generator.js"
MAX = 12   # handouts in one packet: the cover's list and a phone's memory both stay comfortable


def js_name() -> str:
    return f"handout-packet.{hashlib.sha256(SRC.read_bytes()).hexdigest()[:10]}.js"


def esc(s) -> str:
    return html.escape(str(s), quote=True)


def _version(r) -> dict:
    return {"s": r["slug"], "t": r["title"], "f": r["pdf"], "n": r["pages"], "b": (REPO / r["pdf"].lstrip("/")).stat().st_size}


def catalog(rows, cats) -> list:
    order = [c[0] for c in cats]
    pub = [r for r in rows if r["published"] and r["pdf"] and r["pages"]]
    out = []
    for r in sorted(pub, key=lambda r: (order.index(r["category"]), r["title"].lower())):
        h = _version(r)
        q = " ".join([r["title"], r["desc"], r["keywords"], dict((c[0], c[1]) for c in cats)[r["category"]]])
        h.update(c=r["category"], d=r["desc"], i=r["thumb"], u=r["landing"])
        if r.get("tl"):
            h["tl"] = _version(r["tl"])
            q += " taglish tagalog " + r["tl"]["title"]
        h["q"] = " ".join(q.lower().split())
        out.append(h)
    return out


CSS = r"""<style id="pk-css">
.pk-hero{background:linear-gradient(135deg,#fdf1cf 0%,#f7f0e2 60%,#e6f3ee 100%);}
html[data-theme~="dark"] .pk-hero{background:linear-gradient(135deg,#2b210c 0%,#1f1a12 55%,#10292b 100%);}
.pk-hero .in{max-width:1220px;padding:26px 20px 22px;}
.pk-hero .w-tag{color:#6b4a00;background:rgba(146,113,10,.12);border-color:rgba(146,113,10,.3);}
html[data-theme~="dark"] .pk-hero .w-tag{color:#f3d27a;background:rgba(243,210,122,.1);border-color:rgba(243,210,122,.32);}
.pk-hero .w-crumb a{color:#6b4a00;} html[data-theme~="dark"] .pk-hero .w-crumb a{color:#f3d27a;}
.pk-main [hidden]{display:none!important;}
.pk-main{max-width:1220px;}
.pk-main h2{font:800 clamp(20px,2.2vw,24px)/1.25 Inter,system-ui,sans-serif;color:var(--navy);margin:0;}
html[data-theme~="dark"] .pk-main h2{color:#fff;}
.pk-grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(360px,440px);gap:32px;align-items:start;margin-top:22px;}
.pk-shared,.pk-msg{margin:18px 0 0;padding:12px 16px;border-radius:12px;background:#fff8e6;border:1px solid #ecd08a;color:#3d3426;font-size:15.5px;}
html[data-theme~="dark"] .pk-shared,html[data-theme~="dark"] .pk-msg{background:rgba(243,210,122,.1);border-color:rgba(243,210,122,.35);color:#e4dccb;}
.pk-main input:not([type=checkbox]),.pk-main select,.pk-main textarea{width:100%;min-height:44px;padding:9px 12px;border-radius:10px;border:1px solid var(--border);background:var(--card);color:var(--text);font:500 16px/1.4 Manrope,system-ui,sans-serif;}
.pk-main input::placeholder,.pk-main textarea::placeholder{color:var(--muted);opacity:1;}
.pk-main textarea{min-height:92px;resize:vertical;display:block;}
.pk-find{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,240px);gap:8px;margin:12px 0 0;}
.pk-find label,.pk-f label{display:block;font:700 13.5px/1.3 Inter,system-ui,sans-serif;color:var(--text-mid);}
.pk-find label input,.pk-find label select,.pk-f label input,.pk-f label textarea{margin-top:5px;}
.pk-hits{margin:12px 0 0;font:600 14px/1.3 Inter,system-ui,sans-serif;color:var(--muted);}
.pk-lib{list-style:none;margin:6px 0 0;padding:0;}
.pk-h{display:grid;grid-template-columns:52px minmax(0,1fr) auto;gap:14px;align-items:center;padding:12px 0;border-bottom:1px solid var(--border);}
.pk-h img{display:block;width:52px;height:73px;object-fit:cover;object-position:50% 0;border-radius:4px;background:#fff;box-shadow:0 0 0 1px var(--border);}
.pk-h a{display:block;font:700 16px/1.3 Inter,system-ui,sans-serif;color:var(--text);text-decoration:none;} .pk-h a:hover{text-decoration:underline;}
.pk-h p{margin:3px 0 2px;font-size:14.5px;line-height:1.45;color:var(--text-mid);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;}
.pk-h small{font-size:13.5px;color:var(--muted);}
.pk-b,.pk-add{display:inline-flex;align-items:center;justify-content:center;gap:7px;min-height:44px;padding:9px 16px;border-radius:10px;border:1px solid #92710a;background:transparent;color:#5c3f00;font:700 15px/1.15 Inter,system-ui,sans-serif;cursor:pointer;}
.pk-b:hover,.pk-add:hover{background:#fff8e6;}
.pk-main svg{width:18px;height:18px;flex:none;fill:none;stroke:currentColor;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round;}
.pk-add{min-width:98px;}
.pk-add[aria-pressed="true"],.pk-b.main{background:#6b4a00;border-color:#6b4a00;color:#fff;}
.pk-b.main:hover{background:#7f5a06;}
html[data-theme~="dark"] .pk-b,html[data-theme~="dark"] .pk-add{color:#f3d27a;border-color:rgba(243,210,122,.55);}
html[data-theme~="dark"] .pk-b:hover,html[data-theme~="dark"] .pk-add:hover{background:rgba(243,210,122,.1);}
html[data-theme~="dark"] .pk-add[aria-pressed="true"],html[data-theme~="dark"] .pk-b.main{background:#f3d27a;border-color:#f3d27a;color:#1f1a12;}
.pk-main button:disabled{opacity:.45;cursor:default;}
.pk-main button:focus-visible,.pk-main input:focus-visible,.pk-main select:focus-visible,.pk-main textarea:focus-visible,.pk-main a:focus-visible,.pk-main summary:focus-visible{outline:3px solid #b8860b;outline-offset:2px;}
#pk-more{margin:16px 0 0;}
.pk-panel{position:sticky;top:72px;max-height:calc(100vh - 88px);overflow:auto;overscroll-behavior:contain;padding:20px;background:var(--card);border:1px solid var(--border);border-radius:14px;}
.pk-top{display:flex;align-items:center;justify-content:space-between;gap:12px;}
.pk-x{min-height:44px;padding:0 4px;border:0;background:none;color:var(--teal);font:700 14.5px/1 Inter,system-ui,sans-serif;text-decoration:underline;text-underline-offset:3px;cursor:pointer;}
.pk-empty{margin:10px 0 0;color:var(--text-mid);}
.pk-list{list-style:none;margin:8px 0 0;padding:0;}
.pk-list li{display:grid;grid-template-columns:20px minmax(0,1fr) auto;gap:8px;padding:12px 0;border-bottom:1px solid var(--border);}
.pk-no{font:800 15px/1.35 Inter,system-ui,sans-serif;color:var(--muted);}
.pk-it b{display:block;font:700 15px/1.35 Inter,system-ui,sans-serif;color:var(--text);}
.pk-opt{display:flex;flex-wrap:wrap;gap:8px 12px;align-items:center;margin-top:8px;}
.pk-lang{display:inline-flex;border:1px solid var(--border);border-radius:10px;overflow:hidden;}
.pk-lang button{min-height:44px;padding:0 11px;border:0;background:transparent;color:var(--text-mid);font:700 13.5px/1 Inter,system-ui,sans-serif;cursor:pointer;}
.pk-lang button[aria-pressed="true"]{background:#1f3864;color:#fff;} html[data-theme~="dark"] .pk-lang button[aria-pressed="true"]{background:#8fd3d8;color:#0f1520;}
.pk-lang button:focus-visible{outline-offset:-3px!important;}
html[data-theme~="dark"] .pk-main input,html[data-theme~="dark"] .pk-main select{color-scheme:dark;}
.pk-pp{display:inline-flex;align-items:center;gap:8px;font:600 13.5px/1 Inter,system-ui,sans-serif;color:var(--text-mid);}
.pk-main .pk-pp input{width:92px;padding:6px 10px;}
.pk-main input[aria-invalid="true"]{border-color:#b42318;}
.pk-bad,.pk-status.err{color:#b42318;} html[data-theme~="dark"] .pk-bad,html[data-theme~="dark"] .pk-status.err{color:#fca5a5;}
.pk-bad{margin:6px 0 0;font-size:14px;}
.pk-mv{display:flex;align-self:start;}
.pk-mv button{display:flex;align-items:center;justify-content:center;width:36px;height:44px;padding:0;border:0;border-radius:8px;background:none;color:var(--text-mid);cursor:pointer;} .pk-mv button:hover:not(:disabled){background:var(--soft);}
.pk-chk{display:flex;gap:10px;align-items:center;min-height:44px;margin-top:8px;font:600 15px/1.4 Manrope,system-ui,sans-serif;color:var(--text);cursor:pointer;}
.pk-chk input{width:22px;height:22px;margin:0;flex:none;accent-color:#6b4a00;} html[data-theme~="dark"] .pk-chk input{accent-color:#f3d27a;}
.pk-f{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:4px 0 8px;} .pk-f .w{grid-column:1/-1;}
.pk-f label{min-width:0;} .pk-f input{min-width:0;}
.pk-main .pk-small{margin:5px 0 0;font-size:14px;line-height:1.5;color:var(--muted);} .pk-small:empty{display:none;}
.pk-sum{margin:14px 0 10px;font:700 15px/1.4 Inter,system-ui,sans-serif;color:var(--text);}
.pk-out{display:grid;grid-template-columns:1fr 1fr;gap:8px;} .pk-out .main{grid-column:1/-1;}
.pk-status{margin:10px 0 0;min-height:22px;font:600 14.5px/1.5 Manrope,system-ui,sans-serif;color:var(--text-mid);}
.pk-sr{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);}
.pk-jump{display:none;}
.pk-how{margin:44px 0 0;padding-top:26px;border-top:1px solid var(--border);max-width:820px;} .pk-how p{margin:10px 0 0;color:var(--text-mid);font-size:16.5px;line-height:1.65;}
@media (max-width:960px){.pk-grid{grid-template-columns:minmax(0,1fr);gap:28px;}
 .pk-panel{position:static;max-height:none;scroll-margin-top:68px;}
 .pk-jump{display:flex;justify-content:space-between;align-items:center;position:sticky;top:56px;z-index:20;min-height:48px;margin:12px 0 0;padding:0 16px;border-radius:0 0 12px 12px;background:#6b4a00;color:#fff;font:700 15px/1.2 Inter,system-ui,sans-serif;text-decoration:none;}
 html[data-theme~="dark"] .pk-jump{background:#f3d27a;color:#1f1a12;}}
@media (max-width:600px){.pk-hero .in{padding:20px 16px 18px;}.pk-find{grid-template-columns:minmax(0,1fr);}
 .pk-h{gap:10px;} .pk-add{min-width:48px;padding:9px 12px;} .pk-add span{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);}
 .pk-panel{padding:16px 14px;} .pk-mv button{width:40px;}
 .pk-list li{grid-template-columns:18px minmax(0,1fr);} .pk-mv{grid-column:2;}}
.pk-main .pk-jump[data-off]{visibility:hidden;}
</style>"""


def page(rows, cats, bw, finish, bk_name, pdflib, share_js) -> str:
    cat = catalog(rows, cats)
    cfg = json.dumps({"pdflib": pdflib, "qr": QR_JS, "max": MAX, "handouts": cat}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    used = {h["c"] for h in cat}
    opts = "".join(f'<option value="{k}">{esc(l)}</option>' for k, l, _ in cats if k in used)
    url = f"{SITE}/downloads/packet"
    desc = (f"Choose from {len(cat)} free kidney-care handouts, set the order, add a cover page for your patient, and print, save or "
            "share them as one PDF. Nothing is uploaded.")
    meta = f"""<title>Patient education packet builder · Renal Care Matters</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Renal Care Matters">
<meta property="og:title" content="Kidney care packet: handouts in one PDF">
<meta property="og:description" content="Open this packet to read, print or save its free kidney-care handouts as one PDF, or build your own.">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/images/og/handouts.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Printable handouts and booklets on renalcarematters.com">
<meta name="twitter:card" content="summary_large_image">"""
    body = f"""<section class="w-hero pk-hero"><div class="in">
<nav class="w-crumb" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">›</span><a href="/downloads/">Handouts &amp; Booklets</a><span aria-hidden="true">›</span><span>Packet builder</span></nav>
<span class="w-tag">Packet builder</span>
<h1>Build a patient education packet</h1>
<p class="w-lead">Pick the handouts your patient needs, put them in order, and print or share them as one PDF.</p>
</div></section>
<main class="w-main pk-main">
<noscript><p class="pk-msg">The packet builder needs JavaScript. You can still <a href="/downloads/">download the handouts</a> one at a time.</p></noscript>
<div id="pk" hidden>
<a class="pk-jump" id="pk-jump" href="#pk-panel" hidden><span id="pk-jump-n"></span><span>Go to your packet ↓</span></a>
<p class="pk-shared" id="pk-shared" hidden><b>This packet was prepared for you to open.</b> Save it as one PDF or print it below. You can also add or remove handouts.</p>
<div class="pk-grid">
<section aria-labelledby="pk-lib-h"><h2 id="pk-lib-h">Choose handouts</h2>
<form class="pk-find" id="pk-find" role="search"><label>Search<input id="pk-q" type="search" placeholder="Potassium, fistula, PhilHealth" autocomplete="off"></label>
<label>Category<select id="pk-cat"><option value="">All categories</option>{opts}</select></label></form>
<p class="pk-hits" id="pk-hits" aria-live="polite"></p>
<ul class="pk-lib" id="pk-lib"></ul>
<button type="button" class="pk-b" id="pk-more" hidden></button></section>
<section class="pk-panel" id="pk-panel" aria-labelledby="pk-h"><form id="pk-form" autocomplete="off">
<div class="pk-top"><h2 id="pk-h">Your packet (<span id="pk-n">0</span>)</h2></div>
<p class="pk-empty" id="pk-empty">No handouts yet. Tap Add beside a handout; up to {MAX} fit in one packet.</p>
<div id="pk-full" hidden>
<ol class="pk-list" id="pk-list"></ol>
<button type="button" class="pk-x" id="pk-clear">Clear the packet and cover</button>
<label class="pk-chk"><input type="checkbox" id="pk-cover" checked> Add a cover page</label>
<div class="pk-f" id="pk-fields">
<label class="w">Title<input id="pk-title" type="text" maxlength="80" placeholder="Your kidney care packet"></label>
<label class="w">Patient&rsquo;s name (optional)<input id="pk-name" type="text" maxlength="80"></label>
<label>Date<input id="pk-date" type="date"></label>
<label>Clinician<input id="pk-clin" type="text" maxlength="160"></label>
<label class="w">Clinic<input id="pk-clinic" type="text" maxlength="160"><span class="pk-small" id="pk-clinic-n" aria-live="polite"></span></label>
<label class="w">Message to the patient (optional)<textarea id="pk-msg" maxlength="900" placeholder="What to read first, targets, next visit"></textarea></label>
<p class="pk-small w">What you type here stays in this browser tab and prints on the cover only. It is not uploaded, saved, or added to the packet link, the share text or the PDF&rsquo;s properties. Clear the packet before you start the next patient.</p>
</div>
<label class="pk-chk"><input type="checkbox" id="pk-sheet"> Two-sided printing: start each handout on a new sheet</label>
<p class="pk-sum" id="pk-sum"></p>
<p class="pk-small" id="pk-big" hidden>This is a large file. Many email services stop at 25 MB, so share the link instead or choose fewer pages.</p>
<div class="pk-out">
<button type="button" class="pk-b main" id="pk-save">Save as one PDF</button>
<button type="button" class="pk-b" id="pk-print">Print</button>
<button type="button" class="pk-b" id="pk-book">Print as booklet</button>
<button type="button" class="pk-b" id="pk-link" data-share-url="{url}" data-share-title="Your kidney care packet" data-share-text="">Share link</button>
<button type="button" class="pk-b" id="pk-file">Share PDF file</button>
</div>
<p class="pk-status" id="pk-status" role="status"></p>
<button type="button" class="pk-b main" id="pk-ready" hidden>Share now</button>
</div></form></section>
</div>
<p class="pk-sr" id="pk-say" role="status"></p>
<section class="pk-how" aria-labelledby="pk-how-h"><h2 id="pk-how-h">Good to know</h2>
<p><b>Share link</b> opens this same set of handouts on the patient&rsquo;s phone, without the cover details. <b>Share PDF file</b> sends the finished packet, cover included, so check the name and the recipient first.</p>
<p>Fillable boxes print as blank boxes to write in. To type into a handout, highlight it or add notes, use <a href="/downloads/prepare">Prepare &amp; print</a> for that handout.</p>
<p>These handouts are general education. Go through the packet with your patient and write their own targets in the blanks.</p></section>
</div>
</main>"""
    tail = (f'<script type="application/json" id="pk-config">{cfg}</script>\n'
            f'<script defer src="/assets/{bk_name}" data-pdflib="{pdflib}"></script>\n'
            f'<script defer src="/assets/{share_js}"></script>\n'
            f'<script defer src="/assets/{js_name()}"></script>')
    return finish(bw.shell("downloads/packet.html", meta, CSS, body, tail), "downloads/packet.html", hero=False)


# ------------------------------------------------------------ /downloads/ : "Select several", then Add on every tile with a PDF
TILE_ICON = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path class="a" d="M12 5v14M5 12h14"/><path class="b" d="M5 12.5l4.5 4.5L19 7.5"/></svg>')
TILE_CSS = r"""
.ho-view{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin-left:auto;}
.ho-sel{border:1px solid var(--border);border-radius:10px;background:var(--card);}
.ho-sel[aria-pressed="true"]{background:#1A6B72;border-color:#1A6B72;color:#fff;}
html[data-theme~="dark"] .ho-sel[aria-pressed="true"]{background:#7fd6c4;border-color:#7fd6c4;color:#0f1520;}
.ho-pk{display:none;border:2px solid #1A6B72;background:transparent;color:#0e4a50;cursor:pointer;}
.ho-pk .b,.ho-pk[aria-pressed="true"] .a{display:none;} .ho-pk[aria-pressed="true"] .b{display:inline;}
.ho-pk[aria-pressed="true"]{background:#1A6B72;color:#fff;}
html[data-theme~="dark"] .ho-pk{border-color:#7fd6c4;color:#7fd6c4;}
html[data-theme~="dark"] .ho-pk[aria-pressed="true"]{background:#7fd6c4;color:#0f1520;}
.ho-pk:focus-visible,.ho-sel:focus-visible,.ho-tray a:focus-visible,.ho-tray button:focus-visible{outline:3px solid #b8860b;outline-offset:2px;}
html.ho-picking .ho-acts .ho-pk{display:flex;} html.ho-picking .ho-btn-main[type="application/pdf"]{display:none;}
html.ho-picking .ho-card.in{border-color:#1A6B72;box-shadow:0 0 0 2px #1A6B72;} html[data-theme~="dark"].ho-picking .ho-card.in{border-color:#7fd6c4;box-shadow:0 0 0 2px #7fd6c4;}
.ho-tray{display:none;position:fixed;left:50%;bottom:18px;transform:translateX(-50%);z-index:60;align-items:center;gap:8px;max-width:calc(100vw - 24px);box-sizing:border-box;padding:8px 8px 8px 18px;border-radius:14px;background:#071b42;color:#fff;font:700 15px/1.2 Inter,system-ui,sans-serif;box-shadow:0 10px 30px rgba(7,27,66,.35);}
html.ho-picking .ho-tray{display:flex;} html[data-theme~="dark"] .ho-tray{box-shadow:0 0 0 1px #3a4a66,0 10px 30px rgba(0,0,0,.5);}
.ho-tray p{margin:0 10px 0 0;color:#fff;font:inherit;white-space:nowrap;}
.ho-tray a,.ho-tray button{display:inline-flex;align-items:center;justify-content:center;min-height:44px;padding:0 16px;border-radius:10px;border:0;font:inherit;white-space:nowrap;text-decoration:none;cursor:pointer;}
.ho-tray a{background:#f3d27a;color:#1f1a12;} .ho-tray a[hidden]{display:none;} .ho-tray button{background:transparent;color:#fff;box-shadow:inset 0 0 0 1px rgba(255,255,255,.45);}
@media (max-width:600px){.ho-view{margin-left:0;width:100%;justify-content:space-between;}
 .ho-tray{left:0;right:0;bottom:0;transform:none;max-width:none;border-radius:14px 14px 0 0;padding:10px 12px calc(10px + env(safe-area-inset-bottom,0px)) 16px;} .ho-tray p{margin-right:auto;}
 html.ho-picking .rcm-tb{display:none!important;}}
@media print{.ho-tray{display:none!important;}}
"""
TRAY = ('<div class="ho-tray" id="ho-tray" role="region" aria-label="Your packet"><p id="ho-pks" role="status"></p>'
        '<a id="ho-pkl" href="/downloads/packet">Open packet</a><button type="button" id="ho-pkd">Done</button></div>')
_STORE = r"""var K='rcm-packet',MAX=__MAX__;
function get(){try{var a=JSON.parse(localStorage.getItem(K)||'[]');return Array.isArray(a)?a.filter(function(x){return x&&typeof x.s==='string';}):[];}catch(e){return [];}}
function base(s){return s.replace(/-tl$/,'');}
function flip(s,tl){var a=get(),n=a.filter(function(x){return base(x.s)!==s;});
 if(n.length===a.length){if(a.length>=MAX)return false;n.push({s:tl?s+'-tl':s,p:''});}
 try{localStorage.setItem(K,JSON.stringify(n));}catch(_){location.href='/downloads/packet?h='+encodeURIComponent(s.replace(/^rcm-/,''));}return true;}
""".replace("__MAX__", str(MAX))
TILE_JS = r"""<script id="ho-pk-js">(function(){
/* Packet builder (tools/handouts/packet_page.py): "Select several" turns every tile into a pick; picks go to localStorage rcm-packet. */
__STORE__var H=document.documentElement,sel=document.getElementById('ho-sel'),link=document.getElementById('ho-pkl'),say=document.getElementById('ho-pks'),done=document.getElementById('ho-pkd');
function on(){return H.classList.contains('ho-picking');}
function draw(full){var has={},a=get();a.forEach(function(x){has[base(x.s)]=1;});
 document.querySelectorAll('.ho-pk').forEach(function(b){var p=!!has[b.getAttribute('data-slug')],t=b.getAttribute('data-title');b.setAttribute('aria-pressed',String(p));
  b.lastChild.textContent=p?'Added':'Add';b.setAttribute('aria-label',(p?'Added, remove from packet: ':'Add to packet: ')+t);b.closest('.ho-card').classList.toggle('in',p);});
 sel.textContent=!on()&&a.length?'Select several ('+a.length+')':'Select several';link.hidden=!a.length;
 say.textContent=full?'Full: '+MAX+' is the most':a.length?a.length+' selected':'Tap to add';}
function mode(v){H.classList.toggle('ho-picking',v);sel.setAttribute('aria-pressed',String(v));draw();}
sel.addEventListener('click',function(){mode(!on());});
done.addEventListener('click',function(){mode(false);sel.focus({preventScroll:true});});
document.addEventListener('click',function(e){if(!on()||!e.target.closest)return;var c=e.target.closest('.ho-card'),b=c&&c.querySelector('.ho-pk');if(!b)return;
 e.preventDefault();draw(!flip(b.getAttribute('data-slug'),c.getAttribute('lang')==='tl'));});
addEventListener('storage',function(e){if(e.key===K)draw();});addEventListener('pageshow',function(e){if(e.persisted)draw();});draw();
})();</script>""".replace("__STORE__", _STORE)


def tile_button(it) -> str:
    if not (it["pdf"] and it["pages"]):
        return ""
    return (f'<button type="button" class="ho-btn ho-pk" data-slug="{esc(it["slug"])}" data-title="{esc(it["title"])}" aria-pressed="false" '
            f'aria-label="Add to packet: {esc(it["title"])}">{TILE_ICON}<span>Add</span></button>')


# ------------------------------------------------------------ /handouts/<name> : "Add to packet" (Dec 31 2026)
def page_button(it) -> str:
    if not (it["pdf"] and it["pages"]):
        return ""
    tl = bool(it.get("tl_of"))
    add, inn = ("Idagdag sa packet", "Nasa packet na") if tl else ("Add to packet", "In your packet")
    return (f'<button type="button" class="hp-btn hp-pk" hidden data-slug="{esc(it.get("tl_of") or it["slug"])}" data-tl="{int(tl)}" data-add="{add}" data-in="{inn}" '
            f'aria-pressed="false">{TILE_ICON}<span>{add}</span></button>')


PAGE_CSS = """
.hp-btn[hidden],.hp-pkl[hidden]{display:none;} .hp-pk{cursor:pointer;} .hp-pk .b,.hp-pk[aria-pressed="true"] .a{display:none;} .hp-pk[aria-pressed="true"] .b{display:inline;}
"""
PAGE_LINK = '<span class="hp-pkl" id="hp-pkl" hidden> · <a href="/downloads/packet"></a></span>'
PAGE_JS = r"""<script id="hp-pk-js">(function(){
__STORE__var b=document.querySelector('.hp-pk'),l=document.getElementById('hp-pkl');if(!b)return;
function draw(){var a=get(),p=a.some(function(x){return base(x.s)===b.getAttribute('data-slug');});b.setAttribute('aria-pressed',String(p));
 b.lastChild.textContent=b.getAttribute(p?'data-in':'data-add');l.hidden=!a.length;l.querySelector('a').textContent='Open your packet ('+a.length+')';}
b.hidden=false;b.addEventListener('click',function(){if(flip(b.getAttribute('data-slug'),b.getAttribute('data-tl')==='1'))draw();else b.lastChild.textContent='Packet is full ('+MAX+')';});
addEventListener('storage',function(e){if(e.key===K)draw();});addEventListener('pageshow',function(e){if(e.persisted)draw();});draw();
})();</script>""".replace("__STORE__", _STORE)
