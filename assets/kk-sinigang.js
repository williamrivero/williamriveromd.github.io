(() => {
'use strict'
const tl = /^(tl|fil)(-|$)/i.test(document.documentElement.lang)
const labels = tl
 ? {play:'▶ I-play muli',pause:'Ⅱ I-pause',resume:'▶ Ituloy',progress:'Takbo ng animation',served:'Nakahain',ingredients:'Mga sangkap',apart:'Humihiwalay',together:'Bumabalik',description:'Sinigang na hipon na may kangkong, kamatis, okra, labanos at siling haba'}
 : {play:'▶ Play animation',pause:'Ⅱ Pause',resume:'▶ Resume',progress:'Animation progress',served:'Served',ingredients:'Ingredients',apart:'Separating',together:'Assembling',description:'Sinigang na hipon with shrimp, kangkong, tomato, okra, radish and green chili'}
const hero=document.querySelector('section.hero'), heading=hero?.querySelector('h1')
const original=hero?.querySelector('.hero-figure')
if(!original || !heading || !heading.textContent.includes('The Kidney'))return
const scene=document.createElement('figure')
scene.id='kk-dish'
scene.innerHTML=`<canvas width="1440" height="1440" role="img" aria-label="${labels.description}"></canvas>
<figcaption>Sinigang na hipon</figcaption>
<div><button type="button">${labels.play}</button><input type="range" min="0" max="1000" value="0" aria-label="${labels.progress}"><span>${labels.served}</span></div>`
const play=scene.querySelector('button'),phase=scene.querySelector('span')
const img=new Image(),ctx=scene.querySelector('canvas').getContext('2d'),slider=scene.querySelector('input')
if(!ctx)return
const preference=matchMedia('(prefers-reduced-motion: reduce)')
let reduced=preference.matches
img.onload=()=>{
 original.replaceWith(scene)
 heading.innerHTML='<span id="kk-line"><span id="kk-base">The Kidney</span><span id="kk-suffix">-Friendly</span></span> <em>Kitchen</em>'
 hero.classList.add('kk-living')
ctx.scale(2,2)
const crops=[[33,14,438,296],[475,35,320,263],[800,0,454,307],[58,318,314,251],[416,315,354,256],[786,323,460,244],[53,585,1120,669]]
const parts=[
[2,393,305,160,420,89,144,0,-16,'Kangkong',1],
[4,256,366,109,281,352,101,20,-20,'Labanos',-1],
[1,480,367,109,461,254,103,-9,19,'Kamatis',1],
[3,255,312,98,253,151,97,12,-16,'Okra',-1],
[0,410,353,171,366,203,175,19,34,'Hipon',-1],
[0,325,367,164,411,375,137,-23,-39,'',1,true],
[5,381,409,166,351,431,165,6,15,'Siling haba',1]]
function food(i,x,y,w,a=0,flip=false,depth=1){
 let [sx,sy,sw,sh]=crops[i],h=w*sh/sw
 ctx.save();ctx.translate(x,y);ctx.rotate(a*Math.PI/180);ctx.scale(flip?-1:1,depth)
 ctx.shadowColor='rgba(65,29,3,.24)';ctx.shadowBlur=15;ctx.shadowOffsetY=9
 ctx.drawImage(img,sx,sy,sw,sh,-w/2,-h/2,w,h);ctx.restore()
}
const clamp=x=>Math.max(0,Math.min(1,x)),smooth=x=>clamp(x)**2*(3-2*clamp(x))

const row=document.getElementById('kk-line'),word=document.getElementById('kk-suffix'),baseWidth=()=>document.getElementById('kk-base').offsetWidth
word.style.paddingRight='.16em'
let progress=0,available,initial,full,centered
function measure(){
 available=row.parentNode.clientWidth
 initial=baseWidth();full=row.offsetWidth
 centered=matchMedia('(max-width:820px)').matches
 titleFrame(progress)
}
function titleFrame(p){
 progress=p
 const q=reduced&& !id ? Number(p>.05):smooth((p-.055)/.215)
 const width=initial+(full-initial)*q
 const scale=Math.min(1,available/width)
 const x=centered?(available-width*scale)/2:0
 row.style.transform='translateX('+x+'px) scale('+scale+')'
 word.style.clipPath=q===1?'none':'inset(-.12em '+(100-100*q)+'% -.16em 0)'
 word.setAttribute('aria-hidden',String(q<.5))
}
addEventListener('resize',measure)
function render(p){
 titleFrame(p)

 if(!img.naturalWidth)return
 const t=Math.min(p,1-p),u=smooth(t/.39),lerp=(a,b)=>a+(b-a)*u
 ctx.clearRect(0,0,720,720)
 food(6,360,lerp(398,573),lerp(594,405))
 parts.forEach(([i,x,y,w,X,Y,W,a,A,name,side,flip],j)=>{
 let v=smooth((t-j*.009)/.34),m=(a,b)=>a+(b-a)*v
 food(i,m(x,X)+side*22*Math.sin(Math.PI*v),m(y,Y),m(w,W),m(a,A),flip,m(.77,1))
 })
 ctx.globalAlpha=smooth((t-.29)/.1);ctx.font='bold 22px system-ui'
 ctx.strokeStyle=ctx.fillStyle=getComputedStyle(scene).color
 parts.forEach(([i,x,y,w,X,Y,W,a,A,name,s],j)=>{
 if(!name)return
 let yy=[83,346,266,141,233,0,421][j],xx=X+s*W*.52
 ctx.lineWidth=1.4
 ctx.beginPath();ctx.moveTo(xx,yy);ctx.lineTo(360+s*196,yy);ctx.stroke()
 ctx.beginPath();ctx.arc(xx,yy,3,0,7);ctx.fill()
 ctx.textAlign=s>0?'left':'right';ctx.fillText(name,360+s*207,yy+7)
 })
 ctx.globalAlpha=1;slider.value=p*1000;phase.textContent=t>.36?labels.ingredients:t<.02?labels.served:p<.5?labels.apart:labels.together
}
let id=0,last=0
function stop(){cancelAnimationFrame(id);play.textContent=labels.play;id=0}
function run(){if(id){last=Number(slider.value)/1000;stop();play.textContent=labels.resume;return}let start=performance.now()-last*7800;last=0;play.textContent=labels.pause
 function tick(now){let p=clamp((now-start)/7800);render(p);if(p<1)id=requestAnimationFrame(tick);else stop()}
 id=requestAnimationFrame(tick)}
play.onclick=run
slider.oninput=()=>{last=0;stop();render(slider.value/1000)}

function position(){
 const mobile=matchMedia('(max-width:820px)').matches
 if(mobile)hero.querySelector('.kk-tagline').after(scene)
 else hero.querySelector('.hero-grid').append(scene)
 measure()
}
position()
matchMedia('(max-width:820px)').addEventListener('change',position)
new ResizeObserver(measure).observe(heading)
document.fonts.ready.then(measure)
function scrollFrame(){
 const y=-hero.getBoundingClientRect().top
 if(y>hero.offsetHeight || y < -innerHeight)return
 last=0;stop()
 const p=clamp(scrollY/Math.max(320,hero.offsetHeight*.57))
 render(reduced?1:p)
}
addEventListener('scroll',scrollFrame,{passive:true})
preference.addEventListener('change',()=>{reduced=preference.matches;scrollFrame()})
new MutationObserver(()=>render(progress)).observe(document.documentElement,{attributes:true,attributeFilter:["data-theme","data-shade"]})
render(1)
if(!reduced && scrollY<5)run()
}
img.src='/assets/kk-sinigang.webp'
})()
