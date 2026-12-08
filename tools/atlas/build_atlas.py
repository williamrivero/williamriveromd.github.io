"""Nephrology Visual Atlas: reading tools + the offline Atlas app (Dr. Rivero, Nov 29 2026). Idempotent.

Edit assets/atlas-app.js (behavior) and tools/atlas/atlas_extras.json (per plate: "In plain words" line, related
guide slugs; "dates": the month each plate was added). Landmark-trial citations (APA 7, PubMed-verified) live in
tools/atlas/atlas_trial_refs.json ("refs" by key, "plates" = plate id -> keys); they replace the generic Sources line. Then run:
    python3 tools/atlas/build_atlas.py          # (the sitemap workflow runs it on every push)
    python3 tools/atlas/build_atlas.py --check  # exit 1 if anything is stale

Writes
  assets/atlas-app.<hash>.js        atlas-app.js with the plate data and guide titles injected (old copies pruned)
  guides/nephrology-atlas-illustrations.html  ATLAS-APP head block (manifest, Home Screen icon) and the script tag; nothing else
  guides/atlas.webmanifest          app "Atlas", scope /guides/nephrology-atlas
  guides/atlas-sw.js                service worker: the page network first (4 s) then the saved copy; plates saved first
  guides/atlas-offline.json         the page, every plate (.webp), scripts, styles, icons: [path, hash, bytes]
A plate with no date in the JSON gets the date its image was first committed (git), so new plates need no edit.
The plate data inside the page (TABS) is never touched here.
"""

# Shared fingerprint retention (also supports direct script execution).
import sys as _retention_sys
from pathlib import Path as _RetentionPath
_retention_sys.path.insert(0, str(_RetentionPath(__file__).resolve().parents[2]))
from tools.asset_retention import prune_asset
import hashlib, json, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PAGE = ROOT / "guides" / "nephrology-atlas-illustrations.html"   # the Illustrations section (was nephrology-atlas.html until Nov 30 2026)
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
<style id="atlas-landing-css">__LANDCSS__</style>
<!-- /ATLAS-APP -->"""
changed = []


def write(p, data):
    if p.suffix == ".html":
        # Icon links as tools/brand/identity.py leaves them, so it has nothing to rewrite after this script (before,
        # atlas/index.html went back to the legacy /favicon.ico links on every run; Dec 5 2026 drift fix).
        from tools.brand.identity import version_identity_links
        data = version_identity_links(data.decode("utf-8") if isinstance(data, bytes) else data)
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


# ── Landing: hero stats, "Explore by category" tiles and "Recently added" strip (static HTML, no layout shift) ──
TILE = {"anatomy": "a2", "conditions": "c10", "algorithms": "al1", "procedures": "p1", "landmarks": "lm1"}
DESC = {"anatomy": "Gross anatomy, nephron, urogenital tract, imaging",
        "physiology": "Tubular transport, hormones, minerals, measurement",
        "conditions": "Glomerular disease, AKI, CKD, stones, transplant",
        "body": "Heart, diabetes, liver, blood, brain, infections",
        "algorithms": "Risk maps, electrolytes, diagnosis, AKI and dialysis",
        "procedures": "Biopsy, dialysis access, dialysis, transplant",
        "landmarks": "Visual abstracts of the trials that changed practice",
        "resuscitation": "BLS, ACLS, PALS and emergencies on dialysis",
        "embryology": "How the kidney and urinary tract develop"}
COLOR = {"anatomy": "#0f7c84", "physiology": "#2563a8", "conditions": "#b4235a", "body": "#7c3aed",
         "algorithms": "#c55a11", "procedures": "#1f3864", "landmarks": "#92710a", "resuscitation": "#b91c1c",
         "embryology": "#2e6b3e"}
THUMBS = ROOT / "images" / "atlas-thumbs"
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
          "November", "December"]


def esc(x):
    return (x.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;"))


def parse_tabs(page):
    s = page.index("const TABS = {"); e = page.index("\n};", s); body = page[s:e]
    tabs = []
    marks = [(m.start(), m.group(1)) for m in re.finditer(r"\n  (\w+): \{", body)]
    for i, (pos, key) in enumerate(marks):
        seg = body[pos:marks[i + 1][0] if i + 1 < len(marks) else len(body)]
        its = [{"id": m.group(1), "num": m.group(2), "title": m.group(3).replace("\\'", "'").replace("\\\\", "\\"),
                "webp": m.group(4)}
               for m in re.finditer(r"\{ id:'([a-z]+\d+)', num:'([^']*)', title:'((?:[^'\\]|\\.)*)', webp:'([^']+)'", seg)]
        tabs.append((key, its))
    labels = dict(re.findall(r"switchTab\('(\w+)',this\)[^>]*>\s*<svg.*?</svg>\s*(.*?)\s*<span class=\"tab-count\"", page, re.S))
    return tabs, {k: v.replace("&amp;", "&") for k, v in labels.items()}


def thumb(webp):
    """480 x 270 cover crop (top-anchored, so a portrait plate shows its title), named by the source's hash."""
    src = ROOT / webp.replace("../", "").split("?")[0]
    b = src.read_bytes(); hh = hashlib.sha1(b).hexdigest()[:8]
    out = THUMBS / f"{src.stem}.{hh}.webp"
    if not out.exists():
        changed.append(str(out.relative_to(ROOT)))
        if not CHECK:
            from PIL import Image
            THUMBS.mkdir(parents=True, exist_ok=True)
            im = Image.open(src).convert("RGB"); W, H = 480, 270
            r = max(W / im.width, H / im.height); im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
            x = (im.width - W) // 2; im = im.crop((x, 0, x + W, H))
            im.save(out, "WEBP", quality=78, method=6)
            for old in THUMBS.glob(f"{src.stem}.*.webp"):
                if old != out and re.fullmatch(re.escape(src.stem) + r"\.[0-9a-f]{8}\.webp", old.name):
                    prune_asset(old)
    return f"/images/atlas-thumbs/{out.name}"


def landing(page, dates):
    tabs, labels = parse_tabs(page)
    src3d = ROOT / "assets" / "atlas-3d.src.js"
    n3d = len(re.findall(r"^\s*id: '[a-z0-9-]+', set:", src3d.read_text(encoding="utf-8"), re.M)) if src3d.exists() else 0
    total = sum(len(i) for _, i in tabs)
    newest = max(dates.values()) if dates else ""
    ym = newest[:7]
    month = f"{MONTHS[int(ym[5:7]) - 1]} {ym[:4]}" if ym else ""
    n_new = sum(1 for d in dates.values() if d.startswith(ym)) if ym else 0

    cats = []
    for key, its in tabs:
        if not its:
            continue
        rep = next((i for i in its if i["id"] == TILE.get(key)), its[0])
        cats.append(f'<button type="button" class="al-cat" data-tab="{key}" style="--c:{COLOR.get(key, "#1f3864")}">'
                    f'<img src="{thumb(rep["webp"])}" alt="" width="240" height="135" loading="lazy" decoding="async">'
                    f'<span class="al-cat-b"><span class="al-cat-t">{esc(labels.get(key, key.title()))}</span>'
                    f'<span class="al-cat-d">{esc(DESC.get(key, ""))}</span></span>'
                    f'<span class="al-cat-n">{len(its)}</span></button>')
    order = []
    for key, its in tabs:
        for k, i in enumerate(its):
            order.append((dates.get(i["id"], ""), key, k, i))
    order.sort(key=lambda x: (x[0], x[2]), reverse=True)
    recent = []
    for d, key, _, i in order[:12]:
        recent.append(f'<a class="al-rc" href="#{i["id"]}" style="--c:{COLOR.get(key, "#1f3864")}">'
                      f'<img src="{thumb(i["webp"])}" alt="" width="240" height="135" loading="lazy" decoding="async">'
                      f'<span class="al-rc-k">{esc(labels.get(key, key))}</span>'
                      f'<span class="al-rc-t">{esc(i["title"])}</span></a>')
    banner = (f'<a class="al-3d" href="nephrology-atlas-3d.html"><span class="al-3d-k">New</span>'
               f'<span class="al-3d-t">Turn it in 3D</span><span class="al-3d-d">{n3d} interactive models: kidney, nephron, '
               'glomerulus, dialysis access and devices. Explore, then quiz yourself.</span><span class="al-3d-go">Open 3D models ›</span></a>'
               if n3d else '')
    try:
        sys.path.insert(0, str(Path(__file__).parent)); from radiology_cases import CASES as RX
        nrx = len(RX) if (ROOT / "guides" / "nephrology-atlas-radiology.html").exists() else 0
    except Exception:
        nrx = 0
    if nrx:
        banner += (f'<a class="al-3d al-rx" href="nephrology-atlas-radiology.html"><span class="al-3d-k">New</span>'
                   f'<span class="al-3d-t">Radiology cases</span><span class="al-3d-d">{nrx} real kidney images: ultrasound, CT and '
                   'plain films, with markers, findings and a quiz.</span><span class="al-3d-go">Read the images ›</span></a>')
    try:
        from pathology_cases import CASES as PX
        npx = len(PX) if (ROOT / "guides" / "nephrology-atlas-pathology.html").exists() else 0
    except Exception:
        npx = 0
    if npx:
        banner += (f'<a class="al-3d al-px" href="nephrology-atlas-pathology.html"><span class="al-3d-k">New</span>'
                   f'<span class="al-3d-t">Kidney biopsy cases</span><span class="al-3d-d">{npx} real biopsy images: light microscopy, '
                   'immunostains, immunofluorescence and electron microscopy, with markers and a quiz.</span>'
                   '<span class="al-3d-go">Read the slides ›</span></a>')
    try:
        from video_cases import CASES as VA
        nva = sum(1 for c in VA if c.get("clips")) if (ROOT / "guides" / "nephrology-atlas-videos.html").exists() else 0
    except Exception:
        nva = 0
    if nva:
        banner += (f'<a class="al-3d al-va" href="nephrology-atlas-videos.html"><span class="al-3d-k">New</span>'
                   f'<span class="al-3d-t">Video lessons</span><span class="al-3d-d">{nva} openly licensed kidney videos, each with '
                   'questions to ask while you watch, our teaching points and what has changed since it was made.</span>'
                   '<span class="al-3d-go">Watch and learn ›</span></a>')
    extra = ''.join(f'<a class="stat-pill al-stat-link" href="{h}"><div class="stat-num">{n}</div><div class="stat-label">{l}</div></a>'
                    for n, l, h in ((n3d, "3D models", "nephrology-atlas-3d.html"), (nrx, "Radiology cases", "nephrology-atlas-radiology.html"),
                                    (npx, "Biopsy cases", "nephrology-atlas-pathology.html"),
                                    (nva, "Video lessons", "nephrology-atlas-videos.html")) if n)
    stats = ('<div class="header-stats al-stats">'
             f'<div class="stat-pill"><div class="stat-num">{total}</div><div class="stat-label">Illustrations</div></div>'
             f'<div class="stat-pill"><div class="stat-num">{len(tabs)}</div><div class="stat-label">Categories</div></div>'
             f'<div class="stat-pill"><div class="stat-num">{n_new}</div><div class="stat-label">New in {MONTHS[int(ym[5:7]) - 1][:3] if ym else ""}</div></div>'
             '</div>')   # other-section counts live on /atlas/ (Nov 30 2026)
    land = ('<!-- ATLAS-LANDING -->\n<section class="al-land" aria-label="Explore the Atlas"><div class="al-wrap">'
            f'<div class="al-h"><h2>Explore by category</h2><span>{len(cats)} categories · {total} illustrations</span></div>'
            f'<div class="al-cats">{"".join(cats)}</div>'
            # the four other sections are introduced on the Atlas landing page /atlas/ (Nov 30 2026), not here
            f'<div class="al-h"><h2>Recently added</h2><span>{n_new} new in {month}</span></div>'
            f'<div class="al-recent">{"".join(recent)}</div>'
            '</div></section>\n<!-- /ATLAS-LANDING -->')
    return stats, land, (total, len(tabs), n3d, nrx, npx, nva)



SITE = "https://renalcarematters.com"


def seo(t, cnt):
    """Current counts in the description tags, a canonical link, and an ImageGallery (JSON-LD) naming every plate
    with its own alt text, link, credit and license, so search engines can index the plates the page draws in JS."""
    total, ntab, n3d, nrx, npx, nva = cnt
    parts = [x for x in (f"{n3d} 3D models" if n3d else "", f"{nrx} radiology cases" if nrx else "",
                         f"{npx} kidney biopsy cases" if npx else "", f"{nva} video lessons" if nva else "") if x]
    extra = (", ".join(parts[:-1]) + " and " + parts[-1]) if len(parts) > 1 else "".join(parts)
    desc = (f"Nephrology Visual Atlas: {total} illustrated plates in {ntab} categories (anatomy, physiology, pathology, "
            f"algorithms, interventions, landmark trials, emergencies and embryology), each with teaching points"
            + (f", plus {extra}" if extra else "") + ".")
    for pat in (r'(<meta name="description" content=")[^"]*(">)', r'(<meta property="og:description" content=")[^"]*(">)',
                r'(<meta name="twitter:description" content=")[^"]*(">)'):
        t = re.sub(pat, lambda m: m.group(1) + esc(desc) + m.group(2), t, count=1)
    if 'rel="canonical"' not in t:
        t = t.replace('<meta name="robots"', f'<link rel="canonical" href="{SITE}/guides/nephrology-atlas-illustrations">\n<meta name="robots"', 1)
    items = []
    for m in re.finditer(r"\{ id:'([a-z]+\d+)', num:'([^']*)', title:'((?:[^'\\]|\\.)*)', webp:'([^']+)'.*?alt:'((?:[^'\\]|\\.)*)'", t):
        pid, num, title, webp, alt = m.groups()
        un = lambda x: x.replace("\\'", "'").replace("\\\\", "\\")
        items.append({"@type": "ImageObject", "name": f"Plate {num}: {un(title)}", "description": un(alt),
                      "contentUrl": SITE + "/" + webp.replace("../", "").split("?")[0], "url": f"{SITE}/guides/nephrology-atlas-illustrations#{pid}",
                      "creditText": "renalcarematters.com", "copyrightNotice": "© 2026 renalcarematters.com",
                      "creator": {"@type": "Organization", "name": "Renal Care Matters", "url": SITE + "/"},
                      "license": SITE + "/terms", "acquireLicensePage": SITE + "/terms"})
    ld = {"@context": "https://schema.org", "@type": "ImageGallery", "name": "Nephrology Visual Atlas: Illustrations",
          "url": f"{SITE}/guides/nephrology-atlas-illustrations", "description": desc, "numberOfItems": len(items), "image": items}
    block = ('<!-- ATLAS-LD -->\n<script type="application/ld+json" id="atlas-ld">'
             + json.dumps(ld, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + '</script>\n<!-- /ATLAS-LD -->\n')
    t = re.sub(r"<!-- ATLAS-LD -->.*?<!-- /ATLAS-LD -->\n?", "", t, flags=re.S)
    i = t.rfind("</body>")
    return t[:i] + block + t[i:]

def main():
    sys.path.insert(0, str(Path(__file__).parent))
    import atlas_subhero  # shared subsection hero; the 3D page is hand-written, so its hero is kept current here
    if atlas_subhero.apply_3d(write=not CHECK):
        changed.append("guides/nephrology-atlas-3d.html")
    page = PAGE.read_text(encoding="utf-8")
    data = json.loads(DATA.read_text(encoding="utf-8"))
    items = dict(re.findall(r"\{\s*id:'([a-z]+\d+)'.*?webp:'([^']+)'", page))
    plates = {}
    for pid, x in data["plates"].items():
        if pid in items:
            plates[pid] = {"plain": x.get("plain", ""), "guides": [[g, guide_title(g)] for g in x.get("guides", [])]}
    tr = json.loads((Path(__file__).with_name("atlas_trial_refs.json")).read_text(encoding="utf-8"))
    for pid, keys in tr["plates"].items():
        if pid not in plates:
            sys.exit(f"build_atlas: trial refs for unknown plate {pid}")
        bad = [k for k in keys if k not in tr["refs"]]
        if bad:
            sys.exit(f"build_atlas: unknown reference key(s) {bad} for {pid} (tools/atlas/atlas_trial_refs.json)")
        plates[pid]["refs"] = [tr["refs"][k] for k in keys]
    sys.path.insert(0, str(Path(__file__).parent))
    from radiology_cases import CASES as RXC
    from pathology_cases import CASES as PXC
    rxt = {c["id"]: c["title"] for c in RXC}; pxt = {c["id"]: c["title"] for c in PXC}
    xl = json.loads((Path(__file__).with_name("atlas_crosslinks.json")).read_text(encoding="utf-8"))["plates"]
    for pid, d in xl.items():
        if pid not in plates:
            sys.exit(f"build_atlas: crosslinks for unknown plate {pid}")
        for kind, names, folder in (("rx", rxt, "atlas-radiology"), ("px", pxt, "atlas-pathology")):
            ids = d.get(kind, [])
            bad = [i for i in ids if i not in names]
            if bad:
                sys.exit(f"build_atlas: unknown {kind} case(s) {bad} for {pid} (tools/atlas/atlas_crosslinks.json)")
            if ids:
                plates[pid][kind] = [[i, names[i], f"/images/{folder}/{i}-thumb.webp"] for i in ids]
    # answer-free quiz copies of numbered-key plates (images/<stem>-quiz.webp/.png; labels erased, markers kept)
    for pid, webp in items.items():
        stem = webp.replace("../", "").split("?")[0].rsplit(".", 1)[0]
        if pid in plates and (ROOT / f"{stem}-quiz.webp").is_file():
            plates[pid]["quiz"] = [f"/{stem}-quiz.webp", f"/{stem}-quiz.png"]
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
                prune_asset(old)
    # shared Atlas tools (appearance button, on-screen pointer, small-screen drawers): fingerprinted, on all four pages
    tsrc = (ASSETS / "atlas-tools.js").read_text(encoding="utf-8")
    tname = f"atlas-tools.{hashlib.sha1(tsrc.encode()).hexdigest()[:10]}.js"
    write(ASSETS / tname, tsrc)
    if not CHECK:
        for old in ASSETS.glob("atlas-tools.*.js"):
            if old.name != tname:
                prune_asset(old)
    def tag_tools(text):
        text = re.sub(r'\n?<script src="/assets/atlas-tools(?:\.[0-9a-f]{10})?\.js" defer></script>', "", text)
        j = text.find('<script defer src="/assets/atlas-landing.js')
        if j < 0:
            j = text.rfind("</body>")
        return text[:j] + f'<script src="/assets/{tname}" defer></script>\n' + text[j:]
    # tag the page: head block + script (replacing older ones); swap the site-wide manifest / icon for the app's
    t = re.sub(r"\n?<!-- ATLAS-APP -->.*?<!-- /ATLAS-APP -->", "", page, flags=re.S)
    t = re.sub(r'\n?<link rel="manifest" href="/site\.webmanifest">', "", t)
    t = re.sub(r'\n?<link rel="apple-touch-icon"[^>]*href="/apple-touch-icon\.png">', "", t)
    t = t.replace("</head>", HEAD.replace("__LANDCSS__", LANDCSS) + "\n</head>", 1)
    t = re.sub(r'\n?<script src="/assets/atlas-app(?:\.[0-9a-f]{10})?\.js" defer></script>', "", t)
    i = t.rfind("</body>")
    t = t[:i] + f'<script src="/assets/{name}" defer></script>\n' + t[i:]
    stats, land, cnt = landing(t, dates)
    t = seo(t, cnt)
    t = re.sub(r"<!-- ATLAS-HERO-STATS -->.*?<!-- /ATLAS-HERO-STATS -->",
               lambda m: "<!-- ATLAS-HERO-STATS -->" + stats + "<!-- /ATLAS-HERO-STATS -->", t, flags=re.S)
    t = re.sub(r"<!-- ATLAS-LANDING -->.*?<!-- /ATLAS-LANDING -->\n*", "", t, flags=re.S)
    i = t.index("<!-- ═══ BODY ═══ -->")
    t = t[:i] + land + "\n\n" + t[i:]
    # the Atlas section tabs (Overview · Illustrations · 3D Models · Biopsy Cases · Radiology Cases · Video Lessons) at the
    # foot of the header, as on the four other sections (Nov 30 2026)
    t = re.sub(r"\n?<!-- ATLAS-SIBS -->.*?<!-- /ATLAS-SIBS -->", "", t, flags=re.S)
    k = t.index("</header>", t.index('<header class="atlas-header">'))
    t = t[:k] + '<!-- ATLAS-SIBS --><div class="al-sibs-wrap">' + atlas_subhero.sibs_nav("plates") + '</div><!-- /ATLAS-SIBS -->\n' + t[k:]
    if '<style id="ash-css">' in t:
        t = re.sub(r'<style id="ash-css">.*?</style>', lambda _: atlas_subhero.style_tag(), t, flags=re.S)
    else:
        t = t.replace("</head>", atlas_subhero.style_tag() + "\n</head>", 1)
    t = tag_tools(t)
    from section_composition import apply as apply_section
    t = apply_section(t, "plates")
    write(PAGE, t)
    import build_atlas_home   # the Atlas landing page /atlas/ (Nov 30 2026)
    build_atlas_home.build(cnt, dates, items, write, parse_tabs(t))
    for other in ("nephrology-atlas-3d.html", "nephrology-atlas-radiology.html", "nephrology-atlas-pathology.html",
                  "nephrology-atlas-videos.html"):
        op = ROOT / "guides" / other
        if op.exists():
            write(op, tag_tools(op.read_text(encoding="utf-8")))
    # offline list: the page, every plate picture (.webp; the .png is only a fallback for very old browsers),
    # the scripts and styles the page loads, the theme files and the app icons
    files = {}
    def add(p):
        f = ROOT / p.lstrip("/")
        if f.is_file():
            b = f.read_bytes(); files[p] = (hashlib.sha1(b).hexdigest()[:12], len(b))
    b = t.encode("utf-8"); files["/guides/nephrology-atlas-illustrations"] = (hashlib.sha1(b).hexdigest()[:12], len(b))
    for w in sorted(set(items.values())):
        add("/" + w.replace("../", "").split("?")[0])  # ?v= cache-busting query: the file is the same path
    for x in plates.values():
        if x.get("quiz"):
            add(x["quiz"][0])
    for ref in re.findall(r'(?:src|href)="([^"#?]+\.(?:js|css|jpg|png|svg|ico|webp))"', t):
        if ref.startswith(("http:", "https:", "//")):
            continue
        add("/" + ref.replace("../", "").lstrip("/"))
    files.pop(f"/assets/{name}", None); files[f"/assets/{name}"] = (h, len(js.encode()))
    for pat in ("theme-dim.css", "theme-epaper.*.css"):
        for f in ASSETS.glob(pat):
            add("/assets/" + f.name)
    for icon in ICONS:
        add(icon)
    add("/atlas/search.json")  # the search bar's "Whole Atlas" scope (atlas_searchbar.py, Dec 8 2026)
    core = dict(files)
    # The 3D models are an OPTIONAL part of the Imago download (Dr. Rivero, Nov 29 2026): the 3D page, its scripts
    # and the model files, minus anything the core download already holds.
    p3 = ROOT / "guides" / "nephrology-atlas-3d.html"
    x3 = {}
    if p3.exists():
        t3 = p3.read_text(encoding="utf-8"); b3 = t3.encode("utf-8")
        files["/guides/nephrology-atlas-3d"] = (hashlib.sha1(b3).hexdigest()[:12], len(b3))
        for ref in re.findall(r'(?:src|href)="([^"#?]+\.(?:js|css|jpg|png|svg|webp))"', t3):
            if not ref.startswith(("http:", "https:", "//")):
                add("/" + ref.replace("../", "").lstrip("/"))
        # Include every reel image, not just the initially visible preview.
        for ref in sorted(set(re.findall(r'/images/atlas-thumbs/[A-Za-z0-9_.-]+\.webp', t3))):
            add(ref)
        for f in sorted((ROOT / "models" / "atlas-3d").glob("*.*.glb")):
            add("/models/atlas-3d/" + f.name)
        x3 = {k: v for k, v in files.items() if k not in core}
    # The radiology cases are a second optional part (Dr. Rivero, Nov 29 2026): the page, its scripts and every image.
    pr = ROOT / "guides" / "nephrology-atlas-radiology.html"
    xr = {}
    if pr.exists():
        before = dict(files)
        tr = pr.read_text(encoding="utf-8"); br = tr.encode("utf-8")
        files["/guides/nephrology-atlas-radiology"] = (hashlib.sha1(br).hexdigest()[:12], len(br))
        for ref in re.findall(r'(?:src|href)="([^"#?]+\.(?:js|css|jpg|png|svg|webp))"', tr):
            if not ref.startswith(("http:", "https:", "//")):
                add("/" + ref.replace("../", "").lstrip("/"))
        for ref in sorted(set(re.findall(r'/images/atlas-radiology/[A-Za-z0-9_.-]+\.webp', tr))):
            add(ref)
        pp = ROOT / "guides" / "nephrology-atlas-pathology.html"  # biopsy cases ride with the radiology part
        if pp.exists():
            tp = pp.read_text(encoding="utf-8"); bp = tp.encode("utf-8")
            files["/guides/nephrology-atlas-pathology"] = (hashlib.sha1(bp).hexdigest()[:12], len(bp))
            for ref in re.findall(r'(?:src|href)="([^"#?]+\.(?:js|css|jpg|png|svg|webp))"', tp):
                if not ref.startswith(("http:", "https:", "//")):
                    add("/" + ref.replace("../", "").lstrip("/"))
            for ref in sorted(set(re.findall(r'/images/atlas-pathology/[A-Za-z0-9_.-]+\.webp', tp))):
                add(ref)
        keep = ("/guides/nephrology-atlas-radiology", "/guides/nephrology-atlas-pathology")
        xr = {k: v for k, v in files.items() if k not in before or k in keep}
        xr = {k: v for k, v in xr.items() if k not in core and k not in x3}
    files = core
    doc = {"v": 1, "files": [[p, *files[p]] for p in sorted(files)], "all_bytes": sum(v[1] for v in files.values())}
    doc["h"] = hashlib.sha1(json.dumps(doc, sort_keys=True).encode()).hexdigest()[:12]
    if x3:
        m3 = {"files": [[p, *x3[p]] for p in sorted(x3)], "bytes": sum(v[1] for v in x3.values())}
        m3["h"] = hashlib.sha1(json.dumps(m3, sort_keys=True).encode()).hexdigest()[:12]
        doc["models3d"] = m3
    if xr:
        mr = {"files": [[p, *xr[p]] for p in sorted(xr)], "bytes": sum(v[1] for v in xr.values())}
        mr["h"] = hashlib.sha1(json.dumps(mr, sort_keys=True).encode()).hexdigest()[:12]
        doc["radiology"] = mr
    write(ROOT / "guides" / "atlas-offline.json", json.dumps(doc, separators=(",", ":")))
    write(ROOT / "guides" / "atlas.webmanifest", json.dumps(MANIFEST, indent=1) + "\n")
    write(ROOT / "guides" / "atlas-sw.js", SW_JS.replace("__V__", hashlib.sha1(SW_JS.encode()).hexdigest()[:10]))
    print(f"atlas ({name}): {len(plates)} plates with extras, {len(dates)} dated, {len(files)} offline files, "
          f"{doc['all_bytes'] / 1e6:.1f} MB" + (f" + optional 3D {len(x3)} files, {sum(v[1] for v in x3.values()) / 1e6:.1f} MB" if x3 else "")
          + (f" + optional radiology {len(xr)} files, {sum(v[1] for v in xr.values()) / 1e6:.1f} MB" if xr else "") + (f"; no extras yet for {missing}" if missing else ""))
    if CHECK and changed:
        print("stale:", ", ".join(changed)); sys.exit(1)


LANDCSS = (
    ".header-text{padding-bottom:30px;max-width:680px}"
    ".header-eyebrow{font-size:11px;font-weight:700}.al-crumb{color:#f1c780;text-decoration:underline;text-decoration-color:rgba(241,199,128,.5);text-underline-offset:3px}.al-crumb:hover{color:#fff}"
    ".al-search{position:relative;margin:4px 0 12px;max-width:620px}"
    ".al-search svg{position:absolute;left:16px;top:50%;transform:translateY(-50%);width:18px;height:18px;color:#6b5a7a;pointer-events:none}"
    ".al-search input{width:100%;height:52px;border:1px solid rgba(241,199,128,.35);border-radius:12px;background:rgba(255,255,255,.96);"
    "padding:0 16px 0 46px;font:500 1rem 'Manrope',system-ui,sans-serif;color:#1e2a38;outline:none;box-shadow:0 8px 28px rgba(10,4,16,.35)}"
    ".al-search input::placeholder{color:#6b6478}"
    ".al-search input:focus{border-color:#f1c780;box-shadow:0 0 0 3px rgba(241,199,128,.35),0 8px 28px rgba(10,4,16,.35)}"
    ".al-chips{display:flex;flex-wrap:wrap;align-items:center;gap:6px}"
    ".al-chips-lab{font:600 10px 'Inter',system-ui,sans-serif;letter-spacing:1.4px;text-transform:uppercase;color:#c9aede;margin-right:2px}"
    ".al-chips button{font:600 .76rem 'Manrope',system-ui,sans-serif;color:#f6e6c8;background:rgba(255,255,255,.08);"
    "border:1px solid rgba(241,199,128,.3);border-radius:999px;padding:5px 11px;cursor:pointer;transition:background .15s,border-color .15s}"
    ".al-chips button:hover,.al-chips button:focus-visible{background:rgba(241,199,128,.2);border-color:#f1c780;outline:none}"
    ".header-stats.al-stats{grid-template-columns:repeat(3,minmax(104px,1fr));align-self:flex-end}"
    ".al-stats .stat-pill{padding:16px 14px}a.al-stat-link{text-decoration:none;color:inherit;display:block;cursor:pointer}a.al-stat-link:hover,a.al-stat-link:focus-visible{border-color:#f1c780;background:rgba(241,199,128,.14);outline:none}.al-stats .stat-num{font-size:2.1rem}.al-stats .stat-label{font-size:9px;color:#c4a8d8}"
    ".al-land{background:var(--bg)}.al-detail .al-land{display:none}"
    ".al-wrap{max-width:1400px;margin:0 auto;padding:22px 48px 4px}"
    ".al-h{display:flex;align-items:baseline;justify-content:space-between;gap:12px;margin:0 0 10px}"
    ".al-h h2{font:700 1.05rem 'Inter',system-ui,sans-serif;color:var(--text);margin:0;letter-spacing:-.01em}"
    ".al-h span{font:500 .76rem 'Manrope',system-ui,sans-serif;color:var(--muted)}"
    ".al-cats{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin-bottom:22px}"
    ".al-cat{display:grid;grid-template-columns:112px minmax(0,1fr) auto;align-items:center;gap:12px;padding:8px 12px 8px 8px;"
    "background:var(--surface);border:1px solid var(--border);border-left:4px solid var(--c);border-radius:10px;cursor:pointer;"
    "text-align:left;font:inherit;color:inherit;transition:transform .15s,box-shadow .15s,border-color .15s}"
    ".al-cat:hover,.al-cat:focus-visible{transform:translateY(-2px);box-shadow:0 8px 22px rgba(15,23,42,.12);outline:none}"
    ".al-cat:focus-visible{box-shadow:0 0 0 3px color-mix(in srgb,var(--c) 45%,transparent)}"
    ".al-cat img{width:112px;height:63px;object-fit:cover;object-position:top;border-radius:6px;display:block;background:var(--bg)}"
    ".al-cat-b{display:flex;flex-direction:column;gap:2px;min-width:0}"
    ".al-cat-t{font:700 .92rem 'Inter',system-ui,sans-serif;color:var(--text)}"
    ".al-cat-d{font:500 .74rem/1.35 'Manrope',system-ui,sans-serif;color:var(--muted);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}"
    ".al-cat-n{font:700 .8rem 'Inter',system-ui,sans-serif;color:color-mix(in srgb,var(--c) 72%,#000);background:color-mix(in srgb,var(--c) 11%,transparent);"
    "border-radius:999px;padding:3px 9px;font-variant-numeric:tabular-nums}"
    ".al-3d{display:grid;grid-template-columns:auto auto minmax(0,1fr) auto;align-items:center;gap:12px;margin:-8px 0 22px;padding:12px 16px;"
    "border-radius:12px;text-decoration:none;color:#fff;background:linear-gradient(110deg,#3e1c4f,#1f3864 60%,#0f5f66)}"
    ".al-rx{margin-top:-12px;background:linear-gradient(110deg,#0f1b2d,#1f3864 55%,#3b1f4a)}"
    ".al-px{margin-top:-12px;background:linear-gradient(110deg,#2a1030,#5b1e4a 55%,#1f3864)}"
    ".al-va{margin-top:-12px;background:linear-gradient(110deg,#0d2a2c,#1a6b72 55%,#1f3864)}"
    ".al-3d:hover,.al-3d:focus-visible{box-shadow:0 8px 22px rgba(15,23,42,.25);outline:none}"
    ".al-3d-k{font:700 10px 'Inter',system-ui,sans-serif;letter-spacing:1.2px;text-transform:uppercase;background:#f1c780;color:#2c1536;border-radius:999px;padding:3px 9px}"
    ".al-3d-t{font:700 1rem 'Inter',system-ui,sans-serif}.al-3d-d{font:500 .8rem/1.4 'Manrope',system-ui,sans-serif;color:#e2d4ee}"
    ".al-3d-go{font:700 .82rem 'Inter',system-ui,sans-serif;color:#f1c780;white-space:nowrap}"
    "@media(max-width:700px){.al-3d{grid-template-columns:auto minmax(0,1fr);margin-top:0}.al-3d-d{grid-column:1/-1}.al-3d-go{grid-column:1/-1}}"
    ".al-recent{display:flex;gap:12px;overflow-x:auto;scroll-snap-type:x proximity;padding:2px 2px 12px;margin-bottom:6px;scrollbar-width:thin}"
    ".al-rc{flex:0 0 220px;scroll-snap-align:start;display:flex;flex-direction:column;background:var(--surface);border:1px solid var(--border);"
    "border-radius:10px;overflow:hidden;text-decoration:none;color:inherit;transition:transform .15s,box-shadow .15s}"
    ".al-rc:hover,.al-rc:focus-visible{transform:translateY(-2px);box-shadow:0 8px 22px rgba(15,23,42,.12);outline:none}"
    ".al-rc img{width:220px;height:124px;object-fit:cover;object-position:top;display:block;background:var(--bg);border-bottom:3px solid var(--c)}"
    ".al-rc-k{font:700 9.5px 'Inter',system-ui,sans-serif;letter-spacing:1px;text-transform:uppercase;color:var(--c);padding:8px 10px 0}"
    ".al-rc-t{font:600 .8rem/1.35 'Manrope',system-ui,sans-serif;color:var(--text);margin:3px 10px 10px;display:-webkit-box;"
    "-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}"
    "[data-theme~=dark]{--surface:#1a2535;--muted:#a3adbf;--teal-pale:rgba(43,168,176,.16);--amber-pale:rgba(251,191,36,.14);"
    "--green-pale:rgba(74,222,128,.14);--red-pale:rgba(248,113,113,.14);--purple-pale:rgba(192,132,252,.14)}"
    "[data-theme~=dark] :is(.thumb-title,.list-title,.detail-title,.section-hdr-title){color:#e8eaf0}"
    "[data-theme~=dark] .filter-btn.active{color:#fff}"
    "[data-theme~=dark] .detail-steps li{border-bottom-color:#2a3548}"
    "[data-theme~=dark] .al-cat,[data-theme~=dark] .al-rc{border-color:#2f3b50}"
    "[data-theme~=dark] .al-cat-n{color:#fff;background:color-mix(in srgb,var(--c) 60%,#1a2535)}"
    "[data-theme~=dark] .al-rc-k{color:color-mix(in srgb,var(--c) 35%,#fff)}"
    "[data-theme~=dark] .al-cat:hover,[data-theme~=dark] .al-rc:hover{box-shadow:0 8px 22px rgba(0,0,0,.45)}"
    "@media(max-width:1100px){.al-cats{grid-template-columns:repeat(2,minmax(0,1fr))}}"
    "@media(max-width:900px){.header-text{padding-bottom:22px}"
    ".header-inner{flex-direction:column;align-items:stretch;gap:0}"
    ".header-stats.al-stats{display:grid;grid-template-columns:repeat(3,1fr);gap:6px;max-width:none;padding-bottom:18px;align-self:stretch}"
    ".al-stats .stat-pill{padding:9px 6px}.al-stats .stat-num{font-size:1.35rem}.al-stats .stat-label{font-size:8px}"
    ".al-wrap{padding:16px 20px 0}"
    ".al-cats{display:flex;overflow-x:auto;scroll-snap-type:x proximity;padding:2px 2px 10px;margin-bottom:12px;scrollbar-width:none}"
    ".al-cats::-webkit-scrollbar{display:none}"
    ".al-cat{flex:0 0 250px;scroll-snap-align:start;grid-template-columns:84px minmax(0,1fr) auto;gap:10px}"
    ".al-cat img{width:84px;height:47px}.al-rc{flex-basis:180px}.al-rc img{width:180px;height:101px}}"
    "@media(max-width:600px){.al-search input{height:48px;font-size:16px}"
    ".al-chips{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;margin-right:-20px;padding-right:20px}"
    ".al-chips::-webkit-scrollbar{display:none}.al-chips button{flex:0 0 auto}"
    ".al-h h2{font-size:.98rem}}"
    "@media print{.al-land,.al-search,.al-chips{display:none}}"
)


MANIFEST = {
    "id": "/guides/nephrology-atlas",
    "name": "Imago · Nephrology Visual Atlas",
    "short_name": "Imago",
    "description": "Imago: every plate of the Nephrology Visual Atlas, saved on your device for use without signal.",
    "start_url": "/guides/nephrology-atlas-illustrations?source=atlas-app",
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
var V = '__V__', SAVED = 'atlas-saved', RECENT = 'atlas-recent', MAN = '/guides/atlas-offline.json', PAGE = '/guides/nephrology-atlas-illustrations', OLD = '/guides/nephrology-atlas', PAGE3D = '/guides/nephrology-atlas-3d', PAGERX = '/guides/nephrology-atlas-radiology', PAGEPX = '/guides/nephrology-atlas-pathology';
self.addEventListener('install', function () { self.skipWaiting(); });
self.addEventListener('activate', function (e) { e.waitUntil(self.clients.claim()); });
function key(u) { var p = u.pathname; return (p === PAGE + '.html') ? PAGE : (p === PAGE3D + '.html') ? PAGE3D : (p === PAGERX + '.html') ? PAGERX : (p === PAGEPX + '.html') ? PAGEPX : p; }
function offlinePage(is3d) {
  var body = '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
    + '<title>Not saved for offline use</title><style>body{font:17px/1.55 system-ui,-apple-system,"Segoe UI",Arial,sans-serif;margin:0;'
    + 'background:#3b1f4a;color:#fff;display:flex;min-height:100vh;align-items:center;justify-content:center;padding:24px;box-sizing:border-box}'
    + 'main{max-width:420px;text-align:center}h1{font-size:24px;margin:0 0 8px}a{display:inline-block;margin-top:14px;background:#fff;color:#3b1f4a;'
    + 'text-decoration:none;font-weight:700;padding:12px 20px;border-radius:12px}</style></head><body><main><h1>Imago is not saved yet</h1>'
    + (is3d ? '<p>You are offline, and the ' + is3d + ' are not saved on this device. When you have signal again, open the Atlas, tap <b>Imago</b>, tick <b>Include the ' + is3d + '</b> and download.</p>'
      : '<p>You are offline, and Imago has not been downloaded on this device. When you have signal again, open the Atlas and tap <b>Download Imago</b>.</p>')
    + '<a href="/atlas/">Try again</a></main></body></html>';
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
  if (req.mode === 'navigate' && (u.pathname === OLD || u.pathname === OLD + '.html')) {
    // the old Atlas address now redirects to /atlas/; with no signal, open the saved Illustrations instead.
    // Imago installed before Nov 30 2026 starts at the old address: keep it inside the app on the Illustrations page.
    if (/(^|&)source=atlas-app/.test(u.search.slice(1))) { e.respondWith(Response.redirect(PAGE + u.search, 302)); return; }
    e.respondWith(fetch(req).catch(function () { return saved(PAGE).then(function (r) { return r || offlinePage(''); }); }));
    return;
  }
  if (req.mode === 'navigate') {
    if (k !== PAGE && k !== PAGE3D && k !== PAGERX && k !== PAGEPX) return;
    e.respondWith(new Promise(function (resolve) {
      var done = false;
      function finish(r) { if (!done) { done = true; resolve(r); } }
      function fallback(failed) {
        if (done) return;
        saved(k).then(function (r) { if (r) finish(r); else if (failed) finish(offlinePage(k === PAGE3D ? '3D models' : (k === PAGERX || k === PAGEPX) ? 'radiology and biopsy cases' : '')); })
          .catch(function () { if (failed) finish(offlinePage(k === PAGE3D ? '3D models' : (k === PAGERX || k === PAGEPX) ? 'radiology and biopsy cases' : '')); });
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
