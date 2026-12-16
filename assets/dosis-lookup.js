/* Exact supported clinical phrases only. Never relax an unrecognised modifier. */
function dosisTopic(raw){
  const tags=window.dosisLookup.tags;
  const text=raw.toLowerCase().replace(/[^a-z0-9]+/g,' ').trim();
  const condition=text.replace(/^(?:antibiotics?|antibacterials?|abx|medicines?|meds?|drugs?|treatment|options?) (?:for |to treat )?/,'').replace(/ (?:antibiotics?|abx|medicines?|meds?|drugs?|treatment|options?)$/,'');
  const kidney=/\b(?:kidney|renal|ckd|dialysis|safe|safest)\b/.test(text);
  const anti=/\b(?:anti ?inflammator(?:y|ies)|nsaids?)\b/.test(text);
  const caution='No kidney safety ranking. NSAIDs can cause kidney injury. Review kidney function, route, dose and interactions before use.';
  if(anti && kidney && !/^(?:(?:kidney|renal) safe |safe )?(?:anti ?inflammator(?:y|ies)|nsaids?)(?: (?:in |for )?(?:(?:kidney|renal)(?: safe)?|ckd|dialysis))?$/.test(text))
    return {slugs:[],label:'Unmatched qualifiers',note:'The full request could not be matched. '+caution,warning:true};
  if(anti && kidney)return {slugs:tags.nsaid,label:'NSAID precautions',note:caution,warning:true};
  if(anti && /^(?:anti ?inflammator(?:y|ies)|nsaids?)$/.test(text))return {slugs:tags.nsaid,label:'NSAID class',note:caution};
  const infection='Label matches only. Check infection site, susceptibility, population and kidney dosing. Results are alphabetical.';
  for(const [key,pattern,label] of [
    ['gerd',/^(?:gerd|gord|gastro(?:e|oe)sophageal reflux disease|acid reflux)$/,'Gastroesophageal reflux disease'],
    ['osteoporosis',/^osteoporosis$/,'Osteoporosis'],
    ['phosphorus',/^(?:phosphate binders?|phosphorus control|phosphate control|hyperphosphat(?:e|ae)mia)$/,'Phosphorus control · CKD on dialysis'],
    ['hf',/^(?:heart failure|hf)$/,'Heart failure'],
    ['ckd',/^(?:chronic kidney disease|ckd)$/,'Chronic kidney disease'],
    ['nvaf',/^(?:nvaf|non ?valvular atrial fibrillation|atrial fibrillation|afib|af)$/,'Nonvalvular atrial fibrillation only'],
    ['gout',/^(?:gout|chronic gout)$/,'Gout · chronic management'],
    ['goutflare',/^(?:gout flares?|acute gout|gout attacks?|acute gouty arthritis)$/,'Gout flares · acute treatment'],
    ['nephrotic',/^nephrotic syndrome$/,'Nephrotic syndrome · selected label indications'],
    ['vte',/^(?:vte|venous thromboembolism|dvt|deep vein thrombosis|pulmonary embolism)$/,'Venous thromboembolism · treatment or prophylaxis by label'],
    ['lipids',/^(?:dyslipida?emia|hyperlipida?emia|high cholesterol|hypercholesterola?emia|high ldl)$/,'Dyslipidemia'],
    ['angina',/^(?:angina|angina pectoris|chronic stable angina|stable angina)$/,'Angina'],
    ['neuropathy',/^(?:diabetic (?:peripheral )?neuropath(?:y|ic pain)|painful diabetic neuropathy|dpn)$/,'Diabetic peripheral neuropathic pain'],
    ['uti',/^(?:utis?|urinary (?:tract )?infections?)$/,'Urinary tract infection'],
    ['uncomplicated',/^uncomplicated (?:utis?|urinary (?:tract )?infections?)$/,'Uncomplicated UTI'],
    ['complicated',/^(?:cuti|complicated (?:utis?|urinary (?:tract )?infections?))$/,'Complicated UTI'],
    ['cystitis',/^(?:cystitis|bladder infection)$/,'Cystitis'],
    ['pyelo',/^(?:pyelo(?:nephritis)?|kidney infection)$/,'Pyelonephritis'],
    ['pneumonia',/^pneumonia$/,'Pneumonia'],
    ['hypertension',/^(?:hypertension|high blood pressure|htn)$/,'Hypertension'],
    ['diabetes',/^(?:type (?:2|ii) diabetes|t2dm|dm2)$/,'Type 2 diabetes']
  ]){
    if(!pattern.test(condition))continue;
    const chronic=['gerd','osteoporosis','phosphorus','hypertension','diabetes','hf','ckd','nvaf','gout','goutflare','nephrotic','vte','lipids','angina','neuropathy'].includes(key);
    if(chronic && /\b(?:antibiotics?|antibacterials?|abx)\b/.test(text))return null;
    return {key,slugs:tags[key]||[],label,note:chronic?'Selected label indications. Check the product and population.':infection};
  }
  if(/\b(?:kidney|renal) safe\b|\bsafe (?:for|in) (?:ckd|kidney)/.test(text))
    return {slugs:[],label:'Kidney precautions',note:'Safety depends on the patient and regimen. Search a medicine name to review its kidney guidance.',warning:true};
  return null;
}

// Parse only complete supported phrases. Keep unmatched qualifiers in the query.
// Keep CKD inside an indication. Only a final, explicit setting can narrow it.
function dosisRenalTopic(text){
  const suffix=text.match(/ (?:on |in |with )?(hd|ha?emodialysis|pd|peritoneal dialysis|dialysis|crrt|pirrt|ckd(?: stage)? g?[1-5][ab]?)$/);
  const base=suffix?text.slice(0,suffix.index):text;
  const query=base.replace(/^(?:medicines?|drugs?|meds?|treatment) for /,'');
  const setting=suffix?.[1]||'';
  const mode=/^(?:hd|ha?emodialysis)$/.test(setting)?'hd':/^(?:pd|peritoneal dialysis)$/.test(setting)?'pd':setting;
  const groups=[
    ['ckdanemia',/^(?:ckd ana?emia|renal ana?emia|ana?emia (?:of|in|due to) (?:ckd|chronic kidney disease))$/,'Anemia due to CKD'],
    ['ironckd',/^(?:iron[ -]deficiency ana?emia|ida) (?:in |with )?(?:ckd|chronic kidney disease)$/,'Iron deficiency anemia in CKD'],
    ['shpt',/^(?:shpt|secondary (?:hyperparathyroidism|hpt))(?: (?:in |with )?(?:ckd|chronic kidney disease))?$/,'Secondary hyperparathyroidism in CKD'],
    ['nephropathy',/^(?:diabetic nephropathy|diabetic kidney disease|dkd)$/,'Diabetic nephropathy · selected diabetes indications'],
    ['renaledema',/^(?:renal o?edema|o?edema (?:in|due to|associated with) renal disease)$/,'Edema associated with renal disease']
  ];
  const hit=groups.find(([,pattern])=>pattern.test(query));
  if(!hit)return null;
  const [key,,label]=hit;
  let matches=window.dosisLookup.tags[key]||[];
  let note='Selected label matches. Check the exact product, population and restrictions.';
  if(key==='shpt'&&!setting)note='These labels cover different populations. Check CKD stage and dialysis status for each product.';
  const dialysis=['hd','pd','dialysis'].includes(mode);
  const compatible=key==='shpt' && /^ckd(?: stage)? g?(?:3[ab]?|4)$/.test(mode);
  if(setting){
    // Labels limited to CKD not on dialysis.
    const predialysis=['calcifediol','calcitriol'];
    if(compatible)matches=matches.filter(s=>predialysis.includes(s));
    else if(dialysis && key==='shpt')matches=matches.filter(s=>!predialysis.includes(s));
    else if(!dialysis || !['ckdanemia','ironckd'].includes(key)){
      note='This combination of indication and kidney setting has no verified search mapping. Check the individual label.';
      matches=[];
    }
    if(matches.length&&dialysis)note='Check the individual label. Dialysis status does not establish suitability for a specific modality.';
  }
  return {key,label,base,parts:setting?[setting]:[],chips:setting?[label,setting.toUpperCase()]:[label],
    modalities:['hd','pd'].includes(mode)?[mode]:[],slugs:new Set(matches),renal:!!setting,
    supportedSettings:['shpt','ckdanemia','ironckd'].includes(key)?['HD','PD']:[],note,warning:!matches.length};
}

function dosisIntent(raw,data){
  const text=raw.toLowerCase().replace(/[?]+$/,'').replace(/\s+/g,' ').trim();
  const exact=(d,q)=>[d.n].concat(d.y||[],d.b||[],d.u||[]).some(x=>String(x).toLowerCase()===q);
  if(!text)return null;
  const specific=dosisRenalTopic(text);
  if(specific&&!data.some(d=>exact(d,text)))return specific;
  // A CKD indication is different from a kidney context attached to another term.
  if(/^(?:(?:medicines?|drugs?|meds?|treatment) for )?(?:ckd|chronic kidney disease)$/.test(text))return null;
  const parts=[];
  let base=text.replace(/\b(?:chronic kidney disease|ckd(?: (?:stage )?g?[1-5][ab]?)?|esrd|eskd|aki|hd|pd|crrt|pirrt|ha?emodialysis|peritoneal dialysis|continuous renal replacement therapy|dialysis|egfr ?\d{1,3}(?:\.\d+)?|\d{1,3}(?:\.\d+)? ?kg|nephrotoxic)\b/g,m=>{
    parts.push(m);return ' ';
  }).replace(/\s+/g,' ').trim();
  const risk=parts.includes('nephrotoxic');
  function unsupported(note){
    return {label:'Check search terms',chips:['Check search terms'],parts:[],modalities:[],
      note,warning:true,slugs:new Set()};
  }
  const modes=parts.filter(x=>/^(?:hd|pd|crrt|pirrt|ha?emodialysis|peritoneal dialysis|continuous renal replacement therapy|dialysis)$/.test(x));
  if(modes.length>1)
    return unsupported('Search one dialysis setting at a time.');
  if(parts.some(x=>/^ckd.*[1245][ab]$/.test(x))||parts.filter(x=>x.startsWith('ckd')).length>1)
    return unsupported('Check the CKD stage and enter one stage at a time.');
  if(parts.some(x=>x.endsWith('kg')&&parseFloat(x)<=0))
    return unsupported('Enter a positive weight. Search does not calculate a dose.');
  if(parts.length && /\b(?:safe|safest)\b/.test(text) && !/\b(?:anti ?inflammator(?:y|ies)|nsaids?)\b/.test(text.replace(/-/g,' ')))
    return unsupported('Search cannot establish kidney safety. Look up the medicine and review its individual precautions.');
  const renal=parts.some(x=>!x.endsWith('kg'));
  if(renal)base=base.replace(/^(?:what can i give for |safe |safest |for |in |on )/,'').replace(/ (?:for|in|on|with)$/,'');
  const groups=[
    [/^(?:sglt[ -]?2(?:i| inhibitors?)?|gliflozins?)$/,'SGLT2 inhibitors',/\b(?:sglt[ -]?2|sodium[ -]glucose (?:co[ -]?)?transporter[ -]?2)\b/i],
    [/^(?:acei|ace inhibitors?)$/,'ACE inhibitors',/\b(?:ace inhibitors?|angiotensin[ -]converting[ -]enzyme (?:\(ace\) )?inhibitors?)\b/i],
    [/^(?:arbs?|angiotensin (?:ii |2 )?receptor blockers?)$/,'Angiotensin receptor blockers',/\b(?:arbs?|angiotensin[ -](?:ii|2)[ -]receptor[ -](?:blockers?|antagonists?))\b/i],
    [/^dpp[ -]?4(?:i| inhibitors?)?$/,'DPP-4 inhibitors',/\b(?:dpp[ -]?4|dipeptidyl peptidase[ -]?4)\b/i],
    [/^(?:analgesics?|pain ?killers?|pain(?: relief| medications?| meds?)?|gamot sa sakit)$/,'Analgesics',/\b(?:analgesics?|nsaids?|non[- ]?steroidal anti[- ]?inflammatory)\b/i],
    [/^(?:antibiotics?|antibacterials?|abx)$/,'Antibiotics',/\b(?:anti[- ]?bacterials?)\b/i],
    [/^(?:antipyretics?|pampababa ng lagnat)$/,'Antipyretics',/\bantipyretics?\b/i],
    [/^(?:diabetes|antidiabetics?)$/,'Diabetes drugs',/\b(?:anti[- ]?diabetic|hypoglyc[ae]+mic|insulins?)\b/i]
  ];
  const group=groups.find(g=>g[0].test(base));
  if(!group&&!parts.length)return null;
  if(data.some(d=>exact(d,text)))return null;
  const topic=!group&&dosisTopic(base);
  if(topic?.key==='phosphorus' && parts.some(x=>!['hd','pd','dialysis','hemodialysis','haemodialysis','peritoneal dialysis'].includes(x)))
    return unsupported('The indexed phosphorus indication requires dialysis. This setting has no verified search mapping.');
  let label,rows,note='';
  if(group){
    label=group[1];
    rows=data.filter(d=>(d.cl?.length?d.cl:[d.c]).some(c=>group[2].test(c)));
    note='Indexed class matches. Verify all ingredients.';
    if(label==='Analgesics' && rows.some(d=>window.dosisLookup.tags.nsaid?.includes(d.s)))
      note='Includes NSAIDs, which can cause kidney injury. Check the individual product and kidney guidance.';
  }else if(topic&&topic.slugs.length){
    label=topic.label;note=topic.note;
    rows=data.filter(d=>topic.slugs.includes(d.s));
  }else{
    if(!base)return null;
    rows=data.filter(d=>exact(d,base));
    if(!rows.length)return null;
    label=base;
  }
  if(risk)rows=rows.filter(d=>d.nx);
  const names={pirrt:'PIRRT',hd:'Hemodialysis',pd:'Peritoneal dialysis',nephrotoxic:'Kidney injury risk'};
  const chips=[label,...parts.map(x=>names[x]||x.toUpperCase().replace('EGFR','eGFR').replace('KG','kg'))];
  if(parts.length)note+=' No safety ranking or dose calculation.';
  if(parts.some(x=>/^egfr|kg$|^ckd/.test(x)))note+=' Weight, eGFR and CKD stage do not filter these results.';
  if(renal&&group)note+=' Kidney dosing indicates available guidance only.';
  const settings={hd:'hd',hemodialysis:'hd',haemodialysis:'hd',pd:'pd','peritoneal dialysis':'pd',crrt:'crrt','continuous renal replacement therapy':'crrt',pirrt:'pirrt'};
  const modalities=[...new Set(parts.map(x=>settings[x]).filter(Boolean))];
  return {key:topic?.key,modalities,label,slugs:new Set(rows.map(d=>d.s)),note:note.trim()||'Matches by drug class.',chips,base,renal,parts,group};
}

// Only surface statuses already present in the medication review data.
function dosisSettingText(record,setting){
  const title=setting.toUpperCase()+' · ';
  if(record?.pendingReview)return title+'Review pending';
  const k=record?.kidney;
  if(!k)return title+'No reviewed guidance';
  const level=k.levels?.[setting];
  const labels={avoid:'Avoid',adjust:'Adjust / caution',none:'No change',nodata:'NO DATA'};
  const status=k.noData?.includes(setting)?'NO DATA':Object.hasOwn(labels,level)?labels[level]:'Status unverified';
  return title+status+(record.scopeNote?' · '+record.scopeNote:'');
}

// Offer complete queries only. Never drop trailing qualifiers or auto-select.
function dosisSuggestions(raw,topic){
  const q=raw.trim().toLowerCase().replace(/\s+/g,' ');
  if(q.length<3 || topic?.warning || topic?.parts?.length)return [];
  if(/^(antibiotics?|abx)( for)?$/.test(q))
    return ['Antibiotics for UTI','Antibiotics for pneumonia','Antibiotics for pyelonephritis'];
  if(topic?.key==='uti' && !topic.parts?.length)
    return ['Uncomplicated UTI','Complicated UTI'];
  if(q==='ckd')return ['CKD anemia','Iron deficiency anemia in CKD'];
  if(topic)return [];
  const choices=['Anemia of CKD','Iron deficiency anemia in CKD','Secondary hyperparathyroidism',
    'Diabetic nephropathy','Renal edema','Renal anemia','CKD anemia','Antibiotics for UTI','Antibiotics for pneumonia','Antibiotics for pyelonephritis',
    'Urinary tract infection','Uncomplicated UTI','Complicated UTI','Cystitis','Bladder infection',
    'Heart failure','High blood pressure','Hypertension','Atrial fibrillation','Type 2 diabetes',
    'Chronic kidney disease','Gout','Gout flares','Osteoporosis','Nephrotic syndrome','Venous thromboembolism','Dyslipidemia','Angina','Diabetic neuropathy','Acid reflux','Gastroesophageal reflux disease',
    'GERD','Phosphate binders','Phosphorus control','Hyperphosphatemia',
    'ACE inhibitors','Angiotensin receptor blockers','SGLT2 inhibitors','DPP-4 inhibitors'];
  return choices.filter(x=>x.toLowerCase().startsWith(q)&&x.toLowerCase()!==q).slice(0,3);
}
