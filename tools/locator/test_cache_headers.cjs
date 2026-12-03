/* Match Cloudflare Pages' cumulative rules, including inherited-header removal. */
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const root = path.resolve(__dirname, '../..');
const rules = [];
for (const line of fs.readFileSync(path.join(root, '_headers'), 'utf8').split('\n')) {
  if (!line.trim() || line.trim().startsWith('#')) continue;
  if (line.startsWith('/')) rules.push({pattern:line.trim(), values:[]});
  else if (/^\s+! Cache-Control\s*$/i.test(line)) rules.at(-1).remove = true;
  else {
    const m = /^\s+Cache-Control:\s*(.*)$/i.exec(line);
    if (m) rules.at(-1).values.push(m[1]);
  }
}
function matches(pattern, url) {
  return new RegExp('^'+pattern.split('*').map(s=>s.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')).join('.*')+'$').test(url);
}
function verify(url) {
  const matched = rules.filter(r=>matches(r.pattern,url));
  assert(matched.length, 'No cache rule: '+url);
  // Pages removes matching inherited values before adding values from the removal rule.
  let values = [];
  for (const r of matched) { if (r.remove) values=[]; values.push(...r.values); }
  const hashed = /\.[a-f0-9]{8,64}\.(json|js|css)$/.test(url);
  const expected = hashed ? 'public, max-age=31536000, immutable' : /^public, max-age=(0|300), must-revalidate$/;
  assert.equal(values.length, 1, 'Overlapping Cache-Control values: '+url+' '+values);
  if (hashed) assert.equal(values[0],expected,url);
  else assert.match(values[0],expected,url);
}
function files(dir) { return fs.readdirSync(dir,{withFileTypes:true}).flatMap(e=>e.isDirectory()?files(path.join(dir,e.name)):[path.join(dir,e.name)]); }
const data = files(path.join(root,'kidney-care/data'));
const assets = fs.readdirSync(path.join(root,'assets')).filter(n=>/^locator.*\.(js|css)$/.test(n)).map(n=>path.join(root,'assets',n));
for (const file of data.concat(assets)) verify('/'+path.relative(root,file).split(path.sep).join('/'));
console.log(`Cache rules cover ${data.length} data files and ${assets.length} locator assets`);
