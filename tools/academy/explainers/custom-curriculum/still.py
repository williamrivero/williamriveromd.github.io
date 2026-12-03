"""Seek representative scene frames. Usage: still.py 0:5 3:10 (zero-based scenes)."""
import asyncio,json,os,sys
from pathlib import Path
from playwright.async_api import async_playwright
HERE=Path(__file__).resolve().parent;TMP=Path(os.environ.get('RCM_RENDER_DIR','/Volumes/Lexar/tmp/custom-curriculum-explainer'));TL=json.loads((HERE/'timeline.json').read_text())
async def main():
 async with async_playwright() as p:
  b=c=None
  try:
   b=await p.chromium.launch();c=await b.new_context(viewport={'width':1280,'height':720});pg=await c.new_page();errors=[];pg.on('pageerror',lambda e:errors.append(str(e)))
   await pg.goto((HERE/'anim.html').as_uri());await pg.evaluate('(v)=>TL=v',TL);await pg.wait_for_function('loaded===NIMG');await pg.evaluate('document.fonts.ready')
   for arg in sys.argv[1:]:
    i,t=arg.split(':');i=int(i);f=sum(s['frames'] for s in TL['scenes'][:i])+round(float(t)*30)
    await pg.evaluate('(f)=>render(f)',f);await pg.screenshot(path=str(TMP/f'st_{i}_{t}.jpg'),type='jpeg',quality=94)
   assert not errors,errors
  finally:
   if c:await c.close()
   if b:await b.close()
asyncio.run(asyncio.wait_for(main(),120))
