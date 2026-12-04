---
type: regex
target: { source: 'file', path: 'specs/*/coverage.md' }
match: 'contains'
pattern: 'view:[\s\S]{0,80}state:\s*on'
---
