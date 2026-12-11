/* Renal Arcade share image (images/og/renal-arcade.jpg, 1200x630).
 * Dec 11 2026 redo (William): new kidney-in-hand logo, the game count read from the catalog,
 * and every game's tile art in a 3 x 4 wall, so a link preview shows the whole Arcade.
 * Run with NODE_PATH pointing to a Playwright installation, then rerun build_landing.py
 * (it refreshes the ?v= hash on the image URL). Uses /usr/bin/google-chrome when present. */
const {chromium} = require('playwright');
const fs = require('node:fs');
const path = require('node:path');
(async () => {
 const root = path.resolve(__dirname, '../..');
 // ARCADE_BROWSER (as in the other Arcade scripts) wins; else Chrome when present; else Playwright's own.
 const chrome = process.env.ARCADE_BROWSER || (fs.existsSync('/usr/bin/google-chrome') ? '/usr/bin/google-chrome' : '');
 const browser = await chromium.launch(chrome ? {headless: true, executablePath: chrome} : {headless: true});
 const page = await browser.newPage({viewport: {width: 1200, height: 630}, deviceScaleFactor: 1});
 const source = fs.readFileSync(path.join(root, 'renal-arcade.html'), 'utf8');
 const logo = fs.readFileSync(path.join(root, 'brand/care-loop-v2/master/rcm-horizontal-reverse.svg'), 'utf8');
 const font = fs.readFileSync(path.join(root, 'tools/home/Manrope.ttf')).toString('base64');
 await page.setContent(source);
 // Catalog order, one tile per game card: name + its scene file.
 const games = await page.$$eval('.library .game-card', cards => cards.map(c => ({
  name: (c.querySelector('h3') || {}).textContent || '',
  src: (c.querySelector('.arcade-scene') || {}).getAttribute ? c.querySelector('.arcade-scene').getAttribute('src') : ''
 })).filter(g => g.src));
 const words = ['Zero','One','Two','Three','Four','Five','Six','Seven','Eight','Nine','Ten','Eleven','Twelve','Thirteen','Fourteen','Fifteen','Sixteen'];
 const count = words[games.length] || String(games.length);
 const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
 const tiles = games.map(g => {
  const svg = fs.readFileSync(path.join(root, g.src.split('?')[0].replace(/^\//, '')));
  return `<figure><img src="data:image/svg+xml;base64,${svg.toString('base64')}" alt=""><figcaption>${esc(g.name.trim())}</figcaption></figure>`;
 }).join('');
 // 3 columns up to 12 games, 4 columns above that; empty slots in the last row become one "free to play" banner.
 const cols = games.length > 12 ? 4 : 3;
 const spare = (cols - games.length % cols) % cols;
 const banner = spare ? `<div class="more" style="grid-column:span ${spare}"><b>${count} games</b><span>Free · No download · One hand</span></div>` : '';
 await page.setContent(`<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:Manrope;src:url(data:font/ttf;base64,${font}) format("truetype");font-weight:200 800}
*{box-sizing:border-box}
body{margin:0;width:1200px;height:630px;overflow:hidden;position:relative;color:#f3f6fa;font-family:Manrope,Inter,sans-serif;
 background:radial-gradient(ellipse 70% 90% at 82% 60%,#14444a 0%,rgba(20,68,74,0) 70%),linear-gradient(150deg,#0d1b36 0%,#0a1428 60%,#08202a 100%)}
.l{position:absolute;left:64px;top:52px;width:470px}
.logo svg{width:228px;height:auto;display:block}
.kick{display:inline-block;margin-top:44px;border:1.5px solid #7fd6cd;color:#bdeee8;border-radius:999px;padding:6px 16px;font-weight:700;font-size:15px;letter-spacing:.14em}
h1{font-size:68px;line-height:1.02;font-weight:800;letter-spacing:-.025em;margin:22px 0 22px}
h1 span{display:block;color:#7fdcc9}
.lead{font-size:23px;line-height:1.42;font-weight:500;color:#d5e1ee;margin:0}
.lead b{color:#edcb79;font-weight:800}
.foot{position:absolute;left:64px;bottom:44px;font-size:19px;font-weight:700;color:#edcb79}
.foot span{color:#9fb3cc;font-weight:600}
.wall{position:absolute;right:52px;top:50%;transform:translateY(-50%);width:600px;display:grid;grid-template-columns:repeat(${cols},1fr);gap:12px}
figure{margin:0;background:#0b1d2b;border:1px solid rgba(127,214,205,.28);border-radius:14px;overflow:hidden;box-shadow:0 8px 22px rgba(0,0,0,.28)}
figure img{display:block;width:100%;aspect-ratio:2/1;object-fit:cover}
figcaption{font-size:${cols > 3 ? 11.5 : 13}px;font-weight:700;letter-spacing:${cols > 3 ? 0 : .02}em;color:#dbe7f1;padding:${cols > 3 ? "7px 7px 8px" : "7px 10px 8px"};white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.more{display:flex;flex-direction:column;justify-content:center;gap:6px;padding:0 22px;border-radius:14px;border:1px dashed rgba(237,203,121,.55);background:rgba(237,203,121,.07)}
.more b{font-size:24px;font-weight:800;color:#edcb79}.more span{font-size:15px;font-weight:600;color:#cfe0f2}
</style></head><body>
<div class="l"><div class="logo">${logo}</div><div class="kick">RENAL ARCADE</div>
<h1>Play a little.<span>Learn a little.</span></h1>
<p class="lead"><b>${count} free kidney games</b> in your browser. One hand, your own pace, no download.</p></div>
<div class="foot">renalcarematters.com/renal-arcade <span>· Free to play</span></div>
<div class="wall">${tiles}${banner}</div>
</body></html>`);
 await page.evaluate(() => document.fonts.ready);
 // Shrink any caption that would be cut off (long names in the 4-column wall), down to 10 px.
 await page.evaluate(() => document.querySelectorAll('figcaption').forEach(c => {
  let s = parseFloat(getComputedStyle(c).fontSize);
  while (c.scrollWidth > c.clientWidth && s > 10) { s -= 0.5; c.style.fontSize = s + 'px'; }
 }));
 await page.waitForFunction(() => [...document.images].every(i => i.complete));
 fs.mkdirSync(path.join(root, 'images/og'), {recursive: true});
 await page.screenshot({path: path.join(root, 'images/og/renal-arcade.jpg'), type: 'jpeg', quality: 88});
 await browser.close();
 console.log(`Share image: ${games.length} games`);
})();
