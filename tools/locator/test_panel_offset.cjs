/* CSS cascade contract: rendering geometry and CLS require a browser. */
const assert = require('node:assert/strict');
const fs = require('node:fs');
const {JSDOM} = require('jsdom');
const dom = new JSDOM('<div id="lc-app"><div class="lc-expanded-dialog"></div></div>');
const style = dom.window.document.createElement('style');
style.textContent = fs.readFileSync('assets/locator.css', 'utf8');
dom.window.document.head.append(style);
const panel = dom.window.document.querySelector('.lc-expanded-dialog');
function rulesAt(rules, width) {
 return [...rules].flatMap(rule => {
  if (!rule.media) return rule.selectorText ? [rule] : [];
  const query = rule.media.mediaText;
  if (/print|prefers-reduced-motion/.test(query)) return [];
  const matches = [...query.matchAll(/(min|max)-width:\s*(\d+)px/g)].every(([,kind,n]) => kind === 'min' ? width >= +n : width <= +n);
  return matches ? rulesAt(rule.cssRules, width) : [];
 });
}
try {
 for (const width of [390,600,640,820,1024,1180,1440]) {
  let top, height, position;
  for (const rule of rulesAt(style.sheet.cssRules, width)) {
   if (!panel.matches(rule.selectorText)) continue;
   const s = rule.style;
   if (s.inset) top = s.inset.split(/\s+(?![^()]*\))/)[0];
   if (s.top) top = s.top;
   if (s.height) height = s.height;
   if (s.position) position = s.position;
  }
  if (width <= 640) {
   assert.equal(position, 'fixed');
   assert.equal(top, 'var(--lc-header-height,56px)', `${width}px phone panel must start below the site header, never at 0`);
   assert.equal(height, 'calc(100dvh - var(--lc-header-height,56px))');
  } else {
   assert.equal(position, 'absolute');
   assert.match(top, /^0(?:px)?$/, `${width}px panel stays inside the tool area`);
   assert.equal(height, '100%');
  }
 }
 console.log('PASS: phone panel offsets by measured header height; tablet/desktop stay tool-relative.');
} finally { dom.window.close(); }
