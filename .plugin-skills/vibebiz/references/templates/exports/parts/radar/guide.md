# Part guide: radar

Block `radar`. Every figure is an id from `numbers[]` (`ref`, a `*_ref` field, or `{{N-01}}` in text); never a typed value.

## Shape

- `axes` (4-7): `{id, label}`.
- `series` (1-3): `{label, refs, highlight}`, one ref per axis.
- `source` (required), `period`, `max_ref` (positive).

## Variants

none

## Use when

Scores on several axes compared: five forces.

Framework map: `five-forces` (hero-side).

## Fallback

Refs that do not match the axes are `bad-block`; use a `table`. An entry the record leaves empty carries `gap: true` or `gap: "<field>"` and is listed in `gaps[]`.

## Example

```json
{"type": "radar", "source": "Đánh giá nội bộ", "axes": [{"id": "a", "label": "Đối thủ"}, {"id": "b", "label": "Người mua"}, {"id": "c", "label": "Nhà cung cấp"}, {"id": "d", "label": "Thay thế"}], "series": [{"label": "Hiện nay", "refs": ["N-91", "N-92", "N-93", "N-94"]}]}
```
