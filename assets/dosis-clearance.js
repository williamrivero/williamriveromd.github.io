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
  // These two product-specific checks never supply a kidney band to Rx Check.
  function productCheck(box,kind){
    const af=kind==='criteria';
    const prompt=af?'Adult nonvalvular AF · US label criteria':'Carboplatin · Calvert formula';
    const caution=af?'Count criteria only for this indication. Do not apply the count to VTE.':
      'Use a protocol-specified target AUC and measured, absolute GFR in mL/min. Never enter an indexed lab result. Verify independently with oncology pharmacy.';
    box.innerHTML='<strong>'+prompt+'</strong><p>'+caution+'</p>'+
      '<label>Clinical setting<select name="setting"><option value="">Select setting</option><option value="stable">'+
      (af?'Adult NVAF, stable, no dialysis':'Adult, stable, no dialysis')+'</option><option>Other or uncertain</option></select></label>'+
      '<div class="dc-fields">'+(af?
        number('age','Age (years)',18,120,1)+number('weight','Body weight (kg)',20,350)+number('scr','Serum creatinine',0.0001,10000)+
        '<label>Creatinine unit<select name="unit"><option>mg/dL</option><option>µmol/L</option></select></label>':
        number('auc','Target AUC (mg/mL·min)',1,10)+number('gfr','Measured GFR (mL/min)',5,250))+
      '</div><output aria-live="polite"></output><small>'+(af?
        'Age ≥80 years · Weight ≤60 kg · Serum creatinine ≥1.5 mg/dL. Check the complete label before prescribing.':
        'Total mg = target AUC × (GFR + 25). <a href="/guides/calc-carboplatin-calvert">Open full Calvert calculator</a>')+
      '</small><button type="button">Clear inputs</button>';
    const fields=Array.from(box.querySelectorAll('input,select'));
    const value=name=>box.querySelector('[name="'+name+'"]').value;
    const out=box.querySelector('output');
    function update(){
      if(value('setting')!=='stable'){
        out.textContent=value('setting')?'Check the applicable specialist protocol.':'Select the clinical setting.';
        return;
      }
      const invalid=fields.find(f=>!f.validity.valid);
      if(invalid){out.textContent=invalid.value?invalid.validationMessage:'Complete all fields.';return;}
      if(af){
        const scr=+value('scr')/(value('unit')==='µmol/L'?88.4:1);
        if(scr>100){out.textContent='Verify creatinine units.';return;}
        // Compare in the entered unit. 132.6 / 88.4 can round below 1.5.
        const threshold=value('unit')==='µmol/L'?132.6:1.5;
        const count=[+value('age')>=80,+value('weight')<=60,+value('scr')>=threshold].filter(Boolean).length;
        out.textContent=count+' of 3 criteria met. '+(count>=2?'Meets':'Does not meet')+' the two-criterion threshold for NVAF dose reduction.';
      }else{
        const dose=+value('auc')*(+value('gfr')+25);
        out.textContent='Calculated total: '+Number(dose.toFixed(2))+' mg. Confirm regimen, GFR and rounding before use.';
      }
    }
    box.addEventListener('input',update);
    box.addEventListener('change',update);
    const clear=()=>{fields.forEach(f=>{if(f.tagName==='SELECT')f.selectedIndex=0;else f.value='';});update();};
    box.querySelector('button').onclick=clear;
    clear();
    return clear;
  }

  // External references only. Do not substitute a similarly named local brand.
  function external(raw){
    const key=raw.trim().toLowerCase().replace(/\s+/g,' ');
    if(['edoxaban','lixiana','savaysa','edoxaban (lixiana)','edoxaban (savaysa)'].includes(key))return {
      title:'Edoxaban', label:'Savaysa', set:'e77d3400-56ad-11e3-949a-0800200c9a66',
      scope:'US Savaysa label for NVAF: do not use above CrCl 95 mL/min. Verify local labeling for Lixiana.'
    };
    if(['dofetilide','tikosyn'].includes(key))return {
      title:'Dofetilide',label:'Tikosyn',set:'02438044-d6a3-49e9-a1ac-3aad21ef2c8c',
      scope:'Use actual body weight. Contraindicated below CrCl 20 mL/min. Initiation and reinitiation require monitored care. Check ECG and QT criteria in the label.'
    };
    return null;
  }
  function externalPanel(item){
    const section=document.createElement('section');
    section.id='dc-external';
    section.className='dc-clearance no-print';
    section.innerHTML='<strong>'+item.title+' · Calculator only</strong><p>No local monograph. <a target="_blank" rel="noopener" href="https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid='+item.set+'">'+item.label+' US reference label ↗</a></p>';
    render(section,'crcl','',item.scope,{scope:item.scope});
    return section;
  }
  function mount(anchor,slug,basis){
    const rule=window.dosisLookup?.scopes[slug];
    const m=rule?.method==='manual'?null:rule?.method||method(slug,basis);
    if(!m && rule?.source==='labels'){
      const note=document.createElement('p');
      note.className='no-print';
      note.textContent=rule.scope;
      anchor.after(note);
      return;
    }
    const box=document.createElement('div');
    box.className='dc-clearance no-print';
    anchor.after(box);
    if(m){
      const clear=['criteria','calvert'].includes(m)?productCheck(box,m):render(box,m,slug,basis,rule);
      if(!box.closest('dialog'))window.addEventListener('pagehide',clear);
      return;
    }
    // An independent estimate must never supply a drug-specific method or dose band.
    const picker=document.createElement('select');
    picker.name='equation';
    picker.autocomplete='off';
    picker.add(new Option('Choose an equation',''));
    const options={crcl:'Cockcroft–Gault CrCl',egfr:'Indexed eGFR',absolute:'Absolute eGFR',adjusted:'BSA-adjusted CrCl'};
    for(const [key,title] of Object.entries(options)){
      picker.add(new Option(title,key));
    }
    box.innerHTML='<strong>Kidney function calculator</strong><p></p><label>General estimate</label>';
    box.querySelector('p').textContent=(rule?.scope?rule.scope+' ':'')+
      'No equation is selected for this medicine. Use the result for kidney assessment only. Follow the dosing instructions separately.';
    box.querySelector('label').append(picker);
    const panel=document.createElement('div');
    box.append(panel);
    function choose(){
      panel.replaceChildren();
      if(!Object.hasOwn(titles,picker.value))return;
      const clear=render(panel,picker.value,slug,basis,null,true);
      const caption=document.createElement('small');
      caption.textContent=titles[picker.value]+' · '+units(picker.value);
      panel.prepend(caption);
      panel.querySelector('button').onclick=()=>{
        clear();
        picker.value='';
        choose();
        picker.focus();
      };
    }
    picker.addEventListener('change',choose);
    picker.value='';
    if(!box.closest('dialog'))window.addEventListener('pagehide',()=>{
      picker.value='';
      choose();
    });
  }
  function render(box,m,slug,basis,rule,general=false){
    const size=m==='adjusted'||m==='absolute';
    box.insertAdjacentHTML('beforeend',(general?'':'<strong>'+titles[m]+'</strong>')+'<div class="dc-fields">'+
      '<label>Clinical setting<select name="setting"><option value="">Select setting</option><option value="stable">Stable adult, no dialysis</option><option>AKI / changing creatinine</option><option>Dialysis / CRRT</option><option>Under 18</option></select></label>'+
      number('age','Age (years)',18,120,1)+
      '<label>Sex for equation<select name="sex" required><option value="">Select</option><option value="f">Female</option><option value="m">Male</option></select></label>'+
      number('scr','Serum creatinine',0.0001,10000)+
      '<label>Creatinine unit<select name="unit"><option>mg/dL</option><option>µmol/L</option></select></label>'+
      (m!=='egfr'?number('weight',slug==='tenofovir-disoproxil'?'Ideal (lean) weight (kg)':size||/actual/.test(basis)||['lenvatinib','tirofiban'].includes(slug)?'Actual weight (kg)':'Weight for CrCl (kg)',20,350):'')+
      (size?number('height','Height (cm)',100,230):'')+
      '</div><output aria-live="polite"></output><small>'+(general?'General estimate only. Do not use this result to select a dose. ':'Estimate only. Verify the product, indication and cutoffs before dosing. ')+(size?'Du Bois BSA. ':'')+
      '<a href="/journal-club/ten-myths-egfr" target="_blank" rel="noopener">Why the equation matters ↗</a></small><button type="button">Clear inputs</button>');
    if(rule){
      const context=document.createElement('p');
      context.textContent=rule.scope+' Estimate only. Check the dosing table manually.';
      box.querySelector('.dc-fields').before(context);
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
    reset();
    return reset;
  }
  return {method,estimate,mount,titles,units,external,externalPanel};
})();
