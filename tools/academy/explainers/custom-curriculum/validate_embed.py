"""Check the shipped builder lightbox, transcript, watch page, and phone layout."""
import asyncio,functools,json,threading
from pathlib import Path
from http.server import ThreadingHTTPServer
from urllib.parse import urlsplit
from playwright.async_api import async_playwright
from capture import Handler,REPO,TMP
TITLE='Custom Curriculum Builder: Create a Learning Path for Your Team'
async def main():
 server=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Handler,directory=str(REPO)));threading.Thread(target=server.serve_forever,daemon=True).start();base=f'http://127.0.0.1:{server.server_port}'
 async with async_playwright() as p:
  b=c=None
  try:
   b=await p.chromium.launch();c=await b.new_context(viewport={'width':1280,'height':850},reduced_motion='reduce');await c.add_init_script("localStorage.setItem('wgmr-theme-mode','light')")
   await c.route('**/*',lambda r:r.continue_() if urlsplit(r.request.url).hostname=='127.0.0.1' else r.abort())
   pg=await c.new_page();errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));checks=[]
   for width in [1280,390]:
    await pg.set_viewport_size({'width':width,'height':850});await pg.goto(base+'/academy/custom-curriculum');await pg.wait_for_selector('#cc-track')
    assert await pg.locator('.xpl-t').inner_text()==TITLE
    assert 'coming soon' not in (await pg.locator('#cc-app').inner_text()).lower()
    await pg.locator('.xpl-tr summary').click();assert 'Different teams need different learning plans.' in await pg.locator('.xpl-tr p').inner_text()
    assert await pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
    await pg.locator('.xpl-thumb').click();await pg.wait_for_selector('#vid-lb.open video');await pg.wait_for_function('document.querySelector("#vid-lb video").readyState>=2')
    await pg.evaluate('document.querySelector("#vid-lb video").play()');await pg.wait_for_timeout(750);assert await pg.evaluate('document.querySelector("#vid-lb video").currentTime>0')
    await pg.screenshot(path=str(TMP/f'player-{width}.png'))
    await pg.keyboard.press('Escape');assert await pg.locator('#vid-lb.open').count()==0
    checks.append(f'{width}px thumbnail, transcript, lightbox playback, close, overflow: passed')
   await pg.goto(base+'/watch/custom-curriculum');assert TITLE in await pg.title();assert TITLE in await pg.locator('h1').inner_text();assert await pg.locator('video').count()==1
   await pg.goto(base+'/watch/');assert await pg.get_by_role('link',name=TITLE,exact=False).count()>0
   manifest=json.loads((REPO/'academy/schola-offline.json').read_text());paths=[row[0] for row in manifest['files']];assert '/academy/custom-curriculum' in paths;assert not any(x.endswith('.mp4') for x in paths)
   assert not errors,errors
   (TMP/'embed-checks.json').write_text(json.dumps({'checks':checks,'page_errors':errors,'watch_page':'passed','schola':'custom learner page and tools included; no MP4 cached'},indent=2));print('Embed, playback, transcript, watch page, Videos listing, and Schola passed.')
  finally:
   if c:await c.close()
   if b:await b.close()
   server.shutdown();server.server_close()
asyncio.run(asyncio.wait_for(main(),120))
