# Decisions

## 2026-12-31 — Add a canonical schema before rewriting records

**Decision:** Introduce `data/resource.schema.json` and deterministic validators while leaving native module records unchanged.

**Reason:** The baseline contains useful, published data with heterogeneous wrappers. A schema-first gate gives the project a stable target and a rollback-safe migration path. Rewriting all records in one pass would make provenance and field-level review harder to verify.

## 2026-12-31 — Keep release identity in the manifest

**Decision:** Add `source_commit`, `release_id`, `canonical_schema_version`, `file_list`, `validation_summary`, `website_routes`, and `changelog` to `data/release.json` while retaining existing keys.

**Reason:** Current README and citation instructions already depend on a pinned commit and generation ID, but the manifest did not carry all of that identity. Additive fields preserve downstream compatibility.

## 2026-12-31 — Make the gate dependency-free

**Decision:** Implement checksum, parity, count, ICS, and schema-contract checks with the Python standard library.

**Reason:** The same gate must run in CI, in a downloaded ZIP, and on a user's machine without a package installation step.

## 2026-12-31 — Treat the public site as a derived surface

**Decision:** Record the observed root redirect and external parity as open evidence rather than changing production from this data repository.

**Reason:** The redirect is implemented in the site repository. This repository can publish the expected route and a gate, but it cannot safely alter the production site from a data release.
