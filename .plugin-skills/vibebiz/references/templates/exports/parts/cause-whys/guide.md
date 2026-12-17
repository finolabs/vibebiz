# Part guide: cause-whys

Block `cause` with `form: "whys"`. Every figure is an id from `numbers[]` (`ref`, a `*_ref` field, or `{{N-01}}` in text); never a typed value.

## Shape

- `symptom` (required).
- `steps` (2-5): `{level, text, ref, root}`; `root: true` on the root cause.

## Variants

none

## Use when

Five whys from a symptom to its root cause (slide 2); a leading indicator's chain on slide 3.

Framework map: `five-whys` (title-rail).

## Fallback

Fewer than 2 steps is `bad-block`; use a `callout`. An entry the record leaves empty carries `gap: true` or `gap: "<field>"` and is listed in `gaps[]`.

## Example

```json
{"type": "cause", "form": "whys", "symptom": "Doanh số khách cũ giảm", "steps": [{"text": "Khách ít quay lại"}, {"text": "Không ai nhắc khách", "root": true}]}
```
