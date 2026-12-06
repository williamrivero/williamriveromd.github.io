# -*- coding: utf-8 -*-
"""ANCA vasculitis guide, Clinicians tab (English only), POD voice.

Blueprint: docs/anca-vasculitis/GUIDE-BLUEPRINT-v2.md, Section 4. Every number here is
in the cited source (PubMed-verified, or the KDIGO 2024 guideline PDF checked on
kdigo.org on November 30, 2026). Fig tokens {{fig:fN}} and calc tokens {{calc:...}} are
expanded by build_guide.py.
"""

HERO_SUMMARY = [
 ("Diagnosis.", "Antineutrophil cytoplasmic antibody (ANCA)-associated vasculitis (AAV) is the commonest cause of pauci-immune rapidly progressive glomerulonephritis. Send myeloperoxidase (MPO) and proteinase 3 (PR3) ANCA with anti-glomerular basement membrane antibodies the same day; a positive ANCA in a compatible, deteriorating patient should not wait for biopsy (KDIGO Practice Point 9.1.1)."),
 ("Treatment.", "Glucocorticoids with rituximab or cyclophosphamide (KDIGO 1B), on a reduced-dose taper. Plasma exchange lowers one-year kidney failure mainly at high baseline risk and adds serious infections. Avacopan's pivotal trial was retracted in 2026; KDIGO is re-reviewing."),
 ("Practice.", "Rituximab maintenance (KDIGO 1C) for 18 months to 4 years, <em>Pneumocystis</em> prophylaxis, and the ANCA Renal Risk Score for kidney prognosis."),
]

CLINICAL_ABSTRACT = """
<h4>Background</h4>
<p>ANCA-associated vasculitis (AAV) is a necrotizing vasculitis of small vessels with few or no immune deposits: granulomatosis with polyangiitis (GPA), microscopic polyangiitis (MPA), eosinophilic granulomatosis with polyangiitis (EGPA) and renal-limited disease. The kidney is the organ most often involved, and the antibody target (myeloperoxidase [MPO] or proteinase 3 [PR3]) predicts relapse better than the clinical label. Most patients now survive the first year; long-term deaths come mainly from infection, cardiovascular disease and cancer.</p>
<h4>Mechanism</h4>
<p>Primed neutrophils express MPO or PR3 on their surface; ANCA binding triggers a respiratory burst, degranulation and neutrophil extracellular traps in glomerular capillaries, amplified by the alternative complement pathway and complement fragment 5a (C5a). The result is fibrinoid necrosis and crescents, and kidney function can fall within days to weeks.</p>
<h4>What to do</h4>
<ul>
<li>Send MPO/PR3-ANCA and anti-glomerular basement membrane antibodies together. KDIGO Practice Point 9.1.1: waiting for a kidney biopsy should not delay immunosuppression in a compatible, ANCA-positive presentation.</li>
<li>Induce with glucocorticoids plus rituximab or cyclophosphamide (KDIGO Recommendation 9.3.1.1, 1B), on a reduced-dose glucocorticoid taper. Cyclophosphamide remains preferred when serum creatinine exceeds 4 mg/dL.</li>
<li>Consider plasma exchange for serum creatinine above 3.4 mg/dL, dialysis or rapidly rising creatinine, or diffuse alveolar hemorrhage with hypoxemia (Practice Point 9.3.1.9).</li>
<li>Maintain with rituximab, or azathioprine with low-dose glucocorticoids (Recommendation 9.3.2.1, 1C), for 18 months to 4 years after remission.</li>
<li>Give <em>Pneumocystis</em> prophylaxis, screen for hepatitis B before rituximab and check immunoglobulin G.</li>
</ul>
<h4>Evidence</h4>
<p>Rituximab was noninferior to cyclophosphamide for remission (64% vs 53%) and better in relapsing disease (RAVE). Reduced-dose glucocorticoids were noninferior for death or end-stage kidney disease (ESKD) with fewer serious infections (PEXIVAS). Plasma exchange did not reduce death or ESKD in PEXIVAS; meta-analysis suggests lower 12-month ESKD at the cost of more serious infections, with absolute benefit concentrated in patients at high baseline risk. Rituximab maintenance cut major relapse from 29% to 5% at 28 months (MAINRITSAN). The ADVOCATE trial of avacopan was retracted in 2026 after regulators found manipulated endpoint data; KDIGO will re-review readjudicated and real-world data before deciding its place.</p>
<h4>Practice</h4>
<p>Use the ANCA Renal Risk Score for kidney prognosis. Distinguish polyarteritis nodosa (medium arteries, ANCA negative, no glomerulonephritis, microaneurysms on angiography) from small-vessel disease, especially when imaging suggests pyelonephritis without fever or positive cultures.</p>
<p class="ca-bottom">Treat fast, shorten the steroid exposure, reserve plasma exchange for high kidney risk, maintain with rituximab, and protect patients from infection and cardiovascular disease for decades.</p>
"""

SCORECARD = [
 ("64%", "RAVE: remission with rituximab (53% with cyclophosphamide); noninferior, better in relapsing disease"),
 ("−16%", "One-year ESKD with plasma exchange in the highest-risk group; +13.5% serious infections (BMJ 2022)"),
 ("5%", "MAINRITSAN: major relapse at 28 months on rituximab, vs 29% on azathioprine"),
 ("0–11", "ANCA Renal Risk Score: 3-year ESKD 0%, 26%, 68% by risk group (Brix 2018)"),
]
SCORECARD_SRC = "KDIGO 2024 · avacopan under KDIGO re-review (2026)"

SECTIONS = [
 {"id": "md-overview", "pill": "The Job", "tag": "Overview",
  "h2": "The job, and a patient on day one",
  "html": """
<div class="av-case"><div class="av-case-lab">Day one · fictional case</div>
<p>Mrs. Teresita Manalo, 63, comes from Pampanga with three weeks of tiredness, weight loss and tea-colored urine. Her creatinine was 1.1 mg/dL six months ago. Today it is 3.6 mg/dL. Her urine shows 3+ blood with red cell casts. Her chest radiograph shows patchy infiltrates, and her oxygen saturation is 94% on room air. The resident asks whether to wait for a biopsy before starting anything.</p>
<p class="av-case-q"><strong>Ask yourself:</strong> What do you send today? Do you wait for the biopsy? Is she a candidate for plasma exchange? The sections below answer each question in order.</p></div>
<p>Most patients with ANCA-associated vasculitis (AAV) now survive the first year. Earlier diagnosis and better treatment did that (Kronbichler et al., 2024). Your work has two parts. First, stop the attack fast without harming the patient with treatment. Second, protect the kidney, the heart and the patient's immunity for decades afterward.</p>
<h3>What the names mean</h3>
<p>The 2012 Chapel Hill consensus defines AAV as necrotizing vasculitis with few or no immune deposits, mainly in small vessels (Jennette et al., 2013). It names four forms.</p>
<div class="table-wrap"><table>
<thead><tr><th>Form</th><th>What sets it apart</th><th>Usual antibody</th></tr></thead><tbody>
<tr><td><strong>Granulomatosis with polyangiitis (GPA)</strong></td><td>Granulomatous inflammation of the upper and lower airways, plus vasculitis</td><td>PR3-ANCA more often</td></tr>
<tr><td><strong>Microscopic polyangiitis (MPA)</strong></td><td>Vasculitis without granulomas; kidneys and lungs most often</td><td>MPO-ANCA more often</td></tr>
<tr><td><strong>Eosinophilic GPA (EGPA)</strong></td><td>Asthma and eosinophilia; kidney involvement less common</td><td>MPO-ANCA in a minority</td></tr>
<tr><td><strong>Renal-limited vasculitis</strong></td><td>Pauci-immune necrotizing glomerulonephritis (GN) alone</td><td>MPO-ANCA more often</td></tr>
</tbody></table></div>
<p>The American College of Rheumatology and the European Alliance of Associations for Rheumatology (ACR/EULAR) published classification criteria in 2022 (Robson et al., 2022; Suppiah et al., 2022). They weight PR3 and MPO heavily. They classify patients for research. They do not diagnose an individual patient.</p>
<p>Asian cohorts lean toward MPO. In a multinational 2020 cohort, Japanese patients were older, more often MPO-ANCA positive and had more lung involvement than European and American patients. The hazard of kidney failure or death within a year was similar across regions (Omura et al., 2025). No Philippine cohort has been published, so treat this as the closest comparator, not as local data.</p>
<p class="key-rule">Name the antibody as well as the syndrome. PR3 or MPO predicts relapse better than the clinical label.</p>
"""},
 {"id": "md-mechanism", "pill": "Mechanism", "tag": "Mechanism",
  "h2": "How a neutrophil turns on the vessel",
  "html": """
<p>Picture a neutrophil as a security guard with a faulty alarm. The alarm is ANCA. When it rings, the guard attacks the building it was meant to protect, which is the wall of a small vessel.</p>
<p><strong>The picture has a limit.</strong> A resting neutrophil keeps myeloperoxidase (MPO) and proteinase 3 (PR3) mostly inside its granules, out of reach of the antibody. The guard must first be <em>primed</em>, usually by infection or inflammatory cytokines. Priming moves MPO and PR3 to the cell surface. Only then can ANCA bind and fire the cell.</p>
<p>The chain runs in five steps:</p>
<ol class="av-steps">
<li><strong>Priming.</strong> Infection or cytokines bring MPO or PR3 to the neutrophil surface.</li>
<li><strong>Binding.</strong> ANCA binds these antigens and cross-links surface receptors.</li>
<li><strong>Firing.</strong> The neutrophil releases reactive oxygen species and granule enzymes and casts neutrophil extracellular traps (NETs) inside glomerular capillaries.</li>
<li><strong>Amplification.</strong> The alternative complement pathway generates C5a, which recruits and activates more neutrophils (Kronbichler et al., 2024).</li>
<li><strong>Injury.</strong> Fibrinoid necrosis breaks the capillary wall. Fibrin and cells spill into Bowman's space and form a crescent.</li>
</ol>
{{fig:f2}}
<p>Steps one to three and five are established human pathology. The pathogenicity of MPO-ANCA is also supported by animal models (Arnold et al., 2024). Complement amplification is supported by human and animal data. That made C5a receptor blockade a sound idea. Whether blocking it improves patient outcomes is now unproven, because the trial that tested it was retracted (Section on avacopan).</p>
<p>The injury is not confined to the glomerulus. In a small imaging mass cytometry study of 15 biopsies (5 AAV, 5 lupus nephritis, 5 reference), injury markers (phosphorylated RIPK3 and FACL4) were higher in tubular and endothelial cells that sat next to interstitial immune cells, especially T cells (Weiß et al., 2026). This is hypothesis-generating cross-sectional work. It suggests why tubulointerstitial damage tracks with outcome. It has no treatment implication yet.</p>
<p class="key-rule">Mechanism explains why a drug might work. Only outcome trials show that it does.</p>
"""},
 {"id": "md-diagnosis", "pill": "Diagnosis", "tag": "Diagnosis",
  "h2": "Diagnosis without delay",
  "html": """
<p>AAV is the most common cause of rapidly progressive glomerulonephritis (RPGN) in adults (Berden et al., 2010). Suspect it when an active urine sediment (dysmorphic red cells, red cell casts) comes with a rising creatinine, especially with lung, sinus, skin or nerve findings or constitutional symptoms.</p>
<h3>What to send today</h3>
<ul class="av-list">
<li><strong>MPO- and PR3-ANCA</strong> by antigen-specific immunoassay, and <strong>anti-glomerular basement membrane (anti-GBM) antibodies</strong>, together and urgently. Double positivity changes treatment (see Special situations).</li>
<li><strong>Complement C3 and C4.</strong> They are usually normal in AAV. Low complement points elsewhere.</li>
<li><strong>Urine microscopy,</strong> protein quantification, creatinine and electrolytes, complete blood count.</li>
<li><strong>Chest imaging</strong> for hemorrhage or nodules; oxygen saturation.</li>
</ul>
<div class="av-rec"><span class="tier-badge tier-1">KDIGO 2024</span> <strong>Practice Point 9.1.1 (ungraded):</strong> in suspected small-vessel vasculitis with positive MPO- or PR3-ANCA, &ldquo;waiting for a kidney biopsy to be performed or reported should not delay starting immunosuppressive therapy&rdquo; (Kidney Disease: Improving Global Outcomes [KDIGO] ANCA Vasculitis Work Group, 2024).</div>
<h3>The biopsy</h3>
<p>The biopsy confirms pauci-immune necrotizing crescentic GN and measures how much kidney is left. An international working group of renal pathologists classified ANCA GN into four categories by the dominant glomerular lesion: focal, crescentic, mixed and sclerotic. In a validation set of 100 biopsies, the classes predicted kidney outcome at 1 and 5 years (Berden et al., 2010).</p>
<p>The ANCA Renal Risk Score (ARRS) turns the biopsy into a number. In a prospective training cohort of 115 patients, the share of normal glomeruli was the strongest independent predictor of kidney failure (Brix et al., 2018).</p>
{{fig:f9}}
<div class="table-wrap"><table>
<thead><tr><th>Component</th><th>Category</th><th>Points</th></tr></thead><tbody>
<tr><td rowspan="3">Normal glomeruli</td><td>N0: more than 25%</td><td>0</td></tr>
<tr><td>N1: 10% to 25%</td><td>4</td></tr>
<tr><td>N2: less than 10%</td><td>6</td></tr>
<tr><td rowspan="2">Tubular atrophy and interstitial fibrosis (IFTA)</td><td>T0: 25% or less</td><td>0</td></tr>
<tr><td>T1: more than 25%</td><td>2</td></tr>
<tr><td rowspan="2">Estimated glomerular filtration rate (eGFR) at diagnosis (mL/min/1.73 m²)</td><td>G0: more than 15</td><td>0</td></tr>
<tr><td>G1: 15 or less</td><td>3</td></tr>
</tbody></table></div>
<p>Low risk is 0 points, intermediate 2 to 7, high 8 to 11. Kidney failure at 36 months was 0%, 26% and 68% in the training cohort and 0%, 27% and 78% in an independent validation cohort of 90 patients (Brix et al., 2018). An improved version for practice and trials has since been published (Bate et al., 2024). Both scores predict kidney survival. They do not predict patient survival, and they do not decide whether to treat.</p>
{{calc:calc-anca-renal-risk.html|ANCA Renal Risk Score|Score normal glomeruli, interstitial fibrosis and eGFR into a 3-year kidney failure risk.}}
<p>Histology may also help decide who gains from plasma exchange. A French retrospective study of 425 patients with AAV and acute kidney injury built a model that identified a subgroup with a larger predicted benefit; those patients more often had MPA, MPO-ANCA, higher creatinine, crescentic or sclerotic classes and higher ARRS (Nezam et al., 2022). The authors state that the model needs validation before clinical use.</p>
<p>See the atlas plate on crescentic glomerulonephritis and the biopsy cases of ANCA necrosis and crescents for what these lesions look like.</p>
<div class="alert alert-teal"><div class="alert-icon">🇵🇭</div><div class="alert-body"><h4>Know your send-out map</h4><p>Many units send ANCA and anti-GBM assays, immunofluorescence and electron microscopy to a referral laboratory. Know the turnaround before you need it, and call the referral center on day one. Start treatment on the clinical picture while results are pending, as KDIGO advises.</p></div></div>
<p class="key-rule">Treat the patient in front of you. The biopsy refines the plan; it does not license the delay.</p>
"""},
 {"id": "md-small-medium", "pill": "Small vs Medium", "tag": "Differential",
  "h2": "Small-vessel or medium-vessel? The pyelonephritis that wasn't",
  "html": """
<p>A 2026 <em>Kidney International</em> case teaches the distinction better than any table (Van Wynsberghe et al., 2026). We summarize it here.</p>
<div class="av-case"><div class="av-case-lab">The case · published, summarized</div>
<p>A 41-year-old man presented with inflammatory low back pain, a C-reactive protein of 197 mg/L, neutrophilia, blood pressure of 183/112 mm Hg and 4 kg of weight loss. He had had a <em>Staphylococcus aureus</em> paravertebral abscess two years earlier. His urine showed microscopic hematuria without proteinuria or pyuria. Contrast computed tomography (CT) showed multiple bilateral wedge-shaped hypodense lesions in both kidneys, read as pyelonephritis.</p>
<p>The course did not fit. He stayed afebrile, his cultures were sterile, and his creatinine rose from 79 to 129 µmol/L over two weeks. ANCA, hepatitis B and C, human immunodeficiency virus (HIV) and cryoglobulins were negative and complement was normal. Echocardiography, spine and brain magnetic resonance imaging and whole-body positron emission tomography found nothing. <strong>Renal arteriography</strong> showed bilateral distal intrarenal microaneurysms of the interlobar arteries: <strong>polyarteritis nodosa (PAN)</strong>.</p>
<p>His 1996 Five-Factor Score was 0. He received glucocorticoids alone, and his blood pressure was controlled with three drugs including an angiotensin-converting enzyme inhibitor. His creatinine stabilized at 126 µmol/L.</p></div>
{{fig:f5}}
<div class="table-wrap"><table>
<thead><tr><th>Feature</th><th>AAV (small vessels)</th><th>PAN (medium arteries)</th></tr></thead><tbody>
<tr><td>Vessels</td><td>Capillaries, venules, arterioles, glomerular capillaries</td><td>Medium muscular arteries (interlobar, arcuate); capillaries spared</td></tr>
<tr><td>Glomerulonephritis</td><td>Pauci-immune necrotizing crescentic GN is the hallmark</td><td><strong>Absent by definition</strong> (Jennette et al., 2013)</td></tr>
<tr><td>Urine</td><td>Active sediment, red cell casts, proteinuria</td><td>Hematuria, moderate proteinuria, or bland</td></tr>
<tr><td>Blood pressure</td><td>Variable</td><td>Often severe, from arterial narrowing and infarcts</td></tr>
<tr><td>ANCA</td><td>Positive in most (MPO or PR3)</td><td>Negative</td></tr>
<tr><td>Lungs</td><td>Alveolar hemorrhage, nodules</td><td>Spared</td></tr>
<tr><td>Other clues</td><td>Sinus, ear and nose disease in GPA</td><td>Mononeuritis multiplex, skin nodules or livedo, abdominal or testicular pain; hepatitis B in some</td></tr>
<tr><td>Diagnostic test</td><td>Kidney biopsy</td><td>Angiography (CT or catheter): microaneurysms, segmental irregularity</td></tr>
<tr><td>Kidney biopsy</td><td>Diagnostic</td><td>Bleeding risk from microaneurysms; vascular imaging preferred (Terrier et al., 2020)</td></tr>
</tbody></table></div>
<p><strong>Why the CT misled.</strong> Acute pyelonephritis on contrast CT shows wedge-shaped areas of reduced enhancement, often with a striated nephrogram, renal enlargement, loss of corticomedullary differentiation and perinephric stranding. Renal PAN can produce the same wedge-shaped lesions on cross-sectional imaging when the microaneurysms themselves are not seen (Ozaki et al., 2009). Infarcts look like infection.</p>
<h3>When to think of PAN</h3>
<ul class="av-list">
<li>&ldquo;Pyelonephritis&rdquo; without fever, with sterile cultures, and with severe new hypertension.</li>
<li>Bilateral, multifocal wedge-shaped lesions with systemic inflammation.</li>
<li>Weight loss, mononeuritis multiplex, abdominal pain, skin nodules or livedo.</li>
</ul>
<h3>Prognosis and treatment</h3>
<p>The 1996 Five-Factor Score (FFS) counts proteinuria above 1 g/day, creatinine above 1.58 mg/dL (140 µmol/L), cardiomyopathy, gastrointestinal involvement and central nervous system involvement. In 342 patients with PAN or EGPA, 5-year mortality was 11.9% with a score of 0, 25.9% with 1 and 45.95% with 2 or more (Guillevin et al., 1996). The 2009 revision, derived from 1,108 patients, counts age above 65, cardiac symptoms, gastrointestinal involvement and stabilized peak creatinine of 150 µmol/L or more, and adds a point for the <em>absence</em> of ear, nose and throat signs in GPA or EGPA. Five-year mortality was 9%, 21% and 40% for scores of 0, 1 and 2 or more (Guillevin et al., 2011). Both are prognostic tools derived in French cohorts. Neither is a treatment rule on its own.</p>
{{calc:calc-five-factor-score.html|Five-Factor Score (1996 and 2009)|Prognosis in PAN and the ANCA vasculitides, with both versions and a units switch.}}
<p>The 2021 American College of Rheumatology and Vasculitis Foundation guideline supports cyclophosphamide with glucocorticoids for severe PAN, and imaging or tissue biopsy for diagnosis (Chung et al., 2021). In an international cohort of 358 patients, relapse occurred in 48.5%, and 10-year survival in systemic PAN was 89.0%. Age 65 or older, creatinine above 140 µmol/L, and gastrointestinal or central nervous system disease predicted death (Karadag et al., 2024). Screen every patient for hepatitis B. Hepatitis B-associated PAN is managed with antiviral-based treatment; refer to a center with experience.</p>
<p class="key-rule">&ldquo;Pyelonephritis&rdquo; without fever, with sterile cultures and severe hypertension, is a vascular problem until proven otherwise.</p>
"""},
 {"id": "md-induction", "pill": "Induction", "tag": "Treatment",
  "h2": "Induction: choose the agent by the patient, then shorten the steroids",
  "html": """
<div class="av-rec"><span class="tier-badge tier-1">KDIGO 2024</span> <strong>Recommendation 9.3.1.1 (1B):</strong> &ldquo;We recommend that glucocorticoids in combination with rituximab or cyclophosphamide be used as initial treatment of new-onset AAV&rdquo; (KDIGO ANCA Vasculitis Work Group, 2024).</div>
<div class="table-wrap"><table>
<thead><tr><th>KDIGO 2024 practice point (ungraded)</th><th>What it says</th></tr></thead><tbody>
<tr><td><strong>9.3.1.2</strong></td><td>With serum creatinine above 4 mg/dL, data for rituximab are limited; cyclophosphamide with glucocorticoids, or rituximab plus cyclophosphamide, can be considered.</td></tr>
<tr><td><strong>9.3.1.3 / Figure 7</strong></td><td>Rituximab preferred: children and adolescents, premenopausal women and men concerned about fertility, frail older adults, when glucocorticoid-sparing is especially important, relapsing disease, PR3-ANCA disease. Cyclophosphamide preferred: severe GN (creatinine above 4 mg/dL [354 µmol/L]).</td></tr>
<tr><td><strong>9.3.1.4 / Figure 8</strong></td><td>Oral versus intravenous cyclophosphamide regimens.</td></tr>
<tr><td><strong>9.3.1.5</strong></td><td>Consider stopping immunosuppression after 3 months in patients who remain on dialysis and have no extrarenal disease.</td></tr>
<tr><td><strong>9.3.1.6 / Figure 9</strong></td><td>Oral prednisolone tapering, including the PEXIVAS reduced-dose schedule; rapid tapering preferred.</td></tr>
</tbody></table></div>
<p class="av-src">The regimens themselves (doses, intervals, durations) are in KDIGO Figures 8, 9 and 14. Use them, adjusted for age, kidney function and cytopenias, and your unit's protocol.</p>
<h3>The trials behind the choice</h3>
<p>Badges mark the study design: randomized controlled trial (RCT), meta-analysis or guideline.</p>
<p><span class="tier-badge tier-1">RCT</span> <strong>RAVE</strong> randomized 197 ANCA-positive patients with GPA or MPA. Remission was reached by 64% with rituximab and 53% with cyclophosphamide, which met noninferiority. In relapsing disease, rituximab was better: 67% versus 42% (Stone et al., 2010). Patients with the most severe kidney disease were not enrolled, which is why KDIGO keeps cyclophosphamide for creatinine above 4 mg/dL.</p>
<p><span class="tier-badge tier-1">RCT</span> <strong>RITUXVAS</strong> tested a rituximab-based regimen in 44 patients with renal vasculitis (median age 68, GFR 18 mL/min). Sustained remission was 76% with rituximab and 82% with cyclophosphamide, a difference that was not significant. Serious adverse events and deaths were similar (Jones et al., 2010). The trial was small, so it cannot exclude a modest difference.</p>
<p><span class="tier-badge tier-1">RCT</span> <strong>CYCLOPS</strong> compared pulse with daily oral cyclophosphamide. Remission at 9 months was 88.1% versus 87.7%. The pulse arm received about half the cumulative dose (8.2 versus 15.9 g) and had less leukopenia, but more relapses after remission (de Groot et al., 2009).</p>
<h3>The steroid dose: the biggest change of the last decade</h3>
<p><span class="tier-badge tier-1">RCT</span> <strong>PEXIVAS</strong> randomized 704 patients with severe AAV to a reduced-dose or standard-dose glucocorticoid taper. Death or end-stage kidney disease (ESKD) occurred in 27.9% with reduced dose and 25.5% with standard dose, which met noninferiority. Serious infections in the first year were fewer with reduced dose (incidence rate ratio 0.69) (Walsh et al., 2020).</p>
<p><span class="tier-badge tier-1">RCT</span> <strong>LoVAS</strong> randomized 140 patients (median age 73) receiving rituximab to reduced-dose (0.5 mg/kg/day) or high-dose (1 mg/kg/day) prednisolone. Remission at 6 months was 71.0% versus 69.2%. Serious adverse events were 18.8% versus 36.9%, and serious infections 7.2% versus 20.0% (Furuta et al., 2021). KDIGO notes that LoVAS enrolled Japanese patients, mostly MPO-ANCA, and excluded severe GN and alveolar hemorrhage with oxygen above 2 L/min. Its result does not extend to severe kidney disease.</p>
<p>A BMJ Rapid Recommendation panel pooled both trials. It judged that a reduced-dose regimen probably lowers serious infections by about 5.9% to 12.8% and probably does not increase ESKD (moderate certainty), and it made a strong recommendation for reduced-dose over standard-dose glucocorticoids (Zeng et al., 2022).</p>
{{fig:f6}}
{{calc:calc-corticosteroid-conversion.html|Corticosteroid conversion|Convert methylprednisolone and prednisolone doses during the taper.}}
<p class="key-rule">Choose the agent by the patient (kidney severity, fertility, frailty, relapse, access). Then shorten the steroid exposure.</p>
"""},
 {"id": "md-plex", "pill": "Plasma Exchange", "tag": "Treatment",
  "h2": "Plasma exchange: kidney survival bought with infection",
  "html": """
<p>Plasma exchange removes circulating ANCA, complement and other mediators. The logic is physiologic. The question is whether removing them changes outcomes patients feel.</p>
<p><span class="tier-badge tier-1">RCT</span> <strong>MEPEX</strong> randomized 137 patients with biopsy-proven AAV and creatinine above 5.8 mg/dL to seven plasma exchanges or 3 g of intravenous methylprednisolone. At 3 months, 69% versus 49% were alive and off dialysis. ESKD at 12 months was 19% versus 43%. Survival and severe adverse events were similar (Jayne et al., 2007).</p>
<p><span class="tier-badge tier-1">RCT</span> <strong>PEXIVAS</strong>, the largest trial, found no significant reduction in death or ESKD with plasma exchange: 28.4% versus 31.0% (hazard ratio 0.86) (Walsh et al., 2020). In a post hoc analysis, neither plasma exchange nor the steroid regimen changed the risk of relapse; relapses ran at 10.3 per 100 patient-years, and PR3-ANCA raised the risk (Junek et al., 2024).</p>
<p><span class="tier-badge tier-2">Meta-analysis</span> Nine trials with 1,060 participants showed no important effect on mortality (relative risk 0.90). Plasma exchange reduced ESKD at 12 months (relative risk 0.62, 95% confidence interval 0.39 to 0.98) and increased serious infections (relative risk 1.27), both with moderate certainty (Walsh et al., 2022).</p>
<h3>The absolute trade-off</h3>
<p>Relative risks hide the decision. The BMJ Rapid Recommendation panel translated them into absolute effects at one year, by the patient's baseline risk of ESKD (Zeng et al., 2022):</p>
<div class="table-wrap"><table>
<thead><tr><th>Baseline ESKD risk group</th><th>ESKD avoided with plasma exchange</th><th>Serious infections added</th></tr></thead><tbody>
<tr><td>Low</td><td>About 0.1%</td><td>About 2.7%</td></tr>
<tr><td>Low to moderate</td><td>About 2.1%</td><td>About 4.9%</td></tr>
<tr><td>Moderate to high</td><td>About 4.6%</td><td>About 8.5%</td></tr>
<tr><td>High, or on dialysis</td><td>About 16.0%</td><td>About 13.5%</td></tr>
</tbody></table></div>
{{fig:f7}}
<p>The panel judged that most fully informed patients at low or low-moderate risk would decline plasma exchange, and most at moderate-high or high risk would accept it. It made weak recommendations in both directions, and suggested against plasma exchange for pulmonary hemorrhage without kidney involvement (Zeng et al., 2022).</p>
<div class="av-rec"><span class="tier-badge tier-1">KDIGO 2024</span> <strong>Practice Point 9.3.1.9 (as corrected; ungraded):</strong> consider plasma exchange for patients with serum creatinine above 3.4 mg/dL (above 300 µmol/L), those requiring dialysis or with a rapidly rising creatinine, and those with diffuse alveolar hemorrhage with hypoxemia. <strong>Practice Point 9.3.1.10:</strong> add plasma exchange for patients with ANCA and anti-GBM overlap (KDIGO ANCA Vasculitis Work Group, 2024).</div>
<p><strong>Where the two framings differ.</strong> KDIGO names a creatinine threshold and includes alveolar hemorrhage with hypoxemia. The BMJ panel frames the choice by predicted ESKD risk and suggests against plasma exchange for lung hemorrhage alone. Both agree on the direction: benefit grows with baseline kidney risk, and infection is the price. Mrs. Manalo, with a creatinine of 3.6 mg/dL, sits at KDIGO's threshold. Discuss the trade-off with her and her family.</p>
{{calc:calc-plasma-volume.html|Plasma volume for plasma exchange|Estimate plasma volume and exchange volume per session.}}
<p class="key-rule">Plasma exchange buys kidney survival at the price of infection. The trade is worth it only when the baseline risk of kidney failure is high.</p>
"""},
 {"id": "md-avacopan", "pill": "Avacopan", "tag": "Evidence Update",
  "h2": "Where avacopan stands (as of November 30, 2026)",
  "html": """
<p><strong>What KDIGO 2024 said.</strong> Practice Point 9.3.1.7: &ldquo;Avacopan may be used as an alternative to glucocorticoids.&rdquo; KDIGO added that patients at higher risk of glucocorticoid toxicity may benefit most. It was an implementation consideration to Recommendation 9.3.1.1, based on the ADVOCATE trial (Jayne et al., 2021 [Retracted]; KDIGO ANCA Vasculitis Work Group, 2024).</p>
{{fig:f8}}
<div class="table-wrap"><table>
<thead><tr><th>When</th><th>What happened</th></tr></thead><tbody>
<tr><td>2021</td><td>The US Food and Drug Administration (FDA) approves avacopan, an oral C5a receptor antagonist, largely on ADVOCATE.</td></tr>
<tr><td>Early 2026</td><td>The FDA and the European Medicines Agency (EMA) raise data-integrity concerns and open formal reviews.</td></tr>
<tr><td>April 2026</td><td>The FDA's Center for Drug Evaluation and Research proposes withdrawal; its April 27 letter states that unblinded study personnel manipulated endpoint results (Rovin et al., 2026).</td></tr>
<tr><td>June 2026</td><td>EMA's Committee for Medicinal Products for Human Use recommends revoking the EU authorization.</td></tr>
<tr><td>June 29, 2026</td><td>The <em>New England Journal of Medicine</em> (NEJM) publishes the retraction of the ADVOCATE paper (Rubin, 2026). The KDIGO editorial dates the retraction to July 2026.</td></tr>
<tr><td>Late July 2026</td><td>The manufacturer submits a blinded readjudication by the Duke Clinical Research Institute, with real-world data, and requests a hearing.</td></tr>
<tr><td>August 2026</td><td>The European Commission confirms revocation. As of August 22, avacopan had not been withdrawn from the US market; the hearing was pending.</td></tr>
<tr><td>Next</td><td>KDIGO will reconvene its Evidence Review Team to evaluate the readjudicated ADVOCATE data and real-world data, then decide whether or how avacopan is included in the guideline (Rovin et al., 2026).</td></tr>
</tbody></table></div>
<p class="av-src">Disclosure printed with the editorial: its authors wrote the 2024 guideline, and one of them (Jayne) was one of the two academic authors who requested the retraction. As of November 30, 2026, the KDIGO guideline web page carries no notice about the retraction; the editorial is KDIGO's only public update.</p>
<h3>How to read the evidence now</h3>
<p>A retracted trial is not weak evidence. It is no evidence. The same applies to analyses built on it. For example, a subgroup analysis of patients in ADVOCATE who received rituximab reported higher sustained remission at week 52 with avacopan (Geetha et al., 2024). <em>Annals of the Rheumatic Diseases</em> has since placed a temporary expression of concern on that paper. The analysis draws on the same data the regulators found manipulated. It cannot be used to rescue the trial.</p>
<p>The mechanism still makes sense (see Mechanism). Plausibility is not benefit. Until the readjudicated data are reviewed, glucocorticoid-sparing rests on the reduced-dose regimens tested in PEXIVAS and LoVAS.</p>
<div class="alert alert-purple"><div class="alert-icon">🔬</div><div class="alert-body"><h4>In the Philippines</h4><p>Avacopan is not in the Philippine FDA registry that our Drug Index reads. For a patient who started it abroad, review the regimen with the patient rather than stopping it abruptly, and document the discussion.</p></div></div>
<p class="key-rule">A retracted trial is not weak evidence; it is no evidence. Glucocorticoid-sparing now rests on reduced-dose regimens.</p>
"""},
 {"id": "md-maintenance", "pill": "Maintenance", "tag": "Treatment",
  "h2": "Maintenance, relapse and the ANCA titer",
  "html": """
<div class="av-rec"><span class="tier-badge tier-1">KDIGO 2024</span> <strong>Recommendation 9.3.2.1 (1C):</strong> &ldquo;We recommend maintenance therapy with either rituximab, or azathioprine and low-dose glucocorticoids&rdquo; after induction of remission (KDIGO ANCA Vasculitis Work Group, 2024).</div>
<div class="table-wrap"><table>
<thead><tr><th>KDIGO 2024 practice point (ungraded)</th><th>What it says</th></tr></thead><tbody>
<tr><td><strong>9.3.2.1</strong></td><td>&ldquo;Following rituximab induction, maintenance immunosuppressive therapy should be given to most patients.&rdquo;</td></tr>
<tr><td><strong>9.3.2.2</strong></td><td>&ldquo;The optimal duration of remission therapy is between 18 months and 4 years after induction of remission.&rdquo;</td></tr>
<tr><td><strong>9.3.2.3</strong></td><td>Weigh relapse risk before stopping, and tell patients to seek care promptly if symptoms return.</td></tr>
<tr><td><strong>9.3.2.4</strong></td><td>Mycophenolate mofetil or methotrexate may replace azathioprine if it is not tolerated; &ldquo;methotrexate should not be used for patients with a GFR &lt;60 ml/min per 1.73 m2.&rdquo;</td></tr>
<tr><td><strong>9.3.2.5 / Figure 13</strong></td><td>Rituximab favored for relapsing disease, PR3-ANCA and frail older adults; azathioprine for rituximab allergy, low baseline immunoglobulin G (IgG) or limited rituximab access.</td></tr>
<tr><td><strong>9.3.3.1 (corrected)</strong></td><td>&ldquo;Patients with relapsing disease should be reinduced (Recommendation 9.3.1.1.), preferably with rituximab.&rdquo;</td></tr>
</tbody></table></div>
<p><span class="tier-badge tier-1">RCT</span> <strong>MAINRITSAN</strong> randomized 115 patients in remission. Major relapse at 28 months occurred in 29% with azathioprine and 5% with rituximab (hazard ratio for azathioprine 6.61). Severe adverse events were similar (Guillevin et al., 2014). That is an absolute difference of 24 percentage points, or about one major relapse prevented for every four patients treated.</p>
<p><span class="tier-badge tier-1">RCT</span> <strong>MAINRITSAN3</strong> randomized 97 patients who had finished maintenance to extended rituximab or placebo. Relapse-free survival at 28 months was 96% versus 74% (Charles et al., 2020).</p>
<p><span class="tier-badge tier-1">RCT</span> <strong>RITAZAREM</strong> enrolled patients with relapsing disease. Rituximab was superior to azathioprine for preventing relapse (hazard ratio 0.41), with serious adverse events in 22% versus 36% (Smith et al., 2023).</p>
<h3>The ANCA titer is a marker, not an outcome</h3>
<p>KDIGO Practice Point 9.2.3.1 states that persistent ANCA, a rising level or conversion from negative to positive may predict relapse and should inform treatment decisions. Read that as a reason to examine the patient and the urine more closely and more often. A titer is a surrogate. Relapse with organ damage is the outcome that matters.</p>
<p class="key-rule">A rising ANCA is a reason to look harder, not a reason to treat by itself.</p>
"""},
 {"id": "md-safety", "pill": "Safety", "tag": "Long-Term Care",
  "h2": "Infection, toxicity and the long game",
  "html": """
<p>Long-term follow-up of 848 patients from seven European Vasculitis Society (EUVAS) trials, over a median of 8 years, recorded 305 deaths. Infection caused 26%, cardiovascular disease 14% and cancer 13%. Compared with matched controls, excess mortality was 14.2% at 5 years and 36.3% at 20 years. Median survival from diagnosis was 17.8 years (Sánchez Álamo et al., 2023). The disease is controlled. Its treatment and its damage are now the main threats.</p>
<h3>Infection</h3>
<ul class="av-list">
<li><strong><em>Pneumocystis jirovecii</em> pneumonia (PJP) prophylaxis.</strong> KDIGO's rationale text (not a numbered practice point) advises low-dose trimethoprim-sulfamethoxazole (TMP-SMX) &ldquo;for the duration of the cyclophosphamide course or for 6 months following rituximab induction,&rdquo; with longer use considered for repeated rituximab (KDIGO ANCA Vasculitis Work Group, 2024). In a cohort of patients with rheumatic disease on prolonged high-dose glucocorticoids, TMP-SMX was associated with a lower 1-year PJP incidence (adjusted hazard ratio 0.07). PJP was fatal in 36.7%. The number needed to treat to prevent one case was 52, against a number needed to harm of 131 for a serious drug reaction (Park et al., 2018). This was observational, not randomized. Adjust the dose for kidney function.</li>
<li><strong>Hepatitis B.</strong> KDIGO lists hepatitis B and C reactivation as a long-term risk that differs between agents but gives no screening instruction. The US rituximab label's boxed warning says to screen all patients for hepatitis B before starting and to monitor during and after treatment (Amgen Inc., 2026).</li>
<li><strong>Immunoglobulin G.</strong> Check at baseline and every 6 months on rituximab (KDIGO rationale text).</li>
<li><strong>Vaccines.</strong> Review inactivated vaccines before treatment where possible; avoid live vaccines during immunosuppression.</li>
</ul>
<h3>The heart and the vessels</h3>
<p>In a propensity-matched analysis of a large electronic health record network, GPA and MPA were associated with higher hazards of death, major adverse cardiovascular events and venous thromboembolism than matched controls (Klapa et al., 2026). The data are retrospective and coded. They support a practical point rather than a mechanism: treat blood pressure, lipids and smoking as part of vasculitis care.</p>
<h3>Glucocorticoid toxicity</h3>
<p>Glucocorticoids cause diabetes, hypertension, bone loss, cataract and infection. Reduced-dose regimens exist for this reason. Check glucose and blood pressure, and give bone protection as your unit's protocol directs.</p>
{{fig:f10}}
<p class="key-rule">After the first month, infection, the heart and cancer threaten patients more than vasculitis does.</p>
"""},
 {"id": "md-special", "pill": "Special Situations", "tag": "Special Situations",
  "h2": "Special situations",
  "html": """
<h3>On dialysis at presentation</h3>
<p>Kidney recovery can continue for months. KDIGO Practice Point 9.3.1.5 advises considering stopping immunosuppression after 3 months in patients who remain on dialysis and have no extrarenal disease. Infection risk is highest in exactly these patients.</p>
<h3>Kidney transplantation</h3>
<p>KDIGO Practice Point 9.4.2.1: delay transplantation until the patient has been in complete clinical remission for at least 6 months. Persistent ANCA alone should not delay it. AAV recurs after transplant at about 0.02 to 0.03 per patient-year, and remission length and pre-transplant ANCA status did not change that rate (KDIGO ANCA Vasculitis Work Group, 2024).</p>
<h3>Double-positive disease (ANCA and anti-GBM)</h3>
<p>Add plasma exchange (Practice Point 9.3.1.10). Induce as for anti-GBM disease and maintain as for AAV. See the anti-GBM disease guide.</p>
<h3>Drug-induced AAV</h3>
<p>Hydralazine, propylthiouracil, levamisole-adulterated cocaine and immune checkpoint inhibitors have mechanistic evidence for causing AAV. The first step is to stop the drug and discuss the possibility openly with the patient. Severe cases still need immunosuppression, and the long-term prognosis is generally better than in idiopathic AAV (Cohen Tervaert, 2026). Propylthiouracil and hydralazine are commonly prescribed here, so ask.</p>
<h3>EGPA</h3>
<p>Kidney involvement is less common in eosinophilic granulomatosis with polyangiitis. In the French REOVAS trial of 105 patients, rituximab was not superior to conventional induction: remission at day 180 was 63.5% versus 60.4% (Terrier et al., 2025). The trial was not designed to test equivalence with cyclophosphamide in severe EGPA.</p>
<h3>Children</h3>
<p>KDIGO Figure 7 lists children and adolescents among those in whom rituximab is preferred. Adult trial data are extrapolated. See the Academy module on lupus nephritis and vasculitis in children.</p>
<h3>Pregnancy</h3>
<p>Cyclophosphamide threatens fertility and pregnancy. Discuss fertility before induction, plan pregnancy during stable remission, and refer to a team with obstetric medicine experience.</p>
<h3>Philippine practice</h3>
<ul class="av-list">
<li>Know which laboratory runs MPO/PR3-ANCA and anti-GBM, and its turnaround.</li>
<li>Know the nearest center that can perform plasma exchange and urgent dialysis, and transfer early.</li>
<li>Rituximab access and cost shape the choice of agent; KDIGO lists limited rituximab access as a reason to choose azathioprine for maintenance.</li>
</ul>
"""},
 {"id": "md-evidence", "pill": "Evidence", "tag": "Evidence",
  "h2": "Evidence at a glance, and what is still uncertain",
  "html": """
<div class="table-wrap"><table class="av-ev">
<thead><tr><th>Question</th><th>Best evidence</th><th>Result (absolute where given)</th><th>What it does not show</th></tr></thead><tbody>
<tr><td>Rituximab or cyclophosphamide for induction?</td><td>RAVE, RCT, n=197; RITUXVAS, RCT, n=44</td><td>Remission 64% vs 53% (noninferior); 67% vs 42% in relapsing disease</td><td>Excluded the most severe kidney disease</td></tr>
<tr><td>Reduced-dose glucocorticoids?</td><td>PEXIVAS, RCT, n=704; LoVAS, RCT, n=140</td><td>Death or ESKD 27.9% vs 25.5% (noninferior); fewer serious infections</td><td>LoVAS excluded severe GN and alveolar hemorrhage</td></tr>
<tr><td>Plasma exchange?</td><td>PEXIVAS; meta-analysis of 9 RCTs, n=1,060</td><td>No effect on death; 12-month ESKD relative risk 0.62; absolute benefit 0.1% to 16.0% by risk group</td><td>Who exactly benefits; individual selection models need validation</td></tr>
<tr><td>Maintenance agent?</td><td>MAINRITSAN, RCT, n=115; RITAZAREM, RCT</td><td>Major relapse 5% vs 29% at 28 months</td><td>The ideal duration</td></tr>
<tr><td>Avacopan?</td><td>ADVOCATE, retracted</td><td>No usable efficacy evidence pending KDIGO re-review</td><td>Anything, until readjudicated data are assessed</td></tr>
<tr><td>Kidney prognosis?</td><td>ARRS, prospective cohorts, n=115 and 90</td><td>36-month ESKD 0%, 26%, 68% (training)</td><td>Patient survival; treatment choice</td></tr>
</tbody></table></div>
<h3>Still uncertain</h3>
<ul class="av-list">
<li>Rituximab alone when creatinine exceeds 4 mg/dL.</li>
<li>Selecting the individual patient for plasma exchange.</li>
<li>The optimal length of maintenance, and when to stop.</li>
<li>Avacopan, pending readjudicated data and KDIGO's review.</li>
<li>Outcomes in Filipino patients: no local cohort has been published.</li>
</ul>
<p>Other current guidance: the European Alliance of Associations for Rheumatology 2022 update (Hellmich et al., 2024) and the 2025 British Society for Rheumatology recommendations (Biddle et al., 2025). For diagnostic pitfalls and prognostic tools, see the review by Casal Moura and colleagues (2025).</p>
"""},
]

FIG_TEXT = {
 "f2": {"alt": "Mechanism figure: a kidney with a magnified glomerulus showing a primed neutrophil with MPO and PR3 on its surface, ANCA binding, neutrophil extracellular traps and C5a recruitment, a broken capillary wall and a crescent; a bottom row runs from injury to treatment to benefit.",
        "desc": "From neutrophil priming to a crescent: ANCA binds MPO or PR3 on a primed neutrophil, the cell fires inside the capillary, complement C5a recruits more cells, and the wall breaks.",
        "abbr": [("ANCA", "Antineutrophil cytoplasmic antibodies"), ("MPO", "Myeloperoxidase"), ("PR3", "Proteinase 3"), ("NETs", "Neutrophil extracellular traps"), ("C5a", "Complement fragment 5a")]},
 "f5": {"alt": "Comparison: on the left, a glomerular capillary with fibrinoid necrosis and a crescent in ANCA vasculitis; on the right, an interlobar artery with beaded microaneurysms and wedge-shaped cortical infarcts in polyarteritis nodosa, with a grayscale CT inset showing wedge-shaped lesions that mimic pyelonephritis.",
        "desc": "Small-vessel disease breaks the glomerular capillary; medium-vessel disease balloons the interlobar arteries and leaves wedge-shaped infarcts that can look like infection on CT.",
        "abbr": [("ANCA", "Antineutrophil cytoplasmic antibodies"), ("PAN", "Polyarteritis nodosa"), ("CT", "Computed tomography")]},
 "f6": {"alt": "Journal-style algorithm: suspected ANCA vasculitis leads to same-day serology and treatment without waiting for biopsy, then induction with glucocorticoids plus rituximab or cyclophosphamide, a plasma exchange decision by KDIGO criteria, and maintenance with rituximab or azathioprine for 18 months to 4 years.",
        "desc": "The induction pathway with the KDIGO 2024 statements at each step.",
        "abbr": [("KDIGO", "Kidney Disease: Improving Global Outcomes"), ("PLEX", "Plasma exchange"), ("SCr", "Serum creatinine"), ("DAH", "Diffuse alveolar hemorrhage")]},
 "f7": {"alt": "Icon arrays per 1,000 patients for four baseline risk groups, comparing cases of kidney failure avoided with plasma exchange against serious infections added at one year.",
        "desc": "Per 1,000 patients treated for a year: kidney failure avoided (left) and serious infections added (right) with plasma exchange, by baseline risk. Benefit outweighs harm only in the highest-risk group.",
        "abbr": [("ESKD", "End-stage kidney disease")]},
 "f8": {"alt": "Dated timeline from the 2021 approval of avacopan through the 2024 KDIGO practice point, the 2026 regulatory actions and retraction, to KDIGO's planned Evidence Review Team assessment.",
        "desc": "How avacopan's evidence base unraveled in 2026, and what KDIGO said it will do next.",
        "abbr": [("FDA", "US Food and Drug Administration"), ("EMA", "European Medicines Agency"), ("NEJM", "New England Journal of Medicine"), ("KDIGO", "Kidney Disease: Improving Global Outcomes")]},
 "f9": {"alt": "How to read the ANCA Renal Risk Score: three panels for normal glomeruli, tubular atrophy and interstitial fibrosis, and eGFR at diagnosis, with points, and a bar showing low, intermediate and high risk with 3-year kidney failure rates.",
        "desc": "The ANCA Renal Risk Score adds three findings into a 0-to-11 score that predicts kidney failure at three years.",
        "abbr": [("ARRS", "ANCA Renal Risk Score"), ("IFTA", "Interstitial fibrosis and tubular atrophy"), ("eGFR", "Estimated glomerular filtration rate")]},
 "f10": {"alt": "Six safety habits on treatment shown as icons: preventive antibiotic, hepatitis B test and vaccines, fever means call today, hand washing, bone and sugar checks, and heart protection.",
         "desc": "Six habits that protect patients while immunity is suppressed.",
         "abbr": [("PJP", "Pneumocystis jirovecii pneumonia")]},
}

GLOSSARY_ABBR = [
 ("AAV", "ANCA-associated vasculitis"), ("ACR", "American College of Rheumatology"), ("ANCA", "Antineutrophil cytoplasmic antibodies"),
 ("anti-GBM", "Anti-glomerular basement membrane (antibodies or disease)"), ("ARRS", "ANCA Renal Risk Score"),
 ("C5a", "Complement fragment 5a, a signal that attracts neutrophils"), ("CT", "Computed tomography"),
 ("EGPA", "Eosinophilic granulomatosis with polyangiitis"), ("eGFR", "Estimated glomerular filtration rate"),
 ("EMA", "European Medicines Agency"), ("ESKD", "End-stage kidney disease"), ("EULAR", "European Alliance of Associations for Rheumatology"),
 ("EUVAS", "European Vasculitis Society"), ("FDA", "US Food and Drug Administration"), ("FFS", "Five-Factor Score"),
 ("GN", "Glomerulonephritis"), ("GPA", "Granulomatosis with polyangiitis"), ("IFTA", "Interstitial fibrosis and tubular atrophy"),
 ("IgG", "Immunoglobulin G"), ("KDIGO", "Kidney Disease: Improving Global Outcomes"), ("MPA", "Microscopic polyangiitis"),
 ("MPO", "Myeloperoxidase"), ("NEJM", "New England Journal of Medicine"), ("NETs", "Neutrophil extracellular traps"),
 ("PAN", "Polyarteritis nodosa"), ("PJP", "Pneumocystis jirovecii pneumonia"), ("PR3", "Proteinase 3"),
 ("RCT", "Randomized controlled trial"), ("RPGN", "Rapidly progressive glomerulonephritis"),
 ("TMP-SMX", "Trimethoprim-sulfamethoxazole (cotrimoxazole)"),
]
GLOSSARY_TERMS = [
 ("Crescent", "A cap of cells and fibrin that fills the space around a damaged glomerulus; a sign of severe, active injury."),
 ("Fibrinoid necrosis", "Death of the vessel wall with fibrin deposited in it, seen under the microscope in active vasculitis."),
 ("Glomerulus", "One of the kidney's tiny filters, a knot of capillaries; plural glomeruli."),
 ("Induction", "The first phase of treatment, which stops the immune attack."),
 ("Maintenance", "The second phase of treatment, which keeps the disease in remission."),
 ("Microaneurysm", "A small balloon-like bulge in an artery wall, typical of polyarteritis nodosa."),
 ("Mononeuritis multiplex", "Damage to two or more separate nerves, causing patchy numbness or weakness."),
 ("Neutrophil", "The most common white blood cell, the body's first responder to germs."),
 ("Pauci-immune", "With few or no antibody deposits on immunofluorescence, the pattern of ANCA glomerulonephritis."),
 ("Plasma exchange", "A machine treatment that removes the liquid part of the blood and replaces it, removing antibodies."),
 ("Practice point", "A KDIGO statement of expert guidance without a formal evidence grade."),
 ("Readjudication", "A fresh, blinded review of trial outcomes by an independent group."),
 ("Relapse", "Return of active disease after remission."),
 ("Remission", "No signs of active disease."),
 ("Retraction", "Formal withdrawal of a published paper by the journal."),
 ("Surrogate outcome", "A laboratory value or marker used in place of an outcome patients feel, such as an ANCA titer."),
 ("Vasculitis", "Inflammation of blood vessel walls."),
]

# Glossary TL/CEB/KAP header strings
GLOSS_HEAD = ("Glossary &amp; abbreviations", "Glosaryo at mga daglat", "Glosaryo ug mga minubo", "Glosaryo at deng daglat")

RELATED = [
 ("nephritic-syndromes.html", "Glomerular Disease", "Nephritic Syndromes", "Blood in the urine with rising creatinine: the urgent work-up."),
 ("anti-gbm-disease.html", "Glomerular Emergency", "Anti-GBM Disease", "The other antibody that causes crescents, and double-positive disease."),
 ("glomerulonephritis.html", "Glomerular Disease", "Glomerulonephritis", "Inflammatory and protein-leaking glomerular diseases, biopsy and treatment."),
 ("complement-targeted-therapy-kidney-disease.html", "Glomerular Disease", "Complement-Mediated Kidney Disease", "How complement injures the glomerulus and the drugs that block it."),
 ("lupus-nephritis.html", "Glomerular Disease", "Lupus Nephritis", "Another autoimmune cause of glomerulonephritis."),
 ("hematuria-blood-in-urine.html", "Urine", "Hematuria: Blood in the Urine", "When blood in the urine points to the kidney filters."),
]

CALCS_END = [
 ("calc-anca-renal-risk.html", "ANCA Renal Risk Score", "Three biopsy and laboratory findings into a 3-year kidney failure risk."),
 ("calc-five-factor-score.html", "Five-Factor Score (1996 and 2009)", "Prognosis in polyarteritis nodosa and the ANCA vasculitides."),
 ("calc-nephritic-toolkit.html", "Nephritic syndrome toolkit", "Work-up and differential for nephritic presentations."),
 ("calc-aki-staging.html", "Acute kidney injury (AKI) staging", "Stage acute kidney injury by creatinine and urine output."),
 ("calc-egfr-ckd-epi.html", "eGFR (CKD-EPI 2021)", "Estimate kidney function from creatinine."),
]
