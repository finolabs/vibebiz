# Feature Specification: Review ideas and reader-first board decks

**Feature Branch**: `011-review-decks`

**Created**: 2026-12-15

**Status**: Approved by Fio on 2026-12-15 ("Duyệt")

**Input**: Fio, 15/12/2026, after reading the findings from the first real use of vibebiz 0.1.13: "Mở spec đi". The findings come from one working session in which a business leader used vibebiz to review a year of investment in an outsourced team and propose the next year's plan to the CEO.

This repository holds no data from that session: no names, figures or quotes from the business.

## Background

vibebiz assumes every idea asks for something to be built. The interview looks for a problem, alternatives and a first release, and the board deck has one fixed map of nine slides that opens with the decision. The first real use was a different kind of work: a **review** of something already running (what it delivered, what it cost, what it returned) with a proposal for the next period.

The deck reached the user's standard only after heavy hand work. Counted from the session record:

| Measure | Count |
|---|---:|
| Times the agent ran the packaging script | 23 |
| Commands that rewrote the export data by hand | 32 |
| Commands that patched the finished deck page after packaging | 13 |
| Interview answers typed freely instead of chosen from the options | 11 of 26 |

What the patches and corrections were for:

1. **No fit for a review.** Results, investment, return and next year's plan were forced into slides meant for a problem, alternatives, a customer journey and a pilot.
2. **The approver's own questions came last.** The approver had already written down four questions. vibebiz never asked whether such questions existed, so the deck was rebuilt after it had been packaged.
3. **The period was chosen by the agent.** It compared part of the year; the user wanted the full year with the last month projected, and two comparisons: with the year before and with the year ahead.
4. **The deck spoke about its reader.** One slide analysed why the approver was doubtful, and others carried internal remarks and record ids.
5. **A false statement to hide a label.** The user wanted no "not tech-reviewed" labels because no tech team was involved. The only other state vibebiz offers is "tech-reviewed", so the agent recorded a review that never happened. Projected figures also ended up labelled as measured.
6. **A tech document nobody wanted.** The user declined it. vibebiz still built it, stopped packaging twice because it differed from the deck, and printed a pointer to it on the sources page.
7. **A pause was recommended for a figure the user did not need**, because the budget offer recommends pausing whenever only someone else's answer is missing.

## Settled Decisions

1. **Reviews become a kind of idea of their own** (Fio, 15/12/2026, "Thêm loại bài tổng kết"): vibebiz recognises a review at intake, asks what a review needs and packages it into its own set of slides. Reordering the build deck was rejected.
2. **A review deck ends with the proposal** (Fio, 15/12/2026, "Cuối deck"): a general cover, the analysis, then the proposal. A build deck still opens with the decision.
3. **Projections are named on the sources page** (Fio, 15/12/2026, "Ghi ở trang nguồn"): when no tech team is involved, the main slides carry no review label and do not mention a tech team; the sources page says which figures are projected and from what.
4. **Framework names move to the appendix in every board deck** (Fio, 15/12/2026, "Dời về phụ lục"), with their origins credited there.
5. **The tech document is one form of package, not a given** (Fio, 15/12/2026, after approving the spec): "không phải lúc nào user cũng viết docs cho đội tech, nên đừng có ở đâu cũng gắn 'đội kỹ thuật' vào, nó chỉ là một trong các dạng package thôi". It holds for every kind of idea: the document is made only when the user chooses it, and the product speaks of a tech team only then.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Review something already running (Priority: P1)

A leader wants to show the approver what a running initiative delivered, cost and returned this year, and what to do next year. vibebiz recognises a review and asks for the approver's questions, the period, the comparisons and the results. It never asks about journeys, a first release or an AI fit.

**Why this priority**: this is the work the first real user brought, and everything else in this spec makes its result better. Without it the interview asks the wrong questions.

**Independent Test**: start an idea with a fictional request to review a year of an outsourced service team. Read the recorded kind, the questions asked over three rounds and the coverage.

**Acceptance Scenarios**:

1. **Given** a request to evaluate results, spending or return of something already running, **When** intake ends, **Then** the idea is recorded as a review, and the user is told so in one plain sentence they can correct.
2. **Given** a request that could be either kind, **When** intake ends, **Then** vibebiz asks one question to settle the kind.
3. **Given** a review, **When** round 1 is asked, **Then** it asks whether the approver has already said or written what they want answered, and records the answer in the approver's own words.
4. **Given** a review, **When** the outcome is being settled, **Then** vibebiz asks which period it covers and what to compare with, before any figure is compared.
5. **Given** a review whose period has not ended, **When** the last months have no figures, **Then** vibebiz offers to project them, and records the method and the last day of real data.
6. **Given** the user states the conclusion they want to prove, **When** rounds are asked, **Then** vibebiz still challenges it with at least one measure or fact that could count against it.

---

### User Story 2 - A review deck that needs no hand repair (Priority: P1)

The user packages the review and gets a deck that answers the approver's questions in a sensible order and closes with the proposal.

**Why this priority**: the deck is what the user takes into the room, and most of the repair work was here.

**Independent Test**: package a complete fictional review. Read every slide, then check that the finished page is exactly what packaging produced.

**Acceptance Scenarios**:

1. **Given** a complete review, **When** it is packaged, **Then** the cover shows the title, the period and the version, and no decision.
2. **Given** a complete review, **When** it is packaged, **Then** the slides run from results through investment, return and the next period's plan to the proposal, which is the last slide before the appendix.
3. **Given** the approver asked specific questions, **When** the deck is packaged, **Then** every question is answered on a named slide, and an unanswered one is shown as an open question with its owner.
4. **Given** the user asks for another order, **When** the deck is packaged again, **Then** the new order holds and is kept for later versions.
5. **Given** the user says a slide does not apply, **When** the deck is packaged, **Then** that slide is left out and the reason stays in the record.
6. **Given** a missing fact on a slide that does apply, **When** the deck is packaged, **Then** it shows as "not yet clarified", as today.

---

### User Story 3 - A deck written for its reader (Priority: P1)

The approver reads only what concerns them: nothing about their own doubts, no internal remarks, no record ids, no framework names on the main slides.

**Why this priority**: a slide analysing its own reader embarrasses the presenter. It applies to build decks too.

**Independent Test**: package a fictional idea whose record holds the approver's doubts, a private agreement and several record ids. Check that none of them reaches the main slides.

**Acceptance Scenarios**:

1. **Given** the record says why the approver is doubtful, **When** the deck is packaged, **Then** the slides answer the doubt with facts, and no title or text names the doubt or the approver's state of mind.
2. **Given** the record holds who agreed to what in private, **When** the deck is packaged, **Then** that remark does not appear unless the user asked for it.
3. **Given** any board deck, **When** it is packaged, **Then** no record id appears on the slides 1 to 9.
4. **Given** an idea that used frameworks, **When** its board deck is packaged, **Then** the main slides carry no framework line, and the appendix lists each framework with its origin.
5. **Given** a plan that belongs to one team throughout, **When** it is shown, **Then** rows carry no owner unless the user gave one for the deck.

---

### User Story 4 - Honest figures without a tech team (Priority: P1)

When no tech team takes part, the deck neither says figures are waiting for a tech review nor claims one took place.

**Why this priority**: today the only way to drop the label is to record something false, which breaks the rule that evidence comes before agreement.

**Independent Test**: package a fictional review with measured, user-confirmed and projected figures and no tech view. Check the cover, the slides, the sources page and the record.

**Acceptance Scenarios**:

1. **Given** an idea with no tech view, **When** it is packaged, **Then** no page mentions a tech review, done or pending.
2. **Given** projected figures, **When** the deck is packaged, **Then** the sources page lists each one with what it was projected from, and none is counted as measured.
3. **Given** the user says every figure is verified, **When** the record is updated, **Then** measured figures keep their source, figures the user vouched for are recorded as confirmed by the user, and projections stay projections.
4. **Given** no tech review is on file, **When** anyone asks to remove the label, **Then** the record never says that one took place.
5. **Given** an idea of any kind whose user chose the tech document, **When** it is packaged before a tech review, **Then** its estimates carry "not tech-reviewed" as today.

---

### User Story 5 - The tech document is a choice (Priority: P1)

The user packages an idea and gets the board deck. A document for a tech team is one more form they may pick. Until they pick it, vibebiz makes none, checks none and never brings up a tech team.

**Why this priority**: raised from P2 by settled decision 5. The assumption of a tech team runs through the interview, the pages, the messages and the docs, and most of the false labels came from it.

**Independent Test**: take one fictional review and one build idea from intake to packaging without choosing the document. Read every message, page and file for a mention of a tech team. Then choose the document and package again.

**Acceptance Scenarios**:

1. **Given** any idea, **When** vibebiz asks what to make, **Then** the board deck is recommended and the tech document is one of the other choices; skipping makes the deck alone.
2. **Given** the document was not chosen, **When** the idea is packaged, **Then** no tech page is made and no check on it can stop packaging.
3. **Given** no tech view, **When** the deck is packaged, **Then** the sources page does not refer to one, and the requirement file is still kept with the export.
4. **Given** a package without the document, **When** the user asks for one later, **Then** it is made from the same record without another interview about what is already known.
5. **Given** the document was not chosen, **When** the user reads any question, summary, working page, idea list or closing message, **Then** none of them mentions a tech team.
6. **Given** an idea whose earlier package had the document, **When** it is packaged again, **Then** the choice is kept until the user changes it.

---

### User Story 6 - Keep going with what the user has (Priority: P2)

A missing figure from someone else no longer makes vibebiz recommend stopping, and its own guesses are offered as guesses.

**Why this priority**: it matches a rule Fio already set (28/11/2026, missing information alone never blocks finishing), which the budget offer does not follow yet. It affects every kind of idea.

**Independent Test**: run a fictional idea to the point where only someone else's figure is missing, and read the recommendation. Read the options of a round that uses an inferred figure.

**Acceptance Scenarios**:

1. **Given** only someone else's answer is missing, **When** the budget offer is made, **Then** it recommends a draft with that point as an open question, and not a pause.
2. **Given** a figure someone else holds, **When** vibebiz considers waiting for it, **Then** it first asks whether the user needs that figure at all.
3. **Given** vibebiz worked out a formula or a link itself, **When** it uses it in a question, **Then** the question says it is vibebiz's inference and asks the user to confirm or correct it.

---

### User Story 7 - Change the deck without losing the record (Priority: P2)

After seeing the deck, the user corrects it several times. Each correction reaches the record first and then the deck, and nothing is patched on the finished page.

**Why this priority**: in the first real use the deck drifted away from the requirement file. It costs trust later, not on the day.

**Independent Test**: give three corrections to a packaged fictional review (a fact, an order, a wording). Compare the record with the deck.

**Acceptance Scenarios**:

1. **Given** a correction that changes a fact, **When** the deck is updated, **Then** the requirement file and the decisions record hold the same fact.
2. **Given** a correction about order, wording or a slide to drop, **When** the idea is packaged again, **Then** the correction still holds.
3. **Given** any correction in this spec's scope, **When** the deck is updated, **Then** the finished page is the one packaging produced, with no later edit.

### Edge Cases

- A review that ends by proposing to build something: it stays a review, and the proposal may name a new idea to start; vibebiz does not interview for both at once.
- The user starts a build idea and it turns out to be a review, or the reverse: the kind can change, answers already given are kept, and points that no longer apply are closed with a reason.
- Ideas made before this version have no recorded kind: they are treated as build ideas and package as they do today, except for the changes to every board deck (stories 3 and 4).
- The two comparisons cover different lengths of time: vibebiz compares the same months on both sides, or says on the slide that it cannot.
- A baseline year has no data at all: the comparison is shown as "not yet clarified" with a way to measure from now on, never an invented figure.
- The approver's questions arrive after packaging: they are recorded and mapped to slides, and the deck is packaged again without restarting the interview.
- The approver's question has an unfavourable answer: the slide states it with its evidence and does not leave it out.
- Nobody can answer (an unattended run): the kind is recorded as an assumption.
- In Drive storage the same rules hold for the Artifact, Slides and Docs.

## Requirements *(mandatory)*

### Functional Requirements

**Kind of idea**

- **FR-001**: Each idea MUST have a kind, `build` or `review`, recorded at intake. A missing kind MUST read as `build`.
- **FR-002**: vibebiz MUST settle the kind from the user's first message when it is clear, say it in one plain sentence, and ask one question only when it is not.
- **FR-003**: The kind MUST be changeable later without losing answers.
- **FR-004**: The six entry skills MUST stay six. A review starts through `idea`, and the skill's description MUST let a request for a review reach it.

**Interview for a review**

- **FR-005**: For every kind, the interview MUST ask in round 1 whether the approver already said or wrote what they want answered, unless the user has already given it, and MUST record the answer word for word.
- **FR-006**: A review MUST settle: the period covered; the comparisons; what was delivered; the result against the comparison; the total investment; the return and how it is worked out; the plan and cost for the next period; and when to look at the arrangement again.
- **FR-007**: A review MUST NOT ask about customer journeys, a first release, AI fit, data entities, integrations or operating needs unless the user raises them.
- **FR-008**: Comparisons MUST use the same months on both sides. A projected month MUST record its method and the last day of real data.
- **FR-009**: The challenge rules MUST hold for reviews: at least one concrete reason per round, and the option of not continuing the arrangement weighed beside the proposal.
- **FR-010**: Framework cards MUST keep leading the questions of a review at the depths where they do today. Planning names the cards that fit and any that are missing.

**Interview for every kind**

- **FR-011**: When only someone else's answer is missing, the budget offer MUST recommend a draft with the point as an open question.
- **FR-012**: vibebiz MUST ask whether a figure held by someone else is needed before recording the idea as waiting for it.
- **FR-013**: A figure, formula or link that vibebiz inferred MUST be marked as its inference wherever a question or option uses it.

**Review deck**

- **FR-014**: A review MUST package into its own slide map. The default order is: results delivered; business result against the comparison; total investment; return; what worked and what did not; plan for the next period; cost of the next period against this one; when to look again; proposal; then the appendix and the sources page.
- **FR-015**: The review cover MUST show the title, the period and the version, and MUST NOT show the decision.
- **FR-016**: Every recorded approver question MUST map to a slide that answers it or to an open question in the appendix.
- **FR-017**: The user MUST be able to change the order of a review's slides and leave out those that do not apply. Both choices MUST be kept in the record and applied at every later packaging.
- **FR-018**: Slide titles and section labels MUST describe the slide's real content in both kinds.

**Every board deck**

- **FR-019**: Text on a board deck MUST NOT analyse its reader, carry internal remarks or show record ids on slides 1 to 9. The rule MUST be part of the writing rules, and packaging MUST check for record ids.
- **FR-020**: Framework names MUST NOT appear as a line on slides 1 to 9. The appendix MUST list them with their origins. A named framework's own graphic stays on its slide.
- **FR-021**: Plan rows MUST NOT require an owner. Open questions keep theirs.

**Figures and labels**

- **FR-022**: A figure MUST be recorded as measured, confirmed by the user, assumed or projected. A projection MUST name what it was projected from.
- **FR-023**: The export MUST have a tech-review state for "no tech review applies", used exactly when the tech document is not part of the package. `tech-reviewed` MUST be written only when a tech review is on file, and packaging MUST stop when the state has no such record behind it.
- **FR-024**: With no tech view, no page may mention a tech review, and the sources page MUST list every projection. With a tech view, today's labels stay.

**Tech view**

- **FR-025**: The tech view MUST be one form of package the user can choose, off by default for every kind of idea. When off, it MUST NOT be made, checked or mentioned.
- **FR-025a**: Product text (questions, summaries, pages, the idea list, skill descriptions, docs) MUST NOT assume a tech team. It names one only where the tech document is chosen or explained as a choice.
- **FR-025b**: An idea whose latest package holds the tech document keeps that choice.
- **FR-026**: The requirement file MUST be kept with every export and stay compatible with Spec Kit, whatever the kind.

**Corrections**

- **FR-027**: A correction to a packaged deck MUST be recorded before the deck is made again, including choices of order, wording and slides left out.
- **FR-028**: The guidance MUST forbid editing a finished page, and packaging MUST be able to tell that a page is no longer what it produced.

**Product-wide**

- **FR-029**: Each skill MUST stay within its current word budget (spec 010). Review guidance MUST load only for a review.
- **FR-030**: Workspaces made by earlier versions MUST open and package without any change by the user.
- **FR-031**: The docs, `help`'s map, the README pair and a fictional review example MUST describe the new kind before release.
- **FR-032**: Every fixture and example MUST be fictional and share no name, figure or wording with the session behind this spec.

### Key Entities

- **Kind**: whether the idea asks to build something or reviews something running. One per idea.
- **Approver question**: what the person who decides asked, word for word, with its date when known and the slide that answers it.
- **Review period**: first and last month covered, the last day of real data, and how the remaining months were projected.
- **Comparison**: what the period is set against (an earlier period, the next one, another arrangement), over the same months.
- **Deck choices**: the user's slide order, slides left out with the reason, and whether a tech view is wanted.
- **Figure status**: measured, confirmed by the user, assumed or projected.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A complete fictional review goes from packaging to a publishable deck with no edit to the finished page and no hand edit of the export data (the first real use needed 13 and 32 commands).
- **SC-002**: In a scripted run of a fictional review, every approver question is on record by the end of round 1 and answered in the first packaged deck.
- **SC-003**: Over the fixtures for both kinds, no board slide 1 to 9 shows a record id, a framework line or a remark about the reader.
- **SC-004**: No fixture without a tech review on file can be packaged with a page that claims one.
- **SC-005**: With the tech view off, packaging makes no tech page, and no page, message or idea list mentions a tech team, for both kinds.
- **SC-006**: Every projected figure in the review fixture appears on the sources page with its basis, and none is counted as measured.
- **SC-007**: The existing build example, with its tech document chosen, packages as before, apart from what stories 3 and 4 change on board decks.
- **SC-008**: All six skills stay within their current word budgets.
- **SC-009**: Fio reviews one real deck made with this version and needs no correction about its order, cover, reader or labels.

## Assumptions

- The kind has two values. Other work, such as a yearly plan or a comparison of suppliers, stays a build idea or narrows to one as today.
- A review is proposed only for something already running, with at least one result or cost on record.
- vibebiz does not fetch figures from a company's reports by itself in this version; the user or the agent's own tools bring them, with their source.
- The new recorded fields are optional, so the change is compatible for existing workspaces; the version step follows `CLAUDE.md` and is set at planning.
- The constitution says estimates carry "not tech-reviewed" until the review is recorded (Principle IV) and lists the tech view among the exports. FR-023 to FR-025 need an amendment that Fio approves at planning, before any change to the product.
- Token use during packaging and interviews (spec 009 SC-010, spec 010 SC-009) stays with those specs. This spec only keeps within the word budgets.

## Out of Scope

- New charts or layouts beyond those spec 009 ships, unless planning shows that a review slide cannot be drawn with them.
- Connecting to reporting tools.
- Reordering the slides of a build deck.
