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
