# Part guide: compare

Block `compare`. Every figure is an id from `numbers[]` (`ref`, a `*_ref` field, or `{{N-01}}` in text); never a typed value.

## Shape

- `form`: `bars` (the two figures as bars from zero) | `cards` (each item a card under a count).
- `sides` (2): `{label, ref, caption, items: [text | {text, ref, icon}]}`.
- `emphasis`: 0 | 1 (default 1); `title`, `source`.
- `relation` (optional): `sequence` when the second group follows the first (drawn with an arrow), `contrast` when they are alternatives.

## Variants

`bars`, `cards`

## Use when

Baseline against target on slide 3 (`bars`); first release against later on slide 6 (`cards`, `emphasis: 0`, `relation: "sequence"`).

## Fallback

A side without its figure shows the gap. An entry the record leaves empty carries `gap: true` or `gap: "<field>"` and is listed in `gaps[]`.

## Example

```json
{"type": "compare", "form": "bars", "sides": [{"label": "Hiện nay", "ref": "N-01"}, {"label": "Mục tiêu", "ref": "N-02"}]}
```
