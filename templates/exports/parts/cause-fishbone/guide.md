# Part guide: cause-fishbone

Block `cause` with `form: "fishbone"`. Every figure is an id from `numbers[]` (`ref`, a `*_ref` field, or `{{N-01}}` in text); never a typed value.

## Shape

- `problem` (required).
- `branches` (3-6): `{category, highlight, causes: [text | {text, ref, highlight}]}`.

## Variants

none

## Use when

Root causes grouped by category behind one problem (slide 2).

Framework map: `fishbone` (hero-full).

## Fallback

Fewer than 3 branches is `bad-block`; use `cause` `whys` or a `list`. An entry the record leaves empty carries `gap: true` or `gap: "<field>"` and is listed in `gaps[]`.

## Example

```json
{"type": "cause", "form": "fishbone", "problem": "Khách không quay lại", "branches": [{"category": "Quy trình", "causes": ["Không có lịch nhắc"]}, {"category": "Con người", "causes": ["Nhân viên bận"]}, {"category": "Công cụ", "causes": ["Không lưu số điện thoại"]}]}
```
