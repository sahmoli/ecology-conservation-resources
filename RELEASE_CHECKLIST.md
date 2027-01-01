# Release Checklist

Run from the repository root for every release.

## Release `v2027.1.2` convergence gates

- [x] Synced G2 Scholarly Rigor 152-term bilingual glossary (`142` curated ecology senses + `10` merged official UN CBD-KMGBF terms, `37` literature-backed contrastive pairs, `61` translation-pitfall notes, `0` Wikidata clutter) across `glossary.json`, `glossary.csv`, `glossary-translate.tsv`, `termbase.json`, `pdf2zh-core.csv`, `ecology-core.tbx`, `ecology-core.skos.jsonld`, and removed `data/glossary/archive/`.
- [x] Kept all 15 `journal-cfps.csv` rows for historical lookup, marked the 3 expired `2026-12-31` CFPs as `closed` in `canonical_records.json`, and removed them from upcoming `calendars/deadlines-all.ics` (39 events).
- [x] Fixed calendar text defects (`deadlines-grants.ics` typo and `HORIZON-NATURE-2027-02-04` Horizon Europe consortium wording), added `license` to `data/seminars.json`, fixed `NOTICE` link in `data/journals-policy.json`, and updated `idea-wild-equipment` validity/notes.
- [x] Fixed rights mapping (no `"unknown"` promoted to `known`), deadline/status semantics, honest AI-assisted provenance wording, LaTeX-safe BibTeX / comment-free RIS exports, and cross-platform MIME / `source_bound()` sidecars.

## P0 data and version gates

- [x] `data/release.json` has `release_id: "v2027.1.2"`, `source_commit`, `canonical_schema_version`, `file_list`, checksums, counts (`152` bilingual glossary terms, `410` canonical records), changelog, and validation summary.
- [x] `python scripts/verify_release.py . --json` passes.
- [x] `python scripts/validate_resources.py . --json --receipt resource-validation.json` passes.
- [x] JSON/CSV IDs, glossary terms (`152` across JSON/CSV/TSV/termbase/TBX/SKOS), and ICS event counts (`39` / `19` / `4`) match the manifest.
- [x] No source record is silently overwritten. Canonical migration retains full `raw_record` snapshots and a field-level migration report.
- [x] Each canonical record has source URL/type, verified date (or literal `unknown`), rights state, release ID, provenance, and `review_state`.
- [x] `python scripts/validate_canonical.py . --json --receipt canonical-validation.json` passes with complete 410-record source-ID parity.
- [x] `python scripts/validate_wave1.py . --json` and `python -m unittest discover -s tests -v` pass.
- [ ] Website and downloads expose the same `v2027.1.2` release ID and counts as the manifest (external site repository gate).
- [ ] P0 privacy, security, license, and version-parity issues are zero across site deployment.

## P1 search and information architecture

- [x] CSV/JSON/ICS/BibTeX/RIS exports are generated deterministically from the release (`data/exports/`).
- [ ] Cross-module search indexes stable IDs and both language labels (site repository).
- [ ] Filters and query state are shareable and recoverable from URLs (site repository).
- [ ] Empty, stale, unverified, and unavailable states are explicit on rendered pages (site repository).

## P2 interface quality

- [ ] EN and ZH navigation, headings, counts, and field labels are parity-tested (site repository).
- [ ] Keyboard, focus, reduced motion, reflow, labels, error messages, contrast, and touch targets pass automated and manual checks (site repository).
- [ ] Representative pages meet agreed LCP, INP, and CLS thresholds (site repository).

## P3 machine access

- [x] `python scripts/build_metadata.py .` generates byte-identical JSON-LD sidecars across Windows and Linux.
- [x] `python scripts/validate_metadata.py . --json --receipt metadata-validation.json` passes and is retained.
- [x] Schema.org Dataset, DCAT 3, and PROV metadata bind `release_id`, `source_commit`, distribution SHA-256 values, and canonical record count (`410`).
- [x] Unknown license or provenance facts remain explicit as `unknown` or `unavailable`; metadata generation does not infer permissions.
- [ ] Sitemap, robots, `llms.txt`, and the agent catalog point to `v2027.1.2` (site repository).
- [ ] Machine-readable indexes and API responses expose evidence and uncertainty without leaking sensitive locations (site repository).

## Rollback

Keep the preceding release tags (`v2027.1.1`, `v2027.1.0`) and assets. If a gate fails after publication, restore the previous tag and manifest, mark the bad release deprecated, and publish a corrective changelog. Never delete a historical asset used by a citation.
