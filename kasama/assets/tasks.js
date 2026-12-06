/* Kasama tasks. Each task: KASAMA_TASKS[id].mount(el, ctx) -> {destroy()}.
   ctx = {mode:'now'|'then', reduced, resolver, announce, sound, K}. A task calls resolver.attempt() on every try and
   dispatches 'kasama:taskdone' on el when it is finished. mode 'then' always succeeds. */
(function(root){
  'use strict';
  const T={};
  function mk(tag,cls,text){ const e=document.createElement(tag); if(cls) e.className=cls; if(text!==undefined) e.textContent=text; return e; }
  function btn(text,cls){ const b=mk('button',cls||'tbtn',text); b.type='button'; return b; }
  function base(el,c){
    const timers=[],offs=[];let finished=false;
    return {
      timers:timers,
      later:function(fn,ms){ const t=setTimeout(fn,ms*c.K); timers.push(t); return t; },
      on:function(target,type,fn,o){ target.addEventListener(type,fn,o); offs.push(function(){ target.removeEventListener(type,fn,o); }); },
      finish:function(){ if(finished) return; finished=true; el.dispatchEvent(new CustomEvent('kasama:taskdone')); },
      isDone:function(){ return finished; },
      destroy:function(){ timers.forEach(clearTimeout); offs.forEach(function(f){ f(); }); }
    };
  }
  function status(el){ const p=mk('p','tstat'); p.setAttribute('role','status'); el.appendChild(p); return p; }

  // The hand that enters the panel: older hand (chapters 1 to 8), younger hand with a wristwatch (9 and 10).
  T.hand=function(young){
    const wrinkle=young?'':'<path d="M50 92q8-5 15 1M70 100q7-4 13 1" stroke-width="1.8"/>';
    const watch=young?'<rect x="22" y="94" width="14" height="22" rx="4" transform="rotate(-38 29 105)" fill="#FAF7F0"/><circle cx="29" cy="105" r="2.2" fill="currentColor"/>':'';
    return '<svg viewBox="0 0 120 130" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">'+
      '<path d="M6 126C20 106 34 92 46 84L58 46Q60 38 67 40Q74 42 72 50L66 72Q84 68 92 78Q100 90 90 102L62 124" fill="#FAF7F0"/>'+wrinkle+watch+'</svg>';
  };

  T.glass={attempts:4,mount:function(el,c){
    const B=base(el,c),then=c.mode==='then';
    el.innerHTML='<div class="glassvis" aria-hidden="true"><div class="gl"><div class="water"></div></div></div>';
    const water=el.querySelector('.water'),stat=status(el),b=btn(then?'Pour the water':'Take a sip');
    const lines=['Still dry.','Your mouth is still dry.','A little less water. The same dry mouth.','Empty. Still dry.'];
    let level=then?0:1,n=0;
    function set(){ water.style.setProperty('--lv',level); }
    set();el.appendChild(b);
    B.on(b,'click',function(){
      if(B.isDone()) return;
      if(then){ level=1;set();c.sound('pour');stat.textContent='The glass is full.';B.finish();return; }
      level=Math.max(0.12,level-0.25);set();c.sound('sip');B.later(function(){ c.sound('glass'); },250);
      stat.textContent=lines[Math.min(n,3)];n++;
      if(c.resolver.attempt()) B.finish();
    });
    return B;
  }};

  T.pills={attempts:4,mount:function(el,c){
    const B=base(el,c),days=['Mon','Tue','Wed','Thu','Fri','Sat','Sun'];
    const row=mk('div','pillrow');row.setAttribute('role','group');row.setAttribute('aria-label','Pill box lids');
    const stat=status(el);let off=0;const bs=[];
    days.forEach(function(){ const b=btn('','lidbtn');bs.push(b);row.appendChild(b); });
    function label(){ bs.forEach(function(b,i){ b.textContent=days[(i+off)%7]; }); }
    function shuffle(){ off=(off+1+Math.floor(Math.random()*5))%7;label(); }
    label();el.insertBefore(row,stat);
    bs.forEach(function(b){
      B.on(b,'click',function(){
        if(B.isDone()) return;
        c.sound('rattle');shuffle();stat.textContent='The labels look different now. Is this today?';
        if(c.resolver.attempt()){ c.sound('lid');B.finish(); }
      });
      if(!c.reduced) B.on(b,'pointerenter',function(e){ if(e.pointerType==='mouse'&&!B.isDone()) shuffle(); });
    });
    return B;
  }};

  T.scale={attempts:3,mount:function(el,c){
    const B=base(el,c);
    el.innerHTML='<svg class="dial" viewBox="0 0 200 110" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"><path d="M20 100A80 80 0 0 1 180 100"/><path d="M34 70l8 5M64 40l5 8M100 28v10M136 40l-5 8M166 70l-8 5" stroke-width="2"/><g class="needle"><path d="M100 100L100 38"/><circle cx="100" cy="100" r="5" fill="currentColor"/></g></svg>';
    const needle=el.querySelector('.needle'),stat=status(el),b=btn('Step on the scale');
    const rest=[-14,22,-4],say=['The dial swings and settles.','Again. It settles somewhere else.','It settles. Nobody says what it means.'];
    let n=0;
    needle.style.transformOrigin='100px 100px';needle.style.transformBox='view-box';
    el.appendChild(b);
    B.on(b,'click',function(){
      if(B.isDone()) return;
      c.sound('scale');
      if(c.reduced) needle.style.transform='rotate('+rest[n%3]+'deg)';
      else{ needle.style.transition='transform '+(0.5*c.K)+'s ease-in-out';needle.style.transform='rotate('+(rest[n%3]>0?-30:36)+'deg)';
        B.later(function(){ needle.style.transform='rotate('+rest[n%3]+'deg)'; },500); }
      stat.textContent=say[Math.min(n,2)];n++;
      if(c.resolver.attempt()) B.finish();
    });
    return B;
  }};

  T.cook={attempts:3,mount:function(el,c){
    const B=base(el,c),steps=[['Chop the onions','chop'],['Stir the pot','sizzle'],['Taste the soup','sizzle']];
    const ol=mk('ol','steps');steps.forEach(function(s){ ol.appendChild(mk('li','',s[0])); });
    el.appendChild(ol);const stat=status(el);let i=0;const b=btn(steps[0][0]);el.appendChild(b);
    B.on(b,'click',function(){
      if(B.isDone()) return;
      c.sound(steps[i][1]);ol.children[i].classList.add('ok');stat.textContent=steps[i][0]+'. Done.';i++;
      if(i>=steps.length){ b.disabled=true;B.finish(); } else b.textContent=steps[i][0];
    });
    return B;
  }};

  T.ride={attempts:3,mount:function(el,c){
    const B=base(el,c),row=mk('div','seats');row.setAttribute('aria-hidden','true');
    for(let i=0;i<4;i++) row.appendChild(mk('span','seat'+(i===0?' on':'')));
    el.appendChild(row);const stat=status(el),b=btn('Pass it to the next hand');el.appendChild(b);let n=0;
    B.on(b,'click',function(){
      if(B.isDone()) return;
      n++;c.sound('coins');[].forEach.call(row.children,function(s,i){ s.classList.toggle('on',i===Math.min(n,3)); });
      stat.textContent='The fare moves along. Hand to hand.';
      if(c.resolver.attempt()) B.finish();
    });
    return B;
  }};

  T.clock={attempts:5,mount:function(el,c){
    const B=base(el,c);
    el.innerHTML='<svg class="clockvis" viewBox="0 0 120 120" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"><circle cx="60" cy="60" r="52"/><path d="M60 14v8M60 98v8M14 60h8M98 60h8" stroke-width="2.5"/><g class="chand"><path d="M60 60V26"/></g><circle cx="60" cy="60" r="4" fill="currentColor"/></svg>';
    const hand=el.querySelector('.chand'),stat=status(el),b=btn('Tap to move the hands along');
    const say=['The hand moved. Hardly.','Barely a minute.','Still the same hour.','The clock is in no hurry.','Time passes anyway.'];
    let a=0,n=0;hand.style.transformOrigin='60px 60px';hand.style.transformBox='view-box';
    if(!c.reduced) hand.style.transition='transform '+(0.4*c.K)+'s ease';
    el.appendChild(b);
    B.on(b,'click',function(){
      if(B.isDone()) return;
      c.sound('tick');a+=3;hand.style.transform='rotate('+a+'deg)';stat.textContent=say[Math.min(n,4)];n++;
      if(c.resolver.attempt()) B.finish();
    });
    return B;
  }};

  function crossword(el,c,fade){
    const B=base(el,c),word=['G','U','R','O'],row=mk('div','xw');row.setAttribute('aria-hidden','true');
    word.forEach(function(){ row.appendChild(mk('span','xc')); });
    el.appendChild(row);const stat=status(el),b=btn('Write the letter '+word[0]);el.appendChild(b);let n=0;
    B.on(b,'click',function(){
      if(B.isDone()) return;
      c.sound('pencil');row.children[n].textContent=word[n];
      if(fade&&n>0){
        const keep=n;
        B.later(function(){ for(let i=0;i<keep;i++){ row.children[i].classList.add('faded'); if(c.reduced) row.children[i].textContent=''; } },600);
        stat.textContent='The letters you wrote have faded.';
      }else stat.textContent=fade?'One letter, in the grid.':'The letter stays where you put it.';
      n++;if(n<word.length) b.textContent='Write the letter '+word[n];
      if(c.resolver.attempt()) B.finish();
    });
    return B;
  }
  T.crossword={attempts:4,mount:function(el,c){ return crossword(el,c,true); }};
  T.wait={attempts:4,mount:function(el,c){ return crossword(el,c,false); }};

  T.call={attempts:3,mount:function(el,c){
    const B=base(el,c),track=mk('div','calltrack'),b=btn('Call button','callbtn');
    track.appendChild(b);el.appendChild(track);const stat=status(el);
    const offs=[-64,60,-34],say=['The button slides away from your finger.','You reach again. It slides away again.','Before you reach it, a nurse is at your chair.'];let n=0;
    if(!c.reduced) b.style.transition='transform '+(0.35*c.K)+'s ease';
    B.on(b,'click',function(){
      if(B.isDone()) return;
      c.sound('bell');
      const done=c.resolver.attempt();
      if(!c.reduced) b.style.transform='translateX('+offs[Math.min(n,2)]+'px)';
      else b.textContent=n===0?'Reaching…':'Still reaching…';
      stat.textContent=say[Math.min(n,2)];n++;
      if(done){ b.style.transform='translateX(0)';b.textContent='Nurse is here';B.later(function(){ c.sound('step'); },300);B.finish(); }
    });
    return B;
  }};

  T.stairs={attempts:5,mount:function(el,c){
    const B=base(el,c),then=c.mode==='then',need=then?[1,1,1]:[1,2,3];
    const vis=mk('div','stairvis');vis.setAttribute('aria-hidden','true');
    need.forEach(function(){ vis.appendChild(mk('span','stair')); });
    el.appendChild(vis);const stat=status(el),b=btn('Climb a step');el.appendChild(b);
    let step=0,taps=0;
    function paint(){ [].forEach.call(vis.children,function(s,i){ s.classList.toggle('on',i<step); }); }
    B.on(b,'click',function(){
      if(B.isDone()) return;
      c.sound('step');taps++;
      if(taps>=need[step]){ step++;taps=0; }
      if(then){ paint();stat.textContent='Step '+step+' of 3. One tap.';if(step>=3){ b.disabled=true;B.finish(); } return; }
      const done=c.resolver.attempt();
      if(done){ step=3; }
      paint();
      stat.textContent=done?'The top.':(taps===0?'Step '+step+' of 3. The next one needs more taps.':'Step '+(step+1)+' of 3. '+(need[step]-taps)+' more.');
      if(done) B.finish();
    });
    return B;
  }};

  T.mark={attempts:3,mount:function(el,c){
    const B=base(el,c),steps=[['Fill the bottle','water'],['Mark the day on the bottle','pencil'],['Sort the pills into the box','rattle']];
    const ol=mk('ol','steps');steps.forEach(function(s){ ol.appendChild(mk('li','',s[0])); });
    el.appendChild(ol);const stat=status(el);let i=0;const b=btn(steps[0][0]);el.appendChild(b);
    B.on(b,'click',function(){
      if(B.isDone()) return;
      c.sound(steps[i][1]);ol.children[i].classList.add('ok');stat.textContent=steps[i][0]+'. It works, just as it should.';i++;
      if(i<steps.length) b.textContent=steps[i][0];
      if(c.resolver.attempt()){ b.disabled=true;B.finish(); }
    });
    return B;
  }};

  T.pile={attempts:4,mount:function(el,c){
    const B=base(el,c),items=['Find the fare','A message from work','Pack the baon','Fill in the scale log','A call from school','Another message'];
    const ul=mk('ul','pile');el.appendChild(ul);const stat=status(el);let shown=0;
    function add(){
      if(shown>=items.length||B.isDone()) return;
      const li=mk('li'),b=btn(items[shown],'pitem');
      B.on(b,'click',function(){
        if(B.isDone()||li.classList.contains('gone')) return;
        li.classList.add('gone');b.disabled=true;c.sound('coins');
        stat.textContent='One thing cleared. Another is waiting.';
        if(c.resolver.attempt()){
          [].forEach.call(ul.querySelectorAll('li:not(.gone)'),function(x){ x.classList.add('setdown'); });
          stat.textContent='Some things are set down for you.';B.finish();
        }
      });
      li.appendChild(b);ul.appendChild(li);shown++;
      if(shown===2) c.sound('buzz');
    }
    if(c.reduced){ while(shown<items.length) add(); }
    else{ add();add();const iv=setInterval(function(){ if(shown>=items.length||B.isDone()){ clearInterval(iv);return; } add(); },700*c.K);B.timers.push(iv); }
    return B;
  }};

  T.hold={attempts:3,mount:function(el,c){
    const B=base(el,c),need=Math.max(120,1200*c.K);
    const b=btn('Press and hold','holdbtn'),bar=mk('span','holdbar');bar.setAttribute('aria-hidden','true');b.appendChild(bar);
    const alt=btn('Steady her without holding','tbtn alt');
    el.appendChild(b);el.appendChild(alt);const stat=status(el);
    let t0=0,timer=null;
    function reset(){ bar.style.transition='none';bar.style.transform='scaleX(0)'; }
    function down(){
      if(B.isDone()||t0) return;
      t0=Date.now();c.sound('hold');
      bar.style.transition=c.reduced?'none':'transform '+need+'ms linear';bar.style.transform='scaleX(1)';
      timer=setTimeout(function(){ if(!t0) return; t0=0;stat.textContent='Your hand stays near her back.';if(c.reduced) bar.style.transform='scaleX(1)';B.finish(); },need);B.timers.push(timer);
    }
    function up(){
      if(!t0||B.isDone()){ t0=0;return; }
      t0=0;clearTimeout(timer);reset();stat.textContent='Hold a little longer.';
      if(c.resolver.attempt()) B.finish();
    }
    B.on(b,'pointerdown',function(e){ e.preventDefault();down(); });
    B.on(b,'pointerup',up);B.on(b,'pointercancel',up);B.on(b,'pointerleave',up);B.on(b,'blur',up);
    B.on(b,'keydown',function(e){ if(e.key===' '||e.key==='Enter'){ e.preventDefault();if(!e.repeat) down(); } });
    B.on(b,'keyup',function(e){ if(e.key===' '||e.key==='Enter'){ e.preventDefault();up(); } });
    B.on(b,'click',function(e){ e.preventDefault(); });
    B.on(alt,'click',function(){ if(B.isDone()) return;stat.textContent='Your hand stays near her back.';B.finish(); });
    return B;
  }};

  root.KASAMA_TASKS=T;
})(typeof window!=='undefined'?window:globalThis);
