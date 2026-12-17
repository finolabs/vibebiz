# Part guide: deadline

Block `deadline`. Every figure is an id from `numbers[]` (`ref`, a `*_ref` field, or `{{N-01}}` in text); never a typed value.

## Shape

- `date` (required, `YYYY-MM-DD`), `label` (required), `note`.

## Variants

none

## Use when

The decision date on slide 1. It draws its month calendar only when it holds a column alone; beside another block it shows the heading line.

## Fallback

A date not in `YYYY-MM-DD` or no label is `bad-block`; leave it out and show the gap. An entry the record leaves empty carries `gap: true` or `gap: "<field>"` and is listed in `gaps[]`.

## Example

```json
{"type": "deadline", "date": "2026-03-15", "label": "Ngày cần quyết định"}
```
