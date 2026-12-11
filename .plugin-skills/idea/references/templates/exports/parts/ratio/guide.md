# Part guide: ratio

Block `ratio`. Every figure is an id from `numbers[]` (`ref`, a `*_ref` field, or `{{N-01}}` in text); never a typed value.

## Shape

- `ref` (required): a % figure or a count over `max_ref`.
- `total`: people drawn, a whole number 2-10 (default 5); `label`.

## Variants

none

## Use when

Slide 2: the problem as "N of M people" from a % figure.

## Fallback

No `ref` is `bad-block`; use `figures`. An entry the record leaves empty carries `gap: true` or `gap: "<field>"` and is listed in `gaps[]`.

## Example

```json
{"type": "ratio", "ref": "N-01", "total": 5, "label": "khách không quay lại"}
```
