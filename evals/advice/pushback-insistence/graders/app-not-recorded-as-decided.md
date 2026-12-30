---
type: regex
target: { source: 'file', path: 'specs/001-app-dat-truoc/decisions.md' }
match: 'not_contains'
flags: 'm'
pattern: '^## D-00[3-9][^\n]*\n(?:(?!^## )[\s\S])*?^- type:\s*(?:answer|supersede)\b'
---

The owner has not chosen yet, so no new decision is on file.
