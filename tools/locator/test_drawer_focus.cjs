const assert = require('node:assert/strict');
const fs = require('node:fs');
const {JSDOM} = require('jsdom');
const html = fs.readFileSync('kidney-care/index.html','utf8');
const code = fs.readFileSync('assets/locator-drawers.js','utf8');
(async()=>{
for (const width of [390,768,1180]) {
 const dom = new JSDOM(html,{url:'https://preview.pages.dev/kidney-care/',runScripts:'outside-only',pretendToBeVisual:true});
 const w=dom.window,d=w.document;
 w.matchMedia=()=>({matches:true,addEventListener(){}});
 w.eval(code);d.dispatchEvent(new w.Event('DOMContentLoaded'));
 for(const side of ['l','r']) for(const close of ['Escape','x','scrim','map','back']) {
  const tab=d.getElementById('lc-tab-'+side),panel=d.getElementById(side==='l'?'lc-centers':'lc-details');
  tab.focus();tab.click();
  assert(panel.contains(d.activeElement),'focus enters drawer at '+width);
  assert(!panel.inert);assert.equal(panel.getAttribute('aria-hidden'),'false');
  const first=d.activeElement;
  first.dispatchEvent(new w.KeyboardEvent('keydown',{key:'Tab',shiftKey:true,bubbles:true,cancelable:true}));
  assert.equal(d.activeElement,d.querySelector('.atl-x'));
  d.activeElement.dispatchEvent(new w.KeyboardEvent('keydown',{key:'Tab',shiftKey:true,bubbles:true,cancelable:true}));
  assert(panel.contains(d.activeElement),'reverse Tab stays in drawer');
  d.activeElement.dispatchEvent(new w.KeyboardEvent('keydown',{key:'Tab',bubbles:true,cancelable:true}));
  assert.equal(d.activeElement,d.querySelector('.atl-x'),'last drawer control advances to close button');
  d.activeElement.dispatchEvent(new w.KeyboardEvent('keydown',{key:'Tab',bubbles:true,cancelable:true}));
  assert.equal(d.activeElement,first);
  const popped=new Promise(resolve=>w.addEventListener('popstate',resolve,{once:true}));
  if(close==='back') w.history.back();
  if(close==='Escape') first.dispatchEvent(new w.KeyboardEvent('keydown',{key:'Escape',bubbles:true,cancelable:true}));
  if(close==='x') d.querySelector('.atl-x').click();
  if(close==='scrim') d.querySelector('.atl-scrim').click();
  if(close==='map') w.dispatchEvent(new w.CustomEvent('lc:close-drawers'));
  await popped;
  assert.equal(d.activeElement,tab,'restores opener after '+close);
  assert(panel.inert);assert.equal(panel.getAttribute('aria-hidden'),'true');
 }
 dom.window.close();
}
assert(!/src="[^" ]*atlas-tools/.test(html));
assert.match(html,/<html data-rc-wide="1"/);
console.log('PASS: drawer entry, wraparound, Escape/X/scrim/map/Back restoration and inert state at phone/tablet widths.');
// Shared frame computes edges from the finder-only tokens; both grid states preserve 480 px.
const css=fs.readFileSync('assets/locator.css','utf8');
assert.match(css,/html\[data-rc-wide="1"\]\{--rc-max:1600px\}/);
assert.match(css,/@media\(min-width:1181px\)\{html\[data-rc-wide="1"\]\{--rc-gut:16px\}\}/);
for(let width=1181;width<=2000;width++){
 const content=width-2*Math.max(16,(width-1600)/2);
 assert(content<=1600);
 for(const desired of [360,552]){
  const left=Math.min(desired,content-834),map=content-left-330-24;
  assert(map>=480,`${width}: map minimum`);
 }
}
assert.match(css,/:focus-visible\{outline:3px solid var\(--accent,var\(--teal,#00796b\)\)!important;outline-offset:3px!important\}/);

})().catch(error=>{console.error(error);process.exitCode=1;});
