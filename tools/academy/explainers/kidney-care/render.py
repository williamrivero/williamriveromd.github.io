"""Render scenes to /tmp/<name>/sceneN.mp4. Usage: python3 render.py [scene ...]  (run from this folder).
anim.html = part_head + part_guide + part_caption + part_helpers + part_med + part_scenes + tail (see make.sh)."""
import asyncio, json, subprocess, os, sys
from playwright.async_api import async_playwright
NAME = os.path.basename(os.path.dirname(os.path.abspath(__file__)))
D = f'/tmp/{NAME}'
TL = json.load(open(f'{D}/timeline.json'))
ONLY = [int(a) for a in sys.argv[1:]]
async def one(b, i, start, sc):
    pg = await b.new_page(viewport={'width': 1280, 'height': 720})
    await pg.goto(f'file://{D}/anim.html'); await pg.wait_for_function("window.imgsReady===2 && window.shotsReady===true"); await pg.evaluate(f"TL={json.dumps(TL)}")
    tmp = f'{D}/scene{i}.tmp.mp4'
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', '30', tmp], stdin=subprocess.PIPE)
    for f in range(start, start + sc['frames']):
        await pg.evaluate(f"render({f})"); ff.stdin.write(await pg.screenshot(type='jpeg', quality=92))
    ff.stdin.close(); assert ff.wait() == 0
    os.rename(tmp, f'{D}/scene{i}.mp4'); print('scene', i, flush=True); await pg.close()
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
