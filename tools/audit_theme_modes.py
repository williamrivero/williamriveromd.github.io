#!/usr/bin/env python3
"""audit_theme_modes.py — check the appearance themes (Daylight / Twilight / Night: light / dim / dark) on one page per family.

Two checks, at 1280 px and 390 px (Dec 1 2026 theme audit, Dr. Rivero):
  1. Tap vs reload: selecting a theme in the Appearance panel on a page must give the same colors as opening the page
     fresh in that mode (html attributes, body.dark-mode mirror, and every element's color / background / border).
  2. Contrast (WCAG AA): every visible text >= 4.5:1 (large text >= 3:1), small icons and form-field outlines >= 3:1,
     walking the real background chain; text over pictures or gradients is checked against the rendered pixels.
     Animations and transitions are finished first, so fade-ins are judged at their end state.

Needs Playwright with Chromium (pip install playwright pillow && python3 -m playwright install chromium); it starts its
own static server on the repo. Not run in CI (the workflows have no browser); run it after changing theme CSS:

  python3 tools/audit_theme_modes.py                    # all families, both checks; exit 1 on any failure
  python3 tools/audit_theme_modes.py --pages about.html,review.html --modes dark,dim
  python3 tools/audit_theme_modes.py --no-toggle        # contrast only (faster)
  python3 tools/audit_theme_modes.py --details          # list every failure
"""
import argparse
import asyncio
import collections
import functools
import http.server
import io
import re
import socketserver
import sys
import threading
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
FAMILIES = [
    "index.html", "guides/index.html", "guides/hypophosphatemia-phosphate-wasting.html",
    "guides/hypophosphatemia-phosphate-wasting.html#clin", "guides/calc-kfre.html", "guides/calculators.html",
    "academy/index.html", "academy/attending-nephrologist-01-taking-responsibility.html", "academy/emergency-cards.html",
    "drugs/index.html", "drugs/metformin.html", "drugs/interactions.html", "drugs/supplements/index.html",
    "journal-club/index.html", "journal-club/avacopan-advocate-retraction.html", "atlas/index.html",
    "guides/nephrology-atlas-illustrations.html", "guides/nephrology-atlas-3d.html", "guides/nephrology-atlas-radiology.html",
    "guides/nephrology-atlas-videos.html", "watch/index.html", "updates.html", "kidney-care/index.html", "about.html", "review.html", "terms.html",
    "guides/normal-kidney-physiology.html", "paratus/index.html",
]
MODES = ["light", "dim", "dark"]
TOGGLES = '#darkToggle,#darkToggleF,#darkToggle2,#floatDarkBtn,#dark-toggle,[onclick*="toggleDark"]'
# Known, theme-independent exceptions: scroll-driven homepage cards whose opacity follows the scroll position,
# emoji glyphs (their colors are not CSS colors), disabled controls (exempt from WCAG 1.4.3).
IGNORE = re.compile(r"rcm-card-(title|role)|rcm-stackword|rcm-type-ghost|contact-icon|award-icon|atlas-orb|hero-rbc|hero-mol|particle|hx-wash")

FREEZE = ("*,*::before,*::after{animation-duration:.001s!important;animation-delay:0s!important;"
          "animation-iteration-count:1!important;transition-duration:0s!important;transition-delay:0s!important}")

CONTRAST_JS = r"""() => {
 function parse(c){if(!c)return null;let m=c.match(/rgba?\(([^)]+)\)/);if(m){const p=m[1].split(/[ ,\/]+/).filter(Boolean).map(Number);return [p[0],p[1],p[2],p.length>3?p[3]:1]}
  m=c.match(/color\(srgb ([^)]+)\)/);if(m){const n=m[1].replace('/',' ').split(/\s+/).filter(Boolean).map(Number);return [n[0]*255,n[1]*255,n[2]*255,n.length>3?n[3]:1]}return null}
 function lum(c){const a=c.slice(0,3).map(v=>{v/=255;return v<=0.03928?v/12.92:Math.pow((v+0.055)/1.055,2.4)});return 0.2126*a[0]+0.7152*a[1]+0.0722*a[2]}
 function blend(t,b){const a=t[3];return [t[0]*a+b[0]*(1-a),t[1]*a+b[1]*(1-a),t[2]*a+b[2]*(1-a),1]}
 function cr(a,b){const x=lum(a),y=lum(b);return (Math.max(x,y)+0.05)/(Math.min(x,y)+0.05)}
 function bgOf(el){let L=[],img=false,op=1;for(let e=el;e;e=e.parentElement){const cs=getComputedStyle(e);op*=+cs.opacity;if(cs.backgroundImage!=='none')img=true;const c=parse(cs.backgroundColor);if(c&&c[3]>0){L.push(c);if(c[3]>=0.99)break}}
  let base=[255,255,255,1];for(let i=L.length-1;i>=0;i--)base=blend(L[i],base);return [base,img,op]}
 function vis(el){const r=el.getBoundingClientRect();if(r.width<2||r.height<2)return null;for(let e=el;e;e=e.parentElement){const c=getComputedStyle(e);if(c.display==='none'||c.visibility==='hidden'||+c.opacity<0.05)return null}
  if(el.closest('.lang-hidden,[aria-hidden=true],script,style,noscript,template,canvas,#rc-theme-toast,:disabled,[disabled]'))return null;return r}
 function sel(el){const c=(typeof el.className==='string'?el.className:(el.className&&el.className.baseVal)||'').trim().split(/\s+/).slice(0,2).join('.');return el.tagName.toLowerCase()+(el.id?'#'+el.id:'')+(c?'.'+c:'')}
 const fails=[],cand=[];
 for(const el of document.body.querySelectorAll('*')){
  const isSvg=el.tagName.toLowerCase()==='svg';
  let txt='';if(!isSvg)for(const x of el.childNodes)if(x.nodeType===3)txt+=x.textContent;txt=txt.trim();
  const isField=/^(INPUT|SELECT|TEXTAREA)$/.test(el.tagName)&&!/^(hidden|checkbox|radio|range|color|file|submit|button|reset|image)$/.test(el.type);
  if(!txt&&!isSvg&&!isField)continue; if(isSvg&&el.parentElement&&el.parentElement.closest('svg'))continue;
  const r=vis(el);if(!r)continue;
  const cs=getComputedStyle(el);
  let fgc=cs.color,kind='text',need;
  const fs=parseFloat(cs.fontSize),bold=+cs.fontWeight>=700;
  if(isSvg){ if(r.width>64||r.height>64||r.width<8)continue;
    const sh=el.querySelector('path,circle,rect,line,polyline,polygon');if(!sh)continue;const ss=getComputedStyle(sh);
    fgc=(ss.stroke&&ss.stroke!=='none')?ss.stroke:ss.fill; if(!parse(fgc))continue; kind='icon';need=3;}
  else if(isField&&!txt){ fgc=cs.borderTopColor;kind='field-border';need=3; if(parseFloat(cs.borderTopWidth)<1)continue;}
  else need=(fs>=24||(bold&&fs>=18.66))?3:4.5;
  const fg=parse(fgc);if(!fg)continue;
  let [bg,img,op]=bgOf(isField?el.parentElement:el);
  let f=blend([fg[0],fg[1],fg[2],fg[3]*op],bg);
  let ratio=cr(f,bg);
  if(isField){const own=parse(cs.backgroundColor);if(own&&own[3]>0.5){ratio=Math.max(ratio,cr(blend(own,bg),bg))}}
  // A gradient or picture has no background-color to measure, so always check those against the rendered pixels.
  if(ratio<need||img){const rec={r:+ratio.toFixed(2),need,kind,sel:sel(el),fg:fgc,bg:'rgb('+bg.slice(0,3).map(Math.round)+')',t:(txt||el.getAttribute('aria-label')||'').slice(0,40),
     box:[r.left+scrollX,r.top+scrollY,r.width,r.height],path:(()=>{let o=[],e=el;while(e&&e!==document.body&&o.length<4){o.push(e.tagName.toLowerCase()+(typeof e.className==='string'&&e.className.trim()?'.'+e.className.trim().split(/\s+/)[0]:'')+(e.id?'#'+e.id:''));e=e.parentElement}return o.join(' ')})()};
   if(img)cand.push(rec);else fails.push(rec)}
 }
 return {fails,cand};
}"""

SNAP_JS = r"""() => {
 const d=document.documentElement,s={};let i=0;
 for(const e of document.querySelectorAll('body *')){i++;if(i>4000)break;const c=getComputedStyle(e);if(c.display==='none')continue;
  const k=(e.id?'#'+e.id:'')+'>'+(typeof e.className==='string'?e.className:'')+'>'+i;
  s[k]=[c.color,c.backgroundColor,c.borderTopColor,c.backgroundImage.slice(0,60)];}
 return {a:[d.getAttribute('data-theme')==='dark'?'dark':'light',d.getAttribute('data-shade')||'',d.getAttribute('data-theme-mode'),document.body.classList.contains('dark-mode')],s};
}"""


def lum(c):
    a = [v / 255 for v in c[:3]]
    a = [v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4 for v in a]
    return 0.2126 * a[0] + 0.7152 * a[1] + 0.0722 * a[2]


def ratio(a, b):
    x, y = lum(a), lum(b)
    return (max(x, y) + 0.05) / (min(x, y) + 0.05)


def parse(c):
    m = re.search(r"rgba?\(([^)]+)\)", c)
    if m:
        p = [float(x) for x in re.split(r"[ ,/]+", m.group(1)) if x]
        return p + [1] * (4 - len(p))
    m = re.search(r"srgb ([^)]+)\)", c)
    if m:
        p = [float(x) for x in m.group(1).replace("/", " ").split()]
        return [p[0] * 255, p[1] * 255, p[2] * 255, p[3] if len(p) > 3 else 1]
    return None


def serve():
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a, **k):
            pass
    handler = functools.partial(Quiet, directory=str(REPO))
    class Server(socketserver.ThreadingTCPServer):
        daemon_threads = True
        def handle_error(self, request, client_address):   # browser closing a connection early is not a failure
            pass
    httpd = Server(("127.0.0.1", 0), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd, f"http://127.0.0.1:{httpd.server_address[1]}/"


async def open_page(browser, base, path, mode, width):
    ctx = await browser.new_context(viewport={"width": width, "height": 844 if width < 500 else 800},
                                    service_workers="block", color_scheme="light")
    await ctx.add_init_script(f"try{{if(!sessionStorage.__rc){{localStorage.setItem('wgmr-theme-mode','{mode}');sessionStorage.__rc=1}}}}catch(e){{}}")
    pg = await ctx.new_page()
    await pg.clock.set_fixed_time("2026-12-01T10:30:00")   # Auto = Light at this hour
    await pg.goto(base + path.split("#")[0], wait_until="load", timeout=60000)
    if path.endswith("#clin"):
        await pg.evaluate("()=>{const b=[...document.querySelectorAll('button,a')].find(x=>/^\\s*Clinicians\\s*$/.test(x.textContent));b&&b.click()}")
    await pg.add_style_tag(content=FREEZE)
    await pg.evaluate("()=>{for(const a of document.getAnimations())try{a.finish()}catch(e){}}")
    await pg.wait_for_timeout(900)
    return ctx, pg


async def contrast(pg):
    from PIL import Image
    r = await pg.evaluate(CONTRAST_JS)
    fails = list(r["fails"])
    if r["cand"]:
        await pg.add_style_tag(content="*{color:transparent!important;text-shadow:none!important;-webkit-text-fill-color:transparent!important;caret-color:transparent!important}"
                                       " svg *{stroke:transparent!important;fill:transparent!important}")
        await pg.wait_for_timeout(150)
        im = Image.open(io.BytesIO(await pg.screenshot(full_page=True))).convert("RGB")
        for c in r["cand"]:
            x, y, w, h = [int(v) for v in c["box"]]
            if w < 2 or h < 2 or x < 0 or y < 0 or x + w > im.width or y + h > im.height:
                continue
            px = list(im.crop((x, y, x + w, y + h)).resize((min(w, 40), min(h, 12))).getdata()) if not hasattr(Image.Image, "get_flattened_data") else list(im.crop((x, y, x + w, y + h)).resize((min(w, 40), min(h, 12))).get_flattened_data())
            fg = parse(c["fg"])
            med = sorted(ratio(fg, q) for q in px)[len(px) // 2]
            if med < c["need"]:
                c["r"], c["bg"] = round(med, 2), "pixels"
                fails.append(c)
    return [f for f in fails if not IGNORE.search(f["sel"] + " " + f.get("path", ""))]


async def toggle_diffs(browser, base, path, width, modes):
    """Select themes in the Appearance panel and compare with fresh loads."""
    refs = {}
    for m in modes:
        ctx, pg = await open_page(browser, base, path, m, width)
        refs[m] = await pg.evaluate(SNAP_JS)
        await ctx.close()
    ctx, pg = await open_page(browser, base, path, "light", width)
    out = {}
    order = ["dim", "dark", "auto", "light"]
    for m in order:
        how = await pg.evaluate(f"""()=>{{
          const b=[...document.querySelectorAll('{TOGGLES}')].find(x=>x.getBoundingClientRect().width>0);
          if(b){{
            if(!document.querySelector('#rc-appearance:not([hidden])')) b.click();
            const option=document.querySelector('[data-rc-theme="{m}"]');
            if(option){{option.click();document.querySelector('[data-rc-close]').click();return 'panel'}}
          }}
          if(window.rcTheme){{rcTheme.set('{m}');return 'api'}}return 'none';
        }}""")
        await pg.evaluate("()=>{for(const a of document.getAnimations())try{a.finish()}catch(e){}}")
        await pg.wait_for_timeout(700)
        if m not in modes:
            continue
        s = await pg.evaluate(SNAP_JS)
        ref = refs[m]
        diffs = []
        if s["a"][:2] != ref["a"][:2] or s["a"][3] != ref["a"][3]:
            diffs.append(("<html>", f"attrs tap={s['a']} reload={ref['a']}"))
        for k, v in ref["s"].items():
            u = s["s"].get(k)
            if u and u != v and not IGNORE.search(k):
                diffs.append((k.split(">")[1][:40] or k, f"{v[:3]} -> {u[:3]}"))
        out[m] = (how, diffs)
    await ctx.close()
    return out


async def run(args):
    from playwright.async_api import async_playwright
    httpd, base = serve()
    pages = args.pages.split(",") if args.pages else FAMILIES
    modes = args.modes.split(",")
    widths = [int(w) for w in args.widths.split(",")]
    table = collections.defaultdict(int)
    tdiff = collections.defaultdict(int)
    details = []
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        for path in pages:
            for w in widths:
                for m in modes:
                    ctx, pg = await open_page(browser, base, path, m, w)
                    fl = await contrast(pg)
                    await ctx.close()
                    table[(path, m)] += len(fl)
                    details += [(path, w, m, f) for f in fl]
                if not args.no_toggle:
                    for m, (how, d) in (await toggle_diffs(browser, base, path, w, modes)).items():
                        tdiff[(path, m)] += len(d)
                        details += [(path, w, m, {"sel": "tap-vs-reload " + k, "r": "", "fg": v, "bg": how, "need": ""}) for k, v in d[:5]]
        await browser.close()
    httpd.shutdown()
    print("%-52s %s" % ("page (contrast failures / tap-vs-reload differences)", "  ".join("%11s" % m for m in modes)))
    for path in pages:
        print("%-52s %s" % (path[:52], "  ".join("%5d / %-4s" % (table[(path, m)], "-" if args.no_toggle else tdiff[(path, m)]) for m in modes)))
    total = sum(table.values()) + sum(tdiff.values())
    if args.details or total:
        print("\nfailures:")
        for path, w, m, f in details:
            print(f"  {path} {w}px {m}: {f['sel']} {f['fg']} on {f['bg']} ratio {f['r']} (needs {f['need']}) {f.get('t', '')!r}")
    print(f"\n{sum(table.values())} contrast failure(s), {sum(tdiff.values())} tap-vs-reload difference(s)")
    return 1 if total else 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pages")
    ap.add_argument("--modes", default=",".join(MODES))
    ap.add_argument("--widths", default="1280,390")
    ap.add_argument("--no-toggle", action="store_true")
    ap.add_argument("--details", action="store_true")
    sys.exit(asyncio.run(run(ap.parse_args())))


if __name__ == "__main__":
    main()
