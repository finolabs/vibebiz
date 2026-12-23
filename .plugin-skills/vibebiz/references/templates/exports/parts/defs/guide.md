# Part guide: defs

Block `defs`. Every figure is an id from `numbers[]` (`ref`, a `*_ref` field, or `{{N-01}}` in text); never a typed value.

## Shape

- `items`: `{term, meaning}`.

## Variants

none

## Use when

The tech view's glossary: every term with its plain meaning.

## Fallback

An empty list shows the gap. An entry the record leaves empty carries `gap: true` or `gap: "<field>"` and is listed in `gaps[]`.

## Example

```json
{"type": "defs", "items": [{"term": "Khách cũ", "meaning": "Khách đã mua ít nhất một lần"}]}
```
