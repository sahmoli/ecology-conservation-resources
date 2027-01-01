# Release Checklist

Run from the repository root for every candidate release.

## Candidate `v2027.1.2-candidate` data and version gates

- [x] Owner-approved glossary policy B promoted the site snapshot to 185 candidate senses.
- [x] Prior `v2027.1.1` 185-sense glossary is retained for rollback and citation.
- [x] Candidate status, source commits, unknown rights, and pending publication are explicit.

## P0 data and version gates

- [x] `data/release.json` has a release ID, source commit, canonical schema version, file list, checksums, counts, changelog, and validation summary.
- [x] `python scripts/verify_release.py . --json` passes.
- [x] `python scripts/validate_resources.py . --json --receipt resource-validation.json` passes.
- [x] JSON/CSV IDs, glossary senses, and ICS event counts match the manifest.
- [x] No source record is silently overwritten. Any canonical migration has a field-level diff.
- [x] Each migrated canonical record has source URL/type, verified or accessed date, rights state, release ID, provenance, and review state.
- [x] `python scripts/validate_canonical.py . --json --receipt canonical-validation.json` passes and its source-ID parity is complete.
- [x] `data/canonical_migration_report.json` records all native sources and unknown-value decisions without overwriting originals.
- [ ] Website and downloads expose the same release ID and counts as the manifest.
- [ ] P0 privacy, security, license, and version-parity issues are zero.

## P1 search and information architecture

- [ ] Cross-module search indexes stable IDs and both language labels.
- [ ] Filters and query state are shareable and recoverable from URLs.
- [ ] Empty, stale, unverified, and unavailable states are explicit.
- [ ] CSV/JSON/ICS/BibTeX/RIS exports are generated from the candidate release where applicable.

## P2 interface quality

- [ ] EN and ZH navigation, headings, counts, and field labels are parity-tested.
- [ ] Keyboard, focus, reduced motion, reflow, labels, error messages, contrast, and touch targets pass automated and manual checks.
- [ ] Representative pages meet the agreed LCP, INP, and CLS thresholds.

## P3 machine access

- [x] Run `python scripts/build_metadata.py .` to generate deterministic JSON-LD sidecars.
- [x] Run `python scripts/validate_metadata.py . --json --receipt metadata-validation.json` and retain the receipt with the candidate release.
- [x] Schema.org Dataset, DCAT 3, and PROV metadata bind the release ID, source commit, distribution SHA-256 values, and canonical record count.
- [x] Unknown license or provenance facts remain explicit as `unknown` or `unavailable`; metadata generation does not infer permissions.
- [ ] Sitemap, robots, `llms.txt` and the agent catalog point to the same release.
- [ ] Machine-readable indexes and API responses expose evidence and uncertainty without leaking sensitive locations.

## Rollback

Keep the preceding release tag and assets. If a gate fails after publication, restore the previous tag and manifest, mark the bad release deprecated, and publish a corrective changelog. Never delete the historical asset used by a citation.
