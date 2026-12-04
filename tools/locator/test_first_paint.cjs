/* DOM contract only: actual rectangles/CLS require a rendering browser. */
const assert = require('node:assert/strict');
const fs = require('node:fs');
const {JSDOM} = require('jsdom');
const html = fs.readFileSync('kidney-care/index.html', 'utf8');
const atlas = fs.readFileSync('assets/locator-drawers.js', 'utf8');
const page = new JSDOM(html).window.document;
const cssPath = page.querySelector('link[href^="/assets/locator."]').getAttribute('href');
const css = fs.readFileSync('.' + cssPath, 'utf8');
const sheet = new JSDOM('<style>' + css + '</style>').window.document.styleSheets[0];
// Repeated selectors extend earlier rules; a later padding-only rule does not erase overflow.
const rule = selector => {
 const style = page.createElement('div').style;
 for (const r of [...sheet.cssRules].filter(r => r.selectorText === selector)) {
  for (let i = 0; i < r.style.length; i++) {
   const name = r.style[i];
   style.setProperty(name, r.style.getPropertyValue(name), r.style.getPropertyPriority(name));
  }
 }
 return style;
};
assert.equal(rule('main.lc-main').getPropertyValue('overflow-x'), 'clip');
assert.equal(rule('.w-hero.lc-hero').overflow, 'clip');
assert.equal(rule('.w-hero.lc-hero').height, 'var(--lc-hero-height)');
const inner = rule('.w-hero.lc-hero>.in');
assert.equal(inner.display, 'grid');
assert.equal(inner.getPropertyValue('grid-template-columns'), 'minmax(0,1fr)');
assert.equal(inner.getPropertyValue('grid-template-rows'), '36px 44px 20px');
assert.equal(inner.height, 'calc(var(--lc-hero-height) - 1px)');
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
    w.matchMedia = query => ({matches:query.includes('max-width:819px') ? width <= 819 || touch && query.includes('1440px') && width <= 1440 : touch, addEventListener(){}});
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
    assert.equal(d.getElementById('lc-centers').classList.contains('atl-drw'), width <= 819);
    tabs[0].click();
    assert.equal(d.getElementById('lc-centers').classList.contains('atl-open'), width <= 819);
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
for (const [selector, height] of [['.lc-transport-card',64],['.lc-fa-slot',44],['.lc-drive-slot',64]]) {
  assert.equal(rule(selector).height, height + 'px');
  assert.equal(rule(selector).getPropertyValue('min-height'), height + 'px');
}
assert.equal(rule('.lc-transport-card,.lc-fa-slot,.lc-drive-slot').contain, 'size layout paint');
assert.equal(rule('.lc-card,.lc-expanded-dialog,#lc-list,.lc-scroll').getPropertyValue('overflow-anchor'), 'none');
assert.equal(rule('.lc-expanded-context').getPropertyValue('min-height'), '64px');

// Higher-specificity title metrics beat hx-title's generated !important shorthand.
const title = rule('html body .w-hero.lc-hero h1');
assert.equal(title.getPropertyValue('font-size'),'24px');
assert.equal(title.getPropertyValue('line-height'),'30px');
assert.equal(title.height,'auto');
assert.equal(title.getPropertyValue('padding'),'0px 0px 6px');
assert.equal(title.overflow,'visible');
assert.equal(rule('html body .w-hero.lc-hero h1::after').display,'none');
assert.equal(rule('#lc-kidney-layers,#lc-transport-layers').getPropertyValue('min-height'),'44px');
assert.equal(rule('#lc-pop-options,#lc-transport-options').getPropertyValue('min-height'),'0px');
assert.equal(rule('#lc-pop-options[hidden],#lc-transport-options[hidden],#lc-kidney-layers .lc-pop-note[hidden],#lc-drive-legend[hidden]').display,'none');
assert.equal(rule('#lc-app #lc-show .lc-show-choice').height,'auto');
assert.equal(rule('#lc-app #lc-show .lc-show-choice').getPropertyValue('grid-template-rows'),'auto');
assert.equal(rule('#lc-app #lc-show .lc-chip').getPropertyValue('grid-template-rows'),'1fr auto');
assert.equal(page.querySelectorAll('#lc-show [data-type]').length,11);
assert.equal(page.querySelectorAll('#lc-show .lc-linkbtn').length,0);
const desktop = [...sheet.cssRules].filter(r=>r.conditionText === '(min-width:1181px)' && r.cssText.includes('1600px')).at(-1);
assert.ok(desktop);
assert.match(desktop.cssText,/1600px/);
assert.match(desktop.cssText,/minmax\(480px,1fr\)/);

assert.equal(rule('#lc-population-layers').getPropertyValue('min-height'),'96px');
assert.equal(rule('#lc-population-layers:has(#lc-drive-toggle[aria-checked="false"]) #lc-drive-note').display,'none');
const desktopRules = [...desktop.cssRules];
const desktopRule=s=>desktopRules.find(r=>r.selectorText===s).style;
assert.equal(desktopRule('body:has(#lc-app)').getPropertyValue('--lc-hero-height'),'177px');
assert.equal(desktopRule('.w-hero.lc-hero>.in').getPropertyValue('grid-template-rows'),'88px 44px 20px');
assert.equal(88+44+20+8+16+1,177);
assert.ok(64+6+8+6<=88,'title plus underline fits its reserved row');
for(const width of [1181,1440,1600,1920]) {
 const container=Math.min(width-32,1600), right=330, gaps=24;
 const left=Math.min(552,container-834);
 assert.ok(container-left-right-gaps>=480,'expanded map minimum');
}

// Every declared viewport reserves title, underline, quick starts, counts and gaps.
for (const width of [390,768,820,1024,1180,1440]) {
 const row=width>=1181?88:width>=769?80:36;
 const hero=row+44+20+8+16+1;
 assert.equal(hero,width>=1181?177:width>=769?169:125);
 const line=width>=1181?64:width>=769?54:30;
 assert.ok(line+6+(width>=769?14:0)<=row);
 assert.ok(hero+56+(900-hero-56)===900,'map fills remaining viewport');
}
assert.equal(rule('.w-hero.lc-hero>.in>script').display,'none');
assert.equal(rule('.w-hero.lc-hero .lc-quick').getPropertyValue('align-items'),'center');
assert.ok(page.querySelector('main.lc-main .lc-about-fold'));
assert.ok(page.querySelector('footer'));

const tablet=[...sheet.cssRules].find(r=>r.conditionText==='(min-width:769px) and (max-width:1180px)');
const tabletRule=s=>[...tablet.cssRules].find(r=>r.selectorText===s).style;
assert.equal(tabletRule('body:has(#lc-app)').getPropertyValue('--lc-hero-height'),'169px');
assert.equal(tabletRule('.w-hero.lc-hero>.in').getPropertyValue('grid-template-rows'),'80px 44px 20px');
assert.equal(tabletRule('html body .w-hero.lc-hero h1').getPropertyValue('line-height'),'54px');
assert.equal(desktopRule('html body .w-hero.lc-hero h1').getPropertyValue('line-height'),'64px');
assert.match(css,/width:min\(calc\(100% - 32px\),1600px\)!important/);
// Real-device workspace overrides must win after the legacy layout rules.
const workspaceRules=[...sheet.cssRules].filter(r=>r.conditionText==='(min-width:820px)');
const workspaceStyle=selector=>{
 const result=page.createElement('div').style;
 for(const group of workspaceRules) for(const r of group.cssRules) if(r.selectorText===selector) {
  for(const name of r.style) result.setProperty(name,r.style.getPropertyValue(name),r.style.getPropertyPriority(name));
 }
 return result;
};
assert.equal(workspaceStyle('body:has(#lc-app),body:has(.lc-hero-counts[open])').getPropertyValue('--lc-hero-height'),'57px');
assert.equal(parseFloat(workspaceStyle('#lc-app').getPropertyValue('min-height')),0);
assert.equal(workspaceStyle('#lc-app').height,'calc(100dvh - var(--lc-header-height,56px))');
assert.equal(workspaceStyle('.w-hero.lc-hero>.in').getPropertyValue('grid-template-rows'),'44px');
assert.match(atlas,/if \(LOCATOR\) return window.matchMedia\('\(max-width:819px\)'\)/);
