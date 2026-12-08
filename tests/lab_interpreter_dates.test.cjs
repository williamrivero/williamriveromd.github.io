const fs=require('fs');
/* Date reader tests for guides/lab-interpreter-guide.html (synthetic text only). Run: node tests/lab_interpreter_dates.test.cjs
   Results depend on today's date for the "future reading" rule; cases are written for December 2026. */
const page=fs.readFileSync(require('path').join(__dirname,'..','guides','lab-interpreter-guide.html'),'utf8');
const a=page.indexOf('/* ── Lab date reader'), b=page.indexOf('/* Put the date reader');
if(a<0||b<0) throw new Error('date reader block not found');
const code="function _pad2(n){ return ('0'+n).slice(-2); }\n"+page.slice(a,b)+"\nmodule.exports={_findLabDate,_ldParse};";
const m={exports:{}}; new Function('module',code)(m); const {_findLabDate}=m.exports;
const T=[
 ['Patient: X\nDate Collected: 12/08/2026 09:14 AM\nDate Released: 12/09/2026', '2026-12-08', true],
 ['Date Collected: 08/12/2026\nDate of Birth: 25/03/1960', '2026-12-08', false], // doc is day-first
 ['Date of Birth: 03/25/1960 Date Collected: 08/12/2026', '2026-08-12', false], // doc month-first
 ['Specimen Date: Dec 8, 2026', '2026-12-08', false],
 ['DATE RECEIVED: 08-Dec-26 10:22', '2026-12-08', false],
 ['Collection Date/Time 2026-12-08T07:45:00', '2026-12-08', false],
 ['Date Requested : 05-15-2026 07:33 AM', '2026-05-15', false],
 ['SAMPLE RECEIVED : Mar-19-2026 21:06', '2026-03-19', false],
 ['Date Reported: 8 December 2026', '2026-12-08', false],
 ['Petsa: Disyembre 8, 2026', '2026-12-08', false],
 ['Date: 12.08.2026', '2026-12-08', true],
 ['Date Released: 11/20/2026\nDate Collected: 11/19/2026', '2026-11-19', false],
 ['Date of Birth: 01/02/1955\nAdmission Date: 11/01/2026\nDate Collected: 11/03/2026', '2026-11-03', true],
 ['Date Printed: 12/09/2026\nDate Collected: Dec. 7, 2026', '2026-12-07', false],
 ['Collected: 12/30/2026', null, null], // future → none? (30 Dec 2026 is future relative to today) handled below
 ['Date Collected: 05/06/2026 Date Released: May 6, 2026', '2026-05-06', false],
 ['Date Collected: 05/06/2026 Date Released: June 5, 2026', '2026-06-05', false],
 ['Date Collected: 11/12/2026', '2026-11-12', false],
 ['Date Collected: 12/11/2026', '2026-12-11', false], // Dec 11 future? today Dec 8 → +2 limit → Dec 11 future; Nov 12 chosen
 ['HEMATOLOGY\nName: Juan\n2026-11-30\nHemoglobin 110', '2026-11-30', false],
 ['Date Extracted: 11-28-2026', '2026-11-28', false],
 ['Date/Time Collected: 28th November 2026 8:00', '2026-11-28', false],
 ['Date Collected: 11/28/26', '2026-11-28', false],
 ['Date Collected: O8/12/2026', '2026-08-12', true],
];
let fail=0;
T.forEach(([txt,exp,amb])=>{const r=_findLabDate(txt);const iso=r&&r.iso;
 let ok;
 if(txt.startsWith('Collected: 12/30')) ok = !!r && r.iso==='2026-12-30'; // unambiguous future: still read (not settled)
 else if(txt.includes('Date Collected: 12/11/2026')) ok = iso==='2026-11-12' && !r.ambiguous;
 else ok = iso===exp && (amb===null||!!r.ambiguous===amb);
 if(!ok){fail++;console.log('FAIL',JSON.stringify(txt),'->',JSON.stringify(r),'expected',exp,amb);} });
console.log(T.length-fail+'/'+T.length+' pass'); if(fail) process.exit(1);
