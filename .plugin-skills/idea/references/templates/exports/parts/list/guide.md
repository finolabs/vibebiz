# Part guide: list

Block `list`. Every figure is an id from `numbers[]` (`ref`, a `*_ref` field, or `{{N-01}}` in text); never a typed value.

## Shape

- `items`: text or `{id, text, icon}`; at most 200.
- `title`; `form: "chips"` (stays with the block before it).
- From an open question, optional: `blocking` (boolean) and `owner` (who answers).

## Variants

`chips`

## Use when

Causes or project size as chips; the appendix assumptions; the "What vibebiz weighed for you" list, each item `<text> (<short reference>)`.

## Fallback

An empty list shows the gap. An entry the record leaves empty carries `gap: true` or `gap: "<field>"` and is listed in `gaps[]`.

## Example

```json
{"type": "list", "title": "Giả định", "items": [{"text": "Khách đồng ý nhận tin", "blocking": false, "owner": "Giám đốc bán hàng"}]}
```
