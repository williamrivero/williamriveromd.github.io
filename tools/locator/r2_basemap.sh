#!/usr/bin/env bash
# Find a Dialysis Unit: self-hosted Protomaps basemap on Cloudflare R2 (tiles.renalcarematters.com).
# Dr. Rivero approved this on Dec 2 2026. Until it is live, the page uses OpenFreeMap (TILES in build_locator.py).
#
# ONE-TIME SETUP IN THE CLOUDFLARE DASHBOARD (Dr. Rivero; nothing here creates accounts or buckets):
#   1. R2 > Create bucket: name  renalcarematters-tiles  (location: Automatic, or Asia-Pacific).
#   2. Bucket > Settings > Custom Domains > Connect domain:  tiles.renalcarematters.com
#      (renalcarematters.com is already on Cloudflare, so the DNS record is added for you). Leave r2.dev access off.
#   3. Bucket > Settings > CORS policy, paste:
#        [{"AllowedOrigins":["https://renalcarematters.com","https://www.renalcarematters.com","http://127.0.0.1:8765","http://localhost:8765"],
#          "AllowedMethods":["GET","HEAD"],"AllowedHeaders":["range","if-match"],"ExposeHeaders":["etag","content-length","content-range"],
#          "MaxAgeSeconds":86400}]
#   4. (Optional) Caching > Cache Rules: hostname equals tiles.renalcarematters.com -> Eligible for cache, Edge TTL 1 month.
#   5. R2 > Manage API tokens > Create token with Object Read & Write on renalcarematters-tiles only, for the upload below
#      (or use `npx wrangler login`, which needs no token file).
#   No Worker is needed: the browser reads the .pmtiles file with HTTP range requests.
#
# EXTRACT AND UPLOAD (Codex or Dr. Rivero on the Mac; needs the go-pmtiles CLI: brew install pmtiles):
#   ./tools/locator/r2_basemap.sh measure      # dry run: prints the size of the Philippines extract
#   ./tools/locator/r2_basemap.sh build        # writes work/tiles/ph-<VERSION>.pmtiles, styles, glyphs and sprites
#   ./tools/locator/r2_basemap.sh upload       # uploads work/tiles/* to the bucket with wrangler
# Then set TILES = TILES_R2 in tools/locator/build_locator.py and rebuild the page (search for TODO(R2)).
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
OUT="$ROOT/work/tiles"            # work/ is never published (cf_build.py) and stays out of git
BUCKET="${BUCKET:-renalcarematters-tiles}"
BBOX="116.9,4.5,126.7,21.2"        # the Philippines
MAXZOOM="${MAXZOOM:-14}"           # 14 keeps the extract ~310 MB; vector tiles overzoom cleanly
VERSION="${VERSION:-2026-12-02}"      # dated basemap: ph-$VERSION.pmtiles and styles/$VERSION/ (never overwrite a live file; bump the date instead)
PM="ph-$VERSION.pmtiles"
# A daily planet build from https://maps.protomaps.com/builds/ (pick the latest date shown there)
SOURCE="${SOURCE:-https://build.protomaps.com/20261202.pmtiles}"
case "${1:-}" in
  measure)
    pmtiles extract "$SOURCE" "$OUT/$PM" --bbox="$BBOX" --maxzoom="$MAXZOOM" --dry-run ;;
  build)
    mkdir -p "$OUT/styles/$VERSION"
    pmtiles extract "$SOURCE" "$OUT/$PM" --bbox="$BBOX" --maxzoom="$MAXZOOM"
    # glyphs and sprites from protomaps/basemaps-assets (BSD-3 / OFL fonts)
    rm -rf "$OUT/assets-src" && git clone --depth 1 https://github.com/protomaps/basemaps-assets "$OUT/assets-src"
    cp -R "$OUT/assets-src/fonts" "$OUT/fonts" && cp -R "$OUT/assets-src/sprites" "$OUT/sprites"
    # light and dark styles that point at this bucket (Protomaps basemaps style package)
    (cd "$OUT" && export PM VERSION && npm init -y >/dev/null && npm install --silent @protomaps/basemaps@5 && node -e '
      const b = require("@protomaps/basemaps"); const fs = require("fs");
      const H = "https://tiles.renalcarematters.com";
      for (const f of ["light", "dark"]) {
        const style = { version: 8, glyphs: H + "/fonts/{fontstack}/{range}.pbf", sprite: H + "/sprites/v4/" + f,
          sources: { protomaps: { type: "vector", url: "pmtiles://" + H + "/" + process.env.PM,
            attribution: "<a href=\"https://protomaps.com\">Protomaps</a> © <a href=\"https://openstreetmap.org/copyright\">OpenStreetMap</a>" } },
          layers: b.layers("protomaps", b.namedFlavor(f), { lang: "en" }) };
        fs.writeFileSync("styles/" + process.env.VERSION + "/" + f + ".json", JSON.stringify(style));
      }') ;;
  upload)
    npx wrangler r2 object put "$BUCKET/$PM" --file "$OUT/$PM" --content-type application/octet-stream --remote
    for f in light dark; do
      npx wrangler r2 object put "$BUCKET/styles/$VERSION/$f.json" --file "$OUT/styles/$VERSION/$f.json" --content-type application/json --remote
    done
    # fonts and sprites: 12 uploads at a time
    (cd "$OUT" && find fonts sprites -type f -print0) | xargs -0 -P 12 -I{} sh -c '
      case "$1" in *.json) ct=application/json;; *.png) ct=image/png;; *.pbf) ct=application/x-protobuf;; *) ct=application/octet-stream;; esac
      npx wrangler r2 object put "$2/$1" --file "$3/$1" --content-type "$ct" --remote >/dev/null 2>&1 && echo "ok $1" || echo "FAIL $1"' _ {} "$BUCKET" "$OUT" ;;
  *) sed -n '2,25p' "$0" ;;
esac
