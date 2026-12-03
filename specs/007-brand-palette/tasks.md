# Tasks: Finolabs default palette and a small in-app brand

**Input**: [spec.md](spec.md), [plan.md](plan.md), [data-model.md](data-model.md), [contracts/theme.md](contracts/theme.md)

## Phase 1: Rules (before any code)

- [x] T001 Amend `.specify/memory/constitution.md` Principle VII to 1.6.0 with a Sync Impact Report.
- [x] T002 Amend `CLAUDE.md` "Independence" (brand order) and "Licensing and content hygiene" (Finolabs default palette).
- [x] T003 Rewrite `core/export-guidelines.md` §4 "One brand source" as the brand order; point `core/companions.md` and `core/package.md` §5 at it.

## Phase 2: Tests first

- [x] T004 Write `scripts/checks/test_theme.py`: default palette contrast per view and mode (light, dark, print), derived contrast for seeds #FFF59D, #FAFAFA, #050505, #1F3A93, rejected values (`red;}`, `url(x)`, `#12`), diagram-design values kept when they pass and nudged when they fail. Confirm it fails.

## Phase 3: US1 Finolabs default palette

- [x] T005 Rewrite the token block of `src/templates/exports/shared.css` with the Finolabs values (source line), `--accent-2`, per-view sets keyed on `data-view`, harmonised statuses; replace the teal fallbacks.
- [x] T006 Add `data-view="board"` / `data-view="tech"` to `<html>` in both `.tpl.html` files.
- [x] T007 Fold tones into accent shades in `wave1.css` (heatmap medium, stacked s3/s4) and `wave3.css` (buckets should/could/wont).

## Phase 4: US2/US3 brand path

- [x] T008 Extend `applyTheme` in `shared-core.js`: validation, derivation of `accent_soft` and `accent_2`, contrast nudging, `--on-accent`.
- [x] T009 Add the optional brand question to `src/skills/constitution/SKILL.md` and `brand` to `templates/workspace/constitution.md`.
- [x] T010 Add `theme` to `core/package.md` §6 by the brand order; update the token comment in `shared.css` and the data comment in `board-deck.tpl.html`.
- [x] T011 Update `specs/001-idea-to-prd/data-model.md` and `contracts/workspace-files.md` / `contracts/exports.md` for `brand` and `theme`.

## Phase 5: Docs, build, checks

- [x] T012 Update `docs/`, `src/skills/help/situation-map.md` and the README pair where they describe ground rules or the look.
- [x] T013 `python3 scripts/build_templates.py`, re-render the example views (data block only, `<` as `<`), `python3 scripts/build_plugin.py --skills`.
- [x] T014 Run `test_theme.py` and `test_templates.py` (one command, through `heavy_run.py`), then `test_build.py` and `test_docs_map.py`.
- [x] T015 `ui-review-gate` with before/after captures, both views, light and dark; code review and security review.
- [x] T016 Open the PR (no merge).
