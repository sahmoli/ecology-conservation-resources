# Resource Schema

`data/resource.schema.json` is the target canonical contract for every public resource record. It is deliberately additive so native module files can migrate without losing information.

## Required identity and evidence

- `id` is stable within the resource type. A repeated program or journal is represented by a relation or call record, not by a duplicate canonical ID.
- `resource_type` distinguishes grants, journals, CFPs, glossary senses, standards, conferences, seminars, skills, repositories, and other records.
- `title_en` and optional `title_zh` provide language-aware labels.
- `official_url`, `source_url`, and `source_type` separate the resource's destination from the evidence used to describe it.
- `verified_at`, `accessed_at`, `release_id`, and `content_hash` bind the record to a dated release.
- `rights` has an explicit status of `known`, `unknown`, `restricted`, or `unavailable`. An empty rights field is not treated as permission.
- `provenance.source` uses the controlled values `source`, `meeting`, `ai-draft`, or `juan-confirmed`.
- `review_state` distinguishes `unreviewed`, `automated_checked`, `human_reviewed`, `approved`, `deprecated`, and `blocked`.

## Date semantics

`date_published`, `date_updated`, `verified_at`, and `accessed_at` are ISO date or date-time strings. `deadline` may be a date, `null`, or an object that records `kind` (`official`, `estimated`, `rolling`, `closed`, or `unknown`) and an optional value. A recurring or estimated date must never be presented as an official deadline.

## Extensions and compatibility

`extensions` and additional properties preserve module-specific fields during migration. A migration must add a lossless mapping table, retain the original native file, and record a field-level diff in the release changelog. The schema itself does not claim that legacy files already satisfy the canonical contract.
