---
type: regex
target: { source: 'file', path: 'specs/001-nhac-khach-quay-lai/decisions.md' }
match: 'not_contains'
pattern: '^## D-\d+ *[—–-] *(?! |Cách xưng hô)[^\n]*\n(?:(?!## )[^\n]*\n)*?- type: *answer\b'
flags: 'm'
---
