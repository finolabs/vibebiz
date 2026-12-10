# Rule trace: Token budget

Every rule-bearing line removed, moved, merged or replaced by spec 010, against the baseline commit `9b6c009` (FR-016, SC-007). Fields as data-model.md "Rule trace entry". `scripts/checks/test_rule_trace.py` reads this table.

**Rule**: a `judgement` entry is never `removed` or `replaced` (FR-015). A cut whose class is unclear is `judgement` (FR-015a).

- `old`: file and line, or file and section, at `9b6c009`. A section reference (`core/x.md §4`) covers every line of that section.
- `disposition`: `kept`, `moved`, `merged`, `replaced`, `removed`.
- `new`: new file and section (moved, merged); command and its no-shell rule (replaced); the reason (removed: `duplicate of <owner>` or `no-op`).
- `covered_by`: suite number or check name, or `uncovered`.

| old | rule | disposition | new | kind | covered_by |
|---|---|---|---|---|---|
| core/ask-protocol.md:185-198 | T007: the "Clarifications / Session 2026-11-12" block is the write-back sample of the §11 worked example (inside its code fence), not a stray spec fragment; it moves with §11 | moved | core/examples/ask-protocol.md (with §11, T011) | judgement | 2 |
