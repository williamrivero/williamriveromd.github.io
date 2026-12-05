/* Shared puzzle model; all cases are fictional teaching samples. */
(function(root,factory){
  const core=factory();
  if(typeof module==='object'&&module.exports) module.exports=core;
  else root.AcidEscapeCore=core;
})(typeof window!=='undefined'?window:globalThis,function(){
  'use strict';
  const cases=[
    {name:'The night shift',sub:'A familiar gas. An unfamiliar turn.',hco3:12,co2:26,sodium:140,chloride:104,highCo2:44,lowCo2:20},
    {name:'The missing signal',sub:'New numbers. The same careful reasoning.',hco3:10,co2:23,sodium:138,chloride:104,highCo2:41,lowCo2:17},
    {name:'The quiet alarm',sub:'The final sample looks reassuring. Look again.',hco3:16,co2:32,sodium:142,chloride:102,highCo2:50,lowCo2:27}
  ];
  const rooms=[
    {name:'The pH vestibule',short:'pH',icon:'pH',story:'The entrance terminal is awake. Its first lock asks only which side of the reference range you are on.',question:'How would you describe the pH in Sample A?',type:'choice',options:['Alkalemia','Acidemia','Within the reference range'],answer:1,hint:'Compare pH with 7.35–7.45. Acidemia describes the measured pH; acidosis describes a process.'},
    {name:'The engine room',short:'Driver',icon:'H⁺',story:'Your first key reads “acidemia.” Now find the change that drives it, rather than the response that offsets it.',question:'Which primary process is established by Sample A?',type:'choice',options:['Respiratory alkalosis alone','Metabolic alkalosis','Metabolic acidosis','Respiratory acidosis alone'],answer:2,hint:'Low bicarbonate pushes pH down. A lower PaCO₂ pushes pH up. Which change explains the acidemia?'},
    {name:'The missing-ion vault',short:'Gap',icon:'Δ',story:'The next door is a number lock. Use the electrolyte panel to reveal the unmeasured-ion clue.',question:'Calculate the anion gap, excluding potassium.',type:'number',hint:'Anion gap = sodium − (chloride + bicarbonate). Use the values on the evidence terminal.'},
    {name:'The ventilation chamber',short:'Response',icon:'CO₂',story:'The gap key identifies a metabolic problem. This door asks whether the respiratory response fits.',question:'Enter the lower and upper limits of the expected PaCO₂ range for Sample A.',type:'range',hint:'For metabolic acidosis: expected PaCO₂ = 1.5 × bicarbonate + 8 ± 2 mm Hg. Enter both limits.'},
    {name:'The mismatched signal',short:'Mismatch',icon:'≠',story:'A second envelope opens. Sample B is a separate teaching sample with a different PaCO₂—not a follow-up measurement in the same patient.',question:'Compare Sample B’s measured PaCO₂ with the expected range. What additional process is present?',type:'choice',options:['Appropriate respiratory compensation','Respiratory acidosis','Respiratory alkalosis'],answer:1,hint:'The bicarbonate and expected range have not changed. PaCO₂ above the upper limit signals an additional respiratory acidifying process.'},
    {name:'The deceptively normal exit',short:'Exit',icon:'⇌',story:'The final envelope contains Sample C, another independent teaching sample. Its pH looks normal. The door will open only when both processes are identified.',question:'Choose the metabolic and respiratory processes in Sample C.',type:'synthesis',hint:'The anion gap remains elevated. Compare the measured PaCO₂ with Winter’s range, even though pH is within 7.35–7.45.'}
  ];
  function ph(hco3,co2){return Number((6.1+Math.log10(hco3/(.03*co2))).toFixed(2));}
  function sample(caseIndex,room){
    const c=cases[caseIndex];
    const co2=room===4?c.highCo2:room===5?c.lowCo2:c.co2;
    return {...c,co2,ph:ph(c.hco3,co2),letter:room===4?'B':room===5?'C':'A'};
  }
  function gap(c){return c.sodium-c.chloride-c.hco3;}
  function winter(c){const mid=1.5*c.hco3+8;return {mid,low:mid-2,high:mid+2};}
  function validNumber(v){return typeof v==='string'&&v.trim()!==''&&Number.isFinite(Number(v));}
  function grade(caseIndex,room,input){
    const spec=rooms[room],c=cases[caseIndex];
    if(spec.type==='choice')return Number.isInteger(input)&&input===spec.answer;
    if(spec.type==='number')return validNumber(input)&&Number(input)===gap(c);
    if(spec.type==='range'){const w=winter(c);return Array.isArray(input)&&input.length===2&&input.every(validNumber)&&Number(input[0])===w.low&&Number(input[1])===w.high;}
    return Array.isArray(input)&&input[0]==='high-gap-acidosis'&&input[1]==='respiratory-alkalosis';
  }
  function explanation(caseIndex,room){
    const c=cases[caseIndex],a=sample(caseIndex,0),b=sample(caseIndex,4),last=sample(caseIndex,5),w=winter(c),ag=gap(c);
    return [
      `Sample A has pH ${a.ph.toFixed(2)}, below 7.35: acidemia. This names the pH state, not the underlying cause.`,
      `Bicarbonate is ${c.hco3} mEq/L and lowers pH. PaCO₂ is ${c.co2} mm Hg and acts in the opposite direction. Metabolic acidosis is established; compensation still needs checking.`,
      `${c.sodium} − (${c.chloride} + ${c.hco3}) = ${ag} mEq/L. This exceeds the game’s reference anion gap of 12. With low bicarbonate, it supports high-anion-gap metabolic acidosis. Albumin is 4.0 g/dL.`,
      `1.5 × ${c.hco3} + 8 = ${w.mid}; ±2 gives ${w.low}–${w.high} mm Hg. Sample A’s PaCO₂ of ${c.co2} is within that interval, consistent with appropriate respiratory compensation.`,
      `Sample B’s PaCO₂ is ${b.co2} mm Hg, above ${w.high}. That is too high for this bicarbonate level: metabolic acidosis plus respiratory acidosis. Compare against the expected response, not only a population reference range.`,
      `Sample C’s pH is ${last.ph.toFixed(2)}, but its anion gap is ${ag} and bicarbonate is ${c.hco3}. PaCO₂ ${last.co2} is below ${w.low}–${w.high}: high-anion-gap metabolic acidosis plus respiratory alkalosis. The opposing processes can hide behind a near-normal pH.`
    ][room];
  }
  function clue(caseIndex,room){const c=cases[caseIndex],w=winter(c);return ['Acidemia','Metabolic acidosis',`Gap ${gap(c)}`,`PaCO₂ ${w.low}–${w.high}`,`PaCO₂ above expected`,'Mixed disorder'][room];}
  function points(wrong,hinted){return Math.max(40,100-15*wrong-(hinted?10:0));}
  return {cases,rooms,ph,sample,gap,winter,grade,explanation,clue,points};
});
