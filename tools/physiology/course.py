# Normal Kidney Physiology course — index, routes and course-level copy.
COURSE_TITLE = 'Normal Kidney Physiology'
COURSE_SLUG = 'normal-kidney-physiology'
SUBTITLE = 'A clinician review of how the healthy kidney keeps the body in balance, and what current research adds.'
SEARCH_DATE = 'November 30, 2026'

# n, slug, short, title, question, minutes, icon, routes (s=short route, f=full, p=practitioner)
MODULES = [
 (0, None, 'Introduction', 'How your kidneys work: the guided tour', 'What is it like inside a working kidney?', 12, 'kidney', 'sfp'),
 (1, 'balance', 'Balance', 'Homeostasis, fluid compartments and the kidney as regulator', 'What does the kidney regulate, how does it sense error, and what limits its output?', 24, 'scale', 'sf'),
 (2, 'blood-and-filtrate', 'Circulation & barrier', 'Renal circulation, the filtration barrier and nephron architecture', 'How does the structure of the kidney make filtration and selective reabsorption possible?', 24, 'kidney', 'sf'),
 (3, 'four-processes', 'Clearance & transport', 'Clearance, filtered load and segmental transport', 'How do filtration, reabsorption and secretion combine to set what the urine contains?', 24, 'flow', 'sf'),
 (4, 'filtration-and-feedback', 'Filtration', 'Glomerular hemodynamics, autoregulation and GFR', 'What sets the glomerular filtration rate, and how does the kidney hold it steady?', 26, 'gauge', 'fp'),
 (5, 'sodium-and-volume', 'Sodium', 'Sodium balance and extracellular volume', 'How does the kidney match sodium excretion to intake?', 28, 'salt', 'sfp'),
 (6, 'water-and-concentration', 'Water', 'Water balance, osmoregulation and urine concentration', 'How does the body hold osmolality steady, and how does the kidney concentrate urine?', 28, 'drop', 'sfp'),
 (7, 'potassium', 'Potassium', 'Potassium as a coordinated system', 'How does blood potassium stay steady after a potassium-rich meal?', 8, 'bolt', 'fp'),
 (8, 'acid-base-and-metabolism', 'Acid–base', 'Acid, base and the kidney\'s metabolism', 'How does the kidney keep your blood from turning acidic after a protein-rich meal?', 8, 'flask', 'fp'),
 (9, 'minerals-and-hormones', 'Minerals & hormones', 'Minerals and hormones', 'How does the kidney talk to bone and bone marrow?', 8, 'bone', 'sfp'),
 (10, 'nutrients-and-wastes', 'Nutrients & wastes', 'Nutrient recovery and waste handling', 'Why do kidneys return sugar but remove urea?', 7, 'recycle', 'sfp'),
 (11, 'tests', 'Tests', 'What blood and urine tests can tell you', 'What does a number really say about your kidneys?', 8, 'chart', 'fp'),
 (12, 'integrate', 'Integrate', 'Integrate, predict and teach back', 'Can you predict the response before you see the result?', 10, 'spark', 'fp'),
]

def file_for(n, slug):
    return 'kidney-physiology.html' if n == 0 else f'{COURSE_SLUG}-{n:02d}-{slug}.html'
