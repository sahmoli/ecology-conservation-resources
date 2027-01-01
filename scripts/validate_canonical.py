"""Validate the lossless canonical resource layer and source-ID parity."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any

HEX64 = re.compile(r"^[0-9a-f]{64}$")
VALID_RIGHTS = {"known", "unknown", "restricted", "unavailable"}
VALID_PROVENANCE = {"source", "meeting", "ai-draft", "ai-assisted", "primary_verified", "pi_reviewed", "juan-confirmed"}
VALID_REVIEW = {"unreviewed", "automated_checked", "human_reviewed", "approved", "deprecated", "blocked"}


def read_json(root: Path, rel: str) -> Any:
    return json.loads((root / rel).read_text(encoding="utf-8-sig"))


def read_csv(root: Path, rel: str) -> list[dict[str, str]]:
    with (root / rel).open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def source_ids(root: Path) -> dict[str, set[str]]:
    result: dict[str, set[str]] = {}
    for rel, resource_type, container, key in [
        ("data/grants.json", "grant", "items", "id"),
        ("data/journals.json", "journal", "items", "id"),
        ("data/conferences.json", "conference", "items", "id"),
    ]:
        doc = read_json(root, rel)
        result[f"{rel}"] = {str(row.get(key, "")) for row in doc[container] if row.get(key)}
    result["data/journal-cfps.csv"] = {
        f"{row.get('journal_en', '')}:{row.get('topic_en', '')}:{row.get('deadline', '')}" for row in read_csv(root, "data/journal-cfps.csv")
    }
    standards = read_json(root, "data/standards/standards.json")
    result["data/standards/standards.json"] = {str(row.get("id", "")) for row in standards if row.get("id")}
    seminars = read_json(root, "data/seminars.json")
    result["data/seminars.json#series"] = {str(row.get("id", "")) for row in seminars.get("series", []) if row.get("id")}
    result["data/seminars.json#upcoming_talks"] = {str(row.get("uid", "")) for row in seminars.get("upcoming_talks", []) if row.get("uid")}
    glossary = read_json(root, "data/glossary/glossary.json")
    result["data/glossary/glossary.json#entries"] = {str(row.get("sense_id", "")) for row in glossary.get("entries", []) if row.get("sense_id")}
    return result


def canonical_raw_key(row: dict[str, Any]) -> tuple[str, str]:
    ext = row.get("extensions") or {}
    return str(ext.get("source_path", "")), str(ext.get("raw_id", ""))


def digest_for(row: dict[str, Any]) -> str:
    ext = row.get("extensions") or {}
    payload = {"source_path": ext.get("source_path"), "record": ext.get("raw_record")}
    return hashlib.sha256(json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()


def audit(root: Path) -> dict[str, Any]:
    manifest = read_json(root, "data/release.json")
    canonical = read_json(root, "data/canonical_records.json")
    report = read_json(root, "data/canonical_migration_report.json")
    records = canonical.get("records")
    if not isinstance(records, list) or not records:
        raise ValueError("canonical_records.json records must be a non-empty list")
    release_id = str(manifest.get("release_id", "unknown"))
    if canonical.get("release_id") != release_id or report.get("release_id") != release_id:
        raise ValueError("canonical outputs do not share manifest release_id")
    if canonical.get("record_count") != len(records) or report.get("record_count") != len(records):
        raise ValueError("canonical record_count is inconsistent")

    ids: set[str] = set()
    counts: dict[str, int] = {}
    source_keys: dict[str, set[str]] = {}
    checks = {
        "required_fields": True,
        "unique_ids": True,
        "release_binding": True,
        "content_hashes": True,
        "rights_provenance_review": True,
    }
    required = ["id", "slug", "resource_type", "title_en", "official_url", "source_url", "source_type", "rights", "provenance", "verified_at", "accessed_at", "release_id", "content_hash", "review_state"]
    for row in records:
        missing = [field for field in required if field not in row or row[field] in (None, "")]
        if missing:
            checks["required_fields"] = False
            raise ValueError(f"canonical record {row.get('id')} missing fields: {missing}")
        if row["id"] in ids:
            checks["unique_ids"] = False
            raise ValueError(f"duplicate canonical id: {row['id']}")
        ids.add(row["id"])
        counts[row["resource_type"]] = counts.get(row["resource_type"], 0) + 1
        if row["release_id"] != release_id:
            checks["release_binding"] = False
            raise ValueError(f"release_id mismatch for {row['id']}")
        if not isinstance(row["content_hash"], str) or not HEX64.fullmatch(row["content_hash"]):
            checks["content_hashes"] = False
            raise ValueError(f"invalid content_hash for {row['id']}")
        if digest_for(row) != row["content_hash"]:
            checks["content_hashes"] = False
            raise ValueError(f"content_hash does not match preserved raw record for {row['id']}")
        rights = row.get("rights") or {}
        provenance = row.get("provenance") or {}
        if rights.get("status") not in VALID_RIGHTS or provenance.get("source") not in VALID_PROVENANCE or row.get("review_state") not in VALID_REVIEW:
            checks["rights_provenance_review"] = False
            raise ValueError(f"invalid rights/provenance/review state for {row['id']}")
        source_path, raw_id = canonical_raw_key(row)
        source_keys.setdefault(source_path, set()).add(raw_id)

    expected = source_ids(root)
    parity: dict[str, Any] = {}
    for source_path, expected_ids in expected.items():
        observed = source_keys.get(source_path, set())
        if source_path == "data/journal-cfps.csv":
            observed = {raw_id for raw_id in observed}
        missing = sorted(expected_ids - observed)
        extra = sorted(observed - expected_ids)
        parity[source_path] = {"ok": not missing and not extra, "expected": len(expected_ids), "observed": len(observed), "missing": missing[:20], "extra": extra[:20]}
        if missing or extra:
            raise ValueError(f"source ID parity failed for {source_path}: missing={missing[:3]} extra={extra[:3]}")

    if canonical.get("counts") != counts:
        raise ValueError("canonical counts do not match records")
    return {
        "status": "passed",
        "release_id": release_id,
        "record_count": len(records),
        "counts": counts,
        "checks": {name: {"ok": value} for name, value in checks.items()},
        "source_id_parity": parity,
        "unknown_policy": "unknown/unavailable values remain explicit and are not promoted to verified facts",
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", type=Path, default=Path("."))
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--receipt", type=Path)
    args = parser.parse_args()
    try:
        receipt = audit(args.root)
        code = 0
    except Exception as exc:  # noqa: BLE001
        receipt = {"status": "failed", "error": str(exc)}
        code = 1
    payload = json.dumps(receipt, ensure_ascii=False, sort_keys=True, indent=2) + "\n"
    if args.receipt:
        args.receipt.write_text(payload, encoding="utf-8", newline="\n")
    if args.json:
        print(payload, end="")
    elif code:
        print(f"canonical validation failed: {receipt['error']}", file=sys.stderr)
    else:
        print(f"Canonical validation passed: {receipt['record_count']} records")
    return code


if __name__ == "__main__":
    raise SystemExit(main())
