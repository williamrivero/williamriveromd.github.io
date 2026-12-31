#!/usr/bin/env python3
"""Find Kidney Care (/kidney-care/, Dec 2 2026, Dr. Rivero): build the page.

Uses the general site shell (tools/academy/explainers/build_watch_pages.py shell(), like What's new and the Videos
pages): standard header and menu, theme bootstrap, BASE_CSS tokens, footer and float controls. The landing title comes
from hero_title.py (patch_hero_wash.py TITLE_ONLY). The tool itself is assets/locator.js + assets/locator.css,
fingerprinted here; the clinic data comes from tools/locator/build_locator_data.py.

Writes
  kidney-care/index.html        the page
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
import explainer_embed as xe

SITE = "https://renalcarematters.com"
URL = f"{SITE}/kidney-care/map/"
OUT = REPO / "kidney-care" / "map" / "index.html"
ASSETS = REPO / "assets"
DATA_DIR = REPO / "kidney-care" / "data"
REPORT_EMAIL = "admin@renalcarematters.com"
FINANCIAL_ASSISTANCE_ENABLED = False  # Launch flag: no control, badges, or data requests when off.
PHASE_3_ENABLED = False  # Shared gate for support placeholders and expanded subtitle.
SUBTITLE_CURRENT = "PhilHealth-accredited dialysis clinics, and hospitals PhilHealth contracts for kidney transplant and peritoneal dialysis."
SUBTITLE_FUTURE = "Dialysis, peritoneal dialysis and transplant centers, plus primary care, PhilHealth medicines and assistance offices near you."
SUBTITLE = SUBTITLE_FUTURE if PHASE_3_ENABLED else SUBTITLE_CURRENT
TITLE = "Find Kidney Care · Renal Care Matters"
DESC = ("A free referral platform for the Philippines: find and refer to dialysis, transplant, labs, hospitals, ambulance, "
        "primary care and financial help, with contacts, calls and directions.")
SOCIAL_DESC = ("Refer patients faster or find care yourself: dialysis, transplant, labs, hospitals, ambulance and financial help "
               "nationwide, with contacts and directions.")
OG_IMAGE = "images/og/kidney-care-v3.jpg"      # Typeset by build_share_card.py.
OG_FALLBACK = "images/og/og-home-v2.jpg"

# ── basemap: ONE place to switch tile hosting ──────────────────────────────────────────────────────────────────
# The self-hosted Protomaps basemap on Cloudflare R2 (tiles.renalcarematters.com, steps in tools/locator/r2_basemap.sh) is
# the primary source. assets/locator.js falls back to OpenFreeMap's public styles ONCE per page load (no loop) when the R2
# style JSON fails to load, the pmtiles source errors, or no basemap tile has loaded within 8 s; it then logs
# console.info("basemap fallback: openfreemap") and swaps the map credit. To go back to OpenFreeMap only: TILES = TILES_OPENFREEMAP.
OSM_CREDIT = '<a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">© OpenStreetMap contributors</a> (ODbL)'
TILES_OPENFREEMAP = {
    "mode": "openfreemap", "pmtiles": False, "font": "Noto Sans Regular",
    "light": "https://tiles.openfreemap.org/styles/positron",
    "dark": "https://tiles.openfreemap.org/styles/dark",
    "host": "OpenFreeMap (tiles.openfreemap.org)",
    "credit": '<a href="https://openfreemap.org" target="_blank" rel="noopener">OpenFreeMap</a> ' + OSM_CREDIT,
    "about": ('<a href="https://openfreemap.org" target="_blank" rel="noopener">OpenFreeMap</a>, until this site&rsquo;s own '
              '<a href="https://protomaps.com" target="_blank" rel="noopener">Protomaps</a> basemap goes live'),
}
DRIVE_TIME_URL = "https://tiles.renalcarematters.com/ph-drivetime-2026-12-03.pmtiles"
POPULATION_URL = "https://tiles.renalcarematters.com/ph-popcen2024-areas-2026-12-02.pmtiles"
# Project NOAH hazard maps (ODbL), uploaded by tools/locator/r2_hazards.sh. HAZARDS_PREVIEW keeps the layer to
# *.pages.dev, localhost and ?hz=1 until the file is confirmed live on the tile server; then set it to False.
HAZARDS_URL = "https://tiles.renalcarematters.com/ph-noah-hazards-2026-12-06.pmtiles"
HAZARDS_PREVIEW = False
HAZARDS_SOURCE = {"name": "Flood & hazard zones: Project NOAH (UP NOAH Center)", "url": "https://noah.up.edu.ph/", "checked": "2026-12-06", "note": "ODbL. Flood (PAGASA), storm surge (PAGASA with UP NIGS) and landslide (UP NIGS) hazard maps, from the bettergovph/project-noah-hazard-maps PMTiles conversion, served from this site’s tile server. Modeled hazard, not live conditions."}
STYLE_VERSION = "2026-12-03"
BASEMAP_VERSION = "2026-12-02"  # must match VERSION in tools/locator/r2_basemap.sh
TILES_R2 = {
    "mode": "r2", "pmtiles": True, "font": "Noto Sans Regular",
    "light": "https://tiles.renalcarematters.com/styles/" + STYLE_VERSION + "/light.json",
    "dark": "https://tiles.renalcarematters.com/styles/" + STYLE_VERSION + "/dark.json",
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


# Additional source rows: extend here without changing the card template.
SOURCES_EXTRA = [
    {"name": "Transport: OpenStreetMap via Geofabrik", "url": "https://download.geofabrik.de/asia/philippines.html", "as_of": "2026-12-01", "note": "ODbL. Explicitly mapped stops only; proximity computed at build time. Coverage varies; no routes or schedules are confirmed."},
    {"name": "Hotels, landmarks & more, and street search: OpenStreetMap via Geofabrik", "url": "https://www.openstreetmap.org/copyright", "as_of": "2026-12-01", "note": "ODbL. Places to stay, landmarks, pharmacies, banks and ATMs, supermarkets and markets, parking and named streets as mapped in OpenStreetMap; coverage varies. Street search runs in your browser."},
    {"name": "Exact building pins and official websites: Overture Maps Places, release 2026-11-18.0", "url": "https://docs.overturemaps.org/guides/places/", "checked": "2026-12-07", "note": "CDLA-Permissive 2.0. Matched offline by name and distance to listings that were mapped only to a barangay, street or town center; used only where the match was strong. Websites shown only for the official site of a matched facility (no social pages, booking sites or local government home pages)."},
    {"name": "Satellite view: EOxCloudless 2025 by EOX IT Services GmbH", "url": "https://cloudless.eox.at", "checked": "2026-12-06", "note": "CC BY-NC-SA 4.0 (non-commercial). Contains modified Copernicus Sentinel data 2025; about 10 m per pixel. Loaded from EOX only when Satellite is chosen."},
    {"name": "3D buildings: OpenStreetMap via Protomaps", "url": "https://docs.protomaps.com/basemaps/layers", "note": "Building outlines and heights from this site’s own basemap; heights are estimates where not mapped."},
    {"name": "Weather forecast: Open-Meteo", "url": "https://open-meteo.com/", "checked": "2026-12-06", "note": "CC BY 4.0. Loaded when you open a center card; sends that center’s position, never yours. Not an official warning: follow PAGASA bulletins."},
    {"name": "DSWD NCR Citizen’s Charter 2025", "url": "https://ncr.dswd.gov.ph/wp-content/uploads/2026/01/FO-NCR-CITIZENS-CHARTER-2025-2nd-Edition.pdf", "checked": "2026-12-02", "note": "Partial NCR DSWD offices and Malasakit Centers; assistance does not establish dialysis availability."},
    {"name": "PCSO Annual Report 2025 directory", "url": "https://www.pcso.gov.ph/pcsofiles/transparency/02/Annual%20Report%202025%20%2820260901%29.pdf#page=148", "checked": "2026-12-02", "note": "Published branch coverage: Benguet only. Government directory facts; geocoding uses OpenStreetMap (ODbL)."},
    {"name": "PCSO Medical Assistance Program", "url": "https://www.pcso.gov.ph/ProgramsAndServices/CAD/MedicalAccessProgram.aspx", "note": "Program link only; call ahead for current requirements."},
    # Hospital context (item 12): accredited-hospital records are not dialysis evidence.
    {"name": "PhilHealth accredited hospitals: level and ownership", "url": "https://www.philhealth.gov.ph/partners/providers/facilities/accredited/HOSP_093026.pdf",
     "as_of": "2026-09-30", "checked": "2026-12-02",
     "note": "Coverage: PhilHealth-accredited hospitals only. Matched only to existing Z Benefits hospital cards; NHFR blocked automated access (HTTP 403). Hospital classification does not establish dialysis services."},
    # End hospital context source.
    {"name": "PSA 2024 Census of Population (POPCEN)", "url": "https://psa.gov.ph/content/2024-census-population-popcen-population-counts-declared-official-president", "as_of": "2024-07-01",
     "note": "Reference date July 1, 2024; official under Proclamation No. 973 (July 11, 2025)."},
    {"name": "Boundaries: NAMRIA, PSA via OCHA HDX", "url": "https://data.humdata.org/dataset/cod-ab-phl", "note": "CC BY-IGO"},
    {"name": "Nephrologists by region: Philippine Society of Nephrology (PSN), 2026", "url": "#lc-nephrologists", "checked": "2026-12-14",
     "note": "Adult and pediatric nephrologists PSN lists in each region; people, not a count of full-time practice. Rates per million use the PSA 2024 census."},
    {"name": "Nephrology fellowship training hospitals: PSN list of accredited institutions", "url": "https://psn.org.ph/education/accredited-institutions/", "checked": "2026-12-31",
     "note": "PSN counted 29 adult and 6 pediatric programs in December 2026; programs it has not named publicly are not shown."},
]


NEPHRO_DATA = REPO / "data/locator/psn-nephrologists-2026.json"
TRAINING_DATA = REPO / "data/locator/nephrology-training.json"


def training_cfg():
    """Nephrology fellowship training hospitals named on PSN's public list: {hospital record id: programs} for locator.js."""
    d = json.loads(TRAINING_DATA.read_text(encoding="utf-8"))
    index = json.loads((DATA_DIR / "hospitals/hospitals-index.json").read_text(encoding="utf-8"))
    rows = index if isinstance(index, list) else index.get("records") or index.get("rows")
    region = {r[0]: r[5] for r in rows}
    for h in d["hospitals"]:
        if region.get(h["id"]) != h["region"]:
            raise ValueError(f"nephrology-training.json: {h['name']} has no matching hospital record ({h['id']})")
    return {"source": d["source"], "checked": d["checked"],
            "counts": {k: d["psn_counts"][k] for k in ("adult", "peds")},
            "h": {h["id"]: h["programs"] for h in d["hospitals"]}, "regions": sorted({h["region"] for h in d["hospitals"]})}


def nephrologists_cfg():
    """Nephrologists by region (Dec 14 2026): PSN 2026 counts + PSA 2024 populations for assets/locator-nephrologists.js."""
    d = json.loads(NEPHRO_DATA.read_text(encoding="utf-8"))
    keep = ("key", "name", "psgc", "adult", "peds", "pop")
    # "moved": provinces counted with another region (Negros, Sulu); "outline": shapes drawn as a border only.
    keep += ("moved", "outline")
    return {"regions": [{k: r[k] for k in keep if k in r} for r in d["regions"]], "abroad": d["abroad"], "unspecified": d["unspecified"]}


def nephrologists_table():
    """Readable table of the same numbers (no map needed), with the caveats; the layer's note links here."""
    if not NEPHRO_DATA.exists():
        return ""
    d = json.loads(NEPHRO_DATA.read_text(encoding="utf-8"))
    def r1(n, pop, places=1):
        return "0" if n == 0 else f"{n / pop * 1e6:.{places}f}"
    rows = sorted(d["regions"], key=lambda r: -(r["adult"] + r["peds"]) / r["pop"])
    body = ""
    for r in rows:
        t = r["adult"] + r["peds"]
        flag = ' class="lc-nf-row-zero"' if t == 0 else ""
        body += (f'<tr{flag}><th scope="row">{html.escape(r["name"])}</th><td>{r["adult"]:,}</td><td>{r["peds"]:,}</td><td>{t:,}</td>'
                 f'<td>{r1(r["adult"], r["pop"])}</td><td>{r1(r["peds"], r["pop"], 2)}</td><td>{r1(t, r["pop"])}</td><td>{r["pop"]:,}</td></tr>')
    ta, tp = sum(r["adult"] for r in d["regions"]), sum(r["peds"] for r in d["regions"])
    ua, up, aa, ap = d["unspecified"]["adult"], d["unspecified"]["peds"], d["abroad"]["adult"], d["abroad"]["peds"]
    na, np_ = ta + ua, tp + up
    pop = d["national_pop"]
    body += (f'<tr><th scope="row">No region on record</th><td>{ua}</td><td>{up}</td><td>{ua + up}</td><td colspan="4">Not placed on the map</td></tr>'
             f'<tr class="lc-nf-row-total"><th scope="row">Philippines (excluding abroad)</th><td>{na:,}</td><td>{np_:,}</td><td>{na + np_:,}</td>'
             f'<td>{r1(na, pop)}</td><td>{r1(np_, pop, 2)}</td><td>{r1(na + np_, pop)}</td><td>{pop:,}</td></tr>'
             f'<tr><th scope="row">Abroad</th><td>{aa}</td><td>{ap}</td><td>{aa + ap}</td><td colspan="4">Not counted in rates</td></tr>')
    zero_all = [r["name"] for r in d["regions"] if r["adult"] + r["peds"] == 0]
    zero_peds = [r["name"] for r in d["regions"] if r["peds"] == 0 and r["adult"] > 0]
    gaps = ""
    if zero_all:
        gaps += f'<li><b>No nephrologist listed:</b> {html.escape(" and ".join(zero_all))} (2024 population {sum(r["pop"] for r in d["regions"] if r["name"] in zero_all):,}).</li>'
    if zero_peds:
        gaps += f'<li><b>No pediatric nephrologist listed:</b> {html.escape(" and ".join(zero_peds))}. The nearest listed pediatric nephrologist is in another region.</li>'
    style = ('<style id="lc-nf-table-css">.lc-nf-table-wrap{overflow-x:auto;margin:10px 0}.lc-nf-table{border-collapse:collapse;width:100%;font-size:13.5px}'
             '.lc-nf-table caption{text-align:left;font-weight:700;padding:0 0 6px}.lc-nf-table th,.lc-nf-table td{padding:6px 8px;border-bottom:1px solid var(--border);text-align:right;font-variant-numeric:tabular-nums}'
             '.lc-nf-table th[scope=row],.lc-nf-table thead th:first-child{text-align:left}.lc-nf-table thead th{font-size:12px;vertical-align:bottom}'
             '.lc-nf-row-zero th,.lc-nf-row-zero td{font-weight:700}.lc-nf-row-zero th{box-shadow:inset 3px 0 0 #b42318}'
             'html[data-theme~=dark] .lc-nf-row-zero th{box-shadow:inset 3px 0 0 #f08c8c}.lc-nf-row-total th,.lc-nf-row-total td{font-weight:700;border-top:2px solid var(--border)}'
             '.lc-nf-gaps{margin:8px 0;padding-left:20px}</style>')
    return (style + f'<details class="lc-info-panel" id="lc-nephrologists" style="grid-column:1/-1;scroll-margin-top:80px"><summary>Nephrologists by region (PSN, 2026)</summary><div>'
            f'<p>The Philippine Society of Nephrology (PSN) counts {d["totals"]["adult"]:,} adult and {d["totals"]["peds"]:,} pediatric nephrologists ({d["totals"]["adult"] + d["totals"]["peds"]:,} in all). '
            'Turn on <b>Nephrologists by region</b> under Layers to see the same numbers on the map. Rates are nephrologists per million people (PSA 2024 census), highest first.</p>'
            f'<ul class="lc-nf-gaps">{gaps}</ul>'
            '<div class="lc-nf-table-wrap" tabindex="0" role="region" aria-label="Nephrologists by region table"><table class="lc-nf-table">'
            '<caption>Nephrologists by region, PSN 2026, with rates per million people</caption>'
            '<thead><tr><th scope="col">Region</th><th scope="col">Adult</th><th scope="col">Pediatric</th><th scope="col">All</th>'
            '<th scope="col">Adult per million</th><th scope="col">Pediatric per million</th><th scope="col">All per million</th><th scope="col">2024 population</th></tr></thead>'
            f'<tbody>{body}</tbody></table></div>'
            '<p class="lc-small"><b>Read with care.</b> These are people PSN lists in each region, not a count of nephrologists in full-time practice; '
            'some work in more than one region or part time, and the 118 with no region on record would raise some regional rates. '
            'Pediatric rates are per million people of all ages, not per million children. '
            f'{html.escape(d["negros_note"])} {html.escape(d["sulu_note"])} '
            'Source: Philippine Society of Nephrology, 2026. Population: PSA 2024 Census of Population (July 1, 2024). '
            'The same figures, with national and Asian comparisons, are in the <a href="/health-statistics#nephrologists">Kidney Health Observatory</a>.</p>'
            '</div></details>')


def source_rows(sources):
    rows = []
    for source in sources:
        dates = (f'<span class="lc-source-date">Data as of {fmt_day(source["as_of"])}</span>' if source.get("as_of") else "")
        checked = (f'<small>Checked {fmt_day(source["checked"])}</small>' if source.get("checked") else "")
        note = f'<small>{source["note"]}</small>' if source.get("note") else ""
        rows.append(f'<li><a href="{html.escape(source["url"], quote=True)}" target="_blank" rel="noopener">{source["name"]}</a>{dates}{checked}{note}</li>')
    return '<ul class="lc-sources">' + "".join(rows) + '</ul>'


def icon(paths):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + paths + '</svg>')


def fingerprint(src: Path, check: bool, prune=True):
    b = src.read_bytes()
    name = f"{src.stem}.{hashlib.sha1(b).hexdigest()[:10]}{src.suffix}"
    stale = not (ASSETS / name).exists() or prune and any(
        p.name != name for p in ASSETS.glob(f"{src.stem}.*{src.suffix}") if re.fullmatch(rf"{src.stem}\.[0-9a-f]{{10}}\{src.suffix}", p.name))
    if not check:
        for p in ASSETS.glob(f"{src.stem}.*{src.suffix}"):
            if prune and re.fullmatch(rf"{src.stem}\.[0-9a-f]{{10}}\{src.suffix}", p.name) and p.name != name:
                p.unlink()
        (ASSETS / name).write_bytes(b)
    return name, stale


def fmt_day(iso):
    import datetime as dt
    d = dt.date.fromisoformat(iso)
    months = ("January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December")
    return f"{months[d.month - 1]} {d.day}, {d.year}"


def places_config():
    """Newest dated landmarks/places build (tools/locator/landmarks/build_landmarks.py); None when not built."""
    def newest(folder):
        dirs = sorted(d for d in (DATA_DIR / folder).glob("????-??-??") if (d / "manifest.json").exists())
        return dirs[-1].name if dirs else None
    lm, pl = newest("landmarks"), newest("places")
    if not lm or not pl:
        return None
    return {"landmarks": f"/kidney-care/data/landmarks/{lm}/manifest.json", "landmarksDir": f"/kidney-care/data/landmarks/{lm}/",
            "names": f"/kidney-care/data/places/{pl}/manifest.json", "namesDir": f"/kidney-care/data/places/{pl}/"}



def plan_trip_html(checklist_html=""):
    """"Plan the whole trip" cards (moved from the landing page to the bottom of the map page, William, Dec 7 2026).
    Source: tools/locator/plan_trip.html. Links back to this same page and the privacy card (covered by Your privacy) are dropped."""
    src = (REPO / "tools/locator/plan_trip.html").read_text(encoding="utf-8")
    src = re.sub(r'<article class="dm-scenario"><p class="dm-scenario-tag">Private by design</p>.*?</article>', "", src, flags=re.S)
    src = re.sub(r'<a class="cursor-interaction"[^>]*>.*?</a>', "", src, flags=re.S)
    src = src.replace('<section class="dm-role-section dm-plan-section" aria-labelledby="dm-plan-h">',
                      '<section class="lc-info-panel lc-plan" id="lc-plan" style="grid-column:1/-1" aria-labelledby="dm-plan-h">', 1)
    if checklist_html:   # the "Before you go" cautions live here since the panel was removed (William, Dec 7 2026)
        before = ('<div class="lc-plan-before" aria-labelledby="lc-h-use"><h3 id="lc-h-use">Before you go</h3>'
                  f'<ul class="lc-checklist">{checklist_html}</ul></div>')
        i = src.rstrip().rfind("</section>")
        src = src[:i] + before + src[i:]
    return src.strip()

def page(data_name, meta, js, css, transport_js, hospital_js, financial_js, atlas_js, optional=None, places_js=None, hazards_js=None, views_js=None, boundaries_js=None, nephro_js=None):
    from paper_flight import markup as flight_markup
    flight_js, _ = fingerprint(ASSETS / "locator-flight.js", "--check" in sys.argv)
    zm = meta.get("z")
    attribution = ('Clinics: <a href="' + SOURCE_URL + '" target="_blank" rel="noopener">PhilHealth</a> (' + fmt_day(meta["as_of"]) + ") · "
                   + ('Z Benefits: <a href="' + zm["source"] + '" target="_blank" rel="noopener">PhilHealth</a> (' + fmt_day(zm["as_of"]) + ") · " if zm else "")
                   )   # locator.js adds a basemap credit only when neither the style nor its TileJSON supplies one
    keys = ("mode", "pmtiles", "font", "light", "dark", "credit")
    cfg = {"data": f"/kidney-care/data/{data_name}", "maplibre": MAPLIBRE, "maplibreCss": MAPLIBRE_CSS, "pmtilesJs": PMTILES_JS,
           "basemap": {k: TILES[k] for k in keys}, "attribution": attribution.rstrip(" ·"),
           "financialAssistance": False, "phase3": PHASE_3_ENABLED, "optional": optional or {}, "buildCounts": json.loads((DATA_DIR / "build-counts.json").read_text())["services"],
           "subtitleFuture": SUBTITLE_FUTURE,
           "population": POPULATION_URL, "driveTime": DRIVE_TIME_URL, "report": REPORT_EMAIL, "title": TITLE, "sourceUrl": SOURCE_URL}
    cfg["phoneAreaCodes"] = sorted({code for codes in json.loads((REPO / "data/locator/ph-area-codes.json").read_text())["provinces"].values() for code in codes})
    cfg["cardScript"] = "/assets/" + fingerprint(ASSETS / "locator-card.js", True)[0]
    cfg["phoneScript"] = "/assets/" + fingerprint(ASSETS / "locator-phone.js", True)[0]
    # Reported facility pins (Dec 7 2026): one exact pin and one card for every listing of a facility.
    pins_path = REPO / "data/locator/facility-pins.json"
    if pins_path.exists():
        allpins = json.loads(pins_path.read_text())
        cfg["pins"] = [{k: p[k] for k in ("group", "ids", "x", "y", "label", "checked") if k in p} for p in allpins if not p.get("overture_id")]
        # Overture matches share one label and date, so they ship compact: [x, y, id, id, ...].
        ov = [p for p in allpins if p.get("overture_id")]
        if ov:
            cfg["ovPins"] = {"label": ov[0]["label"], "checked": max(p["checked"] for p in ov),
                             "p": [[round(p["x"], 5), round(p["y"], 5)] + p["ids"] for p in ov],
                             # Official websites from Overture's websites field, by row index (filtered: no social, booking or LGU home pages).
                             "w": {str(i): p["website"] for i, p in enumerate(ov) if p.get("website")}}
    cfg["populationScript"] = "/assets/" + fingerprint(ASSETS / "locator-population.js", True)[0]
    cfg["driveScript"] = "/assets/" + fingerprint(ASSETS / "locator-drive.js", True)[0]
    places = places_config()
    if places and places_js:
        cfg["places"] = places
    if boundaries_js:
        bdir = REPO / "kidney-care/data/boundaries/2026-3q"; braw = (bdir / "boundaries.json").read_bytes()
        bname = f"boundaries.{hashlib.sha1(braw).hexdigest()[:10]}.json"
        for old in bdir.glob("boundaries.*.json"):
            if old.name != bname: old.unlink()
        (bdir / bname).write_bytes(braw)
        cfg["boundaries"] = {"data": f"/kidney-care/data/boundaries/2026-3q/{bname}"}
    if nephro_js and "boundaries" in cfg:
        cfg["nephrologists"] = nephrologists_cfg()
    if hazards_js:
        cfg["hazards"] = {"url": HAZARDS_URL, "preview": HAZARDS_PREVIEW}
    cfg["training"] = training_cfg()
    # Hospital context: immutable fingerprinted JSON, requested only on a hospital card.
    hospital_data = sorted((DATA_DIR / "hospital-context").glob("context.*.json"))
    if len(hospital_data) != 1:
        raise ValueError("Run tools/locator/hospital-context/build.py: expected one context.<hash>.json")
    inquiry_data = sorted(DATA_DIR.glob("hospital-inquiries.*.json"))
    if len(inquiry_data) != 1:
        raise ValueError("Run tools/locator/build_hospital_inquiries.py")
    cfg["hospitalInquiries"] = "/kidney-care/data/" + inquiry_data[0].name
    cfg["hospitalContext"] = "/kidney-care/data/hospital-context/" + hospital_data[0].name
    if TILES["mode"] == "r2":
        cfg["fallback"] = {k: FALLBACK[k] for k in keys}
        cfg["fallbackMs"] = 8000
    n = meta["count"]
    pc = meta["precision"]
    exact = pc.get("facility", 0) + pc.get("building", 0)
    regions = len(meta["regions"])
    z = meta.get("z")
    # PhilHealth Z Benefits layers (Dec 2 2026): chips in the filter row, legend entries, the About-box source
    zlegend = zlead = zstat = zabout = ""
    if z:
        zlegend = ('<span><i class="k-kt"></i>Kidney transplant (PhilHealth Z Benefits)</span>'
                   '<span><i class="k-pd"></i>PD First</span>')
        zlead = (f' Also shown: the {z["transplant"]} hospitals PhilHealth contracts for kidney transplant and the {z["pd"]} hospitals and clinics '
                 f'it contracts for peritoneal dialysis (Z Benefits).')
        zstat = f'<span class="w-stat"><b>{z["transplant"]}</b> transplant</span><span class="w-stat"><b>{z["pd"]}</b> PD</span>'
        zabout = (f'<p>The Z Benefits list has {z["count"]} contracted facilities and covers kidney transplant, post-kidney transplant (adults and children) and peritoneal dialysis (PD First). Some facilities offer both. It has no phone numbers and only street/city addresses; facilities were mapped by name with OpenStreetMap Nominatim and checked inside their city. DOH-licensed transplant centers without a PhilHealth Z contract are not shown.</p>')
    pin = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true">'
           '<circle cx="12" cy="12" r="3.2"/><path d="M12 2.5v3M12 18.5v3M2.5 12h3M18.5 12h3"/><circle cx="12" cy="12" r="7"/></svg>')
    sources = [{"name": "PhilHealth-accredited freestanding dialysis clinics", "url": SOURCE_URL, "as_of": meta["as_of"], "checked": meta["checked"]}]
    if z:
        sources.append({"name": "PhilHealth Z Benefits contracted facilities", "url": z["source"], "as_of": z["as_of"], "checked": z["checked"]})
    sources.append({"name": "Protomaps basemap", "url": "https://protomaps.com", "note": '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors</a> (ODbL) · <a href="https://maplibre.org">MapLibre</a>'})
    sources.extend(SOURCES_EXTRA)  # assistance offices are public (faEnabled in locator.js), so their DSWD/PCSO sources show too
    if not HAZARDS_PREVIEW:
        sources.append(HAZARDS_SOURCE)
    checklist = [
        ('<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3l2 5-2 2a16 16 0 0 0 8 8l2-2z"/>', "Call ahead", f'Most map points mark an area, not the clinic’s door. <span class="lc-source-date">{exact:,} of {n:,} points mark the clinic itself</span>'),
        ('<path d="M4 17 20 7M4 7v10h10"/>', "Straight-line distance", "Distances are as the crow flies; the drive is longer."),
        ('<path d="m12 3 8 4v5c0 5-8 9-8 9s-8-4-8-9V7zM8 12l3 3 5-6"/>', "Coverage can change", "Check with the clinic or PhilHealth before you count on a session being covered."),
        ('<rect x="4" y="7" width="16" height="14" rx="2"/><path d="M9 7V3h6v4M9 12h6M12 9v6"/>', "Traveling or evacuating", 'Bring your dialysis papers and medicine list; ask your unit to call ahead. See the <a href="/guides/travel-dialysis-ckd.html">travel guide</a> and <a href="/guides/typhoon-disaster-preparedness-dialysis.html">typhoon and disaster guide</a>.')]
    if z:
        checklist.append(('<path d="M12 3v18M3 12h18"/>', "Kidney transplant or PD under PhilHealth?", "Markers identify contracted Z Benefits facilities; ask for the Z Benefits coordinator."))
    checklist_html = "".join(f'<li>{icon(paths)}<div><b>{lead}</b><p>{line}</p></div></li>' for paths, lead, line in checklist)
    lock = icon('<rect x="4" y="10" width="16" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3M12 14v3"/>')
    pin_art = icon('<path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 1 1 16 0z"/><circle cx="12" cy="10" r="2.5"/>')
    motif = "".join(f'<span class="kc-pin kc-pin-{i}">{pin_art}<i></i></span>' for i in range(4)) + '<span class="kc-route"></span>'
    counts = {"hd": n, "pd": z.get("pd", 0) if z else 0, "kt": z.get("transplant", 0) if z else 0}
    counts.update({key: value.get("count", 0) for key, value in (optional or {}).items()})
    for key, value in cfg["buildCounts"].items():
        counts["assist-local" if key == "assistance" else key] = value["records"]
    pill_types = [("hd", "Hemodialysis clinics"), ("pd", "PD"), ("kt", "Transplant"), ("yakap", "YAKAP"), ("gamot", "GAMOT"), ("tbdots", "TB-DOTS"), ("assist-local", "Financial assistance · partial coverage")]
    hero_pills = "".join(f'<button type="button" class="w-stat lc-count-pill{" lc-fa-preview" if key == "assist-local" else ""}" data-only="{key}" aria-pressed="false" aria-label="Show only {label}"><b>{counts[key]:,}</b> {label}</button>' for key, label in pill_types)
    quick_starts = "".join(f'<button type="button" id="lc-qs-{key}" data-testid="locator-qs-{key}" class="lc-btn{ " lc-fa-preview" if key == "financial" else ""}" data-journey="{key}" aria-pressed="false">{label}</button>' for key, label in [("dialysis", "I need dialysis"), ("travel", "I’m traveling"), ("primary", "Primary care or medicines"), ("financial", "Financial help"), ("transplant", "Considering transplant")])
    hero = f"""<section class="w-hero lc-hero kc-anim"><div class="w-float" aria-hidden="true">{motif}</div><div class="in">
<div class="w-tag">CONNECT &middot; KIDNEY CARE FINDER</div>
<h2 class="lc-map-brand"><svg class="lc-brand-mark" viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M3.2 14.4c1.8-1.3 4-1.7 6-1.2l3.3.9c.9.3 1.2 1.3.5 1.9-.4.4-1.1.5-1.7.3l-2.4-.6"/><path d="M3.6 19c2.9 1.4 6.7 1.3 9.4-.3l6.6-4.2c.7-.5.9-1.5.3-2.1-.5-.5-1.2-.5-1.8-.2l-3.3 2"/><path d="M13.07 3.37C11.65 2.99 10.33 4.42 9.82 6.32C9.31 8.22 9.74 10.11 11.16 10.5C12.27 10.79 13.39 10.41 13.63 9.54C13.84 8.75 13.07 8.12 13.31 7.25C13.54 6.38 14.52 6.22 14.73 5.42C14.96 4.55 14.18 3.66 13.07 3.37Z"/></svg><span>Kidney Care Finder</span></h2>
<button type="button" id="lc-needs-open" class="lc-btn lc-needs-open" aria-haspopup="dialog" aria-controls="lc-needs" aria-label="Choose what you need"><span class="lc-needs-wide">Choose what you need</span><span class="lc-needs-short" aria-hidden="true">Choose care</span></button>
<dialog id="lc-needs" class="lc-needs" aria-labelledby="lc-needs-title" aria-describedby="lc-needs-description">
<button type="button" class="lc-needs-close" aria-label="Close care choices">×</button>
<h2 id="lc-needs-title">What do you need?</h2><p id="lc-needs-description">A free referral platform for clinicians, patients and care partners. Choose a starting point, or go straight to the map. You can choose one service, a combination or all in Filters.</p>
<div class="lc-quick" data-testid="locator-title-row" role="group" aria-label="What do you need?"><div class="lc-quick-chips">{quick_starts}</div></div>
<details class="lc-tilt-help"><summary>How to tilt the map</summary><div class="lc-tilt-demo" role="img" aria-label="Two fingertips slide upward together, tilting the map from a top view."><svg viewBox="0 0 260 120" aria-hidden="true"><g class="lc-tilt-plane" fill="none" stroke="currentColor" stroke-width="1.5" opacity=".35"><rect x="50" y="12" width="160" height="96" rx="8"/><path d="M90 12v96m40-96v96m40-96v96M50 44h160M50 76h160"/></g><path d="M130 49V17m-9 10 9-10 9 10" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><g class="lc-tilt-fingers" fill="var(--lc-surface)" stroke="currentColor" stroke-width="3"><rect x="104" y="65" width="18" height="38" rx="9"/><rect x="138" y="65" width="18" height="38" rx="9"/></g></svg><p>Place two fingers on the map and slide them upward together for a tilted view. Slide downward to return toward the top view.</p></div></details>
<button type="button" class="lc-btn lc-needs-skip">Skip to map</button>
</dialog>
<script id="lc-quick-start">(function(){{
var d=document.getElementById('lc-needs'),o=document.getElementById('lc-needs-open'),g=d.querySelector('.lc-quick'),key='rcm-locator-welcome-v1';
function seen(){{try{{localStorage.setItem(key,'1');}}catch(e){{}}}}
function close(restore){{seen();if(d.open)d.close();if(restore!==false)o.focus({{preventScroll:true}});}}
function open(){{if(!d.open)d.showModal();}}
window.lcNeeds={{close:close,open:open}};o.addEventListener('click',open);
d.querySelector('.lc-needs-close').addEventListener('click',function(){{close();}});d.querySelector('.lc-needs-skip').addEventListener('click',function(){{close();}});
d.addEventListener('keydown',function(e){{if(e.key!=='Tab')return;var nodes=Array.from(d.querySelectorAll('button,summary')).filter(function(n){{return !n.disabled&&n.getClientRects().length;}}),i=nodes.indexOf(document.activeElement);e.preventDefault();nodes[(i+(e.shiftKey?-1:1)+nodes.length)%nodes.length].focus();}});d.addEventListener('cancel',seen);d.addEventListener('click',function(e){{var r=d.getBoundingClientRect();if(e.target===d&&(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom))close();}});
g.addEventListener('click',function(e){{if(e.target.closest('[data-journey]'))close(false);}},true);
window.lcQuickStart=function(e){{var b=e.target.closest('[data-journey]');if(!b||!g.contains(b))return;e.preventDefault();e.stopImmediatePropagation();window.lcQueuedJourney=b.dataset.journey;g.querySelectorAll('button').forEach(function(x){{x.setAttribute('aria-pressed',String(x===b));x.setAttribute('aria-busy',String(x===b));}});var u=new URL(location.href);u.searchParams.set('show',{{dialysis:'hd,pd',travel:'hd',primary:'yakap,gamot,tbdots',financial:'assist-local',transplant:'kt,laboratories,blood'}}[b.dataset.journey]);history.replaceState(history.state,'',u.pathname+u.search+u.hash);}};g.addEventListener('click',window.lcQuickStart,true);
var welcome=!location.search&&!location.hash;try{{welcome=welcome&&!localStorage.getItem(key);}}catch(e){{welcome=false;}}/* Care pathways are visible above the map; opening the dialog is optional. */
}})();</script>
<p class="w-lead">{SUBTITLE}</p>
<script>(function(){{if(new URLSearchParams(location.search).get("card") === "1") document.documentElement.classList.add("lc-card-link"); document.currentScript.previousElementSibling.textContent = {json.dumps(SUBTITLE_FUTURE)}; document.documentElement.classList.add("lc-fa-enabled");}})();</script>


</div></section>"""
    pathway_icons = {"dialysis": '<path d="M3 12h4l3-8 4 16 3-8h4"/>', "travel": '<rect x="5" y="6" width="14" height="15" rx="3"/><path d="M9 6V3h6v3M9 6v15M15 6v15"/>', "primary": '<path d="M5 3v6a5 5 0 0 0 10 0V3M5 3h2M13 3h2M10 14v3a4 4 0 0 0 8 0v-4"/><circle cx="18" cy="11" r="2"/>', "financial": '<path d="m3 16 4-4 5 1 3-2 3 2-6 7-5-2-3 2M11 8l-3-3a2 2 0 0 1 3-3l1 1 1-1a2 2 0 0 1 3 3l-4 4Z"/>', "transplant": '<path d="M12 21V9M12 14C3 14 4 6 4 6s8-1 8 8M12 10c0-7 8-7 8-7s0 8-8 7M6 21h12"/>'}
    # Jump-to-area chips (Dec 7 2026, Dr. Rivero: the old "What do you need?" tiles duplicated the map's Choose care tile).
    # Highly urbanized cities with their own GDP in PSA's 2024 city product accounts, plus the CALABARZON
    # industrial hubs (Calamba, Batangas City). Ordered north to south.
    areas = [("Baguio", (120.53, 16.36, 120.64, 16.45)), ("Dagupan", (120.30, 16.00, 120.39, 16.09)),
             ("Angeles & Clark", (120.52, 15.10, 120.65, 15.20)), ("Olongapo & Subic", (120.22, 14.78, 120.33, 14.88)),
             ("Metro Manila", (120.90, 14.35, 121.15, 14.78)), ("Calamba", (121.10, 14.15, 121.22, 14.25)),
             ("Lucena", (121.57, 13.90, 121.65, 13.98)), ("Batangas City", (121.00, 13.70, 121.12, 13.82)),
             ("Naga", (123.15, 13.58, 123.24, 13.66)), ("Legazpi", (123.70, 13.11, 123.78, 13.18)),
             ("Tacloban", (124.95, 11.20, 125.03, 11.27)), ("Iloilo", (122.50, 10.66, 122.62, 10.76)),
             ("Bacolod", (122.92, 10.62, 123.00, 10.71)), ("Metro Cebu", (123.82, 10.24, 124.05, 10.40)),
             ("Puerto Princesa", (118.70, 9.70, 118.80, 9.79)), ("Butuan", (125.50, 8.90, 125.58, 8.98)),
             ("Cagayan de Oro", (124.55, 8.40, 124.72, 8.53)), ("Iligan", (124.20, 8.19, 124.28, 8.26)),
             ("Davao", (125.45, 6.98, 125.70, 7.20)), ("Zamboanga", (122.00, 6.88, 122.15, 6.98)),
             ("General Santos", (125.13, 6.07, 125.22, 6.16)), ("Whole country", (116.9, 4.5, 126.7, 21.2))]
    pathways = ('<section class="lc-pathways lc-jump" aria-labelledby="lc-pathways-title"><div class="lc-jump-row">'
                '<h2 id="lc-pathways-title">Jump to an area</h2><div class="lc-jump-chips">')
    for label, bb in areas:
        pathways += f'<button type="button" class="lc-jump-chip" data-bbox="{",".join(str(v) for v in bb)}">{label}</button>'
    pathways += '</div></div><p id="lc-pathway-note" class="lc-jump-note" aria-live="polite">Tap an area to move the map there. Then pick a pin or open Centers.</p></section>'
    pathways += """<script>(function(){var note=document.getElementById('lc-pathway-note');document.querySelectorAll('.lc-jump-chip').forEach(function(b){b.addEventListener('click',function(){var bb=b.dataset.bbox.split(',').map(Number),rm=matchMedia('(prefers-reduced-motion:reduce)').matches;document.getElementById('lc-app').scrollIntoView({block:'start',behavior:rm?'instant':'smooth'});var n=0;(function go(){var m=window.RCMLocator&&RCMLocator.map&&RCMLocator.map();if(m&&m.loaded()){m.fitBounds([[bb[0],bb[1]],[bb[2],bb[3]]],{padding:24,animate:!rm,duration:rm?0:900});note.textContent='Showing '+b.textContent+'. Pick a pin or open Centers.';}else if(n++<40)setTimeout(go,250);})();});});})();</script>"""
    # Match the hydrated grid before the data request finishes (including assistance).
    show_types = [("hd", "Hemodialysis"), ("pd", "PD"), ("kt", "Transplant"),
                  ("yakap", "YAKAP primary care"), ("gamot", "GAMOT providers"), ("tbdots", "TB-DOTS"),
                  ("assist-local", "Financial assistance"), ("hospitals", "Hospitals"),
                  ("laboratories", "Clinical laboratories"), ("blood", "Blood service facilities"),
                  ("ambulance", "Ambulance providers"),
                  ("abtc", "Animal bite centers"), ("hiv", "HIV care hubs"),
                  ("asc", "Ambulatory surgical clinics"), ("cancer", "Cancer screening & care")]
    show_html = "".join(
        f'<div class="lc-show-choice{" lc-fa-preview" if key == "assist-local" else ""}">'
        f'<button type="button" class="lc-chip" data-type="{key}" aria-pressed="{str(key in ("hd", "pd", "kt")).lower()}">'
        '<svg class="lc-marker-icon" aria-hidden="true" viewBox="0 0 52 52"></svg>'
        f'<span class="lc-show-label">{label}</span><span class="lc-show-count"></span></button>'
        '</div>'
        for key, label in show_types)
    tab_arrow = icon('<path d="M15 6l-6 6 6 6"/>')
    pull_tabs = "".join(
        f'<button type="button" id="lc-tab-{side}" class="atl-tab atl-tab-{side}" aria-controls="lc-{target}" aria-expanded="false" aria-label="Open {label.lower()}"><span>{label}</span>{tab_arrow}</button>'
        for side, target, label in [("l", "centers", "Centers"), ("r", "details", "Filters")])
    years = sorted({"2026", "2027", "2028"})
    app = f"""<main class="lc-main" id="lc">
<section class="lc-page-hero"><div class="lc-ph-fx" aria-hidden="true"><span class="lc-ph-atm"></span><span class="lc-ph-grid"></span><span class="lc-ph-guides"><i></i><i></i><i></i></span></div><div class="lc-ph-copy"><a class="lc-ph-eyebrow" href="/kidney-care/">Find Kidney Care · Across the Philippines</a><h1>Choose your <em>next step.</em></h1><div class="lc-ph-line" aria-hidden="true"></div><p>Find services, explore locations, and connect with care teams.</p><form class="lc-hero-find" id="lc-hero-find" role="search" action="#finder"><label for="lc-hero-q">Find care near a city, street, landmark or clinic</label><div class="lc-hf-row"><input id="lc-hero-q" type="search" placeholder="e.g. Davao City or Cebu Doctors" autocomplete="off" enterkeyhint="search"><button type="submit">Search the map</button></div><a class="lc-hf-jump" href="#finder">Go straight to the map<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5v14M6 13l6 6 6-6"/></svg></a></form><button type="button" class="lc-trip-start" data-journey="travel">Plan a dialysis trip</button><p class="lc-trip-note">Find care near your stay. Confirm a dialysis session with the center before booking your trip.</p><aside class="lc-ph-xpl" aria-label="How Kidney Care Finder works"><p class="lc-ph-k">Watch how it works</p>{xe.card("kidney-care", "kc-hero-explainer")}</aside></div>{flight_markup()}</section>
{pathways}
<div class="lc-workspace" id="finder"><script>(function(){{var h=document.querySelector(".site-header");if(h)document.documentElement.style.setProperty("--lc-header-height",h.getBoundingClientRect().height+"px");}})();</script>
<div class="lc-protip" id="lc-protip" role="note"><p><span class="lc-protip-tag">Pro tip</span> Tap <button type="button" class="lc-protip-btn" data-protip-expand aria-label="Expand map now"><svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="9" width="6" height="6" rx="1.5"/><path d="M8 8 3 3m0 5V3h5M16 8l5-5m-5 0h5v5M8 16l-5 5m0-5v5h5M16 16l5 5m-5 0h5v-5"/></svg></button> <b>Expand map</b> at the top right of the map to lock the map on your screen, so moving the map never scrolls the page. Tap it again to go back.</p><button type="button" class="lc-protip-x" data-protip-close aria-label="Hide this tip">&times;</button></div><script>(function(){{var t=document.getElementById("lc-protip");try{{if(localStorage.getItem("lc-protip-expand")==="0")t.hidden=true;}}catch(e){{}}t.addEventListener("click",function(e){{if(e.target.closest("[data-protip-close]")){{t.hidden=true;try{{localStorage.setItem("lc-protip-expand","0");}}catch(x){{}}return;}}if(e.target.closest("[data-protip-expand]")){{var b=document.getElementById("lc-fullscreen");if(b)b.click();}}}});}})();</script>
<div class="lc-app" id="lc-app">
  <section class="lc-centers atl-panel" id="lc-centers" data-testid="locator-index" aria-label="Centers" inert aria-hidden="true"><div class="lc-bar" id="lc-bar">
    <form class="lc-search" data-testid="locator-search-row" role="search" onsubmit="return false">
      <label class="lc-vh" for="lc-q">Search clinics by name, city or province, or a street or landmark</label>
      <input class="lc-q" id="lc-q" type="search" placeholder="Search a street, landmark, city or clinic" autocomplete="off" enterkeyhint="search">
      <button type="button" class="lc-btn lc-search-clear" id="lc-search-clear" aria-label="Clear search" title="Clear search" hidden>&times;</button>
      <button type="button" class="lc-near" id="lc-near" aria-label="Near me" title="Near me" aria-pressed="false">{pin}</button>
    </form>

  </div>
  <section class="lc-panel" id="lc-panel" aria-label="Clinic list and center details">
    <div class="lc-panelhead">
      <h2 class="lc-listhead" id="lc-listhead" tabindex="-1"><span id="lc-count" data-testid="locator-count-note">Loading {n:,} clinics&hellip;</span></h2>
      <button type="button" id="lc-favorites-toggle" class="lc-btn lc-favorites-toggle" data-act="favorites-toggle" aria-expanded="false" aria-controls="lc-favorites" aria-label="Favorites, 0 saved centers">★ <span>Favorites (0)</span></button>
    </div>
    <section id="lc-favorites" class="lc-favorites" aria-label="Favorites" hidden><p class="lc-small">Saved in this browser on this device. Saving does not book treatment.</p><ul id="lc-saved"><li>No favorites yet. Tap a center’s star to save it.</li></ul></section>
  <div class="lc-card" id="lc-card" role="region" aria-label="Center details" hidden></div>
    <div class="lc-scroll"><ol class="lc-list" id="lc-list" aria-labelledby="lc-listhead"></ol>
    <p id="lc-coverage" class="lc-small" hidden></p><div id="lc-hidden-matches" class="lc-small" hidden></div><div class="lc-msg" id="lc-msg" hidden></div>
    </div>
      <div class="lc-ptools"><label><input type="checkbox" id="lc-area"> Only results in the map view</label>
        <button type="button" class="lc-linkbtn" id="lc-printbtn">Print this list</button></div>

  </section></section>
  <a class="lc-skip" href="#lc-listhead">Skip the map</a>
  <div class="lc-mapwrap" role="region" aria-label="Map of clinics. The same clinics are in the list.">{hero}{pull_tabs}
    <div id="lc-map" data-testid="locator-map"></div>
    <details id="lc-pop-map-legend" data-testid="locator-pop-legend" class="lc-pop-map-legend" hidden aria-label="Population legend"><summary>Population key</summary><b>People per listed HD clinic</b><div id="lc-pop-map-ranges" class="lc-pop-legend"></div><small>No clinic listed is not proof of no service. Call the provincial hospital to check.</small></details>
    <p class="lc-mapmsg" id="lc-mapmsg" hidden></p>

  </div>
  <aside class="lc-details atl-panel" id="lc-details" data-testid="locator-filters" aria-label="Filters" inert aria-hidden="true">
    <div class="lc-filter-body">
    <h2>Filters</h2>
      <h3>Show <small>in this view</small></h3><div id="lc-show" class="lc-chips" role="group" aria-label="Show facility types">{show_html}</div>
      <p class="lc-small">Select services to update results. Unmapped listings appear when searching or filtering by region; they have no map pin.</p>
      <div id="lc-assistance-options" hidden></div><p id="lc-filter-note" class="lc-small"></p>
    <div id="lc-service-filters">
    <div class="lc-filters" role="group" aria-label="Filters">
      <details class="lc-more" id="lc-more" open><summary>More filters</summary><div class="lc-more-in">
      <label class="lc-vh" for="lc-region">Region</label><select class="lc-sel" id="lc-region"><option value="">All regions</option></select>
      <label class="lc-vh" for="lc-prov">Province or city</label><select class="lc-sel" id="lc-prov"><option value="">All provinces</option></select>
      <label class="lc-vh" for="lc-muni">Municipality</label><select class="lc-sel" id="lc-muni" disabled><option value="">Choose a province first</option></select>
      <label class="lc-vh" for="lc-sector">Private or government</label><select class="lc-sel" id="lc-sector"><option value="">All ownership</option><option value="P">Private</option><option value="G">Government</option></select>
        <label class="lc-vh" for="lc-year">Accreditation listed through</label><select class="lc-sel" id="lc-year"><option value="">Any year</option>{"".join(f'<option value="{y}">Through {y}</option>' for y in years)}</select>
        <label class="lc-vh" for="lc-prec">Location precision</label><select class="lc-sel" id="lc-prec"><option value="">All locations</option><option value="exact">Exact building only</option></select>
      <label class="lc-vh" for="lc-training">Nephrology fellowship training</label><select class="lc-sel" id="lc-training" style="grid-column:1/-1"><option value="">Fellowship training: any</option><option value="all">Nephrology training hospitals</option><option value="adult">Adult nephrology training</option><option value="peds">Pediatric nephrology training</option></select>
      <p class="lc-small" id="lc-training-note" style="grid-column:1/-1;margin:0" hidden></p>
      </div></details>
    </div>
    </div>
<div class="lc-layer-heading"><h2>Layers</h2><p class="lc-small">Add context to the map. Layers never change your results.</p></div>
<div class="lc-layers" id="lc-layers">
      <div id="lc-marker-layers"></div><div id="lc-kidney-layers"></div>
      <section id="lc-support" hidden><h3>Support near you</h3><div id="lc-support-layers"></div></section>
      <div id="lc-view-layers"></div><div id="lc-transport-layers"></div><div id="lc-places-layers"></div><div id="lc-hazard-layers"></div><div id="lc-boundary-layers"></div><div id="lc-population-layers"></div><div id="lc-workforce-layers"></div></div>
      <details class="lc-key-fold" id="lc-key-fold"><summary>Marker key</summary><div class="lc-legend" id="lc-key-content"><span><i class="k-p"></i>Private</span><span><i class="k-g"></i>Government</span><span><i class="k-r"></i>Approximate area</span><span class="k-c-item"><i class="k-c">3</i>Several clinics</span>{zlegend}</div></details>
    </div>
    <div class="lc-filter-actions"><button type="button" class="lc-btn" id="lc-clear">Reset</button><button type="button" class="lc-btn lc-primary" id="lc-apply">Show results</button></div>
  </aside>
  <p class="lc-vh" id="lc-live" aria-live="polite" role="status"></p>
</div>
</div>
<noscript><p class="lc-noscript">This tool needs JavaScript. The same clinics are in <a href="{SOURCE_URL}">PhilHealth&rsquo;s list of accredited freestanding dialysis clinics</a>.</p></noscript>
<section class="lc-information" id="lc-about-tool" aria-label="Using the finder and understanding its data"><div class="lc-about">
{plan_trip_html(checklist_html)}
<section class="lc-info-panel" id="lc-hospital-coverage" style="grid-column:1/-1;scroll-margin-top:80px" aria-labelledby="lc-hospital-coverage-title">
  <header class="lc-preview-heading"><h2 id="lc-hospital-coverage-title">Hospital-based services and our sources</h2></header>
  <div class="lc-info-body">
    <p><strong>This directory is not a complete list of hospital-based kidney services.</strong> The initial hemodialysis list comes from PhilHealth&rsquo;s freestanding dialysis clinics. Hospital-based units may be missing. Peritoneal dialysis and transplant listings use kidney-related PhilHealth Z Benefits contracts, supplemented by Department of Health (DOH) National Health Facility Registry records.</p>
    <p>A missing listing does not mean a hospital lacks the service or PhilHealth accreditation. General hospital accreditation, DOH licensing, and a contract for a specific Z Benefits package are separate. A hospital listing or level alone does not confirm the dialysis modality, current operation, available slots, or benefit coverage.</p>
    <p><strong>What hospital levels mean:</strong> DOH&rsquo;s licensing assessment tools require a dialysis clinic for Level 3 general hospitals; Level 1 and Level 2 hospitals may opt to provide one. The Level 3 tool specifies hemodialysis, peritoneal dialysis, or both. Level 3 hospitals from the DOH NHFR are included in hemodialysis searches as hospital inquiries, with a separate count and a call-to-confirm label when no HD listing is linked. Level 1 and Level 2 hospitals are not automatically included. Hospital level alone does not establish an HD or PD service, current availability, or PhilHealth dialysis accreditation. Confirm the service and coverage directly with the hospital.</p>
    <ul>
      <li><a href="https://www.philhealth.gov.ph/partners/providers/facilities/accredited/FDC_093026.pdf" target="_blank" rel="noopener">PhilHealth freestanding dialysis clinics</a>, <a href="https://www.philhealth.gov.ph/partners/providers/facilities/accredited/HOSP_093026.pdf" target="_blank" rel="noopener">accredited hospitals</a>, and <a href="https://www.philhealth.gov.ph/partners/providers/facilities/contracted/20260930_ContractedZBen.pdf" target="_blank" rel="noopener">Z Benefits contracted facilities</a> &mdash; September 30, 2026 lists.</li>
      <li><a href="https://nhfr.doh.gov.ph/VActivefacilitiesList" target="_blank" rel="noopener">DOH National Health Facility Registry</a> &mdash; additional facility and service records; see source dates below.</li>
      <li><a href="https://hfsrb.doh.gov.ph/wp-content/uploads/2021/05/Hospital-Assessment-Tool.pdf#page=4" target="_blank" rel="noopener">DOH hospital assessment tool, Part I, page 4</a>, and <a href="https://hfsrb.doh.gov.ph/wp-content/uploads/2021/06/DOH-HOS-LTO-AT-L3-PIV-rev1-4232018-18pages.pdf#page=14" target="_blank" rel="noopener">Level 3 assessment tool, Part IV, page 14</a> &mdash; hospital-level requirements and dialysis modalities.</li>
    </ul>
    <p>Missing a hospital-based service? Send the facility name, service, and an official source or unit contact to <a href="mailto:{REPORT_EMAIL}">{REPORT_EMAIL}</a>. Corrections are checked before publication. Source and hospital-level requirements reviewed December 6, 2026.</p>
  </div>
</section>
{nephrologists_table() if nephro_js else ""}<details class="lc-info-panel"><summary>Counts and coverage</summary><div class="lc-source-totals">{hero_pills}<span class="lc-small">{regions} regions · PhilHealth list of {fmt_day(meta["as_of"])}</span></div><p id="lc-record-counts">PhilHealth totals count accreditation records per program. One facility may offer YAKAP, GAMOT and TB-DOTS: it has one pin with all program badges and appears when any of its programs is shown. Record totals can exceed unique facilities. Possible duplicates remain separate.</p><p>National totals count source service records; financial assistance is partial coverage. Show counts are unique loaded places in this view, after search and location filters. Unloaded types show labeled source-record totals; activation shows “Loading…” until filtered counts are ready. Service totals overlap and cannot be added: 106 Z Benefits package rows become 72 facilities, including 16 with both PD and transplant and 10 linked to HD clinics. GAMOT retains two identical source entries. Same-place services may share one card; ambiguous branches stay separate. HD covers listed freestanding clinics, not all hospital units. Assistance includes hospital badges and lookup-only offices, not just mapped offices.</p></details>
  <details class="lc-info-panel"><summary id="lc-h-data">Sources and location accuracy</summary><div>
    {source_rows(sources)}
    <p>Drive times (when enabled): openrouteservice 9.10 on OpenStreetMap (ODbL). Estimated 30, 60, and 90 minutes by car toward precisely located centers; no ferries.</p>
    <details class="lc-more" id="lc-about-list"><summary>About this list</summary>
    <p>The PhilHealth freestanding dialysis list does not include hospital-based units; supplemental records do not provide complete hospital-based coverage. See <a href="#lc-hospital-coverage">hospital-based services and our sources</a>. Locations were geocoded with OpenStreetMap Nominatim and PSGC 2026-3Q boundaries, then checked inside each city or municipality. {BOUNDARIES}. Each clinic card identifies whether its point marks the building, street, barangay, city or town center.</p>
    {zabout}
    <p>Population areas cover provinces and highly urbanized cities (including NCR cities and Pateros). HD clinic counts are the freestanding hemodialysis clinics in this list located inside each area.</p>
    <p><b>Wrong details?</b> Open the clinic and tap &ldquo;Report wrong details&rdquo;, or write to <a href="mailto:{REPORT_EMAIL}">{REPORT_EMAIL}</a>. Corrections are checked before they appear.</p>
    </details>
  </div></details>
  <details class="lc-info-panel"><summary id="lc-h-priv">Your privacy</summary><div>
    <div class="lc-privacy">{lock}<p>Near me asks for your location only when you tap it and uses it on this device only; it is never sent to us or stored.<br>Searches are not logged. Street and landmark suggestions are looked up in this browser from files on this site, so what you type is never sent anywhere.<br>Opening a center card loads its 5-day forecast from Open-Meteo, a free weather service, which receives that center's map position, never yours.<br>Satellite view loads imagery from EOX only when you choose it; EOX sees the map area shown, not your location or searches.</p></div>
    <details class="lc-more"><summary>Map connections</summary><p>The map background loads from {TILES["host"]}, which sees the map area you view (after &ldquo;Near me&rdquo;, the area around you) but not your exact location.</p></details>
  </div></details>
</div></section>
<div id="lc-print" aria-hidden="true"></div>
<div class="lc-toast" id="lc-toast" role="status" aria-live="polite"></div>
</main>"""
    og = OG_IMAGE if (REPO / OG_IMAGE).exists() else OG_FALLBACK
    jsonld = json.dumps({"@context": "https://schema.org", "@type": "WebApplication", "name": "Find Kidney Care",
                         "url": URL, "description": DESC, "applicationCategory": "HealthApplication", "operatingSystem": "Any",
                         "isAccessibleForFree": True, "inLanguage": "en",
                         "publisher": {"@type": "Organization", "name": "Renal Care Matters", "url": SITE + "/"},
                         "isBasedOn": {"@type": "Dataset", "name": "PhilHealth List of Accredited Freestanding Dialysis Clinics",
                                       "url": SOURCE_URL, "dateModified": meta["as_of"]}}).replace("</", "<\\/")
    head = f"""<title>{TITLE}</title>
<meta name="description" content="{html.escape(DESC)}">
<link rel="canonical" href="{URL}">
<meta property="og:type" content="website">
<meta property="og:title" content="Find Kidney Care">
<meta property="og:description" content="{html.escape(SOCIAL_DESC)}">
<meta property="og:url" content="{URL}">
<meta property="og:image" content="{SITE}/{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Kidney Care Finder: dialysis, transplant, YAKAP, GAMOT, TB-DOTS, hospitals, labs, blood stations, ambulance and financial assistance in the Philippines">
<meta property="og:locale" content="en_PH">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Find Kidney Care">
<meta name="twitter:description" content="{html.escape(SOCIAL_DESC)}">
<meta name="twitter:image" content="{SITE}/{og}">
<script type="application/ld+json">{jsonld}</script>"""
    import hero_title
    tcss = f'<style id="hx-title-css">{hero_title.css("kidney-care/index.html")}</style>\n'
    # The same Atlas panel foundation is emitted before paint to reserve its geometry.
    atlas_source = (ASSETS / "locator-drawers.js").read_text(encoding="utf-8")
    panel_css = re.search(r"var PANEL_CSS = '([^']+)';", atlas_source).group(1)
    css_tags = f'<style id="atl-panel-css">{panel_css}</style>\n<link rel="stylesheet" href="/assets/{css}">\n' + tcss + xe.CSS
    cfg_json = json.dumps(cfg, separators=(",", ":")).replace("</", "<\\/")
    tail = (f'<script type="application/json" id="lc-cfg">{cfg_json}</script>\n'
            f'<script src="/assets/{atlas_js}" defer></script>\n'
            f'<script src="/assets/{js}" defer></script>\n'
            f'<script src="/assets/{flight_js}" defer></script>\n'
            f'<script src="/assets/{transport_js}" defer></script>\n'
            + (f'<script src="/assets/{places_js}" defer></script>\n' if places_js and "places" in cfg else '')
            + (f'<script src="/assets/{hazards_js}" defer></script>\n' if hazards_js else '')
            + (f'<script src="/assets/{boundaries_js}" defer></script>\n' if boundaries_js else '')
            + (f'<script src="/assets/{nephro_js}" defer></script>\n' if nephro_js and "nephrologists" in cfg else '')
            + (f'<script src="/assets/{views_js}" defer></script>\n' if views_js else '') +
            f'<script src="/assets/{financial_js}" defer></script>\n'
            f'<script src="/assets/{hospital_js}" defer></script>' + xe.JS)
    import patch_hero_wash
    rendered = bw.shell("kidney-care/map/index.html", head, css_tags, app, tail)
    rendered = rendered.replace("<html ", '<html data-rc-wide="1" data-rc-theme-scope="finder" ', 1)
    rendered = rendered.replace("display=swap", "display=optional")
    # Locator-only: system typography avoids font downloads and late text reflow.
    rendered = re.sub(r'<link[^>]+(?:fonts.googleapis.com|fonts.gstatic.com)[^>]*>', '', rendered)
    rendered = re.sub(r'(<script src="/assets/site-nav[^" ]*"(?![^>]*\bdefer\b))', r'\1 defer', rendered)
    rendered = rendered.replace('</head>', '<style id="lc-critical-type">body,#lc-app,.lc-hero h1,.lc-hero .hx-title{font-family:Arial,Helvetica,sans-serif!important}@media(max-width:1180px){html:has(#lc-app):has(#hx-title-css) body .w-hero.lc-hero h1{font:800 24px/30px Arial,Helvetica,sans-serif!important;letter-spacing:-.035em!important}html:has(#lc-app):has(#hx-title-css) body .w-hero.lc-hero *{font-family:Arial,Helvetica,sans-serif!important}}@media(max-width:640px) and (orientation:landscape){html:has(#lc-app):has(#hx-title-css) body .w-hero.lc-hero h1{font-size:20px!important;line-height:24px!important}}</style></head>')
    # Inline only this page's dim rules; the shared remainder never blocks paint.
    dim_ids = set((re.findall(r"data-dimg','([^']*)'", rendered) or [""])[0].split())
    dim_rules = []
    for rule in (ASSETS / "theme-dim.css").read_text(encoding="utf-8").splitlines():
        if rule.startswith("html["):
            ids = set(re.findall(r'data-dimg~="([^\"]+)"', rule))
            if not ids or ids & dim_ids:
                dim_rules.append(rule)
    rendered = rendered.replace("</head>", '<style id="lc-critical-dim">' + "\n".join(dim_rules) + '</style></head>')
    rendered = rendered.replace('id="rc-dim-css" rel="stylesheet"', 'id="rc-dim-css" rel="stylesheet" media="print" onload="this.media=String.fromCharCode(97,108,108)"')
    rendered = patch_hero_wash.title(rendered, "kidney-care/index.html")
    import patch_site_nav
    rendered = patch_site_nav.patch_text(rendered, patch_site_nav.script_tag())
    from tools.brand.identity import version_identity_links
    return version_identity_links(patch_hero_wash.patch(rendered, r'<section class="w-hero lc-hero kc-anim">', ".w-hero.kc-anim"))


def main():
    check = "--check" in sys.argv
    # The live UI loads these companions, not the combined FDC payload. Keep
    # source edits (including reviewed merges) synchronized on every page build.
    from blood.build import sync as sync_blood
    sync_blood(check)
    from build_kidney_lazy import build as kidney_payloads
    from build_counts import build as service_counts
    from compact import encode
    from build_hospital_inquiries import build as hospital_inquiries
    inquiry_path, inquiry_content = hospital_inquiries()
    if not check:
        for old in DATA_DIR.glob("hospital-inquiries.*.json"):
            if old != inquiry_path:
                old.unlink()
    companions = {DATA_DIR / name: encode(payload) for name, payload in kidney_payloads().items()}
    companions[inquiry_path] = inquiry_content
    counts = (json.dumps(service_counts(), ensure_ascii=False, indent=2) + "\n").encode()
    companions.update({DATA_DIR / "build-counts.json": counts, REPO / "data/locator/build-counts.json": counts})
    for path, content in companions.items():
        if check:
            assert path.exists() and path.read_bytes() == content, f"Stale live Finder data: {path}"
        else:
            path.write_bytes(content)
    from build_share_card import build as build_share_card
    share_stale = build_share_card(SUBTITLE, check)
    data = sorted(DATA_DIR.glob("fdc.*.json"))
    if len(data) != 1:
        sys.exit(f"expected one kidney-care/data/fdc.<hash>.json, found {len(data)}: run tools/locator/build_locator_data.py")
    payload = json.loads(data[0].read_text(encoding="utf-8"))
    meta = payload["meta"]
    # Match services(): transplant includes all kidney-transplant Z packages.
    meta = dict(meta, count=len(payload["c"]))
    if payload.get("z"):
        meta["z"] = dict(meta["z"], transplant=sum(any(v.startswith("kt") for v in row.get("zp", [])) for row in payload["z"]), pd=sum("pd" in row.get("zp", []) for row in payload["z"]))
    _, population_stale = fingerprint(ASSETS / "locator-population.js", check)
    _, drive_stale = fingerprint(ASSETS / "locator-drive.js", check)
    _, card_stale = fingerprint(ASSETS / "locator-card.js", check)
    _, phone_stale = fingerprint(ASSETS / "locator-phone.js", check)
    js, s1 = fingerprint(ASSETS / "locator.js", check)
    css, s2 = fingerprint(ASSETS / "locator.css", check)
    transport_js, transport_stale = fingerprint(ASSETS / "locator-transport.js", check)
    places_js, places_stale = fingerprint(ASSETS / "locator-places.js", check)
    hazards_js, hazards_stale = fingerprint(ASSETS / "locator-hazards.js", check)
    boundaries_js, boundaries_stale = fingerprint(ASSETS / "locator-boundaries.js", check)
    nephro_js, nephro_stale = fingerprint(ASSETS / "locator-nephrologists.js", check)
    views_js, views_stale = fingerprint(ASSETS / "locator-views.js", check)
    hospital_js, hospital_stale = fingerprint(ASSETS / "locator-hospital-context.js", check)
    financial_js, financial_stale = fingerprint(ASSETS / "locator-financial-assistance.js", check)
    atlas_js, atlas_stale = fingerprint(ASSETS / "locator-drawers.js", check)
    optional, optional_stale = {}, False
    for kind in ("yakap", "gamot", "assist-local", "abtc", "hiv", "asc", "cancer"):
        optional[kind] = {}
        for suffix in ((kind + "-first" if kind in ("yakap", "gamot") else kind), kind + "-index"):
            source = DATA_DIR / kind / (suffix + ".json")
            if not source.exists():
                continue
            content = source.read_bytes()
            if suffix in (kind, kind + "-first"):
                optional[kind]["count"] = json.loads(content).get("meta", {}).get("count", len(json.loads(content).get("records", [])))
            name = suffix + "." + hashlib.sha1(content).hexdigest()[:10] + ".json"
            target = source.with_name(name)
            old = list(source.parent.glob(suffix + ".??????????.json"))
            optional_stale |= not target.exists() or any(v != target for v in old)
            if not check:
                target.write_bytes(content)
                for previous in old:
                    if previous != target:
                        previous.unlink()
            optional[kind]["index" if suffix.endswith("-index") else "data"] = "/kidney-care/data/" + kind + "/" + name
    # Supplemental address tokens keep hidden-type address search compact and lazy.
    for kind in ("yakap", "gamot", "assist-local", "abtc", "hiv", "asc", "cancer"):
        source = DATA_DIR / kind / (kind + ".json")
        if not source.exists():
            continue
        records = json.loads(source.read_bytes()).get("records", [])
        content = json.dumps([[row["id"], row.get("a")] for row in records if row.get("a")], ensure_ascii=False, separators=(",", ":")).encode()
        name = kind + "-addresses." + hashlib.sha1(content).hexdigest()[:10] + ".json"
        target = source.with_name(name)
        previous = list(source.parent.glob(kind + "-addresses.??????????.json"))
        optional_stale |= not target.exists() or any(path != target for path in previous)
        if not check:
            target.write_bytes(content)
            for path in previous:
                if path != target:
                    path.unlink()
        optional[kind]["addresses"] = "/kidney-care/data/" + kind + "/" + name
    national_dir = DATA_DIR / "financial-assistance"
    manifest_path = national_dir / "manifest.json"
    if manifest_path.exists():
        manifest = json.loads(manifest_path.read_text())
        index = []
        for shard in manifest.get("shards", []):
            for feature in json.loads((national_dir / shard["file"]).read_text())["features"]:
                record = feature["properties"]
                index.append([record["id"], record["name"], record.get("address") or "", "assist-local"])
        content = json.dumps(index, ensure_ascii=False, separators=(",", ":")).encode()
        name = "assistance-index." + hashlib.sha1(content).hexdigest()[:10] + ".json"
        target = national_dir / name
        previous = list(national_dir.glob("assistance-index.??????????.json"))
        optional_stale |= not target.exists() or any(path != target for path in previous)
        if not check:
            target.write_bytes(content)
            for path in previous:
                if path != target:
                    path.unlink()
        optional["assist-local"]["nationalIndex"] = "/kidney-care/data/financial-assistance/" + name
        optional["assist-local"]["count"] = optional["assist-local"].get("count", 0) + sum(manifest.get("counts", {}).values())
    text = page(data[0].name, meta, js, css, transport_js, hospital_js, financial_js, atlas_js, optional, places_js, hazards_js, views_js, boundaries_js, nephro_js)
    from build_landing import build as build_landing
    landing_stale = build_landing(check)
    stale = landing_stale or population_stale or drive_stale or card_stale or phone_stale or optional_stale or share_stale or atlas_stale or s1 or s2 or transport_stale or places_stale or hazards_stale or boundaries_stale or nephro_stale or views_stale or hospital_stale or financial_stale or not OUT.exists() or OUT.read_text(encoding="utf-8") != text
    if check:
        print("locator page:", "stale" if stale else "current")
        sys.exit(1 if stale else 0)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(text, encoding="utf-8")
    print(f"locator map + landing: kidney-care/map/index.html ({js}, {css}, data {data[0].name}, {meta['count']} clinics, basemap {TILES['mode']})")


if __name__ == "__main__":
    main()
