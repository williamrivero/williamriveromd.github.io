"""Attach reviewed Philippine-approved inserts to exact registry product identities.

This manifest is a review bridge, not a source of generated clinical prose. FDA URLs
must use an FDA host. MAH URLs must match the explicitly reviewed official_host;
the reviewer must establish that host belongs to the named authorization holder and
that approval_evidence_url demonstrates Philippine approval of this exact insert.
No network lookup or assumption of approval is performed by this loader.
"""
from copy import deepcopy
from datetime import datetime
import json
from pathlib import Path
from urllib.parse import urlsplit


DEFAULT_MANIFEST = Path(__file__).resolve().parents[2] / "data/drugs/ph_insert_sources.json"
IDENTITY_FIELDS = ("registration_number", "generic_name", "dosage_strength_form")
REQUIRED_FIELDS = IDENTITY_FIELDS + (
    "publisher", "publisher_type", "url", "reviewer", "reviewed_at", "approval_evidence_url",
)


def _https_host(value, field):
    if not isinstance(value, str) or value != value.strip():
        raise ValueError(f"{field}: expected an HTTPS URL")
    try:
        parsed = urlsplit(value)
        host = parsed.hostname
        port = parsed.port
    except ValueError as exc:
        raise ValueError(f"{field}: malformed HTTPS URL") from exc
    if (parsed.scheme != "https" or not host or parsed.username or parsed.password
            or port not in (None, 443) or any(c.isspace() for c in value)):
        raise ValueError(f"{field}: expected an HTTPS URL without credentials")
    return host.lower()


def _fda_host(host):
    return host == "fda.gov.ph" or host.endswith(".fda.gov.ph")


def load_insert_sources(path=DEFAULT_MANIFEST):
    """Load the explicit manifest; missing or malformed files fail the build."""
    with Path(path).open(encoding="utf-8") as handle:
        manifest = json.load(handle)
    _approved_records(manifest)
    return manifest


def _approved_records(manifest):
    if (not isinstance(manifest, dict) or manifest.get("schema_version") != 1
            or not isinstance(manifest.get("records"), list)):
        raise ValueError("PH insert manifest requires schema_version 1 and records[]")
    approved = []
    seen = set()
    for index, record in enumerate(manifest["records"]):
        if not isinstance(record, dict):
            raise ValueError(f"PH insert record {index}: expected an object")
        status = record.get("status")
        if status == "pending":
            continue
        if status != "approved":
            raise ValueError(f"PH insert record {index}: status must be pending or approved")
        prefix = f"PH insert record {index}"
        for field in REQUIRED_FIELDS:
            value = record.get(field)
            if not isinstance(value, str) or not value.strip() or value != value.strip():
                raise ValueError(f"{prefix}: {field} must be nonempty text without surrounding spaces")
        host = _https_host(record["url"], f"{prefix} url")
        evidence_host = _https_host(record["approval_evidence_url"], f"{prefix} approval_evidence_url")
        if record["publisher_type"] == "fda":
            if not _fda_host(host):
                raise ValueError(f"{prefix}: FDA insert URL must use an fda.gov.ph host")
        elif record["publisher_type"] == "mah":
            official_host = record.get("official_host")
            if not isinstance(official_host, str) or not official_host or host != official_host.lower():
                raise ValueError(f"{prefix}: MAH insert URL must match its reviewed official_host")
        else:
            raise ValueError(f"{prefix}: publisher_type must be fda or mah")
        if not _fda_host(evidence_host) and evidence_host != host:
            raise ValueError(f"{prefix}: approval evidence must be hosted by FDA or the reviewed publisher")
        try:
            reviewed = datetime.fromisoformat(record["reviewed_at"].replace("Z", "+00:00"))
        except ValueError as exc:
            raise ValueError(f"{prefix}: reviewed_at must be an ISO 8601 timestamp") from exc
        if reviewed.tzinfo is None:
            raise ValueError(f"{prefix}: reviewed_at must include a timezone")
        key = (record["registration_number"], record["url"])
        if key in seen:
            raise ValueError(f"{prefix}: duplicate registration number and insert URL")
        seen.add(key)
        approved.append(record)
    return approved


def apply_insert_sources(products, manifest):
    """Return copied rows with reviewed links; require exact RN/generic/strength-form.

    Registry product identity is deliberately not normalized here: an apparent spelling
    or salt difference needs review rather than silently linking another formulation.
    Existing FDA crawl links are preserved, including their existing metadata.
    """
    approved = _approved_records(manifest)
    by_rn = {}
    for product in products:
        by_rn.setdefault(product.get("registration_number"), []).append(product)
    for record in approved:
        matches = by_rn.get(record["registration_number"], [])
        if len(matches) != 1 or any(matches[0].get(f) != record[f] for f in IDENTITY_FIELDS):
            raise ValueError("PH insert identity does not match exactly one registry product: "
                             + record["registration_number"])
    result = deepcopy(products)
    result_by_rn = {p.get("registration_number"): p for p in result}
    for record in approved:
        links = result_by_rn[record["registration_number"]].setdefault("pi_links", [])
        link = {
            "file_link": record["url"],
            "version": record.get("version") or "PH approved insert",
            "source": "ph-fda-reviewed-insert" if record["publisher_type"] == "fda" else "ph-mah-reviewed-insert",
            "publisher": record["publisher"], "publisher_type": record["publisher_type"],
            "reviewer": record["reviewer"], "reviewed_at": record["reviewed_at"],
            "approval_evidence_url": record["approval_evidence_url"],
        }
        if record.get("official_host"):
            link["official_host"] = record["official_host"]
        # Preserve crawl provenance when it already provides the identical link.
        if not any(existing.get("file_link") == record["url"] for existing in links):
            links.append(link)
    return result
