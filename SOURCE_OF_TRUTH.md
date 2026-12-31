# Source of Truth

This repository is the public, versioned data source for the Ecology & Conservation Open Resources package. The website is a derived presentation and query surface.

## Precedence

1. **Release identity** comes from `data/release.json`, including `release_id`, `source_commit`, `canonical_schema_version`, `file_list`, and SHA-256 digests.
2. **Published data bytes** are the files named by `data/release.json` under `sha256`. A file not in the manifest is not part of the release contract.
3. **Record meaning** comes from the native module record and its official `official_url` / source fields. Missing evidence stays empty or `unknown`; it is never inferred silently.
4. **Website pages and navigation counts** are generated consumers. They must expose the same release identity and counts and must never become a second hand-maintained source.
5. **Historical releases** are immutable Git tags and release assets. A current working snapshot is cited by pinned commit plus `source_generation_id`.

## Processing states

- `source`: primary source or official registry evidence.
- `ai-draft`: machine-assisted extraction that still needs review.
- `juan-confirmed`: explicit owner confirmation. This value must not be inferred from an automated pass.
- `human_reviewed`: an individual record was reviewed by a qualified human. The current release does not claim exhaustive review.
- `automated_checked`: deterministic checks passed. This is a validation result, not a scientific endorsement.

## Canonical migration

`data/resource.schema.json` defines the target record contract. Existing module files remain in their native shapes until a migration adds a lossless `canonical_records` layer with stable IDs, source and rights states, provenance, release identity, and content hashes. The migration must preserve the original files and produce a field-level diff.

## Release workflow

1. Update source files without overwriting originals.
2. Generate normalized outputs and a candidate `data/release.json`.
3. Run `python scripts/verify_release.py . --json`.
4. Run `python scripts/validate_resources.py . --json --receipt resource-validation.json`.
5. Build the website from the same candidate release and run its page/download parity checks.
6. Review the receipt, diff, changelog, and license/rights states.
7. Tag and publish only after all P0 gates pass. Keep the preceding tag available for rollback.
