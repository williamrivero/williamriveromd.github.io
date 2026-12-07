"""Check frames: python3 still.py <frame> ...  -> /tmp/<name>/still_<frame>.png"""
import asyncio, json, os, sys
from playwright.async_api import async_playwright
NAME = os.path.basename(os.path.dirname(os.path.abspath(__file__))); D = f'/tmp/{NAME}'
async def main():
    TL = json.load(open(f'{D}/timeline.json'))
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg = await b.new_page(viewport={'width': 1280, 'height': 720})
        await pg.goto(f'file://{D}/anim.html'); await pg.wait_for_function("window.imgsReady===2 && window.shotsReady===true"); await pg.evaluate(f"TL={json.dumps(TL)}")
        for f in sys.argv[1:]:
            await pg.evaluate(f"render({int(f)})"); await pg.screenshot(path=f'{D}/still_{f}.png')
        await b.close()
asyncio.run(main())
