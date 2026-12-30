# Part guide: table

Block `table`. Every figure is an id from `numbers[]` (`ref`, a `*_ref` field, or `{{N-01}}` in text); never a typed value.

## Shape

- `columns`, `rows` (arrays of cells), `source`.

## Variants

none

## Use when

When a table answers more plainly than a chart; on a board slide at most 5 rows and 4 columns, longer in the appendix; the tech view's lists of requirements and entities.

## Fallback

A slide whose content fits no other block uses `table`, `list`, `figures` or `text`. An entry the record leaves empty carries `gap: true` or `gap: "<field>"` and is listed in `gaps[]`.

## Example

```json
{"type": "table", "columns": ["Hạng mục", "Chi phí"], "rows": [["Phần mềm", "{{N-50}}"]], "source": "Kế hoạch thí điểm"}
```
