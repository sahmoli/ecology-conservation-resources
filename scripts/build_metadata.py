"""Generate deterministic Schema.org, DCAT 3 and PROV JSON-LD sidecars."""
from __future__ import annotations

import argparse
import json
import mimetypes
from pathlib import Path
from typing import Any


def read_json(root: Path, rel: str) -> Any:
    return json.loads((root / rel).read_text(encoding="utf-8-sig"))


def dataset_id(manifest: dict[str, Any]) -> str:
    return f"{manifest['repository']}/releases/{manifest['release_id']}"


def published_files(manifest: dict[str, Any]) -> list[str]:
    # Metadata sidecars are derived from the manifest and deliberately excluded
    # from their own distribution list to avoid a self-referential hash cycle.
    return sorted(path for path in manifest.get("file_list", []) if not path.startswith("data/metadata/"))


def source_bound(path: str) -> bool:
    """Return whether a path is part of the pinned upstream source snapshot.

    Canonical migration outputs are candidate-release artifacts. Their bytes are
    hashed and distributed, but the older manifest source commit cannot be used
    as a download URL for them.
    """
    return path not in {"data/canonical_records.json", "data/canonical_migration_report.json"}


def format_for(path: str) -> str:
    # Keep output stable across Python/mimetypes databases used by local and CI runners.
    explicit = {".md": "text/markdown", ".json": "application/json", ".jsonld": "application/ld+json", ".csv": "text/csv", ".tsv": "text/tab-separated-values", ".ics": "text/calendar", ".txt": "text/plain", ".yaml": "application/yaml", ".yml": "application/yaml", ".xml": "application/xml"}
    suffix = Path(path).suffix.lower()
    if suffix in explicit:
        return explicit[suffix]
    mime, _ = mimetypes.guess_type(path)
    return mime or "application/octet-stream"


def license_url(manifest: dict[str, Any]) -> str:
    value = manifest.get("license_data", "unknown")
    known = {
        "CC-BY-4.0": "https://creativecommons.org/licenses/by/4.0/",
        "CC-BY-4.0+": "https://creativecommons.org/licenses/by/4.0/",
        "CC0-1.0": "https://creativecommons.org/publicdomain/zero/1.0/",
    }
    return known.get(value, "unknown")


def description(manifest: dict[str, Any]) -> str:
    counts = manifest.get("counts", {})
    return (
        "Open ecology and conservation research resources with deterministic release identity, "
        f"including {counts.get('grants', 'unknown')} grants, {counts.get('journals', 'unknown')} journals, "
        f"{counts.get('standards', 'unknown')} reporting standards, {counts.get('conferences', 'unknown')} conferences, "
        f"{counts.get('glossary_core', 'unknown')} bilingual glossary senses and RFC 5545 calendars."
    )


def build(root: Path) -> dict[str, dict[str, Any]]:
    manifest = read_json(root, "data/release.json")
    release_id = str(manifest.get("release_id", "unknown"))
    source_commit = str(manifest.get("source_commit", "unknown"))
    repository = str(manifest.get("repository", "unknown"))
    website = str(manifest.get("website", "unknown"))
    generated_at = str(manifest.get("generated_at_utc", "unknown"))
    data_license = license_url(manifest)
    base_id = dataset_id(manifest)
    raw_base = repository.replace("https://github.com/", "https://raw.githubusercontent.com/") + "/" + source_commit + "/"
    schema_url = f"{repository}/blob/main/data/resource.schema.json"
    records = []
    if (root / "data/canonical_records.json").is_file():
        records = read_json(root, "data/canonical_records.json").get("records", [])
    distributions_schema: list[dict[str, Any]] = []
    distributions_dcat: list[dict[str, Any]] = []
    prov_entities: list[dict[str, Any]] = []
    for rel in published_files(manifest):
        digest = manifest.get("sha256", {}).get(rel, "unknown")
        dist_id = f"{base_id}/distribution/{rel}"
        content_url = raw_base + rel if source_bound(rel) else "unknown"
        availability = "source_commit" if source_bound(rel) else "candidate_only"
        distributions_schema.append({
            "@type": "DataDownload",
            "@id": dist_id,
            "name": rel,
            "contentUrl": content_url,
            "encodingFormat": format_for(rel),
            "sha256": digest,
            "availability": availability,
        })
        distributions_dcat.append({
            "@id": dist_id,
            "@type": "dcat:Distribution",
            "dct:title": {"@value": rel, "@language": "en"},
            "dcat:downloadURL": {"@id": content_url},
            "dct:accessRights": {"@value": availability},
            "dct:format": {"@value": format_for(rel)},
            "spdx:checksum": {
                "@type": "spdx:Checksum",
                "spdx:algorithm": {"@id": "spdx:checksumAlgorithm_sha256"},
                "spdx:checksumValue": digest,
            },
        })
        prov_entities.append({
            "@id": dist_id,
            "@type": "prov:Entity",
            "dct:identifier": rel,
            "spdx:checksumValue": digest,
        })
    schema = {
        "@context": "https://schema.org",
        "@type": "Dataset",
        "@id": base_id,
        "name": "Ecology & Conservation Open Resources",
        "description": description(manifest),
        "url": website,
        "version": release_id,
        "identifier": [release_id, source_commit],
        "dateModified": generated_at,
        "license": data_license,
        "isAccessibleForFree": True,
        "creator": {"@type": "Person", "name": "Juan Li", "url": "https://juanli.me/"},
        "distribution": distributions_schema,
        "variableMeasured": sorted(manifest.get("counts", {}).keys()),
        "measurementTechnique": "Deterministic release manifest validation and lossless canonical migration",
        "keywords": ["ecology", "conservation biology", "open data", "bilingual glossary"],
        "releaseId": release_id,
        "sourceCommit": source_commit,
        "canonicalRecordCount": len(records),
    }
    dcat = {
        "@context": {
            "dcat": "http://www.w3.org/ns/dcat#",
            "dct": "http://purl.org/dc/terms/",
            "foaf": "http://xmlns.com/foaf/0.1/",
            "spdx": "http://spdx.org/rdf/terms#",
            "prov": "http://www.w3.org/ns/prov#",
            "xsd": "http://www.w3.org/2001/XMLSchema#",
        },
        "@id": base_id,
        "@type": "dcat:Dataset",
        "dct:title": {"@value": "Ecology & Conservation Open Resources", "@language": "en"},
        "dct:description": {"@value": description(manifest), "@language": "en"},
        "dct:identifier": release_id,
        "dct:issued": generated_at,
        "dct:modified": generated_at,
        "dct:license": {"@id": data_license},
        "dct:conformsTo": [{"@id": "https://www.w3.org/TR/vocab-dcat-3/"}, {"@id": schema_url}],
        "dcat:landingPage": {"@id": website},
        "dcat:distribution": distributions_dcat,
        "dcat:keyword": sorted(manifest.get("counts", {}).keys()),
        "dcat:theme": [{"@id": "http://publications.europa.eu/resource/authority/data-theme/ENVI"}],
        "foaf:homepage": {"@id": website},
    }
    activity_id = f"{base_id}/activity/canonical-migration"
    agent_id = f"{repository}#agent"
    prov = {
        "@context": {
            "prov": "http://www.w3.org/ns/prov#",
            "dct": "http://purl.org/dc/terms/",
            "spdx": "http://spdx.org/rdf/terms#",
            "xsd": "http://www.w3.org/2001/XMLSchema#",
        },
        "@graph": [
            {
                "@id": base_id,
                "@type": "prov:Entity",
                "dct:identifier": release_id,
                "prov:value": {"release_id": release_id, "source_commit": source_commit},
                "prov:hadMember": [{"@id": item["@id"]} for item in prov_entities],
                "prov:wasGeneratedBy": {"@id": activity_id},
                "prov:wasAttributedTo": {"@id": agent_id},
            },
            {
                "@id": activity_id,
                "@type": "prov:Activity",
                "prov:used": [{"@id": f"{repository}/blob/{source_commit}/{path}"} for path in published_files(manifest) if source_bound(path)],
                "prov:generated": {"@id": base_id},
                "prov:startedAtTime": generated_at,
                "prov:endedAtTime": generated_at,
                "prov:label": "Deterministic release validation and canonical migration",
            },
            {
                "@id": agent_id,
                "@type": "prov:SoftwareAgent",
                "prov:label": "sahmoli/ecology-conservation-resources release pipeline",
                "prov:actedOnBehalfOf": {"@id": "https://juanli.me/"},
            },
            *prov_entities,
        ],
    }
    return {"schemaorg": schema, "dcat": dcat, "prov": prov}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", type=Path, default=Path("."))
    args = parser.parse_args()
    outputs = build(args.root)
    outdir = args.root / "data/metadata"
    outdir.mkdir(parents=True, exist_ok=True)
    for name, payload in outputs.items():
        (outdir / f"{name}.jsonld").write_text(json.dumps(payload, ensure_ascii=False, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    print(f"Generated {len(outputs)} JSON-LD metadata sidecars")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
