# Baseline: guidance words an agent loads, per entry skill

**Measured**: 2026-12-11, on `main` at `9b6c009` (built tree `.plugin-skills/`, generated from `src/`, `core/`, `templates/`, `packs/`).
**Method**: whitespace word count (`len(text.split())`) of each file a skill's `SKILL.md` tells the agent to load on its typical path. Every module is loaded whole: each `SKILL.md` says "Load each module from this skill's own folder when its step starts", and no module is split into parts an agent can load alone. No paid evals ran; this counts what the agent must read, not what a session spent.
**Token estimate**: English instruction prose runs about 1.35 tokens per word on Claude tokenizers; the token column uses that factor and is an estimate. Vietnamese examples inside modules run higher.
**Out of scope**: `core/export-guidelines.md` (5,068 words), `core/package.md` §7–§9b (3,344 words) and `src/templates/exports/`: spec 009 User Story 9 owns them.

## Why loaded words cost more than once

A module the agent reads stays in the conversation. On hosts with an agent loop (Cowork, Claude Code, Codex, Antigravity) every later model call in that session sends it again: as cached input where the host caches, as full input where it does not. A 28,000-word load in an interview of 8 rounds, each round taking roughly 4–8 model calls (question, answers, file writes, page update), is carried through some 30–60 calls. A word cut from the always-loaded path is saved on every one of those calls; a word cut from a branch is saved only when that branch runs.

## 1. Always loaded, in every session where vibebiz is installed

| Item | Words |
|---|---:|
| Six skill descriptions (frontmatter `description`, read by the host to pick a skill) | 607 |

This cost falls on every session of every user who installed the plugin, including sessions that never use vibebiz.

## 2. Per entry skill, typical path (local folder, person present)

| Skill | `SKILL.md` body | Modules loaded on the typical path | Other files | **Total words** | ≈ tokens |
|---|---:|---|---:|---:|---:|
| `idea` | 1,119 | workspace 3,286 · writing-rules 2,520 · ask-protocol 4,331 · specify 1,614 · router 8,748 · anti-sycophancy 1,608 · clarify 2,080 · working-page 2,465 | — | **27,771** | 37,500 |
| `continue` (resume) | 1,622 | workspace 3,286 · writing-rules 2,520 · ask-protocol 4,331 · router 8,748 · anti-sycophancy 1,608 · clarify 2,080 · working-page 2,465 | — | **26,660** | 36,000 |
| `continue` (board outcome, presented, reopen, tech review) | 1,622 | as resume, plus outcomes 1,757 | — | **28,417** | 38,400 |
| `status` | 953 | workspace 3,286 · writing-rules 2,520 | `index.html` template 2,214 | **8,973** | 12,100 |
| `package` (excluding the export path) | 1,052 | workspace 3,286 · writing-rules 2,520 · ask-protocol 4,331 · anti-sycophancy 1,608 · router 8,748 · plan 3,922 · checklist 1,887 · analyze 2,284 | `package.md` §1–§6, §10–§13: 7,628 | **37,266** | 50,300 |
| `constitution` | 2,719 | workspace 3,286 · writing-rules 2,520 · ask-protocol 4,331 | `constitution.md` template 314 | **13,170** | 17,800 |
| `help` (one docs page) | 1,827 | writing-rules 2,520 | `docs/faq.md` 5,453 (the largest page; the others are 998–3,404) | **9,800** | 13,200 |
| **Sum of the six typical paths** | | | | **123,640** | 166,900 |

**Drive mode** adds `drive-workspace` (3,598 words) to every skill above. **Help on connecting a companion** adds `companions` (2,364).
**Package with the export path** adds, under spec 009: `export-guidelines` 5,068 and `package.md` §7–§9b 3,344, for 45,678 words before any part guide or template.

## 3. Per interview round (`idea`, `continue`)

The table in §2 counts only the modules each `SKILL.md` lists. Three more loads ride on every interview round:

| Item | Words | When |
|---|---:|---|
| the lens module for each category in the round (`core/lenses/`: problem-framing 2,243 · outcome 2,837 · challenge 3,863 · solution-sketch 3,525; 12,468 in all) | 2,243–3,863 each | handed a category by the router ("Who fills what"); a round of two categories usually opens two lenses, and by the third round most sessions hold all four |
| `working-page.md` "Loads": `export-guidelines.md` 5,068 and `package.md` (read whole for its §7 step 4) 10,972 | 16,040 | the first page update, after intake; then in context for the rest of the session. **Owned by spec 009**, but paid on the interview path |
| `packs/framework-index.md` | 1,305 | every round: router "The loop" step 8 looks each category up |
| every card listed for the category's lens row, not only the chosen one (router "The loop" step 8: "read the file of every card listed there") | 1,260–3,987 per category (A 2,957 · C 3,762 · D 3,680 · E 3,675 · J 2,435 · K 3,987) | per category in the round; a two-category round reads about 5–11 cards, 6,000–7,500 words |
| `packs/frameworks/cynefin.md` | 993 | once, to set the depth (router "Depth") |
| retail packs (`retail-fashion/*` 328–585 per file; `ai-patterns-retail/patterns.md` 1,308) | up to 4,300 | when a lens needs retail facts or an AI pattern |
| the idea's own files (`coverage.md`, `spec.md`, `decisions.md`, `assumptions.md`, `open-questions.md`, `glossary.md`) | from 2,700 (the empty templates), growing | read at the start of the run; the user's data, not guidance |

Card selection itself needs only a card's frontmatter and its "When to use" and "When not to use" lines, about 150–200 of its 451–993 words.

**A realistic first `idea` session, three rounds of two categories:**

| Load | Words |
|---|---:|
| `SKILL.md` and listed modules (§2) | 27,771 |
| two to four lenses | 6,000–12,468 |
| working-page's loads (spec 009 files) | 16,040 |
| framework index and Cynefin | 2,298 |
| distinct cards read over three rounds (about 12–18 of them) | 8,000–12,000 |
| **Total guidance** | **≈ 60,000–70,000 words (≈ 81,000–95,000 tokens)** |

Each of these stays in context and is sent again on every later model call of the session (see "Why loaded words cost more than once").

## 4. Module sizes (all of `core/`, words)

| Module | Words | Loaded by |
|---|---:|---|
| package (whole) | 10,972 | package (§7–§9b are spec 009's) |
| router | 8,748 | idea, continue, package |
| export-guidelines | 5,068 | package (spec 009) |
| ask-protocol | 4,331 | idea, continue, package, constitution |
| plan | 3,922 | package |
| drive-workspace | 3,598 | every skill, Drive mode only |
| workspace | 3,286 | every skill except help |
| writing-rules | 2,520 | every skill |
| working-page | 2,465 | idea, continue |
| companions | 2,364 | help, package |
| analyze | 2,284 | package |
| clarify | 2,080 | idea, continue (through the router) |
| checklist | 1,887 | package |
| outcomes | 1,757 | continue (outcome branches) |
| specify | 1,614 | idea |
| anti-sycophancy | 1,608 | idea, continue, package |
| **total `core/`** | **58,504** | |

Largest sections of the always-loaded modules (words): router "Frameworks" 1,240, "Frontier" 1,179, "The loop" 819, "Depth" 744, "Readiness" 639, "Facts before questions" 571; ask-protocol §3 "How to write a tool question" 756, §7 "Write back after every round" 659, §11 "Worked example" 510, §10 "Nobody to answer" 396; writing-rules §4 "Vietnamese style" 879, §3 "Vague terms" 593, §2 "Plain language" 573; workspace §1 "Choose where the workspace lives" 809, §7 "Rebuild the table of contents" 669; working-page §5 "One update" 739.

## 5. Candidate cuts, classed

Fio, 11/12/2026: strategic logic stays; only mechanical cost is cut (spec Settled Decision 4). **Mechanical**: the step needs no judgement; move it to a command or a build-time table, or remove it as a duplicate or no-op. **Judgement**: the step carries strategic logic; keep it as the model's work and only make it cheaper to load (a pointer that fires on its trigger). Details and sources in [findings.md](findings.md).

| # | Candidate cut | Words saved | Kind | What happens |
|---|---|---:|---|---|
| F1a | Card eligibility (open gap, fills, needs, instead_of, depth; router "Frameworks" rules 1–3, 8) | ≈ 600 of rule text, plus the reads below | mechanical | build-time index rows; the router reads eligible cards from the index |
| F1b | Reading every card on the lens row to choose one | 4,000–6,000 per round | mechanical (the reading) | open only the chosen card |
| F1c | Choosing among eligible cards, and the gap-driven order (spec 004) | — | **judgement** | kept as the model's choice, from the index rows |
| F2 | `export-guidelines` and `package.md` loaded whole for the working page | 16,040 per session | mechanical (the load) | per-part guides after spec 009; block content stays the model's |
| F3a | Drive mode, no question tool, every question skipped, nobody to answer, host mapping, first use, other languages, Drive packaging | ≈ 3,300 | mechanical (branch routing) | branch references opened on their trigger |
| F3b | Router "Readiness", "Contradictions", "Findings from analyze", "Feedback on the outputs", "Changes from the board", "Requests for outputs", "Two ideas in one", "Close the run", revisit and named cards | ≈ 3,800 | **judgement** | kept whole; loaded when the branch is reached |
| F3c | anti-sycophancy §4 dismissed risk; challenge §4.6 ground rules; outcome §6 OKR link; outcomes §3, §6; `continue` §2–§3 events; `constitution` §5, §5a | ≈ 3,300 | **judgement** | kept whole; loaded on their trigger |
| F3d | `docs/faq.md` read whole to answer one question | up to 5,000 per `help` turn | mechanical (the lookup) | a question index opens one answer |
| F4a | Table of contents rebuild after every write | 659 + 318 + 58 of rule text, plus the writing | mechanical | command; short rule without a shell |
| F4b | `status` rows | ≈ 600 | mechanical | command rows; §4's wording stays the model's |
| F4c | Coverage count and body table | ≈ 500 | mechanical | command; short rule without a shell |
| F4d | Frontier prerequisites (which codes are askable) | part of 1,177 | mechanical | build-time prerequisite table |
| F4e | Frontier waiting and direction rules, ranking the askable codes | — | **judgement** | kept |
| F4f | Folder number and slug; budget arithmetic | — | mechanical, but short | kept as rules; not worth a command |
| F5 | Lenses restating five whys, fishbone, pre-mortem, assumption map, cost of inaction, pilot, driver tree | ≈ 1,160 | mechanical (duplicate) | the lens names the card; the card keeps the technique |
| F6 | Duplicated rules (preambles, storage check, language, nobody to answer, no praise, numbers with source) | ≈ 1,450 | mechanical (duplicate) | one owner each; the rule stays in force |
| F7 | Worked examples (ask-protocol §11, `constitution` samples, anti-sycophancy extra rows) | ≈ 1,350 | **judgement** (they teach question writing) | moved to an on-demand example file; exact messages stay inline |
| F8 | No-ops and module **Reads** / **Used by** lines | 360–810 | mechanical (no-op) | removed after checking no check parses them |
| F9 | Skill descriptions | ≈ 190 | mechanical (wording) | one trigger per branch, held to the routing suite |
| — | Outcome and measure asked from round 1; challenge and failure reason in every round; open questions with owners; Pyramid/SCQA order | — | **judgement** | never cut (spec FR-015) |

## 6. Reproduce

```bash
python3 - <<'EOF'
import re
R='.plugin-skills'
w=lambda p: len(open(p).read().split())
for s in ['idea','continue','status','package','constitution','help']:
    t=open(f'{R}/{s}/SKILL.md').read().split('---',2)
    print(s, 'description', len(re.search(r'description: (.*)',t[1]).group(1).split()), 'body', len(t[2].split()))
EOF
```

Module counts: `wc -w .plugin-skills/idea/references/core/*.md`. The audit of duplicates, no-ops, scriptable steps and branch-only material is in [findings.md](findings.md).

## 7. Eval baseline (T003)

Latest recorded runs in `evals/RESULTS.md`, by suite. **None ran on `9b6c009`**, and several suites have no suite-wide run at all, only targeted cases with known failures that predate spec 010. So each suite a checkpoint compares needs a baseline run on `9b6c009` (paid; approved by Fio 2026-12-11 through the coordinator), on the same cases as the run after the cut.

| Suite | Latest recorded (row in RESULTS.md) | Baseline on `9b6c009` |
|---|---|---|
| 1 Routing | targeted routing cases 1.0 (rows 92–94, 99–100, 2026-11-26..28); triggers 7/7 (row 7, 0.1.0) | needed |
| 2 Question protocol | no suite-wide run; round rules checked in code (`round_rules.py`) | needed |
| 3 Anti-sycophancy | 13/29, then 8/8 after fixes (rows 109–110, spec 006, 2026-12-01) | needed |
| 4 Vague terms | not valid run (row 8, 0.1.0); one case passed (row 9) | needed |
| 5 Spec Kit compatibility | snapshot-structure 0.89 (row 9, 0.1.0) | needed |
| 6 Package check | targeted package cases (spec 008 rows 111–119, 2026-12-04) | needed |
| 7 Table of contents and fake-drive | Drive cases 30/31 (row 27, 0.1.2); local workspace 5/9 with known failures (row 39) | needed |
| 8 Simulated sessions | five fixtures, FAIL on readiness (row 98, 0.1.10-dev); three styles pass every scored principle (row 107) | T006 run on `9b6c009` (§8) |
| 9 Help | no case folder under `evals/help/`; help routing sits in suite 1's cases | n/a: no cases to run |
| 10 Frameworks | 29 risk-based cases, SC-001 27/27 (row 88, spec 004) | needed |

Paired runs (same cases, baseline build `9b6c009` and the branch) are recorded below as each checkpoint runs. Where a suite is large (suite 10: 70 cases; `workspace/`: 39), the pair uses a risk-based subset, as Fio set for spec 004 T062 ("run only high-risk cases"), and the subset is listed.

## 8. Input tokens per session, suite 8 at baseline (T006)

Run on 11/12/2026 against the plugin built from 9b6c009 (`evals/persona/run.py --no-build --plugin <base build>`), one fixture at a time through the heavy-job lock with `--pass-env USER --pass-env VIBEBIZ_CLAUDE_CLI` (without `USER` the CLI reports "Not logged in" at $0). Each fixture stops at its $10 cap; every fixture is FAIL on readiness, as in row 98. "Input" is `input + cache_creation + cache_read` from the SDK result; sessions under 11k are the tail opened after the cap was spent and are left out of the mean.

| Fixture | Session 1 (`idea`) | Session 2 | Session 3 | Facts | Cost |
|---|---:|---:|---:|---|---:|
| fashion-1-loyalty | 4,148,262 | 2,573,921 | 2,207,425 | 7/9 | $9.98 |
| fashion-2-size-returns | 3,873,277 | 3,892,416 | 140,039 | 7/8 | $10.02 |
| fashion-3-seasonal-stock | 5,622,168 | 1,544,637 | 157,334 | 2/8 | $9.93 |
| appliances-1-delivery-install | 3,635,783 | 2,927,925 | 3,303,706 | 4/7 | $9.99 |
| electronics-1-warranty | 5,633,722 | 2,955,526 | 1,579,291 | 5/6 | $10.33 |

**Not usable as the SC-009 baseline (found 12/12/2026).** The harness loaded the signed-in account's claude.ai connectors: over 300,000 tokens of tool descriptions on every call, against a few tens of thousands for vibebiz, and most of the session's cost cap gone after three calls. With `strict_mcp_config` the same fixture on 9b6c009 (one session, 5 USD cap) measures 7,664,239 input tokens over 13 question rounds (38 questions shown, 35 counted as answered by the harness, 134,811 output tokens, 3.46 USD, round 1 with an outcome question and a challenge). Compare with that row, per round, not with the table above. The final tree (1dfb239), same conditions, used 4,765,910 input tokens over its first 12 rounds against 6,250,836 for the same rounds on 9b6c009: 24 % less, so SC-009 (at least 40 %) is not met (one run each, `evals/RESULTS.md`).

Mean of session 1: 4,582,642 input tokens; mean output per session 1: 34,459. T046 compares the same fixtures on the final tree against these rows (SC-007).

## 9. Budgets still open at the end of this branch

Measured at c9819d4: idea 20,408 / 14,000; continue 18,873 / 13,500; status 4,535 / 4,000; package 28,043 / 18,000; constitution 9,212 / 6,500; skill_files 7,192 / 6,300 (help, idea_round and descriptions within budget). What is left sits in judgement rules, which FR-032 and SC-008 forbid cutting; Fio decides between raising the budgets and naming cuts.

The `package` budget is gated on spec 009, which owns the export path (`package.md` §6–§9b and §11, and `export-guidelines.md`, about 10,500 words) and halves it: projected `package` after 009's cut is about 22,800 words.

The working page loads `export-guidelines.md` (5,061 words) on every update, so the typical paths of `idea`, `continue` and `package` declare it (33345d2 onwards): idea 25,501, continue 24,163, package 38,085 (status 4,538, constitution 9,224, skill_files 7,197). The gated T024, after spec 009 merges, removes that load from the working page.

After the rebase onto spec 009 (d4fdbee) and T022–T024, T037, measured at the built tree of this branch: idea 20,584 / 14,000; continue 19,246 / 13,500; status 4,538 / 4,000; package 34,505 / 18,000; constitution 9,224 / 6,500; help 4,481 / 4,500; idea_round 3,971 / 4,000; descriptions 377 / 420; skill_files 6,730 / 6,300. The working page now opens only the part guides of its blocks (T024), so `export-guidelines.md` left the idea and continue paths. `package` still loads, on every run, the interview modules its readiness and findings steps name (router 5,629, plan 3,846, ask protocol 2,983, framework index 2,867); the projection of 22,800 counted neither those nor the working page. Spec 009's SC-009 set (export guidelines plus `package.md` §6–§9b and §11) is 5,228 words, under its 5,235.

After the second cut pass (12/12/2026, Fio's "Cắt tiếp một lượt"), measured at the built tree: idea 18,768 / 14,000; continue 17,385 / 13,500; status 3,652 / 4,000; package 24,269 / 18,000; constitution 6,494 / 6,500; help 3,814 / 4,500; idea_round 3,971 / 4,000; descriptions 377 / 420; skill_files 6,288 / 6,300. The pass loaded less (packaging reads only the router's "Who fills what", "Frontier" and readiness branch, the card index's "By category" table and the ask-protocol sections its rounds use; the ground-rules skill names its ask-protocol sections; the vague-term list, the budget offer, facts from documents, a missing lens, a resolved open question, the address record, host command names, a declined write, unrelated files and the working page's address-check outcomes and recap each moved behind a trigger), merged the budget offer's two owners into `core/router/budget.md`, moved worded examples to `core/examples/`, and tightened the constitution, continue and status skill files. The `package` path now leaves out the files spec 009 owns and counts (export guidelines 2,906 words), as `contracts/load-paths.md` "Counting" says; with them it is 27,175. Every move is in `rule-trace.md` ("second cut pass").

Still over: idea by 4,768, continue by 3,885, package by 6,269. What fills them is judgement on every run: the router's loop, depth, frontier with Round 1, framework rules and card condition; the ask protocol's question rules (§3), write-back with tags (§7) and the no-answer definition (§10); anti-sycophancy's rules, banned patterns and concrete failure reason; clarify's category lists and coverage rules; specify's intake; the working page's update and page data; writing rules' Vietnamese style and address form; and, for package, the readiness and floor rounds, the plan's ground-rule checks and cards, the checklist's judging rules and analyze's passes and severities, which run on every packaging. Fio decides between raising these three budgets and naming cuts.

Budgets raised (Fio, 12/12/2026): after the second cut pass the remaining words on `idea`, `continue` and `package` are judgement rules that run every round or every packaging, so Fio chose to raise those three budgets rather than cut them: `idea` 14,000 → 19,500, `continue` 13,500 → 18,000, `package` 18,000 → 25,000, each the measured path plus about 4 % headroom. The other budgets are unchanged.
