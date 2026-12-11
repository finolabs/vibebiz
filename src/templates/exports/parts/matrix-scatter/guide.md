# Part guide: matrix-scatter

Block `matrix` with `form: "scatter"`. Every figure is an id from `numbers[]` (`ref`, a `*_ref` field, or `{{N-01}}` in text); never a typed value.

## Shape

- `x_axis`, `y_axis`: `{label, min_ref, max_ref}`.
- `items`: `{label, x_ref, y_ref, size_ref, highlight, note}`.
- `split`: `{x_ref, y_ref, quadrant_labels}` (4 labels).

## Variants

none

## Use when

Items placed on two measures: value-effort, assumption map, BCG matrix (with `size_ref`).

Framework map: `assumption-map` (hero-side), `bcg-matrix` (hero-side), `value-effort` (hero-side).

## Fallback

An item without both figures shows its gap. An entry the record leaves empty carries `gap: true` or `gap: "<field>"` and is listed in `gaps[]`.

## Example

```json
{"type": "matrix", "form": "scatter", "x_axis": {"label": "Công sức"}, "y_axis": {"label": "Giá trị"}, "items": [{"label": "Nhắc mua lại", "x_ref": "N-80", "y_ref": "N-81"}]}
```
