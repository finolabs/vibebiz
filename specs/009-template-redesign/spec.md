# Feature Specification: Template redesign

**Feature Branch**: `009-template-redesign`

**Created**: 2026-12-10

**Status**: Approved by Fio on 2026-12-10 ("Duyệt, làm phần 1"); User Stories 8 and 9, FR-027a and FR-031 added and approved by Fio on 2026-12-11 ("Duyệt cả hai")

**Input**: Fio's design review of the export templates (mock review rounds of 07/12 to 10/12/2026). Fio approved every part of review parts 2a and 2b by eye, one at a time, and settled decisions D1 to D9 for part 2b on 10/12/2026. On 10/12 Fio added: "Tất cả các mẫu được duyệt nhớ mang vào README nhé", and settled that the working page shows its section list from six sections, counting the open points and the figures. This feature carries the approved design into the shipped templates in `src/templates/exports/`.

The approved mocks, their renders and the round-by-round record stay in the maintainer's local review folder, outside the repository (constitution Principle VII: no internal review material in the repository). Each implementation task names the mock it matches.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - One frame for every board slide (Priority: P1)

A founder packages an idea and opens the board view. Every slide uses the same frame: the title sits at the same place, the one-line message sits in the body next to the evidence it summarises, content starts at the same line, and the footer carries only that slide's sources and its page number. Text starts on a shared 8-pixel grid, so slides line up when the board flips through them.

**Why this priority**: Every other part measures its space from this frame. Changing the frame later would mean measuring every part again.

**Independent Test**: Render the board view of the shipped example idea and the six demo cases at 1280×720; measure title, message, content and footer positions on every slide; read each footer.

**Acceptance Scenarios**:

1. **Given** any board slide, **When** it renders, **Then** the title starts 80 px from the top in 40/48 bold, the message is 24/32 semibold at 224 px, content starts at 304 px, and the footer starts at 672 px in 12/16 on one line.
2. **Given** a slide that cites three of the idea's twelve numbers, **When** it renders, **Then** its footer lists the sources of those three numbers only, and its page number on the right.
3. **Given** any text block that starts at the left of its column, **When** it renders, **Then** its top sits on a 64 px major line; centred, right-aligned, inline, chart-label and hanging-quote text is exempt.
4. **Given** a slide whose message is missing, **When** it renders, **Then** the message slot shows "not yet clarified" in the gap form instead of an empty band.

---

### User Story 2 - Board slides in the approved layouts (Priority: P1)

A founder's deck mixes slide types: a large figure with an explanation, two charts side by side, a strip of key figures over a chart, a set of evidence blocks. Each slide takes one of nine fixed layouts, chosen from the slide's data, and each layout looks like its approved mock. The deck opens with a cover and closes with a closing page only when the board's decision and its follow-up actions are recorded.

**Why this priority**: The board view is what founders show to their board; it is the main output of vibebiz.

**Independent Test**: Render a fixture deck that uses each of the nine layouts and one with and one without closing data; compare each slide with its approved mock.

**Acceptance Scenarios**:

1. **Given** a slide with a layout name, **When** it renders, **Then** it follows that layout: `hero-side` and `bento` as 8/4 columns, `hero-full` and `top-kpi-strip` full width with a message band, `focus-banner` as a single large figure, `split-50` as two 6-column halves, and `annotated`, `title-rail` and `statement` as approved.
2. **Given** a slide with no layout name, **When** it renders, **Then** it takes the default layout chosen from its blocks, never an empty frame.
3. **Given** any idea, **When** the deck renders, **Then** the first page is a cover built only from data already in the idea (title, version, draft state, estimate state, disclaimer).
4. **Given** an idea whose data has the board's decision and actions with owner and date, **When** the deck renders, **Then** the last page is a closing page with them; **given** an idea without them, **Then** there is no closing page.
5. **Given** a strip of key figures above a chart, **When** the chart already shows one of those metrics, **Then** the strip drops that metric even if another metric has the same value, and keeps a metric whose value merely equals one shown elsewhere.

---

### User Story 3 - The tech document reads as one A4 document (Priority: P2)

A tech lead receives the tech view and prints it. Its pages follow the approved A4 look: Vietnamese section labels, one table grammar (group rows that name the measure and unit once, period then value then code), open questions with who must answer and whether they block progress, and a closing block that says where the Spec Kit-compatible file is.

**Why this priority**: The tech view is the second packaged output; tech teams print it and work from it.

**Independent Test**: Render the tech view of the example idea and the demo cases in A4 print; read every heading, table and the last page.

**Acceptance Scenarios**:

1. **Given** any tech view, **When** it renders, **Then** every section label is in Vietnamese and no English Spec Kit section name appears; `spec.md` keeps its English headings unchanged.
2. **Given** a table of measured values for several metrics, **When** it renders, **Then** each metric is a group row naming the metric and its unit once, its rows show period, value and code, and the table has one source line under it.
3. **Given** a table taller than one A4 page, **When** it prints, **Then** the header row repeats on the next page and no heading is left alone at the bottom of a page.
4. **Given** open questions, **When** the last page renders, **Then** each shows its code, the question, who must answer and whether it blocks progress.

---

### User Story 4 - The working page shows progress at a glance (Priority: P2)

During the interview the founder keeps the working page open. It shows the idea, a link to the next step in its first lines, a list of its sections once the page is long, every topic in the approved look, the open points and the figures, and the next step block at the end.

**Why this priority**: The working page is what the user sees after every round (spec 008); a page that reads poorly makes the interview feel slow.

**Independent Test**: Render the working page of the example idea at several stages: no topic yet, three sections, six or more sections, a topic with an unknown status.

**Acceptance Scenarios**:

1. **Given** a working page with six or more sections, counting the open points section and the figures section, **When** it renders, **Then** a list of links to its sections appears under the idea's paragraph; **given** fewer than six, **Then** no list appears.
2. **Given** any working page, **When** it renders, **Then** its first lines carry a link to the next step block, and that block sits at the end of the page as the contract orders it.
3. **Given** a topic with a status the page does not know, **When** it renders, **Then** it shows "Chưa rõ trạng thái".
4. **Given** a working page with no topic yet, **When** it renders, **Then** one sentence says the interview has not reached any topic.

---

### User Story 5 - The same fonts on every screen (Priority: P2)

A founder sends the board view to a board member whose computer lacks the design's fonts. The pages still show the approved typefaces, because the fonts travel inside the file.

**Why this priority**: Without the fonts, the views fall back to system fonts and no longer match what was approved; line breaks and fit change.

**Independent Test**: Open each of the three views on a machine without the fonts installed and with network access blocked; check the typeface in use.

**Acceptance Scenarios**:

1. **Given** a machine without the fonts, **When** any of the three views opens, **Then** headings use Be Vietnam Pro and body text uses IBM Plex Sans, covering every Vietnamese character in the page.
2. **Given** any view, **When** it opens, **Then** the page makes no network request to load a font.
3. **Given** the plugin's third-party notices, **When** read, **Then** both fonts appear with their licence.

---

### User Story 6 - The approved parts, shown in the README (Priority: P3)

A prospective user reads the README to see what vibebiz produces. The gallery shows every approved part and layout as rendered by the shipped templates from example data, in both READMEs.

**Why this priority**: The README is the product's shop window; it must show what actually ships (Release review rule of CLAUDE.md).

**Independent Test**: For each approved part and layout, find its image in both READMEs and re-render it from the shipped templates; the images match.

**Acceptance Scenarios**:

1. **Given** the README pair, **When** read, **Then** every approved part and layout has one image, with the same images in `README.md` and `README.vi.md`.
2. **Given** a gallery image, **When** compared with a fresh render of the shipped template on the same example data, **Then** they match.

---

### User Story 7 - Optional data that improves the pages (Priority: P3)

When the interview has the information, the pages use it: a section label on a slide, a layout name, the closing decision and actions, a short name for each number, and the publication and locator of each source so the footer groups sources by publication. Without it, the pages behave as they do now.

**Why this priority**: Each field improves one page; none is needed for a complete package.

**Independent Test**: Render the example idea with and without each of the five fields.

**Acceptance Scenarios**:

1. **Given** a workspace written before this feature, **When** it is packaged, **Then** every page renders without error and without any empty slot for a missing field.
2. **Given** numbers with publication and locator, **When** a footer renders, **Then** sources from one publication appear once, followed by their locators.
3. **Given** a number with a short name, **When** the tech table renders, **Then** the name appears in place of the bare code.

---

### User Story 8 - The user's agent packages decks with the new templates (Priority: P1)

A founder updates vibebiz and packages an idea. Their agent, following the shipped packaging guidance, picks the approved part and layout for each framework the interview applied, writes the optional fields when the interview has the information, and the deck comes out in the new design without the founder choosing any chart, block or layout.

**Why this priority**: The templates reach users only through their agent. Guidance that still describes the old layouts and fields leaves half the approved design unused (Fio, 11/12/2026: "tao muốn users có các mẫu mới theo framework để agent của họ đóng gói deck mới").

**Independent Test**: Package the fictional example and two demo cases with the built plugin from a fresh session; inspect `exports/data.json` and the deck.

**Acceptance Scenarios**:

1. **Given** an applied framework card, **When** the agent packages, **Then** the slide uses the part and layout the framework map names for it, and the map names only approved parts and the nine layouts.
2. **Given** an interview that recorded the board's decision and actions, **When** the agent packages, **Then** `board.closing` is written and the deck ends with the closing page.
3. **Given** numbers whose source names a publication, **When** the agent packages, **Then** each number carries its short name, publication and locator.
4. **Given** an interview without that information, **When** the agent packages, **Then** the fields are left out, never invented.

---

### User Story 9 - Packaging spends tokens only on judgement (Priority: P1)

Packaging spends the user's tokens only on what needs judgement: writing the slide titles, messages and block content from the idea's files. Everything mechanical costs no model tokens where the session has a shell: a reference command picks the part and layout from the framework map, assembles the page, measures fit and runs the package check, and the agent reads only its short result. Where the session has no shell, the agent reads only the short core guidance and the guides of the parts its deck uses (Fio, 11/12/2026: "tách templates thành các mẫu nhỏ để dễ dùng", meaning the agent reads only what it needs; and "vibebiz phải giảm hao phí token cho người dùng nhiều nhất có thể, giảm 100% luôn").

**Why this priority**: Packaging today loads about 16,000 words of guidance (`export-guidelines` and `package`) whatever the deck uses, and the agent itself applies mappings and checks that code can apply. That cost falls on every user's session. The target is zero tokens on work a script can do; the content itself still costs tokens, because only the model can write it.

**Independent Test**: Package the fictional example with and without a shell; record the guidance files the agent opened, their word count, and the tokens the session spent, before and after.

**Acceptance Scenarios**:

1. **Given** a session with a shell, **When** the agent packages, **Then** it writes only the content fields of `exports/data.json` (framework ids, titles, messages, block content), and the reference command fills the part, variant and layout from the framework map, assembles the views and reports fit and check results in a few lines.
2. **Given** a session without a shell, **When** the agent packages a deck that uses six parts, **Then** it opens the core guidance, the framework map and those six part guides, and no other part guide.
3. **Given** any part, **When** its guide is read, **Then** it holds that part's data shape, its variants, when to use it and its fallback, in one place, and no other file restates them.
4. **Given** the same idea, **When** packaged before and after this change, **Then** `exports/data.json` keeps the same shape and the package check passes.

---

### Edge Cases

- A footer whose sources do not fit on one line: the build reports it; the footer never wraps or cuts text silently.
- A slide whose layout name is not one of the nine: it takes the default layout.
- A metric shown both in the strip and in the chart under different labels: deduplication follows the metric's identity in the data, not its label or value.
- A gap inside a chart, a table and a text block: each shows the same gap form (dashed ring, gap ink, no pill, no border).
- A working page with exactly six sections, one of them the figures section: the section list appears.
- An estimate that the tech team has not reviewed: it keeps the hatched mark and the "not tech-reviewed" label in every view.
- A user's brand colour in the workspace: it replaces the default palette as spec 007 sets out; layout and type are unchanged.

## Requirements *(mandatory)*

### Functional Requirements

**Frame and shared rules**

- **FR-001**: Every board slide MUST use the frame of User Story 1: title at 80 px in 40/48 bold, message 24/32 semibold at 224 px in the body, content from 304 px, footer at 672 px in 12/16 on one line with that slide's sources and the page number on the right.
- **FR-002**: Text that starts at the left of its column MUST start on a 64 px major line of the 8 px grid; centred, right-aligned, inline or baseline text, chart labels and hanging quotes are exempt.
- **FR-003**: Colours, sizes and spacing MUST come from the shared tokens; no colour literal outside the token sheet.
- **FR-004**: Templates MUST NOT draw decoration without data: no icon chips, no giant numerals for minor numbers, no numbering of items that are not a sequence, no middle-dot meta strings; body text weight is 400.
- **FR-005**: A gap MUST show as a dashed ring with text in the gap ink, with no pill and no border, in every part and view (decision D5). The house style reference MUST be corrected to match.
- **FR-006**: Estimates MUST keep their hatched underline or swatch in every view until tech-reviewed.
- **FR-007**: Fills MUST stay at least 8 px clear of rules, edges and neighbouring fills; chart bands, value bars and key swatches use the approved rounding.
- **FR-008**: A framework with a recognised standard graphic MUST keep that graphic.

**Board view**

- **FR-009**: The deck MUST open with a cover built from data already present (decision D1).
- **FR-010**: The deck MUST end with a closing page only when the data records the board's decision and its actions (decision D1).
- **FR-011**: Slides MUST support the nine layouts of User Story 2 (decision D2), with the message in the body (decision D3).
- **FR-012**: A key-figure strip MUST drop a metric that the same slide already shows, judged by metric identity, never by equal value.
- **FR-013**: The 2a parts (canvas buckets, canvas fit, canvas scorecard, hub, tree, pillars, journey, timeline, callout, compare, controls, deadline, figures, list, options, questions, ratio, stories, table, text, gap, definitions) MUST match their approved mocks.
- **FR-013a**: The part 1 parts (bar, horizontal bar, line, stacked, waterfall, bullet, range and slope charts; scatter, heatmap and quadrant matrices; radar; meter; chevron, funnel, SIPOC, stage-gate and value-chain flows; fishbone, forces and five-whys cause diagrams) MUST match their mocks as approved in Fio's single batch review.
- **FR-014**: The fixed word limit on slide text MUST be removed; fit is checked by measuring the rendered slide.

**Tech view**

- **FR-015**: The tech view MUST use Vietnamese section labels only (decision D9).
- **FR-016**: Tables MUST follow one grammar: group rows naming metric and unit once, period, value, code; one source line; scroll on screen, repeat headers in print.
- **FR-017**: The last page MUST list open questions with code, question, who answers and whether it blocks, then the considered decisions, then where the Spec Kit-compatible file is.

**Working page**

- **FR-018**: The working page MUST show a section list when it has six or more sections, counting open points and figures (Fio, 10/12/2026).
- **FR-019**: The working page MUST link to the next step in its first lines and keep the next step block at the end (decision D6).
- **FR-020**: An unknown topic status MUST show as "Chưa rõ trạng thái"; a page with no topic MUST say so in one sentence.

**Fonts**

- **FR-021**: The three views MUST embed subsets of Be Vietnam Pro 600/700 and IBM Plex Sans 400/600 covering Latin and Vietnamese, allow embedded fonts only in their content security policy, and load no font from the network (decision D7). The quote face stays a system font.
- **FR-022**: Both fonts MUST be credited with their licence in the third-party notices.

**Data contract**

- **FR-023**: `exports/data.json` MUST accept five new optional fields: `slide.section`, `slide.composition` with the nine layout names, `board.closing` (decision and actions with what, owner, when), `numbers[].name`, `numbers[].publication` and `numbers[].locator` (decision D8). Each part hides what is absent.
- **FR-024**: The exports contract and the data model MUST describe the five fields; the change is a PATCH release.

**Documentation**

- **FR-025**: `README.md` and `README.vi.md` MUST each show one image of every approved part and layout, rendered from the shipped templates with example data.
- **FR-026**: The fictional example and `docs/` MUST be updated where they show or describe the changed views (Release review).

**Packaging guidance (the user's agent)**

- **FR-027**: The framework map in the export guidance MUST name, for each of the 41 framework cards, an approved part and variant and one of the nine layouts; no entry names a removed part or layout.
- **FR-027a**: Every approved part, variant and layout, the cover and closing pages, the five optional fields, and every new element of the tech view and the working page MUST be reachable from the packaging guidance: the agent has a stated case in which it produces each one. A build check MUST fail when any template element has no such case, so nothing approved ships unused (Fio, 11/12/2026: "cái gì mới cập nhật về thiết kế deck/docs phải có hết").
- **FR-028**: The packaging guidance MUST tell the agent when to write each of the five optional fields, from which recorded answer, and to leave a field out when the interview lacks it.
- **FR-029**: Each part MUST ship one guide beside its template files (data shape, variants, when to use, fallback), built into the plugin like the rest of `templates/`; the export guidance keeps only rules shared by all parts and the framework map, and points to part guides by name.
- **FR-030**: Packaging MUST open only the part guides of the parts its deck uses; the guidance files packaging always opens stay under a word count the plan measures and records before the split.
- **FR-031**: Where the session has a shell, every mechanical packaging step (framework-to-part and layout mapping, assembly, fit measurement, the package check) MUST run in the reference command, and the agent MUST read only its summary; a step that needs no judgement MUST NOT be done by the model. Without a shell, the same steps follow the part guides (constitution Principle V: scripts stay optional).
- **FR-032**: A token saving MUST NOT remove or weaken a step that carries strategic judgement: choosing the frameworks the interview applied and their order of argument, the answer-first story (Pyramid/SCQA), the title and message of each slide, the challenge of weak claims, and the open questions with their owners. Only steps with no judgement (lookups, mapping a recorded framework to its part, assembly, measuring, checking) move to code (Fio, 11/12/2026: "Vẫn phải đảm bảo tính định hướng của logic chiến lược vì đây là giá trị của vibebiz").

### Key Entities

- **Slide**: one board page; has a title, a message, blocks, an optional section label, an optional layout name and its sources.
- **Closing**: the board's decision and its actions, each with what, owner and when; optional.
- **Number**: a figure with value, unit, period, source and code; optionally a short name, a publication and a locator.
- **Part**: a fixed-layout block drawn from data; each has an approved mock.
- **Layout**: one of nine fixed arrangements of a slide's body.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Every approved part (part 1 after its batch review) and layout, rendered from the shipped templates, matches its approved mock when Fio compares them side by side; zero parts sent back.
- **SC-002**: On the example idea and the six demo cases, 100% of non-exempt text tops sit on the 8 px grid and every footer fits one line.
- **SC-003**: Every text colour pair meets 4.5:1 contrast, or 3:1 for large text and graphics.
- **SC-004**: A workspace written before this feature packages with zero errors and zero empty slots.
- **SC-005**: The three views open with the approved typefaces and zero network requests on a machine without the fonts.
- **SC-006**: Each view file stays under a size the plan measures and records before the fonts are added.
- **SC-007**: Both READMEs show 100% of approved parts and layouts.
- **SC-008**: Packaging the example and two demo cases from a fresh session with the built plugin uses the mapped part and layout on 100% of framework slides, and writes the closing page when the decision is recorded.
- **SC-009**: The export-path guidance (`core/export-guidelines.md` and `core/package.md` §6–§9b and §11, 10,471 words at baseline) shrinks by at least half for what packaging always opens, with no loss of a rule (every rule of the old text traced to its new place). The rest of `package.md` and the `plan`, `checklist` and `analyze` modules belong to spec 010 (Fio, 2026-12-11, Q1 of spec 010).
- **SC-012**: On the packaging evals, the strategic checks (framework trace, answer-first order, message per slide, open questions with owners) pass at the same rate before and after the token changes.
- **SC-011**: The coverage check lists 100% of approved parts, variants, layouts, pages and fields with their case in the guidance, and fails on any gap.
- **SC-010**: With a shell, the model spends zero tokens on mapping, assembly, fit and checks: the session transcript shows only the content it wrote and the command summaries; total packaging tokens fall by at least half against the recorded baseline.

## Assumptions

- The approved mocks are the design reference; where a mock and this spec differ, the difference is raised with Fio, not settled by either.
- Part 1 of the review (charts, matrices, flow and cause diagrams, 21 parts) is in scope. Its mocks are rebuilt on the approved frame and rules and reviewed by Fio once, as one batch, not part by part (Fio, 10/12/2026); Fio approved the batch on 2026-12-11 ("Duyệt cả").
- Work is built in four internal stages on one branch (frame and shared rules; the nine layouts, the 2a and part 1 parts with the framework map, the optional-field guidance and the part guides; the tech view and working page; contract, README and docs), then ships as **one pull request** with one round of code, security and UI reviews and one test pass (Fio, 2026-12-11: "implement spec 009 xong hết mới tạo một PR chung rồi review chung test chung").
- User Stories 8 and 9 were added on 2026-12-11 at Fio's request, after approval of the rest; they change agent guidance in `core/` and add part guides, not the approved designs.
- The fonts are licensed under the SIL Open Font License, which allows embedding with a notice.
- Demo renders use realistic example data, never stress strings.
