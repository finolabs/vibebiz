# Data model: Review ideas and reader-first board decks

All new fields are optional. A workspace without them reads as a `build` idea.

## `coverage.md` frontmatter

| Field | Values | When missing |
|---|---|---|
| `kind` | `build`, `review` | `build` |
| `tech_view` | `true`, `false` | `true` when the latest `exports/data.json` holds tech sections, otherwise `false` |
| `deck` | `{order: [n, …], left_out: [{n, reason}]}`, review only | the kind's default order |

`estimate_status` keeps its two values and its rule: it changes only with a recorded tech review.

## `spec.md`

- `## Problem & Why` holds `Approver questions`: one line each, `AQ-1: "<their words>" (<who>, <date or "undated">)`.
- `## Outcome` holds, for a review, `Review period` (first month, last month, last day of real data, projection method) and `Comparisons` (what with, which months).
- The mandatory Spec Kit headings stay. In a review they describe the next period's work; one with nothing on file says "not yet clarified".

## `exports/data.json`

| Field | Rule |
|---|---|
| `idea.kind` | copy of the record; missing reads as `build` |
| `idea.period` | `{from, to, real_until}`, review only; `YYYY-MM`, `YYYY-MM`, `YYYY-MM-DD` |
| `idea.estimate_status` | `not-applicable` exactly when `tech` is absent; otherwise the recorded value |
| `tech` | absent when the document is not chosen |
| `board.order` | roles in the order shown, each once, then `appendix`; review only |
| `board.left_out` | `[{n, reason}]`; with `board.order` it accounts for all nine roles |
| `board.questions` | `[{id, text, slide}]` or `[{id, text, open_question}]`, one per recorded approver question |
| `board.frameworks` | `[{id, name, origin, result}]`, shown in the appendix |
| `numbers[].label` | `measured`, `confirmed`, `assumed`, `projected` |
| `numbers[].basis` | required with `projected`, refused otherwise |

`slides[].frameworks` stays as the trace the check uses. It is no longer drawn on slides 1 to 9.

## Transitions

- `kind` changes on the user's word. Answers stay; categories closed as "not part of a review" reopen as `missing`, and the reverse.
- `tech_view` turns `true` when the user picks the document and `false` when they drop it. The tech-review record is unaffected.
- Every change of `deck` is recorded in Clarifications first.
