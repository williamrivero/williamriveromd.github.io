// Reading tools for the December 2026 Observatory. Keep summaries with their source years.
(() => {
  const $ = (selector, root = document) => root.querySelector(selector);
  const all = (selector, root = document) => [...root.querySelectorAll(selector)];
  const node = (tag, text, cls) => {
    const el = document.createElement(tag);
    el.textContent = text;
    if (cls) el.className = cls;
    return el;
  };
  const data = JSON.parse($('#ob-data').textContent);
  const {facts:f,stats:presets} = data;
  const national = 'Philippines';
  const ph = data.region[national];
  const number = v => v == null ? 'No data available' : v.toLocaleString('en-US');
  const topics = {
    compare: ['How common is kidney disease?', `In 2023, an estimated ${presets[0][1]}% of Filipino adults aged 20 or older had chronic kidney disease (CKD), compared with ${f.world}% worldwide. The Global Burden of Disease study adjusts for age so countries can be compared.`],
    kidney: ['What does kidney care cost PhilHealth?', `In 2025, PhilHealth spent about ₱${Math.round(presets[4][1])} of every ₱100 in benefits on hemodialysis. Each session counts as a separate claim.`],
    diabetes: ['How does diabetes affect the kidneys?', `Diabetes can damage the tiny filters in the kidneys. The Philippine Renal Disease Registry linked about ${Math.round(f.pr.dn/10)} in 10 registered dialysis cases to diabetes in ${f.pr.asof}.`],
    risk: ['Who has high blood pressure?', `WHO estimated that ${presets[1][1]}% of Filipino adults aged 30 to 79 had high blood pressure in ${f.bpYear}. Among those with high blood pressure, ${presets[2][1]}% had it under control.`],
    causes: ['Why do kidneys fail?', `The Philippine Renal Disease Registry linked about ${Math.round((f.pr.dn+f.pr.htn)/10)} in 10 dialysis cases to high blood pressure or diabetes in ${f.pr.asof}. The causes can overlap.`],
    dialysis: ['How fast is dialysis growing?', `The Philippine Renal Disease Registry reported about ${number(f.pr.pts2023)} people on dialysis in 2023 and ${number(f.pr.pts2024)} in 2024. That is about ${Math.round((f.pr.pts2024/f.pr.pts2023-1)*100)}% more in one year. These figures are preliminary.`],
    deaths: ['How many people die of kidney disease?', `WHO estimates that about ${number(f.who[1])} people died of kidney diseases in the Philippines in ${f.who[0]}. Death certificates can list another underlying cause, such as diabetes.`],
    philhealth: ['What does PhilHealth pay for?', `PhilHealth paid for about ${number(f.sessions)} hemodialysis sessions in 2025. One person can have many sessions in a year.`],
    economics: ['How much do families pay?', `Households paid about ₱${Math.round(presets[5][1])} of every ₱100 spent on health care directly in 2025, according to the Philippine National Health Accounts. This covers all health care. An individual dialysis bill can vary.`],
    children: ['What about children?', `Six referral hospitals reported ${f.cases} children with advanced kidney disease (stage 5) in 2025. The Pediatric Nephrology Society figures cover only those hospitals.`],
    'new-hd-regions': ['Where are dialysis patients registered?', `The Department of Health regional tables recorded about ${number(ph.entries)} new hemodialysis entries in ${f.year}. Some centers report late, so the year of entry can differ from the year treatment started.`],
    nephrologists: ['Where are kidney specialists?', `The Philippine Society of Nephrology listed ${data.region["National Capital Region"].doctors} kidney specialists per million people in Metro Manila. The national figure was ${ph.doctors} per million in ${f.workforceYear}, using the 2024 census. Some specialists have no listed region.`],
    ages: ['Where are children’s kidney doctors?', `The ${f.workforceYear} list shows ${ph.children} pediatric kidney specialists per million children aged 0–14 nationally. Some doctors have no region listed, and families may travel for care.`],
    'regional-deaths': ['How do regional death rates compare?', `The Philippine Statistics Authority recorded about ${ph.gu} deaths per 100,000 people from kidney and other genitourinary conditions in 2023. This includes other urinary and reproductive conditions. Missing records affect regional comparisons, especially in BARMM.`],
    'regional-heart': ['Why does heart health matter?', `High blood pressure can damage both the heart and kidneys. The Philippine Statistics Authority attributed about ${Math.round(f.heartShare)} in 100 registered deaths in 2023 to heart and blood vessel diseases.`],
    'regional-infections': ['Why do infections matter?', `Kidney failure can weaken defenses against infection. The Philippine Statistics Authority recorded ${number(f.infections)} infection deaths across the whole population in 2023.`],
    provinces: ['Where are dialysis centers?', `The Kidney Care Finder listed about ${number(data.province[national].centers)} hemodialysis centers in December 2026. A listing cannot tell you whether a center has open slots. Confirm before visiting.`]
  };
  const sections = Object.keys(topics).map(id => document.getElementById(id)).filter(Boolean);
  const panel = node('div', '', 'ob-panel');
  panel.id = 'explore-statistics';
  panel.innerHTML = `
    <div class="ob-line"><strong>Explore the numbers</strong>
      <div class="ob-switch" role="group" aria-label="Reading mode">
        <button aria-pressed="false">Simple view</button><button aria-pressed="true">Detailed view</button>
      </div>
    </div>
    <div class="ob-find"><input type="search" aria-label="Find a statistic" placeholder="Search stats or places" autocomplete="off" maxlength="100" aria-controls="ob-results"><button id="ob-clear">Clear</button></div>
    <div class="ob-suggest">Try <button>Cebu</button><button>Kidney doctors</button><button>Dialysis cost</button></div>
    <div class="ob-status" role="status"></div><div id="ob-results" class="ob-results"></div>
    <details class="ob-questions"><summary>What would you like to know?</summary><div></div></details>
    <details id="ob-local"><summary>Your Kidney Health Report Card · Compare locations</summary>
      <div class="ob-line"><label>Compare by<select><option value="region">Region</option><option value="province">Province or area</option></select></label>
      <label>My location<select></select></label><label>Compare with<select></select></label>
      <label>Indicator<select></select></label></div>
      <div class="ob-message" role="status"></div>
      <div class="ob-report"></div>
      <div class="ob-actions"></div>
    </details>
    <details id="ob-explore"><summary>Explore trends and maps</summary>
      <p>Compare counts and rates across places. Choose Philippines only for national trends. HD means hemodialysis and PD means peritoneal dialysis.</p></details>
    <details id="ob-learn"><summary>Why are these numbers different?</summary></details>
    <details id="ob-key"><summary>Understanding the data</summary></details>
    <details id="ob-visual"><summary>Picture a percentage</summary>
      <label>Choose a statistic<select></select></label>
      <div class="ob-picture" aria-live="polite"></div>
    </details><button id="ob-copy">Copy view link</button><button id="ob-reset">Reset selections</button>`;
  $('#about-data').before(panel);
  const link = (id, title) => {
    const a = node('a', title);
    a.href = '#' + id;
    return a;
  };
  const index = [];
  const normalize = s => s.normalize('NFD').replace(/[\u0300-\u036f,]/g,'').toLowerCase().replace(/[^a-z0-9]+/g,' ').trim();
  for (const section of sections) {
    const [question, answer] = topics[section.id];
    $('.ob-questions div',panel).append(link(section.id, question));
    const title = $('h2',section).textContent;
    for (const [i,h] of all('h3',section).entries()) {
      if (!h.id) h.id = section.id + '-chart-' + (i+1);
      let body = h.textContent;
      for (let el = h.nextElementSibling; el && el.tagName !== 'H3'; el = el.nextElementSibling)
        body += ' ' + el.textContent;
      index.push([h.id, h.textContent, normalize(title+' '+body)]);
    }
    index.push([section.id,question,normalize(question+' '+answer+' '+section.textContent)]);
    const brief = node('div','','ob-brief');
    const toggle = node('button','See charts and sources');
    toggle.setAttribute('aria-expanded','false');
    toggle.onclick = () => expand(section,!section.classList.contains('ob-open'));
    brief.append(node('p',answer),toggle,link(panel.id,'All topics ↑'));
    $('h2',section).after(brief);
  }
  function expand(section,on) {
    section.classList.toggle('ob-open',on);
    const b = $('.ob-brief button',section);
    b.setAttribute('aria-expanded',String(on));
    b.textContent = on ? 'Hide details' : 'See charts and sources';
  }
  const modes = all('.ob-switch button',panel);
  modes.forEach((b,i) => b.onclick = () => {
    document.body.classList.toggle('ob-simple', i===0);
    modes.forEach(m => m.setAttribute('aria-pressed',String(m===b)));
    sections.forEach(s => expand(s,false));
    save(panel.id);
  });
  function reveal(hash) {
    const target = document.getElementById(hash.slice(1));
    const s = target?.closest('.hs-sec');
    if (s && (target !== s || search.value.trim()) && $('.ob-brief',s)) expand(s,true);
  }


  const search = $('input',panel);
  function chartIdForVisual(section) {
    return ({kidney:'philhealth-chart-2',economics:'economics-chart-1'})[section] || section+'-chart-1';
  }
  const visual = $('#ob-visual select');
  const stats = data.stats;
  stats.forEach(([label])=>visual.add(new Option(label)));
  visual.onchange = () => {
    const [label,p,id,unit] = stats[visual.selectedIndex];
    const grid = node('div','','ob-grid');
    grid.setAttribute('aria-hidden','true');
    const people = !unit.startsWith('pesos');
    for (let i=0;i<100;i++) grid.append(node('i','',(people?'person ':'')+(i<Math.round(p)?'filled':'')));
    const caption = node('div','');
    const n = p>0 ? Math.round(100/p) : 0;
    caption.append(node('strong',p+'%'),node('p',label),
      node('p','About '+Math.round(p)+' in 100 '+unit+' ('+(n && Math.abs(100/n-p)<2?'roughly 1 in '+n:'roughly '+Math.round(p/10)+' in 10')+'). Each symbol represents 1%, rounded to the nearest whole symbol.'),
      link(id,'See data and source →'));
    caption.lastChild.href='#'+chartIdForVisual(id);
    $('.ob-picture').replaceChildren(grid,caption);
  };
  visual.onchange();

  // Match by subject so inserting a new chart cannot shift another chart’s explanation.
  const notes = [
    [/How common/, 'The bars compare adults with CKD after accounting for differences in age. The Philippines is above the world estimate, close to Indonesia.'],
    [/How many die/, 'The rates compare equal-sized groups of adults with the same age distribution. The Philippine rate is more than twice the world rate.'],
    [/Who gets treated/, 'The bars count people receiving dialysis or living with a transplant. A low rate can reflect limited access or incomplete reporting.'],
    [/High blood sugar is/, 'More adults had high fasting blood sugar in 2023 than in 1998. A single high reading needs follow-up to confirm diabetes.'],
    [/Who has high/, 'Older adults had high readings more often. Urban and wealth groups overlap with the age groups, so adding the bars would count people twice.'],
    [/Diabetes: the care/, 'Each step uses a different age group or source. You cannot subtract the bars to count people who dropped out of care. An empty step means data are missing.'],
    [/pressure: the care/, 'The first percentage covers everyone aged 30 to 79. The next three cover only people with high blood pressure. About 1 in 6 of that group had it under control.'],
    [/Blood fats/, 'Low HDL was the most common finding. The same person can have several abnormal results, so the percentages can add up to more than 100.'],
    [/pressure measured/, 'Older groups more often had a high reading at the survey visit. People whose medicine lowered their pressure may have a normal reading here.'],
    [/^Weight/, 'The two obesity bars use different weight thresholds for the same adults. The lower Asia-Pacific threshold includes more people.'],
    [/lost their kidneys/, 'High blood pressure and diabetes together account for most recorded causes among dialysis patients. People unable to start dialysis are missing from this group.'],
    [/causes kidney disease deaths/, 'Diabetes leads in this estimate of CKD deaths. The dialysis chart counts a different group, so the rankings can differ.'],
    [/growing fast/, `The registry reported ${number(f.pr.pts2024-f.pr.pts2023)} more people on dialysis in 2024 than in 2023. That difference includes changes in who remained on treatment. The totals are preliminary.`],
    [/New patients entered/, 'The first chart groups records by year of entry. The second divides the 2025 entries by age. Late reporting can move a patient into a later year.'],
    [/Hepatitis/, 'The percentages cover people tested at entry. A positive result cannot tell us where or when an infection began.'],
    [/Top 10 causes/, 'The tenth category includes kidney failure alongside other conditions. Registrations are still coming in, so the 2025 ranking may change.'],
    [/Deaths from kidney/, 'WHO estimates roughly twice as many deaths in 2023 as in 2000. Population growth and aging contribute to the increase in counts.'],
    [/Top 10 medical/, 'One person can have several claims. This shows what PhilHealth paid for and cannot tell us how common each illness is.'],
    [/Top 10 procedures/, 'A person having dialysis three times a week can account for 156 claims in a year. Frequent sessions help explain the large bar.'],
    [/Where the money/, 'These are the ten most frequently claimed procedures sorted by spending. A long bar can reflect many claims, a large payment per claim, or both.'],
    [/Who pays for health/, `Imagine ₱100 spent on health care. Households paid about ₱${Math.round(presets[5][1])} directly. The other ₱${100-Math.round(presets[5][1])} came through government, insurance and other schemes.`],
    [/Dialysis benefit/, 'The bars show the benefit per session. Actual bills vary. The preliminary study calculates average patient payments separately from average charges.'],
    [/Who pays for noncommunicable/, 'Households paid a larger share for outpatient visits than for hospital care. These 2018 figures predate the recent benefit increases.'],
    [/children.s kidneys/, 'The bars count children seen by participating hospitals. Referral hospitals often see complex cases, so the mix may differ elsewhere.'],
    [/transplants in children/, 'Only a few operations were reported each year. A change of just a few children can make a large difference to a bar.'],
    [/^New hemodialysis/, 'The rates account for population size. Differences in reporting and patients traveling for care can also affect rankings.'],
    [/^Nephrologists/, 'These are listed kidney doctors for each million residents. Some doctors have no region recorded. Zero listed leaves actual access uncertain.'],
    [/^Pediatric/, 'Only children aged 0 to 14 count in the population here. A doctor may also see children from neighboring regions.'],
    [/older adults/, 'Longer bars mean a larger share of residents are at least 60. Older populations may need more kidney care even where few specialists are listed.'],
    [/Genitourinary/, 'These records include urinary and reproductive diseases as well as kidney disease. Age and missing registrations, especially in BARMM, affect comparisons.'],
    [/Diabetes deaths/, 'The bars count deaths recorded under diabetes. Kidney complications may also have been present. Incomplete registration can make a region appear unusually low.'],
    [/Heart and blood/, 'This broad group includes heart attacks and strokes. Regions with older populations can have higher rates because age affects risk.'],
    [/Hypertensive/, 'These deaths are already part of the heart and blood vessel total above. Adding the charts would double-count them.'],
    [/^Infection/, 'The total includes pneumonia, tuberculosis and COVID-19 across the population. Missing registrations lower the recorded rate, especially in BARMM.'],
    [/^Tuberculosis/, 'Tuberculosis is one part of the infection total above. Each rate uses the whole regional population, including people without kidney disease.'],
    [/centers per million/, 'A small province can rank high with one center. A large and a small clinic each count once. Shading cannot tell you about open appointments.'],
    [/What kind/, 'One hospital may offer several treatments. Home dialysis needs fewer clinic visits, so provider counts alone cannot show how many patients can receive care.']
  ];

  function button(title, action) {
    const b = node('button', title);
    b.type = 'button';
    b.onclick = action;
    return b;
  }
  function disclosure(title, id) {
    const box = node('details','');
    if (id) box.id = id;
    box.append(node('summary', title));
    return box;
  }
  const slug = name => normalize(name).replaceAll(' ','-');
  const chartId = key => key.replace(/-(\d+)$/, '-chart-$1');
  const guide = {
    units: ['People, entries or sessions?', [
      [number(f.pr.pts2024),'people on dialysis · preliminary PRDR 2024'],
      [number(f.age.total),`new HD and PD entries · DOH age table ${f.year}`],
      [number(f.sessions),'paid hemodialysis sessions · PhilHealth 2025']],
      `One fictional patient attending three times a week for 52 weeks accounts for 156 sessions. The age table includes ${number(f.age.hd_total)} hemodialysis (HD) and ${number(f.age.pd_total)} peritoneal dialysis (PD) entries. The separate regional table reports ${number(ph.entries)} HD entries. The tables disagree. Keep each total with its own table.`,'dialysis'],
    deaths: ['Registered deaths or modeled estimates?', [
      [number(f.guDeaths),'PSA registered genitourinary deaths · all ages, 2023'],
      [number(f.who[1]),`WHO kidney disease deaths · all ages, ${f.who[0]}`],
      [number(f.gbd),'GBD chronic kidney disease deaths · ages 20+, 2023']],
      'PSA registration can miss deaths. Genitourinary diseases include conditions beyond kidney failure. WHO and the Global Burden of Disease study use models to estimate missing deaths and assign causes. Check age ranges and definitions. An age-standardized rate uses a common age distribution, unlike a crude rate.','deaths'],
    sugar: ['High blood sugar or diabetes?', [
      [f.high.high+'%',`high fasting glucose at one visit · ages 20+, FNRI ${f.high.year}`],
      [f.dm.prev18+'%',`estimated diabetes · ages 18+, NCD-RisC ${f.dm.year}`],
      [f.dm.prev30+'%',`estimated diabetes · ages 30+, NCD-RisC ${f.dm.year}`]],
      'One survey reading alone cannot establish a clinical diagnosis. People treated for diabetes can have a lower reading. A model can include treated people. These figures cover different years and age groups.','diabetes'],
    incidence: ['Prevalence or incidence?', [['20','people already living with a condition'],['3','new cases during the next year']],
      'In this example, 20 existing cases contribute to prevalence at the start. The three new cases contribute to incidence during the year among those at risk. A registry can receive older cases late, so entry date alone cannot establish incidence.','dialysis'],
    rates: ['Counts or rates?', ['Metro Manila','Batanes'].map(name => [number(data.province[name].centers)+' listed',name+' · '+data.province[name].density+' per million']),
      'Divide listed centers by population and multiply by one million. A small population can give a high rate with just one facility. The rate tells us nothing about available slots.','provinces'],
    missing: ['Zero or missing?', [['0 confirmed','The source checked and found none.'],['0 listed','No matching listing in this source.'],['Missing','No value was supplied.'],['Incomplete','Only some records arrived.'],['Not applicable','The measure does not apply.']],
      'A blank cannot be treated as zero. For example, a provider may practice in an area without a region recorded on the list.','nephrologists'],
    points: ['Percentage points or relative change?', [['10% → 15%','Example share'],['+5 points','15 minus 10'],['+50%','5 divided by 10']],
      'Subtract shares to get the difference in percentage points. Divide the difference by the starting share for relative change. A zero starting share has no defined relative change.','ages']
  };
  for (const [id,[title,items,text,target]] of Object.entries(guide)) {
    const item = disclosure(title,'why-'+id);
    const dl = node('dl','','ob-pairs');
    for (const [k,v] of items) dl.append(node('dt',k),node('dd',v));
    item.append(dl,node('p',text),link(target,'See the figures →'));
    if (id==='sugar') {
      const a = node('a','Diabetes testing · NIDDK ↗');
      a.href='https://www.niddk.nih.gov/health-information/diabetes/overview/tests-diagnosis';
      item.append(' · ',a);
    }
    $('#ob-learn').append(item);
  }

  const labels = {
    record:['Official administrative record','An agency counted registered events, services or claims. One person may appear many times.'],
    registry:['Registry','Participating programs submit case records. Entry can follow the first treatment.'],
    survey:['Population survey','A sample represents a defined population. Sampling and measurement affect the result.'],
    census:['Population census','The census counts residents. Age tables here cover household residents only.'],
    model:['Modeled estimate','A statistical model combines observations and assumptions. Estimates have uncertainty.'],
    list:['Facility or provider listing','A listing cannot confirm staffing, operating status or appointments.'],
    derived:['Derived calculation','A ratio or share calculated from source counts. Check its denominator.'],
    final:['Final','The issuing organization describes this release as final.'],
    prelim:['Preliminary','Early findings may change after review.'],
    provisional:['Provisional','Further records or revisions may change the count.'],
    incomplete:['Incomplete reporting','Missing records can lower observed counts.'],
    limited:['Limited coverage','Only specified institutions, listings or populations are represented.'],
    historical:['Historical data','Older periods or boundaries may differ from today’s.'],
    missing:['No data available','No usable observation or denominator is available.'],
    different:['Not directly comparable','Definitions, ages, periods or reporting methods differ.']
  };
  function badge(key) {
    const [title,help] = labels[key];
    const b = disclosure(title);
    b.className='ob-badge';
    b.append(node('p',help));
    return b;
  }
  $('#ob-key').append(node('p','Select a label for its meaning. Source dates describe the data unless marked as a release or review date.'));
  for (const k of Object.keys(labels)) $('#ob-key').append(badge(k));

  // Chart metadata follows the existing section-chart-number anchors.
  const metadata = {};
  function describe(keys, tags, sources, warning, lesson) {
    for (const key of keys.split(' ')) metadata[chartId(key)] = {
      tags:tags.split(' '), sources:sources.split(' '), warning, lesson
    };
  }
  describe('compare-1 compare-2','model different','gbd_ckd_2023','Age-standardized estimates for adults aged 20+.','deaths');
  describe('compare-3','survey limited','isn_gkha_osea_2023','Kidney replacement therapy includes dialysis and transplantation. Access affects counts.','rates');
  describe('diabetes-1 diabetes-2','survey','fnri_ar_2023 fnri_nns_2023','One survey reading cannot confirm diabetes.','sugar');
  describe('diabetes-3','model different','ncdrisc_dm_2024 idf_atlas_2025','Age ranges and definitions differ across steps.','sugar');
  describe('risk-1','model derived','who_gho','Control applies only to adults with hypertension.','points');
  describe('risk-2','survey','fnri_nns_2023','A person may have several abnormal results.','points');
  describe('risk-3 risk-4','survey','fnri_nns_2023_p1','Compare only matching age groups and thresholds.','points');
  describe('causes-1','registry limited','prdr_2025','Only registered dialysis patients are included.','incidence');
  describe('causes-2','model different','gbd_results_2023','All ages. Cause assignments can differ from death certificates.','deaths');
  describe('dialysis-1','registry prelim','prdr_2025','People reported on treatment, including continuing patients.','units');
  describe('dialysis-2 dialysis-3','registry incomplete different','doh_registry_tables','Entry can follow treatment. Totals differ across DOH tables.','units');
  describe('deaths-1','record provisional','psa_cod_2025','The urinary disease category includes diagnoses beyond kidney failure.','deaths');
  describe('deaths-2','model different','who_ghe_2023','WHO estimates include adjustments for missing records.','deaths');
  describe('philhealth-1 philhealth-2 philhealth-3','record','philhealth_snc_2025','Claims can repeat per patient. Benefits paid differ from household expenses.','units');
  describe('economics-1','derived','psa_pnha_2025','National spending includes all health conditions.','points');
  describe('economics-2','record prelim','pids_hefp_hd_2026','The reimbursement rate differs from the amount a patient pays.','units');
  describe('economics-3','survey historical','pids_dp_2023_01','The survey predates recent benefit increases.','points');
  describe('children-1 children-2','registry limited historical','pnsp_registry_2022','Participating referral hospitals cannot represent all Filipino children.','missing');
  describe('new-hd-regions-1','registry derived incomplete','doh_registry_tables psa_popcen_2024','Reporting varies, especially in BARMM. Entry date can differ from treatment start.','incidence');
  describe('nephrologists-1 ages-1','list derived limited','psn_nephrologists_2026 psa_popcen_2024 psa_popcen_2024_age','Zero listed does not prove absence. Some specialists have no assigned region.','missing');
  describe('ages-2','census derived','psa_popcen_2024_age','Age shares exclude institutional residents.','points');
  describe('regional-deaths-1 regional-deaths-2 regional-heart-1 regional-heart-2 regional-infections-1 regional-infections-2','record derived incomplete historical','psa_deaths_region_2023 psa_popcen_2024','Crude rates. Registration gaps are especially large in BARMM. Low rates may reflect missing deaths.','deaths');
  describe('provinces-1 provinces-2','list limited','rcm_finder_hd doh_licensed_hospitals_2025 psa_popcen_2024','Verify services before travel. Small populations can inflate rates. Listings do not measure capacity.','rates');

  function reference(k) {
    const {label,url} = data.sources[k];
    const item = node(url?'a':'span',label);
    if (url) item.href=url;
    return item;
  }
  // Take a snapshot when a reader adds a chart. Later filter changes must
  // never change the data or citation of an earlier selection.
  const research=disclosure('Build your own report · Downloads and citations','ob-research');
  $('#ob-explore').after(research);
  const library=new Map(), selections=new Map();
  const canonical=$('link[rel=canonical]').href;
  const today=()=>new Date().toLocaleDateString('en-US',{dateStyle:'long'});
  const sourcesOf=item=>item.sources.map(k=>data.sources[k]);
  const credits=item=>sourcesOf(item).map(s=>[s.label,s.url].filter(Boolean).join(' ')).join('\n');
  const clean=text=>text.replace(/\s+/g,' ').trim();

  function chartSnapshot(h,meta) {
    const rows=[];
    const cap=h.nextElementSibling;
    let context=clean(cap.textContent);
    for(let block=cap;block && block.tagName!=='H3';block=block.nextElementSibling){
      for(const el of all('.hs-row,.hs-casc-step,.hs-finleg li',block)){
        if(el.matches('.hs-row')){
          const group=el.closest('.hs-grid2')===block?el.parentElement.previousElementSibling?.textContent:'';
          rows.push({label:[group,$('.hs-name',el).firstChild.textContent].filter(Boolean).join(' · '),
            display:$('.hs-val',el).textContent,detail:el.dataset.tip||''});
        } else if(el.matches('li')){
          rows.push({label:el.lastChild.textContent.trim(),display:$('b',el).textContent});
        } else {
          rows.push({label:['l','s','who'].map(k=>$('.hs-casc-'+k,el)?.textContent).filter(Boolean).join(' · '),
            display:$('.hs-casc-n',el).textContent});
        }
      }
    }
    const province=h.id==='provinces-chart-1';
    if(province)context='Listed hemodialysis centers per million residents · '+data.measures.find(m=>m.id==='density').year+' · 2024 census. Bars show the ten highest and ten lowest rates among areas with at least one listing. CSV includes all areas.';
    if(h.id==='economics-chart-2')context='PhilHealth hemodialysis reimbursement per session. '+context;
    if(h.id==='dialysis-chart-3')context=context.split(';')[0]+'.';
    context=context.split('; the line')[0].replace(/(?:Hover|Tap or point|Tap a row)[^.]*\./gi,'');
    return {title:clean(h.textContent),context:clean(context),
      rows,province,sources:meta.sources,warning:meta.warning,url:canonical+'#'+h.id};
  }

  function citation(item,style) {
    const title='Kidney Health Observatory · '+item.title+(item.unit?' · '+item.context:'');
    if(style==='APA')return 'Renal Care Matters. (n.d.). '+title+' [Chart]. Retrieved '+today()+', from '+item.url;
    const d=new Date(), date=[d.getFullYear(),d.toLocaleString('en-US',{month:'short'}),d.getDate()].join(' ');
    return 'Renal Care Matters. '+title+' [chart on the Internet]. [cited '+date+']. Available from: '+item.url;
  }
  function csv(item) {
    const rows=item.province?places('province').map(label=>{
      const {density,centers,pop}=data.province[label];
      return {label,display:number(density),count:centers,pop};
    }):item.rows;
    const lines=[['Chart','Context','Label','Value','Display','Count','Population','Detail','Limitations','Sources','Checked','URL']];
    for(const r of rows){
      const raw=r.display.replace(/[,₱%B]/g,'');
      lines.push([item.title,item.context,r.label,/^\d+(\.\d+)?$/.test(raw)?raw:'',r.display,
        r.count,r.pop,r.detail,item.warning,credits(item),data.checked,item.url]);
    }
    const quote=v=>'"'+String(v??'').replace(/^([\s]*[=+@-])/,"'$1").replaceAll('"','""')+'"';
    return new Blob(['\uFEFF',lines.map(line=>line.map(quote).join(',')).join('\r\n')],{type:'text/csv;charset=utf-8'});
  }

  // Standalone vector artwork, including the canonical Care Loop paths.
  function artwork(item,focus=null) {
    const esc=v=>String(v).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;');
    const pen=document.createElement('canvas').getContext('2d');
    const navy='#071B42',teal='#006960',ivory='#FAF7F0';
    let ink='',y=0;
    function text(t,x,base,size,color=navy,weight=600,end=false){
      ink+='<text x="'+x+'" y="'+base+'" font-size="'+size+'" fill="'+color+'" font-weight="'+weight+'" text-anchor="'+(end?'end':'start')+'">'+esc(t)+'</text>';
    }
    function wrap(t,width,size,color=navy,x=50,weight=400){
      pen.font=weight+' '+size+'px Arial';
      let line='';
      for(const word of clean(t).split(' ')){
        if(line && pen.measureText(line+' '+word).width>width*.94){
          text(line,x,y+=Math.ceil(size*1.26),size,color,weight);
          line='';
        }
        line+=(line?' ':'')+word;
      }
      text(line,x,y+=Math.ceil(size*1.26),size,color,weight);
    }
    function mark(x,top,width){
      ink+=data.symbol.replace('<svg ','<svg x="'+x+'" y="'+top+'" width="'+width+'" height="'+width+'" ');
    }
    const source=[...new Set(sourcesOf(item).map(s=>s.label.split('. ')[0]))].join(' · ');
    if(focus){
      ink+='<circle cx="1018" cy="217" r="128" fill="'+ivory+'"/>';
      mark(902,101,232);
      text('RENAL CARE MATTERS    /    KIDNEY HEALTH OBSERVATORY',50,61,22,'#8EE6DA');
      y=86;
      wrap(item.title,808,35,ivory,50,700);
      text(focus.display,50,y+=102,92,'#FFD586',800);
      wrap(focus.label,810,32,ivory,50,700);
      y=Math.max(y+15,348);
      wrap(item.unit||item.context.split(' Bars show')[0],1100,23,ivory);
      y+=10;
      wrap(item.warning,1100,22,'#B8DAD9');
      y+=12;
      wrap(source+' · Checked '+data.checked,1100,19,'#B8DAD9');
      text('renalcarematters.com/health-statistics',50,y+=35,21,ivory);
      y+=30;
    } else {
      mark(40,18,82);
      text('Renal Care Matters   /   Kidney Health Observatory',138,70,24,teal);
      y=93;
      wrap(item.title,1100,35,navy,50,700);
      wrap(item.context,1100,23);
      y+=25;
      if(item.province){
        const palette=['url(#hs-hatch)','#d3ecec','#9fd3d3','#5fb0b3','#2a7f86','#0f4f56'];
        const atlas=$('#provinces .hs-map').cloneNode(true);
        atlas.setAttribute('x','110');
        atlas.setAttribute('y',y);
        atlas.setAttribute('width','390');
        atlas.setAttribute('height','674');
        $('.hs-map-lab',atlas)?.remove();
        $('.hs-hb',atlas).setAttribute('fill','#eee');
        $('.hs-hl',atlas).setAttribute('stroke','#858e99');
        for(const path of all('.hs-map-g path',atlas)){
          path.setAttribute('fill',palette[path.className.baseVal.match(/s(\d)/)[1]]);
          path.setAttribute('stroke','#fff');
          path.removeAttribute('data-tip');
        }
        ink+=new XMLSerializer().serializeToString(atlas);
        text('Centers per million residents',605,y+165,26);
        all('#provinces .hs-mapkey li').forEach((li,i)=>{
          ink+='<rect x="605" y="'+(y+195+i*48)+'" width="54" height="28" fill="'+palette[i]+'"/>';
          text(li.textContent,680,y+218+i*48,23);
        });
        text('Map · faeldon/philippines-json-maps (MIT)',605,y+545,18);
        y+=706;
      }
      const magnitude=r=>parseFloat(r.display.replace(/[,₱]/g,''))||0;
      const max=Math.max(...item.rows.map(magnitude),0.001);
      for(const row of item.rows){
        const start=y;
        wrap(row.label,480,21,navy,50,600);
        const mid=(start+y)/2+5;
        ink+='<rect x="546" y="'+(mid-9)+'" width="440" height="18" rx="4" fill="#E3EFED"/>';
        ink+='<rect x="546" y="'+(mid-9)+'" width="'+(440*magnitude(row)/max)+'" height="18" rx="4" fill="'+teal+'"/>';
        text(row.display,1150,mid+8,22,navy,700,true);
        y+=16;
      }
      y+=12;
      wrap(item.warning,1100,22,teal,50,600);
      for(const s of sourcesOf(item))wrap(s.label,1100,18);
      text('Checked '+data.checked+'   ·   renalcarematters.com/health-statistics',50,y+=40,19,teal);
      y+=36;
    }
    const height=focus?630:y;
    const scale=Math.min(1,height/y);
    return new Blob(['<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="'+height+'" viewBox="0 0 1200 '+height+'" font-family="Arial,sans-serif"><title>'+esc(item.title)+'</title><desc>'+esc(item.url+' '+credits(item))+'</desc><rect width="100%" height="100%" fill="'+(focus?navy:'#fff')+'"/><g transform="translate('+(600*(1-scale))+' 0) scale('+scale+')">'+ink+'</g></svg>'],{type:'image/svg+xml'});
  }
  async function raster(svg,scale=2) {
    // WebKit can reject decode() on SVG blob URLs. Load the self-contained
    // vector as a data URL before drawing to a same-origin canvas.
    const image=new Image();
    const url='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(await svg.text());
    await new Promise((resolve,reject)=>{
      image.onload=resolve;
      image.onerror=reject;
      image.src=url;
    });
    const canvas=document.createElement('canvas');
    canvas.width=image.naturalWidth*scale;
    canvas.height=image.naturalHeight*scale;
    canvas.getContext('2d').drawImage(image,0,0,canvas.width,canvas.height);
    return new Promise((resolve,reject)=>canvas.toBlob(b=>b?resolve(b):reject()));
  }
  function download(blob,name){
    const a=node('a','');
    a.href=URL.createObjectURL(blob);
    a.download=name;
    document.body.append(a);
    a.click();
    a.remove();
    setTimeout(()=>URL.revokeObjectURL(a.href),60000);
  }

  function exportTools(getItem) {
    const box=disclosure('Export and cite');
    box.className='ob-export';
    box.ontoggle=()=>{
      if(!box.open)return;
      const item=getItem(), stem='rcm-'+slug(item.title).slice(0,68);
      const feedback=node('div','');
      feedback.setAttribute('role','status');
      const run=(title,fn)=>button(title,async()=>{
        feedback.textContent='';
        try {feedback.textContent=(await fn())||'';}
        catch {feedback.textContent='This browser could not finish that action. Try SVG or select the citation below to copy it manually.';}
      });
      const cite=node('p','','ob-citation');
      const style=node('select','');
      style.add(new Option('APA'));style.add(new Option('Vancouver'));
      style.onchange=()=>cite.textContent=citation(item,style.value);
      style.onchange();
      const format=node('label','Cite this Observatory chart');
      format.append(style);
      const picker=node('label','Statistic for share card');
      const row=node('select','');
      item.rows.forEach(r=>row.add(new Option(r.label+' · '+r.display)));
      const phRow=item.rows.findIndex(r=>r.label===national);
      if(phRow>=0)row.selectedIndex=phRow;
      picker.append(row);
      const tools=node('div','','ob-actions');
      const copy=async text=>{await navigator.clipboard.writeText(text);return 'Copied.';};
      tools.append(run('PNG',async()=>download(await raster(artwork(item)),stem+'.png')),
        run('SVG',()=>download(artwork(item),stem+'.svg')),
        run('CSV',()=>download(csv(item),stem+'.csv')),
        run('Copy chart and source',async()=>{
          const text=[item.title,item.context,item.warning,credits(item),item.url].join('\n');
          if(!window.ClipboardItem || !navigator.clipboard?.write){
            await copy(text);return 'Source copied. Download PNG for the image.';
          }
          await navigator.clipboard.write([new ClipboardItem({'image/png':raster(artwork(item)),
            'text/plain':new Blob([text],{type:'text/plain'})})]);
          return 'Chart copied with sources. Paste into a document or slide.';
        }));
      if(!research.contains(box))tools.append(run('Add to report',()=>addItem(item)),link(research.id,'View report'));
      const body=node('div','');
      body.append(tools,feedback,picker,run('Download share card',async()=>{
        const r=item.rows[row.selectedIndex];
        download(await raster(artwork(item,r),1),stem+'-'+slug(r.label)+'.png');
      }),format,cite,run('Copy citation',()=>copy(cite.textContent)),
      run('Copy sources',()=>copy(credits(item))));
      box.replaceChildren(box.firstChild,body);
    };
    return box;
  }

  const menu=node('select',''), chosen=node('ol',''), reportStatus=node('div','');
  reportStatus.setAttribute('role','status');
  const reportLabel=node('label','Choose a chart');
  reportLabel.append(menu);
  const printSelection=button('Print report or save as PDF',()=>{
    $('#ob-print')?.remove();
    const print=node('div','');
    print.id='ob-print';
    for(const item of selections.values()){
      const sheet=node('article','');
      if(item.card){
        sheet.append(...item.card.cloneNode(true).childNodes);
        all('details',sheet).forEach(d=>d.open=!d.matches('.ob-badge'));
        all('[id]',sheet).forEach(el=>el.removeAttribute('id'));
      } else {
        const logo=node('img','','ob-logo');
        logo.src='/brand/care-loop-v2/master/rcm-horizontal-color.svg';
        logo.alt='Renal Care Matters';
        sheet.append(logo,node('h3',item.title),node('p',item.context));
        const table=node('table','');
        for(const r of item.rows){
          const tr=table.insertRow();
          tr.append(node('th',r.label),node('td',r.display));
        }
        sheet.append(table,node('p',item.warning));
        for(const k of item.sources){
          const p=node('p','');
          p.append(reference(k));
          sheet.append(p);
        }
      }
      sheet.append(node('p','Kidney Health Observatory · Checked '+data.checked+' · Generated '+today()+' · '+item.url,'ob-foot'));
      print.append(sheet);
    }
    document.body.append(print);
    window.addEventListener('afterprint',()=>print.remove(),{once:true});
    window.print();
  });
  function refreshList(){
    chosen.replaceChildren();
    printSelection.disabled=!selections.size;
    for(const [key,item] of selections){
      const li=node('li',item.title+' · '+item.context);
      const remove=button('Remove',()=>{
        selections.delete(key);refreshList();menu.focus();
      });
      remove.setAttribute('aria-label','Remove '+li.textContent);
      li.append(remove);chosen.append(li);
    }
    reportStatus.textContent=selections.size+' selected';
  }
  function addItem(item){
    if(selections.has(item.url))return 'Already in your report.';
    selections.set(item.url,item);refreshList();
    return 'Added to your report ('+selections.size+').';
  }
  function setupResearch(){
    for(const id of library.keys())menu.add(new Option(clean(document.getElementById(id).textContent),id));
    const exports=exportTools(()=>library.get(menu.value)());
    const history=disclosure('Data update history');
    history.append(node('p','Latest source check · '+data.checked));
    for(const [date,event] of data.history)history.append(node('p',date+' · '+event));
    research.append(node('p','Combine charts, location reports and explorer comparisons. Selections stay on this page until you reload. Use Export and cite beside a chart for images, CSV, share cards and references.'),
      reportLabel,button('Add chart',()=>{reportStatus.textContent=addItem(library.get(menu.value)());}),
      link(menu.value,'View selected chart'),exports,chosen,reportStatus,printSelection,history);
    menu.onchange=()=>{
      exports.open=false;
      $('a',research).href='#'+menu.value;
    };
    refreshList();
  }

  const pediatric=$('#children .hs-kpis');
  const context=node('div','','ob-quality ob-census');
  context.append(badge('final'),badge('limited'),node('span','The 2025 PNSP census covers six referral hospitals.'));
  pediatric.before(context);
  for (const h of all('.hs-sec h3')) {
    const note = notes.find(([pattern])=>pattern.test(h.textContent));
    const meta = metadata[h.id];
    if (!note || !meta) continue;
    const detail = disclosure('Explain this chart');
    detail.className='ob-note';
    detail.append(node('p',note[1]),link('why-'+meta.lesson,guide[meta.lesson][0]));
    const line=node('div','','ob-quality');
    line.setAttribute('role','group');
    line.setAttribute('aria-labelledby',h.id);
    line.append(...meta.tags.map(badge));
    const src=disclosure('Sources');
    src.className='ob-badge';
    for (const k of meta.sources) {
      const p=node('p','');
      p.append(reference(k));
      src.append(p);
    }
    src.append(node('p','Figures checked '+data.checked));
    const shareButton=button('Share this chart',e=>share(h.id,true,e.currentTarget));
    shareButton.setAttribute('aria-label','Share this chart · '+h.textContent);
    line.append(src,shareButton);
    const get=()=>chartSnapshot(h,meta);
    library.set(h.id,get);
    const cap = h.nextElementSibling;
    (cap?.matches('.cap')?cap:h).after(detail,line,exportTools(get),node('p',meta.warning,'ob-warning'));
  }


  setupResearch();
  const local = $('#ob-local');
  const [kind,home,other,indicator] = all('select',local);
  const report = $('.ob-report',local);
  const message = $('.ob-message',local);
  const actions = $('.ob-actions',local);
  const places = level => Object.keys(data[level]).filter(n=>n!==national).sort();
  const measures = level => data.measures.filter(m=>m.level===level||m.level==='both');
  const targetFor = (m,level) => chartId(m.id==='pop' && level==='province'?'provinces-1':m.chart);
  function format(m,value) {
    if (value==null) return labels.missing[0];
    if (!value && ['doctors','children','adult','pediatric','centers','density'].includes(m.id)) return '0 listed';
    return number(value)+m.unit;
  }
  function locations() {
    const names = places(kind.value);
    const options = () => names.map(n=>new Option(n,n));
    home.replaceChildren(new Option('Choose a place',''),...options());
    other.replaceChildren(new Option(national,national),...options());
    indicator.replaceChildren(new Option('All indicators',''),...measures(kind.value).map(m=>new Option(m.title,m.id)));
  }
  function findings(row,base,area) {
    // Use displayed precision so readers can reproduce differences from the table.
    const lines=[];
    for (const [key,title] of area ? [['density','The number of listed centers per million']] :
      [['doctors','The number of listed specialists per million'],['children','The number of pediatric specialists per million children'],['older','The share aged 60+']]) {
      if (indicator.value && indicator.value!==key) continue;
      if (row[key]==null || base[key]==null) continue;
      if (key!=='older' && row[key]===0) {
        lines.push(title+' — none listed. Availability is unknown.');
        continue;
      }
      if (!base[key]) continue;
      const delta=row[key]-base[key];
      const diff=key==='older'? Math.abs(delta) : Math.abs(delta)*100/base[key];
      const amount=key==='older'?diff.toFixed(1)+' percentage points':(diff<0.5?'less than 1':'about '+Math.round(diff))+'%';
      lines.push(title+(delta===0?' matches the national figure at displayed precision.':
        ` is ${amount} ${delta>0?'above':'below'} the national figure.`));
    }
    return lines;
  }
  function compare() {
    const level=kind.value;
    const area=level==='province';
    all('.ob-mark,.ob-second').forEach(el=>el.classList.remove('ob-mark','ob-second'));
    report.replaceChildren();
    actions.replaceChildren();
    message.textContent='';
    if (!home.value) {
      message.textContent='Choose a location to see local figures beside the Philippines.';
      return;
    }
    if (home.value===other.value) {
      other.value=national;
      message.textContent='Choose a different comparison location. Showing the Philippines for now.';
    }
    const names=[...new Set([home.value,other.value,national])];
    const rows=data[level];
    const base=rows[national];
    const row=rows[home.value];
    const img=node('img','','ob-logo');
    img.src='/brand/care-loop-v2/master/rcm-horizontal-color.svg';
    img.alt='Renal Care Matters';
    const summary=node('div','','ob-summary');
    summary.append(node('h4',area?'What stands out in this area?':'What stands out in your region?'));
    const list=node('ul','');
    for (const s of findings(row,base,area)) list.append(node('li',s));
    summary.append(list,node('small','Differences use the rounded national rates below. Percent differences are relative to the Philippines. These figures describe populations and cannot predict personal risk.'));
    const warning = area ?
      'A listing cannot confirm operation, capacity or open slots. People may travel across provinces. One center can produce a high rate in a small population. Cities count with surrounding provinces, with Metro Manila grouped as one area.' :
      'Historical regions apply. Western Visayas includes Negros Occidental and Bacolod. Central Visayas includes Negros Oriental and Siquijor. Sulu counts with BARMM. These figures cannot describe the separate Negros Island Region.';
    report.append(img,node('h3',home.value+' · Kidney Health Report Card'));
    if (list.children.length) report.append(summary);
    report.append(node('p',warning,'ob-warning'));
    if (!area && names.some(n=>data.codes[n]==='BARMM'))
      report.append(node('p','BARMM has substantial gaps in death registration and uneven registry reporting. Zero listed specialists cannot establish that none practice here.','ob-warning'));
    const table=node('table','');
    table.createCaption().textContent=area?'Dialysis access by area':'Regional indicators and national benchmarks';
    const head=table.createTHead().insertRow();
    for (const name of ['Indicator',...names]) {
      const th=node('th',name);
      th.scope='col';
      head.append(th);
    }
    let body;
    const refs=new Set(['psa_popcen_2024']);
    let group='';
    for (const m of measures(level)) {
      if (indicator.value && m.id!==indicator.value) continue;
      const id=targetFor(m,level);
      const meta=metadata[id];
      const label=m.id==='pop'?'census':meta.tags[0];
      if (label!==group) {
        group=label;
        body=table.createTBody();
        const th=node('th','','ob-band');
        th.colSpan=names.length+1;
        th.scope='rowgroup';
        th.append(badge(label));
        if (label==='list') th.append(badge('limited'));
        if (label==='registry'||label==='record') th.append(badge('incomplete'));
        const help={
          list:area?'Facility counts cannot establish capacity.':`${f.unknown} specialists have no listed region but count nationally. Zero means none listed.`,
          registry:'Uneven reporting. Entries can be late. Neither incidence nor total patients can be inferred.',
          record:'Registered deaths, unadjusted for age. Low counts may reflect missing records. Genitourinary deaths include non-kidney conditions.',
          census:'Age shares use household residents. Total population includes institutional residents.'
        };
        th.append(node('span',help[label]));
        body.insertRow().append(th);
      }
      if(m.id!=='pop') meta.sources.forEach(k=>refs.add(k));
      const tr=body.insertRow();
      tr.dataset.measure=m.id;
      const th=node('th','');
      th.scope='row';
      th.append(link(id,m.title),node('small',m.source+' · '+m.year));
      tr.append(th);
      for (const name of names) {
        const td=tr.insertCell();
        td.dataset.place=name;
        td.textContent=format(m,rows[name][m.id]);
      }
    }
    // Explicit semantics retain row/column navigation when the narrow layout stacks cells.
    table.setAttribute('role','table');
    for (const el of all('thead,tbody,tr,th,td',table)) {
      const roles={THEAD:'rowgroup',TBODY:'rowgroup',TR:'row',TD:'cell',TH:el.scope==='col'?'columnheader':'rowheader'};
      el.setAttribute('role',roles[el.tagName]);
    }
    const sources=disclosure('Sources and limitations','ob-sources');
    const sourceList=node('ol','');
    for (const key of refs) {
      const li=node('li','');
      li.append(reference(key));
      sourceList.append(li);
    }
    sources.append(node('p',area?'The Finder includes hospital units identified by station counts alone. Verify local services directly. Provincial clinical rates are unavailable.':
      'The national workforce excludes specialists abroad. Pediatric rates use household children aged 0–14. DOH does not specify residence versus treatment site. The regional HD table differs from the age table. Deaths use usual residence and national totals can include residents abroad. Hypertensive deaths are included in cardiovascular deaths.'),
      node('p',`Rates use 2024 census denominators. The sum of local populations differs from the national total by ${number(Math.abs(f.gap))} people. National rates use the published total. Figures checked ${data.checked}.`),sourceList);
    const foot=node('p','','ob-foot');
    report.append(table,sources,foot);
    actions.append(button('Compare another location',()=>other.focus()),
      button('Explore these locations on the map',()=>{
        const available=data.explore.layers[indicator.value];
        const key=area?'centers':available?.level==='region'?indicator.value:'entries';
        const q=new URLSearchParams({series:key,area:slug(home.value),against:slug(other.value)});
        if(['entries','centers'].includes(indicator.value))q.set('display','count');
        explorer.restore(q);
        save('ob-explore');
        showTarget('ob-explore',true);
        $('#ob-explore > summary').focus({preventScroll:true});
      }),
      link($('tbody a',table).hash.slice(1),'View underlying charts'),
      link('ob-sources','See sources and limitations'),
      Object.assign(node('a','Find kidney care nearby ↗'),{href:'/kidney-care/'}),
      button('Copy report link',e=>share(local.id,false,e.currentTarget)),
      button('Share this comparison',e=>share(local.id,true,e.currentTarget)),
      button('Add location report',()=>{
        message.textContent=addItem({title:$('h3',report).textContent,context:other.value+' · '+indicator.selectedOptions[0].text,
          card:report.cloneNode(true),url:urlFor(local.id)});
      }),link(research.id,'View report builder'),button('Print or save as PDF',printReport));
    const highlights=area ? all('#provinces .hs-table tbody tr,#provinces .hs-row,#provinces .hs-map [data-tip]') :
      all('#new-hd-regions .hs-row,#nephrologists .hs-row,#ages .hs-row,#regional-deaths .hs-row,#regional-heart .hs-row,#regional-infections .hs-row');
    for(const el of highlights) {
      const raw=el.cells?.[0].textContent || $('.hs-name',el)?.firstChild?.textContent || el.dataset.tip?.split(':')[0];
      const name=raw?.replace(/ \(BARMM\)| \(City of Isabela.*$/, '').trim();
      if (names.includes(name) && name!==national) el.classList.add(name===home.value?'ob-mark':'ob-second');
    }
  }
  function printReport() {
    document.getElementById('ob-print')?.remove();
    const copy=report.cloneNode(true);
    copy.id='ob-print';
    copy.removeAttribute('class');
    all('details',copy).forEach(el=>{
      el.removeAttribute('id');
      el.open=!el.classList.contains('ob-badge');
    });
    $('.ob-foot',copy).textContent='Generated '+new Date().toLocaleDateString('en-PH',{dateStyle:'long'})+' · '+urlFor(local.id);
    document.body.append(copy);
    window.addEventListener('afterprint',()=>copy.remove(),{once:true});
    window.print();
  }
  const bySlug=(level,value)=>places(level).find(n=>slug(n)===value ||
    (level==='region' && slug(data.codes[n])===value));
  function urlFor(id) {
    const url=new URL($('link[rel=canonical]').href);
    const q=url.searchParams;
    q.set('view',document.body.classList.contains('ob-simple')?'simple':'detailed');
    if(home.value) {
      q.set(kind.value,slug(home.value));
      q.set('compare',other.value===national?'national':slug(other.value));
      if(indicator.value) q.set('indicator',indicator.value);
    }
    if(id==='ob-explore') explorer.write(q);
    if(id==='ob-visual') q.set('picture',String(visual.selectedIndex));
    url.hash=id;
    return url.href;
  }
  function save(id) {
    const url=new URL(location.href);
    url.search=new URL(urlFor(id)).search;
    url.hash=id;
    if(location.protocol!=='file:' && url.href!==location.href) history.pushState(null,'',url);
  }
  async function share(id,native,b) {
    const url=urlFor(id);
    const status=node('span','','ob-feedback');
    status.setAttribute('role','status');
    all('.ob-feedback').forEach(el=>el.remove());
    b.after(status);
    if(native && navigator.share) {
      try { await navigator.share({url,title:'Kidney Health Observatory'});return; }
      catch(error) { if(error.name==='AbortError')return; }
    }
    try {await navigator.clipboard.writeText(url);status.textContent='Link copied.';}
    catch {
      const field=node('input','');
      field.readOnly=true;
      field.value=url;
      field.setAttribute('aria-label','Select and copy this link');
      status.append(field);
      field.select();
    }
  }
  kind.onchange=()=>{locations();compare();save(local.id);};
  home.onchange=other.onchange=indicator.onchange=()=>{compare();save(local.id);};
  visual.addEventListener('change',()=>save('ob-visual'));
  $('#ob-copy').onclick=e=>share($('#ob-explore').open?'ob-explore':$('#ob-visual').open?'ob-visual':home.value?local.id:panel.id,false,e.currentTarget);


  const results=$('.ob-results',panel);
  const status=$('.ob-status',panel);
  const catalog=[];
  function entry(group,title,target,aliases=[],preview='',text='',state=null) {
    catalog.push({group,title,target,preview,state,name:normalize(title),aliases:aliases.map(normalize),text:normalize(text+' '+preview)});
  }
  const alt={
    NCR:['Metro Manila','National Capital Region','N.C.R.'],
    BARMM:['Bangsamoro Autonomous Region in Muslim Mindanao'],
    'IV-A':['Calabarzon','Southern Tagalog mainland'],
    'IV-B':['Mimaropa'],
    'Metro Manila':['NCR','National Capital Region'],
    'Negros Occidental':['Bacolod','Negros Occ','Negros Island Region','NIR'],
    'Negros Oriental':['Dumaguete','Negros Or','Negros Island Region','NIR'],
    Siquijor:['Negros Island Region','NIR'],
    'Davao de Oro':['Compostela Valley'],
    'Western Samar':['Samar'], Samar:['Western Samar'], 'North Cotabato':['Cotabato'],
    'Cotabato':['North Cotabato'], 'Maguindanao del Norte':['Cotabato City']
  };
  for (const level of ['region','province']) for (const name of places(level)) {
    const code=level==='region'?data.codes[name]:null;
    const aliases=[...(alt[code||name]||[])];
    if(name==='Special Geographic Area') aliases.push('SGA','Special Geographic Area BARMM');
    if(code) {
      const i=Object.keys(data.codes).indexOf(name);
      aliases.push(code,'Region '+code);
      if(i>=2 && i<=15) {
        const n=['1','2','3','4A','4B','5','6','7','8','9','10','11','12','13'][i-2];
        aliases.push('Region '+n,'Region '+n.replace(/([AB])/,' $1'),'R'+n, 'Region '+code.replace('-',''));
      }
    }
    const r=data[level][name];
    entry('Locations',name,local.id,aliases,level==='region'?
      `Region · ${code} · ${format(data.measures[0],r.doctors)} nephrologists per million · PSN ${data.measures[0].year}`:
      `Province or area · ${r.centers} listed HD center${r.centers===1?'':'s'} · Finder ${data.measures.find(m=>m.id==='centers').year}`,
      '',{level,name});
  }
  const synonyms={
    doctors:['kidney doctors','nephrologist','nephrologists','kidney specialists'],
    children:['children s kidney doctors','pediatric nephrologists'],
    older:['older adults','seniors'],hd:['HD','hemodialysis','dialysis entries'],
    gu:['genitourinary mortality'],centers:['dialysis centers','HD centers'],
    diabetes:['diabetes mortality'],hypertension:['hypertension deaths']
  };
  for (const m of data.measures) {
    const level=m.level==='province'?'province':'region';
    entry('Statistics',m.title,targetFor(m,level),synonyms[m.id],`${format(m,data[level][national][m.id])} · Philippines · ${m.source} ${m.year}`);
  }
  const facts=[
    ['Chronic kidney disease','compare-1',['CKD','chronic kidney disease prevalence'],presets[0][1]+'% · adults 20+, age-adjusted · GBD 2023'],
    ['High blood pressure','risk-1',['hypertension','blood pressure'],presets[1][1]+'% · ages 30–79 · WHO '+f.bpYear],
    ['High blood sugar','diabetes-1',['elevated fasting glucose','fasting blood sugar'],f.high.high+'% · ages 20+, survey reading · FNRI '+f.high.year],
    ['Diabetes','diabetes-3',['diabetes prevalence'],f.dm.prev18+'% · ages 18+, modeled · NCD-RisC '+f.dm.year],
    ['Dialysis cost','economics-2',['dialysis expenses','patient payments','PhilHealth benefits','dialysis payment','dialysis fees'],`₱${number(f.cost)} average patient payment per session after the increase · PIDS preliminary analysis, Dec 2026`],
    ['PhilHealth','philhealth-2',['HD','hemodialysis','dialysis claims'],number(f.sessions)+' paid HD sessions · PhilHealth 2025'],
    ['Peritoneal dialysis','dialysis-2',['PD'],number(f.age.pd_total)+' new entries · DOH age table '+f.year],
    ['Kidney transplant','provinces-2',['transplantation','transplant centers'],f.transplant+' contracted centers · PhilHealth 2026'],
    ['Kidney replacement therapy','compare-3',['KRT','renal replacement therapy'],'Dialysis or a functioning transplant · ISN 2023']
  ];
  for (const [title,key,aliases,preview] of facts) entry('Statistics',title,chartId(key),aliases,preview);
  for(const [id,title,text] of index) {
    const h=document.getElementById(id);
    const chart=h.tagName==='H3';
    const cap=h.nextElementSibling;
    const aliases=chart?facts.filter(([,key])=>chartId(key)===id).map(([name])=>name):[];
    entry(chart?'Charts':'Topics',title,id,aliases,chart?(cap?.matches('.cap')?cap.textContent:''):topics[id][1],text);
  }
  entry('Related resources','Kidney Care Finder','/kidney-care/',['dialysis centers','kidney transplant','PD','HD'],'Find facilities and services near you.');
  entry('Related resources','Regional boundaries',local.id,['NIR','Negros Island Region','Sulu','BARMM'],'No separate NIR regional series. Choose a province or use historical regions.');
  for (const [id,[title,,,target]] of Object.entries(guide)) entry('Related resources',title,'why-'+id,[target]);
  const words=s=>s.split(' ');
  function score(item,q) {
    const exact=item.name===q;
    const alias=item.aliases.includes(q);
    if(item.group==='Related resources' && alias && ['nir','negros island region'].includes(q))return 120;
    if(item.group==='Locations' && (exact||alias)) return (exact?110:105)+(item.state.level==='region'?1:0);
    if(exact) return item.group==='Charts'||item.group==='Topics'?100:95;
    if(alias) return item.group==='Related resources'?45:item.group==='Charts'?84:90;
    const tokens=words(q);
    const covers=s=>tokens.every(t=>words(s).some(w=>w.startsWith(t)));
    if(covers(item.name)) return (item.group==='Statistics'?80:73)+(item.name.startsWith(q)?3:0);
    if(item.aliases.some(covers))return 66;
    if(item.group==='Statistics' && /[0-9]/.test(q) && tokens.every(t=>words(item.text).includes(t)))return 58;
    if(q.length<3)return 0;
    if(item.name.includes(q))return 50;
    if(tokens.every(t=>(' '+item.text+' ').includes(' '+t+' ')))return 20;
    return 0;
  }
  search.oninput=()=>{
    const q=normalize(search.value);
    results.replaceChildren();
    status.textContent='';
    $('.ob-suggest').hidden=!!q;
    if(!q)return;
    const hits=catalog.map(item=>[item,score(item,q)]).filter(([,n])=>n>0).sort((a,b)=>b[1]-a[1]);
    const groups=new Map();
    for(const [item,n] of hits) {
      if(n===20 && hits[0][1]>=90 && !item.name.includes(q)) continue;
      if(!groups.has(item.group))groups.set(item.group,[]);
      const group=groups.get(item.group);
      if(group.length<6)group.push(item);
    }
    for(const [group,items] of groups) {
      const title=node('h4',group);
      results.append(title);
      for(const item of items) {
        const a=link(item.target,item.title);
        if(item.target.startsWith('/')) a.href=item.target;
        if(item.state) {
          const {level,name}=item.state;
          const url=new URL(location.href);
          url.search=new URL(urlFor(local.id)).search;
          url.hash=local.id;
          ['province','region','indicator','compare'].forEach(k=>url.searchParams.delete(k));
          url.searchParams.set(level,slug(name));
          a.href=url.href;
          a.onclick=e=>{
            if(e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return;
            e.preventDefault();
            history.pushState(null,'',a.href);
            restore();
            $('summary',local).focus({preventScroll:true});
          };
        }
        a.append(node('small',item.preview+(item.state?' · Open report →':'')));
        results.append(a);
      }
    }
    const count=all('a',results).length;
    status.textContent=count?`Showing ${count} result${count===1?'':'s'}. Use ↓ or Tab to explore.`:'No matches. Try a province, CKD, kidney doctors or dialysis cost.';
    results.scrollTop=0;
  };
  function clearSearch() {search.value='';search.oninput();}
  $('#ob-clear').onclick=()=>{clearSearch();search.focus();};
  for(const b of all('.ob-suggest button')) b.onclick=()=>{search.value=b.textContent;search.oninput();search.focus();};
  function navigate(e) {
    const links=all('a',results);
    if(e.key==='Escape'){e.preventDefault();$('#ob-clear').click();return;}
    if(!links.length)return;
    if(e.key==='Enter' && e.target===search) {e.preventDefault();links[0].click();return;}
    if(!['ArrowDown','ArrowUp'].includes(e.key))return;
    e.preventDefault();
    const pos=links.indexOf(e.target)+(e.key==='ArrowDown'?1:-1);
    (pos<0?search:links[Math.min(pos,links.length-1)]).focus();
  }
  search.onkeydown=results.onkeydown=navigate;

  // Phase 3 uses one source table at a time. Counts and denominators stay paired.
  function createExplorer() {
    const {layers,regions,boundaries,census}=data.explore;
    const box=$('#ob-explore');
    box.insertAdjacentHTML('beforeend',`
      <div class="ex-controls">
        <label>Geography<select name="level"><option value="region">Historical regions</option>
          <option value="province">Provinces and areas</option><option value="national">Philippines only</option></select></label>
        <label>Measure<select name="series"></select></label>
        <label>Location<select name="place"></select></label>
        <label>Compare with<select name="peer"></select></label>
        <label>From<select name="start"></select></label>
        <label>Through<select name="end"></select></label>
      </div>
      <div class="ex-modes" role="group" aria-label="Display values"></div>
      <p class="ex-notice" role="status"></p>
      <div class="ex-layout">
        <div class="ex-map"><h4></h4><p></p><div class="ex-atlas"></div>
          <ul class="hs-mapkey"></ul><p class="ex-pick"></p></div>
        <div class="ex-reading">
          <h4></h4><p class="ex-unit"></p><div class="ex-bars"></div>
          <p class="ex-change" aria-live="polite"></p>
          <div class="ex-table"></div>
        </div>
      </div>
      <details class="ex-all"><summary></summary><div></div></details>
      <p class="ex-note ob-warning"></p>
      <details class="ex-reference"><summary>Source, boundaries and calculation</summary><div></div></details>
      <div class="ob-actions"></div>`);
    const [level,series,place,peer,start,end]=all('select',box);
    const map=$('.ex-map',box);
    const atlas=$('.hs-map').cloneNode(true);
    // The original SVG can be hidden in Simple view.
    $('pattern',atlas).id='ex-hatch';
    const shapes=all('.hs-map-g path',atlas);
    $('.ex-atlas',map).append(atlas);
    const message=$('.ex-notice',box);
    const chart=$('.ex-reading',box);
    let mode='rate';
    const modes=$('.ex-modes',box);
    const current=()=>layers[series.value];
    const yearList=()=>Object.keys(current().years).sort((a,b)=>a.localeCompare(b));
    const unit=()=>mode==='count'?'Count':current().unit;
    const value=pair=>{
      if(!pair || pair[0]==null)return null;
      if(mode==='count'||!current().scale)return pair[0];
      return pair[1]?pair[0]*current().scale/pair[1]:null;
    };
    const precision=()=>mode==='count'||series.value==='entries'?0:1;
    const rounded=x=>Number(x.toFixed(precision()));
    const fmt=x=>x==null?'No data':number(rounded(x))+(unit().startsWith('%')?'%':'');
    const names=()=>[place.value,peer.value].filter(Boolean);
    const activeYears=()=>yearList().slice(start.selectedIndex,end.selectedIndex+1);
    function options(el,pairs,wanted) {
      el.replaceChildren(...pairs.map(([id,title])=>new Option(title,id)));
      if(pairs.some(([id])=>id===wanted))el.value=wanted;
    }
    const shortNames={
      entries:'New HD entries', doctors:'Nephrologists', children:'Pediatric specialists',
      older:'Residents aged 60+', gu:'Genitourinary deaths', diabetes:'Diabetes deaths',
      heart:'Cardiovascular deaths', hypertension:'Hypertensive deaths', infection:'Infection deaths',
      centers:'HD centers', total:'All dialysis entries', hd_total:'HD entries', pd_total:'PD entries',
      who:'Kidney disease deaths', glucose:'High fasting glucose'
    };
    function seriesOptions(selected) {
      options(series,Object.entries(layers).filter(([,s])=>s.level===level.value)
        .map(([id,s])=>[id,shortNames[id]||s.title]),selected);
    }
    function comparisons(wanted) {
      const choices=[['','No comparison'],...[national,...placesForLevel()].filter(n=>n!==place.value).map(n=>[n,n])];
      options(peer,choices,wanted);
      peer.parentElement.hidden=level.value==='national';
    }
    const placesForLevel=()=>level.value==='national'?[]:places(level.value);
    function configure(params) {
      const s=current();
      const years=yearList();
      const areas=placesForLevel();
      const selected=areas.find(n=>slug(n)===params.get('area'))||national;
      options(place,[national,...areas].map(n=>[n,n]),selected);
      place.parentElement.hidden=!areas.length;
      const against=[national,...areas].find(n=>slug(n)===params.get('against'));
      comparisons(against || (selected!==national&&!params.has('against')?national:''));
      const choices=years.map(y=>[y,y]);
      options(start,choices,params.get('from'));
      options(end,choices,years.includes(params.get('to'))?params.get('to'):years.at(-1));
      if(start.selectedIndex>end.selectedIndex)start.selectedIndex=end.selectedIndex;
      start.parentElement.hidden=end.parentElement.hidden=years.length===1;
      mode=s.scale?(params.get('display')==='count'?'count':'rate'):s.unit?'rate':'count';
      modes.hidden=!s.scale;
      if((params.has('area') && params.get('area')!==slug(selected)) ||
         (params.has('from')&&!years.includes(params.get('from'))) ||
         (params.has('to')&&!years.includes(params.get('to'))) ||
         (params.get('against') && !peer.value))
        message.textContent='Some selections are unavailable for this series. Check the displayed locations and years.';
      draw();
    }
    function write(q) {
      q.set('series',series.value);
      q.set('area',slug(place.value));
      q.set('against',slug(peer.value));
      q.set('from',start.value);
      q.set('to',end.value);
      q.set('display',mode);
    }
    function restoreExplorer(q) {
      message.textContent='';
      const key=q.get('series');
      level.value=Object.hasOwn(layers,key)?layers[key].level:'region';
      if(key&&!Object.hasOwn(layers,key))message.textContent='Series unavailable. Showing regional registry entries.';
      seriesOptions(key);
      configure(q);
    }
    function update() {
      message.textContent='';
      draw();
      save(box.id);
    }
    function pick(name) {
      place.value=name;
      comparisons(peer.value===name || !peer.value ? (name===national?'':national):peer.value);
      update();
    }
    function drawMap(s,year,rows) {
      const isRegion=level.value==='region';
      map.hidden=level.value==='national';
      $('.ex-all',box).hidden=map.hidden;
      if(map.hidden)return;
      const benchmark=value(rows[national]);
      const per=mode==='rate';
      const max=Math.max(1,...placesForLevel().map(n=>value(rows[n])||0));
      // Quantitative intervals, never quantiles or health grades.
      const limits=per && benchmark>0 ? [0.5,0.8,1.2,1.5].map(x=>x*benchmark) :
        [0.2,0.4,0.6,0.8].map(x=>max*x);
      const breaks=[...new Set(limits.map(x=>Math.ceil(x*10**precision())/10**precision()))];
      $('h4',map).textContent=(isRegion?'Regional':'Provincial')+' map · '+year;
      $('p',map).textContent=s.title+' · '+unit();
      atlas.setAttribute('aria-label',s.title+', '+year+', '+unit()+'. Select a location using the dropdown for exact figures.');
      const legend=$('.hs-mapkey',map);
      legend.replaceChildren();
      const key=(cls,text)=>{
        const item=node('li','');
        item.append(node('i','',cls),text);
        legend.append(item);
      };
      key('s0',['doctors','children','centers'].includes(series.value)?'0 listed':'0 recorded');
      for(let i=0;i<=breaks.length;i++) {
        key('s'+(i+1),i===0?'Above 0 to <'+fmt(breaks[0]):
          i===breaks.length?fmt(breaks[i-1])+' or more':fmt(breaks[i-1])+' to <'+fmt(breaks[i]));
      }
      let missing=false;
      for(const path of shapes) {
        const name=isRegion?regions[path.dataset.region]:path.dataset.area;
        const x=value(rows[name]);
        const band=x==null?'ex-missing':x===0?'s0':'s'+(1+breaks.filter(b=>rounded(x)>=b).length);
        missing ||= x==null;
        path.setAttribute('class',band+(name===place.value?' ex-selected':name===peer.value?' ex-peer':''));
        path.dataset.tip=name+' · '+year+' · '+s.title+' · '+fmt(x)+' '+(mode==='rate'&&!s.unit.startsWith('%')?unit():'');
        path.onclick=()=>pick(name);
      }
      if(missing)key('ex-missing','No data');
      // A keyboard-accessible text alternative to every shape, kept alphabetical.
      const roster=$('.ex-all',box);
      $('summary',roster).textContent=(isRegion?'All regions':'All provinces and areas')+' · '+year;
      const list=$('div',roster);
      list.replaceChildren();
      for(const name of placesForLevel()) {
        const b=button(name,()=>{
          pick(name);
          place.focus();
        });
        b.append(node('b',fmt(value(rows[name]))));
        list.append(b);
      }
      legend.setAttribute('aria-label',unit());
      $('.ex-pick',map).textContent='Tap a shape or choose a location above. '+(per?'Intervals use the national figure.':'Intervals use the largest local count.')+' Read the legend from low to high. Colors do not grade health or access.';
    }
    function drawChart(s,years) {
      const selected=names();
      const bars=$('.ex-bars',chart);
      bars.replaceChildren();
      bars.setAttribute('aria-hidden','true');
      const max=Math.max(1,...years.flatMap(y=>selected.map(n=>value(s.years[y][n])||0)));
      const table=node('table','');
      table.createCaption().textContent=s.title+' · '+unit();
      const head=table.createTHead().insertRow();
      for(const label of ['Year',...selected]){
        const th=node('th',label);
        th.scope='col';
        head.append(th);
      }
      const body=table.createTBody();
      for(const year of years) {
        const row=body.insertRow();
        const th=node('th',year);
        th.scope='row';
        row.append(th);
        const group=node('div','','ex-group');
        group.append(node('b',year));
        selected.forEach((name,i)=>{
          const pair=s.years[year][name];
          const x=value(pair);
          const line=node('div','','ex-bar');
          const track=node('div','','ex-track');
          const ink=node('div','',i?'ex-gold':'ex-teal');
          ink.style.width=(x||0)*100/max+'%';
          track.append(ink);
          line.append(track,node('span',fmt(x)));
          group.append(line);
          const cell=row.insertCell();
          cell.append(fmt(x));
          if(mode==='rate' && s.scale && pair)cell.append(node('small',number(pair[0])+' / '+number(pair[1])));
        });
        bars.append(group);

      }
      $('h4',chart).textContent=s.title+' · '+(years.length>1?years[0]+'–'+years.at(-1):years[0]);
      const legend=$('.ex-unit',chart);
      legend.replaceChildren(node('span',unit()));
      selected.forEach((name,i)=>legend.append(node('b',name,i?'ex-alt':'ex-first')));
      $('.ex-table',chart).replaceChildren(table);
      const result=$('.ex-change',chart);
      result.replaceChildren();
      for(const name of selected) {
        const a=value(s.years[years[0]][name]), b=value(s.years[years.at(-1)][name]);
        const line=node('p','');
        line.append(node('b',name+' '));
        if(a==null || b==null)line.append('has missing observations.');
        else if(years.length===1)line.append('· '+fmt(b)+' '+(mode==='count'?(['centers','children','doctors'].includes(series.value)?'listed':'recorded'):unit().replace('% of','of')));
        else {
          const diff=rounded(b)-rounded(a);
          const change=Math.abs(rounded(diff));
          const points=unit().startsWith('%');
          const relative=!points && rounded(a)>0 && diff!==0?
            ' ('+number(Number((100*change/rounded(a)).toFixed(1)))+'% '+(diff>0?'increase':'decrease')+')':'';
          line.append(diff===0?'had the same displayed value at both endpoints.':
            `went from ${fmt(a)} to ${fmt(b)}, ${diff>0?'up':'down'} ${number(change)}${points?' percentage points':mode==='rate'?' '+unit():''}${relative}.`);
        }
        result.append(line);
      }
    }
    function draw() {
      const s=current(), years=activeYears();
      const last=years.at(-1);
      all('button',modes).forEach((b,i)=>b.setAttribute('aria-pressed',String(mode===(i?'rate':'count'))));
      modes.lastChild.textContent=s.scale===100?'Share (%)':s.unit.replace(/^per/,'Per');
      drawMap(s,last,s.years[last]);
      drawChart(s,years);
      const note=$('.ex-note',box);
      note.textContent=s.note+(level.value==='region'?' '+boundaries:'');
      if(s.scale && mode==='rate')note.prepend('All denominators use the '+census+' census. '+(series.value==='entries'?'The same population is used for each year. ':''));
      if(series.value==='entries'&&years.length>1)
        $('.ex-change',chart).append(node('small','Changes in reporting can shift these figures even when the underlying need for care stays the same.'));
      const refs=$('.ex-reference div',box);
      refs.replaceChildren();
      const explanation=s.scale?'Divide the count by the population shown in the table and multiply by '+number(s.scale)+'.':'Values come directly from the source series.';
      refs.append(node('p',(mode==='rate'?explanation:'Counts come from the selected table.')+' Changes use displayed endpoints. Each bar starts at zero and each group is one observation. Unreported years are omitted.'));
      const keys=[s.source,...(s.scale?[['older','children'].includes(series.value)?'psa_popcen_2024_age':'psa_popcen_2024']:[])].filter((v,i,a)=>a.indexOf(v)===i);
      for(const key of keys){
        const p=node('p','');p.append(reference(key));refs.append(p);
      }
      if(!map.hidden)refs.append(node('p',mode==='count'?
        'Map breaks are 20%, 40%, 60% and 80% of the largest local count for the displayed year. They change with the year.':
        'Map breaks are 50%, 80%, 120% and 150% of the national rate or share for that year. Breaks round up to the display precision. Compare numbers across years, since colors can change with the benchmark.'));
      if(!map.hidden)refs.append(node('p','Map adapted from faeldon/philippines-json-maps, PSGC 3Q 2026 (MIT). Historical regional shading is approximate. Isabela City uses Region IX here and groups with Basilan on the facility layer.'));
      refs.append(node('p','Figures checked '+data.checked));
      const actions=$('.ob-actions',box);
      actions.replaceChildren(link(s.anchor,'View original chart'),button('Share this view',e=>share(box.id,true,e.currentTarget)),button('Copy explorer link',e=>share(box.id,false,e.currentTarget)));
      $('.ob-export',box)?.remove();
      actions.after(exportTools(()=>({
          title:$('h4',chart).textContent,unit:unit(),context:unit()+' · '+names().join(' and '),
          warning:note.textContent,url:urlFor(box.id),sources:keys,
          rows:years.flatMap(y=>names().map(label=>{
            const pair=s.years[y][label];
            return {label:y+' · '+label,display:fmt(value(pair)),count:s.scale?pair?.[0]:null,pop:s.scale?pair?.[1]:null};
          }))
      })));
      if(place.value!==national) {
        const a=link(local.id,'Open location report');
        const u=new URL(location.href);
        u.search='';
        u.searchParams.set(level.value,slug(place.value));
        u.searchParams.set('compare',peer.value && peer.value!==national?slug(peer.value):'national');
        u.searchParams.set('view',document.body.classList.contains('ob-simple')?'simple':'detailed');
        u.hash=local.id;
        a.href=u.href;
        a.textContent+=' · latest figures';
        actions.prepend(a);
      }
    }
    for(const [id,title] of [['count','Count'],['rate','Rate']])
      modes.append(button(title,()=>{mode=id;update();}));
    level.onchange=()=>{seriesOptions();configure(new URLSearchParams());update();};
    series.onchange=()=>{
      const q=new URLSearchParams();
      write(q);
      q.delete('from');q.delete('to');q.delete('display');
      configure(q);update();
    };
    place.onchange=()=>pick(place.value);
    peer.onchange=update;
    start.onchange=()=>{if(start.selectedIndex>end.selectedIndex)end.value=start.value;update();};
    end.onchange=()=>{if(end.selectedIndex<start.selectedIndex)start.value=end.value;update();};
    return {write,restore:restoreExplorer};
  }

  const explorer=createExplorer();
  entry('Related resources','Build your own report',research.id,['CSV','PNG','SVG','APA','Vancouver','citation','download','data update history']);
  entry('Related resources','Explore trends and maps','ob-explore',['historical trends','health equity map','trends','map','count versus rate']);
  function showTarget(id,scroll) {
    const target=document.getElementById(id);
    if(!target)return;
    for(let el=target;el;el=el.parentElement) if(el.tagName==='DETAILS')el.open=true;
    reveal('#'+id);
    if(scroll)requestAnimationFrame(()=>target.scrollIntoView({block:'start'}));
  }
  function restore() {
    const q=new URLSearchParams(location.search);
    const simple=q.get('view')==='simple';
    document.body.classList.toggle('ob-simple',simple);
    modes.forEach((b,i)=>b.setAttribute('aria-pressed',String(simple===(i===0))));
    sections.forEach(s=>expand(s,false));
    all('details',panel).forEach(d=>d.open=false);
    kind.value=q.has('province')?'province':'region';
    locations();
    const level=kind.value;
    home.value=bySlug(level,q.get(level))||'';
    other.value=bySlug(level,q.get('compare'))||national;
    indicator.value=measures(level).find(m=>m.id===q.get('indicator'))?.id||'';
    compare();
    if(q.has('compare') && q.get('compare')!=='national' && other.value===national && !message.textContent)
      message.textContent='Comparison unavailable at this geographic level. Showing the Philippines.';
    if(q.has('indicator')&&!indicator.value)message.textContent='Indicator unavailable for this location. Showing available measures.';
    if(q.has(level)&&!home.value)message.textContent='Location unavailable for these boundaries. Choose a listed area.';
    visual.selectedIndex=stats[q.get('picture')] && /^\d+$/.test(q.get('picture'))?Number(q.get('picture')):0;
    visual.onchange();
    clearSearch();
    local.open=q.has(level);
    explorer.restore(q);
    const id=location.hash.slice(1)||(q.has('series')?'ob-explore':local.open?local.id:q.has('view')?panel.id:'');
    if(id)showTarget(id,true);
  }
  document.addEventListener('click',e=>{
    const a=e.target.closest('a[href^="#"]');
    if(a && !e.defaultPrevented)showTarget(a.hash.slice(1),false);
  });
  window.addEventListener('popstate',restore);
  window.addEventListener('hashchange',()=>showTarget(location.hash.slice(1),true));
  $('#ob-reset').onclick=()=>{
    history.pushState(null,'',location.pathname+'#'+panel.id);
    restore();
    search.focus({preventScroll:true});
  };
  restore();
})();
