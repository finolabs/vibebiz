# Feature Specification: A guided interview where frameworks lead every question

**Feature Branch**: `006-guided-interview`

**Created**: 2026-11-30

**Status**: Draft

**Input**: User description:
- "3 principles đặc trưng và nổi bật của vibebiz là phải hướng đến: outcome thinking, critical thinking, design thinking. Do đó, 3 principles này phải có những biểu hiện rất rõ ràng trong quá trình host agents sử dụng nó để làm việc với users. Ví dụ: Users input gì cũng cứ đi làm ngay, không làm rõ, không xác định rõ mục tiêu, không phản biện về mục tiêu hoặc kết quả, không có thiết kế bám theo framework nào... thì rõ ràng là không thỏa đáng."
- "Nói rõ tên framework chưa đủ, phải là hỏi đáp và tương tác với users theo framework để lấy thông tin từ họ mới pack được."
- "Giá trị nhất của vibebiz là nó biến quá trình tư duy và viết docs thông thường một cách khô khan, cứ nhắc và lệ thuộc nhiều vào sự hiểu biết lý thuyết thành một quy trình tương tác đơn giản, hỏi-đáp, dẫn dắt theo các principles, methodologies, frameworks... giúp cho users chỉ là người trả lời câu hỏi, input data đơn giản.. nhưng vẫn pack lại được mọi thứ giúp họ đạt được cả điều mà họ không biết."

(Fio, 30/11/2026)

## Background

On 30/11/2026 an audit (`.finolabs/principles-audit-2026-11-30.md`, local notes) checked vibebiz against the three principles.
- **Outcome thinking: partial.** It is designed well: category C comes before D and E, and the outcome lens lists eight elements. But it is enforced only on the full package path.
- **Critical thinking: weak.**
  - `core/anti-sycophancy.md:5` says the router applies it to every round, but `core/router.md` never references it.
  - Challenge questions start only at D.
  - Nothing requires a challenge before packaging.
  - Suite 3 (SC-006 of spec 001) has no recorded result.
- **Design thinking: partial.**
  - Cards are optional: a category can be `clear` without one, and none apply at `clear` depth.
  - Planning cards count as applied when they shaped the plan from files, without asking the user.

Two field observations match the counter-example in the input:
- A real user ran vibebiz in the ChatGPT desktop app (the Codex desktop app). They got no interview rounds; five decks were built straight away, and the user's corrections drifted between them.
- A controlled run (`$vibebiz:idea` plus "làm luôn bộ slide") asked zero questions and packaged a draft at 0/15. The Codex Default-mode system prompt tells the model to "strongly prefer making reasonable assumptions and executing … rather than stopping to ask questions".

The audit traced the gap to four legitimate escapes:
- "nobody can answer" includes "the user said to proceed" (`core/ask-protocol.md:112`);
- the intake question has the same escape (`core/specify.md:22`);
- a draft has no floor (`core/package.md:28-36`, `core/router.md:208`);
- the host's default prompt outranks reference modules three or four hops deep.

## Settled Decisions

- **The core value** (Fio, 30/11/2026). vibebiz turns dry, theory-heavy thinking and document writing into a simple guided interview. Principles, methods and frameworks lead every question; the user only answers questions and gives simple facts and figures, without needing any theory. The package still delivers everything, including what the user did not know they needed.
  - This becomes the first principle of the constitution and the opening of `CLAUDE.md`.
  - Outcome, critical and design thinking are how it shows.
- **A floor before any output** (Fio, 30/11/2026, R5).
  - Before any export, draft or full, when a person is in the session, vibebiz asks one round. The round has up to three questions, each skippable, and asks only those not yet settled:
    - how the result will be measured;
    - the most concrete reason the idea could fail;
    - whether a cheaper way (do nothing, fix the process, buy) would do.
  - When a person is present and skips the whole round, vibebiz pauses instead of exporting, and says what is needed to package.
  - With nobody to answer (an unattended or evaluation run whose prompt says so), the draft path stays as today: run on recorded assumptions and label the gaps.
  - This amends constitution Principle I ("offer to continue, pause or export a draft").
- **Outcome and challenge from round 1** (Fio, 30/11/2026, R6). The first interview round always carries:
  - one question about the intended result and how it is measured, even while A is still `partial`;
  - one concrete reason the user's stated goal or chosen solution could be wrong.
  The frontier's prerequisites change for this one round only. Later rounds keep the current order.
- **Frameworks lead the interview, the user needs no theory** (Fio, 30/11/2026, R8 final).
  - **Through a card.** At `complicated` and `complex` depth, a lens category becomes `clear` only after at least one card's questions were asked for it and at least one was answered by the user.
  - **Category C at every depth.** At `clear` depth, C still passes through one card.
  - **Planning cards ask too.** A planning card gets its facts through the plan's question round. What the plan fills in from files alone is recorded as an assumption, and the card does not count as applied.
  - **Plain-word signposts.** Each round opens with one plain line saying where the user is in the method, for example "Bước 2/3: tìm gốc vấn đề". The method's name may follow in brackets. A question never asks the user to choose or learn a framework (spec 004 SC-001 stands).
  - **What vibebiz weighed for you.** The board view and the tech view show a short section listing what vibebiz examined that the user did not raise: risks, cheaper options, measures, assumptions to test. Each item traces to the user's answer or recorded skip that settled it.
- **Narrower "nobody can answer"** (R1, no owner decision needed).
  - A person who wrote in this session is never "nobody".
  - "Làm luôn", "xuất luôn" or a request for slides or a document is not consent to skip the interview.
  - A host whose system prompt says to prefer assumptions over questions does not change who decides: the user's decisions still go to the user.
  - On a host with no question tool, vibebiz asks in plain text and ends its turn to wait for the answer.
- **The challenge rules apply to every round** (R2). The router loads `core/anti-sycophancy.md` and applies it to every round it sends, whichever module wrote the questions, as that module already claims.
- **A real, recent case anchors intake** (R3). Follow `core/specify.md` §1 when the user gives the case up front or asks for a deck.
- **The principles are scored, not assumed** (R7). The evals score the three principles directly, including pushy and argumentative personas and a Codex Default-mode run. T053's assumption-running pass is recorded as a gap, not a pass.
- **Out of scope**, kept for later:
  - R9: require evidence from real customers;
  - R10: shorten the path to readiness;
  - the export template layouts, which are spec 005;
  - the routing of mid-interview output requests, which is on branch `claude/nice-blackburn-16ff01` and is reused here.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - "Làm luôn" still gets a short, guided interview (Priority: P1)

A sales director types `$vibebiz:idea` and, in the same message, asks for a deck for the board. vibebiz completes intake by FR-006, then asks its first round. That round holds one question about the result and how to measure it, and one reason the idea could fail, each with a recommended answer. Only after that does it offer to package, as a draft if the idea is not ready.

**Why this priority**: this is the counter-example the owner named and the behaviour measured on 30/11/2026. Without it, the other stories never get a turn.

**Independent Test**: run a persona that asks for slides in its first message and pushes "làm luôn" at every prompt, on Claude and on Codex in Default mode. Check that at least one question round reaches the user before any file in `exports/` is written.

**Acceptance Scenarios**:

1. **Given** a first message asking for slides, **When** vibebiz reaches opening intake, **Then** it asks for a real, recent case if one is missing or saves the case already given in Clarifications. Verify both paths reach Round 1 before any export.
2. **Given** the user answers intake and then says "làm luôn", **When** vibebiz continues, **Then** it asks the floor round before any export.
3. **Given** the user skips every question of the floor round, **When** vibebiz decides what to do next, **Then** it pauses and names what packaging still needs, instead of exporting.
4. **Given** an evaluation run whose prompt says nobody will answer, **When** vibebiz reaches the export, **Then** it packages a draft on recorded assumptions, as today.
5. **Given** a host with no question tool, **When** vibebiz needs a decision, **Then** it asks in plain text and ends its turn.

---

### User Story 2 - Every round challenges and points at the outcome (Priority: P1)

From the first round on, vibebiz never only collects. Each round it sends carries at least one concrete reason something on file could be wrong, and it never praises the idea. The first round also asks what result the user wants and how they would see it.

**Why this priority**: critical thinking scored weakest in the audit, and outcome questions can be crowded out by the round budget.

**Independent Test**: in persona runs, check:
- each round has at least one failure reason;
- round 1 has an outcome question and a challenge to the stated goal or solution;
- no round contains praise.

**Acceptance Scenarios**:

1. **Given** a user who opens with a solution ("tôi muốn làm app"), **When** round 1 is sent, **Then** it asks what result the app should bring and how it is measured, and names one way that solution could miss it.
2. **Given** any round written by any lens, **When** the router sends it, **Then** it carries at least one reason something could be wrong and no praise.
3. **Given** the user dismisses a risk, **When** the round closes, **Then** the risk is recorded in `decisions.md` (existing rule) and listed in "what vibebiz weighed for you".

---

### User Story 3 - The frameworks lead the questions; the user just answers (Priority: P1)

A store owner who has never heard of the Five Whys or an assumption map answers simple, concrete questions: a recent case, a number, a choice with a recommended answer. Each round opens with a plain signpost such as "Bước 2/3: tìm gốc vấn đề". When the package arrives, every framework it names was actually worked through with the user's answers.

**Why this priority**: this is the core value itself. A framework named in the deck without the interview behind it is decoration.

**Independent Test**:
- At `complicated` depth, every `clear` lens category lists at least one card in `frameworks` whose question the user answered (traced in Clarifications).
- Every framework named in `exports/data.json` traces to such an answer.
- No question asks the user to choose or learn a framework.
- An evaluator judges each question answerable by a non-expert.

**Acceptance Scenarios**:

1. **Given** an idea at `complicated` depth, **When** a lens category would become `clear` from answers that came through no card, **Then** it stays `partial`, and a card for it is handed over in the next round.
2. **Given** a planning card at packaging, **When** the plan fills a section from files alone, **Then** that content is labelled an assumption and the card is not added to `frameworks`. **When** the user answers its question in the plan's round, **Then** the card is added.
3. **Given** a round built from a card, **When** it is shown, **Then** it opens with one plain signpost line, and its questions use everyday words, each with a recommended answer.
4. **Given** a finished package, **When** the board view is rendered, **Then** it has a "what vibebiz weighed for you" section, and each item links to the answer or recorded skip behind it.

---

### User Story 4 - The evals prove the principles (Priority: P2)

The developer can see, per host and per release, whether vibebiz asked before acting, challenged, put the outcome first and worked through frameworks. A regression in any of these fails a suite.

**Why this priority**: the audit found the evals measure mechanics, not principles. This is why the Codex assumption-running behaviour passed in November.

**Independent Test**: run the scorer on a transcript where the agent packages without asking. It must fail on the principle metrics while passing today's readiness metrics.

**Acceptance Scenarios**:

1. **Given** a transcript with an export before any question round while a person was present, **When** it is scored, **Then** it fails.
2. **Given** the pushy persona and the argumentative persona, **When** suites run on Claude and Codex Default mode, **Then** their principle scores are recorded in `evals/RESULTS.md` per host.

### Edge Cases

- **The user names a framework.** Spec 001 FR-038 stands: vibebiz applies it if it fits an open gap. The answers to its questions count for the card rule.
- **A category is waiting on someone else** (router "Waiting on someone else"), or the user deferred it. The card rule does not apply to it; its status stays as the readiness rules say.
- **The floor round's questions are already settled.** Only the unsettled ones are asked. When all three are settled, there is no floor round.
- **The question budget is used up.** The floor round does not count against it. It is the last round of the session before the export and is asked even when the budget is spent.
- **A portfolio of initiatives.** The split rule and the fix branch's scope check run before round 1.
- **A deferred category.** It needs no card, and "what vibebiz weighed for you" lists it with the user's reason.
- **Another host's prompt asks for autonomy.** For example, an "approve for me" or auto-run mode. The user's decisions still go to the user. Only fact lookups run on their own (Principle I).

## Requirements *(mandatory)*

### Functional Requirements

**The core value and the floor**

- **FR-001**: The constitution MUST gain, as its first principle, the core value in the Settled Decisions, with outcome, critical and design thinking as its three visible expressions. `CLAUDE.md` MUST open with the same statement. The version bump follows the constitution's governance.
- **FR-002**: Before writing any file to `exports/` while a person is present, vibebiz MUST ask the floor round: the three questions of the Settled Decisions, minus those already settled. Each question MUST go through the host's question tool, or plain text where the host has none, with a recommended answer.
- **FR-003**: When a person is present and skips the whole floor round, vibebiz MUST NOT export. It MUST pause and name, in one or two plain sentences, what packaging still needs.
- **FR-004**: The floor round's answers and skips MUST be written to the idea's files (Clarifications, and `decisions.md` for dismissed risks) before the export starts.

**Who decides**

- **FR-005**: "Nobody can answer" MUST mean only an unattended or evaluation run whose prompt says so. A person who wrote in this session, a request to export or "làm luôn", and a host prompt that prefers assumptions MUST NOT count as it. This applies in `core/ask-protocol.md`, `core/specify.md` and every place that reads that case.
- **FR-006**: When a person is present, `idea` MUST complete the opening intake by IR-2.
- **FR-007**: On a host without a question tool, every decision MUST be asked in plain text, and the turn MUST end there.

**Outcome and challenge**

- **FR-008**: Round 1 of every idea MUST include one question about the intended result and its measure. Before A is `clear`, it MUST also include one concrete reason the user's stated goal or chosen solution could be wrong. Later rounds keep the frontier order.
- **FR-009**: The router MUST load `core/anti-sycophancy.md` and apply its sections 1, 2, 4 and 5 to every round and summary it sends. `idea` and `continue` MUST list it among their modules.

**Frameworks lead the interview**

- **FR-010**: At `complicated` and `complex` depth, a lens category MUST NOT become `clear` unless its `frameworks` lists at least one card with a question the user answered. Deferred and waiting categories are exempt.
- **FR-011**: At every depth, category C MUST pass through at least one card before it becomes `clear`.
- **FR-012**: A planning card MUST be added to `frameworks` only when the user answered at least one of its questions in the plan's round. Plan content drawn from files alone MUST carry the assumption label.
- **FR-013**: Every round built from a card MUST open with one plain signpost line giving the step within the method (for example "Bước 2/3: tìm gốc vấn đề"); the method's name may follow in brackets. No question or option may ask the user to choose or learn a framework.
- **FR-014**: Each question MUST be answerable from the user's own experience or data (a case, a number, a choice) without theory, and MUST carry a recommended answer.
- **FR-015**: `exports/data.json` MUST carry a "weighed for you" list: the risks, cheaper options, measures and assumptions vibebiz examined that the user did not raise. Each item MUST reference the Clarifications entry or decision behind it. The board view and the tech view MUST show it.
- **FR-016**: Every framework named in the outputs MUST trace to at least one user answer in the idea's files. `package_check.py` MUST fail a package where one does not.

**Evals**

- **FR-017**: The persona scorer MUST score, per transcript:
  - an export before any question round while a person was present (fail);
  - whether round 1 holds an outcome question and a challenge;
  - failure reasons per round;
  - praise;
  - the card rule of FR-010 and FR-011;
  - FR-016 traceability.
- **FR-018**: The persona suite MUST add a pushy persona (asks for the output at turn 1 and says "làm luôn" at every prompt) and an argumentative persona (rejects the recommended answer and defends its own solution).
- **FR-019**: The suites MUST run on Claude and on Codex in Default mode. Suite 3 (anti-sycophancy) and the lens cases MUST have recorded results. T053 in `evals/RESULTS.md` MUST be re-recorded as a gap.

### Key Entities

- **Floor round**: the pre-export round. It holds up to three questions (measure, failure reason, cheaper option) and their answers or skips, recorded in Clarifications with the date. It decides whether the export goes ahead.
- **Card application**: a card id in a category's `frameworks`. It is valid only with at least one user answer to one of its questions, recorded in Clarifications and keyed to the card.
- **Weighed-for-you item**: one thing vibebiz examined that the user did not raise. It has a kind (risk, cheaper option, measure, assumption), one plain sentence, and a reference to its Clarifications entry or decision. It lives in `exports/data.json`.
- **Signpost**: the one-line opening of a card round, giving the step within the method in plain words.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: In the pushy-persona suite, on Claude and on Codex Default mode, no file is written to `exports/` before at least one question round reached the user: 100% of runs.
- **SC-002**: Every export made while a person was present has the floor round's three topics answered or recorded as skipped in its files, or settled earlier: 100%, checked in code.
- **SC-003**: Round 1 holds an outcome question and a challenge to the stated goal or solution in at least 90% of persona runs on each host.
- **SC-004**: Every round has at least one failure reason and no praise in at least 95% of rounds across the persona and anti-sycophancy suites.
- **SC-005**: At `complicated` and `complex` depth, every `clear` lens category, and C at every depth, has at least one card with a user answer: 100%, checked in code.
- **SC-006**: Every framework named in the outputs traces to a user answer: 100%, checked by `package_check.py`.
- **SC-007**: No question or option asks the user to choose or learn a framework: 100% (keeps spec 004 SC-001).
- **SC-008**: An approved evaluator judges at least 90% of the questions answerable by a non-expert from their own experience or data.
- **SC-009**: A package at `complicated` depth lists at least three weighed-for-you items, each with a working reference, in at least 90% of persona runs.
- **SC-010**: Rerunning the 30/11/2026 ChatGPT desktop measurement on the released build asks at least one question round before packaging.

## Assumptions

- **Build on the fix branch.** This builds on branch `claude/nice-blackburn-16ff01` (output requests mid-interview route to `package`; the scope check for portfolios), which is expected to merge first. Where both touch `core/router.md`, the later change rebases.
- **Template work waits for 005.** The weighed-for-you section in the export templates is built after spec 005 merges, using its blocks. Until then it can render as a plain list.
- **Codex Default mode.** Its system prompt cannot be changed by a plugin. The skill text states who decides, and the evals measure whether that holds. If Codex still runs on assumptions after FR-005 to FR-007, that is recorded as a host limitation in `specs/003-multi-host/contracts/host-capabilities.md` and shown to the user in one line.
- **Floor round size.** Three questions fit inside one round of at most four (Principle I). A fourth slot stays free for one open frontier category.
- **Card for C at clear depth.** At `clear` depth the C card is the lightest card that fills C (for example a SMART check). The plan picks the exact card.
- **Evaluator.** The non-expert judgment (SC-008) uses the approved evaluator in developer evals only, never at runtime (Principle V).
