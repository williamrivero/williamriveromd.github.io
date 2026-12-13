"""Check frames: python3 still.py [reel] <frame> ...  -> /tmp/nutrition-rx/still_<frame>.png"""
import asyncio, json, sys
from playwright.async_api import async_playwright
D = '/tmp/nutrition-rx'
async def main():
    a = sys.argv[1:]; reel = a and a[0] == 'reel'; a = a[1:] if reel else a
    TL = json.load(open(f'{D}/timeline.json'))
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={'width': 1080, 'height': 1920} if reel else {'width': 1920, 'height': 1080})
        pg.on('pageerror', lambda e: print('ERR', e))
        await pg.goto(f'file://{D}/anim.html' + ('#reel' if reel else '')); await pg.wait_for_function("window.imgsReady===2", timeout=20000); await pg.evaluate(f"TL={json.dumps(TL)}")
        for f in a:
            await pg.evaluate(f"render({int(f)})"); await pg.screenshot(path=f'{D}/still_{"r" if reel else ""}{f}.png')
        await b.close()
asyncio.run(main())
