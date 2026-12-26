---
name: ecology-conservation-resources
description: Read-only domain skill for querying Juan Li's verified Ecology & Conservation Open Resources (grants, journals & open CFPs, conferences, open seminars, and the EN-ZH bilingual ecology glossary with pink-elephant-free CAT terminology workflows). Strictly decoupled from AI4Science news and grant-writing automation.
---

# Ecology & Conservation Open Resources (Read-Only Domain Skill)

Use this skill when a user asks to find, filter, verify, or check:
1. **Ecology & conservation research grants / fellowships** (66 programs: deadlines, sponsor wording, eligibility, official URLs)
2. **Ecology & conservation journals & open special-issue CFPs** (70 titles + 15 open CFPs: OpenAlex CC0 2yr citedness, double-blind review, `$0` / OA routes, AI/data policy evidence)
3. **Reporting standards & repository routing** (55 ecology & conservation standards + 6 repository routing categories)
4. **Ecology & conservation conferences** (28 meetings: abstract windows, meeting dates, student travel grants)
5. **Open ecology seminar series & upcoming talks** (20 recurring channels, Beijing Time habits, replay availability, `.ics` calendars)
6. **EN↔ZH ecology & conservation bilingual terminology** (185 canonical concept senses, `forbidden_zh` red-flag mistranslations, 21 error-prone teaching/Tibetan Plateau species, 1,129 FAO-AGROVOC reference rows, and CAT/manuscript term checking)

## Hard Scope & Research-Integrity Boundaries

- **Read-only factual reference only.** Never fabricate deadlines, award amounts, impact factors, or eligibility clauses not present in the source data or linked official pages.
- **Strict 2026 NSFC Research-Integrity Separation:** The grants index is strictly a factual lookup of public funding announcements. Never use this skill to ghostwrite grant proposals, fabricate research plans, or upload unpublished/confidential grant proposals or peer-review manuscripts to external endpoints.
- **Decoupled from AI4Science & Method Workflows:** This skill covers *only* the five Ecology & Conservation Open Resources modules. Do not mix AI4Science daily news feeds or `sahmoli/lj-skills` research-methodology workflows into responses unless the user explicitly asks for them.
- **No Proprietary Impact Metrics:** The public dataset intentionally excludes Clarivate JIF, JCR quartiles, Nature Index numbers, and CAS tiers. Always direct users to the row's official `homepage`, `guidelines_url`, `mjl_lookup_url`, or `scirev_url` for live third-party metrics.
- **Freshness & Verification TTL:** Always report `last_verified` / `checked_at` dates alongside deadlines and remind users to verify final cutoffs on `official_url`.

---

## Authoritative Data Sources

### Local Repository Files (when installed from `sahmoli/ecology-conservation-resources`)
- `data/release.json` — counts, freshness date, allowlist policy, termbase commit
- `data/grants.json` / `data/grants.csv` — ecology & conservation grants
- `data/journals.json` / `data/journals.csv` & `data/journal-cfps.csv` — 70 journals & 15 open special issues
- `data/standards/standards.json` / `standards.csv` & `repositories.csv` — 55 reporting standards & 6 repository routing categories
- `data/conferences.json` / `data/conferences.csv` — conferences & travel grants
- `data/seminars.json` — recurring seminar series & upcoming verified talks
- `calendars/deadlines-all.ics`, `calendars/deadlines-grants.ics`, `calendars/seminars.ics`
- `data/glossary/core/ecology-glossary.yaml` (or `data/glossary/glossary.json` / `glossary.csv`) — Layer 1 canonical senses (185)
- `data/glossary/core/taxa-cache.yaml` — Layer 2A teaching & plateau error-prone species cache (21)
- `data/glossary/lexicon/reference-lexicon.jsonl` — Layer 2B FAO-AGROVOC CC BY 4.0 reference layer (1,129)
- `data/glossary/glossary-translate.tsv` — 3-col (`en | zh_pref | forbidden_zh`) translation glossary
- `data/glossary/scripts/lint_terms.py` — deterministic term lookup, prompt-pack generator, and linter

### Remote / Live Web Endpoints (when local files are absent)
- Live release manifest: `https://juanli.me/data/eco-resources-release.json`
- Agent discovery index: `https://juanli.me/llms.txt` and `https://juanli.me/.well-known/api-catalog`
- GitHub raw base: `https://raw.githubusercontent.com/sahmoli/ecology-conservation-resources/main/`
- Interactive web directories:
  - Grants: `https://juanli.me/resources/funding/` (ZH: `/zh/resources/funding/`)
  - Journals & CFPs: `https://juanli.me/resources/journals/` (ZH: `/zh/resources/journals/`)
  - Standards & Archiving: `https://juanli.me/resources/standards/` (ZH: `/zh/resources/standards/`)
  - Conferences: `https://juanli.me/resources/conferences/` (ZH: `/zh/resources/conferences/`)
  - Glossary: `https://juanli.me/resources/glossary/` (ZH: `/zh/resources/glossary/`)
  - Seminars: `https://juanli.me/resources/seminars/` (ZH: `/zh/resources/seminars/`)

---

## Module Workflows

### 1. Grants, Journals & CFPs, Conferences, Seminars
1. Check `data/release.json` first to verify dataset freshness (`checked_date_bjt`).
2. Filter the target JSON/CSV (`grants.json`, `journals.json`, `journal-cfps.csv`, `conferences.json`, `seminars.json`) deterministically by keyword, deadline, region, review model, or zero-fee path.
3. Return concise structured rows always containing: official name, key factual status/window, `last_verified` date, and direct `official_url`.
4. When a user wants deadline reminders, recommend subscribing to `calendars/deadlines-all.ics`, `calendars/deadlines-grants.ics`, or `calendars/seminars.ics`.

### 2. Bilingual Glossary & Pink-Elephant-Free CAT Workflow
Never stuff a long list of negative *"Do NOT write X"* bans into an LLM prompt before translation or drafting — doing so primes the forbidden mistranslation ("pink elephant effect"). Always follow this deterministic two-step CAT workflow:

1. **Pre-Draft / Pre-Translation (Positive-Only Active Terminology Recognition):**
   Extract only the canonical positive terms that actually appear in the source manuscript, outline, or abstract:
   ```bash
   python data/glossary/scripts/lint_terms.py --prompt-pack --source draft.md
   ```
   Inject the resulting compact positive-only list (`- zh_pref (en_us)`) into the translation or editing context.

2. **Post-Draft Deterministic Verification (`--check`):**
   After writing or translating, scan the draft deterministically against `forbidden_zh` red flags and snake_case code leaks:
   ```bash
   python data/glossary/scripts/lint_terms.py --check draft.md
   ```
   Fix every reported `error` / `warn` hit (e.g., `基石物种` → `关键种`, `生态利基` → `生态位`, `实现生态位` → `现实生态位`, `蓝羊` → `岩羊`, `紫色海星` → `赭色海星`, `青藏鼠兔` → `高原鼠兔`).

3. **Targeted Lookup (`--lookup`):**
   ```bash
   python data/glossary/scripts/lint_terms.py --lookup "realized niche"
   ```
   - Prioritize **Layer 1 (`ecology-glossary.yaml`)** as the replacement-safe canonical standard.
   - Check **Layer 2A (`taxa-cache.yaml`)** for error-prone teaching & Tibetan Plateau species; for comprehensive species taxonomy outside those 21 taxa, direct users to Catalogue of Life China (`sp2000.org.cn`), GBIF, or the IOC World Bird List.
   - Treat **Layer 2B (`reference-lexicon.jsonl`)** strictly as a reference discovery layer and always preserve its FAO AGROVOC CC BY 4.0 attribution and `aims.fao.org` URI.
