"""Wave 1 upstream hardening gate.

This dependency-free command validates the release contract, source ID parity,
canonical field semantics, glossary cleanliness, and metadata sidecar references.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any

UNKNOWN = "unknown"
VALID_RIGHTS = {"known", "unknown", "restricted", "unavailable"}
VALID_DEADLINE_KINDS = {"unknown", "official", "closed", "rolling", "estimated"}
EXPECTED_GLOSSARY_SENSES = 152
HEX40 = re.compile(r"^[0-9a-f]{40}$")
HEX64 = re.compile(r"^[0-9a-f]{64}$")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
SIDECARS = ("data/metadata/schemaorg.jsonld", "data/metadata/dcat.jsonld", "data/metadata/prov.jsonld")
GLOSSARY_COUNT_DOCS = ("README.md", "README.zh-CN.md", "CITATION.cff", "NOTICE", "assets/hero-v7.svg")


def read_json(root: Path, rel: str) -> Any:
    return json.loads((root / rel).read_text(encoding="utf-8-sig"))


def read_csv(root: Path, rel: str) -> list[dict[str, str]]:
    with (root / rel).open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def ids_json(root: Path, rel: str, container: str) -> set[str]:
    doc = read_json(root, rel)
    rows = doc if not container and isinstance(doc, list) else doc.get(container, [])
    return {str(row.get("id")) for row in rows if row.get("id")}


def parity(root: Path) -> dict[str, Any]:
    pairs = [
        ("grants", ids_json(root, "data/grants.json", "items"), {r["id"] for r in read_csv(root, "data/grants.csv") if r.get("id")}),
        ("journals", ids_json(root, "data/journals.json", "items"), {r["id"] for r in read_csv(root, "data/journals.csv") if r.get("id")}),
        ("conferences", ids_json(root, "data/conferences.json", "items"), {r["id"] for r in read_csv(root, "data/conferences.csv") if r.get("id")}),
        ("standards", ids_json(root, "data/standards/standards.json", ""), {r["id"] for r in read_csv(root, "data/standards/standards.csv") if r.get("id")}),
        ("glossary", {str(r.get("sense_id")) for r in read_json(root, "data/glossary/glossary.json").get("entries", []) if r.get("sense_id")}, {r["sense_id"] for r in read_csv(root, "data/glossary/glossary.csv") if r.get("sense_id")}),
    ]
    out = {}
    for name, left, right in pairs:
        missing, extra = sorted(left - right), sorted(right - left)
        out[name] = {"ok": not missing and not extra, "json_count": len(left), "csv_count": len(right), "missing": missing[:20], "extra": extra[:20]}
        if missing or extra:
            raise ValueError(f"JSON/CSV ID parity failed for {name}")
    return out


def manifest_contract(root: Path) -> dict[str, Any]:
    m = read_json(root, "data/release.json")
    if not HEX40.fullmatch(str(m.get("source_commit", ""))):
        raise ValueError("source_commit must be a 40-character SHA")
    for key in ("release_id", "canonical_schema_version", "generated_at_utc", "checked_date_bjt"):
        if not isinstance(m.get(key), str) or not m[key]:
            raise ValueError(f"manifest {key} is required")
    try:
        generated = dt.datetime.fromisoformat(m["generated_at_utc"].replace("Z", "+00:00"))
    except ValueError as exc:
        raise ValueError("generated_at_utc must be ISO-8601") from exc
    if generated.tzinfo is None or generated.utcoffset() != dt.timedelta(0) or not DATE.fullmatch(m["checked_date_bjt"]):
        raise ValueError("manifest dates must be UTC timestamp and BJT calendar date")
    sha = m.get("sha256")
    files = m.get("file_list")
    if not isinstance(sha, dict) or not isinstance(files, list) or sorted(files) != sorted(sha):
        raise ValueError("manifest file_list must exactly match sha256 keys")
    for rel, expected in sha.items():
        path = root / rel
        if not path.is_file() or not HEX64.fullmatch(str(expected)):
            raise ValueError(f"invalid manifest file or digest: {rel}")
        if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError(f"manifest digest mismatch: {rel}")
    summary = m.get("validation_summary")
    if not isinstance(summary, dict) or not summary.get("status") or not isinstance(summary.get("checks"), list):
        raise ValueError("validation_summary must declare status and checks")
    return {"release_id": m["release_id"], "files": len(files), "generated_at_utc": generated.isoformat(), "ok": True}


def canonical_semantics(root: Path) -> dict[str, Any]:
    records = read_json(root, "data/canonical_records.json").get("records", [])
    checked = 0
    for row in records:
        checked += 1
        if row.get("title_en") == UNKNOWN or row.get("title_zh") == UNKNOWN:
            raise ValueError(f"literal unknown title in canonical record {row.get('id')}")
        rights = row.get("rights")
        if not isinstance(rights, dict) or rights.get("status") not in VALID_RIGHTS:
            raise ValueError(f"invalid rights state for {row.get('id')}")
        expression = rights.get("expression")
        url = rights.get("url")
        if rights["status"] == "known" and (
            not expression
            or str(expression).strip().lower() == UNKNOWN
            or not isinstance(url, str)
            or not url.startswith(("http://", "https://"))
        ):
            raise ValueError(f"known rights lack valid expression or URL for {row.get('id')}")
        if rights["status"] != "known" and expression not in (None, "", UNKNOWN) and url not in (None, "", UNKNOWN) and not str(url).startswith(("http://", "https://")):
            raise ValueError(f"non-known rights URL is malformed for {row.get('id')}")
        deadline = row.get("deadline")
        if row.get("resource_type") == "seminar_talk":
            if deadline != UNKNOWN:
                raise ValueError(f"seminar talk deadline must be unknown for {row.get('id')}")
        elif not isinstance(deadline, dict) or deadline.get("kind") not in VALID_DEADLINE_KINDS:
            raise ValueError(f"invalid deadline object for {row.get('id')}")
        elif deadline.get("value") != UNKNOWN and not DATE.fullmatch(str(deadline.get("value", ""))):
            raise ValueError(f"deadline value must be YYYY-MM-DD for {row.get('id')}")
    return {"records": checked, "ok": True}


def glossary_cleanliness(root: Path) -> dict[str, Any]:
    entries = read_json(root, "data/glossary/glossary.json").get("entries", [])
    termbase_entries = read_json(root, "data/glossary/termbase.json").get("entries", [])
    if len(entries) != EXPECTED_GLOSSARY_SENSES or len(termbase_entries) != EXPECTED_GLOSSARY_SENSES:
        raise ValueError(
            f"glossary/termbase sense count mismatch: glossary={len(entries)}, termbase={len(termbase_entries)}, expected={EXPECTED_GLOSSARY_SENSES}"
        )
    if any(row.get("wikidata_qid") for row in termbase_entries):
        raise ValueError("termbase entries must not retain Wikidata clutter")
    for row in entries:
        for field in ("sense_id", "en_us", "zh_pref"):
            value = row.get(field)
            if not isinstance(value, str) or not value.strip() or value.strip().lower() == UNKNOWN:
                raise ValueError(f"glossary {field} is empty/unknown: {row.get('sense_id')}")
            if any(ord(ch) < 32 and ch not in "\t" for ch in value):
                raise ValueError(f"glossary {field} contains control characters: {row.get('sense_id')}")
        pitfalls = row.get("pitfall_zh") or row.get("forbidden_zh") or []
        if row["zh_pref"] in pitfalls:
            raise ValueError(f"glossary preferred translation is listed as pitfall: {row.get('sense_id')}")
    tsv_lines = (root / "data/glossary/glossary-translate.tsv").read_text(encoding="utf-8-sig").splitlines()
    if len(tsv_lines) - 1 != EXPECTED_GLOSSARY_SENSES:
        raise ValueError(f"glossary-translate.tsv row count mismatch: expected {EXPECTED_GLOSSARY_SENSES}, got {len(tsv_lines) - 1}")
    for idx, line in enumerate(tsv_lines[1:], start=2):
        cells = line.split("\t")
        if any(cell.strip().lower() == UNKNOWN for cell in cells):
            raise ValueError(f"glossary-translate.tsv contains literal unknown cell at line {idx}")
    tbx_text = (root / "data/glossary/ecology-core.tbx").read_text(encoding="utf-8-sig")
    tbx_count = tbx_text.count("<conceptEntry")
    if tbx_count != EXPECTED_GLOSSARY_SENSES:
        raise ValueError(f"ecology-core.tbx conceptEntry count mismatch: expected {EXPECTED_GLOSSARY_SENSES}, got {tbx_count}")
    skos_doc = read_json(root, "data/glossary/ecology-core.skos.jsonld")
    skos_concepts = [
        node for node in skos_doc.get("@graph", [])
        if "skos:Concept" in (node.get("@type") if isinstance(node.get("@type"), list) else [node.get("@type")])
    ]
    if len(skos_concepts) != EXPECTED_GLOSSARY_SENSES:
        raise ValueError(f"ecology-core.skos.jsonld Concept count mismatch: expected {EXPECTED_GLOSSARY_SENSES}, got {len(skos_concepts)}")
    expected_str = str(EXPECTED_GLOSSARY_SENSES)
    for rel in GLOSSARY_COUNT_DOCS:
        doc_text = (root / rel).read_text(encoding="utf-8-sig")
        if expected_str not in doc_text:
            raise ValueError(f"{rel} does not agree on {EXPECTED_GLOSSARY_SENSES} glossary senses")
    return {
        "entries": len(entries),
        "termbase_entries": len(termbase_entries),
        "tbx_concepts": tbx_count,
        "skos_concepts": len(skos_concepts),
        "tsv_unknown_cells": 0,
        "docs_aligned": list(GLOSSARY_COUNT_DOCS),
        "ok": True,
    }


def _is_derived_artifact(name: str) -> bool:
    return (
        name in {
            "data/canonical_records.json",
            "data/canonical_migration_report.json",
            "data/glossary/ecology-core.tbx",
            "data/glossary/ecology-core.skos.jsonld",
        }
        or name.startswith("data/exports/")
    )


def sidecars(root: Path) -> dict[str, Any]:
    m = read_json(root, "data/release.json")
    expected = sorted(p for p in m["file_list"] if not p.startswith("data/metadata/"))
    digests = m["sha256"]
    base = f"{m['repository']}/releases/{m['release_id']}"
    schema, dcat, prov = (read_json(root, p) for p in SIDECARS)
    schema_dist = schema.get("distribution", [])
    if sorted(x.get("name") for x in schema_dist) != expected:
        raise ValueError("Schema.org sidecar distribution names differ from manifest")
    for item in schema_dist:
        name = item["name"]
        if item.get("sha256") != digests[name]:
            raise ValueError(f"Schema.org sidecar hash mismatch: {name}")
        expected_url = "unknown" if _is_derived_artifact(name) else m["repository"].replace("https://github.com/", "https://raw.githubusercontent.com/") + f"/{m['source_commit']}/{name}"
        if item.get("contentUrl") != expected_url:
            raise ValueError(f"Schema.org sidecar URL mismatch: {name}")
    dcat_dist = dcat.get("dcat:distribution", [])
    if sorted(x.get("dct:title", {}).get("@value") for x in dcat_dist) != expected:
        raise ValueError("DCAT sidecar distribution names differ from manifest")
    for item in dcat_dist:
        name = item["dct:title"]["@value"]
        if item.get("spdx:checksum", {}).get("spdx:checksumValue") != digests[name]:
            raise ValueError(f"DCAT sidecar hash mismatch: {name}")
    graph = prov.get("@graph", [])
    entities = {x.get("@id"): x for x in graph if x.get("@type") == "prov:Entity"}
    activities = [x for x in graph if x.get("@type") == "prov:Activity"]
    if base not in entities or not activities:
        raise ValueError("PROV sidecar lacks release entity/activity")
    for used in activities[0].get("prov:used", []):
        used_id = str(used.get("@id", ""))
        if any(marker in used_id for marker in ("/data/canonical_", "/data/exports/", "/ecology-core.tbx", "/ecology-core.skos.jsonld")):
            raise ValueError(f"PROV activity lists derived artifact as source input: {used_id}")
    for name in expected:
        entity = entities.get(f"{base}/distribution/{name}")
        if not entity or entity.get("spdx:checksumValue") != digests[name]:
            raise ValueError(f"PROV sidecar hash mismatch: {name}")
    return {"distributions": len(expected), "ok": True}


def validate(root: Path) -> dict[str, Any]:
    return {"status": "passed", "manifest": manifest_contract(root), "json_csv_id_parity": parity(root), "canonical_semantics": canonical_semantics(root), "glossary_translation_cleanliness": glossary_cleanliness(root), "sidecar_url_hash_references": sidecars(root), "unknown_policy": "unknown and unavailable remain explicit states"}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", type=Path, default=Path("."))
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--receipt", type=Path)
    args = parser.parse_args()
    try:
        receipt = validate(args.root)
        code = 0
    except Exception as exc:
        receipt, code = {"status": "failed", "error": str(exc)}, 1
    payload = json.dumps(receipt, ensure_ascii=False, sort_keys=True, indent=2) + "\n"
    if args.receipt:
        args.receipt.write_text(payload, encoding="utf-8", newline="\n")
    print(payload if args.json else ("Wave 1 validation passed" if code == 0 else f"Wave 1 validation failed: {receipt['error']}"), end="")
    return code


if __name__ == "__main__":
    raise SystemExit(main())
