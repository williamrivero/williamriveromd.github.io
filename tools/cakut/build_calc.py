#!/usr/bin/env python3
"""Build guides/calc-cakut-genetic-testing.html (CAKUT Genetic Testing Pointer).

Shell: guides/calc-anca-renal-risk.html (MDCalc-style calculator template). Every number on the
page is quoted from the CAKUT guide's sources (tools/cakut/refs.json, PubMed-verified):
  testing criteria: Hewitt & Montini, Kidney Int 2026 (R1); yields: Chan et al. 2026 (R2);
  gene clues: Clissold 2015 (R25), Harshman & Brophy 2012 (R29), Rather & Sofi 2026 (R3),
  Milo Rasouly 2025 (R24); "think genetic": KDIGO Conference 2022 (R31).
No probabilities are invented or combined. After building, run tools/cakut/pipeline_calc.sh.
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TPL = os.path.join(ROOT, "guides", "calc-anca-renal-risk.html")
OUT = os.path.join(ROOT, "guides", "calc-cakut-genetic-testing.html")
SLUG = "calc-cakut-genetic-testing"
CANON = "https://renalcarematters.com/guides/" + SLUG
TITLE = "CAKUT Genetic Testing Pointer: Criteria, Published Yields and Gene Clues"
DESC = ("For congenital anomalies of the kidney and urinary tract (CAKUT): which published genetic testing criteria a patient meets, "
        "the matching whole-genome sequencing yields side by side, and the gene each extrarenal clue points to.")
KEYWORDS = ("CAKUT genetic testing, congenital anomalies of the kidney and urinary tract, whole-genome sequencing CAKUT, "
            "100,000 Genomes Project CAKUT, HNF1B, PAX2 renal coloboma, branchio-oto-renal syndrome, 17q12 deletion, "
            "renal hypodysplasia genetics, multicystic dysplastic kidney")

MAIN = r"""<section class="hero">
<div class="container">
<div class="hero-tag">Nephrology · Clinical Tool · Genetics</div>
<h1>CAKUT Genetic Testing <em>Pointer</em></h1>
<p class="hero-sub">For a patient with congenital anomalies of the kidney and urinary tract (CAKUT): which published indications for genetic testing apply, the whole-genome sequencing yields that match the patient's features, shown side by side, and the gene each clue outside the kidney points to.</p>
<div class="hero-meta"></div>
<p style="margin:14px 0 0;font-size:.9rem;"><a href="calculators.html" class="hero-xlink">← All calculators &amp; tools</a> &nbsp;·&nbsp; <a href="cakut-congenital-kidney-anomalies.html" class="hero-xlink">CAKUT guide →</a></p>
</div>
</section>
<nav class="nav-strip">
<div class="nav-pills">
<a class="nav-pill" href="#instructions">Instructions</a>
<a class="nav-pill" href="#when">When to Use</a>
<a class="nav-pill" href="#pearls">Pearls &amp; Pitfalls</a>
<a class="nav-pill" href="#calculator">Tool</a>
<a class="nav-pill" href="#nextsteps">Next Steps</a>
<a class="nav-pill" href="#evidence">Evidence</a>
</div>
</nav>
<main class="container">

<div class="mdc-instructions" id="instructions"><span class="mdc-instr-label">Instructions</span>
<ol style="margin:0 0 8px 1.1em;padding:0;line-height:1.8;">
<li>Choose the main kidney or urinary tract phenotype, and tick whether it is bilateral.</li>
<li>Tick family history, parental consanguinity, unexplained chronic kidney disease (CKD) or kidney replacement therapy (KRT), and every clue outside the kidney.</li>
<li>The tool lists the indications met, the published yields that apply, and the gene clues. It never adds them into one probability.</li>
</ol>
<p style="font-size:.92rem;color:var(--text-muted);">All computation runs in your browser; no values are stored or transmitted.</p>
</div>

<details class="mdc-acc" id="when">
<summary>When to Use</summary>
<div class="mdc-acc-body">
<p>Use it when deciding whether to offer genetic testing to a child or adult with CAKUT, and when explaining to a family what a test is likely to find. The indications come from a 2026 <em>Kidney International</em> review; the yields come from clinical-grade whole-genome sequencing (WGS) of 1,052 patients in the 100,000 Genomes Project.</p>
<div class="alert alert-amber"><div class="alert-icon">⚠️</div><div class="alert-body"><h4>What it does not do</h4>
<p>It is an educational pointer, not a referral rule or a risk model. The study cohort was British, mostly White and preselected for features that raise the yield, so the figures describe that population, not your patient. Testing decisions belong with the patient, the family and, where available, clinical genetics.</p></div></div>
</div>
</details>

<details class="mdc-acc" id="pearls">
<summary>Pearls &amp; Pitfalls</summary>
<div class="mdc-acc-body">
<div class="alert alert-green"><div class="alert-icon">💡</div><div class="alert-body"><h4>Ask the family history directly</h4>
<p>Family history was one of three independent predictors of a genetic diagnosis, and it is the clue most often left unrecorded. Ask about relatives with kidney failure, dialysis or a transplant, unexplained CKD, or kidney anomalies found on ultrasound.</p></div></div>
<div class="alert alert-teal"><div class="alert-icon">🔬</div><div class="alert-body"><h4>Look at the eyes and ears</h4>
<p>Optic nerve anomalies point to PAX2 (paired box gene 2); hearing loss, preauricular pits or branchial fistulas point to branchio-oto-renal syndrome; kidney cysts with early diabetes or low magnesium point to HNF1B (hepatocyte nuclear factor 1 beta).</p></div></div>
<div class="alert alert-red"><div class="alert-icon">🚫</div><div class="alert-body"><h4>Pitfall</h4>
<p>A negative test lowers the chance of a single-gene cause. It does not make CAKUT non-genetic: copy number variants and common variants also contribute, and a phenocopy (for example polycystic kidney disease) can be mislabeled as CAKUT.</p></div></div>
</div>
</details>

<section class="section" id="calculator">
<div class="section-tag">Interactive Tool</div>
<h2>CAKUT Genetic Testing Pointer</h2>
<div class="calc-wrap">
  <div class="calc-grid">
    <div class="calc-field">
      <label for="cgt-ph">Main phenotype</label>
      <select id="cgt-ph" onchange="calcCGT()">
        <option value="hypo" selected>Agenesis or hypodysplasia</option>
        <option value="cyst">Cystic dysplasia or multicystic kidney</option>
        <option value="obst">Obstructive uropathy</option>
        <option value="vur">Vesicoureteral reflux</option>
        <option value="puv">Posterior urethral valves</option>
        <option value="exs">Bladder exstrophy</option>
        <option value="dup">Duplex, ectopic or fused kidney</option>
      </select>
      <div class="field-hint">Choose the anomaly that best describes the kidneys.</div>
    </div>
    <div class="calc-field">
      <label><input type="checkbox" id="cgt-bil" onchange="calcCGT()"> Both kidneys affected</label>
      <div style="margin:8px 0 0 0;" id="cgt-other-wrap"><label><input type="checkbox" id="cgt-other" onchange="calcCGT()"> <span>One kidney absent or multicystic, <strong>and</strong> the other kidney is damaged</span></label>
      <div class="field-hint">Small, scarred, reduced function, or reflux with injury.</div></div>
    </div>
  </div>
  <div class="calc-grid">
    <div class="calc-field"><label><input type="checkbox" id="cgt-fh" onchange="calcCGT()"> Family history of CAKUT or unexplained CKD</label></div>
    <div class="calc-field"><label><input type="checkbox" id="cgt-cons" onchange="calcCGT()"> Parents are blood relatives (consanguinity)</label></div>
    <div class="calc-field"><label><input type="checkbox" id="cgt-ckd" onchange="calcCGT()"> CKD or KRT whose cause is unknown</label></div>
  </div>
  <div class="calc-field" style="margin-top:6px;"><label>Clues outside the kidney</label></div>
  <div class="calc-grid">
    <div class="calc-field"><label><input type="checkbox" class="cgt-x" id="cgt-x-eye" onchange="calcCGT()"> Eyes: optic nerve anomaly or iris notch (coloboma)</label></div>
    <div class="calc-field"><label><input type="checkbox" class="cgt-x" id="cgt-x-ear" onchange="calcCGT()"> Ears: hearing loss, preauricular pits, branchial fistulas</label></div>
    <div class="calc-field"><label><input type="checkbox" class="cgt-x" id="cgt-x-met" onchange="calcCGT()"> Early diabetes, low magnesium, abnormal liver tests or early gout</label></div>
    <div class="calc-field"><label><input type="checkbox" class="cgt-x" id="cgt-x-gen" onchange="calcCGT()"> Genital tract malformation</label></div>
    <div class="calc-field"><label><input type="checkbox" class="cgt-x" id="cgt-x-heart" onchange="calcCGT()"> Heart defect</label></div>
    <div class="calc-field"><label><input type="checkbox" class="cgt-x" id="cgt-x-spine" onchange="calcCGT()"> Spine or skeletal anomaly</label></div>
    <div class="calc-field"><label><input type="checkbox" class="cgt-x" id="cgt-x-neuro" onchange="calcCGT()"> Developmental delay or learning difficulty</label></div>
  </div>
  <div class="calc-result-box" id="cgt-result">
    <div class="calc-metrics-row">
      <div class="calc-metric-card"><div class="cmv" id="cgt-n" style="font-size:28px;line-height:1.2;">—</div><div class="cml">Testing indications met</div><div class="cmt">of 5 in the 2026 review</div></div>
      <div class="calc-metric-card"><div class="cmv" id="cgt-base" style="font-size:24px;line-height:1.2;">4.9%</div><div class="cml">Overall WGS yield</div><div class="cmt">1,052 patients</div></div>
    </div>
    <div class="calc-verdict-text" id="cgt-verdict"></div>
    <div id="cgt-out" style="margin-top:12px;font-size:14px;line-height:1.65;"></div>
    <p class="calc-disclaimer">⚕ Indications: Hewitt &amp; Montini, Kidney Int 2026. Yields: Chan et al., 100,000 Genomes Project, 2026 (1,052 unrelated patients, preselected). Yields for different features come from separate comparisons in the same cohort and are shown side by side, never combined. For licensed clinicians; not a referral rule.</p>
  </div>
</div>
</section>

<details class="mdc-acc" id="nextsteps">
<summary>Next Steps</summary>
<div class="mdc-acc-body">
<ul style="margin:8px 0 0 1.1em;padding:0;line-height:1.8;">
<li>If an indication is met, discuss testing with the patient and family: what a positive result would change (cause, other organs to screen, testing relatives, family planning) and what a negative result would not.</li>
<li>Ask for testing that covers copy number variants as well as single genes; the 17q12 deletion involving HNF1B is common in CAKUT.</li>
<li>Whatever the result, follow the kidney for life: blood pressure, urine albumin and kidney function, as set out in the <a href="cakut-congenital-kidney-anomalies.html" style="color:var(--teal);font-weight:600;">CAKUT guide</a>.</li>
</ul>
</div>
</details>

<details class="mdc-acc" id="evidence">
<summary>Evidence &amp; Sources</summary>
<div class="mdc-acc-body">
<h3 class="mdc-sub">Indications for genetic testing (Hewitt &amp; Montini, 2026)</h3>
<table class="lab-table"><thead><tr><th>Indication</th></tr></thead><tbody>
<tr><td>Syndromic, multi-organ disease</td></tr><tr><td>Familial kidney dysplasia</td></tr><tr><td>Bilateral dysplasia, especially with cysts</td></tr>
<tr><td>Unilateral multicystic dysplastic kidney or agenesis with damage to the other kidney</td></tr><tr><td>CKD or KRT of unknown cause, at any age</td></tr></tbody></table>
<h3 class="mdc-sub">Whole-genome sequencing yields (Chan et al., 2026)</h3>
<table class="lab-table"><thead><tr><th>Group</th><th>Diagnostic yield</th></tr></thead><tbody>
<tr><td>All 1,052 patients</td><td>4.9% (52)</td></tr>
<tr><td>Excluding isolated posterior urethral valves and bladder exstrophy</td><td>6.7%</td></tr>
<tr><td>Kidney agenesis or hypodysplasia</td><td>7.4%</td></tr>
<tr><td>Cystic dysplasia</td><td>11.1%</td></tr>
<tr><td>With extrarenal features (OR 3.1)</td><td>9.3%</td></tr>
<tr><td>With parental consanguinity (OR 3.0)</td><td>12.5%</td></tr>
<tr><td>With a family history (OR 2.2)</td><td>9.1%</td></tr>
<tr><td>Without each of these features</td><td>about 4.3% to 5%</td></tr></tbody></table>
<p style="font-size:.9rem;color:var(--text-muted);">OR, odds ratio from the study's multivariable analysis. HNF1B was the commonest gene (7 patients, 4 with a 17q12 deletion), then PAX2 (3). Single-gene causes are not established for isolated posterior urethral valves or bladder exstrophy. Earlier exome studies of selected patients found single-gene causes in 12% to 20%, and copy number variants explain another 4% to 11%.</p>
<h3 class="mdc-sub">Gene clues</h3>
<table class="lab-table"><thead><tr><th>Clue</th><th>Think of</th></tr></thead><tbody>
<tr><td>Kidney cysts, early diabetes, low magnesium, abnormal liver tests, genital tract malformation, early gout</td><td>HNF1B, including the 17q12 deletion</td></tr>
<tr><td>Optic nerve anomaly; iris coloboma (one 2026 case report)</td><td>PAX2</td></tr>
<tr><td>Hearing loss, preauricular pits, branchial fistulas</td><td>EYA1, SIX1 (branchio-oto-renal syndrome)</td></tr>
<tr><td>Heart defect, developmental delay</td><td>17q12 deletion and other syndromes</td></tr></tbody></table>
</div>
</details>

<div class="disclaimer"><strong>Important:</strong> This tool is an educational aid for licensed clinicians. It reports published indications and study yields; it does not estimate an individual patient's probability of a genetic diagnosis and does not replace counseling or clinical genetics review.</div>

</main>"""

JS = r"""<script>
/* CAKUT Genetic Testing Pointer. Indications: Hewitt & Montini 2026. Yields: Chan et al. 2026 (100,000 Genomes Project). */
function calcCGT(){
  var g=function(id){return document.getElementById(id);}, c=function(id){return g(id).checked;};
  var ph=g('cgt-ph').value, bil=c('cgt-bil');
  var uni=(ph==='hypo'||ph==='cyst')&&!bil;
  g('cgt-other-wrap').style.display=uni?'':'none';
  var X={eye:'eyes',ear:'ears and hearing',met:'early diabetes, low magnesium, liver tests or gout',gen:'genital tract',heart:'heart',spine:'spine or skeleton',neuro:'development'};
  var xs=[];for(var k in X){if(c('cgt-x-'+k))xs.push(k);}
  var crit=[];
  if(xs.length)crit.push('Syndromic, multi-organ disease ('+xs.map(function(k){return X[k];}).join('; ')+')');
  if(c('cgt-fh'))crit.push('Familial kidney dysplasia or unexplained CKD in the family');
  if(bil&&(ph==='hypo'||ph==='cyst'))crit.push('Bilateral dysplasia'+(ph==='cyst'?', with cysts':''));
  if(uni&&c('cgt-other'))crit.push('Unilateral agenesis or multicystic kidney with damage to the other kidney');
  if(c('cgt-ckd'))crit.push('CKD or KRT of unknown cause');
  var n=crit.length;
  g('cgt-n').textContent=n;
  var y=[];
  var PH={hypo:['Kidney agenesis or hypodysplasia','7.4%'],cyst:['Cystic dysplasia','11.1%']};
  if(PH[ph])y.push([PH[ph][0],PH[ph][1]]);
  else if(ph==='puv'||ph==='exs')y.push(['Isolated '+(ph==='puv'?'posterior urethral valves':'bladder exstrophy'),'single-gene causes not established']);
  else y.push(['All patients excluding isolated valves and exstrophy','6.7%']);
  if(xs.length)y.push(['With extrarenal features','9.3%']);
  if(c('cgt-cons'))y.push(['With parental consanguinity','12.5%']);
  if(c('cgt-fh'))y.push(['With a family history','9.1%']);
  var genes=[];
  if(ph==='cyst'||c('cgt-x-met')||c('cgt-x-gen'))genes.push(['HNF1B, including the 17q12 deletion',(ph==='cyst'?'kidney cysts':'')+(c('cgt-x-met')?(ph==='cyst'?'; ':'')+'early diabetes, low magnesium, liver tests or gout':'')+(c('cgt-x-gen')?((ph==='cyst'||c('cgt-x-met'))?'; ':'')+'genital tract':'')]);
  if(c('cgt-x-eye'))genes.push(['PAX2','optic nerve anomaly; iris coloboma reported in one 2026 case']);
  if(c('cgt-x-ear'))genes.push(['EYA1, SIX1: branchio-oto-renal syndrome','hearing loss, pits or fistulas']);
  if(c('cgt-x-heart')||c('cgt-x-neuro'))genes.push(['17q12 deletion and other syndromes',[c('cgt-x-heart')?'heart defect':'',c('cgt-x-neuro')?'development':''].filter(Boolean).join('; ')]);
  if(c('cgt-x-spine'))genes.push(['A syndromic cause; ask for testing that covers copy number variants','spine or skeleton']);
  var esc=function(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;');};
  var h='<p style="margin:0 0 6px;"><strong>Indications met</strong></p>';
  h+=n?'<ul style="margin:0 0 12px 1.1em;padding:0;">'+crit.map(function(t){return '<li>'+esc(t)+'</li>';}).join('')+'</ul>':'<p style="margin:0 0 12px;">None of the five indications is ticked.</p>';
  h+='<p style="margin:0 0 6px;"><strong>Published yields that apply</strong> (side by side; do not add them)</p><ul style="margin:0 0 12px 1.1em;padding:0;">'+
     y.map(function(r){return '<li>'+esc(r[0])+': '+esc(r[1])+'</li>';}).join('')+'<li>Without each feature: about 4.3% to 5%</li></ul>';
  if(genes.length)h+='<p style="margin:0 0 6px;"><strong>Gene clues</strong></p><ul style="margin:0 0 12px 1.1em;padding:0;">'+
     genes.map(function(r){return '<li>'+esc(r[0])+(r[1]?' (clue: '+esc(r[1])+')':'')+'</li>';}).join('')+'</ul>';
  h+='<p style="margin:0;color:var(--text-muted);font-size:13px;">A negative test lowers the chance of a single-gene cause but does not exclude a genetic cause. The cohort was preselected and mostly White; these figures describe that population.</p>';
  g('cgt-out').innerHTML=h;
  var box=g('cgt-result');box.classList.remove('res-ok','res-warn','res-bad');box.classList.add(n?'res-warn':'res-ok');
  g('cgt-verdict').textContent=n?(n+' of 5 published indications met. Discuss genetic testing with the patient and family.'):
    'No published indication is met from what is ticked. Testing is not routinely indicated, but re-ask the family history and re-examine for clues outside the kidney ("think genetic," KDIGO Conference 2022).';
}
document.addEventListener('DOMContentLoaded',calcCGT);
</script>"""

RELATED = """<!-- RELATED-GUIDES-START -->
<div class="related-guides" id="related-guides">
  <h2>Related Guides</h2>
  <div class="related-cards">
    <a class="related-card" href="cakut-congenital-kidney-anomalies.html">
      <div class="related-card-tag">Guide</div>
      <div class="related-card-title">CAKUT: From Childhood to Adult Kidneys</div></a>
    <a class="related-card has-thumb" href="born-small-kidneys-for-life.html">
      <div class="related-card-tag">Guide</div>
      <div class="related-card-title">Born Small, Kidneys for Life</div>
      <img class="related-card-thumb" src="../images/born-small-kidneys-for-life-rg-thumb.webp" alt="" loading="lazy" decoding="async" width="220" height="160"></a>
    <a class="related-card has-thumb" href="calculators.html">
      <div class="related-card-tag">Tools</div>
      <div class="related-card-title">All Calculators &amp; Tools</div>
      <img class="related-card-thumb" src="../images/calculators-rg-thumb.webp" alt="" loading="lazy" decoding="async" width="220" height="160"></a>
  </div>
</div>
<!-- RELATED-GUIDES-END -->"""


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
        r'<meta property="og:image:alt" content="[^"]*">': '<meta property="og:image:alt" content="CAKUT Genetic Testing Pointer · renalcarematters.com">',
        r'<meta name="twitter:title" content="[^"]*">': f'<meta name="twitter:title" content="{TITLE}">',
        r'<meta name="twitter:description" content="[^"]*">': f'<meta name="twitter:description" content="{DESC}">',
        r'<meta name="twitter:image" content="[^"]*">': f'<meta name="twitter:image" content="https://renalcarematters.com/images/og/{SLUG}-og.jpg">',
    }
    for a, b in rep.items():
        t = re.sub(a, b, t, count=1)
    t = re.sub(r'\s*<meta property="article:(published|modified)_time"[^>]*>', "", t)
    t = re.sub(r'"name": "ANCA Renal Risk Score"', '"name": "CAKUT Genetic Testing Pointer"', t)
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
    print("wrote", os.path.relpath(OUT, ROOT), len(t))


if __name__ == "__main__":
    build()
