"""Refresh landing entrypoint versions after shared hero loader updates."""
import hashlib,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
pages={'academy':'academy/index.html','arcade':'renal-arcade.html','guides':'guides/index.html','calc':'guides/calculators.html','drugs':'drugs/index.html','handout':'downloads/index.html','review':'review.html','renal-rounds':'clinical-reasoning/index.html','kidney-care':'kidney-care/index.html'}
for name,page in pages.items():
 src=ROOT/f'assets/{name}-landing.js'; digest=hashlib.sha1(src.read_bytes()).hexdigest()[:10]
 p=ROOT/page;s=p.read_text()
 if name=='handout':
  s,n=re.subn(r'(<script id="handout-landing-js">).*?(</script>)',lambda m:m[1]+src.read_text()+m[2],s,flags=re.S)
 elif name=='kidney-care':
  filename=f'kidney-care-landing.{digest}.js'
  src.with_name(filename).write_bytes(src.read_bytes())
  for old in src.parent.glob('kidney-care-landing.??????????.js'):
   if old.name!=filename:old.unlink()
  s,n=re.subn(r'/assets/kidney-care-landing\.[a-f0-9]{10}\.js',f'/assets/{filename}',s)
 else:
  s,n=re.subn(r'((?:/|../)?assets/'+re.escape(name)+r'-landing\.js)(?:\?[^"\s<>]*)?',r'\1?v='+digest,s)
 assert n==1,(name,n)
 p.write_text(s)
 print(page,digest)
