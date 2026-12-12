# Part guide: chart-range

Block `chart` with `kind: "range"`. Every figure is an id from `numbers[]` (`ref`, a `*_ref` field, or `{{N-01}}` in text); never a typed value.

## Shape

- `items`: `{label, low_ref, base_ref, high_ref, highlight}` with low <= high.
- `source`, `period` (required); `target`.

## Variants

none

## Use when

Low, base and high spans: the three scenarios of slide 7, a sensitivity range.

## Fallback

A missing low or high shows the gap. An entry the record leaves empty carries `gap: true` or `gap: "<field>"` and is listed in `gaps[]`.

## Example

```json
{"type": "chart", "kind": "range", "source": "Kế hoạch thí điểm", "period": "2026", "items": [{"label": "Chi phí", "low_ref": "N-05", "base_ref": "N-06", "high_ref": "N-07"}]}
```
