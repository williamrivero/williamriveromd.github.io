"""Academy frame-seek renderer. Images stream to FFmpeg; no frame directory is retained."""
import asyncio,json,os,subprocess,sys
from pathlib import Path
from playwright.async_api import async_playwright
HERE=Path(__file__).resolve().parent;TMP=Path(os.environ.get('RCM_RENDER_DIR','/Volumes/Lexar/tmp/custom-curriculum-explainer'))
FF='/opt/homebrew/bin/ffmpeg';TL=json.loads((HERE/'timeline.json').read_text())
async def main():
 async with async_playwright() as p:
  b=c=None;ff=None
  try:
   b=await p.chromium.launch();c=await b.new_context(viewport={'width':1280,'height':720},device_scale_factor=1)
   pg=await c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
   await pg.goto((HERE/'anim.html').as_uri());await pg.evaluate('(v)=>TL=v',TL);await pg.wait_for_function('loaded===NIMG');await pg.evaluate('document.fonts.ready')
   start=0;only=[int(a) for a in sys.argv[1:]]
   for i,sc in enumerate(TL['scenes']):
    if only and i not in only:start+=sc['frames'];continue
    out=TMP/f'scene{i}.tmp.mp4'
    ff=subprocess.Popen([FF,'-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-r','30',str(out)],stdin=subprocess.PIPE)
    try:
     for frame in range(start,start+sc['frames']):
      await pg.evaluate('(f)=>render(f)',frame);ff.stdin.write(await pg.screenshot(type='jpeg',quality=92))
     ff.stdin.close();assert ff.wait(timeout=60)==0
    finally:
     if ff.poll() is None:ff.terminate();ff.wait(timeout=10)
    os.replace(out,TMP/f'scene{i}.mp4');start+=sc['frames'];print('Rendered scene',i+1,flush=True)
   assert not errs,errs
  finally:
   if ff and ff.poll() is None:ff.terminate();ff.wait(timeout=10)
   if c:await c.close()
   if b:await b.close()
asyncio.run(asyncio.wait_for(main(),2400))
