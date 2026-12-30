# Contract: Packaging guidance and the pack command

**Feature**: `009-template-redesign` | **Binds**: `core/package.md` §6–§7 and §11, `core/export-guidelines.md`, `src/templates/exports/parts/*/guide.md`, `parts/framework-map.json`, the reference command, the coverage check.

> **Since spec 013 (16/12/2026)**: the pack command no longer fills a `composition`, assembles a view or measures its fit: it fills the designed source of each page from `data.json` and checks it. `framework-map.json` and the part guides still say which block carries a framework's content, without a layout. The rest of this contract holds where `core/package.md` still says the same.

## Who does what (FR-031, FR-032)

| Step | Owner | Why |
| --- | --- | --- |
| Which frameworks apply, their order of argument | model (interview, spec 004) | strategic judgement |
| Story order, slide titles, messages, block content | model | strategic judgement |
| Challenge of weak claims, open questions with owners | model | strategic judgement |
| Optional fields `section`, `closing`, `name`, `publication`, `locator` | model, only from recorded answers | needs reading the record |
| Block type/form and `composition` for a recorded framework | pack command from `framework-map.json` | lookup |
| Assembly, fit measurement, package check | pack command | mechanical |

Without a shell the model does the lookup from the short map table and the part guides of the blocks its deck uses, and assembles with file tools (`core/package.md` §7 file-tool path).

## Loading (FR-030)

- Always: `SKILL.md`, the core of `package.md`, the shared part of `export-guidelines.md`.
- Per deck: `parts/<id>/guide.md` for each block the deck uses; nothing else under `parts/`.
- With a shell: the model reads the pack summary, not the map or guides, unless the summary reports a finding on that block.

## Pack command

`python3 <references>/templates/exports/pack.py --idea <folder> [--draft]`, or the §7 heredoc if Fio keeps it inline (research R2). Inputs: the idea folder. Writes: the views under `exports/` as §7 says. Output: the pack summary (data-model). It never invents content: a field the model left empty stays empty and shows as a gap.

## Coverage (FR-027a)

The check fails when a registered block key, layout, page or optional field has no case in this guidance (research R4).
