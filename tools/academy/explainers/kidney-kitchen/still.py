"""Check frames: python3 still.py main|reel|reel2 <second> ...  -> /tmp/kkx/<variant>/still_<second>.jpg; prints cue phrases not found."""
import asyncio, json, sys
from playwright.async_api import async_playwright
async def main():
    V = sys.argv[1]; D = f'/tmp/kkx/{V}'; TL = json.load(open(f'{D}/timeline.json'))
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={'width': 1920, 'height': 1080} if V == 'main' else {'width': 1080, 'height': 1920})
        pg.on('pageerror', lambda e: print('ERR', e))
        await pg.goto(f'file://{D}/anim.html' + ('' if V == 'main' else '#' + V)); await pg.wait_for_function("window.imgsReady===2", timeout=20000); await pg.evaluate(f"TL={json.dumps(TL)}")
        if sys.argv[2] == 'all':  # every 0.5 s, to collect missing phrases only
            n = sum(s['frames'] for s in TL['scenes'])
            for f in range(0, n, 15): await pg.evaluate(f"render({f})")
            print('MISS', await pg.evaluate("MISS")); await b.close(); return
        for s in sys.argv[2:]:
            await pg.evaluate(f"render({int(float(s) * 30)})"); await pg.screenshot(path=f'{D}/still_{s}.jpg', type='jpeg', quality=80)
        print('MISS', await pg.evaluate("MISS")); await b.close()
asyncio.run(main())
