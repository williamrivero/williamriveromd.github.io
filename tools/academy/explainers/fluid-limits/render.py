"""Render frames of reel.html to video chunks. Usage: render.py [still t1 t2 ...] | (no args = full render)."""
import asyncio, json, subprocess, os, sys
D = os.path.dirname(os.path.abspath(__file__)); TL = json.load(open(f'{D}/timeline.json'))
from playwright.async_api import async_playwright
async def page(b):
    pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
    await pg.goto(f'file://{D}/reel.html'); await pg.evaluate(f"init({json.dumps(TL)})"); await pg.wait_for_function("imgsReady===1")
    return pg
async def frame(pg, f):
    await pg.evaluate(f"render({f})"); await pg.evaluate("Promise.all([...document.images].map(i=>i.decode().catch(()=>0)))")
    return await pg.screenshot(type='jpeg', quality=92)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        if sys.argv[1:2] == ['still']:
            pg = await page(b)
            for s in sys.argv[2:]:
                f = int(float(s) * TL['fps']); open(f'{D}/still-{s}.jpg', 'wb').write(await frame(pg, f))
            return await b.close()
        N = TL['frames']; K = 8; os.makedirs(f'{D}/chunks', exist_ok=True); size = (N + K - 1) // K
        async def chunk(c):
            pg = await page(b); a, z = c * size, min(N, (c + 1) * size)
            ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'mjpeg', '-i', '-',
                                   '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', '-r', '30', f'{D}/chunks/c{c}.mp4'], stdin=subprocess.PIPE)
            for f in range(a, z):
                ff.stdin.write(await frame(pg, f))
            ff.stdin.close(); assert ff.wait() == 0; print('chunk', c, flush=True)
        await asyncio.gather(*[chunk(c) for c in range(K)]); await b.close()
asyncio.run(main())
