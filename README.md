<p align="center">
  <img src="assets/hero-v7.svg" alt="Ecology & Conservation Open Resources — Primary-Source Open Data" width="100%">
</p>

<p align="center">
  <strong>English</strong> · <a href="README.zh-CN.md">简体中文</a>
  &nbsp;|&nbsp;
  <a href="https://juanli.me/resources/"><strong>Interactive Web Hub: juanli.me/resources</strong></a> · <a href="https://juanli.me/zh/resources/">中文在线总览</a>
  &nbsp;|&nbsp;
  <a href="LICENSE-DATA">Data: CC BY 4.0</a> · <a href="LICENSE-CODE">Code: MIT</a>
</p>

Primary-source, allowlist-filtered open datasets, live RFC 5545 deadline calendars, and a deterministic EN–ZH terminology standard for conservation biologists, field ecologists, students, and PIs. Every record links directly to its authoritative official source under a 90-day freshness policy—with zero proprietary metrics (no JIF/JCR/CAS/Nature Index), zero guessed exchange rates, and zero LLM-generated summaries.

---

## Directory & Direct Downloads

| Dataset | Scope & Provenance | Interactive Web View | Direct Data & Calendar Files |
| :--- | :--- | :--- | :--- |
| **Grants & Fellowships** | **60+** funding programs with rolling live calls & annual cycles; official-source links & 90-day TTL | [juanli.me/resources/funding/](https://juanli.me/resources/funding/) | [`grants.csv`](data/grants.csv) · [`grants.json`](data/grants.json) · [`deadlines-grants.ics`](calendars/deadlines-grants.ics) |
| **Core Journals & CFPs** | **70** core journals + rolling special-issue CFPs; `P→S→J` editorial policies, double-blind & `$0` routes | [juanli.me/resources/journals/](https://juanli.me/resources/journals/) | [`journals.csv`](data/journals.csv) · [`journal-cfps.csv`](data/journal-cfps.csv) · [`journals.json`](data/journals.json) |
| **Bilingual Glossary** | **185** core concept senses (`zh_pref` + `forbidden_zh` traps) + **1,129** FAO AGROVOC reference terms | [juanli.me/resources/glossary/](https://juanli.me/resources/glossary/) | [`glossary.csv`](data/glossary/glossary.csv) · [`glossary-translate.tsv`](data/glossary/glossary-translate.tsv) · [`babeldoc.csv`](data/glossary/ecology-core.babeldoc.csv) · [`reference-lexicon.csv`](data/glossary/reference-lexicon.csv) |
| **Reporting Standards** | **55** reporting standards & biodiversity schemas + **6** repository categories | [juanli.me/resources/standards/](https://juanli.me/resources/standards/) | [`standards.csv`](data/standards/standards.csv) · [`repositories.csv`](data/standards/repositories.csv) · [`standards.json`](data/standards/standards.json) |
| **Conferences** | **25+** international & Chinese ecology meetings; abstract cutoffs & student travel grants | [juanli.me/resources/conferences/](https://juanli.me/resources/conferences/) | [`conferences.csv`](data/conferences.csv) · [`conferences.json`](data/conferences.json) · [`deadlines-all.ics`](calendars/deadlines-all.ics) |
| **Seminar Series** | **20** recurring online/hybrid ecology seminar series + upcoming talk schedule | [juanli.me/resources/seminars/](https://juanli.me/resources/seminars/) | [`seminars.json`](data/seminars.json) · [`seminars.ics`](calendars/seminars.ics) |

> Spreadsheet CSVs use UTF-8 with BOM (`utf-8-sig`) for clean Chinese display in Excel/WPS; parser and CAT files (`.tsv`, `.json`, `.yaml`, `ecology-core.babeldoc.csv`) stay BOM-free UTF-8. Spot an updated cutoff or missing entry? Submit a 30-second [GitHub Issue](https://github.com/sahmoli/ecology-conservation-resources/issues/new/choose)—no Git or PR required.

---

## Architecture & Three Ways to Use

<p align="center">
  <img src="assets/architecture-v7.svg" alt="Automated Official-Source Extraction to Clean Open Formats to Three Ready-to-Use Surfaces" width="100%">
</p>

### 1. Calendar Subscriptions & Translation Glossaries (Zero Code)

- **Subscribe to live `.ics` deadline feeds** in Apple Calendar (*File → New Calendar Subscription*), Google Calendar (*Other calendars → + → From URL*), or Outlook (*Add calendar → Subscribe from web*):
  - **All rolling upcoming cutoffs** (grants, conference abstracts & open special issues):
    `https://raw.githubusercontent.com/sahmoli/ecology-conservation-resources/main/calendars/deadlines-all.ics`
  - **Grants & fellowships only**:
    `https://raw.githubusercontent.com/sahmoli/ecology-conservation-resources/main/calendars/deadlines-grants.ics`
- **Import the EN–ZH glossary into reading & translation tools:** Load [`data/glossary/glossary-translate.tsv`](data/glossary/glossary-translate.tsv) (3-column `en / zh_pref / forbidden_zh`) directly into **DeepL**, **Immersive Translate**, or **Zotero PDF Translate**, or load [`data/glossary/ecology-core.babeldoc.csv`](data/glossary/ecology-core.babeldoc.csv) into **BabelDOC** so canonical terms (`keystone species → 关键种`, `realized niche → 现实生态位`, `umbrella species → 伞护种`) stay consistent across literature reading and drafting.

### 2. R & Python (3 Lines)

```r
base <- "https://raw.githubusercontent.com/sahmoli/ecology-conservation-resources/main/data"
grants    <- read.csv(paste0(base, "/grants.csv"), encoding = "UTF-8")
journals  <- read.csv(paste0(base, "/journals.csv"), encoding = "UTF-8")
standards <- read.csv(paste0(base, "/standards/standards.csv"), encoding = "UTF-8")
glossary  <- read.csv(paste0(base, "/glossary/glossary.csv"), encoding = "UTF-8")
```

```python
import pandas as pd

BASE = "https://raw.githubusercontent.com/sahmoli/ecology-conservation-resources/main/data"
grants    = pd.read_csv(f"{BASE}/grants.csv")
journals  = pd.read_csv(f"{BASE}/journals.csv")
standards = pd.read_csv(f"{BASE}/standards/standards.csv")
glossary  = pd.read_csv(f"{BASE}/glossary/glossary.csv")
```

### 3. AI Research Agents & Deterministic Term Linting

Install the read-only open-data skill for Claude Code, Cursor, Codex, or Antigravity:

```bash
npx skills add sahmoli/ecology-conservation-resources
```

This repository distributes **factual open datasets only** (and every directory page on [`juanli.me/resources/`](https://juanli.me/resources/) also serves clean Markdown when requested with `Accept: text/markdown`); structured research methodology workflows live separately in [`sahmoli/lj-skills`](https://github.com/sahmoli/lj-skills).

<details>
<summary><strong>CAT, Ontology &amp; Automated Linter Exports (TBX, SKOS, SSSOM, Vale, textlint, CLI)</strong></summary>

- **CAT & Localization:** ISO 30042 TBX ([`data/glossary/dist/ecology-core.tbx`](data/glossary/dist/ecology-core.tbx)) for Trados, MemoQ, and OmegaT.
- **Linked Open Data:** W3C SKOS JSON-LD ([`ecology-core.skos.jsonld`](data/glossary/dist/ecology-core.skos.jsonld)) and SSSOM crosswalks ([`crosswalks.sssom.tsv`](data/glossary/mappings/crosswalks.sssom.tsv)) preserving FAO AGROVOC `aims.fao.org` concept URIs.
- **Prose Linters & CLI:** Ready-to-load rulesets for **Vale** ([`dist/vale/`](data/glossary/dist/vale/)) and **textlint / prh** ([`dist/textlint/prh.yml`](data/glossary/dist/textlint/prh.yml)), plus deterministic CLI checks (`python data/glossary/scripts/lint_terms.py --prompt-pack --source draft.md` and `--check draft.md`).
- **Validation Schemas:** Strict JSON Schemas under [`data/standards/standards.schema.json`](data/standards/standards.schema.json) and [`data/glossary/schemas/termbase.schema.json`](data/glossary/schemas/termbase.schema.json).

</details>

---

## Curation Note, Citation & License

> **Curation & Usage Note:** Entries are compiled and structured via automated scripts and AI-assisted extraction from official funder/publisher pages and open scholarly registries (OpenAlex, DOAJ, FAO AGROVOC), without manual human review. Because automated parsing may contain errors and official terms change without notice, always verify final details against the linked primary source before submitting or relying on an entry.

If these datasets, calendars, or terminology standards support your teaching, translation, or research, please cite via [`CITATION.cff`](CITATION.cff) or BibTeX:

```bibtex
@dataset{li2026ecology_open_resources,
  author       = {Li, Juan},
  title        = {Ecology \& Conservation Open Resources},
  year         = {2026},
  version      = {2027.1.0},
  publisher    = {GitHub},
  url          = {https://juanli.me/resources/},
  howpublished = {https://github.com/sahmoli/ecology-conservation-resources},
  note         = {ORCID: 0000-0003-1147-2188}
}
```

- **Dual License & Attribution:** Curated datasets and calendars (`data/`, `calendars/`) are licensed under **[CC BY 4.0](LICENSE-DATA)**; scripts, schemas, and agent skills are licensed under **[MIT](LICENSE-CODE)**. The 1,129-term external reference layer (`reference-lexicon.csv` / `.jsonl`) is adapted from **FAO AGROVOC** (CC BY 4.0, Simplified Chinese normalized, `aims.fao.org` URIs preserved; see [`NOTICE`](NOTICE)).
- **Maintainer:** Maintained by Prof. Juan Li's research group at Xi'an Jiaotong-Liverpool University · [juanli.me](https://juanli.me).
