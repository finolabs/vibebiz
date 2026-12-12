# Part guide: journey

Block `journey`. Every figure is an id from `numbers[]` (`ref`, a `*_ref` field, or `{{N-01}}` in text); never a typed value.

## Shape

- `steps` (required): ordered step names.
- `highlight`: the index of the step that changes.
- `lanes` (required): `{label, emphasis, cells}`, one cell `{text, icon, empty}` per step.

## Variants

none

## Use when

Slide 5: the journey before and after, a "before" lane and an "after" lane with `emphasis`; a service blueprint.

Framework map: `journey-map-service-blueprint` (hero-full).

## Fallback

Missing steps, lane labels or a cell per step is `bad-block`. An entry the record leaves empty carries `gap: true` or `gap: "<field>"` and is listed in `gaps[]`.

## Example

```json
{"type": "journey", "steps": ["Mua", "Dùng hết", "Quay lại"], "highlight": 2, "lanes": [{"label": "Trước", "cells": [{"text": "Mua tại quầy"}, {"text": "Không ai nhắc"}, {"text": "Quên"}]}, {"label": "Sau", "emphasis": true, "cells": [{"text": "Mua tại quầy"}, {"text": "Nhận tin nhắc"}, {"text": "Đặt lại"}]}]}
```
