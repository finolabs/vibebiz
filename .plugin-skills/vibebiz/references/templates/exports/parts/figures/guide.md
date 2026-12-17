# Part guide: figures

Block `figures`. Every figure is an id from `numbers[]` (`ref`, a `*_ref` field, or `{{N-01}}` in text); never a typed value.

## Shape

- `items`: `{ref, to_ref, caption, icon, highlight}`; `to_ref` shows a range ("18→24%").
- `form: "all"`: every item is a required condition, drawn as one gate of equal figures joined by "và".

## Variants

`all`

## Use when

Metric tiles: slide 1's amount to approve as the first item, then two to four tiles; the KPI strip of `top-kpi-strip`.

## Fallback

A tile without its figure shows the gap. An entry the record leaves empty carries `gap: true` or `gap: "<field>"` and is listed in `gaps[]`.

## Example

```json
{"type": "figures", "items": [{"ref": "N-06", "caption": "Ngân sách cần duyệt"}, {"ref": "N-08", "caption": "Thời gian thí điểm", "icon": "clock"}]}
```
