# Baseline Snapshot & v2027.1.2 Audit

**Release date:** 2027-01-01 UTC  
**Repository:** <https://github.com/sahmoli/ecology-conservation-resources>  
**Release:** `v2027.1.2`  
**Previous tags:** `v2027.1.1` (`6d228e50d9ab694591995561be076f56139bb417`), `v2027.1.0` (`bd63c66e6a21e5332c4baac565bec2e1368b348d`)

## Verified repository facts

- Top-level assets include `data/`, `calendars/`, `scripts/`, `skills/`, `assets/`, `examples/`, `tests/`, issue templates, `README.md`, `README.zh-CN.md`, `CITATION.cff`, `NOTICE`, `LICENSE-DATA`, and `LICENSE-CODE`.
- `data/release.json` declares exact-byte SHA-256 digests, `source_commit`, `canonical_schema_version`, `file_list`, counts, and a machine-readable `validation_summary` for grants (66), journals (70), journal CFPs (15 retained for historical lookup, with 3 expired `2026-12-31` CFPs marked `closed` in canonical records and removed from upcoming `calendars/deadlines-all.ics`), standards (55), repositories (6), conferences (28), seminar series (20), upcoming seminar talks (4), `ecoterm v1.0` glossary layers (142 core senses), calendars (39 upcoming events in `deadlines-all.ics`, 19 in `deadlines-grants.ics`, 4 in `seminars.ics`), derived canonical layers, citation exports, and JSON-LD sidecars.
- Directory records are compiled via AI-assisted curation from official sources and validated deterministically (`review_state: automated_checked`). Users must verify final details against the linked `official_url`.
- Native module files remain heterogeneous by design. Release `v2027.1.2` materializes all 400 source records (`258` non-glossary + `142` `ecoterm v1.0` glossary senses) in a lossless `data/canonical_records.json` layer with `data/canonical_migration_report.json`.
- There is no repository-local generator that proves the public website pages, downloads, and this release manifest came from one build. Website parity remains an external gate in the site repository.

## Glossary convergence (`ecoterm v1.0`)

- Release `v2027.1.2` converges on the clean 142-sense `ecoterm v1.0` glossary (`glossary.json`, `glossary.csv`, `glossary-translate.tsv`, `README.md`, `termbase.json`, `pdf2zh-core.csv`), matching `v2027.1.1`.
- All 142 senses align across `glossary.json`, `termbase.json`, `glossary.csv`, `glossary-translate.tsv` (0 literal `"unknown"` cells), `README.md`, `README.zh-CN.md`, `CITATION.cff`, `NOTICE`, and `assets/hero-v7.svg`.
- The temporary `data/glossary/archive/` directory from the superseded draft branch has been removed; immutable `v2027.1.1` remains preserved as a Git tag.

## Open P0/P1 external site findings

The following observations were recorded separately at 2026-12-31 UTC and must be rechecked in the site repository before deploying a website update:

1. `https://juanli.me/resources/` returned HTTP 301 to `/resources/funding/`. The unified root index or documented redirect remains an external site-repository item.
2. Public website parity with the `v2027.1.2` manifest (`142` core glossary senses, `400` canonical records, `39` upcoming events in `deadlines-all.ics`) must be proved in the site repository build.
3. Page-level EN/ZH, download, JSON-LD, accessibility, and performance checks must be attached to site CI.

## Machine-readable metadata & citation exports

Release `v2027.1.2` ships deterministic citation exports (`data/exports/citations.bib`, `data/exports/citations.ris`, `data/exports/citation-export.json`) and three JSON-LD sidecars under `data/metadata/`:

- `schemaorg.jsonld` declares a Schema.org `Dataset` with the release ID, source commit, canonical record count (`400`), explicit cross-platform MIME types (including `application/x-bibtex` and `application/x-research-info-systems`), and each distribution's SHA-256 digest.
- `dcat.jsonld` declares a DCAT 3 `Dataset` with SPDX SHA-256 checksums for the same distribution inventory.
- `prov.jsonld` records the release entity, the pipeline activity, the software agent, source-commit inputs, and checksum-bearing distribution entities.

The sidecars intentionally exclude `data/metadata/` from their own distribution lists to avoid a self-referential hash cycle. Derived pipeline outputs (`data/canonical_records.json`, `data/canonical_migration_report.json`, and `data/exports/*`) are marked `derived_artifact` with `contentUrl: "unknown"` and excluded from `prov:used` so older `source_commit` links never 404 or create circular provenance inputs.

## Verification commands

```text
python scripts/verify_release.py . --json
python scripts/validate_resources.py . --json --receipt resource-validation.json
python scripts/validate_canonical.py . --json --receipt canonical-validation.json
python scripts/validate_metadata.py . --json --receipt metadata-validation.json
python scripts/validate_wave1.py . --json
python -m unittest discover -s tests -v
```

## Recheck rule

Public-site observations are time-stamped evidence, not permanent facts. Before deploying the website from a new release, rerun URL, count, language, redirect, and download checks in the site repository and attach their receipt.
