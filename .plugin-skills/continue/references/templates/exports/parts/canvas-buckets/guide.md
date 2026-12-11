# Part guide: canvas-buckets

Block `canvas` with `form: "buckets"`. Every figure is an id from `numbers[]` (`ref`, a `*_ref` field, or `{{N-01}}` in text); never a typed value.

## Shape

- `columns` (3-4): `{label, tone, ref, items}`; `tone` `must` | `should` | `could` | `wont` | `neutral`.
- `items`: text or `{text, ref, icon, highlight, gap}`.
- `title`, `source`.

## Variants

none

## Use when

Prioritised scope in fixed buckets: MoSCoW on slide 6, Kano categories.

Framework map: `moscow` (hero-full).

## Fallback

Fewer than 3 columns is `bad-block`; use a `list` per bucket in the appendix. An entry the record leaves empty carries `gap: true` or `gap: "<field>"` and is listed in `gaps[]`.

## Example

```json
{"type": "canvas", "form": "buckets", "title": "Phạm vi bản đầu", "columns": [{"label": "Phải có", "tone": "must", "items": ["Nhắc sau 30 ngày"]}, {"label": "Nên có", "tone": "should", "items": ["Mã ưu đãi riêng"]}, {"label": "Để sau", "tone": "wont", "items": ["Ứng dụng riêng"]}]}
```
