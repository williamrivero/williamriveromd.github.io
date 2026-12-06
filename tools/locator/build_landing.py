"""Landing generator. Directory counts and sampled map points come from Finder data."""
import hashlib, json, math, re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
KEYS=['hd','pd','kt','yakap','gamot','blood','tbdots','laboratories','hospitals','assist-local','ambulance']
def build(check=False):
    import build_watch_pages as bw
    import patch_site_nav
    from tools.brand.identity import version_identity_links
    data=ROOT/'kidney-care/data'
    counts=json.loads((data/'build-counts.json').read_text())['services']
    fdc=json.loads(next(data.glob('fdc.*.json')).read_text())
    points=[]
    for key in KEYS:
        if key=='hd': rows=fdc['c']
        elif key in ('pd','kt'): rows=[r for r in fdc['z'] if any(z=='pd' if key=='pd' else z.startswith('kt') for z in r.get('zp',[]))]
        else:
            source=data/key/(key+'.json')
            rows=json.loads(source.read_text()).get('records',[]) if source.exists() else [r for f in sorted((data/key).glob(key+'-detail-*.json')) for r in json.loads(f.read_text()).get('records',[])]
        valid=sorted({(float(r['x']),float(r['y'])) for r in rows if isinstance(r.get('x'),(float,int)) and isinstance(r.get('y'),(float,int)) and 116<r['x']<128 and 4<r['y']<22},key=lambda p:(p[1],p[0]))
        points.append([valid[int(i*(len(valid)-1)/min(17,len(valid)-1))] for i in range(min(18,len(valid)))] if len(valid)>1 else valid)
    geo=json.loads((ROOT/'data/locator/hero-philippines.json').read_text())
    geometry=geo.get('geometry',geo)
    config={'totals':[counts['assistance' if k=='assist-local' else k]['records'] for k in KEYS],'points':points,'geometry':geometry}
    body=(ROOT/'tools/locator/landing.html').read_text()
    import explainer_embed as XE
    body=body.replace('<!--KC-XPL-->','<aside class="dm-xpl" aria-label="How Kidney Care Finder works"><p class="dm-xpl-k">Watch how it works</p>'+XE.embed('kidney-care','kc-explainer')+'</aside>')
    body+='<script id="kc-landing-data" type="application/json">'+json.dumps(config,separators=(',',':')).replace('</','<\\/')+'</script>'
    names=[]
    stale=False
    for ext in ['css','js']:
        src=ROOT/f'assets/kidney-care-landing.{ext}'; b=src.read_bytes(); name=f'kidney-care-landing.{hashlib.sha1(b).hexdigest()[:10]}.{ext}'; dest=src.with_name(name)
        stale|=not dest.exists() or dest.read_bytes()!=b
        if not check:
            dest.write_bytes(b)
            for old in src.parent.glob(f'kidney-care-landing.??????????.{ext}'):
                if old!=dest:old.unlink()
        names.append(name)
    meta='''<title>Find Kidney Care in the Philippines · Renal Care Matters</title>
<meta name="description" content="Find dialysis, transplant, YAKAP, GAMOT, blood services and support across the Philippines. Free care maps for patients and care teams.">
<link rel="canonical" href="https://renalcarematters.com/kidney-care/">
<meta property="og:type" content="website">
<meta property="og:title" content="Kidney care. Within reach.">
<meta property="og:description" content="Find care across the Philippines. Dialysis, transplant, primary care, medicines and support.">
<meta property="og:url" content="https://renalcarematters.com/kidney-care/">
<meta property="og:image" content="https://renalcarematters.com/images/og/kidney-care-landing.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Kidney care. Within reach. A Philippine map with care pins on a navy, teal and gold background.">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Kidney care. Within reach.">
<meta name="twitter:description" content="Find care across the Philippines with Renal Care Matters.">
<meta name="twitter:image" content="https://renalcarematters.com/images/og/kidney-care-landing.jpg">
<script>if(['show','c','card','q','near'].some(k=>new URLSearchParams(location.search).has(k))||location.hash.startsWith('#lc-'))location.replace('/kidney-care/map/'+location.search+location.hash);</script>'''
    text=bw.shell('kidney-care/index.html',meta,f'<link rel="stylesheet" href="/assets/{names[0]}">',body,f'<script src="/assets/{names[1]}" defer></script>')
    text=version_identity_links(patch_site_nav.patch_text(text,patch_site_nav.script_tag()))
    from build_theme_dim import refresh_dimg
    text=refresh_dimg(ROOT/'kidney-care/index.html',text)
    dest=ROOT/'kidney-care/index.html';stale|=not dest.exists() or dest.read_text()!=text
    if not check:dest.write_text(text)
    return stale
