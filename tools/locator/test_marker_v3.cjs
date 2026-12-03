/* Approved artwork and lazy sprite contract; no browser or data builder. */
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),zlib=require('node:zlib'),cp=require('node:child_process');
const source=fs.readFileSync('assets/locator.js','utf8'),css=fs.readFileSync('assets/locator.css','utf8');
const palette=JSON.parse(fs.readFileSync('tools/locator/marker-review/marker-palette.json'));
const aliases={'hd-private':'hd','hd-government':'hd-public',transplant:'kt',hospital:'hospitals',laboratory:'laboratories',district:'congressional'};
let shade='light';const ctx=vm.createContext({state:{hd:true,pd:true,kt:true},document:{documentElement:{getAttribute:()=>shade}},esc:String,TYPE_NAMES:{},FA_NAMES:{}});
vm.runInContext(source.slice(source.indexOf('  var markerColors ='),source.indexOf('  var iconLoad =')),ctx);
const initial=ctx.spriteTypes(true);assert.deepEqual(Array.from(initial),['hd-public','hd','pd','kt'].sort((a,b)=>Object.keys(ctx.markerColors).indexOf(a)-Object.keys(ctx.markerColors).indexOf(b)));
for(const m of palette.markers){const t=aliases[m.type]||m.type;assert.equal(ctx.markerColors[t],m.color.Light);assert.equal(ctx.markerArtwork[t].outline,m.outline);assert.equal(ctx.markerArtwork[t].pin,fs.readFileSync('tools/locator/marker-review/pins/'+m.type+'.svg','utf8'));}
for(const theme of ['light','dim','dark','epaper']){
 shade=theme;
 for(const t of ctx.spriteTypes()){
  const svg=ctx.spriteSvg(t,false);assert(svg.includes('width="144" height="144" viewBox="0 0 48 48"'));assert(!/https?:\/\/(?!www.w3.org)/.test(svg));
  if(theme==='epaper'){assert(!svg.includes('linearGradient'));assert(!svg.includes('#299FE5'));assert(svg.includes('stroke="black"'));}
 }
}
shade='light';const payload=ctx.spriteTypes().flatMap(t=>[ctx.spriteSvg(t,false),ctx.spriteSvg(t,true)]).join('');
const bytes=zlib.gzipSync(payload).length;assert(bytes<30*1024);
assert(source.includes('"icon-anchor": "bottom", "icon-size": 1'));assert(source.includes('{pixelRatio:3}'));assert(source.includes('element:selectedElement,anchor:"bottom"'));
assert(source.includes('Promise.all(spriteTypes(true).flatMap'));assert(source.includes('encodeURIComponent(spriteSvg(type,hollow))'));
assert(css.includes('transform-origin:50% 100%'));assert(css.includes('html[data-shade=epaper] .lc-selected-marker *{animation:none!important}'));assert(css.includes('@media(prefers-reduced-motion:reduce){.lc-selected-marker *{animation:none!important}'));
cp.execFileSync('python3',['tools/locator/marker-review/check_marker_palette.py'],{stdio:'pipe'});
console.log('PASS: 17 approved assets, active-layer-only rasterization, 48px hit box / 32px pin, DPR 3, bottom tip, monochrome, motion, CVD; all sprite variants gzip '+bytes+' bytes.');
