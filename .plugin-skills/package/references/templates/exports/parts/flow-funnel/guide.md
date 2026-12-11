# Part guide: flow-funnel

Block `flow` with `form: "funnel"`. Every figure is an id from `numbers[]` (`ref`, a `*_ref` field, or `{{N-01}}` in text); never a typed value.

## Shape

- `stages` (2+): `{label, ref, rate_ref, bottleneck, note}`; `bottleneck: true` on the constraint.

## Variants

none

## Use when

Drop-off between steps and the bottleneck: theory of constraints, STP. The rate reads against the step before.

Framework map: `stp` (hero-side), `theory-of-constraints` (hero-side).

## Fallback

A stage without its figure shows the gap. An entry the record leaves empty carries `gap: true` or `gap: "<field>"` and is listed in `gaps[]`.

## Example

```json
{"type": "flow", "form": "funnel", "stages": [{"label": "Nhận tin", "ref": "N-70"}, {"label": "Mở tin", "ref": "N-71", "rate_ref": "N-72", "bottleneck": true}]}
```
