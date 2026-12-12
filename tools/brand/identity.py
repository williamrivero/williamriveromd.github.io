"""Approved Care Loop identity; preserve app storage while refreshing branded chrome."""
from pathlib import Path
import hashlib
import json
import re
import shutil

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / 'brand/care-loop-v2'
COLORS = {'dosis': '#008C82', 'calculo': '#365CB0', 'schola': '#705393', 'paratus': '#B44C37', 'cibus': '#3E7B35'}
MANIFESTS = {'dosis': 'drugs/app.webmanifest', 'calculo': 'guides/calc-app.webmanifest',
             'schola': 'academy/schola.webmanifest', 'paratus': 'paratus/paratus.webmanifest',
             'cibus': 'guides/cibus.webmanifest'}
CACHES = {'dosis': 'rcm-drugs-assets', 'calculo': 'rcm-calc-assets', 'schola': 'schola-saved', 'paratus': 'paratus-saved', 'cibus': 'rcm-cibus-assets'}

def identity_url(url):
    """New filenames avoid previously cached legacy artwork at browser/CDN edges."""
    aliases = {'/brand/favicon.svg': '/brand/care-loop-v2/favicon.svg',
               '/favicon.ico': '/brand/care-loop-v2/master/favicon.ico',
               '/favicon-16x16.png': '/brand/care-loop-v2/favicon-16.png',
               '/favicon-32x32.png': '/brand/care-loop-v2/favicon-32.png',
               '/apple-touch-icon.png': '/brand/care-loop-v2/master/rcm-icon-180.png',
               '/apple-touch-icon-precomposed.png': '/brand/care-loop-v2/master/rcm-icon-180.png',
               '/brand/icon.svg': '/brand/care-loop-v2/master/rcm-symbol-color.svg',
               '/brand/icon-dark.svg': '/brand/care-loop-v2/master/rcm-symbol-reverse.svg'}
    if url.startswith('/images/app/'):
        name=url.rsplit('/',1)[-1].replace('drug-index-', 'dosis-').replace('-maskable-', '-')
        if any(name.startswith(app+'-') for app in COLORS): return '/brand/care-loop-v2/apps/'+name
    return aliases.get(url,url)

def version_identity_links(text):
    return re.sub(r'(?<![A-Za-z0-9_/-])/(?:brand/(?:favicon|icon(?:-dark)?)\.svg|favicon(?:-(?:16x16|32x32)\.png|\.ico)|apple-touch-icon(?:-precomposed)?\.png|images/app/(?:dosis|drug-index|calculo|schola|paratus|cibus)-(?:maskable-)?(?:180|192|512)\.png)',lambda m:identity_url(m.group()),text)

def install_icons(app):
    target = ROOT / 'images/app'
    target.mkdir(parents=True, exist_ok=True)
    for size in (180, 192, 512):
        shutil.copyfile(SOURCE / f'apps/{app}-{size}.png', target / f'{app}-{size}.png')
    for size in (192, 512):
        shutil.copyfile(SOURCE / f'apps/{app}-{size}.png', target / f'{app}-maskable-{size}.png')
    if app == 'dosis':
        for p in target.glob('drug-index-*.png'):
            shutil.copyfile(target / p.name.replace('drug-index-', 'dosis-'), p)

def refresh_worker(js, app):
    """A new worker refreshes only identity assets, never deletes downloaded content."""
    base = re.search(r'// Base worker ([0-9a-f]+)', js)
    version = re.search(r"var V\s*=\s*'([^']*)'", js)
    base = base.group(1) if base else (version.group(1) if version else '')
    js = re.sub(r'\n/\* CARE-LOOP-REFRESH \*/.*?/\* /CARE-LOOP-REFRESH \*/\n?', '', js, flags=re.S)
    urls = ['/favicon.ico', '/favicon-32x32.png', '/brand/favicon.svg',
            '/brand/icon.svg', '/brand/icon-dark.svg',
            '/brand/care-loop-v2/master/rcm-horizontal-reverse.svg',
            '/brand/care-loop-v2/master/rcm-symbol-reverse.svg', '/' + MANIFESTS[app]]
    urls += [f'/images/app/{app}-{s}.png' for s in (180, 192, 512)]
    urls += [f'/images/app/{app}-maskable-{s}.png' for s in (192, 512)]
    # A byte-level seed ensures a later approved icon change installs a fresh worker.
    seed = hashlib.sha1(b''.join((ROOT / u.lstrip('/')).read_bytes() for u in urls if (ROOT / u.lstrip('/')).is_file())).hexdigest()[:12]
    block = '''
/* CARE-LOOP-REFRESH */
// Identity __SEED__: retain saved pages, progress and downloaded clinical data.
// Base worker __BASE__
self.addEventListener('activate', function (event) {
  var urls = __URLS__, target = __CACHE__, sources = __SOURCES__;
  event.waitUntil(Promise.all(urls.map(function (url) {
    return fetch(sources[url] || url, {cache:'reload', credentials:'same-origin'}).then(function (response) {
      if (!response.ok) return;
      return caches.keys().then(function (names) {
        if (names.indexOf(target) < 0) names.push(target);
        return Promise.all(names.map(function (name) {
          return caches.open(name).then(function (cache) {
            return cache.match(url).then(function (hit) {
              if (hit || name === target) return cache.put(url, response.clone());
            });
          });
        }));
      });
    }).catch(function () {}); // Offline activation keeps the existing artwork usable.
  })));
});
/* /CARE-LOOP-REFRESH */
'''.replace('__URLS__', json.dumps(list(dict.fromkeys(urls+[identity_url(u) for u in urls])))).replace('__SOURCES__', json.dumps({u:identity_url(u) for u in urls if identity_url(u)!=u})).replace('__CACHE__', json.dumps(CACHES[app])).replace('__SEED__', seed).replace('__BASE__', base)
    js = js.rstrip() + '\n' + block
    js = re.sub(r"var V\s*=\s*'[^']*'", "var V=''", js, count=1)
    version = hashlib.sha1(js.encode()).hexdigest()[:10]
    return js.replace("var V=''", f"var V='{version}'", 1)

def refresh_offline(path):
    """Refresh existing row facts only; safe in a sparse checkout."""
    p = ROOT / path
    if not p.exists(): return
    doc = json.loads(p.read_text())
    key = 'pages' if 'pages' in doc else 'files'
    changed = False
    existing={row[0]:i for i,row in enumerate(doc[key])}
    additions=[]
    for i,row in enumerate(doc[key]):
        url=identity_url(row[0]); f=ROOT/url.lstrip('/')
        if url!=row[0] and url not in existing and f.is_file():
            raw=f.read_bytes(); index=len(doc[key])+len(additions)
            additions.append([url,hashlib.sha1(raw).hexdigest()[:len(row[1])],len(raw)])
            existing[url]=index
            if i in doc.get('shared',[]): doc['shared'].append(index)
    if additions: doc[key].extend(additions); changed=True
    for row in doc[key]:
        f = ROOT / row[0].lstrip('/')
        if not f.is_file() and not f.suffix: f = f.with_suffix('.html')
        if not f.is_file(): continue
        # Only identity assets/manifests/workers: no content dates or unrelated row hashes.
        if not (row[0].startswith(('/brand/', '/images/app/')) or row[0].endswith(('.webmanifest', '-sw.js', '/sw.js')) or row[0] in ('/favicon.ico', '/favicon-32x32.png')): continue
        raw = f.read_bytes(); facts = [hashlib.sha1(raw).hexdigest()[:len(row[1])], len(raw)]
        if row[1:] != facts: row[1:] = facts; changed = True
    if not changed: return
    if key == 'pages' or path.startswith('guides/'):
        doc['h'] = hashlib.sha1(json.dumps(doc[key], separators=(',', ':')).encode()).hexdigest()[:12]
    else:
        if 'shared' in doc:
            doc['shared_bytes'] = sum(doc[key][i][2] for i in doc['shared'])
            doc['all_bytes'] = sum(r[2] for r in doc[key])
        doc.pop('h', None)
        doc['h'] = hashlib.sha1(json.dumps(doc, sort_keys=True).encode()).hexdigest()[:12]
    p.write_text(json.dumps(doc, separators=(',', ':')))

def manifest_text(doc, app):
    """The app manifest exactly as finalize() leaves it. App generators (build_calc_app.py, build_schola.py) write this
    so finalize() has nothing left to change: before, each run wrote the old icon paths and finalize() rewrote them,
    which also changed the worker's identity seed (Dec 5 2026 drift fix)."""
    doc = dict(doc); doc['theme_color'] = COLORS[app]; doc['background_color'] = COLORS[app]
    doc = json.loads(version_identity_links(json.dumps(doc)))
    return json.dumps(doc, ensure_ascii=False, indent=1)+'\n'

def finalize():
    workers = {'dosis': 'drugs/sw.js', 'calculo': 'guides/calc-sw.js',
               'schola': 'academy/schola-sw.js', 'paratus': 'paratus/paratus-sw.js', 'cibus': 'guides/cibus-sw.js'}
    for app in COLORS:
        install_icons(app)
        p = ROOT / MANIFESTS[app]
        if p.exists():
            p.write_text(manifest_text(json.loads(p.read_text()), app))
        p = ROOT / workers[app]
        if p.exists(): p.write_text(refresh_worker(p.read_text(), app))
    for p in ROOT.rglob('*.html'):
        if any(part.startswith('.') or part in ('node_modules','_site') for part in p.relative_to(ROOT).parts): continue
        text=p.read_text(); new=version_identity_links(text)
        if new!=text: p.write_text(new)
    for path in ('drugs/offline-manifest.json', 'guides/calc-offline-manifest.json',
                 'academy/schola-offline.json', 'paratus/paratus-offline.json',
                 'guides/cibus-offline-manifest.json'):
        refresh_offline(path)

if __name__ == '__main__':
    finalize()
    print('Care Loop icons, manifests and offline identity assets refreshed.')
