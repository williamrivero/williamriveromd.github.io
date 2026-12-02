const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const {JSDOM} = require('jsdom');
const source = fs.readFileSync('assets/locator.js','utf8');
const dom = new JSDOM('<div id="lc-app"><div id="lc-centers"><div id="card"><h2 class="lc-cn">Center name</h2><div class="lc-expanded-context"></div></div></div><div id="lc-details"></div><div class="lc-mapwrap"></div></div>', {url:'https://preview.pages.dev/kidney-care/?c=center'});
const w = dom.window, document = w.document;
let resizeCount=0, contextLoads=0;
const context = {document,window:w,location:w.location,history:w.history,URL:w.URL,CustomEvent:w.CustomEvent,
 app:document.getElementById('lc-app'),el:{card:document.getElementById('card')},$:id=>document.getElementById(id),
 state:{selected:'center'},BYID:{center:{id:'center'}},phoneMq:{matches:true},map:{resize:()=>resizeCount++},mapReady:true,
 located:()=>false,listMemory:null,reduce:true,setTimeout:fn=>{fn();return 0;},clearTimeout:()=>{},measureExpanded:()=>{},
 loadType:()=>{contextLoads++;return Promise.resolve();},faEnabled:false,typeErrors:{},EVERY:[],fold:x=>x,serviceKey:x=>x,esc:x=>x,TYPE_NAMES:{}};
vm.createContext(context);
vm.runInContext(source.slice(source.indexOf('  var detailsExpanded'),source.indexOf('  var selectionFrame')), context);
context.el.card.insertAdjacentHTML('afterbegin',context.expandedControls());
const expand = context.el.card.querySelector('[data-act="expand"]'); expand.focus();
context.setExpanded(true);
assert.equal(context.detailsExpanded,true);
assert.equal(w.location.search,'?c=center&card=1');
assert.equal(w.history.state.lcExpanded,true);
const modal=document.getElementById('lc-expanded-dialog');
assert.equal(modal.getAttribute('role'),'dialog');assert.equal(modal.getAttribute('aria-modal'),'true');
assert.equal(document.getElementById(modal.getAttribute('aria-labelledby')).textContent,'Center name');
assert.equal(document.activeElement.textContent,'← Back');assert.equal(document.getElementById('lc-centers').inert,true);
assert.equal(contextLoads,2);assert.equal(resizeCount,1);
context.setExpanded(false,true);
assert.equal(document.getElementById('lc-expanded-dialog'),null);assert.equal(document.activeElement,expand);
assert.equal(document.getElementById('lc-centers').inert,false);
context.phoneMq.matches=false;context.setExpanded(true,true);
assert.equal(document.getElementById('lc-expanded-dialog'),null);assert.equal(expand.getAttribute('aria-label'),'Collapse details');
assert.equal(expand.getAttribute('aria-expanded'),'true');
context.setExpanded(false,true);assert.equal(expand.getAttribute('aria-expanded'),'false');
let pan=null;context.located=()=>true;context.BYID.center={id:'center',x:121,y:14};context.mapPadding=()=>({left:568,right:44});context.map.easeTo=options=>pan=options;
const before=resizeCount;context.setExpanded(true,true);assert.equal(resizeCount,before+1);assert.equal(pan.center[0],121);assert.equal(pan.padding.left,568);context.setExpanded(false,true);
const html=fs.readFileSync('kidney-care/index.html','utf8');
const page=new JSDOM(html).window.document;
assert.equal(page.querySelectorAll('[data-only]').length,6);
for(const pill of page.querySelectorAll('[data-only]')) {assert.equal(pill.tagName,'BUTTON');assert.match(pill.getAttribute('aria-label'),/^Show only /);assert.match(pill.textContent,/\d/);}
assert.equal(page.querySelectorAll('.w-stats').length,1);
const chosen = {hd:true,pd:true,kt:true,yakap:false,gamot:false,'assist-local':false};
const activated=[];
const heroContext = {document:page,state:chosen,allowedTypes:()=>Object.keys(chosen),loadType:t=>activated.push(t),writeShow:()=>{},refreshSelects:()=>{},update:()=>{},readShow:()=>{}};
vm.createContext(heroContext);
vm.runInContext(source.slice(source.indexOf('  function setTypes('), source.indexOf('  function fullRecords(')),heroContext);
vm.runInContext(source.slice(source.indexOf('  function initShow()'),source.indexOf('    var root = $("lc-show");'))+'}',heroContext);
heroContext.initShow();
page.querySelector('[data-only="yakap"]').click();
assert.deepEqual(Object.keys(chosen).filter(t=>chosen[t]),['yakap']);assert.deepEqual(activated,['yakap']);
const dataFile=fs.readdirSync('kidney-care/data').find(name=>/^fdc\..*\.json$/.test(name));
const data=JSON.parse(fs.readFileSync('kidney-care/data/'+dataFile));
const expected={hd:data.c.length,pd:data.z.filter(c=>c.zp.includes('pd')).length,kt:data.z.filter(c=>c.zp.some(p=>p.startsWith('kt'))).length};
for(const type of ['yakap','gamot']) expected[type]=JSON.parse(fs.readFileSync('kidney-care/data/'+type+'/'+type+'.json')).records.length;
expected['assist-local']=JSON.parse(fs.readFileSync('kidney-care/data/assist-local/assist-local.json')).records.length+Object.values(JSON.parse(fs.readFileSync('kidney-care/data/financial-assistance/manifest.json')).counts).reduce((a,b)=>a+b,0);
for(const [type,count] of Object.entries(expected)) assert.equal(Number(page.querySelector('[data-only="'+type+'"] b').textContent.replaceAll(',','')),count);

console.log('PASS: SSR hero buttons, phone dialog semantics/history/focus, lazy context, desktop toggle, one resize per change.');
w.close();
