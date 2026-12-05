(() => {
  'use strict';
  const C=window.AcidEscapeCore,$=id=>document.getElementById(id);
  const STORAGE='rcm-acid-escape-v1',dialog=$('dialog');
  let state=fresh(0),best=0,restored=null,muted=false,audio=null,voices=new Set(),epoch=0;
  function fresh(caseIndex){return {caseIndex,room:0,solved:Array(6).fill(false),wrong:Array(6).fill(0),hints:Array(6).fill(false),points:Array(6).fill(0)};}
  function validState(s){
    if(!s||!Number.isInteger(s.caseIndex)||s.caseIndex<0||s.caseIndex>=C.cases.length||!Number.isInteger(s.room)||s.room<0||s.room>5)return false;
    if(!['solved','wrong','hints','points'].every(k=>Array.isArray(s[k])&&s[k].length===6))return false;
    return s.solved.every(v=>typeof v==='boolean')&&s.hints.every(v=>typeof v==='boolean')&&s.wrong.every(v=>Number.isInteger(v)&&v>=0&&v<=1000)&&s.points.every((v,i)=>Number.isInteger(v)&&v>=0&&v<=100&&(s.solved[i]?v===C.points(s.wrong[i],s.hints[i]):v===0))&&s.solved.every((v,i)=>i<s.room?v:i>s.room?!v:true);
  }
  try{const s=JSON.parse(localStorage.getItem(STORAGE));if(validState(s))restored=s;best=Number(localStorage.getItem('rcm-acid-escape-best'))||0;muted=localStorage.getItem('rcm-acid-escape-sound')==='off';}catch{}
  function save(){try{localStorage.setItem(STORAGE,JSON.stringify(state));}catch{}}
  function score(){return state.points.reduce((sum,n)=>sum+n,0);}
  function silence(){epoch++;voices.forEach(v=>{try{v.stop();v.disconnect();}catch{}});voices.clear();}
  function sound(name){
    if(muted||document.hidden)return;
    try{const A=window.AudioContext||window.webkitAudioContext;if(!A)return;audio=audio||new A();const generation=epoch;
      const play=()=>{if(muted||document.hidden||generation!==epoch)return;const notes={tap:[440],wrong:[230,185],hint:[520,620],unlock:[440,554,659],door:[330,660],finish:[523,659,784,1047]}[name]||[660];notes.forEach((f,i)=>{const o=audio.createOscillator(),g=audio.createGain(),t=audio.currentTime+.01+i*.085;o.type='sine';o.frequency.setValueAtTime(f,t);g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(.035,t+.01);g.gain.exponentialRampToValueAtTime(.0001,t+.22);o.connect(g);g.connect(audio.destination);voices.add(o);o.onended=()=>{voices.delete(o);o.disconnect();g.disconnect();};o.start(t);o.stop(t+.24);});};
      if(audio.state==='suspended')audio.resume().then(play).catch(()=>{});else if(audio.state==='running')play();
    }catch{}
  }
  function soundLabel(){$('sound').textContent=muted?'Sound off':'Sound on';$('sound').setAttribute('aria-pressed',String(!muted));}
  $('sound').onclick=()=>{muted=!muted;silence();soundLabel();try{localStorage.setItem('rcm-acid-escape-sound',muted?'off':'on');}catch{}if(!muted)sound('tap');};
  document.addEventListener('visibilitychange',()=>{if(document.hidden)silence();});window.addEventListener('blur',silence);
  function showDialog(kicker,content,closable=true){$('dialog-kicker').textContent=kicker;$('dialog-content').innerHTML=content;const title=$('dialog-content').querySelector('h2');if(title)title.id='dialog-title';$('close-dialog').hidden=!closable;dialog.dataset.closable=String(closable);if(!dialog.open)dialog.showModal();}
  $('close-dialog').onclick=()=>dialog.close();dialog.addEventListener('cancel',e=>{if(dialog.dataset.closable==='false')e.preventDefault();});
  function welcome(){
    const hasResume=restored&&!restored.solved.every(Boolean);
    showDialog('SIX DOORS · ONE WAY OUT',`<h2>The answer is<br>in the evidence.</h2><div class="intro-doors" aria-hidden="true">${'<i></i>'.repeat(6)}</div><p>A sealed training lab. Six blood-gas locks. Build an interpretation, carry each clue forward, and watch for a final sample that looks deceptively normal.</p><p>No countdown or lost lives. Hints and a field manual are always available. Your progress stays on this browser.</p><label for="case-select">Choose a case file</label><select id="case-select">${C.cases.map((c,i)=>`<option value="${i}">${c.name}</option>`).join('')}</select><button class="primary" id="start-case">Enter the laboratory</button>${hasResume?'<button class="secondary" id="resume-case">Resume saved case</button>':''}<p>For learners familiar with arterial blood gases. No patient data or treatment decisions.</p>`,false);
    $('start-case').onclick=()=>begin(Number($('case-select').value));if(hasResume)$('resume-case').onclick=()=>{state=restored;dialog.close();render();focusPuzzle();sound('door');};
  }
  function begin(index){state=fresh(index);restored=null;save();dialog.close();render();focusPuzzle();sound('door');}
  function focusPuzzle(){$('puzzle').focus({preventScroll:true});if(window.innerWidth<=720)$('puzzle').scrollIntoView({behavior:window.matchMedia('(prefers-reduced-motion: reduce)').matches?'instant':'smooth',block:'start'});}
  function render(){
    const n=state.room,r=C.rooms[n],s=C.sample(state.caseIndex,n),done=state.solved[n],w=C.winter(s),count=state.solved.filter(Boolean).length;
    $('case-name').textContent=C.cases[state.caseIndex].name;$('progress-text').textContent=`${count} of 6 doors unlocked`;$('score').textContent=`${score()} points`;$('progress').style.width=`${count/6*100}%`;$('note-count').textContent=count;
    $('map').innerHTML=C.rooms.map((room,i)=>`<button class="map-room ${i===n?'active ':''}${state.solved[i]?'solved':''}" data-room="${i}" ${i===n?'aria-current="step"':''} ${!state.solved[i]?'disabled':''} aria-label="${state.solved[i]?'Review':'Locked:'} room ${i+1}: ${room.name}"><span class="room-icon" aria-hidden="true">${state.solved[i]?'✓':room.icon}</span><span class="room-name">${room.short}</span><i class="door" aria-hidden="true"></i></button>`).join('');
    $('map').querySelectorAll('[data-room]').forEach(b=>b.onclick=()=>notebook(Number(b.dataset.room)));
    $('sample-tag').textContent=`SAMPLE ${s.letter}`;$('sample-title').textContent=`Sample ${s.letter} · arterial blood gas`;
    $('blood-gas').innerHTML=`<div class="reading"><span class="label">pH</span><strong>${s.ph.toFixed(2)}</strong><small>reference 7.35–7.45</small></div><div class="reading"><span class="label">PaCO₂</span><strong>${s.co2}</strong><small>mm Hg · ref. 35–45</small></div><div class="reading"><span class="label">HCO₃⁻</span><strong>${s.hco3}</strong><small>mEq/L · ref. 22–26</small></div>`;
    $('chemistry').innerHTML=`<span>Na⁺ <b>${s.sodium}</b> <small>mEq/L</small></span><span>Cl⁻ <b>${s.chloride}</b> <small>mEq/L</small></span><span>Albumin <b>4.0</b> <small>g/dL</small></span>`;
    $('sample-note').textContent=`Fictional ${n>=4?'independent teaching sample':'teaching sample'}. Chemistry bicarbonate matches the gas. Use an anion-gap reference of 12 mEq/L without potassium; real lab ranges vary.`;
    $('room-label').textContent=`ROOM ${String(n+1).padStart(2,'0')} / 06`;$('room-title').textContent=r.name;$('room-story').textContent=r.story;$('lock-state').textContent=done?'UNLOCKED':'LOCKED';$('lock-state').className='lock-state'+(done?' open':'');
    let pocket=$('pocket-evidence');if(!pocket){pocket=document.createElement('div');pocket.id='pocket-evidence';pocket.className='pocket-evidence';$('room-story').after(pocket);}pocket.innerHTML=`<b>Sample ${s.letter}</b><span>pH ${s.ph.toFixed(2)}</span><span>PaCO₂ ${s.co2} mm Hg</span><span>HCO₃⁻ ${s.hco3} mEq/L</span><span>Na⁺ ${s.sodium} mEq/L</span><span>Cl⁻ ${s.chloride} mEq/L</span>`;
    let form='';
    if(r.type==='choice')form=`<fieldset><legend>${r.question}</legend><div class="options">${r.options.map((o,i)=>`<button class="answer ${done&&i===r.answer?'correct':''}" data-answer="${i}" ${done?'disabled':''}><span class="letter" aria-hidden="true">${String.fromCharCode(65+i)}</span>${o}</button>`).join('')}</div></fieldset>`;
    if(r.type==='number')form=`<form id="answer-form"><label class="question-label" for="gap-input">${r.question}</label><div class="number-answer"><div><label for="gap-input">Anion gap · mEq/L</label><input id="gap-input" name="gap" inputmode="decimal" type="number" step="any" required ${done?`value="${C.gap(s)}" disabled`:''}></div><button class="primary" ${done?'disabled':''}>Test the lock</button></div></form>`;
    if(r.type==='range')form=`<form id="answer-form"><p class="question-label">${r.question}</p><div class="number-answer range"><div><label for="low-input">Lower · mm Hg</label><input id="low-input" name="low" inputmode="decimal" type="number" step="any" required ${done?`value="${w.low}" disabled`:''}></div><span class="range-separator">to</span><div><label for="high-input">Upper · mm Hg</label><input id="high-input" name="high" inputmode="decimal" type="number" step="any" required ${done?`value="${w.high}" disabled`:''}></div><button class="primary" ${done?'disabled':''}>Test the lock</button></div></form>`;
    if(r.type==='synthesis')form=`<form id="answer-form"><p class="question-label">${r.question}</p><label class="question-label" for="metabolic">Metabolic process</label><select id="metabolic" name="metabolic" required ${done?'disabled':''}><option value="">Choose a process</option><option value="high-gap-acidosis" ${done?'selected':''}>High-anion-gap metabolic acidosis</option><option value="normal-gap-acidosis">Normal-anion-gap metabolic acidosis</option><option value="metabolic-alkalosis">Metabolic alkalosis</option><option value="none">No metabolic disorder</option></select><label class="question-label" for="respiratory" style="margin-top:16px">Respiratory process</label><select id="respiratory" name="respiratory" required ${done?'disabled':''}><option value="">Choose a process</option><option value="respiratory-acidosis">Respiratory acidosis</option><option value="respiratory-alkalosis" ${done?'selected':''}>Respiratory alkalosis</option><option value="compensation">Appropriate compensation only</option><option value="none">No respiratory disorder</option></select><button class="primary" style="width:100%;margin-top:15px" ${done?'disabled':''}>Unlock the exit</button></form>`;
    $('question').innerHTML=form;$('feedback').textContent='';$('feedback').className='feedback';
    $('question').querySelectorAll('[data-answer]').forEach(b=>b.onclick=()=>submit(Number(b.dataset.answer),b));
    const f=$('answer-form');if(f)f.onsubmit=e=>{e.preventDefault();submit(r.type==='number'?$('gap-input').value:r.type==='range'?[$('low-input').value,$('high-input').value]:[$('metabolic').value,$('respiratory').value]);};
    $('hint').disabled=done;$('hint').textContent=state.hints[n]?'Hint revealed':'Reveal a hint';$('hint-box').hidden=!state.hints[n];$('hint-box').textContent=r.hint;
    $('unlock').hidden=!done;if(done)showUnlock();
  }
  function submit(input,button){
    const n=state.room;if(state.solved[n])return;
    if(!C.grade(state.caseIndex,n,input)){
      state.wrong[n]=Math.min(1000,state.wrong[n]+1);save();sound('wrong');if(button)button.classList.add('wrong');
      const c=C.sample(state.caseIndex,n);
      $('feedback').textContent=[`The lock holds. Compare pH ${c.ph.toFixed(2)} with the reference interval.`,`The lock holds. Ask which change lowers pH; a response can move in the opposite direction.`,`The lock holds. Add chloride and bicarbonate first, then subtract that sum from sodium.`,`The lock holds. Calculate the center of Winter’s range, then subtract and add 2. Enter the lower limit first.`,`The lock holds. Compare with the range you calculated in Room 4, not only with 35–45 mm Hg.`,`The lock holds. The normal pH does not erase the low bicarbonate, elevated gap, or unexpectedly low PaCO₂.`][n];return;
    }
    state.solved[n]=true;state.points[n]=C.points(state.wrong[n],state.hints[n]);save();render();sound(n===5?'finish':'unlock');$('feedback').className='feedback success';$('feedback').textContent=`Lock released. +${state.points[n]} points.`;$('next-room').focus({preventScroll:true});
  }
  function showUnlock(){
    const n=state.room;$('unlock').innerHTML=`<p class="eyebrow">KEY RECOVERED · ${C.clue(state.caseIndex,n)}</p><p>${C.explanation(state.caseIndex,n)}</p><button class="primary" id="next-room">${n===5?'Leave the laboratory':'Open the next door'}</button>`;
    $('next-room').onclick=()=>{if(n===5){finish();return;}state.room++;save();render();focusPuzzle();sound('door');};
  }
  $('hint').onclick=()=>{const n=state.room;if(state.solved[n]||state.hints[n])return;state.hints[n]=true;save();$('hint').textContent='Hint revealed';$('hint-box').textContent=C.rooms[n].hint;$('hint-box').hidden=false;sound('hint');};
  function notebook(only){
    const entries=C.rooms.map((r,i)=>state.solved[i]&&(only===undefined||only===i)?`<article class="notebook-entry"><h3>${i+1}. ${C.clue(state.caseIndex,i)}</h3><p>${C.explanation(state.caseIndex,i)}</p></article>`:'').join('');
    showDialog('YOUR RECOVERED CLUES',`<h2>Case notebook</h2><p>${C.cases[state.caseIndex].name} · ${score()} points</p>${entries||'<p>Your notebook is empty. Open the first lock to recover a clue.</p>'}`);
  }
  $('notebook').onclick=()=>notebook();
  $('manual').onclick=()=>showDialog('REFERENCE · AVAILABLE ANYTIME',`<h2>Field manual</h2><p>Start with the pH, then identify the process, check the gap, and compare compensation. The manual is free to use.</p><div class="formula">pH &lt; 7.35: acidemia<br>pH &gt; 7.45: alkalemia</div><div class="formula">Anion gap = Na⁺ − (Cl⁻ + HCO₃⁻)</div><p>This game uses 12 mEq/L as its anion-gap reference, excluding potassium, with albumin 4.0 g/dL. Real ranges depend on the laboratory.</p><div class="formula">Metabolic acidosis:<br>Expected PaCO₂ = 1.5 × HCO₃⁻ + 8 ± 2 mm Hg</div><p>Above that interval suggests additional respiratory acidosis; below it suggests additional respiratory alkalosis. A normal pH can coexist with opposing disorders.</p><p>PaCO₂ is arterial carbon dioxide partial pressure. HCO₃⁻ is bicarbonate. Na⁺ is sodium; Cl⁻ is chloride. The numbers are rounded, internally consistent teaching samples.</p><p>Scoring: 100 per door, minus 15 per unsuccessful attempt and 10 if its hint is revealed, with a minimum of 40. There is no speed bonus.</p><p>Sources: <a href="https://www.merckmanuals.com/professional/nephrology/acid-base-regulation-and-disorders/acid-base-disorders" target="_blank" rel="noopener">Merck Manual: Acid–Base Disorders</a>; <a href="https://hospitalhandbook.ucsf.edu/content/01-algorithm-acid-base-disorders" target="_blank" rel="noopener">UCSF Hospital Handbook: Acid–Base Algorithm</a>.</p><p>This focused game does not teach every acid–base disorder, albumin correction, delta-ratio analysis, causes, or treatment.</p>`);
  function finish(){
    best=Math.max(best,score());try{localStorage.setItem('rcm-acid-escape-best',String(best));}catch{}
    const attempts=state.wrong.reduce((s,n)=>s+n,0),hints=state.hints.filter(Boolean).length;
    showDialog('ALL SIX DOORS UNLOCKED',`<h2>You found the way out.</h2><p>You followed the evidence—and didn’t let a normal pH close the case.</p><div class="results-number">${score()}<span style="font-size:20px;color:var(--muted)"> / 600</span></div><div class="summary-grid"><div><strong>6 / 6</strong><span>Doors unlocked</span></div><div><strong>${hints}</strong><span>Hints revealed</span></div><div><strong>${attempts}</strong><span>Unsuccessful attempts</span></div></div><p>Best on this browser: ${best} · ${C.cases[state.caseIndex].name}</p><button class="primary" id="review-case">Review your deductions</button><button class="secondary" id="replay">Try another case file</button>`);
    $('review-case').onclick=()=>notebook();$('replay').onclick=welcome;
  }
  $('new-case').onclick=()=>showDialog('NEW CASE FILE',`<h2>Start a new investigation?</h2><p>Your current case will be replaced only when you enter the laboratory. Your best score stays saved.</p><button class="primary" id="choose-new">Choose a case file</button>`);
  // Dialog actions are delegated so the confirmation remains keyboard accessible.
  $('dialog-content').addEventListener('click',e=>{if(e.target.id==='choose-new'){restored=state;welcome();}});
  soundLabel();render();welcome();
})();
