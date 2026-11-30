"""Journal Club mock entries (Nov 30 2026). Numbers checked against the source PDFs."""

DOI = '<a href="https://doi.org/{d}" rel="noopener">doi:{d}</a>'


def cite(authors, pages, doi, lic):
    return f'{authors} <i>Kidney Int.</i> 2026;110:{pages} · {DOI.format(d=doi)} · Open access ({lic})'


def ref(text):
    return ('<p class="ref"><b>Source.</b> ' + text + '<br><br><b>About this appraisal.</b> Summarized in our own words for '
            'education; read the original for full methods and supplementary data. This is not medical advice, and no '
            'medicine or treatment should be started, stopped or changed without your doctor.</p>')


TOC_STD = [("bottom-line", "Bottom line"), ("question", "Question"), ("physiology", "Physiology"), ("found", "Results"),
           ("trust", "Trust"), ("here", "In the Philippines"), ("discuss", "Discuss"), ("changed", "Site updates")]

ENTRIES = []

# ---------------------------------------------------------------- 1. Pediatric pre- vs post-filter HDF
ENTRIES.append(dict(
    slug="pre-vs-post-filter-hdf-children",
    short="Pre- vs post-filter hemodiafiltration in children",
    desc="Journal Club appraisal of a randomized crossover trial comparing pre-filter and post-filter hemodiafiltration in 21 children on maintenance dialysis.",
    og="Pre-filter HDF more than doubled convection volume and cleared middle molecules better, but diastolic pressure rose.",
    topic="Pediatric dialysis",
    design="Randomized crossover trial · 4 centers",
    vclass="inf", verdict="Practice-informing",
    title="Pre-filter or post-filter hemodiafiltration for children? A randomized crossover trial",
    dek="In 21 children on maintenance dialysis, giving the replacement fluid before the filter more than doubled convection volume and cleared middle molecules better than giving it after. Diastolic blood pressure went up.",
    cite=cite("Agbas A, et al.", "1558–1570", "10.1016/j.kint.2026.07.032", "CC BY-NC-ND"),
    toc=TOC_STD,
    body="""
  <div class="box bl" id="bottom-line">
    <h2>Bottom line</h2>
    <ol>
      <li>Pre-filter HDF delivered a median <b>36 vs 14 L/m²</b> of convection per session and lowered pre-dialysis α1-microglobulin, β2-microglobulin and myoglobin compared with post-filter HDF, without losing urea clearance or albumin.</li>
      <li>Inflammatory markers (hsCRP, TNF-α, IL-10) were lower on pre-filter HDF, and protein-bound toxins (indoxyl sulfate, p-cresyl sulfate) were removed better.</li>
      <li>Pre-dialysis diastolic pressure was higher by a median of <b>11 mm Hg</b>, tracking larger replacement volumes and higher post-dialysis sodium. If you use pre-filter HDF in children, watch the sodium balance and blood pressure.</li>
    </ol>
  </div>

  <div class="box plain">
    <p class="lbl">In plain words</p>
    <p style="margin:0">Hemodiafiltration (HDF) is a type of dialysis that pushes extra fluid through the filter to wash out larger waste molecules, then replaces that fluid. The replacement fluid can be added before or after the filter. In this study of 21 children, adding it before the filter removed more of the larger wastes and lowered signs of inflammation. But the bottom number of the blood pressure went up in some children, probably from extra salt. The study lasted only 4 weeks for each method, so it does not tell us about long-term health. Your child's dialysis team decides which method suits your child.</p>
  </div>

  <h2 id="question">The question</h2>
  <div class="tbl-wrap"><table class="t"><tbody>
    <tr><th scope="row">Patients</th><td>24 children on maintenance dialysis at 4 pediatric centers (London, Istanbul, Lyon, Heidelberg), February 2021 to November 2022; 21 completed. Median age 15.1 years; 71% girls</td></tr>
    <tr><th scope="row">Intervention</th><td>Pre-filter HDF for 4 weeks</td></tr>
    <tr><th scope="row">Comparison</th><td>Post-filter HDF for 4 weeks, in random order, after a 4-week run-in on post-filter HDF. Machine, dialyzer, blood flow, dialysate flow (2× blood flow) and dialysate composition were kept the same</td></tr>
    <tr><th scope="row">Outcomes</th><td>Primary: α1-microglobulin, a large middle molecule. Secondary: other solutes, inflammation, nutrition markers, blood pressure</td></tr>
  </tbody></table></div>

  <h2 id="physiology">Physiology first: why the site of dilution matters</h2>
  <p>Convection drags solutes across the membrane with water, so it clears middle molecules that diffusion barely touches. How much convection a session can deliver is capped by <b>hemoconcentration</b> inside the dialyzer. As water is pulled out, hematocrit and plasma protein rise toward the outlet, transmembrane pressure climbs and the circuit can clot.</p>
  <ul>
    <li><b>Post-filter HDF</b> replaces fluid after the dialyzer. Blood reaches the membrane undiluted, so every liter filtered carries the most solute. But the filtration fraction must stay low, which caps the volume. That cap bites hardest in children, whose blood flow is lower.</li>
    <li><b>Pre-filter HDF</b> dilutes blood before the dialyzer, lowering inlet hematocrit and oncotic pressure. Much larger volumes become safe. Each liter carries less solute, but the extra volume more than made up for it here.</li>
    <li><b>The sodium catch.</b> Large volumes of replacement fluid are a sodium load. Dilution may also blunt the diffusive gradient that removes sodium, which could explain the higher post-dialysis sodium and diastolic pressure.</li>
  </ul>

  <h2 id="found">What they found</h2>
  <div class="tbl-wrap"><table class="t">
    <thead><tr><th>Outcome</th><th>Pre-filter vs post-filter HDF (median difference, 95% CI)</th></tr></thead>
    <tbody>
      <tr><td>Convection volume per session</td><td class="num">36.2 vs 14.3 L/m²</td></tr>
      <tr><td>Pre-dialysis α1-microglobulin (primary)</td><td class="num">−17.0 mg/L (−27.0 to −3.5)</td></tr>
      <tr><td>Pre-dialysis β2-microglobulin</td><td class="num">−5.19 mg/L (−9.34 to −1.76)</td></tr>
      <tr><td>Pre-dialysis myoglobin</td><td class="num">−76.0 ng/mL (−100 to −44.5)</td></tr>
      <tr><td>Urea Kt/V, serum albumin</td><td class="num">No meaningful difference</td></tr>
      <tr><td>Pre-dialysis systolic BP</td><td class="num">+7.5 mm Hg (−0.5 to 15)</td></tr>
      <tr><td>Pre-dialysis diastolic BP</td><td class="num">+11.0 mm Hg (3.5 to 20.0)</td></tr>
    </tbody>
  </table></div>
  <p class="cap">Reduction ratios for the middle molecules and for indoxyl sulfate and p-cresyl sulfate were also higher on pre-filter HDF. hsCRP, TNF-α and IL-10 were lower.</p>

  <h2 id="trust">How far to trust it</h2>
  <div class="two">
    <div class="box"><h3>Strengths</h3><ul>
      <li>Randomized crossover: each child was their own control</li>
      <li>All other dialysis settings held constant</li>
      <li>Objective laboratory outcomes, powered for the primary end point</li>
      <li>No sequence or carryover effect detected</li>
      <li>Academic funding (European Society for Paediatric Nephrology grant)</li>
    </ul></div>
    <div class="box"><h3>Limitations</h3><ul>
      <li>Only 21 children, mostly teenagers</li>
      <li>4 weeks per arm: no growth, cardiac or quality-of-life outcomes</li>
      <li>Not blinded, including analysis</li>
      <li>Residual kidney function not measured</li>
      <li>One machine and dialyzer platform; results may differ with others</li>
      <li>Blood pressure was a secondary finding</li>
    </ul></div>
  </div>
  <h3>Certainty of evidence, by outcome</h3>
  <div class="tbl-wrap"><table class="t">
    <thead><tr><th>Outcome</th><th>Certainty</th><th>Why</th></tr></thead>
    <tbody>
      <tr><td>Better middle-molecule removal</td><td><span class="cert m">Moderate</span></td><td>Randomized, objective, consistent across solutes; small and short</td></tr>
      <tr><td>Lower inflammation</td><td><span class="cert l">Low</span></td><td>Secondary markers, short exposure</td></tr>
      <tr><td>Higher diastolic BP</td><td><span class="cert l">Low</span></td><td>Secondary, wide interval, plausible mechanism</td></tr>
      <tr><td>Growth, heart and survival</td><td><span class="cert n">No evidence yet</span></td><td>Not measured</td></tr>
    </tbody>
  </table></div>

  <h2 id="here">What it means in the Philippines</h2>
  <p>Few Philippine units dialyze children, and fewer have online HDF with the ultrapure water it requires. For units that do:</p>
  <ol class="dp">
    <li><b>Know your convection volume.</b> If a child on post-filter HDF cannot reach the convection target because blood flow is low, pre-filter HDF is a reasonable way to increase it.</li>
    <li><b>Watch sodium.</b> Check post-dialysis serum sodium and pre-dialysis blood pressure in the first weeks after a switch, and review dialysate sodium if both rise.</li>
    <li><b>Keep the water safe.</b> High-volume convection is only as safe as the water system behind it. See <a href="/guides/dialysis-water-treatment-systems.html">Dialysis water treatment systems</a>.</li>
  </ol>

  <h2 id="discuss">Questions for discussion</h2>
  <ol class="qs">
    <li>Is a lower pre-dialysis β2-microglobulin over 4 weeks a good enough reason to switch a child's modality, without growth or cardiac outcomes?</li>
    <li>How would you separate sodium loading from reduced sodium removal as the cause of the higher diastolic pressure?</li>
    <li>Would these results apply to a 20-kg child with a catheter running at a blood flow of 150 mL/min?</li>
  </ol>

  <h2 id="changed">What we changed on the site</h2>
  <div class="chg">
    <a href="/guides/hemodiafiltration-deep-dive.html"><span class="st">Planned</span><b>Hemodiafiltration deep dive</b>Add pre- vs post-filter physiology and this pediatric trial.</a>
    <a href="/guides/hemodiafiltration-new-standard.html"><span class="st">Planned</span><b>Is hemodiafiltration the new standard?</b>Add a children's section noting the blood pressure signal.</a>
  </div>
""" + ref("Agbas A, Canpolat N, Ranchin B, et al. A randomized cross-over trial of pre- and post-filter hemodiafiltration modalities in children on maintenance dialysis: effects on solute removal and blood pressure. <i>Kidney Int.</i> 2026;110:1558–1570. ClinicalTrials.gov NCT04210154. Funded by a European Society for Paediatric Nephrology research grant. See also the accompanying commentary by Goldstein SL, <i>Kidney Int.</i> 2026;110:1354–1355.")))

# ---------------------------------------------------------------- 2. IgAN dipstick hemoglobinuria
ENTRIES.append(dict(
    slug="dipstick-hemoglobinuria-iga-nephropathy",
    short="Dipstick hemoglobinuria as a marker of active IgA nephropathy",
    desc="Journal Club appraisal of a multicenter cohort of 441 patients linking urine dipstick hemoglobinuria to active lesions on IgA nephropathy biopsy.",
    og="A cheap urine dipstick tracked active inflammation on biopsy in IgA nephropathy better than microscopy or proteinuria did.",
    topic="IgA nephropathy",
    design="Retrospective multicenter cohort",
    vclass="inf", verdict="Practice-informing",
    title="Can a urine dipstick flag active IgA nephropathy?",
    dek="In 441 biopsy-proven cases from the United States, Spain and Italy, each step up in dipstick blood was linked to active inflammatory lesions. Proteinuria tracked scarring instead.",
    cite=cite("Vargas-Brochero MJ, Cara A, et al.", "1493–1503", "10.1016/j.kint.2026.07.021", "CC BY-NC-ND"),
    toc=TOC_STD,
    body="""
  <div class="box bl" id="bottom-line">
    <h2>Bottom line</h2>
    <ol>
      <li>Each one-category rise in dipstick hemoglobin was linked to higher odds of active lesions: mesangial hypercellularity (M1, OR <b>1.77</b>), endocapillary hypercellularity (E1, OR <b>1.75</b>) and crescents (OR <b>1.57</b>).</li>
      <li>For any active lesion, the dipstick (OR 2.28) outperformed red cells on microscopy (1.36) and proteinuria (1.20). Proteinuria instead tracked tubular atrophy and fibrosis.</li>
      <li>The analyses were unadjusted and had no outcome data, so this supports recording dipstick blood at every visit as a cheap activity signal. It does not support treating on the dipstick alone.</li>
    </ol>
  </div>

  <div class="box plain">
    <p class="lbl">In plain words</p>
    <p style="margin:0">In IgA nephropathy, the kidney's filters become inflamed. A simple urine dipstick, the strip that changes color, detects blood in the urine. This study found that more blood on the dipstick went with more active inflammation on the kidney biopsy, while protein in the urine went more with old scarring. The dipstick is cheap and available almost everywhere, so it may help your doctor see whether the disease is active. It does not replace your doctor's full assessment.</p>
  </div>

  <h2 id="question">The question</h2>
  <div class="tbl-wrap"><table class="t"><tbody>
    <tr><th scope="row">Patients</th><td>441 adults with native-kidney, biopsy-proven IgA nephropathy and a urinalysis within 2 weeks before biopsy, 2015–2025, from Mayo Clinic (USA) and centers in Spain and Italy</td></tr>
    <tr><th scope="row">Exposure</th><td>Dipstick hemoglobin and microscopic red cells (both graded), and proteinuria in g/day</td></tr>
    <tr><th scope="row">Comparison</th><td>Between grades; each cohort analyzed separately, then pooled</td></tr>
    <tr><th scope="row">Outcomes</th><td>Oxford MEST-C lesions on the same biopsy: active (M1, E1, crescents) and chronic (segmental sclerosis, tubular atrophy/interstitial fibrosis)</td></tr>
  </tbody></table></div>

  <h2 id="physiology">Physiology first: what each urine sign is telling you</h2>
  <ul>
    <li><b>Blood comes from breaks in the capillary wall.</b> Endocapillary proliferation, necrosis and crescents rupture the glomerular basement membrane, letting red cells through. That is active inflammation.</li>
    <li><b>The dipstick sees heme, not cells.</b> Its peroxidase reaction detects hemoglobin from intact red cells and from cells that have already burst. Red cells in a sample that sits for hours lyse and vanish from microscopy, but the dipstick still turns positive.</li>
    <li><b>Protein reflects both injury and scarring.</b> A leaky filter from active disease and a scarred, hyperfiltering kidney both lose protein, so proteinuria cannot tell them apart. That fits the finding that it tracked chronic lesions.</li>
  </ul>

  <h2 id="found">What they found</h2>
  <div class="tbl-wrap"><table class="t">
    <thead><tr><th>Lesion</th><th>Dipstick hemoglobin</th><th>Microscopic hematuria</th></tr></thead>
    <tbody>
      <tr><td>M1 (mesangial)</td><td class="num">1.77 (1.25–2.51)</td><td class="num">1.24 (1.14–1.35)</td></tr>
      <tr><td>E1 (endocapillary)</td><td class="num">1.75 (1.44–2.11)</td><td class="num">1.22 (1.13–1.31)</td></tr>
      <tr><td>Crescents (C1/C2)</td><td class="num">1.57 (1.20–2.07)</td><td class="num">1.18 (1.09–1.28)</td></tr>
      <tr><td>Any active lesion (M1, E1 and/or C)</td><td class="num">2.28 (1.76–2.97)</td><td class="num">1.36 (1.22–1.51)</td></tr>
    </tbody>
  </table></div>
  <p class="cap">Pooled odds ratios (95% CI) per one-category increase. Proteinuria: OR 1.20 (1.04–1.38) for any active lesion and 1.35 (1.20–1.52) for tubular atrophy/interstitial fibrosis. Neither blood measure was linked to chronic lesions.</p>

  <h2 id="trust">How far to trust it</h2>
  <div class="two">
    <div class="box"><h3>Strengths</h3><ul>
      <li>Three countries and four centers, with consistent findings in each</li>
      <li>Urine tested within 2 weeks before biopsy</li>
      <li>Standard Oxford scoring</li>
      <li>Tests a cheap, universal measurement</li>
      <li>No competing interests declared</li>
    </ul></div>
    <div class="box"><h3>Limitations</h3><ul>
      <li>Retrospective, with unadjusted models</li>
      <li>No follow-up: we don't know whether the dipstick predicts outcomes or treatment response</li>
      <li>No Asian cohorts, though IgA nephropathy is especially common in Asia</li>
      <li>Dipstick interference: myoglobin, vitamin C, heavy proteinuria</li>
      <li>Microscopy methods differed between centers</li>
    </ul></div>
  </div>
  <h3>Certainty of evidence, by outcome</h3>
  <div class="tbl-wrap"><table class="t">
    <thead><tr><th>Outcome</th><th>Certainty</th><th>Why</th></tr></thead>
    <tbody>
      <tr><td>Dipstick blood tracks active lesions</td><td><span class="cert l">Low</span></td><td>Observational and unadjusted, but consistent across cohorts</td></tr>
      <tr><td>Dipstick blood predicts outcomes or response</td><td><span class="cert n">No evidence here</span></td><td>Not studied</td></tr>
    </tbody>
  </table></div>

  <h2 id="here">What it means in the Philippines</h2>
  <p>Biopsy access is limited and repeat biopsy is rare, so a cheap signal of activity is valuable here.</p>
  <ol class="dp">
    <li><b>Record the dipstick grade at every visit,</b> next to the urine protein-to-creatinine ratio and eGFR, so the trend is visible.</li>
    <li><b>Use a fresh, clean sample,</b> and rule out menstruation, urinary infection, heavy exercise, myoglobinuria and high-dose vitamin C before reading too much into it.</li>
    <li><b>Treat a rising dipstick as a prompt, not a prescription.</b> Persistent heavy hemoglobinuria with rising protein or falling eGFR is a reason to reassess for active disease, possibly with a repeat biopsy. It is not a stand-alone reason to start immunosuppression.</li>
  </ol>
  <p>See the <a href="/guides/igan-guide.html">IgA nephropathy guide</a> and <a href="/guides/hematuria-blood-in-urine.html">Blood in the urine</a>.</p>

  <h2 id="discuss">Questions for discussion</h2>
  <ol class="qs">
    <li>Would you add dipstick hemoglobinuria to your IgA nephropathy follow-up flowsheet? What would make you act on it?</li>
    <li>The analyses were unadjusted. Which confounders worry you most?</li>
    <li>Would the same association hold in East and Southeast Asian patients, who often present differently?</li>
  </ol>

  <h2 id="changed">What we changed on the site</h2>
  <div class="chg">
    <a href="/guides/igan-guide.html"><span class="st">Planned</span><b>IgA nephropathy guide</b>Add dipstick hemoglobinuria as an activity marker in the monitoring section.</a>
    <a href="/guides/hematuria-blood-in-urine.html"><span class="st">Planned</span><b>Blood in the urine</b>Add "why the dipstick and the microscope can disagree".</a>
  </div>
""" + ref("Vargas-Brochero MJ, Cara A, Angioi A, et al. A multi-center cohort study evaluated hemoglobinuria as a marker of inflammation in IgA nephropathy. <i>Kidney Int.</i> 2026;110:1493–1503. The authors declared no competing interests.")))

# ---------------------------------------------------------------- 3. Testosterone and measured GFR
ENTRIES.append(dict(
    slug="testosterone-measured-gfr-men",
    short="Testosterone and measured GFR decline in men",
    desc="Journal Club appraisal of the RENIS cohort: endogenous testosterone was not linked to age-related decline in iohexol-measured GFR in 800 middle-aged men.",
    og="Over 11 years of measured GFR, men's own testosterone levels did not speed kidney function loss.",
    topic="Kidney function testing",
    design="Population cohort · measured GFR",
    vclass="inf", verdict="Practice-informing",
    title="Does a man's testosterone speed up kidney aging? Eleven years of measured GFR",
    dek="In 800 healthy Norwegian men aged 50–62, testosterone and SHBG were linked to a slightly higher GFR at baseline but not to how fast GFR fell over a median of 10.9 years.",
    cite=cite("Saastad V, et al.", "1473–1482", "10.1016/j.kint.2026.07.030", "CC BY"),
    toc=TOC_STD,
    body="""
  <div class="box bl" id="bottom-line">
    <h2>Bottom line</h2>
    <ol>
      <li>With GFR <b>measured</b> by iohexol clearance up to three times, neither total testosterone, free testosterone nor SHBG was linked to faster age-related GFR decline.</li>
      <li>Higher total testosterone and SHBG went with a slightly higher baseline GFR, about 0.3 mL/min per nmol/L of testosterone.</li>
      <li>A man's natural testosterone level is not a reason for kidney concern. The study says nothing about testosterone therapy or anabolic steroids.</li>
    </ol>
  </div>

  <div class="box plain">
    <p class="lbl">In plain words</p>
    <p style="margin:0">Some earlier studies suggested that testosterone, the main male hormone, might make the kidneys age faster. Those studies used creatinine, a blood test that also rises with muscle, and testosterone builds muscle. This study measured kidney filtering directly, the most accurate way, in 800 healthy men for about 11 years. Their natural testosterone levels made no difference to how fast their kidneys slowed down. This does not apply to testosterone injections or muscle-building steroids.</p>
  </div>

  <h2 id="question">The question</h2>
  <div class="tbl-wrap"><table class="t"><tbody>
    <tr><th scope="row">Population</th><td>800 men aged 50–62 from the general population of Tromsø, Norway, without self-reported cardiovascular disease, diabetes or kidney disease (Renal Iohexol Clearance Survey)</td></tr>
    <tr><th scope="row">Exposure</th><td>Baseline total testosterone, free testosterone and SHBG</td></tr>
    <tr><th scope="row">Comparison</th><td>Across hormone levels</td></tr>
    <tr><th scope="row">Outcomes</th><td>Iohexol-measured GFR in 2007–09, 2013–15 (656 men) and 2018–20 (578 men); slope of decline and "accelerated decline" (the steepest 10%, ≥1.64 mL/min/1.73 m² per year)</td></tr>
  </tbody></table></div>

  <h2 id="physiology">Physiology first: why testosterone was a suspect</h2>
  <ul>
    <li><b>The biological case.</b> In animal studies, androgens activate the renin-angiotensin system, raise glomerular pressure and promote tubular injury and fibrosis. Men also tend to lose kidney function faster than women in CKD.</li>
    <li><b>The measurement problem.</b> Testosterone builds muscle, muscle makes creatinine, and more creatinine lowers creatinine-based eGFR without any change in true filtration. Cystatin C has its own non-GFR influences, such as smoking and obesity, which also travel with testosterone.</li>
    <li><b>The fix.</b> Measuring GFR directly with iohexol clearance removes both biases. That is what makes this cohort valuable.</li>
  </ul>

  <h2 id="found">What they found</h2>
  <div class="tbl-wrap"><table class="t">
    <thead><tr><th>Hormone</th><th>Baseline measured GFR</th><th>Yearly change in measured GFR</th></tr></thead>
    <tbody>
      <tr><td>Total testosterone (per 1 nmol/L)</td><td class="num">+0.27 (0.09 to 0.45)</td><td class="num">−0.02 (−0.04 to 0.01)</td></tr>
      <tr><td>SHBG (per 10 nmol/L)</td><td class="num">+0.79 (0.18 to 1.41)</td><td class="num">−0.04 (−0.12 to 0.05)</td></tr>
    </tbody>
  </table></div>
  <p class="cap">mL/min/1.73 m² (95% CI), multivariable-adjusted. Free testosterone was also not linked to decline. Creatinine-, cystatin C- and combined eGFR gave broadly similar results in this cohort.</p>

  <div class="box warn">
    <h3>Teaching point: a null result that cleans up a hypothesis</h3>
    <p style="margin:0">The concern about testosterone grew out of creatinine-based studies. Here, measured GFR shows no link with decline, and in these mostly healthy men the eGFR equations agreed with it. Muscle-mass bias did not explain the earlier signal in this cohort, but it still matters for an individual patient: in a very muscular man, or one on testosterone, creatinine-based eGFR can underestimate true GFR. See <a href="/guides/how-to-properly-assess-kidney-function.html">How to properly assess kidney function</a>.</p>
  </div>

  <h2 id="trust">How far to trust it</h2>
  <div class="two">
    <div class="box"><h3>Strengths</h3><ul>
      <li>Measured GFR, repeated up to three times</li>
      <li>Long follow-up (median 10.9 years)</li>
      <li>Representative population sample</li>
      <li>Publicly funded; no competing interests declared</li>
    </ul></div>
    <div class="box"><h3>Limitations</h3><ul>
      <li>Hormones measured once</li>
      <li>Northern European men only; no women</li>
      <li>Healthy at baseline: does not apply to CKD</li>
      <li>Observational: residual confounding possible</li>
      <li>No dietary data</li>
    </ul></div>
  </div>
  <h3>Certainty of evidence, by outcome</h3>
  <div class="tbl-wrap"><table class="t">
    <thead><tr><th>Outcome</th><th>Certainty</th><th>Why</th></tr></thead>
    <tbody>
      <tr><td>Natural testosterone does not speed GFR decline in healthy men</td><td><span class="cert m">Moderate</span></td><td>Gold-standard GFR, long follow-up, narrow intervals; one cohort</td></tr>
      <tr><td>Effect of testosterone therapy or anabolic steroids</td><td><span class="cert n">No evidence here</span></td><td>Not studied</td></tr>
    </tbody>
  </table></div>

  <h2 id="here">What it means in the Philippines</h2>
  <ol class="dp">
    <li><b>Reassure men about their own hormones.</b> A naturally high or low testosterone level is not a kidney risk factor on this evidence.</li>
    <li><b>Separate natural hormones from supplements.</b> Anabolic steroids, unregulated "boosters" and high-protein supplement stacks are a different question. See <a href="/guides/muscle-building-supplements-ckd.html">Muscle-building supplements and CKD</a>.</li>
    <li><b>Pick the right test for muscular men.</b> Measured GFR is rarely available locally. When creatinine-based eGFR looks low in a very muscular man, check cystatin C with the <a href="/guides/calc-egfr-cystatin.html">cystatin C eGFR calculator</a> before labeling him with CKD.</li>
  </ol>

  <h2 id="discuss">Questions for discussion</h2>
  <ol class="qs">
    <li>If testosterone does not drive decline, why do men with CKD tend to progress faster than women?</li>
    <li>How would you test the same question in patients who already have CKD?</li>
    <li>What would it take to settle whether testosterone therapy is safe for the kidneys?</li>
  </ol>

  <h2 id="changed">What we changed on the site</h2>
  <div class="chg">
    <a href="/guides/how-to-properly-assess-kidney-function.html"><span class="st">Planned</span><b>How to properly assess kidney function</b>Add this study as an example of measured GFR settling a creatinine-based question.</a>
    <a href="/guides/calc-which-kidney-test.html"><span class="st">Planned</span><b>Which kidney test?</b>Add "very muscular or on testosterone" as a trigger for cystatin C.</a>
  </div>
""" + ref("Saastad V, Rinde LB, Enoksen ITT, Grimnes G, Eriksen BO, Melsom T. The Renal Iohexol Clearance Survey examined whether testosterone is a risk factor for age-related measured glomerular filtration rate decline in males. <i>Kidney Int.</i> 2026;110:1473–1482. Funded by the Northern Norway Regional Health Authority and the University Hospital of North Norway; no competing interests declared.")))

# ---------------------------------------------------------------- 4. CAKUT whole-genome sequencing
ENTRIES.append(dict(
    slug="cakut-whole-genome-sequencing",
    short="Whole-genome sequencing in CAKUT",
    desc="Journal Club appraisal of whole-genome sequencing in 1,052 people with congenital anomalies of the kidney and urinary tract from the UK 100,000 Genomes Project.",
    og="Genome sequencing found a single-gene cause in only 4.9% of CAKUT. Family history, consanguinity and extra-renal features predicted who to test.",
    topic="Congenital kidney disease",
    design="Genomic cohort · 1,052 patients",
    vclass="inf", verdict="Practice-informing",
    title="Whole-genome sequencing in congenital kidney anomalies: who is worth testing?",
    dek="In 1,052 people with CAKUT, genome sequencing found a single-gene cause in only 4.9%. The yield roughly doubled or tripled with a family history, parental consanguinity or features outside the kidney.",
    cite=cite("Chan MMY, et al.", "1536–1546", "10.1016/j.kint.2026.07.037", "CC BY"),
    toc=TOC_STD,
    body="""
  <div class="box bl" id="bottom-line">
    <h2>Bottom line</h2>
    <ol>
      <li>Whole-genome sequencing gave a monogenic diagnosis in <b>4.9%</b> of CAKUT overall, <b>7.4%</b> in kidney agenesis or hypodysplasia and <b>11.1%</b> in cystic kidney dysplasia.</li>
      <li>A diagnosis was more likely with a family history (OR 2.2), parental consanguinity (OR 3.0) or extra-renal features (OR 3.1). These are the patients to test first.</li>
      <li>Much of CAKUT's heritability appears to lie in common and low-frequency variants (about 23%, with wide uncertainty), not in single genes. A negative test does not mean "not genetic".</li>
    </ol>
  </div>

  <div class="box plain">
    <p class="lbl">In plain words</p>
    <p style="margin:0">Some babies are born with kidneys or urinary tracts that did not form normally. This is called CAKUT, and it is the most common reason children and young adults need dialysis. Researchers read the full genetic code of more than 1,000 people with CAKUT. A single faulty gene explained it in only about 1 in 20. A gene cause was more likely when relatives had kidney problems, when the parents were related by blood, or when other body parts such as the eyes or ears were also affected. Genetic testing is most worth doing in those families.</p>
  </div>

  <h2 id="question">The question</h2>
  <div class="tbl-wrap"><table class="t"><tbody>
    <tr><th scope="row">Patients</th><td>1,052 unrelated people with CAKUT recruited to the UK 100,000 Genomes Project. People with a known genetic cause were excluded, and some were pre-screened for HNF1B and SALL1</td></tr>
    <tr><th scope="row">Test</th><td>Whole-genome sequencing with a panel-based diagnostic pipeline, plus association testing against 25,205 ancestry-matched controls (813 cases)</td></tr>
    <tr><th scope="row">Outcomes</th><td>Diagnostic yield, clinical predictors of a diagnosis, new risk loci and heritability</td></tr>
  </tbody></table></div>

  <h2 id="physiology">Physiology first: how the kidney forms, and why genes only explain part of it</h2>
  <p>The kidney forms when the ureteric bud grows into the metanephric mesenchyme and the two signal back and forth, branching the collecting system and inducing nephrons. Transcription factors such as PAX2 and HNF1B steer this program early. A fault at any step can produce agenesis, hypodysplasia, cysts, obstruction or reflux.</p>
  <ul>
    <li><b>Single genes</b> with strong effects cause a minority of cases, often with features in other organs that use the same developmental genes. Examples are the eye (PAX2), and the pancreas and genital tract (HNF1B).</li>
    <li><b>Many small-effect variants</b>, plus the fetal environment, likely explain much of the rest. That is why most patients test negative.</li>
    <li><b>Incomplete penetrance and variable expression</b> mean an affected parent may have only a small kidney or no visible anomaly.</li>
  </ul>

  <h2 id="found">What they found</h2>
  <div class="tbl-wrap"><table class="t">
    <thead><tr><th>Finding</th><th>Result</th></tr></thead>
    <tbody>
      <tr><td>Monogenic diagnosis, all CAKUT</td><td class="num">4.9%</td></tr>
      <tr><td>Kidney agenesis or hypodysplasia</td><td class="num">7.4%</td></tr>
      <tr><td>Cystic kidney dysplasia</td><td class="num">11.1%</td></tr>
      <tr><td>Predictor: family history</td><td class="num">OR 2.2 (1.1–4.4)</td></tr>
      <tr><td>Predictor: consanguinity</td><td class="num">OR 3.0 (1.2–6.9)</td></tr>
      <tr><td>Predictor: extra-renal features</td><td class="num">OR 3.1 (1.7–5.7)</td></tr>
      <tr><td>Heritability from common and low-frequency variants</td><td class="num">23% (1–45%)</td></tr>
    </tbody>
  </table></div>
  <p class="cap">HNF1B (including 17q12 deletions) and PAX2 were among the genes most often found. A new risk locus at 6q16.3 needs replication. A polygenic risk score for posterior urethral valves was validated in a separate European cohort.</p>

  <h2 id="trust">How far to trust it</h2>
  <div class="two">
    <div class="box"><h3>Strengths</h3><ul>
      <li>Large cohort with whole genomes, not just exomes</li>
      <li>Standardized national interpretation pipeline</li>
      <li>Ancestry-matched controls</li>
      <li>Public research funding</li>
    </ul></div>
    <div class="box"><h3>Limitations</h3><ul>
      <li>Known genetic causes excluded, so the yield underestimates testing in unselected patients</li>
      <li>Phenotyping depended on recruiting clinicians</li>
      <li>Mostly European ancestry; consanguinity patterns differ elsewhere</li>
      <li>Unknown how many eligible patients were never recruited</li>
    </ul></div>
  </div>
  <h3>Certainty of evidence, by outcome</h3>
  <div class="tbl-wrap"><table class="t">
    <thead><tr><th>Outcome</th><th>Certainty</th><th>Why</th></tr></thead>
    <tbody>
      <tr><td>Low yield in isolated, nonfamilial CAKUT</td><td><span class="cert m">Moderate</span></td><td>Large cohort, genome-wide; selection lowers the yield somewhat</td></tr>
      <tr><td>Clinical predictors of a positive test</td><td><span class="cert m">Moderate</span></td><td>Biologically coherent; wide intervals</td></tr>
      <tr><td>New locus and heritability estimates</td><td><span class="cert l">Low</span></td><td>Need replication; very wide intervals</td></tr>
    </tbody>
  </table></div>

  <h2 id="here">What it means in the Philippines</h2>
  <p>Genetic testing here is usually sent abroad and paid out of pocket, so choosing who to test matters even more.</p>
  <ol class="dp">
    <li><b>Test first when the yield is highest:</b> a family history of kidney disease or CAKUT, parents related by blood, or extra-renal features. Look for eye anomalies such as coloboma, ear or hearing problems, genital tract anomalies, early diabetes, low magnesium or gout.</li>
    <li><b>Ask what a result would change.</b> An HNF1B diagnosis prompts screening for diabetes, hypomagnesemia and liver enzymes. PAX2 prompts an eye examination. Either can decide whether a relative can safely donate a kidney.</li>
    <li><b>For isolated, nonfamilial CAKUT,</b> a careful family history and a kidney ultrasound of parents and siblings may be the more practical first step.</li>
  </ol>
  <p>See <a href="/guides/ckd-children-young-adults.html">CKD in children and young adults</a> and <a href="/guides/born-small-kidneys-for-life.html">Born small, kidneys for life</a>.</p>

  <h2 id="discuss">Questions for discussion</h2>
  <ol class="qs">
    <li>With a 4.9% yield, when is genome sequencing worth the cost for a family paying out of pocket?</li>
    <li>How would you counsel a family whose child tests negative?</li>
    <li>Should a living related donor for a young adult with CAKUT be genetically tested before donation?</li>
  </ol>

  <h2 id="changed">What we changed on the site</h2>
  <div class="chg">
    <a href="/guides/ckd-children-young-adults.html"><span class="st">Planned</span><b>CKD in children and young adults</b>Add a "who to send for genetic testing" box.</a>
    <a href="/guides/kidney-transplant.html"><span class="st">Planned</span><b>Kidney transplant</b>Add a note on genetic evaluation of related donors when CAKUT runs in the family.</a>
  </div>
""" + ref("Chan MMY, et al. Whole genome sequencing characterizes monogenic and polygenic contributions to congenital anomalies of the kidneys and urinary tract. <i>Kidney Int.</i> 2026;110:1536–1546. Funded by Kidney Research UK, the UK Medical Research Council, the NIHR and other academic grants.")))

# ---------------------------------------------------------------- 5. TRIDENT classification
ENTRIES.append(dict(
    slug="trident-diabetic-nephropathy-classification",
    short="TRIDENT: a fifth class of diabetic nephropathy",
    desc="Journal Club appraisal of the TRIDENT biopsy cohort, which proposes adding a high-risk class 5 (visceral epithelial hyperplasia) to the diabetic nephropathy classification.",
    og="A new biopsy class marked by podocyte-area hyperplasia picked out the fastest-progressing diabetic nephropathy.",
    topic="Diabetic kidney disease",
    design="Prospective biopsy cohort · external validation",
    vclass="pro", verdict="Promising, not ready",
    title="A fifth class of diabetic nephropathy? What the TRIDENT biopsies add",
    dek="Among 176 people with diabetes who had a kidney biopsy, a subgroup with visceral epithelial hyperplasia progressed fastest. Adding it to the standard classification modestly improved prediction.",
    cite=cite("Mohandes S, et al.", "1504–1517", "10.1016/j.kint.2026.07.028", "CC BY-NC-ND"),
    toc=TOC_STD,
    body="""
  <div class="box bl" id="bottom-line">
    <h2>Bottom line</h2>
    <ol>
      <li>The standard Renal Pathology Society (RPS) classes 3 and 4 had no significant difference in kidney survival. A new <b>class 5</b>, defined by visceral epithelial hyperplasia, singled out the worst outcomes; every class 5 patient reached the composite end point within 30 months.</li>
      <li>The gain in prediction was modest: C statistic 0.67 vs 0.65, and two-year AUC 0.75 vs 0.71. Results held in an external cohort of 101 patients.</li>
      <li>It is a useful finding to ask the pathologist about, but too small and new to change classification or treatment yet.</li>
    </ol>
  </div>

  <div class="box plain">
    <p class="lbl">In plain words</p>
    <p style="margin:0">When diabetes damages the kidneys, doctors sometimes take a small sample (a biopsy) and grade the damage from 1 to 4. Researchers found that some patients in the worst grades had an extra feature: the cells lining the kidney's filters were overgrowing. Those patients lost kidney function fastest. If confirmed, this could help doctors warn and prepare these patients earlier. It is not yet part of standard reports.</p>
  </div>

  <h2 id="question">The question</h2>
  <div class="tbl-wrap"><table class="t"><tbody>
    <tr><th scope="row">Patients</th><td>176 people with diabetes having a clinically indicated kidney biopsy at more than 20 US centers (TRIDENT, prospective); external validation in 101 patients from the University of North Carolina</td></tr>
    <tr><th scope="row">Approach</th><td>Light microscopy features scored and grouped by unsupervised clustering, then compared with the RPS classification</td></tr>
    <tr><th scope="row">Outcomes</th><td>Death, dialysis or a fall in eGFR of 40% or more</td></tr>
  </tbody></table></div>

  <h2 id="physiology">Physiology first: what "visceral epithelial hyperplasia" means</h2>
  <ul>
    <li><b>Podocytes cannot divide.</b> They are the visceral epithelial cells of the glomerulus. Under metabolic and mechanical stress from hyperglycemia and hyperfiltration, they hypertrophy, then detach and are lost in the urine.</li>
    <li><b>Hyperplasia signals that repair has turned into injury.</b> Proliferating epithelial cells on the glomerular tuft, likely including activated parietal epithelial cells, mark severe podocyte stress. A similar process drives collapsing and sclerosing lesions.</li>
    <li><b>This can sit on top of nodules and sclerosis.</b> Class 5 came only from biopsies already graded class 3 (11%) or class 4 (13%). It identifies the most active process within advanced disease.</li>
  </ul>

  <h2 id="found">What they found</h2>
  <div class="tbl-wrap"><table class="t">
    <thead><tr><th>Measure</th><th>RPS</th><th>RPS-TRIDENT modification</th></tr></thead>
    <tbody>
      <tr><td>C statistic (composite outcome)</td><td class="num">0.65</td><td class="num">0.67</td></tr>
      <tr><td>AUC at 1 year</td><td class="num">0.65</td><td class="num">0.68</td></tr>
      <tr><td>AUC at 2 years</td><td class="num">0.71</td><td class="num">0.75</td></tr>
    </tbody>
  </table></div>
  <p class="cap">Class 5 separated from class 3 (P = 0.002) but only borderline from class 4 (P = 0.056). Decision-curve analysis showed higher net benefit. The external cohort had a mean eGFR of 33 and proteinuria of 5.8 g/g.</p>

  <h2 id="trust">How far to trust it</h2>
  <div class="two">
    <div class="box"><h3>Strengths</h3><ul>
      <li>Prospective, multicenter biopsy cohort</li>
      <li>Hard outcomes, adjusted for the kidney failure risk equation</li>
      <li>External validation cohort</li>
      <li>Builds on the existing classification instead of replacing it</li>
    </ul></div>
    <div class="box"><h3>Limitations</h3><ul>
      <li>Small; class 5 is a small subgroup</li>
      <li>Biopsied patients are selected (atypical course or suspicion of other disease)</li>
      <li>One pathologist scored the derivation cohort</li>
      <li>Borderline separation from class 4</li>
      <li>Modest gain in discrimination</li>
      <li>Senior author reports wide industry research support</li>
    </ul></div>
  </div>
  <h3>Certainty of evidence, by outcome</h3>
  <div class="tbl-wrap"><table class="t">
    <thead><tr><th>Outcome</th><th>Certainty</th><th>Why</th></tr></thead>
    <tbody>
      <tr><td>Class 5 marks fastest progression</td><td><span class="cert l">Low</span></td><td>Small subgroup, single-scorer derivation, partly validated</td></tr>
      <tr><td>Better prediction than RPS</td><td><span class="cert l">Low</span></td><td>Small gain; needs independent replication</td></tr>
      <tr><td>Changes treatment</td><td><span class="cert n">No evidence</span></td><td>Not studied</td></tr>
    </tbody>
  </table></div>

  <h2 id="here">What it means in the Philippines</h2>
  <ol class="dp">
    <li><b>Ask your pathologist.</b> When a diabetic patient's biopsy shows class 3 or 4 disease, ask whether visceral epithelial hyperplasia is present and how much.</li>
    <li><b>Use it for counseling and planning, not therapy.</b> If present, discuss a likely faster course and start kidney replacement planning earlier. Use the <a href="/guides/calc-kfre.html">KFRE</a> as well. See <a href="/guides/dialysis-coming-pre-eskd.html">When dialysis is coming</a>.</li>
    <li><b>The treatment pillars don't change.</b> RAS blockade, SGLT2 inhibitors, finerenone where indicated and GLP-1 receptor agonists remain the foundation regardless of class.</li>
  </ol>
  <p>See <a href="/guides/diabetes-kidney-disease-not-always-diabetic.html">Diabetes and kidney disease: not always diabetic</a>.</p>

  <h2 id="discuss">Questions for discussion</h2>
  <ol class="qs">
    <li>Is a C statistic gain from 0.65 to 0.67 clinically meaningful?</li>
    <li>Could class 5 be a form of superimposed collapsing or FSGS-like injury rather than diabetic disease itself?</li>
    <li>Would you biopsy more diabetic patients if this class were confirmed?</li>
  </ol>

  <h2 id="changed">What we changed on the site</h2>
  <div class="chg">
    <a href="/guides/diabetes-kidney-disease-not-always-diabetic.html"><span class="st">Planned</span><b>Diabetes and kidney disease: not always diabetic</b>Add a short note on the RPS classes and the proposed class 5.</a>
    <a href="/guides/nephrology-atlas-pathology.html"><span class="st">Planned</span><b>Atlas: biopsy cases</b>Add an original illustration of visceral epithelial hyperplasia.</a>
  </div>
""" + ref("Mohandes S, Nast CC, Mottl A, et al.; TRIDENT Consortium. Improving the histologic classification of advanced diabetic nephropathy based on the Transformative Research in Diabetic Nephropathy (TRIDENT) findings. <i>Kidney Int.</i> 2026;110:1504–1517. Funded by the TRIDENT consortium; individual author support is listed in the paper.")))

# ---------------------------------------------------------------- 6. Fluconazole in congenital AVP resistance
ENTRIES.append(dict(
    slug="fluconazole-nephrogenic-diabetes-insipidus",
    short="Fluconazole for congenital nephrogenic diabetes insipidus",
    desc="Journal Club appraisal of a small intervention study: fluconazole did not reduce urine output in adults with AVPR2-related arginine vasopressin resistance.",
    og="A promising idea from mice failed in patients: fluconazole did not reduce urine output in congenital nephrogenic diabetes insipidus.",
    topic="Water balance",
    design="Open-label intervention · 5 patients",
    vclass="inf", verdict="Practice-informing",
    title="Fluconazole for congenital nephrogenic diabetes insipidus: a negative result worth knowing",
    dek="In five men with AVPR2-related arginine vasopressin resistance, two to three weeks of fluconazole did not reduce urine output or improve urine concentration, despite therapeutic drug levels.",
    cite=cite("Mortensen LA, et al.", "1594–1601", "10.1016/j.kint.2026.08.024", "CC BY"),
    toc=[("bottom-line", "Bottom line"), ("physiology", "Physiology"), ("found", "Results"), ("trust", "Trust"), ("here", "In practice")],
    body="""
  <div class="box bl" id="bottom-line">
    <h2>Bottom line</h2>
    <ol>
      <li>Fluconazole 400 mg daily for 14–21 days did not change 24-hour urine output (median <b>+0.8 L</b>, range −3.6 to +5.7) or urine osmolality (median <b>−3 mOsm/kg</b>), and did not improve the water deprivation test.</li>
      <li>The drug reached therapeutic levels in blood and urine, so the failure was not underdosing.</li>
      <li>Do not use fluconazole off-label for this condition. Standard management remains the mainstay.</li>
    </ol>
  </div>

  <div class="box plain">
    <p class="lbl">In plain words</p>
    <p style="margin:0">In this inherited condition, the kidneys ignore the hormone that tells them to save water, so people pass huge amounts of urine and get thirsty and dehydrated easily. In mice, an antifungal medicine called fluconazole seemed to help the kidneys save water. In this study of five men, it did not help. Keep following the plan your doctor gave you, especially drinking enough water.</p>
  </div>

  <h2 id="physiology">Physiology first: why anyone tried an antifungal</h2>
  <p>Vasopressin binds the V2 receptor (encoded by <i>AVPR2</i>, on the X chromosome) on collecting duct cells. This raises cAMP and inserts aquaporin-2 water channels into the cell membrane facing the urine. When the receptor is broken, the cells cannot respond, and urine stays dilute no matter how much vasopressin is present. The condition is now called arginine vasopressin resistance (AVP-R) rather than nephrogenic diabetes insipidus. Treatments under study try to bypass the receptor and move aquaporin-2 into place some other way. In laboratory and mouse studies, fluconazole appeared to do that.</p>

  <h2 id="found">What they found</h2>
  <div class="tbl-wrap"><table class="t">
    <thead><tr><th>Measure</th><th>Change after fluconazole (median, range)</th></tr></thead>
    <tbody>
      <tr><td>24-hour urine output</td><td class="num">+0.8 L (−3.6 to +5.7)</td></tr>
      <tr><td>Urine osmolality</td><td class="num">−3 mOsm/kg (−78 to +25)</td></tr>
      <tr><td>Plasma fluconazole level</td><td class="num">13.7 µg/mL (12.1 to 24.4)</td></tr>
      <tr><td>Urine fluconazole level</td><td class="num">28.6 µg/mL (22.4 to 34.7)</td></tr>
    </tbody>
  </table></div>
  <p class="cap">Urination frequency did not change. During water deprivation, weight loss, urine concentration and copeptin responses were similar before and after treatment.</p>

  <h2 id="trust">How far to trust it</h2>
  <p><b>Strengths:</b> genetically confirmed patients, drug levels measured, repeated water deprivation testing with each patient as their own control, academic funding. <b>Limitations:</b> only five men, no placebo or blinding, short exposure, adults only.</p>
  <p>Five patients cannot rule out a small effect. But the absence of any consistent signal with adequate drug levels makes a large, clinically useful effect unlikely. <span class="cert l">Low certainty</span> for "no meaningful benefit"; enough to stop off-label use.</p>
  <div class="box warn">
    <h3>Teaching point: why negative studies belong in a journal club</h3>
    <p style="margin:0">Drug repurposing ideas spread quickly once a mouse study is published. A small, honest negative study in patients saves others from trying the drug off-label, with its interactions and liver risks, and redirects research. It deserves the same attention as a positive trial.</p>
  </div>

  <h2 id="here">What it means in practice</h2>
  <ol class="dp">
    <li><b>Free access to water</b> at all times, and extra care during illness, heat and surgery, when dehydration and hypernatremia develop fast.</li>
    <li><b>Lower the solute load</b> with a low-sodium, moderate-protein diet, so less water is needed to excrete it.</li>
    <li><b>Medicines with evidence:</b> a thiazide, sometimes with amiloride or an NSAID under monitoring, reduces urine volume.</li>
  </ol>
  <p>See <a href="/guides/dysnatremia.html">Dysnatremia</a> and the <a href="/guides/calc-free-water-deficit.html">free water deficit calculator</a>.</p>

  <h2 id="changed">What we changed on the site</h2>
  <div class="chg">
    <a href="/guides/dysnatremia.html"><span class="st">Planned</span><b>Dysnatremia</b>Add the AVP-R terminology and a note that fluconazole did not work.</a>
  </div>
""" + ref("Mortensen LA, Bistrup C, Rittig S, et al. Impact of fluconazole in vasopressin 2 receptor–related congenital arginine vasopressin resistance. <i>Kidney Int.</i> 2026;110:1594–1601. Funded by the Region of Southern Denmark Research Fund and German research grants.")))

# ---------------------------------------------------------------- 7. Evidence watch: avacopan
ENTRIES.append(dict(
    slug="avacopan-advocate-retraction",
    short="Evidence watch: avacopan after the ADVOCATE retraction",
    desc="Journal Club evidence watch on the retraction of the ADVOCATE trial of avacopan in ANCA-associated vasculitis and KDIGO's response.",
    og="The trial behind avacopan was retracted. What changed, what KDIGO said, and what it means for treating ANCA vasculitis.",
    topic="ANCA-associated vasculitis",
    design="KDIGO statement · regulatory update",
    vclass="ew", verdict="Evidence watch",
    title="Evidence watch: avacopan after the ADVOCATE retraction",
    dek="The single trial that supported avacopan for ANCA-associated vasculitis has been retracted over data manipulation. KDIGO will re-review the drug before deciding its place in the guideline.",
    cite=('Rovin BH, Jayne DRW, Sanders JF, Tesar V, Floege J. <i>Kidney Int.</i> 2026;110:1335–1336 · '
          + DOI.format(d="10.1016/j.kint.2026.08.012") + ' · Open access (CC BY-NC-ND)'),
    toc=[("bottom-line", "Bottom line"), ("timeline", "Timeline"), ("lessons", "Lessons"), ("here", "In practice"), ("changed", "Site updates")],
    body="""
  <div class="box bl" id="bottom-line">
    <h2>Bottom line</h2>
    <ol>
      <li>The ADVOCATE trial publication on avacopan was retracted after regulators found that unblinded study staff had manipulated end point results.</li>
      <li>KDIGO's 2024 ANCA vasculitis guideline allowed avacopan as an alternative to glucocorticoids during induction, based on ADVOCATE. KDIGO will reconvene its evidence review team to judge an independent re-adjudication of the trial data and real-world data before deciding the drug's place.</li>
      <li>Until then, glucocorticoids with rituximab or cyclophosphamide remain the backbone of induction. Patients already on avacopan should not stop without a plan from their doctor.</li>
    </ol>
  </div>

  <div class="box plain">
    <p class="lbl">In plain words</p>
    <p style="margin:0">Avacopan is a medicine for a type of vasculitis that can damage the kidneys. The main study that showed it worked has been withdrawn, because people involved in the study changed some of the results. Experts are now rechecking the evidence. If you take avacopan, do not stop it on your own. Talk with your doctor about whether to continue and about the other standard treatments.</p>
  </div>

  <h2 id="timeline">Timeline</h2>
  <ul class="tl">
    <li><b>October 2021</b>The US FDA approves avacopan, a C5a receptor blocker, based mainly on ADVOCATE. Approvals follow in Japan, Europe, the UK and elsewhere.</li>
    <li><b>2024</b>The KDIGO ANCA vasculitis guideline adds a practice point: avacopan may be used as an alternative to glucocorticoids during induction.</li>
    <li><b>Early 2026</b>The FDA and the European Medicines Agency open reviews of the trial's data integrity. The FDA also warns about serious drug-induced liver injury, including vanishing bile duct syndrome.</li>
    <li><b>April 27, 2026</b>The FDA's drug center proposes withdrawing approval. It states that the trial's endpoint results were manipulated and that the application contained untrue statements.</li>
    <li><b>June 2026</b>The EMA's medicines committee recommends revoking the European authorization.</li>
    <li><b>Mid-2026</b>The <i>New England Journal of Medicine</i> retracts the ADVOCATE publication.</li>
    <li><b>July 2026</b>The manufacturer submits an independent, blinded re-adjudication and real-world data to the FDA in support of a hearing.</li>
    <li><b>August 2026</b>The European Commission confirms the revocation. In the US, a hearing is pending and the drug remains on the market until a final decision.</li>
  </ul>
  <p class="cap">Status as of the KDIGO statement and public FDA and manufacturer notices through August 2026. Check for later decisions before acting on this page.</p>

  <h2 id="lessons">Lessons for reading evidence</h2>
  <ul>
    <li><b>One pivotal trial is fragile.</b> When a guideline practice point rests on a single trial, the whole recommendation depends on that trial's integrity.</li>
    <li><b>Unblinded staff near the end points are a risk.</b> Blinding protects the analysis as well as the patients.</li>
    <li><b>Check retraction status before citing.</b> Look the paper up on the journal's site or in a retraction database, especially for drugs approved on one trial.</li>
    <li><b>Disclosures matter.</b> The KDIGO authors wrote the 2024 guideline, and one of them was among the academic authors who asked for the retraction.</li>
  </ul>

  <h2 id="here">What it means in practice</h2>
  <ol class="dp">
    <li><b>For new patients,</b> induct with glucocorticoids plus rituximab or cyclophosphamide, using reduced-dose glucocorticoid regimens as KDIGO 2024 describes, while the avacopan question is reviewed.</li>
    <li><b>For patients already on avacopan,</b> review the indication, discuss the uncertainty openly, plan any taper with the prescribing specialist and monitor liver enzymes.</li>
    <li><b>Document the discussion,</b> including the regulatory status on the date you spoke with the patient.</li>
  </ol>

  <h2 id="changed">What we changed on the site</h2>
  <div class="chg">
    <a href="/guides/complement-targeted-therapy-kidney-disease.html"><span class="st">Checked</span><b>Complement-targeted therapy</b>Already flags the avacopan status change; update with the European revocation if missing.</a>
    <a href="/guides/nephritic-syndromes.html"><span class="st">Checked</span><b>Nephritic syndromes</b>Already cites the retraction and KDIGO statement.</a>
  </div>
""" + ref("Rovin BH, Jayne DRW, Sanders JF, Tesar V, Floege J. Kidney Disease: Improving Global Outcomes (KDIGO) response to the retraction of the ADVOCATE trial publication on avacopan for the treatment of ANCA-associated vasculitis. <i>Kidney Int.</i> 2026;110:1335–1336. Regulatory dates also from the US FDA proposal to withdraw approval (April 27, 2026) and the manufacturer's public update (July 2026).")))
