# Part guide: hub

Block `hub`. Every figure is an id from `numbers[]` (`ref`, a `*_ref` field, or `{{N-01}}` in text); never a typed value.

## Shape

- `core`: `{label, summary, ref, seven_s}`.
- `nodes` (4-8): `{label, group, summary, ref, highlight, gap, seven_s}`; `group` `hard` | `soft` | `primary` | `secondary`.
- `seven_s` (optional, 7S only): `strategy`, `structure`, `systems` (hard), `shared-values`, `style`, `staff`, `skills` (soft), each once.

## Variants

none

## Use when

Elements around one centre: McKinsey 7S. The footer carries the hard and soft key.

Framework map: `mckinsey-7s` (bento).

## Fallback

Fewer than 4 nodes is `bad-block`; use `pillars`. An entry the record leaves empty carries `gap: true` or `gap: "<field>"` and is listed in `gaps[]`.

## Example

```json
{"type": "hub", "core": {"label": "Giá trị chung", "seven_s": "shared-values"}, "nodes": [{"label": "Chiến lược", "group": "hard", "seven_s": "strategy"}, {"label": "Cơ cấu", "group": "hard", "seven_s": "structure"}, {"label": "Nhân sự", "group": "soft", "seven_s": "staff"}, {"label": "Kỹ năng", "group": "soft", "seven_s": "skills"}]}
```
