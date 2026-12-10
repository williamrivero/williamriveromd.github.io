/* Reference-inspired translucent polar swimmers. All geometry is local to a body;
   wing membranes and tentacles deform continuously rather than moving as rigid sprites. */
(()=>{'use strict';
function mount(scene,creature=-1){if(!scene)return;
const canvas=scene.querySelector('canvas'),c=canvas.getContext('2d');if(!c)return;
const reduce=matchMedia('(prefers-reduced-motion: reduce)'),pause=document.querySelector('#iceberg-library .pause, #about-motion');
const diver=new Image();if(creature===-1)diver.src='/images/home/arctic-diver.webp';diver.onload=()=>draw();
let w=0,h=0,visible=false,raf=0,last=0,time=0;
const line=(pts,color,width=1)=>{c.beginPath();pts.forEach((p,i)=>i?c.lineTo(...p):c.moveTo(...p));c.strokeStyle=color;c.lineWidth=width;c.stroke()};
function body(path,rose){const g=c.createLinearGradient(-40,0,40,200);g.addColorStop(0,rose?'#deaae66b':'#c1f6ed65');g.addColorStop(.45,'#85bcf52a');g.addColorStop(1,'#b6e7ff10');c.fillStyle=g;c.strokeStyle='#bbf5ff80';c.lineWidth=.8;c.fill(path);c.stroke(path)}
function angel(t,rose){
const wing=Math.sin(t*1.3),pulse=.65+.25*Math.sin(t*.85);
for(const side of [-1,1]){c.save();c.scale(side,1);const fin=new Path2D();fin.moveTo(6,53);fin.bezierCurveTo(36,42,65,35+wing*23,94,62+wing*26);fin.bezierCurveTo(63,94-wing*18,29,100,4,78);fin.closePath();body(fin,rose);for(let j=0;j<14;j++){const q=j/14;line([[8,58+q*19],[38,54+q*29],[90-q*24,62+wing*26+q*12]],'#b7d5ff18',.6)}c.restore()}
const p=new Path2D();p.moveTo(0,2);p.bezierCurveTo(-30,0,-32,51,-20,91);p.bezierCurveTo(-17,134,-8,170,10+Math.sin(t)*9,195);p.bezierCurveTo(32,156,30,118,24,86);p.bezierCurveTo(35,48,26,1,0,2);body(p,rose);
c.save();c.globalAlpha=pulse;const g=c.createLinearGradient(0,10,0,95);g.addColorStop(0,rose?'#e88bcd':'#ffe5a0');g.addColorStop(1,rose?'#c16cab55':'#eabc6744');c.fillStyle=g;for(let j=0;j<3;j++){c.beginPath();c.ellipse(Math.sin(j*4)*7,25+j*23,10-j,15,.2,0,Math.PI*2);c.fill()}c.restore();
for(let j=0;j<6;j++){const side=j<3?-1:1,k=j%3,pts=[];for(let n=0;n<=28;n++){const u=n/28,stroke=Math.pow(Math.max(0,Math.sin(t*.7)),12);pts.push([side*(8+u*(18+k*9)*(1-stroke*.6))+Math.sin(u*4+t*1.3+k)*u*7,12-u*(35+k*8)+u*u*13])}line(pts,rose?'#efb6e4aa':'#f5df9dbb',2.8-k*.55)}
for(let j=0;j<9;j++){const pts=[];for(let n=0;n<=18;n++){const u=n/18;pts.push([(j-4)*3*(1-u)+Math.sin(u*5+t)*u*5,85+u*98])}line(pts,'#b5dcff25',.6)}
}
function branching(t){const p=new Path2D();p.moveTo(0,-90);p.bezierCurveTo(-49,-99,-68,-46,-48,8);p.bezierCurveTo(-32,47,-36,68,-18,86);p.quadraticCurveTo(0,68,18,86);p.bezierCurveTo(36,68,32,47,48,8);p.bezierCurveTo(68,-46,49,-99,0,-90);body(p,false);
line([[0,-77],[0,55]],'#e9cf8b88',5);
for(let j=0;j<13;j++)for(const s of [-1,1]){const y=-70+j*10,reach=36*Math.sin((j+1)/15*Math.PI),pts=[];for(let k=0;k<=18;k++){const u=k/18;pts.push([s*u*reach,y-u*10+Math.sin(t*1.1+u*4+j*.4)*u*3])}line(pts,'#e9cc8899',1.7);for(let k=1;k<4;k++){const u=k/4,x=s*u*reach,yy=y-u*10;line([[x,yy],[x+s*5,yy-7],[x+s*3,yy-10]],'#f0cf8c70',1)}}
}
function drawDiver(t){
if(!diver.complete||!diver.naturalWidth)return;
const size=w<700?115:185,x=w*.43+Math.sin(t*.10)*w*.09,y=h*.54+Math.cos(t*.17)*16;
c.save();c.translate(x,y);c.rotate(-.12+Math.sin(t*.12)*.08);
const lx=size*.957,ly=size*.395,reach=Math.min(h*.42,320);
c.save();c.translate(lx,ly);c.rotate(-.28);c.globalCompositeOperation='screen';
const beam=c.createLinearGradient(0,0,reach*.6,reach);beam.addColorStop(0,'#e1ffed55');beam.addColorStop(.3,'#c2f8e62b');beam.addColorStop(1,'#a6ecdf00');
c.fillStyle=beam;c.beginPath();c.moveTo(0,0);c.lineTo(reach*.15,reach);c.quadraticCurveTo(reach*.6,reach*1.2,reach*.95,reach*.8);c.closePath();c.fill();
const glow=c.createRadialGradient(0,0,0,0,0,12);glow.addColorStop(0,'#f4fffde8');glow.addColorStop(.2,'#d4fff5aa');glow.addColorStop(1,'#b9fff000');c.fillStyle=glow;c.fillRect(-12,-12,24,24);c.restore();
// Fine horizontal strips bend only the trailing fins for a slow kick.
for(let i=0;i<60;i++){const u=i/60,kick=Math.pow(Math.max(0,1-u/.48),2)*Math.sin(t*1.6+u*3)*size*.035;c.drawImage(diver,diver.naturalWidth*u,0,diver.naturalWidth/60,diver.naturalHeight,size*u,kick,size/60+.4,size/2)}
c.restore();
}
function draw(){c.clearRect(0,0,w,h);if(creature===-1){drawDiver(time);return}const narrow=w<700;[creature].forEach(i=>{const roaming=scene.parentElement?.classList.contains('about-open-water');const t=time+i*8,scale=(narrow?.58:.88)*( .82+.18*Math.sin(t*.15));const x=roaming?w*(.5+Math.sin(t*.10+i)*.36):w*([.78,.78,.72][i])+Math.sin(t*.13+i)*w*.10,y=roaming?120+Math.max(0,h-340)*(.5+.46*Math.sin(t*.043+i*2)):h*([.25,.25,.3][i])+Math.cos(t*.18)*24;c.save();c.translate(x,y);c.rotate((i===0?.55:-.35)+Math.sin(t*.2)*.16);c.scale(scale,scale);c.globalAlpha=.72+.17*Math.sin(t*.19);if(i===0)branching(t);else angel(t,i===1);c.restore()});}
function tick(now){time+=Math.min((now-last)/1000,.05);last=now;draw();raf=requestAnimationFrame(tick)}
function sync(){const active=visible&&!document.hidden&&!reduce.matches&&pause?.getAttribute('aria-pressed')!=='true';scene.dataset.active=String(active);if(active&&!raf){last=performance.now();raf=requestAnimationFrame(tick)}else if(!active&&raf){cancelAnimationFrame(raf);raf=0}draw()}
new ResizeObserver(()=>{w=scene.clientWidth;h=scene.clientHeight;const d=Math.min(devicePixelRatio||1,1.5,Math.sqrt(3000000/Math.max(1,w*h)));canvas.width=Math.round(w*d);canvas.height=Math.round(h*d);c.setTransform(d,0,0,d,0,0);draw()}).observe(scene);
new IntersectionObserver(e=>{visible=e[0].isIntersecting;sync()}).observe(scene);
if(pause)new MutationObserver(sync).observe(pause,{attributes:true,attributeFilter:['aria-pressed']});reduce.addEventListener('change',sync);document.addEventListener('visibilitychange',sync);sync();
}
mount(document.querySelector('.home-arctic'));
document.querySelectorAll('[data-polar-creature]').forEach(host=>mount(host,Number(host.dataset.polarCreature)));
const chapters=document.querySelectorAll('#rcm-depth>.chapter');
[1,3,5].forEach((chapter,i)=>{const host=chapters[chapter];if(!host)return;const water=document.createElement('div');water.className='polar-water';water.setAttribute('aria-hidden','true');const canvas=document.createElement('canvas');water.append(canvas);host.append(water);mount(water,i)});
})();
