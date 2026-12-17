# Part guide: matrix-heatmap

Block `matrix` with `form: "heatmap"`. Every figure is an id from `numbers[]` (`ref`, a `*_ref` field, or `{{N-01}}` in text); never a typed value.

## Shape

- `corner`, `columns` (texts).
- `rows`: `{label, cells}`, one cell per column `{text, code, tone, ref, gap}`; `tone` `strong` | `medium` | `low` | `risk` | `neutral`.

## Variants

none

## Use when

RACI and other grids of roles or ratings; a MoSCoW grid.

Framework map: `raci` (hero-full).

## Fallback

Cells that do not match the columns are `bad-block`; use a `table`. An entry the record leaves empty carries `gap: true` or `gap: "<field>"` and is listed in `gaps[]`.

## Example

```json
{"type": "matrix", "form": "heatmap", "columns": ["Bán hàng", "CSKH"], "rows": [{"label": "Gửi tin", "cells": [{"code": "A"}, {"code": "R"}]}]}
```
