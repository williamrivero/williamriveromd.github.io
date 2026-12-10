"""Audience roles for Renal Rounds (December 10, 2026, Dr. Rivero: categorize every case by role,
including nephrology, hemodialysis and PD nurses, dialysis technicians and dietitians).
Each case carries role keys; the first key is not a ranking. Tags mean "this case exercises a
decision this role owns or shares", not "only for this role"."""
ROLES = [
 ('nephrologist','Nephrologists','Diagnosis, prescription and the overall plan.'),
 ('generalist','GPs & internists','First contact, ward referral and safe follow-up.'),
 ('trainee','Trainees','Residents and fellows practicing structured reasoning.'),
 ('nephro-nurse','Nephrology nurses','Ward, CKD clinic and transplant nursing.'),
 ('hd-nurse','Hemodialysis nurses','Chair-side assessment, weights and escalation.'),
 ('pd-nurse','PD nurses','Exchanges, effluent, training and home follow-up.'),
 ('technician','Dialysis technicians','Machines, circuits, water and accurate weights.'),
 ('dietitian','Dietitians & nutritionists','Protein, energy, potassium, phosphate, sodium and fluid.'),
 ('pharmacist','Pharmacists','Doses, interactions, binders and medicine safety.'),
]
LABEL = {k: l for k, l, _ in ROLES}
# Existing twelve cases, by slug.
TAGS = {
 'creatinine-after-losartan':['generalist','trainee','nephrologist','pharmacist','nephro-nurse'],
 'edema-and-effective-volume':['trainee','nephrologist','hd-nurse','technician','dietitian'],
 'diabetes-and-an-active-sediment':['trainee','nephrologist'],
 'hyponatremia-before-the-label':['trainee','nephrologist','nephro-nurse','pharmacist'],
 'the-prescription-the-patient-cannot-obtain':['generalist','trainee','nephrologist','hd-nurse'],
 'dialysis-planning-versus-starting':['generalist','trainee','nephrologist','nephro-nurse'],
 'hemodialysis-fever-rigors-catheter':['trainee','nephrologist','hd-nurse','technician'],
 'kidney-transplant-acute-rejection':['trainee','nephrologist','pharmacist','nephro-nurse'],
 'pd-peritonitis-cloudy-effluent':['trainee','nephrologist','pd-nurse'],
 'advanced-ckd-transitional-care':['generalist','trainee','nephrologist','nephro-nurse'],
 'malnourished-hospitalized-ckd':['generalist','trainee','nephrologist','dietitian','nephro-nurse'],
 'ckd-pneumonia-heart-failure':['generalist','trainee','nephrologist','nephro-nurse'],
}
def apply(cases):
    for c in cases:
        if c['slug'] in TAGS:
            c['roles'] = list(TAGS[c['slug']])
        order = [k for k, _, _ in ROLES]
        c['roles'] = sorted(c['roles'], key=order.index)
