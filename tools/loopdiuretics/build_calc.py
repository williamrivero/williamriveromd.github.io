#!/usr/bin/env python3
"""Build guides/calc-loop-diuretic-response.html (Loop Diuretic Response: Spot Urine Sodium).

Shell: guides/calc-anca-renal-risk.html (MDCalc-style calculator template).
Equation and thresholds: Testani et al., Circ Heart Fail 2016 (R25 in tools/loopdiuretics/refs.json),
external validation Rao et al., JACC 2021 (R26). ESC response thresholds and next steps quoted from
the 2026 ESC heart failure guidelines (R10). eGFR by CKD-EPI 2021 (Inker et al., NEJM 2021), shown and
overridable; the source studies used CKD-EPI 2009. After building, run tools/loopdiuretics/pipeline_calc.sh.
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TPL = os.path.join(ROOT, "guides", "calc-anca-renal-risk.html")
OUT = os.path.join(ROOT, "guides", "calc-loop-diuretic-response.html")
SLUG = "calc-loop-diuretic-response"
CANON = "https://renalcarematters.com/guides/" + SLUG
TITLE = "Loop Diuretic Response Calculator: Spot Urine Sodium and Predicted Natriuresis"
DESC = ("Predict the 6-hour sodium output after an intravenous loop diuretic from a spot urine sample (Testani natriuretic "
        "response prediction equation), and check the 2026 ESC thresholds: urine sodium of at least 70 mmol/L at 2 hours or "
        "urine output of at least 100 mL/h.")
KEYWORDS = ("loop diuretic response calculator, spot urine sodium, natriuresis prediction equation, Testani equation, "
            "diuretic resistance, natriuresis-guided diuretic therapy, ESC 2026 decongestion, urine sodium 70 mmol/L, "
            "furosemide response, acute decompensated heart failure")

MAIN = r"""<section class="hero">
<div class="container">
<div class="hero-tag">Nephrology · Cardiology · Clinical Tool</div>
<h1>Loop Diuretic Response: <em>Spot Urine Sodium</em></h1>
<p class="hero-sub">Is the dose working? Enter a spot urine sample taken about 2 hours after an intravenous loop diuretic to predict the sodium the dose will remove over 6 hours, and check the 2026 European Society of Cardiology (ESC) response thresholds.</p>
<div class="hero-meta"></div>
<p style="margin:14px 0 0;font-size:.9rem;"><a href="calculators.html" class="hero-xlink">← All calculators &amp; tools</a> &nbsp;·&nbsp; <a href="loop-diuretics.html" class="hero-xlink">Loop diuretics guide →</a></p>
</div>
</section>
<nav class="nav-strip">
<div class="nav-pills">
<a class="nav-pill" href="#instructions">Instructions</a>
<a class="nav-pill" href="#when">When to Use</a>
<a class="nav-pill" href="#pearls">Pearls &amp; Pitfalls</a>
<a class="nav-pill" href="#calculator">Calculator</a>
<a class="nav-pill" href="#nextsteps">Next Steps</a>
<a class="nav-pill" href="#evidence">Evidence</a>
</div>
</nav>
<main class="container">

<div class="mdc-instructions" id="instructions"><span class="mdc-instr-label">Instructions</span>
<ol style="margin:0 0 8px 1.1em;padding:0;line-height:1.8;">
<li>Give the intravenous (IV) loop diuretic with the bladder emptied. About 2 hours later, collect a spot urine with a complete void.</li>
<li>Enter age, sex, height and weight, serum creatinine, and the spot urine creatinine and sodium. Use the same unit for both creatinine values.</li>
<li>Optionally enter the urine volume passed over the first 6 hours, or a measured estimated glomerular filtration rate (eGFR) to replace the computed one.</li>
</ol>
<p style="font-size:.92rem;color:var(--text-muted);">All computation runs in your browser; no values are stored or transmitted.</p>
</div>

<details class="mdc-acc" id="when">
<summary>When to Use</summary>
<div class="mdc-acc-body">
<p>Use it during IV loop diuretic therapy for fluid overload, especially decompensated heart failure, to judge the response within hours instead of waiting for tomorrow's weight. The natriuretic response prediction equation was derived from physiology and validated against supervised 6-hour urine collections after IV bumetanide in 50 patients with heart failure, then in 638 loop diuretic administrations.</p>
<div class="alert alert-amber"><div class="alert-icon">⚠️</div><div class="alert-body"><h4>What it does not do</h4>
<p>It is not validated after oral doses, in chronic kidney disease (CKD) without heart failure, in nephrotic syndrome, in cirrhosis, or in patients on dialysis. It estimates the response to one dose; it does not prescribe the next one.</p></div></div>
</div>
</details>

<details class="mdc-acc" id="pearls">
<summary>Pearls &amp; Pitfalls</summary>
<div class="mdc-acc-body">
<div class="alert alert-green"><div class="alert-icon">💡</div><div class="alert-body"><h4>Concentration and output are different questions</h4>
<p>The urine sodium concentration answers the ESC question quickly. The prediction equation adds urine flow (from eGFR and the creatinine ratio), so it estimates how much sodium the dose actually removes. A patient can have a modest concentration but a large output, or the reverse.</p></div></div>
<div class="alert alert-teal"><div class="alert-icon">🔬</div><div class="alert-body"><h4>Why 50 mmol is "poor"</h4>
<p>A hospital diet carries about 130 mmol of sodium a day. A dose that removes less than 50 mmol, given twice a day, cannot keep up, so the patient stays in positive sodium balance.</p></div></div>
<div class="alert alert-red"><div class="alert-icon">🚫</div><div class="alert-body"><h4>Pitfall</h4>
<p>An incomplete void, a sample taken much earlier or later than 2 hours, or a urinary catheter that was not emptied before the dose all distort the result. Repeat the sample before escalating on a surprising value.</p></div></div>
</div>
</details>

<section class="section" id="calculator">
<div class="section-tag">Interactive Tool</div>
<h2>Loop Diuretic Response Calculator</h2>
<div class="calc-wrap">
  <div class="unit-toggle-wrap"><span class="ut-label">Creatinine units</span>
    <div class="unit-toggle"><button type="button" class="unit-btn active" id="ldr-cbtn-mg" onclick="ldrUnit('mg')">mg/dL</button><button type="button" class="unit-btn" id="ldr-cbtn-si" onclick="ldrUnit('si')">µmol/L</button></div>
  </div>
  <div class="calc-grid">
    <div class="calc-field"><label for="ldr-age">Age (years)</label><input type="number" id="ldr-age" min="18" max="110" step="1" placeholder="e.g. 68" oninput="calcLDR()"></div>
    <div class="calc-field"><label for="ldr-sex">Sex</label><select id="ldr-sex" onchange="calcLDR()"><option value="m">Male</option><option value="f">Female</option></select></div>
    <div class="calc-field"><label for="ldr-height">Height (cm)</label><input type="number" id="ldr-height" min="100" max="230" step="1" placeholder="e.g. 165" oninput="calcLDR()"></div>
    <div class="calc-field"><label for="ldr-weight">Weight (kg)</label><input type="number" id="ldr-weight" min="25" max="300" step="0.1" placeholder="e.g. 78" oninput="calcLDR()"><div class="field-hint">Ideal body weight replaces it for body surface area when body mass index is above 40, as in the source study.</div></div>
  </div>
  <div class="calc-grid">
    <div class="calc-field"><label for="ldr-scr">Serum creatinine (<span class="ldr-cu">mg/dL</span>)</label><input type="number" id="ldr-scr" min="0.1" step="0.01" placeholder="e.g. 2.6" oninput="calcLDR()"></div>
    <div class="calc-field"><label for="ldr-ucr">Spot urine creatinine (<span class="ldr-cu">mg/dL</span>)</label><input type="number" id="ldr-ucr" min="1" step="0.1" placeholder="e.g. 52" oninput="calcLDR()"><div class="field-hint">From the sample taken about 2 hours after the dose.</div></div>
    <div class="calc-field"><label for="ldr-una">Spot urine sodium (mmol/L)</label><input type="number" id="ldr-una" min="0" max="250" step="1" placeholder="e.g. 48" oninput="calcLDR()"></div>
    <div class="calc-field"><label for="ldr-time">Sample timing</label><select id="ldr-time" onchange="calcLDR()"><option value="2">About 2 hours after the dose</option><option value="1">About 1 hour after the dose</option></select><div class="field-hint">The 2-hour sample was the more accurate in the derivation study.</div></div>
  </div>
  <div class="calc-grid">
    <div class="calc-field"><label for="ldr-egfr">eGFR override (optional, mL/min/1.73 m²)</label><input type="number" id="ldr-egfr" min="1" max="200" step="1" placeholder="computed by CKD-EPI 2021" oninput="calcLDR()"></div>
    <div class="calc-field"><label for="ldr-uo">Urine output over the first 6 hours (optional, mL)</label><input type="number" id="ldr-uo" min="0" max="10000" step="10" placeholder="optional" oninput="calcLDR()"></div>
  </div>
  <div class="calc-result-box" id="ldr-result">
    <div class="calc-metrics-row">
      <div class="calc-metric-card"><div class="cmv" id="ldr-na">—</div><div class="cml">Predicted 6-hour sodium output</div><div class="cmt">mmol</div></div>
      <div class="calc-metric-card"><div class="cmv" id="ldr-cat" style="font-size:20px;line-height:1.3;">—</div><div class="cml">Natriuretic response</div><div class="cmt">Testani 2016 thresholds</div></div>
      <div class="calc-metric-card"><div class="cmv" id="ldr-esc" style="font-size:20px;line-height:1.3;">—</div><div class="cml">ESC 2026 check</div><div class="cmt">urine sodium ≥70 mmol/L</div></div>
    </div>
    <div class="calc-verdict-text" id="ldr-verdict">Enter the values above.</div>
    <div id="ldr-out" style="margin-top:12px;font-size:14px;line-height:1.65;"></div>
    <p class="calc-disclaimer">⚕ Equation: Testani et al., Circ Heart Fail 2016; validation: Rao et al., J Am Coll Cardiol 2021. Thresholds and next steps: 2026 ESC heart failure guidelines. eGFR: this calculator uses the CKD-EPI 2021 equation; the source studies used CKD-EPI 2009, and the result panel shows both (see "Which eGFR equation" under Evidence &amp; Sources). For licensed clinicians; not a dosing order.</p>
  </div>
</div>
</section>

<details class="mdc-acc" id="nextsteps">
<summary>Next Steps</summary>
<div class="mdc-acc-body">
<p>The 2026 ESC heart failure guidelines (stepped algorithm, quoted):</p>
<ul style="margin:8px 0 0 1.1em;padding:0;line-height:1.8;">
<li><strong>Starting dose:</strong> diuretic-naive patients "usually respond well to 40 mg of i.v. furosemide or equivalent"; on chronic oral therapy, "i.v. doses of two times the patient's usual oral diuretic dose should be considered."</li>
<li><strong>Adequate response:</strong> urine sodium of at least 70 mmol/L at 2 hours or urine output of at least 100 mL/h during the first 6 hours. Continue and reassess.</li>
<li><strong>Insufficient response:</strong> "the loop diuretic i.v. dose can be doubled and/or a non-loop diuretic added": acetazolamide 500 mg IV once daily, or hydrochlorothiazide 25, 50 or 100 mg daily for eGFR above 50, 20 to 50, or below 20 mL/min/1.73 m²; acetazolamide "might be preferable in more advanced CKD" (Class IIa, Level B1). Reassess after another 2 to 6 hours.</li>
<li><strong>Ceiling:</strong> the highest daily IV dose is generally furosemide 600 mg, up to 1,000 mg in severely impaired kidney function.</li>
<li>Look for the cause of a poor response: sodium intake, missed doses, nonsteroidal anti-inflammatory drugs (NSAIDs), low delivery in CKD. See the <a href="loop-diuretics.html#md-resist" style="color:var(--teal);font-weight:600;">loop diuretics guide</a>.</li>
</ul>
</div>
</details>

<details class="mdc-acc" id="evidence">
<summary>Evidence &amp; Sources</summary>
<div class="mdc-acc-body">
<h3 class="mdc-sub">The equation (Testani et al., 2016)</h3>
<p>Predicted sodium output (mmol) = eGFR × (BSA ÷ 1.73) × (serum creatinine ÷ urine creatinine) × 60 min × 2.5 h × (urine sodium ÷ 1,000)</p>
<p>Predicted urine output (mL) = eGFR × (BSA ÷ 1.73) × (serum creatinine ÷ urine creatinine) × 60 min × 2.5 h</p>
<p>BSA, body surface area by Du Bois; in body mass index above 40, ideal body weight (Robinson) is used for BSA. The 2.5-hour constant was chosen before the study; a data-driven 3.25 hours fit better in the derivation cohort but needs validation, so the calculator shows it for information only.</p>
<table class="lab-table"><thead><tr><th>Study</th><th>Population</th><th>Result</th></tr></thead><tbody>
<tr><td>Testani et al., 2016</td><td>50 patients with heart failure, IV bumetanide, supervised 6-hour collections</td><td>r = 0.91 with measured sodium output; AUC 0.95 for output below 50 mmol (2-hour sample)</td></tr>
<tr><td>Rao et al., 2021</td><td>638 loop diuretic administrations; nurse-driven pathway in 161 patients</td><td>AUC 0.90 or higher for poor, suboptimal and excellent response; daily urine output 1.8 to 3.0 L after the pathway (pre–post)</td></tr>
</tbody></table>
<h3 class="mdc-sub">Which eGFR equation (stated openly)</h3>
<p>This calculator computes eGFR with the <strong>CKD-EPI 2021</strong> creatinine equation, the race-free equation the site uses everywhere. The equation studies behind this tool (Testani et al., 2016; Rao et al., 2021) used the older <strong>CKD-EPI 2009</strong> equation. The two differ in three ways:</p>
<ul style="margin:8px 0 0 1.1em;padding:0;line-height:1.7;">
<li><strong>Race.</strong> The 2009 equation multiplied eGFR by 1.159 for Black patients. The 2021 equation was refitted without race, because race is a social, not a biologic, construct (Inker et al., 2021).</li>
<li><strong>Coefficients.</strong> 2009: 141 × min(SCr/κ, 1)<sup>α</sup> × max(SCr/κ, 1)<sup>−1.209</sup> × 0.993<sup>age</sup> (× 1.018 if female), with α −0.329 (female) or −0.411 (male). 2021: 142 × min(SCr/κ, 1)<sup>α</sup> × max(SCr/κ, 1)<sup>−1.200</sup> × 0.9938<sup>age</sup> (× 1.012 if female), with α −0.241 or −0.302. κ is 0.7 (female) or 0.9 (male) in both.</li>
<li><strong>What it means for a non-Black patient, including most Filipino patients.</strong> In the validation data, the 2009 equation overestimated measured GFR in non-Black participants by a median of 0.5 mL/min/1.73 m², and the 2021 equation by a median of 3.9 (Inker et al., 2021). So the 2021 value usually reads a few points higher.</li>
</ul>
<p>Why it matters here: the predicted sodium output is directly proportional to eGFR, so a 10% higher eGFR gives a 10% higher prediction. At low eGFR a few points can be a large fraction (4 mL/min/1.73 m² is about 15% at an eGFR of 26). The result panel therefore shows the prediction with both equations, and you can enter a measured or reported eGFR to override the computed value. The response categories were derived with the 2009 equation; when the two equations put a patient in different categories, read the result as borderline.</p>
<h3 class="mdc-sub">Response categories (Testani et al., 2016)</h3>
<table class="lab-table"><thead><tr><th>Predicted 6-hour sodium output</th><th>Category</th></tr></thead><tbody>
<tr><td>Below 50 mmol</td><td>Poor</td></tr><tr><td>50 to 99 mmol</td><td>Suboptimal</td></tr><tr><td>100 to 150 mmol</td><td>Adequate</td></tr><tr><td>Above 150 mmol</td><td>Excellent</td></tr>
</tbody></table>
<h3 class="mdc-sub">Guideline position</h3>
<p>Urinary sodium-guided diuretic therapy "may be considered during the first days of treatment" (ESC 2026, Class IIb, Level B1). In the PUSH-AHF trial (310 patients) it raised 24-hour natriuresis from 345 to 409 mmol without changing death or heart failure rehospitalization (31% in both arms).</p>
</div>
</details>

<div class="disclaimer"><strong>Important:</strong> This calculator is an educational aid for licensed clinicians. It estimates the response to a single IV loop diuretic dose from published equations and thresholds; it does not replace clinical assessment of congestion, blood pressure, electrolytes and kidney function.</div>

</main>"""

JS = r"""<script>
/* Loop Diuretic Response. Equation: Testani et al., Circ Heart Fail 2016. Thresholds: ESC 2026. eGFR: CKD-EPI 2021. */
var LDR_SI=false;
function ldrUnit(u){
  var si=(u==='si'); if(si===LDR_SI)return;
  var f=si?88.4:1/88.4;
  ['ldr-scr','ldr-ucr'].forEach(function(id){var e=document.getElementById(id);var v=parseFloat(e.value);if(!isNaN(v))e.value=si?(v*f).toFixed(0):(v*f).toFixed(2);});
  LDR_SI=si;
  document.getElementById('ldr-cbtn-mg').classList.toggle('active',!si);
  document.getElementById('ldr-cbtn-si').classList.toggle('active',si);
  Array.prototype.forEach.call(document.querySelectorAll('.ldr-cu'),function(s){s.textContent=si?'µmol/L':'mg/dL';});
  calcLDR();
}
function ldrEgfr(scrMg,age,female){
  var k=female?0.7:0.9,a=female?-0.241:-0.302;
  return 142*Math.pow(Math.min(scrMg/k,1),a)*Math.pow(Math.max(scrMg/k,1),-1.200)*Math.pow(0.9938,age)*(female?1.012:1);
}
/* CKD-EPI 2009 creatinine equation as it applies to non-Black patients (race factor 1), for comparison only */
function ldrEgfr09(scrMg,age,female){
  var k=female?0.7:0.9,a=female?-0.329:-0.411;
  return 141*Math.pow(Math.min(scrMg/k,1),a)*Math.pow(Math.max(scrMg/k,1),-1.209)*Math.pow(0.993,age)*(female?1.018:1);
}
function calcLDR(){
  var g=function(id){return document.getElementById(id);}, n=function(id){var v=parseFloat(g(id).value);return isNaN(v)?null:v;};
  var age=n('ldr-age'),ht=n('ldr-height'),wt=n('ldr-weight'),scr=n('ldr-scr'),ucr=n('ldr-ucr'),una=n('ldr-una'),eo=n('ldr-egfr'),uo=n('ldr-uo');
  var female=g('ldr-sex').value==='f';
  var box=g('ldr-result');
  box.classList.remove('res-ok','res-warn','res-bad');
  if(una!==null){
    var ok=una>=70; g('ldr-esc').textContent=(ok?'Adequate':'Insufficient')+' ('+una+')';
  } else g('ldr-esc').textContent='—';
  if(age===null||ht===null||wt===null||scr===null||ucr===null||una===null||scr<=0||ucr<=0){
    g('ldr-na').textContent='—';g('ldr-cat').textContent='—';g('ldr-out').innerHTML='';
    g('ldr-verdict').textContent='Enter age, height, weight, both creatinine values and the urine sodium.';
    return;
  }
  var scrMg=LDR_SI?scr/88.4:scr;
  var egfr=eo!==null?eo:ldrEgfr(scrMg,age,female);
  var hm=ht/100, bmi=wt/(hm*hm), inch=ht/2.54, wBSA=wt, ibwUsed=false;
  if(bmi>40){wBSA=(female?49:52)+(female?1.7:1.9)*Math.max(inch-60,0);ibwUsed=true;}
  var bsa=0.007184*Math.pow(wBSA,0.425)*Math.pow(ht,0.725);
  var flow=egfr*(bsa/1.73)*(scr/ucr);           /* mL/min (ratio is unit-free) */
  var uoPred=flow*60*2.5, na=uoPred*una/1000, na325=flow*60*3.25*una/1000;
  var cat,cls;
  if(na<50){cat='Poor';cls='res-bad';}else if(na<100){cat='Suboptimal';cls='res-warn';}else if(na<=150){cat='Adequate';cls='res-ok';}else{cat='Excellent';cls='res-ok';}
  box.classList.add(cls);
  g('ldr-na').textContent=Math.round(na);
  g('ldr-cat').textContent=cat;
  var escNa=una>=70, uoh=uo!==null?uo/6:null, escUo=uoh!==null?uoh>=100:null;
  var adequate=escNa||escUo===true;
  var hc=egfr>50?'25':(egfr>=20?'50':'100');
  var v;
  if(adequate&&na>=100) v='Adequate response to this dose. ESC 2026: continue and reassess.';
  else if(adequate) v='The ESC threshold is met, but the predicted sodium output is '+cat.toLowerCase()+'. Weigh both against congestion before deciding.';
  else v='Insufficient response. ESC 2026: "the loop diuretic i.v. dose can be doubled and/or a non-loop diuretic added" (acetazolamide 500 mg IV once daily, or hydrochlorothiazide '+hc+' mg daily at this eGFR); reassess after 2 to 6 hours, and look for the cause.';
  g('ldr-verdict').textContent=v;
  var salt=(na*58.44/1000);
  var e09=ldrEgfr09(scrMg,age,female), na09=na*e09/egfr;
  var cat09=na09<50?'poor':(na09<100?'suboptimal':(na09<=150?'adequate':'excellent'));
  var h='<ul style="margin:0 0 10px 1.1em;padding:0;">'+
    '<li>eGFR used: <strong>'+egfr.toFixed(0)+'</strong> mL/min/1.73 m²'+(eo!==null?' (entered)':' (CKD-EPI 2021)')+'; body surface area '+bsa.toFixed(2)+' m²'+(ibwUsed?' using ideal body weight (body mass index '+bmi.toFixed(0)+')':'')+'</li>'+
    (eo===null?'<li>Equation check: this calculator uses CKD-EPI 2021. The source studies used CKD-EPI 2009, which gives <strong>'+e09.toFixed(0)+'</strong> mL/min/1.73 m² here; with that value the predicted sodium output would be '+Math.round(na09)+' mmol ('+cat09+'). The prediction rises and falls in direct proportion to eGFR.</li>':'')+
    '<li>Estimated urine flow at the sample: '+flow.toFixed(2)+' mL/min; predicted 6-hour urine output <strong>'+Math.round(uoPred)+' mL</strong></li>'+
    '<li>Predicted sodium output '+Math.round(na)+' mmol, about '+salt.toFixed(1)+' g of salt (sodium chloride)</li>'+
    '<li>ESC 2026: urine sodium '+una+' mmol/L '+(escNa?'meets':'is below')+' 70 mmol/L'+(uoh!==null?'; urine output '+Math.round(uoh)+' mL/h '+(escUo?'meets':'is below')+' 100 mL/h':'')+'</li>'+
    '</ul>';
  if(g('ldr-time').value==='1') h+='<p style="margin:0 0 8px;">A 1-hour sample predicted less accurately than a 2-hour sample in the derivation study (AUC 0.89 vs 0.95 for a poor response).</p>';
  h+='<p style="margin:0;color:var(--text-muted);font-size:13px;">For information only: with the exploratory 3.25-hour constant the prediction would be '+Math.round(na325)+' mmol. Validated after IV loop diuretics in heart failure; not after oral doses, or in CKD without heart failure, nephrotic syndrome or cirrhosis.</p>';
  g('ldr-out').innerHTML=h;
}
document.addEventListener('DOMContentLoaded',calcLDR);
</script>"""

RELATED = """<!-- RELATED-GUIDES-START -->
<div class="related-guides" id="related-guides">
  <h2>Related Guides</h2>
  <div class="related-cards">
    <a class="related-card" href="loop-diuretics.html">
      <div class="related-card-tag">Guide</div>
      <div class="related-card-title">Loop Diuretics: How the Water Pill Works, and Why It Stops</div></a>
    <a class="related-card has-thumb" href="heart-failure-ckd.html">
      <div class="related-card-tag">Guide</div>
      <div class="related-card-title">Heart Failure and CKD</div>
      <img class="related-card-thumb" src="../images/heart-failure-ckd-rg-thumb.webp" alt="" loading="lazy" decoding="async" width="220" height="160"></a>
    <a class="related-card has-thumb" href="calc-fst.html">
      <div class="related-card-tag">Tool</div>
      <div class="related-card-title">Furosemide Stress Test</div>
      <img class="related-card-thumb" src="../images/calculators-rg-thumb.webp" alt="" loading="lazy" decoding="async" width="220" height="160"></a>
  </div>
</div>
<!-- RELATED-GUIDES-END -->"""

REFS = ["R25", "R26", "R10", "R21", "R30", "R34"]


def build():
    t = open(TPL, encoding="utf-8").read()
    t = re.sub(r"<title>.*?</title>", f"<title>{TITLE}</title>", t, count=1, flags=re.S)
    rep = {
        r'<meta name="description" content="[^"]*">': f'<meta name="description" content="{DESC}">',
        r'<meta name="keywords" content="[^"]*">': f'<meta name="keywords" content="{KEYWORDS}">',
        r'<link rel="canonical" href="[^"]*">': f'<link rel="canonical" href="{CANON}">',
        r'<meta property="og:title" content="[^"]*">': f'<meta property="og:title" content="{TITLE}">',
        r'<meta property="og:description" content="[^"]*">': f'<meta property="og:description" content="{DESC}">',
        r'<meta property="og:url" content="[^"]*">': f'<meta property="og:url" content="{CANON}">',
        r'<meta property="og:image" content="[^"]*">': f'<meta property="og:image" content="https://renalcarematters.com/images/og/{SLUG}-og.jpg">',
        r'<meta property="og:image:width" content="[^"]*">': '<meta property="og:image:width" content="1200">',
        r'<meta property="og:image:height" content="[^"]*">': '<meta property="og:image:height" content="630">',
        r'<meta property="og:image:alt" content="[^"]*">': '<meta property="og:image:alt" content="Loop Diuretic Response calculator · renalcarematters.com">',
        r'<meta name="twitter:title" content="[^"]*">': f'<meta name="twitter:title" content="{TITLE}">',
        r'<meta name="twitter:description" content="[^"]*">': f'<meta name="twitter:description" content="{DESC}">',
        r'<meta name="twitter:image" content="[^"]*">': f'<meta name="twitter:image" content="https://renalcarematters.com/images/og/{SLUG}-og.jpg">',
    }
    for a, b in rep.items():
        t = re.sub(a, b, t, count=1)
    t = re.sub(r'\s*<meta property="article:(published|modified)_time"[^>]*>', "", t)
    t = re.sub(r'"name": "ANCA Renal Risk Score"', '"name": "Loop Diuretic Response: Spot Urine Sodium"', t)
    t = t.replace("https://renalcarematters.com/guides/calc-anca-renal-risk", CANON)
    t = re.sub(r'"date(Modified|Published)": "[^"]*",\s*', "", t)
    i = t.index('<section class="hero">')
    j = t.index("</main>") + len("</main>")
    t = t[:i] + MAIN + t[j:]
    t = re.sub(r"<!-- REFERENCES-ACC-START -->.*?<!-- REFERENCES-ACC-END -->\n?", "", t, flags=re.S)
    t = re.sub(r"<!-- RELATED-GUIDES-START -->.*?<!-- RELATED-GUIDES-END -->", RELATED, t, flags=re.S)
    t = re.sub(r"<script>\s*/\* ANCA Renal Risk Score.*?</script>", JS, t, flags=re.S)
    t = re.sub(r"<!-- CALC-NAV-PILL-START -->.*?<!-- CALC-NAV-PILL-END -->", "", t, flags=re.S)
    assert "calcANCA" not in t, "template script not replaced"
    open(OUT, "w", encoding="utf-8").write(t)
    refs = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "refs.json")))
    items = sorted((refs[k] for k in REFS), key=str.lower)
    json.dump({SLUG + ".html": items}, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "refs_calc.json"), "w"),
              ensure_ascii=False, indent=1)
    print("wrote", os.path.relpath(OUT, ROOT), len(t))


if __name__ == "__main__":
    build()
