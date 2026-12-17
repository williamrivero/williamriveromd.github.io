import asyncio, json, subprocess
from playwright.async_api import async_playwright
TL=json.load(open('/tmp/rx/timeline.json')); N=sum(s['frames'] for s in TL['scenes'])
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel="chrome"); pg=await b.new_page(viewport={'width':1080,'height':1920})
        await pg.goto('file:///tmp/rx/anim.html'); await pg.evaluate(f"TL={json.dumps(TL)}")
        ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-r','30','/tmp/rx/silent.mp4'],stdin=subprocess.PIPE)
        for f in range(N):
            await pg.evaluate(f"render({f})"); ff.stdin.write(await pg.screenshot(type='jpeg',quality=92))
            if f%300==0: print(f,N,flush=True)
        ff.stdin.close(); assert ff.wait()==0; await b.close()
asyncio.run(main())
