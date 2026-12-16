# Feature Specification: Designed decks

**Feature Branch**: `012-designed-decks`

**Created**: 2026-12-16

**Status**: Approved by Fio on 2026-12-16 ("Duyệt")

**Input**: Fio, 15/12/2026, after reading a real deck: decks "phải đẹp phải chuyên nghiệp như những thiết kế hàng đầu thế giới"; "Đổi đi" to designing each deck instead of filling a fixed layout; and "thấy skill design nào là hiệu quả thì nên built-in trong vibebiz luôn".

## Why

With real content the fixed board template came out flat: content that overflowed or left most of a slide empty, two figures on top of each other, no chart for two periods, a brand colour that erased the hierarchy. The agent that made the deck hid this with about 120 lines of style overrides and five scripts. Design skills were used only when the templates were built, never when a deck is made.

## Settled decisions

1. **Each board deck is designed for its own content** (Fio, 15/12/2026, "Đổi đi"). The interview, the idea's files and `exports/data.json` stay as they are.
2. **The design guidance ships inside vibebiz** (Fio, 15/12/2026). One module for slides, written by vibebiz on the basis of `frontend-design` (Apache 2.0, credited). `taste-skill` is left out because it is about websites; `dataviz` because it states no licence.

## Evidence so far

Two agents with no knowledge of earlier decks made a deck from the module alone, on the two fictional examples: Opus, 12 slides, 4 passes, 16 minutes, about 235,000 tokens; Sonnet, 10 slides, 5 passes, 21 minutes, about 208,000 tokens. Both were judged on their images by the coordinator. Sonnet's is plainer than Opus's and still clearly better than the fixed layout. Not tried: Cowork, Codex, Antigravity, a deck with a company brand, and making one through the whole `package` flow.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - A deck that looks designed (Priority: P1)

A founder packages an idea and gets a deck whose slides are composed around their content: a shape that proves each claim, one visual idea from the subject, and strong changes of scale and ground.

**Why this priority**: it is the whole request; the deck is what the board sees.

**Independent Test**: package each fictional example in a fresh session and look at all slides as images.

**Acceptance Scenarios**:

1. **Given** a ready idea, **When** the user packages it, **Then** no two neighbouring slides share a composition, at least half carry a shape drawn from their own figures, and text neither collides nor leaves the margin.
2. **Given** a company colour in the ground rules, **When** the deck is made, **Then** the palette grows from that colour and the loud accent keeps one meaning.

### User Story 2 - Figures that cannot drift (Priority: P1)

The user trusts every figure on a freely designed slide as much as on the old one.

**Why this priority**: a beautiful deck with a wrong figure is worse than a plain one.

**Independent Test**: change a value in `data.json`, make the deck again and see the new value wherever it is printed; name a figure that does not exist and see the command stop.

**Acceptance Scenarios**:

1. **Given** the designed source, **When** the deck is made, **Then** every figure is filled from `data.json`, figures typed by hand are listed, and figures of the old slides that are left out are listed.
2. **Given** a finished deck that was edited by hand, **When** it is verified before publishing, **Then** the edit is reported and publishing stops.

### User Story 3 - The same quality after a change (Priority: P2)

The user asks for a change ("trang 4 khó hiểu", a new figure), and only the slides concerned change; the rest keeps its design.

**Why this priority**: Fio's real deck went through many rounds of correction.

**Independent Test**: ask for a change to one slide and compare the images of all the others.

**Acceptance Scenarios**:

1. **Given** a packaged deck, **When** the user corrects one slide, **Then** its source is edited, the deck is made again, and the other slides look the same.

### Edge Cases

- The session cannot look at images, or has no shell: the fixed layout is used, as today, and the user is told in one sentence that this version has the simple design.
- A draft, or an idea with gaps: gaps are designed as visible open points, never hidden to look better.
- An idea with almost no figures: typographic slides; nothing is invented to have something to draw.
- The user already has a deck made by the fixed layout: it stays in `history/`; the next packaging is designed.
- The user is in a hurry: the first complete version is shown before the last passes.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: Packaging MUST design the board deck with the module `core/deck-design.md`: plan, system, shapes, source, look and fix.
- **FR-002**: The agent MUST look at an image of every slide before handing over, and fix what it finds.
- **FR-003**: Figures MUST come from `data.json` through tokens; a missing figure stops the command.
- **FR-004**: An automatic check MUST report text that collides, leaves the margin, is too small or too faint.
- **FR-005**: The page MUST stay one self-contained private file: no outside address, no script from the source, embedded fonts, keyboard navigation, prints one slide per page.
- **FR-006**: The check before publishing MUST recognise a designed deck and still find a hand-edited page.
- **FR-007**: Every fact the decision rests on MUST stay on the slides, with "dự kiến", "khoảng" and assumed or projected marks kept.
- **FR-008**: Where images cannot be seen, packaging MUST fall back to the fixed layout and say so.
- **FR-009**: The module MUST credit the design skill it builds on in `THIRD_PARTY_LICENSES.md` and need no skill installed by the user.
- **FR-010**: `CLAUDE.md`, export guidelines, README pair, docs and the examples MUST describe designed decks in the same change.

### Rules this changes, with Fio's approval of this spec

- `CLAUDE.md` "All packaged outputs render from `exports/data.json` into fixed layouts": holds for the detailed document, the working page and the fallback; the board deck is designed.
- `CLAUDE.md` "A free-form diagram is never drawn by vibebiz itself": still holds for architecture and process diagrams (diagram-design); shapes drawn from the slide's own figures and the deck's visual motif are part of the deck's design.

### Key Entities

- **Design source** (`exports/deck.src.html`): the plan and the slides with figure tokens; kept with the version, so a later change starts from it.

## Success Criteria *(mandatory)*

- **SC-001**: Fio looks at the two example decks made through `package` in fresh sessions and accepts both without asking for a visual correction.
- **SC-002**: Every figure printed on those decks matches `data.json`.
- **SC-003**: One deck made in Cowork reaches the same level, or the fallback is used and announced.
- **SC-004**: A one-slide correction leaves the other slides' images unchanged.

## Assumptions

- Out of scope: the detailed document, the working page, and redesigning Google Slides or PowerPoint output. PDF is printed from the designed deck.
- A designed deck takes longer and costs more than the fixed layout (about 15 to 20 minutes and 200,000 tokens in the trials). That is accepted for the deck the board sees.
- Whether Cowork can take screenshots is not known and is the first thing to find out in the plan.
