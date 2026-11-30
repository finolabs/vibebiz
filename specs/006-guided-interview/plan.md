# Implementation Plan: A guided interview where frameworks lead every question

**Branch**: `006-guided-interview` | **Date**: 2026-11-30 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `specs/006-guided-interview/spec.md`

## Summary

Make outcome, critical and design thinking visible in every host session. The plan does four things:
- **Close the escapes.** Narrow "nobody can answer" to one definition. Make intake mandatory with a person present. End the turn on a plain-text round.
- **Front-load outcome and challenge.** Round 1 carries both, and the anti-sycophancy rules apply to every round.
- **Let frameworks lead the interview.** Card-before-`clear`, planning cards answered by the user, plain signposts, and a traced "weighed for you" list.
- **Add a floor round before any export with a person present.**

The evals then score these principles directly, on Claude and on Codex Default mode. The design decisions are in [research.md](research.md), the file changes in [data-model.md](data-model.md), and the behaviour contract in [contracts/interview-rules.md](contracts/interview-rules.md).

## Technical Context

**Language/Version**:
- Markdown instruction modules (`core/`, `src/skills/`, `packs/`) built into `.plugin-skills/` by `scripts/build_plugin.py`.
- Python 3 for checks (`scripts/checks/`) and the persona harness (`evals/persona/`, uv environment).
- Shell for the Codex protocol.

**Primary Dependencies**: none new. The persona harness keeps the Claude Agent SDK. The Codex protocol uses the installed `codex` CLI. The Jev evaluator is used only in developer evals.
**Storage**: the idea workspace files and `exports/data.json` (public contracts in spec 001).
**Testing**:
- `scripts/checks/test_*.py` (CI) and `package_check.py` on `examples/*/`.
- `evals/persona/test_*.py` (local).
- Eval suites 3, 8 and 10, the lens cases, and the new pushy/argumentative and Codex runs (paid; run only on Fio's yes).

**Target Platform**: Cowork, Claude Code, Codex (including the ChatGPT desktop app), Antigravity.
**Project Type**: skills-only plugin.
**Performance Goals**: none. The question budget and round size limits stay (four per round). The floor round sits outside the budget.
**Constraints**:
- Constitution I (plain Vietnamese, question tool, four per round), II (the `- Q:` Clarifications format), IV (no runtime scripts) and V (each behaviour change starts from a failing eval).
- `SKILL.md` stays under 3,000 words.
- Every source change regenerates `.plugin-skills/`.

**Scale/Scope**:
- About 25 instruction files.
- 41 cards gain `plain_goal`.
- `package_check.py` gains a trace check and `weighed[]`.
- The persona harness gains styles, a write log and principle metrics.
- A Codex protocol script is added.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Check | Result |
|---|---|---|
| I Non-Technical User First | Signposts and questions are plain words with a recommended answer. The floor round is ≤ 3 questions in one round. The draft offer changes for a present user: this amends I's draft clause. | **Amend** (FR-001, research R-01): the constitution changes in this feature, MINOR 1.5.0 |
| II Spec Kit Compatibility | The Clarifications `- Q:` prefix is unchanged; tags are trailing (R-03). | Pass |
| III Evidence Over Agreement | Widened: a failure reason in every round, not only challenge rounds. Dismissed risks stay in `decisions.md`, and `weighed[]` adds no facts (every item has a `ref`). | **Amend** (expanded guidance) |
| IV Self-Contained Runtime | Instructions only; no runtime script. `package_check.py` and the harness are developer tools. | Pass |
| V Eval-Proven Behavior | Each rule starts from a failing case: pushy persona, the round-1 scorer, the trace fixture, Codex protocol. | Pass, ordered first in tasks |
| VI Clean Repository | Fixtures and personas are fictional. | Pass |
| VII Docs Ship With Behavior | `docs/` (faq, quick-start), `help`'s map, README pair and CHANGELOG are updated in the same feature. | Pass, task required |

Post-design re-check: same results. The amendments are part of the feature (FR-001), not violations.

## Project Structure

### Documentation (this feature)

```text
specs/006-guided-interview/
├── spec.md
├── plan.md              # this file
├── research.md          # R-01..R-12 decisions
├── data-model.md        # Clarifications tags, coverage semantics, plain_goal, weighed[]
├── quickstart.md        # manual check per host
├── contracts/
│   └── interview-rules.md
└── checklists/requirements.md
```

### Source Code (repository root)

```text
.specify/memory/constitution.md         # new Principle I (core value), amended draft clause, III widened, 1.5.0
CLAUDE.md                               # opening statement; lines 29-30 narrowed / card rule
core/
├── ask-protocol.md     # §0/§5a end turn; §2 round-1 carve-out; §7 tags; §10 single "nobody" definition; §11 example
├── specify.md          # intake mandatory with a person present
├── router.md           # Follow anti-sycophancy; loop round-1 + close-round card rule; Frontier carve-out; depth/rules 2-6 (C card, signpost, planning cards); budget → package floor
├── anti-sycophancy.md  # rule 2 and §5 check apply to every round
├── clarify.md          # cannot set a lens category clear without a card
├── lenses/{problem-framing,outcome,challenge,solution-sketch}.md  # status rules + signpost + [card] tag; outcome round-1 light; challenge round-1 light
├── plan.md             # §6 drop "shaped from files"; §8 planning-card questions
├── package.md          # §2 floor round; §3 step 1 wording; §6/§11 weighed[] and check 10 trace
├── export-guidelines.md # weighed-for-you placement (appendix list, tech open questions)
├── writing-rules.md    # signpost exception to "names only in views"
└── companions.md, analyze.md, checklist.md  # point to §10; draft wording
src/skills/{idea,continue,package}/SKILL.md  # module lists (+anti-sycophancy), intake, draft wording
packs/frameworks/*.md                   # plain_goal on 41 cards
scripts/checks/
├── package_check.py    # weighed[] (optional key, ref resolves); framework trace check
├── round_rules.py      # signpost first line; export-before-round from a trace
├── test_package_check.py, test_round_rules.py, test_cards.py  # + fixtures
└── fixtures/package/invalid_framework_untraced/, valid*/spec.md tags
examples/000-giu-chan-khach-cu/          # tagged Clarifications, cards answered, weighed[]
evals/
├── persona/{run.py,turns.py,score.py,test_*.py}   # style, write log, principle metrics
├── fixtures/*.json                     # style field; pushy + argumentative fixtures
├── anti-sycophancy/                    # two pre-D cases
├── codex/default-mode.sh               # recorded Codex Default-mode protocol
├── routing/slides-request-to-package/  # (from fix branch) grader extended for the floor
└── RESULTS.md                          # T053 → gap; new rows
specs/001-idea-to-prd/{data-model.md,contracts/exports.md,contracts/workspace-files.md}
specs/003-multi-host/contracts/host-capabilities.md
specs/004-framework-library/contracts/framework-selection.md
docs/{faq,quick-start,commands}.md, README.md, README.vi.md, CHANGELOG.md
.plugin-skills/                         # regenerated
```

**Structure Decision**: an existing single plugin repository; no new top-level folders except `evals/codex/`.

## Phases and order

1. **Red first** (Principle V). Write these and see them fail on today's `main`:
   - pushy fixture and persona style;
   - write log and export-before-round metric;
   - round-1 composition metric;
   - `invalid_framework_untraced` fixture;
   - `round_rules.py` signpost test;
   - Codex protocol.
2. **Escapes** (IR-1 to IR-3): ask-protocol §10 as the single definition, specify, idea, router step 11, and every reader pointed at §10.
3. **Round 1 and challenge** (IR-4, IR-5): router Follow line, the Frontier carve-out, lens "round-1 light" modes, anti-sycophancy widening, the §11 example.
4. **Frameworks lead** (IR-6 to IR-8): status rules in router, lenses and clarify; planning cards; `[card]` tags; `plain_goal` on 41 cards; the signpost.
5. **Floor** (IR-9): package §2 and the draft wording across modules.
6. **Constitution and repo docs**: FR-001, CLAUDE.md, spec 001/003/004 contracts, `docs/`, README pair, CHANGELOG.
7. **After spec 005 merges** (IR-10, IR-11): `weighed[]`, the package_check trace, the example, `export-guidelines.md`.
8. **Evals**:
   - run suite 3 (plus new cases), the lens cases, persona suite 8 with the three styles on Claude, and the Codex protocol;
   - record the results and re-record T053.
   - These are paid runs and wait for Fio's yes.

**Preconditions**:
- Branch `claude/nice-blackburn-16ff01` merges before phase 2. This branch rebases on it (research R-12).
- Phase 7 waits for `feat/005-rich-export-layouts`.

**Depth gate**: tasks required. The work spans many seams, has ordering across two open branches, and amends the constitution.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
|---|---|---|
| Constitution amendment (I draft clause, III scope) | The owner's decisions R5/R6 change what Principle I promises a present user | Leaving I unchanged would make FR-002/003 contradict the constitution |
| Trailing tags in Clarifications | Code must prove card answers and floor topics (SC-002, SC-005, SC-006) | A separate answers file adds a public workspace file; untagged text cannot be checked |
