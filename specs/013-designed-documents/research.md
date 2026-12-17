# Research: Designed documents

**Date**: 2026-12-16 | **Spec**: [spec.md](spec.md)

## R1. Keeping the recorded wording

- **Decision**: tokens that the command fills. `{{FR-001}}` prints the requirement's recorded text with its figures. Stories and terms have no id in the data, so the command numbers them in order (`{{US-1.title}}`, `{{T-2.meaning}}`) and lists the tokens when it finds no source.
- **Rationale**: the wording cannot drift, a missing item is found by its token, and the designer spends no output on retyping.
- **Alternative**: typed text compared with the data. Rejected: each small difference is another round, and long documents are typed twice.

## R2. Text that is not a requirement

- **Decision**: paragraphs, charts and copies of board blocks are composed freely from the data, under the rule that no fact is added. Figures in them are tokens.
- **Rationale**: this is where the document is designed. A copied chart may become another form with the same figures.

## R3. Printing on A4

- **Measured 16/12/2026** in the shared Chromium (version 156) with a 70-row table: `@page` margin boxes print a running "Bản nháp" and a page number on each sheet, and a table's heading row repeats. `target-counter()` printed no page number in the contents list.
- **Decision**: the command writes the sheet size, margins, page numbers and the running draft mark. The contents list has links and no page numbers.
- **Not measured**: the Chrome in Cowork. The PDF check in `core/package-branches.md` §9a looks at every sheet and finds a missing mark.

## R4. Finding a connector that crosses something

- **Decision**: the guide asks for `class="link"` on every connector. The check also follows any line with an arrowhead marker. It samples points along each one and reports a point that is visible more than 3 px inside a shape that does not hold the whole line, or over a word. A line hidden under an opaque shape or label is not reported.
- **Rationale**: it needs no list of which shapes a line joins, and it catches an arrow that ends in the middle of a diamond.
- **Alternative**: every stroked open path. Rejected: axes, target lines and chart lines cross bars on purpose.
- **Limit**: a hand-drawn arrow with neither the class nor a marker is missed. The self-review question covers it.

## R5. Presenting

- **Decision**: a button in a line above the first slide and the key `P`; `Esc` leaves. Arrow, page and space keys are taken only while presenting.
- **Rationale**: nothing sits over a slide, and the keys stay the browser's own otherwise. An app may show the page in a frame that refuses full screen, so the view also works inside the window.

## R6. Versions already packaged

- **Decision**: old files are never rewritten. `data.json` with `layout` or `composition` stays valid and the two fields are ignored. The old source of a deck works unchanged and gets free scrolling when it is next made.
- **Consequence**: `--verify` on a page made by an earlier plugin version reports it as different, as after any earlier change of the page script. Making it again clears that.

## R7. The README

- **Finding**: three ideas have a fixed document in the README, in two languages (12 files), and a gallery shows 30 images of fixed blocks.
- **Decision**: the accepted sample (customer retention, Vietnamese, like its deck) and a second designed document for `stock-sync` in both languages replace them. The second one also proves that two ideas get two different documents. The documents of `after-sales` and `size-restock` and the block gallery go.

## R8. Proof

- **Decision**: unit tests for the command; Node tests for the geometry of the checks; rendered pages looked at by this session for the sample, the crossed arrow, free scrolling and the working page before and after. No paid eval is proposed.
- **Cost, measured 16/12/2026** on the first sample run (Claude Opus 5.5, medium effort): about 15 minutes and 83,000 output tokens for one document of eleven sections, five passes over its images included.
- **Browser check of the deck page, 16/12/2026** (shared Chromium): the check reports an arrow through a diamond and one ending in its middle, and is silent on one ending at its side, one beside it and one hidden under it, at 1280 px and 900 px. All ten sample decks, eight of them also in English, give `ok`. Reading keys stay the browser's; `P`, the button, `Esc`, and a refused full screen behave as R5 says.
