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
  const topics = {
    compare: ['How common is kidney disease?', 'In 2023, an estimated 19 in 100 Filipino adults aged 20 or older had chronic kidney disease (CKD), compared with 14 in 100 worldwide. The Global Burden of Disease study adjusts for age so countries can be compared.'],
    kidney: ['What does kidney care cost PhilHealth?', 'In 2025, PhilHealth spent about ₱25 of every ₱100 in benefits on hemodialysis. Each session counts as a separate claim.'],
    diabetes: ['How does diabetes affect the kidneys?', 'Diabetes can damage the tiny filters in the kidneys. The Philippine Renal Disease Registry linked about 3 in 10 dialysis cases to diabetes in March 2025.'],
    risk: ['Who has high blood pressure?', 'WHO estimated that about 1 in 3 Filipino adults aged 30 to 79 had high blood pressure in 2019. Among those with high blood pressure, about 1 in 6 had it under control.'],
    causes: ['Why do kidneys fail?', 'The Philippine Renal Disease Registry linked about 6 in 10 dialysis cases to high blood pressure or diabetes in March 2025. The causes can overlap.'],
    dialysis: ['How fast is dialysis growing?', 'The Philippine Renal Disease Registry reported about 53,300 people on dialysis in 2023 and 64,800 in 2024. That is about 22% more in one year. These figures are preliminary.'],
    deaths: ['How many people die of kidney disease?', 'WHO estimates that about 31,400 people died of kidney diseases in the Philippines in 2023. Death certificates can list another underlying cause, such as diabetes.'],
    philhealth: ['What does PhilHealth pay for?', 'PhilHealth paid for about 7.2 million hemodialysis sessions in 2025. One person can have many sessions in a year.'],
    economics: ['How much do families pay?', 'Households paid about ₱41 of every ₱100 spent on health care directly in 2025, according to the Philippine National Health Accounts. This covers all health care. An individual dialysis bill can vary.'],
    children: ['What about children?', 'Six referral hospitals reported 90 children with advanced kidney disease (stage 5) in 2025. The Pediatric Nephrology Society figures cover only those hospitals.'],
    'new-hd-regions': ['Where are dialysis patients registered?', 'The Department of Health regional tables recorded about 38,600 new hemodialysis entries in 2025. Some centers report late, so the year of entry can differ from the year treatment started.'],
    nephrologists: ['Where are kidney specialists?', 'The Philippine Society of Nephrology listed about 32 kidney specialists per million people in Metro Manila and 8 per million elsewhere in 2026, using the 2024 census. Some specialists have no listed region.'],
    ages: ['Where are children’s kidney doctors?', 'The 2026 specialist list shows no children’s kidney doctors in Caraga or BARMM. Some doctors have no region listed, and families may travel for care.'],
    'regional-deaths': ['How do regional death rates compare?', 'The Philippine Statistics Authority recorded about 21 deaths per 100,000 people from kidney and other genitourinary conditions in 2023. This includes other urinary and reproductive conditions. Missing records affect regional comparisons, especially in BARMM.'],
    'regional-heart': ['Why does heart health matter?', 'High blood pressure can damage both the heart and kidneys. The Philippine Statistics Authority attributed about 38 in 100 registered deaths in 2023 to heart and blood vessel diseases.'],
    'regional-infections': ['Why do infections matter?', 'Kidney failure can weaken defenses against infection. The Philippine Statistics Authority recorded about 90,000 infection deaths across the whole population in 2023.'],
    provinces: ['Where are dialysis centers?', 'The Kidney Care Finder listed about 1,860 hemodialysis centers in December 2026. A listing cannot tell you whether a center has open slots. Confirm before visiting.']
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
    <input type="search" aria-label="Find a statistic" placeholder="Find a statistic, topic or place…" autocomplete="off">
    <div class="ob-status" role="status"></div><div class="ob-results"></div>
    <details class="ob-questions"><summary>What would you like to know?</summary><div></div></details>
    <details id="ob-local"><summary>My region · Compare locations</summary>
      <div class="ob-line"><label>Compare by<select><option>Region</option><option>Province or area</option></select></label>
      <label>My location<select></select></label><label>Compare with<select></select></label></div>
      <div class="ob-report" aria-live="polite"></div>
      <a href="/kidney-care/">Open Kidney Care Finder ↗</a>
    </details>
    <details id="ob-visual"><summary>Picture a percentage</summary>
      <label>Choose a statistic<select></select></label>
      <div class="ob-picture" aria-live="polite"></div>
    </details>`;
  $('#about-data').before(panel);
  const link = (id, title) => {
    const a = node('a', title);
    a.href = '#' + id;
    return a;
  };
  const index = [];
  const normalize = s => s.toLowerCase().replace(/[,]/g, '').replace(/\s+/g,' ');
  for (const section of sections) {
    const [question, answer] = topics[section.id];
    $('.ob-questions div',panel).append(link(section.id, question));
    const title = $('h2',section).lastChild.textContent;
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
  });
  function reveal(hash) {
    const target = document.getElementById(hash.slice(1));
    const s = target?.closest('.hs-sec');
    if (s && (target !== s || search.value.trim()) && $('.ob-brief',s)) expand(s,true);
  }
  document.addEventListener('click', e => {
    const a = e.target.closest('a[href^="#"]');
    if (a) reveal(a.hash);
  },true);
  window.addEventListener('hashchange', () => reveal(location.hash));
  const search = $('input',panel);
  search.oninput = () => {
    const q = normalize(search.value.trim());
    const hits = q ? index.filter(row => q.split(' ').every(word => row[2].includes(word))) : [];
    $('.ob-status',panel).textContent = !q ? '' : hits.length ? hits.length+' matching charts and topics' : 'No matches. Try dialysis, blood pressure or a province.';
    $('.ob-results',panel).replaceChildren(...hits.map(([id,t])=>link(id,t)));
  };

  const [kind,home,other] = all('#ob-local select');
  const report = $('.ob-report');
  const regions = [
    ['#nephrologists',0,'Kidney specialists per million people · PSN 2026','11.7'],
    ['#ages',0,'Children’s kidney specialists per million children aged 0–14 · PSN 2026','5.6'],
    ['#new-hd-regions',0,'New hemodialysis registry entries per million people · DOH 2025','342'],
    ['#ages',1,'People aged 60 or older · Census 2024','10.2%'],
    ['#regional-deaths',0,'Registered genitourinary deaths per 100,000 people · PSA 2023','21.0']
  ].map(([id,i,label,national]) => {
    const rows = all('.hs-row',all(id+' .hs-bars')[i]);
    return {id,label,values:new Map([['Philippines',national],...rows.map(r=>[$('.hs-name',r).textContent,$('.hs-val',r).textContent])])};
  });
  const provinces = all('#provinces .hs-table tbody tr');
  const supply = [
    ['Listed hemodialysis centers · Finder, Dec 2026','1,856',1],
    ['Centers per million people · 2024 census population','16.5',3]
  ].map(([label,total,col])=>({label,id:'#provinces',values:new Map([['Philippines',total],...provinces.map(r=>[r.cells[0].textContent,r.cells[col].textContent])])}));
  function compare() {
    const local = kind.selectedIndex===1;
    const places = [home.value,other.value];
    all('.ob-mark,.ob-second').forEach(el=>el.classList.remove('ob-mark','ob-second'));
    report.replaceChildren();
    if (!home.value) return;
    if (home.value===other.value) {
      report.textContent='Pick a different place to compare.';
      return;
    }
    const table = node('table','');
    const head = table.createTHead().insertRow();
    for (const name of ['Measure',...places]) head.append(node('th',name));
    const body = table.createTBody();
    for (const {label,id,values} of local?supply:regions) {
      const row = body.insertRow();
      const th = node('th','');
      th.scope='row';
      th.append(link(id.slice(1),label));
      row.append(th);
      places.forEach(place=>{
        const value = values.get(place);
        row.insertCell().textContent = value==='0' && (local || id==='#nephrologists'||id==='#ages') ? '0 listed' : value || 'Unavailable';
      });
    }
    report.append(table,node('p',local ?
      'Cities count toward their surrounding province. A high rate in a small province may reflect just one center. Check availability before traveling.' :
      'Rates use 2024 census populations and older regional boundaries. Some doctors have no region listed. Reporting varies, especially in BARMM. Low counts may reflect missing records. Deaths include other urinary and reproductive conditions and are unadjusted for age.'));
    const rows = local ? [...provinces,...all('#provinces .hs-row, .hs-map [data-tip]')] :
      all('#new-hd-regions .hs-row,#nephrologists .hs-row,#ages .hs-row,#regional-deaths .hs-row,#regional-heart .hs-row,#regional-infections .hs-row');
    rows.forEach(r=>{
      const name = r.cells?.[0].textContent || $('.hs-name',r)?.textContent || r.dataset.tip.split(':')[0];
      if (places.includes(name)) r.classList.add(name===home.value?'ob-mark':'ob-second');
    });
  }
  function locations() {
    const names = [...(kind.selectedIndex?supply:regions)[0].values.keys()].filter(n=>n!=='Philippines').sort();
    home.replaceChildren(new Option('Choose a place',''),...names.map(n=>new Option(n,n)));
    other.replaceChildren(new Option('Philippines','Philippines'),...names.map(n=>new Option(n,n)));
    compare();
  }
  kind.onchange=locations;
  home.onchange=other.onchange=compare;
  locations();

  const visual = $('#ob-visual select');
  const stats = [
    ['Adults aged 20+ with CKD · GBD 2023, age-adjusted',18.5,'compare','adults'],
    ['Adults aged 30–79 with high blood pressure · WHO 2019',33.8,'risk','adults'],
    ['Adults aged 30–79 with high blood pressure who have it controlled · WHO 2019',17.1,'risk','adults with high blood pressure'],
    ['Diabetes as the cause of kidney failure · Renal Registry, March 2025',30,'causes','registered dialysis patients'],
    ['Hemodialysis share of PhilHealth benefits · 2025',24.8,'kidney','pesos paid'],
    ['Household share of health spending · National Health Accounts 2025',41.2,'economics','pesos spent']
  ];
  stats.forEach(([label])=>visual.add(new Option(label)));
  visual.onchange = () => {
    const [label,p,id,unit] = stats[visual.selectedIndex];
    const grid = node('div','','ob-grid');
    grid.setAttribute('aria-hidden','true');
    const people = !unit.startsWith('pesos');
    for (let i=0;i<100;i++) grid.append(node('i','',(people?'person ':'')+(i<Math.round(p)?'filled':'')));
    const caption = node('div','');
    const n = Math.round(100/p);
    caption.append(node('strong',p+'%'),node('p',label),
      node('p','About '+Math.round(p)+' in 100 '+unit+' ('+(Math.abs(100/n-p)<2?'roughly 1 in '+n:'roughly '+Math.round(p/10)+' in 10')+'). Each symbol represents 1%, rounded to the nearest whole symbol.'),
      link(id,'See data and source →'));
    caption.lastChild.onclick = () => expand(document.getElementById(id),true);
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
    [/growing fast/, 'The registry reported 11,549 more people on dialysis in 2024 than in 2023. That difference includes changes in who remained on treatment. The totals are preliminary.'],
    [/New patients entered/, 'The first chart groups records by year of entry. The second divides the 2025 entries by age. Late reporting can move a patient into a later year.'],
    [/Hepatitis/, 'The percentages cover people tested at entry. A positive result cannot tell us where or when an infection began.'],
    [/Top 10 causes/, 'The tenth category includes kidney failure alongside other conditions. Registrations are still coming in, so the 2025 ranking may change.'],
    [/Deaths from kidney/, 'WHO estimates roughly twice as many deaths in 2023 as in 2000. Population growth and aging contribute to the increase in counts.'],
    [/Top 10 medical/, 'One person can have several claims. This shows what PhilHealth paid for and cannot tell us how common each illness is.'],
    [/Top 10 procedures/, 'A person having dialysis three times a week can account for 156 claims in a year. Frequent sessions help explain the large bar.'],
    [/Where the money/, 'These are the ten most frequently claimed procedures sorted by spending. A long bar can reflect many claims, a large payment per claim, or both.'],
    [/Who pays for health/, 'Imagine ₱100 spent on health care. Households paid about ₱41 directly. The other ₱59 came through government, insurance and other schemes.'],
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
  for (const h of all('.hs-sec h3')) {
    const note = notes.find(([pattern])=>pattern.test(h.textContent));
    if (!note) continue;
    const detail = node('details','','ob-note');
    detail.append(node('summary','Explain this chart'),node('p',note[1]));
    const cap = h.nextElementSibling;
    (cap?.matches('.cap')?cap:h).after(detail);
  }
})();
