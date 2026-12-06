/* Kasama engine: pure story sequencing, saving and checks. No DOM. */
(function(root,factory){
  const core=factory();
  if(typeof module==='object'&&module.exports) module.exports=core;
  if(root) root.KS=core;
})(typeof window!=='undefined'?window:globalThis,function(){
  'use strict';
  const KEY='kasama-progress-v1';
  const GUARD_MS=250;
  const UNIT_RE=/\d+(\.\d+)?\s?(mL|L|kg|g|mg|mcg|mmol|mEq|lbs?)\b/;
  const WHO=['narrator','ising','liza','voice','nurse'];

  function flatten(story){
    const out=[];
    story.chapters.forEach(function(ch){
      ch.beats.forEach(function(beat,index){ out.push({chapter:ch.n,index:index,beat:beat}); });
    });
    return out;
  }

  function createRun(story,saved,opts){
    const now=(opts&&opts.now)||Date.now;
    const flat=flatten(story);
    const total=story.chapters.length;
    function firstOf(n){
      for(let i=0;i<flat.length;i++) if(flat[i].chapter===n) return i;
      return 0;
    }
    let pos=0,done=false,last=-Infinity,high=1;
    if(saved&&Number.isInteger(saved.chapter)&&saved.chapter>=1&&saved.chapter<=total){
      pos=firstOf(saved.chapter);
      high=saved.chapter;
    }
    function bump(){ if(flat[pos].chapter>high) high=flat[pos].chapter; }
    return {
      chapter:function(){ return flat[pos].chapter; },
      beat:function(){ return flat[pos].beat; },
      atChapterStart:function(){ return flat[pos].index===0; },
      advance:function(){
        const t=now();
        if(done||t-last<GUARD_MS) return false;
        last=t;
        if(pos>=flat.length-1){ done=true; return true; }
        pos++; bump();
        return true;
      },
      goto:function(n){
        if(!Number.isInteger(n)||n<1||n>total) return;
        pos=firstOf(n); done=false; bump();
      },
      finished:function(){ return done; },
      highest:function(){ return high; }
    };
  }

  function resolver(o){
    o=o||{};
    const maxAttempts=o.maxAttempts===undefined?4:o.maxAttempts;
    const maxMs=o.maxMs===undefined?20000:o.maxMs;
    const now=o.now||Date.now;
    if(!Number.isInteger(maxAttempts)||maxAttempts<3||maxAttempts>5) throw new Error('maxAttempts must be 3 to 5');
    if(typeof maxMs!=='number'||!(maxMs>0)||maxMs>20000) throw new Error('maxMs must be at most 20000');
    const start=now();
    let n=0;
    const api={
      attempt:function(){ n++; return api.done(); },
      expired:function(){ return now()-start>=maxMs; },
      done:function(){ return n>=maxAttempts||api.expired(); }
    };
    return api;
  }

  function load(storage){
    const dflt={chapter:1,sound:true};
    try{
      const raw=storage.getItem(KEY);
      if(!raw) return dflt;
      const o=JSON.parse(raw);
      return {
        chapter:(Number.isInteger(o.chapter)&&o.chapter>=1&&o.chapter<=10)?o.chapter:1,
        sound:typeof o.sound==='boolean'?o.sound:true
      };
    }catch(e){ return dflt; }
  }

  function save(storage,state){
    try{
      storage.setItem(KEY,JSON.stringify({chapter:state.chapter,sound:!!state.sound}));
      return true;
    }catch(e){ return false; }
  }

  function validate(story,artIds,taskIds,guideSlugs,cueNames){
    const err=[];
    const has=function(list,v){ return Array.isArray(list)&&list.indexOf(v)!==-1; };
    const str=function(v){ return typeof v==='string'&&v.trim().length>0; };
    function texts(b){
      const t=[b.text,b.prompt,b.sr,b.done];
      if(b.options) b.options.forEach(function(o){ t.push(o.text); });
      return t.filter(function(x){ return typeof x==='string'; });
    }
    (story.chapters||[]).forEach(function(ch){
      if(!ch.beats||!ch.beats.length) err.push(ch.id+': no beats');
      (ch.beats||[]).forEach(function(b,i){
        const at=ch.id+' #'+(i+1);
        if(!has(artIds,b.scene)) err.push(at+': unknown scene '+b.scene);
        if(b.cue!==undefined&&!has(cueNames,b.cue)) err.push(at+': unknown cue '+b.cue);
        if(b.type==='line'){
          if(!has(WHO,b.who)) err.push(at+': bad speaker '+b.who);
          if(!str(b.text)) err.push(at+': empty text');
        }else if(b.type==='task'){
          if(!has(taskIds,b.task)) err.push(at+': unknown task '+b.task);
          if(b.mode!=='now'&&b.mode!=='then') err.push(at+': bad mode');
          if(!str(b.prompt)) err.push(at+': empty prompt');
          if(!str(b.sr)) err.push(at+': empty sr');
          if(!str(b.done)) err.push(at+': empty done');
        }else if(b.type==='choice'){
          if(!str(b.prompt)) err.push(at+': empty prompt');
          if(!b.options||b.options.length<b.pick) err.push(at+': too few options');
        }else err.push(at+': unknown beat type '+b.type);
        texts(b).forEach(function(t){ if(UNIT_RE.test(t)) err.push(at+': figure next to a unit: '+t); });
      });
    });
    (story.cards||[]).forEach(function(c){
      ['id','title','felt','why','helps'].forEach(function(k){ if(!str(c[k])) err.push('card '+c.id+': empty '+k); });
      if(typeof c.tellTeam!=='boolean') err.push('card '+c.id+': tellTeam must be boolean');
      if(c.guide!==null&&!has(guideSlugs,c.guide)) err.push('card '+c.id+': guide not allowed '+c.guide);
      ['felt','why','helps'].forEach(function(k){ if(UNIT_RE.test(c[k]||'')) err.push('card '+c.id+': figure next to a unit'); });
    });
    return err;
  }

  return {flatten:flatten,createRun:createRun,resolver:resolver,load:load,save:save,validate:validate};
});
