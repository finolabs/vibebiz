# Part guide: text

Block `text`. Every figure is an id from `numbers[]` (`ref`, a `*_ref` field, or `{{N-01}}` in text); never a typed value.

## Shape

- `text`: one paragraph; figures as `{{N-01}}`.

## Variants

none

## Use when

Plain words where no shape fits; a tech paragraph (at most 80 words).

## Fallback

An empty text is a `gap` block. An entry the record leaves empty carries `gap: true` or `gap: "<field>"` and is listed in `gaps[]`.

## Example

```json
{"type": "text", "text": "Thí điểm tại 3 cửa hàng trong {{N-08}}."}
```
