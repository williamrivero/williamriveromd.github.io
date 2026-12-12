"""Check frames: python3 still.py <frame|scene:sec> ... -> /tmp/cibus/still_<arg>.png"""
import asyncio, json, sys
from playwright.async_api import async_playwright
D = '/tmp/cibus'
async def main():
    TL = json.load(open(f'{D}/timeline.json')); starts = [0]
    for s in TL['scenes']: starts.append(starts[-1] + s['frames'])
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg = await b.new_page(viewport={'width': 1920, 'height': 1080})
        pg.on('console', lambda m: print('CONSOLE', m.text))
        await pg.goto(f'file://{D}/anim.html'); await pg.wait_for_function("window.imgsReady===2"); await pg.evaluate(f"TL={json.dumps(TL)}")
        for a in sys.argv[1:]:
            f = int(a) if ':' not in a else starts[int(a.split(':')[0])] + int(float(a.split(':')[1]) * 30)
            await pg.evaluate(f"render({f})"); await pg.screenshot(path=f'{D}/still_{a.replace(":", "_")}.png')
        await b.close()
asyncio.run(main())
