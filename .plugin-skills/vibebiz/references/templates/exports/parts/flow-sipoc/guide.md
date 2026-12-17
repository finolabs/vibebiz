# Part guide: flow-sipoc

Block `flow` with `form: "sipoc"`. Every figure is an id from `numbers[]` (`ref`, a `*_ref` field, or `{{N-01}}` in text); never a typed value.

## Shape

- `rows`: `{supplier, input, process, output, customer, requirement, highlight, gap}`; `gap` lets a cell stay blank, one cell stays filled.

## Variants

none

## Use when

Suppliers, inputs, process, outputs and customers of one process (SIPOC, slide 5).

Framework map: `sipoc` (hero-full).

## Fallback

No row is `bad-block`. An entry the record leaves empty carries `gap: true` or `gap: "<field>"` and is listed in `gaps[]`.

## Example

```json
{"type": "flow", "form": "sipoc", "rows": [{"supplier": "Cửa hàng", "input": "Đơn mua", "process": "Lưu khách", "output": "Danh sách nhắc", "customer": "Bộ phận CSKH"}]}
```
