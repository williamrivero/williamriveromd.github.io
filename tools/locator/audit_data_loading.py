#!/usr/bin/env python3
"""Record gzip budgets and the read-only loading contract of the current page."""
import csv
import gzip
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT/'tools/locator/reports'


def main():
    html=(ROOT/'kidney-care/index.html').read_text()
    cfg=json.loads(re.search(r'<script[^>]*id="lc-cfg"[^>]*>(.*?)</script>',html,re.S)[1])
    scripts=re.findall(r'<script[^>]+src="([^"]*locator[^\"]*\.js)"',html)
    rows=[]
    for p in sorted((ROOT/'kidney-care/data').rglob('*.json')):
        url='/'+str(p.relative_to(ROOT))
        if url==cfg['data']:phase='startup: full HD/PD/transplant records'
        elif p.name=='nhfr-counts.json':phase='startup idle: counts'
        elif p.name=='build-counts.json':phase='build-time input: services embedded in HTML config'
        elif p.name.startswith('kidney-'):phase='new additive lazy contract: UI adoption pending'
        elif p.name=='nhfr-water-labs-about.json':phase='About water-lab fold toggle'
        elif 'hospital-context' in url:phase='hospital card context'
        elif 'transport' in url:phase='Transport activation / nearby transport'
        elif 'detail-' in p.name:phase='record selection: detail shard'
        elif '-index' in p.name or '-addresses' in p.name:phase='search / Near me / active-type query'
        elif '-compact-' in p.name:phase='type activation: first region; other regions after activation'
        else:phase='type activation / builder or compatibility alias (see manifest references)'
        raw=p.read_bytes()
        rows.append(dict(url=url,phase=phase,raw_bytes=len(raw),gzip_bytes=len(gzip.compress(raw,mtime=0))))
    OUT.mkdir(parents=True,exist_ok=True)
    with (OUT/'r8-data-file-inventory.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    size={r['url']:r for r in rows}
    def table(urls):
        return '\n'.join('| '+u+' | '+str(size[u]['raw_bytes'])+' | '+str(size[u]['gzip_bytes'])+' |' for u in urls)
    start=[cfg['data'],'/kidney-care/data/nhfr-counts.json']
    companions=['/kidney-care/data/'+n for n in sorted(__import__('build_kidney_lazy').build())]
    lines=['# Round 8 data loading and cache audit','',
    'Static audit of the checked-in page and its fingerprinted script; the matching `assets/locator.js` loading code was inspected before concurrent edits. This is a cold-load dependency audit, not a network trace. Gzip sizes use Python gzip (mtime=0, level 9), excluding HTTP headers; actual CDN compression can differ. The concurrent UI run is modifying source modules; this report identifies the emitted page snapshot below.','',
    'Emitted scripts: '+', '.join('`'+s+'`' for s in scripts)+'.','',
    '## Startup','',
    '`fetch(CFG.data)` is unconditional. `boot()` immediately consumes `meta`, `c` and `z`; it cannot accept a counts-only replacement. `initNHFRAbout()` queues NHFR counts at idle, even if About is closed. Neither startup fetch depends on a user action.','',
    '| Requested file | Raw bytes | Gzip bytes |','|---|---:|---:|',table(start),'',
    f'Total local startup data: {sum(size[u]["gzip_bytes"] for u in start):,} gzip bytes. `build-counts.json` is NOT requested: `build_locator.py` embeds its `services` in `lc-cfg`. Its standalone gzip budget is {size["/kidney-care/data/build-counts.json"]["gzip_bytes"]:,} bytes.','',
    'Map initialization also starts at idle: the configured external light/dark style JSON, style-declared TileJSON/PMTiles headers and visible tile ranges, glyph ranges and any sprites. Their exact URLs/byte totals depend on theme, viewport, style contents and network fallback; they are map resources, not locally emitted facility data. Population and drive-time PMTiles wait for their toggles. Markers in the emitted snapshot are inline SVG data URLs, with no data-file fetch. No optional local facility file loads on a clean default URL. A saved/URL `show` selection, query or direct center link may activate additional types immediately.','',
    '## On demand','',
    '| Trigger | Files / behavior |','|---|---|',
    '| YAKAP / GAMOT | Configured fingerprinted `*-first.<hash>.json`, one `*-compact-<region>.<hash>.json`; the other three regions are then fetched at idle. This is post-activation prefetch, not geographic demand loading. |',
    '| TB-DOTS | `tbdots/tbdots-first.json`, one regional compact, then remaining regions at idle. |',
    '| Hospitals / laboratories / blood / ambulance | `<type>/<type>-first.json`; selected/nearby/visible region compact references, with a queued adjacent visible region. Hospitals/labs use official regions; blood/ambulance use activation groups. |',
    '| Search / Near me | `loadIndexes()` loads YAKAP, GAMOT and assistance indexes (and configured address companions) regardless of whether enabled; TB-DOTS and NHFR indexes only if enabled. Assistance adds `financial-assistance/assistance-index.<hash>.json`. This fan-out should be narrowed. |',
    '| Selecting an optional center | One FNV-1a modulo-64 `details` shard from its first manifest; linked program details as required. Main HD/PD/transplant details already reside in startup FDC. |',
    '| Assistance activation | Configured `assist-local.<hash>.json` plus `financial-assistance/manifest.json`, referenced national shards/badges. Additional overlay module is gated by the feature flag. |',
    '| Hospital card | `hospital-context/context.<hash>.json`. |',
    '| Transport toggle / nearby transport | `transport/manifest.json`, referenced transport resources; feature-gated. |',
    '| About water-lab fold | `nhfr-water-labs-about.json`. |',
    '| Direct center URL | May load matching type, index/region and detail shard during startup; NHFR direct links load an index to locate the region. |','',
    'All emitted local data paths, including compatibility aliases and retained fingerprints, with individual gzip sizes: `r8-data-file-inventory.csv`. Rows describe eligibility; not every emitted alias is requested by the current page. First manifests contain the exhaustive regional/detail filenames. `nhfr-kidney-index.json` is emitted but not fetched by the current main script.','',
    '## Data-side change and UI handoff','',
    '`build_counts.py` now adds HD, PD and transplant totals (including regions and unmapped counts) to the existing light counts payload; all previous fields remain. `build_kidney_lazy.py` adds an unhashed short-cache manifest and immutable per-type payloads. Each payload preserves the existing `meta`, `c`, `z` shape and all record fields. PD/transplant overlap remains intentional. The original FDC file and field names are unchanged. Run this additive emitter after `build_locator_data.py`; `--check` verifies reproducibility. These files are not wired into the current page.','',
    '| New payload | Raw bytes | Gzip bytes |','|---|---:|---:|',table(companions),'',
    'UI-owner changes proposed (not implemented here): initialize from the single light counts payload (or the already embedded counts); avoid the redundant idle NHFR-counts request; load each kidney type via the new manifest on activation; keep optional manifests/regions on activation and remove eager remaining-region prefetch; load only indexes needed by the query/active type. To make the first payload smaller still, move HD card-only fields into lazy detail shards after the UI supports that contract. Removing those fields now would break existing callers. Counts-only startup requires deferring record-dependent selects, list and map-source construction.','',
    '## Cache headers','',
    'The old `/kidney-care/data/*` rule made all 32 existing unhashed aliases immutable, including counts, first manifests and national indexes; only transport had a revalidation exception. `/assets/locator.*` also covered mutable `locator.js`/`locator.css`, while fingerprinted helper modules inherited the generic hourly asset cache.','',
    'Kept the immutable data catch-all, added exact short-cache/revalidation exceptions for mutable aliases (including the new lazy manifest), and explicit locator helper rules. Mutable locator source assets now revalidate after 300 seconds. Transport retains its existing max-age=0 exception. Locator asset overrides are placed after generic `/assets/*` rules with `! Cache-Control` to avoid combined contradictory directives. Unrelated rules are unchanged.','',
    '`test_cache_headers.cjs` checks every emitted data file and every locator JS/CSS asset against cumulative matching rules, rejects contradictory cache values, and enforces immutable fingerprints versus short revalidated aliases. It will fail for a new unhashed data alias until a matching exception is added.','',
    '## Duplicate review provenance','',
    'Round 6 queue: `/tmp/locator-r4-reports/r6-summary.json`, imported by `import_philhealth.py` from the official workbook Duplicate audit. Published program records resolve each source ID; multi-record Centers retain all source references. Round 7 queue: `data/locator/nhfr/reconciliation.json` and prepared `nhfr-work/data/dialysis_new_licensed.json`. No source records or facility links were modified.','',
    'The 2,681 pairs yield 1,648 proposed merges (1,640 round 6; eight round 7) and 1,033 keep separate (1,020 round 6; 13 round 7). For multi-record Centers, every cross-pair of source records is evaluated and the strongest qualifying proposal is shown; all source IDs are retained. Full CSV uses the authorized repository fallback because Downloads is outside the writable roots. Merge proposals require the same city/province and shared normalized phone, exact normalized street address, or equal normalized names with distance below 150 m. A shared barangay alone is insufficient. Distances use published coordinates, including approximate anchors, and such merge proposals explicitly flag that limitation. Rankings are proposals for review, not executed merges.']
    (OUT/'r8-data-loading-audit.md').write_text('\n'.join(lines)+'\n')
    print(table(start))

if __name__=='__main__':main()
