# -*- coding: utf-8 -*-
"""TTP and other thrombotic microangiopathies: Clinicians tab (English only).

Seed paper: Scully, Carter & Subhan, Nephrol Dial Transplant 2026 (gfag264), "Thrombotic thrombocytopenic purpura:
treatment standard". Every other number is from a PubMed-verified source in refs.json (checked December 9, 2026) or is
labeled arithmetic. Fig tokens {{fig:xN}} and calc tokens {{calc:href|title|desc}} are expanded by build_guide.py.
"""

HERO_SUB_MD = ("A physiology-first approach to thrombotic microangiopathy (TMA): why missing ADAMTS13 lets von Willebrand "
               "factor strings capture platelets, how to triage a new TMA in the first hours, the four-part treatment of "
               "immune TTP, relapse prevention, congenital TTP, the complement and secondary TMAs a nephrologist meets, "
               "and what to do when caplacizumab and ADAMTS13 testing are hard to get in the Philippines.")

HERO_SUMMARY = [
 ("Concept.", "Thrombotic thrombocytopenic purpura (TTP) is a severe deficiency of ADAMTS13 (activity usually below 10%). Without it, ultra-large von Willebrand factor (vWF) multimers bind platelets and seed microthrombi in brain, heart and kidney; untreated mortality exceeds 90%."),
 ("Acute.", "Suspect it in any new thrombocytopenia with schistocytes. Draw ADAMTS13 first, score PLASMIC, and if probability is high start plasma exchange (PEX) and steroids within hours. Add rituximab early and caplacizumab where it can be obtained."),
 ("After.", "Immune TTP relapses: check ADAMTS13 every 3 to 6 months and give elective rituximab when activity falls to 15 to 20%. Congenital TTP needs lifelong ADAMTS13 replacement. Kidney-dominant thrombotic microangiopathy (TMA) with ADAMTS13 above 10% points to complement or a secondary cause."),
]

CLINICAL_ABSTRACT = """
<h4>Background</h4>
<p>Thrombotic microangiopathy (TMA) is microangiopathic hemolytic anemia (MAHA) with thrombocytopenia and organ injury. Thrombotic thrombocytopenic purpura (TTP) is the TMA that kills fastest: mortality exceeds 90% without treatment. It results from severe ADAMTS13 deficiency, immune-mediated (iTTP, most cases) or congenital (cTTP, 5–10%).</p>
<h4>Mechanism</h4>
<p>ADAMTS13 cleaves ultra-large von Willebrand factor (vWF) multimers unfolded by shear. When it is absent, platelets bind vWF through glycoprotein Ib, forming platelet-rich microthrombi in the brain, heart, kidney and gut, and red cells are sheared into schistocytes.</p>
<h4>Diagnosis</h4>
<ul>
<li>Blood smear for schistocytes, hemolysis markers, negative direct antiglobulin test (DAT), coagulation screen.</li>
<li>PLASMIC score 6–7 or French score: high pretest probability; act before the ADAMTS13 result.</li>
<li>ADAMTS13 activity below 10% confirms TTP; draw it before the first plasma.</li>
</ul>
<h4>Treatment of acute iTTP</h4>
<ul>
<li>PEX 1.5 plasma volumes daily for 3 days, then 1.0 plasma volume until the platelet count normalizes.</li>
<li>Methylprednisolone up to 1 g daily for up to 3 days, or prednisolone 1 mg/kg/day.</li>
<li>Rituximab 375 mg/m² within 3 days, given after PEX with at least 4 h before the next exchange.</li>
<li>Caplacizumab 10 mg IV before the first PEX, then 10 mg SC daily until ADAMTS13 activity exceeds 20%. Access is limited in the Philippines.</li>
</ul>
<h4>Evidence</h4>
<p>PEX beat plasma infusion in a randomized trial. Caplacizumab cut recurrence from 38% to 12% in HERCULES and was associated with 4.2-fold lower 3-month mortality versus historical controls in CAPLA 1000+. Recombinant ADAMTS13 reached a mean peak activity of 101% versus 19% with plasma-based therapy in cTTP.</p>
<p class="ca-bottom">Treat on suspicion, confirm with ADAMTS13, and follow for life: the enzyme level, not the platelet count, predicts relapse.</p>
"""

SCORECARD = [
 (">90<span class=\"u\">%</span>", "Mortality of untreated TTP (Scully 2026)"),
 ("78<span class=\"u\">%</span>", "6-month response with plasma exchange vs 49% with plasma infusion (Rock 1991)"),
 ("12<span class=\"u\">%</span>", "TTP recurrence with caplacizumab vs 38% with placebo (HERCULES 2019)"),
 ("101<span class=\"u\">%</span>", "Peak ADAMTS13 activity on recombinant enzyme vs 19% on plasma (cTTP, 2024)"),
]
SCORECARD_SRC = "Scully et al., NDT 2026 treatment standard"

PLASMIC_WIDGET = """
<div class="tm-calc" id="tm-plasmic">
<div class="tm-calc-h">PLASMIC score <span>(Bendapudi et al., 2017). One point each.</span></div>
<label><input type="checkbox" value="1"> Platelet count below 30 × 10⁹/L</label>
<label><input type="checkbox" value="1"> Hemolysis: reticulocytes above 2.5%, undetectable haptoglobin, or indirect bilirubin above 2 mg/dL</label>
<label><input type="checkbox" value="1"> No active cancer</label>
<label><input type="checkbox" value="1"> No solid-organ or stem-cell transplant</label>
<label><input type="checkbox" value="1"> Mean corpuscular volume (MCV) below 90 fL</label>
<label><input type="checkbox" value="1"> International normalized ratio (INR) below 1.5</label>
<label><input type="checkbox" value="1"> Creatinine below 2.0 mg/dL (177 µmol/L)</label>
<div class="tm-calc-out" aria-live="polite"><strong id="tm-plasmic-n">0</strong> / 7 · <span id="tm-plasmic-r">Low probability (0–4). Look hard for another cause, but send ADAMTS13 if TMA is unexplained.</span></div>
</div>
<script>
(function(){var b=document.getElementById('tm-plasmic');if(!b)return;var n=document.getElementById('tm-plasmic-n'),r=document.getElementById('tm-plasmic-r');
function u(){var s=b.querySelectorAll('input:checked').length;n.textContent=s;
r.textContent=s>=6?'High probability (6–7). Start plasma exchange and steroids now; do not wait for ADAMTS13.':s==5?'Intermediate (5). Discuss with hematology; treat if the clinical picture fits.':'Low probability (0–4). Look hard for another cause, but send ADAMTS13 if TMA is unexplained.';
b.className='tm-calc'+(s>=6?' tm-hi':s==5?' tm-mid':'');}
b.addEventListener('change',u);})();
</script>
"""

SECTIONS = [
 {"id": "md-overview", "pill": "Two Patients", "tag": "Overview",
  "h2": "Two patients, one smear",
  "html": """
<div class="fp-case"><div class="fp-case-lab">Emergency room · fictional cases</div>
<p><strong>Rhea, 32</strong>, a call-center agent from Quezon City, has had headaches and bruises on her legs for four days. Today her husband brings her in because she cannot find her words. Platelets are 14 × 10⁹/L, hemoglobin 72 g/L, lactate dehydrogenase (LDH) five times the upper limit, haptoglobin undetectable, creatinine 1.3 mg/dL, prothrombin time normal. The smear shows many schistocytes. The resident has requested four units of platelet concentrate.</p>
<p><strong>Mang Ramon, 41</strong>, a jeepney driver from Tarlac, has never taken his blood pressure pills. He arrives breathless with blood pressure 240/140 mmHg, blurred vision, platelets 68 × 10⁹/L, schistocytes on the smear and creatinine 7.8 mg/dL.</p>
<p class="fp-case-q"><strong>Ask yourself:</strong> both have a thrombotic microangiopathy. Which one needs plasma exchange tonight, and which one first needs blood pressure control and a hunt for complement disease? What should happen to Rhea's platelet order? (Values are illustrative.)</p></div>
<p>Thrombotic microangiopathy (TMA) is a pattern, not a diagnosis: hemolysis with red cell fragments, a low platelet count and ischemic organ injury from platelet-rich or fibrin-rich thrombi in arterioles and capillaries (George &amp; Nester, 2014). Thrombotic thrombocytopenic purpura (TTP) is the cause that must not be missed, because it is fatal in more than 90% of untreated patients and highly treatable when recognized (Scully et al., 2026).</p>
<p>Rhea has the TTP signature: platelets below 30 × 10⁹/L, brain involvement and only modest kidney injury. Mang Ramon has the opposite pattern: severe kidney injury with a less profound platelet fall, in the setting of malignant hypertension. The smear is the same; the treatment is not.</p>
<p class="key-rule">New thrombocytopenia plus anemia: look at the smear today. If there are schistocytes, think TTP first and draw ADAMTS13 before any plasma.</p>
"""},

 {"id": "md-physiology", "pill": "Physiology", "tag": "Pathophysiology",
  "h2": "Why missing scissors cause clots: vWF and ADAMTS13",
  "html": """
{{fig:m1}}
<p>Von Willebrand factor (vWF) is released from endothelial cells as ultra-large multimers. Under arteriolar shear, the strings unfold and expose the A1 domain, which binds platelet glycoprotein Ib (GPIb). The same unfolding exposes a cleavage site in the A2 domain to ADAMTS13 (a disintegrin and metalloproteinase with a thrombospondin type 1 motif, member 13), which trims the strings into smaller, less adhesive multimers. ADAMTS13 normally circulates in a closed conformation and opens on binding vWF (Scully et al., 2026).</p>
<p>When ADAMTS13 activity falls below about 10%, platelet–vWF strings persist, grow into platelet-rich microthrombi and lodge where shear is high and collaterals are few: brain, heart, kidney, gut and adrenals. Red cells passing partly occluded vessels are torn into schistocytes, and platelets are consumed. The result is thrombocytopenia, MAHA and organ ischemia, not a coagulation disorder: the prothrombin time and fibrinogen are usually normal.</p>
<h3>Immune versus congenital</h3>
<ul>
<li><strong>Immune TTP (iTTP):</strong> polyclonal immunoglobulin G (IgG) autoantibodies, mostly against the spacer domain. At least half are non-inhibitory and act by speeding ADAMTS13 clearance, so a Bethesda-type inhibitor assay can miss them; total anti-ADAMTS13 IgG assays are preferred (Scully et al., 2026).</li>
<li><strong>Congenital TTP (cTTP, Upshaw–Schulman syndrome):</strong> homozygous or compound heterozygous <em>ADAMTS13</em> variants, 5–10% of TTP. Peaks in the neonatal period and in pregnancy; non-overt symptoms (lethargy, headache, abdominal pain, low mood) occur even with a normal platelet count.</li>
</ul>
<h3>Why the kidney is relatively spared in TTP</h3>
<p>In TTP, kidney injury is usually modest, which is why a creatinine below 2.0 mg/dL scores a point in PLASMIC. Platelet-rich thrombi are fragile and intermittent. In complement-mediated TMA the injury begins at the glomerular endothelium itself, through uncontrolled membrane attack on endothelial cells, so the kidney dominates. Severe acute kidney injury (AKI) in a TMA should push you toward complement, malignant hypertension, drugs or Shiga toxin, though it does not exclude TTP.</p>
<p class="key-rule">TTP is a platelet–vWF disease of high-shear microvessels. Replace the enzyme, remove the antibody, block the A1–GPIb bond, and stop antibody production.</p>
"""},

 {"id": "md-diagnosis", "pill": "Diagnosis", "tag": "First Hours",
  "h2": "Triage a new TMA in the first hours",
  "html": """
<p>Delay kills in TTP, and ADAMTS13 results often take days. The British Society for Haematology (BSH) and International Society on Thrombosis and Haemostasis (ISTH) guidelines therefore ask clinicians to start treatment on clinical probability and confirm with ADAMTS13 later (Scully et al., 2023; Zheng et al., 2020).</p>
<h3>Confirm a TMA</h3>
<ul>
<li>Full blood count and <strong>blood smear reviewed by a person</strong>: schistocytes, polychromasia, no blasts.</li>
<li>Hemolysis: high LDH and reticulocytes, low or undetectable haptoglobin, raised indirect bilirubin; DAT negative.</li>
<li>Coagulation: prothrombin time (PT), activated partial thromboplastin time (aPTT) and fibrinogen. A prolonged PT with low fibrinogen suggests disseminated intravascular coagulation (DIC) instead.</li>
<li>Organ injury: creatinine and urinalysis, troponin, electrocardiogram (ECG), neurologic examination; amylase and liver enzymes as directed.</li>
<li>Before any plasma: <strong>citrated sample for ADAMTS13 activity and antibody</strong>; hepatitis B, hepatitis C and human immunodeficiency virus (HIV) serology; pregnancy test in women of childbearing age.</li>
</ul>
<h3>Score the probability</h3>
""" + PLASMIC_WIDGET + """
<p>In the derivation study the PLASMIC score separated TMA with severe ADAMTS13 deficiency well (C statistic 0.96, external validation 0.91; Bendapudi et al., 2017). It is less reliable in older adults, in whom multimorbidity blurs the components (Scully et al., 2026). The French score uses platelets of 30 × 10⁹/L or less, creatinine of 2.26 mg/dL (200 µmol/L) or less and a positive antinuclear antibody.</p>
{{fig:a1}}
<h3>Sort the cause</h3>
{{fig:m2}}
<div class="table-wrap"><table class="fp-table"><thead><tr><th>Cause</th><th>Clue</th><th>Confirm</th><th>First move</th></tr></thead><tbody>
<tr><td>TTP (immune or congenital)</td><td>Platelets often below 30 × 10⁹/L; neurologic or cardiac signs; creatinine usually below 2 mg/dL</td><td>ADAMTS13 activity below 10%; anti-ADAMTS13 IgG (iTTP) or gene testing (cTTP)</td><td>PEX and steroids now</td></tr>
<tr><td>Complement-mediated TMA (atypical hemolytic uremic syndrome, aHUS)</td><td>Kidney-dominant; family history; trigger such as infection, pregnancy or surgery</td><td>ADAMTS13 above 10%, negative Shiga toxin; complement genetics and factor H antibody (results take weeks)</td><td>Complement inhibitor; plasma therapy as a bridge if unavailable</td></tr>
<tr><td>Shiga toxin–producing <em>Escherichia coli</em> HUS (STEC-HUS)</td><td>Bloody diarrhea days before; children</td><td>Stool Shiga toxin or culture</td><td>Supportive care, dialysis if needed</td></tr>
<tr><td>Malignant (severe) hypertension</td><td>Very high blood pressure, grade 3–4 retinopathy, severe AKI</td><td>Fundoscopy; TMA settles as pressure falls</td><td>Controlled BP lowering; reassess for complement disease if TMA persists</td></tr>
<tr><td>Pregnancy-associated</td><td>Preeclampsia, HELLP (hemolysis, elevated liver enzymes, low platelets); TTP can occur in any trimester</td><td>Liver enzymes, BP, proteinuria, ADAMTS13</td><td>Obstetric plan; ADAMTS13 decides TTP</td></tr>
<tr><td>Drug, transplant, autoimmune, infection, cancer</td><td>Calcineurin inhibitors, gemcitabine, quinine; lupus, antiphospholipid syndrome, scleroderma renal crisis; HIV; disseminated cancer</td><td>Drug timing, serology, imaging</td><td>Stop the drug, treat the driver</td></tr>
</tbody></table></div>
<p>The Kidney Disease: Improving Global Outcomes (KDIGO) controversies conference recommends that ADAMTS13 activity above 10% and a negative Shiga toxin test are needed before complement-mediated TMA is labelled, and that complement inhibition should not wait for genetic results (Goodship et al., 2017). See the <a href="complement-mediated-kidney-disease.html">complement-mediated kidney disease guide</a> for the work-up.</p>
<div class="alert alert-red"><div class="alert-icon">⛔</div><div class="alert-body"><h4>Platelets are not the treatment</h4><p>In suspected TTP, avoid platelet transfusion unless bleeding is life-threatening: it can feed the microthrombi (Scully et al., 2023). A central line for plasma exchange can be placed by an experienced operator under ultrasound without a platelet transfusion.</p></div></div>
"""},

 {"id": "md-acute", "pill": "Acute iTTP", "tag": "Treatment",
  "h2": "Treat acute immune TTP: four parts at once",
  "html": """
<p>Standard care for acute iTTP has four parts that start together, not in sequence (Scully et al., 2026; Zheng et al., 2020). Each targets a different step of the physiology.</p>
{{fig:a2}}
<div class="table-wrap"><table class="fp-table"><thead><tr><th>Treatment</th><th>Target</th><th>Dose and duration</th><th>Cautions</th></tr></thead><tbody>
<tr><td><strong>Plasma exchange (PEX)</strong></td><td>Replaces ADAMTS13, removes IgG antibody</td><td>1.5 plasma volumes (about 60 mL/kg) daily for 3 days, then 1.0 plasma volume (about 40 mL/kg) daily until the platelet count normalizes</td><td>Central line complications; allergic reactions to plasma; citrate-related low calcium</td></tr>
<tr><td><strong>Glucocorticoids</strong></td><td>Suppress the autoimmune response</td><td>Methylprednisolone up to 1 g daily for up to 3 days, or prednisolone 1 mg/kg/day (maximum 60 mg); taper as platelets and ADAMTS13 recover</td><td>Hyperglycemia, infection, gastritis, mood change; higher-dose methylprednisolone achieved remission more often in a trial</td></tr>
<tr><td><strong>Rituximab</strong></td><td>Depletes CD20 B cells, the source of the antibody</td><td>375 mg/m² × 4 infusions, started within 3 days; give right after PEX with at least 4 h before the next exchange; during daily PEX, dose every 3–4 days</td><td>Infusion reactions, serum sickness, hepatitis B reactivation, hypogammaglobulinemia</td></tr>
<tr><td><strong>Caplacizumab</strong></td><td>Nanobody to the vWF A1 domain; blocks platelet binding</td><td>10 mg IV before the first PEX, then 10 mg SC daily after each PEX; continue until ADAMTS13 activity is above 20%</td><td>Mucocutaneous bleeding; avoid aspirin and clopidogrel alongside; limited access locally</td></tr>
</tbody></table></div>
<p>Plasma exchange became standard after the Canadian Apheresis Study Group trial: response at 6 months was 78% with exchange versus 49% with plasma infusion, and deaths were 11 versus 19 of 51 patients each (Rock et al., 1991). In HERCULES (145 patients), caplacizumab shortened time to platelet normalization, lowered the composite of TTP-related death, recurrence or a thromboembolic event from 49% to 12%, and lowered recurrence from 38% to 12%; mucocutaneous bleeding occurred in 65% versus 48% (Scully et al., 2019). In the CAPLA 1000+ cohort (1,015 treated patients, 510 historical controls), 3-month survival was 98.5% versus 94%, with major bleeding in 2.4% (Coppo et al., 2025).</p>
<h3>Supportive care</h3>
<ul>
<li>Folic acid 5 mg daily; gastroprotection with high-dose steroids.</li>
<li>Hepatitis B core antibody positive: antiviral prophylaxis (for example entecavir) for 6 months after anti-CD20 therapy.</li>
<li>Thromboprophylaxis once platelets are above 50 × 10⁹/L.</li>
<li>Red cell transfusion as needed; psychological support during and after admission.</li>
</ul>
<h3>When it does not go to plan</h3>
<p>Exacerbations occurred in nearly 40% of patients without caplacizumab in HERCULES and are more likely with neurologic involvement and a raised troponin (Scully et al., 2026). If ADAMTS13 stays severely low despite rituximab, options include mycophenolate or azathioprine, obinutuzumab (also used after rituximab reactions), bortezomib, daratumumab, cyclophosphamide and, rarely, splenectomy. These decisions belong to a hematologist with TTP experience.</p>
<h3>A plasma-exchange-free path</h3>
<p>In experienced centers, selected non-severe iTTP has been treated with caplacizumab and immunosuppression alone: in 42 cases from Austria and Germany, time to platelet normalization was similar to a PEX-treated control group (3 vs 4 days), and 4 patients needed PEX added (Kühne et al., 2024). This depends on caplacizumab, so it is not an option where the drug is unavailable.</p>
<p class="key-rule">Caplacizumab is stopped by the enzyme, not by the platelet count: continue until ADAMTS13 activity is above 20%, or expect relapse.</p>
"""},

 {"id": "md-ph", "pill": "In the Philippines", "tag": "Local Practice",
  "h2": "Treating TTP when the newer tools are out of reach",
  "html": """
<p>Most of the trial evidence above comes from settings with same-week ADAMTS13 results, caplacizumab on the ward and recombinant ADAMTS13 for congenital disease. In the Philippines, access to caplacizumab and recombinant ADAMTS13 is limited: neither can be assumed to be on hand at a tertiary hospital, and obtaining them, if possible at all, is slow and very costly. ADAMTS13 testing is also not available in most local laboratories, so results may come back too late to guide the first days. The physiology does not change, so the plan has to rely more heavily on plasma, steroids and rituximab, and on careful follow-up.</p>
<ul>
<li><strong>Draw and store first.</strong> Take the citrated ADAMTS13 sample before the first plasma, separate and freeze it, and send it out even if the result will be late. It still confirms the diagnosis and guides long-term follow-up.</li>
<li><strong>Treat on PLASMIC.</strong> A score of 6–7 with a fitting picture justifies PEX and steroids tonight. Do not wait for transfer paperwork to give the first steroid dose.</li>
<li><strong>Plan the plasma early.</strong> For a 60 kg adult, 1.5 plasma volumes at about 60 mL/kg is roughly 3.6 L, or about 15 units of fresh frozen plasma at 240 mL per unit, every day for 3 days (arithmetic). Alert the blood bank and the family at once; ask about cryo-poor plasma where available.</li>
<li><strong>Who runs the exchange.</strong> Where centrifugal apheresis is not available, nephrology teams can run membrane plasma separation on a dialysis machine with a plasma filter. If exchange is delayed, start plasma infusion as a bridge while volume status allows, and arrange transfer.</li>
<li><strong>Rituximab early.</strong> Without caplacizumab, rituximab within 3 days is the main tool to shorten the antibody phase. Screen for hepatitis B first; biosimilars may lower cost.</li>
<li><strong>Taper PEX carefully.</strong> Without caplacizumab, exacerbations after stopping exchange are common. Watch the platelet count and LDH daily for several days after the last exchange.</li>
<li><strong>Follow-up without frequent ADAMTS13.</strong> If ADAMTS13 cannot be checked every 3–6 months, review the blood count and LDH at each visit, teach the warning signs, and consider a send-out ADAMTS13 at key times (before pregnancy, after a falling platelet count).</li>
</ul>
<p class="key-rule">Name the gap plainly with families: the newest drugs may not be available, but plasma exchange, steroids and rituximab save most lives when they start early.</p>
"""},

 {"id": "md-followup", "pill": "After Remission", "tag": "Long Term",
  "h2": "Prevent relapse and plan for special situations",
  "html": """
{{fig:a3}}
<h3>Immune TTP: follow the enzyme</h3>
<p>Relapse can be clinical (a new TMA) or ADAMTS13-only, when activity falls while the platelet count is still normal (Cuker et al., 2021). Monitor ADAMTS13 every 3–6 months. When activity falls from normal to 15–20%, elective rituximab restores it and prevents a clinical relapse (Scully et al., 2026). In a French cohort, pre-emptive rituximab lowered long-term relapse (Jestin et al., 2018). Repeated dosing secures remission in most patients; obinutuzumab is an option after rituximab reactions or if retreatment is needed within 12 months.</p>
<h3>Congenital TTP: replace the enzyme</h3>
<p>Every patient with cTTP should receive prophylactic ADAMTS13 replacement, weekly or every 2 weeks (Scully et al., 2026). Plasma infusion raises activity to only about 30%. In a phase 3 trial, recombinant ADAMTS13 40 IU/kg reached a mean peak of 101% versus 19% with plasma-based therapy, with fewer TTP events and fewer drug-related adverse events (9% vs 48%; Scully et al., 2024). Where it is unavailable, as in most of the Philippines, regular plasma infusion remains the standard. Untreated, adults over 40 face a 50% risk of cardiovascular events, and 25% of registry patients already had kidney insufficiency at enrollment.</p>
<h3>Pregnancy</h3>
<p>Pregnancy triggers both forms, and cTTP accounts for 30–50% of pregnancy-associated TTP (Scully et al., 2014). TTP can present in any trimester, most often the third trimester or postpartum, and can be confused with preeclampsia or HELLP. Fetal loss follows placental ischemia. Treatment is ADAMTS13 replacement by PEX; steroids and rituximab have been used safely; caplacizumab is used with caution because it may cross the placenta. Women with past TTP need ADAMTS13 checked before conception and close joint hematology–obstetric follow-up. See <a href="ckd-and-pregnancy.html">kidney disease and pregnancy</a>.</p>
<h3>Older adults</h3>
<p>Above 60 years, diagnosis is often delayed by multimorbidity and polypharmacy, scores are less reliable, and thrombosis, bleeding, kidney injury and death are more common (Scully et al., 2026).</p>
<h3>Long-term organ health</h3>
<p>Survivors remain at risk of long-term organ damage, with neurologic injury, especially stroke, carrying the highest burden, and many need psychological support (Scully et al., 2026). Offer yearly blood pressure, urine albumin and creatinine checks, cardiovascular risk management and access to psychological support.</p>
"""},

 {"id": "md-kidney", "pill": "Nephrology Lens", "tag": "Kidney",
  "h2": "The TMAs a nephrologist meets",
  "html": """
<p>Nephrologists see TMA most often not as TTP but as kidney-dominant disease. The physiology differs: complement attack on the glomerular endothelium, endothelial injury from extreme shear in malignant hypertension, or direct drug toxicity.</p>
<ul>
<li><strong>Complement-mediated TMA (aHUS):</strong> uncontrolled alternative pathway activation from variants in complement regulators or anti–factor H antibodies. Complement inhibitors changed its outcome but are very costly and hard to access locally; plasma therapy is the bridge where they are unavailable (Goodship et al., 2017). See <a href="complement-targeted-therapy-kidney-disease.html">complement inhibitors in kidney disease</a>.</li>
<li><strong>Malignant hypertension:</strong> a common TMA in nephrology practice, often in young adults with untreated hypertension. Lower pressure in a controlled way; most TMAs settle. If hemolysis and thrombocytopenia persist despite blood pressure control, look for complement disease.</li>
<li><strong>Transplant:</strong> TMA after transplant can be recurrent aHUS, calcineurin inhibitor toxicity or antibody-mediated rejection. Complement genetics before transplant matter for anyone whose kidney failure came from a TMA. See <a href="kidney-transplant.html">kidney transplant</a>.</li>
<li><strong>Autoimmune:</strong> lupus and antiphospholipid syndrome can cause TMA in the kidney with or without systemic signs; scleroderma renal crisis presents with abrupt hypertension and AKI. See <a href="lupus-nephritis.html">lupus nephritis</a>.</li>
<li><strong>Dialysis and plasma exchange together:</strong> in TMA with dialysis-requiring AKI, hemodialysis and PEX can run in sequence on the same day; give rituximab after both.</li>
</ul>
<p class="key-rule">Kidney biopsy shows TMA, not its cause: the cause is found in the blood, the history and the response to treatment.</p>
"""},

 {"id": "md-evidence", "pill": "Evidence", "tag": "Evidence",
  "h2": "The evidence at a glance",
  "html": """
<div class="table-wrap"><table class="fp-table"><thead><tr><th>Study</th><th>Design</th><th>Finding</th></tr></thead><tbody>
<tr><td>Rock et al., 1991</td><td>Randomized, 102 patients</td><td>Plasma exchange beat plasma infusion: 6-month response 78% vs 49%</td></tr>
<tr><td>Bendapudi et al., 2017 (PLASMIC)</td><td>Cohort derivation and validation</td><td>C statistic 0.96 for severe ADAMTS13 deficiency; 0.91 on external validation</td></tr>
<tr><td>Scully et al., 2019 (HERCULES)</td><td>Phase 3 randomized, 145 patients</td><td>Caplacizumab: faster platelet recovery; recurrence 12% vs 38%; more mucocutaneous bleeding</td></tr>
<tr><td>Jestin et al., 2018</td><td>Cohort</td><td>Pre-emptive rituximab reduced long-term relapse in iTTP</td></tr>
<tr><td>Kühne et al., 2024</td><td>Retrospective, 42 vs 59</td><td>Caplacizumab plus immunosuppression without PEX: similar platelet recovery in selected patients</td></tr>
<tr><td>Scully et al., 2024</td><td>Phase 3, congenital TTP</td><td>Recombinant ADAMTS13: peak activity 101% vs 19%; fewer events and side effects</td></tr>
<tr><td>Coppo et al., 2025 (CAPLA 1000+)</td><td>Retrospective, 1,015 vs 510 historical</td><td>3-month survival 98.5% vs 94%; major bleeding 2.4%</td></tr>
</tbody></table></div>
<p>Limits: the newer agents were tested in high-income health systems with rapid ADAMTS13 testing; there are no Philippine outcome data. Rituximab is not licensed for TTP in most countries, although guidelines endorse it. The CAPLA 1000+ comparison used historical controls.</p>
"""},
]

FIG_TEXT = {
 "o2": {"alt": "Clinician poster: thrombotic microangiopathy, think TTP first. Blocks on TMA definition, TTP, complement-mediated TMA, secondary TMA, PLASMIC 6 to 7, acute iTTP treatment, avoid platelet transfusion, and follow-up of ADAMTS13 every 3 to 6 months.",
        "desc": "The guide on one page for clinicians: define the TMA, think TTP first, sort the cause, treat in four parts and follow the enzyme.",
        "abbr": [("TMA", "Thrombotic microangiopathy"), ("TTP", "Thrombotic thrombocytopenic purpura"), ("iTTP", "Immune TTP")]},
 "m1": {"alt": "Infographic of the arteriole: ultra-large von Willebrand factor unfolds under shear, ADAMTS13 cleaves it at the A2 domain, deficiency lets platelets bind through GPIb, microthrombi lodge in brain, heart, kidney and gut, and caplacizumab blocks the A1–GPIb bond.",
        "desc": "Five steps from shear to microthrombus, and where caplacizumab and plasma exchange act.",
        "abbr": [("vWF", "Von Willebrand factor"), ("GPIb", "Platelet glycoprotein Ib")]},
 "m2": {"alt": "Infographic table sorting thrombotic microangiopathy: TTP, complement-mediated, STEC-HUS, malignant hypertension, pregnancy, and drug or transplant causes, each with key test and clue; prolonged PT and low fibrinogen suggest DIC instead.",
        "desc": "Six causes to sort once a TMA is confirmed.",
        "abbr": [("STEC-HUS", "Shiga toxin–producing E. coli hemolytic uremic syndrome"), ("PT", "Prothrombin time"), ("DIC", "Disseminated intravascular coagulation")]},
 "a1": {"alt": "Flowchart for suspected thrombotic microangiopathy: confirm hemolysis with schistocytes and low platelets, exclude DIC, draw ADAMTS13 and serology before plasma, score PLASMIC; high score starts plasma exchange and steroids; low score looks for other causes; ADAMTS13 below 10 percent means TTP, 10 percent or more means complement-mediated or secondary TMA.",
        "desc": "The first hours: confirm, draw, score, treat on probability, then let ADAMTS13 decide the path.",
        "abbr": [("MAHA", "Microangiopathic hemolytic anemia"), ("DAT", "Direct antiglobulin test"), ("PEX", "Plasma exchange")]},
 "a2": {"alt": "Flowchart of acute immune TTP treatment: plasma exchange, steroids, rituximab and caplacizumab started together, daily monitoring, clinical response, caplacizumab continued until ADAMTS13 above 20 percent, and escalation if refractory.",
        "desc": "Four treatments at once, daily monitoring, and the enzyme-based stop rule.",
        "abbr": [("PEX", "Plasma exchange"), ("PV", "Plasma volume"), ("LDH", "Lactate dehydrogenase"), ("SC", "Subcutaneous")]},
 "a3": {"alt": "Flowchart after remission: immune TTP has ADAMTS13 checked every 3 to 6 months with elective rituximab below 20 percent; congenital TTP gets ADAMTS13 replacement every 1 to 2 weeks; plus pregnancy planning and organ follow-up.",
        "desc": "Follow-up for life: the enzyme level, not the platelet count, predicts relapse.",
        "abbr": [("iTTP", "Immune TTP"), ("cTTP", "Congenital TTP")]},
}

GLOSSARY_ABBR = [
 ("ADAMTS13", "A disintegrin and metalloproteinase with a thrombospondin type 1 motif, member 13"), ("aHUS", "Atypical hemolytic uremic syndrome"),
 ("AKI", "Acute kidney injury"), ("cTTP", "Congenital TTP"), ("DAT", "Direct antiglobulin test"), ("DIC", "Disseminated intravascular coagulation"),
 ("GPIb", "Platelet glycoprotein Ib"), ("HELLP", "Hemolysis, elevated liver enzymes, low platelets"), ("IgG", "Immunoglobulin G"),
 ("iTTP", "Immune-mediated TTP"), ("LDH", "Lactate dehydrogenase"), ("MAHA", "Microangiopathic hemolytic anemia"),
 ("PEX", "Plasma exchange"), ("PT", "Prothrombin time"), ("STEC-HUS", "Shiga toxin–producing E. coli hemolytic uremic syndrome"),
 ("TMA", "Thrombotic microangiopathy"), ("TTP", "Thrombotic thrombocytopenic purpura"), ("vWF", "Von Willebrand factor"),
]
GLOSSARY_TERMS = [
 ("Schistocytes", "Fragments of red cells torn while passing through partly blocked small vessels, seen on a blood smear."),
 ("Plasma exchange", "Removing the patient's plasma through a machine and replacing it with donor plasma."),
 ("Caplacizumab", "A small antibody fragment (nanobody) that stops platelets from sticking to von Willebrand factor."),
 ("Rituximab", "An antibody that removes the B cells that make the harmful antibody against ADAMTS13."),
 ("ADAMTS13 relapse", "A fall in ADAMTS13 activity while the platelet count is still normal; a warning before clinical relapse."),
 ("Exacerbation", "A return of TTP after a response but before remission, within 30 days of stopping plasma exchange or caplacizumab."),
 ("PLASMIC score", "A seven-item bedside score that estimates the chance that a TMA is TTP."),
 ("Complement", "Part of the immune system that, when unchecked, attacks the lining of blood vessels in the kidney."),
]
GLOSS_HEAD = ("Glossary &amp; abbreviations", "Glosaryo at mga daglat", "Glosaryo ug mga minubo", "Glosaryo at deng daglat")

RELATED = [
 ("complement-mediated-kidney-disease.html", "Glomerular", "Complement-Mediated Kidney Disease", "C3G, aHUS and MPGN explained."),
 ("complement-targeted-therapy-kidney-disease.html", "Glomerular", "Complement Inhibitors in Kidney Disease", "Who needs them and what they cost."),
 ("hypertensive-kidney-disease.html", "Hypertension", "Hypertensive Kidney Disease", "Kidney damage from high blood pressure."),
 ("lupus-nephritis.html", "Glomerular", "Lupus Nephritis", "When lupus attacks the kidneys."),
 ("ckd-and-pregnancy.html", "Women's Health", "CKD and Pregnancy", "Planning and safety in pregnancy."),
 ("kidney-transplant.html", "Transplant", "Kidney Transplant", "What to expect before and after."),
]

CALCS_END = [
 ("calc-plasma-volume.html", "Plasma Volume", "Estimate the volume for plasma exchange."),
 ("calc-bsa.html", "Body Surface Area", "For rituximab dosing in mg/m²."),
 ("calc-reticulocyte-rpi.html", "Reticulocyte Production Index", "Is the marrow responding to hemolysis?"),
 ("calc-bp-map.html", "Blood Pressure and MAP", "Mean arterial pressure from a reading."),
]
