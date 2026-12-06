#!/usr/bin/env bash
# Find Kidney Care: Project NOAH hazard maps (flood, storm surge, landslide) on Cloudflare R2.
# Dr. Rivero approved the layer on Dec 6 2026. Source: the PMTiles conversion of the UP NOAH Center hazard maps
# (ODbL) published at https://huggingface.co/datasets/bettergovph/project-noah-hazard-maps (about 4.8 GB, 9 layers:
# flood_5yr, flood_25yr, flood_100yr, landslide, debris_flow, storm_surge_ssa1..4; values 1-3).
# Uses the same bucket, domain and CORS policy as r2_basemap.sh. Needs: curl, pmtiles and rclone (brew install pmtiles
# rclone), and an R2 API token (see upload). Run on the Mac:
#   ./tools/locator/r2_hazards.sh download   # ~4.8 GB into work/hazards/ (resumes if interrupted)
#   ./tools/locator/r2_hazards.sh check      # prints the header and layer list; stops if a layer is missing
#   ./tools/locator/r2_hazards.sh upload     # puts ph-noah-hazards-<VERSION>.pmtiles in the bucket
#   ./tools/locator/r2_hazards.sh verify     # range request against tiles.renalcarematters.com
# Then set HAZARDS_PREVIEW = False in tools/locator/build_locator.py and rebuild the page.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
OUT="$ROOT/work/hazards"
BUCKET="${BUCKET:-renalcarematters-tiles}"
VERSION="${VERSION:-2026-12-06}"   # never overwrite a live file; bump the date and HAZARDS_URL instead
PM="ph-noah-hazards-$VERSION.pmtiles"
SOURCE="${SOURCE:-https://huggingface.co/datasets/bettergovph/project-noah-hazard-maps/resolve/main/PMTiles/noah_hazard_maps.pmtiles}"
LAYERS="flood_5yr flood_25yr flood_100yr landslide debris_flow storm_surge_ssa1 storm_surge_ssa2 storm_surge_ssa3 storm_surge_ssa4"
mkdir -p "$OUT"
case "${1:-}" in
  download)
    curl -fL --retry 5 --retry-delay 10 -C - -o "$OUT/$PM" "$SOURCE"
    ls -lh "$OUT/$PM" ;;
  check)
    pmtiles show "$OUT/$PM" | tee "$OUT/show.txt"
    pmtiles show "$OUT/$PM" --metadata > "$OUT/metadata.json"
    for l in $LAYERS; do grep -q "\"$l\"" "$OUT/metadata.json" || { echo "MISSING LAYER: $l"; exit 1; }; done
    echo "All 9 layers present." ;;
  upload)
    # wrangler r2 object put stops at 315 MB, so the 4.8 GB file goes up with rclone (multipart). Needs an R2 API token
    # (Object Read & Write on this bucket) in RCLONE_CONFIG_R2_ACCESS_KEY_ID / _SECRET_ACCESS_KEY and R2_ACCOUNT_ID.
    : "${RCLONE_CONFIG_R2_ACCESS_KEY_ID:?set the R2 token keys first}" "${R2_ACCOUNT_ID:?set R2_ACCOUNT_ID}"
    RCLONE_CONFIG_R2_TYPE=s3 RCLONE_CONFIG_R2_PROVIDER=Cloudflare RCLONE_CONFIG_R2_ENDPOINT="https://$R2_ACCOUNT_ID.r2.cloudflarestorage.com" \
      rclone copyto "$OUT/$PM" "r2:$BUCKET/$PM" --s3-chunk-size 64M --progress ;;
  verify)
    curl -fsS -r 0-126 -o /tmp/hz-head.bin -H "Origin: https://renalcarematters.com" -D - "https://tiles.renalcarematters.com/$PM" | grep -i "^HTTP\|content-range\|access-control"
    head -c 7 /tmp/hz-head.bin; echo " (should read PMTiles)" ;;
  *) echo "usage: $0 download|check|upload|verify"; exit 2 ;;
esac
