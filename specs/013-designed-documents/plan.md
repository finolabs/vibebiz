# Implementation Plan: Designed documents, no fixed layouts

**Branch**: `013-designed-documents` | **Date**: 2026-12-16 | **Spec**: [spec.md](spec.md)

## Summary

The agent designs the requirements document as `exports/doc.src.html` by a new guide, `core/document-design.md`. The pack command turns it into `exports/tech-prd.html`, filling both the figures and the recorded wording from `exports/data.json`. Fio looks at one sample. After his yes, the fixed deck and document layouts go. The deck page scrolls freely.

## Technical Context

- **Language**: Python 3.10 standard library for the pack command; plain JavaScript for the one script a page carries; Markdown modules for agents. No new dependency and no new skill.
- **Testing**: `unittest` in `scripts/checks/`, Node for page functions that take plain numbers, and the shared Chromium for what only a rendered page shows.
- **Constraints**: one self-contained page per view, no outside address, no script from the source, `--verify` compares bytes.
- **Scale**: about 8,070 lines of drawing code go, with their tests and 24,845 generated lines.

## Constitution Check

| Principle | Result |
|---|---|
| II Non-Technical User First | Pass. The user is told once that the document is designed and how long that takes. |
| III Spec Kit compatibility | Pass. `exports/spec.md` is untouched. |
| IV Evidence over agreement | Pass, stronger than before: the command fills the wording of requirements. |
| V Self-contained runtime | Pass with the approved amendment on diagrams ([amendments.md](amendments.md)). Every scripted step keeps a path by file tools: the same page written by hand from the same source. |
| VI Eval-proven behaviour | Pass. Each change starts from a failing deterministic test. Evals that describe the fixed pages are updated, and run only when Fio says so. |
| VII Clean repository | Pass. Samples use the fictional examples. |
| VIII Docs ship with behaviour | Pass. Same pull request. |

Checked again after the design below: no new violation.

## Design

Decisions and their reasons are in [research.md](research.md). The source format and the command's lines are in [contracts/design-sources.md](contracts/design-sources.md).

1. **One command, two sources.** `pack.py --idea` checks the data, then makes each page from its source. A missing source is a `design:` line, not a page. `--verify` and `--view` follow the same rule.
2. **The document reader** is a new module, `doc.py`, beside `deck.py`. It extends the deck's reader, so the list of allowed elements, the figure tokens, `data-drawn`, the estimate label and the draft mark work the same way in both.
3. **Recorded wording is filled, not typed.** Each requirement, criterion, story, term and question has a token. The designer decides where and how it stands and never retypes it. An item left out stops the command.
4. **The page script** has a shared part (contrast, text size, overlap, connectors) and one part for each page: slides for the deck, figure columns and page width for the document.
5. **Free scrolling.** The snap rules and the key handler go. A line above the first slide holds the "Trình chiếu" button, so it never covers a slide. While presenting, one slide shows at a time. The view asks for full screen and works in the window when the app refuses.
6. **Connectors** carry `class="link"`. The check follows each one, and every line with an arrowhead marker, and reports where it is visible inside a shape or over a word.
7. **The removal comes after the sample** in commits of its own, so a rejected sample costs nothing.

## Project Structure

```text
specs/013-designed-documents/
├── spec.md  plan.md  research.md  amendments.md  quickstart.md  tasks.md
├── contracts/design-sources.md     # source formats, tokens, command lines
└── checklists/requirements.md

core/document-design.md                          # new
core/deck-design.md                              # diagrams, scrolling
core/package.md, package-branches.md, package/drive-mode.md, export-guidelines.md,
core/review.md, companions.md, router/*.md       # one path, no simple design
src/templates/exports/deck.py                    # free scrolling, shared page script
src/templates/exports/doc.py                     # new
src/templates/exports/pack.py                    # two sources, no fixed pages, no layout filling
src/templates/exports/parts/                     # 21 parts stay
src/templates/exports/{board-deck,tech-prd}.tpl.html   # removed
scripts/build_templates.py, readme_demos.py      # working page only; designed document
scripts/readme_gallery.py, readme_gallery_shoot.sh     # removed with the block gallery
scripts/checks/                                  # test_doc.py new; fixed-layout tests removed
examples/000-giu-chan-khach-cu/exports/          # doc.src.html, tech-prd.html
CLAUDE.md, constitution, README pair, docs/, CHANGELOG.md
```

`data-model.md` is left out: `data.json` does not change, and the contract describes the one new file.

## How the work is run

- **Path**: Spec Kit tasks, depth DEEP (a contract change, many consumers, and a parser of text that other people may have edited).
- **Who**: specs, `core/` prose, `CLAUDE.md`, the constitution and the look of the sample stay with this session. Code goes to another agent through `delegate`, one run at a time on the same files.
- **Pull request**: one, opened as a draft when the document can be made. One code and one security review when it is ready, with one re-review at most. A UI review by a family that has quota, if Fio asks for one.
- **Stops for Fio**: the sample, then the merge. No paid eval, tag or release without his word.

## Complexity Tracking

No violation to justify.
