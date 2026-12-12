# Part guide: canvas-scorecard

Block `canvas` with `form: "scorecard"`. Every figure is an id from `numbers[]` (`ref`, a `*_ref` field, or `{{N-01}}` in text); never a typed value.

## Shape

- `objectives` (2-6): `{perspective, title, owner, key_results}`.
- `key_results`: `{text, actual_ref, target_ref, highlight, gap}`; `gap` stands in for `target_ref` while the target is unknown.

## Variants

none

## Use when

OKRs or a balanced scorecard with key results and targets (slide 3).

Framework map: `okr` (bento).

## Fallback

Fewer than 2 objectives is `bad-block`; use `pillars`. An entry the record leaves empty carries `gap: true` or `gap: "<field>"` and is listed in `gaps[]`.

## Example

```json
{"type": "canvas", "form": "scorecard", "objectives": [{"title": "Giữ chân khách", "owner": "Giám đốc bán hàng", "key_results": [{"text": "Tỷ lệ quay lại", "actual_ref": "N-01", "target_ref": "N-02"}]}, {"title": "Chi phí hợp lý", "key_results": [{"text": "Chi phí mỗi tin", "gap": "Chi phí mỗi tin"}]}]}
```
