# Changelog

All notable changes to `ecology-conservation-resources` will be documented in this file.

## [2027.1.0-preview] - 2026-12-25

### Added
- **Allowlist-filtered public datasets (`data/`):**
  - `grants.csv` / `grants.json`: factual primary-source funding index (zero FX guessing, zero proprietary/LLM summary fields).
  - `journals.csv` / `journals.json` & `journal-cfps.csv`: 55 core ecology & conservation journals and open special-issue CFPs with official lookup URLs (proprietary JIF / Nature Index / CAS values strictly excluded).
  - `conferences.csv` / `conferences.json`: 28 Chinese and international ecology & conservation conferences with travel grant metadata and abstract windows.
  - `seminars.json`: 20 recurring seminar series and verified upcoming talks.
  - `release.json`: deterministic machine-readable release manifest with counts, allowlist policy, and termbase source commit (`0e352e1`).
- **RFC 5545 deadline calendars (`calendars/`):** `deadlines-all.ics`, `deadlines-grants.ics`, and `seminars.ics`.
- **Bilingual Ecology & Conservation Termbase (`data/glossary/`):**
  - 185 curated canonical concept senses (`core/ecology-glossary.yaml`), 21 teaching & Tibetan Plateau error-prone species (`core/taxa-cache.yaml`), and 1,129 FAO AGROVOC CC BY 4.0 reference entries (`lexicon/reference-lexicon.jsonl`).
  - Exports: `glossary.csv`, `glossary.json`, 3-column `glossary-translate.tsv`, `ecology-core.babeldoc.csv`, ISO 30042 TBX, W3C SKOS JSON-LD, Vale, textlint, SSSOM crosswalks, JSON Schema, and `scripts/lint_terms.py` (with positive-only `--prompt-pack --source` and post-draft `--check`).
- **Read-only AI Agent Skill (`skills/ecology-conservation-resources/SKILL.md`):** Unified read-only domain skill covering all 5 ecology resource modules plus the two-step CAT terminology workflow.
- **Community ergonomics:** GitHub YAML Issue Templates (`01-suggest-entry.yml`, `02-propose-glossary-term.yml`, `03-report-stale-info.yml`), `CITATION.cff`, dual licensing (`LICENSE-DATA` CC BY 4.0 + `LICENSE-CODE` MIT), `NOTICE`, and runnable `examples/quickstart.R` / `examples/quickstart.py`.
