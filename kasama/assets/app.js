/* Kasama app: renders screens and wires input. Story text lives in story.js, sequencing in engine.js. */
(function(){
  'use strict';
  const Q=new URLSearchParams(location.search),FAST=Q.get('fast')==='1',DEBUG=Q.get('debug')==='1',K=FAST?0.1:1;
  const root=document.documentElement;
  root.style.setProperty('--k',String(K));
  const S=window.KASAMA_STORY,ART=window.KASAMA_ART,TK=window.KASAMA_TASKS,A=window.KASAMA_AUDIO,KS=window.KS;
  const $=function(id){ return document.getElementById(id); };
  function E(tag,cls,text){ const e=document.createElement(tag); if(cls) e.className=cls; if(text!==undefined) e.textContent=text; return e; }
  let storage=null;try{ storage=window.localStorage; }catch(e){}
  const saved=KS.load(storage);
  let skew=0;
  const clock=function(){ return Date.now()*(FAST?10:1)+skew; };
  const run=KS.createRun(S,{chapter:saved.chapter},{now:clock});
  const flat=KS.flatten(S);
  A.setMuted(!saved.sound);

  const els={title:$('title'),card:$('card'),play:$('play'),felt:$('felt'),closing:$('closing'),dock:$('dock'),cont:$('cont'),stage:$('stage'),caption:$('caption'),taskbox:$('taskbox'),live:$('live'),mute:$('mute')};
  let screen='title',curPanel=null,taskH=null,taskDone=false,taskTimer=null,scribN=0,picks=[],lastCont=-Infinity,feltFromTitle=false;
  const reduced=function(){ return window.matchMedia('(prefers-reduced-motion: reduce)').matches||root.dataset.shade==='epaper'; };
  const chapterObj=function(n){ return S.chapters[n-1]; };
  const WHO={narrator:'',ising:'Lola Ising',liza:'Liza',voice:'A voice',nurse:'The nurse'};
  const CALM={ride:1,mark:1,wait:1};

  function announce(t){ els.live.textContent='';setTimeout(function(){ els.live.textContent=t; },30); }
  function persist(){ KS.save(storage,{chapter:run.highest(),sound:!A.muted()}); }
  function show(name){
    screen=name;document.body.dataset.screen=name;document.body.dataset.chapter=String(run.chapter());
    els.title.hidden=name!=='title';els.card.hidden=name!=='card';els.play.hidden=name!=='play';els.felt.hidden=name!=='felt';els.closing.hidden=name!=='closing';
    els.dock.hidden=(name==='title'||name==='closing');
    window.scrollTo(0,0);
  }
  function clearStage(){
    endTask();A.stopBeds();
    while(els.stage.firstChild) els.stage.removeChild(els.stage.firstChild);
    curPanel=null;$('titleStage').textContent='';
  }

  /* ---------- scribble ---------- */
  function scribblePath(n){
    let s=n*9301+49297;const r=function(){ s=(s*9301+49297)%233280;return s/233280; };
    let x=30+r()*90,y=40+r()*200,d='M'+x.toFixed(0)+' '+y.toFixed(0);
    for(let i=0;i<9;i++){
      const nx=Math.max(14,Math.min(386,x+(i%2?-1:1)*(70+r()*140))),ny=Math.max(14,Math.min(286,y+(r()-0.4)*70));
      d+='Q'+((x+nx)/2+(r()-0.5)*60).toFixed(0)+' '+((y+ny)/2+(r()-0.5)*60).toFixed(0)+' '+nx.toFixed(0)+' '+ny.toFixed(0);x=nx;y=ny;
    }
    return d;
  }
  function growScribble(){
    if(!curPanel) return;
    const svg=curPanel.querySelector('.k-scribble'),p=document.createElementNS('http://www.w3.org/2000/svg','path');
    p.setAttribute('d',scribblePath(++scribN));p.setAttribute('pathLength','1');p.setAttribute('class','k-scrib');
    svg.appendChild(p);
  }
  function clearScribble(panel){
    if(!panel) return;
    const svg=panel.querySelector('.k-scribble');if(!svg||!svg.firstChild) return;
    if(reduced()){ svg.textContent='';return; }
    svg.classList.add('out');
    setTimeout(function(){ svg.textContent='';svg.classList.remove('out'); },560*K+40);
  }
  function handIn(){
    if(!curPanel||reduced()) return;
    curPanel.classList.remove('reach');void curPanel.offsetWidth;curPanel.classList.add('reach');
  }

  /* ---------- panels ---------- */
  function makePanel(scene,color,flash,night,young){
    const p=E('div','panel'+(flash?' flash flood':'')+(night?' night':''));
    p.innerHTML='<div class="floodlayer"></div><div class="art">'+ART.svg(scene,{color:color})+'</div><svg class="k-scribble" viewBox="0 0 400 300" aria-hidden="true" focusable="false"></svg><div class="hand" aria-hidden="true">'+TK.hand(young)+'</div>';
    [].forEach.call(p.querySelectorAll('.k-ink'),function(n,i){ n.style.setProperty('--i',Math.min(i,8)); });
    return p;
  }
  function setPanel(host,scene,color,flash,night,young,kind){
    const key=[scene,color,flash,night].join('|');
    if(host===els.stage&&curPanel&&curPanel.dataset.key===key) return curPanel;
    const p=makePanel(scene,color,flash,night,young);p.dataset.key=key;p.dataset.flash=flash?'1':'0';
    const old=host===els.stage?curPanel:null;
    if(old){
      old.classList.add('leaving','leave-'+kind);old.setAttribute('aria-hidden','true');
      if(reduced()) old.remove(); else setTimeout(function(){ old.remove(); },450*K+60);
    }
    if(!reduced()) p.classList.add('enter-'+kind);
    host.appendChild(p);
    if(ART.armTwins) ART.armTwins(p,K);
    if(host===els.stage) curPanel=p;
    return p;
  }

  /* ---------- captions ---------- */
  function setCaption(text,who){
    const c=els.caption;c.textContent='';c.classList.remove('all');
    const label=WHO[who||'narrator'];
    if(label){ c.appendChild(E('span','who',label)); }
    const line=E('span','line'+(who&&who!=='narrator'?' said':''));
    const words=text.split(' '),per=Math.min(70,900/Math.max(1,words.length))*K;
    words.forEach(function(w,i){
      const s=E('span','w',w+(i<words.length-1?' ':''));
      s.style.animationDelay=(i*per)+'ms';line.appendChild(s);
    });
    c.appendChild(line);
    if(reduced()) c.classList.add('all');
  }

  /* ---------- tasks ---------- */
  function endTask(){
    if(taskH){ try{ taskH.destroy(); }catch(e){} taskH=null; }
    clearTimeout(taskTimer);taskTimer=null;
  }
  function startTask(b,ch){
    taskDone=false;scribN=0;
    els.taskbox.textContent='';els.taskbox.dataset.done='0';
    const spec=TK[b.task];
    const real=KS.resolver({maxAttempts:spec.attempts,maxMs:20000*K});
    const scrib=b.mode==='now'&&!CALM[b.task];
    const resolver={attempt:function(){ const d=real.attempt();handIn();if(!d&&scrib) growScribble();return d; },expired:real.expired,done:real.done};
    const sr=E('p','sr',b.sr);const host=E('div','task task-'+b.task);
    els.taskbox.appendChild(sr);els.taskbox.appendChild(host);
    document.body.dataset.task='1';
    host.addEventListener('kasama:taskdone',function(){ finishTask(b); });
    taskH=spec.mount(host,{mode:b.mode,reduced:reduced(),resolver:resolver,announce:announce,sound:A.cue,K:K});
    taskTimer=setTimeout(function(){ finishTask(b); },20000*K+80);
    announce(b.sr);
  }
  function finishTask(b){
    if(taskDone) return;
    taskDone=true;clearTimeout(taskTimer);
    if(taskH){ try{ taskH.destroy(); }catch(e){} }
    els.taskbox.dataset.done='1';document.body.dataset.task='0';
    const inside=document.activeElement&&els.taskbox.contains(document.activeElement);
    [].forEach.call(els.taskbox.querySelectorAll('button'),function(x){ x.disabled=true; });
    if(inside) els.cont.focus();
    clearScribble(curPanel);
    setCaption(b.done,'narrator');announce(b.done);
  }

  /* ---------- choice ---------- */
  function renderChoice(b){
    picks=[];document.body.dataset.task='0';
    els.taskbox.textContent='';
    const grp=E('div','choice');grp.setAttribute('role','group');grp.setAttribute('aria-label',b.prompt);
    const hint=E('p','tstat','Pick two. (0 of 2)');hint.setAttribute('role','status');
    b.options.forEach(function(o){
      const x=E('button','opt',o.text);x.type='button';x.setAttribute('aria-pressed','false');x.dataset.id=o.id;
      x.addEventListener('click',function(){
        const i=picks.indexOf(o.id);
        if(i>=0) picks.splice(i,1); else{ picks.push(o.id);if(picks.length>b.pick) picks.shift(); }
        [].forEach.call(grp.children,function(y){ y.setAttribute('aria-pressed',picks.indexOf(y.dataset.id)>=0?'true':'false'); });
        hint.textContent='Pick two. ('+picks.length+' of '+b.pick+')';
      });
      grp.appendChild(x);
    });
    els.taskbox.appendChild(grp);els.taskbox.appendChild(hint);
  }
  function settleChoice(b){
    b.options.forEach(function(o){ if(picks.length<b.pick&&picks.indexOf(o.id)<0) picks.push(o.id); });
    announce('Chosen for tomorrow: '+picks.map(function(id){ return b.options.filter(function(o){ return o.id===id; })[0].text; }).join('. '));
  }

  /* ---------- beats ---------- */
  let prevFlash=false;
  function renderBeat(){
    const ch=chapterObj(run.chapter()),b=run.beat();
    endTask();A.stopBeds();document.body.dataset.task='0';taskDone=false;
    els.taskbox.textContent='';els.taskbox.dataset.done='0';
    const flash=ch.id==='noon'||b.mode==='then'||b.scene==='classroom';
    const color=flash?2:(ch.id==='kasama'?1:(ch.id==='bukas'?2:0));
    const night=(b.scene==='evening'||b.scene==='dawn')&&!(ART.isRaster&&ART.isRaster(b.scene));
    const kind=!curPanel?'fade':(flash!==prevFlash?'flip':'slide');
    setPanel(els.stage,b.scene,color,flash,night,ch.player==='liza',kind);prevFlash=flash;
    if(b.cue) A.cue(b.cue);
    if(b.type==='line'){
      setCaption(b.text,b.who);announce((WHO[b.who]?WHO[b.who]+': ':'')+b.text);
      if(b.scene==='tomorrow'&&picks.length){
        const ch2=chapterObj(10),cb=ch2.beats.filter(function(x){ return x.type==='choice'; })[0];
        const ul=E('ul','picks');
        picks.forEach(function(id){ ul.appendChild(E('li','',cb.options.filter(function(o){ return o.id===id; })[0].text)); });
        els.taskbox.appendChild(E('p','tstat','For tomorrow:'));els.taskbox.appendChild(ul);
      }
    }else if(b.type==='task'){
      setCaption(b.prompt,'narrator');startTask(b,ch);
    }else{
      setCaption(b.prompt,'narrator');renderChoice(b);announce(b.prompt);
    }
  }

  /* ---------- screens ---------- */
  function numberSvg(n){
    const D={1:'M12 22L26 8V56',2:'M8 22Q10 6 24 8Q38 10 32 28Q26 40 8 56H38',3:'M8 12Q22 4 32 14Q36 28 18 30Q38 34 32 48Q26 62 8 54',4:'M32 56V8L6 40H40',5:'M34 8H12L10 28Q32 22 35 40Q36 58 8 54',6:'M32 10Q10 14 10 40Q10 58 24 57Q40 54 35 40Q30 28 10 40',7:'M8 10H36L16 56',8:'M22 30Q4 24 12 14Q22 4 32 14Q38 24 22 30Q2 38 10 50Q20 62 34 50Q40 38 22 30',9:'M10 52Q32 48 32 22Q32 6 20 8Q6 10 8 24Q12 36 32 24'};
    const d=n===10?'M12 22L24 8V56M52 32Q52 8 68 8Q84 8 84 32Q84 56 68 56Q52 56 52 32Z':D[n];
    return '<svg class="cardnum" viewBox="0 0 96 64" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round" role="img" aria-label="Chapter '+n+'"><path class="k-ink" pathLength="1" d="'+d+'"/></svg>';
  }
  function toCard(){
    clearStage();persist();
    const ch=chapterObj(run.chapter());
    els.card.innerHTML='<div class="cardwrap">'+numberSvg(ch.n)+'<h2 class="ctitle" tabindex="-1">'+ch.title+'</h2><p class="csub">'+ch.sub+'</p><p class="cwho">'+(ch.player==='liza'?'You are Liza':'You are Lola Ising')+'</p></div>';
    show('card');A.cue('page');
    announce('Chapter '+ch.n+', '+ch.title+', '+ch.sub+'.');
    els.cont.focus();
  }
  function beginBeats(){ prevFlash=false;show('play');renderBeat(); }
  function feltCards(all){
    return S.cards.filter(function(c){
      if(all) return true;
      return c.chapters.some(function(id){ const ch=S.chapters.filter(function(x){ return x.id===id; })[0]; return ch.n<run.highest(); });
    });
  }
  function renderFelt(list){
    const f=els.felt;f.textContent='';
    const wrap=E('div','feltwrap');
    wrap.appendChild(E('p','eyebrow','Kasama'));
    const h=E('h2','','What you just felt');h.tabIndex=-1;wrap.appendChild(h);
    wrap.appendChild(E('p','lead','Each moment had a reason. Here they are, in plain words.'));
    list.forEach(function(c){
      const a=E('article','fcard');
      a.appendChild(E('h3','',c.title));
      a.appendChild(E('p','f-felt',c.felt));
      const dl=E('dl');
      dl.appendChild(E('dt','','Why it happens'));dl.appendChild(E('dd','',c.why));
      dl.appendChild(E('dt','','What helps'));dl.appendChild(E('dd','',c.helps));
      a.appendChild(dl);
      if(c.tellTeam) a.appendChild(E('p','tell','Tell your dialysis team.'));
      if(c.guide){ const l=E('a','glink','Read the matching guide');l.href='/guides/'+c.guide;l.setAttribute('aria-label','Read the matching guide: '+c.title);a.appendChild(l); }
      wrap.appendChild(a);
    });
    f.appendChild(wrap);
  }
  function toFelt(fromTitle){
    clearStage();feltFromTitle=!!fromTitle;
    renderFelt(feltCards(!fromTitle));
    show('felt');
    els.cont.textContent=fromTitle?'Back to the title':'Continue';
    announce('What you just felt.');els.cont.focus();
  }
  function toClosing(){
    els.closing.innerHTML='<div class="feltwrap"><p class="eyebrow">Kasama</p><h2 tabindex="-1"></h2><p class="lead"></p><div class="row"><button id="to-title" class="primary" type="button">Back to the title</button><a class="secondary linkbtn" href="https://renalcarematters.com/renal-arcade">Back to Renal Arcade</a></div></div>';
    els.closing.querySelector('h2').textContent=S.closing.title;els.closing.querySelector('.lead').textContent=S.closing.text;
    show('closing');els.cont.textContent='Continue';
    $('to-title').addEventListener('click',function(){ A.start();A.cue('tap');toTitle(); });
    announce(S.closing.title+'. '+S.closing.text);
    els.closing.querySelector('h2').focus();
  }
  function toTitle(){
    clearStage();els.cont.textContent='Continue';
    const hi=run.highest();
    $('begin').textContent=hi>1?'Continue':'Begin';
    const list=$('chapters');list.textContent='';
    S.chapters.forEach(function(ch){
      const li=E('li'),b=E('button','chbtn');b.type='button';
      b.innerHTML='<span class="chn">'+ch.n+'</span><span class="cht"><strong></strong><span></span></span>';
      b.querySelector('strong').textContent=ch.title;b.querySelector('.cht span').textContent=ch.sub;
      b.setAttribute('aria-label','Chapter '+ch.n+': '+ch.title+', '+ch.sub+(ch.n>hi?' (locked)':''));
      if(ch.n>hi){ b.disabled=true;b.classList.add('locked'); }
      b.addEventListener('click',function(){ A.start();A.cue('tap');run.goto(ch.n);toCard(); });
      li.appendChild(b);list.appendChild(li);
    });
    $('felt-btn').hidden=feltCards(false).length===0;
    const ts=$('titleStage');ts.textContent='';
    ts.appendChild(makePanel('title',1,false,false,false));
    show('title');
  }
  function onContinue(){
    A.start();
    const t=clock();if(t-lastCont<250) return;lastCont=t;
    if(screen==='card'){ A.cue('tap');beginBeats();return; }
    if(screen==='felt'){ A.cue('tap');if(feltFromTitle) toTitle(); else toClosing();return; }
    if(screen!=='play') return;
    const b=run.beat();
    if(b.type==='task'&&!taskDone){ A.cue('tap');finishTask(b);return; }
    if(b.type==='choice') settleChoice(b);
    if(!run.advance()) return;
    A.cue('tap');
    if(run.finished()){ toFelt(false);return; }
    if(run.atChapterStart()){ toCard();return; }
    renderBeat();
  }

  /* ---------- wiring ---------- */
  els.cont.addEventListener('click',onContinue);
  $('begin').addEventListener('click',function(){ A.start();A.cue('tap');run.goto(run.highest());toCard(); });
  $('felt-btn').addEventListener('click',function(){ A.start();A.cue('tap');toFelt(true); });
  function paintMute(){ const on=!A.muted();els.mute.setAttribute('aria-pressed',on?'true':'false');els.mute.textContent=on?'Sound on':'Sound off'; }
  els.mute.addEventListener('click',function(){ A.start();A.setMuted(!A.muted());paintMute();A.cue('tap');persist(); });
  paintMute();
  ['pointerdown','keydown'].forEach(function(t){ document.addEventListener(t,function(){ A.start(); },{once:true,capture:true}); });
  els.caption.addEventListener('click',function(){ els.caption.classList.add('all'); });
  document.addEventListener('visibilitychange',function(){ els.stage.classList.toggle('paused',document.hidden);if(document.hidden) A.stopBeds(); });
  const dlg=$('modal');
  function openNotes(){
    const c=$('modal-content');c.textContent='';
    c.appendChild(E('h2','','Learning notes & sources'));
    c.appendChild(E('p','','Kasama is a fictional story made for learning. The people in it are not real. It collects no personal or health information, and it keeps only the chapter you reached and your sound choice, on this device.'));
    c.appendChild(E('p','','The cards after the story explain each moment in plain words. They are general information, not advice for any one person. Tell your dialysis team about anything that worries you.'));
    if(S.sources&&S.sources.length){ const ul=E('ul','srcs');S.sources.forEach(function(s){ ul.appendChild(E('li','',s)); });c.appendChild(E('h3','','Sources'));c.appendChild(ul); }
    else c.appendChild(E('p','','The source list will appear here.'));
    if(dlg.showModal) dlg.showModal(); else dlg.setAttribute('open','');
  }
  $('about').addEventListener('click',openNotes);
  $('close-modal').addEventListener('click',function(){ if(dlg.close) dlg.close(); else dlg.removeAttribute('open'); });
  $('note').textContent=S.note;$('fiction').textContent=S.fiction;

  if(DEBUG){
    window.KASAMA_DEBUG={
      run:run,
      beatIndex:function(){ const b=run.beat(),c=run.chapter();for(let i=0;i<flat.length;i++) if(flat[i].chapter===c&&flat[i].beat===b) return i;return -1; },
      state:function(){ return {screen:screen,chapter:run.chapter(),beat:run.beat(),taskDone:taskDone}; },
      jump:function(n,i){
        clearStage();run.goto(n);
        for(let k=0;k<i;k++){ skew+=1000;run.advance(); }
        skew+=1000;prevFlash=false;show('play');renderBeat();
      }
    };
  }
  toTitle();
})();
