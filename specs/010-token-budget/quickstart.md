# Quickstart: verify the token budget

Run from the repository root. Run each check below through the heavy-job lock (`heavy_run.py`, as the host notes name it), at load average 30 or less, one or two modules per command. Paid suite runs need Fio's yes.

## 1. Build and measure

```bash
python3 scripts/build_plugin.py --skills
```

```bash
python3 scripts/checks/test_budgets.py
```

Expected: every skill at or under its budget ([contracts/load-paths.md](contracts/load-paths.md)); the report lists words per skill next to the baseline of [baseline.md](baseline.md).

## 2. No rule lost

```bash
python3 scripts/checks/test_rule_trace.py
```

Expected: every removed line is found again or has a row in `rule-trace.md`; no `judgement` row is `removed` or `replaced`.

## 3. The command and the path without a shell

```bash
python3 scripts/checks/test_workspace_command.py
```

Expected: `toc`, `status`, `coverage` and `frontier` match the fixtures; a broken workspace makes the command exit non-zero with no partial write ([contracts/workspace-command.md](contracts/workspace-command.md)).

## 4. Cards and docs index

```bash
python3 scripts/checks/test_framework_map.py
```

```bash
python3 scripts/checks/test_docs_map.py
```

Expected: the "Selection" table and `docs/questions.md` match what the build generates.

## 5. Quality, per user story (paid, with Fio's yes)

Run the suites the story's files map to ([research.md](research.md) R-07), then all suites before merge. Expected: every suite at or above its threshold and its baseline pass rate (SC-008); the strategic checks unchanged (SC-008a).

## 6. Tokens (paid, once before and once after, with Fio's yes)

Run suite 8 on `9b6c009` and on the final tree; compare input tokens per session. Expected: −40 % or more (SC-009).

## 7. Without a shell

Run the fictional example from intake to a draft in a session with no shell (claude.ai chat or a harness with Bash denied). Expected: every step completes; the files match those of a session with a shell (SC-005).
