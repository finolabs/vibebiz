# Part guide: flow-stage-gate

Block `flow` with `form: "stage-gate"`. Every figure is an id from `numbers[]` (`ref`, a `*_ref` field, or `{{N-01}}` in text); never a typed value.

## Shape

- `stages` (2+): `{label, summary, span, ref, gap, gate}`; at least one `gate: {label, condition, threshold_ref, kill_rule}` with a condition.

## Variants

none

## Use when

Stages with go or stop gates between them (stage-gate, slides 7 and 9).

Framework map: `stage-gate` (hero-full).

## Fallback

No gate with a condition is `bad-block`; use `flow` `chevron`. An entry the record leaves empty carries `gap: true` or `gap: "<field>"` and is listed in `gaps[]`.

## Example

```json
{"type": "flow", "form": "stage-gate", "stages": [{"label": "Thí điểm", "span": "12 tuần", "gate": {"condition": "Quay lại đạt mục tiêu", "threshold_ref": "N-02"}}, {"label": "Mở rộng"}]}
```
