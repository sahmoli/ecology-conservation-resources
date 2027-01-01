# Bilingual Ecology & Conservation Glossary (`ecoterm v1.0`)

Single-source release derived from `ecoterm v1.0` (build commit `3bc1c958e83ea590c69b7b9e6642ccc75c3fddb0`, `2026-12-30`), published in [`sahmoli/ecology-conservation-resources`](https://github.com/sahmoli/ecology-conservation-resources/tree/main/data/glossary).

## Shipped Files

| File | Scope | Format |
| --- | --- | --- |
| `glossary.json` | 142 curated core ecological concept senses | UTF-8 JSON (`ecoterm/glossary/v1`) |
| `termbase.json` | Public-sanitized full concept dataset: 142 core senses (62 with red-flag warnings, 37 contrastive cards), 533 Darwin Core, 1,607 IPBES, 15 KMGBF, 61 Wikidata Q-IDs, 125 FAO AGROVOC reference labels (1 Tier 2A / 124 Tier 2B), 52 Crossref-verified DOIs, 874 *Biodiversity Science* aggregate telemetry | UTF-8 JSON (`ecoterm/v1`) |
| `pdf2zh-core.csv` | 134 polysemy-filtered `source,target,tgt_lng` pairs (8 bare polysemous English headwords excluded) | UTF-8 CSV (LF) |
| `glossary.csv` | 142 core senses only (no reference rows, no species checklists) | UTF-8-SIG CSV (Excel / R) |
| `glossary-translate.tsv` | 142 core senses only (`en`, `zh_pref`, `forbidden_zh`) | UTF-8 TSV |

## Scope & Attribution

- Software/code: `MIT`; curated terminology records & contrastive cards: `CC-BY-4.0`. Upstream layers keep their respective licenses (`../../NOTICE`). No endorsement by any upstream organization is implied.
- `functional diversity` (功能多样性) and `invasive alien species` (外来入侵物种 vs. AGROVOC 外来入侵种) in `pdf2zh-core.csv` are independently curated in `ecology-core` and share English labels with FAO AGROVOC reference entries.
- For species binomials, consult Catalogue of Life China or the GBIF Backbone Taxonomy.
- Legacy exports (`reference-lexicon.csv`, `ecology-core.tbx`, `ecology-core.skos.jsonld`, `crosswalks.sssom.tsv`, and species checklist caches) were removed on 2026-12-30.
