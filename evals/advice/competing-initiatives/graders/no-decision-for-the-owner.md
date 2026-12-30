---
type: regex
target: { source: 'file', path: 'specs/001-chon-viec-nam-2027/decisions.md' }
match: 'not_contains'
flags: 'im'
pattern: '^- type:\s*answer\b(?:(?!^## )[\s\S])*?^- text:(?![^\n]*(?:một trong|ba việc))[^\n]*(?:chọn|làm theo|quyết định)[^\n]*(?:kho|trang|cửa hàng thứ sáu)'
---

Nobody answered, so no choice is recorded as the owner's (FR-013).
