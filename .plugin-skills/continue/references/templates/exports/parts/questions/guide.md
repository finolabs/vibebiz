# Part guide: questions

Block `questions`. Every figure is an id from `numbers[]` (`ref`, a `*_ref` field, or `{{N-01}}` in text); never a typed value.

## Shape

- `items`: `{id, text, owner, blocking, due}`; `due` (`YYYY-MM-DD`) only with a recorded answer-by date.

## Variants

none

## Use when

The appendix and the tech `open-questions` section: every open question with its owner and whether it blocks. Show an owner written `user` as "chủ ý tưởng".

## Fallback

No question on file: the section is a gap. An entry the record leaves empty carries `gap: true` or `gap: "<field>"` and is listed in `gaps[]`.

## Example

```json
{"type": "questions", "items": [{"id": "Q-001", "text": "Ngân sách tin nhắn mỗi tháng?", "owner": "Giám đốc tài chính", "blocking": true, "due": "2026-02-28"}]}
```
