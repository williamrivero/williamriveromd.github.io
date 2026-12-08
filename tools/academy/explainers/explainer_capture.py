"""Shared screenshot helper for the Dec 8 2026 tool explainers (rx-check, lab-interpreter, nutrition-tools)."""
import json, os
OUT = None; META = {}
def setout(d):
    global OUT, META; OUT = d; os.makedirs(d, exist_ok=True); META = {}
async def rect(pg, loc):
    await loc.first.scroll_into_view_if_needed()
    return await loc.first.evaluate("e=>{const r=e.getBoundingClientRect();return [r.left+scrollX,r.top+scrollY,r.width,r.height]}")
async def shot(pg, name, clip, hls=None, pad=12, maxh=None):
    """clip: locator or [x,y,w,h] page coords (or list of locators -> union). hls: {key: locator}"""
    if isinstance(clip, list) and clip and not isinstance(clip[0], (int, float)):
        rs = [await rect(pg, c) for c in clip]
        x0 = min(r[0] for r in rs); y0 = min(r[1] for r in rs); x1 = max(r[0]+r[2] for r in rs); y1 = max(r[1]+r[3] for r in rs)
        c = [x0, y0, x1-x0, y1-y0]
    elif isinstance(clip, list): c = clip
    else: c = await rect(pg, clip)
    c = [c[0]-pad, c[1]-pad, c[2]+2*pad, c[3]+2*pad]
    if maxh: c[3] = min(c[3], maxh)
    await pg.wait_for_timeout(300)
    await pg.screenshot(path=f'{OUT}/{name}.png', full_page=True, clip=dict(x=c[0], y=c[1], width=c[2], height=c[3]))
    h = {}
    for k, l in (hls or {}).items():
        try: r = await l.first.evaluate("e=>{const r=e.getBoundingClientRect();return [r.left+scrollX,r.top+scrollY,r.width,r.height]}", timeout=3000)
        except Exception as e: print('  MISSING', k); continue
        h[k] = [round(r[0]-c[0]), round(r[1]-c[1]), round(r[2]), round(r[3])]
    META[name] = dict(w=round(c[2]), h=round(c[3]), hl=h)
    json.dump(META, open(f'{OUT}/meta.json', 'w'), indent=0)
    print(name, META[name]['w'], META[name]['h'], list(h))
HIDE = ".rcn-toast,header.site-header,.site-header,.float-controls,.rcm-btt,.scroll-top-btn,button.sc-fab,.rcm-lf,.rcm-dock,.calc-nav-pill,.cv-rbar{visibility:hidden!important} "
async def hide_chrome(pg):
    await pg.add_style_tag(content=HIDE)
