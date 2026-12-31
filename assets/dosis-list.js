/* Use the same ingredient-derived interaction classes for both review surfaces. */
function sharedTherapyClasses(ix, selected) {
  const result=[];
  for(const key of ['ace','arb','ccb','thiazide','loop','betablocker','oralanticoag','statin']){
    const ids=selected.filter(s=>ix.g[s]?.c?.includes(key)&&!ix.g[s].loc);
    if(ids.length<2)continue;
    result.push({ids,label:ix.cls[key],note:key==='oralanticoag'?
      'Check for intentional switching and verify the transition plan against both labels. Review bleeding risk.':
      'Confirm that overlapping therapy is intentional.'});
  }
  return result;
}
/* Shared by the reference, checker and scheduler. Only generic IDs cross pages. */
var dosisWorkspace = (function () {
  'use strict';
  const byId = id => document.getElementById(id);
  const index = byId('dd-index'), mono = document.querySelector('.dd-mono .dd-favbtn[data-fav]');
  const tool = byId('dd-ix') || byId('dd-ms');
  if (!index && !mono && !tool) return;
  const measure=document.querySelector('#kidney-dosing .dd-kbasis');
  if(mono && measure) DosisClearance.mount(measure,mono.dataset.fav,measure.textContent.replace(/^Kidney function measure:/,'').trim());
  if(mono && !measure && window.dosisLookup.scopes[mono.dataset.fav]?.source==='labels'){
    const head=document.querySelector('#kidney-dosing .dd-kidney-head');
    if(head)DosisClearance.mount(head,mono.dataset.fav,'');
  }
  const key = 'dosis-medication-list-v1';
  const valid = id => typeof id === 'string' && /^[a-z0-9][a-z0-9-]*$/.test(id);
  const esc = value => String(value == null ? '' : value).replace(/[&<>"']/g,c =>
    ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'})[c]);
  const canonical = mono && document.querySelector('link[rel=canonical]');
  const current = canonical && new URL(canonical.href).pathname.split('/').pop();
  let ids=[], mode='list', data, loading, persistent=true, pair=[], adapter;
  function read(){
    if(!persistent)return;
    try{
      const list=JSON.parse(sessionStorage.getItem(key)||'[]');
      ids=Array.isArray(list)?Array.from(new Set(list.filter(valid))):[];
    }catch(e){persistent=false;}
  }
  read();
  const action=(id,text,cls='')=>'<button type="button" class="ml-action '+cls+'" data-ml="'+id+'">'+esc(text)+'</button>';
  const launch=document.createElement('div');
  launch.className='ml-launch no-print';
  const modal=document.createElement('dialog');
  modal.className='ml-dialog';
  modal.setAttribute('aria-labelledby','ml-title');
  modal.innerHTML='<header><div><small>DOSIS</small><h2 id="ml-title">Medication list</h2></div>'+
    action('close','Close')+'</header><nav aria-label="Medication review">'+
    action('list','Medicines')+action('kidney','Kidney review')+action('compare','Compare')+action('print','Print summary')+
    '</nav><div class="ml-body"></div>';
  document.body.appendChild(modal);
  const body=modal.querySelector('.ml-body');
  function toolbar(){
    launch.innerHTML=(mono&&valid(current)?action('add',ids.includes(current)?'In my list ✓':'Add to list','ml-primary'):'')+
      action('open','My list · '+ids.length,mono?'':'ml-primary')+
      (mono? action('pair','Compare'):'')+
      (adapter? action('import','Add list to tool')+action('save','Add tool medicines to list'):'')+
      '<span class="ml-status" role="status"></span>';
  }
  function status(text){launch.querySelector('.ml-status').textContent=text;}
  if(index){
    const chips=document.querySelector('.dd-index-page .dv-chips');
    if(chips)chips.prepend(launch);else index.prepend(launch);
  }else if(mono){
    mono.closest('.dd-chips').insertAdjacentElement('afterend',launch);
  }else tool.prepend(launch);
  toolbar();
  function write(next){
    ids=Array.from(new Set(next.filter(valid)));
    try{if(ids.length)sessionStorage.setItem(key,JSON.stringify(ids));else sessionStorage.removeItem(key);}
    catch(e){persistent=false;}
    toolbar();
    if(!persistent)status('Tab storage is unavailable. Changes apply to this page only.');
  }
  const path=(s,anchor='')=>'/drugs/'+s+(anchor?'#'+anchor:'');
  const record=s=>data.review?.records[s]||{};
  const drug=s=>data.catalogue.get(s);
  const name=s=>drug(s)?.n||s;
  /* one insulin name covers products of different strengths; the list keeps the generic only and says so */
  const isInsulin=s=>/(^|-)insulin(-|$)/.test(s);
  const INS_NOTE='Generic name only. The product and its concentration (for example, Lantus 100 units/mL or Toujeo 300 units/mL) are not saved; confirm both before scheduling.';
  const has=(s,anchor)=>record(s).sections?.includes(anchor);
  const link=(s,anchor='',text=name(s))=>'<a href="'+path(s,has(s,anchor)?anchor:'')+'">'+esc(text)+'</a>';
  const cite=(s,text)=>esc(text).replace(/\[\[[^\]]+\]\]/g,()=>link(s,'references','[source]'));
  const settings={hd:'Hemodialysis',pd:'Peritoneal dialysis',crrt:'CRRT',pirrt:'PIRRT / SLED'};
  const calculators='<div class="ml-tools"><strong>Kidney calculators</strong>'+
    '<a target="_blank" rel="noopener" href="/guides/calc-cockcroft-gault">CrCl · Cockcroft–Gault ↗</a>'+
    '<a target="_blank" rel="noopener" href="/guides/calc-egfr-ckd-epi">eGFR · CKD-EPI ↗</a></div>';
  function modality(k,m){
    const labels={none:'No change',adjust:'Adjust / caution',avoid:'Avoid',nodata:'NO DATA'};
    const level=k.levels?.[m];
    const text=k.noData?.includes(m)?'NO DATA':Object.hasOwn(labels,level)?labels[level]:'Status unverified';
    return settings[m]+' · '+text;
  }
  function kidneyPrint(s){
    if(!data.review)return 'Kidney data unavailable. Verify each modality in the monograph.';
    const k=record(s).kidney;
    const scope=record(s).scopeNote?record(s).scopeNote+' ':'';
    if(!k)return scope+'No clinician-reviewed kidney guidance available. Check the product label.';
    return scope+
      (k.settings.map(m=>modality(k,m)).join(' / ')||
        'No modality-specific rows. Check the product label.');
  }
  function renal(s){
    const k=record(s).kidney;
    return (record(s).scopeNote?'<p>'+esc(record(s).scopeNote)+'</p>':'')+
      (record(s).pendingReview?'<p>Kidney dosing withheld pending clinician review.</p>':
       k?'<small>RCM kidney guidance'+(k.date?' · Reviewed '+esc(k.date):'')+'</small>'+
      (k.basis?'<p><b>Measure</b> · '+cite(s,k.basis)+'</p>':'')+
      (k.summary?'<details><summary>Reviewed summary</summary><p>'+cite(s,k.summary)+'</p></details>':''):'<p>Reviewed kidney summary unavailable. Check the product label.</p>')+
      '<div class="ml-links">'+link(s,'kidney-dosing','Kidney dosing')+
      (k?k.settings.filter(m=>has(s,'kd-'+m)).map(m=>link(s,'kd-'+m,modality(k,m))).join(''):'')+link(s,'references','Sources')+'</div>';
  }
  function overlaps(){
    const ingredients=new Map(),classes=new Map(),missing=[];
    function group(map,value,s){
      if(!value)return;
      if(!map.has(value))map.set(value,new Set());
      map.get(value).add(s);
    }
    ids.forEach(s=>{
      const parts=data.ix.g[s]?.m||[];
      if(!parts.length)missing.push(name(s));
      parts.forEach(x=>group(ingredients,x.replace(/-/g,' '),s));
      group(classes,drug(s)?.c,s);
    });
    const rows=(map,label)=>Array.from(map).filter(([,set])=>set.size>1).map(([x,set])=>
      '<p><b>'+label+' · '+esc(x)+'</b><br>'+Array.from(set).map(s=>esc(name(s))).join(' · ')+'</p>').join('');
    const shared=sharedTherapyClasses(data.ix,ids);
    const alerts=shared.map(row=>'<p><b>Shared class · '+esc(row.label)+'</b><br>'+
      row.ids.map(s=>esc(name(s))).join(' · ')+'<br>'+esc(row.note)+'</p>').join('');
    for(const [label,set] of classes){
      if(shared.some(r=>Array.from(set).every(s=>r.ids.includes(s))))classes.delete(label);
    }
    const hits=rows(ingredients,'Shared ingredient')+alerts+rows(classes,'Same listed class');
    return '<section class="'+(hits||missing.length?'ml-alert':'ml-quiet')+'"><h3>Duplicate therapy review</h3>'+
      (hits||'<p>No exact ingredient or class matches in the available records.</p>')+
      (missing.length?'<p>Ingredient mapping unavailable for '+esc(missing.join(', '))+'.</p>':'')+
      '<small>Confirm whether overlaps are intentional. Coverage is incomplete.</small></section>';
  }
  function search(){
    return '<label for="ml-query">Add a generic or Philippine brand</label>'+
      '<input type="search" id="ml-query" autocomplete="off" placeholder="Search medicines" aria-controls="ml-options">'+
      '<div id="ml-options" aria-live="polite"></div>';
  }
  const norm=x=>x.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z0-9]+/g,' ').trim();
  function suggestions(q){
    const t=norm(q), box=byId('ml-options');
    if(!t){box.replaceChildren();return;}
    const found=new Map();
    data.terms.forEach(([term,s,display])=>{
      const rank=term===t?3:term.startsWith(t)?2:term.includes(t)?1:0;
      if(rank && rank>(found.get(s)?.rank||0))found.set(s,{rank,display});
    });
    box.innerHTML=Array.from(found).sort((a,b)=>b[1].rank-a[1].rank||name(a[0]).localeCompare(name(b[0])))
      .slice(0,8).map(([s,hit])=>'<button type="button" data-pick="'+s+'" '+(ids.includes(s)?'disabled':'')+'>'+
      esc(name(s))+(hit.display!==name(s)?' · '+esc(hit.display):'')+'<span>'+(ids.includes(s)?'Added':'＋ Add')+'</span></button>').join('')||
      '<p>No match in the medicine index.</p>';
  }
  function prices(s){
    const rows=record(s).prices;
    if(!rows)return 'No retail range in this dataset';
    return '<small>Per unit · '+esc(data.review.checked)+'</small>'+rows.map(([prep,range,n])=>
      '<p>'+esc(prep)+'<br><b>'+esc(range)+'</b> · '+n+(n===1?' pharmacy':' pharmacies')+'</p>').join('')+link(s,'formulary','Pricing sources');
  }
  function comparison(){
    pair=Array.from(new Set(pair.concat(ids))).filter(s=>ids.includes(s)).slice(0,2);
    if(pair.length<2)return '<p>Add two medicines to compare their reference information.</p>'+search();
    const selectors=pair.map((s,i)=>'<select aria-label="Medicine '+(i+1)+'" data-pair="'+i+'">'+ids.map(x=>
      '<option value="'+x+'" '+(x===s?'selected':'')+' '+(x===pair[1-i]?'disabled':'')+'>'+esc(name(x))+'</option>').join('')+'</select>').join('');
    const row=(label,fn)=>'<section class="ml-comparison"><h3>'+label+'</h3><div class="ml-cols">'+pair.map(s=>'<div>'+fn(s)+'</div>').join('')+'</div></section>';
    const safety=s=>{
      const items=[['boxed-warning','Boxed warning'],['contraindications','Contraindications'],['warnings','Warnings'],['interactions','Interactions'],['monitoring','Monitoring'],['references','Sources']];
      return '<div class="ml-links">'+(items.filter(([key])=>has(s,key)).map(([key,title])=>link(s,key,title)).join('')||link(s,'','Check monograph'))+'</div>';
    };
    return '<div class="ml-cols ml-pair">'+selectors+'</div><small>Match the indication and formulation. Verify each label.</small>'+
      row('Drug class',s=>esc(drug(s)?.c||'Class unavailable'))+
      row('Safety and monitoring',safety)+
      row('Adult dosing by indication',s=>'<p>'+cite(s,record(s).indications?.join(' · ')||'')+'</p>'+link(s,'dosing-adult',has(s,'dosing-adult')?'Dosing and conditions':'Check monograph'))+
      row('Kidney function and dialysis',renal)+
      row('Philippine products',s=>'<p>'+esc((drug(s)?.f||[]).join(' · '))+'</p><p>'+esc((drug(s)?.b||[]).slice(0,4).join(', '))+'</p>'+
        link(s,'products',record(s).products==null?'Verify registrations':record(s).products+' registrations'))+
      row('Online retail listings',prices);
  }
  let reviewRequest;
  async function loadReview(){
    if(!reviewRequest)reviewRequest=ddFetch('/drugs/medication-review.json').then(async r=>{
      if(!r.ok)throw Error();
      const review=await r.json();
      if(!review?.records||!Object.keys(review.records).length)throw Error();
      data.review=review;
    }).catch(error=>{reviewRequest=null;throw error;});
    return reviewRequest;
  }
  function render(){
    modal.querySelectorAll('nav [data-ml]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.ml===mode)));
    if(!data)return;
    if(mode!=='list'&&!data.review){
      body.innerHTML='<p role="status">Loading review data…</p>';
      loadReview().then(()=>{if(mode!=='list')render();},()=>{
        if(mode!=='list')body.innerHTML='<p role="alert">Review data unavailable. Your list is still available. Check individual monographs for guidance.</p>'+
          action(mode,'Retry')+action('list','Back to list');
      });
      return;
    }
    if(mode==='compare')body.innerHTML=comparison();
    else if(mode==='kidney')body.innerHTML=calculators+
      '<p>Check the measure specified for each medicine. No patient value is applied automatically.</p>'+
      (ids.length?ids.map(s=>'<section class="ml-entry"><h3>'+link(s)+'</h3>'+renal(s)+'</section>').join(''):search());
    else body.innerHTML=search()+
      '<div class="ml-bar"><strong>'+ids.length+(ids.length===1?' medicine':' medicines')+'</strong>'+(ids.length?action('clear','Clear list'):'')+'</div>'+
      (ids.length>1?overlaps():'')+
      ids.map(s=>'<div class="ml-row"><div>'+link(s)+'<small>'+esc(drug(s)?.c||'Check the monograph')+'</small>'+(isInsulin(s)?'<small><strong>'+esc(INS_NOTE)+'</strong></small>':'')+'</div>'+
        '<button type="button" data-remove="'+s+'" aria-label="Remove '+esc(name(s))+'">Remove</button></div>').join('')+
      (ids.length?'<div class="ml-tools">'+action('interactions','Check interactions','ml-primary')+action('schedule','Build schedule')+'</div>':'');
    body.insertAdjacentHTML('beforeend','<p class="ml-note" role="status">'+(persistent?
      'Names only · This tab · Clear between patients. Tool changes are imported manually.':
      'Storage unavailable. This list works on this page only.')+'</p>');
    modal.querySelector('[data-ml="print"]').disabled=!ids.length;
    if(mode==='kidney')body.querySelectorAll('.ml-entry').forEach((entry,i)=>{
      const s=ids[i],r=record(s);
      if((r.kidney && !r.pendingReview)||window.dosisLookup.scopes[s]?.source==='labels')DosisClearance.mount(entry.querySelector('p')||entry.querySelector('h3'),s,r.kidney?.basis);
    });
    body.scrollTop=0;
  }
  function load(){
    if(!loading)loading=Promise.all(['search-index','interactions'].map(async f=>{
      const r=await ddFetch('/drugs/'+f+'.json');if(!r.ok)throw Error();return r.json();
    })).then(([index,ix])=>{
      const catalogue=new Map(index.filter(d=>valid(d.s)).map(d=>[d.s,d]));
      const terms=[];
      catalogue.forEach(d=>{
        const s=d.mh&&catalogue.has(d.m)?d.m:d.s;
        [d.n,...(d.b||[])].forEach(x=>{if(x)terms.push([norm(x),s,x]);});
      });
      data={catalogue,terms,ix};
    }).catch(e=>{loading=null;throw e;});
    return loading;
  }
  async function open(next='list'){
    mode=next;
    if(!modal.open)modal.showModal();
    body.textContent='Loading medicine index…';
    try{await load();render();}catch(e){body.textContent='Medication review data unavailable. Reconnect and reopen the list.';}
  }
  function printList(){
    document.querySelector('.ml-print')?.remove();
    const frame=document.createElement('iframe');
    frame.title='Print medication review';frame.className='ml-print';
    document.body.appendChild(frame);
    const doc=frame.contentDocument;
    doc.title='Dosis medication review';
    doc.body.innerHTML='<style>body{font:11pt/1.45 system-ui;color:#102f3e;margin:6mm}section{break-inside:avoid;border-top:1px solid #789;padding:8px 0}h3,p{margin:4px 0}a{color:inherit;margin-right:10px}img{height:36px;vertical-align:middle}</style>'+
      '<img src="/brand/care-loop-v2/apps/dosis-180.png" alt="RCM"> Renal Care Matters · Dosis<h1>Medication review</h1>'+
      '<p>'+esc(new Date().toLocaleDateString('en-PH'))+' · '+ids.length+' medicines · Generic names only. Verify doses, frequencies and interactions separately.</p>'+
      (ids.length>1?overlaps():'')+ids.map(s=>'<section><h3>'+esc(name(s))+'</h3>'+esc(drug(s)?.c)+'<p>'+
        esc(kidneyPrint(s))+'</p>'+(isInsulin(s)?'<p>'+esc(INS_NOTE)+'</p>':'')+
        esc('https://renalcarematters.com'+path(s))+'</section>').join('');
    const win=frame.contentWindow;
    win.onafterprint=()=>frame.remove();
    doc.images[0].decode().catch(()=>{}).then(()=>win.print());
  }
  function importList(){
    const added=adapter.add(ids);
    status((ids.length?added+' added. Existing rows retained. ':'Your list is empty. ')+
      (adapter.kind==='schedule'?'Enter prescribed doses and frequencies.'+(ids.some(isInsulin)?' Insulin came over as the generic only: confirm the product and its concentration on its row.':''):'Verify the selected medicines and kidney setting.'));
  }
  function handle(id){
    if(id==='open')return open();
    if(id==='close')return modal.close();
    if(id==='add'||id==='pair'){
      if(ids.includes(current)&&id==='add')return open();
      write(ids.concat(current));
      if(id==='pair'){pair=[current];return open('compare');}
      if(persistent)status(isInsulin(current)?'Added to my list as '+(document.querySelector('.dd-mono h1')?.textContent.trim()||'the generic')+'. '+INS_NOTE:'Added to my list.');return;
    }
    if(id==='save'){write(ids.concat(adapter.get()));if(persistent)status('Medicine names merged into my list.');return;}
    if(id==='import'){importList();return;}
    if(!data)return;
    if(id==='print'){
      const selected=ids.join(',');
      const print=()=>{if(modal.open&&ids.length&&selected===ids.join(','))printList();};
      if(data.review)return print();
      return loadReview().then(print,print);
    }
    if(id==='clear'){
      if(!confirm('Clear this tab’s medication list? Open tool entries and favorites are kept.'))return;
      write([]);pair=[];
    }else if(id==='interactions'||id==='schedule'){
      if(adapter?.kind===id){importList();modal.close();launch.scrollIntoView({block:'center'});return;}
      if(!persistent){body.querySelector('.ml-note').textContent='Enable tab storage to send the list to another page.';return;}
      location.assign('/drugs/'+(id==='schedule'?'med-scheduler':'interactions')+'#medication-list');return;
    }else mode=id;
    render();
  }
  function click(e){
    const b=e.target.closest('button');if(!b)return;
    if(b.dataset.ml)return handle(b.dataset.ml);
    if(b.dataset.pick){write(ids.concat(b.dataset.pick));render();byId('ml-query')?.focus();}
    if(b.dataset.remove){write(ids.filter(s=>s!==b.dataset.remove));render();byId('ml-query')?.focus();}
  }
  modal.addEventListener('close',()=>body.querySelectorAll('.dc-clearance').forEach(box=>box.remove()));
  launch.addEventListener('click',click);modal.addEventListener('click',click);
  modal.addEventListener('input',e=>{if(e.target.id==='ml-query')suggestions(e.target.value);});
  modal.addEventListener('change',e=>{if(e.target.hasAttribute('data-pair')){pair[+e.target.dataset.pair]=e.target.value;render();}});
  window.addEventListener('pageshow',()=>{read();toolbar();if(modal.open)render();});
  return {open,connect(kind,get,add,auto){
    adapter={kind,get,add};toolbar();
    if(auto){
      importList();
      history.replaceState(history.state,'',location.pathname+location.search);
      requestAnimationFrame(()=>launch.scrollIntoView({block:'center'}));
    }
  }};
})();
