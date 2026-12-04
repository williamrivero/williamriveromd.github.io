const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const sandbox={window:{}};vm.runInNewContext(fs.readFileSync('assets/locator-card.js','utf8'),sandbox);
const esc=s=>String(s).replace(/&/g,'&amp;').replace(/"/g,'&quot;').replace(/</g,'&lt;');
const card=sandbox.window.RCMLocatorCard(()=>({esc,displayName:c=>c.n,buildingPin:c=>c.q==='building',directionsAddress:c=>c.s||'',actionIcon:()=>''}));
for(const q of ['building','street','barangay','town','none']){
 const c={n:'St. Josef & Care',s:'Marilao, Bulacan',x:120.96,y:14.76,q};const h=card.directionsChooser(c,false);
 assert(h.includes('data-map-choice="Street View"'));assert(h.includes('rel="noopener"'));
 if(['building','street'].includes(q)){assert(h.includes('map_action=pano'));assert(h.includes('viewpoint=14.76%2C120.96'));assert(h.includes('Nearby Street View'));assert(h.includes('may be indoors'));}
 else{const sv=h.slice(h.indexOf('data-map-choice="Street View"'));assert(sv.includes('maps/search/'));assert(!sv.includes('viewpoint='));assert(sv.includes('Find Street View'));assert(sv.includes('if available'));assert(sv.includes('St.%20Josef%20%26%20Care'));}
}
assert(!card.directionsChooser({n:'Unknown',s:'',q:'none'},false));
for(const x of [NaN,Infinity,181]){const h=card.directionsChooser({n:'Unmapped',s:'Published address',q:'street',x,y:14},false);assert(!h.includes('viewpoint='));}
console.log('PASS Street View expansion: precise/street nearby panoramas; approximate/unmapped facility search, honest labels and invalid-coordinate fallback.');
