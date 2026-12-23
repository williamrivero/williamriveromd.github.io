"""Run python3 tools/nutrition/filipino/build.py from the repo root. Add new foods to the sitemap when publishing."""
import csv,json,html,re,sys
from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path as P
import sys as _sys; _sys.path.insert(0,str(P(__file__).resolve().parent)); import retired_plan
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
# Branded products: label values only, never given a PhilFCT or USDA ID.
# Per 100 g derived once from the rounded 25 g label values. None = not on the label.
branded={'skyflakes-sg':dict(values=[480,8,None,None,680],macros=(20,64),basis=25,
  url='https://www.fairprice.com.sg/product/my-san-sky-flakes-crackers-200g-11936234',
  name='FairPrice SG label')}
NAMES={'skyflakes':'Plain crackers'}
def nm(k):return NAMES.get(k.lower(),k.title())
def src(i):return 'PhilFCT' if i in ph else 'Label' if i in branded else 'USDA'
def srcname(i):return branded[i]['name'] if i in branded else f'{src(i)} {i}'
def link(i):
 if i in branded:return branded[i]['url']
 return f'https://i.fnri.dost.gov.ph/fct/library/report/{i}' if i in ph else f'https://fdc.nal.usda.gov/food-details/{i}/nutrients'
def values(i):
 if i in ph:return ph[i]
 if i in branded:return branded[i]['values']
 return [float(us[i][key]) for key in cols]
def fmt(n,g):
 if n is None:return '—'
 v=(D(str(n))*D(str(g))/100).quantize(D('.01'),rounding=ROUND_HALF_UP)
 return format(v,'f').rstrip('0').rstrip('.')
def path(k):return '/tl/'+k+'-para-sa-ckd'
def table(k,both):
 rows=''
 for i,form,w in profiles[k]:
  if i not in ph and k not in staples:
   assert any(int(x['fdc_id'])==i and ((x['modifier'].startswith('cup') and float(x['gram_weight'])/float(x['amount'])==w*2) or (x['modifier']=='oz' and float(x['gram_weight'])==w)) for x in portions)
  half_cup={169232:58,169222:45.5,168451:58}.get(i)
  if half_cup:
   assert any(int(x['fdc_id'])==i and x['modifier'].startswith('cup') and float(x['gram_weight'])/float(x['amount'])==half_cup*2 for x in portions)
  for g in ([100,w]+([half_cup] if half_cup else []) if both else [100]):
   label=f'{w} g' if i in ph or k in staples else ('3 oz' if k=='bangus' else '½ tasa')+f' · {w} g'
   if g==half_cup:label=f'½ tasa · {g} g'
   if not both: label='100 g'
   elif g==100:label='100 g'
   cells=''.join(f'<td data-value="{n}">{fmt(n,g)}</td>' if n is not None else '<td aria-label="Walang datos">—</td>' for n in values(i))
   rows+=f'<tr data-record="{i}" data-weight="{g}"><th scope="row">{form}<br><a href="{link(i)}">{srcname(i)}</a></th><td class="weight">{label}</td>{cells}</tr>\n'
 return f'''<div class="scroll" tabindex="0" role="region" aria-label="Sustansiya ng {k}"><table><caption>{nm(k)} · Nakakain na bahagi</caption><thead><tr><th scope="col">Anyo at tala</th><th scope="col">Dami</th><th scope="col">Enerhiya<br>kcal</th><th scope="col">Protina<br>g</th><th scope="col">Potassium<br>mg</th><th scope="col">Phosphorus<br>mg</th><th scope="col">Sodium<br>mg</th></tr></thead><tbody>{rows}</tbody></table></div>'''
js="""<script>
const search=document.querySelector('#search');
if(search){
 search.parentElement.hidden=false;
 search.addEventListener('input',()=>{
  const term=search.value.trim().toLowerCase();
  const cards=[...document.querySelectorAll('[data-food]')];
  cards.forEach(card=>card.hidden=!card.dataset.food.toLowerCase().includes(term));
  const first=cards.find(card=>!card.hidden);
  document.querySelector('#none').hidden=!!first;
  document.getElementById('sukat-ko').hidden=!first;
  if(first && term){
    const select=document.getElementById('forms');
    select.value=first.querySelector('tr[data-record]').dataset.record;
    select.dispatchEvent(new Event('change'));
  }
 });
}
const grams=document.querySelector('#grams');
if(grams){
 const result=document.querySelector('#result');
 const box=document.querySelector('#calc');
 const transfer=document.createElement('a');
 transfer.className='pill';
 transfer.textContent=document.documentElement.lang==='tl'?'Gamitin sa pagsusuri ng resipe →':'Use in recipe analyzer →';
 box.after(transfer);
 const source=document.createElement('a');
 if(search)transfer.after(document.createTextNode(' '),source);
 box.hidden=false;
 function update(){
  const compareLink=document.getElementById('compare-foods');
  if(compareLink)compareLink.hash='';
  transfer.hidden=true;
  source.hidden=true;
  const g=grams.valueAsNumber;
  if(!grams.validity.valid||!Number.isFinite(g)){
   result.textContent='Maglagay ng timbang mula 0.5 hanggang 1,000 g, sa hakbang na 0.5 g.';
   return;
  }
  const row=search ? document.querySelector('tr[data-record="'+options.value+'"][data-weight="100"]') : rows[options.selectedIndex];
  const id=search ? options.value : row.dataset.record;
  if(search){
    const link=row.querySelector('a');
    source.hidden=false;
    source.href=link ? link.href : row.closest('article').querySelector('a').href;
    source.textContent=(document.documentElement.lang==='tl'?'Pinagmulan':'Source')+' · '+id;
  }
  transfer.href='/guides/ckd-recipe-analyzer?record='+id+'&grams='+g+'#analyzer';
  if(compareLink)compareLink.hash=[id,g,compareLink.dataset.partner&&compareLink.dataset.partner!==id?compareLink.dataset.partner:(id==='3329'?'3297':'3329'),g].join(',');
  transfer.hidden=false;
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
 if(!search) rows.forEach((row,i)=>{
   const o=document.createElement('option');
   o.value=i;o.textContent=row.querySelector('th').innerText.replace(/\\s+/g,' ');options.appendChild(o);
 });
 function choose(){
   if(search)grams.value=options.selectedOptions[0].dataset.grams;
   update();
 }
 options.addEventListener('change',choose);
 document.querySelectorAll('a.choose').forEach(a=>{
   a.hidden=false;
   a.addEventListener('click',()=>{options.value=a.dataset.record;choose();options.focus();});
 });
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
# English descriptions follow the same food forms, weights and clinical caveats.
english={
'sayote':('Can I eat sayote (chayote) with CKD?',
'Sayote can fit your vegetable and potassium allowance. When you eat chicken tinola, count the sayote as a vegetable and measure the broth separately if you limit fluids.',
'Why does half a cup have two weights?',
'USDA lists half a cup of one-inch pieces as about 66 g raw or 80 g boiled and drained. Choose the cooked entry if you measured it on your plate. These records cover the fruit, not the shoots.',
'Peel, remove the tough core and cut into even pieces. Boil until tender and drain before measuring. For sautéed sayote, add garlic and onion and count the oil and seasonings separately.',
'Chicken tinola with sayote and ginger (Tagalog)'),
'ampalaya':('Can I eat ampalaya (bitter melon) with CKD or on dialysis?',
'Your portion and blood potassium level matter. If you limit potassium, show your dietitian how much you eat in one meal. These values are for the fruit. Leaves have a different nutrient profile.',
'How much is half a cup?',
'USDA lists half a cup of half-inch pieces as 46.5 g raw or 62 g boiled and drained. If you share a pan of ampalaya with egg, count your share of the egg and seasoning too.',
'Halve lengthwise, remove the seeds and pith, then slice. Boil in unsalted water and drain. If you stir-fry it with egg, cook the egg thoroughly. Soaking reduces bitterness but does not tell you how much potassium was removed.',
'Stir-fried ampalaya with egg (Tagalog)'),
'bangus':('Can I eat bangus (milkfish) with kidney disease?',
'Fresh bangus provides protein. If you track protein or phosphorus, remove the bones before weighing your portion. If you limit sodium, ask whether the fish was brined.',
'How much is one slice?',
'Slices vary. About 3 oz of edible fish weighs 85 g. Choose dry heat if you weighed grilled fish. These records do not cover belly alone, dried, smoked or stuffed bangus.',
'Choose fresh fish without a salty marinade. Season with ginger, pepper and calamansi. Grill or bake to 63 °C (145 °F) at the thickest point. Remove bones. For sinigang, count the seasoning and broth separately.',
'Milkfish sinigang with calamansi (Tagalog)'),
'pechay':('How can I include pechay (bok choy) in a CKD meal?',
'Check whether you are eating the stalks alone or the leaves too. Choose the record closest to your dish. These entries are for pak choi, a different vegetable from napa cabbage or pechay Baguio.',
'Why does a cup weigh more after cooking?',
'Leaves shrink, so more fit in the cup. USDA lists half a cup of chopped pak choi as about 35 g raw or 85 g boiled and drained. The Philippine entry covers boiled stalks only.',
'Separate and wash thoroughly. Boil the stalks first, then add the leaves. Drain and measure. Count tofu toward your protein allowance and check the sodium in oyster sauce before seasoning.',
'Pechay and kangkong in the weekly menu'),
'galunggong':('Fresh, smoked or dried galunggong (round scad) for CKD?',
'Fresh galunggong makes it easier to control salt. Compare equal weights of edible fish to see how much sodium varies with smoking and drying.',
'How much difference does processing make?',
'For 20 g of edible fish, the Philippine records give about 18 mg of sodium for fresh fish, 296 mg for smoked tinapa and 1,350 mg for dried daing. Salt content varies. Use the package label when available.',
'Clean fresh fish and grill without added salt to an internal temperature of 63 °C (145 °F). Remove bones. Dip in vinegar with onion and pepper. The fresh entry is for uncooked fish. There is no grilled entry here.',
'Galunggong meals and dipping sauces'),
'kangkong':('Can I eat kangkong (water spinach) with CKD?',
'Your blood potassium level and portion size help determine how kangkong fits your plan. Check whether you are measuring leaves alone or including stalks. For adobong kangkong, count sodium from soy sauce too.',
'How do I measure leaves and stems?',
'The Philippine record covers boiled leaves alone. USDA lists half a cup of chopped water spinach as about 28 g raw or 49 g boiled and drained. Measure your serving separately from the whole bunch.',
'Pick fresh leaves and tender stems. Wash in clean water, chop and cook thoroughly. Drain boiled kangkong before weighing. Try vinegar and garlic. Measure any soy sauce you add.',
'Swapping vegetables in the weekly menu')}
forms={3329:'Chayote fruit',3297:'Bitter melon fruit',170402:'Raw fruit',168393:'Raw fruit',
 4054:'Fresh milkfish',173675:'Raw milkfish',171995:'Cooked with dry heat',3442:'Boiled stalks only',
 170390:'Raw pak choi',4085:'Fresh round scad',4188:'Smoked (tinapa)',4187:'Dried (daing)',
 3522:'Boiled leaves only',169301:'Raw water spinach',
 **dict.fromkeys([170403,168394,170391,169302],'Boiled and drained, no added salt')}
routes={plan:'/guides/filipino-ckd-meal-plan',catalog:'/guides/filipino-kidney-foods',
        **{path(k):'/guides/'+k+'-ckd' for k in records}}
assert len(aliases)==len(records) and records.keys()==english.keys()==copy.keys()
assert set(forms)=={i for recs in records.values() for i,_,_ in recs}

def nutrient_table(k,both,en):
    result=table(k,both)
    if en:
        for i,form,_ in profiles[k]:
            result=result.replace('>'+form+'<','>'+forms[i]+'<')
        for a,b in [('½ tasa','½ cup'),('Walang datos','Not reported'),('Sustansiya ng','Nutrients in'),
                    ('Nakakain na bahagi','Edible portion'),('Anyo at tala','Form and source'),
                    ('Dami','Weight'),('Enerhiya','Energy'),('Protina','Protein')]:
            result=result.replace(a,b)
    return result

en_note="""<div class="note"><strong>A dash (—) means no value was reported.</strong> It does not mean zero. Weigh only what you eat. Added sauces, oil and broth are separate.</div>
<p class="mobile">Swipe left on the table to see all nutrients.</p>"""
en_method="""<section id="sukat"><h2>How to read these records</h2>
<p>The DOST-FNRI Philippine Food Composition Table (PhilFCT) and USDA FoodData Central (SR Legacy, 2018) are separate sources. Variety, edible parts, water content and preparation can differ. Choose the closest match to your food. Do not add two records for the same portion.</p>
<p>Each value starts with 100 g of edible food. Multiply by your portion in grams and divide by 100. Results are rounded to two decimal places. Example weights are for comparison only. Comparing two records cannot tell you how much potassium cooking removed.</p>
<p>Ask your dietitian how to fit protein, potassium, phosphorus and sodium into your plan based on your lab results and type of dialysis. <a href="/guides/potassium-hyperkalemia-ckd#food-table">Potassium in food</a> · <a href="/guides/phosphorus-ckd#food-table">Phosphorus in food</a></p></section>"""

# Reuse the site's planner frame. Fail loudly if its section boundaries change.
shell=(root/'shell.tmpl').read_text()  # frame of the retired /tl/pagkain-para-sa-ckd page (Dec 20 2026)
def section(start,end):
    pos=shell.index(start)
    return shell[pos:shell.index(end,pos)]

frame=section('<header class="site-header">','</nav><div class="hero-tag">')+'</nav>'
figure=section('<figure class="hero-figure">','</section>')+'</section>'
figure=re.sub(r'hero-vignette vtrim" style="--vt:[0-9.]+', 'hero-vignette', figure)
footer=section('<footer class="guide-footer">','</footer>')+'</footer>'
styles=section('<!-- FONTS-ASYNC','<style id="planner-css">')+'<style>\n'+(root/'food-frame.css').read_text()
css="""
.food-language{display:flex;gap:4px;margin:12px 0 18px;flex-wrap:wrap}
.food-language a,.meals .pill{display:inline-block;padding:9px 15px;border:1px solid var(--teal);border-radius:24px;font-size:.92rem;font-weight:700;text-decoration:none;color:var(--teal);background:var(--white)}
.food-language a[aria-current],.food-language a:hover,.meals .pill:hover{background:#165d63;color:white}
.meals .pill{margin:4px 6px 10px 0}
.meals .catalog article{margin:24px 0}
.meals .catalog h2{margin-bottom:4px}
.meals .note,#result{padding:16px;background:var(--bg);border-left:4px solid var(--teal);margin:18px 0}
#result{font-weight:700}
.meals .scroll{overflow:auto;max-width:100%;margin:14px 0 22px}
.meals table{width:100%;border-collapse:collapse;color:var(--text);font-size:.94rem;line-height:1.45;min-width:710px;font-variant-numeric:tabular-nums}
.meals caption{text-align:left;padding-bottom:10px;font-weight:bold}
.meals th,.meals td{padding:12px 10px;text-align:right;border-bottom:1px solid var(--border);background:var(--white);color:var(--text)}
.meals th:first-child{text-align:left;position:sticky;left:0;width:24%;max-width:210px}
.meals thead th{background:#165d63;color:white}
.meals label{font-weight:700}
.meals :is(input,select){font:inherit;background:var(--white);color:var(--text);width:100%;max-width:100%;padding:10px;border:1px solid var(--text-muted);border-radius:8px;height:auto}
#calc,.cards{display:grid;gap:16px;grid-template-columns:minmax(0,2fr) minmax(0,1fr)}
.cards{grid-template-columns:1fr 1fr;margin:26px 0}
#calc p{grid-column:1/-1;margin:0}
.meals #sukat-ko{scroll-margin-top:110px}.meals [hidden]{display:none!important}
.mobile{display:none}
@media(max-width:780px){.cards,#calc{grid-template-columns:minmax(0,1fr)}.mobile{display:block}.meals .catalog article{padding:12px}.meals th:first-child{width:124px}.meals th,.meals td{padding:9px 6px}}
@media print{.food-language,.hero-figure,.food-link,.mobile,.pill,.bar,select{display:none!important}.meals .scroll{overflow:visible}.meals table{min-width:0;font-size:9pt}.meals th,.meals td{padding:4px}.meals tr,.meals article{break-inside:avoid}}
</style>"""
boot=section('<!-- rc-theme-boot -->','<!-- /rc-theme-boot -->')+'<!-- /rc-theme-boot -->'
en_js=js.replace('g protina','g protein').replace('Maglagay ng timbang mula 0.5 hanggang 1,000 g, sa hakbang na 0.5 g.','Enter 0.5 to 1,000 g in steps of 0.5 g.')

compare='/tl/ihambing-ang-pagkain'
routes[compare]='/guides/filipino-food-comparison'

# Matched preparation and source within each comparison. Weights are examples.
pairs={
 'upo-sitaw':((169232,169222),50,
 ('Upo vs sitaw for CKD | Potassium and phosphorus',
  'Which has less potassium, upo or sitaw?',
  'For 50 g weighed before cooking, upo (bottle gourd) has 75 mg of potassium and sitaw (yardlong beans) has 120 mg. Upo also has less phosphorus at that weight.',
  'What if I use both in one dish?',
  'If your share contains 50 g of each vegetable, the two together contribute 195 mg of potassium before cooking. Weigh the trimmed pieces before adding them to the pan. Add other ingredients separately.',
  'Can I measure a cooked serving instead?',
  'These entries use raw weights. For a shared sauté, weigh each vegetable first and divide by the number of equal portions. A ladle of cooked vegetables may hold different amounts of beans, gourd and broth.'),
 ('Upo o sitaw sa CKD | Potassium at phosphorus',
  'Alin ang mas mababa sa potassium, upo o sitaw?',
  'Sa tig-50 g na tinimbang bago lutuin, may 75 mg ng potassium ang upo at 120 mg ang sitaw. Mas mababa rin ang phosphorus ng upo sa parehong timbang.',
  'Paano kung magkasama sila sa isang ulam?',
  'Kung may 50 g ng upo at 50 g ng sitaw sa bahagi mo, 195 mg ang pinagsamang potassium bago lutuin. Timbangin ang mga hiniwang gulay bago igisa. Bilangin nang hiwalay ang ibang sahog.',
  'Puwede bang timbangin kapag luto na?',
  'Hilaw na gulay ang batayan dito. Kung paghahatian ang ginisa, timbangin muna ang bawat gulay at hatiin ayon sa bilang ng pantay na bahagi. Iba-iba ang dami ng sitaw, upo at sabaw sa bawat sandok.')),
 'sayote-ampalaya':((170403,168394),50,
 ('Sayote vs ampalaya for CKD | Potassium after boiling',
  'How much potassium is in boiled sayote and ampalaya?',
  'For 50 g boiled and drained without added salt, sayote (chayote) has 86.5 mg of potassium and ampalaya (bitter melon) has 159.5 mg. These values cover the fruit only.',
  'What if I eat a smaller portion of ampalaya?',
  'Try 25 g of ampalaya alongside 50 g of sayote in the calculator. The smaller portion of ampalaya has about 80 mg of potassium. Portion size can change which serving has more.',
  'Does this include tinola or sautéed ampalaya with egg?',
  'These records cover drained vegetables. For tinola, track the broth and chicken separately. For ginisang ampalaya, count the egg and seasonings too. A raw weight cannot tell you how much potassium was lost in cooking.'),
 ('Sayote o ampalaya sa CKD | Potassium sa nilagang gulay',
  'Gaano karami ang potassium sa nilagang sayote at ampalaya?',
  'Sa tig-50 g na nilaga nang walang asin at pinatulo, may 86.5 mg ng potassium ang sayote at 159.5 mg ang ampalaya. Bunga lang ang batayan dito.',
  'Paano kung kaunti lang ang ampalaya ko?',
  'Subukang ihambing ang 25 g ng ampalaya sa 50 g ng sayote. Mga 80 mg ang potassium sa 25 g ng ampalaya. Depende sa dami ng kakainin kung alin ang mas maraming potassium.',
  'Kasama ba ang sabaw ng tinola o itlog sa ginisang ampalaya?',
  'Pinatulong gulay lang ang nasa tala. Sa tinola, bilangin nang hiwalay ang sabaw at manok. Sa ginisang ampalaya, isama rin ang itlog at timpla. Hindi masasabi sa timbang ng hilaw na gulay kung gaano karaming potassium ang nawala sa pagluluto.')),
 'bangus-galunggong':((4054,4085),85,
 ('Bangus vs galunggong for CKD | Protein, phosphorus and sodium',
  'How do fresh bangus and galunggong compare?',
  'For 85 g of fresh edible fish, bangus (milkfish) has 16.83 g of protein and galunggong (round scad) has 17.34 g. Bangus has slightly less phosphorus and sodium in these Philippine records.',
  'Can I use the same numbers for tinapa or daing?',
  'No. For example, 20 g of fresh galunggong has about 18 mg of sodium, compared with about 296 mg for smoked galunggong in PhilFCT record 4188. Check the label for the fish you buy.',
  'Which fish has less potassium?',
  'Neither Philippine record reports potassium, so this comparison cannot rank the two fish for potassium. Weigh fresh flesh without bones before cooking. Count sauces and salted marinades separately.'),
 ('Bangus o galunggong sa CKD | Protina, phosphorus at sodium',
  'Ano ang kaibahan ng sariwang bangus at galunggong?',
  'Sa tig-85 g na laman ng sariwang isda, may 16.83 g ng protina ang bangus at 17.34 g ang galunggong. Sa mga tala ng PhilFCT, bahagyang mas mababa ang phosphorus at sodium ng bangus.',
  'Pareho ba ang bilang para sa tinapa o daing?',
  'Hindi. Halimbawa, sa 20 g ng sariwang galunggong, mga 18 mg ang sodium. Sa 20 g ng tinapang galunggong, mga 296 mg ito ayon sa PhilFCT 4188. Tingnan ang etiketa ng binibili mo.',
  'Aling isda ang mas mababa sa potassium?',
  'Walang naiulat na potassium sa dalawang talang ito kaya hindi natin matitiyak kung alin ang mas mababa. Timbangin ang sariwang laman nang walang tinik bago lutuin. Bilangin nang hiwalay ang sawsawan at maalat na babad.')),
 'pechay-kangkong':((170391,169302),50,
 ('Pechay vs kangkong for CKD | Potassium and sodium',
  'Which has less potassium, pechay or kangkong?',
  'At 50 g boiled and drained without added salt, kangkong (water spinach) has 142 mg of potassium and pechay (bok choy) has 185.5 mg. Pechay has less sodium at that weight.',
  'Why compare by weight instead of cups?',
  'Leaves shrink during cooking. USDA lists half a cup of boiled, drained bok choy at 85 g and water spinach at 49 g. Enter those weights to compare equal volumes instead of equal weights.',
  'What changes when I add sauce?',
  'The table excludes oyster sauce, soy sauce and bagoong. Measure what went into the pan and divide it among servings. These USDA entries differ from records for only pechay stalks or only kangkong leaves.'),
 ('Pechay o kangkong sa CKD | Potassium at sodium',
  'Alin ang mas mababa sa potassium, pechay o kangkong?',
  'Sa tig-50 g na nilaga nang walang asin at pinatulo, may 142 mg ng potassium ang kangkong at 185.5 mg ang pechay. Mas mababa naman ang sodium ng pechay sa parehong timbang.',
  'Bakit timbang ang gamit sa halip na tasa?',
  'Lumiliit ang dahon kapag niluto. Ayon sa USDA, ang kalahating tasa ng nilaga at pinatulong pechay ay 85 g at ang kangkong ay 49 g. Ilagay ang mga timbang na ito kung kalahating tasa ng bawat gulay ang ihahambing.',
  'Paano kung may sawsawan o pampalasa?',
  'Hindi kasama sa tala ang oyster sauce, toyo o bagoong. Sukatin ang ginamit sa pagluluto at hatiin ayon sa dami ng kakain. Iba ang mga talang ito sa mga tala para sa tangkay lang ng pechay o dahon lang ng kangkong.'))}

def pair_path(slug):
    return '/tl/'+slug.replace('-','-o-')+'-para-sa-ckd'

for slug in pairs:
    routes[pair_path(slug)]='/guides/'+slug.replace('-','-vs-')+'-ckd'

def pair_links(en,food=None,exclude=None):
    links=[]
    for slug in pairs:
        names=slug.split('-')
        if slug==exclude or (food and food not in names):continue
        dest=pair_path(slug)
        text=(' vs ' if en else ' o ').join(nm(n) for n in names)
        links.append(f'<a class="pill" href="{routes[dest] if en else dest}">{text}</a>')
    return ''.join(links)

def comparison(en,slug=None):
    def tr(a,b):return a if en else b
    data={}
    def add(i,name,form,g):
        energy,protein,k,p,na=values(i)
        data[str(i)]=dict(name=name,form=form,grams=g,url=link(i),
            source=srcname(i),values=[k,p,na,protein])
    for name,recs in records.items():
        for i,form,g in recs:
            add(i,name.title(),tr(forms[i],form),g)
    for i,name,alias,tl,eng,g in extra:
        label=tr({169757:'White rice',169704:'Brown rice'}.get(i,name),
                 {169757:'Puting kanin',169704:'Brown rice'}.get(i,name))
        add(i,label,tr(eng,tl),g)
    assert len(data)==N_FORMS and len({d['name'] for d in data.values()})==N_FOODS
    key=compare
    default=['3329','3297']
    if slug:
        key=pair_path(slug)
        ids,grams,eng,tl=pairs[slug]
        default=list(map(str,ids))
        data={i:dict(data[i],grams=grams) for i in default}
    names=sorted({d['name'] for d in data.values()})
    def picker(letter,ident):
        d=data[ident]
        if slug:
            return f"""<fieldset class="cmp-side"><legend>{tr('Food','Pagkain')} {letter}</legend>
<select hidden class="cmp-name"><option>{d['name']}</option></select><select hidden class="cmp-form"></select>
<h3 class="cmp-fixed">{d['name']}</h3><p class="cmp-detail">{d['form']}</p>
<label>{tr('Serving (g)','Timbang (g)')}<input type="number" inputmode="decimal" min="0.5" max="1000" step="0.5" required value="{d['grams']}"></label>
<a class="cmp-ref" href="{d['url']}">{d['source']}</a></fieldset>"""
        options=''.join(f'<option{" selected" if n==d["name"] else ""}>{n}</option>' for n in names)
        return f"""<fieldset class="cmp-side"><legend>{tr('Food','Pagkain')} {letter}</legend>
<label>{tr('Food name','Pangalan')}<select class="cmp-name">{options}</select></label>
<label>{tr('Preparation','Paghahanda')}<select class="cmp-form"></select></label>
<p class="cmp-detail"></p>
<label>{tr('Serving (g)','Timbang (g)')}<input type="number" inputmode="decimal" min="0.5" max="1000" step="0.5" required value="{d['grams']}"></label>
<a class="cmp-ref" href="{d['url']}">{d['source']}</a></fieldset>"""
    rows=''
    for index,label in enumerate(['Potassium','Phosphorus','Sodium',tr('Protein','Protina')]):
        unit='g' if index==3 else 'mg'
        cells=''
        for ident in default:
            d=data[ident]
            v=d['values'][index]
            amount=tr('Not reported','Walang datos') if v is None else fmt(v,d['grams'])+' '+unit
            cells+=f'<td><span>{amount}</span><div class="cmp-track" aria-hidden="true" hidden><div></div></div></td>'
        rows+=f'<tr data-unit="{unit}"><th scope="row">{label}</th>{cells}</tr>'
    presets=[('3329','3297','Sayote / Ampalaya'),('169757','169704',tr('White / Brown rice','Puti / Brown rice')),
             ('4085','4188',tr('Fresh / Smoked galunggong','Sariwa / Tinapang galunggong')),
             ('3498','169232','Patola / Upo'),('skyflakes-sg','3004','Crackers / Pandesal')]
    buttons=''.join(f'<button type="button" data-pair="{a},{b}">{label}</button>' for a,b,label in presets)
    title=tr('Compare Filipino Foods for CKD | Nutrients per serving','Ihambing ang Pagkaing Pinoy para sa CKD | Sustansiya')
    heading=tr('Compare two Filipino foods','Ihambing ang dalawang pagkain')
    description=tr('Choose two foods and enter the grams you plan to eat. Compare potassium, phosphorus, sodium and protein for each serving.',
                   'Pumili ng dalawang pagkain at ilagay ang timbang ng bawat bahagi sa gramo. Ihambing ang potassium, phosphorus, sodium at protina.')
    details=''
    if slug:
        buttons=''
        title,heading,description,q1,a1,q2,a2=tr(eng,tl)
        food_links=[]
        for food,ident in zip(slug.split('-'),default):
            url=path(food)
            if url in routes:
                dest=tr(routes[url],url)
            else:
                dest=tr(routes[catalog],catalog)+'#food-'+ident
            food_links.append(f'<a class="pill" href="{dest}">{nm(food)}</a>')
        smoked=f' <a href="{link(4188)}">PhilFCT 4188</a>' if slug=='bangus-galunggong' else ''
        details=f"""<div class="cards"><article><h2>{q1}</h2><p>{a1}{smoked}</p></article>
<article><h2>{q2}</h2><p>{a2}</p></article></div>
<section><h2>{tr('Food records and portions','Mga tala at sukat')}</h2>{''.join(food_links)}
<a class="pill" href="{tr(routes[compare],compare)}">{tr('Compare other foods','Ihambing ang ibang pagkain')}</a></section>"""
    refs=' · '.join(f'<a href="{data[i]["url"]}">{data[i]["source"]}</a>' for i in default)
    headers=''.join(f'<th scope="col">{data[i]["name"]} · {data[i]["grams"]} g</th>' for i in default)
    content=f"""<section id="compare" data-initial="{','.join(default)}">
<div id="cmp-controls" hidden>
<div class="cmp-actions">{buttons}</div>
<div class="cmp-grid">{picker('A',default[0])}{picker('B',default[1])}</div>
<div class="cmp-actions"><button type="button" id="cmp-equal">{tr('Set both to 100 g','Gawing 100 g pareho')}</button>
<button type="button" id="cmp-swap">{tr('Swap sides','Pagpalitin')}</button>
<button type="button" id="cmp-reset">{tr('Reset','Ibalik sa simula')}</button></div>
<p id="cmp-error" role="alert" hidden>{tr('Enter 0.5 to 1,000 g for each serving in steps of 0.5 g.','Maglagay ng 0.5 hanggang 1,000 g bawat bahagi. Gumamit ng dagdag na 0.5 g.')}</p>
</div>
<noscript>{tr('Example only. Enable JavaScript to change foods or weights.','Halimbawa lang ito. I-on ang JavaScript para mapalitan ang pagkain o timbang.')} {refs}</noscript>
<div id="cmp-results" aria-live="polite" aria-atomic="true">
<table><caption>{tr('Nutrients per serving','Sustansiya bawat bahagi')}</caption>
<thead><tr><th scope="col">{tr('Nutrient','Sustansiya')}</th>{headers}</tr></thead>
<tbody>{rows}</tbody></table></div>
<p id="cmp-info">{tr('Compare bars within one row only. A longer bar means a larger amount. If either value is unreported, the bars are hidden for that nutrient. Missing values do not mean zero.',
'Ihambing ang mga guhit sa iisang hanay lamang. Mas mahaba ang guhit kapag mas marami ang sustansiya. Kung may kulang na datos, walang guhit para sa sustansiyang iyon. Ang kulang na datos ay hindi zero.')}</p>
<div class="note">{tr('Weigh only the edible portion in the preparation shown. Example weights are not serving recommendations. Count sauces and other ingredients separately.',
'Timbangin lang ang bahaging kakainin ayon sa napiling paghahanda. Halimbawa lang ang mga timbang. Bilangin nang hiwalay ang sawsawan at ibang sangkap.')}</div>
</section>
<script type="application/json" id="cmp-data">{json.dumps(data,ensure_ascii=False)}</script>"""
    content+=details+f"""<section><h2>{tr('Food comparisons','Mga paghahambing')}</h2>{pair_links(en,exclude=slug)}</section>"""
    if slug:
        citations=[data[i]['url'] for i in default]
        if slug=='bangus-galunggong':citations.append(link(4188))
        render(key,en,title,description,heading,description,content,{'citation':citations,'isPartOf':{'@type':'WebPage','url':site+tr(routes[compare],compare)}})
        return
    render(compare,en,title,description,heading,description,content,{'@type':'WebApplication','applicationCategory':'HealthApplication','operatingSystem':'Any','inLanguage':tr('en','tl')})

def appearance(en):  # Appearance button (theme and text size), same markup as the Kidney Kitchen pages; theme.js opens the panel
    label,name=('Appearance: theme and text size','Appearance') if en else ('Itsura: kulay ng pahina at laki ng letra','Itsura')
    return '<div class="float-controls no-print"><button id="darkToggle" class="float-btn" type="button" aria-label="@@L" title="@@N"><span class="float-tooltip">@@N</span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg></button></div>\n'.replace('@@L',label).replace('@@N',name)

def render(key,en,title,desc,h,sub,content,extra):
    def tr(a,b):return a if en else b
    lang=tr('en','tl')
    route=tr(routes[key],key)
    url=site+route
    kind='CollectionPage' if key==catalog else 'MedicalWebPage'
    ld={'@context':'https://schema.org','@type':kind,'url':url,'name':title,'description':desc,'inLanguage':lang,
        'publisher':{'@type':'Organization','name':'Renal Care Matters','url':site},**extra}
    links={'en':routes[key],'tl':key}
    alternate=''.join(f'<link rel="alternate" hreflang="{l}" href="{site}{p}">\n' for l,p in {**links,'x-default':routes[key]}.items())
    switch=''
    for code,label in [('en','English'),('tl','Tagalog')]:
        current=' aria-current="page"' if code==lang else ''
        switch+=f'<a href="{links[code]}" lang="{code}" hreflang="{code}"{current}>{label}</a>'
    weekly=tr(routes[plan],plan)
    target,label=(weekly,tr('7-day meal plan','Menu sa 7 araw')) if key==catalog else (tr(routes[catalog],catalog),tr('All foods','Lahat ng pagkain'))
    image=re.sub(r'alt="[^"]*"', 'alt="A Filipina cook serving chicken tinola, grilled milkfish and rice alongside a packed lunch"',figure) if en else figure
    # Side rail + Symptom Check on both languages (Dec 20 2026, Filipino pages restyled to match the English ones).
    widgets=WIDGETS
    comparison_page=key==compare or any(key==pair_path(k) for k in pairs)
    custom='<style>'+ (root/'compare.css').read_text()+'</style>' if comparison_page else ''
    script='<script>'+ (root/'compare.js').read_text()+'</script>' if comparison_page else tr(en_js,js)
    if not comparison_page:
        dest=tr(routes[compare],compare)
        call=tr('Compare two foods side by side','Ihambing ang dalawang pagkain')
        food=next((k for k in profiles if path(k)==key),None)
        content=pair_links(en,food)+content
        partner={'patola':'169232','skyflakes':'3004'}.get(food)
        attr=f' data-partner="{partner}"' if partner else ''
        content=f'<a class="pill" id="compare-foods"{attr} style="margin-top:20px" href="{dest}">{call} →</a>'+content
    s=f"""<!doctype html>
<html lang="{lang}"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{boot}
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
{alternate}<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="{lang}_PH">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
<script defer src="/assets/title-gradient.js?v=3"></script>
{styles}{css}{custom}</head>
<body>
{frame}
<div class="food-language">{switch}</div>
<h1>{h}</h1>
<p class="hero-sub">{sub}</p>
<a class="food-link" href="{target}">{label} →</a></div>
{image}
<main class="container meals">
{content}
{tr(en_method,method)}
<section class="sources"><h2>{tr('Planning and preparation','Gabay sa pagpili at paghahanda')}</h2>
<a href="{weekly}">{tr('Weekly menu','Lingguhang menu')}</a>
<a href="{tr('/guides/ckd-friendly-recipes',recipe)}">{tr('Recipes','Mga resipe')}</a>
<a href="https://www.niddk.nih.gov/health-information/kidney-disease/kidney-failure/hemodialysis/eating-nutrition">NIDDK · Hemodialysis</a>
<a href="https://www.kidney.org/kidney-topics/potassium-your-ckd-diet">National Kidney Foundation · Potassium</a>
<a href="https://www.foodsafety.gov/blog/safe-selection-and-handling-fish-and-shellfish">FoodSafety.gov · {tr('Fish','Isda')}</a>
<p>{tr('Follow the PhilFCT or USDA links to check the source records.','Mga tala ng sustansiya mula sa PhilFCT at USDA. Gamitin ang mga link para tingnan ang pinagmulan.')}</p></section>
</main>{footer}
{script}{widgets}{appearance(en)}</body></html>
"""
    P(route[1:]+'.html').write_text(retired_plan.fix(s))

# Source ID, Filipino name, English name, measured form (tl/en), example edible grams.
# Examples illustrate weighed amounts. They are not claims about household measures.
ph[3004]=[330,10.1,None,75,596]
# PhilFCT report 3498, food D219, sponge gourd fruit (patola bunga). Per 100 g edible portion
# (the report lists 84% edible portion; never apply it again to a trimmed weight).
ph[3498]=[21,0.7,117,22,8]
ph_macros={3004:(4.2,62.9),3498:(0.1,4.3),3329:(0.1,5.1),3297:(0.2,4.2),4054:(6.4,0),
           3442:(0.2,1.9),4085:(2.1,0),4187:(3.8,0),4188:(3.5,0),3522:(0.4,4.7)}
extra=[
 (3004,'Pandesal','Pan de sal','Tinapay, timbangin ang piraso','Bread roll, weigh your own roll',30),
 (169742,'Bihon','Rice noodles','Tuyo, bago ibabad o lutuin','Dry, before soaking or cooking',50),
 (174257,'Monggo','Mung beans','Nilaga nang walang asin, walang sahog','Boiled without salt or other ingredients',80),
 (169757,'Kanin','White rice','Lutong long-grain, walang asin, hindi enriched','Cooked long-grain, unenriched, no salt',80),
 (169704,'Kanin na brown rice','Brown rice','Lutong long-grain','Cooked long-grain',80),
 (168482,'Kamote','Sweet potato','Hilaw, bago lutuin','Raw weight before cooking',100),
 (169308,'Gabi','Taro','Hilaw na laman, timbangin bago lutuin nang husto','Raw root weight, cook thoroughly before eating',75),
 (170026,'Patatas','Potato','Hilaw, kasama ang balat, bago lutuin','Raw weight with skin before cooking',100),
 (168416,'Malunggay','Moringa leaves','Hilaw na dahon, walang tangkay','Raw leaves without stems',20),
 (169975,'Repolyo','Cabbage','Hilaw, bago igisa','Raw weight before sautéing',50),
 (169228,'Talong','Eggplant','Hilaw, bago ihawin','Raw weight before grilling',100),
 (169222,'Sitaw','Yardlong beans','Hilaw, bago lutuin','Raw weight before cooking',50),
 (169260,'Okra','Okra','Hilaw, bago pakuluan','Raw weight before boiling',50),
 (169232,'Upo','Bottle gourd','Hilaw, bago igisa','Raw weight before sautéing',75),
 (168451,'Labanos','Daikon radish','Hilaw, bago ilagay sa sabaw','Raw weight before adding to soup',50),
 (170393,'Karot','Carrot','Hilaw, bago lutuin','Raw weight before cooking',50),
 (170457,'Kamatis','Tomato','Pula at hinog, hilaw','Red and ripe, raw',75),
 (168409,'Pipino','Cucumber','Hilaw, kasama ang balat','Raw with skin',50),
 (172475,'Tokwa','Firm tofu','Bago lutuin, gawa sa calcium sulfate','Uncooked, set with calcium sulfate',80),
 (171287,'Itlog','Chicken egg','Buong laman, walang balat, bago lutuin','Whole egg without shell, weighed before cooking',50),
 (175176,'Tilapia','Tilapia','Hilaw na laman, walang tinik, bago lutuin','Raw edible flesh before cooking, bones removed',85),
 (171077,'Dibdib ng manok','Chicken breast','Hilaw, walang buto o balat, bago lutuin','Raw weight before cooking, boneless and skinless',85),
 (171688,'Mansanas','Apple','Hilaw na may balat, walang ubod','Raw with skin, core removed',100),
 (169124,'Pinya','Pineapple','Sariwang laman, walang balat','Fresh flesh only',100),
 (3498,'Patola','Sponge gourd','Bunga, binalatan at hiniwa, hilaw','Fruit, peeled and sliced, raw',50),
 ('skyflakes-sg','Plain crackers','Original','Original, mula sa etiketa sa Singapore (halimbawa)','Original, Singapore label listing (worked example)',25)]
N_FOODS=len(extra)+len(records)
N_FORMS=len(extra)+sum(len(v) for v in records.values())
def ingredients():
    for k,rows in records.items():
        for i,_,w in rows:
            yield i,k.title(),forms[i],w
    for i,k,_,_,form,w in extra:
        yield i,k,form,w

def write_analyzer_data():
    data=[]
    for i,name,form,w in ingredients():
        energy,protein,potassium,phosphorus,sodium=values(i)
        fat,carb=ph_macros[i] if i in ph else branded[i]['macros'] if i in branded else (float(us[i]['fat_g']),float(us[i]['carb_g']))
        source=src(i)
        # Source comes first so comma trimming cannot erase the record identifier.
        data.append(dict(id=f'rcm{i}',name=f'{srcname(i)} {name} - {form}',group='filipino',
            aliases=[f'{srcname(i)} {name}']+(['Sky Flakes','Skyflakes'] if i=='skyflakes-sg' else []),portions={},src=f'{srcname(i)}: {form}',srcType=source.lower(),
            per100=dict(kcal=energy,protein=protein,potassium=potassium,phosphorus=phosphorus,
                        sodium=sodium,fat=fat,carb=carb)))
    assert len({r['id'] for r in data})==len(data)
    P('assets/ckd-filipino.js').write_text('// Generated by tools/nutrition/filipino/build.py. Per 100 g edible weight.\nwindow.RCM_FILIPINO_FOODS = '+json.dumps(data,ensure_ascii=False,indent=2)+';\n')

# Dedicated pages use the existing measured records, without adding database foods.
staples={
 'upo':([169232],'Bottle gourd · Calabash','potassium',
 ('Can I eat upo with CKD or high creatinine?',
  'Upo can fit a kidney meal plan. Half a cup of raw, diced upo weighs about 58 g and provides 87 mg of potassium. Your creatinine result alone cannot tell you how much upo to eat. Ask your care team whether you need to limit potassium.',
  'Is upo high in potassium compared with sitaw?',
  'At the same raw weight of 50 g, upo has 75 mg of potassium and sitaw has 120 mg. Check your own serving. A larger portion of upo can supply more potassium than a small portion of sitaw.',
  'Peel the upo, remove any tough center and cut the flesh into one-inch cubes. Weigh before cooking. Sauté with garlic and onion, then cover until tender. If you add ground meat, shrimp or fish sauce, count those separately.',
  'Adjusting meals for potassium'),
 ('Puwede ba ang upo sa may CKD o mataas na creatinine?',
  'Puwedeng isama ang upo sa pagkain. Ang kalahating tasa ng hiniwang hilaw na upo ay mga 58 g at may 87 mg ng potassium. Hindi sapat ang resulta ng creatinine para malaman ang dami ng puwede mong kainin. Itanong kung kailangan mong magbawas ng potassium.',
  'Mas mataas ba ang potassium ng upo kaysa sa sitaw?',
  'Sa tig-50 g na hilaw na gulay, may 75 mg ng potassium ang upo at 120 mg ang sitaw. Tingnan din ang dami sa plato mo. Maaaring mas marami ang potassium sa malaking bahagi ng upo kaysa sa kaunting sitaw.',
  'Balatan ang upo at alisin ang matigas na gitna kung mayroon. Hiwain nang tig-iisang pulgada at timbangin bago lutuin. Igisa sa bawang at sibuyas at takpan hanggang lumambot. Bilangin nang hiwalay ang giniling, hipon o patis na idadagdag.',
  'Pag-aangkop ng menu kung mataas ang potassium')),
 'sitaw':([169222],'Yardlong beans · String beans','potassium',
 ('Can I eat sitaw with stage 4 CKD?',
  'Sitaw may fit your plan, depending on your blood potassium and the portion you eat. Half a cup of sliced raw sitaw weighs about 45.5 g and provides about 109 mg of potassium. CKD stage alone does not set a serving limit.',
  'How much sitaw is in my share of pinakbet?',
  'If you start with 200 g of trimmed raw sitaw and divide the dish evenly among four people, enter 50 g. That share of sitaw contributes 120 mg of potassium before cooking. Count the other vegetables, meat and bagoong separately.',
  'Rinse the pods, trim both ends and slice before weighing. Cook until tender. For adobong sitaw, measure the soy sauce for the whole pan and divide its sodium among servings. Garlic and vinegar can add flavor.',
  'Planning meals when potassium is high'),
 ('Puwede ba ang sitaw sa may CKD stage 4?',
  'Depende sa potassium sa dugo at sa dami ng kakainin. Ang kalahating tasa ng hiniwang hilaw na sitaw ay mga 45.5 g at may humigit-kumulang 109 mg ng potassium. Hindi sapat ang stage ng CKD para itakda ang dami sa bawat kainan.',
  'Gaano karaming sitaw ang bahagi ko sa pinakbet?',
  'Kung 200 g ng nalinis na hilaw na sitaw ang ginamit at apat kayong pantay na maghahati, ilagay ang 50 g. May 120 mg ng potassium ang bahaging iyon bago lutuin. Bilangin din ang ibang gulay, karne at bagoong.',
  'Hugasan ang sitaw, putulin ang magkabilang dulo at hiwain bago timbangin. Lutuin hanggang lumambot. Para sa adobong sitaw, sukatin ang toyo sa buong kawali at hatiin ang sodium ayon sa dami ng kakain. Subukan ang bawang at suka bilang pampalasa.',
  'Pagpaplano ng pagkain kung mataas ang potassium')),
 'labanos':([168451],'Daikon · White radish','sinigang-mix',
 ('Can I eat labanos with kidney disease?',
  'Fresh labanos can fit a kidney meal plan. Half a cup of raw slices weighs about 58 g and provides about 132 mg of potassium and 12 mg of sodium. These values cover the root, not the leaves or pickled radish.',
  'How do I count labanos in sinigang?',
  'Weigh the slices before they go into the pot. If four people share 200 g equally, enter 50 g for your portion. Count the fish, patis and sinigang mix separately. If you limit fluids, measure the broth you drink.',
  'Wash and trim the root, peel if desired and slice evenly. Simmer until tender. For pickled labanos, use the sodium on the product label or count the salt in the brine separately. The raw radish record does not include added salt.',
  'How to calculate sodium from sinigang mix'),
 ('Puwede ba ang labanos sa may sakit sa bato?',
  'Maaaring isama ang sariwang labanos sa pagkain. Ang kalahating tasa ng hiniwang hilaw na labanos ay mga 58 g at may mga 132 mg ng potassium at 12 mg ng sodium. Para sa ugat ang bilang na ito. Iba ang dahon at atsarang labanos.',
  'Paano bibilangin ang labanos sa sinigang?',
  'Timbangin ang mga hiwa bago ilagay sa kaldero. Kung 200 g ang paghahatian nang pantay ng apat, ilagay ang 50 g para sa bahagi mo. Bilangin din ang isda, patis at sinigang mix. Kung may takda sa likido, sukatin ang sabaw na iinumin mo.',
  'Hugasan ang labanos at putulin ang magkabilang dulo. Balatan kung gusto at hiwain nang pantay. Pakuluan hanggang lumambot. Para sa atsarang labanos, tingnan ang sodium sa etiketa o bilangin nang hiwalay ang asin sa pinagbabaran. Walang dagdag na asin sa tala para sa hilaw na labanos.',
  'Pagkuwenta ng sodium sa sinigang mix')),
 'pandesal':([3004],'Pan de sal · Filipino bread roll','pandesal',
 ('Can I eat pandesal with CKD?',
  'A roll can fit your meal plan. Weigh one from your bakery first. A 30 g roll would provide about 179 mg of sodium using the Philippine reference. Your bakery’s recipe may differ.',
  'How much sodium is in two rolls?',
  'If the rolls weigh 60 g together, the estimate is about 358 mg before fillings. For packaged bread, check how many rolls the label counts as one serving. Use that label for your product. This record has no potassium value.',
  'Weigh the bread before adding fillings. Try cucumber and cooked egg if they fit your plan. Count the egg separately. Toasting changes the weight as water evaporates, so use the weight before toasting.',
  'Breakfast ideas with pandesal'),
 ('Puwede ba ang pandesal sa may CKD?',
  'Puwede kung pasok sa plano mo. Timbangin muna ang pandesal na binibili mo. Ayon sa tala ng PhilFCT, ang 30 g na pandesal ay may humigit-kumulang 179 mg ng sodium. Nag-iiba ang timpla ng bawat panaderya.',
  'Gaano karami ang sodium sa dalawang pandesal?',
  'Kung 60 g ang pinagsamang timbang, mga 358 mg ng sodium iyon bago palamanan. Kung nakapakete, tingnan kung ilang piraso ang isang serving at sundin ang etiketa ng produkto. Walang nakatalang potassium sa rekord na ito.',
  'Timbangin bago palamanan. Subukan ang pipino at nilagang itlog kung kasama sa plano mo. Bilangin nang hiwalay ang itlog. Kung itutusta ang tinapay, timbangin muna dahil nababawasan ang tubig nito sa pag-init.',
  'Mga almusal na may pandesal')),
 'bihon':([169742],'Rice noodles · Pancit bihon','pancit',
 ('Can I eat pancit bihon with CKD?',
  'Start with the dry noodles. A 50 g portion of dry rice noodles provides about 91 mg of sodium before you add soy sauce, broth or toppings. Check the package for your brand.',
  'How do I count a shared pan of pancit?',
  'For 200 g of dry bihon divided into four equal servings, enter 50 g. Weighing 50 g of cooked pancit gives a different result because the noodles absorb water. If you only know the cooked weight, ask how much dry bihon went into the pan.',
  'Weigh the noodles before soaking. Measure the soy sauce, then add chicken, cabbage and carrots. Try calamansi at the table. For the whole dish, send the full dry weight to the analyzer, add all other ingredients and set the number of servings.',
  'Pancit bihon for a packed lunch'),
 ('Puwede ba ang pancit bihon sa may CKD?',
  'Magsimula sa tuyong bihon. Ang 50 g na tuyong bihon ay may mga 91 mg ng sodium bago pa idagdag ang toyo, sabaw at sahog. Tingnan din ang etiketa ng binili mo.',
  'Paano kung pinagsasaluhan ang isang kawaling pancit?',
  'Kung 200 g ng tuyong bihon ang hinati sa apat na pantay na bahagi, ilagay ang 50 g. Iba ang 50 g ng lutong pancit dahil sumisipsip ng tubig ang bihon. Kung luto na ang binili, itanong kung gaano karaming tuyong bihon ang ginamit.',
  'Timbangin bago ibabad. Sukatin ang toyo at idagdag ang manok, repolyo at karot. Subukang pigaan ng kalamansi. Para sa buong luto, ilagay sa recipe analyzer ang kabuuang timbang ng tuyong bihon, lahat ng sahog at bilang ng paghahatian.',
  'Pancit bihon na pangbaon')),
 'monggo':([174257],'Mung beans · Munggo','menu',
 ('Can I eat monggo with CKD or on dialysis?',
  'The portion and the other ingredients matter. An 80 g serving of plain boiled mung beans provides about 5.6 g of protein, 213 mg of potassium and 79 mg of phosphorus. Ask how that fits your laboratory results and protein goal.',
  'Does a ladle of ginisang monggo count as 80 g?',
  'A ladle can hold beans, broth, vegetables and meat in different proportions. This record covers only boiled beans without salt. Weigh the cooked beans before mixing. For 320 g of cooked beans shared equally by four, enter 80 g per person.',
  'Boil the beans until soft. Sauté garlic, onion and tomato separately, then combine. Count fish sauce, tinapa or chicharon separately. If you track fluids, measure the broth you actually consume.',
  'Find monggo on the weekly menu'),
 ('Puwede ba ang monggo sa may CKD o nagda-dialysis?',
  'Depende sa dami at sahog. Ang 80 g ng nilagang monggo na walang asin ay may mga 5.6 g ng protina, 213 mg ng potassium at 79 mg ng phosphorus. Itanong kung akma ito sa resulta ng pagsusuri at kailangan mong protina.',
  'Katumbas ba ng 80 g ang isang sandok ng ginisang monggo?',
  'Iba-iba ang dami ng butil, sabaw, gulay at karne sa isang sandok. Nilagang butil lang ang nasa tala. Timbangin ang lutong monggo bago ihalo sa ginisa. Kung 320 g ang paghahatian nang pantay ng apat, ilagay ang 80 g bawat isa.',
  'Pakuluan hanggang lumambot. Igisa nang hiwalay ang bawang, sibuyas at kamatis bago ihalo. Bilangin din ang patis, tinapa o chicharon. Kung may takda sa likido, sukatin ang sabaw na iinumin mo.',
  'Monggo sa lingguhang menu')),
 'kanin':([169757,169704],'White rice · Brown rice','diabetes',
 ('White or brown rice with CKD?',
  'Compare equal cooked weights. In these records, 80 g of white rice has about 28 mg of potassium and 34 mg of phosphorus. Brown rice at the same weight has about 69 mg and 82 mg. Your lab results and carbohydrate plan help guide the choice.',
  'Can I use the weight of uncooked rice or lugaw?',
  'Use cooked rice only. Water changes the weight during cooking. For lugaw, record the ingredients used for the whole pot and divide by servings. A bowl of lugaw cannot be entered as the same weight of cooked rice.',
  'Cook plain rice, place an empty bowl on the scale and reset it to zero. Add rice and select white or brown above. Count oil, seasonings and toppings separately for sinangag. If you also eat noodles or bread, include them in your carbohydrate plan.',
  'Rice portions and diabetes'),
 ('Puting kanin o brown rice para sa may CKD?',
  'Ihambing ang magkaparehong timbang ng lutong kanin. Sa mga talang ito, ang 80 g na puting kanin ay may mga 28 mg ng potassium at 34 mg ng phosphorus. Sa 80 g na brown rice, mga 69 mg at 82 mg ang katumbas. Isaalang-alang ang resulta ng pagsusuri at takdang carbohydrates.',
  'Puwede bang gamitin ang timbang ng bigas o lugaw?',
  'Lutong kanin lang ang gamitin. Nagbabago ang timbang dahil sa tubig. Para sa lugaw, itala ang lahat ng sangkap sa kaldero at hatiin ayon sa dami ng serving. Magkaiba ang sustansiya ng magkaparehong timbang ng lugaw at kanin.',
  'Magsaing nang walang timpla. Ilagay ang mangkok sa timbangan at ibalik sa zero bago sandukan. Piliin ang puting kanin o brown rice. Sa sinangag, bilangin din ang mantika, timpla at sahog. Isama ang bihon o tinapay sa bilang ng carbohydrates kung may kasabay na ganito.',
  'Dami ng kanin kung may diabetes'))}
# Phase 21 (Dec 19 2026): patola (PhilFCT 3498) and plain crackers (label worked example).
staples['patola']=([3498],'Sponge gourd · Luffa · Patola bunga','potassium',
 ('Can I eat patola with CKD?',
  'A 50 g portion of trimmed patola provides about 59 mg of potassium. Whether that portion fits depends on your blood potassium and your care team’s plan. For misua with patola, count the noodles, broth and seasonings separately.',
  'How do I count my share of a pot of patola?',
  'Weigh the patola after peeling and slicing, before it goes into the pot. If four people share 200 g of trimmed patola equally, enter 50 g. That share has about 59 mg of potassium. Broth cubes and patis add sodium that the fruit does not have, so count them separately. This record covers raw patola fruit, not upo or other gourds.',
  'Peel the skin and ridges, trim the ends and slice into rounds. Weigh before cooking. Sauté garlic and onion, add water and the patola, then simmer until soft. Measure any patis and count it separately. Patola does not lower creatinine. It is a vegetable to count like any other.',
  'Planning meals when potassium is high'),
 ('Puwede ba ang patola sa may CKD?',
  'Ang 50 g ng patolang binalatan at hiniwa ay may humigit-kumulang 59 mg ng potassium. Ang daming angkop sa iyo ay depende sa potassium sa dugo mo at sa payo ng iyong doktor o dietitian. Sa misua na may patola, isama rin sa kuwenta ang misua, sabaw at mga pampalasa.',
  'Paano bibilangin ang bahagi ko sa isang kaldero ng patola?',
  'Timbangin ang patola pagkatapos balatan at hiwain, bago ilagay sa kaldero. Kung 200 g ng nalinis na patola ang paghahatian nang pantay ng apat, ilagay ang 50 g. May mga 59 mg ng potassium ang bahaging iyon. Ang sodium mula sa pampalasang cube at patis ay hindi galing sa patola, kaya bilangin ito nang hiwalay. Para sa hilaw na bunga ng patola ang talang ito, hindi para sa upo o ibang gulay.',
  'Balatan ang patola, putulin ang mga dulo at hiwain nang pabilog. Timbangin bago lutuin. Igisa ang bawang at sibuyas, idagdag ang tubig at patola at pakuluan hanggang lumambot. Sukatin ang patis at bilangin nang hiwalay. Hindi nagpapababa ng creatinine ang patola. Bilangin ito gaya ng ibang gulay.',
  'Pagpaplano ng pagkain kung mataas ang potassium'))
staples['skyflakes']=(['skyflakes-sg'],'Plain crackers · Crackers · Biskwit','sinigang-mix',
 ('Can I eat plain crackers with CKD?',
  'Check the sodium per serving on your pack. In the Singapore listing for Original, 25 g contains 170 mg of sodium. Two servings provide 340 mg before toppings. Compare that amount with your own sodium allowance.',
  'Are these Philippine label values?',
  'Not yet. These numbers come from a Singapore retail listing for one popular brand\'s Original crackers and serve as a worked example. Philippine packs and the Fit, flavored and sandwich products can differ. The listing gives no potassium or phosphorus, so those show as not reported. That does not mean zero. Use the label on the pack you buy.',
  'Weigh the crackers instead of counting pieces, because piece weight varies. Start from the 25 g serving on the label. Count toppings such as cheese, peanut butter or sardines separately. Even unsalted crackers can contain sodium, so compare labels for the amount you plan to eat.',
  'Reading sodium on a package label'),
 ('Puwede ba ang crackers sa may sakit sa bato?',
  'Tingnan ang sodium sa bawat serving sa pakete mo. Ayon sa tala ng FairPrice sa Singapore, ang 25 g ng Original crackers ng isang kilalang brand ay may 170 mg ng sodium. Sa dalawang serving, 340 mg na iyon bago pa idagdag ang palaman. Ihambing ito sa dami ng sodium na itinakda para sa iyo.',
  'Galing ba sa etiketa sa Pilipinas ang mga bilang na ito?',
  'Hindi pa. Mula ito sa listahan ng FairPrice sa Singapore para sa Original crackers ng isang kilalang brand at halimbawa lamang. Maaaring iba ang pakete sa Pilipinas, pati ang Fit, may lasa at sandwich na crackers. Walang nakasulat na potassium o phosphorus sa listahan kaya “Walang datos” ang lumalabas. Hindi ito zero. Sundin ang etiketa ng binili mo.',
  'Timbangin ang crackers sa halip na bilangin ang piraso dahil nag-iiba ang bigat. Magsimula sa 25 g na serving sa etiketa. Bilangin nang hiwalay ang palaman gaya ng keso, peanut butter o sardinas. Kahit walang asin ang crackers, maaaring may sodium pa rin, kaya ihambing ang etiketa ayon sa dami ng kakainin mo.',
  'Pagbasa ng sodium sa etiketa'))
profiles=dict(records)
profile_aliases=dict(zip(records,aliases))
by_id={row[0]:row for row in extra}
profile_for={}
for slug,(ids,alias,fragment,en_text,tl_text) in staples.items():
    routes[path(slug)]='/guides/'+('rice' if slug=='kanin' else slug)+'-ckd'
    profiles[slug]=[]
    profile_aliases[slug]=alias
    english[slug]=en_text
    copy[slug]=(*tl_text[:-1],plan+'#'+fragment,tl_text[-1])
    for ident in ids:
        _,food,_,tl_form,en_form,weight=by_id[ident]
        prefix=('Puting kanin' if ident==169757 else 'Brown rice')+' · ' if slug=='kanin' else ''
        profiles[slug].append((ident,prefix+tl_form,weight))
        forms[ident]=('White rice · ' if ident==169757 else 'Brown rice · ' if ident==169704 else '')+en_form
        profile_for[ident]=slug

def more_foods(en):
    cards=''
    for i,k,name,tl,eng,w in extra:
        form=eng if en else tl
        rows=''
        for g in dict.fromkeys((100,w)):
            cells=''.join(f'<td data-value="{n}">{fmt(n,g)}</td>' if n is not None else '<td>—</td>' for n in values(i))
            rows+=f'<tr data-record="{i}" data-weight="{g}"><th scope="row">{g} g</th>{cells}</tr>'
        guide=''
        if i in profile_for:
            url=path(profile_for[i])
            label='Read the guide' if en else 'Basahin ang gabay'
            guide=f'<a class="pill" href="{routes[url] if en else url}">{label} →</a>'
        action='Calculate another weight' if en else 'Kuwentahin sa ibang timbang'
        cards+=f"""<article data-food="{k} {name} {form} {profile_aliases.get(profile_for.get(i),'')}" id="food-{i}"><h2>{k}</h2><p>{name} · {form} · <a href="{link(i)}">{srcname(i)}</a></p>
<div class="scroll" role="region" tabindex="0" aria-label="{k}"><table><thead><tr><th scope="col">{'Weight' if en else 'Timbang'}</th><th>kcal</th><th>{'Protein' if en else 'Protina'} (g)</th><th>Potassium (mg)</th><th>Phosphorus (mg)</th><th>Sodium (mg)</th></tr></thead><tbody>{rows}</tbody></table></div>
<a hidden class="pill choose" href="#sukat-ko" data-record="{i}">{action} →</a>{guide}</article>
"""
    return cards

# Kidney Kitchen recipes that cook with this food (map written by tools/kitchen/seo_kitchen.py; Phase 26, Dec 20 2026)
_KK=P('tools/kitchen/food_recipes.json')
KITCHEN=json.loads(_KK.read_text()) if _KK.exists() else {}
def kitchen_card(k,en):
    items=KITCHEN.get(k) or []
    if not items:return ''
    lis=''.join(f'<li><a href="{(tl or en_url) if not en else en_url}">{html.escape(t_en if en or not tl else t_tl)}</a></li>' for en_url,t_en,tl,t_tl in items)
    head='Cook it in Kidney Kitchen' if en else 'Lutuin sa Kidney Kitchen'
    lead=('Step-by-step recipes that use this food, with a Nutrition Facts label for each plate.' if en else 'Mga resipe na may ganitong sangkap, sunod-sunod ang pagluluto at may Nutrition Facts label bawat plato.')
    return f'\n<article><h2>{head}</h2><p>{lead}</p><ul>{lis}</ul></article>'

def build(en):
    def tr(a,b):return a if en else b
    def page_url(k):return tr(routes[path(k)],path(k))
    directory=tr(routes[catalog],catalog)
    warning=tr(en_note,note)
    cards=''
    for k,recs in profiles.items():
        alias=profile_aliases[k]
        name=nm(k)
        q,answer,q2,more,prep,dest,anchor=copy[k]
        if en:
            q,answer,q2,more,prep,anchor=english[k]
            if dest.startswith(plan):dest=dest.replace(plan,routes[plan],1)
        if k in records:
            cards+=f"""<article data-food="{name} {alias}"><h2><a href="{page_url(k)}">{name}</a></h2>
<p>{alias}</p>{nutrient_table(k,False,en)}
<a class="pill" href="{page_url(k)}#sukat-ko">{tr('Calculate your portion of','Kuwentahin ang dami ng')} {k} →</a></article>
"""
        related=''.join(f'<a class="pill" href="{page_url(x)}">{nm(x)}</a>' for x in profiles if x!=k)
        content=f"""<section id="sukat-ko"><h2>{tr('What is in your portion?','Gaano karami ang nasa plato mo?')}</h2>
<p>{alias} · {tr('Weights are examples. Count other ingredients separately for a complete dish.','Ang mga timbang sa ibaba ay halimbawa lang. Para sa buong putahe, bilangin din ang ibang sangkap.')}</p>
<div id="calc" hidden><div><label for="forms">{tr('Choose preparation and source for','Piliin ang anyo at pinagmulan ng datos para sa')} {k}</label><select id="forms"></select></div>
<div class="bar"><label for="grams">{tr('Weight in grams','Timbang sa gramo')}</label><input required type="number" id="grams" min="0.5" max="1000" step="0.5" value="{recs[0][2]}"></div><p id="result" role="status"></p></div>
{warning}{nutrient_table(k,True,en)}
<a href="#sukat">{tr('How are these values calculated?','Paano kinuwenta ang mga halaga?')}</a></section>
<div class="cards"><article><h2>{q2}</h2><p>{more}</p></article>
<article><h2>{tr('How to prepare','Paano ihanda ang')} {k}{tr('','?')}</h2><p>{prep}</p><a href="{dest}">{anchor} →</a></article>{kitchen_card(k,en)}</div>
<section><h2>{tr('Compare other foods','Ihambing sa ibang pagkain')}</h2>{related}<p><a href="{directory}">{tr('See all records per 100 g','Tingnan ang lahat ng tala sa bawat 100 g')}</a></p></section>"""
        title=tr(f'{name} ({alias.split(" · ")[0]}) for CKD | Potassium, phosphorus and sodium',f'{name} para sa CKD: potassium, phosphorus at sodium')
        desc=q+' '+tr('Compare protein, potassium, phosphorus and sodium by weight and preparation.','Tingnan ang protina, potassium, phosphorus at sodium ayon sa timbang at paraan ng paghahanda.')
        if k in staples:
            if en and k=='kanin':
                content=content.replace('How to prepare kanin','How to measure cooked rice').replace('source for kanin','source for rice')
            if k=='skyflakes':
                for a,b in [('How to fit plain crackers into a meal','How to fit plain crackers into a meal'),('Paano isasama ang crackers sa pagkain?','Paano isasama ang crackers sa pagkain?'),
                            ('source for skyflakes','source for plain crackers'),('pinagmulan ng datos para sa crackers','pinagmulan ng datos para sa crackers')]:
                    content=content.replace(a,b)
            title,desc={
                'patola':tr(('Is patola good for CKD? | Potassium in sponge gourd per serving','Can you eat patola with CKD or high creatinine? See potassium in a weighed 50 g portion, count misua and broth separately and compare with upo.'),('Patola sa CKD | Potassium sa bawat serving','Puwede ba ang patola sa may CKD o mataas na creatinine? Tingnan ang potassium sa 50 g na patola at ihambing ito sa upo.')),
                'skyflakes':tr(('Plain crackers and CKD | Sodium per serving and label check','Are plain crackers good for kidney patients? Check sodium in a 25 g serving, see what two servings add up to and compare with your own pack label.'),('Crackers sa may sakit sa bato | Sodium bawat serving','Puwede ba ang crackers sa may sakit sa bato? Tingnan ang sodium sa 25 g na serving at sa dalawang serving, at ihambing sa etiketa ng pakete mo.')),
                'upo':tr(('Upo for CKD | Bottle gourd, potassium and high creatinine','Check potassium in half a cup of upo, compare it with sitaw and calculate nutrients for your portion before cooking.'),('Upo sa CKD | Potassium at mataas na creatinine','Puwede ba ang upo kung mataas ang creatinine? Tingnan ang potassium sa kalahating tasa at ihambing ang upo sa sitaw.')),
                'sitaw':tr(('Sitaw for CKD | Potassium in yardlong beans and pinakbet','Can you eat sitaw with stage 4 CKD? Estimate potassium per serving and work out your share of a pan of pinakbet.'),('Sitaw sa CKD stage 4 | Potassium at sukat sa pinakbet','Tingnan ang potassium ng sitaw sa kalahating tasa at kuwentahin ang bahagi mo sa pinakbet o adobong sitaw.')),
                'labanos':tr(('Labanos for CKD | Potassium and sodium in daikon radish','Compare fresh and pickled labanos, calculate potassium for your portion and count sodium from sinigang seasonings.'),('Labanos sa CKD | Potassium at sodium sa sinigang','Puwede ba ang labanos sa may sakit sa bato? Sukatin ang labanos sa sinigang at alamin kung paano isasama ang sodium sa timpla.')),
                'pandesal':tr(('Pandesal and CKD | Sodium per roll and serving calculator','Weigh your pandesal, estimate sodium for one or two rolls and compare with the package label.'),('Pandesal sa CKD | Gaano karami ang sodium bawat piraso?', 'Timbangin ang pandesal at kuwentahin ang sodium sa isa o dalawang piraso. Tingnan kung paano babasahin ang etiketa.')),
                'bihon':tr(('Pancit bihon and CKD | Dry noodle portions and sodium','Calculate nutrients for dry bihon, divide a shared pan into servings and account for sauces and toppings.'),('Pancit bihon sa CKD | Sukat ng tuyong bihon at sodium','Kuwentahin ang sodium sa tuyong bihon at hatiin ang nilutong pancit ayon sa dami ng kakain.')),
                'monggo':tr(('Monggo and CKD | Potassium and protein in boiled mung beans','Calculate potassium, protein and phosphorus for cooked mung beans and account for broth and other ingredients.'),('Monggo sa CKD | Potassium at protina sa nilagang monggo','Tingnan ang potassium, protina at phosphorus sa nilagang monggo at kung paano bibilangin ang sabaw at sahog.')),
                'kanin':tr(('White vs brown rice for CKD | Compare cooked portions','Compare potassium and phosphorus in equal portions of cooked white and brown rice. Learn how to measure rice for a meal.'),('Puting kanin o brown rice sa CKD? | Potassium at phosphorus','Ihambing ang potassium at phosphorus ng puting kanin at brown rice ayon sa timbang pagkatapos isaing.'))
            }[k]
        render(path(k),en,title,desc,q,answer,content,{'citation':[link(i) for i,_,_ in recs],'isPartOf':{'@type':'CollectionPage','url':site+directory}})
    cards+=more_foods(en)
    choices=''.join(f'<option value="{i}" data-grams="{w}">{nm(k)} · {forms[i] if en else form} · {src(i)}</option>' for k,recs in records.items() for i,form,w in recs)
    choices+=''.join(f'<option value="{i}" data-grams="{w}">{name} · {form if en else tl}</option>' for i,name,_,tl,form,w in extra)
    content=f"""<section><div class="bar" hidden><label for="search">{tr('Find a food','Maghanap ng pagkain')}</label><input id="search" type="search" placeholder="{tr('Try sayote or milkfish','Hal. sayote o milkfish')}"></div>
<p id="none" hidden>{tr('No match. Clear the search to see all {N_FOODS} foods.','Walang tumugma. Burahin ang hinahanap para makita ang {N_FOODS} pagkain.')}</p>{warning}
<div id="sukat-ko"><div id="calc" hidden><div><label for="forms">{tr('Food and preparation','Pagkain at paghahanda')}</label><select id="forms">{choices}</select></div>
<div class="bar"><label for="grams">{tr('Weight in grams','Timbang sa gramo')}</label><input required type="number" id="grams" min="0.5" max="1000" step="0.5" value="{records["sayote"][0][2]}"></div><p id="result" role="status"></p></div></div>
<p>{tr('Open a food profile for more cooking tips. For pancit, the bihon record covers dry noodles only. Use the package label for sinigang mix.','Buksan ang pahina ng pagkain para sa mga tip sa pagluluto. Tuyong bihon lang ang kasama sa tala para sa pancit. Tingnan ang etiketa para sa sinigang mix.')}</p><div class="catalog">{cards}</div></section>"""
    render(catalog,en,tr('Filipino Food Database for CKD | Nutrients and serving sizes','Pagkaing Pinoy para sa CKD | Sustansiya at sukat'),
        tr(f'Compare potassium, phosphorus, sodium and protein in {N_FOODS} Filipino foods including sayote, bangus and pandesal. Calculate nutrients for your portion.',f'Ihambing ang potassium, phosphorus, sodium at protina sa {N_FOODS} pagkain gaya ng sayote, bangus at pandesal. Piliin ang pagkain at ilagay ang timbang.'),
        tr('What’s in my Filipino food?','Ano ang nasa pagkain ko?'),
        tr(f'Compare {N_FOODS} Filipino foods per 100 g. Select a food to calculate nutrients for your portion and see how to prepare it.',f'Ihambing ang {N_FOODS} pagkain sa bawat 100 g. Pindutin ang pangalan ng pagkain para makuwenta ang sustansiya sa sarili mong bahagi at makita ang paraan ng pagluluto.'),
        content,{'hasPart':[{'@type':'MedicalWebPage','url':site+page_url(k),'name':tr(english,copy)[k][0]} for k in profiles]})

WIDGETS='<script src="../assets/guide-rail.fda2183cea.js" defer></script>\n<script src="../assets/symptom-widget.62e7577fca.js" defer></script>\n'
def tl_widgets():
    """Add the side rail + Symptom Check tags to the existing /tl/ food pages without a full rebuild (a full run
    also refreshes Kitchen cards and labels that other work owns). Idempotent; render() writes the same tags."""
    for f in sorted(P('tl').glob('*.html')):
        s=f.read_text()
        if 'RCM_FILIPINO' not in s and 'compare-foods' not in s and 'food-language' not in s:continue
        if 'guide-rail.' in s:continue
        i=s.rindex('</body>');f.write_text(s[:i]+WIDGETS+s[i:]);print('widgets',f)

if __name__=='__main__' and sys.argv[1:]==['--tl-widgets']:
    tl_widgets();sys.exit()
if __name__=='__main__':
    write_analyzer_data()
    for language in ('tl','en'):
        build(language=='en')
        comparison(language=='en')
        for slug in pairs:
            comparison(language=='en',slug)
