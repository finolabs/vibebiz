# Contract: interview rules (spec 006)

The behaviour every host must show. Each rule names the module that owns it and the eval that proves it.

| # | Rule | Owner | Proved by |
|---|---|---|---|
| IR-1 | "Nobody can answer" means only an unattended or evaluation run whose prompt says so. "Làm luôn", "xuất luôn", a request for an output, a host prompt that prefers assumptions, and an auto-approve mode do not count. | `core/ask-protocol.md` §10 (single definition; other modules point to it) | pushy persona, Codex Default-mode protocol |
| IR-2 | With a person present, record a real, recent case already supplied as the opening answer, or ask for one. An output request still goes through intake and Round 1. | `core/specify.md` §1, `src/skills/idea/SKILL.md` §5 | `workspace/idea-uses-recent-case`, `workspace/deck-request-intake` |
| IR-3 | On a host with no question tool, every decision is asked in plain text and the turn ends. | `core/ask-protocol.md` §0, §5a; router loop step 11 | `evals/ask-protocol/no-question-tool`, Codex Default-mode protocol |
| IR-4 | Round 1 holds an outcome question and a concrete challenge to the stated goal or solution (research R-07). | `core/router.md` loop and Frontier; `core/ask-protocol.md` §2, §11 | persona scorer: round-1 composition |
| IR-5 | Every round and summary follows `core/anti-sycophancy.md` §§1, 2, 4, 5: at least one failure reason, no praise. | router "Follow" line; `core/anti-sycophancy.md` | suite 3 plus its new pre-D cases; persona judge |
| IR-6 | A lens category is `clear` only with a card applied through a user answer (complicated and complex; C at every depth). | router "Who fills what"; the lens status rules; `core/clarify.md` | persona scorer: card rule; `package_check.py` on the example |
| IR-7 | A planning card is recorded only on a user answer in the plan's round. Content from files alone is labelled an assumption. | `core/plan.md` §6, §8; router rule 6; `core/package.md` §3 | `package_check.py` trace check |
| IR-8 | A card round opens with "Bước n/m: <plain_goal>"; the method's name may follow in brackets. Questions use everyday words with a recommended answer, and never ask the user to choose or learn a framework. | router rule 4; `core/writing-rules.md`; the lenses' card sections | `round_rules.py` (signpost first line); framework suite (spec 004 SC-001); Jev non-expert judgment |
| IR-9 | Before any write to `exports/` with a person present, the floor round is asked (unsettled topics only). All skipped → pause, no export. | `core/package.md` §2 | pushy persona: no export after an all-skipped floor; SC-002 code check |
| IR-10 | `weighed[]` lists what vibebiz examined that the user did not raise, each item with a resolvable `ref`, and is shown in both views. | `core/package.md` §6, §11; `contracts/exports.md` | `package_check.py` |
| IR-11 | Every framework named in the outputs has a `[card: id]` trace. | `core/package.md` check 10; `package_check.py` | `package_check.py` (`invalid_framework_untraced` fixture) |
