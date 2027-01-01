"""Verify release checksums and data parity for a checkout or local ZIP.

The validator is intentionally dependency-free so the same receipt can run in CI,
from a downloaded release archive, or in a downstream reproducibility check.
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import re
import sys
from hashlib import sha256
from pathlib import Path, PurePosixPath
from zipfile import ZipFile

HEX40 = re.compile(r"[0-9a-f]{40}")
HEX64 = re.compile(r"[0-9a-f]{64}")


def _safe_path(path: str) -> None:
    candidate = PurePosixPath(path)
    if candidate.is_absolute() or ".." in candidate.parts or "\\" in path:
        raise ValueError(f"unsafe manifest path: {path}")


def _json(read_bytes, path: str):
    return json.loads(read_bytes(path).decode("utf-8-sig"))


def _items(value, key: str | None = None):
    if key is not None:
        value = value.get(key, []) if isinstance(value, dict) else []
    if not isinstance(value, list):
        raise ValueError(f"expected list at {key or 'root'}")
    return value


def _csv_rows(read_bytes, path: str):
    text = read_bytes(path).decode("utf-8-sig", errors="strict")
    return list(csv.DictReader(io.StringIO(text, newline="")))


def _ids(rows, key: str):
    values = [str(row.get(key, "")).strip() for row in rows]
    return {value for value in values if value}


def _compare_count(receipt, label: str, actual: int, expected: int | None):
    receipt["counts"][label] = {"actual": actual, "expected": expected, "ok": expected is None or actual == expected}
    if expected is not None and actual != expected:
        raise ValueError(f"count mismatch for {label}: expected {expected}, got {actual}")


def _compare_ids(receipt, label: str, left, right):
    missing = sorted(left - right)
    extra = sorted(right - left)
    ok = not missing and not extra
    receipt["id_parity"][label] = {"ok": ok, "missing": missing[:20], "extra": extra[:20], "left_count": len(left), "right_count": len(right)}
    if not ok:
        raise ValueError(f"ID mismatch for {label}: missing={missing[:5]} extra={extra[:5]}")


def verify(read_bytes):
    """Verify every digest declared in data/release.json and return its count."""
    manifest = _json(read_bytes, "data/release.json")
    if manifest.get("checksum_algorithm") != "sha256":
        raise ValueError("unsupported release checksum algorithm")
    digests = manifest.get("sha256")
    if not isinstance(digests, dict) or not digests:
        raise ValueError("release inventory is empty")
    for path, expected in digests.items():
        _safe_path(path)
        if not isinstance(expected, str) or not HEX64.fullmatch(expected):
            raise ValueError(f"invalid SHA-256 in manifest: {path}")
        actual = sha256(read_bytes(path)).hexdigest()
        if actual != expected:
            raise ValueError(f"raw bytes differ: {path}")
    return len(digests)


def audit(read_bytes):
    """Run deterministic structural and cross-format checks."""
    manifest = _json(read_bytes, "data/release.json")
    receipt = {"status": "passed", "checks": {}, "counts": {}, "id_parity": {}, "warnings": []}
    receipt["checks"]["sha256"] = {"ok": True, "files": verify(read_bytes)}

    source_commit = manifest.get("source_commit")
    if not isinstance(source_commit, str) or not HEX40.fullmatch(source_commit):
        raise ValueError("manifest source_commit must be a 40-character commit SHA")
    if not manifest.get("release_id"):
        raise ValueError("manifest release_id is required")
    if not manifest.get("canonical_schema_version"):
        raise ValueError("manifest canonical_schema_version is required")
    file_list = manifest.get("file_list")
    declared = sorted(manifest.get("sha256", {}))
    if file_list != declared:
        raise ValueError("manifest file_list must exactly match sha256 keys")
    receipt["checks"]["manifest_safety"] = {"ok": True, "release_id": manifest["release_id"], "source_commit": source_commit}

    schema = _json(read_bytes, "data/resource.schema.json")
    required = set(schema.get("required", []))
    expected_required = {"id", "resource_type", "title_en", "official_url", "source_url", "source_type", "rights", "review_state"}
    if not expected_required.issubset(required):
        raise ValueError("canonical schema is missing required fields")
    receipt["checks"]["canonical_schema_contract"] = {"ok": True, "required_fields": sorted(required)}

    grants = _json(read_bytes, "data/grants.json")
    journals = _json(read_bytes, "data/journals.json")
    conferences = _json(read_bytes, "data/conferences.json")
    seminars = _json(read_bytes, "data/seminars.json")
    glossary = _json(read_bytes, "data/glossary/glossary.json")
    standards = _items(_json(read_bytes, "data/standards/standards.json"))
    counts = manifest.get("counts", {})
    _compare_count(receipt, "grants", len(_items(grants, "items")), counts.get("grants"))
    _compare_count(receipt, "journals", len(_items(journals, "items")), counts.get("journals"))
    _compare_count(receipt, "journal_cfps", len(_csv_rows(read_bytes, "data/journal-cfps.csv")), counts.get("journal_cfps"))
    _compare_count(receipt, "conferences", len(_items(conferences, "items")), counts.get("conferences"))
    _compare_count(receipt, "standards", len(standards), counts.get("standards"))
    _compare_count(receipt, "repositories", len(_csv_rows(read_bytes, "data/standards/repositories.csv")), counts.get("repositories"))
    _compare_count(receipt, "seminars_series", len(_items(seminars, "series")), counts.get("seminars_series"))
    _compare_count(receipt, "seminars_upcoming", len(_items(seminars, "upcoming_talks")), counts.get("seminars_upcoming"))
    glossary_entries = _items(glossary, "entries")
    _compare_count(receipt, "glossary_core", len(glossary_entries), counts.get("glossary_core"))
    termbase = _json(read_bytes, "data/glossary/termbase.json")
    termbase_entries = _items(termbase, "entries")
    _compare_ids(receipt, "glossary_termbase", {str(x.get("sense_id", "")) for x in glossary_entries}, {str(x.get("sense_id", "")) for x in termbase_entries})

    _compare_ids(receipt, "grants", {str(x.get("id", "")) for x in _items(grants, "items")}, _ids(_csv_rows(read_bytes, "data/grants.csv"), "id"))
    _compare_ids(receipt, "journals", {str(x.get("id", "")) for x in _items(journals, "items")}, _ids(_csv_rows(read_bytes, "data/journals.csv"), "id"))
    _compare_ids(receipt, "conferences", {str(x.get("id", "")) for x in _items(conferences, "items")}, _ids(_csv_rows(read_bytes, "data/conferences.csv"), "id"))
    _compare_ids(receipt, "standards", {str(x.get("id", "")) for x in standards}, _ids(_csv_rows(read_bytes, "data/standards/standards.csv"), "id"))
    _compare_ids(receipt, "glossary", {str(x.get("sense_id", "")) for x in glossary_entries}, _ids(_csv_rows(read_bytes, "data/glossary/glossary.csv"), "sense_id"))
    receipt["checks"]["json_csv_parity"] = {"ok": True}
    receipt["checks"]["glossary_parity"] = {"ok": True, "core_senses": len(glossary_entries)}

    ics_counts = {
        "deadlines_all_ics_events": read_bytes("calendars/deadlines-all.ics").decode("utf-8-sig").count("BEGIN:VEVENT"),
        "deadlines_grants_ics_events": read_bytes("calendars/deadlines-grants.ics").decode("utf-8-sig").count("BEGIN:VEVENT"),
        "seminars_ics_events": read_bytes("calendars/seminars.ics").decode("utf-8-sig").count("BEGIN:VEVENT"),
    }
    for label, actual in ics_counts.items():
        _compare_count(receipt, label, actual, counts.get(label))
    receipt["checks"]["ics_event_counts"] = {"ok": True, **ics_counts}
    if "data/canonical_records.json" not in manifest.get("sha256", {}):
        receipt["warnings"].append("Existing module records have not yet been materialized into the canonical resource schema.")
    receipt["warnings"].append("External website parity and the observed /resources/ root redirect require the site repository gate.")
    receipt["manifest_release_id"] = manifest["release_id"]
    receipt["source_commit"] = source_commit
    return receipt


def _read_candidate(candidate: Path):
    if candidate.is_dir():
        return lambda path: (candidate / path).read_bytes()
    archive = ZipFile(candidate)
    roots = [name[:-len("data/release.json")] for name in archive.namelist() if name == "data/release.json" or name.endswith("/data/release.json")]
    if len(roots) != 1:
        archive.close()
        raise ValueError("expected one release manifest in the archive")
    root = roots[0]
    return lambda path: archive.read(root + path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("candidate", type=Path)
    parser.add_argument("--json", action="store_true", dest="as_json", help="emit a machine-readable receipt")
    args = parser.parse_args()
    try:
        receipt = audit(_read_candidate(args.candidate))
    except Exception as exc:  # noqa: BLE001 - CLI must report a deterministic failure receipt
        receipt = {"status": "failed", "error": str(exc)}
        if args.as_json:
            print(json.dumps(receipt, ensure_ascii=False, sort_keys=True))
        else:
            print(f"release validation failed: {exc}", file=sys.stderr)
        raise SystemExit(1)
    if args.as_json:
        print(json.dumps(receipt, ensure_ascii=False, sort_keys=True))
    else:
        print(f"Verified {receipt['checks']['sha256']['files']} exact-byte SHA-256 digests")
        print(f"Validated {sum(1 for value in receipt['checks'].values() if value.get('ok'))} structural checks")
        for warning in receipt["warnings"]:
            print(f"WARNING: {warning}")


if __name__ == "__main__":
    main()
