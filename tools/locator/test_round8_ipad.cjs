/* Source/JSDOM contracts; real-device geometry belongs to the separate visual harness. */
const assert=require('node:assert/strict'),fs=require('node:fs'),{JSDOM}=require('jsdom');
const read=f=>fs.readFileSync(f,'utf8'),src=read('assets/locator.js'),css=read('assets/locator.css'),card=read('assets/locator-card.js'),template=read('tools/locator/build_locator.py');
const dom=new JSDOM('<div id="lc-app"><div class="lc-mapwrap"><div id="lc-pop-map-legend" hidden>Ranges</div></div><aside id="lc-details"></aside><div id="lc-centers"></div><span id="lc-count"></span></div>',{runScripts:'outside-only'});
try{
 const w=dom.window,d=w.document;let resized=0,requested=0,exited=0;
 w.visualViewport=new w.EventTarget();
 w.rowHeight=72;w.listStart=w.listEnd=-1;w.renderList=()=>{};
 w.app=d.getElementById('lc-app');w.$=id=>d.getElementById(id);w.map={resize(){resized++}};w.finishPanelResize=()=>{};w.toast=()=>{};w.requestAnimationFrame=fn=>fn();
 Object.defineProperty(d,'fullscreenEnabled',{value:true,configurable:true});w.app.requestFullscreen=()=>{requested++;return Promise.resolve()};d.exitFullscreen=()=>{exited++;return Promise.resolve()};
 w.eval(src.slice(src.indexOf('  function refreshToolLayout()'),src.indexOf('  function cardContext()')));
 w.innerWidth=1180;w.innerHeight=820;w.setupToolLayout();
 assert(d.querySelector('#lc-fullscreen'));d.querySelector('#lc-fullscreen').click();assert.equal(requested,1);
 Object.defineProperty(d,'fullscreenElement',{value:w.app,configurable:true});d.dispatchEvent(new w.Event('fullscreenchange'));assert.equal(d.querySelector('#lc-fullscreen').getAttribute('aria-pressed'),'true');d.querySelector('#lc-fullscreen').click();assert.equal(exited,1);
 for(const panelOpen of [false,true]){w.app.classList.toggle('lc-card-expanded',panelOpen);for(const [width,height] of [[820,1180],[1180,820],[820,1180]]){w.innerWidth=width;w.innerHeight=height;w.dispatchEvent(new w.Event('resize'));assert.equal(w.app.classList.contains('lc-portrait-tablet'),height>width);assert.equal(d.querySelector('#lc-pop-map-legend').parentElement.id,height>width?'lc-details':'');}}
 const beforeViewport=resized;
 w.innerWidth=1180;w.innerHeight=820;w.visualViewport.dispatchEvent(new w.Event('resize'));
 assert(!w.app.classList.contains('lc-portrait-tablet'));
 w.innerWidth=820;w.innerHeight=1180;w.visualViewport.dispatchEvent(new w.Event('resize'));
 assert(w.app.classList.contains('lc-portrait-tablet'));assert(resized>=beforeViewport+2);
 assert(resized>=7);assert.equal(d.querySelector('#lc-pop-map-legend').tagName,'DETAILS');assert(!d.querySelector('#lc-pop-map-legend').open);
 d.querySelector('#lc-fullscreen').remove();Object.defineProperty(d,'fullscreenEnabled',{value:false});w.innerWidth=390;w.setupToolLayout();assert(!d.querySelector('#lc-fullscreen'));
 assert.match(card,/editorialHeader\(c\) \+ panelActions\(c\) \+ licenseHtml\(c\)/);assert.match(card,/records\.find/);assert.match(card,/record\.accredited_until/);assert(!card.slice(card.indexOf('function editorialHeader'),card.indexOf('function editorialCard')).includes('licenseHtml'));
 assert.match(css,/-webkit-line-clamp:2/);assert.match(css,/\.lc-search \.lc-q\{flex:1 0 100%/);assert.match(css,/mask-image:linear-gradient/);assert.match(css,/\.lc-more-in \.lc-sel\{width:100%/);assert(src.includes('" not on map"'));assert(!src.includes(' location not mapped'));
 for(const label of ['All provinces','All ownership','Any year','Add to Home Screen'])assert(template.includes(label));
 for(const hook of ['locator-search-row','locator-title-row','locator-count-note','locator-pop-legend','locator-map','locator-filters','locator-index'])assert(template.includes(hook));
 const sheet=new JSDOM('<style>'+css+'</style>').window.document.styleSheets[0];
 const portrait=[...sheet.cssRules].find(r=>r.conditionText==='(max-width:1180px) and (orientation:portrait)');
 assert(portrait,'portrait geometry must apply before deferred class hydration');
 const styles=selector=>[...portrait.cssRules].find(r=>r.selectorText.split(',').includes(selector)).style;
 const layout=styles('#lc-app');
 assert.equal(layout.display,'block');assert.equal(layout.getPropertyPriority('display'),'important');
 assert.equal(layout.getPropertyValue('grid-template-columns'),'none');
 assert.equal(layout.getPropertyValue('grid-template-areas'),'none');
 assert.equal(layout.getPropertyValue('--lc-portrait-column'),'min(340px,42vw)');
 for(const selector of ['#lc-app>.lc-mapwrap','#lc-app #lc-map']) {
  const mapStyle=styles(selector);assert.equal(mapStyle.position,'absolute');assert.equal(parseFloat(mapStyle.inset),0);assert.equal(mapStyle.width,'100%');
 }
 for(const selector of ['#lc-app #lc-centers','#lc-app #lc-details','#lc-app.lc-card-expanded .lc-expanded-dialog']) {
  const drawer=styles(selector);assert.equal(drawer.position,'absolute');assert.equal(drawer.getPropertyValue('inset'),'');assert.equal(parseFloat(drawer.top),0);assert.equal(parseFloat(drawer.bottom),0);
  assert.equal(drawer.width,'var(--lc-portrait-column)');assert.equal(drawer.getPropertyValue('box-sizing'),'border-box');
  assert(css.includes('width:var(--lc-portrait-column)!important')); assert.equal(drawer.getPropertyValue('grid-area'),'auto');
 }
 assert.equal(styles('#lc-app .atl-scrim').display,'none','uncovered map remains interactive');
 assert.equal(parseFloat(styles('#lc-app .maplibregl-ctrl-top-left').right),0);
 assert.equal(styles('#lc-app .lc-fullscreen').right,'10px');
 assert.equal(styles('#lc-app .maplibregl-ctrl button').width,'44px');
 for(const width of [320,390,600,641,768,820,900,1024,1180])assert(width-Math.min(340,.42*width)>=width*.5);
 assert(template.includes('<div class="lc-quick-chips">{quick_starts}</div>'));
 assert.match(css,/lc-quick\{display:contents;mask-image:none\}/);
 assert.match(css,/lc-quick>span\{grid-column:2;grid-row:1/);
 assert.match(css,/lc-quick-chips\{grid-column:1\/-1;grid-row:2/);
 assert.match(css,/lc-quick-chips>\.lc-btn\{min-height:44px;flex:0 0 auto;white-space:nowrap;overflow:visible;text-overflow:clip/);
 assert(src.includes('Pick a region first'));assert(src.includes('All cities / towns'));
 assert(template.includes('Search city, province or clinic'));
 assert(read('assets/locator-drawers.js').includes("window.visualViewport.addEventListener('resize', settledLayout)"));
 assert(!read('assets/locator-drawers.js').includes("!portrait || k === 'r'"),'both portrait drawers must overlay');
 console.log('PASS: compact header/actions and program expiry, supported whole-tool fullscreen, both rotation cycles/panel states, search/title/select contracts, count wording, collapsible legend and stable hooks.');
}finally{dom.window.close()}

const base=read('tools/locator/test_center_details.cjs').split('(async()=>{')[0];
const fixture=new Function('require',base.replace('setExpanded,cardHtml,','setExpanded,cardHtml,licenseHtml,')+'return fixture;')(require);
const f=fixture();try {
 const c={id:'multi',n:'Multi-program hospital',_type:'yakap',_services:['yakap','gamot'],accredited_until:'12/31/2027',_optional:[{id:'gamot',n:'Multi-program hospital',_type:'gamot',accredited_until:'12/31/2028'}]};
 const root=f.w.document.createElement('div');root.innerHTML=f.t.licenseHtml(c);
 const chips=[...root.querySelectorAll('.lc-confirm-chip')];assert.equal(chips.length,2);
 assert(chips[0].textContent.includes('2027'));assert(chips[1].textContent.includes('2028'));
 assert(chips[0].textContent.includes('YAKAP'));assert(chips[1].textContent.includes('GAMOT'));
 assert.equal(root.querySelectorAll('.lc-confirm-toggle').length,2);
 console.log('PASS: merged YAKAP/GAMOT render separate program dates and confirmation tags.');
}finally{f.close()}

// Hydrate real drawer markup and repeat portrait/landscape cycles in every drawer state.
const markup=read('kidney-care/index.html');
for(const panelOpen of [false,true]) {
 const frame=new JSDOM(markup,{url:'https://preview.pages.dev/kidney-care/',runScripts:'outside-only'});
 const w=frame.window,d=w.document;
 try {
  w.requestAnimationFrame=fn=>{fn();return 1};w.visualViewport=new w.EventTarget();
  w.matchMedia=q=>({matches:q.includes('max-width:819px')&&w.innerWidth<=819,addEventListener(){}});
  w.innerWidth=820;w.innerHeight=1180;
  w.eval(read('assets/locator-drawers.js'));d.dispatchEvent(new w.Event('DOMContentLoaded'));
  d.getElementById('lc-app').classList.toggle('lc-card-expanded',panelOpen);
  for(const [width,height] of [[820,1180],[1180,820],[820,1180],[900,1200],[600,900]]) {
   w.innerWidth=width;w.innerHeight=height;w.visualViewport.dispatchEvent(new w.Event('resize'));
   const portrait=height>width;
   for(const side of ['l','r']) {
    const drawer=d.getElementById(side==='l'?'lc-centers':'lc-details');
    assert.equal(drawer.classList.contains('atl-drw'),portrait);
    d.getElementById('lc-tab-'+side).click();
    assert.equal(drawer.classList.contains('atl-open'),portrait);
    if(portrait)assert.equal(d.querySelectorAll('.atl-drw.atl-open').length,1,'drawers replace one another');
    d.querySelector('.atl-x').click();
   }
  }
 }finally{frame.window.close()}
}
console.log('PASS: portrait overlays reserve full map geometry before hydration; exclusive drawers survive both rotations with details open/closed.');

// Pin selection padding follows either left drawer or the replacing details panel.
{
 const frame=new JSDOM('<div id="lc-app" class="lc-portrait-tablet"><div class="lc-mapwrap"></div><aside class="atl-drw atl-open"></aside></div>',{runScripts:'outside-only'});
 const w=frame.window,d=w.document;
 try {
  w.rowHeight=72;w.listStart=w.listEnd=-1;w.renderList=()=>{};
 w.app=d.getElementById('lc-app');w.$=id=>d.getElementById(id);w.phoneMq={matches:false};
  d.querySelector('.lc-mapwrap').getBoundingClientRect=()=>({left:0,width:820});
  d.querySelector('aside').getBoundingClientRect=()=>({right:340});
  w.eval(src.slice(src.indexOf('  function mapPadding()'),src.indexOf('  function loadScript(')));
  assert.equal(w.mapPadding().left,364);
  const panel=d.createElement('div');panel.id='lc-expanded-dialog';panel.getBoundingClientRect=()=>({right:340});w.app.appendChild(panel);
  assert.equal(w.mapPadding().left,364);
  w.app.classList.remove('lc-portrait-tablet');panel.remove();assert.equal(w.mapPadding().left,24,'landscape padding unchanged');
 }finally{frame.window.close()}
}

// Screenshot regression: no close row, deterministic action tracks, contact popover.
{
 const sheet=new JSDOM('<style>'+css+'</style>').window.document.styleSheets[0];
 const rules=[...sheet.cssRules];
 const last=(list,selector)=>{const node=new JSDOM('').window.document.createElement('div');for(const r of list.filter(r=>r.selectorText===selector))node.style.cssText+=r.style.cssText;return node.style;};
 assert.equal(last(rules,'#lc-app .lc-panel-header').display,'block');
 const close=last(rules,'#lc-app .lc-panel-header .lc-panel-close');
 assert.equal(close.position,'absolute');assert.equal(close.width,'44px');assert.equal(close.height,'44px');
 assert.equal(last(rules,'#lc-app .lc-panel-header>.lc-facility-header').getPropertyValue('padding-right'),'48px');
 assert.equal(last(rules,'#lc-app .lc-panel-header>.lc-facility-header').getPropertyValue('grid-row'),'','identity must not reserve a close row');
 assert.equal(last(rules,'#lc-app .lc-panel-actions').getPropertyValue('grid-template-columns'),'repeat(4,minmax(0,1fr))');
 const phone=rules.filter(r=>r.conditionText==='(max-width:640px)').flatMap(r=>[...r.cssRules]);
 assert.equal(last(phone,'#lc-app .lc-panel-actions').getPropertyValue('grid-template-columns'),'repeat(2,minmax(0,1fr))');
 assert.equal(last(rules,'#lc-app .lc-panel-actions .lc-btn').getPropertyValue('white-space'),'nowrap');
 assert(!css.includes('repeat(auto-fit,minmax(min(100%,64px),1fr))'));
 const f=fixture();try {
  for(const shade of ['light','dim','dark','epaper']) {
   f.w.document.documentElement.dataset.shade=shade;
   const root=f.w.document.createElement('div');
   root.innerHTML=f.t.cardHtml({id:'compact',a:'2027-12-31',n:'Compact clinic',m:'Manila',t:[['+63 2 8123 4567','+63281234567'],['+63 917 1234567','+639171234567']],e:[['one@example.org',true],['two@example.org',true]],doh_licensed:true,license_validity:'2027-12-31'});
   f.w.document.body.append(root);
   const nav=root.querySelector('.lc-panel-actions');assert.equal(nav.children.length,4);
   const call=nav.querySelector('.lc-more-numbers');assert(call);assert(!call.querySelector('summary').textContent.includes('More numbers'));
   assert.equal(call.querySelectorAll('a[href^="tel:"]').length,2);
   call.open=true;call.querySelector('summary').dispatchEvent(new f.w.KeyboardEvent('keydown',{key:'Escape',bubbles:true}));assert(!call.open);
   const label=root.querySelector('.lc-confirm-chip>span').textContent;
   assert.equal(label,'DOH-licensed (NHFR) · valid December 31, 2027');
   assert(root.querySelector('.lc-confirm-popover').textContent.includes('DOH license, validity as published'));
   root.remove();
  }
 }finally{f.close()}
 console.log('PASS: compact close placement, fixed iPad/iPhone action grids, four actions, Call popover/Escape and concise license labels in all themes.');
}
