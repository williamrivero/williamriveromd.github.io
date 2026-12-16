/* Exact supported clinical phrases only. Never relax an unrecognised modifier. */
function dosisTopic(raw){
  const tags=window.dosisLookup.tags;
  const text=raw.toLowerCase().replace(/[^a-z0-9]+/g,' ').trim();
  const condition=text.replace(/^(?:antibiotics?|antibacterials?|abx|medicines?|meds?|drugs?|treatment|options?) (?:for |to treat )?/,'').replace(/ (?:antibiotics?|abx|medicines?|meds?|drugs?|treatment|options?)$/,'');
  const kidney=/\b(?:kidney|renal|ckd|dialysis|safe|safest)\b/.test(text);
  const anti=/\b(?:anti ?inflammator(?:y|ies)|nsaids?)\b/.test(text);
  const caution='No kidney safety ranking. NSAIDs can cause kidney injury. Review kidney function, route, dose and interactions before use.';
  if(anti && kidney)return {slugs:tags.nsaid,label:'NSAID precautions',note:caution,warning:true};
  if(anti && /^(?:anti ?inflammator(?:y|ies)|nsaids?)$/.test(text))return {slugs:tags.nsaid,label:'NSAID class',note:caution};
  const infection='Label matches only. Check infection site, susceptibility, population and kidney dosing. Results are alphabetical.';
  for(const [key,pattern,label] of [
    ['uti',/^(?:utis?|urinary tract infections?)$/,'Urinary tract infection'],
    ['uncomplicated',/^uncomplicated (?:utis?|urinary tract infections?)$/,'Uncomplicated UTI'],
    ['complicated',/^(?:cuti|complicated (?:utis?|urinary tract infections?))$/,'Complicated UTI'],
    ['cystitis',/^(?:cystitis|bladder infection)$/,'Cystitis'],
    ['pyelo',/^(?:pyelo(?:nephritis)?|kidney infection)$/,'Pyelonephritis'],
    ['pneumonia',/^pneumonia$/,'Pneumonia'],
    ['hypertension',/^(?:hypertension|high blood pressure|htn)$/,'Hypertension'],
    ['diabetes',/^(?:type (?:2|ii) diabetes|t2dm|dm2)$/,'Type 2 diabetes']
  ]){
    if(!pattern.test(condition))continue;
    const chronic=key==='hypertension'||key==='diabetes';
    if(chronic && /\b(?:antibiotics?|antibacterials?|abx)\b/.test(text))return null;
    return {slugs:tags[key],label,note:chronic?'Selected label indications. Check the product and population.':infection};
  }
  if(/\b(?:kidney|renal) safe\b|\bsafe (?:for|in) (?:ckd|kidney)/.test(text))
    return {slugs:[],label:'Kidney precautions',note:'Safety depends on the patient and regimen. Search a medicine name to review its kidney guidance.',warning:true};
  return null;
}

// Parse only complete supported phrases. Keep unmatched qualifiers in the query.
function dosisIntent(raw,data){
  const text=raw.toLowerCase().replace(/[?]+$/,'').replace(/\s+/g,' ').trim();
  const exact=(d,q)=>[d.n].concat(d.y||[],d.b||[],d.u||[]).some(x=>String(x).toLowerCase()===q);
  if(!text)return null;
  const parts=[];
  let base=text.replace(/\b(?:chronic kidney disease|ckd(?: (?:stage )?g?[1-5][ab]?)?|esrd|eskd|aki|hd|pd|crrt|ha?emodialysis|peritoneal dialysis|dialysis|egfr ?\d{1,3}(?:\.\d+)?|\d{1,3}(?:\.\d+)? ?kg|nephrotoxic)\b/g,m=>{
    parts.push(m);return ' ';
  }).replace(/\s+/g,' ').trim();
  const risk=parts.includes('nephrotoxic');
  const renal=parts.some(x=>!x.endsWith('kg'));
  if(renal)base=base.replace(/^(?:what can i give for |safe |safest |for |in |on )/,'').replace(/ (?:for|in|on|with)$/,'');
  const groups=[
    [/^(?:analgesics?|pain ?killers?|pain(?: relief| medications?| meds?)?|gamot sa sakit)$/,'Analgesics',/\b(?:analgesics?|nsaids?|non[- ]?steroidal anti[- ]?inflammatory)\b/i],
    [/^(?:antibiotics?|antibacterials?|abx)$/,'Antibiotics',/\b(?:anti[- ]?bacterials?)\b/i],
    [/^(?:antipyretics?|pampababa ng lagnat)$/,'Antipyretics',/\bantipyretics?\b/i],
    [/^(?:diabetes|antidiabetics?)$/,'Diabetes drugs',/\b(?:anti[- ]?diabetic|hypoglyc[ae]+mic|insulins?)\b/i]
  ];
  const group=groups.find(g=>g[0].test(base));
  if(!group&&!parts.length)return null;
  if(data.some(d=>exact(d,text)))return null;
  const topic=!group&&dosisTopic(base);
  let label,rows,note='';
  if(group){
    label=group[1];
    rows=data.filter(d=>[d.c].concat(d.cl||[]).some(c=>group[2].test(c)));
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
  const names={hd:'Hemodialysis',pd:'Peritoneal dialysis',nephrotoxic:'Kidney injury risk'};
  const chips=[label,...parts.map(x=>names[x]||x.toUpperCase().replace('EGFR','eGFR').replace('KG','kg'))];
  if(parts.length)note+=' No safety ranking or dose calculation. Check the monograph for patient-specific guidance.';
  if(renal&&group)note+=' Single ingredients first, then combinations. Kidney dosing indicates available guidance only.';
  return {label,slugs:new Set(rows.map(d=>d.s)),note:note.trim()||'Matches by drug class.',chips,base,renal,parts,group};
}
