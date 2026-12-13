"""Render scenes: python3 render.py [reel] [scene ...] -> /tmp/nutrition-rx/{scene|reel}N.mp4 (anim.html from make.sh)."""
import asyncio, json, subprocess, os, sys
from playwright.async_api import async_playwright
D = '/tmp/nutrition-rx'
TL = json.load(open(f'{D}/timeline.json'))
A = sys.argv[1:]; REEL = bool(A) and A[0] == 'reel'; A = A[1:] if REEL else A
ONLY = [int(a) for a in A]; PRE = 'reel' if REEL else 'scene'
VP = {'width': 1080, 'height': 1920} if REEL else {'width': 1920, 'height': 1080}
async def one(b, i, start, sc):
    pg = await b.new_page(viewport=VP)
    await pg.goto(f'file://{D}/anim.html' + ('#reel' if REEL else '')); await pg.wait_for_function("window.imgsReady===2"); await pg.evaluate(f"TL={json.dumps(TL)}")
    tmp = f'{D}/{PRE}{i}.tmp.mp4'
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', '30', tmp], stdin=subprocess.PIPE)
    for f in range(start, start + sc['frames']):
        await pg.evaluate(f"render({f})"); ff.stdin.write(await pg.screenshot(type='jpeg', quality=90))
    ff.stdin.close(); assert ff.wait() == 0
    os.rename(tmp, f'{D}/{PRE}{i}.mp4'); print(PRE, i, flush=True); await pg.close()
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        jobs = []; start = 0
        for i, sc in enumerate(TL['scenes']):
            if not ONLY or i in ONLY: jobs.append((i, start, sc))
            start += sc['frames']
        sem = asyncio.Semaphore(4)
        async def run(j):
            async with sem: await one(b, *j)
        await asyncio.gather(*[run(j) for j in jobs]); await b.close()
asyncio.run(main())
