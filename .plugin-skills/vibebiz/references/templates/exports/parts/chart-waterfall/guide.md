# Part guide: chart-waterfall

Block `chart` with `kind: "waterfall"`. Every figure is an id from `numbers[]` (`ref`, a `*_ref` field, or `{{N-01}}` in text); never a typed value.

## Shape

- `items` (2+): `{label, ref, role, sign, highlight}`; `role` `start` | `delta` | `total`, `sign` 1 | -1; `start` and `total` stand on zero.
- `better`: `higher` | `lower`, set from what the idea's files say about the figure (a cost the idea wants lower is `lower`); omit it when they do not say.
- `source`, `period` (required); `target`.

## Variants

none

## Use when

A bridge: TCO build-up, NPV cash flow, cost of inaction, build/buy/partner return.

Framework map: `cost-of-inaction` (statement), `npv` (top-kpi-strip), `tco` (top-kpi-strip).

## Fallback

Fewer than 2 items is `bad-block`; use `chart` `bar`. An entry the record leaves empty carries `gap: true` or `gap: "<field>"` and is listed in `gaps[]`.

## Example

```json
{"type": "chart", "kind": "waterfall", "better": "lower", "source": "Kế hoạch thí điểm", "period": "năm đầu", "items": [{"label": "Phần mềm", "ref": "N-50", "role": "start"}, {"label": "Đào tạo", "ref": "N-51"}, {"label": "Tổng", "ref": "N-52", "role": "total"}]}
```
