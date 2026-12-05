// Chromium preserves embedded italic font faces that resvg can mis-select in phone tspans.
const fs=require('fs');
let chromium;
try { ({chromium}=require('playwright')); }
catch { ({chromium}=require(process.env.RCM_PLAYWRIGHT_MODULE || '/opt/homebrew/lib/node_modules/@playwright/cli/node_modules/playwright')); }
(async()=>{let browser;const timer=setTimeout(()=>browser?.close(),30000);try{
 const svg=fs.readFileSync(process.argv[2],'utf8');
 const width=Number(svg.match(/<svg[^>]*\bwidth="([\d.]+)"/)[1]);
 const height=Number(svg.match(/<svg[^>]*\bheight="([\d.]+)"/)[1]);
 browser=await chromium.launch({headless:true});
 const page=await browser.newPage({viewport:{width:Math.ceil(width),height:Math.ceil(height)},deviceScaleFactor:1});
 await page.setContent('<style>html,body{margin:0;padding:0}</style>'+svg);
 await page.evaluate(()=>document.fonts.ready);
 await page.locator('svg').screenshot({path:process.argv[3],timeout:15000});
}finally{clearTimeout(timer);await browser?.close();}})().catch(e=>{console.error(e);process.exitCode=1;});
