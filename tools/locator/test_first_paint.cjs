/* DOM contract only: actual rectangles/CLS require a rendering browser. */
const assert = require('node:assert/strict');
const fs = require('node:fs');
const {JSDOM} = require('jsdom');
const html = fs.readFileSync('kidney-care/index.html', 'utf8');
const atlas = fs.readFileSync('assets/atlas-tools.js', 'utf8');
const page = new JSDOM(html).window.document;
const cssPath = page.querySelector('link[href^="/assets/locator."]').getAttribute('href');
const css = fs.readFileSync('.' + cssPath, 'utf8');
const sheet = new JSDOM('<style>' + css + '</style>').window.document.styleSheets[0];
const rule = selector => [...sheet.cssRules].filter(r => r.selectorText === selector).at(-1).style;
assert.equal(rule('main.lc-main').getPropertyValue('overflow-x'), 'clip');
assert.equal(rule('.w-hero.lc-hero').overflow, 'clip');
assert.equal(rule('.w-hero.lc-hero').height, 'auto');
const inner = rule('.w-hero.lc-hero>.in');
assert.equal(inner.display, 'grid');
assert.equal(inner.getPropertyValue('grid-template-columns'), 'minmax(0,1fr)');
assert.equal(inner.getPropertyValue('grid-template-rows'), '36px 44px auto');
assert.equal(inner.height, 'auto');
assert.equal(36 + 44 + 20 + 2 * 4 + 2 * 8 + 1, 125);
assert.equal(rule('body:has(#lc-app)').getPropertyValue('--lc-hero-height'), '125px');
assert.equal(rule('body:has(.lc-hero-counts[open])').getPropertyValue('--lc-hero-height'), '181px');
const quick = rule('.w-hero.lc-hero .lc-quick');
assert.equal(quick.width, '100%');
assert.equal(quick.getPropertyValue('overflow-x'), 'auto');
assert.equal(quick.getPropertyValue('scroll-snap-type'), 'x proximity');
assert.equal(quick.getPropertyValue('pointer-events'), 'auto');
assert.equal(rule('#lc-app').overflow, 'clip');
assert.equal(rule('#lc-app>.lc-mapwrap').overflow, 'clip');
const closed = rule('#lc-centers.atl-drw:not(.atl-open),#lc-details.atl-drw:not(.atl-open)');
assert.equal(closed.visibility, 'hidden');
assert.equal(closed.transform, '', 'closed drawers retain their slide transform');
assert.equal(page.querySelector('.lc-quick button').id, 'lc-qs-dialysis');
for (const id of ['lc-centers','lc-details']) {
  assert.ok(page.getElementById(id).hasAttribute('inert'));
  assert.equal(page.getElementById(id).getAttribute('aria-hidden'), 'true');
}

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
assert.match(css, /#lc-centers,#lc-details\{position:absolute!important/);
assert.match(css, /height:calc\(100vh - 56px - var\(--lc-hero-height\)\);height:calc\(100dvh - 56px - var\(--lc-hero-height\)\);min-height:0/);
assert.match(css, /#lc-list \.lc-card\{height: min\(560px,70dvh\);overflow:auto/);
assert.ok(!css.includes('(pointer:coarse) and (max-width:1440px)'));
console.log('PASS: SSR tabs reused in place; drawer lifecycle at all six widths with fine/touch pointers; CSS geometry contracts.');

// All first-viewport labels use a local face, including inherited button fonts.
assert.equal(rule('.w-hero.lc-hero,.w-hero.lc-hero *,#lc-app,#lc-app *').getPropertyValue('font-family').replace(/\s/g,''), 'Arial,Helvetica,sans-serif');
for (const [id, width] of Object.entries({dialysis:110,travel:100,primary:180,financial:112,transplant:166})) {
  assert.equal(rule('#lc-qs-' + id).width, width + 'px');
}
for (const [selector, height] of [['.lc-transport-card',280],['.lc-fa-slot',160],['.lc-drive-slot',64]]) {
  assert.equal(rule(selector).height, height + 'px');
  assert.equal(rule(selector).getPropertyValue('min-height'), height + 'px');
}
assert.equal(rule('.lc-transport-card,.lc-fa-slot,.lc-drive-slot').contain, 'size layout paint');
assert.equal(rule('.lc-card,.lc-expanded-dialog,#lc-list,.lc-scroll').getPropertyValue('overflow-anchor'), 'none');
assert.equal(rule('.lc-expanded-context').getPropertyValue('min-height'), '320px');
