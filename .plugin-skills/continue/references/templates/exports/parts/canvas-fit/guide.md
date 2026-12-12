# Part guide: canvas-fit

Block `canvas` with `form: "fit"`. Every figure is an id from `numbers[]` (`ref`, a `*_ref` field, or `{{N-01}}` in text); never a typed value.

## Shape

- `value_side` and `customer_side`: `{label, items: [{group, text, ref, highlight, zone}]}`.
- `zone` (optional, from the record): `products` | `gains` | `pains` on the value side, `jobs` | `gains` | `pains` on the customer side; it places the item before its `group` words do.
- `matches`: `[{value_index, customer_index, note}]`.

## Variants

none

## Use when

Value Proposition Canvas on slide 5: what the offer gives against what the customer needs. Draw it in vibebiz's own geometry; credit the card.

Framework map: `value-proposition-canvas` (split-50).

## Fallback

One side empty: the side shows the gap; both empty is `bad-block`. An entry the record leaves empty carries `gap: true` or `gap: "<field>"` and is listed in `gaps[]`.

## Example

```json
{"type": "canvas", "form": "fit", "value_side": {"label": "Giải pháp", "items": [{"zone": "gains", "text": "Nhắc đúng lúc"}]}, "customer_side": {"label": "Khách", "items": [{"zone": "pains", "text": "Quên quay lại"}]}, "matches": [{"value_index": 0, "customer_index": 0}]}
```
