# Part guide: flow-value-chain

Block `flow` with `form: "value-chain"`. Every figure is an id from `numbers[]` (`ref`, a `*_ref` field, or `{{N-01}}` in text); never a typed value.

## Shape

- `support` (1+): `{label, note, highlight}`.
- `primary` (2+): `{label, note, ref, highlight}`.
- `margin`: `{label, ref}`.

## Variants

none

## Use when

Where the idea acts in the chain of activities that make the margin (value chain, slide 2).

Framework map: `value-chain` (hero-full).

## Fallback

Fewer than 2 primary steps is `bad-block`. An entry the record leaves empty carries `gap: true` or `gap: "<field>"` and is listed in `gaps[]`.

## Example

```json
{"type": "flow", "form": "value-chain", "support": [{"label": "Dữ liệu khách"}], "primary": [{"label": "Bán hàng"}, {"label": "Chăm sóc sau bán", "highlight": true}]}
```
