// npm install @resvg/resvg-js; pip install Pillow
// node tools/brand/render_care_loop.cjs
// Rebuild Care Loop exports; distinct app symbols and historical OG art are excluded.
const fs = require('fs'), path = require('path'), cp = require('child_process');
const { Resvg } = require('@resvg/resvg-js');
const root = path.resolve(__dirname, '../..');
const brand = path.join(root, 'brand');
const jobs = [];
function add(source, out, width) { jobs.push({source:path.join(brand,source),out:path.join(brand,out),width}); }
for (const size of [16,24,32,48,64,180,192,512]) add('care-loop-v2/master/rcm-icon.svg',`care-loop-v2/master/rcm-icon-${size}.png`,size);
for (const size of [16,32]) add('care-loop-v2/favicon.svg',`care-loop-v2/favicon-${size}.png`,size);
for (const size of [16,32,48]) add('favicon.svg',`favicon-${size}.png`,size);
for (const size of [512,1024]) add('icon.svg',`icon-${size}.png`,size);
add('care-loop-v2/master/rcm-icon.svg','icon-512-tile.png',512);
add('care-loop-v2/master/rcm-icon.svg','apple-touch-icon-180.png',180);
for (const name of fs.readdirSync(brand).filter(n=>n.startsWith('logo-')&&n.endsWith('.png'))) {
 const source = name.replace('-transparent','').replace('.png','.svg');
 const data = fs.readFileSync(path.join(brand,name));
 add(source,name,data.readUInt32BE(16));
}
for (const j of jobs) fs.writeFileSync(j.out,new Resvg(fs.readFileSync(j.source),{fitTo:{mode:'width',value:j.width}}).render().asPng());
cp.execFileSync('python3',['-c',`from PIL import Image
from pathlib import Path
root=Path(${JSON.stringify(root)})
for p in ['brand/favicon.ico','brand/care-loop-v2/master/favicon.ico']:
 Image.open(root/'brand/care-loop-v2/master/rcm-icon-512.png').save(root/p,format='ICO',sizes=[(16,16),(32,32),(48,48),(64,64)])`]);
console.log(`Rendered ${jobs.length} Care Loop PNGs and two ICOs.`);
