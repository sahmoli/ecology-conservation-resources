## [2027.1.2-candidate] - 2027-01-01

### Changed
- Owner-approved glossary policy B promotes the 185-sense `juanli.me` site snapshot to the canonical candidate release.
- Preserved the prior 142-sense `v2027.1.1` glossary at `data/glossary/archive/v2027.1.1/glossary.json` and in Git history.
- Rebuilt the lossless canonical layer at 443 records and regenerated Schema.org, DCAT 3, and PROV metadata sidecars.

### Governance
- Candidate publication remains pending owner acceptance. No push or deployment was performed.
- Rights and provenance unavailable in the site snapshot remain explicit `unknown`.

## [2026-12-31] - Baseline governance and release gate

### Added
- Added `AUDIT.md`, `SOURCE_OF_TRUTH.md`, `RESOURCE_SCHEMA.md`, `RELEASE_CHECKLIST.md`, `DECISIONS.md`, and `REJECTED.md` with dated baseline evidence and rollback rules.
- Added `data/resource.schema.json` as the versioned canonical record target.
- Added `scripts/validate_resources.py` and expanded `scripts/verify_release.py` with manifest safety, JSON/CSV ID parity, glossary parity, ICS counts, and machine-readable receipts.
- Added `.github/workflows/quality.yml` for dependency-free release integrity checks.

### Changed
- Added release identity, file inventory, website route observations, validation summary, and changelog fields to `data/release.json` without changing existing source record bytes.
- Linked release governance documents from both README languages.

### Known limits
- Native module records are not yet fully materialized into canonical records. External website parity and the `/resources/` root redirect remain site-repository gates.

## [2026-12-31] - Canonical migration layer

### Added
- Added a lossless `data/canonical_records.json` layer for 400 grants, journals, CFPs, standards, conferences, seminar series/talks and glossary senses.
- Added `data/canonical_migration_report.json`, `scripts/build_canonical_records.py` and `scripts/validate_canonical.py` for deterministic field mapping, reproducible content hashes and source-ID parity. Missing access dates and unsupported rights remain explicit `unknown` values.
# Changelog

All notable changes to `ecology-conservation-resources` will be documented in this file.

## [2026-12-30] - Glossary replaced by `ecoterm v1.0`

### Changed
- Replaced legacy `data/glossary/` files (185-sense draft YAML, 1,129-row `reference-lexicon.*`, `ecology-core.tbx`, `ecology-core.skos.jsonld`, `crosswalks.sssom.tsv`, Vale/textlint exports, and species checklist cache) with clean `ecoterm v1.0` outputs from `ecoterm v1.0` (build commit `3bc1c958e83ea590c69b7b9e6642ccc75c3fddb0`).
- Installed `glossary.json` (142 core senses), sanitized public `termbase.json` (142 core senses, 62 with red-flag warnings, 37 contrastive cards, 533 Darwin Core, 1,607 IPBES, 15 KMGBF, 61 Wikidata Q-IDs, 125 FAO AGROVOC reference labels, 52 Crossref-verified DOIs, 874 *Biodiversity Science* aggregate telemetry), `pdf2zh-core.csv` (134 polysemy-filtered pairs), and clean 142-sense `glossary.csv` / `glossary-translate.tsv`.
- Updated `NOTICE`, `README.md`, `README.zh-CN.md`, `assets/hero-v7.svg`, `assets/architecture-v7.svg`, `CITATION.cff`, `.github/ISSUE_TEMPLATE/02-propose-glossary-term.yml`, and `skills/`. Added `skills/ecology-term-guard/SKILL.md`.

## [2027.1.0-preview] - 2026-12-25

### Added
- Initial public release of allowlist-filtered datasets (`grants`, `journals`, `conferences`, `seminars`), RFC 5545 calendars, and read-only agent skill. (Legacy glossary artifacts superseded by `ecoterm v1.0` on 2026-12-30.)
