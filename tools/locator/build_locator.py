#!/usr/bin/env python3
"""Find a Kidney Center (/kidney-centers/, Dec 2 2026, Dr. Rivero): build the page.

Uses the general site shell (tools/academy/explainers/build_watch_pages.py shell(), like What's new and the Videos
pages): standard header and menu, theme bootstrap, BASE_CSS tokens, footer and float controls. The landing title comes
from hero_title.py (patch_hero_wash.py TITLE_ONLY). The tool itself is assets/locator.js + assets/locator.css,
fingerprinted here; the clinic data comes from tools/locator/build_locator_data.py.

Writes
  kidney-centers/index.html        the page
  assets/locator.<hash>.js / .css    fingerprinted copies of assets/locator.js / .css (old copies removed)

    python3 tools/locator/build_locator_data.py && python3 tools/locator/build_locator.py
    python3 tools/locator/build_locator.py --check     # exit 1 when a file is stale
Then: python3 patch_theme_modes.py, python3 tools/academy/build_paratus.py, python3 generate_sitemap.py.
"""
import hashlib, html, json, re, sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "tools" / "academy" / "explainers"))
sys.path.insert(0, str(REPO))
import build_watch_pages as bw  # noqa: E402  (site shell)

SITE = "https://renalcarematters.com"
URL = f"{SITE}/kidney-centers/"
OUT = REPO / "kidney-centers" / "index.html"
ASSETS = REPO / "assets"
DATA_DIR = REPO / "kidney-centers" / "data"
REPORT_EMAIL = "admin@renalcarematters.com"
TITLE = "Find a Kidney Center · Renal Care Matters"
DESC = ("Find kidney centers in the Philippines: freestanding dialysis clinics accredited by PhilHealth, plus the "
        "hospitals and clinics PhilHealth contracts for kidney transplant and peritoneal dialysis (Z Benefits). "
        "Search the map and list, find centers near you, and get contacts and directions. Free, with no sign-in.")
OG_IMAGE = "images/og/kidney-centers.jpg"      # TODO(images): share card from the Codex image job; falls back below
OG_FALLBACK = "images/og/og-home-v2.jpg"

# ── basemap: ONE place to switch tile hosting ──────────────────────────────────────────────────────────────────
# The self-hosted Protomaps basemap on Cloudflare R2 (tiles.renalcarematters.com, steps in tools/locator/r2_basemap.sh) is
# the primary source. assets/locator.js falls back to OpenFreeMap's public styles ONCE per page load (no loop) when the R2
# style JSON fails to load, the pmtiles source errors, or no basemap tile has loaded within 8 s; it then logs
# console.info("basemap fallback: openfreemap") and swaps the map credit. To go back to OpenFreeMap only: TILES = TILES_OPENFREEMAP.
OSM_CREDIT = '<a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">© OpenStreetMap</a>'
TILES_OPENFREEMAP = {
    "mode": "openfreemap", "pmtiles": False, "font": "Noto Sans Regular",
    "light": "https://tiles.openfreemap.org/styles/positron",
    "dark": "https://tiles.openfreemap.org/styles/dark",
    "host": "OpenFreeMap (tiles.openfreemap.org)",
    "credit": '<a href="https://openfreemap.org" target="_blank" rel="noopener">OpenFreeMap</a> ' + OSM_CREDIT,
    "about": ('<a href="https://openfreemap.org" target="_blank" rel="noopener">OpenFreeMap</a>, until this site&rsquo;s own '
              '<a href="https://protomaps.com" target="_blank" rel="noopener">Protomaps</a> basemap goes live'),
}
BASEMAP_VERSION = "2026-12-02"  # must match VERSION in tools/locator/r2_basemap.sh
TILES_R2 = {
    "mode": "r2", "pmtiles": True, "font": "Noto Sans Regular",
    "light": "https://tiles.renalcarematters.com/styles/" + BASEMAP_VERSION + "/light.json",
    "dark": "https://tiles.renalcarematters.com/styles/" + BASEMAP_VERSION + "/dark.json",
    "host": ("this site&rsquo;s own map server (tiles.renalcarematters.com), or OpenFreeMap (tiles.openfreemap.org) "
             "when ours cannot be reached"),
    "credit": '<a href="https://protomaps.com" target="_blank" rel="noopener">Protomaps</a> ' + OSM_CREDIT,
    "about": ('<a href="https://protomaps.com" target="_blank" rel="noopener">Protomaps</a>, served from this site '
              '(<a href="https://openfreemap.org" target="_blank" rel="noopener">OpenFreeMap</a> if this site&rsquo;s map '
              'server cannot be reached)'),
}
TILES = TILES_R2
FALLBACK = TILES_OPENFREEMAP          # used by locator.js only when TILES is the R2 basemap
MAPLIBRE = "/assets/vendor/maplibre-gl-5.24.1/maplibre-gl.js"
MAPLIBRE_CSS = "/assets/vendor/maplibre-gl-5.24.1/maplibre-gl.css"
PMTILES_JS = "/assets/vendor/pmtiles-4.5.0/pmtiles.js"
SOURCE_URL = "https://www.philhealth.gov.ph/partners/providers/facilities/accredited/"
BOUNDARIES = ('Boundaries: <a href="https://github.com/faeldon/philippines-json-maps" target="_blank" rel="noopener">'
              'faeldon/philippines-json-maps</a>, from OCHA COD-AB (NAMRIA/PSA), CC BY-IGO')


def fingerprint(src: Path, check: bool):
    b = src.read_bytes()
    name = f"{src.stem}.{hashlib.sha1(b).hexdigest()[:10]}{src.suffix}"
    stale = not (ASSETS / name).exists() or any(
        p.name != name for p in ASSETS.glob(f"{src.stem}.*{src.suffix}") if re.fullmatch(rf"{src.stem}\.[0-9a-f]{{10}}\{src.suffix}", p.name))
    if not check:
        for p in ASSETS.glob(f"{src.stem}.*{src.suffix}"):
            if re.fullmatch(rf"{src.stem}\.[0-9a-f]{{10}}\{src.suffix}", p.name) and p.name != name:
                p.unlink()
        (ASSETS / name).write_bytes(b)
    return name, stale


def fmt_day(iso):
    import datetime as dt
    d = dt.date.fromisoformat(iso)
    return f"{d.strftime('%b')} {d.day}, {d.year}"


def page(data_name, meta, js, css):
    zm = meta.get("z")
    attribution = ('Clinics: <a href="' + SOURCE_URL + '" target="_blank" rel="noopener">PhilHealth</a> (' + fmt_day(meta["as_of"]) + ") · "
                   + ('Z Benefits: <a href="' + zm["source"] + '" target="_blank" rel="noopener">PhilHealth</a> (' + fmt_day(zm["as_of"]) + ") · " if zm else "")
                   )   # locator.js adds a basemap credit only when neither the style nor its TileJSON supplies one
    keys = ("mode", "pmtiles", "font", "light", "dark", "credit")
    cfg = {"data": f"/kidney-centers/data/{data_name}", "maplibre": MAPLIBRE, "maplibreCss": MAPLIBRE_CSS, "pmtilesJs": PMTILES_JS,
           "basemap": {k: TILES[k] for k in keys}, "attribution": attribution,
           "report": REPORT_EMAIL, "title": TITLE, "sourceUrl": SOURCE_URL}
    if TILES["mode"] == "r2":
        cfg["fallback"] = {k: FALLBACK[k] for k in keys}
        cfg["fallbackMs"] = 8000
    n = meta["count"]
    pc = meta["precision"]
    exact = pc.get("facility", 0) + pc.get("building", 0)
    regions = len(meta["regions"])
    z = meta.get("z")
    # PhilHealth Z Benefits layers (Dec 2 2026): chips in the filter row, legend entries, the About-box source
    zlegend = zlead = zstat = zabout = zuse = ""
    if z:
        zlegend = ('<span><i class="k-kt"></i>Kidney transplant (PhilHealth Z Benefits)</span>'
                   '<span><i class="k-pd"></i>PD First</span>')
        zlead = (f' Also shown: the {z["transplant"]} hospitals PhilHealth contracts for kidney transplant and the {z["pd"]} hospitals and clinics '
                 f'it contracts for peritoneal dialysis (Z Benefits).')
        zstat = f'<span class="w-stat"><b>{z["transplant"]}</b> transplant</span><span class="w-stat"><b>{z["pd"]}</b> PD</span>'
        zabout = (f'<p><b>Kidney transplant and peritoneal dialysis:</b> <a href="{z["source"]}" target="_blank" rel="noopener">PhilHealth, '
                  f'Contracted Health Facilities for Z Benefit Packages</a>, as of {fmt_day(z["as_of"])}; checked {fmt_day(z["checked"])}. '
                  f'{z["count"]} facilities; some offer both. Shown: the kidney transplant, post-kidney transplant (adults and children) and peritoneal dialysis (PD First) packages. '
                  f'The list has no addresses beyond street and city and no phone numbers; facilities were mapped by name with '
                  f'OpenStreetMap Nominatim and checked inside their city. DOH-licensed transplant centers without a PhilHealth Z contract are not shown.</p>')
        zuse = ('<li><b>Kidney transplant or PD First under PhilHealth?</b> The purple diamonds and navy squares are the hospitals and clinics '
                'PhilHealth lists as contracted for these Z Benefits packages. Call and ask for the Z Benefits coordinator.</li>')
    pin = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true">'
           '<circle cx="12" cy="12" r="3.2"/><path d="M12 2.5v3M12 18.5v3M2.5 12h3M18.5 12h3"/><circle cx="12" cy="12" r="7"/></svg>')
    hero = f"""<section class="w-hero lc-hero"><div class="in">
<div class="w-tag">Connect &middot; Kidney centers</div>
<h1>Find a Kidney <em>Center</em></h1>
<p class="w-lead">Dialysis, peritoneal dialysis and transplant centers accredited by PhilHealth.</p>
<details class="lc-more lc-intro" open><summary>About this list</summary><div class="w-lead">The {n:,} freestanding dialysis clinics accredited by PhilHealth, on a map and in a list. Search by city, find units near you, then call ahead: most map points mark an area, not the clinic&rsquo;s door.{zlead}</div></details>
<div class="w-stats"><span class="w-stat"><b>{n:,}</b> clinics</span>{zstat}<span class="w-stat"><b>{regions}</b> regions</span><span class="w-stat">PhilHealth list of <b>{fmt_day(meta["as_of"])}</b></span></div>
</div></section>"""
    years = sorted({"2026", "2027", "2028"})
    app = f"""<main class="lc-main" id="lc">
<div class="lc-app" id="lc-app">
  <div class="lc-bar" id="lc-bar">
    <form class="lc-search" role="search" onsubmit="return false">
      <label class="lc-vh" for="lc-q">Search clinics by name, city, province or region</label>
      <input class="lc-q" id="lc-q" type="search" placeholder="Search a city, province or clinic name" autocomplete="off" enterkeyhint="search">
      <button type="button" class="lc-near" id="lc-near" aria-pressed="false">{pin}Near me</button>
    </form>
    <div class="lc-chips" role="group" aria-label="Services">
      <button type="button" class="lc-chip hd" id="lc-hd" aria-pressed="true"><i aria-hidden="true"></i>Hemodialysis</button>
      <button type="button" class="lc-chip pd" id="lc-zpd" aria-pressed="true"><i aria-hidden="true"></i>PD</button>
      <button type="button" class="lc-chip kt" id="lc-zkt" aria-pressed="true"><i aria-hidden="true"></i>Transplant</button>
    </div>
    <div class="lc-filters" role="group" aria-label="Filters">
      <details class="lc-more" id="lc-more"><summary>More filters</summary><div class="lc-more-in">
      <label class="lc-vh" for="lc-region">Region</label><select class="lc-sel" id="lc-region"><option value="">All regions</option></select>
      <label class="lc-vh" for="lc-prov">Province or city</label><select class="lc-sel" id="lc-prov"><option value="">All provinces and cities</option></select>
      <label class="lc-vh" for="lc-muni">Municipality</label><select class="lc-sel" id="lc-muni" disabled><option value="">Choose a province first</option></select>
      <label class="lc-vh" for="lc-sector">Private or government</label><select class="lc-sel" id="lc-sector"><option value="">Private and government</option><option value="P">Private</option><option value="G">Government</option></select>
        <label class="lc-vh" for="lc-year">Accreditation listed through</label><select class="lc-sel" id="lc-year"><option value="">Any accreditation year</option>{"".join(f'<option value="{y}">Listed through Dec 31, {y}</option>' for y in years)}</select>
        <label class="lc-vh" for="lc-prec">Location precision</label><select class="lc-sel" id="lc-prec"><option value="">All locations</option><option value="exact">Exact building only</option></select>
      </div></details>
      <button type="button" class="lc-clear" id="lc-clear">Clear</button>
    </div>
  </div>
  <a class="lc-skip" href="#lc-listhead">Skip the map</a>
  <div class="lc-mapwrap" role="region" aria-label="Map of clinics. The same clinics are in the list.">
    <div id="lc-map"></div>
    <div class="lc-layers" id="lc-layers" hidden></div>
    <p class="lc-mapmsg" id="lc-mapmsg" hidden></p>
    <div class="lc-legend" aria-hidden="true"><span><i class="k-p"></i>Private</span><span><i class="k-g"></i>Government</span><span><i class="k-r"></i>Approximate area</span><span class="k-c-item"><i class="k-c">3</i>Several clinics</span>{zlegend}</div>
  </div>
  <section class="lc-panel" id="lc-panel" aria-label="Clinic list">
    <button type="button" class="lc-grab" id="lc-grab" aria-controls="lc-panel" aria-expanded="true" aria-label="Show more of the list"><span id="lc-peek"></span></button>
    <div class="lc-panelhead">
      <h2 class="lc-listhead" id="lc-listhead" tabindex="-1"><span id="lc-count">Loading {n:,} clinics&hellip;</span></h2>
      <div class="lc-ptools"><label><input type="checkbox" id="lc-area"> Only clinics in the map view</label>
        <button type="button" class="lc-linkbtn" id="lc-printbtn">Print this list</button></div>
    </div>
    <div class="lc-msg" id="lc-msg" hidden></div>
    <div class="lc-scroll"><ol class="lc-list" id="lc-list" aria-labelledby="lc-listhead"></ol></div>
    <div class="lc-card" id="lc-card" role="region" aria-label="Clinic details" hidden></div>
  </section>
  <p class="lc-vh" id="lc-live" aria-live="polite" role="status"></p>
</div>
<noscript><p class="lc-noscript">This tool needs JavaScript. The same clinics are in <a href="{SOURCE_URL}">PhilHealth&rsquo;s list of accredited freestanding dialysis clinics</a>.</p></noscript>
<div class="lc-about">
  <section class="lc-box" aria-labelledby="lc-h-use"><h2 id="lc-h-use">Before you go</h2>
    <ul>
      <li><b>Call ahead.</b> Only {exact} of the {n:,} map points mark the clinic itself. The rest mark the street, the barangay center or the city or town center; each clinic&rsquo;s card says which.</li>
      <li><b>Distances are straight-line distances</b>, not road distances. The drive is longer, especially across water or mountains.</li>
      <li><b>Accreditation can change.</b> Each card shows the date in PhilHealth&rsquo;s latest list. Ask the clinic, or PhilHealth, before you count on a session being covered.</li>
      <li><b>Traveling or evacuating?</b> Bring your dialysis papers and medicine list, and ask your own unit to call the receiving unit. See the <a href="/guides/travel-dialysis-ckd.html">travel guide</a> and <a href="/guides/typhoon-disaster-preparedness-dialysis.html">typhoon and disaster preparedness</a>.</li>
      {zuse}
    </ul>
  </section>
  <section class="lc-box" aria-labelledby="lc-h-data"><h2 id="lc-h-data">About this data</h2>
    <p><b>Source:</b> <a href="{SOURCE_URL}" target="_blank" rel="noopener">PhilHealth, List of Accredited Freestanding Dialysis Clinics</a>, updated as of {fmt_day(meta["as_of"])}; checked {fmt_day(meta["checked"])}. Hospital-based dialysis units are not on this list.</p>
    {zabout}
    <p><b>Locations:</b> geocoded with OpenStreetMap Nominatim and PSGC 2026-3Q boundaries, then checked inside each city or municipality. {BOUNDARIES}.</p>
    <p><b>Map:</b> &copy; <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap contributors</a> (ODbL); basemap by {TILES["about"]}; map display by <a href="https://maplibre.org" target="_blank" rel="noopener">MapLibre</a>.</p>
    <p><b>Wrong details?</b> Open the clinic and tap &ldquo;Report wrong details&rdquo;, or write to <a href="mailto:{REPORT_EMAIL}">{REPORT_EMAIL}</a>. Corrections are checked before they appear.</p>
  </section>
  <section class="lc-box" aria-labelledby="lc-h-priv"><h2 id="lc-h-priv">Your privacy</h2>
    <p>&ldquo;Near me&rdquo; asks for your location only when you tap it. It is used on this device to sort clinics by distance and is never sent to us or stored. Searches are not logged.</p>
    <p>The map background loads from {TILES["host"]}, which sees the map area you view (after &ldquo;Near me&rdquo;, the area around you) but not your exact location.</p>
  </section>
</div>
<div id="lc-print" aria-hidden="true"></div>
<div class="lc-toast" id="lc-toast" role="status" aria-live="polite"></div>
</main>"""
    og = OG_IMAGE if (REPO / OG_IMAGE).exists() else OG_FALLBACK
    jsonld = json.dumps({"@context": "https://schema.org", "@type": "WebApplication", "name": "Find a Kidney Center",
                         "url": URL, "description": DESC, "applicationCategory": "HealthApplication", "operatingSystem": "Any",
                         "isAccessibleForFree": True, "inLanguage": "en",
                         "publisher": {"@type": "Organization", "name": "Renal Care Matters", "url": SITE + "/"},
                         "isBasedOn": {"@type": "Dataset", "name": "PhilHealth List of Accredited Freestanding Dialysis Clinics",
                                       "url": SOURCE_URL, "dateModified": meta["as_of"]}}).replace("</", "<\\/")
    head = f"""<title>{TITLE}</title>
<meta name="description" content="{html.escape(DESC)}">
<link rel="canonical" href="{URL}">
<meta property="og:type" content="website">
<meta property="og:title" content="Find a Kidney Center">
<meta property="og:description" content="{html.escape(DESC)}">
<meta property="og:url" content="{URL}">
<meta property="og:image" content="{SITE}/{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Find a Kidney Center on renalcarematters.com">
<meta property="og:locale" content="en_PH">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Find a Kidney Center">
<meta name="twitter:description" content="{html.escape(DESC)}">
<meta name="twitter:image" content="{SITE}/{og}">
<link rel="preload" href="/kidney-centers/data/{data_name}" as="fetch" type="application/json" crossorigin>
<script type="application/ld+json">{jsonld}</script>"""
    import hero_title
    tcss = f'<style id="hx-title-css">{hero_title.css("kidney-centers/index.html")}</style>\n'
    css_tags = f'<link rel="stylesheet" href="/assets/{css}">\n' + tcss
    cfg_json = json.dumps(cfg, separators=(",", ":")).replace("</", "<\\/")
    tail = (f'<script type="application/json" id="lc-cfg">{cfg_json}</script>\n'
            f'<script src="/assets/{js}" defer></script>')
    return bw.shell("kidney-centers/index.html", head, css_tags, hero + "\n" + app, tail)


def main():
    check = "--check" in sys.argv
    data = sorted(DATA_DIR.glob("fdc.*.json"))
    if len(data) != 1:
        sys.exit(f"expected one kidney-centers/data/fdc.<hash>.json, found {len(data)}: run tools/locator/build_locator_data.py")
    meta = json.loads(data[0].read_text(encoding="utf-8"))["meta"]
    js, s1 = fingerprint(ASSETS / "locator.js", check)
    css, s2 = fingerprint(ASSETS / "locator.css", check)
    text = page(data[0].name, meta, js, css)
    # keep what later patchers own (theme bootstrap block, site-nav tag) when the page already exists
    stale = s1 or s2 or not OUT.exists() or OUT.read_text(encoding="utf-8") != text
    if check:
        print("locator page:", "stale" if stale else "current")
        sys.exit(1 if stale else 0)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(text, encoding="utf-8")
    print(f"locator page: kidney-centers/index.html ({js}, {css}, data {data[0].name}, {meta['count']} clinics, basemap {TILES['mode']})")


if __name__ == "__main__":
    main()
