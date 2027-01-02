<p align="center">
  <img src="assets/hero-v7.svg" alt="Ecology & Conservation Open Resources â€” Primary-Source Open Data" width="100%">
</p>

<p align="center">
  <strong>English</strong> Â· <a href="README.zh-CN.md">ç®€ä½“ä¸­æ–‡</a>
  &nbsp;|&nbsp;
  <a href="https://juanli.me/resources/"><strong>Interactive Web Hub: juanli.me/resources</strong></a> Â· <a href="https://juanli.me/zh/resources/">ä¸­æ–‡åœ¨çº¿æ€»è§ˆ</a>
  &nbsp;|&nbsp;
  <a href="LICENSE-DATA">Data: CC BY 4.0</a> Â· <a href="LICENSE-CODE">Code: MIT</a>
</p>

Open datasets, RFC 5545 deadline calendars, and an Englishâ€“Chinese terminology standard for ecology and conservation. Entries identify official sources or open registries. Check each record for its evidence, scope, and date.

[Current snapshot and checksums](data/release.json) Â· [Historical v2027.1.0 release (55 journals)](https://github.com/sahmoli/ecology-conservation-resources/releases/tag/v2027.1.0)

---

## Directory & Direct Downloads

### Grants & Fellowships

**66** funding programs with rolling live calls & annual cycles; official-source links & dated records. The web timeline labels previous rounds and estimated dates for checking new notices. Calendar reminders require a verified deadline.

[Web directory](https://juanli.me/resources/funding/) Â· [`grants.csv`](data/grants.csv) Â· [`grants.json`](data/grants.json) Â· [`deadlines-grants.ics`](calendars/deadlines-grants.ics)

### Core Journals & CFPs

**70** core journals + listed special-issue CFPs; `Pâ†’Sâ†’J` editorial policies, double-blind & `$0` routes

[Web directory](https://juanli.me/resources/journals/) Â· [`journals.csv`](data/journals.csv) Â· [`journal-cfps.csv`](data/journal-cfps.csv) Â· [`journals.json`](data/journals.json) Â· [Policy CSV](data/journals-policy.csv) Â· [Policy JSON](data/journals-policy.json)

### Bilingual Glossary

**152** bilingual glossary terms (**142** curated ecology senses + **10** merged official UN CBD-KMGBF terms; **37** literature-backed contrastive pairs, **61** translation-pitfall notes) Â· **134** polysemy-filtered `pdf2zh` CSV pairs Â· **125** FAO AGROVOC reference labels Â· TBX & SKOS JSON-LD exports (`ecoterm v1.0`, G2)

[Web directory](https://juanli.me/resources/glossary/) Â· [`pdf2zh-core.csv`](data/glossary/pdf2zh-core.csv) Â· [`glossary.json`](data/glossary/glossary.json) Â· [`termbase.json`](data/glossary/termbase.json) Â· [`glossary.csv`](data/glossary/glossary.csv) Â· [`glossary-translate.tsv`](data/glossary/glossary-translate.tsv) Â· [`ecology-core.tbx`](data/glossary/ecology-core.tbx) Â· [`ecology-core.skos.jsonld`](data/glossary/ecology-core.skos.jsonld)

### Reporting Standards

**55** reporting standards & biodiversity schemas + **6** repository categories

[Web directory](https://juanli.me/resources/standards/) Â· [`standards.csv`](data/standards/standards.csv) Â· [`repositories.csv`](data/standards/repositories.csv) Â· [`standards.json`](data/standards/standards.json)

### Conferences

**33** academic international & Chinese ecology meetings; abstract cutoffs, travel awards and participation support. Awards are labelled by year and application round. An empty field means that no usable official detail was verified.

[Web directory](https://juanli.me/resources/conferences/) Â· [`conferences.csv`](data/conferences.csv) Â· [`conferences.json`](data/conferences.json) Â· [`deadlines-all.ics`](calendars/deadlines-all.ics)

### Seminar Series

**20** recurring online/hybrid ecology seminar series + upcoming talk schedule

[Web directory](https://juanli.me/resources/seminars/) Â· [`seminars.json`](data/seminars.json) Â· [`seminars.ics`](calendars/seminars.ics)

> CSV files are UTF-8. Grants, journals, CFPs, conferences and `glossary.csv` include a BOM. Import policy, standards, repository and `pdf2zh-core.csv` as UTF-8. Report outdated information, errors, or missing entries via a [GitHub Issue](https://github.com/sahmoli/ecology-conservation-resources/issues/new/choose) (GitHub sign-in required).

---

## Architecture & Three Ways to Use

<p align="center">
  <img src="assets/architecture-v7.svg" alt="Automated Official-Source Extraction to Clean Open Formats to Three Ready-to-Use Surfaces" width="100%">
</p>

### 1. Calendar Subscriptions & Translation Glossaries (Zero Code)

- **Subscribe to the latest published `.ics` deadline feeds** in Apple Calendar (*File â†’ New Calendar Subscription*), Google Calendar (*Other calendars â†’ + â†’ From URL*), or Outlook (*Add calendar â†’ Subscribe from web*):
  - **All rolling upcoming cutoffs** (grants, conference abstracts & open special issues):
    `https://raw.githubusercontent.com/sahmoli/ecology-conservation-resources/main/calendars/deadlines-all.ics`
  - **Grants & fellowships only**:
    `https://raw.githubusercontent.com/sahmoli/ecology-conservation-resources/main/calendars/deadlines-grants.ics`
- **Download the Englishâ€“Chinese glossary.** The polysemy-filtered [`pdf2zh-core.csv`](data/glossary/pdf2zh-core.csv) provides 134 `source,target,tgt_lng` pairs (omitting 8 bare polysemous English headwords; review replacements in context). The 152-term [`glossary-translate.tsv`](data/glossary/glossary-translate.tsv) (`en / zh_pref / forbidden_zh`), [`glossary.csv`](data/glossary/glossary.csv), [`ecology-core.tbx`](data/glossary/ecology-core.tbx), and [`ecology-core.skos.jsonld`](data/glossary/ecology-core.skos.jsonld) provide the full G2 bilingual set (142 curated ecology senses + 10 merged UN CBD-KMGBF official terms).

### 2. R and Python

Download or clone the data, then run the examples from the repository root.

```sh
Rscript examples/quickstart.R
python examples/quickstart.py
```

[R example](examples/quickstart.R) Â· [Python example](examples/quickstart.py)

### 3. AI Research Agents & Deterministic Term Linting

Install the read-only data skill if your client supports the Skills CLI:

```bash
npx skills add sahmoli/ecology-conservation-resources
```

This repository distributes **factual open datasets only** (and every directory page on [`juanli.me/resources/`](https://juanli.me/resources/) also serves clean Markdown when requested with `Accept: text/markdown`); structured research methodology workflows live separately in [`sahmoli/lj-skills`](https://github.com/sahmoli/lj-skills).

<details>
<summary><strong>Bilingual Termbase (`ecoterm v1.0`): Browseable Layers, Direct Links &amp; CLI Skill</strong></summary>

- **Browseable vs. direct core links:** [`data/glossary/termbase.json`](data/glossary/termbase.json) includes 152 bilingual glossary terms (142 curated ecology senses + 10 merged official UN CBD-KMGBF terms; 37 literature-backed contrastive pairs, 61 translation-pitfall notes, 0 Wikidata clutter), 533 Darwin Core term-version records, 1,607 IPBES preferred English labels, 15 bilingual KMGBF pairs, and 125 AGROVOC reference labels, plus 105 literature links across 70 senses from 52 Crossref-verified DOIs.
- **Journal usage:** Aggregate counts and DOI pointers from 874 bilingual *Biodiversity Science* articles (displayed on senses meeting `matched_papers >= 3` and `preferred_papers >= 2`).
- **Automated verification & CLI:** For context-sensitive `scan`, `pack`, `check`, and `verify`, use [`skills/ecology-term-guard/SKILL.md`](skills/ecology-term-guard/SKILL.md) with [`data/glossary/`](https://github.com/sahmoli/ecology-conservation-resources/tree/main/data/glossary) (`ecoterm v1.0`) (passes 40/40 frozen engineering cases; semantic equivalence requires independent scientific review).
- **Validation Schema:** [`data/standards/standards.schema.json`](data/standards/standards.schema.json) validates reporting standards.

</details>

---

## Curation Note, Citation & License

> Compiled via AI-assisted curation and automated extraction from official sources; entries have not been exhaustively human-audited line by line. Targeted journal-policy checks compare official pages field by field. Ordinary research costs, optional open access and page or colour charges are recorded separately where supported. Image rules carry the applicable source and scope. The policy tables record verification status and release acceptance is a separate step. Always verify final details against the linked official URL before relying on a record.

Citation metadata is in [`CITATION.cff`](CITATION.cff). For the working data, cite a pinned Git commit and the manifestâ€™s `source_generation_id`. For a historical release, cite its tag and asset.

- **Dual License & Attribution:** Curated datasets and calendars (`data/`, `calendars/`) are licensed under **[CC BY 4.0](LICENSE-DATA)**; scripts, schemas, and agent skills are licensed under **[MIT](LICENSE-CODE)**. The terminology release (`ecoterm v1.0`, G2) incorporates 7 attributed upstream sources under their respective licenses (`CC-BY-4.0`, `CC0-1.0`, and `LicenseRef-UN-Public-Domain-Official-Decision`); no upstream endorsement is implied (see [`NOTICE`](NOTICE)).
- **Maintainer:** Maintained by Prof. Juan Li's research group at Xi'an Jiaotong-Liverpool University Â· [juanli.me](https://juanli.me).

The [`submission_decision` field](data/journals-policy.json) lists supported costs and image rules for a standard research article. For PNAS, delayed access and immediate OA totals are shown separately by publication volume.

Zoological Research uses the fee schedule for submissions from 1 June 2022. The decision records the research-article page tiers and colour surcharge. An empty CSV value or JSON `null` in `zero_fee_path` leaves the ordinary route unconfirmed.

Run `python scripts/verify_release.py .` at the repository root, or use the same script on a local ZIP with a manifest. SHA-256 covers raw bytes, with LF for data text and CRLF for calendars. The Avian Research record links to the official pages for checking the applicable fee.

## Release governance

The canonical record target is [`data/resource.schema.json`](data/resource.schema.json). The source-of-truth, baseline evidence, release checklist, and decision log are [`SOURCE_OF_TRUTH.md`](SOURCE_OF_TRUTH.md), [`AUDIT.md`](AUDIT.md), [`RELEASE_CHECKLIST.md`](RELEASE_CHECKLIST.md), [`DECISIONS.md`](DECISIONS.md), and [`REJECTED.md`](REJECTED.md). Run `python scripts/verify_release.py . --json` and `python scripts/validate_resources.py . --json` before citing a release.

