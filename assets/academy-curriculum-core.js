/* Shared, deterministic curriculum format. No learner data in assignment links. */
(function(root){
  "use strict";
  function text(v,max,required){
    if(typeof v!=="string" || v.length>max || /[<>\x00-\x1f]/.test(v) || (required&&!v.trim())) throw Error("Invalid curriculum details.");
    return v.trim().replace(/\s+/g," ");
  }
  // v1: modules of one track. v2 adds "extra": [[catalog version, [module ids]], ...] for modules from other tracks.
  // A module's key is its two-digit id in the curriculum's own track, and "<track>/<id>" when it comes from another track.
  // An assignment without extra modules is always written as v1, so existing links keep their identifiers.
  var MAX_MIXED=50;
  function key(a,track,id){return track===a.track?id:track+"/"+id;}
  function pick(ids,t){
    if(!Array.isArray(ids) || ids.length>100 || new Set(ids).size!==ids.length) throw Error("Select at least 5 valid modules.");
    ids=ids.slice().sort();
    ids.forEach(function(id){var m=t.modules.find(function(m){return m.id===id;});if(!m) throw Error("This curriculum contains an unknown module.");if(!Number.isInteger(m.minutes)||m.minutes<1||m.minutes>480) throw Error("Invalid automatic reading-time estimate.");});
    return ids;
  }
  function normalize(a,catalog){
    var gone="This curriculum version is unavailable. Ask the assigning clinician for a new link.";
    if(!a || (a.v!==1&&a.v!==2) || typeof a.catalog!=="string" || !catalog.versions[a.catalog]) throw Error(gone);
    var t=catalog.versions[a.catalog];
    if(a.track!==t.id) throw Error("Select at least 5 valid modules.");
    var ids=pick(a.modules,t),extra=[],seen=new Set([t.id]),total=ids.length;
    if(a.v===2){
      if(!Array.isArray(a.extra) || a.extra.length>60) throw Error("Select at least 5 valid modules.");
      a.extra.forEach(function(x){
        if(!Array.isArray(x) || x.length!==2 || typeof x[0]!=="string" || !catalog.versions[x[0]]) throw Error(gone);
        var o=catalog.versions[x[0]];
        if(seen.has(o.id)) throw Error("This curriculum lists a track twice.");
        seen.add(o.id);
        var more=pick(x[1],o);if(!more.length) return;
        extra.push([x[0],more]);total+=more.length;
      });
      extra.sort(function(x,y){return catalog.versions[x[0]].id<catalog.versions[y[0]].id?-1:1;});
    }
    if(total<5 || total>100) throw Error("Select at least 5 valid modules.");
    if(extra.length && total>MAX_MIXED) throw Error("Choose up to "+MAX_MIXED+" modules when you combine tracks.");
    if(!Number.isInteger(a.perModule)||a.perModule<1||a.perModule>5) throw Error("Invalid assessment or reading-time requirements.");
    var due=a.completeBy||"";
    if(typeof due!=="string" || (due && (!/^\d{4}-\d{2}-\d{2}$/.test(due) || !Number.isFinite(Date.parse(due+"T00:00:00Z")) || new Date(due+"T00:00:00Z").toISOString().slice(0,10)!==due))) throw Error("Choose a valid completion date.");
    var out={v:extra.length?2:1,catalog:a.catalog,track:t.id,modules:ids};
    if(extra.length) out.extra=extra;
    var minutes={};selected(out,catalog).forEach(function(m){minutes[m.id]=m.minutes;});
    out.perModule=a.perModule;out.readMinutes=minutes;out.completeBy=due;out.title=text(a.title,120,true);
    out.assignedBy=text(a.assignedBy == null ? "" : a.assignedBy,80,false);out.facility=text(a.facility,100,false);
    return out;
  }
  function canonical(a){return JSON.stringify({v:a.v,catalog:a.catalog,track:a.track,modules:a.modules,extra:a.v===2?a.extra:undefined,perModule:a.perModule,completeBy:a.completeBy||"",title:a.title,assignedBy:a.assignedBy,facility:a.facility});}
  function encode(a){var bytes=new TextEncoder().encode(canonical(a)),bin="";bytes.forEach(function(b){bin+=String.fromCharCode(b);});return btoa(bin).replace(/\+/g,"-").replace(/\//g,"_").replace(/=+$/,"");}
  function decode(value){if(!value || value.length>5000 || !/^[A-Za-z0-9_-]+$/.test(value)) throw Error("Invalid curriculum link.");var bin=atob(value.replace(/-/g,"+").replace(/_/g,"/"));return JSON.parse(new TextDecoder("utf-8",{fatal:true}).decode(Uint8Array.from(bin,function(c){return c.charCodeAt(0);})));}
  async function id(a){var hash=await crypto.subtle.digest("SHA-256",new TextEncoder().encode(canonical(a)));return Array.from(new Uint8Array(hash),function(b){return b.toString(16).padStart(2,"0");}).join("");}
  function parts(a){return [[a.catalog,a.modules]].concat(a.extra||[]);}
  // The chosen modules in order. id = the key above; mid = the module's own two-digit id in its track.
  function selected(a,c){
    var out=[];
    parts(a).forEach(function(x){var t=c.versions[x[0]];x[1].forEach(function(id){out.push(Object.assign({},t.modules.find(function(m){return m.id===id;}),{id:key(a,t.id,id),mid:id,track:t.id,trackName:t.name}));});});
    return out;
  }
  // Final-test questions for the chosen modules, from each track's frozen question bank. banks: {catalog version: bank}
  function questions(a,c,banks){
    var out=[];
    parts(a).forEach(function(x){var t=c.versions[x[0]];x[1].forEach(function(id){var m=banks[x[0]].modules.find(function(m){return m.id===id;});if(!m||!m.questions.length)throw Error("A selected module has no final-test questions.");out.push({id:key(a,t.id,id),questions:m.questions});});});
    return out;
  }
  // A module's saved entry in a per-track store such as rcm-cert-progress or rcm-cert-time.
  function record(store,m){return ((store||{})[m.track]||{})[m.mid];}
  function passing(r,m){return !!(r && r.p===true && Number.isInteger(r.s) && Number.isInteger(r.t) && r.t>0 && r.t<=500 && r.s<=r.t && r.s>=Math.max(m.pass||0,Math.ceil(r.t*.8)));}
  root.RCMCurriculum={normalize:normalize,canonical:canonical,encode:encode,decode:decode,id:id,selected:selected,passing:passing,key:key,parts:parts,questions:questions,record:record,MAX_MIXED:MAX_MIXED};
})(typeof globalThis!=="undefined"?globalThis:this);
