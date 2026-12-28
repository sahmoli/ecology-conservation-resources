---
name: ecology-conservation-resources
description: Read-only domain skill for querying Juan Li's Ecology & Conservation Open Resources (66 grants, 70 core journals & rolling CFPs, 55 reporting standards, 28 conferences, 20 open seminar series, and the 185-sense EN-ZH bilingual ecology glossary). Strictly decoupled from AI4Science news and grant-writing automation.
---

# Ecology & Conservation Open Resources (Read-Only Domain Skill)

Use this skill when a user asks to find, filter, or check:
1. **Ecology & conservation research grants / fellowships** (66 programs: rolling deadlines, sponsor wording, eligibility, official URLs)
2. **Ecology & conservation core journals & rolling special-issue CFPs** (70 titles + rolling CFPs: OpenAlex CC0 2yr citedness, double-blind review, `$0` / OA routes, AI/data policy evidence)
3. **Reporting standards & repository routing** (55 ecology & conservation standards + 6 repository routing categories)
4. **Ecology & conservation conferences** (28 meetings: abstract windows, meeting dates, travel awards and participation support)
5. **Open ecology seminar series & upcoming talks** (20 recurring channels, Beijing Time habits, replay availability, `.ics` calendars)
6. **EN↔ZH ecology & conservation bilingual terminology** (185 canonical concept senses with `forbidden_zh` red-flag mistranslations, 1,129 FAO-AGROVOC reference rows, and CAT/manuscript term checking)

## Hard Scope & Curation Boundaries

- **Automated official-source extraction (not manually human-reviewed):** Entries are compiled via automated scripts and AI-assisted extraction from official funder/publisher pages and open scholarly registries (OpenAlex, DOAJ, FAO AGROVOC) without manual human review. Always report `last_verified` / `checked_at` dates alongside deadlines and remind users to confirm final details on `official_url`.
- **Read-only factual reference only.** Retain the cited scope for each claim. Separate standard-article fees, optional open access, page or colour charges, and AI image permission or disclosure. Use official dates for calendar entries.
- **Strict 2026 NSFC Research-Integrity Separation:** The grants index is strictly a factual lookup of public funding announcements. Never use this skill to ghostwrite grant proposals, fabricate research plans, or upload unpublished/confidential grant proposals or peer-review manuscripts to external endpoints.
- **Decoupled from AI4Science & Method Workflows:** This skill covers *only* the six Ecology & Conservation Open Resources modules. Do not mix AI4Science daily news feeds or `sahmoli/lj-skills` research-methodology workflows into responses unless the user explicitly asks for them.
- **No Proprietary Impact Metrics:** The public dataset intentionally excludes Clarivate JIF, JCR quartiles, Nature Index numbers, and CAS tiers. Always direct users to the row's official `homepage`, `guidelines_url`, `mjl_lookup_url`, or `scirev_url` for live third-party metrics.

---

## Authoritative Data Sources

### Local Repository Files (when installed from `sahmoli/ecology-conservation-resources`)
- `data/release.json` — counts, freshness date, allowlist policy, termbase commit
- `data/grants.json` / `data/grants.csv` — ecology & conservation grants (66)
- `data/journals-policy.json` / `data/journals-policy.csv` — dated policy and fee evidence; interpret inherited or blocked values with their statuses
- `data/journals.json` / `data/journals.csv` & `data/journal-cfps.csv` — 70 core journals & rolling open special issues
- `data/standards/standards.json` / `standards.csv` & `repositories.csv` — 55 reporting standards & 6 repository routing categories
- `data/conferences.json` / `data/conferences.csv` — 28 conferences with travel and participation support. Inspect the year, award round, status and source fields. An empty support field conveys no verified detail. Keep past awards separate from current offers.
- `data/seminars.json` — recurring seminar series (20) & upcoming talks
- `calendars/deadlines-all.ics`, `calendars/deadlines-grants.ics`, `calendars/seminars.ics`
- `data/glossary/core/ecology-glossary.yaml` (or `data/glossary/glossary.json` / `glossary.csv`) — Layer 1 canonical senses (185)
- `data/glossary/lexicon/reference-lexicon.jsonl` — Layer 2 FAO-AGROVOC CC BY 4.0 reference layer (1,129)
- `data/glossary/glossary-translate.tsv` — 3-col (`en | zh_pref | forbidden_zh`) translation glossary
- `data/glossary/scripts/lint_terms.py` — deterministic term lookup, prompt-pack generator, and linter

### Remote / Live Web Endpoints (when local files are absent)
- Live release manifest: `https://juanli.me/data/eco-resources-release.json`
- Agent discovery index: `https://juanli.me/llms.txt` and `https://juanli.me/.well-known/api-catalog`
- GitHub raw base: `https://raw.githubusercontent.com/sahmoli/ecology-conservation-resources/main/`
- Interactive web hub: `https://juanli.me/resources/` (ZH: `https://juanli.me/zh/resources/`)
  - Grants: `/resources/funding/` · Journals: `/resources/journals/` · Glossary: `/resources/glossary/`
  - Standards: `/resources/standards/` · Conferences: `/resources/conferences/` · Seminars: `/resources/seminars/`

---

## Module Workflows

### 1. Grants, Journals & CFPs, Standards, Conferences, Seminars
1. Check `data/release.json` first to inspect dataset freshness (`checked_date_bjt`).
2. Filter the target JSON/CSV (`grants.json`, `journals.json`, `journal-cfps.csv`, `standards/standards.json`, `conferences.json`, `seminars.json`) deterministically by keyword, deadline, region, review model, or zero-fee path.
3. Return concise structured rows always containing: official name, key factual status/window, `last_verified` date, and an official source URL. Use journal `guidelines_url` and policy field `verified_at` / `source_url`; use `fees_verified_at` / `fees_source` for fee claims. Where no check exists report the evidence as unverified.
4. When a user wants deadline reminders, recommend subscribing to `calendars/deadlines-all.ics`, `calendars/deadlines-grants.ics`, or `calendars/seminars.ics`. Use verified dates for reminders. Previous rounds and estimated dates for checking new notices appear on the web timeline.

### 2. Bilingual Glossary & Two-Step CAT Workflow
1. **Pre-Draft / Pre-Translation (Positive-Only Active Terminology Injection):**
   Extract only the canonical positive terms that actually appear in the source manuscript, outline, or abstract:
   ```bash
   python data/glossary/scripts/lint_terms.py --prompt-pack --source draft.md
   ```
   Inject the resulting compact positive-only list (`- zh_pref (en_us)`) into the translation or editing context.

2. **Post-Draft Deterministic Check (`--check`):**
   After writing or translating, scan the draft deterministically against `forbidden_zh` red flags:
   ```bash
   python data/glossary/scripts/lint_terms.py --check draft.md
   ```
   Fix every reported `error` / `warn` hit (e.g., `基石物种` → `关键种`, `生态利基` → `生态位`, `实现生态位` → `现实生态位`).

3. **Targeted Lookup (`--lookup`):**
   ```bash
   python data/glossary/scripts/lint_terms.py --lookup "realized niche"
   ```
   - Prioritize **Layer 1 (`ecology-glossary.yaml`)** as the replacement-safe canonical standard.
   - Treat **Layer 2 (`reference-lexicon.jsonl`)** strictly as a reference discovery layer and always preserve its FAO AGROVOC CC BY 4.0 attribution and `aims.fao.org` URI.
