# Contract: Modules

Modules are reference files under `core/`, copied into each entry skill's `references/` at build time (research R1, R2). Each module states its inputs, the files it reads and writes, and the categories it fills. Entry skills load only the modules a step needs.

| Module | File | Used by | Reads | Writes | Fills |
|---|---|---|---|---|---|
| router | `core/router.md` | idea, continue, package (analyze findings) | coverage, ground rules | coverage (cynefin, `next_step`, `budget_rounds_used`, `status` between `clarifying` and `ready`) | the session: re-read, contradictions, facts, save, budget, readiness, close (spec 014) |
| advise | `core/advise.md` | router, specify | all idea files, framework cards and know-how files when a question needs one | `advice.md`, a category's `frameworks` and `framework_reasons` | how the consultant thinks: question, view, what to ask, recommendation (spec 014) |
| self-check | `core/self-check.md` | router, specify, package | all idea files | each category's `status`, `reason`, `updated` | what the 15 categories cover, when one is settled, when an idea is ready (spec 014) |
| ask protocol | `core/ask-protocol.md` | every module that asks | coverage | spec Clarifications, decisions, open questions | rules only (spec Appendix B) |
| clarify | `core/clarify.md` | advise | spec, coverage | spec, coverage, glossary | know-how, opened when a question needs it: G, H, N, leftovers |
| specify | `core/specify.md` | idea, continue for a new or unfinished intake | user's description, any intake answer and sourced facts | idea folder, spec draft, coverage | initial statuses |
| problem-framing | `core/lenses/problem-framing.md` | advise | spec, ground rules, pack `retail-fashion/` drivers, traps, questions (fashion) | spec Problem & Why | know-how, opened when a question needs it: A, B |
| outcome | `core/lenses/outcome.md` | advise | spec, ground rules, pack `retail-fashion/` metrics, questions (fashion) | spec Outcome, Success Criteria, Acceptance | know-how, opened when a question needs it: C, O |
| challenge | `core/lenses/challenge.md` | advise | spec, ground rules, pack `retail-fashion/` traps, promotions, questions (fashion) | spec Alternatives, Cost & Risk, decisions, assumptions | know-how, opened when a question needs it: D, K, part of M |
| solution-sketch | `core/lenses/solution-sketch.md` | advise | spec, ground rules, pack `retail-fashion/` drivers, promotions, questions (fashion), `ai-patterns-retail/` | spec stories, FR, AI-fit, edge cases, diagram brief | know-how, opened when a question needs it: E, F, I, J, L |
| plan | `core/plan.md` | package | spec, ground rules | plan | M, ground-rule conflicts |
| checklist | `core/checklist.md` | package | spec, plan | checklists/board.md, checklists/tech.md | readiness |
| analyze | `core/analyze.md` | package | all idea files | findings returned to the router | consistency |
| package | `core/package.md` | package | idea files, diagrams | data.json, exports, links, history | outputs |
| outcomes | `core/outcomes.md` | continue | coverage, spec, plan, decisions, exports and their history | decisions (board outcome, answer on reopen, tech review), spec Clarifications and cost figures, plan figures, coverage (`status` after packaging, `estimate_status`, `next_step`) | events after packaging: presented, board outcome, reopen, tech review |
| working page | `core/working-page.md` | idea, continue, package (through specify, router, outcomes and the close of package) | all idea files, its own `view/` | `view/`, the `view` map in coverage, one private page on the user's host | the idea's page in progress (spec 008) |
| companions | `core/companions.md` | package (sections 4, 5 and 7), help (read only) | session tools and skills, `constitution.md` `companions` | `constitution.md` `companions`; on the user's yes, the host's plugin install for the named companion | offer and setup of diagram-design, frontend-design, the Google tools and the PowerPoint and Word companions |
| workspace | `core/workspace.md` | every entry skill | folder | scaffold, table of contents | layout, index |
| drive workspace | `core/drive-workspace.md` | workspace (Drive mode, spec 002) | the user's Drive through the connector, inside the workspace folder | Drive files by replacement, `index.json` | layout and index in Drive |
| export guidelines | `core/export-guidelines.md` | package | | | Appendix D rules, aesthetics |
| deck design | `core/deck-design.md` | package | data.json, the idea's record | deck.src.html | how a board deck is designed for its idea (spec 012) |
| document design | `core/document-design.md` | package | data.json, deck.src.html | doc.src.html | how a requirements document is designed for its idea (spec 013) |
| package branches | `core/package-branches.md` | package, working page | as package | as package | the steps only some runs take: brand theme (6a), the working page without a shell (7a), the designed pages without a shell (7b), Google Slides and Docs (9), PDF (9a), PowerPoint and Word (9b); spec 009 T032 |
| writing rules | `core/writing-rules.md` | every module | coverage (`language`), decisions (address form) | decisions (address-form entry) | plain language, vague-term list, Vietnamese style, address form |
| anti-sycophancy | `core/anti-sycophancy.md` | challenge, router | | | Principle III rules |

**Branch references** (spec 010). Material only some runs need lives beside its module in `core/<module>/<branch>.md` (for example `core/router/readiness.md`, `core/workspace/table-of-contents.md`, `core/ask-protocol/nobody-to-answer.md`); the module keeps the heading with one trigger pointer, and the branch file opens with that trigger and ends on a "Done when" line. Worked examples live in `core/examples/<module>.md`. An entry skill's own branches sit in its folder beside `SKILL.md` (`status/read-without-shell.md`, `help/app-and-setup.md`, `help/overview.md`, `help/example.md`, `constitution/okrs.md`, `constitution/colour-answer.md`). The modules' Reads and Used by columns live only in this table.

**Framework cards** follow data-model "Framework card"; they are background knowledge the consultant opens when one sharpens a question, and no category needs one (spec 014).

**Diagram briefs** follow data-model "Diagram brief"; package asks diagram-design to render each brief and records `rendered_with`; when it is missing, `core/companions.md` offers to set it up once per workspace.

**Templates** under `templates/`: `workspace/` (index.html, constitution.md, and the optional reference command `vibebiz_ws.py` with its parser `frontmatter.py`, per `specs/010-token-budget/contracts/workspace-command.md`), `idea/` (spec.md with business sections before the Spec Kit sections, coverage.md, plan.md, decisions.md, assumptions.md, open-questions.md, glossary.md, checklists), `exports/` (board-deck.html, tech-prd.html, links.md).
