# Findings: where the guidance words go and what can leave the path

**Audited**: 2026-12-11, `main` at `9b6c009`, read-only. Scope: the six `SKILL.md`, `core/` (lenses included), `packs/`; excluding `core/export-guidelines.md`, `core/package.md` §7–§9b and `src/templates/exports/` (spec 009). Word counts are per section and approximate. Baseline totals are in [baseline.md](baseline.md).

## Summary

| Source of waste | Words saved | Where it falls |
|---|---:|---|
| F1. Every card on the lens row is read, not only the chosen one | 4,000–6,000 per round (up to 12,000) | every interview round |
| F2. The working page pulls in spec 009's files whole | 16,040 per interview session | `idea`, `continue` (spec 009 owns the files) |
| F3. Branch-only sections load on every path | ≈ 6,500 per session | all skills |
| F4. Mechanical work done by reading prose rules | ≈ 2,100 per session, plus the work itself | every round |
| F5. Lenses restate the techniques their cards own | ≈ 1,160 | every round that opens a lens |
| F6. Duplicated rules | ≈ 1,450 | all skills |
| F7. Worked examples on the always-loaded path | ≈ 1,350 | `idea`, `continue`, `package`, `constitution` |
| F8. No-ops and module header metadata | 360–810 | all skills |
| F9. Skill descriptions | ≈ 200 of 607 | every session of every user |
| S. `SKILL.md` review against writing-for-agents (overlaps F6–F9 for the skill files) | ≈ 3,660 of 9,899 | every turn of each skill |

Pruning alone (F6–F8) saves 3,100–3,600 words, 6–7 % of the scope. The large savings are in how material is loaded (F1–F4): each module is read whole, whatever branch the session is on, and selection work is done by reading the material it selects from.

## F1. Card reading per round

Router "The loop" step 8: for each category in the round, look the code up in `framework-index.md` "By category", then "read the file of every card listed there", then hand one over. Cards per lens row: A 5 (2,957 words), C 6 (3,762), D 6 (3,680), E 5 (3,675), J 3 (2,435), K 7 (3,987), M 2 (1,260), O 2 (1,302). A two-category round reads 5–11 cards, 6,000–7,500 words; four categories reach about 14,000. Selection needs only a card's frontmatter (`lens`, `fills`, `needs`, `instead_of`, `feeds`) and its "When to use" and "When not to use" lines, about 150–200 of its 451–993 words; the index itself is read whole (1,296 words) though selection needs "By category" (158) and the matching rows of "Cards".

**Cut**: an index that carries each card's selection facts (fills, needs, instead_of, a one-line when to use and when not), generated at build time from the cards' frontmatter; the agent selects from the index rows of the round's categories and opens only the chosen card. `scripts/checks/framework_map.py` already parses these links for development.

## F2. The working page loads spec 009's files

`working-page.md` "Loads" names `export-guidelines.md` (5,068) "for the block kinds" and `package.md` §7 step 4 "for the reference command"; the agent reads `package.md` whole (10,972). The page is made after intake and updated every round, so 16,040 words join every `idea` and `continue` session. Spec 009 User Story 9 splits this material into per-part guides and a reference command; until the working page points at those, the interview path keeps paying for packaging guidance.

**Cut**: a dependency on spec 009, not a change to its files: after 009 lands its per-part guides, `working-page.md` loads only the guides of the blocks the page uses and the command summary (see spec FR-010).

## F3. Branch-only material on every path

| File, section | Words | Branch | How often |
|---|---:|---|---|
| workspace §1, §1a: storage choice beyond "a local folder is open" | ≈ 600 | Drive or no folder | sometimes |
| ask-protocol §0 question tool per host | 293 | host mapping | once per host |
| ask-protocol §5a round in plain text | 154 | host without a question tool | sometimes |
| ask-protocol §9 every question skipped | 103 | all skipped | sometimes |
| ask-protocol §10 nobody to answer | 391 | headless runs, evals | rare |
| ask-protocol §11 worked example and "Clarifications / Session 2026-11-12" | 774 | none at runtime | never needed |
| router "Contradictions" | 284 | contradiction found | sometimes |
| router "Findings from analyze" | 357 | `package` only | sometimes |
| router "Changes from the board" | 327 | `continue` after a board decision | rare |
| router "Feedback on the outputs" | 341 | after a package | sometimes |
| router "Two ideas in one", "A whole plan at intake" | 391 | intake splits | rare |
| router "Requests for outputs" | 427 | slides asked mid-interview | sometimes |
| router "Readiness" | 637 | near the end | sometimes |
| router "Close the run" | 254 | once per run | once |
| router "Frameworks" rule 9 (revisit) and a framework asked by name | ≈ 600 | revisit, named framework | rare |
| `idea` §4–§5 first use | 280 | first idea only | rare |
| `continue` §2 event routing and §3 events outside vibebiz | 727 | one event at a time | sometimes |
| outcomes §3 board, §6 tech review | 626 / 455 | `continue` events | rare |
| `constitution` §5 OKRs, §5a company colour | 217 / 579 | optional steps | sometimes |
| working-page §4 first page, §7 questions about the page | 224 / 196 | once per idea, on request | rare |
| anti-sycophancy §4 dismissed risk | 250 | the user dismisses a risk | sometimes |
| challenge lens §4.6 ground rules; outcome lens §6 OKR link | 369 / 226 | ground rules or OKRs recorded | sometimes |
| writing-rules §5 other languages | 51 | neither Vietnamese nor English | rare |
| `package.md` §13 Drive mode | 1,266 | Drive and package | sometimes |
| `help` §5 the example | 162 | example asked | rare |
| `docs/faq.md` read whole for one answer | 5,453 | one question | every `help` turn |

About 6,500 words per session, excluding `drive-workspace.md`, which already loads only in Drive mode. `help` reads a whole docs page (998–5,453 words) to answer one question.

**Cut**: each module keeps in its main file what every branch needs and moves each branch into a reference reached by a pointer whose wording names the branch's trigger (writing-for-agents "Progressive disclosure"). Docs pages get a short question index so `help` opens one answer, not a page.

## F4. Mechanical work done by the model

| Step | Rule text (words) | Script: in → out | Path without a shell |
|---|---:|---|---|
| Table of contents rebuild, after every write (every round) | workspace §7 659, drive-workspace §5 318, `status` §3 58 | every `coverage.md` frontmatter, `links.md`, the `view` map → the data block of `index.html` | the prose rule, in a reference loaded only at that step |
| Status list | `status` §2 176, §4 425 | every idea's frontmatter → rows: status, points clear of 15, next step, outputs | the same rule; the script's rows feed §4's wording |
| Coverage count and body table | router loop step 10, clarify §6 235, ask-protocol §7 ≈ 250 | frontmatter → body table and clear count | one short rule: the table mirrors the frontmatter, one row per code |
| Frontier (prerequisites) | router "Frontier" 1,177 | statuses and the fixed prerequisite table → askable codes | a precomputed prerequisite table; waiting and direction rules stay judgement; ranking (105) stays the model's |
| Card eligibility | router "Frameworks" rules 1–3 and 8, ≈ 600 of 1,238 | open codes, applied cards, depth → eligible cards with fed and fed-by marks | the build-time index of F1 |
| Folder number and slug | workspace §6 204 | `specs/` listing and title → `NNN-slug` | keep the rule; it is short |
| Budget counter | router "Budget" 250, ask-protocol §8 323 | arithmetic | keep; not worth a script; keep the offer wording |

About 2,100 words of rule text can leave the round path when a command or a build-time table does the work; each keeps a short fallback for sessions without a shell.

**Existing runtime calls**: `package.md` §7 step 4 runs an inline assembly command and already has a no-shell path (spec 009). `package.md` §11 rule 10 runs `python3 scripts/checks/package_check.py`, but `scripts/` is not copied into `.plugin-skills/*/references/`, so the path does not exist in an installed plugin and the rule has no no-shell path; its guard ("when the checker can read the idea folder") hides the failure. That rule sits in spec 009's package check (FR-031); it is reported to the coordinator, not changed here.

## F5. Lenses restate their cards

problem-framing §3 five whys and fishbone (296), challenge §4.1–§4.4 pre-mortem, assumption map, cost of inaction and pilot (651), outcome §3 driver tree (213): about 1,160 words that the matching cards own. Router "Frameworks" rule 7 already says a framework is never applied without its card.

## F6. Duplicated rules

| Rule | Places | Words | Owner |
|---|---|---:|---|
| Never show file names, paths, field names or codes; no terminal | 4 `SKILL.md` tops, writing-rules §2 | ≈ 100 | writing-rules §2 |
| Command names in this host's form | 6 `SKILL.md` tops, writing-rules §2 | ≈ 150 | writing-rules §2 |
| Storage check and stop message | step 1 of 5 `SKILL.md` | ≈ 175 | workspace §1 |
| Language of the idea, Vietnamese by default | 5 `SKILL.md` tops, `idea` §2, ask-protocol §4, package top, router top | ≈ 100 | writing-rules §1 |
| "Nobody to answer" restated | 5 `SKILL.md` module lists, router top, `package.md` | ≈ 170 | ask-protocol §10 |
| Nobody to answer while packaging | `package` §3, §4; router "Requests for outputs" item 2 | ≈ 140 | `package.md` §1–§4 |
| "Follow writing-rules for everything the user reads" | headers of 7 modules | ≈ 150 | writing-rules |
| No praise | writing-rules §2, §4, §5; pointers in router, plan, specify | ≈ 60 | anti-sycophancy §1–§2 |
| Every number carries source, period and label | writing-rules §2, anti-sycophancy rule 5 and §5, plan §1, clarify §5 | ≈ 80 | anti-sycophancy rule 5 |
| No new facts; "not yet clarified"; "not tech-reviewed" | anti-sycophancy 6–7, `package` Refusals, plan §1, package §1, §6 | ≈ 100 | `package.md` §1, §6; plan §1 |
| Outputs private, never shared | Refusals of `idea`, `continue`, `help`, `package` | ≈ 60 | `package.md` §1, working-page |
| Pick the idea | `package` §2, `continue` §2 | ≈ 80 | one workspace section |
| "No idea yet" stop, restore a missing table of contents | `continue` §1, `package` §2 | ≈ 50 | workspace §3 or §7 |

About 1,450 words.

## F7. Worked examples on the loaded path

ask-protocol §11 (≈ 770, loaded every round), `constitution` §4 example (≈ 180), §5a sample (≈ 95), §8 closing sample (≈ 100), anti-sycophancy §3 table beyond one row (≈ 90) and §2 second language (≈ 25), analyze §5 (≈ 80). About 1,350 words that can move to an on-demand example file. Kept: `package.md` §12 close message (near an exact message), router Depth and Frontier examples (they define categories), writing-rules word lists (decisions, not examples).

## F8. No-ops and header metadata

writing-rules §2 first bullet (≈ 20), §4 tone (≈ 15), §6 checklist restating §1–§4 (≈ 90); anti-sycophancy §5 restating §1 (≈ 85); about 45 "in plain words" modifiers (≈ 90); `idea` "Do every step, in order, even when the user seems in a hurry" (≈ 25); `clarify` provenance line (≈ 35, `UPSTREAM.md` owns it). The **Reads** and **Used by** header lines of 15 modules (≈ 450) duplicate `specs/001-idea-to-prd/contracts/modules.md`; keep **Writes** and **Fills**, which bound scope, after checking that no check parses them.

## F9. Skill descriptions

607 words across six descriptions, read by the host in every session where vibebiz is installed. Each restates examples in two languages per branch; writing-for-agents asks one trigger per branch. A cut to about 400 words is the target, held to the routing eval (suite 1, 100 %).

## S. Skill review against writing-for-agents

Fio, 2026-12-11: "Dùng /writing-for-agents để review các SKILLs". The six `src/skills/*/SKILL.md` were read whole and checked against the skill's levers: descriptions as context pointers (leading word, one trigger per branch, no restated identity), steps ending on completion criteria, disclosure of branch-only material, duplication across `SKILL.md` and `core/`, no-ops, negation and sediment. Line numbers are in the `src/` files (the built copies drop line 5, the source banner, which never ships). Word deltas are approximate; a positive delta adds words. **Kind** follows Fio's strategic-logic rule (spec Settled Decision 4): **mechanical** may be moved to code, a lookup or removed; **judgement** is kept and only made cheaper to load. Nothing was edited.

All six stay model-invoked (SKILL-MECHANICS "Invocation"): the user reaches every one of them in plain words ("các ý tưởng của tôi đến đâu rồi"), not only by typing the command, so each keeps a description and pays its context load.

### Findings

| # | File:line | Lever broken | Proposed change | Words | Kind | Maps to |
|---|---|---|---|---:|---|---|
| S1 | `idea`:3, `continue`:3, `status`:3, `package`:3, `constitution`:3, `help`:3 | Context pointer: identity restated before the triggers ("Start a new business idea with vibebiz and interview…", `constitution` lists all its fields, then lists them again as branches); two examples per branch in two languages; long "Not for" tails | Lead with the leading word; one example per branch in the user's default language; keep "Not for" as bare sibling names; keep `package`'s "Open this skill before any Google, PowerPoint, Word or PDF skill", which routes away from host skills | −180 (idea −30, continue −30, status −10, package −35, constitution −50, help −25) | mechanical | FR-008, SC-006, suite 1 |
| S2 | `idea`:9, `continue`:9, `status`:9, `package`:9, `constitution`:9, `help`:9 | Duplication: "never show file names, paths, field names or codes, never ask them to use a terminal, speak in the language they write in" restates writing-rules §1–§2, which every skill loads | Keep the persona clause ("The user is a non-technical retail leader"), which is a leading word for the whole skill; point to writing-rules for the rest | −190 | mechanical | FR-004, SC-007 |
| S3 | `idea`:11, `continue`:11, `status`:11, `package`:11, `constitution`:11, `help`:11 | Duplication: the "command names in this host's form" sentence, ≈ 35 words, six times; writing-rules owns it | Remove; writing-rules "Command names in this host's form" already binds every line the user reads | −210 | mechanical | FR-004 |
| S4 | `idea`:13–22, `continue`:13–22, `package`:15–21, `constitution`:13–17, `status`:13–16 | Duplication and cache: the module list restates each module's purpose, and every step already names the module it loads; "its §10 alone defines nobody to answer" appears five times | One line: "Load each module a step names when that step starts, and follow it exactly"; keep `constitution`:16's address-form exception and :19's template line; keep `package`:21's list of what `package.md` loads | −550 (idea −150, continue −150, package −110, constitution −60, status −40, help −40) | mechanical | FR-004, FR-002 |
| S5 | `idea`:28, `continue`:26, `status`:20, `package`:25, `constitution`:23 | Duplication: the storage check and stop message, ≈ 50 words, five times | "Run the storage check (workspace §1) first; when it stops, stop." Keep `status`:24, which is a Drive variant only `status` has | −175 | mechanical | FR-004 |
| S6 | `continue`:48–53, `package`:30 | Duplication: "pick the idea" (match by title or Input line, else the single qualifying idea, else one question with at most four options) written twice with different filters | One section in the workspace module, taking the intent's filter; each skill names its filter in one line | −80 | mechanical | FR-004, FR-011 (the qualifying list can come from the `status` rows) |
| S7 | `constitution` §1–§8 (0 of 9 steps end on "Done when"); `package` §2:27–34; `continue` §4:69–73, §5:75–91; `status` §1–§3:18–34; `idea` §1:26–28, §4:46–58, §5:60–62 | Completion criteria missing: the agent cannot tell a step done from not done, which invites premature completion | Add one checkable "Done when" line to each; `constitution` first, where a skipped §6 confirmation overwrites a value the user gave | +250 | judgement (keeps behaviour; makes it checkable) | FR-019 (new), SC-008 |
| S8 | `constitution`:75–83 (§5 OKRs, ≈ 200), :100–108 (§5a reading the colour answer: hex, colour name, logo, font, ≈ 400) | Disclosure: branch-only material on every run, though only a user who gives OKRs, or answers the colour question with anything but the default, needs it | Keep the §5 offer sentence and the §5a question inline; move OKR recording and the colour-answer reading into references opened when that answer arrives | −600 off the path | judgement (only write what the user gave; propose a colour and confirm) | FR-001, SC-001 (`constitution`) |
| S9 | `constitution`:60–71 (≈ 180), :131 example close (≈ 60); `continue`:83–87 (≈ 80) | Disclosure: worked examples on every run | Move to an on-demand example file; keep the exact Vietnamese labels of `constitution`:126 inline (they are decisions) | −300 | judgement (they teach the wording) | FR-003 |
| S10 | `constitution`:51 | Clarity, negation: "With nobody to answer, use the answers the prompt already carries exactly. Otherwise ask nothing…" reads as "ask nothing" for every run; the "otherwise" means "when the prompt carries none" | Positive and explicit: "With nobody to answer: record only the answers the prompt carries; when it carries none, leave the file unchanged and end with §8's sentence that a person must set the rules." | ±0 | judgement (ground rules are the user's decisions) | FR-018, SC-008 suite ground-rules |
| S11 | `help`:47, :59, :91; `constitution`:112, :135; `idea`:90; `continue`:103 | Negation and duplication: 17 "never/do not" in `help`, 16 in `constitution`; the Refusals sections restate step rules and `package.md` §1's privacy rule | State each guardrail once, positively, where it binds: `help`:47 → "Name the command and stop; the interview judges the idea"; Refusals keep only what answers a user's out-of-scope request (as `package`:59–61 does, with its exact message) | −150 | mechanical (duplicate); the privacy rule keeps one owner | FR-004, FR-020 (new) |
| S12 | `help`:71 (≈ 330), :73 (≈ 120) | Disclosure and sediment: app and setup questions are a branch, and the paragraph hard-codes six FAQ entry titles, a cache of `docs/faq.md` headings that goes stale when the docs change | Move to a reference opened for app or setup questions; replace the hard-coded titles with the docs' question index | −400 | mechanical (the lookup); host detection stays | FR-001, FR-007 |
| S13 | `help`:79–87 (§5 the example, ≈ 160) | Disclosure: the example branch on every run | Reference opened when the user asks for the example | −150 | mechanical | FR-001 |
| S14 | `help`:16–23 (≈ 180) | Cache: a description per docs page, read every turn to pick a page | Replace with the docs' question index (one line per question, its page and section) | −150 | mechanical | FR-007, SC-001 (`help`) |
| S15 | `help`:27 | Context pointer: the list heads "Load these when a step needs them", but the ask-protocol line (4,331 words) names no trigger, so an agent that preloads the list pays for it on every question | Name the trigger in the pointer: "ask-protocol, only for the one question of a tie in §3" | 0 against the baseline (which counts it as not loaded); up to −4,331 on a run that preloads | mechanical | FR-002 |
| S16 | `status`:28 (≈ 180), :32–34, :50–52 (≈ 110) | Mechanical work in prose: link filtering, the table of contents rebuild, and status and estimate words copied from `index.html` (a cache) | The reference command returns the rows with their words and kept links; the prose stays as the path without a shell | −400 on the shell path | mechanical | FR-011, FR-013, SC-004 |
| S17 | `idea`:46–58 (§4 first use, ≈ 280) | Disclosure: only the first idea in a workspace needs it | Reference opened when the workspace held no idea folder | −250 off the path | mechanical (branch routing; the offer's wording is kept) | FR-001 |
| S18 | `idea`:24 | No-op: "Do every step, in order, even when the user seems in a hurry" restates "follow it exactly"; the hurry case is owned by `specify` §1 and `idea`:66 | Remove the sentence; keep :66 | −25 | mechanical | FR-005; check on suites 1 and 2 |
| S19 | `package`:38–46 (≈ 150) | Cache and duplication: a map of `package.md`'s sections, which the module's own order already gives; items 1 and 3 restate §1 rule 3 | "Run `package.md` in order"; keep the Done-when line. Items 5–7 point at sections spec 009 owns: coordinate the wording with 009 | −130 | mechanical | FR-004 |
| S20 | `package`:50–55 (≈ 150) | Duplication: the stop states restate `package.md` §1 rule 3 and §12 | Keep "Delivered" with its one-sentence reminder; point to §12 for the rest | −80 | mechanical | FR-004 |
| S21 | `continue`:36–46 intent table; `help`:33–39 kind table | (Reviewed, kept) classifying the user's intent from meaning is judgement and is co-located well | No change | 0 | judgement | FR-015 |

### Projected savings per skill (`SKILL.md` description and body)

| Skill | Today | Saved | After | Change | Largest items |
|---|---:|---:|---:|---:|---|
| `idea` | 1,218 | ≈ 500 | ≈ 720 | −41 % | S4, S17, S3 |
| `continue` | 1,729 | ≈ 390 | ≈ 1,340 | −23 % | S4, S16 example (S9), S3 |
| `status` | 1,016 | ≈ 510 (shell) / ≈ 110 (no shell) | ≈ 500 / ≈ 900 | −50 % / −11 % | S16, S4 |
| `package` | 1,170 | ≈ 480 | ≈ 690 | −41 % | S19, S4, S20 |
| `constitution` | 2,843 | ≈ 950 | ≈ 1,890 | −33 % | S8, S9, S4 |
| `help` | 1,923 | ≈ 830 | ≈ 1,090 | −43 % | S12, S13, S14 |
| **All six** | **9,899** | **≈ 3,660** | **≈ 6,240** | **−37 %** | |

The `SKILL.md` cuts are a small part of the module cuts in F1–F4, but they sit on every turn of every skill. S7 adds about 250 words of completion criteria, already netted in the totals.

## Open points for the coordinator

1. `package.md` §11 rule 10 names a checker path that an installed plugin does not have (F4). Spec 009 territory.
2. ask-protocol ends with "Clarifications / Session 2026-11-12" (≈ 270 words), which reads as the worked example's output; confirm it is not a stray spec fragment.
3. F2 is the largest single interview-path cost and depends on spec 009 delivering per-part guides.
