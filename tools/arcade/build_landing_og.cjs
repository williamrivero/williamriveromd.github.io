/* Run with NODE_PATH pointing to a Playwright installation. */
const {chromium} = require('playwright');
const fs = require('node:fs');
const path = require('node:path');
(async () => {
 const root = path.resolve(__dirname,'../..');
 const browser = await chromium.launch({headless:true,...(process.env.ARCADE_BROWSER?{executablePath:process.env.ARCADE_BROWSER}:{})});
 const page = await browser.newPage({viewport:{width:1200,height:630},deviceScaleFactor:1});
 const source = fs.readFileSync(path.join(root,'renal-arcade.html'),'utf8');
 const logo = fs.readFileSync(path.join(root,'brand/care-loop-v2/master/rcm-horizontal-reverse.svg'),'utf8');
 await page.setContent(source);
 const src = await page.locator('.al-preview').first().locator('.arcade-scene').getAttribute('src');
 const art = fs.readFileSync(path.join(root, src.split('?')[0]), 'utf8');
 await page.setContent(`<!doctype html><html><head><meta charset="utf-8"><style>*{box-sizing:border-box}body{margin:0;background:#0b1426;color:#f3f6fa;font:18px Arial,sans-serif;padding:46px 58px;height:630px;background:radial-gradient(ellipse at 75% 65%,#184447,#0b1426 65%)}.brand svg{width:220px;height:44px}.eyebrow{font-size:13px;letter-spacing:3px;color:#9edbd5;margin:30px 0 20px}h1{font-size:66px;line-height:1.04;letter-spacing:-3px;margin:0}h1 span{color:#b9e5d7}.row{display:grid;grid-template-columns:1fr 1fr;gap:28px;align-items:center}.art{background:#091b24;border:1px solid #416269;border-radius:24px;height:230px;display:grid;align-items:center}.art svg{width:100%}.art-caption{display:none}.sub{color:#b9c8d8;font-size:19px;max-width:440px;line-height:1.6}.tags{display:flex;gap:12px;margin-top:26px}.tags span{border:1px solid #426264;border-radius:8px;padding:14px 17px;font-size:14px}.footer{margin-top:30px;color:#edcb79;font-size:15px}</style></head><body><div class="brand">${logo}</div><div class="eyebrow">RENAL ARCADE</div><div class="row"><div><h1>Play a little.<br><span>Learn a little.</span></h1><p class="sub">${(source.match(/data-game-id=/g)||[]).length} free browser games.<br>Kidney knowledge along the way.</p></div><div class="art">${art}</div></div><div class="tags"><span>Action & adventure</span><span>Quiet focus</span><span>Word puzzles</span><span>Case mysteries</span></div><div class="footer">renalcarematters.com/renal-arcade · No download required</div></body></html>`);
 fs.mkdirSync(path.join(root,'images/og'),{recursive:true});
 await page.screenshot({path:path.join(root,'images/og/renal-arcade.jpg'),type:'jpeg',quality:88});
 await browser.close();
})();
