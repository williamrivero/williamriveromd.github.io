"""Refresh landing entrypoint versions after shared hero loader updates."""
import hashlib,re,json,argparse
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
pages={'atlas':'atlas/index.html','academy':'academy/index.html','arcade':'renal-arcade.html','guides':'guides/index.html','calc':'guides/calculators.html','drugs':'drugs/index.html','handout':'downloads/index.html','review':'review.html','renal-rounds':'clinical-reasoning/index.html','kidney-care':'kidney-care/index.html'}
pages['physiology']='guides/normal-kidney-physiology.html'
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--only', choices=sorted(pages), help='Refresh one landing entrypoint; also refresh the shared offline manifest.')
args=parser.parse_args()
for name,page in pages.items():
 if args.only and name != args.only: continue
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

# Keep saved Calculo pages and lazy decorative assets current without rebuilding content.
manifest=ROOT/'guides/calc-offline-manifest.json'
if manifest.exists():
 data=json.loads(manifest.read_text())
 updates={}
 for url,path in [('/guides/calculators','guides/calculators.html'),('/assets/calc-landing.js','assets/calc-landing.js'),('/assets/rcm-hero-effects.js','assets/rcm-hero-effects.js'),('/assets/rcm-hero-effects.css','assets/rcm-hero-effects.css')]:
  raw=(ROOT/path).read_bytes();updates[url]=[url,hashlib.sha1(raw).hexdigest()[:10],len(raw)]
 data['files']=[updates.pop(row[0],row) for row in data['files']] + list(updates.values())
 data['files'].sort()
 data['h']=hashlib.sha1(json.dumps(data['files'],separators=(',',':')).encode()).hexdigest()[:12]
 manifest.write_text(json.dumps(data,separators=(',',':'))+'\n')
