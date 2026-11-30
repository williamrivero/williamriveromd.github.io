#!/usr/bin/env python3
"""Build guides/calc-five-factor-score.html (1996 and 2009 Five-Factor Scores).

Shell: guides/calc-anca-renal-risk.html (MDCalc-style calculator template). Items and
outcome figures are verified in PubMed:
  1996 FFS: Guillevin et al., Medicine (Baltimore) 1996;75(1):17-28 (PMID 8569467)
  2009 FFS: Guillevin et al., Medicine (Baltimore) 2011;90(1):19-27 (PMID 21200183)
After building, run the calculator pipeline (see tools/anca/pipeline_calc.sh).
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TPL = os.path.join(ROOT, "guides", "calc-anca-renal-risk.html")
OUT = os.path.join(ROOT, "guides", "calc-five-factor-score.html")
SLUG = "calc-five-factor-score"
CANON = "https://renalcarematters.com/guides/" + SLUG
TITLE = "Five-Factor Score (1996 and 2009): Prognosis in Necrotizing Vasculitis"
DESC = ("Calculate the 1996 Five-Factor Score (polyarteritis nodosa, EGPA) and the 2009 revised Five-Factor Score "
        "(PAN, MPA, GPA, EGPA) with 5-year mortality from the French Vasculitis Study Group cohorts.")
KEYWORDS = ("Five-Factor Score, FFS 2009, FFS 1996, polyarteritis nodosa prognosis, microscopic polyangiitis prognosis, "
            "granulomatosis with polyangiitis, EGPA, systemic necrotizing vasculitis mortality, French Vasculitis Study Group")

MAIN = r"""<section class="hero">
<div class="container">
<div class="hero-tag">Nephrology · Clinical Calculator · Vasculitis</div>
<h1>Five-Factor Score <em>Prognosis in Necrotizing Vasculitis</em></h1>
<p class="hero-sub">Two versions of the French Vasculitis Study Group's prognostic score. The <em>1996 FFS</em> was derived in polyarteritis nodosa (PAN) and eosinophilic granulomatosis with polyangiitis (EGPA). The <em>2009 revised FFS</em> covers PAN, microscopic polyangiitis (MPA), granulomatosis with polyangiitis (GPA) and EGPA. Both estimate 5-year mortality at diagnosis.</p>
<div class="hero-meta"></div>
<p style="margin:14px 0 0;font-size:.9rem;"><a href="calculators.html" class="hero-xlink">← All calculators &amp; tools</a> &nbsp;·&nbsp; <a href="anca-vasculitis.html" class="hero-xlink">ANCA vasculitis guide →</a></p>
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
<li>Choose the version: the <strong>2009 revised FFS</strong> (PAN, MPA, GPA, EGPA) or the <strong>1996 FFS</strong> (PAN, EGPA).</li>
<li>Tick each factor present <strong>at diagnosis</strong>. Enter creatinine in mg/dL or µmol/L.</li>
<li>The score and the 5-year mortality of the derivation cohort update automatically.</li>
</ol>
<p style="font-size:.92rem;color:var(--text-muted);">All computation runs in your browser; no values are stored or transmitted.</p>
</div>

<details class="mdc-acc" id="when">
<summary>When to Use</summary>
<div class="mdc-acc-body">
<p>Use the Five-Factor Score (FFS) at diagnosis in a patient with systemic necrotizing vasculitis: polyarteritis nodosa, microscopic polyangiitis, granulomatosis with polyangiitis or eosinophilic granulomatosis with polyangiitis. It estimates the risk of death over 5 years from features present at diagnosis.</p>
<div class="alert alert-amber"><div class="alert-icon">⚠️</div><div class="alert-body"><h4>What it does not do</h4>
<p>The FFS is a prognostic tool derived in French cohorts treated in the 1980s to 2000s. It does not select treatment on its own, it does not predict kidney survival (use the <a href="calc-anca-renal-risk.html" style="color:var(--teal);font-weight:600;">ANCA Renal Risk Score</a> for that), and it was not derived in Filipino patients. Use it alongside the full clinical picture and current guidelines.</p></div></div>
</div>
</details>

<details class="mdc-acc" id="pearls">
<summary>Pearls &amp; Pitfalls</summary>
<div class="mdc-acc-body">
<div class="alert alert-green"><div class="alert-icon">💡</div><div class="alert-body"><h4>The two versions are not interchangeable</h4>
<p>The 1996 FFS counts proteinuria and central nervous system involvement; the 2009 FFS drops them, adds age above 65, and adds a point for the <em>absence</em> of ear, nose and throat signs in GPA and EGPA, because those signs carried a better prognosis. Report which version you used.</p></div></div>
<div class="alert alert-teal"><div class="alert-icon">🔬</div><div class="alert-body"><h4>Creatinine thresholds differ</h4>
<p>1996: creatinine above 1.58 mg/dL (140 µmol/L). 2009: stabilized peak creatinine of 150 µmol/L or more (about 1.7 mg/dL).</p></div></div>
<div class="alert alert-red"><div class="alert-icon">🚫</div><div class="alert-body"><h4>Pitfall</h4>
<p>A score of 0 is a favorable prognosis, not a license to under-treat organ-threatening disease. In the 2026 <em>Kidney International</em> PAN case, an FFS of 0 supported glucocorticoids alone, but the decision still rested on the whole patient.</p></div></div>
</div>
</details>

<section class="section" id="calculator">
<div class="section-tag">Interactive Tool</div>
<h2>Five-Factor Score</h2>
<div class="calc-wrap"><style>#ffs-2009[hidden],#ffs-1996[hidden]{display:none!important}</style>
  <div class="calc-grid">
    <div class="calc-field">
      <label>Version</label>
      <select id="ffs-ver" onchange="calcFFS()">
        <option value="2009" selected>2009 revised FFS (PAN, MPA, GPA, EGPA)</option>
        <option value="1996">1996 FFS (PAN, EGPA)</option>
      </select>
      <div class="field-hint">Report the version you used.</div>
    </div>
    <div class="calc-field">
      <label>Creatinine at diagnosis</label>
      <input type="number" id="ffs-scr" min="0" step="0.01" placeholder="e.g. 1.9" oninput="calcFFS()">
      <div class="field-hint"><label style="font-weight:500;"><input type="radio" name="ffs-u" id="ffs-u-mg" checked onchange="calcFFS()"> mg/dL</label> &nbsp; <label style="font-weight:500;"><input type="radio" name="ffs-u" id="ffs-u-um" onchange="calcFFS()"> µmol/L</label></div>
    </div>
  </div>
  <div class="calc-grid" id="ffs-2009">
    <div class="calc-field"><label><input type="checkbox" id="ffs-age" onchange="calcFFS()"> Age above 65 years</label></div>
    <div class="calc-field"><label><input type="checkbox" id="ffs-card9" onchange="calcFFS()"> Cardiac symptoms (cardiomyopathy)</label></div>
    <div class="calc-field"><label><input type="checkbox" id="ffs-gi9" onchange="calcFFS()"> Gastrointestinal involvement</label></div>
    <div class="calc-field"><label><input type="checkbox" id="ffs-gpa" onchange="calcFFS()"> Diagnosis is GPA or EGPA</label>
      <div style="margin:6px 0 0 22px;"><label><input type="checkbox" id="ffs-ent" onchange="calcFFS()"> Ear, nose and throat signs present</label></div>
      <div class="field-hint">In GPA or EGPA, the <em>absence</em> of ear, nose and throat signs adds 1 point.</div></div>
  </div>
  <div class="calc-grid" id="ffs-1996" hidden>
    <div class="calc-field"><label><input type="checkbox" id="ffs-prot" onchange="calcFFS()"> Proteinuria above 1 g/day</label></div>
    <div class="calc-field"><label><input type="checkbox" id="ffs-card6" onchange="calcFFS()"> Cardiomyopathy</label></div>
    <div class="calc-field"><label><input type="checkbox" id="ffs-gi6" onchange="calcFFS()"> Gastrointestinal involvement</label></div>
    <div class="calc-field"><label><input type="checkbox" id="ffs-cns" onchange="calcFFS()"> Central nervous system involvement</label></div>
  </div>
  <div class="calc-result-box" id="ffs-result">
    <div class="calc-metrics-row">
      <div class="calc-metric-card"><div class="cmv" id="ffs-score" style="font-size:28px;line-height:1.2;">—</div><div class="cml">Five-Factor Score</div><div class="cmt" id="ffs-ver-lbl">2009 version</div></div>
      <div class="calc-metric-card"><div class="cmv" id="ffs-mort" style="font-size:24px;line-height:1.2;">—</div><div class="cml">5-year mortality</div><div class="cmt">derivation cohort</div></div>
    </div>
    <div class="calc-verdict-text" id="ffs-verdict"></div>
    <p class="calc-disclaimer">⚕ 1996 FFS: Guillevin et al., Medicine (Baltimore) 1996;75:17–28 (342 patients, PAN and EGPA). 2009 FFS: Guillevin et al., Medicine (Baltimore) 2011;90:19–27 (1,108 patients). Mortality figures describe the derivation cohorts, not an individual patient. For licensed clinicians.</p>
  </div>
</div>
</section>

<details class="mdc-acc" id="nextsteps">
<summary>Next Steps</summary>
<div class="mdc-acc-body">
<ul style="margin:8px 0 0 1.1em;padding:0;line-height:1.8;">
<li>Use the score to frame prognosis and counseling, together with organ-specific severity.</li>
<li>For kidney prognosis in ANCA glomerulonephritis, add the <a href="calc-anca-renal-risk.html" style="color:var(--teal);font-weight:600;">ANCA Renal Risk Score</a>.</li>
<li>For treatment decisions, follow current guidelines: KDIGO 2024 for ANCA vasculitis and the 2021 ACR/Vasculitis Foundation guideline for PAN. See the <a href="anca-vasculitis.html" style="color:var(--teal);font-weight:600;">ANCA vasculitis guide</a>.</li>
</ul>
</div>
</details>

<details class="mdc-acc" id="evidence">
<summary>Evidence &amp; Scoring</summary>
<div class="mdc-acc-body">
<h3 class="mdc-sub">1996 Five-Factor Score (PAN and EGPA)</h3>
<table class="lab-table"><thead><tr><th>Factor (1 point each)</th></tr></thead><tbody>
<tr><td>Proteinuria above 1 g/day</td></tr><tr><td>Creatinine above 1.58 mg/dL (140 µmol/L)</td></tr><tr><td>Cardiomyopathy</td></tr><tr><td>Gastrointestinal involvement</td></tr><tr><td>Central nervous system involvement</td></tr></tbody></table>
<table class="lab-table"><thead><tr><th>Score</th><th>5-year mortality</th></tr></thead><tbody><tr><td>0</td><td>11.9%</td></tr><tr><td>1</td><td>25.9%</td></tr><tr><td>2 or more</td><td>45.95%</td></tr></tbody></table>
<h3 class="mdc-sub">2009 revised Five-Factor Score (PAN, MPA, GPA, EGPA)</h3>
<table class="lab-table"><thead><tr><th>Factor (1 point each)</th></tr></thead><tbody>
<tr><td>Age above 65 years</td></tr><tr><td>Cardiac symptoms</td></tr><tr><td>Gastrointestinal involvement</td></tr><tr><td>Stabilized peak creatinine 150 µmol/L or more (about 1.7 mg/dL)</td></tr><tr><td>Absence of ear, nose and throat signs (GPA and EGPA only)</td></tr></tbody></table>
<table class="lab-table"><thead><tr><th>Score</th><th>5-year mortality</th></tr></thead><tbody><tr><td>0</td><td>9%</td></tr><tr><td>1</td><td>21%</td></tr><tr><td>2 or more</td><td>40%</td></tr></tbody></table>
<p style="font-size:.9rem;color:var(--text-muted);">The 2009 score was derived in 1,108 consecutive patients in the French Vasculitis Study Group database; overall mortality was 19.8% (Guillevin et al., 2011). The 1996 score was derived in 342 patients with PAN or EGPA (Guillevin et al., 1996).</p>
</div>
</details>

<div class="disclaimer"><strong>Important:</strong> This calculator is an educational aid for licensed clinicians and does not replace individualized assessment. The Five-Factor Score estimates 5-year mortality in systemic necrotizing vasculitis from features present at diagnosis; it does not select treatment on its own.</div>

</main>"""

JS = r"""<script>
/* Five-Factor Score. 1996: Guillevin et al., Medicine 1996;75:17-28. 2009: Guillevin et al., Medicine 2011;90:19-27. */
function calcFFS(){
  var v=document.getElementById('ffs-ver').value;
  document.getElementById('ffs-2009').hidden=v!=='2009';
  document.getElementById('ffs-1996').hidden=v!=='1996';
  document.getElementById('ffs-ver-lbl').textContent=v+' version';
  var raw=parseFloat(document.getElementById('ffs-scr').value);
  var um=document.getElementById('ffs-u-um').checked;
  var umol=isNaN(raw)?null:(um?raw:raw*88.4);
  var s=0, c=function(id){return document.getElementById(id).checked;};
  var crPt=0;
  if(v==='2009'){
    if(c('ffs-age'))s++; if(c('ffs-card9'))s++; if(c('ffs-gi9'))s++;
    if(umol!==null&&umol>=150){s++;crPt=1;}
    if(c('ffs-gpa')&&!c('ffs-ent'))s++;
  }else{
    if(c('ffs-prot'))s++; if(c('ffs-card6'))s++; if(c('ffs-gi6'))s++; if(c('ffs-cns'))s++;
    if(umol!==null&&umol>140){s++;crPt=1;}
  }
  var mort=v==='2009'?(s===0?'9%':s===1?'21%':'40%'):(s===0?'11.9%':s===1?'25.9%':'45.95%');
  document.getElementById('ffs-score').textContent=s+(s>=2?' (≥2)':'');
  document.getElementById('ffs-mort').textContent=mort;
  var cr=umol===null?'Creatinine not entered (counted as 0).':('Creatinine '+Math.round(umol)+' µmol/L ('+(umol/88.4).toFixed(2)+' mg/dL): '+(crPt?'1 point.':'0 points.'));
  var box=document.getElementById('ffs-result');box.classList.remove('res-ok','res-warn','res-bad');box.classList.add(s===0?'res-ok':s===1?'res-warn':'res-bad');
  document.getElementById('ffs-verdict').textContent='FFS '+v+' = '+s+'. 5-year mortality in the derivation cohort: '+mort+'. '+cr;
}
document.addEventListener('DOMContentLoaded',calcFFS);
</script>"""

RELATED = """<!-- RELATED-GUIDES-START -->
<div class="related-guides" id="related-guides">
  <h2>Related Guides</h2>
  <div class="related-cards">
    <a class="related-card has-thumb" href="anca-vasculitis.html">
      <div class="related-card-tag">Guide</div>
      <div class="related-card-title">ANCA Vasculitis and the Kidney</div>
      <img class="related-card-thumb" src="../images/anca-vasculitis-rg-thumb.webp" alt="" loading="lazy" decoding="async" width="220" height="160"></a>
    <a class="related-card has-thumb" href="calc-anca-renal-risk.html">
      <div class="related-card-tag">Calculator</div>
      <div class="related-card-title">ANCA Renal Risk Score</div>
      <img class="related-card-thumb" src="../images/calc-anca-renal-risk-rg-thumb.webp" alt="" loading="lazy" decoding="async" width="220" height="160"></a>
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
        r'<meta property="og:image:alt" content="[^"]*">': '<meta property="og:image:alt" content="Five-Factor Score calculator · renalcarematters.com">',
        r'<meta name="twitter:title" content="[^"]*">': f'<meta name="twitter:title" content="{TITLE}">',
        r'<meta name="twitter:description" content="[^"]*">': f'<meta name="twitter:description" content="{DESC}">',
        r'<meta name="twitter:image" content="[^"]*">': f'<meta name="twitter:image" content="https://renalcarematters.com/images/og/{SLUG}-og.jpg">',
    }
    for a, b in rep.items():
        t = re.sub(a, b, t, count=1)
    t = re.sub(r'\s*<meta property="article:(published|modified)_time"[^>]*>', "", t)
    t = re.sub(r'"name": "ANCA Renal Risk Score"', '"name": "Five-Factor Score"', t)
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
