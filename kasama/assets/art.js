/* Kasama scene drawings: original line drawings as SVG strings. No DOM, no images, no text. */
(function(root,factory){
  const core=factory();
  if(typeof module==='object'&&module.exports) module.exports=core;
  if(root) root.KASAMA_ART=core;
})(typeof window!=='undefined'?window:globalThis,function(){
  'use strict';
  let SC=null;
  try{ SC=(typeof KASAMA_SCENES!=='undefined'&&KASAMA_SCENES)||(typeof require==='function'?require('./scenes.js'):null); }catch(e){ SC=null; }
  const isRaster=id=>!!(SC&&SC.ids&&SC.ids.indexOf(id)>=0);
  const isTwin=id=>!!(SC&&SC.twins&&SC.twins.indexOf(id)>=0);
  const SAND='#E9D8A6', PEACH='#F3C9A8', MINT='#BFD9D2', TEAL='#1A6B72', ORANGE='#C55A11', GREEN='#2E6B3E', GOLD='#92710a', NAVY='#1F3864';
  const R=(x,y,w,h)=>'M'+x+' '+y+'h'+w+'v'+h+'h'+(-w)+'z';
  const C=(x,y,r)=>'M'+(x-r)+' '+y+'a'+r+' '+r+' 0 1 0 '+(2*r)+' 0a'+r+' '+r+' 0 1 0 '+(-2*r)+' 0';
  const E=(x,y,rx,ry)=>'M'+(x-rx)+' '+y+'a'+rx+' '+ry+' 0 1 0 '+(2*rx)+' 0a'+rx+' '+ry+' 0 1 0 '+(-2*rx)+' 0';
  const RR=(x,y,w,h,r)=>'M'+(x+r)+' '+y+'h'+(w-2*r)+'q'+r+' 0 '+r+' '+r+'v'+(h-2*r)+'q0 '+r+' '+(-r)+' '+r+'h'+(2*r-w)+'q'+(-r)+' 0 '+(-r)+' '+(-r)+'v'+(2*r-h)+'q0 '+(-r)+' '+r+' '+(-r)+'z';
  // standing figure from behind or the side: head, body, legs. Returns {i: ink path, w: body wash}
  function person(x,y,s){
    const r=s*0.1, hy=y-s+r, ty=y-s+2*r+3, by=y-s*0.4, bw=s*0.15;
    return {
      i:C(x,hy,r)+'M'+(x-bw)+' '+ty+'h'+(2*bw)+'l'+(s*0.04)+' '+(by-ty)+'h'+(-2*bw-s*0.08)+'zM'+(x-bw*0.5)+' '+by+'V'+y+'M'+(x+bw*0.5)+' '+by+'V'+y,
      w:'M'+(x-bw)+' '+ty+'h'+(2*bw)+'l'+(s*0.04)+' '+(by-ty)+'h'+(-2*bw-s*0.08)+'z'
    };
  }
  // quadrilateral grid by bilinear interpolation
  function grid(a,b,c,d,n){
    let s='';
    const lerp=(p,q,t)=>[p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t];
    for(let k=0;k<=n;k++){
      const t=k/n, l=lerp(a,d,t), r=lerp(b,c,t), u=lerp(a,b,t), v=lerp(d,c,t);
      s+='M'+l[0].toFixed(0)+' '+l[1].toFixed(0)+'L'+r[0].toFixed(0)+' '+r[1].toFixed(0)+'M'+u[0].toFixed(0)+' '+u[1].toFixed(0)+'L'+v[0].toFixed(0)+' '+v[1].toFixed(0);
    }
    return s;
  }
  function cell(a,b,c,d,n,i,j){
    const lerp=(p,q,t)=>[p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t];
    const at=(u,v)=>{const l=lerp(a,d,v),r=lerp(b,c,v);return lerp(l,r,u);};
    const p=[at(i/n,j/n),at((i+1)/n,j/n),at((i+1)/n,(j+1)/n),at(i/n,(j+1)/n)];
    return 'M'+p.map(q=>q[0].toFixed(0)+' '+q[1].toFixed(0)).join('L')+'z';
  }
  const steps=(x0,y0,dx,dy,n)=>{let s='M'+x0+' '+y0;for(let k=0;k<n;k++){s+='h'+dx+'v'+(-dy);}return s;};

  const S={};
  // each scene: {l: aria-label, w: [[path, fill],...] (first = the one soft wash), i: [ink paths], m: moving path}
  S.title={l:'Two hands resting together on a table edge, an older hand over a younger one',
    w:[['M345 190C310 170 250 168 215 176C190 180 175 192 172 210C170 224 182 230 200 230H345Z',SAND],['M100 230C104 206 130 196 165 196C185 196 205 200 215 212L190 230Z',PEACH]],
    i:['M15 232H385','M100 230C104 206 130 196 165 196C185 196 205 200 215 212','M345 190C310 170 250 168 215 176C190 180 175 192 172 210C170 224 182 230 200 230','M228 180C205 188 192 202 190 224M250 176C228 186 218 204 216 226M276 174C256 186 246 204 244 228','M345 190L372 186M345 228L378 226','M120 214q20-8 40-4'],
    m:'M335 70q12-9 23 2q-11 10-23-2z'};
  S.glass={l:'A drinking glass on a table with a little water in it',
    w:[['M165 192q35-7 70 0L230 238H170Z',MINT],['M30 240H370V272H30Z',SAND]],
    i:['M160 130L170 238H230L240 130','M160 130q40 10 80 0','M30 240H370','M300 130q25-6 40 10'],
    m:'M166 192q17-6 34 0t34 0'};
  S.bottle={l:'A tall water bottle with a hand-drawn mark line across it, and a hand at its side',
    w:[['M158 172H242V250q0 12-12 12H170q-12 0-12-12Z',MINT],['M262 205q30-12 52 8q10 24-6 40L265 252Z',PEACH]],
    i:['M180 82V62H220V82','M180 82H220L225 108q20 10 20 32V250q0 12-12 12H167q-12 0-12-12V140q0-22 20-32Z','M155 170q12-6 24 0t24 0t22 0t17 0','M262 205q30-12 52 8q10 24-6 40L265 252','M284 214l-4 24M300 218l-2 24','M20 264H380'],
    m:'M200 238C195 228 203 220 200 212'};
  const bx=i=>70+i*37.14;
  S.pillbox={l:'A weekly pill organizer with seven compartments, one lid open',
    w:[['M70 145H330V230H70Z',MINT],['M144 145L150 105H187L181 145Z',PEACH]],
    i:['M70 145H330V230H70Z','M107 145V230M144 145V230M181 145V230M219 145V230M256 145V230M293 145V230','M70 175H144M181 175H330','M144 145L150 105H187L181 145','M20 242H380','M89 190h.1M126 190h.1M237 190h.1M274 190h.1M312 190h.1'],
    m:'M156 207q8-10 16 0q-8 10-16 0z'};
  S.scale={l:'A bathroom scale seen from above with two feet in slippers',
    w:[[RR(110,40,180,220,16),MINT],['M142 160C132 120 160 112 172 140C180 175 170 215 150 218C138 214 140 180 142 160Z',PEACH],['M228 160C238 120 210 112 198 140C190 175 200 215 220 218C232 214 230 180 228 160Z',PEACH]],
    i:[RR(110,40,180,220,16),RR(160,58,80,30,6),'M142 160C132 120 160 112 172 140C180 175 170 215 150 218C138 214 140 180 142 160Z','M228 160C238 120 210 112 198 140C190 175 200 215 220 218C232 214 230 180 228 160Z','M140 150q18-8 32 6M230 150q-18-8-32 6'],
    m:'M200 63V80'};
  S.kitchen={l:'A pot on a stove with steam, a ladle, and a window',
    w:[['M30 40H140V130H30Z',SAND],['M185 118H285V170H185Z',MINT],['M150 170H320V262H150Z',PEACH]],
    i:['M30 40H140V130H30ZM85 40V130M30 85H140','M150 170H320V262H150Z','M185 118H285V170H185ZM180 118H290M175 135H185M285 135H295','M170 200H300M200 235h.1M250 235h.1M300 235h.1','M270 112L335 52q12-6 18 5q-3 13-18 11','M215 105q-8-12 0-24M255 105q-8-12 0-24'],
    m:'M235 105q-8-12 0-24t0-20'};
  S.table={l:'A family dining table with plates and four chairs',
    w:[['M70 170H330V182H70Z',SAND],['M30 205H75V218H30ZM325 205H370V218H325Z',PEACH]],
    i:['M70 170H330V182H70ZM90 182V250M310 182V250','M125 112H165V170M235 112H275V170','M30 135V250M30 205H75V250','M370 135V250M370 205H325V250','M100 168q20-8 40 0M180 168q20-8 40 0M260 168q20-8 40 0','M200 30V70M185 70H215L222 92H178Z'],
    m:'M200 160q-6-9 0-17t0-14'};
  S.jeepney={l:'A Philippine jeepney seen from the side',
    w:[['M100 108H345q22 0 22 22V215H30V165q0-12 12-12H85Z',ORANGE],['M30 193H367V203H30Z',GOLD]],
    i:['M100 108H345q22 0 22 22V215H30V165q0-12 12-12H85Z','M115 122H165V158H115ZM180 122H230V158H180ZM245 122H295V158H245ZM310 122H350V158H310Z','M30 193H367M30 203H367','M110 100H335M130 100V90H320V100','M95 233a22 22 0 1 0 .1 0M305 233a22 22 0 1 0 .1 0','M20 232H70M120 232H280M330 232H385','M35 175L20 168'],
    m:'M385 190q8-8 0-16q-8-4-12 4'};
  S.unitdoor={l:'The entrance of a dialysis unit with a door and a small sign shape',
    w:[['M160 120H240V260H160Z',MINT],['M60 60H340V260H60Z',SAND]],
    i:['M60 60H340V260H60Z','M160 120H240V260H160ZM200 120V260M188 195v10M212 195v10','M170 75H230V105H170Z','M200 80q-9 12 0 20q9-8 0-20','M135 262H265M125 274H275','M300 262V225M285 225h30'],
    m:'M300 224q-8-16 10-22q2 14-10 22z'};
  S.chair={l:'A recliner dialysis chair beside a dialysis machine with two tubing lines',
    w:[['M50 100L85 85L135 170L100 185Z M100 185H235V210H100Z M235 195L285 213V232L235 222Z',PEACH],['M310 60H385V232H310Z',MINT]],
    i:['M50 100L85 85L135 170L100 185Z','M100 185H235V210H100Z','M235 195L285 213V232L235 222','M165 210V248M120 250H210','M310 60H385V232H310Z','M322 74H374V112H322Z','M345 160m-14 0a14 14 0 1 0 28 0a14 14 0 1 0-28 0','M310 135C275 115 255 145 238 185M310 170C285 178 268 190 245 190','M15 252H385'],
    m:'M345 150V158'};
  S.clock={l:'A wall clock',
    w:[[C(200,140,76),SAND],[C(200,140,92),MINT]],
    i:[C(200,140,92),C(200,140,76),'M200 70v8M200 202v8M130 140h8M262 140h8M165 80l4 7M235 80l-4 7M165 200l4-7M235 200l-4-7','M200 140V102','M200 40V28M190 28H210','M60 262H340M280 262V240h40V262'],
    m:'M200 140L236 120'};
  const qa=[120,120],qb=[265,106],qc=[285,198],qd=[135,212];
  S.crossword={l:'A folded newspaper with a crossword grid and a pencil',
    w:[['M70 90L300 70L330 230L100 250Z',SAND],[cell(qa,qb,qc,qd,5,1,0)+cell(qa,qb,qc,qd,5,3,1)+cell(qa,qb,qc,qd,5,0,3)+cell(qa,qb,qc,qd,5,4,4),NAVY]],
    i:['M70 90L300 70L330 230L100 250Z','M200 78L215 238','M85 112L190 102M87 128L190 118M90 146L190 136',grid(qa,qb,qc,qd,5)],
    m:'M310 262L350 196l8 4L322 268z'};
  S.callbutton={l:'A hand reaching toward a call button hanging on a cord',
    w:[['M245 148H285V200H245Z',SAND],['M20 250L112 208Q124 200 138 206L190 190Q200 186 204 194Q208 202 196 206L150 222Q140 228 130 232L40 275Z',PEACH]],
    i:['M265 10C265 60 255 100 265 148','M245 148H285V200H245Z','M265 174m-11 0a11 11 0 1 0 22 0a11 11 0 1 0-22 0','M20 250L112 208Q124 200 138 206L190 190Q200 186 204 194Q208 202 196 206L150 222','M130 232L40 275','M196 206L220 196M190 190L214 180','M20 276H380'],
    m:'M300 160q10 10 0 22'};
  S.nurse={l:'A nurse in scrubs leaning toward a dialysis chair, seen from the side',
    w:[['M105 185L135 100L175 108L160 190Z',MINT],['M275 105L310 120L330 205L300 215Z',PEACH]],
    i:[C(155,78,17),'M105 185L135 100L175 108L160 190Z','M165 118L240 152','M115 186L100 262M150 190L158 262','M275 105L310 120L330 205L300 215Z','M300 215H350V232H290','M15 264H385','M145 108h12v14h-12z'],
    m:'M151 108q-4 6 0 14'};
  S.stairs={l:'A flight of home stairs with a handrail and an older person seen from behind at the bottom',
    w:[['M100 250V220H140V190H180V160H220V130H260V100H300V70H350V250Z',SAND],['M45 165q17-10 34 0L84 238H40Z',MINT]],
    i:['M100 250V220H140V190H180V160H220V130H260V100H300V70H350','M100 250H350','M70 170L300 0','M140 190V90M220 130V50M300 70V0',C(62,145,13),'M45 165q17-10 34 0L84 238H40Z','M52 238V252M72 238V252','M20 252H90'],
    m:'M335 28q10-9 21 0q-10 10-21 0z'};
  const kids=[0,1,2,3].map(k=>person(70+k*45,250-k*28+0,60));
  const tch=person(240,110,95);
  S.classroom={l:'A teacher from behind leading a line of small children up school stairs',
    w:[['M40 250H60V222H100V194H140V166H180V138H220V110H260V250Z',SAND],[tch.w,TEAL],[kids.map(k=>k.w).join(''),PEACH]],
    i:['M40 250V222H100V194H140V166H180V138H220V110H260V250Z','M40 250H300',tch.i,kids.map(k=>k.i).join(''),'M260 110H340'],
    m:'M262 40q8-12 16 0'};
  S.evening={l:'A window at dusk with a chair and a lamp',
    w:[['M110 40H290V190H110Z',PEACH],['M30 205H100V250H30Z',MINT],['M318 100L360 100L370 130H308Z',SAND]],
    i:['M110 40H290V190H110ZM200 40V190M110 115H290','M240 70a14 14 0 1 0 14 14q-10 4-14-14','M30 130V250M30 205H100V250M30 160H100V205','M335 130V250M310 250H360','M318 100L360 100L370 130H308Z','M95 40Q90 100 80 190M305 40Q310 100 322 190'],
    m:'M160 70q8-8 17 0q-9 9-17 0z'};
  S.dawn={l:'A kitchen counter at dawn with a bottle, a pill box, and the sun rising in the window',
    w:[['M240 150a40 40 0 0 1 80 0Z',PEACH],['M215 40H345V160H215Z',SAND],['M0 215H400V270H0Z',MINT]],
    i:['M215 40H345V160H215ZM280 40V160','M240 150a40 40 0 0 1 80 0','M0 215H400','M70 215V120H95V215M72 120V105H93V120M70 165H95','M125 215V188H195V215M146 188V215M171 188V215','M215 215V200q0-6 6-6h20q6 0 6 6V215'],
    m:'M280 100V86M312 112l8-8M248 112l-8-8'};
  S.pile={l:'A small heap of everyday things: coins, a phone, a lunch box, and a notebook',
    w:[['M120 180H280V250H120Z',PEACH],['M250 120L300 130L285 215L235 205Z',MINT]],
    i:['M30 252H370','M120 180H280V250H120ZM160 180V165H240V180','M250 120L300 130L285 215L235 205Z','M262 138L292 144','M60 252m-30 0a30 8 0 1 0 60 0M60 240m-30 0a30 8 0 1 0 60 0M60 228m-30 0a30 8 0 1 0 60 0','M300 252V190H350V252ZM310 190q15-14 30 0','M135 195h20M135 210h20M135 225h20'],
    m:'M85 215m-14 0a14 6 0 1 0 28 0a14 6 0 1 0-28 0'};
  const chairW=x=>'M'+x+' 160V250M'+(x+80)+' 160V250M'+x+' 220H'+(x+80)+'M'+x+' 160H'+(x+80)+'V190H'+x+'Z';
  S.waiting={l:'A row of three waiting chairs with one person seated reading a newspaper',
    w:[['M150 140q0-20 40-20t40 20L240 220H140Z',PEACH],['M40 160H120V220H40ZM280 160H360V220H280Z',MINT]],
    i:[chairW(40),chairW(280),chairW(150),C(190,118,16),'M150 140q0-20 40-20t40 20L240 220H140','M165 150L215 150L218 195L162 195Z','M175 160h30M175 170h30M175 180h20','M15 252H385'],
    m:'M215 150L225 160L215 160z'};
  S.hands={l:'A younger hand steadying an older hand on a handrail',
    w:[['M20 140H380V165H20Z',SAND],['M330 130C300 108 240 100 200 112C180 118 172 132 176 150L176 160H330Z',PEACH]],
    i:['M20 140H380M20 165H380','M330 130C300 108 240 100 200 112C180 118 172 132 176 150','M176 150q-8 20 6 30M196 140q-6 22 8 32M216 134q-4 22 10 32M238 130q0 22 12 32','M330 130L368 124M330 160L372 164','M340 292C320 245 290 218 255 210L205 204q-14-2-12-12q2-8 14-8L262 188','M300 262q-30-20-60-14'],
    m:'M96 96q8-9 17 0q-9 9-17 0z'};
  const tp1=person(100,215,125), tp2=person(300,215,125);
  S.tomorrow={l:'Two people seen from behind at a table by a window in morning light, a pill box between them',
    w:[['M140 30H260V140H140Z',SAND],[tp1.w+tp2.w,MINT]],
    i:['M140 30H260V140H140ZM200 30V140',C(200,85,16),'M30 215H370','M60 215V262M340 215V262',tp1.i,tp2.i,'M170 200H230V215H170ZM185 200V215M200 200V215M215 200V215','M285 215V204H305V215'],
    m:'M296 196q-6-8 0-16t0-12'};

  // Small moving overlays for the object-and-place pictures: one <g class="k-move k-ov"> per scene, in picture
  // coordinates (the 400x300 viewBox). Ink only at color 0; a flat palette fill from color 1 up. style.css animates them.
  const OV={};
  const f=(c,col)=>c>0?col:'none';
  const sk=(c,col)=>c>0?col:NAVY;
  OV.glass=c=>'<ellipse class="o-rip" cx="200" cy="200.2" rx="25" ry="3.7" stroke="'+sk(c,TEAL)+'" stroke-width="1.1"/>'
    +'<ellipse class="o-rip o-b" cx="200" cy="200.2" rx="25" ry="3.7" stroke="'+sk(c,TEAL)+'" stroke-width="1.1"/>';
  OV.pillbox=c=>'<path class="o-glint" d="M143.5 209v9M139 213.5h9M140.5 210.5l6 6M146.5 210.5l-6 6" stroke="'+(c>0?'#FAF7F0':NAVY)+'" stroke-width="1.1"/>';
  const curl=(x,y,h,cls)=>'<path class="o-steam '+cls+'" d="M'+x+' '+y+'q-4.5-'+(h/4)+' 0-'+(h/2)+'t0-'+(h/2)+'" stroke-width="1.3"/>';
  OV.kitchen=()=>curl(113,130,28,'o-a')+curl(124,128,30,'o-b')+curl(103,131,24,'o-c');
  OV.table=()=>curl(168,132,24,'o-a')+curl(177,131,26,'o-b')+curl(186,132,22,'o-c');
  OV.jeepney=c=>[[369,203,2.4,'o-a'],[375,199,3,'o-b'],[382,194,3.6,'o-c']].map(q=>'<circle class="o-puff '+q[3]+'" cx="'+q[0]+'" cy="'+q[1]+'" r="'+q[2]+'" fill="'+f(c,MINT)+'" stroke-width="1.2"/>').join('');
  OV.unitdoor=c=>'<path class="o-leaf" d="M99 159q-1-6-2-11M97 148q-8-3-9-12q10 0 9 12zM97 148l-6-8" fill="'+f(c,MINT)+'" stroke-width="1.3"/>';
  OV.chair=c=>'<circle class="o-halo" cx="319" cy="138" r="3.8" fill="'+f(c,TEAL)+'" stroke-width="0.8"/><circle class="o-dot" cx="319" cy="138" r="1.8" fill="'+(c>0?TEAL:NAVY)+'" stroke-width="0.8"/>';
  OV.clock=c=>'<g class="o-sec"><path d="M200 133V81" stroke="'+sk(c,ORANGE)+'" stroke-width="1"/><circle cx="200" cy="125" r="1.8" fill="'+(c>0?ORANGE:NAVY)+'" stroke-width="0.6"/></g>';
  OV.crossword=()=>'<path class="o-tap" d="M175 203l-3-2.5M173 208.5l-5 .5M175.5 213l-3 3.5" stroke-width="1.3"/>';
  OV.evening=c=>(c>0?'<ellipse class="o-glow" cx="124" cy="153" rx="27" ry="21" fill="'+PEACH+'" stroke="none"/>':'')
    +'<path class="o-rays" d="M97 129l-5-4M105 121l-3-6M116 119v-6" stroke-width="1.4"/>';
  OV.dawn=c=>'<path class="o-rays" d="M174 72v-6M193 80l4-4M155 80l-4-4" stroke="'+sk(c,ORANGE)+'" stroke-width="1.4"/>'
    +'<path class="o-rise" d="M164 99a10 10 0 0 1 20 0z" fill="'+f(c,ORANGE)+'" stroke="'+sk(c,ORANGE)+'" stroke-width="0.8"/>';
  OV.pile=()=>'<path class="o-buzz" d="M64 140q-5 9 0 18M58 136q-8 13 0 26M144 168q5 9 0 18M150 164q8 13 0 26" stroke-width="1.3"/>';

  const ids='title glass bottle pillbox scale kitchen table jeepney unitdoor chair clock crossword callbutton nurse stairs classroom evening dawn pile waiting hands tomorrow'.split(' ');
  function svg(id,opt){
    const sc=Object.prototype.hasOwnProperty.call(S,id)?S[id]:null;
    if(!sc) throw new Error('KASAMA_ART: unknown scene '+id);
    const color=opt&&opt.color>0?(opt.color>1?2:1):0;
    const washes=color===0?[]:(color===1?sc.w.slice(0,1):sc.w);
    const label=sc.l.replace(/"/g,'');
    if(isRaster(id)){
      const tw=isTwin(id), half=color===1?' k-half':'';
      const img=(f,c,late)=>'<image class="'+c+'" '+(late?'data-href':'href')+'="assets/scenes/'+f+'.webp" x="0" y="0" width="400" height="300" preserveAspectRatio="xMidYMid meet"/>';
      let r='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 300" role="img" aria-label="'+label+'" class="k-raster'+(tw?' k-twin':'')+'">';
      if(color>0) r+=img(id,'k-wash k-img'+half+(tw?' k-fa':''));
      r+=img(id+'-line','k-ink k-img'+(tw?' k-fa':''));
      if(tw){
        // second frame: not requested until armTwins() has seen the first one on screen
        if(color>0) r+=img(id+'-b','k-wash k-img'+half+' k-fb',true);
        r+=img(id+'-b-line','k-ink k-img k-fb',true);
      }
      if(OV[id]) r+='<g class="k-move k-ov k-ov-'+id+'" fill="none" stroke="'+NAVY+'" stroke-linecap="round" stroke-linejoin="round">'+OV[id](color)+'</g>';
      return r+'</svg>';
    }
    let s='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 300" role="img" aria-label="'+label+'">';
    washes.forEach(w=>{s+='<path class="k-wash" fill="'+w[1]+'" d="'+w[0]+'"/>';});
    s+='<g fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">';
    sc.i.forEach(d=>{s+='<path class="k-ink" pathLength="1" d="'+d+'"/>';});
    s+='<path class="k-move" d="'+sc.m+'"/></g></svg>';
    return s;
  }
  // Browser only: once the first frame has faded in, fetch the second frame and, when it has loaded, start the alternation.
  function armTwins(panel,k){
    if(typeof document==='undefined'||!panel) return;
    const sv=panel.querySelector('svg.k-twin');
    const late=sv?sv.querySelectorAll('.k-fb[data-href]'):[];
    if(!late.length) return;
    const mq=typeof matchMedia==='function'&&matchMedia('(prefers-reduced-motion: reduce)').matches;
    if(mq||document.documentElement.dataset.shade==='epaper') return;
    setTimeout(function(){
      if(!panel.isConnected||panel.classList.contains('leaving')) return;
      let left=late.length;
      [].forEach.call(late,function(n){
        const u=n.getAttribute('data-href'),im=new Image();
        im.onload=function(){
          n.setAttribute('href',u);n.removeAttribute('data-href');
          if(--left===0&&panel.isConnected) sv.classList.add('k-twinon');
        };
        im.src=u;
      });
    },1800*(k||1));
  }
  return {ids:ids,svg:svg,isRaster:isRaster,isTwin:isTwin,armTwins:armTwins,overlays:Object.keys(OV)};
});
