# Implementation Plan: Template redesign

**Branch**: `009-template-redesign` | **Date**: 2026-12-11 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `specs/009-template-redesign/spec.md` (approved 2026-12-10; User Stories 8–9, FR-027a, FR-031 and FR-032 approved 2026-12-11)

## Summary

Carry the design Fio approved in the C8 mock review (parts 1, 2a, 2b) into `src/templates/exports/`. Make sure users' agents produce it: framework map, guidance for the optional fields, and part guides. Spend the user's tokens only on strategic judgement: the model writes frameworks, story, titles, messages and content, and code does lookups, assembly, fit and checks ([research R1](research.md)). Four internal stages on one branch, then one pull request with one review round and one test pass (Fio, 2026-12-11); a PATCH release follows the merge.

## Technical Context

**Language/Version**: HTML, CSS and plain JavaScript templates (one closure per page); Python 3.10 standard library for build, checks and the reference command
**Primary Dependencies**: none at runtime; maintainer-only `pyftsubset` for font subsetting
**Storage**: the user's workspace files (`exports/data.json`, the views); Drive mode unchanged
**Testing**: `scripts/checks/test_*.py` through `heavy_run.py`; renders in the shared Chromium; eval suites (spec Appendix I) for SC-012
**Target Platform**: Claude Cowork (primary), Claude Code, Codex and Antigravity; the views open in any modern browser and print to PDF
**Project Type**: skills-only agent plugin with fixed-layout export templates
**Performance Goals**: packaging tokens ≤ half of the stage-2 baseline with a shell (SC-010); export-path guidance ≤ 5,236 words always loaded (half of 10,471, SC-009)
**Constraints**: Principle V (no required script or shell); no network fonts (CSP `font-src data:`); tokens only; grid-8; no internal data in the repository
**Scale/Scope**: 43 block parts, 3 views, 9 layouts, 41 framework map entries, 5 optional fields

## Constitution Check

| Principle | Check | Status |
| --- | --- | --- |
| I. Guided Interview, Not Theory | Frameworks still lead; the map only draws what the interview applied; FR-032 keeps every judgement step with the model | pass |
| II. Non-Technical User First | No new choice for the user; layouts and blocks are picked from the map | pass |
| III. Spec Kit Compatibility | Snapshot and its headings unchanged; tech view's last page points to it | pass |
| IV. Evidence Over Agreement | Challenge and open questions with owners stay model steps (FR-032, SC-012) | pass |
| V. Self-Contained Runtime | No required script; the file-tool path stays. `pack.py` ships as an optional script with a no-shell path; constitution PATCH note (R2, settled 2026-12-11) | pass with amendment |
| VI. Eval-Proven Behavior | SC-008, SC-010, SC-012 checked on evals before release | pass |
| VII. Clean Repository | Mocks stay local; fonts are OFL with notices; demo data fictional | pass |
| VIII. Docs Ship With Behavior | Stage 4 updates README pair, `docs/`, example, contracts | pass |

Re-checked after Phase 1: pass; R2 settled with a constitution PATCH note.

## Project Structure

### Documentation (this feature)

```text
specs/009-template-redesign/
├── spec.md, plan.md, research.md, data-model.md, quickstart.md
├── contracts/
│   ├── frame-and-parts.md
│   └── packaging-guidance.md
├── checklists/requirements.md
└── tasks.md            (speckit-tasks)
```

### Source Code (repository root)

```text
src/templates/exports/
├── shared.css                  frame tokens, gap, estimate, fonts (data: URLs)
├── board-deck.tpl.html, tech-prd.tpl.html, working-page.tpl.html
└── parts/
    ├── <block>/part.js, part.json, *.css, guide.md (new)
    ├── framework-map.json (new)
    └── view-board, view-tech, view-working
templates/exports/              built, tracked; pack.py if R2 is approved
core/package.md                 §6 optional fields, §7 pack command, §11 checks
core/export-guidelines.md       shared rules + short map table; per-part detail moves to guides
scripts/build_templates.py      copies guides and the map; coverage hook
scripts/checks/                 coverage check (new), grid/footer check, tests
specs/001-idea-to-prd/contracts/exports.md, data-model.md   five fields (stage 4)
assets/fonts/                   OFL font sources and licences (stage 3)
README.md, README.vi.md, docs/, examples/   stage 4
```

**Structure Decision**: Keep the spec 008 parts layout; add `guide.md` per block and one map file. No new top-level folder except `assets/fonts/`.

## Stages (one branch, one pull request)

| Stage | Content | Stories |
| --- | --- | --- |
| 1 | Frame, tokens, grid-8, footer, gap and estimate forms, anti-slop removals, fix local `style.md` lines 51 and 71 | US1 |
| 2 | Nine layouts, cover and closing, strip dedupe, 2a and part 1 parts, framework map, optional-field guidance, part guides, pack command, coverage check | US2, US7 (shape), US8, US9 |
| 3 | Tech view (Vietnamese labels, table grammar, last page), working page (nav from 6, next step, unknown status), embedded fonts | US3, US4, US5 |
| 4 | Contract and data model text, README pair gallery, `docs/`, example, release review | US6, US7 (docs) |

Each stage ends in atomic commits and a build with `--check`; no pull request, review round or full test pass per stage. At the end: one pull request, the quickstart scenarios once, code, security and `ui-review-gate` reviews once; merge only on Fio's yes, then a PATCH release.

## Decisions settled

1. **R2** (Fio, 2026-12-11, "Ship pack.py"): the reference command ships as `templates/exports/pack.py`; the no-shell file-tool path stays; the constitution gets a PATCH note under Principle V that an optional shipped script with a no-shell path is allowed.
2. **R5** (Fio, 2026-12-11, "Cho tải"): download the OFL releases of Be Vietnam Pro and IBM Plex Sans from their official GitHub repositories into `assets/fonts/` with their licences.

## Size budget (SC-006, T043)

Measured on 2026-12-11 before and after the fonts were embedded (`templates/exports/pack.py` on the shipped example; full pages hold every part and `sample-data.json`).

| Page | Before fonts | With fonts | Budget |
| --- | --- | --- | --- |
| Embedded fonts, four faces (in every view) | 0 | 112,849 bytes | ≤ 120,000 bytes |
| Example board deck, packed | 393,547 | 506,396 | ≤ 531,794 (research.md baseline) |
| Example tech view, packed | 330,422 | 443,271 | ≤ 472,287 (research.md baseline) |
| Full board deck, `templates/exports/board-deck.html` | 631,334 | 744,183 | not a user page; recorded only |
| Full tech view, `templates/exports/tech-prd.html` | 517,288 | 630,137 | not a user page; recorded only |

- The subsets are WOFF (zlib): the maintainer's `pyftsubset` Python has no `brotli` module, so WOFF2 was not available. `--fonts` writes WOFF2 once `brotli` is installed there, which only shrinks the block.
- The spec 008 size gate (a page at least 25% smaller than its baseline) measures the page without the font block: the fonts are a fixed asset the baseline never had, held to the budget above instead. `test_template_parts.py` (`Size`, `EmbeddedFonts`) checks both.

## Complexity Tracking

None: no principle violated; R2 is recorded above as a decision, not a violation.
