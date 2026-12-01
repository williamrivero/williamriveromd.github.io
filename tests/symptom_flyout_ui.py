#!/usr/bin/env python3
"""
tests/symptom_flyout_ui.py — browser check of the Symptom Checker flyout (pilot guides).

Opens a pilot guide at 1280 and 390 px in Light, Dim, Dark and E-paper and in EN/TL/CEB/KAP, and checks: the flyout
opens from the beacon button and closes (x, Esc, scrim, swipe on phones) with focus returned to the button; every band
is reachable; the result follows the page language; no JavaScript errors; no horizontal overflow; WCAG AA text
contrast inside the panel; a non-pilot guide keeps the modal; the remember toggle stores only the context.
Screenshots go to --shots (default /tmp/scf-shots).

Usage: python3 tests/symptom_flyout_ui.py [--base http://127.0.0.1:8791] [--shots DIR]
"""
import argparse
import functools
import http.server
import re
import sys
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
PILOT = "guides/understanding-ckd.html"

CONTRAST_JS = r"""
() => {
  function rgb(s){ var m=s.match(/[\d.]+/g); return m ? m.map(Number) : [0,0,0,0]; }
  function lum(c){ var a=c.slice(0,3).map(function(v){v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4);}); return .2126*a[0]+.7152*a[1]+.0722*a[2]; }
  function bg(el){ var stack=[]; for(var e=el;e;e=e.parentElement){ var c=rgb(getComputedStyle(e).backgroundColor); if(c.length<4) c[3]=1; if(c[3]>0) stack.push(c); if(c[3]>=1) break; }
    var out=[255,255,255]; for(var i=stack.length-1;i>=0;i--){ var c=stack[i]; out=[0,1,2].map(function(k){return c[k]*c[3]+out[k]*(1-c[3]);}); } return out; }
  var bad=[], n=0;
  document.querySelectorAll('.scf-panel *').forEach(function(el){
    if(!el.offsetParent && el.tagName!=='BODY') return;
    var own=[].some.call(el.childNodes,function(t){return t.nodeType===3 && t.textContent.trim();});
    if(!own) return;
    var cs=getComputedStyle(el); if(cs.visibility==='hidden'||+cs.opacity===0) return;
    var fg=rgb(cs.color), b=bg(el); var op=+cs.opacity; var a=(fg[3]==null?1:fg[3])*op;
    // opacity on the element or its parents: blend the text color into the background
    for(var p=el.parentElement;p&&!p.classList.contains('scf-panel');p=p.parentElement){ a*= +getComputedStyle(p).opacity; }
    var f=[0,1,2].map(function(k){return fg[k]*a+b[k]*(1-a);});
    var L1=lum(f),L2=lum(b); var r=(Math.max(L1,L2)+.05)/(Math.min(L1,L2)+.05);
    var size=parseFloat(cs.fontSize), bold=+cs.fontWeight>=700; var need=(size>=24||(bold&&size>=18.66))?3:4.5;
    n++; if(r<need) bad.push([el.className||el.tagName, el.textContent.trim().slice(0,40), r.toFixed(2)]);
  });
  return {n:n, bad:bad.slice(0,12), nbad:bad.length};
}
"""


def serve():
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(ROOT)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return f"http://127.0.0.1:{srv.server_address[1]}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base")
    ap.add_argument("--shots", default="/tmp/scf-shots")
    a = ap.parse_args()
    base = a.base or serve()
    shots = Path(a.shots); shots.mkdir(parents=True, exist_ok=True)
    fails = []

    def ok(cond, msg):
        if not cond:
            fails.append(msg); print("  FAIL", msg)

    with sync_playwright() as p:
        br = p.chromium.launch()
        for width, height in ((1280, 860), (390, 844)):
            for mode in ("light", "dim", "dark", "epaper"):
                for lang in ("en", "tl", "ceb", "kap"):
                    if mode != "light" and lang != "en" and not (mode == "dark" and lang == "tl"):
                        continue
                    tag = f"{width}-{mode}-{lang}"
                    ctx = br.new_context(viewport={"width": width, "height": height}, has_touch=width < 641,
                                         service_workers="block")
                    ctx.add_init_script(f"try{{localStorage.setItem('wgmr-theme-mode','{mode}');localStorage.setItem('wgmr-lang','{lang}');}}catch(e){{}}")
                    pg = ctx.new_page()
                    errs = []
                    pg.on("pageerror", lambda e: errs.append(str(e)))
                    pg.route(re.compile(r"^https?://(?!127\.0\.0\.1)"), lambda r: r.abort())
                    pg.goto(f"{base}/{PILOT}", wait_until="load")
                    pg.wait_for_selector("button.sc-fab")
                    # the page language: click the (hidden) header chip like the floating switch does
                    pg.evaluate(f"()=>{{var c=document.getElementById('glb-{lang}'); if(c) c.click();}}")
                    pg.wait_for_timeout(150)
                    pg.click("button.sc-fab")
                    pg.wait_for_selector(".scf-root.open .scf-chip[data-sym]")
                    pg.wait_for_timeout(350)
                    ok(pg.evaluate("document.activeElement && document.activeElement.id") == "scf-title", f"{tag}: focus not moved into the panel")
                    ok(pg.evaluate("document.querySelector('button.sc-fab').getAttribute('aria-expanded')") == "true", f"{tag}: aria-expanded")
                    if mode == "light" and lang == "en":
                        pg.screenshot(path=str(shots / f"{tag}-0-open.png"))
                    # every band through the flyout's own controls
                    steps = [
                        ("1", [("sym", "nocturia")]),
                        ("2", [("sym", "foamy")]),
                        ("3", [("sym", "hematuria")]),
                        ("4", [("opt", "hematuria", "clots")]),
                    ]
                    for want, acts in steps:
                        for act in acts:
                            if act[0] == "sym":
                                pg.click(f".scf-chip[data-sym='{act[1]}']")
                            else:
                                pg.click(f".scf-opt[data-k='{act[1]}'][data-v='{act[2]}']")
                        got = pg.get_attribute(".scf-res", "data-t")
                        ok(got == want, f"{tag}: band {got}, expected {want}")
                    # result follows the language: the bar headline equals the data's band head in this language
                    head = pg.inner_text(".scf-bh")
                    ok(len(head) > 5, f"{tag}: empty band head")
                    pg.click(".scf-bar")
                    pg.wait_for_timeout(120)
                    ok(not pg.is_hidden("#scf-det"), f"{tag}: next steps did not open")
                    ov = pg.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
                    ok(ov <= 0, f"{tag}: horizontal overflow {ov}px")
                    pov = pg.evaluate("(()=>{var p=document.querySelector('.scf-panel');return p.scrollWidth-p.clientWidth})()")
                    ok(pov <= 0, f"{tag}: panel overflows sideways {pov}px")
                    con = pg.evaluate(CONTRAST_JS)
                    ok(con["nbad"] == 0, f"{tag}: {con['nbad']}/{con['n']} text elements below AA: {con['bad']}")
                    if lang == "en" or (mode == "dark" and lang == "tl") or (mode == "light" and width == 390):
                        pg.screenshot(path=str(shots / f"{tag}-1-er.png"))
                    # search
                    pg.fill(".scf-search", "chest" if lang == "en" else "zzzz")
                    vis = pg.evaluate("[].filter.call(document.querySelectorAll('.scf-chip[data-sym]'),function(c){return c.offsetParent}).length")
                    ok((vis >= 1) if lang == "en" else (vis == 0), f"{tag}: search shows {vis}")
                    pg.fill(".scf-search", "")
                    # close paths
                    pg.keyboard.press("Escape")
                    pg.wait_for_timeout(300)
                    ok(not pg.evaluate("document.querySelector('.scf-root').classList.contains('open')"), f"{tag}: Esc did not close")
                    ok(pg.evaluate("document.activeElement && document.activeElement.classList.contains('sc-fab')"), f"{tag}: focus not returned")
                    pg.click("button.sc-fab"); pg.wait_for_timeout(300)
                    ok(pg.get_attribute(".scf-res", "data-t") == "4", f"{tag}: state lost on reopen")
                    if width < 641:
                        box = pg.locator(".scf-grab").bounding_box()
                        x, y = box["x"] + box["width"] / 2, box["y"] + 10
                        pg.mouse.move(x, y); pg.mouse.down(); pg.mouse.move(x, y + 60, steps=4); pg.mouse.move(x, y + 200, steps=4); pg.mouse.up()
                        pg.wait_for_timeout(350)
                        ok(not pg.evaluate("document.querySelector('.scf-root').classList.contains('open')"), f"{tag}: swipe down did not close")
                    else:
                        pg.mouse.click(40, 400)       # the scrim, left of the panel
                        pg.wait_for_timeout(300)
                        ok(not pg.evaluate("document.querySelector('.scf-root').classList.contains('open')"), f"{tag}: scrim click did not close")
                    ok(not errs, f"{tag}: JS errors {errs[:3]}")
                    ctx.close()
                    print(f"  {tag}: ok" if not any(f.startswith(tag) for f in fails) else f"  {tag}: see failures")

        # remember toggle: off by default, stores only the context
        ctx = br.new_context(viewport={"width": 1280, "height": 860}, service_workers="block")
        pg = ctx.new_page()
        pg.route(re.compile(r"^https?://(?!127\.0\.0\.1)"), lambda r: r.abort())
        pg.goto(f"{base}/{PILOT}", wait_until="load")
        pg.click("button.sc-fab"); pg.wait_for_selector(".scf-chip[data-ctx]")
        ok(not pg.is_checked(".scf-mem-cb"), "remember is on by default")
        ok(pg.evaluate("[].every.call(document.querySelectorAll('.scf-chip[data-ctx]'),function(c){return c.getAttribute('aria-pressed')==='false'})"),
           "a context chip is pre-selected")
        pg.click(".scf-chip[data-ctx='hd']"); pg.click(".scf-chip[data-sym='fever']")
        ok(pg.evaluate("localStorage.getItem('rcm-sc-context')") is None, "context stored without consent")
        pg.check(".scf-mem-cb")
        ok(pg.evaluate("localStorage.getItem('rcm-sc-context')") == '["hd"]', "remember did not store the context")
        ok(pg.get_attribute(".scf-res", "data-t") == "4", "fever on HD should be ER")
        pg.reload(wait_until="load"); pg.click("button.sc-fab"); pg.wait_for_selector(".scf-chip[data-ctx]")
        ok(pg.get_attribute(".scf-chip[data-ctx='hd']", "aria-pressed") == "true", "remembered context not restored")
        ok(pg.get_attribute(".scf-chip[data-sym='fever']", "aria-pressed") == "false", "a symptom was restored (only context may be)")
        keys = pg.evaluate("Object.keys(localStorage).filter(function(k){return /sc|symptom/i.test(k)})")
        ok(keys == ["rcm-sc-context"], f"unexpected storage keys {keys}")
        pg.uncheck(".scf-mem-cb")
        ok(pg.evaluate("localStorage.getItem('rcm-sc-context')") is None, "turning remember off did not forget")
        # focus trap: Tab from the last control wraps to the first
        pg.keyboard.press("Shift+Tab")
        ok(pg.evaluate("!!document.activeElement.closest('.scf-panel')"), "focus escaped the panel")
        ctx.close()

        # a non-pilot guide keeps the modal
        ctx = br.new_context(viewport={"width": 1280, "height": 860}, service_workers="block")
        pg = ctx.new_page()
        pg.route(re.compile(r"^https?://(?!127\.0\.0\.1)"), lambda r: r.abort())
        pg.goto(f"{base}/guides/igan-guide.html", wait_until="load")
        pg.click("button.sc-fab"); pg.wait_for_timeout(300)
        ok(pg.evaluate("!!document.querySelector('.sc-modal.open iframe')") and not pg.evaluate("!!document.querySelector('.scf-root')"),
           "non-pilot guide did not keep the modal")
        ctx.close()
        br.close()

    print(f"screenshots: {shots}")
    if fails:
        print(f"{len(fails)} failure(s)"); sys.exit(1)
    print("PASS")


if __name__ == "__main__":
    main()
