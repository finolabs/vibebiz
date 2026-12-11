# Part guide: chart-hbar

Block `chart` with `kind: "hbar"`. Every figure is an id from `numbers[]` (`ref`, a `*_ref` field, or `{{N-01}}` in text); never a typed value.

## Shape

- `items`: `{label, caption, ref, highlight}` or an id.
- `sort`: `desc` | `asc` | `none`.
- `source`, `period` (required); `target`.

## Variants

none

## Use when

A ranking or long Vietnamese labels: RICE/ICE scores, top losses, Pareto causes.

Framework map: `rice-ice` (hero-side).

## Fallback

As `chart` `bar`. An entry the record leaves empty carries `gap: true` or `gap: "<field>"` and is listed in `gaps[]`.

## Example

```json
{"type": "chart", "kind": "hbar", "sort": "desc", "source": "Chấm điểm RICE", "period": "2026", "items": [{"label": "Nhắc mua lại", "ref": "N-20"}, {"label": "Tích điểm", "ref": "N-21"}]}
```
