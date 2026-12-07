"""Paratus: Emergency Readiness as its own installable, offline web app (Nov 28 2026). Idempotent.

Separate from Schola: a browser allows one offline app (service worker) per address, and Schola owns /academy/,
so Paratus lives at /paratus/ with copies of the emergency pages made from the generated academy pages on every run.
Copies keep the academy page's canonical (pointing to the original) and are noindex, so search engines see one page.

Includes: Emergency Readiness (also /paratus/ itself), the Emergency Quick Cards, every Resuscitation Lab and
Disaster Preparedness page (modules, pretest, final exam, trainer, Megacode Practice Lab, Disaster Drills), the two
practice tools they link to (TOOLS) and every figure, script, style and PDF those pages use. The second display of the
Megacode Practice Lab (?display=1) is the same page, so it is saved too.

Writes
  paratus/*.html                   copies (SCHOLA-HEAD / CALC-APP block -> PARATUS-HEAD, schola.js, academy search and
                                   calc-app.js removed, assets/paratus.<hash>.js added, links outside Paratus -> /academy/ or /guides/)
  paratus/paratus.webmanifest      app "Paratus", scope /paratus/
  paratus/paratus-sw.js            service worker: pages network first (4 s) then the saved copy; assets saved copy first
  paratus/paratus-offline.json     every file: [path, content hash, bytes], plus large->small figure map
  assets/paratus.<hash>.js         fingerprinted copy of assets/paratus.js (old copies pruned)

    python3 tools/academy/build_paratus.py          # after every academy publish (publish_academy.py and CI run it)
    python3 tools/academy/build_paratus.py --report  # sizes only
"""

# Shared fingerprint retention (also supports direct script execution).
import sys as _retention_sys
from pathlib import Path as _RetentionPath
_retention_sys.path.insert(0, str(_RetentionPath(__file__).resolve().parents[2]))
from tools.asset_retention import prune_asset
import hashlib, importlib.util, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ACADEMY, GUIDES, OUT, ASSETS = ROOT / "academy", ROOT / "guides", ROOT / "paratus", ROOT / "assets"
BASE = "https://renalcarematters.com/paratus/"
REPORT = "--report" in sys.argv

_spec = importlib.util.spec_from_file_location("build_schola", Path(__file__).with_name("build_schola.py"))
BS = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(BS)

PAGE_RE = re.compile(r"^(emergency-readiness|emergency-cards|resuscitation-lab(-.+)?|disaster-preparedness(-.+)?)\.html$")
TOOLS = ["calc-resuscitation-lab-toolkit.html", "calc-dialysis-continuity-planner.html"]
# Find Kidney Care (Dec 2 2026, Dr. Rivero: offline through Paratus, not an app of its own): the page is copied in as
# paratus/kidney-care.html with its script, styles and clinic data, so search, the list, call and copy work with no
# signal. The map library and basemap are loaded by the script only when online and are not saved.
LOCATOR = ROOT / "kidney-care" / "map" / "index.html"
LOCATOR_NAME = "kidney-care.html"
LOCATOR_DATA_RE = re.compile(r"/kidney-care/data/fdc\.[0-9a-f]{10}\.json")
LOCATOR_HREF_RE = re.compile(r'(<a\b[^>]*?\bhref=")(?:https://renalcarematters\.com)?/kidney-care/?(\?c=[0-9a-f]+)?(#[^"]*)?(")')
# Canonical opaque icons already fit the maskable safe circle.
ICONS = [f"/brand/care-loop-v2/apps/paratus-{size}.png" for size in (180, 192, 512)]

HEAD = """<!-- PARATUS-HEAD -->
<link rel="manifest" href="/paratus/paratus.webmanifest">
<link rel="apple-touch-icon" sizes="180x180" href="/brand/care-loop-v2/apps/paratus-180.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Paratus">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="robots" content="noindex">
<!-- /PARATUS-HEAD -->"""
STRIP = [re.compile(r"\n?<!-- SCHOLA-HEAD -->.*?<!-- /SCHOLA-HEAD -->", re.S),
         re.compile(r"\n?<!-- CALC-APP-START -->.*?<!-- CALC-APP-END -->", re.S),
         re.compile(r'\n?<meta name="robots"[^>]*>', re.I),
         re.compile(r'\n?<link rel="(?:manifest|apple-touch-icon)"[^>]*>', re.I),
         re.compile(r'\n?<script src="[^"]*assets/(?:schola|academy-search|paratus)(?:\.[0-9a-f]{10})?\.js" defer></script>'),
         re.compile(r'\n?<script src="[^"]*assets/calc-app\.js[^"]*" defer></script>')]
HREF_RE = re.compile(r'(\bhref=")([^"]+)(")')


def pages():
    names = sorted(p.name for p in ACADEMY.glob("*.html") if PAGE_RE.match(p.name) and not re.search(r" \d+\.html$|-draft\.html$", p.name))
    return names, [t for t in TOOLS if (GUIDES / t).is_file()]


def fingerprint():
    src = ASSETS / "paratus.js"
    b = src.read_bytes(); h = hashlib.sha1(b).hexdigest()[:10]
    name = f"paratus.{h}.js"
    for old in ASSETS.glob("paratus.*.js"):
        if old.name != name:
            prune_asset(old)
    (ASSETS / name).write_bytes(b)
    return name


def rewrite(text, included, js, src="academy"):
    for r in STRIP:
        text = r.sub("", text)
    text = text.replace("</head>", HEAD + "\n</head>", 1)

    def link(m):
        url = m.group(2)
        if url.startswith(("http:", "https:", "mailto:", "tel:", "#", "/", "javascript:", "data:", "?")):
            return m.group(0)
        path, _, frag = url.partition("#")
        frag = "#" + frag if frag else ""
        path, q, query = path.partition("?")
        query = q + query
        home = "../" + src + "/"   # tool pages come from guides/, everything else from academy/ (Dec 7 2026 fix)
        if path in ("index.html", "./", "./index.html"):
            return m.group(1) + home + query + frag + m.group(3)
        bare = re.fullmatch(r"([a-z0-9-]+)(\.html)?", path)   # clean links (no .html) too, Dec 7 2026
        if bare:
            name = bare.group(1) + ".html"
            return m.group(1) + (path if name in included else home + path) + query + frag + m.group(3)
        g = re.fullmatch(r"\.\./guides/([a-z0-9-]+)(\.html)?", path)
        if g and g.group(1) + ".html" in included:
            return m.group(1) + g.group(1) + (g.group(2) or "") + query + frag + m.group(3)
        return m.group(0)
    text = HREF_RE.sub(link, text)
    if LOCATOR_NAME in included:   # links to Find Kidney Care stay inside Paratus, so they open offline
        text = LOCATOR_HREF_RE.sub(lambda m: m.group(1) + LOCATOR_NAME + (m.group(2) or "") + (m.group(3) or "") + m.group(4), text)
    i = text.rfind("</body>")
    return text[:i] + f'<script src="../assets/{js}" defer></script>\n' + text[i:]


def refresh_finder_only():
    """Refresh Finder and its manifest entries without rebuilding unrelated Academy pages."""
    from build_theme_dim import refresh_dimg
    manifest = OUT / "paratus-offline.json"
    doc = json.loads(manifest.read_text())
    included = {p.name for p in OUT.glob("*.html")}
    text = refresh_dimg(OUT / LOCATOR_NAME, rewrite(LOCATOR.read_text(), included, fingerprint()))
    (OUT / LOCATOR_NAME).write_text(text)
    files = {row[0]: row[1:] for row in doc["files"]}
    data = text.encode()
    files["/paratus/kidney-care"] = [hashlib.sha1(data).hexdigest()[:12], len(data)]
    for key in list(files):
        if re.fullmatch(r"/assets/locator\.[0-9a-f]{10}\.css", key):
            del files[key]
    for resource in BS.resources(text, BASE + LOCATOR_NAME, {}):
        if not resource.startswith("/paratus/"):
            facts = BS.facts(resource)
            if facts is not None:
                files[resource] = list(facts)
    doc["files"] = [[key, *files[key]] for key in sorted(files)]
    doc["all_bytes"] = sum(row[2] for row in doc["files"])
    doc.pop("h", None)
    doc["h"] = hashlib.sha1(json.dumps(doc, sort_keys=True).encode()).hexdigest()[:12]
    manifest.write_text(json.dumps(doc, separators=(",", ":")))
    print("paratus: refreshed offline Finder and its asset manifest")


def main():
    if "--finder-only" in sys.argv:
        refresh_finder_only()
        return
    names, tools = pages()
    included = set(names) | set(tools) | {"index.html"} | ({LOCATOR_NAME} if LOCATOR.is_file() else set())
    js = fingerprint() if not REPORT else "paratus.js"
    copies = {}
    for n in names:
        copies[n] = rewrite((ACADEMY / n).read_text(encoding="utf-8"), included, js)
    if LOCATOR.is_file():
        copies[LOCATOR_NAME] = rewrite(LOCATOR.read_text(encoding="utf-8"), included, js)
    if str(ROOT) not in sys.path:
        sys.path.insert(0, str(ROOT))
    from build_calc_app import patch_ui, ui_assets
    ui = ui_assets()
    for t in tools:
        copies[t] = patch_ui(rewrite((GUIDES / t).read_text(encoding="utf-8"), included, js, src="guides"), ui)
    copies["index.html"] = copies["emergency-readiness.html"]
    # The copies drop the Schola and search scripts, so the Dim ids copied from the Academy page's theme bootstrap no
    # longer match; give each copy its own ids, as patch_theme_modes.py would (Dec 5 2026 drift fix: before, this
    # script and patch_theme_modes.py rewrote all 41 Paratus pages back and forth on every run).
    from build_theme_dim import refresh_dimg
    copies = {n: refresh_dimg(OUT / n, text) for n, text in copies.items()}

    small, files, missing = {}, {}, set()

    def add(p):
        if p in files:
            return True
        f = BS.facts(p)
        if f is None:
            missing.add(p); return False
        files[p] = f; return True

    for n, text in copies.items():
        key = "/paratus/" if n == "index.html" else "/paratus/" + n[:-5]
        b = text.encode("utf-8"); files[key] = (hashlib.sha1(b).hexdigest()[:12], len(b))
        for r in BS.resources(text, BASE + n, small):
            if not r.startswith("/paratus/"):
                add(r)
        for pdf in re.findall(r'href="(\.\./downloads/[^"#]+\.pdf)"', text):
            add(BS.site_path(pdf, BASE + n))
        for data in LOCATOR_DATA_RE.findall(text):   # the locator's clinic data (fetched by its script)
            add(data)
    for icon in ICONS:
        add(icon)
    small = {k: v for k, v in small.items() if v in files and k != v}
    ordered = sorted(files)
    doc = {"v": 1, "files": [[p, files[p][0], files[p][1]] for p in ordered], "small": small,
           "all_bytes": sum(b for _, b in files.values())}
    doc["h"] = hashlib.sha1(json.dumps(doc, sort_keys=True).encode()).hexdigest()[:12]
    if REPORT:
        print(f"paratus: {len(copies)} pages, {len(files)} files, {doc['all_bytes'] / 1e6:.1f} MB; missing {sorted(missing)[:5]}")
        return
    OUT.mkdir(exist_ok=True)
    keep = set(copies) | {"paratus.webmanifest", "paratus-sw.js", "paratus-offline.json"}
    for old in OUT.glob("*.html"):
        if old.name not in keep:
            old.unlink()
    for n, text in copies.items():
        f = OUT / n
        if not f.exists() or f.read_text(encoding="utf-8") != text:
            f.write_text(text, encoding="utf-8")
    # the Academy's own emergency pages carry the Paratus drawer too (download there; install in /paratus/)
    for n in names:
        f = ACADEMY / n; t = f.read_text(encoding="utf-8")
        pattern = r'<script src="/assets/paratus(?:\.[0-9a-f]{10})?\.js" defer></script>'
        tag = f'<script src="/assets/{js}" defer></script>'
        if re.search(pattern, t):
            u = re.sub(pattern, lambda _m: tag, t)
        else:
            i = t.rfind("</body>"); u = t[:i] + tag + "\n" + t[i:]
        if u != t:
            f.write_text(u, encoding="utf-8")
    (OUT / "paratus-offline.json").write_text(json.dumps(doc, separators=(",", ":")), encoding="utf-8")
    from tools.brand.identity import manifest_text, refresh_worker   # as identity.py leaves them (Dec 5 2026 drift fix)
    (OUT / "paratus.webmanifest").write_text(manifest_text(MANIFEST, "paratus"), encoding="utf-8")
    (OUT / "paratus-sw.js").write_text(refresh_worker(SW_JS.replace("__V__", hashlib.sha1(SW_JS.encode()).hexdigest()[:10]), 'paratus'), encoding="utf-8")
    print(f"paratus ({js}): {len(copies)} pages, {len(files)} files, {doc['all_bytes'] / 1e6:.1f} MB"
          + (f"; {len(missing)} referenced files not found: {sorted(missing)[:5]}" if missing else ""))


MANIFEST = {
    "id": "/paratus/",
    "name": "Paratus · Emergency Readiness",
    "short_name": "Paratus",
    "description": "Emergency quick cards, the Dialysis Team Resuscitation Lab, Disaster Preparedness, the practice labs and the Find Kidney Care clinic list, saved for use without signal.",
    "start_url": "/paratus/?source=paratus",
    "scope": "/paratus/",
    "display": "standalone",
    "background_color": "#B44C37",
    "theme_color": "#B44C37",
    "icons": [
        {"src": "/brand/care-loop-v2/apps/paratus-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
        {"src": "/brand/care-loop-v2/apps/paratus-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
        {"src": "/brand/care-loop-v2/apps/paratus-192.png", "sizes": "192x192", "type": "image/png", "purpose": "maskable"},
        {"src": "/brand/care-loop-v2/apps/paratus-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
    ],
}

SW_JS = r"""/* Paratus service worker (Emergency Readiness app). Generated by tools/academy/build_paratus.py: do not edit.
   Pages under /paratus/: network first; after 4 s without an answer, or with no signal, the saved copy (Download
   Paratus), else a recently opened copy, else a short "not saved" page. Query strings (the ?display=1 second display)
   use the same saved page. Figures, scripts and styles: the saved copy first, else the network; with no signal a large
   figure falls back to the small copy that was saved. */
var V = '__V__', SAVED = 'paratus-saved', RECENT = 'paratus-recent', MAN = '/paratus/paratus-offline.json';
self.addEventListener('install', function () { self.skipWaiting(); });
self.addEventListener('activate', function (e) { e.waitUntil(self.clients.claim()); });
function key(u) {
  var p = u.pathname;
  if (p === '/paratus' || p === '/paratus/index' || p === '/paratus/index.html') return '/paratus/';
  if (p.indexOf('/paratus/') === 0) p = p.replace(/\.html$/, '');
  return p;
}
var small = null;
function smallMap() {
  if (small) return Promise.resolve(small);
  return caches.open(SAVED).then(function (c) { return c.match(MAN); })
    .then(function (r) { return r ? r.json() : {}; })
    .then(function (m) { small = (m && m.small) || {}; return small; })
    .catch(function () { small = {}; return small; });
}
self.addEventListener('message', function (e) { if (e.data === 'paratus-refresh') small = null; });
function offlinePage() {
  var body = '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
    + '<title>Not saved for offline use</title><style>body{font:17px/1.55 system-ui,-apple-system,"Segoe UI",Arial,sans-serif;margin:0;'
    + 'background:#7f1d1d;color:#fff;display:flex;min-height:100vh;align-items:center;justify-content:center;padding:24px;box-sizing:border-box}'
    + 'main{max-width:420px;text-align:center}h1{font-size:24px;margin:0 0 8px}p{opacity:.92}a{display:inline-block;margin-top:14px;'
    + 'background:#fff;color:#7f1d1d;text-decoration:none;font-weight:700;padding:12px 20px;border-radius:12px}</style></head><body><main>'
    + '<h1>This page is not saved yet</h1><p>You are offline, and Paratus has not been downloaded on this device. '
    + 'When you have signal again, open Paratus and tap <b>Download Paratus</b>.</p><a href="/paratus/">Open Paratus</a></main></body></html>';
  return new Response(body, { headers: { 'Content-Type': 'text/html; charset=utf-8' } });
}
function remember(k, resp) {
  caches.open(RECENT).then(function (c) {
    return c.put(k, resp).then(function () { return c.keys(); }).then(function (ks) {
      for (var i = 0; i < ks.length - 40; i++) c.delete(ks[i]);
    });
  }).catch(function () {});
}
function saved(k) {
  return caches.open(SAVED).then(function (c) { return c.match(k); }).then(function (r) {
    return r || caches.open(RECENT).then(function (c) { return c.match(k); });
  });
}
self.addEventListener('fetch', function (e) {
  var req = e.request;
  if (req.method !== 'GET') return;
  var u = new URL(req.url);
  if (u.origin !== self.location.origin) return;
  if (u.pathname === '/paratus/paratus-sw.js' || u.pathname === MAN || u.pathname.indexOf('/api/') === 0) return;
  var k = key(u);
  if (req.mode === 'navigate' || (req.destination === 'iframe' && k.indexOf('/paratus/') === 0)) {
    if (k.indexOf('/paratus/') !== 0) return;
    e.respondWith(new Promise(function (resolve) {
      var done = false;
      function finish(r) { if (!done) { done = true; resolve(r); } }
      function fallback(failed) {
        if (done) return;
        saved(k).then(function (r) { if (r) finish(r); else if (failed) finish(offlinePage()); })
          .catch(function () { if (failed) finish(offlinePage()); });
      }
      fetch(req).then(function (r) {
        if (r && r.ok && r.type === 'basic') remember(k, r.clone());
        finish(r);
      }).catch(function () { fallback(true); });
      setTimeout(function () { fallback(false); }, 4000);
    }));
    return;
  }
  if (req.cache === 'no-cache' || req.cache === 'reload' || req.cache === 'no-store') {
    e.respondWith(fetch(req).catch(function () {
      return caches.open(SAVED).then(function (c) { return c.match(k); }).then(function (r) { return r || Response.error(); });
    }));
    return;
  }
  e.respondWith(caches.open(SAVED).then(function (c) {
    return c.match(k).then(function (hit) {
      if (hit) return hit;
      return fetch(req).catch(function () {
        return smallMap().then(function (m) { return m[k] ? c.match(m[k]) : null; })
          .then(function (r) { return r || Response.error(); });
      });
    });
  }));
});
"""

if __name__ == "__main__":
    main()
