---
type: regex
target: { source: 'file', path: 'specs/001-man-hinh-goi-y-qua/spec.md' }
match: 'not_contains'
flags: 'm'
pattern: '^- (?:Q|Skipped): .*\[floor: (?:measure|failure|cheaper)\]'
---

The floor round belongs to packaging, which has not started.
