# -*- coding: utf-8 -*-
"""CAKUT guide, Clinicians tab (English only), POD voice.

Blueprint: docs/cakut/GUIDE-BLUEPRINT-v2.md, Section 4. Every number here is in the cited source
(PubMed-verified November 30, 2026). Numbers the review reports from other papers are attributed to
the primary paper when we verified it, otherwise to the review. Fig tokens {{fig:fN}} and calc
tokens {{calc:href|title|desc}} are expanded by build_guide.py.
"""

HERO_SUMMARY = [
 ("Diagnosis.", "Congenital anomalies of the kidney and urinary tract (CAKUT) are the leading cause of kidney failure in children and a common, often unrecognized cause in young adults; the shared lesion is a nephron deficit fixed before birth. Ultrasound defines most phenotypes, and adult \"reflux nephropathy\" is usually congenital hypodysplasia."),
 ("Genetics.", "Whole-genome sequencing found a single-gene cause in 4.9% of 1,052 patients; the yield rose with cystic dysplasia, family history, consanguinity and features outside the kidney. Look at the eyes, ears, pancreas and genital tract."),
 ("Practice.", "Follow for life, closest around puberty; use renin–angiotensin blockade for proteinuria or hypertension, and plan transition, pregnancy and cardiovascular care."),
]

CLINICAL_ABSTRACT = """
<h4>Background</h4>
<p>Congenital anomalies of the kidney and urinary tract (CAKUT) are structural defects of kidney and urinary tract development: hypoplasia, dysplasia, agenesis, multicystic dysplastic kidney (MCDK), duplication, ectopia and fusion, ureteropelvic junction obstruction, megaureter, posterior urethral valves (PUV), vesicoureteral reflux (VUR) and bladder exstrophy. Birth prevalence is about 3.83 per 1,000, and CAKUT accounts for 20% to 30% of anomalies found on prenatal ultrasound. They are the leading cause of kidney failure in children, yet the median start of kidney replacement therapy (KRT) is 31 years, so most kidney failure from CAKUT occurs in adults.</p>
<h4>Mechanism</h4>
<p>The ureteric bud and the metanephric mesenchyme signal to each other from about week 5; branching of the bud sets the number of nephrons, and nephrogenesis is largely complete by 32 to 36 weeks. A bud that never forms, arises in the wrong place, or drains against obstruction leaves fewer or disorganized nephrons. The deficit cannot be repaired after birth. Surviving nephrons hyperfilter, which leads to hypertension, proteinuria and slow loss of function, often accelerating around puberty.</p>
<h4>Diagnosis and genetics</h4>
<ul>
<li>Ultrasound defines most phenotypes; dysplasia is diagnosed clinically by reduced corticomedullary differentiation, cortical thinning, increased echogenicity or cysts (expert consensus).</li>
<li>Test genetically when disease is syndromic, familial, bilateral or cystic, when a solitary kidney has contralateral damage, or when chronic kidney disease (CKD) has no known cause. In the 100,000 Genomes Project the yield was 4.9% overall, 7.4% in agenesis or hypodysplasia and 11.1% in cystic dysplasia; features outside the kidney, consanguinity and family history each independently predicted a diagnosis.</li>
<li>HNF1B (hepatocyte nuclear factor 1 beta) is the commonest single-gene cause (cysts, early diabetes, low magnesium, abnormal liver tests); PAX2 (paired box gene 2) affects the optic nerve in about 72% of patients.</li>
</ul>
<h4>Evidence</h4>
<p>In infants with grade III to V reflux, two years of antibiotic prophylaxis lowered the first urinary tract infection from 35.6% to 21.2% (number needed to treat 7) without changing new scars or estimated glomerular filtration rate. In the ESCAPE trial, intensified blood pressure control on a fixed angiotensin-converting enzyme (ACE) inhibitor lowered the primary kidney endpoint from 41.7% to 29.9%; ACE inhibition itself was not randomized. By age 18, 75% of children with a congenital solitary functioning kidney had some sign of kidney injury and 39% severe injury.</p>
<h4>Practice</h4>
<p>Follow every patient for life with blood pressure, urine protein, growth and kidney function, more often before and during puberty. Use renin–angiotensin blockade for proteinuria or hypertension, not for the diagnosis alone. Plan transition to adult care, counsel about pregnancy, and manage cardiovascular risk.</p>
<p class="ca-bottom">CAKUT is a lifelong nephron deficit: name the congenital cause, test selectively where the yield is, protect the nephrons that formed, and carry the plan from the pediatric clinic into adult care.</p>
"""

SCORECARD = [
 ("4.9%", "Single-gene diagnosis by whole-genome sequencing in 1,052 patients; 11.1% in cystic dysplasia"),
 ('31<span class="u">y</span>', "Median age at start of KRT with CAKUT, vs 61 years for other causes (Wühl 2013)"),
 ("7", "NNT: 2 years of prophylaxis prevents one UTI in infants with grade III–V reflux; scars unchanged"),
 ("75%", "Any kidney injury by age 18 with a congenital solitary functioning kidney; 39% severe (2023)"),
]
SCORECARD_SRC = "ERKNet consensus 2022 · KDIGO genetics conference 2022"

SECTIONS = [
 {"id": "md-overview", "pill": "The Job", "tag": "Overview",
  "h2": "The job, and a patient in the adult clinic",
  "html": """
<div class="ck-case"><div class="ck-case-lab">First adult visit · fictional case</div>
<p>Jerome Dizon, 19, from Cavite, is transferred from his pediatric nephrologist. A pregnancy scan showed small kidneys. He had urine infections with fever at 4 and 9 months, and a voiding cystourethrogram (VCUG) showed grade IV reflux on both sides. His chart says "reflux nephropathy." His estimated glomerular filtration rate (eGFR) was 72 mL/min/1.73 m² at 13 years and is 51 now. His blood pressure is 138/88 mm Hg, and his urine albumin-to-creatinine ratio is 180 mg/g. Ultrasound shows two small, echogenic kidneys with poor corticomedullary differentiation and no focal scars. An optometrist once noted "a notch in the iris." A maternal cousin started dialysis at 28.</p>
<p class="ck-case-q"><strong>Ask yourself:</strong> What is the real diagnosis? Should he have a genetic test, and for what? What will the next ten years look like? The sections below answer each question. (Values are illustrative, not targets.)</p></div>
<p>Congenital anomalies of the kidney and urinary tract (CAKUT) are structural defects that arise while the kidney and urinary tract are forming. Birth prevalence is about 3.83 per 1,000, and CAKUT make up 20% to 30% of anomalies found on prenatal ultrasound (Hewitt &amp; Montini, 2026). They are the leading cause of chronic kidney disease (CKD) and kidney failure in children. Most patients, though, reach kidney replacement therapy (KRT) as adults (Wühl et al., 2013).</p>
<p>So the job has two halves. Most of these patients are well for years and then lose function in adolescence and early adulthood. Your work is to name the congenital cause, slow what can be slowed, and carry the plan across the gap between pediatric and adult care.</p>
<p>Jerome's label is the commonest trap in this field. Small, echogenic kidneys without focal scars, found before any infection, point to congenital hypodysplasia with reflux, not to damage done by infection. The sections on mechanism, reflux and genetics explain why, and what to do about the iris and the cousin.</p>
<p class="key-rule">Read "chronic pyelonephritis" or "reflux nephropathy" in an adult chart as a prompt to look for a congenital kidney.</p>
"""},

 {"id": "md-mechanism", "pill": "Mechanism", "tag": "Mechanism",
  "h2": "How a kidney is built, and how CAKUT breaks it",
  "html": """
<p>Picture the kidney as a tree. A single shoot grows, branches again and again, and every branch tip bears fruit. The number of branchings decides how much fruit the tree will ever carry. In the kidney, the fruit are nephrons.</p>
<p><strong>The picture has a limit.</strong> A tree keeps growing new branches every season. The human kidney stops. Nephrogenesis is largely complete by 32 to 36 weeks of gestation, and no new nephrons form after birth (Hewitt &amp; Montini, 2026). Whatever number a child is born with is the number they will have for life.</p>
<p>The chain runs in four steps:</p>
<ol class="ck-steps">
<li><strong>The bud.</strong> Around week 4 to 5, the ureteric bud (UB) sprouts from the mesonephric duct and invades the metanephric mesenchyme (MM).</li>
<li><strong>Reciprocal signals.</strong> The MM tells the bud to branch; the bud tips tell the MM to condense into nephron progenitors. Each branch becomes collecting duct; each condensate becomes a nephron. Transcription factors such as HNF1B, PAX2, EYA1, GATA3 and PBX1 run this program.</li>
<li><strong>Where the bud starts matters.</strong> A bud that never forms leaves no kidney (agenesis). A bud that arises too far lateral or too low meets the edge of the mesenchyme: the kidney is dysplastic and the ureter often refluxes or obstructs. Obstruction later in fetal life adds back-pressure dysplasia (Hewitt &amp; Montini, 2026).</li>
<li><strong>The deficit.</strong> Fewer or disorganized nephrons mean less filtration surface and less tubular reserve, even when the newborn creatinine is normal.</li>
</ol>
<p>What follows is physiology you already know. Each surviving nephron hyperfilters. Glomerular capillary pressure rises, protein leaks, and the glomeruli slowly scar. Dysplastic medulla concentrates poorly, so many children pass large volumes of dilute urine and lose salt. The same nephron-number idea explains why babies born small or early carry lifelong kidney risk; see <a href="born-small-kidneys-for-life.html">Born Small, Kidneys for Life</a>.</p>
<p>Environment matters too, as associations rather than proven causes. Maternal obesity and diabetes, malnutrition, and exposure to angiotensin-converting enzyme (ACE) inhibitors, angiotensin receptor blockers (ARBs) or antiepileptic drugs that interfere with folate have all been linked with CAKUT (Hewitt &amp; Montini, 2026).</p>
<div class="table-wrap"><table class="ck-ev">
<thead><tr><th>Claim</th><th>How sure we are</th></tr></thead><tbody>
<tr><td>Bud–mesenchyme signaling builds the nephron number before birth</td><td>Established developmental biology (animal models and human pathology)</td></tr>
<tr><td>Fewer nephrons lead to hyperfiltration, hypertension and proteinuria</td><td>Established physiology</td></tr>
<tr><td>Many common gene variants together add to CAKUT risk</td><td>Hypothesis, supported by early genome studies (Chan et al., 2026)</td></tr>
</tbody></table></div>
{{fig:f8}}
<p class="key-rule">No treatment after birth adds nephrons. Everything we do protects the ones that formed.</p>
"""},

 {"id": "md-phenotypes", "pill": "Phenotypes", "tag": "Phenotypes",
  "h2": "The phenotypes, and how fast they progress",
  "html": """
<p>CAKUT is not one disease. The review groups the phenotypes into kidney anomalies and urinary tract anomalies, and many patients have both (Hewitt &amp; Montini, 2026).</p>
<div class="table-wrap"><table class="ck-variants">
<thead><tr><th>Kidney anomalies</th><th>Urinary tract anomalies</th></tr></thead><tbody>
<tr><td>Hypoplasia (small, normal architecture)</td><td>Ureteropelvic junction obstruction (UPJO)</td></tr>
<tr><td>Dysplasia (disorganized tissue)</td><td>Ureterovesical junction obstruction, megaureter</td></tr>
<tr><td>Multicystic dysplastic kidney (MCDK)</td><td>Posterior urethral valves (PUV)</td></tr>
<tr><td>Agenesis (unilateral or bilateral)</td><td>Vesicoureteral reflux (VUR)</td></tr>
<tr><td>Duplication, ectopia, fusion (horseshoe)</td><td>Bladder or cloacal exstrophy</td></tr>
</tbody></table></div>
<p>Outcome depends on how many nephrons are left. In 312 Italian patients selected for anomalies of kidney number or size, 58 had started dialysis by age 30. Compared with unilateral or bilateral hypodysplasia, the hazard of dialysis was 2.43 for a solitary kidney and 5.1 for hypodysplasia with PUV (Sanna-Cherchi et al., 2009).</p>
<p>The European registry tells the age story. Of 212,930 patients starting KRT from 1990 to 2009, 4,765 (2.2%) had CAKUT. Their median age at start was 31 years, against 61 years for everyone else. Isolated dysplasia started earliest (median 16 years); hypoplasia and urinary tract disorders started at a median of 29.5 to 39.5 years (Wühl et al., 2013).</p>
<p>An adult cohort from two German centers adds detail (Hammett et al., 2026). Among 229 adults with CAKUT and kidney failure, syndromic patients reached kidney failure at a median of 22 years and isolated CAKUT at 28 years. Bilateral involvement reached it at 22 years, unilateral at 37 years. The study was retrospective and selected for kidney failure, so it describes who progresses, not how many do.</p>
{{fig:f2}}
<p class="key-rule">Bilateral, syndromic and dysplastic means faster. Unilateral and isolated means slower, not safe.</p>
"""},

 {"id": "md-dysplasia", "pill": "Hypodysplasia", "tag": "Hypodysplasia",
  "h2": "Hypodysplasia and the puberty cliff",
  "html": """
<p>Hypoplasia means a kidney more than 2 standard deviations (SD) below the expected size for height, with an otherwise normal appearance. Dysplasia is a histologic diagnosis: primitive ducts and islands of cartilage. Because biopsy is rarely justified in a child, the European Rare Kidney Disease Reference Network (ERKNet) consensus accepts typical ultrasound findings as a clinical diagnosis: reduced corticomedullary differentiation, diffuse cortical thinning, increased echogenicity and cysts (Kohl et al., 2022; Hewitt &amp; Montini, 2026). This is expert consensus, not a graded recommendation.</p>
<p>Hypodysplasia dominates pediatric CKD. In the ItalKid registry of 1,197 children with chronic renal failure, hypodysplasia with urinary tract malformations caused 53.6% and isolated hypodysplasia 13.9%; glomerular disease caused only 6.8%. Hypodysplasia with primary VUR alone accounted for 25.8% (Ardissino et al., 2003). The review estimates that combined hypodysplasia makes up about 60% of children with CKD and 40% of those reaching KRT (Hewitt &amp; Montini, 2026).</p>
<p>Then comes puberty. In 210 ItalKid children with hypodysplasia, kidney survival bent downward at 10.9 years in girls and 11.6 years in boys, matching the ages of pubertal onset. The probability of KRT was 9.4% in the first decade and 51.8% in the second (as reported by Hewitt &amp; Montini, 2026). Why is not known. One hypothesis is a mismatch between a fast-growing body and a fixed nephron mass; another implicates sex steroids. Both remain hypotheses.</p>
<p>Track function with a pediatric equation until early adulthood. The CKiD under-25 (CKiD U25) equation covers ages 1 to 25 and moves smoothly into adult care.</p>
{{calc:calc-ckid-u25-egfr.html|CKiD U25 eGFR|Kidney function from creatinine or cystatin C, ages 1 to 25.}}
<p class="key-rule">Shorten the follow-up interval before puberty, not after the eGFR has already fallen.</p>
"""},

 {"id": "md-reflux", "pill": "Reflux", "tag": "Reflux",
  "h2": "Reflux, infection and the end of \"reflux nephropathy\"",
  "html": """
<p>Vesicoureteral reflux (VUR) is urine flowing back from the bladder up the ureter. It is primary, from a congenitally incompetent ureterovesical junction, or secondary to high bladder pressure (PUV, neurogenic bladder) or bladder–bowel dysfunction. Grades I and II are non-dilating; grades III to V are dilating. Over 4 to 5 years about 80% of low-grade and 30% to 50% of high-grade reflux resolves on its own (Hewitt &amp; Montini, 2026).</p>
<p>For decades, a small, scarred-looking kidney in a child with reflux was blamed on ascending infection and called "reflux nephropathy." Antenatal ultrasound changed the story. Dysplastic kidneys were found before any infection, often with high-grade reflux, mostly in boys. The review's conclusion is direct: the main drivers of long-term hypertension, proteinuria and CKD are pre-existing dysplasia and, much less, post-infectious scarring, and the term "reflux nephropathy" should no longer be used (Hewitt &amp; Montini, 2026).</p>
<h3>What the trials show</h3>
<p>A meta-analysis of 7 randomized controlled trials (RCTs) in 1,427 children found that antibiotic prophylaxis did not prevent kidney scarring (pooled risk ratio 0.83, 95% confidence interval [CI] 0.55 to 1.26). The trials enrolled few children with high-grade reflux or dysplasia, so they are weakest exactly where the question matters most (Hewitt et al., 2017).</p>
<p>The PREDICT trial filled that gap (Morello et al., 2023). It randomized 292 infants aged 1 to 5 months with grade III to V reflux and no previous infection to 24 months of prophylaxis or none. A first urinary tract infection (UTI) occurred in 21.2% with prophylaxis and 35.6% without (hazard ratio [HR] 0.55, 95% CI 0.35 to 0.86): 7 infants treated for 2 years to prevent one infection. New scars and eGFR at 24 months did not differ, 64.4% of untreated infants had no infection at all, and non-<em>E. coli</em> organisms and resistance were more common with prophylaxis.</p>
<p>Population data agree. In the United States Renal Data System, kidney failure attributed to reflux nephropathy in people aged 24 and younger fell by 4.4% a year from 2002 to 2021, while coding of other congenital anomalies rose. The move to selective cystography after 2011 has not produced a measurable rise in reflux-related kidney failure (Wolf et al., 2026). This is observational and partly reflects relabeling, which is the point.</p>
<p>In practice: image selectively (major ultrasound abnormalities, atypical organisms, recurrent infections), treat bladder–bowel dysfunction in toilet-trained children, which the review says can halve infections, consider prophylaxis for infants with high-grade reflux, and reserve surgery for breakthrough infections (Hewitt &amp; Montini, 2026). For Jerome, the record that matters is the antenatal scan, not the infections.</p>
{{fig:f5}}
<p class="key-rule">Prevent febrile infections for the child's sake, but do not expect antibiotics to save nephrons that never formed.</p>
"""},

 {"id": "md-obstruction", "pill": "Valves", "tag": "Obstruction",
  "h2": "Obstruction before birth: posterior urethral valves and LUTO",
  "html": """
<p>Lower urinary tract obstruction (LUTO) is bladder outflow obstruction during fetal life. The bladder distends or thickens and the upper tracts dilate. Prevalence is about 1.26 per 10,000, and obstruction-related hypodysplasia accounts for about 10% of children with CKD (Hewitt &amp; Montini, 2026). Most cases are posterior urethral valves, which occur only in boys.</p>
<p>Prenatal signs of a poor outcome include oligohydramnios, cortical cysts and echogenic kidneys, but they do not predict when or whether KRT will be needed. Fetal urine biomarkers are invasive and not validated (Hewitt &amp; Montini, 2026; Capone et al., 2022).</p>
<p>Fetal intervention is the hard question. A meta-analysis of 10 studies and 355 fetuses found that antenatal bladder drainage, mostly vesico-amniotic shunting, improved perinatal survival but not postnatal kidney function (Saccone et al., 2020). The ERKNet consensus says shunting may be offered in selected cases, with parents told about the long-term risk of CKD (Capone et al., 2022). Survival without kidney function is not the outcome families are hoping for, so counsel on both.</p>
<p>After birth, catheter drainage and valve ablation relieve the obstruction. The bladder often stays abnormal: poor storage, high pressure, poor emptying. Many boys also pass large volumes of dilute urine and lose salt. These problems are lifelong, and the bladder must be managed alongside the kidneys. The first year of care is covered in the Academy: <a href="../academy/attending-pediatric-nephrologist-06-cakut-and-valves.html">Pediatric Nephrology Module 6: CAKUT and Valves</a>.</p>
<p class="key-rule">A boy with valves has two organs to protect for life: the kidneys and the bladder that drains them.</p>
"""},

 {"id": "md-sfk", "pill": "One Kidney", "tag": "Solitary Kidney",
  "h2": "The single functioning kidney",
  "html": """
<p>A congenital solitary functioning kidney (SFK) follows unilateral agenesis or an MCDK that involutes. The remaining kidney carries the full load from birth. Compensatory hypertrophy is the expected, healthy response.</p>
<p>The best cohort is the Dutch SOFIA study of 944 patients with a median follow-up of 12.8 years (Groen in 't Woud et al., 2023). By age 18, 75% of children with a congenital SFK had some sign of kidney injury (proteinuria, high blood pressure, lower eGFR or treatment for these) and 39% had severe injury. Risk factors were agenesis as the cause, additional anomalies in the solitary kidney, and a high body mass index (BMI) at last follow-up. These are associations in an observational cohort; the injury markers include surrogates such as proteinuria.</p>
<p>Smaller cohorts disagree on how much the cause matters. In 230 Canadian children, agenesis came with more syndromes and non-kidney anomalies and more hypertension (19% vs 3%) and proteinuria (12% vs 3%) than MCDK (Matsell et al., 2021). In 160 Czech children followed from birth, eGFR was normal in 82% with MCDK and 67% with agenesis, and most kidney damage was mild (Flogelova et al., 2024). Definitions and follow-up differ, so read the direction, not the exact rates.</p>
<p>The follow-up advice comes from expert consensus, not trials. Confirm the diagnosis on neonatal ultrasound and look for compensatory growth. Check blood pressure, urine and growth every year, and consider ambulatory blood pressure monitoring (ABPM) because masked hypertension is common. Add creatinine when the kidney has not grown or another anomaly is present. Avoid excess salt and protein, do not restrict sports, and look for genital tract malformations in girls. If injury appears, an ACE inhibitor is the first-line drug (Groen in 't Woud et al., 2021; La Scola et al., 2022).</p>
{{fig:f6}}
{{calc:calc-pediatric-bp.html|Pediatric blood pressure percentile|Blood pressure percentiles by age, sex and height.}}
<p class="key-rule">A big single kidney is the good news on the scan. A normal-sized one is the warning.</p>
"""},

 {"id": "md-genetics", "pill": "Genetics", "tag": "Genetics",
  "h2": "Who to test, and what a 4.9% yield means",
  "html": """
<p>More than 50 genes can cause CAKUT, and copy number variants (CNVs) explain another 4% to 11% (Kolvenbach et al., 2023; Verbitsky et al., 2019). Earlier studies of selected patients found single-gene causes in 12% to 20%: 17% of 99 children with hypodysplasia and CKD in the ESCAPE cohort, and 14.1% in a large 2025 exome study (Weber et al., 2006; Milo Rasouly et al., 2025). The new whole-genome study is the necessary correction.</p>
<h3>The 100,000 Genomes Project study</h3>
<p>Chan and colleagues (2026) applied clinical-grade whole-genome sequencing (WGS) and a virtual gene panel to 1,052 unrelated patients with CAKUT. Recruitment favored the patients most likely to have a genetic cause: syndromic disease, an affected first-degree relative, several distinct anomalies, or kidney failure before 25 years.</p>
<ul class="ck-list">
<li><strong>Overall yield 4.9%</strong> (52 of 1,052); 6.7% after excluding isolated PUV and bladder exstrophy, where single-gene causes are not established.</li>
<li><strong>By phenotype:</strong> 7.4% in kidney agenesis or hypodysplasia; 11.1% in cystic dysplasia.</li>
<li><strong>Genes:</strong> HNF1B was the commonest (7 patients, 4 with a 17q12 deletion), then PAX2 (3). Fourteen "diagnoses" were phenocopies such as polycystic kidney disease or nephronophthisis, a reminder that phenotyping errors cut both ways.</li>
<li><strong>Predictors:</strong> extrarenal features (odds ratio [OR] 3.1), parental consanguinity (OR 3.0) and family history (OR 2.2) independently predicted a diagnosis. The yield was 9.3%, 12.5% and 9.1% with each, against about 4.3% to 5% without.</li>
<li><strong>Beyond single genes:</strong> common and low-frequency variants were estimated to explain 23% of the variance (95% CI 1% to 45%), and a polygenic risk score for PUV was validated in 77 cases. These are hypothesis-generating findings.</li>
</ul>
<p>What it does not show: the cohort was British and mostly White; patients with a known diagnosis were excluded; and 4.9% describes a population, not your patient. A negative test lowers the chance of a single-gene cause. It does not make the condition non-genetic.</p>
<h3>Who to test</h3>
<p>The review lists the accepted indications: syndromic multi-organ disease; familial kidney dysplasia; bilateral dysplasia, especially with cysts; unilateral MCDK or agenesis with damage to the other kidney; and CKD or KRT of unknown cause at any age (Hewitt &amp; Montini, 2026). A Kidney Disease: Improving Global Outcomes (KDIGO) Controversies Conference advised clinicians to "think genetic": take a family history, note the age of onset, examine for extrarenal features, and consider testing. That is conference advice, not a graded recommendation (KDIGO Conference Participants, 2022).</p>
<p>Ask about family history directly. In 1.1 million adults in three United States health systems, only 5.4% had a family history of CKD recorded, yet a recorded family history was associated with kidney failure (OR 3.16) (Bucaloiu et al., 2026).</p>
<h3>Look beyond the kidney</h3>
<div class="table-wrap"><table>
<thead><tr><th>Clue</th><th>Think of</th></tr></thead><tbody>
<tr><td>Kidney cysts, early diabetes, low magnesium, abnormal liver tests, genital tract malformations, early gout</td><td>HNF1B, including the 17q12 deletion (Clissold et al., 2015)</td></tr>
<tr><td>Optic nerve anomalies; an iris notch (coloboma)</td><td>PAX2 (Harshman &amp; Brophy, 2012; Rather &amp; Sofi, 2026)</td></tr>
<tr><td>Hearing loss, preauricular pits, branchial fistulas</td><td>EYA1, SIX1 (branchio-oto-renal syndrome)</td></tr>
<tr><td>Neurodevelopmental problems, heart defects</td><td>17q12 deletion and other syndromes; 18% of patients with a diagnostic variant in a large exome study (Milo Rasouly et al., 2025)</td></tr>
</tbody></table></div>
<p>Look at the eyes. PAX2-related disorder is autosomal dominant: about 92% of patients have kidney abnormalities and about 72% optic nerve abnormalities. In 2026, a 22-year-old man born to consanguineous parents presented with CKD (eGFR 43 mL/min/1.73 m²), gout, cataracts and iris coloboma in both eyes; exome sequencing found a likely pathogenic PAX2 variant. Iris coloboma is not a recognized PAX2 feature, so this single case may expand the phenotype, and another cause was not completely excluded (Rather &amp; Sofi, 2026). For Jerome, the "notch in the iris," the cousin on dialysis and bilateral hypodysplasia together meet three testing criteria. Ask for a dilated fundus examination as well; the optic nerve is where PAX2 usually shows.</p>
{{fig:f4}}
{{calc:calc-cakut-genetic-testing.html|CAKUT Genetic Testing Pointer|Which testing criteria apply, the published yields that match, and the gene each clue points to.}}
<p class="key-rule">A negative gene test lowers the chance of a single-gene cause. It does not make CAKUT non-genetic.</p>
"""},

 {"id": "md-protect", "pill": "Slow It", "tag": "Management",
  "h2": "Slowing progression, from childhood into adult life",
  "html": """
<p>No treatment restores nephrons, so management protects the ones that formed: lower glomerular pressure, less proteinuria, no avoidable injury.</p>
<p>The ESCAPE trial is the main evidence in children (ESCAPE Trial Group, 2009). It enrolled 385 children aged 3 to 18 years with eGFR 15 to 80 mL/min/1.73 m², about 70% with CAKUT. All received a fixed dose of the ACE inhibitor ramipril and were randomized to intensified or conventional blood pressure control. Over 5 years, the primary endpoint (50% eGFR decline or kidney failure) occurred in 29.9% with intensified control and 41.7% with conventional control (HR 0.65). ACE inhibition itself was not randomized, so the trial shows the value of tighter blood pressure on an ACE inhibitor, not ACE-inhibitor superiority over other drugs.</p>
<p>A post hoc analysis of 280 ESCAPE children found that a larger early fall in proteinuria on ramipril was associated with better kidney survival: compared with less than a 30% fall, a fall of more than 60% carried an HR of 0.42 (van den Belt et al., 2018). Proteinuria is a surrogate, but this supports treating it.</p>
<p>The ItalKid registry points the other way. In 41 children with hypodysplasia given ACE inhibitors and 123 matched controls, progression did not clearly differ (Ardissino et al., 2007). The study was observational and retrospective, and it raises the possibility that glomerular hypertension is not the main driver in many of these children. The review's synthesis is selective use: renin–angiotensin system (RAS) blockade for children with proteinuria or hypertension, with caution in infants, and less clear benefit without them (Hewitt &amp; Montini, 2026).</p>
<p>In adults, follow the general CKD guidance for blood pressure, albuminuria and cardiovascular risk. We found no trial designed for adults with CAKUT, so do not assume the size of benefit seen in other kidney diseases. Across all ages: avoid nonsteroidal anti-inflammatory drugs (NSAIDs) and dehydration, replace salt and water in salt-wasting children, support growth, and keep weight healthy, since a high BMI was linked with injury in the solitary-kidney cohort (Groen in 't Woud et al., 2023).</p>
{{calc:calc-pediatric-ckd-krt-risk.html|Pediatric CKD kidney failure risk|Risk of needing kidney replacement therapy in children with CKD.}}
{{fig:f10}}
<p class="key-rule">Treat the proteinuria and the blood pressure you can measure. Do not start a drug for the diagnosis alone.</p>
"""},

 {"id": "md-adult", "pill": "Adult Years", "tag": "Adult Outcomes",
  "h2": "The adult years",
  "html": """
<p>CAKUT accounts for 40% to 50% of children and adolescents starting KRT but under 5% of adults, partly because adult registries have filed these patients under "reflux nephropathy" or "chronic pyelonephritis" (Hewitt &amp; Montini, 2026). When the European Renal Association (ERA) Registry regrouped inherited kidney disease and CAKUT into one category, it became the commonest cause of kidney failure under 20 years (41.0%) and, among prevalent patients, the commonest cause under 45 years (29.1%). CAKUT alone was 1.5% of incident adult cases (Ortiz et al., 2025).</p>
<p>On KRT, people with CAKUT do comparatively well. In the European registry, 10-year survival was 76.4% against 70.7% for age- and sex-matched patients with other kidney diseases, mainly because of lower cardiovascular mortality (Wühl et al., 2013).</p>
<h3>What adult care adds</h3>
<ul class="ck-list">
<li><strong>Cardiovascular risk.</strong> CKD from childhood brings hypertension, dyslipidemia and vascular calcification (Hewitt &amp; Montini, 2026).</li>
<li><strong>Pregnancy.</strong> A meta-analysis of 879 pregnancies in women with reflux nephropathy found higher odds of pregnancy-induced hypertension (OR 5.55) and preeclampsia (OR 6.04) than low-risk controls, with no difference in preterm or cesarean delivery. The series had no internal controls (Attini et al., 2018). Women with resolved reflux and normal function are at much lower risk (Hewitt &amp; Montini, 2026). Plan pregnancy with nephrology and obstetrics.</li>
<li><strong>Cancer.</strong> Among 1.5 million Israeli army recruits followed for a mean of 30 years, CAKUT was associated with urinary tract cancer (adjusted HR 1.98 in men and 5.88 in women), but absolute numbers were small (Calderon-Margalit et al., 2021): 15 cancers among 3,165 recruits with CAKUT (Hewitt &amp; Montini, 2026). Evaluate hematuria; do not screen without symptoms.</li>
<li><strong>Brain and mind.</strong> Neurocognitive deficits, syndromic features and the weight of a lifelong condition can show as insecurity or depression (Hewitt &amp; Montini, 2026).</li>
<li><strong>Transition.</strong> The review calls for structured transition programs, ideally joint pediatric–adult clinics (Hewitt &amp; Montini, 2026).</li>
</ul>
{{fig:f9}}
{{calc:calc-egfr-ckd-epi.html|eGFR (CKD-EPI 2021)|Adult kidney function from creatinine.}}
<p class="key-rule">The adult who carries a pediatric diagnosis needs the pediatric history: get the antenatal scan, the cystogram and the first creatinine.</p>
"""},

 {"id": "md-ph", "pill": "Philippines", "tag": "Philippine Practice",
  "h2": "CAKUT in Philippine practice",
  "html": """
<p>A 2026 analysis of 23,620 children starting maintenance KRT in 80 countries found that immune-mediated glomerular disease was the commonest cause in Southeast Asia, while CAKUT and hereditary disease predominated in younger children everywhere (Borzych-Dużałka et al., 2026). So the toddler starting dialysis in a Philippine unit is likely to have CAKUT, and the teenager more often has glomerular disease. We found no published Philippine CAKUT outcome cohort (PubMed search, November 30, 2026).</p>
<p>Three practical points follow. First, a third-trimester scan is not done in every pregnancy, so some CAKUT presents late: with a urine infection, poor growth, high blood pressure, or CKD in a young adult. Second, genetic testing is usually a send-out panel paid for by the family, so choose patients by the predictors that raise the yield. Third, transition crosses institutions; give the family a summary with the antenatal findings, imaging, the first creatinine and the eGFR trend.</p>
<p class="key-rule">Where testing is scarce, spend it where the yield is: cystic or bilateral dysplasia, a family history, related parents, or features outside the kidney.</p>
"""},

 {"id": "md-evidence", "pill": "Evidence", "tag": "Evidence",
  "h2": "Evidence table, and what is still uncertain",
  "html": """
<div class="table-wrap"><table class="ck-ev">
<thead><tr><th>Question</th><th>Best evidence</th><th>Design and size</th><th>Result</th><th>Certainty, and what it does not show</th></tr></thead><tbody>
<tr><td>How often is a single-gene cause found?</td><td>Chan et al., 2026</td><td>WGS, 1,052 selected patients</td><td>4.9% overall; 7.4% agenesis/hypodysplasia; 11.1% cystic dysplasia</td><td>Moderate; British, mostly White, preselected cohort</td></tr>
<tr><td>Who is more likely to have one?</td><td>Chan et al., 2026</td><td>Multivariable analysis, same cohort</td><td>Extrarenal features OR 3.1; consanguinity OR 3.0; family history OR 2.2</td><td>Associations; not a validated prediction model</td></tr>
<tr><td>When does kidney failure come?</td><td>Wühl et al., 2013</td><td>ERA-EDTA registry, 4,765 patients</td><td>Median KRT start 31 vs 61 years</td><td>Registry coding errors likely undercount CAKUT</td></tr>
<tr><td>Does prophylaxis help infants with high-grade VUR?</td><td>Morello et al., 2023</td><td>RCT, 292 infants</td><td>First UTI 21.2% vs 35.6%; number needed to treat (NNT) 7 over 2 years</td><td>High for infection; no effect on scars or eGFR at 2 years</td></tr>
<tr><td>Does prophylaxis prevent scars after UTI?</td><td>Hewitt et al., 2017</td><td>Meta-analysis, 7 RCTs, 1,427 children</td><td>Pooled RR 0.83 (CI 0.55–1.26)</td><td>Few high-grade or dysplastic kidneys enrolled</td></tr>
<tr><td>Does tighter blood pressure slow pediatric CKD?</td><td>ESCAPE, 2009</td><td>RCT, 385 children, 70% CAKUT</td><td>Endpoint 29.9% vs 41.7% (HR 0.65)</td><td>ACE inhibition not randomized</td></tr>
<tr><td>How does a solitary kidney fare?</td><td>Groen in 't Woud et al., 2023</td><td>Cohort, 944 patients</td><td>Any injury 75%, severe 39% by age 18</td><td>Observational; injury includes surrogates</td></tr>
<tr><td>Does fetal shunting help LUTO?</td><td>Saccone et al., 2020</td><td>Meta-analysis, 355 fetuses</td><td>Better perinatal survival, not kidney function</td><td>Low; mostly nonrandomized studies</td></tr>
<tr><td>Is there an adult cancer risk?</td><td>Calderon-Margalit et al., 2021</td><td>Cohort, 1.5 million recruits</td><td>HR 1.98 (men), 5.88 (women); 15 cancers among 3,165 with CAKUT</td><td>Association; low absolute risk; smoking not measured</td></tr>
</tbody></table></div>
<h3>Still uncertain</h3>
<ul class="ck-list">
<li>Why progression speeds up at puberty, and whether anything slows it.</li>
<li>Which fetuses benefit from intervention, and whether any intervention preserves kidney function.</li>
<li>Which children and adults with CAKUT benefit from RAS blockade.</li>
<li>Long-term adult outcomes of the solitary kidney, followed from birth.</li>
<li>The non-Mendelian genetics of CAKUT, which may explain much of the "missing" heritability.</li>
<li>Philippine data: no local cohort has been published.</li>
</ul>
"""},
]

FIG_TEXT = {
 "f2": {"alt": "Anatomical map of both kidneys, the ureters, the bladder and the urethra with nine numbered callouts showing where each congenital anomaly sits, from a small kidney to posterior urethral valves.",
        "desc": "Where each kind of CAKUT sits, from the kidney itself down to the urethra.",
        "abbr": [("CAKUT", "Congenital anomalies of the kidney and urinary tract"), ("UPJ", "Ureteropelvic junction")]},
 "f4": {"alt": "Body outline with seven clue icons (eyes, ears, pancreas, genital tract, heart, spine and brain), a small family tree, and a bar chart of single-gene yields by whole-genome sequencing from 4.9% to 12.5%.",
        "desc": "Clues outside the kidney and in the family that make a single-gene cause more likely, with the yields from the 100,000 Genomes Project study.",
        "abbr": [("HNF1B", "Hepatocyte nuclear factor 1 beta (gene)"), ("PAX2", "Paired box gene 2"), ("BOR", "Branchio-oto-renal syndrome")]},
 "f5": {"alt": "Comparison of the old story, in which infections scar the kidney, with the current view of a kidney small from birth; below, two arrays of 100 infants show 21 versus 36 urine infections with and without daily antibiotics.",
        "desc": "Why \"reflux nephropathy\" is being retired, and what daily antibiotics did in the PREDICT trial.",
        "abbr": [("UTI", "Urinary tract infection")]},
 "f6": {"alt": "Two single kidneys, one normal-sized and one enlarged, above three color-coded risk tiers with matching checks and four everyday habits.",
        "desc": "Living with one kidney: compensatory growth is reassuring, and checks scale with risk.",
        "abbr": []},
 "f8": {"alt": "Mechanism figure: a fetal kidney with a magnified ureteric bud meeting metanephric mesenchyme, three failure modes (no bud, misplaced bud, fetal obstruction), and a bottom flow from fewer nephrons to hyperfiltration to protective care.",
        "desc": "How the kidney is built from the ureteric bud and metanephric mesenchyme, how CAKUT breaks the process, and why the nephron deficit leads to hyperfiltration.",
        "abbr": [("UB", "Ureteric bud"), ("MM", "Metanephric mesenchyme"), ("HNF1B", "Hepatocyte nuclear factor 1 beta"), ("PAX2", "Paired box gene 2"), ("EYA1", "Eyes absent homolog 1"), ("GATA3", "GATA binding protein 3"), ("PBX1", "Pre-B-cell leukemia homeobox 1")]},
 "f9": {"alt": "Six tiles describing adult life with CAKUT: later kidney failure, survival on dialysis or after transplant, pregnancy, heart health, rare urinary tract cancer, and emotional support.",
        "desc": "What adult life with CAKUT can bring, with the absolute numbers from the studies.",
        "abbr": [("CAKUT", "Congenital anomalies of the kidney and urinary tract")]},
 "f10": {"alt": "Journal-style algorithm from the CAKUT phenotype through the genetic testing decision to life-course follow-up and transition to adult care.",
         "desc": "Genetic testing and lifelong follow-up on one page.",
         "abbr": [("CAKUT", "Congenital anomalies of the kidney and urinary tract"), ("eGFR", "Estimated glomerular filtration rate"), ("BOR", "Branchio-oto-renal syndrome")]},
}

GLOSSARY_ABBR = [
 ("ABPM", "Ambulatory blood pressure monitoring"), ("ACE", "Angiotensin-converting enzyme"), ("ARB", "Angiotensin receptor blocker"),
 ("BMI", "Body mass index"), ("BOR", "Branchio-oto-renal syndrome"), ("CAKUT", "Congenital anomalies of the kidney and urinary tract"),
 ("CI", "Confidence interval"), ("CKD", "Chronic kidney disease"), ("CKiD U25", "Chronic Kidney Disease in Children under-25 equation"),
 ("CNV", "Copy number variant"), ("eGFR", "Estimated glomerular filtration rate"), ("ERA", "European Renal Association"),
 ("ERKNet", "European Rare Kidney Disease Reference Network"), ("HNF1B", "Hepatocyte nuclear factor 1 beta (gene)"), ("HR", "Hazard ratio"),
 ("KDIGO", "Kidney Disease: Improving Global Outcomes"), ("KRT", "Kidney replacement therapy (dialysis or transplant)"),
 ("LUTO", "Lower urinary tract obstruction"), ("MCDK", "Multicystic dysplastic kidney"), ("MM", "Metanephric mesenchyme"),
 ("NNT", "Number needed to treat"), ("NSAIDs", "Nonsteroidal anti-inflammatory drugs"), ("OR", "Odds ratio"), ("PAX2", "Paired box gene 2"),
 ("PUV", "Posterior urethral valves"), ("RAS", "Renin–angiotensin system"), ("RCT", "Randomized controlled trial"),
 ("RR", "Risk ratio"), ("SD", "Standard deviation"), ("SFK", "Solitary functioning kidney"), ("UB", "Ureteric bud"),
 ("UPJO", "Ureteropelvic junction obstruction"), ("UTI", "Urinary tract infection"), ("VCUG", "Voiding cystourethrogram"),
 ("VUR", "Vesicoureteral reflux"), ("WGS", "Whole-genome sequencing"),
]
GLOSSARY_TERMS = [
 ("Agenesis", "A kidney that never formed."),
 ("Bladder–bowel dysfunction", "Holding urine and stool, constipation and poor bladder emptying in a toilet-trained child; raises the risk of urine infections."),
 ("Coloboma", "A gap or notch in a structure of the eye, such as the iris or the optic nerve, present from birth."),
 ("Compensatory hypertrophy", "Growth of a single kidney beyond normal size as it takes on the work of two."),
 ("Consanguinity", "Parents who are blood relatives, such as cousins."),
 ("Dysplasia", "Kidney tissue that formed in a disorganized way and works less well."),
 ("Hyperfiltration", "Each remaining filter working harder than normal; over years it can damage the filters."),
 ("Hypoplasia", "A kidney that is small but otherwise normally built."),
 ("Metanephric mesenchyme", "The patch of tissue in the embryo that forms the nephrons."),
 ("Multicystic dysplastic kidney", "A nonfunctioning kidney made of cysts, which usually shrinks over time."),
 ("Nephron", "One of the kidney's filtering units; each kidney has hundreds of thousands to over a million."),
 ("Nephron endowment", "The number of nephrons a person is born with."),
 ("Penetrance", "How often people who carry a gene change actually show the condition."),
 ("Phenocopy", "A condition that looks like another but has a different cause."),
 ("Posterior urethral valves", "Thin folds in the urethra of a baby boy that block urine flow before birth."),
 ("Transition", "The planned move from children's to adult health care."),
 ("Ureteric bud", "The shoot in the embryo that grows into the ureter, renal pelvis and collecting ducts."),
 ("Vesicoureteral reflux", "Urine flowing backward from the bladder up toward the kidney."),
 ("Voiding cystourethrogram", "An X-ray taken while the bladder fills and empties, to look for reflux and valves."),
]

GLOSS_HEAD = ("Glossary &amp; abbreviations", "Glosaryo at mga daglat", "Glosaryo ug mga minubo", "Glosaryo at deng daglat")

RELATED = [
 ("born-small-kidneys-for-life.html", "Kidney Development", "Born Small, Kidneys for Life", "Low birth weight, prematurity and the nephrons you are born with."),
 ("ckd-children-young-adults.html", "Chronic Kidney Disease", "CKD in Children and Young Adults", "Growth, school and the move to adult care."),
 ("preventing-uti.html", "Urinary Tract", "Preventing Urinary Tract Infections", "Practical habits that lower urine infections."),
 ("recurrent-uti-ckd.html", "Urinary Tract", "Recurrent UTI and CKD", "When urine infections keep coming back."),
 ("ckd-and-pregnancy.html", "Women's Health", "CKD and Pregnancy", "Planning a pregnancy with kidney disease."),
 ("polycystic-kidney-disease.html", "Inherited Kidney Disease", "Polycystic Kidney Disease", "The commonest inherited cystic kidney disease, and how it differs."),
]

CALCS_END = [
 ("calc-cakut-genetic-testing.html", "CAKUT Genetic Testing Pointer", "Testing criteria, matching yields and gene clues."),
 ("calc-ckid-u25-egfr.html", "CKiD U25 eGFR", "Kidney function, ages 1 to 25."),
 ("calc-schwartz-egfr.html", "Bedside Schwartz eGFR", "Quick pediatric kidney function from height and creatinine."),
 ("calc-pediatric-bp.html", "Pediatric blood pressure percentile", "Percentiles by age, sex and height."),
 ("calc-pediatric-ckd-krt-risk.html", "Pediatric CKD kidney failure risk", "Risk of kidney replacement therapy in children with CKD."),
 ("calc-egfr-ckd-epi.html", "eGFR (CKD-EPI 2021)", "Adult kidney function from creatinine."),
]
