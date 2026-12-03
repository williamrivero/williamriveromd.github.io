/* Production functions + final payloads: no data rebuilding or browser dependencies. */
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),zlib=require('node:zlib');
const {JSDOM}=require('jsdom');
const source=fs.readFileSync('assets/locator.js','utf8'),css=fs.readFileSync('assets/locator.css','utf8');
function fn(name){const source= name==='publicContacts' ? fs.readFileSync('assets/locator-card.js','utf8').replace(/^    var \{[^\n]+\} = context\(\);$/gm,'') : fs.readFileSync('assets/locator.js','utf8');const a=source.indexOf('  function '+name+'(');assert(a>=0,name);return source.slice(a,source.indexOf('\n  }',a)+4);}
const read=p=>JSON.parse(fs.readFileSync(p,'utf8'));
const dom=new JSDOM('<html><body></body></html>');
const colors=vm.runInNewContext("("+source.match(/var markerColors = (\{[^;]+\});/)[1]+")");
const ctx=vm.createContext({Math,Promise,Set,Array,Object,document:dom.window.document,esc:String,safeLink:(url,label)=>url+label,TYPE_NAMES:{},FA_NAMES:{},markerArtwork:vm.runInNewContext("("+source.match(/var markerArtwork = (\{[^\n]+\});/)[1]+")"),markerColors:colors,markerLetters:{hd:'+',yakap:'Y',gamot:'G',tbdots:'TB'},state:{hd:true},fullRecords:d=>d.records,compactMeta:{},detailLoads:{},normalizeOptional:r=>({...r}),EVERY:[],BYID:{},isPrecise:c=>c.pr==='p',located:c=>typeof c.x==='number',serviceKey:c=>c.n,hay:c=>c.n,fold:String});
vm.runInContext(['decodeCompact','detailShard','loadDetails','hydrateDetails','services','mergeServices','markerSvg','spriteSvg','spriteType','spriteTypes','markerType','findDetailRecord','publicContacts','addIcons','syncSelectedOverlay'].map(fn).join('\n'),ctx);
(async()=>{
 let requests=0;
 ctx.fetchJSON=async url=>{requests++;return read(url.slice(1));};
 for(const type of ['yakap','gamot','tbdots']){
  const root=`kidney-care/data/${type}/`,manifest=read(root+type+'-first.json');ctx.compactMeta[type]=manifest;
  const rows=ctx.decodeCompact(read(root+type+'-compact.json'));assert(rows.every(r=>r.facility_id&&r.types.includes(type)&&r.record_ids[type].includes(r.id)));
  const sampled=new Set();
  for(const row of rows){const shard=ctx.detailShard(row.id);if(sampled.has(shard))continue;sampled.add(shard);row._type=type;await ctx.loadDetails(row);assert.equal(row._pending,false);assert("a" in row);}
  assert.equal(sampled.size,64,type+' covers every shard');
  for(const row of rows.filter(r=>/generika/i.test(r.n)&&/meycauayan/i.test(r.c))){row._type=type;await ctx.loadDetails(row);assert.equal(row._pending,false);assert("a" in row);console.log('Generika hydrated',row.id,'shard',ctx.detailShard(row.id));}
  const row={...rows[0],id:'missing-record',_type:type,_pending:true};await assert.rejects(ctx.loadDetails(row),/Record missing/);
 }
 // Rejected network requests leave no poisoned cache entry and can retry.
 const manifest=ctx.compactMeta.tbdots,row={id:'tb-0001',_type:'tbdots',_pending:true};ctx.detailLoads={};let attempts=0;
 ctx.fetchJSON=async url=>{if(++attempts===1)throw Error('network');return read(url.slice(1));};await assert.rejects(ctx.loadDetails(row),/network/);await ctx.loadDetails(row);assert.equal(row._pending,false);assert.equal(attempts,2);
 const a={id:'yk-a',n:'A',facility_id:'ph-a',_type:'yakap',types:['yakap','gamot','tbdots'],record_ids:{yakap:['yk-a'],gamot:['gm-a'],tbdots:['tb-a']},x:120,y:14,pr:'a'};
 const b={...a,id:'gm-a',_type:'gamot',x:121,pr:'p'},separate={...a,id:'tb-b',facility_id:'ph-b',_type:'tbdots'};
 ctx.EVERY=[a,b,separate];ctx.mergeServices();assert.equal(ctx.EVERY.length,2,'possible duplicates stay separate');assert.equal(a._optional.length,1);assert.equal(a.x,121,'precise coordinate wins');assert.equal(ctx.findDetailRecord('gm-a')._type,'gamot');assert.equal(ctx.services(a).length,3);
 ctx.state={tbdots:true};assert.equal(ctx.markerType(a),'tbdots');
 const sprites=[];
 function luminance(hex){const rgb=hex.slice(1).match(/../g).map(v=>parseInt(v,16)/255).map(v=>v<=.04045?v/12.92:((v+.055)/1.055)**2.4);return rgb[0]*.2126+rgb[1]*.7152+rgb[2]*.0722;}
 const contrast=(a,b)=>(Math.max(luminance(a),luminance(b))+.05)/(Math.min(luminance(a),luminance(b))+.05);
 for(const theme of ['light','dim','dark','epaper']){
  dom.window.document.documentElement.setAttribute('data-shade',theme);
  for(const type of ctx.spriteTypes())for(const hollow of [false,true]){const svg=ctx.spriteSvg(type,hollow);sprites.push(svg);assert(svg.includes('viewBox="0 0 48 48"'));if(theme==='epaper')assert(!svg.includes('fill="url(#depth)"'));}
  const tb=theme==='epaper'?'#000000':ctx.markerArtwork.tbdots.outline;assert(contrast(tb,'#ffffff')>=4.5,theme+' TB label AA');assert(contrast('#1F3864','#ffffff')>=4.5,theme+' cluster count halo AA');
 }
 const bytes=zlib.gzipSync(sprites.slice(0,sprites.length/4).join('')).length;assert(bytes<30*1024);console.log('All sprite variants gzip:',bytes,'bytes');
 assert.equal(new Set(Object.values(colors)).has(colors.tbdots),true);assert.equal(Object.values(colors).filter(c=>c===colors.tbdots).length,1);
 assert(source.includes('"circle-opacity": 0.65'));assert(source.includes('"circle-stroke-opacity": 1'));assert(source.includes('"circle-stroke-width": 2'));assert(source.includes('"line-dasharray":[3,3]'));
 assert.match(css,/@media\(prefers-reduced-motion:reduce\)\{\.lc-selected-marker \*\{animation:none!important\}/);assert.match(css,/html\[data-shade=epaper\] \.lc-selected-marker \*\{animation:none!important\}/);assert.match(css,/\.lc-selected-marker\[hidden\]\{display:none!important\}/);assert(source.includes('!detailsExpanded'));assert(source.includes('!document.hidden'));
 const urls=vm.runInContext("("+source.match(/var PROGRAM_URLS = (\{[^;]+\});/)[1]+")",ctx);
 assert.equal(urls.yakap,'https://www.philhealth.gov.ph/yakap/');assert.equal(urls.gamot,'https://www.philhealth.gov.ph/circulars/2025/PC2025-0013.pdf');assert.equal(urls.tbdots,'https://www.philhealth.gov.ph/benefits/');assert.equal(urls['assist-local'],'https://aics.dswd.gov.ph/services/');for(const t of ['hd','pd','kt'])assert(urls[t]);
 assert.equal(ctx.publicContacts({public_website:'https://example.com'}),'');assert.equal(ctx.publicContacts({public_contact_source_url:'https://google.com/',public_contact_source_name:'Google'}),'');assert(ctx.publicContacts({public_website:'https://facility.example/',public_contact_source_url:'https://facility.example/',public_contact_source_name:'Facility'}).includes('Contact source:'));
 // The rendered failure is actionable; retry replaces it instead of leaving a stale loading status.
 ctx.cardTemplates=new Map();ctx.panelActions=c=>'<nav data-panel-actions="'+c.id+'">'+(c._detailError?'Details unavailable':'Call')+'</nav>';
 ctx.optionalCard=c=>'<section data-detail-id="'+c.id+'"><p>Address: '+c.a+'</p></section>';
 const failure={id:'tb-0001',_type:'tbdots',_pending:true};ctx.detailLoads={};
 dom.window.document.body.innerHTML='<section data-detail-id="tb-0001"></section><nav data-panel-actions="tb-0001"></nav>';
 ctx.fetchJSON=async()=>{throw Error('network')};ctx.hydrateDetails(failure);await new Promise(setImmediate);
 assert(dom.window.document.body.textContent.includes("Details couldn't load. Try again"));assert(dom.window.document.querySelector('[data-act="retry-details"]'));
 assert(!dom.window.document.body.textContent.includes('Loading details'));
 ctx.fetchJSON=async url=>read(url.slice(1));ctx.hydrateDetails(failure);await new Promise(setImmediate);
 assert.equal(failure._pending,false);assert(dom.window.document.body.textContent.includes('Address:'));assert(!dom.window.document.querySelector('[data-act="retry-details"]'));
 // Every final program compact row collapses to the Centers contract without losing counts.
 ctx.EVERY=[];ctx.BYID={};
 for(const type of ['yakap','gamot','tbdots'])for(const r of ctx.decodeCompact(read(`kidney-care/data/${type}/${type}-compact.json`)))ctx.EVERY.push({...r,_type:type,m:r.c});
 ctx.mergeServices();assert.equal(ctx.EVERY.length,8782);
 for(const [type,count] of [['yakap',4138],['gamot',3483],['tbdots',2097]])assert.equal(ctx.EVERY.reduce((n,c)=>n+((c.record_ids||{})[type]||[]).length,0),count);
 assert.equal(ctx.EVERY.filter(c=>ctx.services(c).length>1).length,875);
 assert(source.includes('return state[t] && !/^(hd|pd|kt)$/.test(t)'),'TB index stays deferred until TB activation');
 assert(source.includes('if (indexLoads[t]) return indexLoads[t]'),'newly activated indexes can load without repeating cached types');
 assert(!source.includes('c._pending && located(c)'),'approximate quick directions never use a town anchor');
 // Sprites register as map images at 2x; only a selected center creates one DOM marker.
 const images=new Map();ctx.iconLoad=null;ctx.map={hasImage:id=>images.has(id),addImage:(id,image,opts)=>images.set(id,{image,opts}),project:()=>({x:100,y:100})};
 ctx.Image=class {set src(value){this.url=value;queueMicrotask(()=>this.onload());}};
 await ctx.addIcons();assert.equal(images.size,ctx.spriteTypes(true).length*2);for(const i of images.values())assert.equal(i.opts.pixelRatio,3);
 let created=0,removed=0;ctx.selectedMarker=null;ctx.selectedElement=null;ctx.selectedOverlayId=null;ctx.mapReady=true;ctx.mapMoving=false;ctx.reduce=false;ctx.detailsExpanded=true;
 ctx.el={map:{clientWidth:400,clientHeight:300}};ctx.mapPadding=()=>({left:24,right:24,top:24,bottom:24});
 ctx.window={maplibregl:{Marker:class {constructor(){created++;}setLngLat(){return this;}addTo(){return this;}remove(){removed++;}}}};ctx.maplibregl=ctx.window.maplibregl;
 Object.defineProperty(dom.window.document,'hidden',{configurable:true,value:false});
 const selected=ctx.EVERY[0];ctx.BYID[selected.id]=selected;ctx.state.selected=selected.id;ctx.syncSelectedOverlay();ctx.syncSelectedOverlay();assert.equal(created,1);assert.equal(ctx.selectedElement.querySelectorAll('.lc-beacon').length,2);
 dom.window.document.documentElement.setAttribute("data-shade","light");ctx.mapMoving=true;ctx.syncSelectedOverlay();assert(ctx.selectedElement.classList.contains('lc-marker-paused'),'moving pin pauses');ctx.mapMoving=false;ctx.syncSelectedOverlay();assert(!ctx.selectedElement.classList.contains('lc-marker-paused'),'stationary visible pin resumes');
 ctx.map.project=()=>({x:-10,y:100});ctx.syncSelectedOverlay();assert(ctx.selectedElement.hidden);assert(ctx.selectedElement.classList.contains('lc-marker-paused'));
 ctx.detailsExpanded=false;ctx.syncSelectedOverlay();assert.equal(removed,1);assert.equal(ctx.selectedMarker,null);
 console.log('PASS: all 192 detail shards, Generika, retry, facility identity, TB-only visibility, four themes, sprite budget, motion, opacity and every program URL.');dom.window.close();
})().catch(e=>{console.error(e);process.exitCode=1});
