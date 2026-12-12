# Part guide: options

Block `options`. Every figure is an id from `numbers[]` (`ref`, a `*_ref` field, or `{{N-01}}` in text); never a typed value.

## Shape

- `items`: `{name, summary, pros, cons, chosen, ref, ref_high}`, one row per alternative; `chosen: true` on the pick.
- `measure`: what `ref` (or `ref` to `ref_high`) measures, drawn as a bar.

## Variants

none

## Use when

Slide 4: do nothing, fix the process, buy, build; build/buy/partner return.

When the record has a comparable time or cost figure for each alternative, set `measure` to what it measures and each row's `ref` (or `ref` to `ref_high` for a range), so the recommendation shows the comparison.

Framework map: `build-buy-partner-roi` (bento).

## Fallback

An option without its figure shows no bar. An entry the record leaves empty carries `gap: true` or `gap: "<field>"` and is listed in `gaps[]`.

## Example

```json
{"type": "options", "measure": "Thời gian đến khi chạy", "items": [{"name": "Sửa quy trình", "pros": ["Rẻ"], "cons": ["Chậm"], "ref": "N-90"}, {"name": "Mua công cụ", "chosen": true, "ref": "N-91"}]}
```
