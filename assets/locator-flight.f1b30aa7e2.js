/* Filter-connected facility tour. Previewing a stop never changes the working map. */
(function () {
  'use strict';
  const root = document.getElementById('lc-flight'), api = window.RCMLocator;
  if (!root || !api) return;
  const $ = s => root.querySelector(s), reduce = matchMedia('(prefers-reduced-motion: reduce)');
  const person = $('.lc-flight-person'), route = $('.lc-flight-route'), destination = $('.lc-flight-destination');
  const pause = $('.lc-flight-pause'), next = $('.lc-flight-next'), open = $('.lc-flight-open'), select = $('#lc-flight-service');
  const capabilities = [
    ['Find dialysis near your destination.', 'Choose a service and destination in the Finder. Explore listed facilities before arranging the rest of your trip.', 'Find matching care'],
    ['Connect before you book.', 'Open facility details for available contact information. Ask about a visiting dialysis session, records, schedule, and coverage.', 'Contact the center'],
    ['Stay close to your dialysis center.', 'Precisely mapped facility cards can list places to stay within 3 km. Contact the property to confirm access and rooms.', 'Explore nearby stays'],
    ['Plan the days between sessions.', 'Use nearby places and map layers to explore pharmacies, shops, landmarks, and transport around your care.', 'Explore the area'],
    ['Check conditions before traveling.', 'Facility details can show a five-day forecast. Use the hazard layers and confirm a backup plan with your care team.', 'Plan ahead'],
    ['Picture the neighborhood.', 'Tilt the map and turn on 3D buildings in Filters. Building outlines and heights depend on OpenStreetMap coverage.', 'See the surroundings'],
    ['Connect with blood services.', 'Open the Red Cross listing for published contact details. Confirm the blood service needed, requirements, and availability directly.', 'Open blood-service details'],
    ['Find financial assistance.', 'Explore the office and its official source. Confirm eligibility, documents, office hours, and the application process directly.', 'Open assistance office'],
    ['Arrange laboratory testing.', 'Contact this laboratory to confirm the requested tests, preparation instructions, hours, and result turnaround.', 'Open laboratory details'],
    ['Connect with a diagnostic laboratory.', 'Contact this diagnostic laboratory to confirm the testing service and how to arrange a visit or sample collection.', 'Open laboratory details'],
    ['Arrange dialysis around your trip.', 'Open the center’s details to contact the team. Confirm a visiting dialysis slot, schedule, required records, and payment or coverage before booking travel.', 'Open dialysis center']
  ];
  const savedStops = JSON.parse(document.getElementById('lc-flight-featured').textContent);
  const categoryNames = {hospitals:'Hospitals',hd:'Hemodialysis centers',blood:'Blood services','assist-local':'Financial assistance',laboratories:'Laboratories'};
  const kinds=Object.keys(categoryNames), showcase=[];
  for(let round=0;round<Math.max(...kinds.map(k=>savedStops.filter(s=>s.kind===k).length));round++)kinds.forEach(k=>{const s=savedStops.filter(s=>s.kind===k)[round];if(s)showcase.push(s);});
  let featuredMode = true, cycleServices = true, selectedKind = 'hospitals';
  const picker=$('#lc-flight-place'), cycle=$('.lc-flight-cycle');
  kinds.forEach(kind=>{const group=document.createElement('optgroup');group.label=categoryNames[kind]+' ('+savedStops.filter(s=>s.kind===kind).length+')';savedStops.filter(s=>s.kind===kind).forEach(s=>group.append(new Option(s.name,s.id)));picker.append(group);});
  function assistanceDetails(stop){
    let dialog=document.getElementById('lc-tour-office');if(dialog)dialog.remove();
    dialog=document.createElement('dialog');dialog.id='lc-tour-office';dialog.className='lc-tour-office';
    const p=stop.office.properties, title=document.createElement('h2');title.id='lc-tour-office-title';title.textContent=stop.name;dialog.setAttribute('aria-labelledby',title.id);
    const close=document.createElement('button');close.type='button';close.textContent='Close';close.addEventListener('click',()=>dialog.close());dialog.append(close,title);
    [p.address,p.precision,p.phone?'Contact: '+p.phone:'Phone not published. Check the official source for contact details.','Ask the office about eligibility, required documents, office hours, and the application process. Assistance is subject to assessment.'].forEach(t=>{const paragraph=document.createElement('p');paragraph.textContent=t;dialog.append(paragraph);});
    const source=document.createElement('a');source.textContent='Official assistance information';source.href=p.url||p.source;source.target='_blank';source.rel='noopener';dialog.append(source);
    const date=document.createElement('p');date.className='lc-tour-office-date';date.textContent='Directory snapshot: '+p.snapshot;dialog.append(date);document.body.append(dialog);dialog.showModal();
  }
  let rows = [], index = -1, current = null, previous = null, progress = 1, hold = 0, last = 0, frame = 0;
  let paused = reduce.matches, hover = false, focus = false, visible = true, manual = false, signature = '', step = 0;
  let mini = null, marker = null, mapReady = false, mapFailed = false;
  const project = c => [80 + (c.x - 116) * 26, 24 + (22 - c.y) * 18];
  const still = () => reduce.matches || document.documentElement.dataset.shade === 'epaper';
  const canRun = () => visible && !document.hidden && !still() && (manual || (!paused && !hover && !focus));
  function svgPosition(t) {
    if (!current) return;
    const a = project(previous || current), b = project(current), u = 1-t;
    const bend = Math.min(70, Math.hypot(b[0]-a[0], b[1]-a[1])*.35+18);
    const mid = [(a[0]+b[0])/2, Math.min(a[1],b[1])-bend];
    route.setAttribute('d', `M${a} Q${mid} ${b}`);
    person.setAttribute('transform', `translate(${u*u*a[0]+2*u*t*mid[0]+t*t*b[0]},${u*u*a[1]+2*u*t*mid[1]+t*t*b[1]})`);
    destination.setAttribute('cx',b[0]); destination.setAttribute('cy',b[1]);
    if (marker) {
      marker.setLngLat([current.x,current.y]);
      marker.getElement().firstElementChild.style.transform = `translateY(${-Math.sin(Math.PI*t)*65}px) scale(${1+Math.sin(Math.PI*t)*.12})`;
    }
  }
  function mapStop(animate) {
    if (!mapReady || !current) return;
    const target = {center:[current.x,current.y], zoom:current.precise ? 15.6 : 12.2, pitch:still()?0:52, bearing:-18};
    if (animate && !still()) mini.flyTo({...target,duration:1800,essential:false}); else mini.jumpTo(target);
    if (marker) marker.setLngLat(target.center);
    if (mini.getSource('tour-connection')) {
      const a = previous || current, points = [];
      for(let i=0;i<=40;i++){const t=i/40;points.push([a.x+(current.x-a.x)*t,a.y+(current.y-a.y)*t+Math.sin(Math.PI*t)*Math.min(.5,Math.abs(current.x-a.x)*.15)]);}
      mini.getSource('tour-connection').setData({type:'Feature',properties:{},geometry:{type:'LineString',coordinates:points}});
    }
  }
  function show(i, animate, user) {
    if (!rows.length) return;
    previous = current; index = (i+rows.length)%rows.length; current = rows[index];
    root.dataset.facility = current.id;
    if(featuredMode){selectedKind=current.kind;select.value=current.kind;}
    picker.value=savedStops.some(s=>s.id===current.id)?current.id:'';
    progress = animate && !still() ? 0 : 1; hold = 0; manual = !!user && progress < 1;
    const feature = capabilities[current.feature !== undefined ? current.feature : step++ % 6];
    $('.lc-flight-card h2').textContent = current.name;
    $('.lc-flight-service-name').textContent = current.service;
    $('.lc-flight-location').textContent = current.location + (current.precise ? ' · Mapped facility' : ' · Approximate location');
    $('.lc-flight-capability strong').textContent = feature[0];
    $('.lc-flight-capability p').textContent = feature[1];
    open.textContent = feature[2]; open.disabled = false;
    next.disabled = rows.length < 2;
    $('.lc-flight-count').textContent = `Stop ${index+1} of ${rows.length}`;
    person.removeAttribute('hidden'); destination.removeAttribute('hidden');
    $('.lc-flight-pins').querySelectorAll('circle').forEach((pin,n)=>pin.classList.toggle('is-current',n===index));
    svgPosition(progress); mapStop(animate); schedule();
  }
  function refresh() {
    const all = api.tourFacilities().filter(c=>c.x>=116 && c.x<=128 && c.y>=4 && c.y<=22);
    // A small geographic sample keeps the scene readable. Precise sites lead each tour.
    all.sort((a,b)=>Number(b.precise)-Number(a.precise)||b.y-a.y||a.x-b.x||a.id.localeCompare(b.id));
    const exact = all.filter(c=>c.precise), remaining = all.filter(c=>!c.precise);
    const picked = [], exactSlots = Math.min(8,exact.length);
    for(let i=0;i<exactSlots;i++)picked.push(exact[Math.floor(i*(exact.length-1)/Math.max(1,exactSlots-1))]);
    const pool = remaining.length ? remaining : exact.slice(8);
    const slots = Math.min(12-picked.length,pool.length);
    for(let i=0;i<slots;i++) picked.push(pool[Math.floor(i*pool.length/slots)]);
    // Requested showcase order. Match the hospital campus, never a mall or another branch.
    const featuredMatchers = [
      c => /university of santo tomas hospital/i.test(c.name) && /manila/i.test(c.location),
      c => /southern philippines? medical center/i.test(c.name) && /davao/i.test(c.location),
      c => /^chong hua hospital$/i.test(c.name) && /cebu/i.test(c.location),
      c => /st[.]? luke[’']?s medical center/i.test(c.name) && /quezon/i.test(c.location) && !/global|taguig/i.test(c.name),
      c => /philippine general hospital/i.test(c.name),
      c => c.id==='nhfr-DOH000000000044554',
      c => c.id==='nhfr-DOH000000000043351',
      c => c.id==='nhfr-DOH000000000053945'
    ];
    const featured = featuredMatchers.map(match => all.find(match)).filter(Boolean);
    // Respect the working filters: fall back to matching facilities when none of the showcase hospitals apply.
    if (featured.length) picked.splice(0,picked.length,...featured);
    if(featuredMode) picked.splice(0,picked.length,...(cycleServices?showcase:showcase.filter(s=>s.kind===selectedKind)));
    const services = api.tourServices(), active = services.filter(s=>s.selected).map(s=>s.id);
    if(select.options.length===2) services.forEach(s=>select.add(new Option(s.name,s.id)));
    select.value = featuredMode ? selectedKind : active.length===1 ? active[0] : '';
    const sig = picked.map(c=>c.id).join('|')+';'+(featuredMode?'featured:'+cycleServices+':'+(cycleServices?'all':selectedKind):active.join(','));
    if(sig===signature) return;
    signature=sig; rows=picked;
    $('.lc-flight-pins').replaceChildren();
    rows.forEach(c=>{const pin=document.createElementNS('http://www.w3.org/2000/svg','circle'), p=project(c);pin.setAttribute('cx',p[0]);pin.setAttribute('cy',p[1]);pin.setAttribute('r',3);$('.lc-flight-pins').append(pin);});
    if(!rows.length){current=null;index=-1;root.removeAttribute('data-facility');person.setAttribute('hidden','');destination.setAttribute('hidden','');route.setAttribute('d','M0 0');open.disabled=true;next.disabled=true;$('.lc-flight-count').textContent='No mapped stops';$('.lc-flight-card h2').textContent='No mapped facilities in these results.';$('.lc-flight-location').textContent='Try another service, search, or map area. Listings without coordinates remain in Centers.';$('.lc-flight-service-name').textContent='Your current filters';if(marker)marker.getElement().hidden=true;schedule();return;}
    if(marker)marker.getElement().hidden=false;
    const keep = current && rows.findIndex(c=>c.id===current.id);
    show(keep>=0?keep:0,false,false);
  }
  function tick(now) {
    frame=0;const dt=last?Math.min(80,now-last):0;last=now;
    if(current && canRun()){
      if(progress<1){progress=Math.min(1,progress+dt/1800);svgPosition(progress);if(progress===1)manual=false;}
      else {hold+=dt;if(hold>=6500&&rows.length>1)show(index+1,true,false);}
    }
    if(canRun()&&rows.length){if(!frame)frame=requestAnimationFrame(tick);}else last=0;
  }
  function schedule(){if(frame)cancelAnimationFrame(frame);frame=0;last=0;pause.textContent=paused||still()?'Play tour':'Pause tour';pause.setAttribute('aria-pressed',String(paused||still()));if(!canRun()&&mini)mini.stop();if(canRun()&&rows.length)frame=requestAnimationFrame(tick);}
  pause.addEventListener('click',()=>{paused=!paused;manual=false;if(still())paused=true;schedule();});
  next.addEventListener('click',()=>show(index+1,true,true));
  open.addEventListener('click',async()=>{paused=true;manual=false;schedule();if(!current)return;open.disabled=true;try{if(featuredMode){if(current.office)assistanceDetails(current);else await api.openFeaturedFacility(current);}else api.openTourFacility(current.id);}catch(e){$('.lc-flight-location').textContent='Could not open the listing. Please try again or use the Finder below.';}finally{open.disabled=false;}});
  select.addEventListener('change',()=>{
    const value=select.value;featuredMode=value==='featured'||kinds.includes(value);signature='';
    if(value==='featured'){cycleServices=true;cycle.checked=true;}else if(kinds.includes(value))selectedKind=value;
    if(value&&value!=='featured')api.selectTourService(value);
    refresh();if(featuredMode&&value!=='featured'){const i=rows.findIndex(s=>s.kind===value);if(i>=0)show(i,true,true);}
  });
  picker.addEventListener('change',()=>{const target=savedStops.find(s=>s.id===picker.value);if(!target)return;featuredMode=true;selectedKind=target.kind;signature='';refresh();show(rows.findIndex(s=>s.id===target.id),true,true);});
  cycle.addEventListener('change',()=>{cycleServices=cycle.checked;featuredMode=true;selectedKind=current&&current.kind||'hospitals';signature='';refresh();});
  root.addEventListener('mouseenter',()=>{hover=true;schedule();});root.addEventListener('mouseleave',()=>{hover=false;schedule();});
  root.addEventListener('focusin',()=>{focus=true;schedule();});root.addEventListener('focusout',()=>{setTimeout(()=>{focus=root.contains(document.activeElement);schedule();},0);});
  document.addEventListener('visibilitychange',schedule);reduce.addEventListener('change',()=>{if(still()){paused=true;progress=1;svgPosition(1);mapStop(false);}schedule();});
  new MutationObserver(()=>{if(still()){progress=1;svgPosition(1);mapStop(false);}schedule();}).observe(document.documentElement,{attributes:true,attributeFilter:['data-shade']});
  if('IntersectionObserver' in window)new IntersectionObserver(e=>{visible=e[0].isIntersecting;schedule();},{threshold:.15}).observe(root);
  window.addEventListener('rcm:locator-results',refresh);
  api.onCard(c=>{const i=rows.findIndex(r=>r.id===c.id);if(i>=0){paused=true;show(i,false,false);}});
  // Share the existing basemap and extrusion model; no additional map provider.
  api.onLayers(main=>{
    if(mini||mapFailed||!window.maplibregl)return;
    try {
      const sourceStyle=main.getStyle(), sources={};
      Object.entries(sourceStyle.sources).forEach(([id,s])=>{if(s.type==='vector'||s.type==='raster')sources[id]=JSON.parse(JSON.stringify(s));});
      const layers=sourceStyle.layers.filter(l=>!l.source||sources[l.source]).map(l=>JSON.parse(JSON.stringify(l)));
      const style={version:8,sources,layers,glyphs:sourceStyle.glyphs,sprite:sourceStyle.sprite};
      if(!style.sprite)delete style.sprite;if(!style.glyphs)delete style.glyphs;
      mini=new maplibregl.Map({container:$('.lc-flight-map'),style,center:current?[current.x,current.y]:[122,12],zoom:5,interactive:false,attributionControl:false,renderWorldCopies:false});
      mini.on('styleimagemissing',e=>{if(!mini.hasImage(e.id))mini.addImage(e.id,{width:1,height:1,data:new Uint8Array(4)});});
      mini.on('load',()=>{
        const proto=!!sources.protomaps, source=proto?'protomaps':sources.openmaptiles?'openmaptiles':null;
        if(source)mini.addLayer({id:'tour-buildings',type:'fill-extrusion',source,'source-layer':proto?'buildings':'building',minzoom:15,
          filter:proto?['in',['get','kind'],['literal',['building','building_part']]]:['!=',['get','hide_3d'],true],
          paint:{'fill-extrusion-color':'#6caaa8','fill-extrusion-height':['coalesce',['get',proto?'height':'render_height'],6],'fill-extrusion-base':['coalesce',['get',proto?'min_height':'render_min_height'],0],'fill-extrusion-opacity':.88}});
        mini.addSource('tour-connection',{type:'geojson',data:{type:'FeatureCollection',features:[]}});
        mini.addLayer({id:'tour-route',type:'line',source:'tour-connection',paint:{'line-color':'#e6b75d','line-width':3,'line-dasharray':[1.5,2]}});
        const el=document.createElement('div');el.className='lc-flight-map-person';el.innerHTML='<div><svg viewBox="-18 -42 36 48" aria-hidden="true">'+person.innerHTML+'</svg></div>';
        marker=new maplibregl.Marker({element:el,anchor:'bottom'}).setLngLat(current?[current.x,current.y]:[122,12]).addTo(mini);
        mapReady=true;root.classList.add('has-live-map');mapStop(false);svgPosition(progress);
      });
      mini.on('error',()=>{if(!mapReady){mapFailed=true;root.classList.remove('has-live-map');}});
      new ResizeObserver(()=>mini.resize()).observe($('.lc-flight-scene'));
    } catch(e){mapFailed=true;root.classList.remove('has-live-map');}
  });
  refresh();schedule();
})();
