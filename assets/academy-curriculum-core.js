/* Shared, deterministic curriculum format. No learner data in assignment links. */
(function(root){
  "use strict";
  function text(v,max,required){
    if(typeof v!=="string" || v.length>max || /[<>\x00-\x1f]/.test(v) || (required&&!v.trim())) throw Error("Invalid curriculum details.");
    return v.trim().replace(/\s+/g," ");
  }
  function normalize(a,catalog){
    if(!a || a.v!==1 || typeof a.catalog!=="string" || !catalog.versions[a.catalog]) throw Error("This curriculum version is unavailable. Ask the assigning clinician for a new link.");
    var t=catalog.versions[a.catalog];
    if(a.track!==t.id || !Array.isArray(a.modules) || a.modules.length<5 || a.modules.length>100 || new Set(a.modules).size!==a.modules.length) throw Error("Select at least 5 valid modules.");
    var ids=a.modules.slice().sort();
    ids.forEach(function(id){if(!t.modules.some(function(m){return m.id===id;})) throw Error("This curriculum contains an unknown module.");});
    if(!Number.isInteger(a.perModule)||a.perModule<1||a.perModule>5) throw Error("Invalid assessment or reading-time requirements.");
    var minutes={};ids.forEach(function(id){var n=t.modules.find(function(m){return m.id===id;}).minutes;if(!Number.isInteger(n)||n<1||n>480)throw Error("Invalid automatic reading-time estimate.");minutes[id]=n;});
    var due=a.completeBy||"";
    if(typeof due!=="string" || (due && (!/^\d{4}-\d{2}-\d{2}$/.test(due) || !Number.isFinite(Date.parse(due+"T00:00:00Z")) || new Date(due+"T00:00:00Z").toISOString().slice(0,10)!==due))) throw Error("Choose a valid completion date.");
    return {v:1,catalog:a.catalog,track:t.id,modules:ids,perModule:a.perModule,readMinutes:minutes,completeBy:due,title:text(a.title,120,true),assignedBy:text(a.assignedBy == null ? "" : a.assignedBy,80,false),facility:text(a.facility,100,false)};
  }
  function canonical(a){return JSON.stringify({v:a.v,catalog:a.catalog,track:a.track,modules:a.modules,perModule:a.perModule,completeBy:a.completeBy||"",title:a.title,assignedBy:a.assignedBy,facility:a.facility});}
  function encode(a){var bytes=new TextEncoder().encode(canonical(a)),bin="";bytes.forEach(function(b){bin+=String.fromCharCode(b);});return btoa(bin).replace(/\+/g,"-").replace(/\//g,"_").replace(/=+$/,"");}
  function decode(value){if(!value || value.length>5000 || !/^[A-Za-z0-9_-]+$/.test(value)) throw Error("Invalid curriculum link.");var bin=atob(value.replace(/-/g,"+").replace(/_/g,"/"));return JSON.parse(new TextDecoder("utf-8",{fatal:true}).decode(Uint8Array.from(bin,function(c){return c.charCodeAt(0);})));}
  async function id(a){var hash=await crypto.subtle.digest("SHA-256",new TextEncoder().encode(canonical(a)));return Array.from(new Uint8Array(hash),function(b){return b.toString(16).padStart(2,"0");}).join("");}
  function selected(a,c){var t=c.versions[a.catalog];return a.modules.map(function(id){return t.modules.find(function(m){return m.id===id;});});}
  function passing(r,m){return !!(r && r.p===true && Number.isInteger(r.s) && Number.isInteger(r.t) && r.t>0 && r.t<=500 && r.s<=r.t && r.s>=Math.max(m.pass||0,Math.ceil(r.t*.8)));}
  root.RCMCurriculum={normalize:normalize,canonical:canonical,encode:encode,decode:decode,id:id,selected:selected,passing:passing};
})(typeof globalThis!=="undefined"?globalThis:this);
