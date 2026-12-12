"""Apply the shared title treatment to tracked public HTML; --check verifies wiring."""
from pathlib import Path
import re,subprocess,sys
ROOT=Path(__file__).resolve().parents[1]
BLOCK='<link rel="stylesheet" href="/assets/title-gradient.css?v=3">\n<script defer src="/assets/title-gradient.js?v=3"></script>'
changed=[];count=0
for name in subprocess.check_output(['git','ls-files','*.html'],cwd=ROOT,text=True).splitlines():
    if name.startswith(('tools/','tests/','vendor/','previews/')):continue
    p=ROOT/name;s=p.read_text()
    if not re.search(r'<h[1-6]\b',s,re.I) or '</head>' not in s:continue
    count+=1
    if '/assets/title-gradient.js?v=3' in s:continue
    s=re.sub(r'<link rel="stylesheet" href="/assets/title-gradient.css[^"]*">\s*<script defer src="/assets/title-gradient.js[^"]*"></script>\s*', '', s)
    changed.append(name)
    if '--check' not in sys.argv:p.write_text(s.replace('</head>',BLOCK+'\n</head>',1))
print(f'{count} public title pages; {len(changed)} '+('unwired' if '--check' in sys.argv else 'updated'))
if '--check' in sys.argv and changed:sys.exit(1)
