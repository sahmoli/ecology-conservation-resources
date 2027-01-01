---
name: ecology-term-guard
description: Use ecoterm to translate ecology manuscripts between English and Chinese, resolve ambiguous terminology, lint drafts and guard Chinese edits against changes in scientific meaning.
---

Run the installed `ecoterm` CLI on UTF-8 files against the 152-term G2 bilingual glossary (`data/glossary/`: 142 curated ecology senses + 10 merged UN CBD-KMGBF official terms, 37 literature-backed contrastive pairs). Keep drafts local.

1. Scan with `ecoterm scan paper.md --out paper.terms.json`. Run `ecoterm pack paper.terms.json`. Use only this selection. Respect per-span decisions. Resolve suggestions from context and leave abstentions alone.
2. Write `draft.md`. Run `ecoterm check draft.md`, fix errors and inspect warnings. Preserve the reviewed draft.
3. Optional blind review sees only the draft and contract. Request JSON sentence replacements ordered by zero-based Unicode offsets, end exclusive, with `start`, `end`, `before` and `after`. Apply them to a separate `edited.md`.
4. Run `ecoterm verify draft.md edited.md --terms paper.terms.json --patches patches.json`. Omit `--patches` for direct edits. Reject flagged changes, recheck the result and send unresolved decisions to the author.

**Epistemic Invariance Contract** Preserve paragraph boundaries, term anchors, quantities, uncertainty, citations, direction, negation, association versus causation, notation and links. Improve expression only. Retain a preferred term once per paragraph before using a clear pronoun. Never silently weaken or strengthen a claim.
