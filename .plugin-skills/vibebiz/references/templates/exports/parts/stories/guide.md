# Part guide: stories

Block `stories`. Every figure is an id from `numbers[]` (`ref`, a `*_ref` field, or `{{N-01}}` in text); never a typed value.

## Shape

- `items`: `{priority, title, why, scenarios: [{given, when, then}]}`.

## Variants

none

## Use when

The tech `user-stories` section: every story in priority order with its scenarios.

## Fallback

No story on file: the section is a gap. An entry the record leaves empty carries `gap: true` or `gap: "<field>"` and is listed in `gaps[]`.

## Example

```json
{"type": "stories", "items": [{"priority": "P1", "title": "Nhắc khách mua lại", "why": "Giữ doanh số", "scenarios": [{"given": "Khách mua 30 ngày trước", "when": "Đến ngày nhắc", "then": "Khách nhận tin"}]}]}
```
