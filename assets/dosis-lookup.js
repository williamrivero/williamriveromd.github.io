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
