"""Build deterministic BibTeX and RIS exports from canonical records.

Records without an explicit DOI, ISSN, ISBN, or Handle are omitted and listed in
``data/exports/citation-export.json``. Missing identifiers remain explicit.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any

IDENTIFIER_FIELDS = (("doi", "DO"), ("issn", "SN"), ("isbn", "SN"), ("handle", "UR"))


def load(root: Path) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    manifest = json.loads((root / "data/release.json").read_text(encoding="utf-8-sig"))
    records = json.loads((root / "data/canonical_records.json").read_text(encoding="utf-8-sig"))["records"]
    return manifest, records


def citation_identifier(row: dict[str, Any]) -> tuple[str, str] | None:
    raw = (row.get("extensions") or {}).get("raw_record") or {}
    citation = row.get("citation")
    if isinstance(citation, dict) and citation.get("identifier_type") and citation.get("identifier"):
        return str(citation["identifier_type"]), str(citation["identifier"])
    for field, _ in IDENTIFIER_FIELDS:
        value = raw.get(field)
        if isinstance(value, str) and value.strip():
            return field, value.strip()
    return None


def key_for(row: dict[str, Any]) -> str:
    key = re.sub(r"[^A-Za-z0-9]+", "-", str(row.get("id", "unknown"))).strip("-").lower()
    return key or "unknown"


def clean(value: Any) -> str:
    return str(value or "").replace("{", "").replace("}", "").replace("\n", " ").strip()


def escape_bibtex_text(value: Any) -> str:
    text = clean(value)
    for char, escaped in (("&", r"\&"), ("%", r"\%"), ("_", r"\_"), ("#", r"\#")):
        text = text.replace(char, escaped)
    return text


def record_year(row: dict[str, Any]) -> str | None:
    raw = (row.get("extensions") or {}).get("raw_record") or {}
    year = raw.get("year")
    if isinstance(year, int) and 1900 <= year <= 2100:
        return str(year)
    if isinstance(year, str) and year.strip().isdigit() and len(year.strip()) == 4:
        return year.strip()
    return None


def build(root: Path) -> dict[str, Any]:
    manifest, records = load(root)
    included: list[dict[str, Any]] = []
    omitted: list[dict[str, Any]] = []
    bib: list[str] = ["% Deterministic export generated from canonical_records.json", f"% release_id: {manifest.get('release_id', 'unknown')}", ""]
    ris: list[str] = []
    for row in sorted(records, key=lambda item: str(item.get("id", ""))):
        identifier = citation_identifier(row)
        if not identifier or row.get("title_en") in (None, "", "unknown"):
            omitted.append({"id": row.get("id", "unknown"), "reason": "missing explicit citation identifier or title", "citation": row.get("citation", "unknown")})
            continue
        id_type, value = identifier
        entry_key = key_for(row)
        title_raw = clean(row.get("title_en"))
        title_bib = escape_bibtex_text(title_raw)
        url = clean(row.get("official_url"))
        resource_type = str(row.get("resource_type", "misc"))
        year = record_year(row)
        bib_type = "misc"
        fields = [f"  title = {{{title_bib}}}", f"  note = {{{escape_bibtex_text(f'resource_type: {resource_type}')}}}"]
        if year:
            fields.append(f"  year = {{{year}}}")
        if url and url != "unknown":
            fields.append(f"  url = {{{url}}}")
        if id_type == "doi":
            fields.append(f"  doi = {{{clean(value)}}}")
        elif id_type in {"issn", "isbn"}:
            fields.append(f"  {id_type} = {{{clean(value)}}}")
        elif id_type == "handle":
            fields.append(f"  howpublished = {{{clean(value)}}}")
        bib.extend([f"@{bib_type}{{{entry_key},", ",\n".join(fields), "}", ""])
        ris_type = "SER" if resource_type == "journal" else "GEN"
        ris.extend([f"TY  - {ris_type}", f"ID  - {entry_key}", f"TI  - {title_raw}"])
        if year:
            ris.append(f"PY  - {year}")
        if url and url != "unknown":
            ris.append(f"UR  - {url}")
        ris.append(f"{dict(IDENTIFIER_FIELDS).get(id_type, 'N1')}  - {clean(value)}")
        ris.extend(["ER  -", ""])
        included.append({"id": row.get("id"), "key": entry_key, "identifier_type": id_type, "identifier": value})
    outdir = root / "data/exports"
    outdir.mkdir(parents=True, exist_ok=True)
    (outdir / "citations.bib").write_text("\n".join(bib).rstrip() + "\n", encoding="utf-8", newline="\n")
    (outdir / "citations.ris").write_text("\n".join(ris).rstrip() + "\n", encoding="utf-8", newline="\n")
    metadata = {"schema_version": "eco-citation-export/v1", "release_id": manifest.get("release_id", "unknown"), "source": "data/canonical_records.json", "included_count": len(included), "omitted_count": len(omitted), "included": included, "omitted": omitted, "unknown_policy": "Records lacking explicit citation identifiers are omitted and listed here."}
    (outdir / "citation-export.json").write_text(json.dumps(metadata, ensure_ascii=False, sort_keys=True, indent=2) + "\n", encoding="utf-8", newline="\n")
    return metadata


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", type=Path, default=Path("."))
    args = parser.parse_args()
    result = build(args.root)
    print(f"Exported {result['included_count']} citation records and recorded {result['omitted_count']} omissions")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
