# Contract: Slide frame, layouts and parts

**Feature**: `009-template-redesign` | **Binds**: `src/templates/exports/shared.css`, `parts/view-board`, every block part, `scripts/checks/test_templates.py`.

Extends `specs/008-artifact-first/contracts/template-parts.md`; part folders, manifest and assembly rules there are unchanged.

> **Since spec 013 (16/12/2026)**: the slide frame and the nine layouts are removed with the fixed deck. The shared rules below still bind the parts the working page draws; a designed deck follows `core/deck-design.md`.

## Frame (FR-001, FR-002)

| Slot | Top (px) | Type | Notes |
| --- | --- | --- | --- |
| Section label (optional) | 48 | 12/16 600 | only with `slide.section` |
| Title | 80 | 40/48 700, `--acc-ink` | |
| Message | 224 | 24/32 600 | in the body, next to its evidence (D3) |
| Content | 304–648 | per layout | |
| Footer | 672 | 12/16, one line | that slide's sources left, `n / total` right (D4) |

Left-aligned text starts on a 64 px major of the 8 px grid; centred, right-aligned, inline, baseline and SVG labels are exempt.

## Layouts (FR-011)

Nine values of `slide.composition`, columns on the 12-column grid: `hero-side` 8/4, `bento` 8/4 cells, `hero-full` 12 with message band, `top-kpi-strip` 12 with a 2–4 tile strip, `focus-banner` one large figure, `split-50` 6/6, `annotated`, `title-rail`, `statement` as their approved mocks (`.finolabs/mocks/v2-part2b/`).

## Shared rules

- Tokens only (FR-003); the palette's source line stays in `shared.css`.
- Gap: dashed ring, `--gap-ink`, no pill, no border (D5, FR-005).
- Estimate: hatched underline or swatch plus a footer key (FR-006).
- Charts: target dashed ink; bands `--mark-2`/`--mark`/`--rule`; accent only on data-marked items; bars fully rounded, bands rx 6; fills 8 px clear (FR-007).
- No icon chips, decorative numerals, non-sequence numbering or middle-dot meta strings; body weight 400 (FR-004).

## Parts

Each part matches its approved mock: 2a parts → `.finolabs/mocks/v2-part2a/`, part 1 parts → `.finolabs/mocks/v4-part1/` (including the six open points Fio accepted on 11/12), views and pages → `.finolabs/mocks/v2-part2b/`. A difference found in implementation is raised with Fio, not settled by either side.
