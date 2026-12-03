# Implementation Plan: Finolabs default palette and a small in-app brand

**Branch**: `007-brand-palette` (worked on `claude/sharp-ardinghelli-cf9934`) | **Date**: 2026-12-02 | **Spec**: [spec.md](spec.md)

## Summary

Replace the teal default with the Finolabs palette in `shared.css`: violet for the board view, mint for the tech view, tones folded into shades of that accent, status colours taken from the design system's warning, ink and destructive families. Add an optional brand colour to the ground rules, have `package` write it to `data.json` `theme` after any diagram-design profile, and make the renderer derive the missing shades and enforce WCAG AA on every brand colour.

## Technical Context

**Language/Version**: CSS and ES5 JavaScript in the export templates; Markdown instructions for skills and modules; Python 3.10 standard library for the development checks.
**Primary Dependencies**: none at runtime. Development: `scripts/build_templates.py`, `scripts/build_plugin.py`, node for `scripts/checks/render_harness.js`.
**Storage**: the user's workspace (`constitution.md` frontmatter, `exports/data.json`).
**Testing**: `scripts/checks/test_theme.py` (new: palette contrast, derivation, rejected input), `scripts/checks/test_templates.py` (renderer regressions), `scripts/checks/test_build.py` (built skills).
**Target Platform**: Claude Cowork first; Claude Code, Codex and Antigravity at parity.
**Constraints**: no runtime script (Principle V); every `theme` value is `#hex` or a plain font name; templates stay self-contained.

## Constitution Check

| Principle | Check |
|---|---|
| I. Guided interview | The brand question is optional, skippable, asked through the question tool in the user's language; a proposed colour is shown in plain words with its code and recorded only after the user picks it. Pass. |
| II. Clarify before packaging | Unchanged. |
| III. Lenses | Unchanged. |
| IV. Evidence over agreement | The colour read from a name or a logo is proposed and confirmed, never assumed. Pass. |
| V. Self-contained runtime | No script: `package` writes the colour as given; the template's renderer, already shipped, derives and checks contrast in the viewer's browser. Pass. |
| VI. Eval-proven behaviour | Contrast and derivation are checked in code (`test_theme.py`), failing first. Pass. |
| VII. Clean repository | Conflict: "no organization's brand". Resolved by amendment 1.6.0 (Finolabs' own default palette is the product's identity, not internal data). |
| VIII. Docs ship with behaviour | `docs/`, `help`'s map, README pair checked; constitution and package modules updated. Pass. |

## Design

### Palette (light / dark; print = light with white canvas and darker statuses)

Source: Finolabs design system, `packages/tokens/theme.css` (ramps `fn-violet`, `fn-mint`, `ink`, `warning`, `destructive`; product dark surfaces).

| Token | Board light | Board dark | Tech light | Tech dark |
|---|---|---|---|---|
| `--accent` | violet-700 #793CA5 | violet-300 #C9A8E5 | mint-700 #156B58 | mint #7FE2CE |
| `--accent-soft` | violet-100 #F0E1FD | lavender-100 dark #2A1E3A | mint-100 #D9F6EE | mint 16% on card #263537 |
| `--accent-2` (new) | violet-900 #4B1E73 | violet-500 #AB72D3 | mint-900 #084639 | mint-500 #50A995 |

| Token | Light | Dark | Print |
|---|---|---|---|
| `--ink` | ink-900 #0B0B17 | ink-50 #F7F7FB | ink-900 |
| `--ink-2` | ink-600 #3D3D55 | ink-200 #DCDCE8 | ink-600 |
| `--quiet` | ink-500 #5B5B79 (muted-foreground) | ink-300 #BCBCD0 (muted-foreground, dark) | ink-500 |
| `--canvas` | ink-100 #EEEEF5 | background #0A090F | #FFFFFF |
| `--surface` | #FFFFFF | card #15141A | #FFFFFF |
| `--tint` | ink-50 #F7F7FB | muted #1F1E24 | ink-50 |
| `--rule` | ink-200 #DCDCE8 | border #2C2B31 (white 10% on card) | ink-300 #BCBCD0 |
| `--mark` | ink-300 #BCBCD0 | ink-500 #5B5B79 | ink-400 #8B8BA6 |
| `--gap-ink` / `--gap-line` | warning-700 #835D16 / warning-300 #F0C57C | warning-300 #F0C57C / warning-800 #694A0F | warning-800 #694A0F / warning-400 #E2A53B |
| `--est-ink` / `--est-line` | ink-500 / ink-300 | ink-300 #BCBCD0 / ink-600 #3D3D55 | ink-600 / ink-400 |
| `--bad-ink` | destructive-800 #8B1E3B | destructive-300 #FDA3B4 | destructive-900 #71152E |
| `--risk-ink` / `-soft` / `-line` | destructive-700 #A92C4B / -50 #FFF3F6 / -200 #FFC6D1 | destructive-400 #F17A90 / #3A1E28 / -900 #71152E | destructive-800 / -50 / -200 |
| `--on-accent` | #FFFFFF | #0A090F | #FFFFFF |

The view picks its accent through `data-view="board"` or `data-view="tech"` on `<html>` in each template; `shared.css` holds both sets.

### Tones

| Class | Before | After |
|---|---|---|
| quad `positive` / heatmap `strong` / pill `strong` / bucket `must` | accent | accent (unchanged) |
| heatmap `medium` | tint | accent-soft mixed half with surface |
| bucket `should` | ink-2 | accent-2 |
| bucket `could` | gap-line (amber) | accent 40% on surface |
| bucket `wont` | risk-line, risk-soft, risk-ink label | mark, tint, quiet label |
| stacked and radar series (untoned, `neutral`, `accent`, `positive`) | ink-2, mark, gap-ink, risk-ink; radar third series amber | `--tone-1..5`, violet-500 to violet-950 in light and print (3.5 to 15.8:1 on the surface), violet-200 to violet-600 in dark (12.2 to 3.7:1); a lone series is the accent, 2 take steps 1 and 5, 3 take 1, 3, 5, 4 take 1, 2, 4, 5; radar adds a solid, dashed or dotted line and a circle, square or triangle; stacked segments of 0.5 units or more leave a gap of 0.25 units (at most a quarter of their height) at each end, smaller ones keep their whole fill |
| `warning`, `risk` tones | gap / risk | unchanged (status) |

### Brand path

1. `constitution` asks one optional question after its round (not counted in the four): the company's main colour. Name, `#hex` or logo; a proposal is confirmed before writing `brand: {color, said, font?}`.
2. `package` §6 writes `theme`: a diagram-design profile's colours and fonts with `source: diagram-design`; otherwise the ground-rules brand as `{light: {accent}, dark: {accent}, fonts?, source: constitution}`; otherwise no `theme`.
3. The renderer (`shared-core.js` `applyTheme`) validates each value, derives `accent_soft` and `accent_2` for a mode whose `accent` is given without them, and the five series tones for every given `accent`, and nudges each brand text colour in HSL lightness (darker in light mode, lighter in dark mode, 2% steps, at most 50 steps, then black or white) until it meets 4.5:1 against the mode's surface, tint and accent soft; it picks `--on-accent` (white or the dark canvas) that reaches 4.5:1 on both accent shades, nudging the accent further if neither does.

### Implementation path

The Spec Kit depth gate requires `speckit-tasks`: the change accepts new user input that reaches CSS (a `security-review-gate` trigger). `tasks.md` lists the order.

## Project Structure

```text
specs/007-brand-palette/        spec, plan, data-model, contracts/theme.md, tasks, quickstart, checklists
src/templates/exports/          shared.css, wave1.css, wave3.css, shared-core.js, *.tpl.html
templates/exports/              built views (scripts/build_templates.py)
templates/workspace/constitution.md
src/skills/constitution/SKILL.md, core/package.md, core/export-guidelines.md, core/companions.md
docs/, src/skills/help/situation-map.md
scripts/checks/test_theme.py    new
CLAUDE.md, .specify/memory/constitution.md
```

## Complexity Tracking

None.
