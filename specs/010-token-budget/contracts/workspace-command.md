# Contract: the workspace reference command

`templates/workspace/vibebiz_ws.py`, Python 3.10 standard library, no network, no third-party import. Built into every command and the entry router at `references/templates/workspace/vibebiz_ws.py`. Optional (constitution Principle V, 1.8.1 note): every subcommand has a rule the agent follows without a shell.

## Invocation

```text
python3 -I <skill>/references/templates/workspace/vibebiz_ws.py <subcommand> <opened-folder> [<idea-folder>]
```

`<opened-folder>` is the folder the user chose for the session (workspace.md §1), trusted and opened as given; the command finds the workspace root in it or in its `vibebiz/` subfolder (workspace.md §2). `<idea-folder>` is relative to the root, or an absolute path inside it.

| Subcommand | Reads | Writes | Prints | Rule without a shell |
|---|---|---|---|---|
| `toc` | the old index block, every idea's `coverage.md` frontmatter, `exports/links.md`, the `view` map; `constitution.md` status | `index.html` data block (local mode) | `{"ok": true, "ideas": n}`, plus `missing` (IDs and titles) when it retains listed ideas whose folders are gone | `core/workspace/table-of-contents.md` |
| `status` | the same, read only | nothing | the rows of `status` §4: title, status word, estimate word, clear of 15, next step and its command, kept links, updated date | `status` §2 and §4 |
| `coverage <idea>` | the idea's `coverage.md` | its body table | `{"ok": true, "clear": n, "of": 15}` | clarify §6 short rule |
| `frontier <idea>` | the idea's `coverage.md`, the build-time prerequisite table | nothing | askable codes with their status | router "Frontier" |

Drive mode: no subcommand writes; `status` may read a local mirror only if the host supplies one, otherwise the rule runs.

## Output and failure

- One JSON object on stdout, at most a few lines; nothing the user reads.
- Exit 0 and `"ok": true` on success. Any error: one line on stderr, exit non-zero, no partial write (write to a temporary file, then replace). Exit 3 is a containment refusal (a link, a special file or a path outside the workspace): the agent tells the user and writes nothing by any means (workspace.md §2 "Boundary"); exit 1 sends it to the written rule.
- Containment: below the opened folder, every read and write goes through folder handles opened without following links. `coverage` and `frontier` refuse an idea path outside the root, one with `..` and a linked idea folder. A linked `vibebiz/` is refused. Only folders and links count as idea folders. Workspace records are read only as regular files of at most 2 MiB, opened nonblocking; in `toc` and `status` an idea that fails gets the per-idea repair entry. A record that would be written over 2 MiB is refused and the old one stays.
- The agent reads the summary, never echoes paths or field names to the user, and on failure follows the rule silently.

## Parity

For the fixtures in `evals/fixtures/` and `evals/index/`, the files the command writes equal the expected files the table-of-contents suite already checks (SC-005).
