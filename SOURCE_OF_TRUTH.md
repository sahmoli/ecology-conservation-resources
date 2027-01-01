# Source of Truth

This repository is the public, versioned data source for the Ecology & Conservation Open Resources package. The website is a derived presentation and query surface.

## Precedence

1. **Release identity** comes from `data/release.json`, including `release_id`, `source_commit`, `canonical_schema_version`, `file_list`, and SHA-256 digests.
2. **Published data bytes** are the files named by `data/release.json` under `sha256`. A file not in the manifest is not part of the release contract.
3. **Record meaning** comes from the native module record and its official `official_url` / source fields. Missing evidence stays empty or `unknown`; it is never inferred silently.
4. **Canonical records** are a lossless derived layer in `data/canonical_records.json`. The native record is preserved under each record's `extensions.raw_record`, and `data/canonical_migration_report.json` documents the field-level mapping and unknown-value policy.
5. **Website pages and navigation counts** are generated consumers. They must expose the same release identity and counts and must never become a second hand-maintained source.
6. **Historical releases** are immutable Git tags and release assets. A current working snapshot is cited by pinned commit plus `source_generation_id`.

## Processing states

- `source`: primary source or official registry evidence.
- `ai-draft`: machine-assisted extraction that still needs review.
- `juan-confirmed`: explicit owner confirmation. This value must not be inferred from an automated pass.
- `human_reviewed`: an individual record was reviewed by a qualified human. The current release does not claim exhaustive review.
- `automated_checked`: deterministic checks passed. This is a validation result, not a scientific endorsement.

## Canonical migration

`data/resource.schema.json` defines the target record contract. The current `v2027.1.2-candidate` has completed a lossless migration of 443 records into `data/canonical_records.json`, with stable IDs, source and rights states, provenance, release identity, content hashes, and a field-level migration report. Existing module files remain in their native shapes and are retained as the original inputs. The 185-sense site glossary snapshot is the owner-approved choice B candidate input. The prior 142-sense `v2027.1.1` glossary is preserved under `data/glossary/archive/v2027.1.1/` and its immutable Git tag. No native record was overwritten. Website parity and browser-level page/download checks remain external gates.

## Release workflow

1. Update source files without overwriting originals.
2. Generate normalized outputs and a candidate `data/release.json`.
3. Run `python scripts/verify_release.py . --json`.
4. Run `python scripts/validate_resources.py . --json --receipt resource-validation.json`.
5. Run `python scripts/validate_canonical.py . --json --receipt canonical-validation.json`.
6. Run `python scripts/build_metadata.py .` and `python scripts/validate_metadata.py . --json --receipt metadata-validation.json`.
7. Build the website from the same candidate release and run its page/download parity checks.
8. Review the receipts, field-level migration report, diff, changelog, and license/rights states.
9. Tag and publish only after all P0 gates pass. Keep the preceding tag available for rollback.
