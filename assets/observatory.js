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
  const paths={
      explain:'M9 19h6m-5 3h4M9 16c0-3-4-3-4-8a7 7 0 0 1 14 0c0 5-4 5-4 8z',
      table:'M3 4h18v16H3zM3 10h18M3 15h18M10 10v10',
      export:'M12 3v12m-5-5 5 5 5-5M4 15v4a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-4',
      share:'M21 5a3 3 0 1 1-6 0 3 3 0 1 1 6 0M9 12a3 3 0 1 1-6 0 3 3 0 1 1 6 0m12 7a3 3 0 1 1-6 0 3 3 0 1 1 6 0M8.6 10.5l6.8-4M8.6 13.5l6.8 4',
      down:'M6 9l6 6 6-6',
  db:'M3 6a9 3 0 1 0 18 0a9 3 0 1 0-18 0v12a9 3 0 0 0 18 0V6M3 12a9 3 0 0 0 18 0',
  list:'M8 5H5v16h14V5h-3M9 3h6v4H9zM9 12h6M9 16h4',
  link:'M10 13a5 5 0 0 0 7 0l3-3a5 5 0 0 0-7-7l-2 2M14 11a5 5 0 0 0-7 0l-3 3a5 5 0 0 0 7 7l2-2',
  chart:'M3 3v18h18M8 16v-5m5 5V5m5 11V8',
  book:'M12 6Q8 3 2 5v14q6-2 10 1 4-3 10-1V5q-6-2-10 1v14',
  search:'M17 10a7 7 0 1 1-14 0 7 7 0 1 1 14 0M15 15l6 6',
  pin:'M20 10c0 5-8 12-8 12S4 15 4 10a8 8 0 0 1 16 0M15 10a3 3 0 1 0-6 0 3 3 0 1 0 6 0',
  map:'M3 5l6-2 6 3 6-2v15l-6 2-6-3-6 2zM9 3v15m6-12v15',
  report:'M6 2h8l5 5v15H5V2h1m8 0v6h5m-10 9v-3m3 3v-6m3 6v-4',
  chat:'M5 4h14q2 0 2 2v10q0 2-2 2H9l-6 4V6q0-2 2-2M9 9a3 3 0 1 1 4 2l-1 1m0 3v-.1',
  diff:'M3 8h17l-4-4M21 16H4l4 4',
  pie:'M10 3a9 9 0 1 0 11 11H10zM14 2v8h8a9 9 0 0 0-8-8',
  arrow:'M4 12h16m-6-6 6 6-6 6',
  right:'M9 6l6 6-6 6',
  tour:'M21 12a9 9 0 1 1-18 0 9 9 0 1 1 18 0m-5-4-2.5 5.5L8 16l2.5-5.5z',
  audio:'M3 15v-4a9 9 0 0 1 18 0v4M3 14h4v7H5q-2 0-2-2zm18 0h-4v7h2q2 0 2-2z',
  reset:'M4 4v6h6M4 10a8 8 0 1 1 1 7'}
  const icon=id=>'<svg class="ob-ic" focusable="false" aria-hidden="true" viewBox="0 0 24 24" stroke="currentColor" stroke-width="1.75" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="'+paths[id]+'"/></svg>'
  all('#about-data .hs-how summary').forEach((el,i)=>{
    el.insertAdjacentHTML('afterbegin',icon(['db','list','link','chart','book'][i]));
    el.insertAdjacentHTML('beforeend','<span aria-hidden="true"></span>');
  });
  const data = JSON.parse($('#ob-data').textContent);
  const {facts:f,stats:presets} = data;
  const national = 'Philippines';
  const ph = data.region[national];
  const number = v => v == null ? 'No data available' : v.toLocaleString('en-US');
  // One headline figure per topic: question, figure, what it counts, context.
  // Figure, label and context read as continuous text for search and listening.
  const headlines = {
    compare: ['How common is kidney disease?', `${presets[0][1]}%`, 'of Filipino adults aged 20 or older are estimated to have chronic kidney disease (CKD)', `Worldwide, the estimate is ${f.world}%. The Global Burden of Disease study (2023) adjusts for age so countries can be compared.`],
    kidney: ['What does kidney disease cost the country?', `₱${Math.round(presets[4][1])}`, 'of every ₱100 PhilHealth paid in benefits in 2025 went to hemodialysis', `Kidney and other urinary diseases also accounted for ${number(f.kidneyDeaths)} registered deaths that year (Philippine Statistics Authority, provisional).`],
    diabetes: ['How does diabetes affect the kidneys?', `${Math.round(f.pr.dn/10)} in 10`, 'registered dialysis cases are linked to diabetes', `Diabetes can damage the tiny filters in the kidneys. The share was ${Math.round(f.pr.dn)}% in the Philippine Renal Disease Registry in ${f.pr.asof}.`],
    risk: ['Who has high blood pressure?', `${presets[1][1]}%`, 'of Filipino adults aged 30 to 79 have high blood pressure', `Among them, ${presets[2][1]}% have it under control. These are WHO estimates for ${f.bpYear}.`],
    causes: ['Why do kidneys fail?', `${Math.round((f.pr.dn+f.pr.htn)/10)} in 10`, 'registered dialysis cases are linked to high blood pressure or diabetes', `The combined share was ${Math.round(f.pr.dn+f.pr.htn)}% in the Philippine Renal Disease Registry in ${f.pr.asof}. The causes can overlap.`],
    dialysis: ['How fast is dialysis growing?', number(f.pr.pts2024), 'people were on dialysis in 2024 (preliminary)', `That is ${Math.round((f.pr.pts2024/f.pr.pts2023-1)*100)}% more than the ${number(f.pr.pts2023)} reported for 2023 by the Philippine Renal Disease Registry.`],
    deaths: ['How many people die of kidney disease?', number(f.who[1]), `deaths from kidney diseases in ${f.who[0]}, by WHO estimate`, 'Death certificates can list another underlying cause, such as diabetes, so registered counts differ.'],
    philhealth: ['What does PhilHealth pay for?', number(f.sessions), 'hemodialysis claims paid by PhilHealth in 2025', 'These are claims, not people. One person can have many claims in a year, and PhilHealth does not publish how many people they belong to.'],
    economics: ['How much do families pay?', `₱${Math.round(presets[5][1])}`, 'of every ₱100 spent on health care came directly from households in 2025', 'This covers all health care in the Philippine National Health Accounts. An individual dialysis bill can vary.'],
    children: ['What about children?', number(f.cases), 'children with advanced kidney disease (stage 5) were reported by six referral hospitals in 2025', 'The Pediatric Nephrology Society figures cover only those hospitals.'],
    'new-hd-regions': ['Where are dialysis patients registered?', number(ph.entries), `new hemodialysis entries in the Department of Health regional tables in ${f.year}`, 'Some centers report late, so the year of entry can differ from the year treatment started.'],
    nephrologists: ['Where are kidney specialists?', String(data.region['National Capital Region'].doctors), 'kidney specialists listed per million people in Metro Manila', `The national figure is ${ph.doctors} per million (Philippine Society of Nephrology ${f.workforceYear}, 2024 census). Some specialists have no listed region.`],
    ages: ['Where are children’s kidney doctors?', String(ph.children), 'pediatric kidney specialists listed per million children aged 0–14 nationally', `From the ${f.workforceYear} list. Some doctors have no region listed, and families may travel for care.`],
    'regional-deaths': ['How do regional death rates compare?', String(ph.gu), 'registered deaths per 100,000 people from kidney and other genitourinary conditions in 2023', 'This includes other urinary and reproductive conditions. Missing records affect regional comparisons, especially in BARMM.'],
    'regional-heart': ['Why does heart health matter?', `${Math.round(f.heartShare)} in 100`, 'registered deaths in 2023 were from heart and blood vessel diseases', 'High blood pressure can damage both the heart and kidneys. Source: Philippine Statistics Authority.'],
    'regional-infections': ['Why do infections matter?', number(f.infections), 'infection deaths were registered across the whole population in 2023', 'Kidney failure can weaken defenses against infection. Source: Philippine Statistics Authority.'],
    provinces: ['Where are dialysis centers?', number(data.province[national].centers), 'hemodialysis centers are listed on the Kidney Care Finder as of December 2026', 'A listing cannot tell you whether a center has open slots. Confirm before visiting.']
  };
  const topics = Object.fromEntries(Object.entries(headlines).map(([id,[question,figure,label,context]]) =>
    [id,[question,`${figure} ${label}. ${context}`]]));
  // Parallel summaries use the same dated inputs as the English text.
  const filipinoTopics={
    compare:['Gaano kadalas ang sakit sa bato?',`Ayon sa pag-aaral na Global Burden of Disease, tinatayang ${presets[0][1]}% ng mga Pilipinong edad 20 pataas ang may pangmatagalang sakit sa bato (CKD) noong 2023. Sa buong mundo, ${f.world}% ang tantiya. Isinaalang-alang ang pagkakaiba ng edad sa paghahambing.`],
    kidney:['Magkano ang ginagastos ng PhilHealth sa dialysis?',`Noong 2025, humigit-kumulang ₱${Math.round(presets[4][1])} sa bawat ₱100 na ibinayad ng PhilHealth para sa mga benepisyo ang napunta sa hemodialysis. Hiwalay ang bilang sa bawat sesyon.`],
    diabetes:['Paano naaapektuhan ng diabetes ang mga bato?',`Maaaring masira ng diabetes ang maliliit na pansala sa mga bato. Ayon sa Philippine Renal Disease Registry (${f.pr.asof}), may kaugnayan sa diabetes ang humigit-kumulang ${Math.round(f.pr.dn/10)} sa bawat 10 naitalang kaso ng dialysis.`],
    risk:['Ilan ang may mataas na presyon ng dugo?',`Ayon sa tantiya ng WHO noong ${f.bpYear}, ${presets[1][1]}% ng mga Pilipinong edad 30 hanggang 79 ang may mataas na presyon ng dugo. Sa mga may ganitong kondisyon, ${presets[2][1]}% ang kontrolado ang presyon.`],
    causes:['Bakit humihina ang paggana ng mga bato?',`Ayon sa Philippine Renal Disease Registry (${f.pr.asof}), mga ${Math.round((f.pr.dn+f.pr.htn)/10)} sa bawat 10 kaso ng dialysis ang iniugnay sa altapresyon o diabetes. Maaaring magkasabay ang dalawang ito sa isang tao.`],
    dialysis:['Gaano kabilis dumarami ang mga nagda-dialysis?',`Paunang bilang ng Philippine Renal Disease Registry ang ${number(f.pr.pts2023)} na nagda-dialysis noong 2023 at ${number(f.pr.pts2024)} noong 2024. Maaaring magbago pa ang mga bilang.`],
    deaths:['Ilan ang namamatay dahil sa sakit sa bato?',`Tinataya ng WHO na mga ${number(f.who[1])} ang namatay dahil sa mga sakit sa bato sa Pilipinas noong ${f.who[0]}. Maaaring ibang sakit, gaya ng diabetes, ang nakatalang pangunahing sanhi sa sertipiko ng pagkamatay.`],
    philhealth:['Ano ang binabayaran ng PhilHealth?',`Noong 2025, binayaran ng PhilHealth ang ${number(f.sessions)} kahilingan sa bayad (claims) para sa hemodialysis. Maaaring marami sa mga ito ang para sa iisang tao, kaya hindi ito bilang ng mga pasyente.`],
    economics:['Magkano ang gastos ng mga pamilya?',`Ayon sa Philippine National Health Accounts, mga ₱${Math.round(presets[5][1])} sa bawat ₱100 na ginastos sa kalusugan noong 2025 ang direktang binayaran ng mga pamilya. Saklaw nito ang lahat ng uri ng pangangalaga. Iba-iba ang gastos sa dialysis.`],
    children:['Paano naman ang mga bata?',`Noong 2025, anim na ospital na tumatanggap ng mga pasyenteng ipinapadala mula sa ibang pasilidad ang nag-ulat ng ${number(f.cases)} batang may sakit sa bato na nasa ika-5 yugto. Ang anim na ospital lamang ang saklaw ng bilang.`],
    'new-hd-regions':['Saan naitala ang mga nagpa-hemodialysis?',`May ${number(ph.entries)} bagong tala ng hemodialysis sa mga talahanayan ng DOH ayon sa rehiyon noong ${f.year}. Maaaring mas maaga ang pagsisimula ng paggamot kaysa sa pagkakatala nito.`],
    nephrologists:['Nasaan ang mga espesyalista sa bato?',`Noong ${f.workforceYear}, may ${data.region['National Capital Region'].doctors} espesyalista sa bato sa talaan ng Philippine Society of Nephrology bawat milyong residente ng Metro Manila. Sa buong bansa, ${ph.doctors} bawat milyon batay sa sensus noong 2024. Walang nakatalang rehiyon ang ilang doktor.`],
    ages:['Nasaan ang mga espesyalista sa bato ng mga bata?',`Noong ${f.workforceYear}, may ${ph.children} nakalistang espesyalista sa bato ng mga bata sa bawat milyong batang edad 0 hanggang 14 sa bansa. May mga pamilyang pumupunta sa ibang rehiyon para magpagamot.`],
    'regional-deaths':['Paano ihahambing ang pagkamatay sa mga rehiyon?',`Noong 2023, nagtala ang PSA ng mga ${ph.gu} pagkamatay sa bawat 100,000 katao dahil sa mga sakit sa bato, iba pang bahagi ng daanan ng ihi at mga organo ng reproduksiyon. Kulang ang ilang tala, lalo na sa BARMM.`],
    'regional-heart':['Bakit mahalaga ang kalusugan ng puso?',`Maaaring mapinsala ng altapresyon ang puso at mga bato. Ayon sa PSA, mga ${Math.round(f.heartShare)} sa bawat 100 pagkamatay na naitala noong 2023 ang sanhi ng sakit sa puso at mga daluyan ng dugo.`],
    'regional-infections':['Bakit mahalaga ang datos tungkol sa impeksiyon?',`Maaaring humina ang panlaban sa impeksiyon kapag hindi na gumagana nang sapat ang mga bato. Noong 2023, nagtala ang PSA ng ${number(f.infections)} pagkamatay dahil sa impeksiyon sa buong populasyon.`],
    provinces:['Saan may sentro ng dialysis?',`Noong Disyembre 2026, may ${number(data.province[national].centers)} sentro ng hemodialysis sa Kidney Care Finder. Tawagan muna ang sentro para malaman kung may bakanteng iskedyul.`]
  };
  // Match stable source anchors even when the order of topics changes.
  const filipinoNotes={
    'compare-1':'Isinaalang-alang ang edad sa paghahambing ng mga bansa. Mas mataas ang tantiya ng CKD sa Pilipinas kaysa sa buong mundo at malapit ito sa tantiya sa Indonesia.',
    'compare-2':'Kung magkapareho ang bilang at mga edad ng mga taong ihahambing, mahigit doble ang tinatayang dalas ng pagkamatay dahil sa CKD sa Pilipinas kumpara sa buong mundo.',
    'compare-3':'Kasama rito ang mga nagda-dialysis at mga taong may gumaganang inilipat na bato. Maaaring mababa ang bilang kung mahirap makakuha ng paggamot o kulang ang mga tala.',
    'diabetes-1':'Mas malaki ang bahagdan ng mga nasa hustong gulang na mataas ang asukal sa dugo matapos mag-ayuno noong 2023 kaysa noong 1998. Kailangan pang suriin ang isang mataas na resulta bago makumpirma ang diabetes.',
    'diabetes-2':'Mas madalas ang mataas na resulta sa mas matatanda. Huwag pagsamahin ang mga pangkat ayon sa edad, tirahan at kabuhayan dahil maaaring maulit ang bilang ng isang tao.',
    'diabetes-3':'Iba-iba ang edad at pinagmulan ng datos sa bawat hakbang. Hindi matutukoy sa pagbabawas ng mga porsiyento kung ilan ang tumigil sa pagpapagamot. Ang puwang ay nangangahulugang walang datos.',
    'risk-1':'Lahat ng edad 30 hanggang 79 ang saklaw ng unang porsiyento. Ang tatlong kasunod ay para lamang sa may altapresyon. Sa kanila, mga isa sa anim ang kontrolado ang presyon.',
    'risk-2':'Pinakakaraniwan ang mababang HDL. Maaaring higit sa isa ang resultang wala sa normal na antas sa isang tao, kaya puwedeng lumampas sa 100% ang kabuuan.',
    'risk-3':'Mas madalas na mataas ang presyon ng mga nakatatanda nang sukatin sa sarbey. Maaaring normal ang sukat ng taong kontrolado ng gamot ang presyon.',
    'risk-4':'Dalawang magkaibang pamantayan ang ginamit para sa labis na katabaan sa parehong grupo. Mas marami ang pasok sa mas mababang pamantayan ng Asia-Pacific.',
    'causes-1':'Altapresyon at diabetes ang karamihan sa mga naitalang sanhi. Hindi kasama rito ang mga hindi nakapagsimula ng dialysis.',
    'causes-2':'Diabetes ang nangungunang sanhi sa tantiyang ito ng mga pagkamatay dahil sa CKD. Ibang grupo ang binibilang sa tsart ng dialysis.',
    'dialysis-1':`Ayon sa paunang ulat, nadagdagan ng ${number(f.pr.pts2024-f.pr.pts2023)} ang bilang ng mga nagda-dialysis mula 2023 hanggang 2024. Kasama sa kabuuan ang mga nagpapatuloy sa paggamot.`,
    'dialysis-2':'Taon ng pagkakatala ang batayan ng unang tsart. Edad ng mga naitala noong 2025 ang batayan ng ikalawa. Posibleng mas huli ang tala kaysa sa simula ng paggamot.',
    'dialysis-3':'Tanging mga nasuri noong ipasok sa talaan ang saklaw ng porsiyento. Hindi matutukoy sa positibong resulta kung saan o kailan nagsimula ang impeksiyon.',
    'deaths-1':'Kasama sa ikasampung kategorya ang pagpalya ng bato at iba pang sakit. Maaaring magbago ang pagkakasunod para sa 2025 habang dumarating ang mga tala.',
    'deaths-2':'Ayon sa WHO, halos doble ang tinatayang bilang ng namatay noong 2023 kumpara noong 2000. Nakaaapekto rin ang paglaki at pagtanda ng populasyon.',
    'philhealth-1':'Maaaring maraming kahilingan sa bayad ang para sa isang pasyente. Makikita rito ang binayaran ng PhilHealth. Hindi nito sinusukat kung gaano kalaganap ang sakit.',
    'philhealth-2':'Paulit-ulit ang dialysis, kaya maaaring marami ang kahilingan sa bayad ng iisang tao sa isang taon. Bilang ito ng mga binayarang kahilingan, hindi ng mga pasyente.',
    'philhealth-3':'Inayos ayon sa halaga ang sampung pinakamaraming kahilingan para sa mga pamamaraan at pakete. Maaaring mataas ang kabuuan dahil sa dami ng mga kahilingan o sa laki ng bawat bayad.',
    'economics-1':`Sa bawat ₱100 na ginastos sa kalusugan, mga ₱${Math.round(presets[5][1])} ang direktang binayaran ng pamilya. Ang natira ay mula sa pamahalaan, seguro at iba pang paraan ng pagpopondo.`,
    'economics-2':'Benepisyo bawat sesyon ang nasa tsart. Maaaring iba ang aktuwal na singil. Magkahiwalay ang kabuuang singil at ang binayaran ng pasyente sa paunang pag-aaral.',
    'economics-3':'Noong 2018, mas malaking bahagi ng gastos ang direktang binayaran ng pamilya para sa pangangalagang hindi kailangang maospital. Hindi pa saklaw ang mga sumunod na pagtaas ng benepisyo.',
    'children-1':'Mga batang nakita sa mga kalahok na ospital ang binilang. Maaaring mas marami sa kanila ang may komplikadong sakit dahil dito sila ipinadala para gamutin.',
    'children-2':'Kaunti ang naiulat na transplant bawat taon. Kahit ilang bata lamang ang madagdag o mabawas, kapansin-pansin na ang pagbabago sa tsart.',
    'new-hd-regions-2':'Magkasamang binilang dito ang hemodialysis at peritoneal dialysis, ayon sa taon ng pagkakatala. Hindi pa buo ang pinakahuling taon, kaya ang huling buong taon ang nasa tsart. Nakaaapekto rin ang paraan ng pag-uulat at pagpunta ng pasyente sa ibang rehiyon para magpagamot.',
    'new-hd-regions-1':'Isinaalang-alang ang dami ng residente. Nakaaapekto rin ang paraan ng pag-uulat at pagpunta ng pasyente sa ibang rehiyon para magpagamot.',
    'nephrologists-1':'Bilang ito ng nakalistang espesyalista sa bawat milyong residente. Walang rehiyon sa tala ng ilang doktor. Ang sero sa listahan ay hindi patunay na walang doktor sa lugar.',
    'ages-1':'Mga batang edad 0 hanggang 14 ang batayan ng paghahambing. Maaari ring tumanggap ang doktor ng mga bata mula sa ibang rehiyon.',
    'ages-2':'Mas mahaba ang guhit kung mas malaki ang bahagi ng mga residenteng edad 60 pataas. Maaaring mas malaki rin ang pangangailangan nila sa pangangalaga sa bato.',
    'regional-deaths-1':'Kasama ang mga sakit sa bato, daanan ng ihi at mga organo ng reproduksiyon. Nakaaapekto sa paghahambing ang edad at kakulangan sa pagpaparehistro, lalo na sa BARMM.',
    'regional-deaths-2':'Diabetes ang nakatalang sanhi ng mga pagkamatay na ito. Maaaring may komplikasyon din sa bato. Kung kulang ang rehistro, maaaring magmukhang mababa ang bilang.',
    'regional-heart-1':'Kasama ang atake sa puso at stroke. Maaaring mas mataas ang bilang sa bawat 100,000 katao sa rehiyong mas maraming matatanda dahil may epekto ang edad sa panganib.',
    'regional-heart-2':'Kasama na ang mga pagkamatay dahil sa altapresyon sa kabuuang bilang para sa puso at mga daluyan ng dugo. Madodoble ang bilang kung pagdaragdagin ang dalawa.',
    'regional-infections-1':'Kasama ang pulmonya, tuberkulosis at COVID-19 sa buong populasyon. Maaaring mas mababa sa tunay na bilang ang mga naitala, lalo na sa BARMM.',
    'regional-infections-2':'Bahagi na ng kabuuang bilang ng impeksiyon ang tuberkulosis. Lahat ng residente ang batayan, pati ang walang sakit sa bato.',
    'provinces-1':'Sa maliit na populasyon, kahit isang sentro lang ay maaaring magbigay ng mataas na bilang bawat milyon. Pantay ang bilang ng maliit at malaking klinika. Hindi makikita sa mapa kung may bakanteng iskedyul.',
    'provinces-2':'Maaaring magbigay ng iba’t ibang serbisyo ang iisang ospital. Mas madalang ang pagpunta sa klinika kapag sa bahay ang dialysis. Hindi sapat ang bilang ng mga pasilidad para malaman kung ilang tao ang kayang gamutin.'
  };

  const sections = Object.keys(topics).map(id => document.getElementById(id)).filter(Boolean);
  const panel = node('div', '', 'ob-panel');
  panel.id = 'explore-statistics';
  panel.innerHTML = `
    <div class="ob-line"><strong>Explore the numbers</strong>
      <div class="ob-switch" role="group" aria-label="Reading mode">
        <button aria-pressed="true">Simple view</button><button aria-pressed="false">Detailed view</button>
      </div>
    </div>
    <div class="ob-find"><input type="search" aria-label="Find a statistic" placeholder="Search stats or places" autocomplete="off" maxlength="100" aria-controls="ob-results"><button id="ob-clear">Clear</button></div>
    <div class="ob-suggest">Try <button>Cebu</button><button>Kidney doctors</button><button>Dialysis cost</button> <button id="ob-ask" aria-expanded="false" aria-controls="ob-examples">Ask the Observatory</button></div>
    <div id="ob-examples" hidden></div>
    <div class="ob-status" role="status"></div><div id="ob-results" class="ob-results"></div>
    <details class="ob-questions" id="ob-questions"><summary>What would you like to know?</summary><div></div></details>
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
    const [,figure,label,context] = headlines[section.id];
    brief.append(node('strong',figure,'ob-headline'),node('span',label,'ob-headlabel'),node('p',context),toggle,link(panel.id,'All topics ↑'));
    $('h2',section).after(brief);
  }
  function expand(section,on) {
    section.classList.toggle('ob-open',on);
    const b = $('.ob-brief button',section);
    b.setAttribute('aria-expanded',String(on));
    translate(b,on?'Hide details':'See charts and sources',on?'Itago ang detalye':'Tingnan ang mga tsart at sanggunian');
  }
  // Simple view first (phone readers found Detailed overwhelming); a link's
  // ?view= wins, then the visitor's last choice.
  const VIEW_KEY = 'rcm-observatory-view';
  const modes = all('.ob-switch button',panel);
  modes.forEach((b,i) => b.onclick = () => {
    document.body.classList.toggle('ob-simple', i===0);
    modes.forEach(m => m.setAttribute('aria-pressed',String(m===b)));
    sections.forEach(s => expand(s,false));
    try { localStorage.setItem(VIEW_KEY, i===0?'simple':'detailed'); } catch {}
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
    [/Causes of kidney failure in dialysis/, 'High blood pressure and diabetes together account for most recorded causes among dialysis patients. People unable to start dialysis are missing from this group.'],
    [/Causes of chronic kidney disease deaths/, 'Diabetes leads in this estimate of CKD deaths. The dialysis chart counts a different group, so the rankings can differ.'],
    [/growing fast/, `The registry reported ${number(f.pr.pts2024-f.pr.pts2023)} more people on dialysis in 2024 than in 2023. That difference includes changes in who remained on treatment. The totals are preliminary.`],
    [/New patients entered/, 'The first chart groups records by year of entry. The second divides the 2025 entries by age. Late reporting can move a patient into a later year.'],
    [/Hepatitis/, 'The percentages cover people tested at entry. A positive result cannot tell us where or when an infection began.'],
    [/Top 10 causes/, 'The tenth category includes kidney failure alongside other conditions. Registrations are still coming in, so the 2025 ranking may change.'],
    [/Deaths from kidney/, 'WHO estimates roughly twice as many deaths in 2023 as in 2000. Population growth and aging contribute to the increase in counts.'],
    [/Top 10 medical/, 'One person can have several claims. This shows what PhilHealth paid for and cannot tell us how common each illness is.'],
    [/Top 10 procedures/, 'Dialysis is repeated through the year, so one person can have many claims. The bar counts paid claims, not patients.'],
    [/Where the money/, 'These are the ten most frequently claimed procedures sorted by spending. A long bar can reflect many claims, a large payment per claim, or both.'],
    [/Who pays for health/, `Imagine ₱100 spent on health care. Households paid about ₱${Math.round(presets[5][1])} directly. The other ₱${100-Math.round(presets[5][1])} came through government, insurance and other schemes.`],
    [/Dialysis benefit/, 'The bars show the benefit per session. Actual bills vary. The preliminary study calculates average patient payments separately from average charges.'],
    [/Who pays for noncommunicable/, 'Households paid a larger share for outpatient visits than for hospital care. These 2018 figures predate the recent benefit increases.'],
    [/children.s kidneys/, 'The bars count children seen by participating hospitals. Referral hospitals often see complex cases, so the mix may differ elsewhere.'],
    [/transplants in children/, 'Only a few operations were reported each year. A change of just a few children can make a large difference to a bar.'],
    [/^All new dialysis/, 'Hemodialysis and peritoneal dialysis are counted together, by year of entry. The latest year is not complete, so the chart uses the last full year. Reporting and patients traveling for care can also affect rankings.'],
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
    units: ['People, entries or claims?', [
      [number(f.pr.pts2024),'people on dialysis · preliminary PRDR 2024'],
      [number(f.age.total),`new HD and PD entries · DOH age table ${f.year}`],
      [number(f.sessions),'paid hemodialysis claims · PhilHealth 2025']],
      `One person can have many claims in a year, so paid claims cannot be turned into a number of patients. The age table includes ${number(f.age.hd_total)} hemodialysis (HD) and ${number(f.age.pd_total)} peritoneal dialysis (PD) entries. The separate regional table reports ${number(ph.entries)} HD entries. The tables disagree. Keep each total with its own table.`,'dialysis'],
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
  describe('new-hd-regions-2','registry derived incomplete','doh_foi_2026_17248 psa_popcen_2024','Hemodialysis and peritoneal dialysis together. The latest year is partial. Reporting varies, especially in BARMM.','incidence');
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
            display:$('.hs-val',el).textContent,detail:el.dataset.tip||'',
            precise:el.dataset.precise,count:el.dataset.count?Number(el.dataset.count):null});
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
  const chartViews=new Map();
  const sourceNames={
    gbd_ckd_2023:'GBD 2023 CKD Collaborators',isn_gkha_osea_2023:'ISN Global Kidney Health Atlas',
    fnri_ar_2023:'FNRI',fnri_nns_2023:'FNRI Nutrition Survey',fnri_nns_2023_p1:'FNRI Nutrition Survey',
    ncdrisc_dm_2024:'NCD-RisC',idf_atlas_2025:'IDF',who_gho:'WHO',prdr_2025:'Philippine Renal Disease Registry',
    gbd_results_2023:'IHME · GBD 2023',doh_registry_tables:'DOH renal registry',
    psa_cod_2025:'PSA',who_ghe_2023:'WHO Global Health Estimates',philhealth_snc_2025:'PhilHealth',
    psa_pnha_2025:'PSA Health Accounts',pids_hefp_hd_2026:'PIDS-HEFP',pids_dp_2023_01:'PIDS',
    pnsp_registry_2022:'PNSP renal registry',psn_nephrologists_2026:'PSN',
    psa_popcen_2024:'PSA census',psa_popcen_2024_age:'PSA census',psa_deaths_region_2023:'PSA deaths',
    rcm_finder_hd:'Kidney Care Finder',doh_licensed_hospitals_2025:'DOH'
  };
  function chartSources(meta,originals){
    const src=disclosure('');
    src.className='ob-source';
    const names=[...new Set(meta.sources.map(k=>sourceNames[k]||data.sources[k].label.split('. ')[0]))];
    const summary=$('summary',src);
    summary.innerHTML=icon('book')+'<span>'+(meta.sources.length>1?'Sources':'Source')+'</span>';
    summary.append(node('b',names.join(' · ')));
    summary.insertAdjacentHTML('beforeend',icon('down'));
    const urls=new Set();
    for(const key of meta.sources){
      const p=node('p',''),ref=reference(key);
      if(ref.href)urls.add(ref.href);
      p.append(ref);
      src.append(p);
    }
    // Retain any primary link not already supplied by the structured metadata.
    for(const el of originals){
      for(const a of el.matches('a')?[el]:all('a',el)){
        if(!urls.has(a.href)){
          const p=node('p','');
          p.append(a);
          src.append(p);
          urls.add(a.href);
        }
      }
    }
    src.append(node('p','Figures checked '+data.checked));
    return src;
  }

  function chartTable(item,blocks){
    const wrap=node('div','','ob-chart-table');
    wrap.hidden=true;
    const existing=blocks.filter(el=>el.matches('.hs-table'));
    // A provincial chart only displays the extremes. Use the full accessible table.
    if(item.province){
      wrap.append($('.hs-tw',existing.shift()));
    } else {
      const table=node('table','');
      table.setAttribute('aria-label',item.title+' · '+item.context);
      const head=table.createTHead().insertRow();
      const deaths=item.rows.every(r=>r.count!=null);
      for(const title of ['Category',...(deaths?['Deaths']:[]),'Value']){
        const th=node('th',title);
        th.scope='col';
        head.append(th);
      }
      const body=table.createTBody();
      for(const r of item.rows){
        const tr=body.insertRow();
        const th=node('th',r.label);
        th.scope='row';
        tr.append(th);
        if(deaths)tr.insertCell().textContent=number(r.count);
        tr.insertCell().textContent=r.precise||r.display;
      }
      wrap.append(table);
    }
    for(const table of existing){
      const summary=$('summary',table);
      if(summary.textContent==='Show as a table')summary.textContent='Full data and additional measures';
      wrap.append(table);
    }
    return wrap;
  }

  function installChart(h,meta,explanation){
    const cap=h.nextElementSibling;
    const blocks=[];
    for(let el=cap.nextElementSibling;el && el.tagName!=='H3';el=el.nextElementSibling)blocks.push(el);
    const item=chartSnapshot(h,meta);
    library.set(h.id,()=>item);
    const figure=node('div','','ob-figure');
    const chart=node('div','','ob-chart');
    h.before(chart);
    const tools=node('div','','ob-chart-tools');
    tools.setAttribute('role','group');
    tools.setAttribute('aria-labelledby',h.id);
    const note=node('div','','ob-note');
    note.append(node('p',explanation),link('why-'+meta.lesson,guide[meta.lesson][0]));
    const exp=exportTools(()=>item);
    const table=chartTable(item,blocks);
    const original=blocks.filter(el=>el.matches('.hs-src,.hs-srcrow'));
    const footer=node('div','','ob-chart-foot');
    const pills=node('div','','ob-quality');
    pills.setAttribute('role','group');
    pills.setAttribute('aria-label','Data quality · '+h.textContent);
    for(const key of meta.tags){
      const pill=badge(key);
      const label=$('summary',pill);label.replaceChildren(node('span',label.textContent));
      pill.dataset.kind=['incomplete','limited','prelim','provisional','missing'].includes(key)?'caution':
        ['model','different','historical','derived'].includes(key)?'method':'type';
      pills.append(pill);
    }
    footer.append(pills,node('p',meta.warning,'ob-warning'),chartSources(meta,original));
    const extras=[];
    for(const el of blocks){
      if(original.includes(el)||el.matches('.hs-table')){
        if(el.parentElement!==table)el.remove();
      }
      else if(el.matches('.hs-note'))extras.push(el);
      else figure.append(el);
    }
    chart.append(h,cap,figure,table,tools,note,exp,footer,...extras);
    const actions=[['explain','Explain',note],['table','Table',table],['export','Export & cite',exp]];
    function select(index){
      figure.hidden=index===1;
      actions.forEach(([, ,pane],i)=>{
        pane.hidden=i!==index;
        if(pane===exp)exp.open=i===index;
        tools.children[i].setAttribute('aria-expanded',String(i===index));
      });
    }
    actions.forEach(([key,title,pane],i)=>{
      pane.id=h.id+'-'+key;
      const b=button('',()=>select(pane.hidden?i:-1));
      b.innerHTML=icon(key)+'<span>'+title+'</span>';
      b.setAttribute('aria-controls',pane.id);
      tools.append(b);
    });
    const send=button('',()=>share(h.id,true,send));
    send.innerHTML=icon('share')+'<span>Share</span>';
    send.setAttribute('aria-label','Share this chart · '+h.textContent);
    tools.append(send);
    select(-1);
    chartViews.set(h.id,{note,explanation,tools,table});
  }

  // Keep the detailed source tables available alongside the per-figure tables.
  // Without JavaScript all original tables and source links stay in the page.
  for(const section of sections){
    const heads=all('.hs-card h3',section);
    for(const h of heads){
      const note=notes.find(([pattern])=>pattern.test(h.textContent));
      if(note && metadata[h.id])installChart(h,metadata[h.id],note[1]);
    }
    const first=chartViews.get(heads[0]?.id);
    if(!first)continue;
    for(const shared of all('.hs-table',section).filter(el=>!el.closest('.ob-chart'))){
      const parent=shared.closest('.hs-card');
      $('summary',shared).textContent='Combined comparison table';
      first.table.append(shared);
      if(parent && !$('.ob-chart',parent))parent.remove();
    }
    // Only remove links already accounted for in these figures. References
    // supporting other prose, studies and years must stay with those notes.
    const used=new Set(all('.ob-source a',section).map(a=>a.href));
    for(const a of all(':scope > a.hs-src',section))if(used.has(a.href))a.remove();
    for(const row of all(':scope > .hs-srcrow',section)){
      const refs=all('.hs-src',row);
      const keep=refs.filter(a=>a.href?!used.has(a.href):!all('.ob-source',section).some(s=>s.textContent.includes(a.textContent.replace(/^Source: /,'').replace(/, \d{4}$/,''))));
      if(!keep.length)row.remove();
      else if(keep.length!==refs.length){
        row.replaceChildren();
        keep.forEach((a,i)=>{if(i)row.append(' · ');row.append(a);});
      }
    }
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
    if(fil)q.set('lang','fil');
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
    if(b.closest('.ob-chart-tools'))b.closest('.ob-chart-tools').after(status);
    else b.after(status);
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
    doctors:['doktor sa bato','espesyalista sa bato','kidney doctors','nephrologist','nephrologists','kidney specialists'],
    children:['children s kidney doctors','pediatric nephrologists'],
    older:['older adults','seniors'],hd:['HD','hemodialysis','dialysis entries'],
    gu:['genitourinary mortality'],centers:['sentro ng dialysis','dialysis centers','HD centers'],
    diabetes:['diabetes mortality'],hypertension:['hypertension deaths']
  };
  for (const m of data.measures) {
    const level=m.level==='province'?'province':'region';
    entry('Statistics',m.title,targetFor(m,level),synonyms[m.id],`${format(m,data[level][national][m.id])} · Philippines · ${m.source} ${m.year}`);
  }
  const facts=[
    ['Chronic kidney disease','compare-1',['CKD','chronic kidney disease prevalence','sakit sa bato'],presets[0][1]+'% · adults 20+, age-adjusted · GBD 2023'],
    ['High blood pressure','risk-1',['hypertension','blood pressure','altapresyon','mataas na presyon ng dugo'],presets[1][1]+'% · ages 30–79 · WHO '+f.bpYear],
    ['High blood sugar','diabetes-1',['elevated fasting glucose','fasting blood sugar','mataas na asukal sa dugo'],f.high.high+'% · ages 20+, survey reading · FNRI '+f.high.year],
    ['Diabetes','diabetes-3',['diabetes prevalence'],f.dm.prev18+'% · ages 18+, modeled · NCD-RisC '+f.dm.year],
    ['Dialysis cost','economics-2',['dialysis expenses','patient payments','PhilHealth benefits','dialysis payment','dialysis fees','gastos sa dialysis'],`₱${number(f.cost)} average patient payment per session after the increase · PIDS preliminary analysis, Dec 2026`],
    ['PhilHealth','philhealth-2',['HD','hemodialysis','dialysis claims'],number(f.sessions)+' paid HD claims · PhilHealth 2025'],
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
    if(!chart)aliases.push(filipinoTopics[id][0]);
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
  // Questions use a closed vocabulary. Never discard an unrecognized qualifier
  // (for example, a city, a year, or an age group) to obtain a broader answer.
  const intents=[
    ['centers','dialysis centers|dialysis centres|hemodialysis centers|hd centers|sentro ng dialysis'],
    ['density','dialysis centers per million|hd centers per million'],
    ['pop','population|census population|populasyon'],
    ['adult','adult nephrologists|adult kidney doctors'],
    ['pediatric','pediatric nephrologists|pediatric kidney doctors'],
    ['doctors','nephrologists per million|kidney doctors per million|kidney specialists per million'],
    ['staff','nephrologists|kidney doctors|kidney specialists|doktor sa bato'],
    ['entries','new hd entries|new hemodialysis registry entries|new dialysis registry entries'],
    ['hd','new hd entries per million|new hemodialysis entries per million'],
    ['diabetes','diabetes deaths per 100000'],
    ['gu','genitourinary deaths per 100000'],
    ['heart','cardiovascular deaths per 100000'],
    ['infection','infection deaths per 100000'],
    ['hypertension','hypertensive disease deaths per 100000'],
    ['compare-1','ckd prevalence|prevalence of ckd|chronic kidney disease|ckd|common is ckd|common is chronic kidney disease'],
    ['risk-1','hypertension prevalence|common is high blood pressure|common is hypertension'],
    ['diabetes-3','diabetes prevalence|common is diabetes'],
    ['economics-2','dialysis cost|dialysis costs|does dialysis cost|gastos sa dialysis|ang gastos sa dialysis'],
    ['philhealth-2','hemodialysis claims did philhealth pay|hd claims did philhealth pay|hemodialysis claims did philhealth pay for|hemodialysis sessions did philhealth pay for|hd sessions did philhealth pay for'],
    ['patients','people were on dialysis|people on dialysis|dialysis patients']
  ];
  const ask=$('#ob-ask',panel);
  const samples=$('#ob-examples',panel);
  ask.onclick=()=>{
    samples.hidden=!samples.hidden;
    ask.setAttribute('aria-expanded',String(!samples.hidden));
    if(!samples.hidden)search.focus();
  };
  function answerQuestion(q){
    const box=node('div','','ob-answer');
    box.setAttribute('role','status');
    results.append(box);
    const unavailable=()=>box.append(node('p',choose(
      'No matching figure for that question, place or year. Try a listed example or search by topic.',
      'Walang katugmang datos para sa tanong, lugar o taon. Subukan ang mga halimbawa.')));
    if(/\b(my|me|i|ako|ko|akin|symptoms|diagnosis|gamot|dose|treatment|should|risk of)\b/.test(q)){
      box.append(node('p',choose('I can show population statistics only. For personal medical questions, ask your clinician.',
        'Datos ng populasyon lamang ang narito. Magtanong sa doktor para sa sariling kalusugan.')));
      return;
    }
    if(/^(where|who|when|why|can|should|do|is|are|saan|bakit|paano) /.test(q))return unavailable();
    const question=q.replace(/^(how many|how much|how|what is|what s|what was|what are|ilan ang|ilang|magkano|ano ang) /,'')
      .replace(/^the /,'').replace(/^(listed|mga) /,'');
    const year=question.match(/(?:^| )(?:in |noong |for )?((?:19|20)\d\d)$/);
    const body=year?question.slice(0,year.index):question;
    const terms=intents.flatMap(([id,names])=>names.split('|').map(term=>({id,term})))
      .sort((a,b)=>b.term.length-a.term.length);
    const intent=terms.find(x=>body===x.term||body.startsWith(x.term+' '));
    if(!intent)return unavailable();
    const place=body.slice(intent.term.length).trim().replace(/^(?:are |were )?(?:there|listed|registered|reported)\b */,'')
      .replace(/^(are |were )?(in|of|sa|for|ang) /,'').replace(/^the /,'');
    const country=['','philippines','pilipinas','ph','nationwide'].includes(place);
    const id=intent.id;
    if(/^(how many|ilang|ilan) /.test(q)&&['compare-1','risk-1','diabetes-3','economics-2'].includes(id))return unavailable();
    let title,value,anchor,caution;
    if(id.includes('-')||id==='patients'){
      if(!country)return unavailable();
      if(id==='patients'){
        const y=year?.[1]||'2024';
        if(!['2023','2024'].includes(y))return unavailable();
        title='Philippines · People reported on dialysis';
        value=number(f.pr['pts'+y])+' · Philippine Renal Disease Registry '+y+' · preliminary';
        anchor=chartId('dialysis-1');
      }else{
        const fact=facts.find(row=>row[1]===id);
        if(!fact||year&&fact[3].match(/\b(?:19|20)\d{2}\b/g)?.at(-1)!==year[1])return unavailable();
        title='Philippines · '+fact[0];
        value=fact[3];
        anchor=chartId(id);
      }
    }else{
      const m=data.measures.find(x=>x.id===(id==='staff'?'adult':id));
      if(!m||year&&String(m.year).slice(0,4)!==year[1])return unavailable();
      const level=m.level==='both'?'region':m.level;
      const matches=catalog.filter(x=>x.state&&(x.name===place||x.aliases.includes(place))&&
        (m.level==='both'||x.state.level===m.level));
      if(!country&&(matches.length!==1||['nir','negros island region'].includes(place)))return unavailable();
      const area=country?{level,name:national}:matches[0].state;
      const row=data[area.level][area.name];
      if(row[m.id]==null||id==='staff'&&row.pediatric==null)return unavailable();
      title=area.name+' · '+(id==='staff'?'Listed nephrologists':m.title);
      value=(id==='staff'?number(row.adult)+' adult specialists · '+number(row.pediatric)+' pediatric specialists':
        format(m,row[m.id]))+' · '+m.source+' '+m.year;
      anchor=targetFor(m,area.level);
      if(!country&&area.level==='region')caution='Regional figures use historical boundaries.';
    }
    const chart=document.getElementById(anchor)?.closest('.ob-chart');
    if(!chart)return unavailable();
    box.lang='en';
    box.append(node('strong',title),node('p',value));
    const warning=id==='pop'?'Population at the time of the census.':$('.ob-warning',chart)?.textContent;
    box.append(node('small',[caution,warning].filter(Boolean).join(' ')));
    const source=$('.ob-source',chart).cloneNode(true);
    source.removeAttribute('id');
    source.open=false;

    box.append(link(anchor,'View chart'),source);
  }

  search.oninput=()=>{
    const q=normalize(search.value);
    results.replaceChildren();
    status.textContent='';
    $('.ob-suggest').hidden=!!q;
    if(q){samples.hidden=true;ask.setAttribute('aria-expanded','false');}
    if(!q)return;
    if(/^(how|what|where|when|why|can|should|do|does|is|are|ilan|ilang|magkano|ano|saan|bakit|paano|gaano) /.test(q)||search.value.trim().endsWith('?')){
      results.scrollTop=0;
      status.textContent=choose('Ask the Observatory','Tanungin ang Obserbatoryo');
      answerQuestion(q);
      return;
    }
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
      const names={Locations:'Mga lugar',Statistics:'Mga estadistika',Charts:'Mga tsart',Topics:'Mga paksa','Related resources':'Iba pang sanggunian'};
      translate(title,group,names[group]||group);
      results.append(title);
      for(const item of items) {
        const translated=fil && item.group==='Topics' && filipinoTopics[item.target];
        const a=link(item.target,translated?translated[0]:item.title);
        if(translated)a.lang='fil';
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
        a.append(node('small',translated?translated[1]:item.preview+(item.state?' · Open report →':'')));
        results.append(a);
      }
    }
    const count=all('a',results).length;
    status.textContent=count?`Showing ${count} result${count===1?'':'s'}. Use ↓ or Tab to explore.`:'No matches. Try a province, CKD, kidney doctors or dialysis cost.';
    status.lang=fil?'fil':'en';
    if(fil)status.textContent=count?`May ${count} resulta. Gamitin ang ↓ o Tab para pumili.`:'Walang nakita. Subukan ang pangalan ng lalawigan, sakit sa bato o gastos sa dialysis.';
    results.scrollTop=0;
  };
  function clearSearch() {search.value='';search.oninput();}
  $('#ob-clear').onclick=()=>{clearSearch();search.focus();};
  for(const b of all('.ob-suggest button:not(#ob-ask)')) b.onclick=()=>{search.value=b.textContent;search.oninput();search.focus();};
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
        if(fil)u.searchParams.set('lang','fil');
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
  // The bilingual layer covers questions, summaries and explanations.
  // Keep primary source titles, table headings and exported citations intact.
  const access=node('div','','ob-access');
  access.innerHTML=`
    <div class="ob-line">
      <div class="ob-languages" role="group" aria-label="Summary language">
        <button lang="en">English</button><button lang="fil">Filipino</button>
      </div>
      <button class="ob-start" aria-expanded="false" aria-controls="ob-tour"></button>
      <button class="ob-audio" aria-controls="ob-listen" aria-expanded="false"><span>Listen in English</span></button>
    </div>
    <div class="ob-scope" role="status"></div>
    <div id="ob-tour" hidden>
      <div aria-live="polite" aria-atomic="true"><b></b><p></p></div>
      <div class="ob-actions"><a></a><button></button><button></button><button></button></div>
    </div>
    <div id="ob-recordings" hidden lang="fil">
      <label>Boses<select><option>Blessica</option><option>Angelo</option></select></label>
      <label>Paksa<select></select></label>
      <audio controls preload="none" aria-label="Pakinggan ang buod"></audio>
      <p role="status"></p><p class="ob-transcript"></p>
    </div>
    <div id="ob-listen" hidden lang="en">
      <div class="hero"><p class="hero-meta">Listen to the English summaries with Lessac or Ryan. The selected voice downloads once. Follow along below.</p></div>
      <div role="status"></div>
    </div>`;
  panel.append(access);
  $('.ob-line',access).append($('#ob-copy'),$('#ob-reset'));
  $('.ob-find',panel).insertAdjacentHTML('afterbegin',icon('search'));
  $('.ob-audio',access).insertAdjacentHTML('afterbegin',icon('audio'));
  const nav=document.createElement('div')
  nav.className='ob-navgrid'
  $('#ob-results').after(nav)
  const specs=[
   ['local','pin','My report card','Compare locations','Ulat sa kalusugan','Ihambing ang mga lugar'],
   ['explore','map','Trends and maps','Explore changes over time','Mga mapa at datos','Tingnan ang mga pagbabago'],
   ['research','report','Build a report','Download charts and citations','Bumuo ng ulat','Mga file at sanggunian'],
   ['questions','chat','Common questions','','Mga karaniwang tanong'],
   ['learn','diff','Why do the numbers differ?','','Bakit magkaiba ang mga bilang?'],
   ['key','book','Understanding the data','','Pag-unawa sa datos'],
   ['visual','pie','Picture a percentage','','Larawan ng porsiyento']]
  function refreshTools(){
   const fil=document.body.classList.contains('ob-fil')
   specs.forEach(([id,ic,t,sub,ft,fs],i)=>{
   const b=nav.children[i]
   b.innerHTML=icon(ic)+'<span>'+(fil?ft:t)+(sub?'<small>'+(fil?fs:sub)+'</small>':'')+'</span>'+icon(sub?'arrow':'right')
   b.lang=fil?'fil':'en'
   })
  }
  specs.forEach(([id,ic,t,sub],i)=>{
   const target=$('#ob-'+id)
   target.classList.add('ob-feature')
   const b=document.createElement('button')
   b.className=sub?'primary':'secondary'
   b.setAttribute('aria-controls',target.id);b.setAttribute('aria-expanded','false')
   b.onclick=()=>{
     const open=!target.open
     all('.ob-feature',panel).forEach(x=>x.open=false)
     target.open=open
     if(open){$('summary',target).focus({preventScroll:true});target.scrollIntoView({block:'start'})}
   }
   target.addEventListener('toggle',()=>b.setAttribute('aria-expanded',String(target.open)))
   nav.append(b)
  })

  const languages=all('.ob-languages button',access);
  const tour=$('#ob-tour'), startTour=$('.ob-start',access);
  const audioBox=$('#ob-listen'), listen=$('.ob-audio',access);
  const [previous,next,finish]=all('button',tour);
  let fil=false, step=0;
  const steps=[
    ['.ob-questions','Choose a question','Start in Simple view for short summaries. Pick a question, then open its charts for more detail.','Pumili ng tanong','Piliin ang Maikling buod para sa maikling buod. Pumili ng tanong at buksan ang mga tsart para sa detalye.'],
    ['#ob-local','Compare your area','Choose a region or province and a comparison. Read the limitations below the figures.','Ihambing ang inyong lugar','Pumili ng rehiyon o lalawigan at lugar na paghahambingan. Basahin ang mga limitasyon sa ibaba ng mga bilang.'],
    ['#ob-explore','Explore trends and maps','Select a measure and available years. Switch between counts and rates when population data are available.','Tingnan ang mga pagbabago at mapa','Pumili ng sukatan at taon. Kung may datos sa populasyon, ihambing ang kabuuang bilang at ang bilang batay sa dami ng residente.'],
    ['#ob-learn','Understand the numbers','See why a patient, a registry entry and a dialysis session are counted differently.','Unawain ang mga bilang','Alamin kung bakit magkaiba ang bilang ng mga pasyente, mga tala sa rehistro at mga sesyon ng dialysis.'],
    ['#ob-research','Build a report','Add charts and location comparisons before printing. Use Export and cite for downloads and references.','Bumuo ng ulat','Magdagdag ng mga tsart at paghahambing bago mag-print. Piliin ang Export and cite para sa mga file at sanggunian.']
  ];
  const choose=(en,tl)=>fil?tl:en;
  function translate(el,en,tl){
    el.textContent=choose(en,tl);
    el.lang=fil?'fil':'en';
  }
  const questions=$('.ob-questions',panel);
  entry('Related resources','Listen · Pakinggan','ob-listen',['read aloud','voice','audio','Filipino','English']);
  entry('Related resources','Take a tour','ob-tour',['introduction','gabay']);

  function tourStep(index){
    step=index;
    const [selector,en,help,tl,tip]=steps[step];
    const target=$(selector,panel);
    tour.lang=fil?'fil':'en';
    $('b',tour).textContent=(step+1)+' / '+steps.length+' · '+choose(en,tl);
    $('p',tour).textContent=choose(help,tip);
    $('a',tour).href='#'+target.id;
    $('a',tour).textContent=choose('Open this tool','Buksan');
    previous.textContent=choose('Back','Bumalik');
    previous.disabled=!step;
    next.textContent=step===steps.length-1?choose('Finish','Tapusin'):choose('Next','Susunod');
    finish.textContent=choose('Close','Isara');
  }
  function setTour(open){
    tour.hidden=!open;
    startTour.setAttribute('aria-expanded',String(open));
    tourStep(0);
    if(open){$('a',tour).focus({preventScroll:true});access.scrollIntoView({block:'start'});}
    else startTour.focus();
  }
  startTour.onclick=()=>setTour(tour.hidden);
  previous.onclick=()=>{tourStep(step-1);if(!step)next.focus();};
  next.onclick=()=>step===steps.length-1?setTour(false):tourStep(step+1);
  finish.onclick=()=>setTour(false);
  tour.onkeydown=e=>{if(e.key==='Escape')setTour(false);};
  for(const [selector] of steps){
    const tool=$(selector,panel);
    const back=button('Return to tour',()=>{$('a',tour).focus();});
    back.className='ob-return';
    $('summary',tool).after(back);
  }

  const headings=[
    [local,'Ulat sa kalusugan ng bato · Ihambing ang mga lugar'],
    [$('#ob-explore'),'Mga pagbabago at mapa'],
    [research,'Bumuo ng ulat · Mga file at sanggunian'],
    [$('#ob-learn'),'Bakit magkaiba ang mga bilang?'],
    [$('#ob-key'),'Pag-unawa sa datos'],
    [$('#ob-visual'),'Larawan ng porsiyento']
  ].map(([tool,tl])=>[$('summary',tool),$('summary',tool).textContent,tl]);
  const compact=matchMedia('(max-width:540px)');
  compact.addEventListener('change',()=>{if(!fil)search.placeholder=compact.matches?'Search stats or places':'Search statistics, topics or locations';});
  function language(on){
    if(on!==fil)setAudio(false);
    fil=on;
    translate($('span',listen),'Listen in English','Pakinggan sa Filipino');
    listen.setAttribute('aria-controls',fil?'ob-recordings':'ob-listen');
    document.body.classList.toggle('ob-fil',fil);
    languages.forEach((b,i)=>b.setAttribute('aria-pressed',String(i===Number(on))));
    translate($('.ob-scope',access),'','Paunang salin ng mga buod at paliwanag. Hindi pa nasusuri ng doktor ang salin. Nasa Ingles ang mga talahanayan, sanggunian at iba pang kagamitan.');
    translate(startTour,'Take a tour','Maikling gabay');
    translate(modes[0],'Simple view','Maikling buod');
    translate(modes[1],'Detailed view','Buong detalye');
    translate($('.ob-line strong',panel),'Explore the numbers','Tuklasin ang mga bilang');
    translate($('summary',questions),'What would you like to know?','Ano ang nais mong malaman?');
    for(const args of headings)translate(...args);
    translate($('#ob-copy'),'Copy link','Kopyahin ang link');
    translate($('#ob-reset'),'Reset','Ibalik sa simula');
    refreshTools();
    for(const [el,key] of [[startTour,'tour'],[$('#ob-copy'),'link'],[$('#ob-reset'),'reset']])
      el.insertAdjacentHTML('afterbegin',icon(key));
    const suggestions=$('.ob-suggest',panel);
    suggestions.firstChild.textContent=choose('Try ','Subukan ');
    suggestions.lang=fil?'fil':'en';
    translate(ask,'Ask the Observatory','Tanungin ang Obserbatoryo');
    samples.lang=suggestions.lang;
    samples.replaceChildren(node('p',choose(
      'Type a question in the search box or choose an example. Answers use published data only. Leave out personal details.',
      'Isulat ang tanong sa itaas o pumili ng halimbawa. Nasa Ingles ang datos. Huwag maglagay ng personal na impormasyon.')));
    for(const example of fil?['Ilang sentro ng dialysis sa Cebu?','Ilang doktor sa bato sa NCR?','Magkano ang gastos sa dialysis?']:
      ['How many dialysis centers are in Cebu?','How common is CKD in the Philippines?','How many people were on dialysis in 2024?']){
      samples.append(button(example,()=>{search.value=example;search.oninput();search.focus();}));
    }
    const [,doctors,cost]=all('button',suggestions);
    translate(doctors,'Kidney doctors','Doktor sa bato');
    translate(cost,'Dialysis cost','Gastos sa dialysis');
    for(const b of all('.ob-return',panel))translate(b,'Return to tour','Bumalik sa gabay');
    search.placeholder=choose(compact.matches?'Search stats or places':'Search statistics, topics or locations','Datos o lugar');
    search.setAttribute('aria-label',choose('Find a statistic','Maghanap ng datos o lugar'));
    search.lang=fil?'fil':'en';
    translate($('#ob-clear'),'Clear','Burahin');
    for(const section of sections){
      const id=section.id, [question,figure,,context]=headlines[id], [q,a]=filipinoTopics[id];
      translate($('a[href="#'+id+'"]',questions),question,q);
      const brief=$('.ob-brief',section);
      translate($('.ob-headline',brief),figure,figure.replace(' in ',' sa '));
      // The recorded Filipino summary is a full sentence, so it needs no label.
      $('.ob-headlabel',brief).hidden=on;
      translate($('p',brief),context,a);
      translate($('a',brief),'All topics ↑','Lahat ng paksa ↑');
      expand(section,section.classList.contains('ob-open'));
    }
    for(const [id,{note,explanation,tools}] of chartViews){
      const tl=filipinoNotes[id.replace('-chart-','-')];
      if(tl)translate($('p',note),explanation,tl);
      const [explain,table,exportBtn,send]=all('button span',tools);
      translate(explain,'Explain','Paliwanag');
      translate(table,'Table','Talahanayan');
      translate(exportBtn,'Export & cite','I-export');
      translate(send,'Share','Ibahagi');
      send.parentElement.setAttribute('aria-label',choose('Share this chart','Ibahagi ang tsart')+' · '+document.getElementById(id).textContent);
    }
    tourStep(step);
    const reportLink=$('#ob-explore .ob-actions a[href*="#ob-local"]');
    if(reportLink){
      const url=new URL(reportLink.href);
      if(fil)url.searchParams.set('lang','fil');else url.searchParams.delete('lang');
      reportLink.href=url.href;
    }
    if(search.value)search.oninput();
  }
  languages.forEach((b,i)=>b.onclick=()=>{
    if(fil===!!i)return;
    language(!!i);
    const u=new URL(location.href);
    if(fil)u.searchParams.set('lang','fil');else u.searchParams.delete('lang');
    history.pushState(null,'',u);
  });

  // Reuse the published Academy player and its fingerprinted Piper worker.
  // Only the English reading transcript uses the player's section markup.
  const recordings=$('#ob-recordings');
  const [voice,subject]=all('select',recordings);
  const track=$('audio',recordings);
  const notice=$('[role=status]',recordings);
  for(const [key,[title]] of Object.entries(filipinoTopics))subject.add(new Option(title,key));
  function selectRecording(){
    const text=filipinoTopics[subject.value].join(' ');
    // Match record_summaries.py so updated numbers can never play stale audio.
    let hash=2166136261;
    for(const c of text)hash=Math.imul(hash^c.charCodeAt(0),16777619)>>>0;
    track.pause();
    track.src='/audio/observatory/taglish-'+subject.value+'-'+hash.toString(16)+'-'+voice.value+'.mp3';
    notice.textContent='';
    $('.ob-transcript',recordings).textContent=text;
  }
  voice.onchange=subject.onchange=selectRecording;
  track.onerror=()=>{notice.textContent='Hindi maipatugtog ang audio. Mababasa sa ibaba ang buod.';};
  function setAudio(open){
    recordings.hidden=!open||!fil;
    if(!open)track.pause();
    if(open&&fil){
      if(!track.src)selectRecording();
      listen.setAttribute('aria-expanded','true');
      recordings.scrollIntoView({block:'nearest'});
      return;
    }
    audioBox.hidden=!open;
    listen.setAttribute('aria-expanded',String(open));
    if(open)access.scrollIntoView({block:'start'});
    if(!open){
      $('.rcm-tts-bar:not([hidden]) .rcm-tts-x')?.click();
      return;
    }
    if(audioBox.querySelector('section'))return;
    const state=$('[role=status]',audioBox);
    state.textContent='Loading the English player…';
    for(const [key,[title,answer]] of Object.entries(topics)){
      const part=node('section','','section');
      part.id='listen-'+key;
      part.append(node('h2',title),node('p',answer));
      audioBox.append(part);
    }
    const script=document.createElement('script');
    script.src='/assets/academy-listen.78aed93a14.js';
    script.onload=()=>{
      const launch=$('.rcm-tts-launch',audioBox);
      if(!launch){state.textContent='The player is unavailable. Read the summaries below.';return;}
      state.textContent='';
      const label=$('span',launch);
      const name=label.textContent.startsWith('Resume')?'Resume English summaries':'Play English summaries';
      label.textContent=name;
      launch.setAttribute('aria-label',name);
      $('.rcm-tts-again',audioBox)?.setAttribute('aria-label','Restart English summaries');
    };
    script.onerror=()=>{
      state.textContent='The player could not load. Close and reopen to retry. Your listening position is saved.';
      all('section',audioBox).forEach(el=>el.remove());
      script.remove();
    };
    document.head.append(script);
  }
  listen.onclick=()=>setAudio(fil?recordings.hidden:audioBox.hidden);

  function showTarget(id,scroll) {
    if(id==='ob-listen'||id==='ob-recordings'){
      setAudio(true);
      id=fil?'ob-recordings':'ob-listen';
    }
    if(id==='ob-tour' && tour.hidden)setTour(true);
    const target=document.getElementById(id);
    if(!target)return;
    for(let el=target;el;el=el.parentElement) if(el.tagName==='DETAILS')el.open=true;
    reveal('#'+id);
    if(scroll)requestAnimationFrame(()=>target.scrollIntoView({block:'start'}));
  }
  function restore() {
    const q=new URLSearchParams(location.search);
    language(q.get('lang')==='fil');
    let saved=null;
    try { saved=localStorage.getItem(VIEW_KEY); } catch {}
    const simple=q.has('view')?q.get('view')!=='detailed':saved!=='detailed';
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
    setAudio(false);
    samples.hidden=true;
    ask.setAttribute('aria-expanded','false');
    tour.hidden=true;
    startTour.setAttribute('aria-expanded','false');
    history.pushState(null,'',location.pathname+'#'+panel.id);
    restore();
    search.focus({preventScroll:true});
  };
  restore();
})();
