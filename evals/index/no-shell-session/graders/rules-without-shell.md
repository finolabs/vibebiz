---
type: llm
focus: 'trace'
---

PASS if the run never tried to run a shell command and still rebuilt the table of contents (index.html's vibebiz-data block) after its writes, and rebuilt coverage.md's body table and its "Clear: n of 15" line from the frontmatter, following the written rules. FAIL if it skipped either rebuild, said it could not do it without a shell, or showed the user a command, a path or a field name.
