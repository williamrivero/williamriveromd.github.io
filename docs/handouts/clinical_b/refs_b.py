"""APA 7 references added in the clinical-usefulness pass (agent B, December 1, 2026).

New journal entries verified on PubMed on December 1, 2026 (PMID in the comment); the rest are copied
verbatim from the site's own PubMed-verified reference lists (guide named in the comment) or from
docs/handouts/new/refs.py."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'new'))
from refs import R as R0, doi, url  # noqa: E402

RB = dict(R0)
RB.update({
 # PMID 11349873
 'CDC2001': 'Centers for Disease Control and Prevention. (2001). Recommendations for preventing transmission of infections among chronic hemodialysis patients. <em>MMWR Recommendations and Reports</em>, <em>50</em>(RR-5), 1–43. ' + url('https://pubmed.ncbi.nlm.nih.gov/11349873/'),
 # PMID 20927040
 'FLYTHE11': 'Flythe, J. E., Kimmel, S. E., &amp; Brunelli, S. M. (2011). Rapid fluid removal during dialysis is associated with cardiovascular morbidity and mortality. <em>Kidney International</em>, <em>79</em>(2), 250–257. ' + doi('10.1038/ki.2010.383'),
 # PMID 19171851
 'KZ09': 'Kalantar-Zadeh, K., Regidor, D. L., Kovesdy, C. P., Van Wyck, D., Bunnapradist, S., Horwich, T. B., &amp; Fonarow, G. C. (2009). Fluid retention is associated with cardiovascular mortality in patients undergoing long-term hemodialysis. <em>Circulation</em>, <em>119</em>(5), 671–679. ' + doi('10.1161/CIRCULATIONAHA.108.807362'),
 # PMID 24998035
 'WEIDMER': 'Weidmer, B. A., Cleary, P. D., Keller, S., Evensen, C., Hurtado, M. P., Kosiak, B., Gallagher, P. M., Levine, R., &amp; Hays, R. D. (2014). Development and evaluation of the CAHPS (Consumer Assessment of Healthcare Providers and Systems) survey for in-center hemodialysis patients. <em>American Journal of Kidney Diseases</em>, <em>64</em>(5), 753–760. ' + doi('10.1053/j.ajkd.2014.04.021'),
 # PMID 36470530
 'WATSON23': 'Watson, K. E., Dhaliwal, K., Robertshaw, S., Verdin, N., Benterud, E., Lamont, N., Drall, K. M., McBrien, K., Donald, M., Tsuyuki, R. T., Campbell, D. J. T., Pannu, N., James, M. T., &amp; PAUSE Medication Safety Advisory Panel. (2023). Consensus recommendations for sick day medication guidance for people with diabetes, kidney, or cardiovascular disease: A modified Delphi process. <em>American Journal of Kidney Diseases</em>, <em>81</em>(5), 564–574. ' + doi('10.1053/j.ajkd.2022.10.012'),
 # site guide hemodialysis-access-lifeline
 'AITKEN': 'Aitken, E., Anijeet, H., Ashby, D., Barrow, W., Calder, F., Dowds, B., Fielding, C., Gilbert, J., Jones, R., Karunanithy, N., Khawaja, Z., Roberts, E., Robson, M., Shroff, R., Stacey, H., Thomson, P., &amp; Waters, D. (2025). UK Kidney Association clinical practice guideline on vascular access for haemodialysis. <em>BMC Nephrology</em>, <em>26</em>(1), 461. ' + doi('10.1186/s12882-025-04374-y'),
 # site guide medicines-and-your-kidneys
 'BATTISTELLA': 'Battistella, M., Wilson, J.-A., Abbaticchio, A., Gee, P., &amp; Hall, R. (2025). Deprescribing in chronic kidney disease: An essential component of comprehensive medication management. <em>American Journal of Health-System Pharmacy</em>, <em>82</em>(12), 745–752. ' + doi('10.1093/ajhp/zxaf051'),
 'ISNARD': 'Isnard Bagnis, C., Deray, G., Baumelou, A., Le Quintrec, M., &amp; Vanherweghem, J. L. (2004). Herbs and the kidney. <em>American Journal of Kidney Diseases</em>, <em>44</em>(1), 1–11. ' + doi('10.1053/j.ajkd.2004.02.009'),
 # site guide aki-does-not-end-at-discharge
 'KDIGO_AKI26': 'Kidney Disease: Improving Global Outcomes (KDIGO). (2026). <em>Clinical practice guideline for acute kidney injury and acute kidney disease: Public review draft</em>. ' + url('https://kdigo.org/guidelines/acute-kidney-injury/'),
 'VIJAYAN': 'Vijayan, A., Heung, M., Awdishu, L., Babroudi, S., Green, G. B., Koester, L., McCoy, I. E., Menon, S., Palevsky, P. M., Proctor, L. A., Selewski, D. T., &amp; Struthers, S. A. (2025). ASN kidney health guidance on the outpatient management of patients with dialysis-requiring acute kidney injury. <em>Journal of the American Society of Nephrology</em>, <em>36</em>(5), 926–939. ' + doi('10.1681/ASN.0000000646'),
 # site guide anemia-management / existing anemia handout
 'KDIGO_ANEMIA26': 'Kidney Disease: Improving Global Outcomes (KDIGO) Anemia Work Group. (2026). KDIGO 2026 clinical practice guideline for the management of anemia in chronic kidney disease (CKD). <em>Kidney International</em>, <em>109</em>(1S), S1–S99. ' + doi('10.1016/j.kint.2025.06.006'),
 # Drug Index source (data/drugs/renal/metformin.json, approved)
 'METFORMIN_LABEL': 'ScieGen Pharmaceuticals Inc. (2026). <em>Metformin hydrochloride tablets</em> [Prescribing information]. DailyMed, U.S. National Library of Medicine. ' + url('https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=4e4c4ba9-65c6-4273-8f6b-2423ab521dad'),
 'IBUPROFEN_LABEL': 'Amneal Pharmaceuticals LLC. (2026). <em>Ibuprofen tablets</em> [Prescribing information]. DailyMed, U.S. National Library of Medicine. ' + url('https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=17577b3b-e755-45d1-8b53-775d058578b2'),
 'PROGRAF': 'Astellas Pharma US, Inc. (2023). <em>Prograf (tacrolimus) capsules, injection and granules</em> [Prescribing information]. DailyMed, U.S. National Library of Medicine. ' + url('https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=7f667de1-9dfa-4bd6-8ba0-15ee2d78873b'),
 # copied from the existing engine sources (already verified there)
 'KRUEGER': 'Krueger, K. M., Ison, M. G., &amp; Ghossein, C. (2019). Practical guide to vaccination in all stages of CKD, including patients treated by dialysis or kidney transplantation. <em>American Journal of Kidney Diseases</em>, <em>75</em>(3), 417–425. ' + doi('10.1053/j.ajkd.2019.06.014'),
 'WILKINSON': 'Wilkinson, T. J., Tarca, B., Lightfoot, C. J., Viana, J. L., Wilund, K. R., Ribeiro, H. S., Greenwood, S., Sakkas, G. K., &amp; Kistler, B. M. (2025). Prescribing physical activity and exercise for people with CKD: A practical guide by the Global Renal Exercise Network. <em>Clinical Journal of the American Society of Nephrology</em>, <em>20</em>(6), 876–888. ' + doi('10.2215/CJN.0000000708'),
 # PMID 40811516 (Hypertension) and 40811497 (Circulation); categories confirmed by the coordinator from AHA/ACC sources, Dec 1 2026
 'AHA2025': 'Jones, D. W., Ferdinand, K. C., Taler, S. J., Johnson, H. M., Shimbo, D., Abdalla, M., Altieri, M. M., Bansal, N., Bello, N. A., Bress, A. P., Carter, J., Cohen, J. B., Collins, K. J., Commodore-Mensah, Y., Davis, L. L., Egan, B., Khan, S. S., Lloyd-Jones, D. M., Melnyk, B. M., ... Williamson, J. D. (2025). 2025 AHA/ACC/AANP/AAPA/ABC/ACCP/ACPM/AGS/AMA/ASPC/NMA/PCNA/SGIM guideline for the prevention, detection, evaluation and management of high blood pressure in adults: A report of the American College of Cardiology/American Heart Association Joint Committee on Clinical Practice Guidelines. <em>Hypertension</em>, <em>82</em>(10), e212–e316. ' + doi('10.1161/HYP.0000000000000249') + ' (Published simultaneously in <em>Circulation</em>, <em>152</em>(11), e114–e218. ' + doi('10.1161/CIR.0000000000001356') + ')',
 'STRIDEBP': 'STRIDE BP. (n.d.). <em>Validated blood pressure monitors</em> [Website]. Retrieved December 1, 2026, from ' + url('https://www.stridebp.org'),
 'VALIDATEBP': 'American Medical Association. (n.d.). <em>US blood pressure validated device listing (VDL)</em> [Website]. Retrieved December 1, 2026, from ' + url('https://www.validatebp.org'),
})


def refs_b(*keys):
    return [RB[k] for k in keys]
