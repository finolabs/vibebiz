# Data model: guided interview (spec 006)

Only additions and changes to the idea workspace (`specs/001-idea-to-prd/data-model.md`, `contracts/workspace-files.md`) and to `exports/data.json` (`contracts/exports.md`). All are backward compatible: existing workspaces stay valid. The new checks apply to packages written after this change, as described below.

## Clarifications line (in the idea's `spec.md`)

Unchanged prefix, optional trailing tag (research R-03):

```
- Q: <question> → A: <answer> [card: <card id>]
- Q: <question> → A: <answer> [floor: measure|failure|cheaper]
- Skipped: <question> [floor: failure]
```

| Tag | Written by | Meaning |
|---|---|---|
| `[card: <id>]` | the lens or plan round that asked a card's question | the answer came through that card; it makes the card's application valid (FR-010, FR-012) |
| `[floor: measure]`, `[floor: failure]`, `[floor: cheaper]` | package §2, floor round | the floor topic was answered (`- Q:`) or skipped (`- Skipped:`) (FR-002 to FR-004) |

A question may carry both tags when a floor question is also a card question.

## `coverage.md`

- **`frameworks` (per category)**: semantics tightened. A card id is listed only when at least one Clarifications line carries `[card: <id>]` for that category's round. A planning card is listed only on a user answer in the plan's round (FR-012).
- **Status `clear` (per lens category)**: an extra condition at `complicated` and `complex` depth, and for C at every depth. `frameworks` must list at least one card meeting the rule above. Otherwise the status stays `partial` (FR-010, FR-011, research R-04).
- No new fields.

## Card frontmatter (`packs/frameworks/<id>.md`)

- **`plain_goal`** (new, optional, English): a short phrase saying what the method finds out, used in the signpost line (FR-013, research R-06). `test_cards.py` checks every card has one once all 41 are filled.

## `exports/data.json`

- **`weighed[]`** (new, optional top-level array; FR-015, research R-08):

| Field | Type | Rule |
|---|---|---|
| `kind` | `risk` \| `cheaper-option` \| `measure` \| `assumption` | required |
| `text` | string | one plain sentence in the user's language; required |
| `ref` | string | a Clarifications line text, a `decisions.md` entry id, or an `assumptions.md` id (`A-###`); must resolve in the idea folder |

  The same items appear as a `list` block on the board appendix slide and in the tech view's open-questions section. These are existing block types, so no template change is needed.

- **`frameworks[]` on slides and sections**: unchanged shape. Each `id` must now have its `[card: id]` trace (FR-016).

## Floor round (no new file)

| Topic | Question (Vietnamese, the user's address form) | Settled when |
|---|---|---|
| `measure` | how the result will be measured | C is `clear` |
| `failure` | the most concrete way the idea could fail | `decisions.md` or Clarifications already hold a failure reason the user answered |
| `cheaper` | whether doing nothing, fixing the process or buying would do | D is `clear` |

- **State**: asked → answered or skipped. All skipped, with a person present → pause; `next_step` names what packaging needs.
- **With nobody to answer** (`ask-protocol.md` §10): not asked; draft as today.
