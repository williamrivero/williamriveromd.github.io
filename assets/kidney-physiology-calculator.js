/* Adult CKD-EPI 2021 creatinine estimate; teaching volumes remain indexed. */
(function(){
'use strict';
function calculateEgfr({creatinine,unit,age,sex}){
  if(!Number.isFinite(age)||age<18||age>110||!Number.isInteger(age))throw new Error('Enter a whole-number age from 18 to 110.');
  if(!Number.isFinite(creatinine)||creatinine<=0)throw new Error('Enter a positive creatinine result, or select the fictional teaching example.');
  if(!['mgdl','umol'].includes(unit))throw new Error('Select a supported creatinine unit.');
  if(!['m','f'].includes(sex))throw new Error('Select the sex used by the equation.');
  const scr=unit==='umol'?creatinine/88.4:creatinine;
  const female=sex==='f',k=female?.7:.9,a=female?-.241:-.302,r=scr/k;
  const value=142*Math.min(r,1)**a*Math.max(r,1)**-1.2*.9938**age*(female?1.012:1);
  if(!Number.isFinite(value)||value<=0)throw new Error('This input could not produce a valid estimate. Check the creatinine result and units.');
  return value;
}
function teachingVolume(rate,elapsedMs){return rate*Math.max(0,elapsedMs)/60000;}
if(typeof module!=='undefined'&&module.exports){module.exports={calculateEgfr,teachingVolume};return;}
const section=document.getElementById('egfr');if(!section)return;
const $=q=>section.querySelector(q),form=$('.egfr-form'),demo=$('#egfr-demo'),msg=$('.egfr-msg'),result=$('.egfr-result'),live=$('.egfr-live-panel');
let start=0,rate=0,timer=null;
const controls=['#egfr-scr','#egfr-unit','#egfr-age','#egfr-sex'].map($);
function clearResult(){if(timer)clearInterval(timer);timer=null;result.hidden=true;live.hidden=true;msg.textContent='';}
function syncDemo(){controls.forEach(el=>el.disabled=demo.checked);clearResult();}
demo.addEventListener('change',syncDemo);
controls.forEach(el=>{el.addEventListener('input',clearResult);el.addEventListener('change',clearResult);});
function tick(){
 const ms=performance.now()-start,s=Math.floor(ms/1000);
 $('.egfr-filtered').textContent=Math.round(teachingVolume(rate,ms)).toLocaleString('en-US');
 $('.egfr-elapsed').textContent=Math.floor(s/60)+':'+String(s%60).padStart(2,'0');
}
form.addEventListener('submit',event=>{
 event.preventDefault();clearResult();
 try{rate=demo.checked?100:calculateEgfr({creatinine:Number($('#egfr-scr').value),unit:$('#egfr-unit').value,age:Number($('#egfr-age').value),sex:$('#egfr-sex').value});}
 catch(error){msg.textContent=error.message;return;}
 $('.egfr-gfr-num').textContent=(Math.round(rate*10)/10).toLocaleString('en-US',{maximumFractionDigits:1});
 $('.egfr-result-kind').textContent=demo.checked?'Fictional teaching example — not your kidney function':'Estimated adult GFR — requires clinical interpretation';
 $('.egfr-meaning').textContent='The rate is indexed to 1.73 m² of body surface area. It does not measure nephron number or establish a diagnosis by itself.';
 $('.egfr-daily').textContent='At a constant rate, this equals about '+(rate*1.44).toFixed(1)+' L of filtrate per day per 1.73 m².';
 const arc=$('.egfr-dial-arc');arc.style.strokeDashoffset=100-Math.max(0,Math.min(1,rate/120))*100;arc.style.stroke='#8bd1c8';
 result.hidden=false;live.hidden=false;start=performance.now();tick();timer=setInterval(tick,1000);
 result.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth',block:'center'});
});
document.addEventListener('visibilitychange',()=>{if(document.hidden){if(timer)clearInterval(timer);timer=null;}else if(!live.hidden){tick();timer=setInterval(tick,1000);}});
// Reference links open the containing disclosure before browser anchor navigation.
document.querySelectorAll('a.kp-cite[href^="#kp-ref-"]').forEach(link=>link.addEventListener('click',()=>{
 const target=document.getElementById(link.hash.slice(1)),details=target?.closest('details');if(details)details.open=true;
}));
syncDemo();
})();
