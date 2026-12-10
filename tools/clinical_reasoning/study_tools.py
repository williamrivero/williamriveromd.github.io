"""Reuse the site's approved study engines; case-specific copy is generated here."""
import hashlib, html, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
WRITE = '--check' not in sys.argv

def emit(stem, data, algo='sha256'):
    digest = getattr(hashlib, algo)(data).hexdigest()[:10]
    filename = f'{stem}.{digest}.js'
    p = ROOT/'assets'/filename
    if WRITE and (not p.exists() or p.read_bytes()!=data):p.write_bytes(data)
    if not WRITE and not p.exists():raise RuntimeError('Missing generated study asset: '+filename)
    return '/assets/'+filename

def tags():
    appraisal=(ROOT/'journal-club/hyponatremia-correction-rate-debate.html').read_text()
    def journal(stem):
        m=re.search(r'/assets/('+re.escape(stem)+r'\.[0-9a-f]{10}\.js)',appraisal)
        if not m:raise RuntimeError('No current shared '+stem+' tag')
        return (ROOT/'assets'/m.group(1)).read_text()
    notes=journal('journal-club-notes').replace('appraisal','case').replace('Appraisal','Case').replace('Journal Club','Renal Rounds').replace("'Module'","'Case'")
    listen=journal('journal-club-listen').replace('appraisal','case').replace('Appraisal','Case').replace(', read aloud by your device', ', with the Lessac or Ryan voice')
    # Read the visible question stems and choices, while retaining all existing
    # hidden-content checks, Piper-only voices and the unchanged audio engine.
    listen=listen.replace('h1,h2,h3,h4,p,li,figcaption,tr,dt,dd,blockquote", LEAF', 'h1,h2,h3,h4,p,li,figcaption,tr,dt,dd,blockquote,legend,label", LEAF')
    listen=listen.replace('form,fieldset,.nc-nextprev', 'form,.nc-nextprev')
    listen=listen.replace('EXCL + ",div,p,ul,ol,li,table,figure,', 'EXCL + ",fieldset,legend,label,div,p,ul,ol,li,table,figure,')
    paths=[emit('guide-rail',(ROOT/'assets/guide-rail.js').read_bytes(),'sha1'),
           emit('academy-glossary',(ROOT/'assets/academy-glossary.js').read_bytes()),
           emit('rounds-notes',notes.encode()),
           emit('academy-focus',(ROOT/'assets/academy-focus.js').read_bytes()),
           emit('rounds-listen',listen.encode())]
    return '\n'.join(f'<script defer src="{p}"></script>' for p in paths)+'\n<script defer src="/assets/image-lightbox.js"></script>'

EXTRA = [
('HD','Hemodialysis: extracorporeal treatment that clears solutes and removes fluid.',r'\bHD\b'),
('PD','Peritoneal dialysis: dialysis using the peritoneal membrane.',r'\bPD\b'),
('APD','Automated peritoneal dialysis, using a cycler for exchanges.',r'\bAPD\b'),
('AVF','Arteriovenous fistula: a surgically created connection between an artery and a vein.',r'\bAVF\b'),
('AVG','Arteriovenous graft: a conduit connecting an artery and a vein for dialysis access.',r'\bAVG\b'),
('BUN','Blood urea nitrogen, reported separately from total urea.',r'\bBUN\b|blood urea nitrogen'),
('ECG','Electrocardiogram: a recording of the heart’s electrical activity.',r'\bECG\b'),
('TB','Tuberculosis.',r'\bTB\b|tuberculosis'),
('SIAD','Syndrome of inappropriate antidiuresis.',r'\bSIAD\b'),
('ISPD','International Society for Peritoneal Dialysis.',r'\bISPD\b'),
('MPO','Myeloperoxidase, an antigen relevant to ANCA testing.',r'\bMPO\b'),
('PR3','Proteinase 3, an antigen relevant to ANCA testing.',r'\bPR3\b'),
('anti-GBM','Antibody against the glomerular basement membrane.',r'anti-GBM'),
('SV40','Simian virus 40; its immunostain is used in assessment for polyomavirus-associated injury.',r'\bSV40\b'),
('C4d','A complement fragment assessed in some transplant biopsies.',r'\bC4d\b'),
('KDOQI','Kidney Disease Outcomes Quality Initiative.',r'\bKDOQI\b'),
('ESPEN','European Society for Clinical Nutrition and Metabolism.',r'\bESPEN\b'),
('ESC','European Society of Cardiology.',r'\bESC\b'),
('NSAID','Nonsteroidal anti-inflammatory drug.',r'\bNSAID\b'),
('Dwell','The time dialysis solution remains in the peritoneal cavity during an exchange.',r'\bdwell\b'),
('Ultrafiltration','Removal of water across a membrane during dialysis.',r'\bultrafiltration\b'),
('Perfusion','Delivery of blood to a tissue or organ.',r'\bperfusion\b'),
('Refeeding','Metabolic changes as nutrition is reintroduced after markedly reduced intake.',r'\brefeeding\b'),
('Trough','A drug concentration measured immediately before the next scheduled dose.',r'\btrough\b'),
('Source control','Treatment directed at the site or device sustaining an infection.',r'\bsource control\b'),
('Aquaresis','Excretion of water that is relatively dilute compared with plasma.',r'\baquaresis|water diuresis\b'),
('CAPD','Continuous ambulatory peritoneal dialysis: manual exchanges through the day and night.',r'\bCAPD\b|continuous ambulatory peritoneal dialysis'),
('ISRNM','International Society of Renal Nutrition and Metabolism.',r'\bISRNM\b|International Society of Renal Nutrition'),
('Protein-energy wasting','Loss of body protein and energy stores in kidney disease, defined by blood tests, body mass, muscle mass and intake.',r'protein-energy wasting'),
('Subjective Global Assessment','A structured bedside nutrition assessment based on history and examination.',r'Subjective Global Assessment'),
('Normalized protein catabolic rate','An estimate of protein intake on dialysis from urea generation, expressed per kilogram of body weight.',r'protein catabolic rate'),
('Maroni formula','Estimate of protein intake from 24-hour urine urea nitrogen: 6.25 × (urine urea nitrogen + 0.031 × weight).',r'\bMaroni\b'),
('Ketoanalogues','Nitrogen-free precursors of essential amino acids used with a very-low-protein diet.',r'ketoanalogue'),
('Endotoxin','Fragments of the outer wall of gram-negative bacteria that can cross the dialyzer membrane and cause fever and chills.',r'\bendotoxin'),
('Reverse osmosis','Water treatment that forces water through a membrane that holds back most dissolved salts, bacteria and endotoxin.',r'reverse.osmosis'),
('Dead leg','A capped or unused pipe branch where water stands, allowing biofilm to grow.',r'dead leg'),
('Action level','A test result, set below the maximum, at which corrective steps start so the maximum is never reached.',r'action level'),
('Biofilm','A layer of bacteria in a slime matrix that sticks to pipes or catheters and resists disinfection and antibiotics.',r'biofilm'),
('Venous pressure','Pressure in the blood line returning to the patient, measured at the venous chamber of the dialysis circuit.',r'venous pressure'),
('Air detector','A sensor on the venous line that clamps the line and stops the blood pump when it detects air.',r'air detector'),
('Exit-site infection','Purulent drainage at the point where a PD catheter leaves the skin, with or without redness.',r'exit.site infection'),
('Tunnel infection','Infection along the catheter tract under the skin, shown by redness, tenderness, swelling or ultrasound fluid.',r'tunnel infection'),
('Peritoneal equilibration test','A standardized PD dwell that measures how fast solutes cross the peritoneum and how much fluid is removed.',r'equilibration test|\bPET\b'),
('Sodium dip','The early fall in dialysate sodium during a hypertonic dwell, reflecting free-water transport through aquaporins.',r'sodium dip'),
('Aquaporin','A water-only channel in cell membranes, including the peritoneal capillaries.',r'aquaporin'),
('CYP3A4','A liver and gut enzyme that metabolizes many drugs; strong inhibitors raise the levels of drugs that depend on it.',r'CYP3A4'),
('P-glycoprotein','A transport pump that moves drugs out of cells and into bile and urine.',r'P-glycoprotein'),
('MSSA','Methicillin-susceptible Staphylococcus aureus.',r'\bMSSA\b|methicillin-susceptible'),
('High-flux dialyzer','A dialyzer with larger pores that removes larger molecules, including many drugs.',r'high-flux'),
('Interdialytic weight gain','Weight gained between the end of one hemodialysis session and the start of the next, mostly fluid.',r'interdialytic weight gain|weight gain between'),
('Phosphate additives','Inorganic phosphate salts added to processed foods; almost completely absorbed.',r'phosphate additive'),
('Icodextrin','A glucose polymer PD solution for long dwells; it is metabolized to maltose.',r'\bicodextrin\b'),
('PQQ','Pyrroloquinoline quinone: a glucose dehydrogenase method in some meters that also reads maltose as glucose.',r'\bPQQ\b'),
('Sabaw','Filipino soup broth; it carries salt, fluid and potassium leached from vegetables.',r'\bsabaw\b'),
('Dialysate dextrose','Glucose in PD solution; part of it is absorbed and adds energy.',r'dialysate dextrose|dextrose bag|dialysate glucose'),
('Hemoglobin A1c','A blood test reflecting average glucose over about three months.',r'Hemoglobin A1c|HbA1c'),
('Working diagnosis','A provisional explanation used to guide investigation and treatment, subject to reassessment.',r'\bworking diagnosis\b'),
]

def glossary(text):
    import importlib.util
    spec=importlib.util.spec_from_file_location('rounds_shared_glossary',ROOT/'tools/journal_club/glossary_data.py')
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    entries={}
    for label,definition,pattern in mod.ABBR+mod.TERMS+EXTRA:
        if re.search(pattern,text,re.I if (label,definition,pattern) in mod.TERMS+EXTRA else 0):entries[label]=definition
    dl=''.join(f'<dt>{html.escape(k)}</dt><dd>{html.escape(v)}</dd>' for k,v in sorted(entries.items(),key=lambda x:x[0].lower()))
    return '<section class="glossary-section" id="glossary"><details class="glossary-acc"><summary>Glossary &amp; abbreviations</summary><div class="rr-glossary-body"><dl>'+dl+'</dl></div></details></section>'
