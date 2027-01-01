# Bilingual Ecology & Conservation Glossary (`ecoterm v1.0`, G2 Scholarly Rigor Edition)

Single-source release derived from `ecoterm v1.0` (build commit `3bc1c958e83ea590c69b7b9e6642ccc75c3fddb0`, G2 convergence `2027-01-01`), published in [`sahmoli/ecology-conservation-resources`](https://github.com/sahmoli/ecology-conservation-resources/tree/main/data/glossary) with exact parity to `juanli.me/resources/glossary/`. Compiled via AI-assisted curation from official sources and scholarly conventions; always verify final usage against primary literature and official treaty texts.

## Shipped Files

| File | Scope | Format |
| --- | --- | --- |
| `glossary.json` | 152 bilingual glossary terms (142 curated ecology senses + 10 merged official UN CBD-KMGBF terms; 37 literature-backed contrastive pairs, 61 translation-pitfall notes) | UTF-8 JSON (`ecoterm/v1-g2`) |
| `termbase.json` | Public-sanitized full concept dataset: 152 bilingual entries (61 with translation-pitfall notes, 37 literature-backed contrastive pairs, 0 Wikidata clutter), 533 Darwin Core, 1,607 IPBES, 15 UN CBD-KMGBF bilingual pairs, 125 FAO AGROVOC reference labels (1 Tier 2A / 124 Tier 2B), 52 Crossref-verified DOIs, 874 *Biodiversity Science* aggregate telemetry | UTF-8 JSON (`ecoterm/v1`) |
| `glossary.csv` | 152 bilingual terms (`sense_id`, `domain`, `en_us`, `en_uk`, `zh_pref`, `zh_alt`, `pitfall_zh`, `context`, `source_id`) | UTF-8-SIG CSV (Excel / R) |
| `glossary-translate.tsv` | 152 bilingual terms (`en`, `zh_pref`, `forbidden_zh`; empty cell when no pitfalls) | UTF-8 TSV |
| `pdf2zh-core.csv` | 134 polysemy-filtered `source,target,tgt_lng` pairs (8 bare polysemous English headwords excluded) | UTF-8 CSV (LF) |
| `ecology-core.tbx` | 152 concepts in ISO 30042 TBX-Basic (`dca`) format for CAT tools | UTF-8 XML (`application/xml`) |
| `ecology-core.skos.jsonld` | 152 `skos:Concept` records in SKOS JSON-LD format | UTF-8 JSON-LD (`application/ld+json`) |

## Scope & Attribution

- Software/code: `MIT`; curated terminology records & contrastive pairs: `CC-BY-4.0`. The 10 merged UN CBD-KMGBF policy terms (and 5 attached official treaty links) carry `LicenseRef-UN-Public-Domain-Official-Decision` (`CBD/COP/DEC/15/4`). Upstream layers keep their respective licenses (`../../NOTICE`). No endorsement by any upstream organization is implied.
- Legitimate disciplinary and CNTERM Chinese variants (14 senses, e.g., `阿利效应`, `生态龛`, `实现生态位`, `旗舰物种`, `探测概率/探测率`, `生境碎片化`, `功能特征`, `适应度差异`, `群落组装`, `复野`, `等级贝叶斯模型`) are recorded in `zh_alt` rather than `pitfall_zh`.
- `functional diversity` (功能多样性) and `invasive alien species` (外来入侵物种 vs. AGROVOC 外来入侵种) in `pdf2zh-core.csv` are independently curated in `ecology-core` and share English labels with FAO AGROVOC reference entries.
- For species binomials, consult Catalogue of Life China or the GBIF Backbone Taxonomy.
