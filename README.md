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

Open datasets, RFC 5545 deadline calendars, and an English–Chinese terminology standard for ecology and conservation. Entries identify official sources or open registries. Check each record for its evidence, scope, and date.

[Current snapshot and checksums](data/release.json) · [Historical v2027.1.0 release (55 journals)](https://github.com/sahmoli/ecology-conservation-resources/releases/tag/v2027.1.0)

---

## Directory & Direct Downloads

### Grants & Fellowships

**66** funding programs with rolling live calls & annual cycles; official-source links & dated records. The web timeline labels previous rounds and estimated dates for checking new notices. Calendar reminders require a verified deadline.

[Web directory](https://juanli.me/resources/funding/) · [`grants.csv`](data/grants.csv) · [`grants.json`](data/grants.json) · [`deadlines-grants.ics`](calendars/deadlines-grants.ics)

### Core Journals & CFPs

**70** core journals + listed special-issue CFPs; `P→S→J` editorial policies, double-blind & `$0` routes

[Web directory](https://juanli.me/resources/journals/) · [`journals.csv`](data/journals.csv) · [`journal-cfps.csv`](data/journal-cfps.csv) · [`journals.json`](data/journals.json) · [Policy CSV](data/journals-policy.csv) · [Policy JSON](data/journals-policy.json)

### Bilingual Glossary

**185** core concept senses (`zh_pref` + `forbidden_zh` traps) + **1,129** FAO AGROVOC reference terms

[Web directory](https://juanli.me/resources/glossary/) · [`glossary.csv`](data/glossary/glossary.csv) · [`glossary-translate.tsv`](data/glossary/glossary-translate.tsv) · [`babeldoc.csv`](data/glossary/ecology-core.babeldoc.csv) · [`reference-lexicon.csv`](data/glossary/reference-lexicon.csv)

### Reporting Standards

**55** reporting standards & biodiversity schemas + **6** repository categories

[Web directory](https://juanli.me/resources/standards/) · [`standards.csv`](data/standards/standards.csv) · [`repositories.csv`](data/standards/repositories.csv) · [`standards.json`](data/standards/standards.json)

### Conferences

**28** international & Chinese ecology meetings; abstract cutoffs, travel awards and participation support. Awards are labelled by year and application round. An empty field means that no usable official detail was verified.

[Web directory](https://juanli.me/resources/conferences/) · [`conferences.csv`](data/conferences.csv) · [`conferences.json`](data/conferences.json) · [`deadlines-all.ics`](calendars/deadlines-all.ics)

### Seminar Series

**20** recurring online/hybrid ecology seminar series + upcoming talk schedule

[Web directory](https://juanli.me/resources/seminars/) · [`seminars.json`](data/seminars.json) · [`seminars.ics`](calendars/seminars.ics)

> CSV files are UTF-8. Grants, journals, CFPs, conferences, glossary and reference-lexicon CSVs include a BOM. Import policy, standards, repository and BabelDOC CSVs as UTF-8. Report outdated information, errors, or missing entries via a [GitHub Issue](https://github.com/sahmoli/ecology-conservation-resources/issues/new/choose) (GitHub sign-in required).

---

## Architecture & Three Ways to Use

<p align="center">
  <img src="assets/architecture-v7.svg" alt="Automated Official-Source Extraction to Clean Open Formats to Three Ready-to-Use Surfaces" width="100%">
</p>

### 1. Calendar Subscriptions & Translation Glossaries (Zero Code)

- **Subscribe to the latest published `.ics` deadline feeds** in Apple Calendar (*File → New Calendar Subscription*), Google Calendar (*Other calendars → + → From URL*), or Outlook (*Add calendar → Subscribe from web*):
  - **All rolling upcoming cutoffs** (grants, conference abstracts & open special issues):
    `https://raw.githubusercontent.com/sahmoli/ecology-conservation-resources/main/calendars/deadlines-all.ics`
  - **Grants & fellowships only**:
    `https://raw.githubusercontent.com/sahmoli/ecology-conservation-resources/main/calendars/deadlines-grants.ics`
- **Download the English–Chinese glossary.** The [three-column TSV](data/glossary/glossary-translate.tsv) contains `en / zh_pref / forbidden_zh`. Map columns or convert the file as required by your tool. The [BabelDOC CSV](data/glossary/ecology-core.babeldoc.csv) is provided separately.

### 2. R and Python

Download or clone the data, then run the examples from the repository root.

```sh
Rscript examples/quickstart.R
python examples/quickstart.py
```

[R example](examples/quickstart.R) · [Python example](examples/quickstart.py)

### 3. AI Research Agents & Deterministic Term Linting

Install the read-only data skill if your client supports the Skills CLI:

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

> Automated processes collect and validate data. Targeted journal-policy checks compare primary sources field by field. Ordinary research costs, optional open access and page or colour charges are recorded separately where supported. Image rules carry the applicable source and scope. The policy tables record verification status and release acceptance is a separate step. Review the linked source before relying on a record.

Citation metadata is in [`CITATION.cff`](CITATION.cff). For the working data, cite a pinned Git commit and the manifest’s `source_generation_id`. For a historical release, cite its tag and asset.

- **Dual License & Attribution:** Curated datasets and calendars (`data/`, `calendars/`) are licensed under **[CC BY 4.0](LICENSE-DATA)**; scripts, schemas, and agent skills are licensed under **[MIT](LICENSE-CODE)**. The 1,129-term external reference layer (`reference-lexicon.csv` / `.jsonl`) is adapted from **FAO AGROVOC** (CC BY 4.0, Simplified Chinese normalized, `aims.fao.org` URIs preserved; see [`NOTICE`](NOTICE)).
- **Maintainer:** Maintained by Prof. Juan Li's research group at Xi'an Jiaotong-Liverpool University · [juanli.me](https://juanli.me).

The [`submission_decision` field](data/journals-policy.json) lists supported costs and image rules for a standard research article. For PNAS, delayed access and immediate OA totals are shown separately by publication volume.

Zoological Research uses the fee schedule for submissions from 1 June 2022. The decision records the research-article page tiers and colour surcharge. An empty CSV value or JSON `null` in `zero_fee_path` leaves the ordinary route unconfirmed.

Run `python scripts/verify_release.py .` at the repository root, or use the same script on a local ZIP with a manifest. SHA-256 covers raw bytes, with LF for data text and CRLF for calendars. The Avian Research record links to the official pages for checking the applicable fee.
