/* Teaching schematics: qualitative routes, not anatomical scale or measured rates. */
(()=>{'use strict';
const NS='http://www.w3.org/2000/svg',root=document.documentElement,reduced=matchMedia('(prefers-reduced-motion: reduce)'),scenes=[];
const el=(name,attrs={},text)=>{const n=document.createElementNS(NS,name);Object.entries(attrs).forEach(([k,v])=>n.setAttribute(k,v));if(text)n.textContent=text;return n;};
function scene(host,title,description,height=240){
 const figure=document.createElement('figure');figure.className='learning-diagram';
 const svg=el('svg',{viewBox:`0 0 520 ${height}`,role:'img','aria-label':title+'. '+description});
 svg.append(el('title',{},title),el('desc',{},description));figure.append(svg);
 const caption=document.createElement('figcaption');caption.textContent='Simplified view · movement shows direction, not speed or amount';figure.append(caption);host.append(figure);
 const state={host,svg,tracks:[],visible:false};scenes.push(state);return state;
}
function label(s,x,y,text,cls=''){s.svg.append(el('text',{x,y,class:cls},text));}
function line(s,d,cls='route'){const p=el('path',{d,class:cls});s.svg.append(p);return p;}
function particles(s,d,kind='water',count=4){
 const route=line(s,d,'motion-route');const length=route.getTotalLength();
 for(let i=0;i<count;i++){
  const dot=kind==='cell'?el('ellipse',{rx:7,ry:4,class:'molecule cell'}):kind==='protein'?el('rect',{width:9,height:9,rx:2,class:'molecule protein'}):el('circle',{r:kind==='signal'?4:3,class:'molecule '+kind});
  s.svg.append(dot);s.tracks.push({route,length,dot,phase:i/count,period:kind==='signal'?6000:7800});
 }
}
function arrow(s,x,y,down=true){line(s,`M${x-5} ${y+(down?-6:6)}L${x} ${y}l5 ${down?-6:6}`,'direction');}
function lanes(s,upper,lower){
 s.svg.append(el('rect',{x:14,y:34,width:492,height:42,rx:20,class:upper==='Blood'?'blood-lane':'tubule-lane'}),el('rect',{x:14,y:174,width:492,height:42,rx:20,class:lower==='Blood'?'blood-lane':'tubule-lane'}));
 label(s,18,22,upper);label(s,18,236,lower);
}
const cards=[...document.querySelectorAll('.cap-card')];
cards.forEach((card,i)=>{
 const descriptions=[
 'Water and small solutes pass from glomerular blood through the filtration barrier into Bowman’s space. Blood cells and most large proteins continue along the blood vessel.',
 'Water and useful solutes leave the tubule, cross its lining and surrounding tissue, and return to nearby capillary blood.',
 'Selected substances move from nearby capillary blood through surrounding tissue and tubule cells into the tubular fluid.',
 'Remaining tubular fluid drains through collecting ducts, the renal pelvis, and ureter to the bladder; urine leaves the bladder through the urethra.'
 ];
 const s=scene(card,['Filtration','Reabsorption','Secretion','Excretion'][i],descriptions[i]);
 // Keep the educational diagram directly below the description and above its direction tag.
 card.insertBefore(s.svg.parentElement,card.querySelector('.cap-tag'));
 if(i<3){
  lanes(s,i===1?'Tubular fluid':'Blood',i===1?'Blood':i===0?'Bowman’s space → tubule':'Tubular fluid');
  if(i===0){
   line(s,'M175 112H355','barrier');label(s,187,102,'Filtration barrier');
   particles(s,'M30 55H490','cell',4);particles(s,'M40 65H490','protein',3);
   particles(s,'M30 48H210Q260 48 260 126T315 195H490','water',6);
   arrow(s,260,150);label(s,310,147,'Water + small solutes','water-label');
   label(s,27,159,'Cells + large proteins stay in blood','retained-label');
  }else{
   s.svg.append(el('rect',{x:175,y:96,width:180,height:36,rx:5,class:'epithelium'}));
   label(s,198,119,'Tubule lining');label(s,20,156,'Surrounding tissue');
   particles(s,'M30 55H490',i===1?'water':'cell',4);
   particles(s,'M30 195H490',i===1?'cell':'solute',4);
   particles(s,'M35 55H200Q260 55 260 115T320 195H490',i===1?'water':'solute',5);
   arrow(s,260,165);label(s,300,155,i===1?'Recovery':'Selected secretion');
  }
 }else{
  label(s,16,22,'Collecting ducts');line(s,'M40 45L130 90M90 45L130 90M175 45L130 90','duct');
  line(s,'M130 90Q150 110 185 110L265 110Q290 110 290 150','duct');
  s.svg.append(el('path',{d:'M260 150Q245 205 290 210Q335 205 320 150Z',class:'bladder'}));
  line(s,'M290 210V229','duct');label(s,150,75,'Renal pelvis');label(s,205,137,'Ureter');label(s,350,187,'Bladder');label(s,320,234,'Urethra');
  particles(s,'M40 45L130 90Q150 110 185 110L265 110Q290 110 290 150V190','urine',6);
  particles(s,'M290 195V229','urine',2);label(s,350,210,'Stores urine');
 }
});
const roles=[
 ['Blood wastes','Kidney','Urine','Waste leaves the circulation','flow'],
 ['Blood: medicines','Kidney handling','Urine','Clearance varies by medicine','flow'],
 ['Tubular water','Adjust recovery','Blood / urine','Water recovery changes with need','water'],
 ['Tubular sodium','Adjust recovery','Blood / urine','Sodium handling changes fluid balance','solute'],
 ['Blood potassium','Distal tubule','Urine','Secretion adjusts potassium loss','solute'],
 ['Gut + bone','Kidney + hormones','Mineral balance','Calcium and phosphate regulation is shared','signal'],
 ['Filtered magnesium','Tubule recovery','Blood / urine','Recovery adjusts magnesium loss','solute'],
 ['Blood + tubule','Acid handling','Acid in urine','Bicarbonate is recovered or generated','solute'],
 ['Salt + water','Kidney + hormones','Blood pressure','Volume and hormonal signals interact','signal'],
 ['Kidney: EPO','Bone marrow','Red blood cells','Erythropoietin supports red cell production','signal'],
 ['Kidney: renin','Hormone cascade','Salt + pressure','Renin starts a wider hormone pathway','signal'],
 ['Vitamin D precursor','Kidney activation','Active vitamin D','Calcitriol helps regulate mineral balance','signal'],
 ['FGF23 + Klotho','Kidney response','Phosphate in urine','Klotho helps the kidney respond to FGF23','signal'],
 ['Kidney signals','Mineral balance','Bone support','Vitamin D and minerals connect kidney and bone','signal'],
 ['ADH signal','Collecting duct','Water recovery','More water recovery concentrates urine','water'],
 ['Lactate + substrates','Kidney cortex','Blood glucose','New glucose contributes during fasting','solute'],
 ['Tubule cells','Uromodulin','Urinary defense','Uromodulin helps defend the urinary tract','signal'],
 ['Low local oxygen','Kidney: EPO','Bone marrow','Oxygen sensing adjusts the EPO signal','signal'],
 ['Kidney regulation','Fluid + electrolytes','Heart + vessels','Balanced fluid and ions support circulation','signal'],
 ['Changing demands','Connected kidney jobs','Internal balance','Shared pathways help maintain homeostasis','signal']
];
document.querySelectorAll('.kidney-role').forEach((card,i)=>{
 const data=roles[i];if(!data)return;
 const s=scene(card,card.querySelector('h3').textContent,data[3],155);
 if([2,3,6,14].includes(i)){
  const source=i===14?'Collecting duct':data[0];
  [[8,52,source],[352,12,'Blood: recovery'],[352,86,'Urine: remainder']].forEach(([x,y,text])=>{
   s.svg.append(el('rect',{x,y,width:156,height:46,rx:12,class:'role-node'}));label(s,x+78,y+28,text,'node-label');
  });
  line(s,'M164 75H232Q290 75 352 35M232 75Q290 75 352 109','role-route');
  particles(s,'M146 75H232Q290 75 370 35',data[4],4);
  particles(s,'M146 75H232Q290 75 370 109',data[4],2);
  label(s,260,150,i===14?'ADH changes water recovery':'Recovery adjusts to the body’s needs','role-meaning');return;
 }
 data.slice(0,3).forEach((text,n)=>{
  const x=8+n*174;s.svg.append(el('rect',{x,y:27,width:156,height:58,rx:12,class:'role-node'}));
  label(s,x+78,62,text,'node-label');
 });
 line(s,'M164 56H182M338 56H356','role-route');
 particles(s,'M142 56H200',data[4],2);particles(s,'M316 56H374',data[4],2);
 line(s,'M175 51l6 5-6 5M349 51l6 5-6 5','direction');
 label(s,260,122,data[3],'role-meaning');
});
let raf=0,start=0;
function enabled(){return !document.hidden&&!reduced.matches&&!root.classList.contains('motion-paused')&&root.dataset.theme!=='epaper'&&root.dataset.shade!=='epaper';}
function position(track,t){const f=(t/track.period+track.phase)%1,p=track.route.getPointAtLength(f*track.length);track.dot.setAttribute('transform',`translate(${p.x.toFixed(1)} ${p.y.toFixed(1)})`);track.dot.style.opacity=String(Math.min(1,f*10,(1-f)*10)*.85);}
function tick(t){raf=0;if(!enabled())return;if(t-start>40){scenes.filter(s=>s.visible).forEach(s=>s.tracks.forEach(track=>position(track,t)));start=t;}if(scenes.some(s=>s.visible))raf=requestAnimationFrame(tick);}
function sync(){if(raf)cancelAnimationFrame(raf);raf=0;if(enabled()&&scenes.some(s=>s.visible))raf=requestAnimationFrame(tick);;}
const observer=new IntersectionObserver(entries=>{entries.forEach(e=>{const s=scenes.find(s=>s.host===e.target);if(s)s.visible=e.isIntersecting;});sync();},{threshold:.1});
scenes.forEach(s=>{s.tracks.forEach(track=>position(track,0));observer.observe(s.host);});
document.addEventListener('visibilitychange',sync);if(reduced.addEventListener)reduced.addEventListener('change',sync);else reduced.addListener(sync);
new MutationObserver(sync).observe(root,{attributes:true,attributeFilter:['class','data-theme','data-shade']});
})();
