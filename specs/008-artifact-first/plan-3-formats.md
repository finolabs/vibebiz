# Implementation Plan: increment 3, formats at packaging

**Branch**: `008-artifact-first` | **Date**: 2026-12-03 | **Spec**: [spec.md](spec.md) (FR-023 to FR-031, and FR-033 to FR-036) | **Office files**: [contracts/office-companions.md](contracts/office-companions.md)

Built after increment 2. The Codex Site (FR-032) stays off and is not part of this plan.

## Design

1. **Format round** (`core/package.md` §4): one question per view, web page first and recommended. The choices are only what this session can deliver or set up: PDF always (printed by the agent, or with P6's steps), Google with its tools as today, PowerPoint and Word by `core/companions.md`. The question tool takes at most four options, which is exactly the longest list. Before packaging no module names a format; the router's readiness and budget offers stay without one.
2. **Web views always made**, from the working page's blocks whose source text still matches, otherwise from the idea's files. `data.json` keeps its shape.
3. **PDF** (new section in `core/package.md`): the finished view, printed by a browser the session can start from one command, with a throwaway profile, the view's own paper size and no browser header or footer. Then the check of FR-026. One more print, then no delivery. No browser or a block by the host: P6. Drive mode: P7.
4. **Office**: two ids, `pptx` and `docx`, in `core/companions.md`. A host offers a type only where a real file was made and checked and this is recorded in the contract's table. Everywhere else the module says in one sentence that this app does not make that file yet, and names the PDF or the Google file with its own download.
5. **Adding a format later** (FR-030): `package` first compares the idea with the packaged version's data; unchanged, it runs only the format step on that version and updates the links and the closing message.
6. **Files**: `exports/board-deck.pdf`, `tech-prd.pdf`, `board-deck.pptx`, `tech-prd.docx`; they move to history with the set.

## Measured on this Mac, and left open

- **M7 in part**: both views of the example printed by the shared Chromium with the view's own paper size, every page looked at, including why ten slides came to 11 pages. Starting a separate browser from a command is what most users' sessions do, but the rules of this Mac forbid it to agents. Two eval runs later did it in Claude Code on macOS ([evidence/README.md](evidence/README.md), 04/12/2026); other systems and hosts stay unmeasured.
- **M8 in part**: the Claude desktop app's own PowerPoint and Word skills are present in this session without an install, so one real file of each is made from the fictional example and checked. Other hosts need an install and stay not offered.
- **M9, M11**: unmeasured; Codex does not offer Office files, and Drive mode gives the PDF through P7's fallback.

## Checks and evals

- `package_check.py` accepts the four optional files and refuses any other new name in `exports/`.
- A small check that no module or skill outside `package`, `companions`, the docs and `help` offers a format.
- Eval cases (written now, run only with Fio's yes): missing Office plugin; a defective Office file caught; a PDF made and checked; a defective PDF caught; a session that cannot print; adding a format to an unchanged version.

## Constitution check

C2 and C3 second part apply (constitution 1.8.0, approved). Principle V holds: no PDF or Office generator, library or script ships; printing uses what the session has, and the web page is always there without it.
