"""Additional primary sources; institutional webpages/documents cited as such."""
EXTRA_REFS = {
'aki':('Kidney Disease: Improving Global Outcomes. (2012). <em>KDIGO clinical practice guideline for acute kidney injury</em> (Sections 2.3 and 5.1).','https://kdigo.org/wp-content/uploads/2016/10/KDIGO-2012-AKI-Guideline-English.pdf'),
'hd-fluid':('UK Kidney Association. (2019). <em>Clinical practice guideline: Haemodialysis—Fluid in haemodialysis</em> (Guidelines 4.1–4.2).','https://guidelines.ukkidney.org/haemodialysis/rationale-for-clinical-practice-guidelines/fluid-in-haemodialysis/'),
'anca':('Kidney Disease: Improving Global Outcomes. (2024). <em>KDIGO clinical practice guideline for the management of ANCA-associated vasculitis</em> (Practice Point 9.1.1; updated guideline PDF).','https://kdigo.org/wp-content/uploads/2024/05/KDIGO-2024-ANCA-Vasculitis-Guideline.pdf'),
'sodium-review':('Martin-Grace, J., Tomkins, M., O’Reilly, M. W., Thompson, C. J., & Sherlock, M. (2022). Approach to the patient: Hyponatremia and the syndrome of inappropriate antidiuresis (SIAD). <em>The Journal of Clinical Endocrinology & Metabolism</em>, <em>107</em>(8), 2362–2376.','10.1210/clinem/dgac245'),
'hyperkalemia':('UK Kidney Association. (2026). <em>Clinical practice guideline: Management of hyperkalaemia in adults</em> (July 2026 update; hospital management and hemodialysis sections).','https://guidelines.ukkidney.org/hyperkalaemia/'),
'catheter':('Infectious Diseases Society of America. (2009). <em>Clinical practice guidelines for the diagnosis and management of intravascular catheter-related infection</em>.','https://www.idsociety.org/practice-guideline/iv-catheter'),
'pd':('International Society for Peritoneal Dialysis. (2022). <em>ISPD peritonitis guideline recommendations: 2022 update on prevention and treatment</em>.','10.1177/08968608221080586'),
'transplant':('Kidney Disease: Improving Global Outcomes. (2009). <em>KDIGO clinical practice guideline for the care of kidney transplant recipients</em> (Chapters 5, 6 and 9).','https://kdigo.org/wp-content/uploads/2026/04/KDIGO-2009-Transplant-Recipient-Guideline.pdf'),
'nutrition':('European Society for Clinical Nutrition and Metabolism. (2024). <em>ESPEN practical guideline on clinical nutrition in hospitalized patients with acute or chronic kidney disease</em>.','https://www.espen.org/files/ESPEN-Guidelines/ESPEN_practical_guideline_on_clinical_nutrition_in_hospitalized_patients_with_acute_or_chronic_kidney_disease-text.pdf'),
'heart-failure':('European Society of Cardiology. (2021). <em>Essential messages from the ESC guidelines for the diagnosis and treatment of acute and chronic heart failure</em> (acute management and discharge assessment).','https://www.escardio.org/static-file/Escardio/Guidelines/Products/Essential%20Messages/2021-EM_HF_for%20web.pdf')
}

EXTRA_REFS["heart-failure-current"] = ("European Society of Cardiology. (2026). <em>2026 pocket guidelines on heart failure</em> (current guideline reference).", "https://www.escardio.org/guidelines/clinical-practice-guidelines/pocket-guidelines/heart-failure/")

EXTRA_REFS["vascular-access"] = ("National Kidney Foundation. (2020). <em>KDOQI clinical practice guideline for vascular access: 2019 update</em> (individualized ESKD Life-Plan and access choice).", "https://www.kidney.org/sites/default/files/2026-07/2019-kdoqi-guideline-vascular-access.pdf")
from tools.clinical_reasoning.nutrition_cases import REFS as _NREFS
EXTRA_REFS.update(_NREFS)
from tools.clinical_reasoning.role_cases import REFS as _RREFS
EXTRA_REFS.update(_RREFS)
