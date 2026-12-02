/* DOM contract only: actual rectangles/CLS require a rendering browser. */
const assert = require('node:assert/strict');
const fs = require('node:fs');
const {JSDOM} = require('jsdom');
const html = fs.readFileSync('kidney-care/index.html', 'utf8');
const atlas = fs.readFileSync('assets/atlas-tools.js', 'utf8');
const css = fs.readFileSync('assets/locator.css', 'utf8');
for (const width of [390, 768, 820, 1024, 1180, 1440]) {
  for (const touch of [false, true]) {
    const dom = new JSDOM(html, {url:'https://preview.pages.dev/kidney-care/', runScripts:'outside-only'});
    const w = dom.window, d = w.document;
    w.matchMedia = query => ({matches:query.includes('max-width:1180px') ? width <= 1180 || touch && width <= 1440 : touch, addEventListener(){}});
    const tabs = [...d.querySelectorAll('.lc-mapwrap > .atl-tab')];
    assert.equal(tabs.length, 2);
    for (const tab of tabs) {
      assert.equal(tab.getAttribute('aria-expanded'), 'false');
      assert.ok(d.getElementById(tab.getAttribute('aria-controls')));
    }
    w.eval(atlas);
    d.dispatchEvent(new w.Event('DOMContentLoaded'));
    assert.equal(d.querySelectorAll('.atl-tab').length, 2, 'hydrate existing tabs');
    for (const tab of tabs) assert.equal(tab.parentElement.className, 'lc-mapwrap', 'never reparent tabs');
    assert.equal(d.getElementById('lc-centers').classList.contains('atl-drw'), width <= 1180 || touch);
    tabs[0].click();
    assert.equal(d.getElementById('lc-centers').classList.contains('atl-open'), width <= 1180 || touch);
    d.querySelector('.atl-x').click();
    assert.equal(d.getElementById('lc-centers').classList.contains('atl-open'), false);
    w.close();
  }
}
assert.match(css, /#lc-centers,#lc-details\{position:fixed!important/);
assert.match(css, /#lc-app\{display:block;height:calc\(100dvh - 156px\);min-height:320px;padding:0!important/);
assert.match(css, /#lc-list \.lc-card\{height: min\(560px,70dvh\);overflow:auto/);
assert.ok(!css.includes('(pointer:coarse) and (max-width:1440px)'));
console.log('PASS: SSR tabs reused in place; drawer lifecycle at all six widths with fine/touch pointers; CSS geometry contracts.');
