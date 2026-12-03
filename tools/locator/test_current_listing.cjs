/* Runtime list-date disclosure; JSDOM only, no browser or data builder. */
const fs=require('node:fs'),assert=require('node:assert/strict');
const base=fs.readFileSync('tools/locator/test_center_details.cjs','utf8').split('(async()=>{')[0];
const fixture=new Function('require',base.replace('setExpanded,cardHtml,','setExpanded,cardHtml,listedDate,listedStatus,confirmationChip,licenseHtml,')+'return fixture;')(require);
const f=fixture(),{w,t}=f;
try {
 for (const value of ['12/31/2026','2026-12-31']) {
  assert.equal(t.listedDate(value).toISOString(),'2026-12-31T00:00:00.000Z');
  assert.equal(t.listedStatus(value,'2027-01-01').expired,true);
  assert.equal(t.listedStatus(value,'2026-12-03').due,true);
  assert.equal(t.listedStatus(value,'2026-10-01').due,false);
  assert.equal(t.listedStatus(value,'2026-12-31').expired,false);
 }
 for(const bad of ['02/30/2026','2026-13-01','31/12/2026','unknown','']) assert.equal(t.listedDate(bad),null);
 assert.equal(t.listedStatus('2027-02-01','2026-12-03').due,true); // exactly 60 days
 assert.equal(t.listedStatus('2027-02-02','2026-12-03').due,false);
 const c={id:'tb-0895',n:'SAN PERFECTO HEALTH CENTER',_type:'tbdots',phone:'09171234567',email:'center@example.org',_meta:{published:'2026-09-30'}};
 const root=w.document.createElement('div');w.document.getElementById('lc-app').append(root);
 root.innerHTML=t.confirmationChip(c,'PhilHealth-accredited · TB-DOTS','12/31/2026',false,'2027-01-01');
 assert(root.textContent.includes('Listed accreditation ended December 31, 2026'));
 assert(root.textContent.includes('Ask the facility if renewed'));assert(root.querySelector('.lc-confirm-caution'));
 assert(!root.textContent.includes('lapsed'));assert(root.textContent.includes('September 30, 2026'));
 const button=root.querySelector('.lc-confirm-toggle'),pop=root.querySelector('.lc-confirm-popover');
 assert.equal(button.getAttribute('aria-controls'),pop.id);assert(pop.hidden);
 button.focus();button.click();assert(!pop.hidden);assert.equal(button.getAttribute('aria-expanded'),'true');assert.equal(w.document.activeElement,button);
 assert(pop.querySelector('a[href="tel:09171234567"]'));assert(pop.querySelector('a[href="mailto:center@example.org"]'));
 assert(pop.querySelector('a[href="https://www.philhealth.gov.ph/partners/providers/facilities/accredited/"]'));
 assert(pop.querySelector('a[href="https://nhfr.doh.gov.ph/VActivefacilitiesList"]'));
 button.dispatchEvent(new w.KeyboardEvent('keydown',{key:'Escape',bubbles:true}));assert(pop.hidden);assert.equal(w.document.activeElement,button);
 button.click();pop.querySelector('.lc-confirm-close').click();assert(pop.hidden);
 button.click();w.document.body.click();assert(pop.hidden);
 root.innerHTML=t.confirmationChip(c,'PhilHealth-accredited','12/31/2026',false,'2026-12-03');assert(root.textContent.includes('Renewal due'));assert(!root.querySelector('.lc-confirm-caution'));
 root.innerHTML=t.confirmationChip(c,'PhilHealth-accredited','12/31/2026',false,'2026-01-01');assert(root.textContent.includes("Confirm it's current"));assert(!root.textContent.includes('Renewal due'));
 root.innerHTML=t.confirmationChip({...c,_meta:{export_date:'2026-12-03'}},'DOH-licensed (NHFR) · DOH license','12/31/2025',true,'2026-12-03');
 assert(root.textContent.includes('Listed DOH license ended December 31, 2025'));assert(root.textContent.includes('DOH license list date: December 3, 2026'));assert(!root.textContent.includes('Listed accreditation ended'));
 for(const type of ['yakap','gamot','tbdots']) {root.innerHTML=t.licenseHtml({...c,_type:type});assert(root.querySelector('.lc-confirm-toggle'));}
 root.innerHTML=t.confirmationChip({...c,z:true},'PhilHealth Z Benefits contracted hospital','12/31/2025',false,'2026-12-03');assert(root.textContent.includes('Listed accreditation ended December 31, 2025'));
 root.innerHTML=t.licenseHtml({id:'nhfr',n:'Hospital',_type:'hospitals',doh_licensed:true,license_validity:'12/31/2026',_meta:{export_date:'2026-12-03'}});assert(root.querySelector('.lc-confirm-toggle'));assert(root.textContent.includes('DOH license'));
 // Caution foreground/background pairs exceed AA for small text in each theme.
 const luminance=hex=>{const rgb=hex.match(/../g).map(v=>parseInt(v,16)/255).map(v=>v<=.04045?v/12.92:((v+.055)/1.055)**2.4);return rgb[0]*.2126+rgb[1]*.7152+rgb[2]*.0722;};
 for(const [fg,bg] of [['634300','fff4d6'],['ffe1a0','372d16'],['111111','ffffff']]) {const a=luminance(fg),b=luminance(bg);assert((Math.max(a,b)+.05)/(Math.min(a,b)+.05)>=4.5);}
 console.log('PASS: current, ended, 60-day boundaries, calendar parsing, NHFR wording, source date, actions, disclosure and Escape.');
} finally {f.close();}
