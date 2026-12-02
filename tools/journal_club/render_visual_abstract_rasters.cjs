#!/usr/bin/env node
/* Render the canonical SVGs at 2x into quality-88 WebP companions.
 * Requires Playwright Chromium, cwebp and ImageMagick. No publisher media is used. */
const fs=require('fs'),path=require('path'),crypto=require('crypto'),cp=require('child_process');
const root=path.resolve(__dirname,'../..'),va=path.join(root,'images/journal-club/va'),dataDir=path.join(__dirname,'visual_abstracts');
const content=JSON.parse(fs.readFileSync(path.join(dataDir,'content.json'))),manifestPath=path.join(dataDir,'raster-manifest.json');
const hash=f=>crypto.createHash('sha256').update(fs.readFileSync(f)).digest('hex');
const special=new Set(['achieve-alchemist-spironolactone-dialysis','bproad-esprit-intensive-blood-pressure','dialize-outcomes-szc-hemodialysis','pig-kidney-xenotransplant-bridge']);
function dimensions(file){return cp.execFileSync('magick',['identify','-format','%w %h',file],{encoding:'utf8'}).trim().split(' ').map(Number);}
if(process.argv.includes('--check')){
 const manifest=JSON.parse(fs.readFileSync(manifestPath));let count=0;
 for(const row of manifest)for(const kind of ['desktop','phone']){const m=row[kind];for(const f of [m.svg,m.webp,m.jpeg].filter(Boolean))if(!fs.existsSync(path.join(root,f)))throw Error('Missing '+f);if(hash(path.join(root,m.svg))!==m.svgSha256||hash(path.join(root,m.webp))!==m.webpSha256)throw Error('Stale raster '+m.webp);const dims=dimensions(path.join(root,m.webp));if(dims[0]!==m.width||dims[1]!==m.height)throw Error('Wrong dimensions '+m.webp);count++;}
 console.log(JSON.stringify({checked:count,quality:88,scale:2,sourceHashesMatch:true}));process.exit(0);
}
let playwright;for(const name of [process.env.PLAYWRIGHT_MODULE,'playwright','/opt/homebrew/lib/node_modules/@playwright/cli/node_modules/playwright'].filter(Boolean)){try{playwright=require(name);break;}catch{}}
if(!playwright)throw Error('Install Playwright or set PLAYWRIGHT_MODULE.');
const scratchIndex=process.argv.indexOf('--scratch');if(scratchIndex<0)throw Error('Pass --scratch /path/to/work/rasters');const scratch=path.resolve(process.argv[scratchIndex+1]);fs.mkdirSync(scratch,{recursive:true});
(async()=>{const browser=await playwright.chromium.launch();const context=await browser.newContext({deviceScaleFactor:2});const rows=[];let count=0;
 for(const slug of Object.keys(content)){
  const row={slug};for(const phone of [false,true]){const name=phone?slug+'-calm-mobile.svg':slug+(special.has(slug)?'-fulltext.svg':'-calm.svg');const svg=path.join(va,name);const page=await context.newPage();await page.goto('file://'+svg);await page.evaluate(()=>document.fonts.ready);const [w,h]=await page.evaluate(()=>[+document.documentElement.getAttribute('width'),+document.documentElement.getAttribute('height')]);await page.setViewportSize({width:w,height:Math.min(h,2400)});const png=path.join(scratch,slug+(phone?'-phone':'-desktop')+'.png');await page.screenshot({path:png,fullPage:true});await page.close();const webp=path.join(va,slug+(phone?'-phone':'')+'.webp');cp.execFileSync('cwebp',['-quiet','-q','88','-m','6',png,'-o',webp],{stdio:'pipe'});let jpeg;
   if(!phone){jpeg=path.join(va,slug+'.jpg');cp.execFileSync('magick',[png,'-resize',w+'x','-quality','90',jpeg],{stdio:'pipe'});}
   const [rw,rh]=dimensions(webp);if(rw!==w*2||rh!==h*2)throw Error('2x raster mismatch: '+slug);
   row[phone?'phone':'desktop']={svg:path.relative(root,svg),svgSha256:hash(svg),webp:path.relative(root,webp),webpSha256:hash(webp),...(jpeg?{jpeg:path.relative(root,jpeg)}:{}),width:rw,height:rh,bytes:fs.statSync(webp).size,quality:88,scale:2};count++;if(count%8===0)console.log('Rendered '+count+'/52 companions');
  }rows.push(row);
 }
 await browser.close();fs.writeFileSync(manifestPath,JSON.stringify(rows,null,2)+'\n');console.log(JSON.stringify({rendered:count,bytes:rows.reduce((sum,r)=>sum+r.desktop.bytes+r.phone.bytes,0),quality:88,scale:2}));
})().catch(e=>{console.error(e);process.exit(1);});
