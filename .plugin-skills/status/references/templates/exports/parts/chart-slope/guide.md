# Part guide: chart-slope

Block `chart` with `kind: "slope"`. Every figure is an id from `numbers[]` (`ref`, a `*_ref` field, or `{{N-01}}` in text); never a typed value.

## Shape

- `left_label`, `right_label`.
- `items` (2+): `{label, from_ref, to_ref, highlight}`.
- `source`, `period` (required); no target.

## Variants

none

## Use when

Before and after across several measures, or pilot against control (test-and-control pilot).

Framework map: `test-and-control-pilot` (annotated).

## Fallback

Fewer than 2 items is `bad-block`; use `compare` `bars`. An entry the record leaves empty carries `gap: true` or `gap: "<field>"` and is listed in `gaps[]`.

## Example

```json
{"type": "chart", "kind": "slope", "left_label": "Trước", "right_label": "Sau", "source": "Thí điểm", "period": "12 tuần", "items": [{"label": "Quay lại", "from_ref": "N-01", "to_ref": "N-02"}, {"label": "Mở tin", "from_ref": "N-03", "to_ref": "N-04"}]}
```
