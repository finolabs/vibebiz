# Part guide: chart-stacked

Block `chart` with `kind: "stacked"`. Every figure is an id from `numbers[]` (`ref`, a `*_ref` field, or `{{N-01}}` in text); never a typed value.

## Shape

- `mode`: `absolute` | `percent` (no negative figure).
- `series` (up to 5): `{label, tone}`.
- `categories`: `{label, refs}`, one ref per series.
- `source`, `period` (required); `target` (absolute only).

## Variants

none

## Use when

Part of a whole across categories: STP segments, a cost or budget breakdown. No pie is drawn; a part-of-whole question with five parts or fewer still uses `stacked`. More than 5 series: group the smallest first, or use a table.

## Fallback

Refs that do not match the series count are `bad-block`. An entry the record leaves empty carries `gap: true` or `gap: "<field>"` and is listed in `gaps[]`.

## Example

```json
{"type": "chart", "kind": "stacked", "mode": "percent", "source": "Báo cáo khách hàng", "period": "2025", "series": [{"label": "Mới"}, {"label": "Cũ"}], "categories": [{"label": "Cửa hàng", "refs": ["N-40", "N-41"]}]}
```
