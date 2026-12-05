const fs = require('fs');
const vm = require('vm');
const assert = require('assert/strict');
const src=fs.readFileSync(require('path').join(__dirname,'../../guides/calc-lowcarb-ckd-planner.html'),'utf8');
const script=src.match(/\/\* Low-Carb Safety Planner[\s\S]*?calcLowcarb\(\);/)[0];
function scenario(values={},checks={}) {
 const elements={};
 const defaults={'lc-age':'55','lc-sex':'m','lc-height':'170','lc-weight':'70','lc-status':'ckd3a','lc-egfr':'','lc-dm':'none','lc-carb':'low','lc-k':'','lc-hco3':'','lc-po4':'','lc-uacr':''};
 const document={documentElement:{getAttribute:()=>null},getElementById(id){return elements[id]??=( {value:values[id]??defaults[id]??'',checked:checks[id]??false,style:{},textContent:'',innerHTML:''});}};
 vm.runInNewContext(script,{document,console,Math,parseFloat,isNaN});
 return Object.fromEntries(Object.entries(elements).map(([k,v])=>[k,{text:v.textContent,html:v.innerHTML}]));
}
let r=scenario();assert.equal(r['lc-protein'].text,'56–56 g');assert.equal(r['lc-verdict-badge'].text,'AMBER');
r=scenario({'lc-carb':'keto'},{'lc-sglt2':true});assert.equal(r['lc-verdict-badge'].text,'RED');assert.equal(r['lc-carbfloor'].text,'Avoid keto');assert.match(r['lc-panel'].html,/No carbohydrate gram cutoff guarantees/);assert.doesNotMatch(r['lc-panel'].html,/100–130/);
r=scenario({'lc-carb':'keto','lc-status':'normal'},{'lc-adpkd':true});assert.equal(r['lc-verdict-badge'].text,'RED');assert.match(r['lc-panel'].html,/KDIGO 2025/);
r=scenario({'lc-carb':'keto','lc-status':'normal'});assert.equal(r['lc-verdict-badge'].text,'AMBER');
r=scenario({'lc-carb':'mod','lc-status':'normal','lc-k':'6.0'});assert.equal(r['lc-verdict-badge'].text,'RED');assert.match(r['lc-panel'].html,/Potassium/);
r=scenario({'lc-carb':'mod','lc-hco3':'17'});assert.equal(r['lc-verdict-badge'].text,'RED');
r=scenario({'lc-status':'hd'});assert.equal(r['lc-protein'].text,'70–84 g');assert.equal(r['lc-verdict-badge'].text,'RED');
r=scenario({'lc-status':'normal','lc-egfr':'85','lc-carb':'mod'});assert.match(r['lc-verdict'].text,/normal kidneys/);assert.match(r['lc-verdict'].text,/not a validated risk score/);
console.log('8 planner scenarios passed: protein, SGLT2, ADPKD, keto clearance, potassium, acidosis, dialysis, and eGFR inference.');
