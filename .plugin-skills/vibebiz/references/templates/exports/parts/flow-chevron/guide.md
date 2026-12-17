# Part guide: flow-chevron

Block `flow` with `form: "chevron"`. Every figure is an id from `numbers[]` (`ref`, a `*_ref` field, or `{{N-01}}` in text); never a typed value.

## Shape

- `stages` (2+): `{label, summary, ref, status, highlight, gap}`; `status` `done` | `active` | `next`.
- `title`, `source`.

## Variants

none

## Use when

Ordered change or improvement steps: ADKAR, Kotter, Lean DMAIC.

Framework map: `adkar` (hero-full), `kotter` (hero-full), `lean-dmaic` (hero-full).

## Fallback

Fewer than 2 stages is `bad-block`; use `timeline` `steps`. An entry the record leaves empty carries `gap: true` or `gap: "<field>"` and is listed in `gaps[]`.

## Example

```json
{"type": "flow", "form": "chevron", "stages": [{"label": "Nhận biết", "status": "done"}, {"label": "Mong muốn", "status": "active"}, {"label": "Kiến thức"}]}
```
