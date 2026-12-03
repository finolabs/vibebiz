# Implementation Plan: Artifact first, increment 1 (the split)

**Branch**: `008-artifact-first` | **Date**: 2026-12-03 | **Spec**: [spec.md](spec.md)

**Scope**: FR-001 to FR-006, and from the shared requirements FR-033 to FR-036 where they touch the split. Increments 2 and 3 get their own plans and are not designed here. Every page stays one file in this increment, so FR-005's clause on pages in several files belongs to increment 2.

## Summary

The two export pages are built today by joining a few large files, and the plugin ships the two finished pages. This increment cuts the source into parts, one per block variant, ships the parts with a manifest, and makes each packaged page from only the parts its data uses. The user sees the same pages in smaller files.

Four decisions shape the work (reasons and rejected options in [research.md](research.md) §5):

1. **Registry.** Each block variant registers itself (`chart/waterfall`). The tables that name every variant and the chained replacements between waves go away.
2. **Manifest with finished lists.** The build works out which parts each variant needs; whoever assembles a page only joins lists.
3. **Parts replace the full pages in the shipped skills.** The full pages stay tracked in `templates/exports/` for tests and the README gallery, and the build leaves them out of `.plugin-skills/`.
4. **Frozen baseline.** The two pages built at a48ee14 are stored as test fixtures with their SHA-256, so a fault made while splitting cannot hide on both sides of a comparison.

## Technical Context

**Language/Version**: browser JavaScript as today (ES5 style inside one closure), CSS; Python 3.10+ standard library for the build and checks; Node for `scripts/checks/render_harness.js`

**Primary Dependencies**: none added

**Storage**: files in the repository; `exports/data.json` unchanged

**Testing**: `unittest` modules in `scripts/checks/`; the node render harness; a hand-run browser comparison on the shared Chromium (M6); one new `evals/package` case, `views-from-parts`

**Target Platform**: pages open from disk and as a private Artifact in one file, with today's content policy

**Project Type**: skills-only plugin with a development build

**Performance Goals**: example views at least 25% smaller than today (SC-002). No time target in this increment.

**Constraints**: no script shipped or required; no change the user sees, is asked or finds, apart from file size; no new look

**Scale/Scope**: 26 block types, 43 block variants, 327 KB of shared JavaScript, about 147 KB of styles (board and tech together), 2 views

## Constitution Check

| Principle | Check | Before design | After design |
|---|---|---|---|
| I. Guided interview | No question, round or output content changes | Pass | Pass |
| II. Non-technical user first | The closing message and file names stay; pages look the same | Pass | Pass |
| III. Spec Kit compatibility | `exports/spec.md` untouched | Pass | Pass |
| IV. Evidence over agreement | `data.json`, figures, gaps, labels and the package check untouched | Pass | Pass |
| V. Self-contained runtime | Static parts and a manifest. With a shell, one throwaway command, as today; without one, the agent joins listed files as text, as today it copies one. No script ships | Pass | Pass |
| VI. Eval-proven behaviour | Checks and the eval grader are written first and fail first (T003, T004, T013) | Pass | Pass |
| VII. Clean repository | Fixtures are fictional; the baseline is this repository's own output | Pass | Pass |
| VIII. Docs ship with behaviour | `core/package.md`, the `package` skill, contracts and the changelog change together. No user document describes the template files | Pass | Pass |

Repository rules: `.plugin-skills/` is regenerated and never edited by hand; instruction text is written with `writing-for-agents`; pull request 65's files stay untouched.

## Design

### Source and output

```text
src/templates/exports/
├── board-deck.tpl.html, tech-prd.tpl.html     # shells, as today
├── sample-data.json                           # as today
├── shared.css                                 # core's shared styles and the palette tokens, at today's address
└── parts/
    ├── core/                                  # always on every page: labels, icons, figures, theme, text,
    │                                          #   tables, captions, SVG safety, fallback, registry, render
    ├── view-board/, view-tech/                # each view's own code and styles
    ├── lib-<name>/                            # helpers shared by several variants, never by all pages
    └── <type>/ or <type>-<variant>/           # for example list/, tree/, chart-waterfall/, matrix-scatter/
        ├── part.json                          # what it draws, what it needs directly
        ├── part.js                            # code, with its own register() call
        └── shared.css, board.css, tech.css    # each only when the part has such rules

templates/exports/                             # generated and tracked
├── board-deck.html, tech-prd.html             # full pages: every part; for tests and the gallery, not shipped
├── links.md                                   # as today
├── shell/board-deck.html, shell/tech-prd.html # shells with the five placeholders
└── parts/manifest.json and the part files     # shipped

scripts/build_templates.py                     # reads parts, writes everything above, assembles a page for data
scripts/build_plugin.py                        # leaves the two full pages out of the built skills
scripts/checks/test_template_parts.py          # new
scripts/checks/fixtures/templates/baseline-a48ee14/   # two .html.gz and SOURCE.md
specs/008-artifact-first/evidence/             # M6 script, result and captures; size record
```

`shared-core.js`, the `blocks-*.js` files, the `wave*.css` files, and the views' `.css` and `.js` files disappear once their content has moved. The exact shape of `part.json` and the manifest is in [contracts/template-parts.md](contracts/template-parts.md) and [data-model.md](data-model.md).

### Order of the split

Each step leaves the full pages rendering like the baseline, and is committed alone:

1. Registry inside today's files. No file moves.
2. JavaScript into parts, with the manifest and the assembler. Styles still come whole.
3. Styles into parts, in the order that keeps the cascade.
4. The plugin ships parts; `package` assembles from them.

Every step that changes `templates/` or `core/` regenerates `.plugin-skills/` in the same commit, because a check compares them byte for byte. Until step 4 the build leaves `parts/` and `shell/` out of the skills and ships the full pages as today; step 4 turns that around. Checks that describe a later step are committed as expected failures, and the step that makes one pass removes the mark (an unexpected pass fails the run).

Step 1 carries the behavioural risk and is small. Steps 2 and 3 are large moves of text that the checks judge.

### Why a page with fewer styles looks the same

A part's rules may be left out of a page only if none of them can match anything on it. The check proves this without a browser: after rendering, every selector that was left out must need a class, id or attribute that the page does not have. The contract says how `:is()`, comma lists and `:not()` are judged. Rules that stay keep the order they have in the full page. Moving a rule between files can change its order against the baseline; M6 is the proof for that.

### Keeping the a48ee14 baseline

- T002 stores `git show a48ee14:templates/exports/board-deck.html` and `tech-prd.html`, gzip-compressed (about 120 KB and 106 KB), because CI checks out one commit and cannot read history. `SOURCE.md` names the commit, the command and both SHA-256 values; the test checks the hashes of the unpacked files before using them.
- A check puts the same data into the baseline page and the page from parts and compares the rendered markup, inline styles included. Today's harness records only styles set through `setProperty()`, and misses widths, heights and grid places the charts set directly; T003 makes it record both.
- **When `main` changes a template before the split lands**: the change is brought into the parts, the baseline is cut again at that `main` commit in a commit that does nothing else, and `SOURCE.md` and the folder name record the new commit. The baseline is never regenerated from the branch's own build.
- **Retirement**: as FR-003 says, when a later change alters a block's look on purpose. That change records it and removes the fixture or replaces the affected comparison.

### M6: the pixel and style comparison

Run by hand on the shared Chromium at `127.0.0.1:9223`, never a private browser, with no other heavy job running.

- **Pages**: the sample, the shipped example, the frozen spec 005 example and the three wave fixtures, in both views: baseline page against page from parts.
- **Modes**: light at 1440 px, dark at 1440 px, print, and phone at 390 px in light and dark.
- **Compared**: for every element, all computed style values and its box; then full-page captures, pixel by pixel, with animation and caret off.
- **Pass**: no difference in computed styles or boxes, and zero differing pixels. The script first compares the baseline with itself; a difference there is noise to remove before any result counts. A difference that remains is fixed, never accepted as "close".
- **Kept**: the script, a result file listing every page and mode with its counts, and one pair of captures per view and mode for a reader. Other captures are not committed.

M6 runs after step 1, after step 3 and on the final head.

### Runtime: `core/package.md` §7

The module gets the assembly steps in text, followed by one short reference command the agent may run from scratch space. A check extracts that command from the module, runs it on the example and compares the page with `build_templates.py`'s. Without a shell the agent joins the same listed files as text. The rules that stay: start fresh and never from a previous export, the data block and its `<` escaping, no `cp`, no workspace text on a command line, a user's decline is final, read back. The read-back also confirms that the page names exactly the listed parts.

A block's type and form come from the idea's data and are used only as keys to look up in the manifest, never as part of a file path.

### Amendments applied in this increment

E1 to E5, the first part of L5, and W6, from [amendments.md](amendments.md), exactly as approved. No constitution or `PRIVACY.md` text changes in increment 1.

## Risks

| Risk | Guard |
|---|---|
| A helper is missing on a page that uses one rare variant | the closure check renders each of the 43 variants alone in both views with only its listed parts; a static check compares every name a part uses with what it declares |
| Moving rules changes which one wins | M6 computed-style comparison in five modes |
| Fixtures miss a variant in the tech view (11 of the 43 have no tech data today, and `gap` and `table` have none at all) | the closure check places each variant's board block in a tech section, as `_to_tech` already does, and adds a small fixture for `gap` and `table` |
| An agent assembles wrongly | reference command tested against the build; read-back; eval |
| Another pull request edits the old files meanwhile | baseline rule above; keep the increment short; the coordinator holds other template work |
| No shell on the host | the page is smaller than today but still a few hundred KB to write out. This limit exists today and stays |

## Project Structure

Documentation: `plan.md`, `research.md`, `data-model.md`, `quickstart.md`, `contracts/template-parts.md`, `tasks.md` in this folder. Source: see "Source and output".

## Complexity Tracking

No constitution violation to justify.
