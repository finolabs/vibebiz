# Feature Specification: Token budget

**Feature Branch**: `claude/010-token-budget-d46589` (the worktree's branch; no `010-token-budget` branch exists, and none was created)

**Created**: 2026-12-11

**Status**: Approved by Fio on 2026-12-11 ("ok" to the budgets and the edit order, relayed by the coordinator), after Q1 and Q2 were settled the same day

**Input**: Brief from the coordinating session, relaying Fio's decision of 11/12/2026: "vibebiz phải giảm hao phí token cho người dùng nhiều nhất có thể, giảm 100% luôn". Agreed reading: zero model tokens on anything a script or a lookup can do; tokens are spent only where judgement is needed. Fio approved a separate spec for the whole product ("Duyệt cả hai").

Supporting files: [baseline.md](baseline.md) (what each skill loads today, in words), [findings.md](findings.md) (where the words go and what can leave the path).

## Background

A vibebiz session spends the user's tokens on two things: the guidance the agent reads, and the work it does. Today the guidance is large and is read whole. A first `idea` session of three rounds loads about 60,000–70,000 words of guidance (≈ 81,000–95,000 tokens) before the user's own data, and every later model call in the session sends it again (baseline §3). The six entry skills' typical paths sum to 123,640 words (baseline §2).

The audit (findings) shows that pruning duplicates and no-ops saves only 6–7 %. The large costs come from how material is loaded: every module is read whole whatever branch the session is on; every framework card on a lens row is read to choose one; the working page pulls in the packaging guidance; and the agent does mechanical work (table of contents, status rows, coverage counts, card eligibility) by reading the rules for it and applying them by hand.

Packaging is out of scope: spec 009 User Story 9 and FR-031 own the export path (`core/export-guidelines.md`, `core/package.md` §7–§9b, `src/templates/exports/`, and the mapping, assembly, fit and package check). This spec covers everything else.

## Settled Decisions

1. **Cut as far as possible** (Fio, 11/12/2026): "giảm 100% luôn". Read as: zero model tokens on deterministic work; guidance loaded only on the branch that needs it.
2. **A separate spec for the whole product** (Fio, 11/12/2026, "Duyệt cả hai"), not overlapping spec 009's packaging work.
3. **Scripts stay optional** (constitution Principle V): every saving keeps a path that works with no shell, as in claude.ai chat, Cowork on the web or a phone, and Drive mode.
4. **Strategic logic is never cut; only mechanical cost is** (Fio, 11/12/2026, relayed by the coordinator): "Vẫn phải đảm bảo tính định hướng của logic chiến lược vì đây là giá trị của vibebiz, đồng thời phải tạo được deck/docs đẹp như các thiết kế mới mà token phải ít tốn kém nhất." Kept as the model's work, and never removed or weakened: the framework-led questions (spec 004 card selection and the gap-driven order of the frontier), the outcome and its measure asked from round 1, the challenge and failure reason in every round (anti-sycophancy), the readiness and open-question logic, the Pyramid/SCQA story order, and the wording the user reads. A judgement step may only be made cheaper to load. What may be cut: duplicated rules, no-ops, material every turn loads but only some branches need, and lookups, index rebuilds and checks that code can do. Every candidate cut in [baseline.md](baseline.md) §5 is marked **judgement** or **mechanical** accordingly.

5. **Boundary with spec 009** (Fio, 2026-12-11, "Duyệt cả Q1 và Q2"): spec 010 owns `core/package.md` §1–§5, §10, §12, §13 and the `plan`, `checklist` and `analyze` modules. Spec 009 owns `core/package.md` §6–§9b and §11, and `core/export-guidelines.md`.
6. **An optional reference command for the interview skills** (Fio, 2026-12-11, same answer): `idea`, `continue` and `status` may call an optional reference command at runtime, with build-time tables first, and every step keeps a path without a shell (constitution 1.8.1, Principle V, on branch `009-template-redesign`).
7. **Review the skills with writing-for-agents** (Fio, 2026-12-11, "Dùng /writing-for-agents để review các SKILLs"): the six `SKILL.md` are reviewed against the skill; the findings are in [findings.md](findings.md) "S. Skill review" and mapped to the requirements below.

8. **Budgets approved as written** (Fio, 2026-12-11, "ok"): SC-001 to SC-006 and FR-021 (the six `SKILL.md` at most 6,300 words) hold as written below. Amended (Fio, 2026-12-12, "Nâng ngân sách"): after two cut passes `idea`, `continue` and `package` still carried judgement rules that run every round, so their SC-001 budgets rose to 19,500, 18,000 and 25,000 (`baseline.md`).
9. **Edit order: spec 009 first, then spec 010** (Fio, 2026-12-11, same answer): spec 009 lands first. Spec 010 edits `src/skills/package/SKILL.md` (findings S19, S20: the section map and the stop states) only after 009 merges, on top of it. Every other cut may start at once.

## Clarifications

### Session 2026-12-11

- Q: Who owns `core/package.md` outside §7–§9b? → A: Settled Decision 5.
- Q: May the interview skills call an optional runtime command? → A: Settled Decision 6.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - An interview round carries only what the round needs (Priority: P1)

A sales director answers questions in `idea` or `continue`. Each round, the agent holds the rules every round needs, the lens and the one card chosen for each category in the round, and nothing for branches the session is not on (Drive mode, nobody to answer, a board outcome, a request for slides, a second idea in the input). Framework cards are chosen from an index that carries each card's selection facts; only the chosen card is opened.

**Why this priority**: The interview is where users spend most of their sessions, and its load is carried through every model call of the session. The largest cuts are here: card reading (4,000–6,000 words a round), branch-only sections (≈ 6,500 a session), and the packaging guidance the working page pulls in (16,040 a session, shared with spec 009).

**Independent Test**: Run the fictional example through intake and three rounds with a scripted answerer; record every guidance file the agent opened and its words, before and after.

**Acceptance Scenarios**:

1. **Given** a round with two categories, **When** the agent picks cards, **Then** it reads the index rows for those categories and opens at most one card per category; it opens no card it does not hand over.
2. **Given** a local folder and a person answering, **When** `idea` runs to its first question, **Then** no Drive, nobody-to-answer, board-outcome, revisit, two-ideas or output-request guidance is in context.
3. **Given** the session reaches a branch (the user asks for slides, contradicts an earlier answer, dismisses a risk), **When** that happens, **Then** the agent opens the branch's reference by its pointer and follows it as before.
4. **Given** spec 009 has landed its per-part guides, **When** the working page is made or updated, **Then** the agent loads only the guides of the blocks the page uses, not `export-guidelines.md` or `package.md` whole.

---

### User Story 2 - Mechanical work costs no model tokens (Priority: P1)

Where the session has a shell, deterministic steps run as a command and the agent reads only its short result: rebuilding the table of contents, listing the ideas for `status`, counting coverage and writing its table, and working out which categories are askable and which cards are eligible. Where a lookup can be computed when the plugin is built, it ships as a table and no command is needed at all. Where the session has no shell, the agent follows a short rule loaded only at that step.

**Why this priority**: This is the literal reading of "giảm 100%": a step that needs no judgement should not be done by the model. The table of contents alone is rebuilt after every write, so every round.

**Independent Test**: In a session with a shell, run `status` on a workspace of three ideas and one round of `continue`; check that the transcript shows command summaries and no model-written table of contents, status rows or coverage table. Repeat without a shell and check that the files written are identical.

**Acceptance Scenarios**:

1. **Given** a shell, **When** a round writes the idea's files, **Then** the table of contents and the coverage table are rebuilt by the command and the agent reads a summary of at most a few lines.
2. **Given** no shell, **When** the same round runs, **Then** the agent follows the short rule for each step and writes files identical to the command's.
3. **Given** a card index built at build time, **When** the router needs the eligible cards for a category, **Then** it reads them from the index without opening any card.
4. **Given** a command fails or is missing, **When** the step runs, **Then** the agent falls back to the rule without telling the user about commands, paths or files.

---

### User Story 3 - Small skills stay small (Priority: P2)

`status`, `constitution` and `help` answer short requests. They load only what their request needs: `help` opens the one answer that fits, not a whole docs page; `constitution` loads its optional steps (strategy map, company colour) only when the user takes them; `status` reads the command's rows or one short rule.

**Why this priority**: These skills are used often for small things; today `help` reads up to 5,453 words to answer one question and `constitution` carries 13,170 words for four questions.

**Independent Test**: Ask `help` five questions from the help eval suite and run `constitution` with and without its optional steps; record the guidance words opened per request.

**Acceptance Scenarios**:

1. **Given** a question about one status, **When** `help` answers, **Then** it opens the docs' question index and the one answer it cites.
2. **Given** the user records ground rules without a company colour, **When** `constitution` runs, **Then** the colour guidance is never opened.

---

### User Story 4 - Every session pays less for being installed (Priority: P2)

The six skill descriptions are read by the host in every session where vibebiz is installed, used or not. They carry one trigger per branch, in the fewest words that still route every request correctly.

**Why this priority**: 607 words on every session of every user; the smallest per-session cost but the widest.

**Independent Test**: Run the routing suite (suite 1) before and after.

**Acceptance Scenarios**:

1. **Given** the shortened descriptions, **When** the routing suite runs, **Then** it passes at 100 % as before.

---

### User Story 5 - Nothing is lost (Priority: P1)

Every rule that is removed, moved, merged or replaced by a command or a table is traced: its old place, its new place or the reason it was removed, and the eval or check that covers it. The interview behaves as before on every existing eval suite, and with no shell it still works end to end.

**Why this priority**: The rules encode Fio's decisions; a token cut that drops one silently is a regression the user pays for in a worse interview.

**Independent Test**: Check the trace against a diff of every rule-bearing line; run the eval suites named in SC-008 before and after; run the fictional example once with no shell.

**Acceptance Scenarios**:

1. **Given** the trace, **When** any rule-bearing line of the old modules is looked up, **Then** it has exactly one disposition: kept, moved (new place), merged (owner), replaced (command or table, plus its no-shell rule), or removed (reason: duplicate of the owner, or no-op).
2. **Given** a session with no shell, **When** the fictional example runs from intake to a draft, **Then** every step completes and the files match those of a session with a shell.

---

### User Story 6 - Budgets hold after this spec (Priority: P3)

Each entry skill has a word budget for its always-loaded path and for its per-round increment. The build reports each skill's words against its budget and fails when one is exceeded, so later features cannot regrow the load without a decision.

**Why this priority**: Without a guard, guidance regrows by sediment (writing-for-agents "Pruning"); every spec since 001 has added words.

**Independent Test**: Add 500 words to a module on a skill's always-loaded path and run the build check.

**Acceptance Scenarios**:

1. **Given** a module grows past its skill's budget, **When** the build check runs, **Then** it fails and names the skill, its budget and its words.

### Edge Cases

- A host whose file tool truncates or pages a long file: the split references must each fit one read.
- A session that moves from a local folder to Drive mid-run: the Drive reference is opened at that point, not preloaded.
- A round that touches four categories: the per-round increment may exceed its typical budget; the budget is for two categories, and four still opens only one card each.
- A card the user asks for by name: the agent opens that card directly, outside eligibility.
- A command that returns output the agent cannot parse: fall back to the rule (US2 scenario 4).
- Spec 009 not yet landed: US1 scenario 4 waits; the rest of this spec ships without it, and the interview budget in SC-002 is measured both with and without the working page's packaging load.
- The rule trace shows a rule that no eval covers: it is listed as uncovered, not removed.

## Requirements *(mandatory)*

### Functional Requirements

**Loading**

- **FR-001**: Each `core/` module MUST keep in its main file only what every path through it needs, and move each branch (Drive mode, no question tool, nobody to answer, every question skipped, a board outcome, a tech review, a reopen, a revisit, a framework asked by name, two ideas in one, a whole plan at intake, contradictions, findings from analysis, feedback on outputs, requests for outputs, readiness, close of the run, first use, optional steps) into a reference reached by a pointer that names the branch's trigger.
- **FR-002**: A pointer MUST name its trigger in the words the session will see (the user's request, a status, a host capability), so the agent opens the reference when the branch is reached and not before.
- **FR-003**: Worked examples and sample dialogues MUST move to an on-demand example file; exact messages the user must see word for word stay inline.
- **FR-004**: Every rule MUST live in one place: the duplicates in findings F6 are removed in favour of their owner, and the `SKILL.md` preambles shrink to pointers.
- **FR-005**: Sentences that do not change the model's behaviour against its default (findings F8) MUST be removed; a sentence that encodes a vibebiz decision (a word list, a threshold, an exact message) is not a no-op.
- **FR-006**: A lens MUST name the card that owns a technique instead of restating it (findings F5).
- **FR-007**: `help` MUST answer from a question index over the shipped docs and open only the answer it cites; the docs keep their content and their user-facing wording.
- **FR-008**: The six skill descriptions MUST carry one trigger per branch and no restated identity, under the budget in SC-006.

**Cards**

- **FR-009**: The framework index MUST carry, for every card, its selection facts (lens, categories filled, needs, instead of, feeds and fed by, one line on when to use it and one on when not to), generated at build time from the cards; the router MUST select from the index rows of the round's categories and open only the card it hands over.

**Working page**

- **FR-010**: After spec 009 lands its per-part guides, `working-page.md` MUST load only the guides of the blocks the page uses and the reference command's summary, never `export-guidelines.md` or `package.md` whole. Until then, this requirement is pending and SC-002 is reported both with and without that load.

**Mechanical work**

- **FR-011**: Where the session has a shell, the table of contents rebuild, the `status` rows, the coverage count and table, the askable frontier and card eligibility MUST run as an optional reference command, and the agent MUST read only its summary.
- **FR-012**: A lookup that depends only on the plugin's own files (prerequisite table, card selection facts) MUST be computed at build time and shipped as a table, needing no shell.
- **FR-013**: Every step in FR-011 MUST keep a short rule for sessions without a shell, loaded only on that path, producing files identical to the command's.
- **FR-014**: Any command the plugin calls at runtime MUST exist inside the built skill's own folder; no runtime step may name a path that an installed plugin does not have.

**Judgement and trace**

- **FR-015**: No change may remove or weaken a judgement step (Settled Decision 4): the framework-led questions, including the choice among eligible cards and the gap-driven order of the frontier; the outcome and its measure asked from round 1; the challenge and concrete failure reason in every round; readiness and the open-question logic (owner, later through `continue`); contradictions; the Pyramid/SCQA story order where the interview feeds packaging; and the wording the user reads. A judgement step may be moved behind a pointer that fires on its trigger, never dropped or turned into a lookup.
- **FR-015a**: Every candidate cut MUST be classed before it is made: **mechanical** (moved to a command, a build-time table or removed as a duplicate or no-op) or **judgement** (kept as the model's work and only made cheaper to load). A cut whose class is unclear is treated as judgement.
- **FR-016**: Every rule-bearing line removed, moved, merged or replaced MUST appear in a rule trace with its disposition (kept, moved, merged, replaced, removed) and its new place or reason, and the eval or check that covers it, or "uncovered".
- **FR-017**: The build MUST report each entry skill's always-loaded and per-round words against its budget and fail when a budget is exceeded.
- **FR-018**: User-facing behaviour MUST stay unchanged: the same questions, files, workspace contract (`contracts/workspace-files.md`), outputs and language.

**Skill files** (findings "S. Skill review")

- **FR-019**: Every numbered step of an entry skill's `SKILL.md` MUST end on a checkable completion criterion ("Done when …").
- **FR-020**: Each guardrail MUST be stated once, positively, where it binds, with the target behaviour named; a prohibition stays only where it cannot be phrased positively, and then beside its positive target. A skill's Refusals keep only what answers a user's out-of-scope request.
- **FR-021**: The six `SKILL.md` (description and body) MUST total at most 6,300 words, against 9,899 today (−36 %), with completion criteria included.

### Key Entities

- **Load path**: for one entry skill and one branch, the ordered list of guidance files (or file parts) the agent opens, with their words. The baseline and the budgets are expressed per load path.
- **Budget**: the maximum words of a skill's always-loaded path and of its per-round increment, checked at build.
- **Branch reference**: a file holding one branch's rules, reached by a pointer from the main module.
- **Card index row**: one card's selection facts, generated from its frontmatter at build time.
- **Rule trace**: one row per rule-bearing line: old place, disposition, new place or reason, covering eval or check.

## Success Criteria *(mandatory)*

Budgets approved by Fio on 2026-12-11 (Settled Decision 8); words are counted as in [baseline.md](baseline.md).

### Measurable Outcomes

- **SC-001**: The always-loaded path of each entry skill (its `SKILL.md` and the modules every path through it opens) falls to: `idea` ≤ 19,500 words (from 27,771, −30 %), `continue` ≤ 18,000 (from 26,660, −32 %), `status` ≤ 4,000 (from 8,973, −55 %), `package` without the export path ≤ 25,000 (from 37,266, −33 %), `constitution` ≤ 6,500 (from 13,170, −51 %), `help` ≤ 4,500 per question (from 9,800, −54 %).
- **SC-002**: A first `idea` session of intake and three rounds of two categories loads at most 30,000 guidance words, against 60,000–70,000 today (−50 % or more), with spec 009's per-part guides in place; without them, at most 46,000.
- **SC-003**: An interview round opens at most one card per category and at most 4,000 new guidance words for a two-category round (from 6,000–7,500 in cards alone).
- **SC-004**: With a shell, the model writes zero words of the table of contents, the `status` rows and the coverage table: the transcript shows only command summaries for them.
- **SC-005**: Without a shell, the same session completes and writes files identical to the session with a shell.
- **SC-006**: The six skill descriptions total at most 420 words (from 607).
- **SC-007**: The rule trace accounts for 100 % of rule-bearing lines removed, moved, merged or replaced; no rule is dropped without a disposition.
- **SC-008**: Interview and packaging quality stay unchanged, **checked per cut**: each cut (one module split, one dedupe pass, one command) runs the eval suites that cover the modules it touches, and all of them run before merge, at the thresholds of spec 001 Appendix I: routing 100 %, question protocol 100 %, anti-sycophancy ≥ 90 % caught and ≤ 20 % false alarms, vague terms ≥ 95 %, Spec Kit compatibility with no manual edits, package check 100 %, table of contents 100 %, simulated sessions ≥ 85 % of key facts in four sessions or fewer, help ≥ 90 % routing with zero inventions, frameworks ≥ 90 %. A suite that drops below its threshold or below its baseline pass rate reverts the cut.
- **SC-008a**: The strategic checks pass at the same rate before and after: framework trace (every clear lens category traced to an answered card question), the outcome and measure asked in round 1, a concrete failure reason in every round, open questions with owners, and the answer-first story order on the packaged views.
- **SC-009**: On the simulated-session suite, input tokens per session fall by at least 40 % against a run of the same suite on the baseline commit.
- **SC-010**: The build check fails on any skill over its budget, and passes on the delivered tree.

## Assumptions

- Words are the budget unit because they can be counted in the repository without a paid run; tokens are estimated at 1.35 per word and measured once, by SC-009, on the simulated-session suite.
- Every host reads a module whole when told to load it; a split into references is the only way to load part of one.
- "Always-loaded path" means the files every path through a skill opens; a branch reference counts only on its branch.
- The baseline for SC-009 is a fresh run of suite 8 on `9b6c009`, run once before the change and once after, with Fio's yes for the paid runs.
- Spec 009's per-part guides and reference command land on their own schedule; FR-010 and the with-guides figure of SC-002 wait for them.
- The workspace contract, the eval cases and the fictional example stay unchanged; only guidance files, the build and development checks change.
- The Vietnamese word lists in writing-rules stay on the path: Vietnamese is the default language, and the lists are decisions.
