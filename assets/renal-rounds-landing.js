/* RCM landing composition: case setting, snapshot, action and verified count move together. */
(function(){'use strict';
var host=document.querySelector('.rl-explorer');if(!host)return;
var data=JSON.parse(document.getElementById('rl-data').textContent),active=0,paused=false,hover=false,focus=false,tileHover=false,tileFocus=false,elapsed=0,last=0,frame=0,visible=true;
var reduce=matchMedia('(prefers-reduced-motion:reduce)'),pause=document.getElementById('rl-pause'),progress=document.querySelector('.rl-progress i'),numbers=new Map();
function still(){return reduce.matches||['dim','epaper'].includes(document.documentElement.dataset.shade)||document.documentElement.dataset.motion==='off'||document.querySelector('.rr-hero').classList.contains('rcm-fx-still');}

var deck=document.querySelector('.rrd'),snapshot=document.createElement('div');
if(deck){
 snapshot.className='rl-board';snapshot.setAttribute('role','region');snapshot.setAttribute('aria-label','Featured case for the selected setting');
 snapshot.innerHTML='<div class="rl-board-top"><span>THE ROUNDS BOARD · CASE SNAPSHOT</span><span id="rl-board-setting"></span></div><h2 id="rl-board-title"></h2><div class="rl-facts"></div><p class="rl-path"><a class="rl-selected-link" id="rl-board-open">Open the full case →</a></p><p class="rl-board-note">Fictional observations for discussion. Open the case for clinical context and sources.</p>';
 deck.before(snapshot);
 var ward=data.find(function(d){return d.key==='ward'});
 if(ward){ward.slug=deck.querySelector('.rrd-open').getAttribute('href').split('/').pop();ward.title=deck.querySelector('.rrd-title').textContent;}
}
function count(tile){var n=tile.querySelector('.rl-number'),total=+n.dataset.total,old=numbers.get(n);if(old)cancelAnimationFrame(old);if(still()||document.hidden){n.textContent=total;return;}n.textContent='0';var start;
 function tick(t){if(start===undefined)start=t;var f=Math.min(1,(t-start)/900);n.textContent=Math.floor(total*(1-Math.pow(1-f,3)));if(f<1)numbers.set(n,requestAnimationFrame(tick));else numbers.delete(n);}numbers.set(n,requestAnimationFrame(tick));}
function finish(){numbers.forEach(function(f,n){cancelAnimationFrame(f);n.textContent=n.dataset.total;});numbers.clear();}
function render(announce){var d=data[active];if(deck){deck.hidden=d.key!=='ward';snapshot.hidden=d.key==='ward';document.getElementById('rl-board-open').href='/clinical-reasoning/'+d.slug;document.dispatchEvent(new CustomEvent('rl-setting',{detail:d.key}));}document.getElementById('rl-category').textContent=d.label;document.getElementById('rl-description').textContent=d.description;var bs=document.getElementById('rl-board-setting');if(bs){bs.textContent=d.label;document.getElementById('rl-board-title').textContent=d.title;}document.getElementById('rl-selected-link').href='/clinical-reasoning/'+d.slug;
 var facts=document.querySelector('.rl-facts');if(facts){facts.replaceChildren();}if(facts)d.facts.forEach(function(pair){var box=document.createElement('div'),label=document.createElement('span'),value=document.createElement('strong');label.textContent=pair[0];value.textContent=pair[1];box.append(label,value);facts.append(box);});
 document.querySelectorAll('.rl-tile').forEach(function(t){t.classList.toggle('rl-highlight',t.dataset.category===d.key);if(t.dataset.category===d.key)count(t);});if(announce)document.getElementById('rl-status').textContent=d.label+' selected. Featured case: '+d.title;}
function move(delta){active=(active+delta+data.length)%data.length;elapsed=0;render(true);sync();}
document.getElementById('rl-prev').addEventListener('click',function(){move(-1)});document.getElementById('rl-next').addEventListener('click',function(){move(1)});
function pauseLabel(){pause.textContent=paused?'Resume':'Pause';pause.setAttribute('aria-pressed',String(paused));}
pause.addEventListener('click',function(){paused=!paused;pauseLabel();sync();});
var hero=document.querySelector('.rr-hero');hero.addEventListener('mouseenter',function(){hover=true;sync()});hero.addEventListener('mouseleave',function(){hover=false;sync()});hero.addEventListener('focusin',function(){focus=true;sync()});hero.addEventListener('focusout',function(){setTimeout(function(){focus=hero.contains(document.activeElement);sync()},0)});
function running(){return !paused&&!hover&&!focus&&!tileHover&&!tileFocus&&!document.hidden&&!still()&&visible;}
function sync(){cancelAnimationFrame(frame);frame=0;last=0;document.dispatchEvent(new CustomEvent('rl-motion',{detail:{paused:paused,running:running()}}));if(running())frame=requestAnimationFrame(animate);else finish();}
function animate(t){frame=0;if(!running())return;if(last){elapsed+=Math.min(t-last,100);if(elapsed>=6500){elapsed=0;active=(active+1)%data.length;render(false);}}last=t;progress.style.width=(elapsed/65)+'%';frame=requestAnimationFrame(animate);}
document.addEventListener('visibilitychange',sync);reduce.addEventListener('change',sync);new MutationObserver(sync).observe(document.documentElement,{attributes:true,attributeFilter:['data-shade','data-motion']});new MutationObserver(sync).observe(hero,{attributes:true,attributeFilter:['class']});new IntersectionObserver(function(e){visible=e[0].isIntersecting;sync()},{threshold:.05}).observe(hero);
document.addEventListener('rl-toggle',function(){paused=!paused;pauseLabel();sync()});
document.querySelectorAll('.rl-tile').forEach(function(tile){tile.addEventListener('mouseenter',function(){tileHover=true;sync();count(tile)});tile.addEventListener('mouseleave',function(){tileHover=false;sync()});tile.addEventListener('focus',function(){tileFocus=true;sync();count(tile)});tile.addEventListener('blur',function(){tileFocus=false;sync()});tile.addEventListener('click',function(){active=data.findIndex(function(d){return d.key===tile.dataset.category});elapsed=0;render(true);sync();var sel=document.getElementById('rr-setting');sel.value=tile.dataset.category;sel.dispatchEvent(new Event('change'));});});
var tabs=Array.from(document.querySelectorAll('.rl-role-tabs button'));
function role(index,focusTab){tabs.forEach(function(t,j){var selected=index===j;t.setAttribute('aria-selected',String(selected));t.tabIndex=selected?0:-1;document.getElementById('rl-panel-'+t.dataset.role).hidden=!selected;});if(focusTab)tabs[index].focus();}
tabs.forEach(function(t,i){t.addEventListener('click',function(){role(i,false)});t.addEventListener('keydown',function(e){var next;if(e.key==='ArrowRight')next=(i+1)%tabs.length;if(e.key==='ArrowLeft')next=(i+tabs.length-1)%tabs.length;if(e.key==='Home')next=0;if(e.key==='End')next=tabs.length-1;if(next!==undefined){e.preventDefault();role(next,true)}})});var want=new URLSearchParams(location.search).get('for'),start=Math.max(0,tabs.findIndex(function(t){return t.dataset.role===want}));role(start,false);
render(false);pauseLabel();sync();
}());

/* Shared RCM hero light and particle enhancement. */
(()=>{if(document.querySelector("script[data-rcm-hero-effects]"))return;const s=document.createElement("script");s.src="/assets/rcm-hero-effects.js?v=159f8daeda";s.dataset.rcmHeroEffects="";document.head.append(s);})();
