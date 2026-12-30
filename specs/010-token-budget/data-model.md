# Data model: Token budget

Development-side entities. The user's workspace files do not change (FR-018).

## Load path

One skill on one branch: the files the agent opens, in order.

| Field | Meaning |
|---|---|
| `skill` | `idea`, `continue`, `status`, `package`, `constitution`, `help`, `vibebiz` |
| `branch` | `typical` (local folder, person present) or a branch name from FR-001 |
| `always` | files every path of the skill opens (the `SKILL.md` and its main modules) |
| `per_round` | files a two-category interview round adds (`idea`, `continue` only) |
| `words` | counted as in baseline.md (`len(text.split())` of the built file) |

Rule: `typical.always` contains every file a step of the skill loads unconditionally (R-05 second check).

## Budget

| Skill or item | Always-loaded words | Source |
|---|---:|---|
| `idea` | ≤ 19,500 | SC-001 |
| `continue` | ≤ 18,000 | SC-001 |
| `status` | ≤ 4,000 | SC-001 |
| `package` (no export path) | ≤ 25,000 | SC-001 |
| `constitution` | ≤ 6,500 | SC-001 |
| `help` (one question) | ≤ 4,500 | SC-001 |
| first `idea` session, three rounds | ≤ 30,000 (≤ 46,000 before 009's guides) | SC-002 |
| one two-category round | ≤ 4,000 new | SC-003 |
| all skill descriptions | ≤ 420 | SC-006 |
| all `SKILL.md` files | ≤ 6,300 | FR-021 |

## Branch reference

A file `core/<module>/<branch>.md` holding one branch's rules, whole.

| Field | Meaning |
|---|---|
| `module` | the main module that points to it |
| `trigger` | the words of the pointer: what in the session makes the agent open it |
| `kind` | `judgement` or `mechanical` (FR-015a) |

Rule: exactly one pointer in its main module; no other file restates its rules.

## Card index row

One row of the generated "Selection" table in `packs/framework-index.md`: `id`, `lens`, `fills`, `needs`, `instead_of`, `feeds`, `fed_by` (with `passes`), `when` (one line), `when_not` (one line). Generated from the card; never edited by hand.

## Rule trace entry

One row of `rule-trace.md`.

| Field | Values |
|---|---|
| `old` | file and line at `9b6c009` |
| `rule` | a few words |
| `disposition` | `kept`, `moved`, `merged`, `replaced`, `removed` |
| `new` | new file and section (moved, merged), command and its no-shell rule (replaced), or the reason (removed: duplicate of owner, no-op) |
| `kind` | `judgement` or `mechanical` |
| `covered_by` | suite number or check name, or `uncovered` |

Rule: a `judgement` entry is never `removed` or `replaced` (FR-015).

## Command result

What `vibebiz_ws.py` prints (contracts/workspace-command.md): `ok` (true or false), the subcommand, the files it wrote, and its payload (rows, counts, codes). On `ok: false` the agent follows the rule and says nothing to the user about it.
