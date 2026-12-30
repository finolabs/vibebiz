# Part guide: gap

Block `gap`. Every figure is an id from `numbers[]` (`ref`, a `*_ref` field, or `{{N-01}}` in text); never a typed value.

## Shape

- `field` (required): the field with nothing on file, as `gaps[]` names it.

## Variants

none

## Use when

One empty field inside a slide or section; it shows "chưa làm rõ" with the field. Every gap block is listed in `gaps[]`.

## Fallback

This is the fallback of every other block. An entry the record leaves empty carries `gap: true` or `gap: "<field>"` and is listed in `gaps[]`.

## Example

```json
{"type": "gap", "field": "Chi phí vận hành mỗi tháng"}
```
