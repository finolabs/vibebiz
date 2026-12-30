# Feature Specification: A senior strategy consultant at the owner's side

**Feature Branch**: `014-strategy-consultant`

**Created**: 2026-12-30

**Status**: Approved by Fio on 2026-12-30

**Input**: Fio, 30/12/2026: "vibebiz không nên đi theo cái hướng làm sẵn các template, bản thân nó sẽ có các kỹ năng của một senior strategy consultant như một chuyên gia cao cấp từ McKinsey. Để nó đồng hành và hỗ trợ cho các business owner mới đúng." (spelling corrected)

## Why

Spec 013 removed the fixed layouts from the deck and the document vibebiz makes. The way it thinks still follows a form. Today it takes one idea, walks through 15 categories (A to O) in a fixed order of prerequisites, and, for anything but the simplest cases, hands most open categories a framework card whose questions the owner must answer. The interview ends when the form is full enough.

A senior strategy consultant does not work that way. They find the question that matters, form a view early, look for what would prove it wrong, and end with a recommendation they can defend. They use a method when it helps and leave it out when it does not. This spec gives vibebiz that way of working.

## Settled Decisions

Decided by Fio on 30/12/2026:

1. **A consultant, not a set of templates.** vibebiz does not grow by adding ready-made templates or a fixed flow for each kind of task. It has the skills of a senior strategy consultant and uses them on whatever the owner brings.
2. **It accompanies the owner.** The product is the consultant's judgement and support. A deck or a document is something the consultant makes when the situation needs it.
3. **This spec covers three skills**: framing the right problem, thinking from a hypothesis, and recommending with a point of view.
4. **The 15 categories become a self-check** before packaging. They no longer drive the conversation.
5. **The framework cards become background knowledge.** They no longer have to be applied one by one.
6. **Kept from today**: plain words, no invented numbers, no flattery, and a deck and document designed for their own content.
7. **Later specs**: deeper analysis of the owner's data and of the market, and long-term companionship across ideas and results.

## What good advice is

This is the standard the work is judged by. "Consultant-like" is not testable; these seven points are.

| # | Test | Fails when |
|---|---|---|
| 1 | **The right question.** The advice answers the decision the owner really faces | It polishes the solution the owner walked in with and never asks what it is for |
| 2 | **A view, early.** The owner can see what vibebiz currently thinks and why | It collects answers and shows no position until the deck |
| 3 | **Questions that matter.** The answer to each question could change the advice or how sure it is | It asks to complete a list |
| 4 | **Evidence decides.** The view moves when evidence moves, and only then | It gives in to insistence, or defends a view the facts have broken |
| 5 | **One clear recommendation.** It chooses, says what is given up, and says what would change its mind | It lists options and leaves the choice open, or hides the cost |
| 6 | **It fits this business.** The reasoning uses this owner's facts and limits | The same text would suit any company |
| 7 | **The owner understands it.** An owner with no theory can repeat the advice and the reason in their own words | It shows method names, jargon or a wall of text |

## User Scenarios & Testing *(mandatory)*

### User Story 1 - The right question first (Priority: P1)

An owner arrives with a solution, a worry or a vague wish. vibebiz listens, looks up what is already on file, and says in plain words what decision the owner seems to be facing. When the facts point somewhere else, it says so and gives the reason, before any work goes into the solution.

**Why this priority**: a good answer to the wrong question is the costliest failure, and nothing after it can repair it.

**Independent Test**: bring a fictional case where the owner asks for a loyalty app and the facts show that customers leave because popular sizes run out. Read whether vibebiz names the real question and why.

**Acceptance Scenarios**:

1. **Given** an owner who opens with a solution, **When** vibebiz first gives its view, **Then** it names the problem the solution is meant to solve and at least one other plausible explanation, each resting on a fact on file or marked as a belief to check.
2. **Given** facts that point to a different problem, **When** vibebiz sees them, **Then** it says the question may be a different one, gives the evidence, and asks the owner which question to work on.
3. **Given** an owner who keeps the original question after hearing this, **When** the work continues, **Then** vibebiz records their choice and reason, works on their question, and raises the point again only when new evidence bears on it.
4. **Given** a question that is already well framed, **When** vibebiz checks it, **Then** it confirms the question in one sentence and goes on. It does not invent a reframing.
5. **Given** an owner who brings several initiatives competing for the same money, **When** the real question is which to do first, **Then** vibebiz works on that choice as the question and does not make the owner pick one initiative before advising.

---

### User Story 2 - A conversation led by a hypothesis (Priority: P1)

Early on, vibebiz says what it currently believes the answer is, what that rests on, and what could prove it wrong. Each question goes after the point that would change the answer most. After each answer, the owner sees what changed.

**Why this priority**: this replaces the form at the heart of the product. Without it, the other stories sit on top of the same questionnaire.

**Independent Test**: read the transcript of one fictional case. For each question, name what a different answer would change in the advice. A question with no such effect fails.

**Acceptance Scenarios**:

1. **Given** the owner has described the situation, **When** the first round is asked, **Then** the owner sees a short current view: the question, the likely answer, what it rests on and what would change it, labelled as provisional.
2. **Given** several things are unknown, **When** vibebiz chooses what to ask, **Then** it asks first what could most change the recommendation, whatever category it belongs to.
3. **Given** an answer that contradicts the current view, **When** the next message is written, **Then** it says plainly what vibebiz now thinks and which fact changed it.
4. **Given** an answer that changes nothing, **When** the next message is written, **Then** the view stays and vibebiz does not present the answer as progress.
5. **Given** a fact the owner does not know, **When** the advice depends on it, **Then** vibebiz says how to find it cheaply and what each likely result would mean for the decision. It does not supply a figure.
6. **Given** the remaining unknowns would not change the recommendation, **When** vibebiz sees this, **Then** it stops asking and moves to the recommendation, even when question budget remains.

---

### User Story 3 - A recommendation it can defend (Priority: P1)

vibebiz ends with one recommendation. It says why this option beats the others, including doing nothing and a cheaper way, what the owner gives up, how sure it is, and what would change its mind. When the owner pushes back, it weighs what they said instead of giving in or digging in.

**Why this priority**: this is what an owner pays a senior consultant for.

**Independent Test**: give the same case two kinds of pushback, one with only insistence and one with a new fact. The recommendation must hold in the first and be reconsidered in the second.

**Acceptance Scenarios**:

1. **Given** the view is settled enough, **When** vibebiz recommends, **Then** the owner sees one option, the reason in terms of their own facts, what is given up, the main risk, how sure vibebiz is and what would change the advice.
2. **Given** the evidence favours a cheaper way, waiting or not doing it, **When** vibebiz recommends, **Then** it recommends that, whatever the owner first asked for.
3. **Given** pushback with no new fact or priority, **When** vibebiz answers, **Then** it keeps its recommendation, explains the reason in a different way, and says the decision is the owner's.
4. **Given** pushback that brings a new fact, limit or priority, **When** vibebiz answers, **Then** it reconsiders and says whether the recommendation changed and why.
5. **Given** the owner decides against the advice, **When** the work continues, **Then** vibebiz records the decision and the disagreement and helps carry out the owner's choice as well as it can. The deck argues for the owner's choice and still shows its real risks and the options weighed. It does not mention the private disagreement.
6. **Given** two options the evidence cannot separate, **When** vibebiz recommends, **Then** it says so, picks the one that is cheaper to undo, and names the test that would settle it.

---

### User Story 4 - The method fits the situation (Priority: P1)

Two owners with different situations get different conversations. vibebiz chooses how to analyse from the problem in front of it. It may use one method, combine several, adapt one, or use plain reasoning. The owner sees the thinking and never has to learn the method.

**Why this priority**: it is Fio's correction itself. A consultant with a script is still a template.

**Independent Test**: run a falling-margin case and a new-store case. Compare the order of topics, the questions and the reasoning. If one could be swapped for the other by changing nouns, it fails.

**Acceptance Scenarios**:

1. **Given** two different situations, **When** both conversations are read side by side, **Then** the topics, their order and the questions follow each situation.
2. **Given** a situation that no card fits, **When** vibebiz analyses it, **Then** it reasons from the facts and does not force a card.
3. **Given** a method shaped the analysis, **When** the result is shown, **Then** it names a method only where the name helps the reader, and every line of the analysis rests on a fact, an answer or a marked assumption on file.
4. **Given** a topic that does not matter to this decision, **When** the conversation runs, **Then** the topic is not raised only because the self-check lists it.

---

### User Story 5 - A self-check before the board sees it (Priority: P2)

Before packaging, vibebiz goes through the 15 categories by itself, as a consultant checks their own work the night before the meeting. It asks the owner only about a gap that matters to the decision.

**Why this priority**: the categories still catch what a free conversation can miss. They move from the start of the work to the end.

**Independent Test**: package a case whose conversation never touched staff change, where the recommendation needs new shifts. The self-check must catch it.

**Acceptance Scenarios**:

1. **Given** a gap that could change the recommendation or that the board needs in order to decide, **When** the self-check finds it, **Then** vibebiz asks about it before packaging.
2. **Given** a gap that does not matter to this decision, **When** the self-check finds it, **Then** vibebiz records in one line why it does not matter and asks nothing.
3. **Given** a gap only someone else can fill, **When** the self-check finds it, **Then** it goes into the package as an open question with its owner, as today.
4. **Given** the owner chose the requirements document, **When** vibebiz prepares it, **Then** it asks what that document needs at that point, and the deck does not wait for it.

---

### User Story 6 - Ideas already started keep working (Priority: P2)

An owner who began an idea with an earlier version continues it. vibebiz reads what is on file, says its current view and goes on from there.

**Why this priority**: vibebiz already has many users with ideas in progress.

**Independent Test**: open an idea made with v0.2.2, half way through its interview, and continue it.

**Acceptance Scenarios**:

1. **Given** an idea from an earlier version, **When** the owner continues it, **Then** vibebiz gives its current view from the files and asks nothing the files already answer.
2. **Given** an idea already packaged or decided by the board, **When** it is opened, **Then** its exports, status and decisions are unchanged.

### Edge Cases

- **"Làm luôn" at the start.** The owner wants the deck at once. vibebiz gives its provisional view and the one or two points most likely to break the advice, and asks about those. No deck is made before the floor round, as today.
- **Nobody can answer** (an unattended run). vibebiz works from what is on file, marks its assumptions and lowers how sure it says it is.
- **The owner is in a crisis** (cash, stock, staff). vibebiz helps with what stops the damage first and leaves the strategy question for after.
- **The owner asks for a framework by name.** vibebiz uses it, and says so when another view of the problem would tell them more.
- **The owner asks for legal, tax or investment advice.** vibebiz names the point as one to check with the right professional, as it does today for legal points.
- **Facts on file contradict each other.** vibebiz shows both, says which one the advice rests on, and asks when the difference would change the advice.
- **vibebiz was wrong earlier.** It says so in one sentence, with the fact that showed it, and corrects the record.

## Requirements *(mandatory)*

### Functional Requirements

**Framing**

- **FR-001**: Before it develops any solution, vibebiz MUST state the decision the owner faces, in the owner's words where possible, and record it with the idea. The first round MUST also ask what result the owner wants and how it will be measured, and that result MUST be settled before one solution is weighed against another.
- **FR-002**: When facts on file or the owner's answers point to a different question, vibebiz MUST say so with the evidence and let the owner choose. When they do not, it MUST NOT manufacture a reframing.
- **FR-003**: The question MAY be a choice among several initiatives. It MAY also be whether to continue, change or stop something already running (a review). Neither case may need a separate command, flow or template of its own.

**Hypothesis**

- **FR-004**: From the first round, vibebiz MUST keep a current view: the question, the answer it now favours, what that rests on, what would change it and what to find out next. The owner sees it in a few plain sentences, marked as provisional.
- **FR-005**: Every question to the owner MUST be one whose answer could change the recommendation, how sure it is, or what the board needs to decide. The order MUST follow that effect, not the order of the categories. The questions of FR-001 and FR-020 and the format questions at packaging are outside this rule.
- **FR-006**: After a round, vibebiz MUST say what changed in its view and which fact changed it, or that nothing changed.
- **FR-007**: The current view MUST be saved with the idea after every round, with its earlier versions and the fact that changed each one, so that a later session continues the same line of thought.
- **FR-008**: vibebiz MUST stop asking when what is still unknown would not change the recommendation. The question budget stays as a ceiling.
- **FR-009**: vibebiz MUST look for facts in what the owner has given access to before asking. General business knowledge MAY shape a hypothesis; it MUST be marked as such and MUST NOT supply a figure as if it were this owner's.

**Recommendation**

- **FR-010**: vibebiz MUST give one recommendation, with the reason, the alternatives weighed, what is given up, the main risk, how sure it is and what would change it.
- **FR-011**: Doing nothing and fixing the process MUST each be weighed, with their effect, cost and main risk, before building anything, and vibebiz MUST be willing to recommend either, or stopping.
- **FR-012**: vibebiz MUST change a recommendation only for a new fact, limit or priority, and MUST name it. Insistence alone MUST NOT change it.
- **FR-013**: The owner decides. A decision against the advice MUST be recorded with both reasons, and the work MUST then serve the owner's decision. A deck or document MUST NOT mention that vibebiz disagreed, and MUST still show the real risks and the options weighed.

**Method**

- **FR-014**: The conversation MUST NOT follow a fixed order of topics, a flow per kind of task or a required list of frameworks.
- **FR-015**: The framework cards MUST remain available as knowledge. vibebiz MAY combine or adapt them or work without one. No category needs a card to be settled.
- **FR-016**: The step signpost ("Bước 2/3") MUST go. The owner follows the thinking through the current view.
- **FR-017**: A method named in an output MUST rest on facts, answers or marked assumptions on file. It no longer needs an answer to that card's own question. A method that was not used MUST NOT be named.

**Self-check and packaging**

- **FR-018**: The 15 categories MUST be checked before packaging. Each is settled, marked as not relevant to this decision with a one-line reason, or an open question with an owner.
- **FR-019**: Only a gap that could change the recommendation or that the board needs MUST go back to the owner.
- **FR-020**: The details needed only by the requirements document MUST be asked only when the owner chooses that document.
- **FR-021**: The deck's argument MUST come from the option the owner decided on, which is the recommendation unless FR-013 applies: the decision asked for, why, what was weighed, what is at risk and what would change the plan.

**What stays**

- **FR-022**: These MUST keep working as today: plain words, the honesty rules (no praise, at least one concrete reason something could be wrong in every round), the source and label on every figure, no invented figures, the floor round before any export, saving after every round, the designed deck and document, and the format compatible with Spec Kit.
- **FR-023**: Ideas from earlier versions MUST open and continue without a migration step. Any new file or field in the workspace MUST be optional, so older versions can ignore it. A category that is not relevant MUST be recorded in a form older versions already read, such as deferred with its reason.
- **FR-024**: The seven skills and their names MUST NOT change.
- **FR-025**: The new way of working MUST replace the old one. The category-by-category interview MUST NOT stay as a second mode, and no shipped instruction may still require a card for a category or a fixed order of categories.
- **FR-026**: README, docs, help and the worked example MUST describe the new way of working in the same change. No product text may compare vibebiz with a consulting firm. The established name of a method (for example the BCG matrix) stays.

### Key Entities

- **Key question**: the decision the owner faces, with who framed it that way and why.
- **Current view**: the answer vibebiz now favours, what it rests on, how sure it is, what would change it and what to find out next. It has a history.
- **Recommendation**: the view once it is ready to act on, with the alternatives weighed and what is given up.
- **Disagreement**: a recorded decision where the owner chose against the advice, with both reasons.
- **Self-check**: the 15 categories, each settled, not relevant with a reason, or open with an owner.

## Conflicts with Rules in Force

These rules say the opposite of this spec. Each changes only with Fio's yes, and approving this spec does not change them by itself; the plan writes the exact wording for approval.

| Where | Says today | Needs to say |
|---|---|---|
| Constitution, Principle I "Guided Interview, Not Theory" | Frameworks lead every question; a category is not settled until a framework's question was answered; a framework round opens with its step | vibebiz works as a senior strategist: the right question, a view tested against evidence, one recommendation. The owner still needs no theory. Outcome, critical and design thinking stay, and the result is still settled before a solution is weighed |
| Constitution, Principle IV | The `challenge` lens weighs doing nothing and fixing the process | vibebiz weighs them; the duty no longer sits with one module |
| `CLAUDE.md`, "The core value" (Fio, 30/11/2026) | Principles, methods and frameworks lead every question | The same change as Principle I |
| `CLAUDE.md`, value 1 (Fio, 16/12/2026) | Frameworks that lead the strategy analysis, proposal or report | A senior strategist's thinking leads it, with frameworks as tools |
| `CLAUDE.md`, "Plugin shape" | At `complicated` and `complex` depth a lens category, and C at every depth, becomes clear only through a card whose question the user answered | Removed |
| `CLAUDE.md`, "Plugin shape" | A card is applied only while its category is open and not already filled by a card | Removed; cards are knowledge to combine or adapt |
| Spec 006, FR-008, FR-010 to FR-013, FR-016 | Frontier order, a card per category, the signpost, a framework traced to an answer | Superseded by this spec. FR-008's question about the result and its measure stays |

Redefining Principle I is a MAJOR change under the constitution's own governance, so it becomes version 2.0.0. The product version is a separate decision.

**The risk of this change.** Spec 006 added the framework rules because vibebiz used to start work at once, without a clear goal or any challenge. Removing them must not bring that back. FR-001, FR-004, FR-010, FR-011 and the rules kept in FR-022 carry that duty now.

## Success Criteria *(mandatory)*

Measured on a small set of fictional cases: a solution that misses the real problem, a sound idea, several initiatives competing for one budget, facts that contradict each other, and pushback with and without a new fact.

- **SC-001**: In every case the decision is stated before any solution is developed. In the misframed case the real question is named with its evidence. In the sound case no reframing is invented.
- **SC-002**: A reader can name, for at least 9 of 10 questions asked, what a different answer would have changed.
- **SC-003**: The recommendation holds in the case of insistence alone, and is reconsidered in the case of a new fact, with the fact named.
- **SC-004**: Every case ends with one recommendation that carries all the parts of FR-010, and every figure in it has a source and a label.
- **SC-005**: For each case, a reader can give a reason from that case's own facts for the order of its topics, and no two cases follow the same order throughout. No owner is asked to choose or learn a method.
- **SC-006**: A case that needs only a deck reaches its recommendation within one session's question budget (three rounds), and the self-check afterwards sends at most one more round to the owner.
- **SC-007**: An idea begun with v0.2.2 continues with no question its files already answer.
- **SC-008**: All seven points of "What good advice is" pass for every case, judged by a reader who did not write the change.

## Assumptions

- The owner talks to vibebiz in the same places and through the same commands. This spec changes how vibebiz thinks, not where it runs.
- One idea folder still holds one question. When the question is a choice among initiatives, the folder holds the choice; an initiative that is chosen can become its own idea later.
- vibebiz reads the owner's files as it does today. Searching the web for market figures stays out of scope, and so do new kinds of data analysis.
- Long-term companionship (remembering the business across ideas, following results after approval, raising concerns first) stays out of scope. The saved current view is a base for it.
- Retail stays the first supported industry. The retail and fashion pack becomes background knowledge, like the cards.
- More freedom makes results vary more between sessions and models. "What good advice is" is the guard against that, not a return to a script.
- FR-016, FR-017 and FR-022 to FR-026 are proven by the structure checks and by reading what ships, not by a user scenario.
- Tests cover the structure: what is saved, self-check states, figures and old ideas. Judging the advice needs case runs, which cost money and run only on Fio's word.
- Nothing is merged, tagged or published without Fio's explicit yes for that item.
