# Part guide: cause-forces

Block `cause` with `form: "forces"`. Every figure is an id from `numbers[]` (`ref`, a `*_ref` field, or `{{N-01}}` in text); never a typed value.

## Shape

- `change` (required): the switch the customer makes.
- `push`, `pull` (driving) and `anxiety`, `habit` (restraining): text or `{text, ref, highlight, gap}`.

## Variants

none

## Use when

Jobs to be done: what pushes and pulls the customer to the new way and what holds them back (slide 2).

Framework map: `jobs-to-be-done` (split-50).

## Fallback

Needs one driving and one restraining side, or `gap` on the block. An entry the record leaves empty carries `gap: true` or `gap: "<field>"` and is listed in `gaps[]`.

## Example

```json
{"type": "cause", "form": "forces", "change": "Mua lại qua tin nhắn", "push": ["Quên ngày hết hàng"], "pull": ["Ưu đãi riêng"], "anxiety": ["Sợ bị làm phiền"], "habit": ["Quen ra cửa hàng"]}
```
