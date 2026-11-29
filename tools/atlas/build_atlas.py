"""Nephrology Visual Atlas: reading tools + the offline Atlas app (Dr. Rivero, Nov 29 2026). Idempotent.

Edit assets/atlas-app.js (behavior) and tools/atlas/atlas_extras.json (per plate: "In plain words" line, related
guide slugs; "dates": the month each plate was added). Then run:
    python3 tools/atlas/build_atlas.py          # (the sitemap workflow runs it on every push)
    python3 tools/atlas/build_atlas.py --check  # exit 1 if anything is stale

Writes
  assets/atlas-app.<hash>.js        atlas-app.js with the plate data and guide titles injected (old copies pruned)
  guides/nephrology-atlas.html      ATLAS-APP head block (manifest, Home Screen icon) and the script tag; nothing else
  guides/atlas.webmanifest          app "Atlas", scope /guides/nephrology-atlas
  guides/atlas-sw.js                service worker: the page network first (4 s) then the saved copy; plates saved first
  guides/atlas-offline.json         the page, every plate (.webp), scripts, styles, icons: [path, hash, bytes]
A plate with no date in the JSON gets the date its image was first committed (git), so new plates need no edit.
The plate data inside the page (TABS) is never touched here.
"""
import hashlib, json, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PAGE = ROOT / "guides" / "nephrology-atlas.html"
ASSETS = ROOT / "assets"
DATA = Path(__file__).with_name("atlas_extras.json")
CHECK = "--check" in sys.argv
ICONS = ["/images/app/atlas-180.png", "/images/app/atlas-192.png", "/images/app/atlas-512.png",
         "/images/app/atlas-maskable-192.png", "/images/app/atlas-maskable-512.png"]
HEAD = """<!-- ATLAS-APP -->
<link rel="manifest" href="/guides/atlas.webmanifest">
<link rel="apple-touch-icon" sizes="180x180" href="/images/app/atlas-180.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Imago">
<!-- /ATLAS-APP -->"""
changed = []


def write(p, data):
    data = data.encode("utf-8") if isinstance(data, str) else data
    if p.exists() and p.read_bytes() == data:
        return
    changed.append(str(p.relative_to(ROOT)))
    if not CHECK:
        p.write_bytes(data)


def guide_title(slug):
    f = ROOT / "guides" / (slug + ".html")
    if not f.is_file():
        sys.exit(f"build_atlas: no guide {slug}.html (fix tools/atlas/atlas_extras.json)")
    m = re.search(r"<title>(.*?)</title>", f.read_text(encoding="utf-8", errors="ignore"), re.S)
    t = re.sub(r"\s+", " ", m.group(1)).strip() if m else slug
    return re.sub(r"\s*[|·–—-]\s*(Renal Care Matters|W\.? ?Rivero.*|Dr\.? .*)$", "", t)


def first_commit(path):
    try:
        out = subprocess.run(["git", "log", "--diff-filter=A", "--format=%ad", "--date=short", "--", path],
                             cwd=ROOT, capture_output=True, text=True, timeout=60).stdout.split()
        return out[-1] if out else None
    except Exception:
        return None


def main():
    page = PAGE.read_text(encoding="utf-8")
    data = json.loads(DATA.read_text(encoding="utf-8"))
    items = dict(re.findall(r"\{\s*id:'([a-z]+\d+)'.*?webp:'([^']+)'", page))
    plates = {}
    for pid, x in data["plates"].items():
        if pid in items:
            plates[pid] = {"plain": x.get("plain", ""), "guides": [[g, guide_title(g)] for g in x.get("guides", [])]}
    dates = dict(data.get("dates", {}))
    for pid, webp in items.items():
        if not dates.get(pid):
            d = first_commit(webp.replace("../", ""))
            if d:
                dates[pid] = d
    dates = {k: v for k, v in dates.items() if k in items}
    missing = sorted(set(items) - set(plates))
    src = (ASSETS / "atlas-app.js").read_text(encoding="utf-8")
    blob = json.dumps({"plates": plates, "dates": dates}, ensure_ascii=False, separators=(",", ":"), sort_keys=True)
    js = src.replace("/*__ATLAS_DATA__*/ { plates: {}, dates: {} }", blob)
    if js == src:
        sys.exit("build_atlas: data marker not found in assets/atlas-app.js")
    h = hashlib.sha1(js.encode()).hexdigest()[:10]
    name = f"atlas-app.{h}.js"
    write(ASSETS / name, js)
    if not CHECK:
        for old in ASSETS.glob("atlas-app.*.js"):
            if old.name != name:
                old.unlink()
    # tag the page: head block + script (replacing older ones); swap the site-wide manifest / icon for the app's
    t = re.sub(r"\n?<!-- ATLAS-APP -->.*?<!-- /ATLAS-APP -->", "", page, flags=re.S)
    t = re.sub(r'\n?<link rel="manifest" href="/site\.webmanifest">', "", t)
    t = re.sub(r'\n?<link rel="apple-touch-icon"[^>]*href="/apple-touch-icon\.png">', "", t)
    t = t.replace("</head>", HEAD + "\n</head>", 1)
    t = re.sub(r'\n?<script src="/assets/atlas-app(?:\.[0-9a-f]{10})?\.js" defer></script>', "", t)
    i = t.rfind("</body>")
    t = t[:i] + f'<script src="/assets/{name}" defer></script>\n' + t[i:]
    write(PAGE, t)
    # offline list: the page, every plate picture (.webp; the .png is only a fallback for very old browsers),
    # the scripts and styles the page loads, the theme files and the app icons
    files = {}
    def add(p):
        f = ROOT / p.lstrip("/")
        if f.is_file():
            b = f.read_bytes(); files[p] = (hashlib.sha1(b).hexdigest()[:12], len(b))
    b = t.encode("utf-8"); files["/guides/nephrology-atlas"] = (hashlib.sha1(b).hexdigest()[:12], len(b))
    for w in sorted(set(items.values())):
        add("/" + w.replace("../", "").split("?")[0])  # ?v= cache-busting query: the file is the same path
    for ref in re.findall(r'(?:src|href)="([^"#?]+\.(?:js|css|jpg|png|svg|ico|webp))"', t):
        if ref.startswith(("http:", "https:", "//")):
            continue
        add("/" + ref.replace("../", "").lstrip("/"))
    files.pop(f"/assets/{name}", None); files[f"/assets/{name}"] = (h, len(js.encode()))
    for pat in ("theme-dim.*.css", "theme-epaper.*.css"):
        for f in ASSETS.glob(pat):
            add("/assets/" + f.name)
    for icon in ICONS:
        add(icon)
    doc = {"v": 1, "files": [[p, *files[p]] for p in sorted(files)], "all_bytes": sum(v[1] for v in files.values())}
    doc["h"] = hashlib.sha1(json.dumps(doc, sort_keys=True).encode()).hexdigest()[:12]
    write(ROOT / "guides" / "atlas-offline.json", json.dumps(doc, separators=(",", ":")))
    write(ROOT / "guides" / "atlas.webmanifest", json.dumps(MANIFEST, indent=1) + "\n")
    write(ROOT / "guides" / "atlas-sw.js", SW_JS.replace("__V__", hashlib.sha1(SW_JS.encode()).hexdigest()[:10]))
    print(f"atlas ({name}): {len(plates)} plates with extras, {len(dates)} dated, {len(files)} offline files, "
          f"{doc['all_bytes'] / 1e6:.1f} MB" + (f"; no extras yet for {missing}" if missing else ""))
    if CHECK and changed:
        print("stale:", ", ".join(changed)); sys.exit(1)


MANIFEST = {
    "id": "/guides/nephrology-atlas",
    "name": "Imago · Nephrology Visual Atlas",
    "short_name": "Imago",
    "description": "Imago: every plate of the Nephrology Visual Atlas, saved on your device for use without signal.",
    "start_url": "/guides/nephrology-atlas?source=atlas-app",
    "scope": "/guides/nephrology-atlas",
    "display": "standalone",
    "background_color": "#3b1f4a",
    "theme_color": "#3b1f4a",
    "icons": [
        {"src": "/images/app/atlas-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
        {"src": "/images/app/atlas-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
        {"src": "/images/app/atlas-maskable-192.png", "sizes": "192x192", "type": "image/png", "purpose": "maskable"},
        {"src": "/images/app/atlas-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
    ],
}

SW_JS = r"""/* Imago (Atlas app) service worker. Generated by tools/atlas/build_atlas.py: do not edit.
   The Atlas page: network first; after 4 s without an answer, or with no signal, the saved copy (Download the Atlas),
   else the copy last opened, else a short "not saved" page. Plates, scripts and styles: the saved copy first. */
var V = '__V__', SAVED = 'atlas-saved', RECENT = 'atlas-recent', MAN = '/guides/atlas-offline.json', PAGE = '/guides/nephrology-atlas';
self.addEventListener('install', function () { self.skipWaiting(); });
self.addEventListener('activate', function (e) { e.waitUntil(self.clients.claim()); });
function key(u) { var p = u.pathname; return (p === PAGE + '.html') ? PAGE : p; }
function offlinePage() {
  var body = '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
    + '<title>Not saved for offline use</title><style>body{font:17px/1.55 system-ui,-apple-system,"Segoe UI",Arial,sans-serif;margin:0;'
    + 'background:#3b1f4a;color:#fff;display:flex;min-height:100vh;align-items:center;justify-content:center;padding:24px;box-sizing:border-box}'
    + 'main{max-width:420px;text-align:center}h1{font-size:24px;margin:0 0 8px}a{display:inline-block;margin-top:14px;background:#fff;color:#3b1f4a;'
    + 'text-decoration:none;font-weight:700;padding:12px 20px;border-radius:12px}</style></head><body><main><h1>Imago is not saved yet</h1>'
    + '<p>You are offline, and Imago has not been downloaded on this device. When you have signal again, open the Atlas and tap <b>Download Imago</b>.</p>'
    + '<a href="/guides/nephrology-atlas">Try again</a></main></body></html>';
  return new Response(body, { headers: { 'Content-Type': 'text/html; charset=utf-8' } });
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
  if (u.pathname === '/guides/atlas-sw.js' || u.pathname === MAN || u.pathname.indexOf('/api/') === 0) return;
  var k = key(u);
  if (req.mode === 'navigate') {
    if (k !== PAGE) return;
    e.respondWith(new Promise(function (resolve) {
      var done = false;
      function finish(r) { if (!done) { done = true; resolve(r); } }
      function fallback(failed) {
        if (done) return;
        saved(k).then(function (r) { if (r) finish(r); else if (failed) finish(offlinePage()); })
          .catch(function () { if (failed) finish(offlinePage()); });
      }
      fetch(req).then(function (r) {
        if (r && r.ok && r.type === 'basic') { var c = r.clone(); caches.open(RECENT).then(function (x) { return x.put(k, c); }).catch(function () {}); }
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
    return c.match(k).then(function (hit) { return hit || fetch(req); });
  }));
});
"""

if __name__ == "__main__":
    main()
