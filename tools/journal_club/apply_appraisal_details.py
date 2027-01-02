#!/usr/bin/env python3
"""Journal Club: "Appraisal details" box and certainty note on each appraisal (Nov 30 2026).

    python3 tools/journal_club/apply_appraisal_details.py

From a methods review of the section (Codex, Nov 30 2026, applied by Dr. Rivero's request): say which structured lens
fits each study design, what the main bias concerns are and what the study cannot establish, in a small folded box at the
end of "How far to trust it", and say plainly that certainty ratings are an editorial judgment informed by the GRADE
domains, not a formal GRADE profile. Content restates each page's own limitations; no new clinical claims. Idempotent
(ADT-START/END markers). Run apply_study_tools.py afterward so the search index follows.
"""
import html
import re
from pathlib import Path

JC = Path(__file__).resolve().parents[2] / "journal-club"

CAP = ("<p class=\"cap\">Certainty ratings are this appraisal's editorial judgment for each outcome, informed by the GRADE "
       "domains (risk of bias, imprecision, inconsistency, indirectness and publication bias). They are not a formal GRADE "
       "evidence profile.</p>")

D = {
    'sglt2-inhibitors-hyperkalemia-raas': {'design': 'Population-based retrospective cohort of new SGLT2 inhibitor users versus noninitiators, with eGFR-stratified propensity-score weighting; not a target-trial emulation or active-comparator randomized trial.', 'lens': 'Risk Of Bias In Non-randomized Studies of Interventions (ROBINS-I) domains: confounding, participant selection, intervention classification, deviations, missing data, outcome measurement and selective reporting. Used as a structured lens, not a completed formal ROBINS-I judgment.', 'concerns': 'Nonuser comparator and healthy-user selection; unmeasured frailty/adherence/diet; usual-care potassium testing and no-test assumption; residual baseline testing imbalance; informative censoring at RAASi discontinuation. Assigned nonuser index dates align time distributions but do not establish exchangeability or eliminate all immortal-time/index-date assumptions. Multiple testing without adjustment.', 'cannot': 'A causal potassium benefit; prevention of severe hyperkalemia, arrhythmia or death; potassium-mediated persistence of RAAS blockade; finerenone safety; generalization to dialysis, younger or Filipino patients. Editorial verdict and certainty ratings approved by Dr. Rivero on December 5, 2026.'},
    'cefazolin-mssa-bacteremia-snap': {'design': 'Pragmatic, open-label randomized noninferiority comparison within a Bayesian adaptive platform; maintenance dialysis excluded.', 'lens': 'Cochrane Risk of Bias 2 (RoB 2), considered by outcome: randomization, deviations from assigned treatment, missing data, outcome measurement and selective reporting. This is a structured lens, not a completed formal tool assessment.', 'concerns': 'Interim closure; complete-case primary analysis; open-label treatment and unrecorded postrandomization source-control/testing decisions; protocol-adherent analysis below the prespecified noninferiority threshold; limited subgroup precision.', 'cannot': 'Superiority for survival, prevention of biopsy-proven interstitial nephritis, effectiveness in maintenance dialysis or of post-HD dosing, or comparisons with vancomycin, oxacillin or nafcillin. The verdict and editorial certainty ratings were approved by Dr. Rivero on December 5, 2026.'},
    "icraki-intermittent-vs-continuous-rrt": dict(
        design="Investigator-initiated, open-label, multicenter randomized noninferiority trial; 535 critically ill adults analyzed; stopped early at 554 of a planned 1,000 after interim mortality analyses.",
        lens="RoB 2 for parallel-group trials, with attention to early stopping for benefit (interim looks without prespecified stopping rules), deviations from the intended intervention (switching allowed from day 4), the modified intention-to-treat population and selective emphasis on a secondary outcome.",
        concerns="Early stop likely overestimates the mortality effect; mortality was a secondary outcome without multiplicity adjustment; open label; delivered IHD dose slightly below target, with a published critique that it was about half the CRRT dose after day 3; some baseline imbalances; French ICUs only.",
        cannot="The true size of any mortality difference, the mechanism, how SLED or prolonged intermittent therapy compares, or which method is better after the first 3 days."),
    "find-ckd-finerenone-without-diabetes": dict(
        design="Phase 3, international, double-blind, placebo-controlled randomized trial; 1,584 adults with albuminuric CKD without diabetes; median treatment 36.6 months.",
        lens="RoB 2 for parallel-group trials, with attention to surrogate end points (eGFR slope), the fixed testing hierarchy, sponsor involvement and applicability to patients already on an SGLT2 inhibitor.",
        concerns="Surrogate primary outcome; the kidney-only composite was not significant; sponsor-designed and sponsor-analyzed (independently confirmed); only 17% on an SGLT2 inhibitor; patients with potassium above 4.8 mmol/L excluded.",
        cannot="Whether finerenone reduces kidney failure or cardiovascular events in CKD without diabetes, its added effect on top of an SGLT2 inhibitor, or its safety in patients with higher potassium."),
    "majesty-obinutuzumab-membranous": dict(
        design="Phase 3, open-label, active-comparator randomized trial; 142 adults with primary membranous nephropathy; 104 weeks.",
        lens="RoB 2 for parallel-group trials, with attention to comparator choice (a time-limited calcineurin inhibitor), outcome assessment (laboratory values read blind), the fixed testing hierarchy and sponsor involvement.",
        concerns="Comparator stopped at about week 60, favoring a durable agent at week 104; small and short; surrogate end point; sponsor-designed and sponsor-analyzed; open label.",
        cannot="Whether obinutuzumab is better than rituximab or cyclophosphamide-based therapy, whether it changes kidney survival, or the safety of repeated courses."),
    "bicaricu-2-bicarbonate-severe-acidemia": dict(
        design="Investigator-initiated, open-label, multicenter randomized trial (no placebo), 627 adults analyzed, 90-day follow-up; read with the open-label BICAR-ICU and the double-blind SODa-BIC trials.",
        lens="RoB 2 for parallel-group trials: randomization, deviations from the intended intervention (15% of controls received bicarbonate), missing outcome data, measurement of outcomes and selective reporting.",
        concerns="Open label with a KRT protocol that used the pH bicarbonate corrects; bicarbonate given to 15% of controls; sample size based on 80% mortality when 62% was observed; many secondary outcomes without multiplicity correction; French ICUs only.",
        cannot="Whether bicarbonate truly spares kidneys rather than replacing one job of dialysis, whether deficit-based or bolus dosing behaves the same way, or how the results apply where KRT is scarce."),
    "lorundrostat-explore-ckd": dict(
        design="Randomized, double-blind, placebo-controlled two-period crossover trial (phase 2).",
        lens="RoB 2 for crossover trials: randomization, period and carryover effects, deviations from the intended treatment, missing data, outcome measurement and selective reporting.",
        concerns="Small and short; surrogate outcomes; patients with higher potassium excluded, so hyperkalemia is probably underestimated; sponsor-funded with company authors.",
        cannot="Whether lorundrostat protects the kidneys or heart, how it performs over months to years, or how often hyperkalemia occurs in unselected patients."),
    "pre-vs-post-filter-hdf-children": dict(
        design="Randomized crossover trial, 4 weeks per modality, in 24 children (21 completed).",
        lens="RoB 2 for crossover trials: randomization of sequence, transition between periods, carryover, missing paired data and outcome measurement.",
        concerns="Not blinded; small and short; residual kidney function not measured; blood pressure was a secondary finding; one machine and dialyzer platform.",
        cannot="Effects on growth, the heart, quality of life or survival, or whether lower middle-molecule levels translate into benefit children feel."),
    "dipstick-hemoglobinuria-iga-nephropathy": dict(
        design="Retrospective multicenter cohort: one urinalysis within 2 weeks before one biopsy, with unadjusted associations.",
        lens="An association question, not a diagnostic accuracy study, so QUADAS does not apply directly; appraised for selection, confounding and measurement (ROBINS-E domains as a guide).",
        concerns="Unadjusted models; retrospective selection of biopsied patients; microscopy methods differed between centers; no Asian cohorts.",
        cannot="Which test discriminates active disease best, whether repeated dipsticks track activity over time, or whether dipstick-guided care changes outcomes."),
    "testosterone-measured-gfr-men": dict(
        design="Prospective population cohort with GFR measured by iohexol clearance up to three times over about 11 years.",
        lens="ROBINS-E for an exposure in an observational cohort: confounding, exposure measurement, selection, missing data (losses to follow-up) and outcome measurement.",
        concerns="Hormones measured once; attrition between visits; residual confounding possible; healthy Northern European men only.",
        cannot="The effect of testosterone therapy or anabolic steroids, effects in women or in people with CKD, or proof that there is no effect at all."),
    "cakut-whole-genome-sequencing": dict(
        design="Genomic cohort (UK 100,000 Genomes Project) reporting diagnostic yield, predictors of a diagnosis, new loci and heritability.",
        lens="Yield: selection and phenotyping of the cohort. Predictors: prognostic-factor questions (QUIPS domains as a guide). Mechanistic plausibility is not counted as evidence for a predictor.",
        concerns="Known genetic causes excluded and some patients pre-screened, so the yield is lower than in unselected patients; phenotyping depended on recruiting clinicians; mostly European ancestry.",
        cannot="The yield in unselected or Filipino patients, the cost-effectiveness of testing, or the best order of tests."),
    "trident-diabetic-nephropathy-classification": dict(
        design="Prospective multicenter biopsy cohort that derives an updated classification, with a smaller external validation cohort.",
        lens="PROBAST+AI for prediction model development and evaluation: participants, predictors (reproducibility of pathology scoring), outcome and analysis (overfitting, calibration, validation).",
        concerns="Small class 5 subgroup with few events; one pathologist scored the derivation cohort; biopsied patients are selected; modest gain in discrimination; calibration not shown on this page.",
        cannot="Whether class 5 should change treatment or the timing of kidney replacement planning, or how reproducible the scoring is between pathologists."),
    "fluconazole-nephrogenic-diabetes-insipidus": dict(
        design="Open-label, uncontrolled intervention study in five men with AVPR2-related nephrogenic diabetes insipidus.",
        lens="Before-and-after study with no comparator (ROBINS-I domains as a guide): confounding by time and day-to-day variation, outcome measurement and selective reporting.",
        concerns="Only five patients; no placebo or blinding; short exposure; drug levels show exposure, not target engagement in the kidney.",
        cannot="That fluconazole has no effect at all, effects in women or children, or effects of other doses or longer treatment."),
    "lupus-nephritis-triple-therapy-debate": dict(
        design="Point–Counterpoint pair with an editorial: expert argument over existing randomized trials, not a new study.",
        lens="Appraised as a narrative argument. We weigh each claim by the design of the trial it rests on (phase 3 primary endpoint, secondary endpoint, post hoc analysis, single-center subgroup or conference abstract) and separate what the trials measured from what each side infers.",
        concerns="Selective citation is intrinsic to the format; histologic, eGFR-slope and serologic claims come from post hoc analyses; the proposed risk-stratification table has not been tested prospectively; all three author groups declare pharmaceutical payments.",
        cannot="Whether triple therapy reduces kidney failure or death, which patients can safely start on two drugs, or whether triple therapy is cost-effective."),
    "genetic-bias-creatinine-cystatin-egfr": dict(
        design="Genome-wide association analysis of existing cohort data with polygenic scoring, pathway mapping and external validation against measured GFR in two cohorts.",
        lens="A prediction and measurement question, so we look at how loci were classified, whether the classification could be confounded by a true GFR effect, how much variance the score explains, and how it performed outside the discovery cohort.",
        concerns="No measured GFR in the discovery cohort, so “non-GFR” is inferred from asymmetric association; validation correlations are very weak; almost entirely European ancestry; candidate genes from expression data are not proven causal; the race-stratified estimate rests on a small subgroup of self-reported race.",
        cannot="That a polygenic score improves GFR estimation in practice, how large the bias is in Asian or Filipino populations, or that any named drug biases eGFR."),
    "pegcetacoplan-podocyte-vacuolization": dict(
        design="Clinical-journey research letter: one indexed case with light and electron microscopy, plus three further patients with the same finding.",
        lens="A case series, so we ask what the finding is, how consistently it appears, what else could explain it, and what it changes. There is no denominator, so frequency and risk cannot be estimated.",
        concerns="Four patients and no comparison group; PEG was inferred from the drug class rather than identified in the tissue; transplant recipients on several drugs; no functional correlate; one author declares industry honoraria.",
        cannot="How often this occurs, whether the vacuoles affect kidney function or graft survival, or whether the dose or duration of treatment should change."),
    "gut-nitrate-indole-ckd-progression": dict(
        design="Mechanistic animal and laboratory study: two mouse CKD models with gnotobiotic and gene-deleted strains, bacterial mutants, a pharmacologic inhibitor, cell culture, and human fecal cultures.",
        lens="Appraised as preclinical mechanism. The strength is that each step was tested by removing it (bacterial gene deletion, host gene deletion, enzyme inhibition); the limit is species and model, so we rate human relevance separately from the mechanism.",
        concerns="Mouse models of adenine and folic-acid injury may not represent human CKD; the human component is a small ex vivo culture at a fixed nitrate concentration; only Enterobacteriaceae were studied; diet, which supplies the tryptophan, was not varied; Enterobacteriaceae enrichment is inconsistent across human CKD cohorts.",
        cannot="That the loop drives progression in people, that inhibiting iNOS or modulating PPAR-γ helps patients, or anything about nitrate in food."),
    "ckm-guideline-2026-kidney": dict(
        design="Guideline watch: a new multisociety clinical practice guideline (AHA/ACC/ADA/ASN, June 2026), read for its kidney recommendations; not an appraisal of one study.",
        lens="AGREE II domains (scope, stakeholders, rigor of development, clarity, applicability, editorial independence) used as a reading lens, not scored. Each class of recommendation (COR) and level of evidence (LOE) is printed as the guideline gives it and never converted to KDIGO or GRADE terms; KDIGO grades are shown in KDIGO's own vocabulary.",
        concerns="A U.S. panel and U.S.-approved drugs; economic value statements use 2025 U.S. prices; the search ended in April 2025 (selected studies to November 2025); the writing committee's relationships with industry are managed by recusal and listed in Appendix 1, which we did not tally; Calibration of PREVENT in adults living in the Philippines was not established; several recommendations rest on a single trial.",
        cannot="That any recommendation applies unchanged in the Philippines, what the add-on drugs cost or achieve here, or how the guideline's drug sequence performs in practice; the guideline does not claim to settle those."),
    "esc-era-2026-cvd-ckd-guideline": dict(
        design="Guideline watch: the 2026 ESC clinical practice guideline on cardiovascular disease and CKD, developed with the ERA, read with its open-access nephrology synopsis and compared with KDIGO 2024; not an appraisal of one study.",
        lens="AGREE II domains (scope, stakeholders, rigor of development, clarity, applicability, editorial independence) used as a reading lens, not scored. ESC classes and levels are printed as the synopsis gives them and never converted to KDIGO or GRADE terms; KDIGO grades are shown in KDIGO's own vocabulary.",
        concerns="Written for cardiologists from largely European evidence; named risk scores calibrated in European populations; evidence ends October 24, 2025, so FIND-CKD is not weighed; level C mixes consensus with evidence extrapolated from non-CKD populations; dialysis and transplant advice rests mostly on level C; we did not tally the task force's declared interests, and the synopsis authors report industry funding.",
        cannot="That any recommendation applies unchanged in the Philippines, that SCORE2 or SMART2 estimates are calibrated for Filipino patients, or which add-on drug gives the most value here; the guideline does not claim to settle those."),
    "avacopan-advocate-retraction": dict(
        design="Evidence watch: a change in the evidence (a retraction and regulatory actions), not an appraisal of one study.",
        lens="We report the formal notices (journal, regulators, KDIGO) separately from our own interpretation, and date the status.",
        concerns="Regulatory decisions were still pending when this was written; status can change after the date shown.",
        cannot="Whether avacopan is effective; that question now rests on evidence other than ADVOCATE."),
    "appear-c3g-iptacopan-c3-glomerulopathy": dict(
        design='Phase 3, multicenter, double-blind, placebo-controlled randomized trial; 74 adults aged 18 to 60 with biopsy-confirmed C3 glomerulopathy and low serum C3 at 35 centers in 18 countries; 6 months randomized, then 6 months open-label iptacopan for all.',
        lens='RoB 2 for the 6-month parallel-group comparison, with attention to the surrogate primary end point (24-hour UPCR), chance baseline imbalance in a small trial, the fixed testing hierarchy, and sponsor design and analysis. The open-label months 6 to 12 have no comparator, and the eGFR-slope analysis compares on-treatment values with historical pre-enrollment creatinine (a before-and-after design open to regression to the mean and trial effects).',
        concerns='Surrogate end point over 6 months; small sample with a sicker iptacopan group at baseline; eGFR and biopsy activity not significantly different; composite end point driven by proteinuria with denominators below those randomized; uncontrolled open-label phase; historical-control slope analysis; funder designed the trial and analyzed the data; appendix not read.',
        cannot='Whether iptacopan delays kidney failure or dialysis, how it performs in children, in eGFR below 30, in crescentic disease, with normal serum C3 or after transplantation, whether it can be stopped, or the true rate of rare serious infections such as meningococcal disease.'),
    "pisces-fish-oil-hemodialysis": dict(
        design='Pragmatic, multicenter, double-blind, placebo-controlled randomized trial; 1,228 adults on maintenance hemodialysis at 26 sites in Canada and Australia; 3.5 years of follow-up; primary analysis of recurrent events.',
        lens='RoB 2 for parallel-group trials, with attention to the estimand (all events versus first event), the choice of an active-looking placebo (corn oil), prespecification of the analysis (protocol published after follow-up), and the size of the effect against the design assumption. For indirectness and applicability, about 30% were Asian or Southeast Asian, supporting relevance to Philippine patients; all sites were in Canada and Australia, with none in the Philippines, so local diet, products, and care remain considerations.',
        concerns='Single unreplicated trial; observed effect far larger than planned; recurrent-event weighting; all-cause death not significantly lower; bleeding not adjudicated; AF not reported separately; exclusion of patients on heavy antithrombotic therapy.',
        cannot='Whether other fish-oil products or lower doses work, how fish oil prevents events, its safety with dual antiplatelet therapy or anticoagulation, or whether the benefit holds in populations with higher baseline omega-3 intake.'),
    "achieve-alchemist-spironolactone-dialysis": dict(
        design='Two double-blind, placebo-controlled randomized trials with open-label run-in periods (ACHIEVE: 2,538 patients on maintenance dialysis in 12 countries, median 1.8 years; ALCHEMIST: 644 patients on hemodialysis in France, Belgium and Monaco, median 32.6 months), plus an updated meta-analysis of double-blind MRA trials in hemodialysis.',
        lens='RoB 2 for parallel-group trials, with attention to early termination (futility versus funding), run-in enrichment, the precision of a neutral result, end-point validity on dialysis (heart-failure hospitalization), and, for the meta-analysis, the restriction to double-blind trials.',
        concerns='Both trials ended early; ALCHEMIST is imprecise; the run-in selected patients who tolerated and adhered to spironolactone, so safety may be less favorable when starting it in unselected patients; short follow-up in ACHIEVE; increased severe hyperkalemia in ACHIEVE despite a run-in.',
        cannot='Whether patients on dialysis with heart failure with reduced ejection fraction, residual urine output or primary aldosteronism benefit; whether finerenone or aldosterone synthase inhibitors would behave differently; or the safety of starting spironolactone in unselected patients.'),
    "align-applause-origin-visionary-igan": dict(
        design='Four international, double-blind, placebo-controlled phase 3 randomized trials, each with an interim proteinuria analysis and a final eGFR analysis (ALIGN final appraised from the abstract only), read against the KDIGO 2025 guideline and a 2026 KDIGO commentary.',
        lens='RoB 2 for parallel-group trials, with attention to estimands and intercurrent events (rescue therapy, discontinuation), differential dropout, changes to analysis timing, and the validity of proteinuria and eGFR slope as surrogates; for the guideline and commentary, grading, scope and conflicts of interest.',
        concerns='Surrogate end points with few hard events; sponsor-run trials; more placebo discontinuation; ORIGIN 3 analysis brought forward with few patients at week 104; ALIGN final not read in full; different slope and composite definitions make cross-trial comparison invalid.',
        cannot='Which drug is best, whether combinations add benefit, the right sequence or duration of therapy, long-term safety of complement or B-cell suppression, or effects on kidney failure and death.'),
    "hyponatremia-correction-rate-debate": dict(
        design='Systematic review and meta-analysis of 16 cohort studies (14 retrospective, 1 prospective, 1 randomized trial analyzed as a cohort), read with a narrative review that rebuts it.',
        lens="ROBINS-I for the included cohorts (the review's own tool), with attention to confounding, classification of the exposure and time zero; GRADE for each outcome; the rebuttal weighed claim by claim against the design of the evidence it cites.",
        concerns='Exposure is the achieved rate, a post-treatment variable shaped by the cause and severity of illness; adjusted estimates come from few cohorts; definitions of rapid, slow and ODS differ; patients at high ODS risk are not separable in pooled data.',
        cannot='That faster correction causes lower mortality, that current limits cause harm, or that faster correction is safe for patients with alcohol use disorder, malnutrition, hypokalemia, advanced liver disease or sodium of 105 mmol/L or lower.'),
    "ripc-contrast-aki-meta-analysis": dict(
        design='Systematic review and meta-analysis of 36 RCTs (30 pooled for the primary outcome), read with one double-blind, sham-controlled single-center RCT of 420 patients.',
        lens='For the review: protocol registration, search, RoB 2 by outcome, heterogeneity and prediction interval, small-study effects from the forest plot, GRADE. For the trial: RoB 2 (randomization and concealment, blinding of a cuff intervention, post-randomization exclusions, outcome measurement).',
        concerns='Small-study effects with an attenuated estimate in larger and lower-risk-of-bias trials; creatinine-only, mostly stage 1 outcomes defined differently across trials; no hard-outcome benefit; certainty not downgraded for risk of bias; review authors also ran an included trial; a fragile primary result in the trial.',
        cannot='That RIPC reduces dialysis, death or lasting kidney damage; the best cuff protocol or timing; any effect with intravenous contrast for CT; benefit beyond standard hydration and contrast minimization.'),
    "bproad-esprit-intensive-blood-pressure": dict(
        design='Two open-label randomized trials with blinded outcome adjudication: BPROAD (12,821 adults with type 2 diabetes, median 4.2 years) and ESPRIT (11,255 adults at high cardiovascular risk, median 3.4 years), both comparing SBP targets below 120 and below 140 mm Hg in China.',
        lens='RoB 2 for parallel-group trials, with attention to the open-label design (deviations from intended treatment, adverse event ascertainment), the measurement protocol behind the target, and applicability to CKD and to frail older adults.',
        concerns='Open label; full reports and the BPROAD design report checked; BPROAD excluded eGFR below 30 and heavy proteinuria, and ESPRIT excluded eGFR below 45; people with postural hypotension excluded (BPROAD); low reported adverse event rates.',
        cannot='Whether a target below 120 helps or harms people with a low eGFR or heavy proteinuria, whether any eGFR decline with intensive lowering is harmless in the long run, or what target fits a routine (non-standardized) clinic reading.'),
    "confidence-finerenone-empagliflozin": dict(
        design='Phase 2, international, double-blind, active-controlled, three-arm randomized trial; 800 adults with albuminuric CKD and type 2 diabetes; 180 days of treatment and 30 days off; with a prespecified exploratory analysis of 360 participants from Asia.',
        lens='RoB 2 for parallel-group trials, with attention to the surrogate end point (UACR), the choice of comparator (monotherapy, not a sequential strategy), sponsor involvement and the credibility of a regional subgroup analysis.',
        concerns='Surrogate primary outcome; short treatment; sponsor-funded with sponsor authors; potassium above 4.8 mmol/L and eGFR below 30 excluded; Asia analysis exploratory, confounded by diuretic use, and without Filipino participants.',
        cannot='Whether a simultaneous start prevents more kidney failure, cardiovascular events or deaths than a sequential start, its safety beyond 6 months, or its safety in patients with higher baseline potassium or eGFR below 30.'),
    "dialize-outcomes-szc-hemodialysis": dict(
        design='Multinational, event-driven, randomized, double-blind, placebo-controlled parallel-group trial, terminated early.',
        lens="RoB 2: randomization, deviations from the intended intervention (high discontinuation), missing outcome data, outcome measurement and selective reporting; plus a power check against the protocol's event target.",
        concerns='Early termination with about a third of planned events; discontinuation diluting the comparison; sponsor-run; incomplete 12-month potassium observations.',
        cannot='That potassium binders have no effect on cardiac events, effects in patients who stay on the drug, or effects of other potassium strategies such as dialysate changes.'),
    "dialysis-deserts-philippines": dict(
        design='National cross-sectional geospatial modeling study (ecological): registry facility locations, census population grid and terrain, with scenario modeling.',
        lens='No standard risk-of-bias tool fits a travel-time model; we used the STROBE (Strengthening the Reporting of Observational Studies in Epidemiology) reporting items and checked data sources, the definition of the threshold, model assumptions, sensitivity analyses and internal consistency.',
        concerns='Binary facility access without capacity; best-case travel assumptions; general-population denominator; mismatched data years; one internal inconsistency in the BARMM figure.',
        cannot='How many patients would actually choose or stay on peritoneal dialysis, whether shorter travel improves survival, or what integration would cost.'),
    "pig-kidney-xenotransplant-bridge": dict(
        design='Single-patient, first-in-human case report under FDA expanded access (the first of a planned three-patient study), read with a single-patient multi-omics immune study of a different, earlier recipient.',
        lens='Case report appraisal (patient selection, ascertainment of outcomes, causality, reporting completeness), with conflict-of-interest review.',
        concerns='One patient; selection; many simultaneous interventions; sponsor and supplier authorship; no comparison group.',
        cannot='Rates of graft survival, rejection, zoonosis or sensitization; benefit over dialysis or over waiting for a human kidney.'),
    'pd-self-care-assessment-modality-choice': dict(
        design='Single-center, open-label randomized controlled trial (1:1, sealed opaque envelopes) in 263 adults with kidney failure expected to start dialysis within 6 months and without PD contraindications; identical shared decision-making education in both arms, plus a self-care manual PD competency assessment with a family member in the intervention arm; primary outcome PD choice, dated by the first access procedure; median follow-up 45 days.',
        lens='Cochrane Risk of Bias 2 (RoB 2), with attention to deviations from the intended intervention (open label, the same nephrologists and PD nurses educating and assessing, no attention-matched control session), the handling of dropouts and patients not yet dialyzed (counted as not choosing PD in the intention-to-treat analysis) and selective reporting. Used as a structured lens, not a completed formal RoB 2 judgment.',
        concerns='Extra PD-focused contact time and family involvement are inseparable from the checklist; unblinded staff could encourage PD; the outcome is a choice rather than outcomes on PD; one center with an established PD program; a locally developed, externally unvalidated checklist; wide confidence interval; partial funding from a PD manufacturer grant; completer count reported inconsistently (240 versus 231).',
        cannot='Better technique survival, fewer peritonitis episodes, better quality of life or survival with PD; that the checklist itself, rather than the extra session, caused the effect; that the checklist predicts who can do PD alone; or how the result applies to Philippine PD programs.'),
    'urate-target-gout-ckd-progression': dict(
        design='Observational cohort study emulating a target trial (cloning, censoring and inverse probability weighting with a 1-year grace period) in UK general-practice records, 2000 to 2023; 14,792 adults aged 40 to 89 with gout and CKD stage 3 who started urate-lowering therapy (98.8% allopurinol); up to 5 years of follow-up.',
        lens='ROBINS-I, with attention to confounding by the kidney\'s own course (falling eGFR raises urate and prompts dose cuts), healthy-adherer and quality-of-care effects, whether eGFR trajectory, dose and adherence entered the weights (not listed in the main text), missing-data exclusions, a laboratory- and code-based outcome without adjudication, and a noninferiority margin applied to observational data. Target-trial emulation with new users and cloning reduces immortal-time and prevalent-user bias, but not unmeasured confounding.',
        concerns='Exposure is reaching a urate level, which depends on dose, adherence, care and kidney trajectory; residual confounding acknowledged by the authors; benefit estimate close to no difference (HR upper bound 0.98); doses not reported; febuxostat users too few; 10,381 starters excluded for missing urate or eGFR; older UK population with ethnicity not reported in Table 1; online supplement not read for this appraisal.',
        cannot='That reaching the urate target protects the kidney; the effect of any specific drug or dose; anything about high urate without gout; or how the result applies to Filipino patients, whose allopurinol hypersensitivity risk and care differ.'),
}

CSS = ('<style id="jc-adt-css">.jc-adt{margin:16px 0 4px;border:1px solid var(--border);border-radius:14px;background:var(--card,#fff)}'
       '.jc-adt>summary{cursor:pointer;list-style:none;padding:12px 16px;font:800 14px/1.3 Inter,system-ui,sans-serif;color:var(--purple,#4B3280)}'
       '.jc-adt>summary::-webkit-details-marker{display:none}.jc-adt>summary::before{content:"\\25B8";display:inline-block;margin-right:8px;transition:transform .15s}'
       '.jc-adt[open]>summary::before{transform:rotate(90deg)}.jc-adt dl{margin:0;padding:0 16px 14px}.jc-adt dt{font:800 12px/1.3 Inter,system-ui,sans-serif;'
       'letter-spacing:.06em;text-transform:uppercase;color:var(--muted,#5b6475);margin-top:10px}.jc-adt dd{margin:3px 0 0;font-size:15px}'
       'html[data-theme~="dark"] .jc-adt>summary{color:#c9b6f2}@media print{.jc-adt{border:0}}</style>')


def box(slug):
    d = D[slug]
    rows = [("Study design", d["design"]), ("Structured lens", d["lens"]),
            ("Main concerns", d["concerns"]), ("What it cannot establish", d["cannot"])]
    if slug not in ("avacopan-advocate-retraction", "ckm-guideline-2026-kidney", "esc-era-2026-cvd-ckd-guideline"):
        rows.append(("Certainty ratings", "An editorial judgment for each outcome, informed by the GRADE domains; not a formal GRADE evidence profile."))
    body = "".join(f"<dt>{t}</dt><dd>{html.escape(v, quote=False)}</dd>" for t, v in rows)
    return f'<!-- ADT-START --><details class="jc-adt"><summary>Appraisal details</summary><dl>{body}</dl></details><!-- ADT-END -->'


def main():
    n = 0
    for slug in D:
        p = JC / f"{slug}.html"
        s = p.read_text(encoding="utf-8")
        o = s
        s = re.sub(r"\s*<!-- ADT-START -->.*?<!-- ADT-END -->", "", s, flags=re.S)
        sec = 'id="trust"' if 'id="trust"' in s else 'id="lessons"'
        i = s.index(sec)
        j = s.index("</section>", i)
        part = s[i:j]
        if "Certainty ratings are this appraisal" not in part and "</table></div>" in part:
            k = part.rindex("</table></div>") + len("</table></div>")
            part = part[:k] + "\n  " + CAP + part[k:]
        part = part.rstrip() + "\n  " + box(slug) + "\n"
        s = s[:i] + part + s[j:]
        if '<style id="jc-adt-css">' in s:
            s = re.sub(r'<style id="jc-adt-css">.*?</style>', lambda m: CSS, s, count=1, flags=re.S)
        else:
            s = s.replace("</head>", CSS + "\n</head>", 1)
        if s != o:
            p.write_text(s, encoding="utf-8")
            n += 1
    print(f"appraisal details: {n} page(s) changed")


if __name__ == "__main__":
    main()
