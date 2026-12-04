/* JS-only, once-per-session greeting. No focus or scroll changes. */
(function(){
  'use strict';
  var root=document.documentElement;
  var reduced=window.matchMedia('(prefers-reduced-motion: reduce)');
  function quiet(){return reduced.matches || /^(epaper|e-paper)$/.test(root.getAttribute('data-shade')||'');}
  if(quiet())return;
  try{if(sessionStorage.getItem('rcm-why-free-thanks-v1'))return;sessionStorage.setItem('rcm-why-free-thanks-v1','1');}catch(e){return;}
  var layer=document.createElement('div');
  layer.className='letter-thanks';layer.setAttribute('aria-hidden','true');
  layer.innerHTML='<div class="letter-thanks-inner"><p class="letter-thanks-title"><em class="rcm-type"><span class="rcm-type-ghost">Thank you.</span><span class="rcm-type-live" aria-hidden="true"></span></em></p><p class="letter-thanks-sub">For reading, for sharing, for trusting this work.</p></div>';
  document.body.appendChild(layer);
  root.classList.add('letter-reveal-ready');
  var status=document.createElement('div');status.className='letter-thanks-status';status.setAttribute('role','status');status.setAttribute('aria-live','polite');status.setAttribute('aria-atomic','true');document.body.appendChild(status);
  var timers=[],done=false;
  function later(fn,ms){timers.push(setTimeout(fn,ms));}
  later(function(){status.textContent='Thank you. For reading, for sharing, for trusting this work.';},50);
  function finish(){if(done)return;done=true;timers.forEach(clearTimeout);root.classList.remove('letter-reveal-ready','letter-reveal-play');layer.remove();document.removeEventListener('keydown',finish,true);document.removeEventListener('click',skipClick,true);window.removeEventListener('beforeprint',finish);reduced.removeEventListener('change',preference);observer.disconnect();}
  function preference(){if(quiet())finish();}
  var observer=new MutationObserver(preference);observer.observe(root,{attributes:true,attributeFilter:['data-shade']});
  reduced.addEventListener('change',preference);
  document.addEventListener('keydown',finish,true);window.addEventListener('beforeprint',finish);
  function skipClick(e){e.preventDefault();e.stopPropagation();finish();}
  document.addEventListener('click',skipClick,true);
  var em=layer.querySelector('.rcm-type'),ghost=em.querySelector('.rcm-type-ghost'),live=em.querySelector('.rcm-type-live');
  var text=ghost.textContent,i=0,node=document.createTextNode('');live.appendChild(node);em.classList.add('is-typing');
  // Same initial delay, character cadence, randomness and cursor as index.html.
  function step(){
    node.data=text.slice(0,++i);
    if(i<text.length){var c=text.charAt(i-1);later(step,(c===' '?140:60)+Math.random()*50);}
    else later(function(){em.classList.add('is-done');layer.classList.add('has-sub');later(function(){root.classList.add('letter-reveal-play');layer.classList.add('is-leaving');later(finish,1500);},2250);},450);
  }
  later(step,650);
})();
