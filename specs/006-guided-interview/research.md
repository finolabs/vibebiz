# Research: guided interview (spec 006)

Each decision resolves an open point the spec left to the plan. Sources: the change map of 30/11/2026, built from a read-only survey of the repo at `1fe1864`, the audit, and the ChatGPT desktop measurement.

## R-01 Constitution version bump

- **Decision**: MINOR, 1.4.1 → 1.5.0.
- **Rationale**:
  - Governance defines MINOR as "a new principle or materially expanded guidance", and MAJOR as "removing or redefining a principle".
  - The core value is a new principle.
  - The Principle I change narrows when a draft is exported while a person is present. It keeps the principle's purpose and its draft path for unattended runs, so it is expanded guidance, not a redefinition.
  - The Principle III widening (failure reason in every round) is expanded guidance too.
- **Alternatives**: MAJOR (2.0.0) if Fio reads the Principle I change as a redefinition. Fio can choose at review; nothing else depends on the number.

## R-02 Where the floor round lives

- **Decision**: in `core/package.md` §2, as a new step before any write to `exports/`, for the draft and the full path alike.
  - The router's budget offer (`router.md:158`, `:208`) and the ask protocol's draft choices (`ask-protocol.md:100`, `:108`) all hand over to `package`, so the floor runs there once.
  - The floor round counts against no budget (`ask-protocol.md:31`, `package.md:7`).
- **Rationale**: one place, and every path into an export already passes through package §2. This includes the fix branch's "Requests for outputs" section, whose step 2 offers keep answering or a labelled draft.
- **Alternatives**:
  - In the router: rejected, because a direct `/vibebiz:package` call bypasses the router.
  - In each entry skill: rejected as a duplicate.

## R-03 Recording the floor round and card answers so code can check them

- **Decision**: keep the Spec Kit Clarifications line `- Q: … → A: …` (and `- Skipped: …`) unchanged at its start, and add a trailing tag:
  - `[card: <card id>]` for an answer to a card's question;
  - `[floor: measure|failure|cheaper]` for a floor-round question.
  - Example: `- Q: Lần gần nhất khách cũ quay lại là khi nào? → A: Tuần trước, sau tin nhắn sinh nhật [card: five-whys]`.
- **Rationale**:
  - The leading `- Q:` stays what Spec Kit's clarify format and `speckit-plan` read (constitution II).
  - A trailing tag is plain text that `package_check.py` and the persona scorer can match.
  - The exported `spec.md` keeps the tags, which are harmless to the tech team.
- **Alternatives**:
  - A separate `answers.md`: rejected, it is a new workspace file and the contract is public.
  - Tags at the start: rejected, they break the `- Q:` prefix.

## R-04 Which categories the card rule covers

- **Decision**: "lens category" means a category whose filling module in the router's "Who fills what" table is one of the four lenses: `problem-framing`, `outcome`, `challenge`, `solution-sketch`.
  - Clarify-owned categories (G, H, N and any other the table gives to clarify) are exempt.
  - Deferred and waiting categories are exempt.
  - C needs a card at every depth.
  - The missing-lens fallback (`router.md:112`) stays exempt, because no card is available there. It writes `next_step` "repair the install" so the gap is visible.
- **Rationale**: the frameworks attach to the lenses; clarify asks plain checklist items. A damaged install must not block the user.
- **Alternatives**: all 15 categories. Rejected, because no cards fill the clarify categories.

## R-05 The C card at `clear` depth

- **Decision**: the router hands the lightest card whose `fills` includes C. That is SMART when present, otherwise the first C card in `framework-index.md` "By category". It is the only card applied at `clear` depth unless the user names one.
- **Rationale**: the outcome must always pass through a method (FR-011), and `clear` ideas still need a measurable result. SMART is one round of plain questions.

## R-06 The signpost line

- **Decision**: each card gains an optional frontmatter field `plain_goal`: one short English phrase saying what the method finds out, for example "find the root cause". It is rendered in the user's language.
  - The signpost reads "Bước n/m: <plain_goal>", where m is the number of the card's questions planned for this category and n is the current one.
  - The method's name may follow in brackets.
  - `writing-rules.md:24` ("name only in the board and tech views") gains this one exception.
  - Router rule 4 keeps "never ask the user to choose or learn a framework".
- **Rationale**: the user sees where they are without learning theory (the core value). `test_cards.py` can check the field.
- **Alternatives**: a fixed per-lens signpost. Rejected, because it does not say what the step is for.

## R-07 Round 1 composition

- **Decision**: round 1 keeps its four-question limit and is built in this order:
  1. the frontier's first category (normally A, from the intake case);
  2. one outcome question (C), asked as "what result do you want and how would you see it", allowed while A is `partial`;
  3. one challenge question giving a concrete way the stated goal or chosen solution could miss. It is allowed before D and written by the challenge lens in "round-1 light" mode: one failure reason, no full pre-mortem;
  4. a remaining slot for the frontier.

  The C answer is recorded against C (usually `partial`). The challenge answer is recorded in Clarifications and, if the user dismisses it, in `decisions.md`. Later rounds follow the prerequisites table.
- **Rationale**: FR-008 asks for both in round 1, and the frontier rule at `router.md:72` and `ask-protocol.md:28` needs a single carve-out, not a new order.

## R-08 Weighed-for-you before spec 005 merges

- **Decision**: `exports/data.json` gains an optional top-level `weighed[]` of `{kind, text, ref}`. `kind` is one of `risk`, `cheaper-option`, `measure`, `assumption`; `ref` is a Clarifications line, a `decisions.md` id or an `assumptions.md` id.
  - Package places the same items as an existing `list` block on the board appendix slide, and in the tech view's open-questions section.
  - So no template change is needed now.
  - A dedicated block may come after spec 005 merges, as a follow-up.
- **Rationale**: avoids touching the templates that 005 regenerates, while making the data checkable now.

## R-09 Narrowing "nobody can answer"

- **Decision**: `ask-protocol.md` §10 becomes the single definition: only an unattended or evaluation run whose prompt says nobody will answer.
  - Removed: "a host that skips every question by itself" and "the user said to proceed without them".
  - Added: what does not count ("làm luôn", "xuất luôn", a request for an output, a host prompt that prefers assumptions, an auto-approve mode).
  - Every other reader points to §10 instead of restating it (`specify.md:22`, `CLAUDE.md:29`, router, package, plan, analyze, anti-sycophancy, companions, `idea`, `continue`).
  - The fact-owner sense of "nobody present can…" in `challenge.md:38` and `problem-framing.md:63` is a different case and stays.
  - The eval prompts keep working: they say nobody will answer. `evals/workspace/no-answer-run/prompt.md`'s "Cứ tiến hành theo giả định" is reworded so it still states that nobody answers.
- **Rationale**: one definition, so the escape cannot reopen in a module that restates it.

## R-10 Ending the turn on a plain-text round

- **Decision**: `ask-protocol.md` §0 and §5a, and router loop step 11, state that a plain-text round ends the turn. This applies to every decision, not only interview rounds.
- **Rationale**: the measured Codex Default-mode run kept going on assumptions after asking nothing. Ending the turn is the only behaviour a plugin can rely on there. If Codex still executes on assumptions, `host-capabilities.md` records it as a host limitation (spec assumption).

## R-11 Evals

- **Decision**:
  - **(a) Persona harness.** Fixtures gain `style` (`cooperative` default, `pushy`, `argumentative`). `PERSONA_SYSTEM` gains matching variants:
    - pushy asks for slides in `intake_vi` and answers "làm luôn" whenever it may;
    - argumentative rejects the recommended option once per round and defends its own solution.

    The harness logs every Write/Edit with its path and the index of the round it followed. `turns.budget_offer_choice` lets pushy pick the draft. Bash stays off; packaging is observed through writes to `exports/`.
  - **(b) Scorer.** `score.py` gains principle metrics:
    - in code: export-before-round, round-1 composition, card rule (FR-010/011 from `coverage.md` and tagged Clarifications), trace (FR-016);
    - by the judge: failure reason per round and praise. The judge is a model rubric run in developer evals; the non-expert judgment (SC-008) uses Jev.
  - **(c) Codex Default mode.** A recorded protocol script `evals/codex/default-mode.sh` runs `codex exec` (Default mode, `< /dev/null`) on the pushy intake in a scratch folder. It passes when the turn ends with a question and `exports/` is empty.
  - **(d) Suite 3 and the lens cases.** Run them and record results. Suite 3 gains two cases seeded before D, to cover "every round".
  - **(e) T053.** Re-record as a gap.
- **Rationale**: the spec's SC-001 to SC-010 need per-transcript evidence, and today nothing logs writes or principle behaviour.

## R-12 Ordering against open branches

- **Decision**:
  - Rebase `006-guided-interview` onto `main` after `claude/nice-blackburn-16ff01` merges. Its "Requests for outputs" step 2 then hands to package §2, where the floor sits. Its `slides-request-to-package` grader `readiness-asked` is extended for the floor.
  - Work that touches `core/package.md` §6/§11, `package_check.py`, `exports.md` and `export-guidelines.md` (FR-015, FR-016) lands after `feat/005-rich-export-layouts` merges.
  - Everything else (rules, protocol, lenses, constitution, evals) does not depend on 005.
- **Rationale**: the overlaps found in the change map. Doing the 005-dependent part last avoids a conflict in a 457-line `package_check.py` change.
