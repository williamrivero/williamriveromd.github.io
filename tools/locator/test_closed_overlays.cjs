/* Parse the shipped DOM/CSS; JSDOM does not measure layout or CLS. */
const assert = require('node:assert/strict');
const fs = require('node:fs');
const {JSDOM} = require('jsdom');
const html = fs.readFileSync('kidney-care/index.html', 'utf8');
const dom = new JSDOM(html);
const d = dom.window.document;
const css = fs.readFileSync('.' + d.querySelector('link[href^="/assets/locator."]').getAttribute('href'), 'utf8');
const style = d.createElement('style'); style.textContent = css; d.head.append(style);
function mediaMatches(query, width) {
  return query.split(',').some(part => {
    if (/print/.test(part)) return false;
    return [...part.matchAll(/(min|max)-width:\s*(\d+)px/g)].every(([, kind, value]) => kind === 'max' ? width <= +value : width >= +value);
  });
}
function rulesAt(rules, width) {
  return [...rules].flatMap(r => r.media ? (mediaMatches(r.media.mediaText, width) ? rulesAt(r.cssRules, width) : []) : !r.selectorText && r.cssRules ? rulesAt(r.cssRules, width) : [r]);
}
for (const width of [390, 768, 1180, 1440]) {
  const rules = rulesAt(style.sheet.cssRules, width);
  for (const hydrated of [false, true]) {
    for (const id of ['lc-centers', 'lc-details']) {
      const panel = d.getElementById(id);
      panel.classList.toggle('atl-drw', hydrated);
      assert(panel.hasAttribute('inert'));
      assert.equal(panel.getAttribute('aria-hidden'), 'true');
      for (const child of panel.querySelectorAll('*')) {
        for (const rule of rules.filter(r => r.style?.visibility === 'visible' && r.style.getPropertyPriority('visibility') === 'important')) {
          assert(!child.matches(rule.selectorText), `${width}px: ${rule.selectorText} exposes ${child.id || child.className}`);
        }
        if (hydrated || width <= 1180) {
          assert(rules.some(r => r.style?.visibility === 'hidden' && r.style.getPropertyPriority('visibility') === 'important' && child.matches(r.selectorText)), `closed descendant ${child.id || child.className} at ${width}px (hydrated=${hydrated}) has a CSS-only visibility guard`);
          assert(rules.some(r => r.style?.getPropertyValue('pointer-events') === 'none' && r.style.getPropertyPriority('pointer-events') === 'important' && child.matches(r.selectorText)), 'closed descendants reject pointers');
        }
      }
      panel.classList.add('atl-open');
      assert(!rules.some(r => r.style?.visibility === 'hidden' && r.style.getPropertyPriority('visibility') === 'important' && panel.querySelector('*').matches(r.selectorText)), 'open drawer releases visibility guard');
      panel.classList.remove('atl-open');
    }
  }
}
assert.equal(d.getElementById('lc-expanded-dialog'), null, 'closed expanded dialog is absent');
assert(d.getElementById('lc-card').hidden);
assert.equal(d.querySelector('.lc-home-lookup'), null, 'lookup is created only when opened');
const rules = rulesAt(style.sheet.cssRules, 390);
assert(rules.some(r => r.selectorText === '.lc-home-lookup[hidden]' && r.style.display === 'none'));
assert(rules.some(r => r.selectorText === '.lc-toast' && r.style.visibility === 'hidden' && r.style.opacity === '0'));
assert(!d.getElementById('lc-toast').querySelector('button,a,input,[tabindex]'));
const counts = d.querySelector('.lc-hero-counts');
assert(!counts.open);
assert(rules.some(r => r.selectorText === '.w-hero.lc-hero .lc-hero-counts .w-stats' && r.style.display === 'none' && r.style.getPropertyPriority('display') === 'important'));
dom.window.close();
console.log('PASS: built closed drawer descendants, prepaint guards, open release, and closed dialog/lookup/toast/counts contracts.');
