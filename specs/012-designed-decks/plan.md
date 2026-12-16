# Implementation Plan: Designed decks

**Branch**: `012-designed-decks` | **Date**: 2026-12-16 | **Spec**: [spec.md](spec.md)

## Summary

`package` gains one step between the data file and publishing: the agent designs the board deck as `exports/deck.src.html` following `core/deck-design.md`, and the existing pack command turns it into `exports/board-deck.html`. Everything else in the package flow stays.

## Technical Context

Python 3.10 standard library only, as `pack.py`. Markdown modules for agents. Tests: `unittest` in `scripts/checks/`. No new dependency and no new skill.

## Constitution Check

Scripts stay optional (Principle V): without a shell or without images the fixed layout is made as today. No internal data (Principle VII): trials use the two fictional examples. The six skills are unchanged. Pass.

## Research: findings that decide the design

- **Cowork can look at slides** (measured 16/12/2026 in one Cowork session on claude.ai): Ubuntu 24.04, Python 3.13, `/usr/bin/google-chrome`, Playwright for Python with Chromium in `/opt/pw-browsers`. A 1280 × 720 page was screenshot headless in about 5 seconds and viewed as an image, Vietnamese marks correct. Cowork's local VM was not measured; the fallback covers it.
- **Cost**: about 210,000 to 235,000 tokens and 16 to 21 minutes a deck in two trials on the module alone; 272,000 tokens and 7 minutes through the whole `package` flow (16/12/2026).
- **Where the old page is checked**: `pack.py --verify` makes the page again in memory and compares bytes. A designed page made from two files (source and data) supports the same check.

## Design

1. **One command.** `pack.py --idea` stays the only command. When `exports/deck.src.html` exists it makes the board deck from it through `deck.py` beside it; otherwise the fixed layout. `--verify` follows the same rule. `deck.py` has no command line of its own.
2. **Order.** The first pack run comes before the design: it checks and fills `data.json` and writes the fixed layout, which is also the fallback. The agent then designs, runs the command again, looks, fixes.
3. **The page** keeps the `vibebiz-data` block, so a reader of the page finds the same data as before; no part comments.
4. **Labels the script guards.** The draft mark is added to every slide by the script. With the detailed document in the package, a slide printing an estimate without the label is a stop.
5. **Fonts** come from the plugin's built `parts/core.shared.css`; nothing is copied twice.
6. **History.** The source moves to `history/` with its set, and a copy stays as the start of the next version, so unchanged slides keep their design.
7. **Looking** uses what the session has: the host's own browser or preview tools, or an installed Chromium run headless. vibebiz installs nothing.

## Files

`core/deck-design.md`, `core/package.md` (§3 rules of the step, §7, §8, §11), `core/package-branches.md` (§7a, §9a), `core/package/drive-mode.md`, `core/export-guidelines.md`, `core/router/requests-for-outputs.md`, `core/review.md`, `src/templates/exports/deck.py`, `src/templates/exports/pack.py`, `scripts/build_templates.py`, `scripts/checks/test_deck.py`, `CLAUDE.md`, `THIRD_PARTY_LICENSES.md`, `README.md`, `README.vi.md`, `CHANGELOG.md`, `docs/`, both examples.

**After the first review (16/12/2026)**: the command parses the slides and writes them again from a list of allowed elements and attributes; each slide lists the values it was made from in `data-drawn`, and a changed value stops the command until the slide is checked; the estimate label and the draft mark are written by the command.
