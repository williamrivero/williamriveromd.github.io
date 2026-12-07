const assert = require('node:assert/strict');
const fs = require('node:fs');
const {spawnSync} = require('node:child_process');
const {normalizePhone:n, splitPhoneNumbers:split, resolveAreaCode:area} = require('./phone-normalize.cjs');
const cases=[];
function check(raw,city,province,expected) {
 const value=n(raw,city,province);cases.push([raw,city,province]);
 for(const [k,v] of Object.entries(expected)) assert.deepEqual(value[k],v,`${raw}: ${k}`);
 assert.equal(value.original,raw);
 if(value.tel) assert.match(value.tel,/^\+63\d{9,10}$/);
 return value;
}
check('8807-3891','San Juan','Metro Manila',{display:'+63 2 8807 3891',tel:'+63288073891',added:true,local:'',displayText:'+63 2 8807 3891'});
for(const marker of ['loc','loc.','local','locals','ext','ext.','extension','x','X']) {
 check(`8123-4567 ${marker} 210`,'San Juan','NCR',{display:'+63 2 8123 4567',tel:'+63281234567',local:'local 210',displayText:'+63 2 8123 4567 · local 210'});
 for(const sep of ['/',',',' / ',', ']) check(`trunkline: 8123-4567 ${marker} 210${sep}211`,'San Juan','Metro Manila',{local:'locals 210, 211',tel:'+63281234567'});
}
check('8123-4567 (trunkline) local 210','San Juan','NCR',{tel:'+63281234567',local:'local 210'});
check('8123-4567 (loc. 210)','San Juan','NCR',{tel:'+63281234567',local:'local 210'});
check('81234567loc210','San Juan','NCR',{tel:'+63281234567',local:'local 210'});
check('81234567x210','San Juan','NCR',{tel:'+63281234567',local:'local 210'});
check('7911234 local 2','Malolos','Bulacan',{display:'+63 44 791 1234',tel:'+63447911234',local:'local 2'});
check('7911234 ext 210/211','Unknown','Unknown',{display:'7911234',tel:null,local:'locals 210, 211'});
for(const raw of ['09171234567','9171234567','+639171234567','639171234567','+63 917 123-4567'])
 check(raw,'','',{display:'+63 917 123 4567',tel:'+639171234567',added:false});
for(const raw of ['(044) 791 1234','+63447911234','0447911234','63 44 791-1234'])
 check(raw,'','',{display:'+63 44 791 1234',tel:'+63447911234',added:false});
for(const raw of ['02 8807 3891','+63288073891','+63 (02) 8807-3891'])
 check(raw,'','',{display:'+63 2 8807 3891',tel:'+63288073891',added:false});
for(const raw of ['+63 02 709 3703','+63 (02) 709-3703','+63027093703','0063027093703','02 709 3703'])
 check(raw,'Quezon City','Metro Manila',{display:'+63 2 8709 3703',tel:'+63287093703',added:false,migrated:true});
check('+63 02 709 3792 local 12','Quezon City','Metro Manila',{display:'+63 2 8709 3792',displayText:'+63 2 8709 3792 · local 12',tel:'+63287093792'});
// Area code 02 migration by exchange (Dec 7 2026): bare 7 digits only at Metro Manila facilities;
// conflicting (261, 263, 473, 474) and unlisted exchanges are formatted but never dialable.
check('922-0779','Quezon City','NCR',{display:'+63 2 8922 0779',tel:'+63289220779',added:true,migrated:true});
check('(02) 750-1234','Makati City','Metro Manila',{display:'+63 2 7750 1234',tel:'+63277501234'});
check('02 410 1234','Pasig','NCR',{tel:'+63234101234'});
check('02 630 1234','Pasig','NCR',{tel:'+63286301234'});
check('02 310 1234','Pasig','NCR',{tel:'+63253101234'});
check('02 612 1234','Pasig','NCR',{tel:'+63266121234'});
for(const ex of ['261','263','473','474','200']) check(`02 ${ex} 1234`,'Manila','NCR',{display:`+63 2 ${ex} 1234`,tel:null});
check('473-1234','Manila','Metro Manila',{display:'+63 2 473 1234',tel:null});
check('922-0779','Antipolo','Rizal',{display:'922-0779',tel:null});
check('8922-0779','Quezon City','NCR',{tel:'+63289220779',migrated:undefined});
for(const separator of ['/', ';', ',']) {
 const value=check(`8123-4567 local 210/211${separator}09171234567`,'San Juan','Metro Manila',{tel:null});
 assert.equal(value.numbers.length,2);assert.equal(value.numbers[0].local,'locals 210, 211');assert.equal(value.numbers[1].tel,'+639171234567');
 const list=check(`8123-4567${separator}8765-4321`,'San Juan','Metro Manila',{tel:null});assert.equal(list.numbers.length,2);
}
check('8123-4567 local 210; 8765-4321 ext. 12,13','San Juan','Metro Manila',{displayText:'+63 2 8123 4567 · local 210; +63 2 8765 4321 · locals 12, 13'});
check('81234567 loc 210-215','San Juan','Metro Manila',{local:'loc 210-215',tel:'+63281234567'});
for(const raw of ['+447911234','791+1234','123','+181234567','not published','02 1234567','099123456789']) check(raw,'San Juan','Metro Manila',{display:raw,tel:null,added:false});
check('7911234','','Cavite',{display:'7911234',tel:null});
check('7911234','Unknown','Laguna',{display:'7911234',tel:null});
check('88073891','San Pedro','Laguna',{tel:'+63288073891'});
check('88073891','Bacoor','Cavite',{tel:'+63288073891'});
check('7911234','San Fernando','Pampanga',{tel:'+63457911234'});
check('81234567','Teresa','Rizal',{tel:'+63281234567'});
check('7911234','Meycauayan','Bulacan',{tel:'+63447911234'});
check('7911234','Baliuag','Bulacan',{tel:'+63447911234'});
check('7911234','Unknown','Davao Occidental',{tel:'+63827911234'});
check('7911234','Unknown','Maguindanao del Sur',{tel:'+63647911234'});
check('7911234','San Francisco','Quezon',{tel:'+63427911234'});
check('7911234','Ilagan','Isabela',{tel:'+63787911234'});
check('7911234','City of Isabela','City of Isabela',{tel:'+63627911234'});
check('81234567','Quezon City','Quezon City',{tel:'+63281234567'});
check('81234567','City of Pasig','',{tel:'+63281234567'});
check('7911234','Gen. M. Alvarez','Cavite',{tel:'+63467911234'});
check('7911234','GEN. MARIANO ALVAREZ','CAVITE',{tel:'+63467911234'});
check('7911234','Gen. Trias','Cavite',{tel:'+63467911234'});
check('7911234','Gen. E. Aguinaldo (Bailen)','Cavite',{tel:'+63467911234'});
check('7911234','Mendez-Nunez','Cavite',{tel:'+63467911234'});
assert.equal(area('1381400000',''),'02');
assert.equal(area('Baguio City','Baguio City'),'074');
assert.deepEqual(split('81234567 loc 210/211/09171234567'),['81234567 loc 210/211','09171234567']);
for (const raw of ['08951234567','8951234567','+638951234567','+63 (0)895 123 4567','00638951234567']) check(raw,'','',{display:'+63 895 123 4567',tel:'+638951234567'});
for (const separator of [' & ',' or ','\n',' | ']) {
 const value=check('09171234567'+separator+'09201234567','','',{tel:null});
 assert.equal(value.numbers.length,2);assert.equal(value.numbers[1].tel,'+639201234567');
}
check('Tel. No.: (02) 8123-4567','','',{display:'+63 2 8123 4567',tel:'+63281234567'});
check('Mobile: 09171234567','','',{display:'+63 917 123 4567',tel:'+639171234567'});
const table=JSON.parse(fs.readFileSync(__dirname+'/../../data/locator/ph-area-codes.json'));
assert.equal(Object.values(table.records).filter(r=>r.municipality===null && r.province!=='Special Geographic Area').length,82);
for(const r of Object.values(table.records)) {
 assert.match(r.psgc,/^\d{10}$/);assert.ok(r.sources.length);assert.equal(r.checked_date,'2026-12-03');
 if(r.municipality) { assert.equal(area(r.municipality,r.province),r.area_code,`${r.province} / ${r.municipality}`); assert.match(r.area_code,/^0\d{1,2}$/); assert.equal(r.landline_digits,r.area_code==='02'?8:7); }
}
// Provincial seven-digit subscribers keep their digits nationwide; only 02 uses eight.
for(const areaCode of [...new Set(Object.values(table.provinces).flat())].filter(code=>code!=='02')) {
 for(const raw of [areaCode+' 234 5678','+63 '+areaCode.slice(1)+' 234 5678','+63 ('+areaCode+') 234 5678','63'+areaCode.slice(1)+'2345678'])
  check(raw,'','',{tel:'+63'+areaCode.slice(1)+'2345678'});
}
check('(032) 253-1234 loc. 210/211','Cebu City','Cebu',{tel:'+63322531234',local:'locals 210, 211'});
check('+ 63 (046) 4310245','Tanza','Cavite',{tel:'+63464310245'});
check('HF 0868091636','Dapa','Surigao del Norte',{tel:'+63868091636'});
check('(042) 585-8327/','Candelaria','Quezon',{tel:'+63425858327'});
check('88447577.0','Taguig City','City of Taguig',{tel:'+63288447577'});
check('82754299.0 loc 123','Quezon City','Quezon City',{tel:'+63282754299',local:'local 123'});
check('3350674.0','Roseller Lim','Zamboanga Sibugay',{tel:'+63623350674'});
check('3557362.0','Malabon City','City of Malabon',{tel:'+63283557362'});
check('88447577.5','Taguig City','City of Taguig',{tel:null});
check('3557362.5','Malabon City','City of Malabon',{tel:null});
check('639171234567.0','','',{tel:'+639171234567'});
check('639171234567.5','','',{tel:null});
// Verify the build-time twin against every API case, including combined fields.
const py=spawnSync('python3',['-c',`import json,sys;sys.path.insert(0,'tools/locator');from phone_normalize import normalize_phone;print(json.dumps([normalize_phone(*v) for v in json.load(sys.stdin)]))`],{cwd:__dirname+'/../..',input:JSON.stringify(cases),encoding:'utf8'});
assert.equal(py.status,0,py.stderr);assert.deepEqual(JSON.parse(py.stdout),cases.map(args=>n(...args)));
assert.equal(fs.readFileSync(__dirname+'/phone-normalize.cjs','utf8'),fs.readFileSync(__dirname+'/../../assets/locator-phone.js','utf8'));
console.log(`Phone normalization tests passed (${cases.length} cases, JS/Python parity, database schema)`);
