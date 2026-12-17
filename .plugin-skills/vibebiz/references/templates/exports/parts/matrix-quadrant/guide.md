# Part guide: matrix-quadrant

Block `matrix` with `form: "quadrant"`. Every figure is an id from `numbers[]` (`ref`, a `*_ref` field, or `{{N-01}}` in text); never a typed value.

## Shape

- `x_axis`, `y_axis`: `{low, high}`.
- `quadrants` (4, top-left, top-right, bottom-left, bottom-right): `{label, tone, highlight, gap, items}`; `tone` `positive` | `warning` | `risk` | `neutral`.

## Variants

none

## Use when

Two-by-two views: SWOT, Ansoff, Kano, Cynefin, pre-mortem.

Framework map: `ansoff` (hero-side), `cynefin` (focus-banner), `kano` (hero-side), `pre-mortem` (hero-side), `swot` (split-50).

## Fallback

Not 4 quadrants is `bad-block`. An entry the record leaves empty carries `gap: true` or `gap: "<field>"` and is listed in `gaps[]`.

## Example

```json
{"type": "matrix", "form": "quadrant", "quadrants": [{"label": "Điểm mạnh", "items": ["Dữ liệu khách"]}, {"label": "Điểm yếu", "items": ["Ít nhân sự"]}, {"label": "Cơ hội", "items": []}, {"label": "Thách thức", "gap": true}]}
```
