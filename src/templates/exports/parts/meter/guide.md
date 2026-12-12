# Part guide: meter

Block `meter`. Every figure is an id from `numbers[]` (`ref`, a `*_ref` field, or `{{N-01}}` in text); never a typed value.

## Shape

- `form`: `donut` (`ref` required) | `gauge` (`threshold_ref` required, `below` and `above` zone names, `note`).
- `ref`, `max_ref` (or 100 for a % figure), `label`, `source`.

## Variants

`donut`, `gauge`

## Use when

Slide 8 gauge: the kill threshold with zones "Tiếp tục" and "Dừng"; the appendix donut: how much is clarified.

## Fallback

A gauge without `threshold_ref` or a donut without `ref` is `bad-block`. An entry the record leaves empty carries `gap: true` or `gap: "<field>"` and is listed in `gaps[]`.

## Example

```json
{"type": "meter", "form": "gauge", "ref": "N-01", "threshold_ref": "N-60", "below": "Dừng", "above": "Tiếp tục"}
```
