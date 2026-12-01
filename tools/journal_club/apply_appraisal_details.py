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
    "icraki-intermittent-vs-continuous-rrt": dict(
        design="Investigator-initiated, open-label, multicenter randomized noninferiority trial; 535 critically ill adults analyzed; stopped early at 554 of a planned 1,000 after interim mortality analyses.",
        lens="RoB 2 for parallel-group trials, with attention to early stopping for benefit (interim looks without prespecified stopping rules), deviations from the intended intervention (switching allowed from day 4), the modified intention-to-treat population and selective emphasis on a secondary outcome.",
        concerns="Early stop likely overestimates the mortality effect; mortality was a secondary outcome without multiplicity adjustment; open label; delivered IHD dose slightly below target; some baseline imbalances; French ICUs only.",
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
    "avacopan-advocate-retraction": dict(
        design="Evidence watch: a change in the evidence (a retraction and regulatory actions), not an appraisal of one study.",
        lens="We report the formal notices (journal, regulators, KDIGO) separately from our own interpretation, and date the status.",
        concerns="Regulatory decisions were still pending when this was written; status can change after the date shown.",
        cannot="Whether avacopan is effective; that question now rests on evidence other than ADVOCATE."),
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
    if slug != "avacopan-advocate-retraction":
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
