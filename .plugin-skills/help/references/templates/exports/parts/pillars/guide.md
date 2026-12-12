# Part guide: pillars

Block `pillars`. Every figure is an id from `numbers[]` (`ref`, a `*_ref` field, or `{{N-01}}` in text); never a typed value.

## Shape

- `items` (3-6): `{label, icon, ref, summary, points, highlight, gap}`.
- `title`, `source`.
- `total_ref` and `total_label` (≤ 40 characters; optional, only when the record states the pillars' total): one total line under them.

## Variants

none

## Use when

Equal perspectives side by side: PESTEL, 4P/7P, six thinking hats, balanced scorecard.

Framework map: `balanced-scorecard` (bento), `marketing-mix-4p-7p` (bento), `pestel` (bento), `six-thinking-hats` (bento).

## Fallback

Fewer than 3 items is `bad-block`; use a `list`. An entry the record leaves empty carries `gap: true` or `gap: "<field>"` and is listed in `gaps[]`.

## Example

```json
{"type": "pillars", "items": [{"label": "Sản phẩm"}, {"label": "Giá"}, {"label": "Kênh"}, {"label": "Truyền thông"}]}
```
