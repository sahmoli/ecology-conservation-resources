# Changelog

All notable changes to `ecology-conservation-resources` will be documented in this file.

## [v2027.1.2] - 2027-01-01

### Changed
- Converged the canonical release on the clean 142-sense `ecoterm v1.0` glossary (`glossary.json`, `glossary.csv`, `glossary-translate.tsv`, `README.md`, `termbase.json`, `pdf2zh-core.csv`) matching `v2027.1.1`, and removed `data/glossary/archive/`.
- Rebuilt `data/canonical_records.json` cleanly at 400 records (`258` non-glossary + `142` `ecoterm v1.0` glossary senses) with `data/canonical_migration_report.json`.
- Retained all 15 rows in `data/journal-cfps.csv` for historical lookup, marked the 3 expired `2026-12-31` CFPs as `closed` (`deadline.kind = "closed"`, `status = "closed"`) in `canonical_records.json`, and removed those 3 expired events from upcoming `calendars/deadlines-all.ics` (now 39 events).
- Fixed `calendars/deadlines-grants.ics` description typo (`grant deadlines`) and corrected `HORIZON-NATURE-2027-02-04` consortium wording (`Horizon Europe`) in both grant/all `.ics` calendars.
- Added top-level `"license": "CC-BY-4.0"` to `data/seminars.json`, fixed `NOTICE` reference in `data/journals-policy.json`, and updated `idea-wild-equipment` validity date and rolling verification notes in `data/grants.json` and `data/grants.csv`.
- Hardened `scripts/build_canonical_records.py` so `"unknown"` licenses are never promoted to `known`, `standards.schema.json` underscore license enums map explicitly to `known`/`restricted`, `intake_status` (`closed`, `rolling`, `hiatus`) and expired cutoffs (`< 2027-01-01`) take precedence, journals default `status` to `"active"` while unverified journals keep `verified_at = "unknown"`, and provenance honestly uses `"ai-assisted"` / `"automated_checked"` (preserving explicit per-row provenance in `standards.json`).
- Fixed `scripts/export_citations.py` to escape LaTeX special characters (`\&`, `\%`, `\_`, `\#`) in BibTeX text fields, emit `@misc` (BibTeX) and `SER` (RIS) for whole journals, include `year` / `PY` for standards records, and emit valid comment-free RIS starting with `TY  - `.
- Fixed `scripts/build_metadata.py` with explicit `.bib` (`application/x-bibtex`) and `.ris` (`application/x-research-info-systems`) MIME mappings for deterministic cross-platform SHA-256 digests, and excluded derived `data/exports/*` artifacts from `source_bound()` / `prov:used`.
- Hardened `scripts/validate_wave1.py`, unit tests (`sys.executable`, no hardcoded `python3`), and governance docs (`SOURCE_OF_TRUTH.md`, `AUDIT.md`, `RELEASE_CHECKLIST.md`, `RESOURCE_SCHEMA.md`, `README*.md`).

## [2026-12-31] - Canonical migration layer and Wave 1 governance

### Added
- Added `AUDIT.md`, `SOURCE_OF_TRUTH.md`, `RESOURCE_SCHEMA.md`, `RELEASE_CHECKLIST.md`, `DECISIONS.md`, and `REJECTED.md` with dated baseline evidence and rollback rules.
- Added `data/resource.schema.json` as the versioned canonical record target.
- Added lossless `data/canonical_records.json` and `data/canonical_migration_report.json` with `scripts/build_canonical_records.py` and `scripts/validate_canonical.py`.
- Added deterministic Schema.org Dataset, DCAT 3, and PROV JSON-LD sidecars (`data/metadata/`) with `scripts/build_metadata.py` and `scripts/validate_metadata.py`.
- Added citation exports (`data/exports/`) with `scripts/export_citations.py`, Wave 1 hardening gate `scripts/validate_wave1.py`, and `.github/workflows/quality.yml`.

## [2026-12-30] - Glossary replaced by `ecoterm v1.0` (`v2027.1.1`)

### Changed
- Replaced legacy `data/glossary/` files (draft YAML, 1,129-row `reference-lexicon.*`, `ecology-core.tbx`, `ecology-core.skos.jsonld`, `crosswalks.sssom.tsv`, Vale/textlint exports, and species checklist cache) with clean `ecoterm v1.0` outputs (build commit `3bc1c958e83ea590c69b7b9e6642ccc75c3fddb0`).
- Installed `glossary.json` (142 core senses), sanitized public `termbase.json` (142 core senses, 62 with red-flag warnings, 37 contrastive cards, 533 Darwin Core, 1,607 IPBES, 15 KMGBF, 61 Wikidata Q-IDs, 125 FAO AGROVOC reference labels, 52 Crossref-verified DOIs, 874 *Biodiversity Science* aggregate telemetry), `pdf2zh-core.csv` (134 polysemy-filtered pairs), and clean 142-sense `glossary.csv` / `glossary-translate.tsv`.
- Updated `NOTICE`, `README.md`, `README.zh-CN.md`, `assets/hero-v7.svg`, `assets/architecture-v7.svg`, `CITATION.cff`, `.github/ISSUE_TEMPLATE/02-propose-glossary-term.yml`, and `skills/`. Added `skills/ecology-term-guard/SKILL.md`.

## [2027.1.0-preview] - 2026-12-25

### Added
- Initial public release of allowlist-filtered datasets (`grants`, `journals`, `conferences`, `seminars`), RFC 5545 calendars, and read-only agent skill. (Legacy glossary artifacts superseded by `ecoterm v1.0` on 2026-12-30.)
