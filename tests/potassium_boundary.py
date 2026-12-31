"""6.4 / 6.5 / 6.6: patient and clinician pages must send 6.5 and above to the emergency room."""
import re, sys
bad = 0
for p in ['guides/potassium-hyperkalemia-ckd.html','guides/lab-to-action-card.html','guides/acute-kidney-injury-on-ckd.html','tl/acute-kidney-injury-on-ckd.html','guides/eating-on-dialysis.html','guides/el-nino-heat-dialysis.html','kidney-pathways/high-potassium.html','downloads/rcm-potassium-food-guide.html','downloads/rcm-potassium-food-guide-tl.html','downloads/rcm-lab-to-action-guide.html','downloads/rcm-lab-to-action-guide-tl.html']:
    t = re.sub(r'\s+', ' ', re.sub(r'<style.*?</style>|<script.*?</script>|<[^>]+>', ' ', open(p, encoding='utf-8').read(), flags=re.S)).replace('&gt;', '>').replace('&ndash;', '–')
    wrong = [m.group(0) for m in re.finditer(r'(?:5\.5|6\.0) ?[–-] ?6\.5(?! ?%)|(?:K\+?|potassium|Serum K\+) ?> ?6\.5(?! with ECG changes, or)(?! na may pagbabago sa ECG, o K)', t)]
    good = re.search(r'6\.5(?: mEq/L)?(?: \(?even with a normal ECG\)?)?(?: or higher| o mas mataas| pataas)', t)
    f = bool(wrong) or not good; bad += f; print('FAIL' if f else 'ok  ', p, wrong[:3])
sys.exit(bad)
