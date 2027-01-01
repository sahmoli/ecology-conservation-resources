# Source of Truth

This repository is the public, versioned data source for the Ecology & Conservation Open Resources package. The website is a derived presentation and query surface. Directory records are compiled via AI-assisted curation and automated extraction from official sources; they have not been exhaustively human-audited line by line and always require user verification against the linked official URLs.

## Precedence

1. **Release identity** comes from `data/release.json`, including `release_id`, `source_commit`, `canonical_schema_version`, `file_list`, and SHA-256 digests.
2. **Published data bytes** are the files named by `data/release.json` under `sha256`. A file not in the manifest is not part of the release contract.
3. **Record meaning** comes from the native module record and its official `official_url` / source fields. Missing evidence stays empty or `unknown`; it is never inferred silently.
4. **Canonical records** are a lossless derived layer in `data/canonical_records.json`. The native record is preserved under each record's `extensions.raw_record`, and `data/canonical_migration_report.json` documents the field-level mapping and unknown-value policy.
5. **Website pages and navigation counts** are generated consumers. They must expose the same release identity and counts and must never become a second hand-maintained source.
6. **Historical releases** are immutable Git tags and release assets. A current working snapshot is cited by pinned commit plus `source_generation_id`.

## Processing states

- `ai-assisted`: AI-assisted curation from official sources or open registries; requires user verification against the linked `official_url`.
- `source`: primary source or official registry evidence.
- `ai-draft`: machine-assisted extraction that still needs review.
- `juan-confirmed`: explicit owner confirmation. This value must not be inferred from an automated pass.
- `human_reviewed`: an individual record was reviewed by a qualified human. The current release does not claim exhaustive review.
- `automated_checked`: deterministic checks passed. This is a validation result, not a scientific endorsement.

## Canonical migration

`data/resource.schema.json` defines the target record contract. Release `v2027.1.2` provides a lossless canonical layer of 410 records (`258` non-glossary resource records plus `152` G2 bilingual glossary terms: `142` curated `ecoterm v1.0` ecology senses + `10` merged official UN CBD-KMGBF terms, with `37` literature-backed contrastive pairs) in `data/canonical_records.json`, with stable IDs, explicit source and rights states (`CC-BY-4.0` / `LicenseRef-UN-Public-Domain-Official-Decision`), honest provenance (`ai-assisted` for directory modules, preserving explicit per-row provenance in `data/standards/standards.json`), release identity, content hashes, and a field-level migration report. Existing module files remain in their native shapes and are retained as the original inputs. Historical `v2027.1.1` remains available via its immutable Git tag. Website parity and browser-level page/download checks remain external gates.

## Release workflow

1. Update source files without overwriting originals.
2. Run `python scripts/build_canonical_records.py .` and `python scripts/export_citations.py .`.
3. Update `data/release.json` with `release_id`, `source_commit`, counts, `file_list`, and SHA-256 digests.
4. Run `python scripts/build_metadata.py .` and refresh the `data/metadata/*.jsonld` SHA-256 entries in `data/release.json`.
5. Run `python scripts/verify_release.py . --json`.
6. Run `python scripts/validate_resources.py . --json --receipt resource-validation.json`.
7. Run `python scripts/validate_canonical.py . --json --receipt canonical-validation.json`.
8. Run `python scripts/validate_metadata.py . --json --receipt metadata-validation.json`.
9. Run `python scripts/validate_wave1.py . --json` and `python -m unittest discover -s tests -v`.
10. Build the website from the same release manifest and run its page/download parity checks.
11. Tag and publish only after all P0 gates pass. Keep the preceding tag available for rollback.
