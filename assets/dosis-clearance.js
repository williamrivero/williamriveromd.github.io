/* Adult estimates only. Require an explicit basis and a supported drug.
   Never choose from a band heading alone or substitute a different measure. */
window.DosisClearance = (function () {
  'use strict';
  const cg = new Set(('cefazolin cefepime cefuroxime cefpodoxime cilastatin-imipenem meropenem ciprofloxacin fluconazole daptomycin rivaroxaban dabigatran-etexilate gabapentin pregabalin piracetam trimetazidine levocetirizine levocetirizine-montelukast colchicine').split(' '));
  const indexed = new Set('metformin sitagliptin dapagliflozin empagliflozin finerenone'.split(' '));
  const titles = {
    crcl:'Cockcroft–Gault CrCl', egfr:'CKD-EPI 2021 eGFR (creatinine)',
    absolute:'Absolute eGFR · CKD-EPI 2021', adjusted:'BSA-adjusted Cockcroft–Gault CrCl'
  };
  const units = m => m==='egfr'||m==='adjusted'?'mL/min/1.73 m²':'mL/min';
  function method(slug,basis=''){
    if(indexed.has(slug) && /^Label uses eGFR \(mL\/min\/1\.73 m[²2]\)\.$/.test(basis)) return 'egfr';
    if(['amoxicillin','amoxicillin-clavulanic-acid'].includes(slug) && basis.startsWith('Label states GFR in mL/min (not indexed)'))return 'absolute';
    if(slug==='levetiracetam' && basis.startsWith('Label uses Cockcroft-Gault CrCl adjusted to body surface area'))return 'adjusted';
    if(cg.has(slug)&&/Cockcroft[–-]Gault/.test(basis)&&/CrCl/.test(basis)&&!/1\.73|no dose bands|not applicable/i.test(basis))return 'crcl';
    return null;
  }
  function estimate(age,sex,scr,weight,height){
    const adult=Number.isInteger(age)&&age>=18&&age<=120&&['f','m'].includes(sex);
    if(!adult||!Number.isFinite(scr)||scr<=0)return {};
    const f=sex==='f', x=scr/(f?0.7:0.9);
    const egfr=142*Math.min(x,1)**(f?-0.241:-0.302)*Math.max(x,1)**-1.2*0.9938**age*(f?1.012:1);
    const result={egfr};
    if(weight>=20&&weight<=350){
      result.crcl=(140-age)*weight*(f?0.85:1)/(72*scr);
      if(height>=100&&height<=230){
        result.bsa=0.007184*weight**0.425*height**0.725;
        result.absolute=egfr*result.bsa/1.73;
        result.adjusted=result.crcl*1.73/result.bsa;
      }
    }
    return result;
  }
  const number=(name,label,min,max,step='any')=>'<label>'+label+'<input required name="'+name+'" autocomplete="off" type="number" inputmode="decimal" min="'+min+'" max="'+max+'" step="'+step+'"></label>';
  function mount(anchor,slug,basis){
    const rule=window.dosisLookup?.scopes[slug];
    const m=rule?.method==='manual'?null:rule?.method||method(slug,basis);
    if(!m){
      const note=document.createElement('p');
      note.className='no-print';
      note.textContent=rule?.scope||'No automatic calculator selected. Check the indication, product and dosing method above.';
      anchor.after(note);
      return;
    }
    const box=document.createElement('div');
    box.className='dc-clearance no-print';
    const size=m==='adjusted'||m==='absolute';
    box.innerHTML='<strong>'+titles[m]+'</strong><div class="dc-fields">'+
      '<label>Clinical setting<select name="setting"><option value="">Select setting</option><option value="stable">Stable adult, no dialysis</option><option>AKI / changing creatinine</option><option>Dialysis / CRRT</option><option>Under 18</option></select></label>'+
      number('age','Age (years)',18,120,1)+
      '<label>Sex for equation<select name="sex" required><option value="">Select</option><option value="f">Female</option><option value="m">Male</option></select></label>'+
      number('scr','Serum creatinine',0.0001,10000)+
      '<label>Creatinine unit<select name="unit"><option>mg/dL</option><option>µmol/L</option></select></label>'+
      (m!=='egfr'?number('weight',size||/actual/.test(basis)||['lenvatinib','tirofiban'].includes(slug)?'Actual weight (kg)':'Weight for CrCl (kg)',20,350):'')+
      (size?number('height','Height (cm)',100,230):'')+
      '</div><output aria-live="polite"></output><small>Estimate only. Verify the product, indication and cutoffs before dosing. '+(size?'Du Bois BSA. ':'')+
      '<a href="/journal-club/ten-myths-egfr" target="_blank" rel="noopener">Why the equation matters ↗</a></small><button type="button">Clear inputs</button>';
    anchor.after(box);
    if(rule){
      const context=document.createElement('p');
      context.textContent=rule.scope+' Estimate only. Check the dosing table manually.';
      box.querySelector('strong').after(context);
      if(rule.confirm){
        context.insertAdjacentHTML('afterend','<label>Protocol check<select name="protocol" required><option value="">Confirm method</option><option value="yes">Protocol accepts this equation</option><option value="no">Unconfirmed or different</option></select></label>');
      }
    }
    const fields=Array.from(box.querySelectorAll('input,select'));
    const get=name=>box.querySelector('[name="'+name+'"]')?.value;
    function update(){
      const out=box.querySelector('output');
      if(get('setting')!=='stable'){
        out.textContent=get('setting')?'Estimate withheld. Check setting-specific guidance.':'Select the clinical setting to check kidney function.';
        return;
      }
      if(rule?.confirm && get('protocol')!=='yes'){
        out.textContent='Verify the equation and units in the applicable dosing protocol.';return;
      }
      const invalid=fields.find(f=>!f.validity.valid);
      if(invalid){out.textContent=invalid.value?invalid.validationMessage:'Complete all fields to see the estimate.';return;}
      const scr=+get('scr')/(get('unit')==='µmol/L'?88.4:1);
      const r=estimate(+get('age'),get('sex'),scr,+get('weight'),+get('height'));
      out.textContent=Number.isFinite(r[m])&&scr<=100?titles[m]+' ≈ '+r[m].toFixed(2)+' '+units(m)+(size?' · BSA '+r.bsa.toFixed(2)+' m²':''):'Check creatinine and units.';
    }
    box.addEventListener('input',update);
    box.addEventListener('change',update);
    const reset=()=>{fields.forEach(f=>{if(f.tagName==='SELECT')f.selectedIndex=0;else f.value='';});update();};
    box.querySelector('button').onclick=reset;
    if(!box.closest('dialog'))window.addEventListener('pagehide',reset);
    reset();
  }
  return {method,estimate,mount,titles,units};
})();
