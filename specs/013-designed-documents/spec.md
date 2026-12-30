# Feature Specification: Designed documents, no fixed layouts

**Feature Branch**: `013-designed-documents`

**Created**: 2026-12-16

**Status**: Approved by Fio on 2026-12-16 ("Duyệt")

**Input**: Fio, 16/12/2026: vibebiz gives "a beautiful, professional deck and a beautiful, professional document", and "cứ tạo một bộ template rồi generate ai cũng giống ai thì không được"; "Bỏ hẳn" to removing the fixed layout from the product, fallback included; figures in a calculation align right, as in a spreadsheet; and "cái dạng deck cũng cho cuộn tự do nhé, đừng ép theo slide".

## Why

Since spec 012 each board deck is designed for its idea. The requirements document still fills one fixed layout, so every user's document looks the same. The fixed deck layout also still ships: it is written first at every packaging and stays as the result when a session cannot see a page. Both contradict the second value vibebiz promises.

The drawing code behind the two fixed layouts is most of the 12,618 lines of script and styles in `src/templates/exports/parts/`. After this change only the working page uses that folder.

## Settled decisions

All by Fio on 16/12/2026.

1. **The fixed layout goes entirely**, for the board deck and the requirements document, including its use as a fallback.
2. **One path.** There is no simpler mode for a session that cannot see pages and no host detection for it: the guide tells the agent to look at its pages, and the agent works out how.
3. **The requirements document is designed for its own idea**, by a guide of its own, the counterpart of `core/deck-design.md`.
4. **The pack command stays and covers the document too**: every figure comes from `exports/data.json`.
5. **Columns of figures align right** in the document, as the deck guide already asks.
6. **One sample document** is made for Fio to look at before anything is removed.

Answered by Fio through the question tool on 16/12/2026:

7. **The page check reports a connector that crosses a shape or a word**, and both guides gain one self-review question about diagrams ("Thêm cả hai"). In a trial deck an arrow ran through a diamond and no check caught it.
8. **Without the diagram-design companion, the document draws its own flows, trees and matrices**, as the deck does ("Tự vẽ như deck").
9. **The document is one continuous page** that prints cleanly on A4 ("Một trang cuộn").
10. **The rule changes listed under "Rules this changes" are approved** ("Đồng ý"), to be made in the same pull request as the behaviour.
11. **The board deck scrolls freely** ("đừng ép theo slide"). It stays a stack of separate 16:9 slides that the reader scrolls past ("Vẫn là slide, cuộn qua").
12. **Presenting slide by slide is something the presenter turns on** ("Có, tự bật"). The deck always opens in free scrolling.

No decision is open.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - A document that looks designed for this idea (Priority: P1)

A founder who chose the requirements document gets one that belongs to their idea: it shares the deck's colours and visual idea, opens with what matters most, and is still easy to look things up in.

**Why this priority**: it is the half of the second value that is missing today.

**Independent Test**: package two different fictional ideas with the document in fresh sessions and look at every page of both as images, side by side.

**Acceptance Scenarios**:

1. **Given** a ready idea with the document chosen, **When** it is packaged, **Then** the document has a look drawn from the idea's subject or the company's brand, the same as its deck, and no page is taken from a fixed layout.
2. **Given** the documents of two different ideas, **When** they are put side by side, **Then** they differ in colour, opening and composition, not only in text.
3. **Given** a reader looking for one requirement, **When** they open the document, **Then** they reach it from the contents list and can quote it by its id.
4. **Given** the document is printed or saved as PDF, **When** each sheet is looked at, **Then** nothing is cut off, no heading stands alone at the foot of a sheet, and a table that continues repeats its heading row.

---

### User Story 2 - A document the builders can trust (Priority: P1)

The person who builds the idea trusts a freely designed document as much as the fixed one: every requirement is there, word for word, and every figure is the recorded one.

**Why this priority**: the document is a working agreement. A missing requirement or a wrong figure costs more than a plain page.

**Independent Test**: remove one requirement from the designed source, then change one figure in the data, and run the pack command after each.

**Acceptance Scenarios**:

1. **Given** a designed source that leaves out a story, requirement, success criterion, assumption, term or open question that the data holds, **When** the page is made, **Then** the command stops and names what is missing.
2. **Given** a figure changes in the data, **When** the page is made again, **Then** the new value appears wherever it is printed, or the command stops and names the places that were drawn from the old one.
3. **Given** a table whose column holds figures, **When** the page is checked, **Then** that column and its heading align right, with units under units.
4. **Given** estimates nobody technical has reviewed, **When** the document is made, **Then** each one carries "chưa qua kỹ thuật thẩm định".
5. **Given** a finished document that was edited by hand, **When** it is verified before publishing, **Then** the edit is reported and publishing stops.

---

### User Story 3 - No package looks like a template (Priority: P1)

Whatever app the user works in, the deck and the document they receive are designed. No page with the old standard look is ever made.

**Why this priority**: it is Fio's decision "Bỏ hẳn", and a fixed page shown once undoes the promise.

**Independent Test**: run the pack command on checked data with no designed source, and search the shipped plugin for the fixed layouts.

**Acceptance Scenarios**:

1. **Given** data that passes its check and no designed source yet, **When** the pack command runs, **Then** it reports that the data is ready and which source is missing, and writes no page.
2. **Given** the released plugin, **When** its files are searched, **Then** no fixed deck or document layout is there, and no text offers "the simple design".
3. **Given** an idea packaged earlier with a fixed layout, **When** it is packaged again, **Then** both outputs are designed and the earlier files stay unchanged in `history/`.

---

### User Story 4 - The idea's page still works (Priority: P2)

The page that grows during the interview looks and behaves as it does today.

**Why this priority**: it shares the drawing parts with the layouts being removed, so it is what this change can break.

**Independent Test**: render the working page from the same data before and after the removal and compare the images.

**Acceptance Scenarios**:

1. **Given** a working page that uses each block its module names, **When** it is made after the removal, **Then** it looks the same as before.
2. **Given** an existing page that holds a block whose drawing was removed, **When** it is updated, **Then** its content shows in the plain form and nothing is lost.

---

### User Story 5 - Diagrams without crossed lines (Priority: P2)

The reader never meets an arrow that runs through a box or a word.

**Why this priority**: the trial on claude.ai produced one, and the guide alone did not prevent it.

**Independent Test**: run the page check on a slide with an arrow drawn through a diamond and on one where the arrow ends at the diamond's edge.

**Acceptance Scenarios**:

1. **Given** a connector that crosses a shape it does not join, or a word, **When** the page is checked, **Then** the check names the page and the connector.
2. **Given** connectors that only touch the shapes they join, **When** the page is checked, **Then** nothing is reported.

---

### User Story 6 - A deck that scrolls like any page (Priority: P2)

The reader scrolls the deck at their own pace and stops wherever they like. Someone presenting to the board turns on a slide-by-slide view.

**Why this priority**: Fio asked for it. Today the page pulls the reader to each slide and takes over the arrow, page and space keys.

**Independent Test**: open a sample deck, stop between two slides, use the keys, then turn the slide-by-slide view on and off.

**Acceptance Scenarios**:

1. **Given** an open deck, **When** the reader stops scrolling between two slides, **Then** the page stays there.
2. **Given** an open deck, **When** the reader presses an arrow, Page Up, Page Down or space, **Then** the page scrolls as any web page does.
3. **Given** the slide-by-slide view is turned on, **When** the presenter presses a next or previous key, **Then** one whole slide shows at a time, and leaving the view returns to free scrolling at the same slide.
4. **Given** the deck is printed, **When** the PDF is opened, **Then** it has one slide per page and no trace of the control that turns the view on.

### Edge Cases

- A session with no shell, or where the app blocks the command: the agent writes the same designed page from the same source by file tools and checks each figure, id and label against the data itself. It is the same path without the command's help, not a second look.
- The user asks for the document of an idea packaged earlier without it: a new packaging, as today. The deck keeps its design and the document takes its look from that deck.
- The user asks for one more format of a version that was made with a fixed layout: the saved page is used when it is still there and passes its figure check. Otherwise vibebiz says the version has to be packaged again.
- A draft, or an idea with gaps: gaps are designed as visible open points in their own section, never hidden.
- A document with few requirements, or with several dozen: short ones are not padded, and long ones keep one layout per kind of item so that looking up stays easy.
- A very long word, id or figure in a narrow column: it wraps or the column widens; it never covers its neighbour.
- A wish in `decisions.md` about the looks: it wins over the guide, as for the deck.

## Requirements *(mandatory)*

### Functional Requirements

**The designed document**

- **FR-001**: When the user chose the requirements document, packaging MUST design it for its idea with a new module, `core/document-design.md`: plan, system, shapes, source, look and fix. A session that makes only the deck MUST NOT load it.
- **FR-002**: The document MUST share the colours, fonts and visual motif of its idea's deck, by the same brand order, and MUST be composed for reading, not as slides.
- **FR-003**: The guide MUST cover at least: what the first screen shows; the contents list; one consistent form for each kind of item (story, requirement, criterion, open question); type sizes and line lengths for long reading; tables; print on A4; and what makes a document look generated.
- **FR-004**: Columns of figures, and their headings, MUST align right with the same number of decimals and units under units. The guide MUST say so and the page check MUST report a column that does not.
- **FR-005**: Without the diagram-design companion, the document MUST draw its own flows, trees, timelines and matrices to the standard the deck guide sets, instead of a table with a "no diagram" note.
- **FR-006**: The document MUST be one continuous private page that reads well at desktop and phone width and prints cleanly on A4.
- **FR-007**: The agent MUST look at the whole document as images, on screen and as printed sheets, before handing it over, and fix what it finds.

**The pack command**

- **FR-008**: The design source of the document is `exports/doc.src.html`, kept with its version like `exports/deck.src.html`. The command MUST make `exports/tech-prd.html` from it and `exports/data.json`.
- **FR-009**: Figures in the document MUST come from the data through the same tokens as the deck. An unknown figure, or a place drawn from a value that has since changed, MUST stop the command.
- **FR-010**: Every story, scenario, requirement, success criterion, assumption, term and open question in the data's document sections MUST appear with its id and its recorded wording. A missing or reworded one MUST stop the command. The command MUST also list figures left out and digits typed by hand.
- **FR-011**: The document MUST keep what the deck's page guarantees: one self-contained file, no outside address, no script from the source, embedded fonts, the draft mark, the estimate label, and recognition of a hand-edited page before publishing.
- **FR-012**: On checked data without a designed source, the command MUST report that the data passes and which source is missing, and MUST write no page. With one source present and the other missing, it makes the page it can and names the other.
- **FR-013**: Data files written by earlier versions MUST stay readable. Fields that only arranged the fixed layout (`layout`, `composition`) are no longer asked for and are ignored when present.

**The deck's page**

- **FR-021**: The deck MUST open in free scrolling: nothing pulls the page to a slide, and no key is taken from the browser's own scrolling. Slides stay separate 1280 × 720 frames.
- **FR-022**: The page MUST offer a slide-by-slide view that is off at opening, turned on and left by a small control and by the keyboard. The control MUST cover no slide content, MUST NOT print, and MUST be reachable by keyboard and named for screen readers.
- **FR-023**: Where the app showing the page does not allow full screen, the slide-by-slide view MUST still work inside the window.

**Checks on diagrams**

- **FR-014**: The page check MUST report a connector that crosses a shape it does not join, or a word, on the deck and on the document.
- **FR-015**: Both guides' self-review MUST hold one question about diagrams: does every line start and end at the edge of what it joins, and cross nothing on the way?

**What a reader can read** (added 2026-12-17, Fio: "Đưa vào 013 luôn")

A deck made with version 0.2.1 in ChatGPT on the web, for a made-up chain of 12 shoe shops, showed five faults. That app gives the skill's files to the agent only as text, so the pack command could not run and the agent put the page together by itself.

- **FR-024**: Both guides MUST ask for a contrast of at least 4.5:1 between every text and the ground it stands on, small labels, subtitles and the notes line included, and their self-review MUST ask about the palest text.
- **FR-025**: Both guides MUST ask that every length, area and angle that stands for a figure is worked out from it, and their self-review MUST ask for it again.
- **FR-026**: A slide MUST show no record id, file name or field name of the idea's files; a document shows an id only beside the item it names. A source is named as the reader knows it. The pack command prints a note when a designed deck shows a record id or a file name, and when a document shows a file name.
- **FR-027**: A page written without the pack command MUST show figures as the command writes them (`40.000` in Vietnamese, never `40000`). The likely cause of the fault: the written path said to put in "its value from `data.json`", which holds plain digits.
- **FR-028**: The path without a shell MUST also cover a session whose shell cannot open the skill's files. It says what the shell is still used for, what the agent checks by hand in place of `deckCheck()` and `docCheck()`, and what the user is told was not checked automatically.

**The removal**

- **FR-016**: The fixed deck and document layouts MUST be removed from the source, the built plugin and every instruction, together with the checks that only served them. No text shown to a user may mention a simple design or a fixed layout.
- **FR-017**: The drawing parts MUST be kept or removed as the table below says, and the working page MUST look the same before and after.
- **FR-018**: The part guides (the shape of each block's data) and the framework map (which method feeds which slide or section) MUST stay, without their layout hints: the data still needs them, and a named framework keeps its standard graphic, now drawn by the design guides.

**The sample and the descriptions**

- **FR-019**: One sample document MUST be made first, for the fictional example `examples/000-giu-chan-khach-cu`, whose deck is already designed, and shown to Fio as a web page and as PDF. Nothing is removed until Fio accepts its look.
- **FR-020**: The README pair, `docs/`, `help`, the examples, the contracts of earlier specs and `CHANGELOG.md` MUST describe the new behaviour in the same change. In the README pair the sample document replaces the gallery of fixed document blocks.

### What stays and what goes in `src/templates/exports/parts/`

Counted on 16/12/2026 at `0678be74`. The folder holds 12,618 lines of drawing code (script and styles) and 1,274 lines of guides and data.

| Group | Parts | Drawing code | Fate |
|---|---|---|---|
| Used by the working page | `core`, `view-working`, `lib-w3`, `callout`, `chart-bar`, `chart-line`, `compare`, `controls`, `figures`, `gap`, `journey`, `list`, `meter`, `options`, `questions`, `ratio`, `stories`, `text`, `timeline`, `tree` (20) | 4,547 lines | Stays |
| Deck styles inside those parts | their `board.css` files | 618 lines | Goes |
| The two fixed layouts | `view-board`, `view-tech` (2) | 1,965 lines | Goes |
| Blocks only the fixed layouts draw | `canvas-*` (3), `cause-*` (3), `chart-bullet`, `chart-hbar`, `chart-range`, `chart-slope`, `chart-stacked`, `chart-waterfall`, `flow-*` (5), `matrix-*` (3), `deadline`, `defs`, `hub`, `lib-w2`, `pillars`, `radar`, `table` (27) | 5,488 lines | Goes |
| Guides and data | every `guide.md`, `framework-map.json` | none | Stays (FR-018) |

About 8,070 of the 12,618 lines go (64%). The working page keeps the blocks its module names today (`core/working-page.md` §3), plus `gap`. Deck-only code inside `core` and the other kept parts goes too where nothing else uses it; that amount is not counted here. The generated full pages `templates/exports/board-deck.html` and `templates/exports/tech-prd.html` (24,845 lines) go with their sources.

**Result (16/12/2026)**: 2,636 lines of drawing code are left, in 20 parts. `lib-w1` was counted as used at first, but the working page reaches none of it, so it went too.

### Rules this changes, approved by Fio on 2026-12-16

They change in the same pull request as the behaviour.

**`CLAUDE.md`**

1. "The two values it gives a user": "a fixed layout is the last resort where a session cannot design and check a page" → there is no fixed layout; every deck and document is designed.
2. "Independence", brand order: only "a designed board deck" takes its colours from the idea's subject and "every other view keeps the Finolabs palette (board view violet, tech view mint)" → the deck and the document take them from the subject; only the working page keeps the Finolabs palette.
3. "Independence", diagrams: "Without diagram-design, exports show a table with a 'no diagram' note; do not draw a substitute" and "A free-form diagram (architecture, process) is never drawn by vibebiz itself" → a designed deck or document draws the diagrams its content needs; diagram-design draws them when the session has it.
4. "Independence", template blocks: "the export templates may draw fixed-layout infographic blocks" → only the working page has template blocks.
5. "Workspace and outputs", the deck: "Where the session cannot see a page or has no shell, the deck takes the fixed layout and the user is told" → removed. The rule covers the document, with `core/document-design.md` and `exports/doc.src.html`.
6. "Workspace and outputs", "The fixed layout of the deck, the tech view and the working page render from `exports/data.json` through shared parts" → only the working page uses shared parts. The rules on facts, gaps, figures and labels in that bullet stay.
7. "Template design work": "work on the export templates" and "fixed layouts filled only from `exports/data.json`" → the section covers the working page's template and the sample decks and documents.

**Constitution** (1.10.0 → 1.11.0, MINOR: materially expanded guidance)

8. Principle V: when diagram-design is absent, "exports MUST show a table with a 'no diagram' note instead of a substitute drawing" → a designed deck or document draws its own. The deck has done so since spec 012, so the constitution and the product already disagree here.
9. Principle VII: "the export templates MAY carry the Finolabs palette as their default colours" → the working page's template, and sample outputs made in that palette.

**Checked and unchanged**: Principle V's rule that every scripted step also has a path by instructions and file operations (first edge case); Principle IV; the workspace contract, since `exports/doc.src.html` is an optional new file, a PATCH in `0.y.z`.

### Key Entities

- **Document design source** (`exports/doc.src.html`): the plan and the document's markup with figure tokens. Each version keeps its own, so a later change starts from it.
- **Package data** (`exports/data.json`): the only source of facts and figures for the deck, the document and the Google versions. Its content does not change.
- **Working page part**: a piece of drawing code kept only for the page that grows during the interview.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Fio looks at the sample document, on screen and as PDF, and accepts it without asking for a visual correction.
- **SC-002**: Every figure in the sample matches the data, and every story, requirement, success criterion, assumption, term and open question in the data is found in it: none missing, none reworded.
- **SC-003**: All columns of figures in the sample align right.
- **SC-004**: The shipped plugin holds no fixed deck or document layout, and packaging without a designed source writes no page.
- **SC-005**: The working page made from the same data looks identical before and after the removal, for each of its blocks.
- **SC-006**: The drawing code in the parts folder falls from 12,618 lines to at most 4,600.
- **SC-007**: A correction to one section of the document leaves the other sections looking the same.
- **SC-008**: The check reports the crossed arrow of the trial deck when it is rebuilt as a test page, and reports nothing on the ten sample decks in the README.
- **SC-009**: On a sample deck, free scrolling stops anywhere and every key scrolls normally. The slide-by-slide view reaches every slide in order, and the PDF still has one slide per page.
- **SC-010**: In the sample decks and documents, every text passes the page check's contrast test, and no slide shows a record id or a file name.

## Assumptions

- The order of work is: the guide and the pack command for the document, the sample for Fio, then the removal. If Fio rejects the sample, the fixed document is still there while the guide is reworked.
- The document takes extra time and tokens at packaging, like the deck. The cost is not known; it is measured on the sample and told to Fio. Only a user who chose the document pays it.
- The text of requirements is not rewritten by the designer. What reads badly is corrected in the idea's files and packaged again.
- Free scrolling replaces the keyboard navigation of spec 012 FR-005; `core/deck-design.md` is updated to say so. The slides of existing decks do not change: a deck gets the new page when it is next made.
- Out of scope: the look of Google Slides, Google Docs, PowerPoint and Word versions, which are still written from the data or by their companion; the look of the working page; any change to the interview or to what the document says.
- Google versions do not use the fixed layouts: they are native tables, lists and headings. They still look alike from one user to the next, which stays a known limit after this spec.
- Proof is by targeted tests on the pack command, the page check and the working page, and by looking at the sample. Paid evals run only on Fio's word; cases that describe the fixed pages are updated, not run.
- Nothing is merged, tagged or published without Fio's explicit yes for that item.
