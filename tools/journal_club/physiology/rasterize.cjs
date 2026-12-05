// Shared deterministic exports; same resvg and Inter files as visual abstracts.
const fs=require('fs'),path=require('path'),cp=require('child_process');
const {Resvg}=require('@resvg/resvg-js');
const root=path.resolve(__dirname,'../../..'), out=path.join(root,'images/journal-club/physiology');
const fonts=path.join(__dirname,'../visual_abstracts/editorial-fonts');
const slug=process.argv[2];
if(!/^[a-z0-9-]+$/.test(slug)) throw Error('Invalid slug');
for(const phone of [false,true]){
 const stem=slug+(phone?'-phone':'');
 const svg=fs.readFileSync(path.join(out,stem+'.svg'));
 const png=new Resvg(svg,{font:{fontFiles:[400,600].map(w=>path.join(__dirname,`inter-${w}.ttf`)),loadSystemFonts:false,defaultFontFamily:'Inter'}}).render().asPng();
 fs.writeFileSync(path.join(out,stem+'.png'),png);
 cp.execFileSync('/usr/bin/python3',['-c',`from PIL import Image
from pathlib import Path
import sys
p=Path(sys.argv[1]); im=Image.open(p).convert('RGB')
im.save(p.with_suffix('.webp'),'WEBP',quality=90,method=6)
im.save(p.with_suffix('.jpg'),'JPEG',quality=92,optimize=True,progressive=True)
if sys.argv[2]=='desktop':
 im.resize((800,round(im.height*800/im.width)),Image.Resampling.LANCZOS).save(p.with_name(p.stem+'-800.webp'),'WEBP',quality=88,method=6)
`,path.join(out,stem+'.png'),phone?'phone':'desktop']);
}
