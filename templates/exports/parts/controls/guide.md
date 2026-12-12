# Part guide: controls

Block `controls`. Every figure is an id from `numbers[]` (`ref`, a `*_ref` field, or `{{N-01}}` in text); never a typed value.

## Shape

- `items`: `{text, note, icon, stop}`; every item needs `text`; `stop: true` on the stop rule.
- On a stop item, optional from the record: `threshold_ref` (a `%` figure, drawn as that many of 100 dots) and `months` (1-12 consecutive months, one sheet each).
- `title`.

## Variants

none

## Use when

Controls against a risk, in order, with the stop rule last (slide 8 beside the kill-threshold meter; pre-mortem).

## Fallback

An item without `text` is `bad-block`. An entry the record leaves empty carries `gap: true` or `gap: "<field>"` and is listed in `gaps[]`.

## Example

```json
{"type": "controls", "items": [{"text": "Giới hạn 2 tin mỗi tháng"}, {"text": "Dừng nếu khách huỷ nhận tin vượt ngưỡng", "stop": true, "threshold_ref": "N-60", "months": 2}]}
```
