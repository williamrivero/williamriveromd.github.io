/* Local WHO and PhilHealth ICD-10 references. Source code titles are unchanged.
 * Data and rubric provenance: tools/calculators/build_icd10.py. */
(function () {
  'use strict';
  if (window.__icd10SearchWidgetLoaded) return;
  window.__icd10SearchWidgetLoaded = true;
  const FILES = {"icd10-who":"/assets/icd10-who.3140800b02.json","icd10-philhealth":"/assets/icd10-philhealth.5d61698c96.json","icd10-who-notes":"/assets/icd10-who-notes.2676c09eeb.json","icd10-chapters":"/assets/icd10-chapters.286eb84f11.json","icd10-provenance":"/assets/icd10-provenance.8af4477475.json"};
  const PH_SOURCE = 'https://www.philhealth.gov.ph/partners/providers/pdf/AnnexC-ClinicalCodeAnnexes.xlsx';
  const WHO_SOURCE = 'https://icd.who.int/browse10/2019/en';
  const CACHE = new Map();
  function load(url) {
    if (!CACHE.has(url)) CACHE.set(url, fetch(url).then(r => {
      if (!r.ok) throw new Error('HTTP ' + r.status);
      return r.json();
    }).catch(e => { CACHE.delete(url); throw e; }));
    return CACHE.get(url);
  }
  const SPELLING_NORM = {
    'anemia':'anaemia','anemic':'anaemic',
    'hyperkalemia':'hyperkalaemia','hypokalemia':'hypokalaemia',
    'hypernatremia':'hypernatraemia','hyponatremia':'hyponatraemia',
    'hypercalcemia':'hypercalcaemia','hypocalcemia':'hypocalcaemia',
    'hyperphosphatemia':'hyperphosphataemia','hypophosphatemia':'hypophosphataemia',
    'hypomagnesemia':'hypomagnesaemia','hypermagnesemia':'hypermagnesaemia',
    'acidemia':'acidaemia','alkalemia':'alkalaemia',
    'uremia':'uraemia','uremic':'uraemic',
    'azotemia':'azotaemia','bacteremia':'bacteraemia',
    'leukemia':'leukaemia','septicemia':'septicaemia',
    'ischemia':'ischaemia','ischemic':'ischaemic',
    'edema':'oedema','edematous':'oedematous',
    'esophagus':'oesophagus','esophageal':'oesophageal',
    'orthopnea':'orthopnoea','dyspnea':'dyspnoea','apnea':'apnoea',
    'diarrhea':'diarrhoea','gonorrhea':'gonorrhoea',
    'menorrhea':'menorrhoea','amenorrhea':'amenorrhoea','dysmenorrhea':'dysmenorrhoea',
    'hemoglobin':'haemoglobin',
    'hemorrhage':'haemorrhage','hemorrhagic':'haemorrhagic','hemorrhoid':'haemorrhoid',
    'hematuria':'haematuria','hematemesis':'haematemesis',
    'hematology':'haematology','hematoma':'haematoma','hematopoietic':'haematopoietic',
    'anesthesia':'anaesthesia','anesthetic':'anaesthetic',
    'pediatric':'paediatric','pediatrics':'paediatrics',
    'fetal':'foetal','fetus':'foetus',
    'celiac':'coeliac','tumor':'tumour','cesarean':'caesarean',
    'gynecology':'gynaecology','gynecologic':'gynaecologic',
  };

  // Abbreviations expanded to WHO-aligned terminology
  // (CKD → "chronic renal failure" because WHO ICD-10 N18 uses "renal failure";
  //  HD → "renal dialysis" because WHO uses "renal dialysis" / "extracorporeal dialysis",
  //  not "hemodialysis" in code titles.)
  const ABBREVIATIONS = {
    'ckd':'chronic kidney disease','esrd':'end stage kidney disease','eskd':'end-stage renal disease',
    'aki':'acute renal failure','arf':'acute renal failure','crf':'chronic renal failure',
    'hd':'dialysis','pd':'peritoneal dialysis','rrt':'renal dialysis',
    'hemodialysis':'renal dialysis','haemodialysis':'renal dialysis',
    'dm':'diabetes mellitus','t1d':'type 1 diabetes','t2d':'type 2 diabetes',
    't1dm':'type 1 diabetes mellitus','t2dm':'type 2 diabetes mellitus',
    'iddm':'insulin-dependent diabetes','niddm':'non-insulin-dependent diabetes',
    'gdm':'gestational diabetes',
    'htn':'hypertension',
    'mi':'myocardial infarction','stemi':'st elevation myocardial infarction',
    'nstemi':'non-st elevation myocardial infarction',
    'hf':'heart failure','chf':'congestive heart failure',
    'cad':'ischaemic heart','ihd':'ischaemic heart',
    'copd':'chronic obstructive pulmonary',
    'cap':'pneumonia','hap':'pneumonia','vap':'pneumonia',
    'uti':'urinary tract infection',
    'gn':'glomerulonephritis','sle':'systemic lupus erythematosus',
    'dkd':'diabetic kidney',
    'cva':'cerebrovascular','tia':'transient cerebral ischaemic',
    'af':'atrial fibrillation','afib':'atrial fibrillation',
    'pe':'pulmonary embolism','dvt':'phlebitis and thrombophlebitis',
    'gerd':'gastro-oesophageal reflux','aaa':'aortic aneurysm',
    'avf':'arteriovenous fistula','tb':'tuberculosis',
    'hiv':'human immunodeficiency virus','aids':'acquired immunodeficiency',
    'mds':'myelodysplastic',
  };

  const STOP = new Set(['the','a','an','in','on','with','and','or','of','to','for','at','by','is','was','as','that','this','it','from','due']);
  const esc = x => String(x == null ? '' : x).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const norm = text => text.toLowerCase().replace(/\bckd\s*(?:stage\s*)?([1-5])\b/g,'chronic kidney disease stage $1')
    .replace(/[a-z]+/g, w => ABBREVIATIONS[w] || SPELLING_NORM[w] || w)
    .replace(/\brenal\b/g,'kidney').replace(/[^a-z0-9]+/g,' ').replace(/\s+/g,' ').trim();
  const words = text => norm(text).split(' ').filter(t => t && !STOP.has(t));
  const codeForm = text => /^[a-z]\s*\d{2}(?:[.\s]?\d{1,3})?$/i.test(text.trim()) ? text.replace(/[^a-z0-9]/gi,'').toUpperCase() : '';
  function prepare(rows, chapters) {
    return rows.map(r => ({...r, _ch:(chapters.find(c => c.id === r.ch) || {}).n || '',
      _code:r.c.replace('.',''), _title:norm(r.t), _search:norm([r.t,...(r.syn || [])].join(' '))}));
  }
  function matches(rows, query, ranked, limit) {
    const code = codeForm(query), tokens = words(query), phrase = norm(query);
    if (!query.trim()) return ranked ? [] : rows;
    const hits = [];
    for (const r of rows) {
      let score = 0;
      if (code) {
        if (r._code === code) score = 200;
        else if (r._code.startsWith(code)) score = 150;
      } else if (tokens.length) {
        const count = tokens.filter(t => r._search.split(' ').some(w => w === t || (t.length > 2 && w.startsWith(t)))).length;
        if (count === tokens.length) score = 90 + (r._title === phrase ? 40 : r._title.includes(phrase) ? 25 : 0);
        else if (ranked && count) score = count / tokens.length * 40;
      }
      if (score) hits.push({r,score});
    }
    hits.sort((a,b) => b.score-a.score || a.r.c.localeCompare(b.r.c));
    return (ranked ? hits.slice(0,limit) : hits).map(x => x.r);
  }
  function mount(host) {
    const pageSize = Math.max(1,Math.min(100,parseInt(host.dataset.pageSize,10) || 25));
    const top = Math.max(1,Math.min(25,parseInt(host.dataset.batchTop,10) || 8));
    let reference = 'philhealth', chapters = [], rows = [], page = 0, mode = 'single', ready = false, version = 0;
    host.innerHTML = `<div class="icd10-widget">
      <div class="icd10-header"><div class="icd10-header-text"><div class="icd10-header-eyebrow">ICD-10 reference</div><div class="icd10-header-title">Philippine and WHO diagnosis codes</div></div></div>
      <div class="icd10-filters"><label>Reference <select class="icd10-reference"><option value="philhealth">PhilHealth PHL-DRG · 14,376 codes</option><option value="who">WHO ICD-10 2019 · 12,301 entries</option></select></label><label>Chapter <select class="icd10-chapter-filter"><option value="all">All 22 chapters</option></select></label></div>
      <p class="icd10-edition"></p>
      <div class="icd10-mode-tabs" role="tablist" aria-label="Search mode"><button type="button" class="icd10-tab icd10-tab-active" data-mode="single" role="tab" aria-selected="true">Single search</button><button type="button" class="icd10-tab" data-mode="batch" role="tab" aria-selected="false">Batch mode</button></div>
      <div class="icd10-pane" data-pane="single"><div class="icd10-bar"><input type="search" class="icd10-input" placeholder="Code or diagnosis: N18.5, N185, CKD stage 3, COVID-19…" aria-label="Search ICD-10 codes" autocomplete="off" spellcheck="false"><button type="button" class="icd10-btn icd10-btn-ghost" data-act="clear-single">Clear</button><span class="icd10-count" aria-live="polite"></span></div><div class="icd10-hint">Search code prefixes with or without the decimal. Common abbreviations and American spellings are supported. Category headings and reserved WHO entries are labeled.</div><div class="icd10-results"></div><div class="icd10-pager"></div></div>
      <div class="icd10-pane" data-pane="batch" hidden><label class="icd10-batch-label">Diagnoses, one per line or separated by semicolons (up to 30)<textarea class="icd10-batch-input" rows="5" placeholder="CKD stage 3&#10;COVID-19&#10;Hyperkalemia"></textarea></label><div class="icd10-batch-actions"><button type="button" class="icd10-btn icd10-btn-primary" data-act="match">Match ICD-10 codes</button><button type="button" class="icd10-btn icd10-btn-ghost" data-act="clear">Clear</button></div><div class="icd10-batch-status" aria-live="polite"></div><div class="icd10-batch-results"></div></div>
      <p class="icd10-status" role="status">Tap the search box to load the selected reference. Searches stay on your device.</p><p class="icd10-footnote">Choose the reference before coding: national and WHO editions can differ. Candidates are search results, not automatically assigned diagnoses. <a href="${PH_SOURCE}" target="_blank" rel="noopener">PhilHealth Annex C</a> · <a href="${WHO_SOURCE}" target="_blank" rel="noopener">WHO browser</a></p></div>`;
    const $ = s => host.querySelector(s), input = $('.icd10-input'), chapterSelect = $('.icd10-chapter-filter'), refSelect = $('.icd10-reference');
    const edition = $('.icd10-edition'), status = $('.icd10-status');
    function editionText() {
      edition.textContent = reference === 'philhealth' ? 'PhilHealth PHL-DRG Manual, Annex C A1 (workbook updated May 19, 2026). All 14,418 rows retained under 14,376 unique codes. Principal-diagnosis status is specific to this grouper reference.' : 'WHO ICD-10 2019, COVID-expanded release. 12,301 entries across 22 chapters, including category headings and reserved entries. Supplementary modifier instructions are available in the code notes.';
    }
    editionText();
    function scoped() { return chapterSelect.value && chapterSelect.value!=='all' ? rows.filter(r => r.ch === chapterSelect.value) : rows; }
    function badges(r) {
      if (reference === 'who' && r.subdivision) return '<span class="icd10-badge">WHO supplementary subdivision — check source instructions</span>';
      if (reference === 'who') return r.kind !== 'code' ? `<span class="icd10-badge">${r.kind === 'reserved' ? 'Reserved — do not assign' : 'Category — see subdivisions'}</span>` : '';
      const principal = [...new Set(r.rules.map(v => v.principal))];
      return `<span class="icd10-badge">${principal.length === 1 ? (principal[0] === 'Yes' ? 'Principal diagnosis: accepted' : 'Not accepted as principal diagnosis') : 'Principal status varies — see source rows'}</span>`;
    }
    function searchContext(r,query) {
      const terms=r.whoSearchContext || (reference==='who' ? r.syn : []) || [];
      if(!query.trim())return '';
      const tokens=words(query), code=codeForm(query);
      const matched=terms.filter(t=>code || tokens.every(w=>norm(t).split(' ').some(x=>x===w || (w.length>2&&x.startsWith(w))))).slice(0,2);
      return matched.map(t=>`<p class="icd10-match-context"><strong>WHO 2019 inclusion:</strong> ${esc(t)}</p>`).join('');
    }
    function table(list,query='') {
      if (!list.length) return '<div class="icd10-empty">No matching codes in this reference and chapter. Check the diagnosis wording or switch references.</div>';
      return `<div class="icd10-table-wrap"><table class="icd10-table"><thead><tr><th>Code</th><th>Title and source</th><th>Chapter</th></tr></thead><tbody>${list.map(r => `<tr><td class="icd10-code">${esc(r.c)}${r.usage === 'aster' ? '*' : r.usage === 'dagger' ? '†' : ''}</td><td class="icd10-title">${esc(r.t)}${badges(r)}${searchContext(r,query)}<details class="icd10-code-details" data-code="${esc(r.c)}" data-reference="${reference}"><summary>Code notes and source</summary><div class="icd10-code-notes"></div></details></td><td class="icd10-chapter">${esc(r._ch)}</td></tr>`).join('')}</tbody></table></div>`;
    }
    function single() {
      if (!ready) return;
      const list = matches(scoped(),input.value,false), max = Math.max(1,Math.ceil(list.length/pageSize));page=Math.max(0,Math.min(page,max-1));
      $('.icd10-count').textContent = list.length.toLocaleString()+(list.length===1?' match':' matches');$('.icd10-results').innerHTML = table(list.slice(page*pageSize,(page+1)*pageSize),input.value);
      $('.icd10-pager').innerHTML = max>1 ? `<button type="button" class="icd10-page-btn" data-step="-1" ${page===0?'disabled':''}>‹ Prev</button><span class="icd10-page-info">Page ${page+1} of ${max}</span><button type="button" class="icd10-page-btn" data-step="1" ${page+1===max?'disabled':''}>Next ›</button>` : '';
    }
    function batch() {
      if (!ready) return;
      const all=$('.icd10-batch-input').value.split(/[\n;]+/).map(x=>x.trim()).filter(Boolean), lines=all.slice(0,30);
      $('.icd10-batch-status').textContent = !all.length ? 'Enter at least one diagnosis.' : (all.length>30?'Only the first 30 diagnoses are shown. ':'')+`Top ${top} candidates per diagnosis. Confirm each candidate against its source notes.`;
      $('.icd10-batch-results').innerHTML = lines.map((q,i)=>`<div class="icd10-batch-group"><div class="icd10-batch-q"><span class="icd10-batch-q-num">#${i+1}</span><span class="icd10-batch-q-text">${esc(q)}</span></div>${table(matches(scoped(),q,true,top),q)}</div>`).join('');
    }
    async function ensure() {
      const mine=version, selected=reference;
      if (ready) return true;
      status.hidden=false;status.textContent='Loading '+(selected==='who'?'WHO':'PhilHealth')+' reference…';
      try {
        // Cached older host pages still load the editable, unversioned script.
        // Resolve its data map lazily; fingerprinted builds already embed it.
        if(!FILES['icd10-chapters'])Object.assign(FILES,await load('/assets/icd10-manifest.json'));
        const [data,chs]=await Promise.all([load(FILES[selected==='who'?'icd10-who':'icd10-philhealth']),load(FILES['icd10-chapters'])]);
        if (mine!==version) return false;
        chapters=chs;rows=prepare(data,chapters);ready=true;
        const saved=chapterSelect.value;chapterSelect.innerHTML='<option value="all">All 22 chapters</option>'+chapters.map(c=>`<option value="${c.id}">${esc(c.n)}</option>`).join('');chapterSelect.value=saved;
        status.hidden=true;single();return true;
      } catch(e) {
        if(mine!==version)return false;
        status.hidden=false;status.textContent='Reference could not load. Tap the search box or Match to retry.';return false;
      }
    }
    refSelect.addEventListener('change',async()=>{
      reference=refSelect.value;version++;ready=false;rows=[];page=0;editionText();
      $('.icd10-results').innerHTML='';$('.icd10-pager').innerHTML='';$('.icd10-count').textContent='';$('.icd10-batch-results').innerHTML='';$('.icd10-batch-status').textContent='';
      if(await ensure()) { single();if(mode==='batch')batch(); }
    });
    chapterSelect.addEventListener('change',()=>{page=0;single();if(mode==='batch')batch();});
    let timer;
    input.addEventListener('input',()=>{clearTimeout(timer);timer=setTimeout(async()=>{if(await ensure()){page=0;single();}},120);});
    input.addEventListener('focus',ensure);input.addEventListener('click',ensure);
    $('.icd10-batch-input').addEventListener('focus',ensure);
    $('[data-act="clear-single"]').addEventListener('click',()=>{input.value='';page=0;single();input.focus();});
    $('.icd10-pager').addEventListener('click',e=>{const b=e.target.closest('[data-step]');if(b){page+=Number(b.dataset.step);single();}});
    $('[data-act="match"]').addEventListener('click',async()=>{if(await ensure())batch();});
    $('[data-act="clear"]').addEventListener('click',()=>{$('.icd10-batch-input').value='';$('.icd10-batch-results').innerHTML='';$('.icd10-batch-status').textContent='';});
    // The shared Sample data control restores this widget's prior view as well
    // as its fields. Invalidate outstanding loads before restoring that view.
    const sampleRoot=host.closest('.calc-wrap, .calc-card');
    if(sampleRoot)sampleRoot.rcmSample={
      capture(){return {reference,mode,ready,rows,chapters,chapterOptions:chapterSelect.innerHTML,chapter:chapterSelect.value,input:input.value,batch:$('.icd10-batch-input').value,page,status:status.textContent,statusHidden:status.hidden,single:$('.icd10-results').innerHTML,pager:$('.icd10-pager').innerHTML,count:$('.icd10-count').textContent,batchStatus:$('.icd10-batch-status').textContent,batchResults:$('.icd10-batch-results').innerHTML};},
      restore(s){if(!s)return;clearTimeout(timer);version++;reference=s.reference;mode=s.mode;ready=s.ready;rows=s.rows;chapters=s.chapters;page=s.page;refSelect.value=reference;chapterSelect.innerHTML=s.chapterOptions;chapterSelect.value=s.chapter;input.value=s.input;$('.icd10-batch-input').value=s.batch;status.textContent=s.status;status.hidden=s.statusHidden;$('.icd10-results').innerHTML=s.single;$('.icd10-pager').innerHTML=s.pager;$('.icd10-count').textContent=s.count;$('.icd10-batch-status').textContent=s.batchStatus;$('.icd10-batch-results').innerHTML=s.batchResults;editionText();host.querySelectorAll('[data-mode]').forEach(t=>{t.classList.toggle('icd10-tab-active',t.dataset.mode===mode);t.setAttribute('aria-selected',String(t.dataset.mode===mode));});host.querySelectorAll('[data-pane]').forEach(p=>p.hidden=p.dataset.pane!==mode);}
    };
    host.querySelectorAll('[data-mode]').forEach(b=>b.addEventListener('click',async()=>{
      mode=b.dataset.mode;host.querySelectorAll('[data-mode]').forEach(t=>{t.classList.toggle('icd10-tab-active',t===b);t.setAttribute('aria-selected',String(t===b));});
      host.querySelectorAll('[data-pane]').forEach(p=>p.hidden=p.dataset.pane!==mode);if(await ensure())single();
    }));
    // Capture toggle events for dynamically rendered native details elements.
    host.addEventListener('toggle',async e=>{
      const det=e.target;if(!det.matches('.icd10-code-details')||!det.open||det.dataset.loaded)return;
      const target=det.querySelector('.icd10-code-notes'), key=det.dataset.reference, code=det.dataset.code;
      if(key==='philhealth') {
        const r=rows.find(r=>r.c===code);if(!r)return;
        target.innerHTML=`<p><a href="${PH_SOURCE}" target="_blank" rel="noopener">PhilHealth Annex C, sheet A1</a>. These are the original source rows, including alternate MDC assignments; this lookup does not run the grouper.</p>`+r.rules.map(v=>`<p><strong>Row ${v.row}.</strong> Principal diagnosis: ${esc(v.principal)}. Sex: ${esc(v.sex)}. Age: ${esc(v.minAgeYears)}–${esc(v.maxAgeYears)} years; minimum age in days: ${esc(v.minAgeDays)}. MDC ${esc(v.mdc)}: ${esc(v.mdcName)}.</p>`).join('');
        if(r.whoSearchContext)target.innerHTML+=`<p><strong>Additional search context, WHO ICD-10 2019:</strong> the following inclusion terms (including inherited WHO context) are indexed because the code and preferred title match. They are not a replacement for Philippine coding instructions. <a href="${WHO_SOURCE}#/${encodeURIComponent(code)}" target="_blank" rel="noopener">WHO source</a></p><ul>${r.whoSearchContext.map(t=>`<li>${esc(t)}</li>`).join('')}</ul>`;
        det.dataset.loaded='1';return;
      }
      target.textContent='Loading WHO code notes…';
      try {
        const notes=await load(FILES['icd10-who-notes']), r=rows.find(r=>r.c===code);if(!r)return;
        const labels={'inclusion':'Includes','exclusion':'Excludes','coding-hint':'Coding instruction','note':'Note','definition':'Definition','text':'Source text'};
        let html=`<p><a href="${WHO_SOURCE}#/${encodeURIComponent(r.origin || code)}" target="_blank" rel="noopener">Open WHO entry</a>. WHO ICD-10 2019, COVID-expanded release. Verify inherited instructions before assigning a code.</p>`;
        for(const n of [code,...(r.ancestors||[])]) {
          const x=notes[n];if(!x)continue;
          html+=`<section><strong>${esc(n)} — ${esc(x.title)}${n===code?'':' (inherited context)'}</strong>`;
          for(const [kind,texts] of Object.entries(x.rubrics))html+=`<p><b>${esc(labels[kind]||kind)}</b></p><ul>${texts.map(t=>`<li>${esc(t)}</li>`).join('')}</ul>`;
          for(const m of x.modifiers.filter(m=>!(r.excludedModifiers||[]).includes(m.id)))html+=`<p><b>WHO modifier definitions</b></p>${m.notes.map(t=>`<p>${esc(t)}</p>`).join('')}<ul>${m.options.map(o=>`<li>${esc(o.suffix)}: ${esc(o.title)}</li>`).join('')}</ul>`;
          if((r.excludedModifiers||[]).length)html+='<p>Source modifier exclusions for this entry: '+esc(r.excludedModifiers.join(', '))+'.</p>';
          html+='</section>';
        }
        target.innerHTML=html;det.dataset.loaded='1';
      }catch(err){target.textContent='WHO notes could not load. Close and reopen to retry, or use the WHO source link.';}
    },true);
  }
  function init(){document.querySelectorAll('.icd10-search-mount').forEach(h=>{if(!h.dataset._icd10Mounted){h.dataset._icd10Mounted='1';mount(h);}});}
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();
