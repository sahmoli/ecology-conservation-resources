"""Validate generated Schema.org, DCAT 3 and PROV metadata sidecars."""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import Any


SIDECARS = {
    "schemaorg": "data/metadata/schemaorg.jsonld",
    "dcat": "data/metadata/dcat.jsonld",
    "prov": "data/metadata/prov.jsonld",
}


def load(root: Path, rel: str) -> Any:
    return json.loads((root / rel).read_text(encoding="utf-8"))


def check(root: Path) -> dict[str, Any]:
    manifest = load(root, "data/release.json")
    release_id = manifest.get("release_id")
    source_commit = manifest.get("source_commit")
    if not release_id or not source_commit:
        raise ValueError("release_id and source_commit are required")
    base_id = f"{manifest['repository']}/releases/{release_id}"
    expected_files = sorted(path for path in manifest.get("file_list", []) if not path.startswith("data/metadata/"))
    expected_digests = manifest.get("sha256", {})
    receipt: dict[str, Any] = {"status": "passed", "release_id": release_id, "source_commit": source_commit, "checks": {}}

    for name, rel in SIDECARS.items():
        path = root / rel
        if not path.is_file():
            raise ValueError(f"missing metadata sidecar: {rel}")
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        if expected_digests.get(rel) != digest:
            raise ValueError(f"manifest checksum mismatch for metadata sidecar: {rel}")
        receipt["checks"][f"{name}_json_syntax"] = {"ok": True, "sha256": digest}

    schema = load(root, SIDECARS["schemaorg"])
    schema_dist = schema.get("distribution", [])
    schema_names = sorted(item.get("name") for item in schema_dist)
    if schema.get("@context") != "https://schema.org" or schema.get("@type") != "Dataset":
        raise ValueError("Schema.org sidecar is not a Dataset")
    if schema.get("@id") != base_id or schema.get("version") != release_id or schema.get("sourceCommit") != source_commit:
        raise ValueError("Schema.org release identity binding failed")
    if schema_names != expected_files:
        raise ValueError("Schema.org distribution list does not match manifest file list")
    for item in schema_dist:
        if expected_digests.get(item["name"]) != item.get("sha256"):
            raise ValueError(f"Schema.org digest mismatch: {item.get('name')}")
    receipt["checks"]["schemaorg_dataset"] = {"ok": True, "distributions": len(schema_dist), "canonical_records": schema.get("canonicalRecordCount")}

    dcat = load(root, SIDECARS["dcat"])
    dcat_dist = dcat.get("dcat:distribution", [])
    dcat_names = sorted(item.get("dct:title", {}).get("@value") for item in dcat_dist)
    if dcat.get("@type") != "dcat:Dataset" or dcat.get("@id") != base_id:
        raise ValueError("DCAT sidecar is not bound to the release dataset")
    if dcat_names != expected_files:
        raise ValueError("DCAT distribution list does not match manifest file list")
    if not any("vocab-dcat-3" in item.get("@id", "") for item in dcat.get("dct:conformsTo", [])):
        raise ValueError("DCAT sidecar lacks DCAT 3 conformance declaration")
    for item in dcat_dist:
        title = item["dct:title"]["@value"]
        checksum = item.get("spdx:checksum", {}).get("spdx:checksumValue")
        if expected_digests.get(title) != checksum:
            raise ValueError(f"DCAT digest mismatch: {title}")
    receipt["checks"]["dcat3_metadata"] = {"ok": True, "distributions": len(dcat_dist)}

    prov = load(root, SIDECARS["prov"])
    graph = prov.get("@graph", [])
    entities = {item.get("@id"): item for item in graph if item.get("@type") == "prov:Entity"}
    activities = [item for item in graph if item.get("@type") == "prov:Activity"]
    if not any(item.get("@id") == base_id for item in graph):
        raise ValueError("PROV graph lacks release entity")
    release_entity = entities[base_id]
    value = release_entity.get("prov:value", {})
    if value.get("release_id") != release_id or value.get("source_commit") != source_commit:
        raise ValueError("PROV release identity binding failed")
    if len(activities) != 1 or activities[0].get("prov:generated", {}).get("@id") != base_id:
        raise ValueError("PROV graph must contain one activity generating the release")
    file_entity_ids = {f"{base_id}/distribution/{path}" for path in expected_files}
    if not file_entity_ids.issubset(entities):
        raise ValueError("PROV graph lacks one or more distribution entities")
    for path in expected_files:
        entity = entities[f"{base_id}/distribution/{path}"]
        if entity.get("spdx:checksumValue") != expected_digests.get(path):
            raise ValueError(f"PROV digest mismatch: {path}")
    receipt["checks"]["prov_metadata"] = {"ok": True, "entities": len(entities), "activities": len(activities)}
    receipt["metadata_files"] = list(SIDECARS.values())
    return receipt


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", type=Path, default=Path("."))
    parser.add_argument("--json", action="store_true", dest="as_json")
    parser.add_argument("--receipt", type=Path)
    args = parser.parse_args()
    try:
        receipt = check(args.root)
    except Exception as exc:  # noqa: BLE001 - deterministic CLI receipt
        receipt = {"status": "failed", "error": str(exc)}
        if args.receipt:
            args.receipt.write_text(json.dumps(receipt, ensure_ascii=False, sort_keys=True, indent=2) + "\n", encoding="utf-8", newline="\n")
        print(json.dumps(receipt, ensure_ascii=False, sort_keys=True) if args.as_json else f"metadata validation failed: {exc}", file=sys.stderr)
        return 1
    if args.receipt:
        args.receipt.write_text(json.dumps(receipt, ensure_ascii=False, sort_keys=True, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(receipt, ensure_ascii=False, sort_keys=True) if args.as_json else "Validated Schema.org, DCAT 3 and PROV metadata")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
