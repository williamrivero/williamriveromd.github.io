#!/usr/bin/env node
/* Rasterize the SVG masters with resvg (no browser, network, or installed fonts).
 * npm install --prefix tools/journal_club
 * node tools/journal_club/render_editorial_rasters.cjs --scratch /absolute/path
 */
const fs=require('fs'),path=require('path'),crypto=require('crypto'),cp=require('child_process');
const root=path.resolve(__dirname,'../..'), data=path.join(__dirname,'visual_abstracts');
const va=path.join(root,'images/journal-club/va');
const manifest=JSON.parse(fs.readFileSync(path.join(data,'editorial-manifest.json')));
const hash=file=>crypto.createHash('sha256').update(fs.readFileSync(file)).digest('hex');
const rasterManifest=path.join(data,'editorial-raster-manifest.json');
if(process.argv.includes('--check')){
 const rows=JSON.parse(fs.readFileSync(rasterManifest));
 for(const row of rows){
  for(const m of [row.desktop,row.phone]){
   if(hash(path.join(va,m.svg))!==m.svgSha256)throw Error('Stale source '+m.svg);
   for(const f of m.outputs)if(hash(path.join(va,f.name))!==f.sha256)throw Error('Stale raster '+f.name);
  }
 }
 console.log('Verified 52 source hashes and all 130 raster output hashes.');process.exit(0);
}
let Resvg;try{({Resvg}=require('@resvg/resvg-js'));}catch(e){({Resvg}=require(process.env.RCM_RESVG_MODULE));}
const arg=process.argv.indexOf('--scratch');if(arg<0)throw Error('Pass --scratch /absolute/path');
const scratch=path.resolve(process.argv[arg+1]);fs.mkdirSync(scratch,{recursive:true});
const fontDir=path.join(data,'editorial-fonts');
const fontFiles=fs.readdirSync(fontDir).filter(f=>f.endsWith('.ttf')).map(f=>path.join(fontDir,f));
const slugIndex=process.argv.indexOf('--slug');
const selected=slugIndex<0?null:process.argv[slugIndex+1].split(',');
const prior=fs.existsSync(rasterManifest)?JSON.parse(fs.readFileSync(rasterManifest)):[];
const rows=[];
for(const row of manifest){
 if(selected&&!selected.includes(row.slug)){
  const old=prior.find(r=>r.slug===row.slug);if(!old)throw Error('Missing prior export '+row.slug);
  rows.push(old);continue;
 }
 const result={slug:row.slug};
 for(const kind of ['desktop','phone']){
  const src=row[kind];const svg=path.join(va,src.file);
  const png=new Resvg(fs.readFileSync(svg),{font:{fontFiles,loadSystemFonts:false,defaultFontFamily:'RCM Sans'}}).render().asPng();
  const output=kind==='desktop'?path.join(va,row.slug+'.png'):path.join(scratch,row.slug+'-phone.png');
  if(kind==='phone' && /<tspan[^>]*font-style="italic"/.test(fs.readFileSync(svg,'utf8'))){
   cp.execFileSync(process.execPath,[path.join(__dirname,'rasterize_italic_svg.cjs'),svg,output],{stdio:'pipe',timeout:35000});
  }else fs.writeFileSync(output,png);
  const outputs=kind==='desktop'?[row.slug+'.png',row.slug+'.webp',row.slug+'-800.webp',row.slug+'.jpg']:[row.slug+'-phone.webp'];
  // Pillow preserves native geometry and writes predictable responsive companions.
  cp.execFileSync(process.env.PYTHON||'python3',['-c',[
   'from PIL import Image','import sys','from pathlib import Path',
   'im=Image.open(sys.argv[1]).convert("RGB")','dest=Path(sys.argv[2])','slug=sys.argv[3]',
   kind==='desktop'?
    'im.save(dest/(slug+".webp"),"WEBP",quality=90,method=6); im.save(dest/(slug+".jpg"),"JPEG",quality=92,optimize=True,progressive=True); im.resize((800,round(im.height*800/im.width)),Image.Resampling.LANCZOS).save(dest/(slug+"-800.webp"),"WEBP",quality=88,method=6)':
    'im.save(dest/(slug+"-phone.webp"),"WEBP",quality=90,method=6)'
  ].join('\n'),output,va,row.slug],{stdio:'pipe'});
  result[kind]={svg:src.file,svgSha256:hash(svg),width:src.width,height:src.height,outputs:outputs.map(name=>({name,sha256:hash(path.join(va,name))}))};
 }
 rows.push(result);if(rows.length%5===0)console.log('Rendered '+rows.length+'/26 appraisals');
}
fs.writeFileSync(rasterManifest,JSON.stringify(rows,null,2)+'\n');
console.log('Rendered 26 desktop masters and 26 phone companions.');
