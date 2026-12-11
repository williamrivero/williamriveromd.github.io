// Behavioral checks for the landing controller without a browser or network.
const fs = require('node:fs');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const script = fs.readFileSync(require('node:path').join(__dirname, '../../assets/handout-landing.js'), 'utf8');
function run({ reduced=false, shade='', search='', covers=false, canvas=false }={}) {
  const handlers = new Map(), timers = new Map(); let serial=0, now=0; const frames=new Map();
  function element(id) {
    return {id, textContent:'', hidden:true, disabled:false, dataset:{}, style:{}, attrs:{}, children:[],
      classList:{toggle(k,v){this[k]=v;}},
      setAttribute(k,v){this.attrs[k]=v;},getAttribute(k){return k==='src'?this.src:this.attrs[k];},
      addEventListener(k,f){handlers.set(id+':'+k,f);},
      contains(el){return !!el && el.inside;},
      querySelector(sel){return this.children[0];}
    };
  }
  const data=['diet','logs','staff'].map((key,i)=>({key,label:key,desc:'Description '+key,count:i+3,title:'Cover '+key,thumb:key+'.webp',pdf:key+'.pdf',pages:i+1,fillable:i===1}));
  if(covers) data[0].covers=[{title:'First',thumb:'first.webp',pdf:'first.pdf'},{title:'Second',thumb:'second.webp',pdf:'second.pdf'}];
  const ids={};
  ['hl-data','handout-landing','hl-pause','hl-prev','hl-next','hl-status','hl-category','hl-description','hl-position','hl-category-link','hl-preview-kind','hl-preview-title','hl-preview-meta','hl-cover','hl-preview-link'].forEach(id=>ids[id]=element(id));
  ids['hl-data'].textContent=JSON.stringify(data);
  if(canvas){ids['hl-genie']=element('hl-genie');ids['hl-genie'].getContext=()=>({clearRect(){},fillRect(){},drawImage(){}});}
  const tiles=data.map(c=>{const t=element(c.key),n=element(c.key+'-number');n.dataset.total=c.count;t.children=[n];return t;});
  const selectors={'.hl-controls':element('controls'),'.hl-selector':element('selector'),'.hl-progress span':element('progress')};
  ids['handout-landing'].querySelector=s=>selectors[s];
  ids['handout-landing'].querySelectorAll=()=>tiles;
  const html=element('html'); html.dataset.shade=shade;
  const doc={querySelector:()=>true,getElementById:id=>ids[id],documentElement:html,hidden:false,addEventListener:(e,f)=>handlers.set('document:'+e,f)};
  const media={matches:reduced,addEventListener:(e,f)=>handlers.set('media:'+e,f)};
  const sandbox={document:doc,matchMedia:()=>media,navigator:{},location:{search},URLSearchParams,
    performance:{now:()=>now},requestAnimationFrame:f=>{frames.set(++serial,f);return serial;},cancelAnimationFrame:id=>frames.delete(id),
    Image:class {constructor(){this.width=480;this.height=678;}set src(v){this.onload();}},
    setTimeout:f=>{timers.set(++serial,f);return serial;},clearTimeout:id=>timers.delete(id),
    MutationObserver:class {constructor(f){handlers.set('shade',f);}observe(){}},window:{}};
  vm.runInNewContext(script,sandbox);
  const fire=(id,e,payload={})=>handlers.get(id+':'+e)(payload);
  const advance=t=>{now=t;const pending=[...frames.values()];frames.clear();pending.forEach(f=>f(t));};
  return {ids,tiles,timers,fire,handlers,media,doc,advance};
}
let x=run();assert.equal(x.timers.size,1);assert.equal(x.tiles[0].children[0].textContent,'00');
x.fire('hl-next','click');assert.equal(x.ids['hl-category'].textContent,'logs');assert.equal(x.ids['hl-preview-link'].href,'logs.pdf');assert.equal(x.ids['hl-category-link'].href,'?cat=logs#browse');
x.fire('hl-pause','click');assert.equal(x.timers.size,0);assert.equal(x.ids['hl-pause'].attrs['aria-pressed'],'true');
x.fire('hl-pause','click');assert.equal(x.timers.size,1);
x.fire('handout-landing','focusin');assert.equal(x.timers.size,0);
x.fire('selector','keydown',{key:'ArrowDown',preventDefault(){}});assert.equal(x.ids['hl-category'].textContent,'staff');
x.fire('handout-landing','focusout',{relatedTarget:null});assert.equal(x.timers.size,1);
x.doc.hidden=true;x.fire('document','visibilitychange');assert.equal(x.timers.size,0);
x=run({reduced:true});assert.equal(x.timers.size,0);assert.equal(x.tiles[0].children[0].textContent,'03');assert(x.ids['hl-pause'].disabled);x.fire('hl-next','click');assert.equal(x.ids['hl-category'].textContent,'logs');assert.equal(x.timers.size,0);
x=run({shade:'epaper'});assert.equal(x.timers.size,0);assert.equal(x.tiles[0].children[0].textContent,'03');
x=run({search:'?cat=staff'});assert.equal(x.ids['hl-category'].textContent,'staff');
console.log('PASS: rotation, synchronized destinations, zero-to-total counts, pause/resume, focus, keyboard, visibility, reduced motion, E-paper, category deep links');

x=run({covers:true});assert.equal(x.ids['hl-preview-title'].textContent,'First');[...x.timers.values()][0]();assert.equal(x.ids['hl-category'].textContent,'logs');[...x.timers.values()][0]();assert.equal(x.ids['hl-category'].textContent,'staff');[...x.timers.values()][0]();assert.equal(x.ids['hl-preview-title'].textContent,'Second');assert.equal(x.ids['hl-preview-link'].href,'second.pdf');console.log('PASS: category tour returns to the next cover with synchronized links');

// An outgoing cover retains its destination until the incoming sheet dominates.
x=run({canvas:true});x.advance(2000);[...x.timers.values()][0]();
assert.equal(x.ids['hl-preview-title'].textContent,'Cover diet');
x.advance(2900);assert.equal(x.ids['hl-preview-link'].href,'diet.pdf');
x.advance(3000);assert.equal(x.ids['hl-preview-title'].textContent,'Cover logs');assert.equal(x.ids['hl-preview-link'].href,'logs.pdf');
x.advance(4000);assert(x.ids['hl-genie'].hidden);
[...x.timers.values()][0]();x.fire('hl-pause','click');x.advance(4100);
assert(x.ids['hl-genie'].hidden);assert.equal(x.ids['hl-preview-title'].textContent,'Cover staff');assert.equal(x.ids['hl-preview-link'].href,'staff.pdf');
x=run({canvas:true,reduced:true});assert.equal(x.ids['hl-preview-link'].href,'diet.pdf');assert(x.ids['hl-genie'].hidden);
console.log('PASS: midpoint caption/link handover, interrupted transition, and reduced-motion fallback');
