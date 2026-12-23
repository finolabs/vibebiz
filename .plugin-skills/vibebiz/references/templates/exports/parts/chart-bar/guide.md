# Part guide: chart-bar

Block `chart` with `kind: "bar"` (the default kind). Every figure is an id from `numbers[]` (`ref`, a `*_ref` field, or `{{N-01}}` in text); never a typed value.

## Shape

- `items`: `{ref, caption, highlight}`.
- `source` and `period` (required).
- `target`: `{ref, label}`, a line the bars must clear.

## Variants

none

## Use when

Comparison between options or scenarios, change over time in time order; slide 7 low, base and high scenarios with the base `highlight`ed and `target` the cost.

## Fallback

Without `source` or `period` the check fails; a figure without source or period is a gap. An entry the record leaves empty carries `gap: true` or `gap: "<field>"` and is listed in `gaps[]`.

## Example

```json
{"type": "chart", "kind": "bar", "title": "Chi phí theo kịch bản", "source": "Kế hoạch thí điểm", "period": "2026", "items": [{"ref": "N-05", "caption": "Thấp"}, {"ref": "N-06", "caption": "Cơ sở", "highlight": true}, {"ref": "N-07", "caption": "Cao"}]}
```
