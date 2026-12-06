// npm install @resvg/resvg-js; pip install fonttools Pillow
// python3 tools/home/build_share_card.py --render
const fs = require('fs');
const path = require('path');
const { Resvg } = require('@resvg/resvg-js');
const root = path.resolve(__dirname, '../..');
const dir = process.argv[2];
const renderer = new Resvg(fs.readFileSync(path.join(root, 'images/og/rcm-home-landing-v3.svg')), {
  font: { fontFiles: [400, 500, 600, 650, 800].map(w => path.join(dir, `Manrope-${w}.ttf`)), loadSystemFonts: false }
});
fs.writeFileSync(path.join(dir, 'card.png'), renderer.render().asPng());
