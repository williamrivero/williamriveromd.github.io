const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const norm=require('./phone-normalize.cjs'),table=JSON.parse(fs.readFileSync('data/locator/ph-area-codes.json'));
const source=fs.readFileSync('assets/locator.js','utf8'),body=source.split('  function immediatePhone(c) {')[1].split('  function immediateActions(c) {')[0].replace(/}\s*$/, '');
const immediate=new Function('c','window','CFG',body),cfg={phoneAreaCodes:[...new Set(Object.values(table.provinces).flat())]};
const samples=[
 [{phone:'(032) 262-0816 loc. 109-110',c:'Danao City',p:'Cebu'},'+63322620816'],
 [{phone:'+63 (082) 227 5055 loc 12/13',c:'Davao City',p:'Davao del Sur'},'+63822275055'],
 [{phone:'044 791-1234',c:'Malolos',p:'Bulacan'},'+63447911234'],
 [{phone:'8550 1489 / 045 309 2533',t:[['8550 1489',''],['(045) 309 2533','+63453092533']],c:'Tarlac',p:'Tarlac'},'+63453092533'],
 [{phone:'(042) 585-8327/',c:'Candelaria',p:'Quezon'},'+63425858327'],
 [{phone:'+ 63 (046) 4310245',c:'Tanza',p:'Cavite'},'+63464310245'],
 [{phone:'HF 0868091636',c:'Dapa',p:'Surigao del Norte'},'+63868091636'],
 [{phone:'88447577.0',c:'Taguig City',p:'City of Taguig'},'+63288447577'],
 [{phone:'82754299.0 loc 123',c:'Quezon City',p:'Quezon City'},'+63282754299'],
 [{phone:'3350674.0',c:'Roseller Lim',p:'Zamboanga Sibugay'},'+63623350674'],
 [{phone:'3557362.0',c:'Malabon City',p:'City of Malabon'},'+63283557362'],
 [{phone:'88447577.5',c:'Taguig City',p:'City of Taguig'},null],
 [{phone:'02 2616162',c:'Quezon City',p:'Metro Manila'},null],
 [{phone:'02 2636700',c:'Quezon City',p:'Metro Manila'},null],
 [{phone:'',public_phone:'(043)406-2911',public_contact_source_url:'http://www.olcmc.com.ph/',public_contact_source_name:'Hospital website',c:'Taal',p:'Batangas'},'+63434062911'],
 [{phone:'',public_phone:'(043)406-2911',public_contact_source_url:'https://maps.google.com/',public_contact_source_name:'Google listing',c:'Taal',p:'Batangas'},null]
];
const reviewed=JSON.parse(fs.readFileSync('data/locator/reviewed-phone-migrations.json'));
const approved=reviewed.approved[0];
samples.push([{id:approved.id,phone:'02 '+approved.legacy+' / 02 2636700',c:'Quezon City',p:'Metro Manila',phone_migrations:[approved]},approved.tel]);
for(const[c]of samples){const allowed=!c.public_phone||c.public_contact_source_url==='http://www.olcmc.com.ph/';c.phone_overrides=[];for(const raw of[c.phone,allowed&&c.public_phone].filter(Boolean)){for(const part of norm.splitPhoneNumbers(raw)){const n=norm.normalizePhone(part,c.c,c.p);if(n.tel)c.phone_overrides.push({original:part,phone_tel:n.tel,phone_display_text:n.displayText})}}}
for(const warm of[false,true]){
 const w=warm?{normalizePhone:norm.normalizePhone,LocatorPhone:norm}:{};vm.runInNewContext(fs.readFileSync('assets/locator-card.js','utf8'),{window:w});
 const card=w.RCMLocatorCard(()=>({esc:s=>String(s).replace(/&/g,'&amp;').replace(/"/g,'&quot;'),displayName:c=>c.n||'Facility',actionIcon:()=>'',buildingPin:()=>false,directionsAddress:()=>''}));
 for(const[c,expected]of samples){const original=JSON.stringify(c);assert.equal(immediate(c,w,cfg)||null,expected,'row '+warm+' '+c.phone);const contacts=card.contacts(c).phones;if(expected){assert(contacts.some(x=>x[1]===expected),'card '+warm+' '+c.phone);assert(card.panelActions(c).includes('href="tel:'+expected+'"'));}else{assert.equal(contacts.length,0,'uncallable '+warm+' '+c.phone);assert(!card.panelActions(c).includes('href="tel:'));}assert.equal(JSON.stringify(c),original,'source preserved');}
}
console.log('PASS nationwide cold/warm row/card Call targets, multiple numbers, source guards, extensions, decimal artifacts and unresolved02.');
