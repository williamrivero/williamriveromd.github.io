"""Run python3 tools/nutrition/filipino/build.py from the repo root. Add new foods to the sitemap when publishing."""
import csv,json,html,re
from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path as P
root=P(__file__).resolve().parent
site='https://renalcarematters.com'
catalog='/tl/pagkain-sa-bato'
plan='/tl/pagkain-para-sa-ckd'
recipe='/tl/ckd-friendly-recipes'
# PhilFCT reports (Dec 19 2026). Per 100 g edible portion, kcal, protein g, K, P, Na mg.
# None is unreported, never a measured zero. Keep different food forms separate.
ph={3329:[23,0.5,74,11,8],3297:[23,1,438,36,15],4054:[137,19.8,None,194,67],
    3442:[11,0.4,None,14,7],4085:[100,20.4,None,212,88],4188:[158,31.6,None,373,1478],
    4187:[199,41.1,None,474,6751],3522:[28,1.5,None,25,78]}
# id, form, example grams (USDA cups or ounces, weighed examples for Philippine foods)
veg='Nilaga, pinatulo, walang dagdag na asin'
records={
 'sayote':[(3329,'Bunga ng sayote',50),(170402,'Hilaw na bunga',66),(170403,veg,80)],
 'ampalaya':[(3297,'Bunga ng ampalaya',50),(168393,'Hilaw na bunga',46.5),(168394,veg,62)],
 'bangus':[(4054,'Sariwang bangus',85),(173675,'Hilaw na bangus',85),(171995,'Luto sa tuyong init',85)],
 'pechay':[(3442,'Tangkay lamang, nilaga',50),(170390,'Pak choi, hilaw',35),(170391,veg,85)],
 'galunggong':[(4085,'Sariwang galunggong',50),(4188,'Tinapa',20),(4187,'Daing',20)],
 'kangkong':[(3522,'Dahon lamang, nilaga',50),(169301,'Water spinach, hilaw',28),(169302,veg,49)]}
aliases=['Chayote · vegetable pear','Bitter melon · bitter gourd','Milkfish · Chanos chanos','Bok choy · pak choi · petsay','Round scad · GG · tinapa · daing','Water spinach · swamp cabbage']
copy={
'sayote':('Puwede ba ang sayote sa may CKD?',
'Puwedeng isama ang sayote sa ulam kung pasok ang dami sa plano mo. Sa tinola, magkaiba ang binibilang na gulay at ang sabaw na iinumin kung may limitasyon ka sa likido.',
'Bakit magkaiba ang timbang ng kalahating tasa?',
'Sa USDA, ang kalahating tasa ng sayoteng hiniwa nang tig-iisang pulgada ay mga 66 g kapag hilaw at 80 g kapag nilaga at pinatulo. Kung luto na ang nasa plato, gamitin ang tala para sa luto. Iba ang mga bilang para sa talbos.',
'Balatan at alisin ang matigas na bahagi sa gitna. Hiwain nang pantay at pakuluan sa tubig hanggang lumambot. Patuluin bago sukatin. Para sa ginisa, idagdag ang bawang at sibuyas at bilangin nang hiwalay ang mantika at timpla.',
recipe+'#tinola','Tinola na may sayote at luya'),
'ampalaya':('Puwede ba ang ampalaya sa CKD o dialysis?',
'Depende sa dami at sa iyong potassium sa dugo. Kung pinababawasan ka ng potassium, ipakita sa dietitian ang dami ng ampalaya sa isang kainan. Para sa bunga ang mga bilang dito. Iba ang sustansiya ng dahon.',
'Gaano karami ang kalahating tasa?',
'Sa USDA, ang kalahating tasa ng mga pirasong kalahating pulgada ay 46.5 g kapag hilaw at 62 g kapag nilaga at pinatulo. Kung pinagsaluhan ninyo ang isang lutong may itlog, paghatian din sa bilang ang itlog at timpla.',
'Hatiin nang pahaba at alisin ang buto at gitna. Hiwain at pakuluan sa tubig na walang asin, saka patuluin. Kung igigisa sa itlog, lutuin nang husto ang itlog. Ang pagbabad para sa pait ay hindi sukatan ng dami ng potassium na nawala.',
recipe+'#ginisa','Ginisang ampalaya na may itlog'),
'bangus':('Puwede ba ang bangus sa may sakit sa bato?',
'Maaaring pagkunan ng protina ang sariwang bangus. Kung may takda sa protina o phosphorus, timbangin ang bahaging kakainin pagkatapos alisin ang mga tinik. Kung sodium ang binabantayan, alamin kung ibinabad sa asin ang isda.',
'Paano susukatin ang isang hiwa?',
'Malaki ang pagkakaiba ng bawat hiwa. Ang 85 g ay mga 3 oz ng nakakain na laman. Kapag inihaw na ang tinimbang, piliin ang luto sa tuyong init. Hindi sakop ng tala ang bangus belly lang, daing, tinapa o bangus na may palaman.',
'Piliin ang sariwang bangus na walang maalat na marinade. Lagyan ng luya, paminta at kalamansi. Ihawin o i-bake hanggang 63 °C ang loob sa pinakamakapal na bahagi. Alisin ang mga tinik. Kung sinigang ang luto, isama sa tala ang timpla at sabaw.',
recipe+'#sinigang','Sinigang na bangus sa kalamansi'),
'pechay':('Paano isasama ang pechay sa pagkain ng may CKD?',
'Kung pechay ang ihahalo sa ulam, alamin kung tangkay lang ang kakainin o kasama ang dahon. Piliin ang rekord na pinakamalapit sa sangkap mo. Pak choi ang gamit dito, hindi ang pechay Baguio o napa cabbage.',
'Bakit mas mabigat ang lutong pechay sa tasa?',
'Lumiliit ang dahon kapag naluto kaya mas maraming pechay ang kasya sa parehong tasa. Sa USDA, kalahating tasa ng hiniwang pak choi ay mga 35 g kapag hilaw at 85 g kapag nilaga at pinatulo. Ang tala ng PhilFCT dito ay para sa nilagang tangkay lang.',
'Paghiwa-hiwalayin at hugasan nang mabuti. Unahing pakuluan ang tangkay at saka idagdag ang dahon. Patuluin at sukatin. Kung may kasamang tokwa, isama ito sa bilang ng protina. Alamin ang sodium ng oyster sauce bago magtimpla.',
plan+'#pechay','Pechay at kangkong sa lingguhang menu'),
'galunggong':('Sariwa, tinapa o daing na galunggong para sa CKD?',
'Kung nagbabawas ng sodium, mas madaling kontrolin ang alat sa sariwang galunggong. Ihambing ang parehong timbang ng laman. Malaki ang agwat ng sodium sa mga tala ng sariwa, pinausukan at pinatuyong isda.',
'Bakit mahalaga ang paraan ng pagproseso?',
'Sa 20 g ng nakakain na bahagi, mga 18 mg ang sodium sa sariwa, 296 mg sa tinapa at 1,350 mg sa daing ayon sa tatlong tala ng PhilFCT. Nag-iiba ang alat sa bawat produkto. Kung may etiketa, unahin ang nakasulat para sa aktuwal na produkto.',
'Linisin ang sariwang isda at ihawin nang walang dagdag na asin hanggang 63 °C ang loob. Alisin ang tinik. Gumamit ng suka, sibuyas at paminta bilang sawsawan. Kung luto na ang timbang, tandaan na para sa sariwang isda ang unang tala at walang sukat dito para sa inihaw.',
plan+'#galunggong','Mga ulam na galunggong at sawsawan'),
'kangkong':('Puwede ba ang kangkong sa may CKD?',
'Maaaring magkasya ang kangkong sa plano mo depende sa potassium sa dugo at dami ng kakainin. Linawin kung dahon lang o pati tangkay ang isasama sa pagsukat. Sa adobong kangkong, mahalaga ring bilangin ang sodium mula sa toyo.',
'Paano susukatin ang dahon at tangkay?',
'Para sa nilagang dahon lang ang tala ng PhilFCT. Ang kalahating tasa ng tinadtad na kangkong sa USDA ay mga 28 g kapag hilaw at 49 g kapag nilaga at pinatulo. Huwag gamitin ang sukat ng isang buong tali para sa isang kainan.',
'Piliin ang sariwang dahon at murang tangkay. Hugasan sa malinis na tubig, hiwain at lutuin nang husto. Kung pinakuluan, patuluin bago timbangin. Puwedeng timplahan ng suka at bawang. Sukatin ang toyo kung gagamit nito.',
plan+'#pechay','Paano magpalit ng gulay sa menu')}
cols=['energy_kcal','protein_g','potassium_mg','phosphorus_mg','sodium_mg']
us={int(x['fdc_id']):x for x in csv.DictReader((root.parent/'usda/sr_extract.csv').open())}
portions=list(csv.DictReader((root.parent/'usda/sr_portions.csv').open()))
def link(i):
 return f'https://i.fnri.dost.gov.ph/fct/library/report/{i}' if i in ph else f'https://fdc.nal.usda.gov/food-details/{i}/nutrients'
def values(i):
 if i in ph:return ph[i]
 return [float(us[i][key]) for key in cols]
def fmt(n,g):
 if n is None:return '—'
 v=(D(str(n))*D(str(g))/100).quantize(D('.01'),rounding=ROUND_HALF_UP)
 return format(v,'f').rstrip('0').rstrip('.')
def path(k):return '/tl/'+k+'-para-sa-ckd'
def table(k,both):
 rows=''
 for i,form,w in records[k]:
  if i not in ph:
   assert any(int(x['fdc_id'])==i and ((x['modifier'].startswith('cup') and float(x['gram_weight'])/float(x['amount'])==w*2) or (x['modifier']=='oz' and float(x['gram_weight'])==w)) for x in portions)
  for g in ([100,w] if both else [100]):
   src='PhilFCT' if i in ph else 'USDA'
   label=f'{w} g' if i in ph else ('3 oz' if k=='bangus' else '½ tasa')+f' · {w} g'
   if not both: label='100 g'
   elif g==100:label='100 g'
   cells=''.join(f'<td data-value="{n}">{fmt(n,g)}</td>' if n is not None else '<td aria-label="Walang datos">—</td>' for n in values(i))
   rows+=f'<tr data-weight="{g}"><th scope="row">{form}<br><a href="{link(i)}">{src} {i}</a></th><td class="weight">{label}</td>{cells}</tr>\n'
 return f'''<div class="scroll" tabindex="0" role="region" aria-label="Sustansiya ng {k}"><table><caption>{k.title()} · Nakakain na bahagi</caption><thead><tr><th scope="col">Anyo at tala</th><th scope="col">Dami</th><th scope="col">Enerhiya<br>kcal</th><th scope="col">Protina<br>g</th><th scope="col">Potassium<br>mg</th><th scope="col">Phosphorus<br>mg</th><th scope="col">Sodium<br>mg</th></tr></thead><tbody>{rows}</tbody></table></div>'''
css="""*{box-sizing:border-box}body{margin:0;background:#f9f8f2;color:#183948;font:17px/1.6 system-ui,sans-serif}header{background:#103448;color:white;border-top:5px solid #6cdbbb}main,footer,nav,.hero{width:min(92%,1040px);margin:auto}nav{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:15px 0;border-bottom:1px solid #ffffff40;font-size:15px}a{color:#00635b;text-underline-offset:4px}header a{color:white}nav a:first-child{font-weight:750;text-decoration:none}.hero{padding:32px 0}h1,h2,h3{font:600 2rem/1.15 Georgia,serif;margin:.35em 0;text-wrap:balance}h1{font-size:clamp(2.1rem,5vw,3.8rem)}h3{font-size:1.45rem}p{max-width:76ch;margin:.55em 0 1em}.hero p{color:#e2f3f0;margin-bottom:0}.hero small{color:#91e9ce;font-weight:700;letter-spacing:.08em}section,footer{padding:24px 0}.cards{display:grid;grid-template-columns:1fr 1fr;gap:16px}article,.panel{padding:22px;background:white;border:1px solid #ccdcd5;border-radius:16px;min-width:0}article p{margin:0;color:#4d6465;font-size:.95rem}.bar{display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin:18px 0}input,button,.pill{border:1px solid #678983;border-radius:10px;padding:11px 14px;font:inherit;background:white;color:#133d39;max-width:100%}button,.pill{cursor:pointer;background:#d9f5e9;font-weight:650;font-size:.92rem}button:hover,.pill:hover{background:#ace5d1}.pill{display:inline-block;margin:6px 4px 4px 0}input[type=number]{width:7em}.scroll{overflow:auto;margin:12px 0 20px;max-width:100%;border:1px solid #dbe2d9;border-radius:10px}table{border-collapse:separate;border-spacing:0;min-width:720px;width:100%;font-size:15px;font-variant-numeric:tabular-nums;background:white}caption{text-align:left;padding:10px;background:#e4f2eb;color:#16463e;font-weight:bold}th,td{text-align:right;padding:10px;border-bottom:1px solid #dae5df}th:first-child{position:sticky;left:0;text-align:left;min-width:122px;width:24%;background:#f2f6f2}thead th,thead th:first-child{background:#164657;color:white}th a{font-weight:400;font-size:13px}tr[data-weight="100"] td{background:#f5f9f8}.note{background:#fff0ce;border-left:4px solid #ce8b22;padding:15px;margin:12px 0}footer{border-top:1px solid #c2d3cc;font-size:15px}footer a{display:inline-block;margin:4px 12px 6px 0}:focus-visible{outline:3px solid #cc8127;outline-offset:2px}[hidden]{display:none!important}section{scroll-margin-top:15px}.mobile{display:none}.catalog article{margin-bottom:18px}.catalog h2{margin:0}.catalog .scroll{margin-bottom:5px}#calc{background:#e5f4eb;border-radius:12px;padding:16px}#calc p{margin:0}
@media(max-width:760px){.cards{grid-template-columns:1fr}article,.panel{padding:14px}.mobile{display:block}th,td{padding:8px}body{font-size:16px}th:first-child{max-width:125px;width:125px}.bar input[type=search]{width:100%}}
@media print{header,header a,.hero p,.hero small{color:black;background:white}nav,.bar,.mobile,button,.pill{display:none}.scroll{overflow:visible}table{min-width:0;font-size:10pt}th,td{padding:4px}thead th,thead th:first-child{color:black;background:white}article,tr,.panel{break-inside:avoid}.cards{display:block}article{margin-bottom:12px}}"""
js="""<script>
const search=document.querySelector('#search');
if(search){
 search.parentElement.hidden=false;
 search.addEventListener('input',()=>{
  const term=search.value.trim().toLowerCase();
  const cards=[...document.querySelectorAll('[data-food]')];
  cards.forEach(card=>card.hidden=!card.dataset.food.toLowerCase().includes(term));
  document.querySelector('#none').hidden=cards.some(card=>!card.hidden);
 });
}
const grams=document.querySelector('#grams');
if(grams){
 const result=document.querySelector('#result');
 const box=document.querySelector('#calc');
 box.hidden=false;
 function update(){
  const g=grams.valueAsNumber;
  if(!grams.validity.valid||!Number.isFinite(g)){
   result.textContent='Maglagay ng timbang mula 0.5 hanggang 1,000 g, sa hakbang na 0.5 g.';
   return;
  }
  const row=rows[options.selectedIndex];
  const names=['kcal','g protina','mg potassium','mg phosphorus','mg sodium'];
  const list=[...row.querySelectorAll('td:not(.weight)')].map((td,i)=>{
    const v=td.dataset.value;
    // Convert to hundredths of a unit per 100 g and half-gram steps before rounding.
    if(v===undefined)return '— '+names[i];
    const hundredths=Math.round(Number(v)*100);
    return Math.round(hundredths*Math.round(g*2)/200)/100+' '+names[i];
  });
  result.textContent=g+' g · '+list.join(' · ');
 }
 const options=document.querySelector('#forms');
 const rows=[...document.querySelectorAll('tbody tr[data-weight="100"]')];
 rows.forEach((row,i)=>{
   const o=document.createElement('option');
   o.value=i;o.textContent=row.querySelector('th').innerText.replace(/\\s+/g,' ');options.appendChild(o);
 });
 options.addEventListener('change',update);
 grams.addEventListener('input',update);
 update();
}
</script>"""
note="""<div class="note"><strong>Ang gitling (—) ay walang naiulat na halaga.</strong> Hindi ito zero. Timbangin ang bahaging kakainin lang. Hindi kasama ang sawsawan, mantika o sabaw na idadagdag mo.</div>
<p class="mobile">I-slide pakaliwa ang talahanayan para makita ang lahat ng sustansiya.</p>"""
method="""<section id="sukat"><h2>Paano basahin ang mga tala?</h2>
<p>Magkahiwalay ang mga sukat ng DOST-FNRI Philippine Food Composition Table (PhilFCT) at USDA FoodData Central (SR Legacy, 2018). Maaaring magkaiba ang uri, bahagi, dami ng tubig at paghahanda ng pagkain. Piliin ang pinakamalapit sa aktuwal na kinain mo. Huwag pagsamahin ang dalawang tala para sa iisang pagkain.</p>
<p>Ang batayan ay 100 g ng nakakain na bahagi. Para makuha ang halaga sa sariling timbang, imultiply ang bawat bilang sa timbang sa gramo at hatiin sa 100. Tinantiya ang mga bilang hanggang dalawang desimal. Ang halimbawa ng dami ay para sa paghahambing, hindi reseta. Hindi masusukat ang nawalang potassium sa pagluluto sa simpleng paghahambing ng dalawang tala.</p>
<p>Itanong sa dietitian kung paano isasama ang pagkain sa takdang dami ng protina, potassium, phosphorus at sodium ayon sa resulta ng pagsusuri at uri ng dialysis. <a href="/guides/potassium-hyperkalemia-ckd#food-table">Potassium sa pagkain</a> · <a href="/guides/phosphorus-ckd#food-table">Phosphorus sa pagkain</a></p></section>"""
def page(route,title,desc,h,sub,content,kind,extra):
 url=site+route
 ld={'@context':'https://schema.org','@type':kind,'url':url,'name':title,'description':desc,'inLanguage':'tl','publisher':{'@type':'Organization','name':'Renal Care Matters','url':site},**extra}
 nav=f'<a href="{catalog}">Lahat ng pagkain</a>' if route!=catalog else f'<a href="{plan}">Menu sa 7 araw</a>'
 s=f'''<!doctype html>
<html lang="tl"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="tl_PH">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
<style>{css}select{{font:inherit;padding:10px;width:100%;max-width:100%;background:white;color:#183948;border-radius:8px}}</style>
<script defer src="/assets/title-gradient.js?v=3"></script>
</head><body><header><nav><a href="/">Renal Care Matters</a>{nav}</nav>
<div class="hero"><small>PAGKAING PINOY · CKD AT DIALYSIS</small><h1>{h}</h1><p>{sub}</p></div></header>
<main>{content}{method}</main>
<footer><strong>Gabay sa pagpili at paghahanda</strong><br>
<a href="{plan}">Lingguhang menu</a><a href="{recipe}">Mga resipe</a>
<a href="https://www.niddk.nih.gov/health-information/kidney-disease/kidney-failure/hemodialysis/eating-nutrition">NIDDK · Hemodialysis</a>
<a href="https://www.kidney.org/kidney-topics/potassium-your-ckd-diet">National Kidney Foundation · Potassium</a>
<a href="https://www.foodsafety.gov/blog/safe-selection-and-handling-fish-and-shellfish">FoodSafety.gov · Isda</a>
<p>Mga tala ng sustansiya mula sa PhilFCT at USDA. Gamitin ang link sa bawat hilera para tingnan ang pinagmulan.</p></footer>{js}</body></html>
'''
 P(route[1:]+'.html').write_text(s)
cards=''
for (k,recs),alias in zip(records.items(),aliases):
 name=k.title()
 q,answer,q2,more,prep,dest,anchor=copy[k]
 cards+=f'<article data-food="{name} {alias}"><h2><a href="{path(k)}">{name}</a></h2><p>{alias}</p>{table(k,False)}<a class="pill" href="{path(k)}#sukat-ko">Kuwentahin ang dami ng {k} →</a></article>\n'
 calc=f'''<div id="calc" hidden><label for="forms">Piliin ang anyo ng {k} at pinagmulan ng datos</label><select id="forms"></select><div class="bar"><label for="grams">Timbang sa gramo</label><input required type="number" id="grams" min="0.5" max="1000" step="0.5" value="{recs[0][2]}"></div><p id="result" role="status"></p></div>'''
 related=''.join(f'<a class="pill" href="{path(x)}">{x.title()}</a>' for x in records if x!=k)
 content=f'''<section id="sukat-ko"><h2>Gaano karami ang nasa plato mo?</h2>
<p>{alias} · Ang mga timbang sa ibaba ay halimbawa lang. Para sa buong putahe, bilangin din ang ibang sangkap.</p>{calc}{note}{table(k,True)}
<a href="#sukat">Paano kinuwenta ang mga halaga?</a></section>
<div class="cards"><article><h2>{q2}</h2><p>{more}</p></article>
<article><h2>Paano ihanda ang {k}?</h2><p>{prep}</p><a href="{dest}">{anchor} →</a></article></div>
<section><h2>Ihambing sa ibang pagkain</h2>{related}<p><a href="{catalog}">Tingnan ang lahat ng tala sa bawat 100 g</a></p></section>'''
 page(path(k),f'{name} para sa CKD: potassium, phosphorus at sodium',f'{q} Tingnan ang protina, potassium, phosphorus at sodium ayon sa timbang at paraan ng paghahanda.',q,answer,content,'MedicalWebPage',{'citation':[link(i) for i,_,_ in recs],'isPartOf':{'@type':'CollectionPage','url':site+catalog}})
page(catalog,'Pagkaing Pinoy para sa CKD | Sustansiya at sukat','Ihambing ang potassium, phosphorus, sodium at protina sa sayote, ampalaya, bangus, pechay, galunggong at kangkong. Piliin ang pagkain at ilagay ang timbang.','Ano ang nasa pagkain ko?','Ihambing ang anim na pagkain sa bawat 100 g. Pindutin ang pangalan ng pagkain para makuwenta ang sustansiya sa sarili mong bahagi at makita ang paraan ng pagluluto.',f'''<section><div class="bar" hidden><label for="search">Maghanap ng pagkain</label><input id="search" type="search" placeholder="Hal. sayote o milkfish"></div><p id="none" hidden>Walang tumugma. Burahin ang hinahanap para makita ang anim na pagkain.</p>{note}<div class="catalog">{cards}</div></section>''','CollectionPage',{'hasPart':[{'@type':'MedicalWebPage','url':site+path(k),'name':copy[k][0]} for k in records]})
