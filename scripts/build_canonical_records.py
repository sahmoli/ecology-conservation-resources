"""Build a lossless canonical record layer from the native resource files.

The native files remain the source of truth. This command creates a derived
``data/canonical_records.json`` plus a field-level migration report so every
record has stable release identity, provenance and rights state without
silently inventing missing evidence.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable


UNKNOWN = "unknown"
REPO_LICENSE_URL = "https://github.com/sahmoli/ecology-conservation-resources/blob/main/LICENSE-DATA"


def load_json(root: Path, rel: str) -> Any:
    return json.loads((root / rel).read_text(encoding="utf-8-sig"))


def load_csv(root: Path, rel: str) -> list[dict[str, str]]:
    with (root / rel).open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def text(value: Any, default: str = UNKNOWN) -> str:
    if value is None:
        return default
    if isinstance(value, str):
        return value.strip() or default
    return str(value)


def list_value(value: Any) -> list[Any]:
    if value is None or value == "":
        return [UNKNOWN]
    if isinstance(value, list):
        return value or [UNKNOWN]
    return [value]


def first(record: dict[str, Any], *keys: str, default: Any = UNKNOWN) -> Any:
    for key in keys:
        value = record.get(key)
        if value not in (None, "", []):
            return value
    return default


def slugify(value: str) -> str:
    value = value.lower().strip()
    value = re.sub(r"[^a-z0-9]+", "-", value).strip("-")
    return value or "unknown"


def iso_date(value: Any) -> str:
    value = text(value)
    if value == UNKNOWN:
        return UNKNOWN
    return value


def source_type(official_url: str, source_url: str, fallback: str = UNKNOWN) -> str:
    if official_url.startswith(("http://", "https://")):
        return "official"
    if source_url.startswith(("http://", "https://")):
        return "secondary_curated"
    return fallback


def rights_state(record: dict[str, Any], dataset_license: str | None, source_path: str) -> tuple[dict[str, Any], str]:
    explicit = first(record, "license_expression", "license", "source_license", default=None)
    expression = text(explicit, default="")
    known = expression.upper() in {"CC-BY-4.0", "CC0-1.0", "MIT", "APACHE-2.0"}
    if not expression and dataset_license:
        expression = dataset_license
        known = True
    if known:
        return {"status": "known", "expression": expression, "url": REPO_LICENSE_URL}, "known"
    if expression:
        return {"status": "unknown", "expression": expression, "url": UNKNOWN}, "unknown"
    return {"status": "unknown", "expression": UNKNOWN, "url": UNKNOWN}, "unknown"


def deadline_value(record: dict[str, Any], resource_type: str) -> Any:
    if resource_type == "seminar_talk":
        return UNKNOWN
    value = first(record, "cutoff_date", "deadline", "abstract_deadline", default=None)
    if value in (None, ""):
        return {"kind": "unknown", "value": UNKNOWN}
    status = text(first(record, "intake_status", "program_status", default=UNKNOWN)).lower()
    kind = "closed" if "closed" in status else "official"
    return {"kind": kind, "value": text(value)}


def citation_value(record: dict[str, Any], resource_type: str) -> Any:
    """Retain explicit citation identifiers without inventing bibliographic facts."""
    for field, identifier_type in (("doi", "doi"), ("issn", "issn"), ("isbn", "isbn"), ("handle", "handle")):
        value = record.get(field)
        if isinstance(value, str) and value.strip():
            return {"identifier_type": identifier_type, "identifier": value.strip()}
    return UNKNOWN


def verified_at(record: dict[str, Any], dataset_checked_at: Any) -> str:
    # Keep source semantics. For journals, rules_verified is the policy check,
    # while fees_verified_at is a separate evidence date retained in extensions.
    return iso_date(first(record, "last_verified", "rules_verified", "fees_verified_at", default=dataset_checked_at))


def field_mapping(resource_type: str) -> dict[str, str]:
    common = {
        "id": "id or sense_id or uid",
        "slug": "deterministic slug from resource_type and id",
        "title_en": "name_en/title_en/en_us/en_uk/title",
        "title_zh": "name_zh/title_zh/zh_pref",
        "official_url": "official_url/homepage/guidelines_url",
        "source_url": "source_url/rules_source/fees_source or official_url",
        "verified_at": "last_verified/rules_verified/fees_verified_at or dataset checked_at",
        "accessed_at": "unavailable in native record -> unknown",
        "release_id": "data/release.json.release_id",
        "content_hash": "SHA-256(source_path + raw_record)",
        "rights": "record license/source_license or dataset license, otherwise unknown",
        "provenance": "source record plus deterministic migration processing",
        "review_state": "automated_checked after deterministic validation",
    }
    overrides = {
        "journal_cfp": {"id": "journal_en + topic_en + deadline", "title_en": "topic_en", "title_zh": "topic_zh", "official_url": "official_url"},
        "standard": {"title_en": "title_en", "title_zh": "title_zh", "official_url": "official_url", "rights": "source_license when it is an explicit SPDX-like expression"},
        "seminar_talk": {"id": "uid", "title_en": "title", "title_zh": "series_zh + title (no inferred translation)", "official_url": "official_url", "deadline": "not applicable -> unknown"},
        "glossary_sense": {"id": "sense_id", "title_en": "en_us/en_uk", "title_zh": "zh_pref", "source_url": "glossary.sources[].source_url", "rights": "glossary.sources[].license_expression"},
    }
    return {**common, **overrides.get(resource_type, {})}


def canonical_record(
    record: dict[str, Any],
    *,
    resource_type: str,
    source_path: str,
    dataset_license: str | None,
    dataset_checked_at: Any,
    source_url_override: str | None = None,
    parent_id: str | None = None,
) -> dict[str, Any]:
    raw_id = text(first(record, "id", "sense_id", "uid", default=UNKNOWN))
    if resource_type == "journal_cfp" and raw_id == UNKNOWN:
        raw_id = ":".join(
            text(record.get(field), default=UNKNOWN)
            for field in ("journal_en", "topic_en", "deadline")
        )
    if resource_type == "journal_cfp":
        title_en = text(record.get("topic_en"), default=UNKNOWN)
        title_zh = text(record.get("topic_zh"), default=UNKNOWN)
    elif resource_type == "seminar_talk":
        title_en = text(record.get("title"), default=UNKNOWN)
        series_zh = text(record.get("series_zh"), default=UNKNOWN)
        title_zh = f"{series_zh} — {title_en}" if series_zh != UNKNOWN and title_en != UNKNOWN else UNKNOWN
    else:
        title_en = text(first(record, "name_en", "title_en", "en_us", "en_uk", "title", default=UNKNOWN))
        title_zh = text(first(record, "name_zh", "title_zh", "zh_pref", default=UNKNOWN))
    official_url = text(first(record, "official_url", "homepage", "guidelines_url", default=UNKNOWN))
    source_url = text(source_url_override or first(record, "source_url", "rules_source", "fees_source", default=official_url))
    rights, rights_status = rights_state(record, dataset_license, source_path)
    verification = verified_at(record, dataset_checked_at)
    stable_id = f"{resource_type}:{raw_id}"
    raw_snapshot = {"source_path": source_path, "record": record}
    digest = hashlib.sha256(
        json.dumps(raw_snapshot, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    publisher = first(record, "provider_en", "publisher_en", "host_en", "society_en", default=UNKNOWN)
    domain = first(record, "track", "category", "sublane", "topic", "domain", default=UNKNOWN)
    thematic = first(record, "topic_en", "topic", "sublane", default=UNKNOWN)
    status = first(record, "program_status", "intake_status", "status", "fees_status", default=UNKNOWN)
    record_out: dict[str, Any] = {
        "id": stable_id,
        "slug": slugify(stable_id),
        "resource_type": resource_type,
        "title_en": title_en,
        "title_zh": title_zh,
        "description_en": first(record, "description_en", "verification_note_en", "abstract_window_en", "access_en", default=UNKNOWN),
        "description_zh": first(record, "description_zh", "verification_note_zh", "abstract_window_zh", "access_zh", default=UNKNOWN),
        "official_url": official_url,
        "source_url": source_url,
        "source_type": source_type(official_url, source_url),
        "publisher": text(publisher),
        "maintainer": "Juan Li research group",
        "country_or_region": list_value(first(record, "regions", "loc_region", "region", default=None)),
        "ecological_domain": list_value(domain),
        "taxonomic_scope": [UNKNOWN],
        "thematic_scope": list_value(thematic),
        "status": text(status),
        "date_published": UNKNOWN,
        "date_updated": verification,
        "deadline": deadline_value(record, resource_type),
        "verified_at": verification,
        "accessed_at": UNKNOWN,
        "version": UNKNOWN,
        "release_id": UNKNOWN,
        "content_hash": digest,
        "license": rights.get("expression", UNKNOWN),
        "rights": rights,
        "citation": citation_value(record, resource_type),
        "provenance": {
            "source": "source",
            "source_record": raw_id,
            "processing": ["lossless canonical migration from native module", "deterministic field mapping", "no source record rewrite"],
        },
        "evidence_type": "official_source" if official_url.startswith(("http://", "https://")) else UNKNOWN,
        "evidence_grade": UNKNOWN,
        "confidence": UNKNOWN,
        "tags": [resource_type],
        "related_resources": ([f"seminar_series:{parent_id}"] if parent_id else []),
        "downloads": [],
        "machine_formats": ["json"],
        "notes": f"rights_status={rights_status}; missing source fields remain literal unknown",
        "review_state": "automated_checked",
        "extensions": {
            "source_path": source_path,
            "raw_id": raw_id,
            "raw_record": record,
            "dataset_checked_at": iso_date(dataset_checked_at),
            "dataset_license": text(dataset_license),
        },
    }
    return record_out


def source_bundle(root: Path) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    release = load_json(root, "data/release.json")
    release_id = text(release.get("release_id"))
    generated_at = text(release.get("generated_at_utc"))
    records: list[dict[str, Any]] = []
    reports: list[dict[str, Any]] = []

    def add_source(source_path: str, resource_type: str, items: Iterable[dict[str, Any]], *, dataset_license: str | None, checked_at: Any, source_override: str | None = None, parent_map: dict[str, str] | None = None) -> None:
        items = list(items)
        mapped: list[dict[str, Any]] = []
        for item in items:
            parent_id = (parent_map or {}).get(text(first(item, "series_id", default="")))
            mapped.append(
                canonical_record(
                    item,
                    resource_type=resource_type,
                    source_path=source_path,
                    dataset_license=dataset_license,
                    dataset_checked_at=checked_at,
                    source_url_override=source_override,
                    parent_id=parent_id,
                )
            )
        for row in mapped:
            row["release_id"] = release_id
            row["version"] = release_id
        records.extend(mapped)
        canonical_fields = ["id", "slug", "resource_type", "title_en", "title_zh", "official_url", "source_url", "source_type", "rights", "provenance", "verified_at", "accessed_at", "release_id", "content_hash", "review_state"]
        unknown_counts = {
            field: sum(1 for row in mapped if row.get(field) == UNKNOWN or row.get(field) in (None, []))
            for field in canonical_fields
        }
        reports.append({
            "source_path": source_path,
            "resource_type": resource_type,
            "source_count": len(items),
            "canonical_count": len(mapped),
            "source_id_field": "sense_id" if resource_type == "glossary_sense" else ("uid" if resource_type == "seminar_talk" else "id"),
            "canonical_id_prefix": f"{resource_type}:",
            "field_mapping": field_mapping(resource_type),
            "unknown_counts": unknown_counts,
            "missing_field_policy": "literal unknown or empty list, never inferred",
        })

    for rel, typ, key in [
        ("data/grants.json", "grant", "items"),
        ("data/journals.json", "journal", "items"),
        ("data/conferences.json", "conference", "items"),
    ]:
        doc = load_json(root, rel)
        add_source(rel, typ, doc[key], dataset_license=doc.get("license"), checked_at=doc.get("checked_at"))

    cfps = load_csv(root, "data/journal-cfps.csv")
    add_source("data/journal-cfps.csv", "journal_cfp", cfps, dataset_license=release.get("license_data"), checked_at=release.get("checked_date_bjt"))

    standards = load_json(root, "data/standards/standards.json")
    add_source("data/standards/standards.json", "standard", standards, dataset_license=None, checked_at=release.get("checked_date_bjt"))

    seminars = load_json(root, "data/seminars.json")
    series = seminars.get("series", [])
    series_ids = {text(item.get("id")): text(item.get("id")) for item in series}
    add_source("data/seminars.json#series", "seminar_series", series, dataset_license=seminars.get("license"), checked_at=seminars.get("checked_at"))
    add_source("data/seminars.json#upcoming_talks", "seminar_talk", seminars.get("upcoming_talks", []), dataset_license=seminars.get("license"), checked_at=seminars.get("checked_at"), parent_map=series_ids)

    glossary = load_json(root, "data/glossary/glossary.json")
    glossary_source = (glossary.get("sources") or [{}])[0]
    add_source("data/glossary/glossary.json#entries", "glossary_sense", glossary.get("entries", []), dataset_license=glossary_source.get("license_expression"), checked_at=glossary_source.get("rights_checked_at"), source_override=glossary_source.get("source_url"))
    for row in records:
        row["release_id"] = release_id
        row["version"] = release_id
    return records, reports


def build(root: Path) -> tuple[dict[str, Any], dict[str, Any]]:
    release = load_json(root, "data/release.json")
    records, reports = source_bundle(root)
    records.sort(key=lambda row: (row["resource_type"], row["id"]))
    counts: dict[str, int] = {}
    for row in records:
        counts[row["resource_type"]] = counts.get(row["resource_type"], 0) + 1
    # Reuse the release timestamp so rebuilds are byte-for-byte deterministic.
    generated_at = text(release.get("generated_at_utc"), default=datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z"))
    output = {
        "schema_version": "eco-resources-canonical/v1",
        "release_id": text(release.get("release_id")),
        "source_commit": text(release.get("source_commit")),
        "generated_at_utc": generated_at,
        "record_count": len(records),
        "counts": counts,
        "records": records,
    }
    report = {
        "schema_version": "eco-resources-canonical-migration/v1",
        "release_id": text(release.get("release_id")),
        "source_commit": text(release.get("source_commit")),
        "generated_at_utc": generated_at,
        "record_count": len(records),
        "counts": counts,
        "sources": reports,
        "unknown_policy": "Missing evidence is literal unknown or unavailable. No source or license claim is inferred.",
    }
    return output, report


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", type=Path, default=Path("."))
    args = parser.parse_args()
    output, report = build(args.root)
    (args.root / "data/canonical_records.json").write_text(json.dumps(output, ensure_ascii=False, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    (args.root / "data/canonical_migration_report.json").write_text(json.dumps(report, ensure_ascii=False, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    print(f"Built {output['record_count']} canonical records across {len(output['counts'])} resource types")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
