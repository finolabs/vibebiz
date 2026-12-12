# Part guide: chart-bullet

Block `chart` with `kind: "bullet"`. Every figure is an id from `numbers[]` (`ref`, a `*_ref` field, or `{{N-01}}` in text); never a typed value.

## Shape

- `items`: `{label, actual_ref, target_ref, band_refs, max_ref, highlight}`; `band_refs` is three ids, poor < fair < good.
- `source` and `period` (required). No block `target`.

## Variants

none

## Use when

Actual against target over qualitative bands: SMART goals, leading and lagging KPIs, OKR key results.

Framework map: `leading-lagging` (split-50), `smart` (hero-side).

## Fallback

A row without bands draws the scale only; a missing actual or target shows its gap. An entry the record leaves empty carries `gap: true` or `gap: "<field>"` and is listed in `gaps[]`.

## Example

```json
{"type": "chart", "kind": "bullet", "source": "Báo cáo bán hàng", "period": "Q1 2026", "items": [{"label": "Tỷ lệ quay lại", "actual_ref": "N-01", "target_ref": "N-02", "band_refs": ["N-10", "N-11", "N-12"]}]}
```
