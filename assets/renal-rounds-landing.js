/* RCM landing composition: case setting, snapshot, action and verified count move together. */
(function(){'use strict';
var host=document.querySelector('.rl-explorer');if(!host)return;
var data=JSON.parse(document.getElementById('rl-data').textContent),active=0,paused=false,hover=false,focus=false,tileHover=false,tileFocus=false,elapsed=0,last=0,frame;
var reduce=matchMedia('(prefers-reduced-motion:reduce)'),pause=document.getElementById('rl-pause'),progress=document.querySelector('.rl-progress i'),numbers=new Map();
function still(){return reduce.matches||['dim','epaper'].indexOf(document.documentElement.dataset.shade)>=0;}
function count(tile){var n=tile.querySelector('.rl-number'),total=+n.dataset.total,old=numbers.get(n);if(old)cancelAnimationFrame(old);if(still()||document.hidden){n.textContent=total;return;}n.textContent='0';var start;
 function tick(t){if(start===undefined)start=t;var f=Math.min(1,(t-start)/900);n.textContent=Math.floor(total*(1-Math.pow(1-f,3)));if(f<1)numbers.set(n,requestAnimationFrame(tick));else numbers.delete(n);}numbers.set(n,requestAnimationFrame(tick));}
function finish(){numbers.forEach(function(f,n){cancelAnimationFrame(f);n.textContent=n.dataset.total;});numbers.clear();}
function render(announce){var d=data[active];document.getElementById('rl-category').textContent=d.label;document.getElementById('rl-description').textContent=d.description;var bs=document.getElementById('rl-board-setting');if(bs){bs.textContent=d.label;document.getElementById('rl-board-title').textContent=d.title;}document.getElementById('rl-selected-link').href='/clinical-reasoning/'+d.slug;
 var facts=document.querySelector('.rl-facts');if(facts){facts.replaceChildren();}if(facts)d.facts.forEach(function(pair){var box=document.createElement('div'),label=document.createElement('span'),value=document.createElement('strong');label.textContent=pair[0];value.textContent=pair[1];box.append(label,value);facts.append(box);});
 document.querySelectorAll('.rl-tile').forEach(function(t){t.classList.toggle('rl-highlight',t.dataset.category===d.key);if(t.dataset.category===d.key)count(t);});if(announce)document.getElementById('rl-status').textContent=d.label+' selected. Featured case: '+d.title;}
function move(delta){active=(active+delta+data.length)%data.length;elapsed=0;render(true);}
document.getElementById('rl-prev').addEventListener('click',function(){move(-1)});document.getElementById('rl-next').addEventListener('click',function(){move(1)});
function pauseLabel(){pause.textContent=paused?'Resume':'Pause';pause.setAttribute('aria-pressed',String(paused));}
pause.addEventListener('click',function(){paused=!paused;pauseLabel();});
var hero=document.querySelector('.rr-hero');hero.addEventListener('mouseenter',function(){hover=true});hero.addEventListener('mouseleave',function(){hover=false});hero.addEventListener('focusin',function(){focus=true});hero.addEventListener('focusout',function(){setTimeout(function(){focus=hero.contains(document.activeElement)},0)});
function animate(t){if(last&&!paused&&!hover&&!focus&&!tileHover&&!tileFocus&&!document.hidden&&!still()){elapsed+=Math.min(t-last,100);if(elapsed>=6500){elapsed=0;active=(active+1)%data.length;render(false);}}last=t;progress.style.width=(still()?100:elapsed/65)+'%';frame=requestAnimationFrame(animate);}
document.addEventListener('visibilitychange',function(){last=0;if(document.hidden)finish();});reduce.addEventListener('change',function(){if(reduce.matches)finish();});new MutationObserver(function(){if(still())finish();}).observe(document.documentElement,{attributes:true,attributeFilter:['data-shade']});
document.querySelectorAll('.rl-tile').forEach(function(tile){tile.addEventListener('mouseenter',function(){tileHover=true;count(tile)});tile.addEventListener('mouseleave',function(){tileHover=false});tile.addEventListener('focus',function(){tileFocus=true;count(tile)});tile.addEventListener('blur',function(){tileFocus=false});tile.addEventListener('click',function(){var sel=document.getElementById('rr-setting');sel.value=tile.dataset.category;sel.dispatchEvent(new Event('change'));});});
var tabs=Array.from(document.querySelectorAll('.rl-role-tabs button'));
function role(index,focusTab){tabs.forEach(function(t,j){var selected=index===j;t.setAttribute('aria-selected',String(selected));t.tabIndex=selected?0:-1;document.getElementById('rl-panel-'+t.dataset.role).hidden=!selected;});if(focusTab)tabs[index].focus();}
tabs.forEach(function(t,i){t.addEventListener('click',function(){role(i,false)});t.addEventListener('keydown',function(e){var next;if(e.key==='ArrowRight')next=(i+1)%tabs.length;if(e.key==='ArrowLeft')next=(i+tabs.length-1)%tabs.length;if(e.key==='Home')next=0;if(e.key==='End')next=tabs.length-1;if(next!==undefined){e.preventDefault();role(next,true)}})});var want=new URLSearchParams(location.search).get('for'),start=Math.max(0,tabs.findIndex(function(t){return t.dataset.role===want}));role(start,false);
render(false);pauseLabel();frame=requestAnimationFrame(animate);
}());

/* Shared RCM hero light and particle enhancement. */
(()=>{if(document.querySelector("script[data-rcm-hero-effects]"))return;const s=document.createElement("script");s.src="/assets/rcm-hero-effects.js?v=5-scheduler";s.dataset.rcmHeroEffects="";document.head.append(s);})();
