/* Palengke Plate interface. Rendering and input only; all math lives in model.js (window.PP). No network, no sound. */
(function(){
'use strict';
const STORAGE='pp-progress-v1', ARCADE='https://renalcarematters.com/renal-arcade';
const FOODS_BY_ID=Object.fromEntries(FOODS.map(f=>[f.id,f]));
const MEALS=[['breakfast','Breakfast'],['lunch','Lunch'],['dinner','Dinner'],['merienda','Merienda']];
const MEAL_NAME=Object.fromEntries(MEALS);MEAL_NAME.merienda='Merienda';
const STALLS=[['gulayan','Gulayan','vegetables'],['prutasan','Prutasan','fruit'],['isdaan','Isdaan at Karnehan','fish and meat'],['sarisari','Sari-sari','packaged'],['karinderya','Karinderya','dishes and sabaw']];
const STALL_HUE={gulayan:140,prutasan:35,isdaan:205,sarisari:285,karinderya:12};
const METERS=[
 {id:'k',name:'Potassium',unit:'mg',step:50},{id:'phos',name:'Phosphorus',unit:'mg',step:50},
 {id:'na',name:'Sodium',unit:'mg',step:50},{id:'fluid',name:'Fluid',unit:'mL',step:50},{id:'protein',name:'Protein',unit:'g',step:5}];
const PREP_TEXT={
 leach:['Peel, cut, boil in plenty of water, discard it','lowers potassium'],
 rinse:['Rinse before using','lowers sodium'],
 noSauce:null,
 halfSabaw:['Measure the sabaw (half a bowl)','lowers fluid and sodium']};
const snd=(n)=>{try{if(window.PP_SOUND)PP_SOUND.play(n);}catch{}};
let timers=[];
const later=(fn,ms)=>timers.push(setTimeout(fn,ms));
const $=s=>document.querySelector(s);
function h(tag,attrs,...kids){const e=document.createElement(tag);for(const[k,v]of Object.entries(attrs||{})){if(k.startsWith('aria-')&&v!=null){e.setAttribute(k,String(v));continue;}if(v===false||v==null)continue;if(k==='class')e.className=v;else if(k==='text')e.textContent=v;else e.setAttribute(k,v===true?'':v);}for(const c of kids.flat())if(c!=null)e.append(c.nodeType?c:document.createTextNode(c));return e;}
const fmt=n=>Math.round(n).toLocaleString('en-US');
const round=(v,step)=>Math.round(v/step)*step;

/* ---------- saved progress: stars per patient only ---------- */
let storageOK=true;
function loadProgress(){
  try{const raw=localStorage.getItem(STORAGE);if(!raw)return{};const o=JSON.parse(raw);const out={};
    if(o&&typeof o==='object'&&o.stars&&typeof o.stars==='object')for(const p of PROFILES){const n=o.stars[p.id];if(Number.isInteger(n)&&n>=0&&n<=3)out[p.id]=n;}
    return out;}catch{return{};}
}
let stars=loadProgress();
function saveProgress(){try{localStorage.setItem(STORAGE,JSON.stringify({stars}));}catch{storageOK=false;}}

/* ---------- state ---------- */
const S={profile:null,meal:'breakfast',stall:'gulayan',entries:[],openMeter:null};
const profileOf=id=>PROFILES.find(p=>p.id===id);
const plateOf=()=>S.entries.flatMap(e=>Array.from({length:e.count},()=>({meal:e.meal,foodId:e.foodId,preps:e.preps.slice()})));
function show(id,focus){timers.forEach(clearTimeout);timers=[];for(const s of['patients','brief','market','result'])$('#'+s).hidden=s!==id;if(focus){const t=$('#'+id+' h1');if(t){t.tabIndex=-1;t.focus({preventScroll:false});}window.scrollTo(0,0);}}
function zoneSnapshot(){const z=totalsNow().z;return z;}
function changes(before){const z=totalsNow().z,tg=S.profile.targets;return METERS.filter(m=>tg[m.id]!=null&&z[m.id]!==before[m.id]).map(m=>`${m.name}: ${stateText(m.id,z[m.id],tg[m.id])[1].toLowerCase()}.`).join(' ');}
let liveTimer;
function zoneSfx(before){const z=totalsNow().z,tg=S.profile.targets;let r=null;for(const m of METERS){if(tg[m.id]==null)continue;if(z[m.id]==='red'&&before[m.id]!=='red')return 'red';if(z[m.id]==='amber'&&before[m.id]==='green')r='amber';}return r;}
function sfx(action,before){snd(action);const w=zoneSfx(before);if(w)later(()=>snd(w),180);}
function announce(t){clearTimeout(liveTimer);$('#live').textContent='';liveTimer=setTimeout(()=>{$('#live').textContent=t;},30);}

/* ---------- food art: image when present, inline SVG token otherwise ---------- */
function foodArt(food){
  const wrap=h('span',{class:'art','aria-hidden':'true'});
  const hue=STALL_HUE[food.stall]??200,NS='http://www.w3.org/2000/svg';
  const svg=document.createElementNS(NS,'svg');svg.setAttribute('viewBox','0 0 52 52');
  const r=document.createElementNS(NS,'rect');r.setAttribute('width','52');r.setAttribute('height','52');r.setAttribute('fill',`hsl(${hue} 45% 86%)`);
  const c=document.createElementNS(NS,'circle');c.setAttribute('cx','26');c.setAttribute('cy','26');c.setAttribute('r','17');c.setAttribute('fill',`hsl(${hue} 50% 38%)`);
  const t=document.createElementNS(NS,'text');t.setAttribute('x','26');t.setAttribute('y','32');t.setAttribute('text-anchor','middle');t.setAttribute('font-size','17');t.setAttribute('font-weight','800');t.setAttribute('fill','#fff');t.setAttribute('font-family','sans-serif');t.textContent=food.name.charAt(0).toUpperCase();
  svg.append(r,c,t);wrap.append(svg);
  if(PP_ART.includes(food.id)){const img=new Image();img.alt='';img.width=52;img.height=52;img.loading='lazy';img.decoding='async';img.onload=()=>wrap.replaceChildren(img);img.src=`../images/arcade/palengke/${food.id}.webp`;}
  return wrap;
}

/* ---------- patients ---------- */
function starText(id){const n=stars[id];return n==null?'Not played yet':`${n} of 3 stars`;}
function renderPatients(){
  const root=$('#patients');root.replaceChildren(
    h('p',{class:'eyebrow',text:'Renal Arcade / Palengke Plate'}),
    h('h1',{text:'Palengke Plate'}),
    h('p',{class:'lead',text:'Shop the palengke and build one day of Filipino meals for a fictional person. Watch what each choice does to potassium, phosphorus, sodium, fluid and protein. No timer, no wrong first try.'}),
    h('p',{class:'notice',text:PP_COPY.homeNotice}),
    h('div',{class:'cards'},PROFILES.map(p=>{
      const n=stars[p.id];
      return h('button',{class:'pcard','data-patient':p.id},
        h('span',{class:'tag',text:'Fictional patient'}),h('h3',{text:`${p.name}, ${p.age}`}),h('p',{text:p.summary}),
        h('span',{class:'stars'},h('span',{class:'glyph','aria-hidden':'true',text:n==null?'☆☆☆':'★'.repeat(n)+'☆'.repeat(3-n)}),h('span',{text:starText(p.id)})));
    })));
  if(!storageOK)root.append(h('p',{class:'notice',text:'Progress cannot be saved in this browser, but you can still play.'}));
}
function targetRows(p){
  const t=p.targets,rows=[['Potassium',t.k==null?'No limit set for this patient':`up to about ${fmt(t.k)} mg`],['Phosphorus (absorbed)',`up to about ${fmt(t.phos)} mg`],['Sodium',`up to about ${fmt(t.na)} mg`],['Fluid in the foods',`up to about ${fmt(t.fluid)} mL`],['Protein',`reach about ${fmt(t.protein)} g`]];
  return h('table',{class:'targets'},h('tbody',{},rows.map(r=>h('tr',{},h('th',{scope:'row',text:r[0]}),h('td',{text:r[1]})))));
}
function renderBrief(){
  const p=S.profile;
  $('#brief').replaceChildren(h('button',{class:'back',id:'to-patients',text:'← All patients'}),
    h('div',{class:'brief-grid'},
      h('div',{class:'panel'},h('p',{class:'tag',text:'Fictional patient'}),h('h1',{text:`${p.name}, ${p.age}`}),h('p',{text:p.summary}),
        h('ul',{class:'labs'},p.labs.map(l=>h('li',{},h('b',{text:l[0]}),l[1])))),
      h('div',{class:'panel'},h('h2',{text:'Today’s plate must respect'}),h('p',{class:'notice',text:PP_COPY.targetsNote}),targetRows(p),
        p.briefNote?h('p',{text:p.briefNote}):null),
      h('p',{class:'notice',text:PP_COPY.briefNotice}),
      h('div',{},h('button',{class:'primary',id:'start',text:'Go to the palengke'})))
  );
}

/* ---------- market ---------- */
function totalsNow(){const plate=plateOf(),t=PP.totals(plate,FOODS_BY_ID);let listed=0;for(const e of S.entries)listed+=PP.effective(FOODS_BY_ID[e.foodId],e.preps).phosListed*e.count;return{t,z:PP.zones(t,S.profile.targets),listed};}
function stateText(m,zone,target){
  if(target==null)return['✓','No limit for this patient'];
  if(zone==='green')return['✓','In range'];
  if(zone==='amber')return['!',m==='protein'?'Below target':'Near the limit'];
  return['✕','Over'];
}
function meterBar(id,target,total){
  if(target==null)return null;
  const pct=total/target;
  const segs=id==='protein'?[['amber',90],['green',30],['red',30]]:[['green',100],['amber',15],['red',15]];
  const scale=segs.reduce((a,s)=>a+s[1],0);
  const bar=h('span',{class:'bar','aria-hidden':'true'},segs.map(s=>h('span',{'data-seg':s[0],style:`width:${s[1]/scale*100}%`})));
  bar.append(h('span',{class:'fill',style:`width:${Math.min(pct*100/scale,1)*100}%`}));
  return bar;
}
function renderMeters(){
  const {t,z}=totalsNow(),tg=S.profile.targets;
  $('#meters').replaceChildren(...METERS.map(m=>{
    const [g,txt]=stateText(m.id,z[m.id],tg[m.id]);
    return h('button',{class:'meter','data-meter':m.id,'data-zone':z[m.id],'data-total':Math.round(t[m.id]),'aria-expanded':S.openMeter===m.id,'aria-controls':'meter-detail'},
      h('span',{class:'m-name'},m.name),
      meterBar(m.id,tg[m.id],t[m.id]),
      h('span',{class:'m-state'},h('span',{'aria-hidden':'true',text:g}),h('span',{text:txt})),
      h('span',{class:'m-open',text:'Tap for details'}));
  }));
  renderDetail();
}
function renderDetail(){
  const box=$('#meter-detail');
  if(!S.openMeter){box.hidden=true;return;}
  const m=METERS.find(x=>x.id===S.openMeter),p=S.profile,{t,z,listed}=totalsNow(),tg=p.targets[m.id];
  const kids=[h('h3',{text:m.name})];
  const sofar=`So far on this plate: about ${fmt(round(t[m.id],m.step))} ${m.unit}.`;
  if(tg==null)kids.push(h('p',{text:PP_COPY.noLimit}),h('p',{text:sofar}));
  else{
    kids.push(h('p',{text:sofar}),h('p',{text:m.id==='protein'?`Target to reach: about ${fmt(tg)} ${m.unit} a day.`:`Limit for this patient: about ${fmt(tg)} ${m.unit} a day.`}),
      h('p',{},h('b',{text:stateText(m.id,z[m.id],tg)[1]+'. '})));
  }
  if(m.id==='phos')kids.push(h('p',{text:`Listed on the plate: about ${fmt(round(listed,50))} mg. Absorbed, which is what the meter counts: about ${fmt(round(t.phos,50))} mg.`}),h('p',{text:PP_COPY.phosWeights}));
  kids.push(h('p',{text:p.why[m.id]}));
  if(m.id==='fluid')kids.push(h('p',{text:p.fluidNote}));
  kids.push(h('p',{class:'notice',text:PP_COPY.detailNotice.replace('{name}',p.name)}));
  box.replaceChildren(...kids);box.hidden=false;
}
function prepButtons(e,food){
  const out=[];
  for(const id of food.preps){
    let label,hint;
    if(id==='noSauce'){if(!food.sauceNa)continue;label=`Skip the ${food.sauce}`;hint='Skipping the sauce lowers the sodium.';}
    else[label,hint]=PREP_TEXT[id];
    out.push(h('button',{class:'prep','data-prep':id,'data-k':`prep:${e.meal}:${e.foodId}:${id}`,'aria-pressed':e.preps.includes(id)},label,h('small',{text:hint})));
  }
  return out.length?h('div',{class:'preps'},out):null;
}
function renderTray(){
  const focusKey=document.activeElement&&document.activeElement.dataset?document.activeElement.dataset.k:null;
  $('#tray').replaceChildren(...MEALS.map(([id,label])=>{
    const es=S.entries.filter(e=>e.meal===id),n=es.reduce((a,e)=>a+e.count,0);
    return h('div',{class:'slot'},
      h('button',{class:'slot-head','data-meal':id,'data-k':'meal:'+id,'aria-pressed':S.meal===id},h('span',{text:label}),h('small',{text:n?`${n} serving${n>1?'s':''}`:(id==='merienda'?'optional':'empty')})),
      h('ul',{'data-list':id,'aria-label':`${label} plate`},es.length?es.map(e=>{
        const f=FOODS_BY_ID[e.foodId];
        return h('li',{class:'item','data-item':e.foodId},
          h('div',{class:'item-row'},h('span',{class:'item-name',text:f.name}),h('span',{class:'count','aria-label':`${e.count} servings`,text:'×'+e.count}),
            h('button',{class:'rm','data-remove':e.foodId,'data-k':`rm:${e.meal}:${e.foodId}`,'aria-label':`Remove one serving of ${f.name} from ${label}`,text:'−'})),
          prepButtons(e,f));
      }):[h('li',{class:'empty',text:'Nothing yet'})]));
  }));
  const el=focusKey&&document.querySelector(`[data-k="${focusKey}"]`);
  if(el)el.focus();else if(focusKey&&focusKey.startsWith('rm:')){const m=document.querySelector(`[data-meal=${focusKey.split(':')[1]}]`);if(m)m.focus();}
  $('#adding').replaceChildren('Adding to ',h('b',{text:MEAL_NAME[S.meal]}),'. Each tap adds one serving.');
}
function renderServe(){
  const c=PP.canServe(plateOf());
  $('#serve').disabled=!c.ok;
  const list=c.missing.length>1?c.missing.slice(0,-1).join(', ')+' and '+c.missing.slice(-1):c.missing[0];
  $('#serve-hint').textContent=c.ok?'Ready to serve. Merienda is optional.':`Add something to ${list} to serve the plate.`;
}
function factsFor(f){
  const absorbed=Math.max(5,round(f.phos*PP.PHOS_WEIGHT[f.phosClass],5));
  const na=f.sauceNa?`Na ${f.na} mg (+ about ${f.sauceNa} mg in the ${f.sauce})`:`Na ${f.na} mg`;
  const li=[`K ${f.k} mg`,`Phos ${f.phos} mg listed, about ${absorbed} mg absorbed (${f.phosClass})`,na];
  if(f.fluid)li.push(`Fluid ${f.fluid} mL`);li.push(`Protein ${f.protein} g`);
  return h('div',{},h('p',{class:'standin facts-lead',text:'Per portion, about:'}),h('ul',{class:'facts'},li.map(x=>h('li',{text:x}))));
}
function labelPanel(f){
  const hit=i=>/phosph/i.test(i),hits=f.label.filter(hit);
  const absorbed=Math.round(f.phos*PP.PHOS_WEIGHT[f.phosClass]);
  return h('div',{class:'label-panel','data-label':f.id,hidden:true},
    h('b',{class:'t',text:'Illustrative label.'}),'Ingredients:',
    h('ul',{},f.label.map(i=>h('li',{},hit(i)?h('span',{class:'phos-hit',text:i}):i))),
    h('p',{class:'phos-note',text:hits.length?`A "phos" additive is listed. In this game the ${f.phos} mg listed here counts as about ${absorbed} mg absorbed.`:'No "phos" additive is listed on this illustrative label.'}));
}
function renderFoods(){
  $('#stalls').replaceChildren(...STALLS.map(([id,name,sub])=>h('button',{class:'stall','data-stall':id,'aria-pressed':S.stall===id},name,h('small',{text:sub}))));
  $('#foods').replaceChildren(...FOODS.filter(f=>f.stall===S.stall).map(f=>{
    return h('div',{class:'food'},
      h('button',{class:'food-add','data-food':f.id,'aria-label':`Add one serving of ${f.name} to ${MEAL_NAME[S.meal]}`},foodArt(f),
        h('span',{class:'ftext'},h('span',{class:'fname',text:f.name}),h('span',{class:'fen',text:f.english})),h('span',{class:'add-hint','aria-hidden':'true',text:'+ Add'})),
      h('span',{class:'portion',text:'Portion: '+f.portion}),
      factsFor(f),
      f.proxy?h('p',{class:'standin',text:`Stand-in: ${f.proxyNote}`}):null,
      f.portionNote?h('p',{class:'standin',text:`Portion note: ${f.portionNote}`}):null,
      f.label?h('button',{class:'flip','data-flip':f.id,'aria-expanded':'false'},'Flip the label'):null,
      f.label?labelPanel(f):null);
  }));
}
function refresh(){renderMeters();renderTray();renderServe();}
function renderMarket(){
  const p=S.profile;
  $('#market').replaceChildren(
    h('div',{class:'market-top'},h('h1',{text:`${p.name}’s day`}),h('span',{class:'tag',text:'Fictional patient'}),h('button',{class:'back',id:'to-brief',text:'Patient brief'})),
    h('div',{class:'layout'},
      h('div',{class:'side'},h('div',{class:'meters',id:'meters'}),h('div',{id:'meter-detail',hidden:true,role:'region','aria-label':'Meter details'}),h('div',{class:'tray',id:'tray'})),
      h('div',{class:'shop'},h('p',{class:'adding',id:'adding'}),h('div',{class:'stalls',id:'stalls'}),h('div',{class:'foods',id:'foods'})),
      h('div',{class:'servebar'},h('button',{class:'primary',id:'serve',text:'Serve the plate'}),h('p',{id:'serve-hint'}))));
  S.openMeter=null;renderFoods();refresh();
}
function addFood(id){
  const f=FOODS_BY_ID[id],zb=zoneSnapshot();let e=S.entries.find(x=>x.meal===S.meal&&x.foodId===id);
  if(e)e.count++;else S.entries.push({meal:S.meal,foodId:id,preps:[],count:1});
  refresh();sfx('add',zb);announce(`Added ${f.name} to ${MEAL_NAME[S.meal]}. ${changes(zb)}`.trim());
}
function removeOne(meal,id){
  const zb=zoneSnapshot(),i=S.entries.findIndex(x=>x.meal===meal&&x.foodId===id);if(i<0)return;
  if(--S.entries[i].count<=0)S.entries.splice(i,1);
  refresh();sfx('remove',zb);announce(`Removed one serving of ${FOODS_BY_ID[id].name}. ${changes(zb)}`.trim());
}
function togglePrep(meal,id,prep){
  const zb=zoneSnapshot(),e=S.entries.find(x=>x.meal===meal&&x.foodId===id);if(!e)return;
  e.preps=e.preps.includes(prep)?e.preps.filter(x=>x!==prep):[...e.preps,prep];refresh();sfx('prep',zb);const c=changes(zb);if(c)announce(c);
}

/* ---------- result ---------- */
function ruleHits(plate,p){
  const rules=p.rules||[],hits=[],foods=[...new Set(plate.map(i=>FOODS_BY_ID[i.foodId]))];
  const flag={noRaw:'raw',noTacrolimusFruit:'tacrolimus'};
  for(const r of rules){const hit=foods.filter(f=>(f.flags||[]).includes(flag[r]));if(hit.length&&p.ruleWhy&&p.ruleWhy[r])hits.push(p.ruleWhy[r].replace('{foods}',hit.map(f=>f.name).join(', ')));}
  return hits;
}
function topSodium(plate){
  const by={};for(const i of plate)by[i.foodId]=(by[i.foodId]||0)+PP.effective(FOODS_BY_ID[i.foodId],i.preps).na;
  const rows=Object.entries(by).filter(r=>r[1]>0).sort((a,b)=>b[1]-a[1]).slice(0,2).map(r=>FOODS_BY_ID[r[0]].name);
  return rows.join(' and ');
}
function proteinStalls(){
  const best={};for(const f of FOODS)best[f.stall]=Math.max(best[f.stall]||0,f.protein);
  const names=STALLS.filter(s=>best[s[0]]>0).sort((a,b)=>best[b[0]]-best[a[0]]).slice(0,2).map(s=>s[1]);
  return `the ${names.join(' or ')} ${names.length>1?'stalls':'stall'}`;
}
function renderResult(){
  const p=S.profile,plate=plateOf(),n=PP.stars(plate,FOODS_BY_ID,p);
  if(stars[p.id]==null||n>stars[p.id])stars[p.id]=n;saveProgress();
  const {t,z}=totalsNow(),tg=p.targets;
  const names=m=>METERS.find(x=>x.id===m).name;
  const bad=METERS.filter(m=>z[m.id]==='red').map(m=>m.id),amber=METERS.filter(m=>z[m.id]==='amber').map(m=>m.id);
  const stallCount=new Set(plate.map(i=>FOODS_BY_ID[i.foodId].stall)).size;
  const hits=ruleHits(plate,p);
  const lines=[];let head;
  const A=PP_COPY.adjust;
  const fixFor=m=>m==='protein'?(t.protein>tg.protein?A.proteinHigh:A.proteinLow.replace('{stalls}',proteinStalls())):m==='na'?(topSodium(plate)?A.na.replace('{top}',topSodium(plate)):A.naNoTop):A[m];
  if(n>0){
    head='Why this plate works';
    const ok=METERS.filter(m=>m.id!=='protein'&&z[m.id]==='green'&&tg[m.id]!=null).map(m=>m.name.toLowerCase());
    lines.push(`${ok.length?ok.join(', ').replace(/, ([^,]*)$/,' and $1').replace(/^./,c=>c.toUpperCase()):'No meter'} stayed within range for ${p.name}.`);
    if(z.protein==='green')lines.push('Protein reached its target without going over.');
    lines.push(`Foods came from ${stallCount} stall${stallCount>1?'s':''}.`);
    if(n<3){
      if(z.protein!=='green')lines.push(`To earn the next star: protein ${t.protein<tg.protein?'is below':'is above'} its target. ${fixFor('protein')}`);
      else{const a=amber.filter(m=>m!=='protein');if(a.length)lines.push(`To earn the next star: ${a.map(names).join(' and ').toLowerCase()} ${a.length>1?'are':'is'} near the limit. ${fixFor(a[0])}`);if(stallCount<3)lines.push('Shopping from at least three stalls also counts toward a third star.');}
    }
  }else{
    head='What to adjust';
    hits.forEach(x=>lines.push(x));
    bad.forEach(m=>lines.push(`${names(m)} went over for ${p.name}. ${fixFor(m)}`));
    if(!lines.length)lines.push('Something on the plate did not fit this patient. Try again and watch the meters.');
  }
  const one=PP_COPY.oneLine[n];
  $('#result').replaceChildren(
    h('p',{class:'tag',text:'Fictional patient'}),h('h1',{text:`${p.name}’s plate`}),
    h('div',{class:'result-banner'},h('div',{class:'bigstars','aria-hidden':'true',text:'★'.repeat(n)+'☆'.repeat(3-n)}),h('p',{},h('b',{class:'stars-text',text:`${n} of 3 stars`}),' · '+one)),
    h('div',{class:'panel result'},h('h2',{text:head}),h('ul',{},lines.map(l=>h('li',{text:l}))),
      h('ul',{class:'meters-final'},METERS.map(m=>h('li',{text:`${m.name}: ${stateText(m.id,z[m.id],tg[m.id])[1]}`})))),
    h('div',{class:'panel',style:'margin-top:14px'},h('h2',{text:'What this plate teaches'}),h('p',{text:p.lesson}),h('p',{},h('b',{text:'For someone else: '}),p.contrast),
      h('p',{class:'notice',text:PP_COPY.resultNotice})),
    h('div',{class:'actions'},h('button',{class:'secondary',id:'try-again',text:'Try again'}),h('button',{class:'primary',id:'next-patient',text:'Next patient'}),h('button',{class:'text-button',id:'to-patients2',text:'All patients'})));
}

function resultSounds(){
  const n=PP.stars(plateOf(),FOODS_BY_ID,S.profile);snd('serve');
  if(n===0)later(()=>snd('zero'),750);else for(let i=0;i<n;i++)later(()=>snd('star'),750+i*330);
}
/* ---------- sound toggle ---------- */
function syncSound(){const on=!!(window.PP_SOUND&&PP_SOUND.isEnabled());const b=$('#sound');b.setAttribute('aria-pressed',on);$('#sound-label').textContent=on?'Sound on':'Sound off';}
$('#sound').onclick=()=>{if(!window.PP_SOUND)return;PP_SOUND.setEnabled(!PP_SOUND.isEnabled());syncSound();snd('tab');};
syncSound();

/* ---------- dialogs ---------- */
function showModal(html){$('#modal-content').innerHTML=html;const hd=$('#modal-content h2');if(hd)hd.id='modal-title';$('#modal').showModal();}
$('#close-modal').onclick=()=>$('#modal').close();
$('#help').onclick=()=>showModal(PP_COPY.help);
$('#about').onclick=()=>showModal(PP_COPY.about);

/* ---------- events ---------- */
document.addEventListener('click',ev=>{
  const t=ev.target.closest('button');if(!t)return;
  const d=t.dataset;
  if(d.patient){S.profile=profileOf(d.patient);renderBrief();show('brief',true);}
  else if(t.id==='to-patients'||t.id==='to-patients2'){renderPatients();show('patients',true);}
  else if(t.id==='start'||t.id==='try-again'){S.entries=[];S.meal='breakfast';S.stall='gulayan';renderMarket();show('market',true);}
  else if(t.id==='to-brief'){renderBrief();show('brief',true);}
  else if(t.id==='next-patient'){const i=PROFILES.indexOf(S.profile);S.profile=PROFILES[(i+1)%PROFILES.length];renderBrief();show('brief',true);}
  else if(t.id==='serve'){renderResult();show('result',true);resultSounds();}
  else if(d.meal&&t.classList.contains('slot-head')){S.meal=d.meal;renderTray();}
  else if(d.stall){snd('tab');S.stall=d.stall;renderFoods();const b=document.querySelector(`[data-stall=${d.stall}]`);if(b)b.focus();}
  else if(d.food)addFood(d.food);
  else if(d.remove){removeOne(t.closest('ul').dataset.list,d.remove);}
  else if(d.prep){const li=t.closest('li');togglePrep(t.closest('ul').dataset.list,li.dataset.item,d.prep);}
  else if(d.flip){snd('flip');const p=document.querySelector(`[data-label=${d.flip}]`),open=p.hidden;p.hidden=!open;t.setAttribute('aria-expanded',open);t.textContent=open?'Hide the label':'Flip the label';}
  else if(d.meter){S.openMeter=S.openMeter===d.meter?null:d.meter;renderMeters();const b=document.querySelector(`[data-meter=${d.meter}]`);if(b)b.focus();}
});

renderPatients();show('patients');
})();
