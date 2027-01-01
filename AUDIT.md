ï»¿# Baseline Snapshot

**Snapshot date:** 2026-12-31 UTC  
**Repository:** <https://github.com/sahmoli/ecology-conservation-resources>  
**Baseline HEAD:** `6d228e50d9ab694591995561be076f56139bb417` (`v2027.1.1`)
**Candidate:** `v2027.1.2-candidate` (owner-approved choice B, publication pending)
**Previous tag:** `v2027.1.0` at `bd63c66e6a21e5332c4baac565bec2e1368b348d`  
**Working tree:** clean in the isolated audit checkout

## Verified repository facts

- Top-level assets include `data/`, `calendars/`, `scripts/verify_release.py`, `skills/`, `assets/`, `examples/`, issue templates, `README.md`, `README.zh-CN.md`, `CITATION.cff`, `NOTICE`, `LICENSE-DATA`, and `LICENSE-CODE`.
- `data/release.json` declares 23 exact-byte SHA-256 digests and counts for grants, journals, CFPs, standards, repositories, conferences, seminars, glossary layers, and calendars. The original manifest did not include `source_commit`, a canonical schema version, a file list, or a machine-readable validation summary.
- The original release verifier passed its 23 digest checks. The new verifier additionally checks JSON/CSV ID parity, glossary parity, ICS event counts, manifest safety, and the canonical schema contract.
- Current native module records remain heterogeneous by design. Only `data/standards/standards.schema.json` existed before this snapshot. The candidate now materializes all 443 source records in a lossless `data/canonical_records.json` layer with a field-level migration report. Native files remain unchanged and retained as originals.
- There is no repository-local generator that proves the public website pages, downloads, and this release manifest came from one build. Website parity remains an external gate.

## Verified public-site observations

The following observations were recorded separately at 2026-12-31 UTC and must be rechecked in the site repository before a production release.

| Route | Observation |
| --- | --- |
| `https://juanli.me/resources/` | HTTP 301 to `/resources/funding/`, then 200. This is a navigation defect for the unified root and remains open. |
| English and Chinese module routes | 200 responses with matching navigation counts: funding 66, journals 70, glossary 185 core, standards 55, conferences 28, seminars 20 series, skills 15. |
| Glossary page | Exposes 142 core senses, 125 AGROVOC references, 37 contrastive cards, 533 Darwin Core records, and 1,607 IPBES labels. These are not the same release-level dimensions as the repository's 142 core / 125 AGROVOC counts and need an explicit crosswalk. |
| Journal page | 70 journals and 15 open CFPs. The previously suspected `$%!d(float64=12850)` template error was not observed in this snapshot. |
| Downloads | CSV/JSON/ICS endpoints returned 200 in the audit. Full content parity with the repository was not established by this repository-only change. |

## Candidate promotion decision

- Owner selected policy B. The 185-sense site snapshot is the canonical candidate input for `v2027.1.2-candidate`.
- The prior 142-sense `v2027.1.1` glossary is preserved at `data/glossary/archive/v2027.1.1/glossary.json` and by its immutable Git tag.
- Rights and provenance unavailable in the site snapshot remain explicitly `unknown`. No publication or deployment was performed.

## Open P0/P1 findings

1. The public `/resources/` root must become a real index or an explicit documented redirect. It currently lands on funding.
2. The repository candidate has a complete 443-record canonical migration with explicit `rights`, `source_type`, `verified_at`, `review_state`, `release_id`, and `content_hash` fields. Public website parity with that candidate release still needs to be proved in the site repository.
3. A site-repository build must publish the same release manifest and receipt used by downloads and page counts.
4. Page-level EN/ZH, download, JSON-LD, accessibility, and performance checks must be attached to the site CI. This repository gate cannot prove them.

## P3 machine-readable metadata added in the working-tree candidate

The candidate now contains three deterministic sidecars under `data/metadata/`.

- `schemaorg.jsonld` declares a Schema.org Dataset with the release ID, source commit, canonical record count, and each manifest distribution's SHA-256 digest.
- `dcat.jsonld` declares a DCAT 3 Dataset and uses SPDX checksum nodes for the same distribution inventory.
- `prov.jsonld` records the release entity, the canonical migration activity, the software agent, source-commit inputs, and checksum-bearing distribution entities.

`scripts/validate_metadata.py` checks JSON syntax, manifest-bound sidecar digests, release identity, distribution parity, DCAT 3 conformance, and PROV entity/activity links. The sidecars do not assert facts absent from `data/release.json`. The data license is read from `license_data`; an unsupported value remains `unknown`.

The metadata output is committed as part of the candidate release inventory, while the sidecars intentionally exclude `data/metadata/` from their own distribution lists so their checksums do not create a self-referential hash cycle. Canonical migration files are marked `candidate_only` with `unknown` download URLs because the pinned pre-migration source commit does not contain those derived artifacts.

## Evidence and commands

```text
python scripts/verify_release.py . --json
python scripts/validate_resources.py . --json --receipt resource-validation.json
```

The release tag and assets are available at <https://github.com/sahmoli/ecology-conservation-resources/releases/tag/v2027.1.1>. The live pages audited were under <https://juanli.me/resources/> and <https://juanli.me/zh/resources/>.

## Recheck rule

The public observations above are time-stamped evidence, not permanent facts. Before publishing a new release, rerun the URL, count, language, redirect, and download checks and attach their receipt to the release manifest.
