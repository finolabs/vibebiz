# Part guide: chart-line

Block `chart` with `kind: "line"`. Every figure is an id from `numbers[]` (`ref`, a `*_ref` field, or `{{N-01}}` in text); never a typed value.

## Shape

- `items`: `{ref, caption, highlight}` in time order.
- `source`, `period` (required); `target` marks the goal.

## Variants

none

## Use when

Change over time; slide 2 the problem's trend with `target` set to the goal figure.

## Fallback

As `chart` `bar`. An entry the record leaves empty carries `gap: true` or `gap: "<field>"` and is listed in `gaps[]`.

## Example

```json
{"type": "chart", "kind": "line", "source": "Báo cáo bán hàng", "period": "2025", "items": [{"ref": "N-30", "caption": "Q1"}, {"ref": "N-31", "caption": "Q2"}], "target": {"ref": "N-02", "label": "Mục tiêu"}}
```
