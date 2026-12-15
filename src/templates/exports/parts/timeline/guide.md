# Part guide: timeline

Block `timeline`. Every figure is an id from `numbers[]` (`ref`, a `*_ref` field, or `{{N-01}}` in text); never a typed value.

## Shape

- `form`: `steps` (`items: [{when, what, decision, at}]`) | `gantt`.
- `gantt` adds `axis_label`, `span_ref` and `lanes: [{label, ref, emphasis, bars: [{from, to, text, emphasis, gap}]}]`; `from`, `to`, `at` are whole positions from 1 with from <= to (a 12-week pilot is 1 to 12).
- `decision` marks a decision point; put each condition on its own line with "\n".
- `source`.
- Rows carry no owner: a lane's `label` names the group or phase, and a step names who does it only when the user gave that for the deck.

## Variants

`steps`, `gantt`

## Use when

Slide 1: the next decision points (`steps`); slide 9: the pilot roadmap (`gantt`, one lane per group, `span_ref` the pilot length). A gap about one lane goes in that bar's `gap`.

## Fallback

Unlabelled lanes or positions out of order are `bad-block`. An entry the record leaves empty carries `gap: true` or `gap: "<field>"` and is listed in `gaps[]`.

## Example

```json
{"type": "timeline", "form": "gantt", "span_ref": "N-08", "lanes": [{"label": "Nhóm thí điểm", "bars": [{"from": 1, "to": 12, "text": "Gửi tin nhắc"}]}], "items": [{"at": 12, "decision": "Mở rộng nếu đạt mục tiêu"}]}
```
