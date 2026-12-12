# Data model: Template redesign

**Feature**: `009-template-redesign` | **Plan**: [plan.md](plan.md)

Adds optional fields to `exports/data.json` (the contract in `specs/001-idea-to-prd/contracts/exports.md` is updated in stage 4, its shape in stage 2) and two build-time files. No field is removed or renamed; a workspace written before this feature renders unchanged (SC-004).

## `exports/data.json` additions (decision D8)

| Field | Type | Written by | When written | Shown |
| --- | --- | --- | --- | --- |
| `board.slides[].section` | string, ≤ 24 characters | model | the slide opens a part of the story the deck names | label above the title |
| `board.slides[].composition` | one of `hero-side`, `hero-full`, `split-50`, `top-kpi-strip`, `bento`, `focus-banner`, `annotated`, `title-rail`, `statement` | code from the framework map when left out; model only to override for a reason it records | always after the pack command | body layout |
| `board.closing` | `{decision: string, export_version: string, actions: [{what, owner, when}]}` | model | the record holds the board's decision and its actions (`continue` after a board decision) | closing page; absent → no closing page (D1) |
| `numbers[].name` | string, ≤ 40 characters | model | the figure has a plain name in the interview | tech tables, in place of the bare code |
| `numbers[].publication` | string | model | the source is a named publication or report | footer groups sources by publication |
| `numbers[].locator` | string | model | a page, table or section inside that publication | after the publication in the footer |

Validation: an unknown `composition` falls back to the default layout and the package check reports it; `board.closing.actions` may be empty only when the board-outcome for `board.closing.export_version` records `actions: none` with that `decision`; `locator` without `publication` is reported.

## Part guide (`src/templates/exports/parts/<id>/guide.md`)

One per block part. Sections, in order: Shape (fields, types, required), Variants, Use when, Fallback, Example (one object). It is the single source for that block's data shape; `exports.md` and `export-guidelines.md` point to it.

## Framework map (`src/templates/exports/parts/framework-map.json`)

```json
{"fishbone": {"block": "cause/fishbone", "composition": "hero-full", "slides": [2], "tech": "business-context"}}
```

One entry per framework card id (41). `block` is a registered block key; `composition` one of the nine layouts. Read by the pack command (R1) and rendered to the short table the no-shell path reads. The coverage check (R4) validates it against the registered keys and the card ids in `packs/frameworks/`.

## Pack summary (stdout of the reference command)

One line per finding: `<code>: <slide or section> <detail>`, then `ok <view> <bytes>` per view written. Codes come from the package check plus `fit` (text overflows its slot), `map` (framework without a map entry), `field` (optional field malformed). Exit 0 with no findings.
