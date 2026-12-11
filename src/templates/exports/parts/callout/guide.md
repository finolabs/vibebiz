# Part guide: callout

Block `callout`. Every figure is an id from `numbers[]` (`ref`, a `*_ref` field, or `{{N-01}}` in text); never a typed value.

## Shape

- `text` (required): one sentence.
- `tone`: `risk` or `note`.
- `label`: a short heading; `icon`: an icon name.

## Variants

none

## Use when

A root cause, a guardrail or a warning that supports the slide's title, beside the hero (slide 2 root cause with `tone: "risk"` and `place: "hero"`; slide 3 guardrail). Writing rule Pyramid/SCQA can open a `focus-banner` slide with one.

## Fallback

No `text` is `bad-block`: leave the block out and show the gap. An entry the record leaves empty carries `gap: true` or `gap: "<field>"` and is listed in `gaps[]`.

## Example

```json
{"type": "callout", "tone": "risk", "label": "Nguyên nhân gốc", "text": "Khách không nhận được lời nhắc sau lần mua đầu."}
```
