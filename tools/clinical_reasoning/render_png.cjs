/* Rasterize the native SVG figures. Run after render_visuals.py, with Playwright installed. */
const {chromium}=require('playwright');
const fs=require('fs'),path=require('path');
(async()=>{const root=path.resolve(__dirname,'../..'),dir=path.join(root,'images/clinical-reasoning');
 const browser=await chromium.launch({headless:true});const page=await browser.newPage({deviceScaleFactor:1});
 const only=process.argv.slice(2); // optional slugs
 for(const name of fs.readdirSync(dir).filter(n=>/-(case|phone|algorithm)\.svg$/.test(n)&&(!only.length||only.some(s=>n.startsWith(s+'-'))))){
  const svg=fs.readFileSync(path.join(dir,name),'utf8');const [,w,h]=svg.match(/width="(\d+)" height="(\d+)"/);
  await page.setViewportSize({width:+w,height:+h});await page.setContent('<!doctype html><html><head><meta charset="utf-8"><style>html,body{margin:0;padding:0;line-height:0}svg{display:block}</style></head><body>'+svg+'</body></html>');await page.screenshot({path:path.join(dir,name.replace('.svg','.png')),fullPage:true});
 }
 await browser.close();console.log('Rendered PNG companions');
})().catch(e=>{console.error(e);process.exit(1)});
