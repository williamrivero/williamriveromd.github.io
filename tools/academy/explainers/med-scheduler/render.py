"""render.py <anim.html> <timeline.json> <w> <h> <out prefix> [scene ...]  -> <prefix>N.mp4 (30 fps), in /tmp/msx.
   render.py <anim.html> <timeline.json> <w> <h> stills SEC ... -> still-<SEC>.png"""
import asyncio, json, subprocess, os, sys
from playwright.async_api import async_playwright
D = '/tmp/msx'; HTML, TLF, VW, VH, PRE = sys.argv[1:6]; VW, VH = int(VW), int(VH); TL = json.load(open(f'{D}/{TLF}')); REST = sys.argv[6:]
async def page(b):
    pg = await b.new_page(viewport={'width': VW, 'height': VH}); await pg.goto(f'file://{D}/{HTML}')
    await pg.wait_for_function("window.imgsReady===2"); await pg.evaluate(f"TL={json.dumps(TL)}"); return pg
async def one(b, i, start, sc):
    pg = await page(b); tmp = f'{D}/{PRE}{i}.tmp.mp4'
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', '-r', '30', tmp], stdin=subprocess.PIPE)
    for f in range(start, start + sc['frames']):
        await pg.evaluate(f"render({f})"); ff.stdin.write(await pg.screenshot(type='jpeg', quality=93))
    ff.stdin.close(); assert ff.wait() == 0
    os.rename(tmp, f'{D}/{PRE}{i}.mp4'); print('scene', i, flush=True); await pg.close()
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        if PRE == 'stills':
            pg = await page(b); pg.on('console', lambda m: print('JS', m.text))
            for t in REST:
                await pg.evaluate(f"render({round(float(t) * 30)})"); await pg.screenshot(path=f'{D}/still-{t}.png')
            await b.close(); return
        only = [int(a) for a in REST]; jobs = []; start = 0
        for i, sc in enumerate(TL['scenes']):
            if not only or i in only: jobs.append((i, start, sc))
            start += sc['frames']
        sem = asyncio.Semaphore(4)
        async def run(j):
            async with sem: await one(b, *j)
        await asyncio.gather(*[run(j) for j in jobs]); await b.close()
asyncio.run(main())
