"""Touch result-bar regression. Requires Playwright Chromium and WebKit. No clinical rules are tested here."""
import asyncio,json,argparse
from pathlib import Path
from playwright.async_api import async_playwright
P=argparse.ArgumentParser();P.add_argument('--base',default='http://127.0.0.1:8765');P.add_argument('--out',type=Path,required=True);A=P.parse_args()
async def main():
 rows=[]
 async with async_playwright() as p:
  for engine in [p.webkit,p.chromium]:
   b=await engine.launch()
   for width,height in [(834,1194),(390,844)]:
    c=await b.new_context(viewport={'width':width,'height':height},has_touch=True,is_mobile=True,service_workers='block');await c.route('**/*',lambda r:r.continue_() if r.request.url.startswith(A.base) else r.abort());q=await c.new_page();q.set_default_timeout(5000);errs=[];q.on('pageerror',lambda e:errs.append(str(e)));await q.goto(A.base+'/drugs/scpwd-calculator.html');await q.locator('.cs-fill').first.tap();s=q.locator('.cv-sum');out=q.locator('.cv-out')
    async def opened():return await out.evaluate('(e)=>e.classList.contains("cv-open")')
    # Real touch (including its normal compatibility click) must toggle only once.
    await s.tap();await q.wait_for_timeout(100);assert await opened();await s.tap();assert not await opened()
    # A touch with no compatibility click still opens and closes the panel.
    for expected in [True,False]:
     await s.dispatch_event('pointerdown',{'pointerType':'touch','pointerId':8,'clientX':20,'clientY':20});await s.dispatch_event('pointerup',{'pointerType':'touch','pointerId':8,'clientX':20,'clientY':20});assert await opened()==expected
    # A scrolling gesture or canceled touch must not activate the result.
    for cancel in [False,True]:
     await s.dispatch_event('pointerdown',{'pointerType':'touch','pointerId':9,'clientX':20,'clientY':20})
     if cancel:await s.dispatch_event('pointercancel',{'pointerType':'touch','pointerId':9})
     await s.dispatch_event('pointerup',{'pointerType':'touch','pointerId':9,'clientX':20,'clientY':70});assert not await opened()
    # Keyboard and Escape remain usable after touch interaction.
    await s.focus();await q.keyboard.press('Enter');assert await opened();await q.keyboard.press('Escape');assert not await opened();assert not errs,errs
    rows.append(dict(engine=engine.name,width=width,real_taps=True,no_click_touch=True,scroll_guard=True,keyboard_and_escape=True,errors=errs));await c.close()
   await b.close()
 O=A.out;O.mkdir(parents=True,exist_ok=True);(O/'touch-checks.json').write_text(json.dumps(rows,indent=2));print('WebKit + Chromium at phone/tablet: touch, suppressed-click touch, scroll cancellation, keyboard and Escape pass')
asyncio.run(main())
