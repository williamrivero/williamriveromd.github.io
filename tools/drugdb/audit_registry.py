#!/usr/bin/env python3
"""Audit local PH registry shards, optionally reconciling an FDA crawl snapshot.

This is a comparison of supplied files, not a live FDA completeness certification.
Examples:
  python3 tools/drugdb/audit_registry.py --out reports/registry-audit.json
  python3 tools/drugdb/audit_registry.py --fda-snapshot crawl/ph-fda-drugs.json --out reports/registry-audit.json
"""
import argparse
from collections import defaultdict
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re

from build_registry import ingredients_of, is_veterinary

FIELDS = (
    "generic_name", "brand_name", "dosage_strength_form", "classification",
    "packaging", "manufacturer", "country_of_origin", "trader", "importer",
    "distributor", "app_type", "issuance_date", "expiry_date", "pharmacologic_category",
)


def text(value):
    return re.sub(r"\s+", " ", str(value or "")).strip()


def rn_of(row):
    return text(row.get("registration_number")).upper()


def fingerprint(path):
    return {"path": str(path), "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            "bytes": path.stat().st_size}


def load_snapshot(path):
    """Support the crawler's RN-keyed object, a row list, or an API cdrr object."""
    data = json.loads(path.read_text())
    if isinstance(data, dict) and "cdrr" in data:
        data = data["cdrr"]
    if isinstance(data, dict):
        result = []
        for key, value in data.items():
            if not isinstance(value, dict):
                raise ValueError("FDA snapshot must contain product objects")
            row = dict(value)
            row.setdefault("registration_number", key)
            result.append(row)
        return result
    if isinstance(data, list) and all(isinstance(row, dict) for row in data):
        return data
    raise ValueError("FDA snapshot must be a list, an RN-keyed object, or a cdrr API payload")


def group_rows(rows):
    grouped = defaultdict(list)
    for row in rows:
        rn = rn_of(row)
        if rn:
            grouped[rn].append(row)
    return grouped


def duplicate_report(grouped):
    return [{"registration_number": rn, "rows": len(rows),
             "conflicting_fields": [field for field in FIELDS
                                    if len({text(row.get(field)) for row in rows}) > 1]}
            for rn, rows in sorted(grouped.items()) if len(rows) > 1]


def provenance(row):
    """Read explicit evidence only. Regulatory issuance/expiry dates are not retrieval dates."""
    evidence = row.get("provenance") or row.get("source") or {}
    if isinstance(evidence, list):
        evidence = next((item for item in evidence if isinstance(item, dict)), {})
    if not isinstance(evidence, dict):
        evidence = {}
    return {
        "source_url": row.get("source_url") or evidence.get("source_url") or evidence.get("url"),
        "retrieved_at": row.get("retrieved_at") or row.get("fetched_at") or evidence.get("retrieved_at") or evidence.get("fetched_at"),
        "verified_at": row.get("verified_at") or row.get("last_verified_at") or evidence.get("verified_at") or evidence.get("last_verified_at"),
    }


def audit(rows, snapshot=None):
    grouped = group_rows(rows)
    missing_evidence = {key: [] for key in ("source_url", "retrieved_at", "verified_at")}
    for row in rows:
        for key, value in provenance(row).items():
            if not value:
                missing_evidence[key].append(rn_of(row))
    report = {
        "schema_version": 1,
        "completeness_certified": False,
        "scope": "Local file audit only; matching a supplied FDA snapshot does not establish that the snapshot contains every FDA-registered product or reflects current status.",
        "registry": {
            "rows": len(rows), "unique_registration_numbers": len(grouped),
            "rows_without_registration_number": sum(not rn_of(row) for row in rows),
            "duplicates": duplicate_report(grouped),
            "missing_generic": [rn_of(row) for row in rows if not text(row.get("generic_name"))],
            "missing_strength_form": [rn_of(row) for row in rows if not text(row.get("dosage_strength_form"))],
            "without_package_insert": sum(not row.get("pi_links") for row in rows),
            "missing_provenance": {key: {"count": len(values), "examples": values[:20]}
                                   for key, values in missing_evidence.items()},
        },
        "reconciliation": {"status": "not_run", "reason": "No FDA snapshot supplied; missing and extra products cannot be determined."},
    }
    if snapshot is None:
        return report
    source = group_rows(snapshot)
    veterinary, unmapped, expected = [], [], {}
    for rn, records in sorted(source.items()):
        # Do not choose between conflicting duplicate source records silently.
        if all(is_veterinary(row) for row in records):
            veterinary.append(rn)
            continue
        expected[rn] = records
        if any(not ingredients_of(row.get("generic_name")) for row in records):
            unmapped.append(rn)
    changed, ambiguous = [], []
    for rn in sorted(expected.keys() & grouped.keys()):
        if len(expected[rn]) != 1 or len(grouped[rn]) != 1:
            ambiguous.append(rn)
            continue
        differences = {field: {"snapshot": expected[rn][0].get(field), "registry": grouped[rn][0].get(field)}
                       for field in FIELDS
                       if text(expected[rn][0].get(field)) != text(grouped[rn][0].get(field))}
        if differences:
            changed.append({"registration_number": rn, "fields": differences})
    report["reconciliation"] = {
        "status": "compared_supplied_snapshot",
        "snapshot_rows": len(snapshot), "snapshot_unique_registration_numbers": len(source),
        "snapshot_rows_without_registration_number": sum(not rn_of(row) for row in snapshot),
        "snapshot_duplicates": duplicate_report(source),
        "veterinary_excluded": veterinary,
        "human_records_without_normalizable_ingredients": unmapped,
        "missing_from_registry": sorted(expected.keys() - grouped.keys()),
        "not_in_human_snapshot": sorted(grouped.keys() - expected.keys()),
        "changed": changed,
        "ambiguous_duplicate_matches": ambiguous,
        "note": "Not in snapshot does not mean deregistered. Empty-ingredient human records remain in the expected set so importer exclusions cannot hide missing products.",
    }
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--registry-dir", type=Path, default=Path(__file__).resolve().parents[2] / "data/drugs/registry")
    parser.add_argument("--fda-snapshot", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    files = sorted(args.registry_dir.glob("*.json"))
    if not files:
        parser.error("registry directory contains no JSON shards")
    rows = []
    for path in files:
        data = json.loads(path.read_text())
        if not isinstance(data, list) or not all(isinstance(row, dict) for row in data):
            parser.error(f"registry shard is not a product list: {path}")
        rows.extend(data)
    report = audit(rows, load_snapshot(args.fda_snapshot) if args.fda_snapshot else None)
    report["audit_generated_at"] = datetime.now(timezone.utc).isoformat()
    report["audit_generated_at_note"] = "Report generation time only; not an FDA retrieval or verification date."
    report["inputs"] = {"registry_shards": [fingerprint(path) for path in files],
                        "fda_snapshot": fingerprint(args.fda_snapshot) if args.fda_snapshot else None}
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"report": str(args.out), "rows": len(rows),
                      "reconciliation": report["reconciliation"]["status"], "completeness_certified": False}))


if __name__ == "__main__":
    main()
