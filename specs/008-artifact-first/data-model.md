# Data Model: Artifact first, increment 1

**Plan**: [plan.md](plan.md) | **Contract**: [contracts/template-parts.md](contracts/template-parts.md)

Only the plugin's own files. The working page's files and the `view` field belong to increment 2 ([contracts/working-page.md](contracts/working-page.md)). `exports/data.json` does not change (FR-006).

## Part

| Field | Type | Rule |
|---|---|---|
| id | text | folder name; lowercase letters, digits and hyphens; unique |
| layer | `core` \| `view` \| `lib` \| `block` | fixes the place in the page order: core, lib, block, view |
| draws | list of variant keys | only for `block`; every key belongs to exactly one part |
| needs | list of part ids | direct needs only; core is never listed; no loops; a `block` never needs a `view` |
| js, shared, board, tech | files | each optional; a part has at least one |

## Variant key

`type`, or `type/form` (`type/kind` for charts) for the five types whose forms are separate parts: chart, matrix, flow, cause, canvas. Other types have one part for all their forms. A chart with no kind is `chart/bar`. A type or form the product does not know has no key and is drawn by the fallback in core.

## Manifest (generated)

| Field | Content |
|---|---|
| order | every part id in page order |
| core | ids on every page |
| views | per view: its view part, its shell file |
| blocks | per variant key: every part it needs beyond core, its own part included, in page order |
| defaults | type to variant key, for a block with no form or kind |
| parts | per id: its files with byte size and SHA-256 |

**Rules**: `blocks` is the finished closure of `needs`. The parts of a page are `core`, the union of its blocks' lists and the view's part, sorted by `order`, each once.

## Baseline (test fixture)

Commit, two compressed pages, the SHA-256 of each unpacked page. Read-only until retired (plan, "Keeping the a48ee14 baseline").
